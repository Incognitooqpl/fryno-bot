import discord
from discord.ext import commands
import asyncio
import os
import time
import random
import re
from flask import Flask
from threading import Thread

# ================== TOKEN (BEZ GITHUB LEAK) ==================
TOKEN = os.getenv("TOKEN")

if TOKEN is None:
    print("❌ BRAK TOKENA! Ustaw ENV TOKEN na Renderze.")
    exit()

OWNER_ID = 1403808762464047249

# ================== FLASK KEEP ALIVE ==================
app = Flask("")

@app.route("/")
def home():
    return "Bot działa"

def run():
    app.run(host="0.0.0.0", port=8080)

Thread(target=run).start()

# ================== INTENTS ==================
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# ================== BOT ==================
bot = commands.Bot(command_prefix="!", intents=intents)

start_time = time.time()

# ================== DATA ==================
money = {}
xp = {}
daily = {}

# ================== READY ==================
@bot.event
async def on_ready():
    print(f"Zalogowano jako {bot.user}")

# ================== HELPERS ==================
def get_money(uid):
    return money.get(uid, 0)

# ================== ON MESSAGE ==================
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    uid = str(message.author.id)

    # XP system
    xp[uid] = xp.get(uid, 0) + 5

    # anti link
    if re.search(r"(https?://|discord\.gg)", message.content):
        await message.delete()
        await message.channel.send(f"🚫 {message.author.mention} zakaz linków!")

    # event GG
    if message.content.lower() == "gg":
        money[uid] = get_money(uid) + 50
        await message.channel.send(f"🏆 {message.author.mention} +50$")

    await bot.process_commands(message)

# ================== KOMENDY ==================

@bot.command()
async def work(ctx):
    earn = random.randint(10, 100)
    uid = str(ctx.author.id)
    money[uid] = get_money(uid) + earn
    await ctx.send(f"💰 +{earn}$")

@bot.command()
async def saldo(ctx, member: discord.Member = None):
    member = member or ctx.author
    uid = str(member.id)
    await ctx.send(f"{member.name}: {get_money(uid)}$")

@bot.command()
async def daily(ctx):
    uid = str(ctx.author.id)
    reward = random.randint(50, 150)
    money[uid] = get_money(uid) + reward
    await ctx.send(f"🎁 Daily +{reward}$")

@bot.command()
async def ping(ctx):
    await ctx.send(f"🏓 {round(bot.latency * 1000)}ms")

@bot.command()
async def uptime(ctx):
    up = int(time.time() - start_time)
    await ctx.send(f"⏱️ Uptime: {up}s")

# ================== OWNER ==================
@bot.command()
async def status(ctx):
    if ctx.author.id != OWNER_ID:
        return
    await ctx.send("🟢 Bot działa poprawnie")

# ================== START ==================
bot.run(TOKEN)