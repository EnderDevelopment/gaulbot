import os
import random

import discord
from discord import app_commands
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

SAPAN = [
    "Yoo {user}, gimana kabarnya bre? 🤙",
    "Halo {user}! Santuy aja ya di sini 😎",
    "Wassup {user}, mampir terus ya ke server ini 🔥",
    "Eh {user} udah makan belum? Jangan lupa self-reward 🍜",
    "Yo {user}, hari ini harus semangat ya bang/jeng 💪",
]

JAWABAN_8BALL = [
    "Hemmm... menurut gue sih iya 🤔",
    "Nggak mungkin lah woy 😹",
    "Bismillah dulu, lalu gaskeun 🚀",
    "Better not ask, bro 😅",
    "100% yes, soalnya gue yang jagain 😎",
    "Coba tanya lagi besok, gue lagi ngantuk 😴",
    "Ya ampun, pasti dong 🙄",
    "Hmm... susah sih, tapi bisa jalan 🛣️",
]

ROAST = [
    "{user} tuh kayak WiFi tetangga, kadang nyambung kadang ilang 📶",
    "{user} lucu deh... lucunya pas lagi absen 😂",
    "{user} jangan sedih, mukamu emang gitu dari lahir 🥲",
    "Otak {user} tuh kayak RAM 2GB, dikit load langsung nge-hang 💻",
    "{user} tenang, kamu nggak sendirian... sendirian tuh minimalis 🗿",
]

PUJI = [
    "{user} orangnya humble banget, jarang ada orang kayak gini ✨",
    "{user} tuh blessing buat server ini 🌟",
    "Kalau ada award 'paling ganteng/ganteng banget', {user} juaranya 🏆",
    "{user} vibe-nya beda, auto betah deh orang deket dia 💯",
]

JOKES = [
    "Kenapa programmer suka gelap? Karena mereka takut 'light mode' bayar listrik ⚡",
    "Kenapa komputer nggak pernah lapar? Karena udah kenyang makan *byte* 🍪",
    "Kopi apa yang paling bijak? Kopi-tasi dulu sebelum memutuskan ☕",
    "Kenapa HP nggak boleh galak? Biar nggak jadi 'handphone keras kepala' 📱",
]

MEME_SITU = [
    "Me: mau tidur jam 10. Juga me: scrolling jam 3 pagi 🌚",
    "Orang: 'kamu bisa jujur kan?' Aku yang cuma jawab tugas: '...iyah' 😅",
    "Situasi: deadline besok. Otakku: mungkin nonton 1 episode dulu 📺",
    "Aku: bikin rencana hidup. Hidup: lol, joke-nya bagus 🗿",
]


class GaulBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Sync slash commands globally (can take up to 1 hour to appear everywhere)
        await self.tree.sync()


bot = GaulBot()


def pick(template_list: list[str], user: str) -> str:
    return random.choice(template_list).format(user=user.mention)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.listening, name="keluhan server"
        )
    )


@bot.tree.command(name="sapa", description="Sapa gaul botnya!")
async def sapa(interaction: discord.Interaction):
    await interaction.response.send_message(pick(SAPAN, interaction.user))


@bot.tree.command(name="roast", description="Roasting gaul, tag orangnya!")
@app_commands.describe(member="Orang yang mau di-roast")
async def roast(interaction: discord.Interaction, member: discord.Member | None = None):
    target = member or interaction.user
    await interaction.response.send_message(pick(ROAST, target))


@bot.tree.command(name="puji", description="Puji gaul, biar semangat!")
@app_commands.describe(member="Orang yang mau dipuji")
async def puji(interaction: discord.Interaction, member: discord.Member | None = None):
    target = member or interaction.user
    await interaction.response.send_message(pick(PUJI, target))


@bot.tree.command(name="jokes", description="Random jokes receh ala bot")
async def jokes(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(JOKES))


@bot.tree.command(name="memesitu", description="Meme situasi yang relatable")
async def memesitu(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(MEME_SITU))


@bot.tree.command(name="tanya", description="Tanya apa aja, bot jawab gaya gaul")
@app_commands.describe(pertanyaan="Pertanyaan kamu")
async def tanya(interaction: discord.Interaction, pertanyaan: str):
    await interaction.response.send_message(
        f"**{pertanyaan}**\n{random.choice(JAWABAN_8BALL)}"
    )


@bot.tree.command(name="gaskeun", description="Bikin keputusan: gas atau skip?")
async def gaskeun(interaction: discord.Interaction):
    gas = random.random() < 0.5
    if gas:
        await interaction.response.send_message("Gaskeun aja breee 🔥🚗💨")
    else:
        await interaction.response.send_message("Skip dulu deh, hati-hati itu penting 🙏")


@bot.tree.command(name="help", description="Lihat semua perintah bot gaul")
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Bot Gaul 🤙",
        description="Perintah yang tersedia:",
        color=discord.Color.random(),
    )
    embed.add_field(name="/sapa", value="Sapa gaul", inline=False)
    embed.add_field(name="/roast [member]", value="Roasting gaul", inline=False)
    embed.add_field(name="/puji [member]", value="Puji biar semangat", inline=False)
    embed.add_field(name="/jokes", value="Jokes receh", inline=False)
    embed.add_field(name="/memesitu", value="Meme situasi", inline=False)
    embed.add_field(name="/tanya", value="Tanya apa aja", inline=False)
    embed.add_field(name="/gaskeun", value="Gas atau skip?", inline=False)
    await interaction.response.send_message(embed=embed)


if __name__ == "__main__":
    if not DISCORD_TOKEN:
        raise SystemExit("DISCORD_TOKEN is not set. Copy .env.example to .env and fill it in.")
    bot.run(DISCORD_TOKEN)
