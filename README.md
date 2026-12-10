# GaulBot — Discord Bot

GaulBot adalah Discord bot gaul berbahasa Indonesia yang siap bikin suasana server kamu lebih hidup dan santuy. Bot ini berbasis slash commands dan dilengkapi perintah sapaan gaul, roast, puji, jokes receh, meme situasi relatable, jawaban random gaya gaul (`/tanya`), serta pengambil keputusan "gas atau skip" (`/gaskeun`). Cocok untuk komunitas, server gaming, atau server kumpulan teman yang butuh hiburan ringan.

## Install

1. Pastikan Python 3.10+ sudah terpasang.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env.example` ke `.env` dan isi `DISCORD_TOKEN` dengan token bot kamu dari [Discord Developer Portal](https://discord.com/developers/applications).
4. Aktifkan **Message Content Intent** di Developer Portal (tab Bot).

## Use

1. Jalankan bot:
   ```
   python bot.py
   ```
2. Slash commands sinkronisasi global bisa muncul sampai ~1 jam. Untuk instan di 1 server, isi `GUILD_ID` di `.env` dan ganti `await self.tree.sync()` di `bot.py` menjadi:
   ```python
   guild = discord.Object(id=int(os.getenv("GUILD_ID")))
   await self.tree.copy_global_to(guild=guild)
   await self.tree.sync(guild=guild)
   ```
3. Gunakan perintah berikut di server:

| Command | Fungsi |
|---|---|
| `/sapa` | Sapaan gaul |
| `/roast [member]` | Roasting gaul (default: diri sendiri) |
| `/puji [member]` | Puji biar semangat (default: diri sendiri) |
| `/jokes` | Jokes receh |
| `/memesitu` | Meme situasi relatable |
| `/tanya <pertanyaan>` | Jawaban random gaya gaul |
| `/gaskeun` | Gas atau skip? |
| `/help` | Daftar semua perintah dalam embed |

Semua teks (sapaan, roast, puji, jokes, dan lainnya) disimpan di list Python di `bot.py`, jadi kamu bisa dengan mudah menambahkan atau mengubah isinya sesuai gaya servermu.

---

More Discord bot projects by EnderDevelopment: https://github.com/EnderDevelopment

Project page: https://dash.enderdevelopment.com/community/51953e27-6260-443d-b865-e12f884ac26e?utm_source=github&utm_medium=readme&utm_campaign=auto_publish&utm_content=51953e27-6260-443d-b865-e12f884ac26e
