import discord
from discord.ext import commands
import os
import sys
import json
import logging
from dotenv import load_dotenv
import asyncio
import uuid

# 🌿 Load .env
load_dotenv()
token = os.getenv("DISCORD_TOKEN")
if token is None:
    logging.error("ERROR: DISCORD_TOKEN not set in .env")
    sys.exit(1)

# 💡 Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# 🛠 Bot Setup
bot = commands.Bot(command_prefix="?", intents=intents, help_command=None)

# 📓 Log to file
handler = logging.FileHandler("discord.log", encoding="utf-8", mode="w")
logging.basicConfig(level=logging.INFO, handlers=[handler])

# 📂 Ensure cogs directory exists
os.makedirs("cogs", exist_ok=True)

# 📂 JSON helpers
def load_json(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_json(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# 🔗 File paths
CONFIG_FILE = "config.json"
BLOCKED_WORDS_FILE = "blocked_words.json"
MODLOGS_FILE = "modlogs.json"
BLACKLIST_FILE = "blacklist.json"
WHITELIST_FILE = "whitelist.json"

# 🧠 Global config
config = load_json(CONFIG_FILE)
blocked_phrases = load_json(BLOCKED_WORDS_FILE)
modlogs = load_json(MODLOGS_FILE)

# 🔐 Globals for all cogs
OWNER_ID = 773480713638510593
bot.OWNER_ID = OWNER_ID
bot.config = config
bot.blocked_phrases = blocked_phrases
bot.modlogs = modlogs
bot.load_json = load_json
bot.save_json = save_json

# 🧩 Cog loader with duplicate protection (safe if cogs/ is empty)
async def load_all_cogs():
    # NEW: If no cogs yet, just log and return
    if not any(name.endswith(".py") for name in os.listdir("cogs")):
        logging.info("ℹ️ No cogs found in ./cogs yet. Skipping cog load.")
        return

    for filename in sorted(set(os.listdir("./cogs"))):
        if filename.endswith(".py"):
            ext = f"cogs.{filename[:-3]}"
            if ext in bot.extensions:
                print(f"⚠️ Skipping already loaded cog: {ext}")
                continue
            try:
                print(f"🔁 Loading cog: {filename}")
                await bot.load_extension(ext)
                logging.info(f"✅ Loaded cog: {filename}")
            except Exception as e:
                logging.error(f"❌ Failed to load cog {filename}: {e}")

# 🌐 Bot ready event
@bot.event
async def on_ready():
    await bot.tree.sync()
    await bot.change_presence(activity=discord.Game(name="Testing patches"))
    print(f"🟢 Bot is ready: {bot.user}")
    print(f"🧪 Registered commands ({len(bot.commands)} total):")
    for cmd in bot.commands:
        print(f" - {cmd.name} from {cmd.callback.__module__}")

# 🚀 Final startup block
if __name__ == "__main__":
    print(f"🔁 Deployment ID: {uuid.uuid4()}")

    async def main():
        await load_all_cogs()
        await bot.start(token)

    asyncio.run(main())
