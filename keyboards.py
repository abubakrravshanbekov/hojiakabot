from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_start_keyboard():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("📍 Joylashuvni ulashish", request_location=True))
    kb.add(KeyboardButton("🔍 Nom bilan qidirish (Yordam)"))
    return kb

def get_categories_keyboard(lat, lon):
    kb = InlineKeyboardMarkup(row_width=2)
    # Ovqatlanish va boshqa servislar kengaytirildi
    categories = {
        "🍱 Choyxona": "restaurant",
        "🍔 Fastfud": "fast_food",
        "🍲 Milliy taomlar/Oshxona": "food",
        "🍽 Restoran": "cafe",
        "🕌 Masjid": "place_of_worship",
        "💊 Dorixona": "pharmacy",
        "🏦 Bank/Bankomat": "bank",
        "🏥 Kasalxona": "hospital",
        "🛒 Supermarket": "supermarket",
        "⛽ Zapravka": "fuel",
        "🛠 Avtoservis": "car_repair",
        "🌳 Park/Dam olish": "park"
    }
    
    buttons = [InlineKeyboardButton(name, callback_data=f"cat|{code}|{lat}|{lon}") for name, code in categories.items()]
    kb.add(*buttons)
    
    # O'zimiz yozish uchun tugma
    kb.add(InlineKeyboardButton("✍️ Boshqa joyni yozib qidirish", callback_data=f"manual_search|{lat}|{lon}"))
    return kb