import random
import asyncio
from pyrogram.errors import PeerIdInvalid
from helpers import Emoji

def tampan_bar(value: int) -> str:
    filled = int(value / 10)
    empty = 10 - filled
    return "😎" * filled + "⚫" * empty

# ======== CEK TAMPAN =========
async def cektampan_cmd(client, message):
    em = Emoji(client)
    await em.get()
    reply = message.reply_to_message

    if reply:
        target = reply.from_user
        nama = target.first_name
        user_id = target.id
    elif len(message.command) > 1:
        nama = message.text.split(" ", 1)[1]
        user_id = None
    else:
        return await message.reply(f"{em.gagal}**Kasih nama atau reply dulu bang.**")

    msg = await message.reply(f"{em.proses}**Lagi ngukur ketampanan {nama} dulu bentar...**")
    persen = random.randint(1, 100)

    for i in range(0, persen + 1, 10):
        bar = tampan_bar(i)
        await msg.edit(f"{em.proses}**Analisa struktur wajah dan aura...**\n{bar} {i}%")
        await asyncio.sleep(0.5)

    hasil = f"""
<b>😎 ᴄᴇᴋ ᴋᴇᴛᴀᴍᴘᴀɴᴀɴ {nama}</b>
<blockquote><b>╭─── ✮ ʜᴀsɪʟ ᴘᴇɴɢᴇᴄᴇᴋᴀɴ ✮ ───</b>
<b>┆✧ ᴛɪᴘᴇ ᴋᴇᴛᴀᴍᴘᴀɴᴀɴ : {random.choice(['ganteng kayak anjing', 'mirip dugong', 'nuka nya busuk', 'ganteng standar mio', 'ganteng asli afrika'])}</b>
<b>┆✧ ᴀᴜʀᴀ ᴡᴀᴊᴀʜ : {random.choice(['cerah cat tembok', 'tenang kayak orang bisu', 'gelap kayak cat', 'jijik', 'jelek parah'])}</b>
<b>┆✧ ᴛɪɴɢᴋᴀᴛ ᴄʜᴀʀᴍ : {random.choice(['magnetis', 'biasa tapi ngena', 'bikin salah fokus', 'tengil maksimal', 'punya daya tarik unik'])}</b>
<b>┆✧ ᴘᴏᴛᴇɴsɪ ᴘᴏᴋᴇᴍᴏɴ : {random.choice(['rare', 'legendary', 'uncommon', 'mythical', 'ultra legendary'])}</b>
<b>┆✧ ᴋᴇᴀᴋᴜʀᴀᴛᴀɴ : {tampan_bar(persen)} {persen}%</b>
<b>╰──────────────────────────</b></blockquote>
<b>ᴍᴀᴜ ᴄᴇᴋ ᴛᴀᴍᴘᴀɴ ᴛᴇᴍᴇɴ ʟᴀɪɴ ɢᴀ? 😎</b>
"""

    if reply:
        try:
            async for p in client.get_chat_photos(user_id, limit=1):
                photo = p.file_id
                file = await client.download_media(photo)
                await msg.delete()
                await message.reply_photo(file, caption=hasil)
                return
        except Exception as e:
            print(f"**Gagal ambil foto profil:** {e}")
            pass

    await msg.edit(hasil)
