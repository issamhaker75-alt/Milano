import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ضع توكن البوت هنا من BotFather
BOT_TOKEN = "8883896005:AAFMQfV5MjQLyh-bdTVYAAzzIaibzrWsGLE"
CHANNEL_USERNAME = "@MILANO_OFFICIEL"
CHANNEL_URL = "https://t.me/MILANO_OFFICIEL"

bot = telebot.TeleBot(BOT_TOKEN)

WELCOME_TEXT = (
    "مرحبا بكم في متجر MILANO VIP 🛑👑\n\n"
    "هذا البوت ليس مجرد بوت عادي بل بوت يبيع هكرات ويشرح اي مشكله تعاني منها "
    "من الهاتف او من هكر في اللعبه التي تستخدمه بوت مفتوح 24 ساعه اعلى 24 ساعه "
    "ما عليك الا استخدامه عندما تحتاجه سوف يبدا تطور البوت خطوه بخطوه او درجه بدرجه "
    "وسوف يكون باذن الله اقوى بوت هو بوت MILANO VIP 🤫❤️‍🔥"
)


def is_subscribed(user_id: int) -> bool:
    """التحقق من اشتراك المستخدم في القناة"""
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

    # قسم تصنيف زيت فري فاير
    markup.add(InlineKeyboardButton("━━ 🎮 تصنيف زيت فري فاير ━━", callback_data="none"))
    markup.add(
        InlineKeyboardButton("زيت بروت بدون باند ولا بلاك ليست مدفوع ✅", callback_data="item_brute"),
        InlineKeyboardButton("اكواد دريب كلين 🟣 مدفوع ✅", callback_data="item_drip"),
        InlineKeyboardButton("اكواد باتو تيم 🟠 مدفوع ✅", callback_data="item_bato"),
        InlineKeyboardButton("اكواد ايم هاك 🔴مدفوع ✅", callback_data="item_aim"),
        InlineKeyboardButton("ملفات بانل بصيغة sh 🔵 مجاني ☑️", callback_data="item_panel"),
        InlineKeyboardButton("بوت مقابر 🔥☠️ مدفوع ✅", callback_data="item_maqaber"),
    )

    # قسم مشاكل الهاتف
    markup.add(InlineKeyboardButton("━━ 📱 مشاكل الهاتف ⬇️ ━━", callback_data="none"))
    markup.add(
        InlineKeyboardButton("حل عدم تثبيت روت في هاتف 🛑", callback_data="fix_root"),
        InlineKeyboardButton("حل عدم اشتغال هكر في هاتف 🛑", callback_data="fix_hack"),
        InlineKeyboardButton("حل عدم اشتغال vpn بشكل صحيح 🛑", callback_data="fix_vpn"),
        InlineKeyboardButton("حل مشكلة خروج تلقائي من لعبة 🛑", callback_data="fix_crash"),
    )

    return markup


# الردود الخاصة بكل زر (يمكنك تعديلها وإضافة الشروحات أو روابط الشراء والتواصل)
RESPONSES = {
    "item_brute": "زيت بروت بدون باند ولا بلاك ليست مدفوع ✅\n\nللطلب والاستفسار تواصل مع الإدارة.",
    "item_drip": "اكواد دريب كلين 🟣 مدفوع ✅\n\nللطلب والاستفسار تواصل مع الإدارة.",
    "item_bato": "اكواد باتو تيم 🟠 مدفوع ✅\n\nللطلب والاستفسار تواصل مع الإدارة.",
    "item_aim": "اكواد ايم هاك 🔴مدفوع ✅\n\nللطلب والاستفسار تواصل مع الإدارة.",
    "item_panel": "ملفات بانل بصيغة sh 🔵 مجاني ☑️\n\nأرفق هنا رابط الملف أو أرسله مباشرة للمستخدم.",
    "item_maqaber": "بوت مقابر 🔥☠️ مدفوع ✅\n\nللطلب والاستفسار تواصل مع الإدارة.",
    "fix_root": "حل عدم تثبيت روت في هاتف 🛑\n\nاكتب هنا خطوات حل مشكلة الروت.",
    "fix_hack": "حل عدم اشتغال هكر في هاتف 🛑\n\nاكتب هنا خطوات حل مشكلة التشغيل.",
    "fix_vpn": "حل عدم اشتغال vpn بشكل صحيح 🛑\n\nاكتب هنا خطوات حل مشكلة الـ VPN.",
    "fix_crash": "حل مشكلة خروج تلقائي من لعبة 🛑\n\nاكتب هنا خطوات حل مشكلة الخروج التلقائي.",
}


@bot.message_handler(commands=["start"])
def handle_start(message):
    user_id = message.from_user.id
    if not is_subscribed(user_id):
        bot.send_message(
            message.chat.id,
            "🔒 عذراً، يجب عليك الاشتراك في القناة أولاً لاستخدام البوت:",
            reply_markup=subscription_keyboard(),
        )
        return

    bot.send_message(
        message.chat.id,
        WELCOME_TEXT,
        reply_markup=main_menu_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    if call.data == "check_sub":
        if is_subscribed(call.from_user.id):
            bot.answer_callback_query(call.id, "تم التحقق من الاشتراك بنجاح ✅")
            bot.edit_message_text(
                WELCOME_TEXT,
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=main_menu_keyboard(),
            )
        else:
            bot.answer_callback_query(
                call.id,
                "❌ لم تشترك في القناة بعد! اشترك ثم أعد المحاولة.",
                show_alert=True,
            )
        return

    if call.data == "none":
        bot.answer_callback_query(call.id)
        return

    if not is_subscribed(call.from_user.id):
        bot.answer_callback_query(call.id, "يجب الاشتراك في القناة أولاً!", show_alert=True)
        return

    if call.data in RESPONSES:
        back_markup = InlineKeyboardMarkup()
        back_markup.add(InlineKeyboardButton("🔙 رجوع للقائمة الرئيسية", callback_data="back_main"))
        bot.edit_message_text(
            RESPONSES[call.data],
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=back_markup,
        )
    elif call.data == "back_main":
        bot.edit_message_text(
            WELCOME_TEXT,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=main_menu_keyboard(),
        )


print("Bot is running...")
bot.infinity_polling()
        
