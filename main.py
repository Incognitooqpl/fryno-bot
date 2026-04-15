import discord
from discord.ext import commands
import asyncio
import os
import time
import random
import re
from flask import Flask
from threading import Thread

# ================== TOKEN ==================
TOKEN = os.getenv("TOKEN")

if not TOKEN:
    print("BRAK TOKENA w ENV!")
    exit()

OWNER_ID = 1403808762464047249

# ================== FLASK ==================
app = Flask("")

@app.route("/")
def home():
    return "Bot działa"

# 🔥 POPRAWKA POD RENDER (PORT DYNAMICZNY)
port = int(os.environ.get("PORT", 8080))

def run():
    app.run(host="0.0.0.0", port=port)

Thread(target=run).start()

# ================== DISCORD INTENTS ==================
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

start_time = time.time()

# ================== DATA ==================
money = {}
xp = {}

def get_money(uid):
    return money.get(uid, 0)

# ================== READY ==================
@bot.event
async def on_ready():
    print(f"Zalogowano jako {bot.user}")

# ================== ON MESSAGE ==================
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    uid = str(message.author.id)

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
async def saldo(ctx):
    uid = str(ctx.author.id)
    await ctx.send(f"{ctx.author.name}: {get_money(uid)}$")

@bot.command()
async def ping(ctx):
    await ctx.send(f"🏓 {round(bot.latency * 1000)}ms")

@bot.command()
async def uptime(ctx):
    up = int(time.time() - start_time)
    await ctx.send(f"⏱️ {up}s")

# ================== OWNER ==================
@bot.command()
async def status(ctx):
    if ctx.author.id != OWNER_ID:
        return
    await ctx.send("🟢 Bot działa")

# ================== START ==================
bot.run(TOKEN)
