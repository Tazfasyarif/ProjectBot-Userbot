import os
from helpers import Emoji


async def spy_cmd(client, message):
    em = Emoji(client)
    dia = message.reply_to_message

    if not dia:
        return

    logs = "me"
    caption = dia.caption or ""
    await message.delete()

    if not (dia.photo or dia.video or dia.audio or dia.voice or dia.document):
        return await client.send_message(
            logs, f"{em.gagal} Bukan media."
        )

    media = await client.download_media(dia)

    if not media or os.path.getsize(media) == 0:
        if media:
            os.remove(media)
        return await client.send_message(
            logs, f"{em.gagal} Gagal mengunduh media."
        )

    try:
        if dia.photo:
            await client.send_photo(logs, media, caption)
        elif dia.video:
            await client.send_video(logs, media, caption)
        elif dia.audio:
            await client.send_audio(logs, media, caption)
        elif dia.voice:
            await client.send_voice(logs, media, caption)
        elif dia.document:
            await client.send_document(logs, media, caption)
    except Exception as e:
        await client.send_message(
            logs,
            f"{em.gagal} Gagal mengirim media.\n<b>Error:</b> <code>{e}</code>"
        )
    finally:
        if os.path.exists(media):
            os.remove(media)
