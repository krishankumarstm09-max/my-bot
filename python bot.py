import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


TOKEN = "8914626827:AAGpYG_SbeDZWdN0kYR02T3nObM5Ps_Yhis"

bot = telebot.TeleBot(TOKEN)

# Channels
CHANNEL1 = "https://t.me/+LIES_Z5lPYJjMWY1"
CHANNEL2 = "https://t.me/+10Z49fv7njVmNzU1"

@bot.message_handler(commands=['start'])
def start(message):

    text = """
👋 𝗛𝗲𝘆 𝗨𝘀𝗲𝗿, 𝗪𝗲𝗹𝗰𝗼𝗺𝗲 𝗧𝗼 𝗣𝗿𝗶𝘆𝗮 𝗧𝗶𝘄𝗮𝗿𝗶 𝗡𝗦𝗘!!

🤑 𝗝𝗼𝗶𝗻 𝟮 𝗥𝗲𝗾𝘂𝗶𝗿𝗲𝗱 𝗖𝗵𝗮𝗻𝗻𝗲𝗹𝘀 𝗔𝗻𝗱 𝗚𝗲𝘁 ₹180

👉 𝗖𝗹𝗶𝗰𝗸 𝗢𝗻 𝗝𝗼𝗶𝗻 𝗔𝗻𝗱 𝗠𝘂𝘀𝘁 𝗝𝗼𝗶𝗻 𝗔𝗹𝗹 𝗖𝗵𝗮𝗻𝗻𝗲𝗹𝘀 𝗧𝗼 𝗨𝗻𝗹𝗼𝗰𝗸 𝗕𝗼𝘁 🔓

🤗 𝗔𝗳𝘁𝗲𝗿 𝗝𝗼𝗶𝗻𝗶𝗻𝗴, 𝗖𝗹𝗶𝗰𝗸 𝗩𝗘𝗥𝗜𝗙𝗬 🤑
"""

    markup = InlineKeyboardMarkup(row_width=1)

    btn1 = InlineKeyboardButton(
        "🔗 𝗝𝗼𝗶𝗻 𝗖𝗵𝗮𝗻𝗻𝗲𝗹 𝟭",
        url=CHANNEL1
    )

    btn2 = InlineKeyboardButton(
        "🔗 𝗝𝗼𝗶𝗻 𝗖𝗵𝗮𝗻𝗻𝗲𝗹 𝟮",
        url=CHANNEL2
    )

    verify = InlineKeyboardButton(
        "𝗩𝗲𝗿𝗶𝗳𝘆🔐",
        callback_data="verify"
    )

    markup.add(btn1, btn2, verify)

    bot.send_message(
        message.chat.id,
        text,
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    if call.data == "verify":

        bot.answer_callback_query(
            call.id,
            "𝗩𝗲𝗿𝗶𝗳𝗶𝗲𝗱 ✅"
        )

        bot.send_message(
            call.message.chat.id,
            """
🎉 𝗖𝗼𝗻𝗴𝗿𝗮𝘁𝘂𝗹𝗮𝘁𝗶𝗼𝗻𝘀!

✅ 𝗩𝗲𝗿𝗶𝗳𝗶𝗰𝗮𝘁𝗶𝗼𝗻 𝗦𝘂𝗰𝗰𝗲𝘀𝘀𝗳𝘂𝗹 🔐

💸 𝗬𝗼𝘂 𝗖𝗮𝗻 𝗡𝗼𝘄 𝗖𝗼𝗻𝘁𝗶𝗻𝘂𝗲.
"""
        )

print("🤖 Bot Running...")
bot.infinity_polling()