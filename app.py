import os
import threading
import telebot
from flask import Flask

TOKEN = "8830183173:AAFuBpa5WiY2ghE7Gx_L0qisOPGNlk8EILo"
bot = telebot.TeleBot(TOKEN)
server = Flask(__name__)

@server.route('/')
def home():
    return "Music Remover Bot is alive"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🟢 بوت عزل الموسيقى يعمل الآن بنجاح ومستقر 100% على Render!")

def run_bot():
    while True:
        try:
            bot.infinity_polling(timeout=90, long_polling_timeout=40)
        except Exception as e:
            print(f"إعادة محاولة الاتصال بسبب: {e}")

# تشغيل البوت في الخلفية لمنع توقف السيرفر
threading.Thread(target=run_bot, daemon=True).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    server.run(host="0.0.0.0", port=port)

