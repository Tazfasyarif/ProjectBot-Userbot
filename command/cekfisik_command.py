import random
import asyncio
from helpers import Emoji

def fisik_bar(value: int) -> str:
    filled = int(value / 10)
    empty = 10 - filled
    return "▰" * filled + "▱" * empty

# ======== CEK FISIK / ANALISA TAMPILAN =========
async def cekfisik_cmd(client, message):
    em = Emoji(client)
    await em.get()
    reply = message.reply_to_message

    if reply:
        target = reply.from_user
        nama = target.first_name.upper()
        user_id = target.id
    elif len(message.command) > 1:
        nama = message.text.split(" ", 1)[1].upper()
        user_id = None
    else:
        return await message.reply(f"{em.gagal}**REPLY ATAU KETIK NAMA UNTUK DI ANALISA FISIKNYA BRO.**")

    msg = await message.reply(f"{em.proses}**MENJALANKAN DETECTOR FISIK UNTUK {nama}...**")
    persen = random.randint(1, 100)

    # Progress bar loading
    for i in range(0, persen + 1, 10):
        bar = fisik_bar(i)
        await msg.edit(f"{em.proses}**SCANNING VISUAL + POSTUR...**\n{bar} {i}%")
        await asyncio.sleep(0.5)

    wajah = random.choice([
        "WAJAH MIRIP ANJING",
        "TAJAM DAN CABUL",
        "MIRIP DUGONG",
        "VIBES DINGIN KAYAK KULKAS",
        "ELEGAN DENGAN GARIS WAJAH BUSUK",
        "WAJAH HANCUR"
    ])

    postur = random.choice([
        "PROPORSIONAL MIRIP",
        "TINGGI BERWIBAWA",
        "BODYFLOW SEIMBANG",
        "KOMBINASI FISIK PREMIUM",
        "GAYA POSTUR MODEL SYSTEM",
        "SIMETRIS MENCURI BH ORANG"
    ])

    style = random.choice([
        "OUTFITNYA SELALU PAKAI CANGKUL",
        "KECE TANPA KAYAK ASU",
        "GAYA VISUAL WAJIB DI MAKI",
        "AURA FISIK SEREM",
        "CASUAL TAPI PREMIUM RAMPOK",
        "SEPERTI KARAKTER UTAMA"
    ])

    hasil = f"""
<b>FISIK ANALYZER SYSTEM</b>
<blockquote><b>╭───── HASIL SCAN ─────</b>
<b>┆ NAMA TARGET     : {nama}</b>
<b>┆ ANALISA WAJAH   : {wajah}</b>
<b>┆ POSTUR TUBUH    : {postur}</b>
<b>┆ STYLE PEMBAWAAN : {style}</b>
<b>┆ AKURASI DATA   : {fisik_bar(persen)} {persen}%</b>
<b>╰───────────────────────</b></blockquote>
<b>SCAN SELESAI – FISIK {nama} TERBACA DENGAN ESTIMASI SYSTEM.</b>
"""

    # Jika reply, coba ambil foto profil
    if reply:
        try:
            async for p in client.get_chat_photos(user_id, limit=1):
                photo = p.file_id
                file = await client.download_media(photo)
                await msg.delete()
                await message.reply_photo(file, caption=hasil)
                return
        except Exception as e:
            print(f"ERROR AMBIL FOTO: {e}")
            pass

    await msg.edit(hasil)
