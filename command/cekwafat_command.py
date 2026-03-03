import random
import asyncio
from helpers import Emoji

def nyawa_bar(value: int) -> str:
    filled = int(value / 10)
    empty = 10 - filled
    return "🟥" * filled + "⬛" * empty

# ======== CEK WAFAT / STATUS NYAWA =========
async def cekwafat_cmd(client, message):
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
        return await message.reply(f"{em.gagal}**REPLY ATAU KETIK NAMA DULU UNTUK DI SCAN BRO.**")

    msg = await message.reply(f"{em.proses}**MEMANGGIL DETECTOR NYAWA UNTUK {nama}...**")
    persen = random.randint(1, 100)

    for i in range(0, persen + 1, 10):
        bar = nyawa_bar(i)
        await msg.edit(f"{em.proses}**SCAN TINGKAT KEABADIAN...**\n{bar} {i}%")
        await asyncio.sleep(0.6)

    status = random.choice([
        "MASIH HIDUP DAN SEDANG MENIKMATI TELEGRAM",
        "HIDUP TAPI AURA NYARIS LEPAS",
        "DIAMBANG GERBANG TELEGRAM",
        "NYAWANYA DI BACKUP SERVER",
        "HIDUP DENGAN MODE HEMAT DAYA",
        "SYSTEM TIDAK MENEMUKAN TANDA WAFAT"
    ])

    penyebab = random.choice([
        "TIDAK TERDETEKSI KARENA MASIH BERNAFAS",
        "HILANG DARI RADAR KEMATIAN",
        "DI PROTECT ADMIN SEMESTA",
        "SIGNAL NYAWA TERLALU LEMAH",
        "SYSTEM ERROR DI PENCATATAN TAKDIR",
        "SUDAH PERGI TAPI BELUM DI UPDATE DATABASE"
    ])

    hasil = f"""
<b>NYAWA SCANNER REPORT</b>
<blockquote><b>╭──── ANALISA STATUS ────</b>
<b>┆ NAMA TARGET      : {nama}</b>
<b>┆ STATUS NYAWA     : {status}</b>
<b>┆ ANALISA PENYEBAB : {penyebab}</b>
<b>┆ KEMUNGKINAN     : {persen}%</b>
<b>┆ PENJELASAN SYSTEM: {penyebab}</b>
<b>┆ KESTABILAN DATA  : {nyawa_bar(persen)} {persen}%</b>
<b>╰─────────────────────────</b></blockquote>
<b>SCAN SELESAI – SYSTEM TIDAK BERTANGGUNG JAWAB PADA GARIS TAKDIR</b>
"""

    # Kalau reply → coba ambil PP
    if reply:
        try:
            async for p in client.get_chat_photos(user_id, limit=1):
                photo = p.file_id
                file = await client.download_media(photo)
                await msg.delete()
                await message.reply_photo(file, caption=hasil)
                return
        except Exception as e:
            print(f"GAGAL AMBIL FOTO: {e}")
            pass

    await msg.edit(hasil)
