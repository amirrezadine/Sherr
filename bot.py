import telebot
import requests
import html
from flask import Flask
from threading import Thread

BOT_TOKEN = "8374010302:AAEoQrvDlSFLOCV9f_dGqrlU77VDxq5_axA"

bot = telebot.TeleBot(BOT_TOKEN)

# وب‌سرور برای جلوگیری از خوابیدن
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

Thread(target=run).start()

def get_random_poem():
    url = "https://c.ganjoor.net/beyt-json.php"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            poet = html.unescape(data.get("poet", "نامشخص"))
            m1 = html.unescape(data.get("m1", ""))
            m2 = html.unescape(data.get("m2", ""))
            
            text = f"📜 **شعر تصادفی از گنجور**\n\n"
            text += f"👤 *شاعر:* {poet}\n"
            text += f"─── ❖ ───\n"
            text += f"🔹 {m1}\n"
            text += f"🔹 {m2}\n"
            
            return text
        else:
            return "❌ خطا در ارتباط با سرور گنجور."
    except Exception as e:
        return "❌ مشکلی در دریافت شعر پیش آمد."

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "سلام! به ربات شعر تصادفی خوش آمدید. 🌹\n\n"
        "برای دریافت یک بیت شعر، دستور /poem را بفرستید یا از دکمه زیر استفاده کنید."
    )
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(telebot.types.KeyboardButton("📜 دریافت شعر تصادفی"))
    bot.reply_to(message, welcome_text, reply_markup=markup)

@bot.message_handler(commands=['poem'])
@bot.message_handler(func=lambda message: message.text == "📜 دریافت شعر تصادفی")
def send_poem(message):
    bot.send_chat_action(message.chat.id, 'typing')
    poem_text = get_random_poem()
    bot.reply_to(message, poem_text, parse_mode="Markdown")

print("ربات فعال شد...")
bot.infinity_polling()
