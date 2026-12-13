import json
import os
import time
import telebot
from telebot import types

# ================= الإعدادات =================
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8883896005:AAFMQfV5MjQLyh-bdTVYAAzzIaibzrWsGLE")
CHANNEL_USERNAME = "@MILANO_OFFICIEL"
CHANNEL_URL = "https://t.me/MILANO_OFFICIEL"
ADMIN_USERNAME = "Milanovcx"
ADMIN_URL = "https://t.me/Milanovcx"
SUPPORT_URL = "https://t.me/kamatchou_officiel"
ADMIN_ID = 0

ROOT_GUIDE_URL = "https://t.me/c/6075281616/3"
FREE_SH_URL = "https://www.mediafire.com/file/eccdxi0rhldiwfq/renaneoncute_%25281%2529.sh/file"
DATA_FILE = "bot_data.json"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ================= قاعدة البيانات =================
def load_data():
    default = {"users": [], "user_langs": {}, "items": {}, "custom_cats": {}, "custom_items": {}}
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            for k, v in default.items():
                if k not in data:
                    data[k] = v
            return data
        except Exception:
            pass
    return default

def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(bot_data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

bot_data = load_data()
admin_states = {}
code_states = {}
unlocked_cats = {}

# ================= اللغات =================
LANG_NAMES = {
    "dz": "🇩🇿 الدارجة الجزائرية",
    "ar": "🇸🇦 العربية الفصحى",
    "en": "🇺🇸 English",
    "fr": "🇫🇷 Français",
    "es": "🇪🇸 Español",
    "hi": "🇮🇳 हिन्दी",
}

TEXTS = {
    "dz": {
        "sub_req": "⚠️ <b>مرحباً بك في MILANO VIP</b>\n\nباش تستعمل البوت لازم تشترك أولاً في القناة الرسمية:\n👇 اشترك ثم اضغط <b>تحقق من الاشتراك</b>.",
        "sub_btn": "📢 اشترك في القناة",
        "check_sub": "✅ تحقق من الاشتراك",
        "not_sub": "❌ مازال ما اشتركتش في القناة!",
        "welcome": "👑 <b>أهلاً بك في متجر MILANO VIP</b> 👑\n\nأقوى ملفات فري فاير، حلول مشاكل الهاتف، وتفعيل الروت باحترافية.\n\n👇 <b>اختر القسم من القائمة:</b>",
        "cat_ff": "🎮 قسم زيت فري فاير والأكواد (VIP) 👑",
        "cat_phone": "📱 قسم حلول مشاكل الهاتف واللعبة 🛠️",
        "cat_vip": "✨👑 تصنيف متميز",
        "cat_pay": "طرق الدفع 💰💳",
        "lang_btn": "🌐 اللغة / Language",
        "back_main": "🏠 القائمة الرئيسية",
        "back_cat": "🔙 رجوع",
        "contact_admin": "📩 تواصل مع الأدمن (@Milanovcx)",
        "contact_support": "🛠️ تواصل مع الدعم (@kamatchou_officiel)",
        "choose_item": "👇 <b>اختر الخدمة أو الملف لي تحتاجه:</b>",
        "enter_cat_code": "🔒 <b>هذا القسم محمي بكود!</b>\n\nأرسل كود الدخول الآن، أو تواصل مع الأدمن:",
        "wrong_code": "❌ <b>الكود خاطئ!</b> حاول مجدداً.",
        "code_ok": "✅ تم قبول الكود بنجاح!",
        "choose_lang": "🌐 <b>اختر لغتك المفضلة:</b>",
    },
    "ar": {
        "sub_req": "⚠️ <b>مرحباً بك في MILANO VIP</b>\n\nيرجى الاشتراك في القناة الرسمية أولاً:\n👇 اشترك ثم اضغط <b>تحقق من الاشتراك</b>.",
        "sub_btn": "📢 اشترك في القناة",
        "check_sub": "✅ تحقق من الاشتراك",
        "not_sub": "❌ لم تشترك في القناة بعد!",
        "welcome": "👑 <b>أهلاً بك في متجر MILANO VIP</b> 👑\n\nوجهتك الأولى لأقوى ملفات فري فاير، حلول الهاتف، وتفعيل الروت.\n\n👇 <b>اختر القسم المطلوب:</b>",
        "cat_ff": "🎮 قسم زيت فري فاير والأكواد (VIP) 👑",
        "cat_phone": "📱 قسم حلول مشاكل الهاتف واللعبة 🛠️",
        "cat_vip": "✨👑 تصنيف متميز",
        "cat_pay": "طرق الدفع 💰💳",
        "lang_btn": "🌐 اللغة / Language",
        "back_main": "🏠 القائمة الرئيسية",
        "back_cat": "🔙 رجوع",
        "contact_admin": "📩 تواصل مع الأدمن (@Milanovcx)",
        "contact_support": "🛠️ تواصل مع الدعم (@kamatchou_officiel)",
        "choose_item": "👇 <b>اختر الخدمة أو الملف المطلوب:</b>",
        "enter_cat_code": "🔒 <b>هذا القسم محمي بكود دخول!</b>\n\nأرسل الكود الآن لفتح القسم:",
        "wrong_code": "❌ <b>الكود غير صحيح!</b> حاول مجدداً.",
        "code_ok": "✅ تم قبول الكود بنجاح!",
        "choose_lang": "🌐 <b>اختر لغتك المفضلة:</b>",
    },
    "en": {
        "sub_req": "⚠️ <b>Welcome to MILANO VIP</b>\n\nPlease join our official channel first:\n👇 Subscribe then tap <b>Verify</b>.",
        "sub_btn": "📢 Join Channel",
        "check_sub": "✅ Verify Subscription",
        "not_sub": "❌ You haven't joined the channel yet!",
        "welcome": "👑 <b>Welcome to MILANO VIP</b> 👑\n\nFree Fire files, phone fixes, and pro root setup.\n\n👇 <b>Choose a category:</b>",
        "cat_ff": "🎮 Free Fire Oil & Codes (VIP) 👑",
        "cat_phone": "📱 Phone & Game Fixes 🛠️",
        "cat_vip": "✨👑 Featured / VIP",
        "cat_pay": "Payment Methods 💰💳",
        "lang_btn": "🌐 Language",
        "back_main": "🏠 Main Menu",
        "back_cat": "🔙 Back",
        "contact_admin": "📩 Contact Admin (@Milanovcx)",
        "contact_support": "🛠️ Contact Support (@kamatchou_officiel)",
        "choose_item": "👇 <b>Select a file or service:</b>",
        "enter_cat_code": "🔒 <b>This category is locked!</b>\nSend the access code now:",
        "wrong_code": "❌ <b>Invalid code!</b> Try again.",
        "code_ok": "✅ Code accepted!",
        "choose_lang": "🌐 <b>Choose your language:</b>",
    },
    "fr": {
        "sub_req": "⚠️ <b>Bienvenue chez MILANO VIP</b>\n\nAbonnez-vous d'abord à notre chaîne officielle :\n👇 Rejoignez puis cliquez sur <b>Vérifier</b>.",
        "sub_btn": "📢 Rejoindre la chaîne",
        "check_sub": "✅ Vérifier",
        "not_sub": "❌ Pas encore abonné !",
        "welcome": "👑 <b>Bienvenue chez MILANO VIP</b> 👑\n\nFichiers Free Fire, solutions téléphone et Root.\n\n👇 <b>Choisissez une catégorie :</b>",
        "cat_ff": "🎮 Section Free Fire & Codes (VIP) 👑",
        "cat_phone": "📱 Solutions Téléphone & Jeu 🛠️",
        "cat_vip": "✨👑 Catégorie VIP",
        "cat_pay": "Moyens de paiement 💰💳",
        "lang_btn": "🌐 Langue",
        "back_main": "🏠 Menu Principal",
        "back_cat": "🔙 Retour",
        "contact_admin": "📩 Contacter l'Admin (@Milanovcx)",
        "contact_support": "🛠️ Contacter le Support (@kamatchou_officiel)",
        "choose_item": "👇 <b>Choisissez un service :</b>",
        "enter_cat_code": "🔒 <b>Section protégée !</b>\nEnvoyez le code :",
        "wrong_code": "❌ <b>Code incorrect !</b>",
        "code_ok": "✅ Code accepté !",
        "choose_lang": "🌐 <b>Choisissez votre langue :</b>",
    },
    "es": {
        "sub_req": "⚠️ <b>Bienvenido a MILANO VIP</b>\n\nÚnete primero a nuestro canal oficial:\n👇 Suscríbete y pulsa <b>Verificar</b>.",
        "sub_btn": "📢 Unirse al canal",
        "check_sub": "✅ Verificar",
        "not_sub": "❌ ¡Aún no te has unido!",
        "welcome": "👑 <b>Bienvenido a MILANO VIP</b> 👑\n\nArchivos Free Fire, soluciones móvil y Root.\n\n👇 <b>Elige una categoría:</b>",
        "cat_ff": "🎮 Sección Free Fire y Códigos (VIP) 👑",
        "cat_phone": "📱 Soluciones Móvil y Juego 🛠️",
        "cat_vip": "✨👑 Categoría VIP",
        "cat_pay": "Métodos de pago 💰💳",
        "lang_btn": "🌐 Idioma",
        "back_main": "🏠 Menú Principal",
        "back_cat": "🔙 Volver",
        "contact_admin": "📩 Contactar Admin (@Milanovcx)",
        "contact_support": "🛠️ Contactar Soporte (@kamatchou_officiel)",
        "choose_item": "👇 <b>Selecciona un servicio:</b>",
        "enter_cat_code": "🔒 <b>¡Sección protegida!</b>\nEnvía el código:",
        "wrong_code": "❌ <b>¡Código incorrecto!</b>",
        "code_ok": "✅ ¡Código aceptado!",
        "choose_lang": "🌐 <b>Elige tu idioma:</b>",
    },
    "hi": {
        "sub_req": "⚠️ <b>MILANO VIP में स्वागत है</b>\n\nपहले हमारे चैनल से जुड़ें और <b>सत्यापित करें</b> दबाएँ।",
        "sub_btn": "📢 चैनल से जुड़ें",
        "check_sub": "✅ सत्यापित करें",
        "not_sub": "❌ अभी तक नहीं जुड़े!",
        "welcome": "👑 <b>MILANO VIP स्टोर</b> 👑\n\nFree Fire फ़ाइलें, फ़ोन समाधान और Root।\n\n👇 <b>श्रेणी चुनें:</b>",
        "cat_ff": "🎮 फ्री फायर ऑयल और कोड्स (VIP) 👑",
        "cat_phone": "📱 फोन और गेम समाधान 🛠️",
        "cat_vip": "✨👑 विशेष श्रेणी (VIP)",
        "cat_pay": "भुगतान के तरीके 💰💳",
        "lang_btn": "🌐 भाषा",
        "back_main": "🏠 मुख्य मेनू",
        "back_cat": "🔙 वापस",
        "contact_admin": "📩 एडमिन (@Milanovcx)",
        "contact_support": "🛠️ सपोर्ट (@kamatchou_officiel)",
        "choose_item": "👇 <b>सेवा चुनें:</b>",
        "enter_cat_code": "🔒 <b>कोड दर्ज करें:</b>",
        "wrong_code": "❌ <b>गलत कोड!</b>",
        "code_ok": "✅ कोड स्वीकार!",
        "choose_lang": "🌐 <b>भाषा चुनें:</b>",
    },
}

# ================= الأقسام والعناصر =================
FF_ITEMS = {
    "item_panel": {"title": "ملفات بانل بصيغة sh 🔵 | مجاني ☑️", "url": FREE_SH_URL, "url_text": "📥 تحميل الملف مباشر (.sh)", "contact": "admin"},
    "item_vip_sh": {"title": "ملفات بانل VIP بصيغة sh 🔥 | مدفوع 👑", "text": "🔥 <b>ملفات بانل VIP بصيغة .sh</b>\n✅ ثبات عالي وهيدشوت مضمون\n📩 للطلب تواصل مع الأدمن:", "contact": "admin"},
    "item_obb": {"title": "ملفات OBB / DATA قوية 🎯", "text": "🎯 <b>ملفات OBB / DATA الاحترافية</b>\n📩 للطلب تواصل مع الأدمن:", "contact": "admin"},
    "item_sensi": {"title": "إعدادات حساسية و DPI 📲", "text": "📲 <b>إعدادات حساسية و DPI لهاتفك</b>\n📩 تواصل مع الأدمن:", "contact": "admin"},
    "item_regedit": {"title": "ملفات Regedit / Aimbot ⚙️", "text": "⚙️ <b>ملفات Regedit / Aimbot VIP</b>\n📩 للطلب تواصل مع الأدمن:", "contact": "admin"},
    "item_antiband": {"title": "حماية Anti-Ban 🛡️", "text": "🛡️ <b>ملفات الحماية Anti-Ban</b>\n📩 تواصل مع الأدمن:", "contact": "admin"},
}

PHONE_ITEMS = {
    "ph_lag": {"title": "حل مشكلة اللاغ والتقطيع (FPS Boost) 🚀", "text": "🚀 <b>حل مشكلة اللاغ والتقطيع ورفع الفريمات</b>\n🛠️ تواصل مع الدعم الفني:", "contact": "support"},
    "ph_ban": {"title": "استرجاع الحسابات / فك الباند 🔓", "text": "🔓 <b>استرجاع الحسابات ومشاكل الباند</b>\n🛠️ تواصل مع الدعم الفني:", "contact": "support"},
    "ph_storage": {"title": "تنظيف الذاكرة وتسريع الهاتف 🧹", "text": "🧹 <b>تنظيف الذاكرة وتسريع الهاتف</b>\n🛠️ تواصل مع الدعم الفني:", "contact": "support"},
    "ph_touch": {"title": "حل مشكلة ثقل اللمس والشاشة 📱", "text": "📱 <b>حل مشكلة ثقل اللمس</b>\n🛠️ تواصل مع الدعم الفني:", "contact": "support"},
}

VIP_ITEMS = {
    "vip_root_guide": {"title": "كيفية تفعيل روت بشرح والتطبيقين ✅", "text": "✅ <b>شرح تفعيل الروت مع التطبيقين</b>\n👇 اضغط بالأسفل لمشاهدة الشرح:", "url": ROOT_GUIDE_URL, "url_text": "📖 مشاهدة الشرح والتطبيقين", "contact": "admin"},
    "vip_root_paid": {"title": "تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅", "text": "👑 <b>تفعيل الروت (مدفوع)</b>\n✅ متابعة شخصية بدون أي مشاكل.\n📩 تواصل معي:", "contact": "admin"},
    "vip_promo": {"title": "هل تريد اشهار 🤔", "text": "📢 <b>خدمة الإشهار والترويج</b>\n📩 تواصل مع الأدمن:", "contact": "admin"},
    "vip_support": {"title": "هل تريد دعم لقناتك 🤔", "text": "🚀 <b>دعم القنوات</b>\n📩 تواصل مع الأدمن:", "contact": "admin"},
}

DEFAULT_PAY = (
    "💰 <b>طرق الدفع في MILANO VIP</b> 💳\n\n"
    "🇩🇿 <b>داخل الجزائر:</b> BaridiMob / CCP / Flexy (Djezzy / Ooredoo)\n"
    "🌍 <b>خارج الجزائر:</b> شحن جواهر فري فاير\n\n"
    "📩 لإتمام الدفع تواصل مع الأدمن:"
)

# ================= دوال مساعدة =================
def t(user_id, key):
    lang = bot_data.get("user_langs", {}).get(str(user_id), "dz")
    return TEXTS.get(lang, TEXTS["dz"]).get(key, "")

def is_admin(user):
    if ADMIN_ID and user.id == ADMIN_ID:
        return True
    return bool(user.username and user.username.lower() == ADMIN_USERNAME.lower())

def track_user(user):
    if user.id not in bot_data["users"]:
        bot_data["users"].append(user.id)
        save_data()

def is_subscribed(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["creator", "administrator", "member", "restricted"]
    except Exception:
        return False

def find_builtin_item(item_id):
    for cat_id, group in [("ff", FF_ITEMS), ("phone", PHONE_ITEMS), ("vip", VIP_ITEMS)]:
        if item_id in group:
            return cat_id, group[item_id]
    return None, None

def get_cat_items(cat_id):
    groups = {"ff": FF_ITEMS, "phone": PHONE_ITEMS, "vip": VIP_ITEMS}
    res = [(k, v["title"], False) for k, v in groups.get(cat_id, {}).items()]
    for k, v in bot_data["custom_items"].items():
        if v.get("cat_id") == cat_id:
            res.append((k, v.get("title", "عنصر"), True))
    return res

def render_screen(chat_id, msg_id, text, markup, photo=None, video=None):
    try:
        if video or photo:
            if msg_id:
                try:
                    bot.delete_message(chat_id, msg_id)
                except Exception:
                    pass
            if video:
                bot.send_video(chat_id, video, caption=text[:1024], reply_markup=markup)
            else:
                bot.send_photo(chat_id, photo, caption=text[:1024], reply_markup=markup)
            return
        if msg_id:
            try:
                bot.edit_message_text(text, chat_id, msg_id, reply_markup=markup, disable_web_page_preview=True)
                return
            except Exception:
                try:
                    bot.delete_message(chat_id, msg_id)
                except Exception:
                    pass
        bot.send_message(chat_id, text, reply_markup=markup, disable_web_page_preview=True)
    except Exception:
        bot.send_message(chat_id, text, reply_markup=markup, disable_web_page_preview=True)

# ================= القوائم =================
def lang_markup(is_initial=False):
    m = types.InlineKeyboardMarkup(row_width=2)
    prefix = "init_lang_" if is_initial else "set_lang_"
    m.add(*[types.InlineKeyboardButton(v, callback_data=f"{prefix}{k}") for k, v in LANG_NAMES.items()])
    if not is_initial:
        m.add(types.InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="main_menu"))
    return m

def main_menu_markup(user_id):
    m = types.InlineKeyboardMarkup(row_width=1)
    m.add(
        types.InlineKeyboardButton(t(user_id, "cat_ff"), callback_data="menu_ff"),
        types.InlineKeyboardButton(t(user_id, "cat_phone"), callback_data="menu_phone"),
        types.InlineKeyboardButton(t(user_id, "cat_vip"), callback_data="menu_vip"),
        types.InlineKeyboardButton(t(user_id, "cat_pay"), callback_data="menu_payment"),
    )
    for k, v in bot_data["custom_cats"].items():
        lock = " 🔒" if v.get("code") else ""
        m.add(types.InlineKeyboardButton(f"{v.get('title', 'قسم')}{lock}", callback_data=f"ccat_{k}"))
    m.add(types.InlineKeyboardButton(t(user_id, "lang_btn"), callback_data="open_lang"))
    return m

def send_welcome(chat_id, user_id, msg_id=None):
    cfg = bot_data["items"].get("welcome", {})
    render_screen(chat_id, msg_id, cfg.get("text") or t(user_id, "welcome"), main_menu_markup(user_id), cfg.get("photo"), cfg.get("video"))

def show_category(chat_id, user_id, msg_id, cat_id):
    m = types.InlineKeyboardMarkup(row_width=1)
    for item_id, title, is_custom in get_cat_items(cat_id):
        cb = f"citem_{item_id}" if is_custom else item_id
        m.add(types.InlineKeyboardButton(title, callback_data=cb))
    m.add(types.InlineKeyboardButton(t(user_id, "back_main"), callback_data="main_menu"))
    render_screen(chat_id, msg_id, t(user_id, "choose_item"), m)

def show_item_detail(chat_id, user_id, msg_id, item_id, is_custom=False):
    if is_custom:
        c = bot_data["custom_items"].get(item_id)
        if not c:
            return
        cat_id = c.get("cat_id", "ff")
        text = c.get("text") or f"📌 <b>{c.get('title', '')}</b>\n📩 تواصل مع الأدمن:"
        photo, video, url, url_text, contact = c.get("photo"), c.get("video"), c.get("url"), "🔗 فتح الرابط", "admin"
    else:
        cat_id, base = find_builtin_item(item_id)
        if not base:
            return
        c = bot_data["items"].get(item_id, {})
        photo, video = c.get("photo"), c.get("video")
        url = c.get("url") or base.get("url")
        url_text = base.get("url_text", "🔗 فتح الرابط")
        contact = base.get("contact", "admin")
        if item_id == "item_panel" and not c.get("text"):
            if video:
                text = "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n━━━━━━━━━━━━━━━━━━━━\n🎥 تفرج الفيديو الفوق باش تفهم التركيب.\n📥 اضغط لتحت للتحميل."
            else:
                text = "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n━━━━━━━━━━━━━━━━━━━━\n📥 ملف البانل جاهز للتحميل المباشر.\n👇 اضغط على الزر بالأسفل."
        else:
            text = c.get("text") or base.get("text", f"<b>{base['title']}</b>")

    m = types.InlineKeyboardMarkup(row_width=1)
    if url:
        m.add(types.InlineKeyboardButton(url_text, url=url))
    if contact == "support":
        m.add(types.InlineKeyboardButton(t(user_id, "contact_support"), url=SUPPORT_URL))
    else:
        m.add(types.InlineKeyboardButton(t(user_id, "contact_admin"), url=ADMIN_URL))
    back_cb = f"ccat_{cat_id}" if cat_id in bot_data["custom_cats"] else f"menu_{cat_id}"
    m.add(types.InlineKeyboardButton(t(user_id, "back_cat"), callback_data=back_cb), types.InlineKeyboardButton(t(user_id, "back_main"), callback_data="main_menu"))
    render_screen(chat_id, msg_id, text, m, photo, video)

# ================= لوحة الأدمن =================
def admin_main_markup():
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(types.InlineKeyboardButton("📝 الترحيب", callback_data="admedit_welcome"), types.InlineKeyboardButton("💳 الدفع", callback_data="admedit_payment"))
    m.add(types.InlineKeyboardButton("🎮 فري فاير", callback_data="admcat_ff"), types.InlineKeyboardButton("📱 الهاتف", callback_data="admcat_phone"))
    m.add(types.InlineKeyboardButton("✨ متميز", callback_data="admcat_vip"), types.InlineKeyboardButton("➕ قسم جديد", callback_data="adm_add_cat"))
    for k, v in bot_data["custom_cats"].items():
        icon = "🔒" if v.get("code") else "📂"
        m.add(types.InlineKeyboardButton(f"{icon} {v.get('title', 'قسم')}", callback_data=f"admccat_{k}"))
    m.add(types.InlineKeyboardButton("📢 إذاعة", callback_data="adm_broadcast"), types.InlineKeyboardButton("📊 إحصائيات", callback_data="adm_stats"))
    return m

def show_admin_cat(chat_id, msg_id, cat_id, is_custom_cat=False):
    m = types.InlineKeyboardMarkup(row_width=1)
    for iid, title, cust in get_cat_items(cat_id):
        prefix = "admcitem_" if cust else "admedit_"
        m.add(types.InlineKeyboardButton(f"✏️ {title}", callback_data=f"{prefix}{iid}"))
    m.add(types.InlineKeyboardButton("➕ إضافة عنصر جديد", callback_data=f"admadd_{cat_id}"))
    if is_custom_cat:
        code = bot_data["custom_cats"].get(cat_id, {}).get("code")
        m.add(types.InlineKeyboardButton(f"🔒 تغيير الكود ({code})" if code else "🔒 وضع كود للقسم", callback_data=f"admcatcode_{cat_id}"))
        if code:
            m.add(types.InlineKeyboardButton("🔓 إزالة الكود", callback_data=f"admcatnocode_{cat_id}"))
        m.add(types.InlineKeyboardButton("🗑️ حذف القسم", callback_data=f"admdelcat_{cat_id}"))
    m.add(types.InlineKeyboardButton("🔙 رجوع", callback_data="adm_home"))
    render_screen(chat_id, msg_id, "⚙️ <b>إدارة القسم:</b>", m)

def show_admin_item(chat_id, msg_id, item_id, is_custom=False):
    m = types.InlineKeyboardMarkup(row_width=2)
    k = "c" if is_custom else "b"
    m.add(types.InlineKeyboardButton("📝 نص", callback_data=f"admact_text|{k}|{item_id}"), types.InlineKeyboardButton("🖼️ صورة", callback_data=f"admact_photo|{k}|{item_id}"))
    m.add(types.InlineKeyboardButton("🎥 فيديو", callback_data=f"admact_video|{k}|{item_id}"), types.InlineKeyboardButton("🔗 رابط", callback_data=f"admact_url|{k}|{item_id}"))
    m.add(types.InlineKeyboardButton("🧹 مسح الوسائط", callback_data=f"admact_clearmedia|{k}|{item_id}"), types.InlineKeyboardButton("♻️ افتراضي", callback_data=f"admact_reset|{k}|{item_id}"))
    if is_cus
