import telebot
import time

# ================== SOZLAMALAR ==================
TOKEN = "8795347700:AAFtKtA44_pvuoW_vW4HMaSIB9PsSz_sAeg"  # ← BU YERGA O'Z TOKENINGIZNI QO'YING!
LINK = "https://telegra.ph/Kerak-b%D1%9Eladigan-telefon-ra%D2%9Bamlari-02-24"  # ← BU YERGA O'Z LINKINGIZNI QO'YING!

KEYWORDS = ['tel', 'telefon', 'telefoni', 'nomer', 'nomeri', 'contact', 'raqam', 'raqami']
# ===============================================

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.chat.type not in ['group', 'supergroup']:
        return
    if not message.text:
        return

    text_lower = message.text.lower()
    if any(kw in text_lower for kw in KEYWORDS):
        # O'z xabarini e'tiborga olmaslik
        if message.from_user and message.from_user.id != bot.get_me().id:
            try:
                bot.reply_to(message, LINK)
                print(f"✅ Link yuborildi → {message.chat.title or message.chat.id}")
            except Exception as e:
                print(f"Xato: {e}")


print("🤖 Bot ishga tushdi...")

# Doimiy ishlashi uchun retry loop
if __name__ == "__main__":
    while True:
        try:
            bot.polling(none_stop=True, interval=1, timeout=20)
        except Exception as e:
            print(f"Polling xatosi: {e}. 5 soniyadan keyin qayta urinib ko'raman...")
            time.sleep(5)