import asyncio
import random
from random import choice
from pyrogram import enums, types

from helpers import Emoji, animate_proses


# ==========================
#        .bokep  (VIDEO)
# ==========================
async def bokep_cmd(client, message):
    em = Emoji(client)
    await em.get()

    y = await animate_proses(message, em.proses)
    await asyncio.sleep(3)

    try:
        bokep_list = []
        async for vid in client.search_messages(
            "@bokeppkajhe",   # GANTI
            filter=enums.MessagesFilter.VIDEO
        ):
            bokep_list.append(vid)

        video = random.choice(bokep_list)

        try:
            await video.copy(
                message.chat.id,
                caption=f"{em.sukses}<b>Bokep by: <a href=tg://user?id={client.me.id}>{client.me.first_name}</a></b>",
                reply_to_message_id=message.id,
            )
        except:
            await message.reply(f"{em.gagal}**Sorry cannot send media here.**")

        return await y.delete()

    except:
        return await y.edit(f"{em.gagal}<b>Try again!</b>")


# ==========================
#      .bokepcewe (PHOTO)
# ==========================
async def bokepcewe_cmd(client, message):
    em = Emoji(client)
    await em.get()

    y = await animate_proses(message, em.proses)
    await asyncio.sleep(3)

    try:
        cewe = []
        async for foto in client.search_messages(
            "@bokeppkajhe",   # GANTI
            filter=enums.MessagesFilter.PHOTO
        ):
            cewe.append(foto)

        photo = random.choice(cewe)

        try:
            await photo.copy(
                message.chat.id,
                caption=f"{em.sukses}<b>Upload by: <a href=tg://user?id={client.me.id}>{client.me.first_name}</a></b>",
                reply_to_message_id=message.id,
            )
        except:
            await message.reply(f"{em.gagal}**Cannot send media here.**")

        return await y.delete()

    except:
        return await y.edit(f"{em.gagal}<b>Try again!</b>")


# ==========================
#     .bokepcowo (PHOTO)
# ==========================
async def bokepcowo_cmd(client, message):
    em = Emoji(client)
    await em.get()

    y = await animate_proses(message, em.proses)
    await asyncio.sleep(3)

    try:
        cowo = []
        async for foto in client.search_messages(
            "@bokeppkajhe",   # GANTI
            filter=enums.MessagesFilter.PHOTO
        ):
            cowo.append(foto)

        photo = random.choice(cowo)

        try:
            await photo.copy(
                message.chat.id,
                caption=f"{em.sukses}<b>Upload by: <a href=tg://user?id={client.me.id}>{client.me.first_name}</a></b>",
                reply_to_message_id=message.id,
            )
        except:
            await message.reply(f"{em.gagal}**Cannot send media here.**")

        return await y.delete()

    except:
        return await y.edit(f"{em.gagal}<b>Try again!</b>")


# ==========================
#     .bokepmix (Foto/Video Random)
# ==========================
async def bokepmix_cmd(client, message):
    em = Emoji(client)
    await em.get()

    y = await animate_proses(message, em.proses)
    await asyncio.sleep(3)

    try:
        items = []
        async for m in client.search_messages(
            "@bokeppkajhe",     # GANTI
            filter=enums.MessagesFilter.EMPTY
        ):
            if m.photo or m.video:
                items.append(m)

        media = random.choice(items)

        try:
            await media.copy(
                message.chat.id,
                caption=f"{em.sukses}<b>Random Bokep</b>",
                reply_to_message_id=message.id,
            )
        except:
            await message.reply(f"{em.gagal}**Cannot send media here.**")

        return await y.delete()

    except:
        return await y.edit(f"{em.gagal}<b>Try again!</b>")


# ==========================
#      .bokepcp (Couple Photo)
# ==========================
async def bokepcp_cmd(client, message):
    em = Emoji(client)
    await em.get()

    y = await animate_proses(message, em.proses)
    await asyncio.sleep(3)

    try:
        photos = []
        async for media in client.search_messages(
            "@bokeppkajhe",   # GANTI
            filter=enums.MessagesFilter.PHOTO
        ):
            photos.append(media.photo.file_id)

        if len(photos) < 2:
            return await y.edit(f"{em.gagal}<b>Data tidak cukup.</b>")

        pasangan = []
        for i in range(0, len(photos) - 1, 2):
            pasangan.append([photos[i], photos[i + 1]])

        pilihan = random.choice(pasangan)

        media_group = [types.InputMediaPhoto(x) for x in pilihan]

        try:
            await client.send_media_group(
                message.chat.id, media_group, reply_to_message_id=message.id
            )
        except:
            await message.reply(f"{em.gagal}**Cannot send photo group here.**")

        return await y.delete()

    except Exception as err:
        return await y.edit(f"{em.gagal}<b>Error:</b> <code>{err}</code>")
