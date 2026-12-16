import copy
import html
import io
import json
import os
import re
import sys
import time
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from telebot.types import InlineKeyboardButton as Btn

BOT_TOKEN = "8883896005:AAFMQfV5MjQLyh-bdTVYAAzzIaibzrWsGLE"
ADMIN_ID = 0  # اختياري: ضع رقم الـ ID الخاص بك هنا من @userinfobot
ADMIN_USERNAME = "@Milanovcx"
ADMIN_URL = "https://t.me/Milanovcx"
CHANNEL_USERNAME = "@MILANO_OFFICIEL"
CHANNEL_URL = "https://t.me/MILANO_OFFICIEL"
SUPPORT_USERNAME = "@kamatchou_officiel"
SUPPORT_URL = "https://t.me/kamatchou_officiel"
START_IMAGE = "start.png"
DATA_FILE = "bot_data.json"

DEFAULT_DATA = {
    "ff_code": "MILANO-333",
    "panel_sh_url": "https://www.mediafire.com/file/eccdxi0rhldiwfq/renaneoncute_%25281%2529.sh/file",
    "root_guide_url": "https://t.me/c/6075281616/3",
    "items": {},        # key -> {"text": "", "photo": "", "video": "", "url": ""}
    "custom_cats": [],  # [{"id": "ccat_...", "title": "...", "code": ""}]
    "cat_items": {},    # cat_id -> [{"id": "citem_...", "title": "..."}]
    "users": [],
}


def load_data() -> dict:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
                for k, v in DEFAULT_DATA.items():
                    if k not in saved:
                        saved[k] = v.copy() if isinstance(v, (dict, list)) else v
                return saved
        except Exception:
            pass
    return {
        "ff_code": DEFAULT_DATA["ff_code"],
        "panel_sh_url": DEFAULT_DATA["panel_sh_url"],
        "root_guide_url": DEFAULT_DATA["root_guide_url"],
        "items": {},
        "custom_cats": [],
        "cat_items": {},
        "users": [],
    }


def save_data(data: dict):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


bot_data = load_data()
bot = telebot.TeleBot(BOT_TOKEN)

user_langs = {}
ff_unlocked_users = set()
custom_unlocked = {}        # cat_id -> set(user_id)
waiting_for_ff_code = {}    # user_id -> item_key
waiting_for_cat_code = {}   # user_id -> {"cat_id": str, "item_id": str}
admin_states = {}


def is_admin(user) -> bool:
    if ADMIN_ID and user.id == ADMIN_ID:
        return True
    if user.username and user.username.lower() == ADMIN_USERNAME.lstrip("@").lower():
        return True
    if user.id in bot_data.get("admins", []):
        return True
    return False


def register_user(user_id: int):
    if user_id not in bot_data["users"]:
        bot_data["users"].append(user_id)
        save_data(bot_data)


def get_lang(user_id: int) -> str:
    return user_langs.get(user_id, "ar")


def get_item_cfg(key: str) -> dict:
    return bot_data["items"].get(key, {})


def set_item_field(key: str, field: str, value: str):
    if key not in bot_data["items"]:
        bot_data["items"][key] = {}
    bot_data["items"][key][field] = value
    save_data(bot_data)


def find_custom_cat(cat_id: str):
    return next((c for c in bot_data["custom_cats"] if c["id"] == cat_id), None)


def find_custom_item(item_id: str):
    for cat_id, items in bot_data["cat_items"].items():
        for it in items:
            if it["id"] == item_id:
                return cat_id, it
    return None, None


def get_item_label(key: str) -> str:
    if key in EDITABLE_LABELS:
        return EDITABLE_LABELS[key]
    _, it = find_custom_item(key)
    return it["title"] if it else key


TEXTS = {
    "ar": {
        "sub_required": "🔒 <b>عذراً، يجب عليك الاشتراك في القناة أولاً لاستخدام البوت:</b>",
        "sub_btn": "📢 اشترك في القناة أولاً",
        "check_sub_btn": "✅ تحققت من الاشتراك",
        "sub_ok": "تم التحقق من الاشتراك بنجاح ✅",
        "sub_fail": "❌ لم تشترك في القناة بعد! اشترك ثم أعد المحاولة.",
        "sub_alert": "يجب الاشتراك في القناة أولاً!",
        "ask_ff_code": f"🔐 <b>يجب عليك إدخال الكود.</b>\n\nتواصل مع الدعم: {ADMIN_USERNAME}",
        "wrong_ff_code": f"❌ <b>الكود غير صحيح.</b>\n\nتواصل مع الدعم: {ADMIN_USERNAME}",
        "ff_code_ok": "✅ <b>تم قبول الكود بنجاح!</b>",
        "btn_get_code": "💬 تواصل مع الدعم",
        "btn_download_sh": "📥 تحميل الملف (MediaFire)",
        "welcome": (
            "👑 <b>مرحباً بكم في متجر MILANO VIP 🛑</b>\n\n"
            "✨ هنا لا تتعامل مع مجرد بوت عادي، بل مع <b>منصتك المتكاملة</b> لعالم الاحتراف!\n\n"
            "🔥 <b>لماذا MILANO VIP؟</b>\n"
            "• متاح لخدمتك على مدار الساعة <b>24/24</b> بدون توقف.\n"
            "• يجمع لك أقوى الملفات، الأكواد، والخدمات الحصرية بأعلى جودة.\n"
            "• يقدم حلولاً فورية ومجربة لجميع مشاكل الهاتف واللعبة.\n"
            "• يتطور باستمرار خطوة بخطوة ليمنحك دائماً الأفضل والأقوى.\n\n"
            "👇 <i>اختر القسم الذي يناسبك من القائمة بالأسفل:</i>"
        ),
        "panel_card_no_vid": "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n\n📥 اضغط على زر التحميل بالأسفل لتنزيل الملف:\n{url}",
        "panel_card_vid": "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n\n🎥 شاهد الفيديو بالأعلى ثم اضغط على زر التحميل بالأسفل:\n{url}",
        "contact": f"\n\nتواصل معي في هذا حساب ابعتلي رسالة سوف يتم رد عليك في أقرب وقت ✅\nيوزر حساب {ADMIN_USERNAME}",
        "support_contact": f"\n\nتواصل مع هذا الحساب لحل مشكلتك وسيتم الرد عليك في أقرب وقت ✅\nيوزر حساب {SUPPORT_USERNAME}",
        "payment": (
            "💰💳 <b>طرق الدفع المتوفرة في متجر MILANO VIP</b>\n\n"
            "🇩🇿 <b>بالنسبة لدولة الجزائر:</b>\n"
            "نستقبل طرق الدفع التالية ⬇️\n"
            "• بريدي موب (BaridiMob / CCP) 💳\n"
            "• شحن رصيد فليكسي (شريحة جازي / أوريدو) 📱\n\n"
            "🌍 <b>بالنسبة لجميع البلدان الأخرى:</b>\n"
            "• استقبال الدفع عبر <b>شحن جواهر لعبة فري فاير</b> ✅\n\n"
            f"📩 لإتمام عملية الدفع تواصل مباشرة مع الإدارة: {ADMIN_USERNAME}"
        ),
        "menu_ff_title": "🎮 <b>قسم تصنيف زيت فري فاير والأكواد</b>\n\nاختر المنتج المطلوب:",
        "menu_phone_title": "📱 <b>قسم حلول مشاكل الهاتف واللعبة</b>\n\nاختر المشكلة التي تواجهك:",
        "menu_vip_title": "✨👑 <b>تصنيف متميز</b>\n\nاختر الخدمة التي تناسبك:",
        "menu_lang_title": "🌐 <b>اختر اللغة المناسبة لك:</b>",
        "btn_ff": "🎮 قسم زيت فري فاير والأكواد (VIP) 👑",
        "btn_phone": "📱 قسم حلول مشاكل الهاتف واللعبة 🛠️",
        "btn_vip": "تصنيف متميز ✨👑",
        "btn_payment": "طرق الدفع 💰💳",
        "btn_channel": "📢 قناة المتجر",
        "btn_admin": "💬 الإدارة",
        "btn_lang": "🌐 اللغة",
        "btn_back_main": "🏠 القائمة الرئيسية",
        "btn_back_ff": "🔙 رجوع لقسم فري فاير",
        "btn_back_phone": "🔙 رجوع لمشاكل الهاتف",
        "btn_back_vip": "🔙 رجوع للتصنيف المتميز",
        "btn_back_cat": "🔙 رجوع للقسم",
        "btn_chat_admin": "💬 مراسلة الحساب مباشرة",
        "btn_chat_support": "💬 مراسلة الدعم الفني مباشرة",
        "btn_pay_chat": "💬 تواصل لإتمام الدفع",
        "btn_open_guide": "📖 فتح الشرح والتطبيقين",
        "vip_paid_title": "<b>تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅</b>",
        "ff_items": {
            "item_brute": "زيت بروت بدون باند ولا بلاك ليست | مدفوع ✅",
            "item_drip": "اكواد دريب كلين 🟣 | مدفوع ✅",
            "item_bato": "اكواد باتو تيم 🟠 | مدفوع ✅",
            "item_aim": "اكواد ايم هاك 🔴 | مدفوع ✅",
            "item_panel": "ملفات بانل بصيغة sh 🔵 | مجاني ☑️",
            "item_maqaber": "بوت مقابر 🔥☠️ | مدفوع ✅",
        },
        "phone_fixes": {
            "fix_root": "حل عدم تثبيت روت في هاتف 🛑",
            "fix_hack": "حل عدم اشتغال هكر في هاتف 🛑",
            "fix_vpn": "حل عدم اشتغال VPN بشكل صحيح 🛑",
            "fix_crash": "حل مشكلة خروج تلقائي من لعبة 🛑",
        },
        "vip_guide_btn": "كيفية تفعيل روت بشرح والتطبيقين ✅",
        "vip_paid_btn": "تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅",
        "vip_promo_btn": "هل تريد اشهار 🤔",
        "vip_channel_btn": "هل تريد دعم لقناتك 🤔",
    },
    "dz": {
        "sub_required": "🔒 <b>سمحلنا، لازم تشترك في القناة أولا باش تقدر تستعمل البوت:</b>",
        "sub_btn": "📢 اشترك في القناة أولا",
        "check_sub_btn": "✅ راني اشتركت",
        "sub_ok": "تم التحقق من الاشتراك بنجاح ✅",
        "sub_fail": "❌ مازال ما اشتركتش في القناة! اشترك وعاود جرب.",
        "sub_alert": "لازم تشترك في القناة أولا!",
        "ask_ff_code": f"🔐 <b>لازم تدخل الكود.</b>\n\nتواصل مع الدعم: {ADMIN_USERNAME}",
        "wrong_ff_code": f"❌ <b>الكود غالط.</b>\n\nتواصل مع الدعم: {ADMIN_USERNAME}",
        "ff_code_ok": "✅ <b>تم قبول الكود بنجاح!</b>",
        "btn_get_code": "💬 تواصل مع الدعم",
        "btn_download_sh": "📥 تحميل الملف (MediaFire)",
        "welcome": (
            "👑 <b>مرحبا بيكم في سطور MILANO VIP 🛑</b>\n\n"
            "✨ هنا ما راكش مع بوت عادي، راك في <b>أقوى منصة متكاملة</b> للاحتراف!\n\n"
            "🔥 <b>علاش MILANO VIP؟</b>\n"
            "• خدام معاك <b>24/24 ساعة</b> بلا توقف.\n"
            "• فيه أقوى الملفات، الأكواد، والخدمات الحصرية بأعلى جودة.\n"
            "• يعطيك حلول مضمونة وسريعة لكامل مشاكل التليفون واللعبة.\n"
            "• يتطور خطوة بخطوة باش ديما تلقى الجديد والأقوى.\n\n"
            "👇 <i>خيّر القسم لي تحوس عليه من القائمة لتحت:</i>"
        ),
        "panel_card_no_vid": "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n\n📥 اضغط على الزر لتحت باش تحمل الملف:\n{url}",
        "panel_card_vid": "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n\n🎥 تفرج الفيديو الفوق ومن بعد اضغط على الزر لتحت:\n{url}",
        "contact": f"\n\nتواصل معايا فهاد الكونط ابعثلي ميساج ونرد عليك في أقرب وقت ✅\nيوزر الكونط {ADMIN_USERNAME}",
        "support_contact": f"\n\nتواصل مع هاد الكونط باش يحلك المشكل وتلقى الرد في أقرب وقت ✅\nيوزر الكونط {SUPPORT_USERNAME}",
        "payment": (
            "💰💳 <b>طرق الدفع المتوفرة في سطور MILANO VIP</b>\n\n"
            "🇩🇿 <b>داخل الجزائر:</b>\n"
            "نستقبلو طرق الدفع هادو ⬇️\n"
            "• بريدي موب (BaridiMob / CCP) 💳\n"
            "• فليكسي (جيزي / أوريدو) 📱\n\n"
            "🌍 <b>لباقي البلدان:</b>\n"
            "• الدفع عبر <b>شحن جواهر فري فاير</b> ✅\n\n"
            f"📩 باش تكمل الدفع تواصل ديريكت مع الإدارة: {ADMIN_USERNAME}"
        ),
        "menu_ff_title": "🎮 <b>قسم زيت فري فاير والأكواد</b>\n\nخيّر واش تحتاج:",
        "menu_phone_title": "📱 <b>قسم حلول مشاكل التليفون واللعبة</b>\n\nخيّر المشكل لي عندك:",
        "menu_vip_title": "✨👑 <b>تصنيف متميز</b>\n\nخيّر الخدمة لي تساعدك:",
        "menu_lang_title": "🌐 <b>خيّر اللغة لي تساعدك:</b>",
        "btn_ff": "🎮 قسم زيت فري فاير والأكواد (VIP) 👑",
        "btn_phone": "📱 قسم حلول مشاكل التليفون واللعبة 🛠️",
        "btn_vip": "تصنيف متميز ✨👑",
        "btn_payment": "طرق الدفع 💰💳",
        "btn_channel": "📢 القناة",
        "btn_admin": "💬 الإدارة",
        "btn_lang": "🌐 اللغة",
        "btn_back_main": "🏠 القائمة الرئيسية",
        "btn_back_ff": "🔙 رجوع لقسم فري فاير",
        "btn_back_phone": "🔙 رجوع لمشاكل التليفون",
        "btn_back_vip": "🔙 رجوع للتصنيف المتميز",
        "btn_back_cat": "🔙 رجوع للقسم",
        "btn_chat_admin": "💬 راسل الحساب ديريكت",
        "btn_chat_support": "💬 راسل الدعم الفني ديريكت",
        "btn_pay_chat": "💬 تواصل باش تخلص",
        "btn_open_guide": "📖 فتح الشرح والتطبيقين",
        "vip_paid_title": "<b>تفعيل الروت معايا فالبريفي وبلا حتى مشاكل (مدفوع) ✅</b>",
        "ff_items": {
            "item_brute": "زيت بروت بلا باند ولا بلاك ليست | مدفوع ✅",
            "item_drip": "اكواد دريب كلين 🟣 | مدفوع ✅",
            "item_bato": "اكواد باتو تيم 🟠 | مدفوع ✅",
            "item_aim": "اكواد ايم هاك 🔴 | مدفوع ✅",
            "item_panel": "ملفات بانل بصيغة sh 🔵 | مجاني ☑️",
            "item_maqaber": "بوت مقابر 🔥☠️ | مدفوع ✅",
        },
        "phone_fixes": {
            "fix_root": "حل مشكل عدم تثبيت الروت في التليفون 🛑",
            "fix_hack": "حل مشكل عدم اشتغال الهكر في التليفون 🛑",
            "fix_vpn": "حل مشكل VPN ما يخدمش مليح 🛑",
            "fix_crash": "حل مشكل الخروج التلقائي من اللعبة 🛑",
        },
        "vip_guide_btn": "كيفية تفعيل روت بشرح والتطبيقين ✅",
        "vip_paid_btn": "تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅",
        "vip_promo_btn": "هل تريد اشهار 🤔",
        "vip_channel_btn": "هل تريد دعم لقناتك 🤔",
    },
    "en": {
        "sub_required": "🔒 <b>Sorry, you must subscribe to the channel first to use the bot:</b>",
        "sub_btn": "📢 Subscribe to Channel",
        "check_sub_btn": "✅ I Subscribed",
        "sub_ok": "Subscription verified successfully ✅",
        "sub_fail": "❌ You haven't subscribed yet! Join the channel and try again.",
        "sub_alert": "You must subscribe to the channel first!",
        "ask_ff_code": f"🔐 <b>You must enter the code.</b>\n\nContact support: {ADMIN_USERNAME}",
        "wrong_ff_code": f"❌ <b>Incorrect code.</b>\n\nContact support: {ADMIN_USERNAME}",
        "ff_code_ok": "✅ <b>Code accepted!</b>",
        "btn_get_code": "💬 Contact Support",
        "btn_download_sh": "📥 Download File (MediaFire)",
        "welcome": (
            "👑 <b>Welcome to MILANO VIP Store 🛑</b>\n\n"
            "✨ This is not just an ordinary bot — it's your <b>all-in-one platform</b> for pro gaming!\n\n"
            "🔥 <b>Why MILANO VIP?</b>\n"
            "• Available <b>24/7</b> nonstop to serve you anytime.\n"
            "• Offers the strongest files, codes, and exclusive VIP services.\n"
            "• Provides instant, tested solutions for all phone & game issues.\n"
            "• Continuously updated step by step to always give you the best.\n\n"
            "👇 <i>Choose a category from the menu below:</i>"
        ),
        "panel_card_no_vid": "🔵 <b>Panel .sh Files | Free ☑️</b>\n\n📥 Click the button below to download:\n{url}",
        "panel_card_vid": "🔵 <b>Panel .sh Files | Free ☑️</b>\n\n🎥 Watch the video above, then click below to download:\n{url}",
        "contact": f"\n\nContact me on this account and send a message, I will reply as soon as possible ✅\nUsername: {ADMIN_USERNAME}",
        "support_contact": f"\n\nContact this support account to fix your issue, we will reply as soon as possible ✅\nUsername: {SUPPORT_USERNAME}",
        "payment": (
            "💰💳 <b>Available Payment Methods at MILANO VIP</b>\n\n"
            "🇩🇿 <b>For Algeria:</b>\n"
            "We accept the following methods ⬇️\n"
            "• BaridiMob / CCP 💳\n"
            "• Mobile Flexy Top-up (Djezzy / Ooredoo) 📱\n\n"
            "🌍 <b>For All Other Countries:</b>\n"
            "• Payment via <b>Free Fire Diamonds Top-up</b> ✅\n\n"
            f"📩 To complete your payment, contact Admin directly: {ADMIN_USERNAME}"
        ),
        "menu_ff_title": "🎮 <b>Free Fire Files & Codes</b>\n\nSelect a product:",
        "menu_phone_title": "📱 <b>Phone & Game Troubleshooting</b>\n\nSelect your issue:",
        "menu_vip_title": "✨👑 <b>VIP Exclusive</b>\n\nSelect a service:",
        "menu_lang_title": "🌐 <b>Choose your language:</b>",
        "btn_ff": "🎮 Free Fire Files & Codes (VIP) 👑",
        "btn_phone": "📱 Phone & Game Troubleshooting 🛠️",
        "btn_vip": "VIP Exclusive ✨👑",
        "btn_payment": "Payment Methods 💰💳",
        "btn_channel": "📢 Channel",
        "btn_admin": "💬 Admin",
        "btn_lang": "🌐 Language",
        "btn_back_main": "🏠 Main Menu",
        "btn_back_ff": "🔙 Back to Free Fire",
        "btn_back_phone": "🔙 Back to Troubleshooting",
        "btn_back_vip": "🔙 Back to VIP Exclusive",
        "btn_back_cat": "🔙 Back to Category",
        "btn_chat_admin": "💬 Message Admin Directly",
        "btn_chat_support": "💬 Message Support Directly",
        "btn_pay_chat": "💬 Contact to Pay",
        "btn_open_guide": "📖 Open Guide & Apps",
        "vip_paid_title": "<b>Root Activation via Direct Chat (Paid) ✅</b>",
        "ff_items": {
            "item_brute": "Brute File (No Ban / No Blacklist) | Paid ✅",
            "item_drip": "Drip Client Codes 🟣 | Paid ✅",
            "item_bato": "Bato Team Codes 🟠 | Paid ✅",
            "item_aim": "Aim Hack Codes 🔴 | Paid ✅",
            "item_panel": "Panel .sh Files 🔵 | Free ☑️",
            "item_maqaber": "Maqaber Bot 🔥☠️ | Paid ✅",
        },
        "phone_fixes": {
            "fix_root": "Fix Root Installation Failure 🛑",
            "fix_hack": "Fix Hack Not Working on Phone 🛑",
            "fix_vpn": "Fix VPN Not Working Properly 🛑",
            "fix_crash": "Fix Game Auto-Crash Issue 🛑",
        },
        "vip_guide_btn": "How to Enable Root (Guide + 2 Apps) ✅",
        "vip_paid_btn": "Root Activation via Direct Chat (Paid) ✅",
        "vip_promo_btn": "Want Advertising / Promo? 🤔",
        "vip_channel_btn": "Want Channel Support? 🤔",
    },
    "fr": {
        "sub_required": "🔒 <b>Désolé, vous devez d'abord vous abonner à la chaîne pour utiliser le bot :</b>",
        "sub_btn": "📢 S'abonner à la chaîne",
        "check_sub_btn": "✅ J'ai vérifié l'abonnement",
        "sub_ok": "Abonnement vérifié avec succès ✅",
        "sub_fail": "❌ Vous n'êtes pas encore abonné ! Rejoignez la chaîne et réessayez.",
        "sub_alert": "Vous devez d'abord vous abonner à la chaîne !",
        "ask_ff_code": f"🔐 <b>Vous devez entrer le code.</b>\n\nContacter le support : {ADMIN_USERNAME}",
        "wrong_ff_code": f"❌ <b>Code incorrect.</b>\n\nContacter le support : {ADMIN_USERNAME}",
        "ff_code_ok": "✅ <b>Code accepté !</b>",
        "btn_get_code": "💬 Contacter le support",
        "btn_download_sh": "📥 Télécharger le fichier (MediaFire)",
        "welcome": (
            "👑 <b>Bienvenue dans la boutique MILANO VIP 🛑</b>\n\n"
            "✨ Ici, ce n'est pas un simple bot, c'est votre <b>plateforme complète</b> pour les pros !\n\n"
            "🔥 <b>Pourquoi MILANO VIP ?</b>\n"
            "• Disponible <b>24h/24 et 7j/7</b> sans interruption.\n"
            "• Propose les meilleurs fichiers, codes et services VIP exclusifs.\n"
            "• Des solutions rapides et testées pour tous les problèmes de téléphone et de jeu.\n"
            "• Mis à jour continuellement étape par étape pour toujours vous offrir le meilleur.\n\n"
            "👇 <i>Choisissez une catégorie dans le menu ci-dessous :</i>"
        ),
        "panel_card_no_vid": "🔵 <b>Fichiers Panel .sh | Gratuit ☑️</b>\n\n📥 Cliquez ci-dessous pour télécharger :\n{url}",
        "panel_card_vid": "🔵 <b>Fichiers Panel .sh | Gratuit ☑️</b>\n\n🎥 Regardez la vidéo ci-dessus puis cliquez ci-dessous :\n{url}",
        "contact": f"\n\nContactez-moi sur ce compte et envoyez un message, je vous répondrai au plus vite ✅\nPseudo : {ADMIN_USERNAME}",
        "support_contact": f"\n\nContactez ce compte support pour résoudre votre problème rapidement ✅\nPseudo : {SUPPORT_USERNAME}",
        "payment": (
            "💰💳 <b>Méthodes de paiement disponibles chez MILANO VIP</b>\n\n"
            "🇩🇿 <b>Pour l'Algérie :</b>\n"
            "Nous acceptons les méthodes suivantes ⬇️\n"
            "• BaridiMob / CCP 💳\n"
            "• Recharge Flexy (Djezzy / Ooredoo) 📱\n\n"
            "🌍 <b>Pour tous les autres pays :</b>\n"
            "• Paiement par <b>recharge de diamants Free Fire</b> ✅\n\n"
            f"📩 Pour finaliser votre paiement, contactez l'Admin : {ADMIN_USERNAME}"
        ),
        "menu_ff_title": "🎮 <b>Fichiers & Codes Free Fire</b>\n\nChoisissez un produit :",
        "menu_phone_title": "📱 <b>Solutions Téléphone & Jeu</b>\n\nChoisissez votre problème :",
        "menu_vip_title": "✨👑 <b>Catégorie VIP Exclusive</b>\n\nChoisissez un service :",
        "menu_lang_title": "🌐 <b>Choisissez votre langue :</b>",
        "btn_ff": "🎮 Fichiers & Codes Free Fire (VIP) 👑",
        "btn_phone": "📱 Problèmes Téléphone & Jeu 🛠️",
        "btn_vip": "Catégorie VIP Exclusive ✨👑",
        "btn_payment": "Méthodes de paiement 💰💳",
        "btn_channel": "📢 Chaîne",
        "btn_admin": "💬 Admin",
        "btn_lang": "🌐 Langue",
        "btn_back_main": "🏠 Menu Principal",
        "btn_back_ff": "🔙 Retour Free Fire",
        "btn_back_phone": "🔙 Retour Solutions",
        "btn_back_vip": "🔙 Retour VIP",
        "btn_back_cat": "🔙 Retour",
        "btn_chat_admin": "💬 Contacter l'Admin",
        "btn_chat_support": "💬 Contacter le Support",
        "btn_pay_chat": "💬 Contacter pour payer",
        "btn_open_guide": "📖 Ouvrir le guide & apps",
        "vip_paid_title": "<b>Activation du Root avec moi en privé sans problème (Payant) ✅</b>",
        "ff_items": {
            "item_brute": "Fichier Brute (Sans Ban / Sans Blacklist) | Payant ✅",
            "item_drip": "Codes Drip Client 🟣 | Payant ✅",
            "item_bato": "Codes Bato Team 🟠 | Payant ✅",
            "item_aim": "Codes Aim Hack 🔴 | Payant ✅",
            "item_panel": "Fichiers Panel .sh 🔵 | Gratuit ☑️",
            "item_maqaber": "Bot Maqaber 🔥☠️ | Payant ✅",
        },
        "phone_fixes": {
            "fix_root": "Résoudre l'échec d'installation du Root 🛑",
            "fix_hack": "Résoudre le hack qui ne fonctionne pas 🛑",
            "fix_vpn": "Résoudre le VPN qui ne fonctionne pas 🛑",
            "fix_crash": "Résoudre la fermeture automatique du jeu 🛑",
        },
        "vip_guide_btn": "Comment activer le Root (Guide + 2 Apps) ✅",
        "vip_paid_btn": "Activation du Root en privé sans problème (Payant) ✅",
        "vip_promo_btn": "Voulez-vous une pub ? 🤔",
        "vip_channel_btn": "Soutien pour votre chaîne ? 🤔",
    },
    "es": {
        "sub_required": "🔒 <b>Lo sentimos, primero debes suscribirte al canal para usar el bot:</b>",
        "sub_btn": "📢 Suscribirse al canal",
        "check_sub_btn": "✅ Ya me suscribí",
        "sub_ok": "Suscripción verificada con éxito ✅",
        "sub_fail": "❌ ¡Aún no te has suscrito! Únete al canal e inténtalo de nuevo.",
        "sub_alert": "¡Debes suscribirte al canal primero!",
        "ask_ff_code": f"🔐 <b>Debes ingresar el código.</b>\n\nContactar soporte: {ADMIN_USERNAME}",
        "wrong_ff_code": f"❌ <b>Código incorrecto.</b>\n\nContactar soporte: {ADMIN_USERNAME}",
        "ff_code_ok": "✅ <b>¡Código aceptado!</b>",
        "btn_get_code": "💬 Contactar soporte",
        "btn_download_sh": "📥 Descargar archivo (MediaFire)",
        "welcome": (
            "👑 <b>Bienvenido a la tienda MILANO VIP 🛑</b>\n\n"
            "✨ Esto no es un bot común, ¡es tu <b>plataforma todo en uno</b> para jugadores pro!\n\n"
            "🔥 <b>¿Por qué MILANO VIP?</b>\n"
            "• Disponible <b>24/7</b> sin interrupciones.\n"
            "• Los mejores archivos, códigos y servicios VIP exclusivos.\n"
            "• Soluciones rápidas y probadas para todos los problemas del teléfono y del juego.\n"
            "• Actualizado paso a paso para ofrecerte siempre lo mejor.\n\n"
            "👇 <i>Elige una categoría en el menú de abajo:</i>"
        ),
        "panel_card_no_vid": "🔵 <b>Archivos Panel .sh | Gratis ☑️</b>\n\n📥 Haz clic abajo para descargar:\n{url}",
        "panel_card_vid": "🔵 <b>Archivos Panel .sh | Gratis ☑️</b>\n\n🎥 Mira el video de arriba y luego haz clic abajo:\n{url}",
        "contact": f"\n\nContáctame en esta cuenta y envíame un mensaje, responderé lo antes posible ✅\nUsuario: {ADMIN_USERNAME}",
        "support_contact": f"\n\nContacta con esta cuenta de soporte para resolver tu problema lo antes posible ✅\nUsuario: {SUPPORT_USERNAME}",
        "payment": (
            "💰💳 <b>Métodos de pago disponibles en MILANO VIP</b>\n\n"
            "🇩🇿 <b>Para Argelia:</b>\n"
            "Aceptamos los siguientes métodos ⬇️\n"
            "• BaridiMob / CCP 💳\n"
            "• Recarga Flexy (Djezzy / Ooredoo) 📱\n\n"
            "🌍 <b>Para todos los demás países:</b>\n"
            "• Pago mediante <b>recarga de diamantes de Free Fire</b> ✅\n\n"
            f"📩 Para completar tu pago, contacta al Admin: {ADMIN_USERNAME}"
        ),
        "menu_ff_title": "🎮 <b>Archivos y Códigos de Free Fire</b>\n\nSelecciona un producto:",
        "menu_phone_title": "📱 <b>Soluciones de Teléfono y Juego</b>\n\nSelecciona tu problema:",
        "menu_vip_title": "✨👑 <b>Categoría VIP Exclusiva</b>\n\nSelecciona un servicio:",
        "menu_lang_title": "🌐 <b>Elige tu idioma:</b>",
        "btn_ff": "🎮 Archivos y Códigos Free Fire (VIP) 👑",
        "btn_phone": "📱 Soluciones Teléfono y Juego 🛠️",
        "btn_vip": "Categoría VIP Exclusiva ✨👑",
        "btn_payment": "Métodos de pago 💰💳",
        "btn_channel": "📢 Canal",
        "btn_admin": "💬 Admin",
        "btn_lang": "🌐 Idioma",
        "btn_back_main": "🏠 Menú Principal",
        "btn_back_ff": "🔙 Volver a Free Fire",
        "btn_back_phone": "🔙 Volver a Soluciones",
        "btn_back_vip": "🔙 Volver a VIP",
        "btn_back_cat": "🔙 Volver",
        "btn_chat_admin": "💬 Escribir al Admin",
        "btn_chat_support": "💬 Escribir al Soporte",
        "btn_pay_chat": "💬 Contactar para pagar",
        "btn_open_guide": "📖 Abrir guía y apps",
        "vip_paid_title": "<b>Activación de Root conmigo en privado sin problemas (De pago) ✅</b>",
        "ff_items": {
            "item_brute": "Archivo Brute (Sin Ban / Sin Blacklist) | De pago ✅",
            "item_drip": "Códigos Drip Client 🟣 | De pago ✅",
            "item_bato": "Códigos Bato Team 🟠 | De pago ✅",
            "item_aim": "Códigos Aim Hack 🔴 | De pago ✅",
            "item_panel": "Archivos Panel .sh 🔵 | Gratis ☑️",
            "item_maqaber": "Bot Maqaber 🔥☠️ | De pago ✅",
        },
        "phone_fixes": {
            "fix_root": "Solucionar fallo al instalar Root 🛑",
            "fix_hack": "Solucionar hack que no funciona 🛑",
            "fix_vpn": "Solucionar VPN que no funciona bien 🛑",
            "fix_crash": "Solucionar cierre automático del juego 🛑",
        },
        "vip_guide_btn": "Cómo activar Root (Guía + 2 Apps) ✅",
        "vip_paid_btn": "Activación de Root en privado sin problemas (De pago) ✅",
        "vip_promo_btn": "¿Quieres publicidad? 🤔",
        "vip_channel_btn": "¿Quieres apoyo para tu canal? 🤔",
    },
    "hi": {
        "sub_required": "🔒 <b>क्षमा करें, बॉट का उपयोग करने के लिए पहले चैनल को सब्सक्राइब करें:</b>",
        "sub_btn": "📢 चैनल सब्सक्राइब करें",
        "check_sub_btn": "✅ मैंने सब्सक्राइब कर लिया",
        "sub_ok": "सब्सक्रिप्शन सफलतापूर्वक सत्यापित हो गया ✅",
        "sub_fail": "❌ आपने अभी तक सब्सक्राइब नहीं किया है! चैनल से जुड़ें और फिर कोशिश करें।",
        "sub_alert": "आपको पहले चैनल सब्सक्राइब करना होगा!",
        "ask_ff_code": f"🔐 <b>आपको कोड दर्ज करना होगा।</b>\n\nसपोर्ट से संपर्क करें: {ADMIN_USERNAME}",
        "wrong_ff_code": f"❌ <b>गलत कोड।</b>\n\nसपोर्ट से संपर्क करें: {ADMIN_USERNAME}",
        "ff_code_ok": "✅ <b>कोड स्वीकार कर लिया गया!</b>",
        "btn_get_code": "💬 सपोर्ट से संपर्क करें",
        "btn_download_sh": "📥 फ़ाइल डाउनलोड करें (MediaFire)",
        "welcome": (
            "👑 <b>MILANO VIP स्टोर में आपका स्वागत है 🛑</b>\n\n"
            "✨ यह कोई साधारण बॉट नहीं है, बल्कि प्रो गेमिंग के लिए आपका <b>ऑल-इन-वन प्लेटफॉर्म</b> है!\n\n"
            "🔥 <b>MILANO VIP ही क्यों?</b>\n"
            "• आपकी सेवा के लिए <b>24/7</b> बिना रुके उपलब्ध।\n"
            "• सबसे बेहतरीन फाइलें, कोड और एक्सक्लूसिव VIP सेवाएँ।\n"
            "• फोन और गेम की सभी समस्याओं का तुरंत और आजमाया हुआ समाधान।\n"
            "• आपको हमेशा सर्वश्रेष्ठ देने के लिए लगातार अपडेट होता रहता है।\n\n"
            "👇 <i>नीचे दिए गए मेनू से अपनी श्रेणी चुनें:</i>"
        ),
        "panel_card_no_vid": "🔵 <b>Panel .sh फाइलें | फ्री ☑️</b>\n\n📥 डाउनलोड करने के लिए नीचे क्लिक करें:\n{url}",
        "panel_card_vid": "🔵 <b>Panel .sh फाइलें | फ्री ☑️</b>\n\n🎥 ऊपर वीडियो देखें और फिर नीचे क्लिक करें:\n{url}",
        "contact": f"\n\nइस अकाउंट पर मुझे मैसेज करें, आपको जल्द से जल्द जवाब मिलेगा ✅\nयूज़रनेम: {ADMIN_USERNAME}",
        "support_contact": f"\n\nअपनी समस्या हल करने के लिए इस सपोर्ट अकाउंट पर संपर्क करें ✅\nयूज़रनेम: {SUPPORT_USERNAME}",
        "payment": (
            "💰💳 <b>MILANO VIP में उपलब्ध भुगतान के तरीके</b>\n\n"
            "🇩🇿 <b>अल्जीरिया के लिए:</b>\n"
            "हम ये तरीके स्वीकार करते हैं ⬇️\n"
            "• BaridiMob / CCP 💳\n"
            "• मोबाइल फ्लेक्सी रिचार्ज (Djezzy / Ooredoo) 📱\n\n"
            "🌍 <b>अन्य सभी देशों के लिए:</b>\n"
            "• <b>Free Fire Diamonds Top-up</b> द्वारा भुगतान ✅\n\n"
            f"📩 भुगतान पूरा करने के लिए एडमिन से सीधे संपर्क करें: {ADMIN_USERNAME}"
        ),
        "menu_ff_title": "🎮 <b>फ्री फायर फाइल्स और कोड्स</b>\n\nएक उत्पाद चुनें:",
        "menu_phone_title": "📱 <b>फोन और गेम समस्या समाधान</b>\n\nअपनी समस्या चुनें:",
        "menu_vip_title": "✨👑 <b>VIP विशेष श्रेणी</b>\n\nएक सेवा चुनें:",
        "menu_lang_title": "🌐 <b>अपनी भाषा चुनें:</b>",
        "btn_ff": "🎮 फ्री फायर फाइल्स और कोड्स (VIP) 👑",
        "btn_phone": "📱 फोन और गेम समस्या समाधान 🛠️",
        "btn_vip": "VIP विशेष श्रेणी ✨👑",
        "btn_payment": "भुगतान के तरीके 💰💳",
        "btn_channel": "📢 चैनल",
        "btn_admin": "💬 एडमिन",
        "btn_lang": "🌐 भाषा",
        "btn_back_main": "🏠 मुख्य मेनू",
        "btn_back_ff": "🔙 फ्री फायर पर वापस",
        "btn_back_phone": "🔙 समाधान पर वापस",
        "btn_back_vip": "🔙 VIP पर वापस",
        "btn_back_cat": "🔙 वापस",
        "btn_chat_admin": "💬 एडमिन को सीधा मैसेज करें",
        "btn_chat_support": "💬 सपोर्ट को सीधा मैसेज करें",
        "btn_pay_chat": "💬 भुगतान के लिए संपर्क करें",
        "btn_open_guide": "📖 गाइड और ऐप्स खोलें",
        "vip_paid_title": "<b>बिना किसी समस्या के सीधे चैट से Root एक्टिवेशन (पेड) ✅</b>",
        "ff_items": {
            "item_brute": "Brute फाइल (No Ban / No Blacklist) | पेड ✅",
            "item_drip": "Drip Client कोड्स 🟣 | पेड ✅",
            "item_bato": "Bato Team कोड्स 🟠 | पेड ✅",
            "item_aim": "Aim Hack कोड्स 🔴 | पेड ✅",
            "item_panel": "Panel .sh फाइलें 🔵 | फ्री ☑️",
            "item_maqaber": "Maqaber बॉट 🔥☠️ | पेड ✅",
        },
        "phone_fixes": {
            "fix_root": "फोन में Root इंस्टॉल न होने की समस्या ठीक करें 🛑",
            "fix_hack": "फोन में हैक काम न करने की समस्या ठीक करें 🛑",
            "fix_vpn": "VPN सही से काम न करने की समस्या ठीक करें 🛑",
            "fix_crash": "गेम अपने आप बंद होने की समस्या ठीक करें 🛑",
        },
        "vip_guide_btn": "Root कैसे सक्रिय करें (गाइड + 2 ऐप्स) ✅",
        "vip_paid_btn": "सीधे चैट से Root एक्टिवेशन (पेड) ✅",
        "vip_promo_btn": "क्या आपको प्रमोशन चाहिए? 🤔",
        "vip_channel_btn": "क्या आपको चैनल सपोर्ट चाहिए? 🤔",
    },
}

EDITABLE_LABELS = {
    "welcome": "📝 رسالة الترحيب الرئيسية",
    "menu_payment": "💰 طرق الدفع",
    "item_brute": "زيت بروت",
    "item_drip": "اكواد دريب كلين",
    "item_bato": "اكواد باتو تيم",
    "item_aim": "اكواد ايم هاك",
    "item_panel": "ملفات بانل sh (مجاني)",
    "item_maqaber": "بوت مقابر",
    "fix_root": "حل عدم تثبيت روت",
    "fix_hack": "حل عدم اشتغال هكر",
    "fix_vpn": "حل عدم اشتغال VPN",
    "fix_crash": "حل خروج تلقائي",
    "vip_root_guide": "شرح الروت والتطبيقين",
    "vip_root_paid": "تفعيل الروت (مدفوع)",
    "vip_promo": "هل تريد اشهار",
    "vip_channel": "هل تريد دعم لقناتك",
}


def render_screen(chat_id: int, text: str, markup: InlineKeyboardMarkup, msg=None, key: str = ""):
    cfg = get_item_cfg(key) if key else {}
    video_id = cfg.get("video", "")
    photo_id = cfg.get("photo", "")

    if video_id:
        if msg:
            try:
                bot.delete_message(chat_id, msg.message_id)
            except Exception:
                pass
        bot.send_video(chat_id, video_id, caption=text[:1024], parse_mode="HTML", reply_markup=markup)
        return

    if photo_id:
        if msg:
            try:
                bot.delete_message(chat_id, msg.message_id)
            except Exception:
                pass
        bot.send_photo(chat_id, photo_id, caption=text[:1024], parse_mode="HTML", reply_markup=markup)
        return

    if msg and msg.content_type == "text":
        bot.edit_message_text(
            text,
            chat_id=chat_id,
            message_id=msg.message_id,
            parse_mode="HTML",
            reply_markup=markup,
            disable_web_page_preview=True,
        )
    else:
        if msg:
            try:
                bot.delete_message(chat_id, msg.message_id)
            except Exception:
                pass
        bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=markup, disable_web_page_preview=True)


# ═════════ بداية الإضافة: الأدوات المتقدمة للأدمن ═════════
M = sys.modules[__name__]
GROUPS = ("ff_items", "phone_fixes")
SPECIAL = {
    "menu_ff": "btn_ff",
    "menu_phone": "btn_phone",
    "menu_vip": "btn_vip",
    "menu_payment": "btn_payment",
    "vip_root_guide": "vip_guide_btn",
    "vip_root_paid": "vip_paid_btn",
    "vip_promo": "vip_promo_btn",
    "vip_channel": "vip_channel_btn",
}
VIP_IDS = ["vip_root_guide", "vip_root_paid", "vip_promo", "vip_channel"]
MAIN_IDS = ["menu_ff", "menu_phone", "menu_vip", "menu_payment"]
BUILTIN_CATS = ("ff", "phone", "vip")
ALL_TYPES = ["text", "photo", "video", "document", "audio", "voice", "sticker", "animation"]
ADV_DEFAULTS = {
    "banned": [], "admins": [], "hidden": [], "renames": {}, "order": {},
    "disabled": [], "docs": {}, "settings": {}, "maintenance": False,
}
esc = html.escape


def install(bot, bot_data, save_data, base_is_admin, TEXTS, render_screen):
    ORIG = copy.deepcopy(TEXTS)
    x_states = {}
    shown = {"contact": M.ADMIN_USERNAME, "support": M.SUPPORT_USERNAME}

    for k, v in ADV_DEFAULTS.items():
        bot_data.setdefault(k, copy.deepcopy(v))

    def is_adm(user):
        return base_is_admin(user) or user.id in bot_data["admins"]

    def find_cat(cid):
        return next((c for c in bot_data["custom_cats"] if c["id"] == cid), None)

    def find_item(iid):
        for cat_id, items in bot_data["cat_items"].items():
            for it in items:
                if it["id"] == iid:
                    return cat_id, it
        return None, None

    def kind_of(tid):
        if any(tid in ORIG["ar"][g] for g in GROUPS):
            return "g"
        if tid in SPECIAL:
            return "special"
        return "ccat" if tid.startswith("ccat_") else "citem"

    def group_of(tid):
        return next(g for g in GROUPS if tid in ORIG["ar"][g])

    def ordered(g):
        o = ORIG["ar"][g]
        order = [k for k in bot_data["order"].get(g, []) if k in o]
        return order + [k for k in o if k not in order]

    def label_of(tid):
        if tid in bot_data["renames"]:
            return bot_data["renames"][tid]
        o = ORIG["ar"]
        for g in GROUPS:
            if tid in o[g]:
                return o[g][tid]
        if tid in SPECIAL:
            return o[SPECIAL[tid]]
        if tid.startswith("ccat_"):
            c = find_cat(tid)
            return c["title"] if c else tid
        _, it = find_item(tid)
        return it["title"] if it else tid

    def sec_of(tid):
        kind = kind_of(tid)
        if kind == "g":
            return "ff" if group_of(tid) == "ff_items" else "phone"
        if tid in VIP_IDS:
            return "vip"
        if kind in ("special", "ccat"):
            return "main"
        cat_id, _ = find_item(tid)
        return cat_id or "main"

    def section_entries(sec):
        if sec == "ff":
            out = list(ordered("ff_items"))
        elif sec == "phone":
            out = list(ordered("phone_fixes"))
        elif sec == "vip":
            out = list(VIP_IDS)
        elif sec == "main":
            return MAIN_IDS + [c["id"] for c in bot_data["custom_cats"]]
        else:
            out = []
        return out + [i["id"] for i in bot_data["cat_items"].get(sec, [])]

    def sec_title(sec):
        if sec == "main":
            return "القائمة الرئيسية"
        if sec in BUILTIN_CATS:
            return label_of("menu_" + sec)
        c = find_cat(sec)
        return c["title"] if c else sec

    def apply_overrides():
        hidden = set(bot_data["hidden"])
        ren = bot_data["renames"]
        for lang, t in TEXTS.items():
            o = ORIG[lang]
            for g in GROUPS:
                new = {k: ren.get(k, o[g][k]) for k in ordered(g) if k not in hidden}
                t[g].clear()
                t[g].update(new)
            for tid, tk in SPECIAL.items():
                t[tk] = ren.get(tid, o[tk])

    def walk_replace(obj, old, new):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(v, str):
                    obj[k] = v.replace(old, new)
                else:
                    walk_replace(v, old, new)

    def set_user(which, name):
        uname, url = "@" + name, "https://t.me/" + name
        if which == "contact":
            walk_replace(TEXTS, shown["contact"], uname)
            shown["contact"] = uname
            M.ADMIN_URL = url
        elif which == "support":
            walk_replace(TEXTS, shown["support"], uname)
            shown["support"] = uname
            M.SUPPORT_URL = url
        elif which == "channel":
            M.CHANNEL_USERNAME = uname
            M.CHANNEL_URL = url
        bot_data["settings"][which] = name
        save_data(bot_data)

    def show(call, text, markup=None):
        try:
            bot.edit_message_text(text, call.message.chat.id, call.message.message_id,
                                  parse_mode="HTML", reply_markup=markup)
        except Exception:
            bot.send_message(call.message.chat.id, text, parse_mode="HTML", reply_markup=markup)

    def back_markup(cb):
        mk = InlineKeyboardMarkup()
        mk.add(Btn("❌ إلغاء", callback_data=cb))
        return mk

    apply_overrides()
    for which, name in list(bot_data["settings"].items()):
        try:
            set_user(which, name)
        except Exception:
            pass

    def render_with_docs(chat_id, text, markup, msg=None, key=""):
        render_screen(chat_id, text, markup, msg, key)
        if key:
            for d in bot_data["docs"].get(key, []):
                try:
                    if d["t"] == "audio":
                        bot.send_audio(chat_id, d["id"])
                    else:
                        bot.send_document(chat_id, d["id"])
                except Exception:
                    pass

    def blocked(user):
        if is_adm(user):
            return False
        return user.id in bot_data["banned"] or bot_data["maintenance"]

    @bot.message_handler(func=lambda m: blocked(m.from_user), content_types=ALL_TYPES)
    def _blocked_msg(m):
        if m.from_user.id in bot_data["banned"]:
            bot.send_message(m.chat.id, "⛔ تم حظرك من استخدام هذا البوت.")
        else:
            bot.send_message(m.chat.id, "🔧 البوت في صيانة مؤقتة، عد لاحقاً.")

    @bot.callback_query_handler(
        func=lambda c: blocked(c.from_user)
        or (c.data in bot_data["disabled"] and not is_adm(c.from_user)))
    def _blocked_cb(c):
        if c.from_user.id in bot_data["banned"]:
            msg = "⛔ تم حظرك من استخدام هذا البوت."
        elif bot_data["maintenance"]:
            msg = "🔧 البوت في صيانة مؤقتة."
        else:
            msg = "⏸️ هذا القسم متوقف مؤقتاً."
        bot.answer_callback_query(c.id, msg, show_alert=True)

    def home(call):
        mt = "🔧 الصيانة: " + ("مفعّلة ✅" if bot_data["maintenance"] else "متوقفة ❌")
        mk = InlineKeyboardMarkup(row_width=1)
        mk.add(
            Btn("👥 المستخدمون والحظر", callback_data="x_users"),
            Btn("👮 الأدمنز", callback_data="x_admins"),
            Btn("🔘 إدارة الأزرار", callback_data="x_bsec_home"),
            Btn("⏯️ إيقاف / تفعيل الأقسام", callback_data="x_tog"),
            Btn("⚙️ اليوزرات والروابط", callback_data="x_set"),
            Btn("🖼️ صورة البداية", callback_data="x_start"),
            Btn("📢 إذاعة (أي نوع)", callback_data="x_ask|bc"),
            Btn("💾 نسخة احتياطية", callback_data="x_backup"),
            Btn(mt, callback_data="x_maint"),
            Btn("📊 إحصائيات", callback_data="x_stats"),
            Btn("🔙 لوحة الأدمن", callback_data="adm_home"),
        )
        show(call, "🛠️ <b>الأدوات المتقدمة - MILANO VIP</b>", mk)

    def item_screen(call, tid):
        kind, hidden = kind_of(tid), tid in bot_data["hidden"]
        mk = InlineKeyboardMarkup(row_width=2)
        mk.add(Btn("✏️ تغيير الاسم", callback_data=f"x_ren|{tid}"))
        if kind in ("g", "special") and tid in bot_data["renames"]:
            mk.add(Btn("↩️ الاسم الأصلي", callback_data=f"x_unren|{tid}"))
        if kind == "g":
            mk.add(Btn("👁️ إظهار" if hidden else "🙈 إخفاء", callback_data=f"x_hide|{tid}"))
        if kind in ("g", "citem"):
            mk.row(Btn("⬆️ أعلى", callback_data=f"x_mv|{tid}|-1"),
                   Btn("⬇️ أسفل", callback_data=f"x_mv|{tid}|1"))
        mk.add(Btn("🔙 رجوع", callback_data=f"x_bsec|{sec_of(tid)}"))
        status = "🙈 مخفي" if hidden else "👁️ ظاهر"
        show(call, f"🔘 <b>{esc(label_of(tid))}</b>\n\nالحالة: {status}", mk)

    def move(tid, d):
        kind = kind_of(tid)
        if kind == "g":
            g = group_of(tid)
            order = ordered(g)
            i = order.index(tid)
            j = i + d
            if 0 <= j < len(order):
                order[i], order[j] = order[j], order[i]
                bot_data["order"][g] = order
                apply_overrides()
        elif kind == "citem":
            cat_id, _ = find_item(tid)
            lst = bot_data["cat_items"][cat_id]
            i = next(n for n, x in enumerate(lst) if x["id"] == tid)
            j = i + d
            if 0 <= j < len(lst):
                lst[i], lst[j] = lst[j], lst[i]
        save_data(bot_data)

    ASK = {
        "ban": ("🚫 أرسل ID المستخدم المراد حظره:", "x_users"),
        "unban": ("✅ أرسل ID المستخدم لفك الحظر:", "x_users"),
        "addadm": ("👮 أرسل ID الأدمن الجديد:", "x_admins"),
        "deladm": ("🗑️ أرسل ID الأدمن المراد حذفه:", "x_admins"),
        "bc": ("📢 أرسل الآن الرسالة (نص / صورة / فيديو / ملف) لإذاعتها لكل المستخدمين:", "x_home"),
        "restore": ("📥 أرسل ملف النسخة الاحتياطية (bot_data.json):", "x_backup"),
        "startimg": ("🖼️ أرسل صورة البداية الجديدة:", "x_start"),
    }

    @bot.callback_query_handler(func=lambda c: (c.data or "").startswith("x_"))
    def x_callbacks(call):
        if not is_adm(call.from_user):
            bot.answer_callback_query(call.id, "⛔ للأدمن فقط", show_alert=True)
            return
        bot.answer_callback_query(call.id)
        uid = call.from_user.id
        x_states.pop(uid, None)
        parts = call.data.split("|")
        cmd = parts[0]
        arg = parts[1] if len(parts) > 1 else ""
        chat = call.message.chat.id

        if cmd == "x_home":
            home(call)

        elif cmd == "x_ask" and arg in ASK:
            x_states[uid] = {"action": arg}
            show(call, ASK[arg][0], back_markup(ASK[arg][1]))

        elif cmd == "x_users":
            mk = InlineKeyboardMarkup(row_width=1)
            mk.add(
                Btn("🚫 حظر مستخدم", callback_data="x_ask|ban"),
                Btn("✅ فك حظر", callback_data="x_ask|unban"),
                Btn("📃 قائمة المحظورين", callback_data="x_banned"),
                Btn("📤 تصدير كل الـ IDs", callback_data="x_export"),
                Btn("🔙 رجوع", callback_data="x_home"),
            )
            show(call, f"👥 المستخدمون: <b>{len(bot_data['users'])}</b>\n🚫 المحظورون: <b>{len(bot_data['banned'])}</b>", mk)

        elif cmd == "x_banned":
            ids = bot_data["banned"][:50]
            txt = "🚫 <b>المحظورون:</b>\n\n" + ("\n".join(f"<code>{i}</code>" for i in ids) or "لا أحد")
            show(call, txt, back_markup("x_users"))

        elif cmd == "x_export":
            f = io.BytesIO("\n".join(map(str, bot_data["users"])).encode())
            f.name = "users.txt"
            bot.send_document(chat, f)

        elif cmd == "x_admins":
            extra = bot_data["admins"]
            txt = (f"👮 <b>الأدمن الأساسي:</b> {esc(M.ADMIN_USERNAME)}\n\n<b>أدمنز إضافيون:</b>\n"
                   + ("\n".join(f"<code>{i}</code>" for i in extra) or "لا أحد"))
            mk = InlineKeyboardMarkup(row_width=1)
            mk.add(Btn("➕ إضافة أدمن", callback_data="x_ask|addadm"),
                   Btn("➖ حذف أدمن", callback_data="x_ask|deladm"),
                   Btn("🔙 رجوع", callback_data="x_home"))
            show(call, txt, mk)

        elif cmd == "x_bsec_home":
            mk = InlineKeyboardMarkup(row_width=1)
            for sec in ["main", "ff", "phone", "vip"] + [c["id"] for c in bot_data["custom_cats"]]:
                mk.add(Btn(f"📂 {sec_title(sec)}", callback_data=f"x_bsec|{sec}"))
            mk.add(Btn("🔙 رجوع", callback_data="x_home"))
            show(call, "🔘 <b>اختر القسم لإدارة أزراره:</b>", mk)

        elif cmd == "x_bsec":
            mk = InlineKeyboardMarkup(row_width=1)
            for tid in section_entries(arg):
                mark = "🙈 " if tid in bot_data["hidden"] else ""
                mk.add(Btn(f"{mark}{label_of(tid)}"[:60], callback_data=f"x_bi|{tid}"))
            mk.add(Btn("🔙 رجوع", callback_data="x_bsec_home"))
            show(call, f"🔘 <b>{esc(sec_title(arg))}</b>\n\nاختر زراً:", mk)

        elif cmd == "x_bi":
            item_screen(call, arg)

        elif cmd == "x_ren":
            x_states[uid] = {"action": "rename", "key": arg}
            show(call, f"✏️ أرسل الاسم الجديد للزر:\n<b>{esc(label_of(arg))}</b>\n\n"
                       "(الاسم الجديد يظهر بكل اللغات)", back_markup(f"x_bi|{arg}"))

        elif cmd == "x_unren":
            bot_data["renames"].pop(arg, None)
            save_data(bot_data)
            apply_overrides()
            item_screen(call, arg)

        elif cmd == "x_hide":
            if arg in bot_data["hidden"]:
                bot_data["hidden"].remove(arg)
            else:
                bot_data["hidden"].append(arg)
            save_data(bot_data)
            apply_overrides()
            item_screen(call, arg)

        elif cmd == "x_mv":
            move(arg, int(parts[2]))
            item_screen(call, arg)

        elif cmd == "x_tog":
            mk = InlineKeyboardMarkup(row_width=1)
            for sid in MAIN_IDS + [c["id"] for c in bot_data["custom_cats"]]:
                st = "⏸️" if sid in bot_data["disabled"] else "✅"
                mk.add(Btn(f"{st} {label_of(sid)}"[:60], callback_data=f"x_togi|{sid}"))
            mk.add(Btn("🔙 رجوع", callback_data="x_home"))
            show(call, "⏯️ <b>اضغط على قسم لإيقافه أو تفعيله:</b>\n(✅ شغال  |  ⏸️ متوقف)", mk)

        elif cmd == "x_togi":
            if arg in bot_data["disabled"]:
                bot_data["disabled"].remove(arg)
            else:
                bot_data["disabled"].append(arg)
            save_data(bot_data)
            call.data = "x_tog"
            x_callbacks_refresh(call)

        elif cmd == "x_set":
            mk = InlineKeyboardMarkup(row_width=1)
            mk.add(Btn("💬 يوزر الإدارة (التواصل)", callback_data="x_setv|contact"),
                   Btn("🛟 يوزر الدعم الفني", callback_data="x_setv|support"),
                   Btn("📢 قناة الاشتراك", callback_data="x_setv|channel"),
                   Btn("🔙 رجوع", callback_data="x_home"))
            txt = (f"⚙️ <b>الإعدادات الحالية:</b>\n\n💬 الإدارة: {esc(shown['contact'])}\n"
                   f"🛟 الدعم: {esc(shown['support'])}\n📢 القناة: {esc(M.CHANNEL_USERNAME)}\n\n"
                   "⚠️ للقناة: لازم يكون البوت أدمن فيها ليتحقق من الاشتراك.")
            show(call, txt, mk)

        elif cmd == "x_setv":
            x_states[uid] = {"action": "setuser", "key": arg}
            show(call, "أرسل اليوزر الجديد (مثال: @username):", back_markup("x_set"))

        elif cmd == "x_start":
            mk = InlineKeyboardMarkup(row_width=1)
            mk.add(Btn("🖼️ تغيير الصورة", callback_data="x_ask|startimg"),
                   Btn("🗑️ حذف الصورة", callback_data="x_startdel"),
                   Btn("🔙 رجوع", callback_data="x_home"))
            show(call, "🖼️ <b>صورة البداية</b> (تظهر قبل رسالة الترحيب)", mk)

        elif cmd == "x_startdel":
            try:
                os.remove(M.START_IMAGE)
            except FileNotFoundError:
                pass
            bot.send_message(chat, "🗑️ تم حذف صورة البداية.")

        elif cmd == "x_backup":
            mk = InlineKeyboardMarkup(row_width=1)
            mk.add(Btn("📤 تنزيل نسخة احتياطية", callback_data="x_bkdl"),
                   Btn("📥 استرجاع من ملف", callback_data="x_ask|restore"),
                   Btn("🔙 رجوع", callback_data="x_home"))
            show(call, "💾 <b>النسخ الاحتياطي</b>", mk)

        elif cmd == "x_bkdl":
            f = io.BytesIO(json.dumps(bot_data, ensure_ascii=False, indent=2).encode("utf-8"))
            f.name = "bot_data_backup.json"
            bot.send_document(chat, f)

        elif cmd == "x_maint":
            bot_data["maintenance"] = not bot_data["maintenance"]
            save_data(bot_data)
            home(call)

        elif cmd == "x_stats":
            txt = (f"📊 <b>إحصائيات:</b>\n\n👥 المستخدمون: <b>{len(bot_data['users'])}</b>\n"
                   f"🚫 المحظورون: <b>{len(bot_data['banned'])}</b>\n"
                   f"👮 أدمنز إضافيون: <b>{len(bot_data['admins'])}</b>\n"
                   f"📁 أقسام مضافة: <b>{len(bot_data['custom_cats'])}</b>\n"
                   f"🙈 أزرار مخفية: <b>{len(bot_data['hidden'])}</b>\n"
                   f"⏸️ أقسام متوقفة: <b>{len(bot_data['disabled'])}</b>\n"
                   f"🔧 الصيانة: <b>{'مفعّلة' if bot_data['maintenance'] else 'متوقفة'}</b>")
            show(call, txt, back_markup("x_home"))

        elif cmd == "x_docs":
            n = len(bot_data["docs"].get(arg, []))
            mk = InlineKeyboardMarkup(row_width=1)
            mk.add(Btn("➕ إضافة ملف", callback_data=f"x_dadd|{arg}"),
                   Btn("🗑️ حذف كل الملفات", callback_data=f"x_dclr|{arg}"),
                   Btn("🔙 رجوع", callback_data=f"admedit_{arg}"))
            show(call, f"📎 <b>ملفات: {esc(label_of(arg))}</b>\n\nعدد الملفات المرفقة: <b>{n}</b>", mk)

        elif cmd == "x_dadd":
            x_states[uid] = {"action": "adddoc", "key": arg}
            show(call, "📎 أرسل الملف (كـ Document أو Audio). يمكنك إرسال عدة ملفات.",
                 back_markup(f"x_docs|{arg}"))

        elif cmd == "x_dclr":
            bot_data["docs"].pop(arg, None)
            save_data(bot_data)
            call.data = f"x_docs|{arg}"
            x_callbacks_refresh(call)

    def x_callbacks_refresh(call):
        call.answered = True
        x_callbacks(call)

    def is_x_input(m):
        uid = m.from_user.id
        if uid not in x_states or not is_adm(m.from_user):
            return False
        if m.content_type == "text" and (m.text or "").startswith("/"):
            x_states.pop(uid, None)
            return False
        return True

    @bot.message_handler(func=is_x_input, content_types=ALL_TYPES)
    def x_input(m):
        uid = m.from_user.id
        st = x_states[uid]
        act, key = st["action"], st.get("key", "")
        ct = m.content_type
        text = (m.text or "").strip() if ct == "text" else ""

        if act in ("ban", "unban", "addadm", "deladm"):
            try:
                target = int(text)
            except ValueError:
                bot.reply_to(m, "❌ أرسل رقم ID صحيح (أرقام فقط).")
                return
            if act == "ban" and (target == uid or target in bot_data["admins"]):
                bot.reply_to(m, "❌ لا يمكن حظر أدمن.")
                return
            x_states.pop(uid, None)
            name = "banned" if act in ("ban", "unban") else "admins"
            lst = bot_data[name]
            if act in ("ban", "addadm"):
                if target not in lst:
                    lst.append(target)
            elif target in lst:
                lst.remove(target)
            save_data(bot_data)
            bot.reply_to(m, "✅ تم.")

        elif act == "rename":
            if not text:
                bot.reply_to(m, "❌ أرسل نصاً صالحاً.")
                return
            x_states.pop(uid, None)
            kind = kind_of(key)
            if kind in ("g", "special"):
                bot_data["renames"][key] = text[:60]
                apply_overrides()
            elif kind == "ccat":
                c = find_cat(key)
                if c:
                    c["title"] = text[:60]
            else:
                _, it = find_item(key)
                if it:
                    it["title"] = text[:60]
            save_data(bot_data)
            bot.reply_to(m, f"✅ تم تغيير الاسم إلى: {esc(text[:60])}", parse_mode="HTML")

        elif act == "setuser":
            name = text.replace("https://t.me/", "").replace("http://t.me/", "").lstrip("@").strip("/ ")
            if not re.fullmatch(r"[A-Za-z0-9_]{4,32}", name):
                bot.reply_to(m, "❌ يوزر غير صالح. مثال: @username")
                return
            x_states.pop(uid, None)
            set_user(key, name)
            bot.reply_to(m, f"✅ تم التحديث إلى @{name}")

        elif act == "bc":
            x_states.pop(uid, None)
            ok = bad = 0
            for u in list(bot_data["users"]):
                if u in bot_data["banned"]:
                    continue
                try:
                    bot.copy_message(u, m.chat.id, m.message_id)
                    ok += 1
                except Exception:
                    bad += 1
                time.sleep(0.05)
            bot.reply_to(m, f"📢 أُرسلت إلى {ok} مستخدم، وفشلت مع {bad}.")

        elif act == "adddoc":
            if ct == "document":
                d = {"t": "document", "id": m.document.file_id}
            elif ct == "audio":
                d = {"t": "audio", "id": m.audio.file_id}
            else:
                bot.reply_to(m, "❌ أرسل ملفاً (Document أو Audio).")
                return
            bot_data["docs"].setdefault(key, []).append(d)
            save_data(bot_data)
            mk = InlineKeyboardMarkup()
            mk.add(Btn("✅ انتهيت", callback_data=f"x_docs|{key}"))
            bot.reply_to(m, f"✅ حُفظ. عدد الملفات: {len(bot_data['docs'][key])}\nأرسل ملفاً آخر أو اضغط انتهيت.",
                         reply_markup=mk)

        elif act == "restore":
            if ct != "document":
                bot.reply_to(m, "❌ أرسل ملف JSON.")
                return
            try:
                raw = bot.download_file(bot.get_file(m.document.file_id).file_path)
                new = json.loads(raw.decode("utf-8"))
                assert isinstance(new, dict)
            except Exception:
                bot.reply_to(m, "❌ الملف غير صالح.")
                return
            x_states.pop(uid, None)
            with open("bot_data.before_restore.json", "w", encoding="utf-8") as f:
                json.dump(bot_data, f, ensure_ascii=False, indent=2)
            bot_data.clear()
            bot_data.update(new)
            for k, v in M.DEFAULT_DATA.items():
                bot_data.setdefault(k, copy.deepcopy(v))
            for k, v in ADV_DEFAULTS.items():
                bot_data.setdefault(k, copy.deepcopy(v))
            save_data(bot_data)
            apply_overrides()
            bot.reply_to(m, "✅ تم الاسترجاع. (نسخة الحالة السابقة محفوظة في bot_data.before_restore.json)")

        elif act == "startimg":
            if ct != "photo":
                bot.reply_to(m, "❌ أرسل صورة.")
                return
            x_states.pop(uid, None)
            raw = bot.download_file(bot.get_file(m.photo[-1].file_id).file_path)
            with open(M.START_IMAGE, "wb") as f:
                f.write(raw)
            bot.reply_to(m, "✅ تم تغيير صورة البداية.")

    return render_with_docs


render_screen = install(bot, bot_data, save_data, is_admin, TEXTS, render_screen)
# ═════════ نهاية الإضافة ═════════


def is_subscribed(user_id: int) -> bool:
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception:
        return False


def subscription_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(t["sub_btn"], url=CHANNEL_URL))
    markup.add(InlineKeyboardButton(t["check_sub_btn"], callback_data="check_sub"))
    return markup


def main_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton(t["btn_ff"], callback_data="menu_ff"),
        InlineKeyboardButton(t["btn_phone"], callback_data="menu_phone"),
        InlineKeyboardButton(t["btn_vip"], callback_data="menu_vip"),
        InlineKeyboardButton(t["btn_payment"], callback_data="menu_payment"),
    )
    for cat in bot_data["custom_cats"]:
        markup.add(InlineKeyboardButton(cat["title"], callback_data=cat["id"]))
    markup.row(
        InlineKeyboardButton(t["btn_channel"], url=CHANNEL_URL),
        InlineKeyboardButton(t["btn_admin"], url=ADMIN_URL),
        InlineKeyboardButton(t["btn_lang"], callback_data="menu_lang"),
    )
    return markup


def lang_menu_keyboard(lang: str = "ar", show_back: bool = True) -> InlineKeyboardMarkup:
    prefix = "set_lang_" if show_back else "init_lang_"
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("🇺🇸 إنجليزي", callback_data=f"{prefix}en"),
        InlineKeyboardButton("🇩🇿 جزائري", callback_data=f"{prefix}dz"),
        InlineKeyboardButton("🇸🇦 عربية فصحى", callback_data=f"{prefix}ar"),
        InlineKeyboardButton("🇫🇷 فرنسية", callback_data=f"{prefix}fr"),
        InlineKeyboardButton("🇪🇸 إسبانية", callback_data=f"{prefix}es"),
        InlineKeyboardButton("🇮🇳 هندي", callback_data=f"{prefix}hi"),
    )
    if show_back:
        markup.add(InlineKeyboardButton(TEXTS[lang]["btn_back_main"], callback_data="back_main"))
    return markup


def ff_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    for key, label in t["ff_items"].items():
        markup.add(InlineKeyboardButton(label, callback_data=key))
    for it in bot_data["cat_items"].get("ff", []):
        markup.add(InlineKeyboardButton(it["title"], callback_data=it["id"]))
    markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
    return markup


def phone_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    for key, label in t["phone_fixes"].items():
        markup.add(InlineKeyboardButton(label, callback_data=key))
    for it in bot_data["cat_items"].get("phone", []):
        markup.add(InlineKeyboardButton(it["title"], callback_data=it["id"]))
    markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
    return markup


def vip_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton(t["vip_guide_btn"], callback_data="vip_root_guide"),
        InlineKeyboardButton(t["vip_paid_btn"], callback_data="vip_root_paid"),
        InlineKeyboardButton(t["vip_promo_btn"], callback_data="vip_promo"),
        InlineKeyboardButton(t["vip_channel_btn"], callback_data="vip_channel"),
    )
    for it in bot_data["cat_items"].get("vip", []):
        markup.add(InlineKeyboardButton(it["title"], callback_data=it["id"]))
    markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
    return markup


def admin_panel_keyboard() -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🛠️ الأدوات المتقدمة", callback_data="x_home"),
        InlineKeyboardButton("🔑 تغيير كود زيت فري فاير", callback_data="adm_set_code"),
        InlineKeyboardButton("📝 تعديل رسالة الترحيب", callback_data="admedit_welcome"),
        InlineKeyboardButton("🎮 تعديل قسم زيت فري فاير", callback_data="admcat_ff"),
        InlineKeyboardButton("📱 تعديل قسم مشاكل الهاتف", callback_data="admcat_phone"),
        InlineKeyboardButton("✨ تعديل التصنيف المتميز", callback_data="admcat_vip"),
        InlineKeyboardButton("💰 تعديل طرق الدفع", callback_data="admedit_menu_payment"),
    )
    for cat in bot_data["custom_cats"]:
        lock = "🔐 " if cat.get("code") else "📁 "
        markup.add(InlineKeyboardButton(f"{lock}{cat['title']}", callback_data=f"admcat_{cat['id']}"))
    markup.add(
        InlineKeyboardButton("➕ إضافة قسم جديد في القائمة الرئيسية", callback_data="adm_add_cat"),
        InlineKeyboardButton("📢 إذاعة رسالة لكل المستخدمين", callback_data="adm_broadcast"),
        InlineKeyboardButton("📊 إحصائيات البوت", callback_data="adm_stats"),
    )
    return markup


def admin_item_options_keyboard(key: str) -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("✏️ تعديل النص / الشرح", callback_data=f"admact_text|{key}"),
        InlineKeyboardButton("🖼️ إضافة / تغيير صورة", callback_data=f"admact_photo|{key}"),
        InlineKeyboardButton("🎥 إضافة / تغيير فيديو", callback_data=f"admact_video|{key}"),
        InlineKeyboardButton("🔗 إضافة / تغيير رابط الزر", callback_data=f"admact_url|{key}"),
        InlineKeyboardButton("📎 إرفاق ملفات (Document / Audio)", callback_data=f"x_docs|{key}"),
        InlineKeyboardButton("🗑️ حذف الصورة والفيديو", callback_data=f"admact_clearmedia|{key}"),
        InlineKeyboardButton("🔄 استرجاع النص الافتراضي", callback_data=f"admact_cleartext|{key}"),
    )
    cat_id, _ = find_custom_item(key)
    if cat_id:
        markup.add(InlineKeyboardButton("❌ حذف هذا الزر نهائياً", callback_data=f"admact_delitem|{key}"))
    markup.add(InlineKeyboardButton("🔙 رجوع للوحة الأدمن", callback_data="adm_home"))
    return markup


def get_ff_item_data(lang: str, item_key: str):
    t = TEXTS[lang]
    cfg = get_item_cfg(item_key)
    markup = InlineKeyboardMarkup(row_width=1)

    if item_key == "item_panel":
        url = cfg.get("url") or bot_data["panel_sh_url"]
        if cfg.get("text"):
            text = cfg["text"]
        else:
            template = t["panel_card_vid"] if cfg.get("video") else t["panel_card_no_vid"]
            text = template.format(url=url)
        markup.add(
            InlineKeyboardButton(t["btn_download_sh"], url=url),
            InlineKeyboardButton(t["btn_back_ff"], callback_data="menu_ff"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        return text, markup

    text = cfg.get("text") or (f"<b>{t['ff_items'][item_key]}</b>" + t["contact"])
    if cfg.get("url"):
        markup.add(InlineKeyboardButton("🔗 فتح الرابط", url=cfg["url"]))
    markup.add(
        InlineKeyboardButton(t["btn_chat_admin"], url=ADMIN_URL),
        InlineKeyboardButton(t["btn_back_ff"], callback_data="menu_ff"),
        InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
    )
    return text, markup


def get_custom_item_data(lang: str, item_id: str):
    t = TEXTS[lang]
    cat_id, it = find_custom_item(item_id)
    cfg = get_item_cfg(item_id)
    text = cfg.get("text") or (f"<b>{it['title']}</b>" + t["contact"])
    markup = InlineKeyboardMarkup(row_width=1)
    if cfg.get("url"):
        markup.add(InlineKeyboardButton("🔗 فتح الرابط", url=cfg["url"]))
    markup.add(InlineKeyboardButton(t["btn_chat_admin"], url=ADMIN_URL))
    back_cb = f"menu_{cat_id}" if cat_id in ("ff", "phone", "vip") else cat_id
    markup.add(InlineKeyboardButton(t["btn_back_cat"], callback_data=back_cb))
    markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
    return text, markup


def ff_code_prompt_markup(lang: str, back_cb: str = "menu_ff") -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton(t["btn_get_code"], url=ADMIN_URL),
        InlineKeyboardButton(t["btn_back_cat"], callback_data=back_cb),
        InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
    )
    return markup


def send_initial_language_menu(chat_id: int):
    bot.send_message(
        chat_id,
        "🌐 <b>اختر لغتك / Choose your language:</b>",
        parse_mode="HTML",
        reply_markup=lang_menu_keyboard(show_back=False),
    )


def send_welcome(chat_id: int, user_id: int):
    lang = get_lang(user_id)
    cfg = get_item_cfg("welcome")
    text = cfg.get("text") or TEXTS[lang]["welcome"]

    if cfg.get("video"):
        bot.send_video(chat_id, cfg["video"], caption=text[:1024], parse_mode="HTML", reply_markup=main_menu_keyboard(lang))
        return
    if cfg.get("photo"):
        bot.send_photo(chat_id, cfg["photo"], caption=text[:1024], parse_mode="HTML", reply_markup=main_menu_keyboard(lang))
        return

    try:
        with open(START_IMAGE, "rb") as photo:
            bot.send_photo(chat_id, photo)
    except FileNotFoundError:
        pass

    bot.send_message(chat_id, text, parse_mode="HTML", reply_markup=main_menu_keyboard(lang))


@bot.message_handler(commands=["admin"])
def handle_admin(message):
    if not is_admin(message.from_user):
        return
    admin_states.pop(message.from_user.id, None)
    bot.send_message(
        message.chat.id,
        "⚙️ <b>لوحة تحكم الأدمن - MILANO VIP</b>\n\nاختر القسم أو الإعداد الذي تريد تعديله:",
        parse_mode="HTML",
        reply_markup=admin_panel_keyboard(),
    )


@bot.message_handler(commands=["start"])
def handle_start(message):
    user_id = message.from_user.id
    register_user(user_id)
    waiting_for_ff_code.pop(user_id, None)
    waiting_for_cat_code.pop(user_id, None)
    admin_states.pop(user_id, None)
    lang = get_lang(user_id)

    if not is_subscribed(user_id):
        bot.send_message(
            message.chat.id,
            TEXTS[lang]["sub_required"],
            parse_mode="HTML",
            reply_markup=subscription_keyboard(lang),
        )
        return

    send_initial_language_menu(message.chat.id)


@bot.message_handler(content_types=["video", "photo"])
def handle_admin_media(message):
    if not is_admin(message.from_user):
        return

    user_id = message.from_user.id
    state = admin_states.get(user_id)

    if state and state["action"] == "video" and message.video:
        admin_states.pop(user_id, None)
        set_item_field(state["key"], "video", message.video.file_id)
        bot.reply_to(message, f"✅ تم حفظ الفيديو لقسم <b>{get_item_label(state['key'])}</b> بنجاح!", parse_mode="HTML")
        return

    if state and state["action"] == "photo" and message.photo:
        admin_states.pop(user_id, None)
        set_item_field(state["key"], "photo", message.photo[-1].file_id)
        bot.reply_to(message, f"✅ تم حفظ الصورة لقسم <b>{get_item_label(state['key'])}</b> بنجاح!", parse_mode="HTML")
        return

    if message.video:
        bot.reply_to(message, f"🎥 <b>File ID:</b>\n<code>{message.video.file_id}</code>", parse_mode="HTML")
    elif message.photo:
        bot.reply_to(message, f"🖼️ <b>File ID:</b>\n<code>{message.photo[-1].file_id}</code>", parse_mode="HTML")


@bot.message_handler(func=lambda message: is_admin(message.from_user) and message.from_user.id in admin_states)
def handle_admin_text_input(message):
    user_id = message.from_user.id
    state = admin_states.pop(user_id)
    action = state["action"]
    key = state["key"]
    text = (message.text or "").strip()

    if not text:
        bot.reply_to(message, "❌ أرسل نصاً صالحاً.")
        return

    if action == "set_code":
        bot_data["ff_code"] = text
        ff_unlocked_users.clear()
        save_data(bot_data)
        bot.reply_to(message, f"✅ تم تغيير كود زيت فري فاير إلى: <code>{text}</code>", parse_mode="HTML")
    elif action == "cat_code":
        cat = find_custom_cat(key)
        if cat:
            cat["code"] = text
            custom_unlocked.pop(key, None)
            save_data(bot_data)
            bot.reply_to(message, f"✅ تم وضع الكود <code>{text}</code> لقسم <b>{cat['title']}</b>!", parse_mode="HTML")
    elif action == "add_cat":
        cat_id = f"ccat_{int(time.time() * 1000)}"
        bot_data["custom_cats"].append({"id": cat_id, "title": text, "code": ""})
        save_data(bot_data)
        bot.reply_to(message, f"✅ تم إضافة القسم الجديد <b>{text}</b> في القائمة الرئيسية!", parse_mode="HTML")
    elif action == "add_item":
        item_id = f"citem_{int(time.time() * 1000)}"
        bot_data["cat_items"].setdefault(key, []).append({"id": item_id, "title": text})
        save_data(bot_data)
        bot.send_message(
            message.chat.id,
            f"✅ تم إضافة الزر <b>{text}</b>! يمكنك الآن تعبئته بالنص والصورة والفيديو والرابط:",
            parse_mode="HTML",
            reply_markup=admin_item_options_keyboard(item_id),
        )
    elif action == "text":
        set_item_field(key, "text", text)
        bot.reply_to(message, f"✅ تم تحديث نص <b>{get_item_label(key)}</b> بنجاح!", parse_mode="HTML")
    elif action == "url":
        set_item_field(key, "url", text)
        bot.reply_to(message, f"✅ تم تحديث رابط <b>{get_item_label(key)}</b> بنجاح!", parse_mode="HTML")
    elif action == "broadcast":
        sent = 0
        for uid in bot_data["users"]:
            try:
                bot.send_message(uid, text)
                sent += 1
            except Exception:
                pass
        bot.reply_to(message, f"📢 تم إرسال الرسالة إلى <b>{sent}</b> مستخدم.", parse_mode="HTML")


@bot.message_handler(func=lambda message: message.from_user.id in waiting_for_ff_code)
def handle_ff_code_input(message):
    user_id = message.from_user.id
    lang = get_lang(user_id)
    t = TEXTS[lang]

    if message.text and message.text.strip() == bot_data["ff_code"]:
        item_key = waiting_for_ff_code.pop(user_id)
        ff_unlocked_users.add(user_id)
        bot.send_message(message.chat.id, t["ff_code_ok"], parse_mode="HTML")
        if item_key.startswith("citem_"):
            text, markup = get_custom_item_data(lang, item_key)
        else:
            text, markup = get_ff_item_data(lang, item_key)
        render_screen(message.chat.id, text, markup, key=item_key)
    else:
        bot.send_message(
            message.chat.id,
            t["wrong_ff_code"],
            parse_mode="HTML",
            reply_markup=ff_code_prompt_markup(lang),
        )


@bot.message_handler(func=lambda message: message.from_user.id in waiting_for_cat_code)
def handle_custom_cat_code_input(message):
    user_id = message.from_user.id
    lang = get_lang(user_id)
    t = TEXTS[lang]
    info = waiting_for_cat_code[user_id]
    cat = find_custom_cat(info["cat_id"])

    if cat and message.text and message.text.strip() == cat.get("code"):
        waiting_for_cat_code.pop(user_id)
        custom_unlocked.setdefault(cat["id"], set()).add(user_id)
        bot.send_message(message.chat.id, t["ff_code_ok"], parse_mode="HTML")
        text, markup = get_custom_item_data(lang, info["item_id"])
        render_screen(message.chat.id, text, markup, key=info["item_id"])
    else:
        bot.send_message(
            message.chat.id,
            t["wrong_ff_code"],
            parse_mode="HTML",
            reply_markup=ff_code_prompt_markup(lang, back_cb=info["cat_id"]),
        )


@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user_id = call.from_user.id
    register_user(user_id)
    lang = get_lang(user_id)
    t = TEXTS[lang]

    # لوحة الأدمن
    if call.data.startswith(("adm_", "admcat_", "admedit_", "admact_", "admadd_", "admdelcat_", "admcatcode_", "admcatnocode_")):
        if not is_admin(call.from_user):
            bot.answer_callback_query(call.id, "⛔ للأدمن فقط", show_alert=True)
            return

        if call.data == "adm_home":
            admin_states.pop(user_id, None)
            bot.edit_message_text(
                "⚙️ <b>لوحة تحكم الأدمن - MILANO VIP</b>\n\nاختر القسم أو الإعداد الذي تريد تعديله:",
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                parse_mode="HTML",
                reply_markup=admin_panel_keyboard(),
            )
            return

        if call.data == "adm_set_code":
            admin_states[user_id] = {"action": "set_code", "key": ""}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("❌ إلغاء", callback_data="adm_home"))
            bot.edit_message_text("🔑 أرسل الكود الجديد لقسم زيت فري فاير:", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

        if call.data == "adm_add_cat":
            admin_states[user_id] = {"action": "add_cat", "key": ""}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("❌ إلغاء", callback_data="adm_home"))
            bot.edit_message_text("➕ أرسل اسم القسم الجديد الذي سيظهر في القائمة الرئيسية:", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

        if call.data == "adm_broadcast":
            admin_states[user_id] = {"action": "broadcast", "key": ""}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("❌ إلغاء", callback_data="adm_home"))
            bot.edit_message_text("📢 أرسل الرسالة التي تريد إذاعتها لكل المستخدمين:", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

        if call.data == "adm_stats":
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("🔙 رجوع", callback_data="adm_home"))
            bot.edit_message_text(
                f"📊 <b>إحصائيات البوت:</b>\n\n👥 عدد المستخدمين: <b>{len(bot_data['users'])}</b>\n🔑 الكود الحالي: <code>{bot_data['ff_code']}</code>\n📁 الأقسام المضافة: <b>{len(bot_data['custom_cats'])}</b>",
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                parse_mode="HTML",
                reply_markup=markup,
            )
            return

        if call.data.startswith("admadd_"):
            cat_id = call.data.replace("admadd_", "")
            admin_states[user_id] = {"action": "add_item", "key": cat_id}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("❌ إلغاء", callback_data=f"admcat_{cat_id}"))
            bot.edit_message_text("➕ أرسل اسم الزر / المنتج الجديد:", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

        if call.data.startswith("admcatcode_"):
            cat_id = call.data.replace("admcatcode_", "")
            admin_states[user_id] = {"action": "cat_code", "key": cat_id}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("❌ إلغاء", callback_data=f"admcat_{cat_id}"))
            bot.edit_message_text("🔐 أرسل الكود الذي تريد قفل هذا القسم به:", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

        if call.data.startswith("admcatnocode_"):
            cat_id = call.data.replace("admcatnocode_", "")
            cat = find_custom_cat(cat_id)
            if cat:
                cat["code"] = ""
                custom_unlocked.pop(cat_id, None)
                save_data(bot_data)
            bot.answer_callback_query(call.id, "🔓 تم إلغاء قفل الكود لهذا القسم ✅")
            return

        if call.data.startswith("admdelcat_"):
            cat_id = call.data.replace("admdelcat_", "")
            bot_data["custom_cats"] = [c for c in bot_data["custom_cats"] if c["id"] != cat_id]
            bot_data["cat_items"].pop(cat_id, None)
            save_data(bot_data)
            bot.answer_callback_query(call.id, "🗑️ تم حذف القسم ✅")
            bot.edit_message_text(
                "⚙️ <b>لوحة تحكم الأدمن - MILANO VIP</b>",
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                parse_mode="HTML",
                reply_markup=admin_panel_keyboard(),
            )
            return

        if call.data.startswith("admcat_"):
            cat_id = call.data.replace("admcat_", "")
            groups = {
                "ff": ["item_brute", "item_drip", "item_bato", "item_aim", "item_panel", "item_maqaber"],
                "phone": ["fix_root", "fix_hack", "fix_vpn", "fix_crash"],
                "vip": ["vip_root_guide", "vip_root_paid", "vip_promo", "vip_channel"],
            }
            markup = InlineKeyboardMarkup(row_width=1)
            for k in groups.get(cat_id, []):
                markup.add(InlineKeyboardButton(EDITABLE_LABELS[k], callback_data=f"admedit_{k}"))
            for it in bot_data["cat_items"].get(cat_id, []):
                markup.add(InlineKeyboardButton(f"✨ {it['title']}", callback_data=f"admedit_{it['id']}"))
            markup.add(InlineKeyboardButton("➕ إضافة زر / منتج جديد هنا", callback_data=f"admadd_{cat_id}"))
            if cat_id.startswith("ccat_"):
                markup.add(InlineKeyboardButton("🔐 وضع / تغيير كود قفل للقسم", callback_data=f"admcatcode_{cat_id}"))
                markup.add(InlineKeyboardButton("🔓 إلغاء قفل الكود", callback_data=f"admcatnocode_{cat_id}"))
                markup.add(InlineKeyboardButton("🗑️ حذف هذا القسم بالكامل", callback_data=f"admdelcat_{cat_id}"))
            markup.add(InlineKeyboardButton("🔙 رجوع", callback_data="adm_home"))
            bot.edit_message_text("اختر العنصر لتعديله أو أضف زراً جديداً:", chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

        if call.data.startswith("admedit_"):
            key = call.data.replace("admedit_", "")
            cfg = get_item_cfg(key)
            status = (
                f"⚙️ <b>تعديل: {get_item_label(key)}</b>\n\n"
                f"📝 نص مخصص: {'✅' if cfg.get('text') else 'افتراضي'}\n"
                f"🖼️ صورة: {'✅' if cfg.get('photo') else '❌'}\n"
                f"🎥 فيديو: {'✅' if cfg.get('video') else '❌'}\n"
                f"🔗 رابط مخصص: {'✅' if cfg.get('url') else 'افتراضي'}"
            )
            bot.edit_message_text(status, chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode="HTML", reply_markup=admin_item_options_keyboard(key))
            return

        if call.data.startswith("admact_"):
            action, key = call.data.replace("admact_", "").split("|", 1)
            if action == "clearmedia":
                set_item_field(key, "photo", "")
                set_item_field(key, "video", "")
                bot.answer_callback_query(call.id, "🗑️ تم حذف الصورة والفيديو ✅")
                return
            if action == "cleartext":
                set_item_field(key, "text", "")
                set_item_field(key, "url", "")
                bot.answer_callback_query(call.id, "🔄 تم استرجاع النص والرابط الافتراضي ✅")
                return
            if action == "delitem":
                cat_id, _ = find_custom_item(key)
                if cat_id:
                    bot_data["cat_items"][cat_id] = [i for i in bot_data["cat_items"][cat_id] if i["id"] != key]
                    bot_data["items"].pop(key, None)
                    save_data(bot_data)
                bot.answer_callback_query(call.id, "❌ تم حذف الزر ✅")
                bot.edit_message_text("⚙️ <b>لوحة تحكم الأدمن</b>", chat_id=call.message.chat.id, message_id=call.message.message_id, parse_mode="HTML", reply_markup=admin_panel_keyboard())
                return

            prompts = {
                "text": "✏️ أرسل الآن النص أو الشرح الجديد:",
                "photo": "🖼️ أرسل الآن الصورة الجديدة:",
                "video": "🎥 أرسل الآن الفيديو الجديد:",
                "url": "🔗 أرسل الآن الرابط الجديد:",
            }
            admin_states[user_id] = {"action": action, "key": key}
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("❌ إلغاء", callback_data=f"admedit_{key}"))
            bot.edit_message_text(prompts[action], chat_id=call.message.chat.id, message_id=call.message.message_id, reply_markup=markup)
            return

    if call.data == "check_sub":
        if is_subscribed(user_id):
            bot.answer_callback_query(call.id, t["sub_ok"])
            bot.delete_message(call.message.chat.id, call.message.message_id)
            send_initial_language_menu(call.message.chat.id)
        else:
            bot.answer_callback_query(call.id, t["sub_fail"], show_alert=True)
        return

    if not is_subscribed(user_id):
        bot.answer_callback_query(call.id, t["sub_alert"], show_alert=True)
        return

    if call.data.startswith("init_lang_"):
        new_lang = call.data.replace("init_lang_", "")
        if new_lang in TEXTS:
            user_langs[user_id] = new_lang
            bot.delete_message(call.message.chat.id, call.message.message_id)
            send_welcome(call.message.chat.id, user_id)
        return

    if call.data == "menu_lang":
        waiting_for_ff_code.pop(user_id, None)
        waiting_for_cat_code.pop(user_id, None)
        render_screen(call.message.chat.id, t["menu_lang_title"], lang_menu_keyboard(lang, show_back=True), call.message)
        return

    if call.data.startswith("set_lang_"):
        new_lang = call.data.replace("set_lang_", "")
        if new_lang in TEXTS:
            user_langs[user_id] = new_lang
            cfg = get_item_cfg("welcome")
            text = cfg.get("text") or TEXTS[new_lang]["welcome"]
            render_screen(call.message.chat.id, text, main_menu_keyboard(new_lang), call.message, key="welcome")
        return

    if call.data == "menu_ff":
        waiting_for_ff_code.pop(user_id, None)
        waiting_for_cat_code.pop(user_id, None)
        render_screen(call.message.chat.id, t["menu_ff_title"], ff_menu_keyboard(lang), call.message)
    elif call.data == "menu_phone":
        waiting_for_ff_code.pop(user_id, None)
        waiting_for_cat_code.pop(user_id, None)
        render_screen(call.message.chat.id, t["menu_phone_title"], phone_menu_keyboard(lang), call.message)
    elif call.data == "menu_vip":
        waiting_for_ff_code.pop(user_id, None)
        waiting_for_cat_code.pop(user_id, None)
        render_screen(call.message.chat.id, t["menu_vip_title"], vip_menu_keyboard(lang), call.message)
    elif call.data == "menu_payment":
        waiting_for_ff_code.pop(user_id, None)
        waiting_for_cat_code.pop(user_id, None)
        cfg = get_item_cfg("menu_payment")
        text = cfg.get("text") or t["payment"]
        markup = InlineKeyboardMarkup(row_width=1)
        if cfg.get("url"):
            markup.add(InlineKeyboardButton("🔗 فتح الرابط", url=cfg["url"]))
        markup.add(
            InlineKeyboardButton(t["btn_pay_chat"], url=ADMIN_URL),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        render_screen(call.message.chat.id, text, markup, call.message, key="menu_payment")
    elif call.data == "back_main":
        waiting_for_ff_code.pop(user_id, None)
        waiting_for_cat_code.pop(user_id, None)
        cfg = get_item_cfg("welcome")
        text = cfg.get("text") or t["welcome"]
        render_screen(call.message.chat.id, text, main_menu_keyboard(lang), call.message, key="welcome")
    elif call.data.startswith("ccat_"):
        waiting_for_cat_code.pop(user_id, None)
        cat = find_custom_cat(call.data)
        if not cat:
            return
        markup = InlineKeyboardMarkup(row_width=1)
        for it in bot_data["cat_items"].get(call.data, []):
            markup.add(InlineKeyboardButton(it["title"], callback_data=it["id"]))
        markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
        render_screen(call.message.chat.id, f"<b>{cat['title']}</b>", markup, call.message)
    elif call.data.startswith("citem_"):
        cat_id, it = find_custom_item(call.data)
        if not it:
            return
        if cat_id == "ff" and user_id not in ff_unlocked_users:
            waiting_for_ff_code[user_id] = call.data
            render_screen(call.message.chat.id, t["ask_ff_code"], ff_code_prompt_markup(lang), call.message)
            return
        cat = find_custom_cat(cat_id)
        if cat and cat.get("code") and user_id not in custom_unlocked.get(cat_id, set()):
            waiting_for_cat_code[user_id] = {"cat_id": cat_id, "item_id": call.data}
            render_screen(call.message.chat.id, t["ask_ff_code"], ff_code_prompt_markup(lang, back_cb=cat_id), call.message)
            return

        text, markup = get_custom_item_data(lang, call.data)
        render_screen(call.message.chat.id, text, markup, call.message, key=call.data)
    elif call.data in t["ff_items"]:
        if user_id not in ff_unlocked_users:
            waiting_for_ff_code[user_id] = call.data
            render_screen(call.message.chat.id, t["ask_ff_code"], ff_code_prompt_markup(lang), call.message)
            return

        text, markup = get_ff_item_data(lang, call.data)
        render_screen(call.message.chat.id, text, markup, call.message, key=call.data)
    elif call.data in t["phone_fixes"]:
        cfg = get_item_cfg(call.data)
        text = cfg.get("text") or (f"<b>{t['phone_fixes'][call.data]}</b>" + t["support_contact"])
        markup = InlineKeyboardMarkup(row_width=1)
        if cfg.get("url"):
            markup.add(InlineKeyboardButton("🔗 فتح الرابط", url=cfg["url"]))
        markup.add(
            InlineKeyboardButton(t["btn_chat_support"], url=SUPPORT_URL),
            InlineKeyboardButton(t["btn_back_phone"], callback_data="menu_phone"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        render_screen(call.message.chat.id, text, markup, call.message, key=call.data)
    elif call.data == "vip_root_guide":
        cfg = get_item_cfg("vip_root_guide")
        guide_url = cfg.get("url") or bot_data["root_guide_url"]
        text = cfg.get("text") or f"<b>{t['vip_guide_btn']}</b>\n\n{guide_url}"
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton(t["btn_open_guide"], url=guide_url),
            InlineKeyboardButton(t["btn_back_vip"], callback_data="menu_vip"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        render_screen(call.message.chat.id, text, markup, call.message, key="vip_root_guide")
    elif call.data in ("vip_root_paid", "vip_promo", "vip_channel"):
        titles = {
            "vip_root_paid": t["vip_paid_title"],
            "vip_promo": f"<b>{t['vip_promo_btn']}</b>",
            "vip_channel": f"<b>{t['vip_channel_btn']}</b>",
        }
        cfg = get_item_cfg(call.data)
        text = cfg.get("text") or (titles[call.data] + t["contact"])
        markup = InlineKeyboardMarkup(row_width=1)
        if cfg.get("url"):
            markup.add(InlineKeyboardButton("🔗 فتح الرابط", url=cfg["url"]))
        markup.add(
            InlineKeyboardButton(t["btn_chat_admin"], url=ADMIN_URL),
            InlineKeyboardButton(t["btn_back_vip"], callback_data="menu_vip"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        render_screen(call.message.chat.id, text, markup, call.message, key=call.data)


print("Bot is running...")
bot.infinity_polling()
