import telebot
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')

if not TOKEN:
    print('Token not found!')
    exit()

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def welcome_message(message):
    bot.reply_to(message, 'Hello! I am simple echo bot. Send me any message and I will repeat it back to you.')

@bot.message_handler(commands=['info'])
def info_handler(message):
    chat_id = message.chat.id
    user_id = message.from_user.id
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name
    user_name = message.from_user.username
    message_text = message.text

    print(chat_id, user_id, first_name, last_name, user_name, message_text )
    bot.send_message(chat_id, f'Hell0, {first_name}!')

@bot.message_handler(func=lambda message: message.text.startswith('hell0'))
def hell0_handler(message):
    bot.reply_to(message, 'Hell0')

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

if __name__ == '__main__':
    print("Bot is running...")
    bot.infinity_polling()