from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def userinfo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    username = f"@{user.username}" if user.username else "Not set"

    text = (
        "👤 User Information\n\n"
        f"🆔 User ID: {user.id}\n"
        f"👤 Name: {user.first_name}\n"
        f"🔗 Username: {username}"
    )

    await update.message.reply_text(text)

app = ApplicationBuilder().token("8403085337:AAEBIEEseKf0Fv8tWqlOVHp_e8Jf6iKLiCE").build()
app.add_handler(CommandHandler("start", userinfo))
app.add_handler(CommandHandler("userinfo", userinfo))

print("✅ User Info Bot Running...")
app.run_polling()