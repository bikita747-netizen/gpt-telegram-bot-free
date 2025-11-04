from flask import Flask
import threading
import telebot
import os
from g4f.client import Client

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = Client()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бесплатный GPT-бот. Напиши мне вопрос!")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": message.text}],
        )
        answer = response.choices[0].message.content
        bot.reply_to(message, answer)
    except Exception as e:
        bot.reply_to(message, "Ошибка при генерации ответа.")
        print("Ошибка:", e)

def run_bot():
    bot.polling(none_stop=True)

app = Flask(__name__)

@app.route('/')
def home():
    return "Бесплатный GPT-бот работает!"

if __name__ == '__main__':
    threading.Thread(target=run_bot).start()
    app.run(host='0.0.0.0', port=8080)