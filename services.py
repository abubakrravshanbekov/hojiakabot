import requests
from config import HEADERS, RADIUS, WEATHER_API_KEY

def get_location_name(lat, lon):
    url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lon}&zoom=14"
    try:
        resp = requests.get(url, headers=HEADERS).json()
        addr = resp.get("address", {})
        return addr.get("city") or addr.get("town") or addr.get("suburb") or "shu yaqinlar"
    except:
        return "bizning mahalla"

def get_weather(lat, lon):
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric&lang=uz"
    
    # Inglizcha terminlarni o'zbekchaga o'girish lug'ati
    translations = {
        "broken clouds": "qisman bulutli",
        "few clouds": "biroz bulutli",
        "scattered clouds": "tarqoq bulutli",
        "clear sky": "musaffo osmon",
        "overcast clouds": "yaxshigina bulutli",
        "light rain": "biroz yomg'ir",
        "moderate rain": "o'rtacha yomg'ir",
        "heavy intensity rain": "kuchli yomg'ir",
        "mist": "tuman",
        "haze": "g'ubor",
        "thunderstorm": "momaqaldiroq"
    }

    try:
        data = requests.get(url).json()
        if data.get("code") == "404": return "Ob-havoni aniqlab bo'lmadi."

        temp = round(data['main']['temp'])
        desc = data['weather'][0]['description'].lower()
        main_state = data['weather'][0]['main'].lower()
        
        # Agar tarjima lug'atida bo'lsa, o'zbekchasini olamiz
        desc_uz = translations.get(desc, desc).capitalize()
        
        # Samimiy maslahatlar qismi
        advice = "O'zingizni ehtiyot qiling!"
        if any(x in main_state for x in ["rain", "drizzle", "thunderstorm"]):
            advice = "Tashqarida yomg'ir shekilli, soyabonni oling, hojiaka! ☔"
        elif "snow" in main_state:
            advice = "Qor yog'yapti, issiqroq kiyining, brat! ❄️"
        elif temp <= 10:
            advice = "Kun ancha sovuq, qalinroq kiyining, usta! 🧥"
        elif 22 <= temp <= 28:
            advice = "Havo juda ajoyib, mazza qilib aylanadigan vaqt! ✨"
        elif temp > 30:
            advice = "Havo issiq, quyoshda ko'p yurmang, hojiaka! ☀️"
        else:
            advice = "Havo yaxshi, bemalol ishlaringizni bitiravering. 😊"

        return f"Hozir havo {temp}°C, {desc_uz}. {advice}"
    except:
        return "Ob-havo ma'lumotlarini olishda kichik xatolik bo'ldi."

def search_nearby(query, lat, lon):
    bbox = f"{lon-RADIUS},{lat-RADIUS},{lon+RADIUS},{lat+RADIUS}"
    url = f"https://nominatim.openstreetmap.org/search?format=json&bounded=1&limit=6&q={query}&viewbox={bbox}"
    try:
        return requests.get(url, headers=HEADERS).json()
    except:
        return []