import telebot
import os
from flask import Flask
from threading import Thread
# O'zimiz yozgan modullarni chaqiramiz
from config import BOT_TOKEN
from handlers import register_handlers

# 1. Render platformasi uchun kichik Web-server
# Bu botning "tirik" ekanligini Renderga bildirib turadi
app = Flask('')

@app.route('/')
def home():
    return "Bot tirik va ishlamoqda! 🚀"

def run_web():
    # Render PORT-ni o'zi avtomat beradi, agar bo'lmasa 8080 ishlaydi
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    # Web-serverni asosiy botdan alohida oqimda yurgizamiz
    t = Thread(target=run_web)
    t.start()

# 2. Telegram Botni sozlash
# Tokenni config.py dan olamiz
bot = telebot.TeleBot(BOT_TOKEN)

# Hamma funksiyalarni (handlerni) botga ulaymiz
register_handlers(bot)

if __name__ == "__main__":
    print("------------------------------------")
    print("🚀 GeoFinder Bot Renderda ishga tushdi!")
    print("🛰 Manzil va ob-havo xizmati tayyor.")
    print("------------------------------------")
    
    # Render "uyquga" ketmasligi uchun Web-serverni yoqamiz
    keep_alive()
    
    # Botni tinimsiz ishlash rejimiga tushiramiz
    try:
        bot.infinity_polling(timeout=10, long_polling_timeout=5)
    except Exception as e:
        print(f"Pollingda xato: {e}")