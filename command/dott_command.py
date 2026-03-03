import os
import re
from helpers import Emoji
from pyrogram.errors import (
    MessageIdInvalid,
    UsernameInvalid,
    ChannelInvalid,
    PeerIdInvalid
)

LINK_REGEX = re.compile(
    r"(?:https?://)?t\.me/(?P<chat>[^/]+)/(?P<msg_id>\d+)"
)


async def dott_cmd(client, message):
    em = Emoji(client)
    logs = "me"
    await message.delete()

    if len(message.text.split()) < 2:
        return await client.send_message(
            logs, f"{em.gagal} Gunakan: <code>.dott &lt;link telegram&gt;</code>"
        )

    link = message.text.split(None, 1)[1]
    match = LINK_REGEX.search(link)

    if not match:
        return await client.send_message(
            logs, f"{em.gagal} Format link Telegram tidak valid."
        )

    chat = match.group("chat")
    msg_id = int(match.group("msg_id"))

    try:
        msg = await client.get_messages(chat, msg_id)
    except (MessageIdInvalid, UsernameInvalid, ChannelInvalid, PeerIdInvalid):
        return await client.send_message(
            logs, f"{em.gagal} Tidak bisa mengakses pesan."
        )
    except Exception as e:
        return await client.send_message(logs, str(e))

    if not msg or not msg.media:
        return await client.send_message(
            logs, f"{em.gagal} Link tersebut bukan media."
        )

    # === DOWNLOAD MEDIA ===
    file = await client.download_media(msg)
    caption = msg.caption or ""

    if not file or not os.path.exists(file):
        return await client.send_message(
            logs, f"{em.gagal} Gagal mengunduh media."
        )

    # === UPLOAD ULANG (ANTI FORWARD RESTRICT) ===
    try:
        if msg.photo:
            await client.send_photo(logs, file, caption)
        elif msg.video:
            await client.send_video(logs, file, caption)
        elif msg.audio:
            await client.send_audio(logs, file, caption)
        elif msg.voice:
            await client.send_voice(logs, file)
        elif msg.document:
            await client.send_document(logs, file, caption)
        elif msg.animation:
            await client.send_animation(logs, file, caption)
    finally:
        if os.path.exists(file):
            os.remove(file)
