import json
import os
import time
import telebot
from telebot import types

# ================= الإعدادات الأساسية =================
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8883896005:AAFMQfV5MjQLyh-bdTVYAAzzIaibzrWsGLE")
CHANNEL_USERNAME = "@MILANO_OFFICIEL"
CHANNEL_URL = "https://t.me/MILANO_OFFICIEL"
ADMIN_USERNAME = "Milanovcx"
ADMIN_URL = "https://t.me/Milanovcx"
SUPPORT_USERNAME = "kamatchou_officiel"
SUPPORT_URL = "https://t.me/kamatchou_officiel"
ADMIN_ID = 0

ROOT_GUIDE_URL = "https://t.me/c/6075281616/3"
FREE_SH_URL = "https://www.mediafire.com/file/eccdxi0rhldiwfq/renaneoncute_%25281%2529.sh/file"
DATA_FILE = "bot_data.json"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ================= إدارة البيانات =================
def load_data():
    default_data = {
        "users": [],
        "user_langs": {},
        "items": {},
        "custom_cats": {},
        "custom_items": {}
    }
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            for k, v in default_data.items():
                if k not in data:
                    data[k] = v
            return data
        except Exception:
            pass
    return default_data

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

# ================= اللغات والنصوص =================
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
        "sub_req": "⚠️ <b>مرحباً بك في MILANO VIP</b>\n\nباش تقدر تستعمل البوت، لازم تشترك أولاً في القناة الرسمية:\n👇 اضغط اشترك ومن بعد اضغط على <b>تحقق من الاشتراك</b>.",
        "sub_btn": "📢 اشترك في القناة",
        "check_sub": "✅ تحقق من الاشتراك",
        "not_sub": "❌ مازال ما اشتركتش في القناة!",
        "welcome": "👑 <b>أهلاً بك في متجر MILANO VIP</b> 👑\n\nهنا تلقى أقوى ملفات فري فاير، حلول مشاكل الهاتف، وتفعيل الروت باحترافية.\n\n👇 <b>اختر القسم لي تحوس عليه من القائمة:</b>",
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
        "enter_cat_code": "🔒 <b>هذا القسم محمي بكود!</b>\n\nأرسل كود الدخول الآن باش يفتحلك القسم، أو تواصل مع الأدمن للحصول عليه:",
        "wrong_code": "❌ <b>الكود خاطئ!</b> حاول مرة أخرى أو اضغط رجوع.",
        "code_ok": "✅ تم قبول الكود بنجاح! مرحباً بك.",
        "choose_lang": "🌐 <b>اختر لغتك المفضلة:</b>",
    },
    "ar": {
        "sub_req": "⚠️ <b>مرحباً بك في MILANO VIP</b>\n\nلاستخدام البوت، يرجى الاشتراك في القناة الرسمية أولاً:\n👇 اشترك ثم اضغط على <b>تحقق من الاشتراك</b>.",
        "sub_btn": "📢 اشترك في القناة",
        "check_sub": "✅ تحقق من الاشتراك",
        "not_sub": "❌ لم تشترك في القناة بعد!",
        "welcome": "👑 <b>أهلاً بك في متجر MILANO VIP</b> 👑\n\nوجهتك الأولى لأقوى ملفات فري فاير، حلول مشاكل الهاتف، وتفعيل الروت باحترافية.\n\n👇 <b>اختر القسم المطلوب من القائمة:</b>",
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
        "enter_cat_code": "🔒 <b>هذا القسم محمي بكود دخول!</b>\n\nأرسل الكود الآن لفتح القسم، أو تواصل مع الأدمن:",
        "wrong_code": "❌ <b>الكود غير صحيح!</b> حاول مجدداً أو اضغط رجوع.",
        "code_ok": "✅ تم قبول الكود بنجاح!",
        "choose_lang": "🌐 <b>اختر لغتك المفضلة:</b>",
    },
    "en": {
        "sub_req": "⚠️ <b>Welcome to MILANO VIP</b>\n\nTo use this bot, please join our official channel first:\n👇 Subscribe then tap <b>Verify Subscription</b>.",
        "sub_btn": "📢 Join Channel",
        "check_sub": "✅ Verify Subscription",
        "not_sub": "❌ You haven't joined the channel yet!",
        "welcome": "👑 <b>Welcome to MILANO VIP Store</b> 👑\n\nYour #1 hub for Free Fire files, phone optimization, and professional root setup.\n\n👇 <b>Choose a category below:</b>",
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
        "enter_cat_code": "🔒 <b>This category is locked!</b>\n\nSend the access code now, or contact the admin:",
        "wrong_code": "❌ <b>Invalid code!</b> Try again or go back.",
        "code_ok": "✅ Code accepted!",
        "choose_lang": "🌐 <b>Choose your preferred language:</b>",
    },
    "fr": {
        "sub_req": "⚠️ <b>Bienvenue chez MILANO VIP</b>\n\nPour utiliser le bot, abonnez-vous d'abord à notre chaîne officielle :\n👇 Rejoignez puis cliquez sur <b>Vérifier</b>.",
        "sub_btn": "📢 Rejoindre la chaîne",
        "check_sub": "✅ Vérifier l'abonnement",
        "not_sub": "❌ Vous n'êtes pas encore abonné !",
        "welcome": "👑 <b>Bienvenue dans la boutique MILANO VIP</b> 👑\n\nFichiers Free Fire, solutions téléphone et activation Root professionnelle.\n\n👇 <b>Choisissez une catégorie :</b>",
        "cat_ff": "🎮 Section Free Fire & Codes (VIP) 👑",
        "cat_phone": "📱 Solutions Téléphone & Jeu 🛠️",
        "cat_vip": "✨👑 Catégorie VIP",
        "cat_pay": "Moyens de paiement 💰💳",
        "lang_btn": "🌐 Langue",
        "back_main": "🏠 Menu Principal",
        "back_cat": "🔙 Retour",
        "contact_admin": "📩 Contacter l'Admin (@Milanovcx)",
        "contact_support": "🛠️ Contacter le Support (@kamatchou_officiel)",
        "choose_item": "👇 <b>Choisissez un fichier ou service :</b>",
        "enter_cat_code": "🔒 <b>Cette section est protégée par un code !</b>\n\nEnvoyez le code maintenant ou contactez l'admin :",
        "wrong_code": "❌ <b>Code incorrect !</b> Réessayez ou retournez.",
        "code_ok": "✅ Code accepté !",
        "choose_lang": "🌐 <b>Choisissez votre langue :</b>",
    },
    "es": {
        "sub_req": "⚠️ <b>Bienvenido a MILANO VIP</b>\n\nPara usar el bot, únete primero a nuestro canal oficial:\n👇 Suscríbete y pulsa <b>Verificar</b>.",
        "sub_btn": "📢 Unirse al canal",
        "check_sub": "✅ Verificar suscripción",
        "not_sub": "❌ ¡Aún no te has unido al canal!",
        "welcome": "👑 <b>Bienvenido a la tienda MILANO VIP</b> 👑\n\nArchivos Free Fire, soluciones para el móvil y activación Root profesional.\n\n👇 <b>Elige una categoría:</b>",
        "cat_ff": "🎮 Sección Free Fire y Códigos (VIP) 👑",
        "cat_phone": "📱 Soluciones Móvil y Juego 🛠️",
        "cat_vip": "✨👑 Categoría VIP",
        "cat_pay": "Métodos de pago 💰💳",
        "lang_btn": "🌐 Idioma",
        "back_main": "🏠 Menú Principal",
        "back_cat": "🔙 Volver",
        "contact_admin": "📩 Contactar Admin (@Milanovcx)",
        "contact_support": "🛠️ Contactar Soporte (@kamatchou_officiel)",
        "choose_item": "👇 <b>Selecciona un archivo o servicio:</b>",
        "enter_cat_code": "🔒 <b>¡Esta sección está protegida!</b>\n\nEnvía el código ahora o contacta al admin:",
        "wrong_code": "❌ <b>¡Código incorrecto!</b> Inténtalo de nuevo.",
        "code_ok": "✅ ¡Código aceptado!",
        "choose_lang": "🌐 <b>Elige tu idioma:</b>",
    },
    "hi": {
        "sub_req": "⚠️ <b>MILANO VIP में आपका स्वागत है</b>\n\nबॉट का उपयोग करने के लिए कृपया पहले हमारे आधिकारिक चैनल से जुड़ें:\n👇 जुड़ें और फिर <b>सत्यापित करें</b> दबाएँ।",
        "sub_btn": "📢 चैनल से जुड़ें",
        "check_sub": "✅ सदस्यता सत्यापित करें",
        "not_sub": "❌ आप अभी तक चैनल से नहीं जुड़े हैं!",
        "welcome": "👑 <b>MILANO VIP स्टोर में आपका स्वागत है</b> 👑\n\nFree Fire फ़ाइलें, फ़ोन समस्याओं का समाधान और प्रोफेशनल Root सेटअप।\n\n👇 <b>नीचे से एक श्रेणी चुनें:</b>",
        "cat_ff": "🎮 फ्री फायर ऑयल और कोड्स (VIP) 👑",
        "cat_phone": "📱 फोन और गेम समाधान 🛠️",
        "cat_vip": "✨👑 विशेष श्रेणी (VIP)",
        "cat_pay": "भुगतान के तरीके 💰💳",
        "lang_btn": "🌐 भाषा",
        "back_main": "🏠 मुख्य मेनू",
        "back_cat": "🔙 वापस",
        "contact_admin": "📩 एडमिन से संपर्क (@Milanovcx)",
        "contact_support": "🛠️ सपोर्ट से संपर्क (@kamatchou_officiel)",
        "choose_item": "👇 <b>कोई फ़ाइल या सेवा चुनें:</b>",
        "enter_cat_code": "🔒 <b>यह सेक्शन कोड से सुरक्षित है!</b>\n\nकृपया एक्सेस कोड भेजें या एडमिन से संपर्क करें:",
        "wrong_code": "❌ <b>गलत कोड!</b> फिर से प्रयास करें।",
        "code_ok": "✅ कोड स्वीकार किया गया!",
        "choose_lang": "🌐 <b>अपनी पसंदीदा भाषा चुनें:</b>",
    },
}

# ================= العناصر الافتراضية =================
FF_ITEMS = {
    "item_panel": {
        "title": "ملفات بانل بصيغة sh 🔵 | مجاني ☑️",
        "url": FREE_SH_URL,
        "url_text": "📥 تحميل الملف مباشر (.sh)",
        "contact": "admin"
    },
    "item_vip_sh": {
        "title": "ملفات بانل VIP بصيغة sh 🔥 | مدفوع 👑",
        "text": "🔥 <b>ملفات بانل VIP بصيغة .sh</b>\n\n✅ ثبات عالي وهيدشوت مضمون\n✅ آمن 100% على الحساب الأساسي\n\n📩 للطلب والشراء تواصل مباشرة مع الأدمن:",
        "contact": "admin"
    },
    "item_obb": {
        "title": "ملفات OBB / DATA قوية 🎯",
        "text": "🎯 <b>ملفات OBB / DATA الاحترافية</b>\n\n✅ تعديل احترافي مع سلاسة في اللعب\n\n📩 للطلب والاستفسار تواصل مع الأدمن:",
        "contact": "admin"
    },
    "item_sensi": {
        "title": "إعدادات حساسية و DPI 📲",
        "text": "📲 <b>أقوى إعدادات حساسية و DPI لهاتفك</b>\n\n✅ ضبط مخصص حسب نوع جهازك\n\n📩 تواصل مع الأدمن للحصول على الإعدادات:",
        "contact": "admin"
    },
    "item_regedit": {
        "title": "ملفات Regedit / Aimbot ⚙️",
        "text": "⚙️ <b>ملفات Regedit / Aimbot VIP</b>\n\n✅ تحسين دقة التصويب واستجابة الشاشة\n\n📩 للطلب تواصل مع الأدمن:",
        "contact": "admin"
    },
    "item_antiband": {
        "title": "حماية Anti-Ban 🛡️",
        "text": "🛡️ <b>ملفات الحماية Anti-Ban</b>\n\n✅ حماية قصوى لحسابك أثناء اللعب\n\n📩 للحصول عليها تواصل مع الأدمن:",
        "contact": "admin"
    },
}

PHONE_ITEMS = {
    "ph_lag": {
        "title": "حل مشكلة اللاغ والتقطيع (FPS Boost) 🚀",
        "text": "🚀 <b>حل مشكلة اللاغ والتقطيع ورفع الفريمات</b>\n\n✅ تحسين أداء المعالج وتقليل الحرارة أثناء اللعب.\n\n🛠️ للمساعدة والتطبيق تواصل مع الدعم الفني:",
        "contact": "support"
    },
    "ph_ban": {
        "title": "استرجاع الحسابات / فك الباند 🔓",
        "text": "🔓 <b>استرجاع الحسابات ومشاكل الباند</b>\n\n🛠️ تواصل مع فريق الدعم الفني لفحص حالتك:",
        "contact": "support"
    },
    "ph_storage": {
        "title": "تنظيف الذاكرة وتسريع الهاتف 🧹",
        "text": "🧹 <b>تنظيف الذاكرة وتسريع الهاتف</b>\n\n✅ تفريغ المساحة وتحسين سرعة الاستجابة.\n\n🛠️ تواصل مع الدعم الفني:",
        "contact": "support"
    },
    "ph_touch": {
        "title": "حل مشكلة ثقل اللمس والشاشة 📱",
        "text": "📱 <b>حل مشكلة ثقل اللمس وتأخر الاستجابة</b>\n\n🛠️ تواصل مع الدعم الفني للحصول على الحل المناسب لهاتفك:",
        "contact": "support"
    },
}

VIP_ITEMS = {
    "vip_root_guide": {
        "title": "كيفية تفعيل روت بشرح والتطبيقين ✅",
        "text": "✅ <b>شرح تفعيل الروت مع التطبيقين المطلوبين</b>\n\n👇 اضغط على الزر بالأسفل للدخول إلى الشرح الكامل في القناة:",
        "url": ROOT_GUIDE_URL,
        "url_text": "📖 مشاهدة الشرح والتطبيقين",
        "contact": "admin"
    },
    "vip_root_paid": {
        "title": "تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅",
        "text": "👑 <b>خدمة تفعيل الروت الخاصة (مدفوع)</b>\n\n✅ تفعيل آمن خطوة بخطوة مع متابعة شخصية بدون أي مشاكل.\n\n📩 للبدء والاتفاق تواصل معي مباشرة:",
        "contact": "admin"
    },
    "vip_promo": {
        "title": "هل تريد اشهار 🤔",
        "text": "📢 <b>خدمة الإشهار والترويج</b>\n\nهل لديك قناة، متجر، أو مشروع وتريد نشره؟\n📩 تواصل مع الأدمن للاتفاق على التفاصيل والأسعار:",
        "contact": "admin"
    },
    "vip_support": {
        "title": "هل تريد دعم لقناتك 🤔",
        "text": "🚀 <b>دعم القنوات وزيادة التفاعل</b>\n\n📩 تواصل مع الأدمن لمناقشة باقات الدعم المتاحة:",
        "contact": "admin"
    },
}

DEFAULT_PAYMENT_TEXT = (
    "💰 <b>طرق الدفع المتاحة في متجر MILANO VIP</b> 💳\n\n"
    "🇩🇿 <b>داخل الجزائر:</b>\n"
    "• بريدي موب (BaridiMob) / CCP\n"
    "• فليكسي (Djezzy / Ooredoo)\n\n"
    "🌍 <b>خارج الجزائر (باقي الدول):</b>\n"
    "• شحن جواهر فري فاير (Free Fire Diamonds)\n\n"
    "📩 لإتمام الدفع وتأكيد الطلب تواصل مع الأدمن:"
)

# ================= دوال مساعدة =================
def get_lang(user_id):
    return bot_data.get("user_langs", {}).get(str(user_id), "dz")

def t(user_id, key):
    lang = get_lang(user_id)
    return TEXTS.get(lang, TEXTS["dz"]).get(key, TEXTS["dz"].get(key, ""))

def is_admin(user):
    if ADMIN_ID and user.id == ADMIN_ID:
        return True
    if user.username and user.username.lower() == ADMIN_USERNAME.lower():
        return True
    return False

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

def get_item_cfg(item_id):
    return bot_data.get("items", {}).get(item_id, {})

def find_builtin_item(item_id):
    for cat_id, group in [("ff", FF_ITEMS), ("phone", PHONE_ITEMS), ("vip", VIP_ITEMS)]:
        if item_id in group:
            return cat_id, group[item_id]
    return None, None

def get_all_items_for_cat(cat_id):
    items = []
    if cat_id == "ff":
        for k, v in FF_ITEMS.items():
            items.append((k, v["title"], False))
    elif cat_id == "phone":
        for k, v in PHONE_ITEMS.items():
            items.append((k, v["title"], False))
    elif cat_id == "vip":
        for k, v in VIP_ITEMS.items():
            items.append((k, v["title"], False))
    for cid, cdata in bot_data.get("custom_items", {}).items():
        if cdata.get("cat_id") == cat_id:
            items.append((cid, cdata.get("title", "عنصر"), True))
    return items
    def render_screen(chat_id, msg_id, text, markup, photo=None, video=None):
    try:
        if video:
            if msg_id:
                try:
                    bot.delete_message(chat_id, msg_id)
                except Exception:
                    pass
            bot.send_video(chat_id, video, caption=text[:1024], reply_markup=markup)
            return
        if photo:
            if msg_id:
                try:
                    bot.delete_message(chat_id, msg_id)
                except Exception:
                    pass
            bot.send_photo(chat_id, photo, caption=text[:1024], reply_markup=markup)
            return
        if msg_id:
            try:
                bot.edit_message_text(
                    text, chat_id, msg_id,
                    reply_markup=markup,
                    disable_web_page_preview=True
                )
                return
            except Exception:
                try:
                    bot.delete_message(chat_id, msg_id)
                except Exception:
                    pass
        bot.send_message(chat_id, text, reply_markup=markup, disable_web_page_preview=True)
    except Exception:
        bot.send_message(chat_id, text, reply_markup=markup, disable_web_page_preview=True)

def sub_markup(user_id):
    m = types.InlineKeyboardMarkup()
    m.add(types.InlineKeyboardButton(t(user_id, "sub_btn"), url=CHANNEL_URL))
    m.add(types.InlineKeyboardButton(t(user_id, "check_sub"), callback_data="check_sub"))
    return m

def lang_markup(is_initial=False):
    m = types.InlineKeyboardMarkup(row_width=2)
    prefix = "init_lang_" if is_initial else "set_lang_"
    btns = [types.InlineKeyboardButton(name, callback_data=f"{prefix}{code}") for code, name in LANG_NAMES.items()]
    m.add(*btns)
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
    for cat_id, cat_info in bot_data.get("custom_cats", {}).items():
        lock_icon = " 🔒" if cat_info.get("code") else ""
        m.add(types.InlineKeyboardButton(f"{cat_info.get('title', 'قسم')}{lock_icon}", callback_data=f"ccat_{cat_id}"))
    m.add(types.InlineKeyboardButton(t(user_id, "lang_btn"), callback_data="open_lang"))
    return m

def send_welcome(chat_id, user_id, msg_id=None):
    if msg_id:
        try:
            bot.delete_message(chat_id, msg_id)
        except Exception:
            pass
    cfg = get_item_cfg("welcome")
    text = cfg.get("text") or t(user_id, "welcome")
    markup = main_menu_markup(user_id)
    if cfg.get("video"):
        bot.send_video(chat_id, cfg["video"], caption=text[:1024], reply_markup=markup)
        return
    if cfg.get("photo"):
        bot.send_photo(chat_id, cfg["photo"], caption=text[:1024], reply_markup=markup)
        return
    bot.send_message(chat_id, text, reply_markup=markup, disable_web_page_preview=True)

def show_category(chat_id, user_id, msg_id, cat_id):
    m = types.InlineKeyboardMarkup(row_width=1)
    items = get_all_items_for_cat(cat_id)
    for item_id, title, is_custom in items:
        cb = f"citem_{item_id}" if is_custom else item_id
        m.add(types.InlineKeyboardButton(title, callback_data=cb))
    m.add(types.InlineKeyboardButton(t(user_id, "back_main"), callback_data="main_menu"))
    render_screen(chat_id, msg_id, t(user_id, "choose_item"), m)

def show_item_detail(chat_id, user_id, msg_id, item_id, is_custom=False):
    if is_custom:
        cdata = bot_data.get("custom_items", {}).get(item_id)
        if not cdata:
            return
        cat_id = cdata.get("cat_id", "ff")
        title = cdata.get("title", "")
        text = cdata.get("text") or f"📌 <b>{title}</b>\n\n📩 للمزيد من التفاصيل تواصل مع الأدمن:"
        photo = cdata.get("photo")
        video = cdata.get("video")
        url = cdata.get("url")
        url_text = "🔗 فتح الرابط"
        contact = "admin"
    else:
        cat_id, base = find_builtin_item(item_id)
        if not base:
            return
        cfg = get_item_cfg(item_id)
        photo = cfg.get("photo")
        video = cfg.get("video")
        url = cfg.get("url") or base.get("url")
        url_text = base.get("url_text", "🔗 فتح الرابط")
        contact = base.get("contact", "admin")

        if item_id == "item_panel":
            if cfg.get("text"):
                text = cfg["text"]
            elif video:
                text = (
                    "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n"
                    "━━━━━━━━━━━━━━━━━━━━\n"
                    "🎥 <b>الشرح:</b> تفرج الفيديو الفوق باش تفهم طريقة التركيب.\n"
                    "📥 <b>التحميل:</b> اضغط على الزر لتحت باش تحمل الملف ديريكت.\n"
                    "━━━━━━━━━━━━━━━━━━━━"
                )
            else:
                text = (
                    "🔵 <b>ملفات بانل بصيغة sh | مجاني ☑️</b>\n"
                    "━━━━━━━━━━━━━━━━━━━━\n"
                    "📥 ملف البانل جاهز للتحميل المباشر.\n"
                    "👇 اضغط على زر التحميل بالأسفل للبدء.\n"
                    "━━━━━━━━━━━━━━━━━━━━"
                )
        else:
            text = cfg.get("text") or base.get("text", f"<b>{base['title']}</b>")

    m = types.InlineKeyboardMarkup(row_width=1)
    if url:
        m.add(types.InlineKeyboardButton(url_text, url=url))
    if contact == "support":
        m.add(types.InlineKeyboardButton(t(user_id, "contact_support"), url=SUPPORT_URL))
    else:
        m.add(types.InlineKeyboardButton(t(user_id, "contact_admin"), url=ADMIN_URL))

    back_cb = f"ccat_{cat_id}" if cat_id in bot_data.get("custom_cats", {}) else f"menu_{cat_id}"
    m.add(
        types.InlineKeyboardButton(t(user_id, "back_cat"), callback_data=back_cb),
        types.InlineKeyboardButton(t(user_id, "back_main"), callback_data="main_menu"),
    )
    render_screen(chat_id, msg_id, text, m, photo=photo, video=video)

@bot.message_handler(commands=["start"])
def handle_start(message):
    user = message.from_user
    track_user(user)
    admin_states.pop(user.id, None)
    code_states.pop(user.id, None)
    if not is_subscribed(user.id):
        bot.send_message(message.chat.id, t(user.id, "sub_req"), reply_markup=sub_markup(user.id))
        return
    bot.send_message(message.chat.id, "🌐 <b>Choose your language / اختر لغتك:</b>", reply_markup=lang_markup(is_initial=True))

def admin_main_markup():
    m = types.InlineKeyboardMarkup(row_width=2)
    m.add(
        types.InlineKeyboardButton("📝 تعديل الترحيب", callback_data="admedit_welcome"),
        types.InlineKeyboardButton("💳 تعديل طرق الدفع", callback_data="admedit_payment"),
    )
    m.add(
        types.InlineKeyboardButton("🎮 قسم فري فاير", callback_data="admcat_ff"),
        types.InlineKeyboardButton("📱 قسم الهاتف", callback_data="admcat_phone"),
    )
    m.add(
        types.InlineKeyboardButton("✨ قسم متميز", callback_data="admcat_vip"),
        types.InlineKeyboardButton("➕ إضافة قسم جديد", callback_data="adm_add_cat"),
    )
    for cat_id, cat_info in bot_data.get("custom_cats", {}).items():
        lock_icon = "🔒" if cat_info.get("code") else "📂"
        m.add(types.InlineKeyboardButton(f"{lock_icon} {cat_info.get('title', 'قسم')}", callback_data=f"admccat_{cat_id}"))
    m.add(
        types.InlineKeyboardButton("📢 إرسال إذاعة للكل", callback_data="adm_broadcast"),
        types.InlineKeyboardButton("📊 الإحصائيات", callback_data="adm_stats"),
    )
    return m

def show_admin_cat(chat_id, msg_id, cat_id, is_custom_cat=False):
    m = types.InlineKeyboardMarkup(row_width=1)
    items = get_all_items_for_cat(cat_id)
    for item_id, title, is_custom in items:
        prefix = "admcitem_" if is_custom else "admedit_"
        m.add(types.InlineKeyboardButton(f"✏️ {title}", callback_data=f"{prefix}{item_id}"))

    m.add(types.InlineKeyboardButton("➕ إضافة عنصر / زر جديد هنا", callback_data=f"admadd_{cat_id}"))
    if is_custom_cat:
        cat_info = bot_data.get("custom_cats", {}).get(cat_id, {})
        has_code = bool(cat_info.get("code"))
        code_btn_text = f"🔒 تغيير كود القسم (الحالي: {cat_info.get('code')})" if has_code else "🔒 وضع كود قفل لهذا القسم"
        m.add(types.InlineKeyboardButton(code_btn_text, callback_data=f"admcatcode_{cat_id}"))
        if has_code:
            m.add(types.InlineKeyboardButton("🔓 إزالة كود القفل", callback_data=f"admcatnocode_{cat_id}"))
        m.add(types.InlineKeyboardButton("🗑️ حذف هذا القسم بالكامل", callback_data=f"admdelcat_{cat_id}"))
    m.add(types.InlineKeyboardButton("🔙 رجوع للوحة الأدمن", callback_data="adm_home"))
    render_screen(chat_id, msg_id, "⚙️ <b>إدارة القسم:</b>\nاختر العنصر لتعديله أو أضف عنصراً جديداً:", m)

def show_admin_item_actions(chat_id, msg_id, item_id, is_custom=False):
    m = types.InlineKeyboardMarkup(row_width=2)
    kind = "c" if is_custom else "b"
    m.add(
        types.InlineKeyboardButton("📝 تغيير النص", callback_data=f"admact_text|{kind}|{item_id}"),
        types.InlineKeyboardButton("🖼️ إضافة / تغيير صورة", callback_data=f"admact_photo|{kind}|{item_id}"),
    )
    m.add(
        types.InlineKeyboardButton("🎥 إضافة / تغيير فيديو", callback_data=f"admact_video|{kind}|{item_id}"),
        types.InlineKeyboardButton("🔗 تغيير الرابط (URL)", callback_data=f"admact_url|{kind}|{item_id}"),
    )
    m.add(
        types.InlineKeyboardButton("🧹 مسح الصورة/الفيديو", callback_data=f"admact_clearmedia|{kind}|{item_id}"),
        types.InlineKeyboardButton("♻️ استعادة الافتراضي", callback_data=f"admact_reset|{kind}|{item_id}"),
    )
    if is_custom:
        m.add(types.InlineKeyboardButton("🗑️ حذف هذا العنصر", callback_data=f"admact_delitem|{item_id}"))
    m.add(types.InlineKeyboardButton("🔙 رجوع للوحة الأدمن", callback_data="adm_home"))
    render_screen(chat_id, msg_id, f"🛠️ <b>تعديل العنصر:</b> <code>{item_id}</code>", m)

@bot.message_handler(commands=["admin"])
def handle_admin(message):
    if not is_admin(message.from_user):
        bot.reply_to(message, "⛔ هذا الأمر خاص بالأدمن فقط.")
        return
    admin_states.pop(message.from_user.id, None)
    bot.send_message(message.chat.id, "👑 <b>لوحة تحكم الأدمن - MILANO VIP</b>", reply_markup=admin_main_markup())

@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    user = call.from_user
    chat_id = call.message.chat.id
    msg_id = call.message.message_id
    data = call.data
    track_user(user)

    if data == "check_sub":
        if is_subscribed(user.id):
            bot.answer_callback_query(call.id, "✅ تم التحقق!")
            render_screen(chat_id, msg_id, "🌐 <b>Choose your language / اختر لغتك:</b>", lang_markup(is_initial=True))
        else:
            bot.answer_callback_query(call.id, t(user.id, "not_sub"), show_alert=True)
        return

    if not is_subscribed(user.id):
        bot.answer_callback_query(call.id, t(user.id, "not_sub"), show_alert=True)
        return

    if data.startswith("init_lang_"):
        lang = data.replace("init_lang_", "")
        bot_data["user_langs"][str(user.id)] = lang
        save_data()
        bot.answer_callback_query(call.id, "✅")
        send_welcome(chat_id, user.id, msg_id=msg_id)
        return

    if data.startswith("set_lang_"):
        lang = data.replace("set_lang_", "")
        bot_data["user_langs"][str(user.id)] = lang
        save_data()
        bot.answer_callback_query(call.id, "✅")
        render_screen(chat_id, msg_id, t(user.id, "welcome"), main_menu_markup(user.id))
        return

    if data == "open_lang":
        render_screen(chat_id, msg_id, t(user.id, "choose_lang"), lang_markup(is_initial=False))
        return

    if data == "main_menu":
        code_states.pop(user.id, None)
        render_screen(chat_id, msg_id, t(user.id, "welcome"), main_menu_markup(user.id))
        return

    if data in ["menu_ff", "menu_phone", "menu_vip"]:
        cat_id = data.replace("menu_", "")
        show_category(chat_id, user.id, msg_id, cat_id)
        return

    if data == "menu_payment":
        cfg = get_item_cfg("payment")
        text = cfg.get("text") or DEFAULT_PAYMENT_TEXT
        m = types.InlineKeyboardMarkup(row_width=1)
        m.add(
            types.InlineKeyboardButton(t(user.id, "contact_admin"), url=ADMIN_URL),
            types.InlineKeyboardButton(t(user.id, "back_main"), callback_data="main_menu"),
        )
        render_screen(chat_id, msg_id, text, m, photo=cfg.get("photo"), video=cfg.get("video"))
        return

    if data.startswith("ccat_"):
        cat_id = data.replace("ccat_", "")
        cat_info = bot_data.get("custom_cats", {}).get(cat_id)
        if not cat_info:
            bot.answer_callback_query(call.id, "❌ القسم غير موجود.")
            return
        cat_code = cat_info.get("code")
        if cat_code and cat_id not in unlocked_cats.get(user.id, set()):
            code_states[user.id] = cat_id
            m = types.InlineKeyboardMarkup(row_width=1)
            m.add(
                types.InlineKeyboardButton(t(user.id, "contact_admin"), url=ADMIN_URL),
                types.InlineKeyboardButton(t(user.id, "back_main"), callback_data="main_menu"),
            )
            render_screen(chat_id, msg_id, t(user.id, "enter_cat_code"), m)
            return
        show_category(chat_id, user.id, msg_id, cat_id)
        return

    cat_of_item, _ = find_builtin_item(data)
    if cat_of_item:
        show_item_detail(chat_id, user.id, msg_id, data, is_custom=False)
        return

    if data.startswith("citem_"):
        item_id = data.replace("citem_", "")
        cdata = bot_data.get("custom_items", {}).get(item_id)
        if not cdata:
            return
        cat_id = cdata.get("cat_id")
        cat_info = bot_data.get("custom_cats", {}).get(cat_id, {})
        if cat_info.get("code") and cat_id not in unlocked_cats.get(user.id, set()):
            code_states[user.id] = cat_id
            m = types.InlineKeyboardMarkup(row_width=1)
            m.add(
                types.InlineKeyboardButton(t(user.id, "contact_admin"), url=ADMIN_URL),
                types.InlineKeyboardButton(t(user.id, "back_main"), callback_data="main_menu"),
            )
            render_screen(chat_id, msg_id, t(user.id, "enter_cat_code"), m)
            return
        show_item_detail(chat_id, user.id, msg_id, item_id, is_custom=True)
        return

    if data.startswith("adm") and not is_admin(user):
        bot.answer_callback_query(call.id, "⛔ للأدمن فقط", show_alert=True)
        return

    if data == "adm_home":
        admin_states.pop(user.id, None)
        render_screen(chat_id, msg_id, "👑 <b>لوحة تحكم الأدمن - MILANO VIP</b>", admin_main_markup())
        return

    if data == "adm_stats":
        total_users = len(bot_data.get("users", []))
        total_cats = len(bot_data.get("custom_cats", {}))
        total_citems = len(bot_data.get("custom_items", {}))
        bot.answer_callback_query(
            call.id,
            f"👥 المستخدمين: {total_users}\n📂 الأقسام المخصصة: {total_cats}\n📌 العناصر المخصصة: {total_citems}",
            show_alert=True
        )
        return

    if data == "adm_broadcast":
        admin_states[user.id] = {"action": "broadcast"}
        bot.send_message(chat_id, "📢 أرسل الآن الرسالة التي تريد إذاعتها لجميع مستخدمي البوت:")
        return

    if data == "adm_add_cat":
        admin_states[user.id] = {"action": "add_cat"}
        bot.send_message(chat_id, "📂 أرسل اسم القسم الجديد الذي تريد إضافته للقائمة الرئيسية:")
        return

    if data.startswith("admcat_"):
        cat_id = data.replace("admcat_", "")
        show_admin_cat(chat_id, msg_id, cat_id, is_custom_cat=False)
        return

    if data.startswith("admccat_"):
        cat_id = data.replace("admccat_", "")
        show_admin_cat(chat_id, msg_id, cat_id, is_custom_cat=True)
        return

    if data.startswith("admadd_"):
        cat_id = data.replace("admadd_", "")
        admin_states[user.id] = {"action": "add_item", "target": cat_id}
        bot.send_message(chat_id, "➕ أرسل اسم الزر / العنصر الجديد لإضافته لهذا القسم:")
        return

    if data.startswith("admcatcode_"):
        cat_id = data.replace("admcatcode_", "")
        admin_states[user.id] = {"action": "set_cat_code", "target": cat_id}
        bot.send_message(chat_id, "🔒 أرسل كود الدخول الجديد لهذا القسم:")
        return

    if data.startswith("admcatnocode_"):
        cat_id = data.replace("admcatnocode_", "")
        if cat_id in bot_data.get("custom_cats", {}):
            bot_data["custom_cats"][cat_id].pop("code", None)
            save_data()
        bot.answer_callback_query(call.id, "🔓 تم إزالة الكود عن القسم!")
        show_admin_cat(chat_id, msg_id, cat_id, is_custom_cat=True)
        return

    if data.startswith("admdelcat_"):
        cat_id = data.replace("admdelcat_", "")
        bot_data.get("custom_cats", {}).pop(cat_id, None)
        to_del = [k for k, v in bot_data.get("custom_items", {}).items() if v.get("cat_id") == cat_id]
        for k in to_del:
            bot_data["custom_items"].pop(k, None)
        save_data()
        bot.answer_callback_query(call.id, "🗑️ تم حذف القسم!")
        render_screen(chat_id, msg_id, "👑 <b>لوحة تحكم الأدمن - MILANO VIP</b>", admin_main_markup())
        return

    if data.startswith("admedit_"):
        item_id = data.replace("admedit_", "")
        show_admin_item_actions(chat_id, msg_id, item_id, is_custom=False)
        return

    if data.startswith("admcitem_"):
        item_id = data.replace("admcitem_", "")
        show_admin_item_actions(chat_id, msg_id, item_id, is_custom=True)
        return

    if data.startswith("admact_"):
        parts = data.split("|")
        act = parts[0].replace("admact_", "")
        if act == "delitem":
            item_id = parts[1]
            bot_data.get("custom_items", {}).pop(item_id, None)
            save_data()
            bot.answer_callback_query(call.id, "🗑️ تم حذف العنصر!")
            render_screen(chat_id, msg_id, "👑 <b>لوحة تحكم الأدمن - MILANO VIP</b>", admin_main_markup())
            return

        kind, item_id = parts[1], parts[2]
        is_custom = (kind == "c")

        if act == "clearmedia":
            if is_custom and item_id in bot_data["custom_items"]:
                bot_data["custom_items"][item_id].pop("photo", None)
                bot_data["custom_items"][item_id].pop("video", None)
            elif item_id in bot_data["items"]:
                bot_data["items"][item_id].pop("photo", None)
                bot_data["items"][item_id].pop("video", None)
            save_data()
            bot.answer_callback_query(call.id, "🧹 تم مسح الوسائط!")
            return

        if act == "reset":
            if not is_custom:
                bot_data["items"].pop(item_id, None)
                save_data()
            bot.answer_callback_query(call.id, "♻️ تم استعادة الإعداد الافتراضي!")
            return

        prompts = {
            "text": "📝 أرسل النص الجديد الآن:",
            "photo": "🖼️ أرسل الصورة الجديدة الآن:",
            "video": "🎥 أرسل الفيديو الجديد الآن:",
            "url": "🔗 أرسل الرابط الجديد الآن (يبدأ بـ https://):",
        }
        admin_states[user.id] = {"action": f"edit_{act}", "target": item_id, "is_custom": is_custom}
        bot.send_message(chat_id, prompts.get(act, "أرسل القيمة الجديدة:"))
        return

@bot.message_handler(content_types=["text", "photo", "video"])
def handle_inputs(message):
    user = message.from_user
    chat_id = message.chat.id
    track_user(user)

    if is_admin(user) and user.id in admin_sta
