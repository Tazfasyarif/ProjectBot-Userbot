import random
from helpers import Emoji

# ======== TF SUPER REAL (PREFIX .) =========
async def tf_cmd(client, message):
    em = Emoji(client)
    await em.get()

    text = message.text.lower()
    if not text.startswith(".tf"):
        return

    parts = message.text.split(" ", 1)

    # Ambil nominal dari input user
    if len(parts) > 1 and parts[1].isdigit():
        nominal = "Rp{:,.0f}".format(int(parts[1])).replace(",", ".")
    else:
        nominal = random.choice([
            "Rp10.000",
            "Rp25.000",
            "Rp50.000",
            "Rp75.000",
            "Rp100.000",
            "Rp150.000",
            "Rp200.000"
        ])

    # Ambil nama target
    if message.reply_to_message:
        nama = message.reply_to_message.from_user.first_name.upper()
    elif len(parts) > 1:
        nama = parts[1].upper()
    else:
        return await message.reply(f"{em.gagal}**ISI NOMINAL TOLOL. CONTOH: .TF 50000**")

    metode = random.choice([
        "DANA → BCA",
        "SEABANK → DANA",
        "DANA → DANA",
        "OVO → MANDIRI",
        "QRIS ALL PAYMENT",
        "GOPAY → BRI"
    ])

    status = random.choice([
        "BERHASIL ✔️",
        "PENDING ⏳",
        "GAGAL ❌"
    ])

    ref = random.randint(100000000000, 999999999999)

    hasil = f"""
<b>🔔 BUKTI TRANSFER</b>
<blockquote><b>╭───────────────</b>
<b>┆ NAMA          : {nama}</b>
<b>┆ METODE        : {metode}</b>
<b>┆ NOMINAL       : {nominal}</b>
<b>┆ STATUS        : {status}</b>
<b>┆ REF ID        : {ref}</b>
<b>╰───────────────</b></blockquote>
<b>TRANSAKSI TELAH DIPROSES.</b>
"""

    await message.reply(hasil)
