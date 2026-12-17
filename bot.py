9027655362:AAEVjscjT9zfsxN0efJe0ap4QGbVthhQ7kg
import telebot
bot = telebot.TeleBot('9027655362:AAEVjscjT9zfsxN0efJe0ap4QGbVthhQ7kg')
@bot.message_handler(commands=['start'])
def send(message):
bot.reply_to(message, 'مرحباً')
bot.polling()
