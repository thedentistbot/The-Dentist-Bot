from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# هنا بتحطي التوكن بتاعك
TOKEN = "8148592677:AAH9DFOAOjXLh_gTbOhHOyqzCGrsX0bBAJA"

# رسالة الترحيب
WELCOME_MESSAGE = """• مرحبًا بِك ♡

• يُرجى اختيار الأزرار بشكل صحيح للحصول على النتائج المطلوبة. 

• في حال وُجِد عُطل أو نَقص، برجاء التواصل (واتساب فقط) مع الرقم المُضاف بالقائمة الأولى. 

• لا تنسونا من صالح دعائكم ♡
"""

# دالة start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_MESSAGE)

def main():
    app = Application.builder().token(TOKEN).build()

    # بنربط أمر /start بالدالة
    app.add_handler(CommandHandler("start", start))

    print("🤖 البوت شغال ومستني أوامر...")
    app.run_polling()

if name == "main":
    main()
