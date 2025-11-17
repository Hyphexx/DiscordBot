# bot.py
# FINAL FIXED + CLEAN — ONLY THE FEATURES YOU REQUESTED

import os
import json
import asyncio
from datetime import datetime
from dotenv import load_dotenv
import discord
from discord.ext import commands

# ---------------------------
# Required Setup
# ---------------------------

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

CHANNEL_ID = 1439906778644090932  # 6pm leaderboard channel

DATA_FILE = "cuss_data.json"
SCHEDULER_TICK = 20
TIMEZONE = "America/Chicago"

try:
    from zoneinfo import ZoneInfo
except:
    ZoneInfo = None


# ---------------------------
# Helpers
# ---------------------------

def now_tz():
    if ZoneInfo:
        return datetime.now(ZoneInfo(TIMEZONE))
    return datetime.now()


def ensure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)


def load_data():
    ensure_file()
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_data(obj):
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp, DATA_FILE)


def today_key():
    return now_tz().strftime("%Y-%m-%d")


def load_today():
    data = load_data()
    return data.get(today_key(), {})


def save_today(counts):
    data = load_data()
    data[today_key()] = counts
    save_data(data)


def reset_today():
    data = load_data()
    data[today_key()] = {}
    save_data(data)


cuss_words = [
    "fuck", "shit", "bitch", "asshole", "bastard",
    "dick", "pussy", "cunt", "motherfucker", "cock", "ass"
]


def has_cuss(txt):
    txt = txt.lower()
    for w in cuss_words:
        if w in txt:
            return True
    return False


def fmt_rank(counts):
    if not counts:
        return "Nobody cussed today."

    items = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    out = ["**Today's Cussing Leaderboard:**\n"]

    rank = 1
    for uid, c in items:
        out.append(f"**{rank}.** <@{uid}> — **{c} times**")
        rank += 1

    return "\n".join(out)


# ---------------------------
# BOT
# ---------------------------

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

_last_reset = None
_last_post = None


async def scheduler():
    global _last_reset, _last_post

    while True:
        now = now_tz()
        today = today_key()

        # midnight reset
        if now.hour == 0 and now.minute == 0:
            if _last_reset != today:
                reset_today()
                _last_reset = today

        # 6pm leaderboard
        if now.hour == 18 and now.minute == 0:
            if _last_post != today:
                channel = bot.get_channel(CHANNEL_ID)
                if channel:
                    counts = load_today()
                    await channel.send(fmt_rank(counts))
                _last_post = today

        await asyncio.sleep(SCHEDULER_TICK)


@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user}")

    ensure_file()
    data = load_data()
    if today_key() not in data:
        data[today_key()] = {}
        save_data(data)

    bot.loop.create_task(scheduler())


@bot.event
async def on_message(msg):
    if msg.author.bot:
        return

    if has_cuss(msg.content):
        # safe reply fallback
        try:
            await msg.reply("chill bro")
        except:
            await msg.channel.send(f"<@{msg.author.id}> chill bro")

        counts = load_today()
        uid = str(msg.author.id)
        counts[uid] = counts.get(uid, 0) + 1
        save_today(counts)

    await bot.process_commands(msg)


@bot.command(name="cussrank")
async def cussrank(ctx):
    counts = load_today()
    await ctx.send(fmt_rank(counts))


bot.run(TOKEN)
