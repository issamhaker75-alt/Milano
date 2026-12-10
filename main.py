import telebot

TOKEN = '8883896005:AAFMQfV5MjQLyh-bdTVYAAzzIaibzrWsGLE'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "مرحباً بك!")

bot.infinity_polling()
