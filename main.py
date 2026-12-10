import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "8883896005:AAFMQfV5MjQLyh-bdTVYAAzzIaibzrWsGLE"
CHANNEL_USERNAME = "@MILANO_OFFICIEL"
CHANNEL_URL = "https://t.me/MILANO_OFFICIEL"
ADMIN_USERNAME = "@Milanovcx"
ADMIN_URL = "https://t.me/Milanovcx"
SUPPORT_USERNAME = "@kamatchou_officiel"
SUPPORT_URL = "https://t.me/kamatchou_officiel"
ROOT_GUIDE_URL = "https://t.me/c/6075281616/3"
START_IMAGE = "start.png"

bot = telebot.TeleBot(BOT_TOKEN)

# حفظ لغة كل مستخدم (الافتراضية: العربية)
user_langs = {}


def get_lang(user_id: int) -> str:
    return user_langs.get(user_id, "ar")


TEXTS = {
    "ar": {
        "sub_required": "🔒 <b>عذراً، يجب عليك الاشتراك في القناة أولاً لاستخدام البوت:</b>",
        "sub_btn": "📢 اشترك في القناة أولاً",
        "check_sub_btn": "✅ تحققت من الاشتراك",
        "sub_ok": "تم التحقق من الاشتراك بنجاح ✅",
        "sub_fail": "❌ لم تشترك في القناة بعد! اشترك ثم أعد المحاولة.",
        "sub_alert": "يجب الاشتراك في القناة أولاً!",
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
        "contact": (
            "\n\nتواصل معي في هذا حساب ابعتلي رسالة سوف يتم رد عليك في أقرب وقت ✅\n"
            f"يوزر حساب {ADMIN_USERNAME}"
        ),
        "support_contact": (
            "\n\nتواصل مع هذا الحساب لحل مشكلتك وسيتم الرد عليك في أقرب وقت ✅\n"
            f"يوزر حساب {SUPPORT_USERNAME}"
        ),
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
        "btn_ff": "🎮 قسم زيت فري فاير والأكواد (VIP) 👑",
        "btn_phone": "📱 قسم حلول مشاكل الهاتف واللعبة 🛠️",
        "btn_vip": "تصنيف متميز ✨👑",
        "btn_payment": "طرق الدفع 💰💳",
        "btn_channel": "📢 قناة المتجر",
        "btn_admin": "💬 تواصل مع الإدارة",
        "btn_lang": "🇺🇸",
        "btn_back_main": "🏠 القائمة الرئيسية",
        "btn_back_ff": "🔙 رجوع لقسم فري فاير",
        "btn_back_phone": "🔙 رجوع لمشاكل الهاتف",
        "btn_back_vip": "🔙 رجوع للتصنيف المتميز",
        "btn_chat_admin": "💬 مراسلة الحساب مباشرة",
        "btn_chat_support": "💬 مراسلة الدعم الفني مباشرة",
        "btn_pay_chat": "💬 تواصل لإتمام الدفع",
        "btn_open_guide": "📖 فتح الشرح والتطبيقين",
        "vip_guide_text": f"<b>كيفية تفعيل روت بشرح والتطبيقين ✅</b>\n\nاضغط على الرابط أو الزر بالأسفل لفتح الشرح والتطبيقين:\n{ROOT_GUIDE_URL}",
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
    },
    "en": {
        "sub_required": "🔒 <b>Sorry, you must subscribe to the channel first to use the bot:</b>",
        "sub_btn": "📢 Subscribe to Channel",
        "check_sub_btn": "✅ I Subscribed",
        "sub_ok": "Subscription verified successfully ✅",
        "sub_fail": "❌ You haven't subscribed yet! Join the channel and try again.",
        "sub_alert": "You must subscribe to the channel first!",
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
        "contact": (
            "\n\nContact me on this account and send a message, I will reply as soon as possible ✅\n"
            f"Username: {ADMIN_USERNAME}"
        ),
        "support_contact": (
            "\n\nContact this support account to fix your issue, we will reply as soon as possible ✅\n"
            f"Username: {SUPPORT_USERNAME}"
        ),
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
        "btn_ff": "🎮 Free Fire Files & Codes (VIP) 👑",
        "btn_phone": "📱 Phone & Game Troubleshooting 🛠️",
        "btn_vip": "VIP Exclusive ✨👑",
        "btn_payment": "Payment Methods 💰💳",
        "btn_channel": "📢 Channel",
        "btn_admin": "💬 Contact Admin",
        "btn_lang": "🇩🇿 العربية",
        "btn_back_main": "🏠 Main Menu",
        "btn_back_ff": "🔙 Back to Free Fire",
        "btn_back_phone": "🔙 Back to Troubleshooting",
        "btn_back_vip": "🔙 Back to VIP Exclusive",
        "btn_chat_admin": "💬 Message Admin Directly",
        "btn_chat_support": "💬 Message Support Directly",
        "btn_pay_chat": "💬 Contact to Pay",
        "btn_open_guide": "📖 Open Guide & Apps",
        "vip_guide_text": f"<b>How to Enable Root (Guide + 2 Apps) ✅</b>\n\nClick the link or button below to open the guide and apps:\n{ROOT_GUIDE_URL}",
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
    },
}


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
    toggle_cb = "lang_en" if lang == "ar" else "lang_ar"
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton(t["btn_ff"], callback_data="menu_ff"),
        InlineKeyboardButton(t["btn_phone"], callback_data="menu_phone"),
        InlineKeyboardButton(t["btn_vip"], callback_data="menu_vip"),
        InlineKeyboardButton(t["btn_payment"], callback_data="menu_payment"),
    )
    markup.row(
        InlineKeyboardButton(t["btn_channel"], url=CHANNEL_URL),
        InlineKeyboardButton(t["btn_admin"], url=ADMIN_URL),
        InlineKeyboardButton(t["btn_lang"], callback_data=toggle_cb),
    )
    return markup


def ff_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    for key, label in t["ff_items"].items():
        markup.add(InlineKeyboardButton(label, callback_data=key))
    markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
    return markup


def phone_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    for key, label in t["phone_fixes"].items():
        markup.add(InlineKeyboardButton(label, callback_data=key))
    markup.add(InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"))
    return markup


def vip_menu_keyboard(lang: str) -> InlineKeyboardMarkup:
    t = TEXTS[lang]
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton(t["vip_guide_btn"], callback_data="vip_root_guide"),
        InlineKeyboardButton(t["vip_paid_btn"], callback_data="vip_root_paid"),
        InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
    )
    return markup


def send_welcome(chat_id: int, user_id: int):
    lang = get_lang(user_id)
    try:
        with open(START_IMAGE, "rb") as photo:
            bot.send_photo(chat_id, photo)
    except FileNotFoundError:
        pass

    bot.send_message(
        chat_id,
        TEXTS[lang]["welcome"],
        parse_mode="HTML",
        reply_markup=main_menu_keyboard(lang),
    )


@bot.message_handler(commands=["start"])
def handle_start(message):
    user_id = message.from_user.id
    lang = get_lang(user_id)
    if not is_subscribed(user_id):
        bot.send_message(
            message.chat.id,
            TEXTS[lang]["sub_required"],
            parse_mode="HTML",
            reply_markup=subscription_keyboard(lang),
        )
        return

    send_welcome(message.chat.id, user_id)


@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user_id = call.from_user.id
    lang = get_lang(user_id)
    t = TEXTS[lang]

    if call.data == "check_sub":
        if is_subscribed(user_id):
            bot.answer_callback_query(call.id, t["sub_ok"])
            bot.delete_message(call.message.chat.id, call.message.message_id)
            send_welcome(call.message.chat.id, user_id)
        else:
            bot.answer_callback_query(call.id, t["sub_fail"], show_alert=True)
        return

    if not is_subscribed(user_id):
        bot.answer_callback_query(call.id, t["sub_alert"], show_alert=True)
        return

    if call.data in ("lang_en", "lang_ar"):
        new_lang = "en" if call.data == "lang_en" else "ar"
        user_langs[user_id] = new_lang
        bot.edit_message_text(
            TEXTS[new_lang]["welcome"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=main_menu_keyboard(new_lang),
        )
        return

    if call.data == "menu_ff":
        bot.edit_message_text(
            t["menu_ff_title"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=ff_menu_keyboard(lang),
        )
    elif call.data == "menu_phone":
        bot.edit_message_text(
            t["menu_phone_title"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=phone_menu_keyboard(lang),
        )
    elif call.data == "menu_vip":
        bot.edit_message_text(
            t["menu_vip_title"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=vip_menu_keyboard(lang),
        )
    elif call.data == "menu_payment":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton(t["btn_pay_chat"], url=ADMIN_URL),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        bot.edit_message_text(
            t["payment"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data == "back_main":
        bot.edit_message_text(
            t["welcome"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=main_menu_keyboard(lang),
        )
    elif call.data in t["ff_items"]:
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton(t["btn_chat_admin"], url=ADMIN_URL),
            InlineKeyboardButton(t["btn_back_ff"], callback_data="menu_ff"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        bot.edit_message_text(
            f"<b>{t['ff_items'][call.data]}</b>" + t["contact"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data in t["phone_fixes"]:
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton(t["btn_chat_support"], url=SUPPORT_URL),
            InlineKeyboardButton(t["btn_back_phone"], callback_data="menu_phone"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        bot.edit_message_text(
            f"<b>{t['phone_fixes'][call.data]}</b>" + t["support_contact"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data == "vip_root_guide":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton(t["btn_open_guide"], url=ROOT_GUIDE_URL),
            InlineKeyboardButton(t["btn_back_vip"], callback_data="menu_vip"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        bot.edit_message_text(
            t["vip_guide_text"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data == "vip_root_paid":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton(t["btn_chat_admin"], url=ADMIN_URL),
            InlineKeyboardButton(t["btn_back_vip"], callback_data="menu_vip"),
            InlineKeyboardButton(t["btn_back_main"], callback_data="back_main"),
        )
        bot.edit_message_text(
            t["vip_paid_title"] + t["contact"],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )


print("Bot is running...")
bot.infinity_polling()
