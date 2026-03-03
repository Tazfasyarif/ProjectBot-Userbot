FILTER_DATA = {}

# =========================
# ADD FILTER
# =========================
async def addfilter_cmd(client, message):
    if not message.text or "|" not in message.text:
        return await message.reply_text(
            "FORMAT SALAH\nContoh:\n.addfilter halo|halo juga"
        )

    data = message.text.split(None, 1)[1]
    keyword, reply = data.split("|", 1)

    FILTER_DATA[keyword.lower()] = reply
    await message.reply_text(f"FILTER `{keyword}` DITAMBAHKAN")

# =========================
# DELETE FILTER
# =========================
async def delfilter_cmd(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Contoh:\n.delfilter halo")

    key = message.command[1].lower()
    if key not in FILTER_DATA:
        return await message.reply_text("FILTER TIDAK DITEMUKAN")

    del FILTER_DATA[key]
    await message.reply_text(f"FILTER `{key}` DIHAPUS")

# =========================
# LIST FILTER
# =========================
async def listfilter_cmd(client, message):
    if not FILTER_DATA:
        return await message.reply_text("BELUM ADA FILTER")

    text = "**DAFTAR FILTER:**\n\n"
    for k in FILTER_DATA:
        text += f"- `{k}`\n"

    await message.reply_text(text)

# =========================
# AUTO REPLY GLOBAL
# =========================
async def filter_cmd(client, message):
    if not message.text:
        return

    # Jangan respon command
    if message.text.startswith((".", "/", "!")):
        return

    text = message.text.lower()

    for key, reply in FILTER_DATA.items():
        if key in text:
            await message.reply_text(reply)
            break
