import io, random, datetime, textwrap
from pyrogram import Client, filters
from pyrogram.types import Message
from PIL import Image, ImageDraw, ImageFont, ImageOps
from io import BytesIO

def load_font(name="regular", size=30):
    try:
        if name == "bold":
            return ImageFont.truetype("DejaVuSans-Bold.ttf", size)
        return ImageFont.truetype("DejaVuSans.ttf", size)
    except:
        return ImageFont.load_default()

def num(v):
    if isinstance(v, float):
        return f"{round(v,1)}M"
    if v >= 1_000_000:
        return f"{round(v/1_000_000,1)}M"
    if v >= 1_000:
        return f"{round(v/1000,1)}K"
    return str(v)

async def generate_tweet(rep, text, client):
    # Foto profil
    chat = await client.get_chat(rep.id)
    if chat.photo:
        f = await client.download_media(chat.photo.big_file_id)
        pfp = Image.open(f).convert("RGBA").resize((150,150))
        mask = Image.new("L", (150,150), 0)
        ImageDraw.Draw(mask).ellipse((0,0,150,150), 255)
        pfp = ImageOps.fit(pfp,(150,150))
        pfp.putalpha(mask)
    else:
        pfp = Image.new("RGBA",(150,150),(80,80,80,255))

    # Canvas X HD
    W, H = 1500, 820
    can = Image.new("RGBA",(W,H),(0,0,0,255))
    d = ImageDraw.Draw(can)

    fb = load_font("bold",48)
    fr = load_font("regular",38)
    tw = load_font("regular",62)

    # Nama
    name = rep.first_name or "User"
    uname = f"@{rep.username}" if rep.username else f"@{rep.id}"

    # Foto profil
    can.paste(pfp,(70,70),pfp)

    # Nama + verified
    d.text((260,85), name, font=fb, fill="white")
    nx = 260 + int(d.textlength(name, font=fb)) + 20
    d.text((nx,85), "✔", font=fb, fill=(29,161,242))

    # Username
    d.text((260,150), uname, font=fr, fill=(140,140,140))

    # Teks tweet
    wrapped = textwrap.fill(text, 30)
    d.text((70,300), wrapped, font=tw, fill="white")

    # Timestamp
    tm = datetime.datetime.now().strftime("%I:%M %p · %b %d, %Y")
    d.text((70,520), tm, font=fr, fill=(155,155,155))

    # Line
    d.line((70,580,1420,580), fill=(50,50,50), width=4)

    # Random stats
    rt = num(random.randint(1000,9000))
    qt = num(random.randint(1000,9000))
    lk = num(random.randint(1000,9000))
    bm = num(random.randint(1000,9000))

    # Stats
    d.text((70,640), f"↻ {rt}", font=fr, fill="white")
    d.text((300,640), f"💬 {qt}", font=fr, fill="white")
    d.text((530,640), f"♥ {lk}", font=fr, fill="white")
    d.text((760,640), f"🔖 {bm}", font=fr, fill="white")

    return can

@Client.on_message(filters.command("tweet", ".") & filters.reply)
async def tweet_cmd(client, msg):
    try:
        rep = msg.reply_to_message.from_user
        text = msg.text.split(" ",1)[1] if len(msg.text.split())>1 else "..."

        img = await generate_tweet(rep, text, client)
        out = BytesIO()
        img.convert("RGB").save(out,"PNG",quality=100)
        out.seek(0)

        await msg.reply_photo(out)

    except Exception as e:
        await msg.reply(f"Tweet Error: {e}")
