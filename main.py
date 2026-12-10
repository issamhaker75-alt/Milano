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

WELCOME_TEXT = (
    "👑 <b>مرحباً بكم في متجر MILANO VIP 🛑</b>\n\n"
    "✨ هنا لا تتعامل مع مجرد بوت عادي، بل مع <b>منصتك المتكاملة</b> لعالم الاحتراف!\n\n"
    "🔥 <b>لماذا MILANO VIP؟</b>\n"
    "• متاح لخدمتك على مدار الساعة <b>24/24</b> بدون توقف.\n"
    "• يجمع لك أقوى الملفات، الأكواد، والخدمات الحصرية بأعلى جودة.\n"
    "• يقدم حلولاً فورية ومجربة لجميع مشاكل الهاتف واللعبة.\n"
    "• يتطور باستمرار خطوة بخطوة ليمنحك دائماً الأفضل والأقوى.\n\n"
    "👇 <i>اختر القسم الذي يناسبك من القائمة بالأسفل:</i>"
)

CONTACT_TEXT = (
    "\n\nتواصل معي في هذا حساب ابعتلي رسالة سوف يتم رد عليك في أقرب وقت ✅\n"
    f"يوزر حساب {ADMIN_USERNAME}"
)

SUPPORT_CONTACT_TEXT = (
    "\n\nتواصل مع هذا الحساب لحل مشكلتك وسيتم الرد عليك في أقرب وقت ✅\n"
    f"يوزر حساب {SUPPORT_USERNAME}"
)

PAYMENT_TEXT = (
    "💰💳 <b>طرق الدفع المتوفرة في متجر MILANO VIP</b>\n\n"
    "🇩🇿 <b>بالنسبة لدولة الجزائر:</b>\n"
    "نستقبل طرق الدفع التالية ⬇️\n"
    "• بريدي موب (BaridiMob / CCP) 💳\n"
    "• شحن رصيد فليكسي (شريحة جازي / أوريدو) 📱\n\n"
    "🌍 <b>بالنسبة لجميع البلدان الأخرى:</b>\n"
    "• استقبال الدفع عبر <b>شحن جواهر لعبة فري فاير</b> ✅\n\n"
    f"📩 لإتمام عملية الدفع تواصل مباشرة مع الإدارة: {ADMIN_USERNAME}"
)


def is_subscribed(user_id: int) -> bool:
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception:
        return False


def subscription_keyboard() -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📢 اشترك في القناة أولاً", url=CHANNEL_URL))
    markup.add(InlineKeyboardButton("✅ تحققت من الاشتراك", callback_data="check_sub"))
    return markup


def main_menu_keyboard() -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🎮 قسم زيت فري فاير والأكواد (VIP) 👑", callback_data="menu_ff"),
        InlineKeyboardButton("📱 قسم حلول مشاكل الهاتف واللعبة 🛠️", callback_data="menu_phone"),
        InlineKeyboardButton("تصنيف متميز ✨👑", callback_data="menu_vip"),
        InlineKeyboardButton("طرق الدفع 💰💳", callback_data="menu_payment"),
    )
    markup.row(
        InlineKeyboardButton("📢 قناة المتجر", url=CHANNEL_URL),
        InlineKeyboardButton("💬 تواصل مع الإدارة", url=ADMIN_URL),
    )
    return markup


def ff_menu_keyboard() -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("زيت بروت بدون باند ولا بلاك ليست | مدفوع ✅", callback_data="item_brute"),
        InlineKeyboardButton("اكواد دريب كلين 🟣 | مدفوع ✅", callback_data="item_drip"),
        InlineKeyboardButton("اكواد باتو تيم 🟠 | مدفوع ✅", callback_data="item_bato"),
        InlineKeyboardButton("اكواد ايم هاك 🔴 | مدفوع ✅", callback_data="item_aim"),
        InlineKeyboardButton("ملفات بانل بصيغة sh 🔵 | مجاني ☑️", callback_data="item_panel"),
        InlineKeyboardButton("بوت مقابر 🔥☠️ | مدفوع ✅", callback_data="item_maqaber"),
        InlineKeyboardButton("🔙 رجوع للقائمة الرئيسية", callback_data="back_main"),
    )
    return markup


def phone_menu_keyboard() -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("حل عدم تثبيت روت في هاتف 🛑", callback_data="fix_root"),
        InlineKeyboardButton("حل عدم اشتغال هكر في هاتف 🛑", callback_data="fix_hack"),
        InlineKeyboardButton("حل عدم اشتغال VPN بشكل صحيح 🛑", callback_data="fix_vpn"),
        InlineKeyboardButton("حل مشكلة خروج تلقائي من لعبة 🛑", callback_data="fix_crash"),
        InlineKeyboardButton("🔙 رجوع للقائمة الرئيسية", callback_data="back_main"),
    )
    return markup


def vip_menu_keyboard() -> InlineKeyboardMarkup:
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("كيفية تفعيل روت بشرح والتطبيقين ✅", callback_data="vip_root_guide"),
        InlineKeyboardButton("تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅", callback_data="vip_root_paid"),
        InlineKeyboardButton("🔙 رجوع للقائمة الرئيسية", callback_data="back_main"),
    )
    return markup


FF_ITEMS = {
    "item_brute": "<b>زيت بروت بدون باند ولا بلاك ليست | مدفوع ✅</b>",
    "item_drip": "<b>اكواد دريب كلين 🟣 | مدفوع ✅</b>",
    "item_bato": "<b>اكواد باتو تيم 🟠 | مدفوع ✅</b>",
    "item_aim": "<b>اكواد ايم هاك 🔴 | مدفوع ✅</b>",
    "item_panel": "<b>ملفات بانل بصيغة sh 🔵 | مجاني ☑️</b>",
    "item_maqaber": "<b>بوت مقابر 🔥☠️ | مدفوع ✅</b>",
}

PHONE_FIXES = {
    "fix_root": "<b>حل عدم تثبيت روت في هاتف 🛑</b>",
    "fix_hack": "<b>حل عدم اشتغال هكر في هاتف 🛑</b>",
    "fix_vpn": "<b>حل عدم اشتغال VPN بشكل صحيح 🛑</b>",
    "fix_crash": "<b>حل مشكلة خروج تلقائي من لعبة 🛑</b>",
}


def send_welcome(chat_id: int):
    try:
        with open(START_IMAGE, "rb") as photo:
            bot.send_photo(chat_id, photo)
    except FileNotFoundError:
        pass

    bot.send_message(
        chat_id,
        WELCOME_TEXT,
        parse_mode="HTML",
        reply_markup=main_menu_keyboard(),
    )


@bot.message_handler(commands=["start"])
def handle_start(message):
    if not is_subscribed(message.from_user.id):
        bot.send_message(
            message.chat.id,
            "🔒 <b>عذراً، يجب عليك الاشتراك في القناة أولاً لاستخدام البوت:</b>",
            parse_mode="HTML",
            reply_markup=subscription_keyboard(),
        )
        return

    send_welcome(message.chat.id)


@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    if call.data == "check_sub":
        if is_subscribed(call.from_user.id):
            bot.answer_callback_query(call.id, "تم التحقق من الاشتراك بنجاح ✅")
            bot.delete_message(call.message.chat.id, call.message.message_id)
            send_welcome(call.message.chat.id)
        else:
            bot.answer_callback_query(
                call.id,
                "❌ لم تشترك في القناة بعد! اشترك ثم أعد المحاولة.",
                show_alert=True,
            )
        return

    if not is_subscribed(call.from_user.id):
        bot.answer_callback_query(call.id, "يجب الاشتراك في القناة أولاً!", show_alert=True)
        return

    if call.data == "menu_ff":
        bot.edit_message_text(
            "🎮 <b>قسم تصنيف زيت فري فاير والأكواد</b>\n\nاختر المنتج المطلوب:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=ff_menu_keyboard(),
        )
    elif call.data == "menu_phone":
        bot.edit_message_text(
            "📱 <b>قسم حلول مشاكل الهاتف واللعبة</b>\n\nاختر المشكلة التي تواجهك:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=phone_menu_keyboard(),
        )
    elif call.data == "menu_vip":
        bot.edit_message_text(
            "✨👑 <b>تصنيف متميز</b>\n\nاختر الخدمة التي تناسبك:",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=vip_menu_keyboard(),
        )
    elif call.data == "menu_payment":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("💬 تواصل لإتمام الدفع", url=ADMIN_URL),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="back_main"),
        )
        bot.edit_message_text(
            PAYMENT_TEXT,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data == "back_main":
        bot.edit_message_text(
            WELCOME_TEXT,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=main_menu_keyboard(),
        )
    elif call.data in FF_ITEMS:
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("💬 مراسلة الحساب مباشرة", url=ADMIN_URL),
            InlineKeyboardButton("🔙 رجوع لقسم فري فاير", callback_data="menu_ff"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="back_main"),
        )
        bot.edit_message_text(
            FF_ITEMS[call.data] + CONTACT_TEXT,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data in PHONE_FIXES:
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("💬 مراسلة الدعم الفني مباشرة", url=SUPPORT_URL),
            InlineKeyboardButton("🔙 رجوع لمشاكل الهاتف", callback_data="menu_phone"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="back_main"),
        )
        bot.edit_message_text(
            PHONE_FIXES[call.data] + SUPPORT_CONTACT_TEXT,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data == "vip_root_guide":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("📖 فتح الشرح والتطبيقين", url=ROOT_GUIDE_URL),
            InlineKeyboardButton("🔙 رجوع للتصنيف المتميز", callback_data="menu_vip"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="back_main"),
        )
        bot.edit_message_text(
            f"<b>كيفية تفعيل روت بشرح والتطبيقين ✅</b>\n\nاضغط على الرابط أو الزر بالأسفل لفتح الشرح والتطبيقين:\n{ROOT_GUIDE_URL}",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )
    elif call.data == "vip_root_paid":
        markup = InlineKeyboardMarkup(row_width=1)
        markup.add(
            InlineKeyboardButton("💬 مراسلة الحساب مباشرة", url=ADMIN_URL),
            InlineKeyboardButton("🔙 رجوع للتصنيف المتميز", callback_data="menu_vip"),
            InlineKeyboardButton("🏠 القائمة الرئيسية", callback_data="back_main"),
        )
        bot.edit_message_text(
            "<b>تفعيل الروت مع محادثتي انا وبدون اي مشاكل (مدفوع) ✅</b>" + CONTACT_TEXT,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode="HTML",
            reply_markup=markup,
        )


print("Bot is running...")
bot.infinity_polling()
