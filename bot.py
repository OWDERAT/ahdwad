
import os
import json
import unicodedata
import discord

from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

OWNER_ID = 663328038649462784

ALLOWED_CHANNEL_ID = 1553381648425287792
LOG_CHANNEL_ID = 1575864733163331755

SETTINGS_FILE = "settings.json"


# ============================================================
# DEFAULT SETTINGS
# ============================================================

DEFAULT_SETTINGS = {
    "enabled": {
        "download": True,
        "downgrade": True,
        "update": True
    },

    "replies": {
        "download": "Download mod at <#1556313791153705091>",
        "downgrade": "Downgrade guide: https://beatacvr.github.io/downgrade/",
        "update": "The new update releases likely this week or next week :3"
    },

    "keywords": {
        "download": [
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

            # Casual wording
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

            # Geode compatibility
            "is the mod up to the latest geode version",
            "is the mod up to date with geode",
            "is the mod updated for the latest geode",
            "is the mod compatible with the latest geode",
            "does the mod support the latest geode",
            "does the mod work with the latest geode",
            "is the mod compatible with geode",
            "is the mod updated for geode",
            "does the mod work on the latest geode version",
            "does the mod support the newest geode version",
            "is the mod up to date",
            "is the mod updated",
            "is the mod outdated",
            "mod geode compatibility",
            "geode compatibility",
            "latest geode version",
            "newest geode version",
            "latest version of geode",
            "newest version of geode",
            "does it work with the latest geode",
            "does it work on the latest geode",
            "does it support the latest geode",
            "does it support the newest geode",
            "will the mod work with geode",
            "will the mod work on geode",
            "mod supported geode version",
            "what geode version does the mod support",
            "what version of geode does the mod support",
            "which geode version does the mod support",
            "what geode version is supported",
            "mod not working on latest geode",
            "mod not compatible with geode",
            "mod doesn't work with geode",
            "mod doesnt work with geode",
            "geode update broke the mod",
            "does the latest geode update break the mod",
            "has the mod been updated for geode",
            "when will the mod support the latest geode",
            "when is the mod getting updated for geode"
        ],

        "downgrade": [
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
            "geometry dash is outdated"
        ],

        "update": [
            "2.209",
            "2 209",
            "2209",
            "2_209",
            "2-209",
            "2,209",
            "razy update",
            "razys update",
            "razy's update",
            "razy's new update",
            "new update",
            "next update",
            "gd update",
            "geometry dash update",
            "update release",
            "update releases",
            "when update",
            "when does it release",
            "when is it releasing",
            "release date",
            "coming out",
            "update coming",
            "when is 2.209",
            "when 2.209",
            "2.209 release",
            "2.209 releasing",
            "2.209 coming",
            "2.209 when"
        ]
    }
}


# ============================================================
# SETTINGS MANAGEMENT
# ============================================================

def load_settings():

    if not os.path.exists(SETTINGS_FILE):
        save_settings(DEFAULT_SETTINGS)
        return json.loads(json.dumps(DEFAULT_SETTINGS))

    try:
        with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
            saved = json.load(file)

        settings = json.loads(json.dumps(DEFAULT_SETTINGS))

        for section in ["enabled", "replies", "keywords"]:
            if isinstance(saved.get(section), dict):
                settings[section].update(saved[section])

        return settings

    except (json.JSONDecodeError, OSError) as error:
        print(f"Settings loading error: {error}")
        return json.loads(json.dumps(DEFAULT_SETTINGS))


def save_settings(settings):

    temporary_file = SETTINGS_FILE + ".tmp"

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(settings, file, indent=4, ensure_ascii=False)

    os.replace(temporary_file, SETTINGS_FILE)


settings = load_settings()


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(content):

    content = unicodedata.normalize("NFKC", content)

    return " ".join(content.lower().split())


# ============================================================
# DETECTION
# ============================================================

def matches_keywords(content, system):

    normalized = normalize_text(content)

    return any(
        normalize_text(keyword) in normalized
        for keyword in settings["keywords"][system]
    )


def is_update_message(content):

    if matches_keywords(content, "update"):
        return True

    text = normalize_text(content)

    context_words = [
        "update",
        "release",
        "releasing",
        "released",
        "coming",
        "when",
        "2209",
        "2.209"
    ]

    game_words = [
        "razy",
        "razys",
        "geometry",
        "dash",
        "gd"
    ]

    has_context = any(word in text for word in context_words)
    has_game_context = any(word in text for word in game_words)

    return has_context and has_game_context


# ============================================================
# BOT CLASS
# ============================================================

class UpdateDetector(commands.Bot):

    async def setup_hook(self):

        print("Synchronizing slash commands...")

        synced = await self.tree.sync()

        print(f"Synchronized {len(synced)} slash commands.")


intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = UpdateDetector(
    command_prefix="!",
    intents=intents
)


# ============================================================
# OWNER-ONLY CHECK
# ============================================================

async def owner_only(interaction: discord.Interaction):

    if interaction.user.id != OWNER_ID:

        await interaction.response.send_message(
            "You are not authorized to use this control panel.",
            ephemeral=True
        )

        return False

    return True


# ============================================================
# CONTROL PANEL GROUPS
# ============================================================

control = app_commands.Group(
    name="control",
    description="Manage the bot's detection systems."
)

keyword_group = app_commands.Group(
    name="keyword",
    description="Manage detection keywords."
)


# ============================================================
# /CONTROL STATUS
# ============================================================

@control.command(
    name="status",
    description="View the current bot configuration."
)
@app_commands.check(owner_only)
async def control_status(interaction: discord.Interaction):

    embed = discord.Embed(
        title="Razy Bot Control Panel",
        description="Current detection system configuration.",
        color=discord.Color.blurple()
    )

    for system in ["download", "downgrade", "update"]:

        enabled = settings["enabled"][system]

        status = "Enabled" if enabled else "Disabled"

        embed.add_field(
            name=system.capitalize() + " Detection",
            value=(
                f"Status: **{status}**\n"
                f"Keywords: **{len(settings['keywords'][system])}**\n"
                f"Reply: {settings['replies'][system][:500]}"
            ),
            inline=False
        )

    embed.set_footer(
        text="Only the authorized owner can manage these settings."
    )

    await interaction.response.send_message(
        embed=embed,
        ephemeral=True
    )


# ============================================================
# /CONTROL DETECTOR
# ============================================================

@control.command(
    name="detector",
    description="Enable or disable a detection system."
)
@app_commands.check(owner_only)
@app_commands.choices(
    system=[
        app_commands.Choice(name="Download Reminder", value="download"),
        app_commands.Choice(name="Downgrade Reminder", value="downgrade"),
        app_commands.Choice(name="Update Reminder", value="update")
    ]
)
async def control_detector(
    interaction: discord.Interaction,
    system: app_commands.Choice[str],
    enabled: bool
):

    name = system.value

    settings["enabled"][name] = enabled

    save_settings(settings)

    status = "enabled" if enabled else "disabled"

    await interaction.response.send_message(
        f"**{name.capitalize()} detection** has been {status}.",
        ephemeral=True
    )

    print(f"[CONTROL] {name} detection set to {enabled}")


# ============================================================
# /CONTROL REPLY
# ============================================================

@control.command(
    name="reply",
    description="Change the automatic reply of a detection system."
)
@app_commands.check(owner_only)
@app_commands.choices(
    system=[
        app_commands.Choice(name="Download Reminder", value="download"),
        app_commands.Choice(name="Downgrade Reminder", value="downgrade"),
        app_commands.Choice(name="Update Reminder", value="update")
    ]
)
async def control_reply(
    interaction: discord.Interaction,
    system: app_commands.Choice[str],
    new_reply: str
):

    if len(new_reply) > 1900:

        await interaction.response.send_message(
            "The reply is too long. Maximum length is 1900 characters.",
            ephemeral=True
        )

        return

    settings["replies"][system.value] = new_reply

    save_settings(settings)

    await interaction.response.send_message(
        f"Successfully changed the **{system.name}** reply:\n\n{new_reply}",
        ephemeral=True
    )

    print(f"[CONTROL] Changed {system.value} reply")


# ============================================================
# /CONTROL KEYWORD ADD
# ============================================================

@keyword_group.command(
    name="add",
    description="Add a keyword to a detection system."
)
@app_commands.check(owner_only)
@app_commands.choices(
    system=[
        app_commands.Choice(name="Download Reminder", value="download"),
        app_commands.Choice(name="Downgrade Reminder", value="downgrade"),
        app_commands.Choice(name="Update Reminder", value="update")
    ]
)
async def keyword_add(
    interaction: discord.Interaction,
    system: app_commands.Choice[str],
    keyword: str
):

    keyword = normalize_text(keyword)
    name = system.value

    if not keyword:

        await interaction.response.send_message(
            "You must provide a keyword.",
            ephemeral=True
        )

        return

    if len(keyword) > 100:

        await interaction.response.send_message(
            "Keywords cannot exceed 100 characters.",
            ephemeral=True
        )

        return

    existing = [
        normalize_text(item)
        for item in settings["keywords"][name]
    ]

    if keyword in existing:

        await interaction.response.send_message(
            "That keyword already exists in this detection system.",
            ephemeral=True
        )

        return

    settings["keywords"][name].append(keyword)

    save_settings(settings)

    await interaction.response.send_message(
        f"Added keyword to **{system.name}**:\n`{keyword}`",
        ephemeral=True
    )

    print(f"[CONTROL] Added {name} keyword: {keyword}")


# ============================================================
# /CONTROL KEYWORD REMOVE
# ============================================================

@keyword_group.command(
    name="remove",
    description="Remove a keyword from a detection system."
)
@app_commands.check(owner_only)
@app_commands.choices(
    system=[
        app_commands.Choice(name="Download Reminder", value="download"),
        app_commands.Choice(name="Downgrade Reminder", value="downgrade"),
        app_commands.Choice(name="Update Reminder", value="update")
    ]
)
async def keyword_remove(
    interaction: discord.Interaction,
    system: app_commands.Choice[str],
    keyword: str
):

    name = system.value
    keyword = normalize_text(keyword)

    original = settings["keywords"][name]

    updated = [
        item for item in original
        if normalize_text(item) != keyword
    ]

    if len(updated) == len(original):

        await interaction.response.send_message(
            "That keyword was not found.",
            ephemeral=True
        )

        return

    settings["keywords"][name] = updated

    save_settings(settings)

    await interaction.response.send_message(
        f"Removed keyword from **{system.name}**:\n`{keyword}`",
        ephemeral=True
    )

    print(f"[CONTROL] Removed {name} keyword: {keyword}")


# ============================================================
# /CONTROL KEYWORD LIST
# ============================================================

@keyword_group.command(
    name="list",
    description="List all keywords in a detection system."
)
@app_commands.check(owner_only)
@app_commands.choices(
    system=[
        app_commands.Choice(name="Download Reminder", value="download"),
        app_commands.Choice(name="Downgrade Reminder", value="downgrade"),
        app_commands.Choice(name="Update Reminder", value="update")
    ]
)
async def keyword_list(
    interaction: discord.Interaction,
    system: app_commands.Choice[str]
):

    keywords = settings["keywords"][system.value]

    if not keywords:

        await interaction.response.send_message(
            "There are no keywords in this detection system.",
            ephemeral=True
        )

        return

    description = "\n".join(
        f"`{index + 1}.` {keyword}"
        for index, keyword in enumerate(keywords)
    )

    if len(description) > 1800:
        description = description[:1800] + "\n... (list shortened)"

    embed = discord.Embed(
        title=f"{system.name} Keywords",
        description=description,
        color=discord.Color.blurple()
    )

    embed.set_footer(
        text=f"Total keywords: {len(keywords)}"
    )

    await interaction.response.send_message(
        embed=embed,
        ephemeral=True
    )


# ============================================================
# REGISTER CONTROL PANEL
# ============================================================

control.add_command(keyword_group)
bot.tree.add_command(control)


# ============================================================
# LOGGING
# ============================================================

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

    except Exception as error:

        print(f"Unexpected logging error: {error}")


async def log_detection(message, detection_type):

    embed = discord.Embed(
        title="Message Detection",
        color=discord.Color.blue(),
        timestamp=discord.utils.utcnow()
    )

    embed.add_field(
        name="Detection Type",
        value=detection_type,
        inline=False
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

    content = message.content or "[No text content]"

    if len(content) > 1000:
        content = content[:997] + "..."

    embed.add_field(
        name="Message",
        value=content,
        inline=False
    )

    embed.set_footer(
        text="Razy Update Detector"
    )

    await send_log(embed)


# ============================================================
# BOT STARTUP
# ============================================================

@bot.event
async def on_ready():

    print("=" * 50)
    print(f"Logged in as: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print("Razy Update Detector is running!")
    print("Control panel is available through /control.")
    print("=" * 50)

    if not getattr(bot, "startup_logged", False):

        bot.startup_logged = True

        embed = discord.Embed(
            title="Bot Online",
            description="Razy Update Detector is now running!",
            color=discord.Color.green(),
            timestamp=discord.utils.utcnow()
        )

        embed.add_field(
            name="Bot",
            value=f"{bot.user} (`{bot.user.id}`)",
            inline=False
        )

        embed.add_field(
            name="Monitored Channel",
            value=f"<#{ALLOWED_CHANNEL_ID}>",
            inline=True
        )

        embed.add_field(
            name="Logging Channel",
            value=f"<#{LOG_CHANNEL_ID}>",
            inline=True
        )

        await send_log(embed)


# ============================================================
# MESSAGE HANDLER
# ============================================================

@bot.event
async def on_message(message):

    if message.author.bot:
        return

    if message.channel.id != ALLOWED_CHANNEL_ID:
        await bot.process_commands(message)
        return

    content = message.content

    # Priority 1: Download
    if (
        settings["enabled"]["download"]
        and matches_keywords(content, "download")
    ):

        await message.reply(
            settings["replies"]["download"],
            mention_author=False
        )

        print(f"[DOWNLOAD] {message.author} | {content}")

        await log_detection(
            message,
            "Download Question"
        )

    # Priority 2: Downgrade
    elif (
        settings["enabled"]["downgrade"]
        and matches_keywords(content, "downgrade")
    ):

        await message.reply(
            settings["replies"]["downgrade"],
            mention_author=False
        )

        print(f"[DOWNGRADE] {message.author} | {content}")

        await log_detection(
            message,
            "Downgrade Question"
        )

    # Priority 3: Update
    elif (
        settings["enabled"]["update"]
        and is_update_message(content)
    ):

        await message.reply(
            settings["replies"]["update"],
            mention_author=False
        )

        print(f"[UPDATE] {message.author} | {content}")

        await log_detection(
            message,
            "Update Question"
        )

    await bot.process_commands(message)


# ============================================================
# SLASH COMMAND ERROR HANDLER
# ============================================================

@bot.tree.error
async def on_app_command_error(
    interaction: discord.Interaction,
    error: app_commands.AppCommandError
):

    print(f"Slash command error: {error}")

    if interaction.response.is_done():
        return

    if isinstance(error, app_commands.CheckFailure):
        return

    await interaction.response.send_message(
        "An error occurred while executing that command.",
        ephemeral=True
    )


# ============================================================
# START BOT
# ============================================================

if not TOKEN:
    raise RuntimeError(
        "DISCORD_BOT_TOKEN is missing! "
        "Check your .env file."
    )


bot.run(TOKEN)
