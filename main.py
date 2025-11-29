from telebot import TeleBot

bot = TeleBot('8346499257:AAF6ei686uuiCNEghjBrUiX5e_0uVfKaUr8')

@bot.message_handler(commands=['start' , 'help'])
def start(message):
    bot.send_message(message.chat.id, 'hello')

@bot.message_handler(commands=['time'])
def start(message):
    import time
    t = time.localtime()
    tt = f'{t.tm_hour}:{t.tm_min}:{t.tm_sec}'
    bot.send_message(message.chat.id, f'время - {tt}')







print('бот запущен')
bot.infinity_polling()