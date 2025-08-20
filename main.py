import requests
from telegram import KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from config import TOKEN

BOT_TOKEN = TOKEN
WEATHER_API = "c77d6e88934648ac9ad141503252008"

def start(update, context):
    button = [[KeyboardButton("Lokatsiyani yuborish", request_location=True)]]
    update.message.reply_text(
        "Salom! Ob-havo bilish uchun lokatsiya yuboring ",
        reply_markup=ReplyKeyboardMarkup(button, resize_keyboard=True)
    )

def location_handler(update, context):
    lat = update.message.location.latitude
    lon = update.message.location.longitude

    url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API}&q={lat},{lon}&lang=uz"
    res = requests.get(url).json()

    city = res["location"]["name"]
    country = res["location"]["country"]
    temp = res["current"]["temp_c"]
    condition = res["current"]["condition"]["text"]
    wind = res["current"]["wind_kph"]
    hum = res["current"]["humidity"]

    msg = (
        f"{city}, {country}\n"
        f"Harorat: {temp}°C\n"
        f"Holat: {condition}\n"
        f"Shamol: {wind} km/h\n"
        f"Namlik: {hum}%"
    )
    update.message.reply_text(msg)

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.location, location_handler))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
