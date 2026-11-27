
import os
import re
import unicodedata

import discord
from discord.ext import commands
from dotenv import load_dotenv


# ==========================================
# CONFIGURATION
# ==========================================

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

ALLOWED_CHANNEL_ID = 1553381648425287792
LOG_CHANNEL_ID = 1575864733163331755

UPDATE_REPLY = (
    "The new update releases likely this week or next week :3"
)

DOWNGRADE_REPLY = (
    "Downgrade guide: https://beatacvr.github.io/downgrade/"
)

DOWNLOAD_REPLY = (
    "Download mod at <#1556313791153705091>"
)


# ==========================================
# UPDATE KEYWORDS
# ==========================================

UPDATE_KEYWORDS = [
    "2.209", "2 209", "2209", "2_209", "2-209", "2,209",
    "razy update", "razys update", "razy's update",
    "razy's new update",
    "new update", "next update", "gd update",
    "geometry dash update",
    "update release", "update releases",
    "when update", "when does it release",
    "when is it releasing", "release date",
    "coming out", "update coming",
    "when is 2.209", "when 2.209",
    "2.209 release", "2.209 releasing",
    "2.209 coming", "2.209 when",
]


# ==========================================
# DOWNGRADE KEYWORDS
# ==========================================

DOWNGRADE_KEYWORDS = [
    "outdated",
    "downgrade",
    "downgrading",
    "how to downgrade",
    "downgrade gd",
    "downgrade geometry dash",
    "old version",
    "older version",
    "previous version",
    "2.2081",
    "2.208",
    "geode not working",
    "geode compatibility",
    "can't use geode",
    "cannot use geode",
    "gd version",
    "wrong version",
    "version mismatch",
    "how do i downgrade",
    "how can i downgrade",
    "gd is outdated",
    "geometry dash is outdated",
]


# ==========================================
# DOWNLOAD KEYWORDS
# ==========================================

DOWNLOAD_KEYWORDS = [

    # General download questions
    "where to download",
    "where can i download",
    "where do i download",
    "where download",
    "where is download",
    "where's the download",
    "where is the download",
    "where can i find the download",
    "how to download",
    "how do i download",
    "how can i download",
    "how do you download",
    "how to get",
    "how do i get",
    "how can i get",
    "where to get",
    "where can i get",
    "where do i get",

    # Mod downloads
    "download the mod",
    "download mod",
    "download mods",
    "mod download",
    "mod downloads",
    "where is the mod",
    "where's the mod",
    "where to get the mod",
    "how to get the mod",
    "how do i get the mod",
    "how can i get the mod",
    "where can i find the mod",
    "where do i find the mod",
    "how to install the mod",
    "where is mod download",
    "mod installation",

    # Razy mod
    "razy mod",
    "razy's mod",
    "razys mod",
    "download razy",
    "download razys",
    "download razy's",
    "where to download razy",
    "where to download razys",
    "how to download razy",
    "how to download razys",
    "how do i download razy",
    "how do i download razys",
    "where can i get razy",
    "where can i get razys",

    # Frame counter
    "razy frame counter",
    "razy's frame counter",
    "razys frame counter",
    "download frame counter",
    "download the frame counter",
    "download razys frame counter",
    "download razy frame counter",
    "how to download frame counter",
    "how to download razys frame counter",
    "how do i download frame counter",
    "how do i download razys frame counter",
    "where to download frame counter",
    "where to download razys frame counter",
    "where can i download frame counter",
    "where can i download razys frame counter",
    "where can i get frame counter",
    "where can i get razys frame counter",
    "where to get frame counter",
    "where to get razys frame counter",
    "how to get frame counter",
    "how do i get frame counter",
    "where is the frame counter",
    "where's the frame counter",
    "where can i find the frame counter",
    "where do i find the frame counter",
    "frame counter download",
    "frame counter mod",
    "framecounter download",
    "framecounter mod",

    # Short / casual wording
    "where download mod",
    "where download it",
    "where get mod",
    "how get mod",
    "how download mod",
    "how download razy",
    "how download frame counter",
    "anyone got the mod",
    "anyone have the mod",
    "anyone got frame counter",
    "anyone have frame counter",
    "need the mod",
    "need frame counter",
    "looking for the mod",
    "looking for frame counter",
    "got the download",
    "got a download",
    "where is it downloaded",
    "how to install razy",
    "how to install frame counter",
]


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize_text(content):
    return unicodedata.normalize(
        "NFKC",
        content.lower()
    )


# ==========================================
# UPDATE DETECTION
# ==========================================

def is_update_message(content):
    text = normalize_text(content)

    if any(keyword in text for keyword in UPDATE_KEYWORDS):
        return True

    words = set(
        re.findall(r"[a-z0-9.]+", text)
    )

    update_context = {
        "update", "release", "releasing",
        "released", "coming", "when",
        "2209", "2.209"
    }

    game_context = {
        "razy", "razys", "geometry",
        "dash", "gd"
    }

    if words & update_context and words & game_context:
        return True

    if "2.209" in text and words & update_context:
        return True

    return False


# ==========================================
# DOWNGRADE DETECTION
# ==========================================

def is_downgrade_message(content):
    text = normalize_text(content)

    return any(
        keyword in text
        for keyword in DOWNGRADE_KEYWORDS
    )


# ==========================================
# DOWNLOAD DETECTION
# ==========================================

def is_download_message(content):
    text = normalize_text(content)

    return any(
        keyword in text
        for keyword in DOWNLOAD_KEYWORDS
    )


# ==========================================
# BOT CLASS
# ==========================================

class UpdateDetector(commands.Bot):

    async def setup_hook(self):
        print("--------------------------------")
        print("Update Detector initialized.")
        print("2.209 detection enabled.")
        print("Downgrade detection enabled.")
        print("Download detection enabled.")
        print("Logging enabled.")
        print("--------------------------------")


intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = UpdateDetector(
    command_prefix="!",
    intents=intents
)


# ==========================================
# LOGGING SYSTEM
# ==========================================

async def send_log(embed):
    try:
        channel = bot.get_channel(LOG_CHANNEL_ID)

        if channel is None:
            channel = await bot.fetch_channel(LOG_CHANNEL_ID)

        await channel.send(embed=embed)

    except discord.Forbidden:
        print(
            "Logging failed: Missing Permissions. "
            "Check View Channel, Send Messages and Embed Links."
        )

    except discord.HTTPException as error:
        print(f"Logging failed: {error}")


async def log_detection(message, detection_type):
    embed = discord.Embed(
        title="Automatic Detection",
        color=discord.Color.blue(),
        timestamp=discord.utils.utcnow()
    )

    embed.add_field(
        name="Detection Type",
        value=detection_type,
        inline=True
    )

    embed.add_field(
        name="User",
        value=f"{message.author.mention}\n`{message.author.id}`",
        inline=True
    )

    embed.add_field(
        name="Channel",
        value=message.channel.mention,
        inline=True
    )

    embed.add_field(
        name="Original Message",
        value=discord.utils.escape_markdown(
            message.content[:1000]
        ) or "*No text content*",
        inline=False
    )

    embed.set_footer(
        text="Razy Update Detector"
    )

    await send_log(embed)


# ==========================================
# BOT READY
# ==========================================

@bot.event
async def on_ready():
    print("--------------------------------")
    print(f"Logged in as: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print(f"Allowed channel: {ALLOWED_CHANNEL_ID}")
    print(f"Logging channel: {LOG_CHANNEL_ID}")
    print("Razy Update Detector is running!")
    print("--------------------------------")

    if not getattr(bot, "startup_logged", False):

        embed = discord.Embed(
            title="Bot Online",
            description=(
                f"**Bot:** {bot.user.mention}\n"
                f"**Monitoring:** <#{ALLOWED_CHANNEL_ID}>\n"
                f"**Logging:** <#{LOG_CHANNEL_ID}>\n\n"
                "All detection systems are active."
            ),
            color=discord.Color.green(),
            timestamp=discord.utils.utcnow()
        )

        await send_log(embed)

        bot.startup_logged = True


# ==========================================
# MESSAGE DETECTION
# ==========================================

@bot.event
async def on_message(message):

    # Ignore bots
    if message.author.bot:
        return

    # Only monitor configured channel
    if message.channel.id != ALLOWED_CHANNEL_ID:
        return

    content = message.content

    # Detection priority
    if is_download_message(content):

        reply = DOWNLOAD_REPLY
        detection_type = "Mod Download"

    elif is_downgrade_message(content):

        reply = DOWNGRADE_REPLY
        detection_type = "Downgrade"

    elif is_update_message(content):

        reply = UPDATE_REPLY
        detection_type = "2.209 Update"

    else:
        await bot.process_commands(message)
        return

    try:

        # Send permanent reply
        await message.reply(
            reply,
            mention_author=False
        )

        print("--------------------------------")
        print(f"Matched user: {message.author}")
        print(f"Detection: {detection_type}")
        print(f"Message: {content}")
        print("Automatic reply sent!")
        print("--------------------------------")

        # Log detection
        await log_detection(
            message,
            detection_type
        )

    except discord.HTTPException as error:
        print(f"Discord error: {error}")

    await bot.process_commands(message)


# ==========================================
# ERROR HANDLING
# ==========================================

@bot.event
async def on_error(event, *args, **kwargs):
    print(f"Error in event: {event}")


# ==========================================
# START BOT
# ==========================================

if not TOKEN:
    raise RuntimeError(
        "DISCORD_BOT_TOKEN environment variable is missing!"
    )

bot.run(TOKEN)
