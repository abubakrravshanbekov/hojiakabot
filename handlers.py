import telebot
import random
from services import get_location_name, search_nearby, get_weather
from keyboards import get_start_keyboard, get_categories_keyboard
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

GREETINGS = ["Hojiaka", "Bratim", "Usta", "Qadrdonim", "Jigarim"]
user_locations = {}

def register_handlers(bot: telebot.TeleBot):
    
    @bot.message_handler(commands=['start'])
    def start_cmd(message):
        greet = random.choice(GREETINGS)
        bot.send_message(
            message.chat.id, 
            f"Assalomu alaykum, {greet}! 👋\nJoylashuvingizni yuborsangiz, hamma joyni topib beraman.", 
            reply_markup=get_start_keyboard()
        )

    @bot.message_handler(content_types=['location'])
    def handle_location(message):
        lat, lon = message.location.latitude, message.location.longitude
        user_locations[message.chat.id] = (lat, lon)
        
        area = get_location_name(lat, lon)
        weather = get_weather(lat, lon)
        greet = random.choice(GREETINGS)
        
        text = (
            f"Baraka toping! Hozir <b>{area}</b> atrofidasiz.\n\n"
            f"🌤 {weather}\n\n"
            f"{greet}, nima qidiramiz? Pastdagi tugmalardan tanlang yoki joy nomini yozib yuboring:"
        )
        bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=get_categories_keyboard(lat, lon))

    @bot.message_handler(func=lambda message: message.chat.id in user_locations)
    def text_search(message):
        if message.text == "🔍 Nom bilan qidirish (Yordam)":
            bot.send_message(message.chat.id, "Shunchaki qidirayotgan joyingiz nomini yozing. Masalan: 'Anhor kafe'.")
            return

        lat, lon = user_locations[message.chat.id]
        bot.send_message(message.chat.id, f"Hozir, '{message.text}' bo'yicha yaqin atrofdan qidiryapman... 🚀")
        process_search(bot, message.chat.id, message.text, lat, lon)

    @bot.callback_query_handler(func=lambda call: True)
    def callback_handler(call):
        if call.data.startswith("send_loc|"):
            _, plat, plon = call.data.split("|")
            bot.send_location(call.message.chat.id, latitude=float(plat), longitude=float(plon))
            return

        if call.data.startswith("manual_search|"):
            bot.send_message(call.message.chat.id, "Marhamat, qidirayotgan joyingiz nomini yozing:")
            return

        if call.data.startswith("cat|"):
            parts = call.data.split("|")
            process_search(bot, call.message.chat.id, parts[1], float(parts[2]), float(parts[3]))

def process_search(bot, chat_id, query, lat, lon):
    results = search_nearby(query, lat, lon)
    if not results:
        bot.send_message(chat_id, "E, hojiaka, bu nom bilan hech narsa topolmadim. 😕")
        return

    bot.send_message(chat_id, f"Mana, {random.choice(GREETINGS)}, topilgan natijalar: 👇")
    for place in results[:5]:
        name = place.get('display_name').split(',')[0]
        p_lat, p_lon = place['lat'], place['lon']
        
        kb = InlineKeyboardMarkup()
        kb.add(InlineKeyboardButton("📍 Lokatsiyani yuborish", callback_data=f"send_loc|{p_lat}|{p_lon}"))
        kb.add(InlineKeyboardButton("🗺 Google Maps", url=f"https://www.google.com/maps?q={p_lat},{p_lon}"))

        bot.send_message(chat_id, f"🏛 <b>{name}</b>\n📍 {place.get('display_name')[:100]}...", parse_mode="HTML", reply_markup=kb)