import asyncio
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

# 🔑 ДАННЫЕ
TOKEN = "8630766796:AAGxNwqYtWtueBg_iBkhhN1CHiJLbX3ny90"
ADMIN_ID = 5243046824

# 📢 IQANAT
IQANAT_PHOTO = "AgACAgIAAxkBAAOQaeZ61t52CAXFQZ6XkkGhutoRgAwAAlQZaxtYrjFLziA3EZ8_TMEBAAMCAAN5AAM7BA"
REEL_LINK = "https://www.instagram.com/reel/DXOL9axDVD0/?igsh=NHRxbWI0ODUzMmVr"
IQANAT_SITE = "http://iqhsb.edu.kz/"

# 🎥 INTRO VIDEO (FILE_ID)
INTRO_VIDEO_FILE_ID = "BAACAgIAAxkBAAIBDGnm-jm6O82qTHZwHN03qlleneWDAAJwlAACWK45S0FGvs03ZCP-OwQ"

# 📸 ФОТО ДЛЯ КНОПОК (вставь свои file_id)
DOWNLOAD_PHOTO = "AgACAgIAAxkBAAIBqGnnT4NXj7cF4Vp3kzvUUNfQ-_s4AALoEmsbWK45S5jBtERNZrYeAQADAgADeQADOwQ"
REGISTER_PHOTO = "AgACAgIAAxkBAAIBqWnnT4NgpHhffmaIe_kZNPxJ9wMLAALpEmsbWK45S9CBQ1KA0BDGAQADAgADeQADOwQ"
ABOUT_PHOTO = "AgACAgIAAxkBAAIBqmnnT4M9GcGVQIuOs92SuYI5Tt4YAALqEmsbWK45S2qQmrAS-Iq4AQADAgADeQADOwQ"

# 🌐 LINKS
INSTAGRAM = "https://www.instagram.com/echo_safepath?igsh=aTZ3MGs2czNkeDVm&utm_source=qr"
SITE = "http://iqhsb.edu.kz/"

# 🔘 КНОПКИ
keyboard = ReplyKeyboardMarkup(
    [
        ["📲 Скачать", "📝 Регистрация"],
        ["ℹ️ О проекте", "⚠️ Проблема"],
        ["📩 Поддержка", "🆘 Экстренно"]
    ],
    resize_keyboard=True
)

# 📌 ЗАКРЕПЛЁННОЕ СООБЩЕНИЕ С ВИДЕО
async def send_pinned_intro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_video(
        video=INTRO_VIDEO_FILE_ID,
        caption=(
            "📌 Добро пожаловать в Safe Path!\n\n"
            "🛡 Safe Path — это система безопасности для школьников и подростков, созданная, чтобы сделать твои ежедневные маршруты по городу более спокойными, предсказуемыми и безопасными.\n\n"
            "📍 Здесь ты узнаешь, как работает умная навигация, безопасные точки маршрута и система поддержки в экстренных ситуациях.\n\n"
            "🎥 Перед началом посмотри короткое ознакомительное видео (2 минуты) — оно объяснит всю суть проекта простым языком.\n\n"
            "📸 Instagram: " + INSTAGRAM + "\n"
            "🌐 Официальный сайт: " + SITE + "\n\n"
            "🚀 Safe Path постоянно развивается, чтобы сделать передвижение безопаснее для каждого ученика."
        )
    )

    await context.bot.pin_chat_message(
        chat_id=update.effective_chat.id,
        message_id=msg.message_id,
        disable_notification=True
    )

# 📢 РАССЫЛКА IQANAT
async def delayed_messages(bot, user_id):

    await asyncio.sleep(300)

    await bot.send_photo(
        chat_id=user_id,
        photo=IQANAT_PHOTO,
        caption=(
            "📢 Образовательная возможность!\n\n"
            "🏫 IQanat High School of Burabay\n\n"
            "IQanat — программа для лучших вузов.\n\n"
            "🎥 Видео: " + REEL_LINK + "\n"
            "🌐 Сайт: " + IQANAT_SITE + "\n"
        )
    )

    await asyncio.sleep(604800)

    await bot.send_photo(
        chat_id=user_id,
        photo=IQANAT_PHOTO,
        caption=(
            "📢 Напоминание!\n\n"
            "IQanat всё ещё открыт.\n\n"
            "🎥 " + REEL_LINK + "\n"
            "🌐 " + IQANAT_SITE
        )
    )

# 👋 START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await update.message.reply_text(
        "👋 Добро пожаловать в Safe Path Support Bot!",
        reply_markup=keyboard
    )

    await send_pinned_intro(update, context)

    asyncio.create_task(delayed_messages(context.bot, user.id))

# 📩 ОТВЕТ ПОЛЬЗОВАТЕЛЮ
async def reply_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    try:
        user_id = int(context.args[0])
        message = " ".join(context.args[1:])

        await context.bot.send_message(
            chat_id=user_id,
            text="📩 Ответ поддержки:\n\n" + message
        )

        await update.message.reply_text("✅ Ответ отправлен.")
    except:
        await update.message.reply_text("❌ Используй:\n/reply user_id текст")

# 💬 ЛОГИКА
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    user = update.effective_user

    if "скачать" in text:
        await update.message.reply_photo(
            photo=DOWNLOAD_PHOTO,
            caption="📲 Приложение Safe Path в разработке.\n🚀 Скоро будет доступно."
        )
        return

    if "регистрация" in text:
        await update.message.reply_photo(
            photo=REGISTER_PHOTO,
            caption="📝 Регистрация будет внутри приложения Safe Path."
        )
        return

    if "о проекте" in text:
        await update.message.reply_photo(
            photo=ABOUT_PHOTO,
            caption=(
                "ℹ️ Safe Path — система безопасности для школьников.\n\n"
                "📍 Безопасные маршруты\n"
                "📍 Навигация\n"
                "📍 Поддержка"
            )
        )
        return

    if "проблема" in text:
        await update.message.reply_text(
            "⚠️ Опиши проблему — передам в поддержку 👍"
        )
        return

    if "экстренно" in text:
        await update.message.reply_text("🆘 Принято!")

        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"🚨 ЭКСТРЕННО:\nID: {user.id}\n@{user.username}\n{text}"
        )
        return

    if "поддержка" in text:
        await update.message.reply_text("📩 Передано в поддержку.")

        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"SUPPORT:\nID: {user.id}\n@{user.username}\n{text}"
        )
        return

    await update.message.reply_text(
        "❌ Не понял запрос, но передал в поддержку 👍"
    )

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"NEW QUESTION:\nID: {user.id}\n@{user.username}\n{text}"
    )

# ⚙️ ЗАПУСК БОТА
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("reply", reply_user))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

app.run_polling()