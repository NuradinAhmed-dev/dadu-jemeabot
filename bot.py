
import random
import httpx

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# ==================================
# BOT CONFIGURATION
# ==================================

# PASTE YOUR BOT TOKEN HERE ONLY
TOKEN = "8889365937:AAGrNjI_2BVVzUoDTRxFcnr-80V5OsAJeNI"


# ==================================
# MAIN MENU
# ==================================

keyboard = [
    ["📖 Al-Qur'an", "📚 Hadith"],
    ["🤲 Daily Dua", "📿 Daily Dhikr"],
    ["🕌 Prayer Times", "🌍 About Islam"]
]

reply_markup = ReplyKeyboardMarkup(
    keyboard,
    resize_keyboard=True
)


# ==================================
# QUR'AN DATABASE
# ==================================

quran_verses = [
    (
        "📖 SURAH AL-BAQARAH 2:286\n\n"
        "لَا يُكَلِّفُ اللَّهُ نَفْسًا إِلَّا وُسْعَهَا\n\n"
        "Meaning:\n"
        "Allah does not burden a soul beyond what it can bear.\n\n"
        "Reference: Qur'an 2:286"
    ),
    (
        "📖 SURAH AR-RA'D 13:28\n\n"
        "أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ\n\n"
        "Meaning:\n"
        "Surely in the remembrance of Allah do hearts find comfort.\n\n"
        "Reference: Qur'an 13:28"
    ),
    (
        "📖 SURAH ASH-SHARH 94:5-6\n\n"
        "فَإِنَّ مَعَ الْعُسْرِ يُسْرًا\n"
        "إِنَّ مَعَ الْعُسْرِ يُسْرًا\n\n"
        "Meaning:\n"
        "Indeed, with hardship comes ease.\n"
        "Indeed, with hardship comes ease.\n\n"
        "Reference: Qur'an 94:5-6"
    )
]


# ==================================
# HADITH DATABASE
# ==================================

hadiths = [
    (
        "📚 HADITH 1\n\n"
        "إِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ\n\n"
        "Meaning:\n"
        "Actions are judged by intentions.\n\n"
        "Source: Sahih al-Bukhari 1"
    ),
    (
        "📚 HADITH 2\n\n"
        "لَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ\n\n"
        "Meaning:\n"
        "None of you truly believes until he loves for his brother what he loves for himself.\n\n"
        "Source: Sahih al-Bukhari 13"
    ),
    (
        "📚 HADITH 3\n\n"
        "مَنْ لَا يَرْحَمُ لَا يُرْحَمُ\n\n"
        "Meaning:\n"
        "Whoever does not show mercy will not be shown mercy.\n\n"
        "Source: Sahih al-Bukhari 6013"
    )
]


# ==================================
# DAILY DUA DATABASE
# ==================================

duas = [
    (
        "🤲 DAILY DUA\n\n"
        "رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً "
        "وَفِي الْآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ\n\n"
        "Meaning:\n"
        "Our Lord, give us good in this world and good in the Hereafter, "
        "and protect us from the punishment of the Fire.\n\n"
        "Reference: Qur'an 2:201"
    ),
    (
        "🤲 DU'A FOR KNOWLEDGE\n\n"
        "رَبِّ زِدْنِي عِلْمًا\n\n"
        "Meaning:\n"
        "My Lord, increase me in knowledge.\n\n"
        "Reference: Qur'an 20:114"
    ),
    (
        "🤲 DU'A FOR FORGIVENESS\n\n"
        "رَبِّ اغْفِرْ لِي وَارْحَمْنِي\n\n"
        "Meaning:\n"
        "My Lord, forgive me and have mercy upon me."
    )
]


# ==================================
# DAILY DHIKR DATABASE
# ==================================

dhikrs = [
    (
        "📿 SUBHANALLAH\n\n"
        "سُبْحَانَ اللَّهِ\n\n"
        "Meaning:\n"
        "Glory be to Allah."
    ),
    (
        "📿 ALHAMDULILLAH\n\n"
        "الْحَمْدُ لِلَّهِ\n\n"
        "Meaning:\n"
        "All praise belongs to Allah."
    ),
    (
        "📿 ALLAHU AKBAR\n\n"
        "اللَّهُ أَكْبَرُ\n\n"
        "Meaning:\n"
        "Allah is the Greatest."
    ),
    (
        "📿 ASTAGHFIRULLAH\n\n"
        "أَسْتَغْفِرُ اللَّهَ\n\n"
        "Meaning:\n"
        "I seek forgiveness from Allah."
    ),
    (
        "📿 LA ILAHA ILLALLAH\n\n"
        "لَا إِلَٰهَ إِلَّا اللَّهُ\n\n"
        "Meaning:\n"
        "There is no god worthy of worship except Allah."
    )
]


# ==================================
# START COMMAND
# ==================================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
        "Assalamu Alaikum! 🌙\n\n"
        "Welcome to Islamic Knowledge Bot.\n\n"
        "Learn Qur'an, Hadith, Dua and Dhikr.\n"
        "Choose an option below:",
        reply_markup=reply_markup
    )


# ==================================
# MESSAGE HANDLER
# ==================================

async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    message = update.message.text

    if message == "📖 Al-Qur'an":

        await update.message.reply_text(
            random.choice(quran_verses),
            reply_markup=reply_markup
        )

    elif message == "📚 Hadith":

        await update.message.reply_text(
            random.choice(hadiths),
            reply_markup=reply_markup
        )

    elif message == "🤲 Daily Dua":

        await update.message.reply_text(
            random.choice(duas),
            reply_markup=reply_markup
        )

    elif message == "📿 Daily Dhikr":

        await update.message.reply_text(
            random.choice(dhikrs),
            reply_markup=reply_markup
        )

    elif message == "🕌 Prayer Times":

        await update.message.reply_text(
            "🕌 PRAYER TIMES\n\n"
            "Prayer times depend on your location.\n"
            "Please use a trusted local prayer timetable "
            "or provide your city to check accurate times.",
            reply_markup=reply_markup
        )

    elif message == "🌍 About Islam":

        await update.message.reply_text(
            "🌍 ABOUT ISLAM\n\n"
            "Islam is a religion based on the worship "
            "of one God, Allah.\n\n"
            "The five pillars of Islam are:\n\n"
            "1. Shahada\n"
            "2. Salah\n"
            "3. Zakah\n"
            "4. Sawm\n"
            "5. Hajj\n\n"
            "May Allah guide us all. Ameen.",
            reply_markup=reply_markup
        )

    else:

        await update.message.reply_text(
            "Please select an option from the menu.",
            reply_markup=reply_markup
        )


# ==================================
# ERROR HANDLER
# ==================================

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE
):

    print("Bot error:", context.error)


# ==================================
# MAIN FUNCTION
# ==================================

def main():

    if not TOKEN.strip():

        print("ERROR: Please enter your BotFather token!")
        return

    app = Application.builder().token(TOKEN.strip()).build()

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    app.add_error_handler(error_handler)

    print("================================")
    print("Islamic Knowledge Bot Started!")
    print("Press CTRL + C to stop the bot.")
    print("================================")

    app.run_polling()


# ==================================
# RUN BOT
# ==================================

if __name__ == "__main__":
    main()
