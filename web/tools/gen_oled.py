"""Ilustrační snímek OLED displeje Alidade (SSD1306 128 × 64) pro stránku Funkce.
Fiktivní data: 5 hlídaných zařízení, smyšlená IP adresa. Výstup: public/img/features/oled.png"""
import os
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "img", "features", "oled.png")
F = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
if not os.path.exists(F): F = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
f9 = ImageFont.truetype(F, 10); f8 = ImageFont.truetype(F, 9)
o = Image.new("1", (128, 64), 0); d = ImageDraw.Draw(o); d.fontmode = "1"
# 1. řádek: boxy zařízení (obrys = připojeno)
for i, ch in enumerate("TCGFP"):
    x = 2 + i * 25
    d.rectangle([x, 0, x + 21, 13], outline=1)
    w = d.textlength(ch, font=f9); d.text((x + 11 - w / 2, 1), ch, font=f9, fill=1)
# 2. řádek: IP adresa (fiktivní)
d.text((2, 17), "192.168.1.57", font=f9, fill=1)
# 3. řádek: INDI + točící se znak
d.text((2, 31), "INDI OK", font=f9, fill=1); d.text((118, 31), "/", font=f9, fill=1)
# 4. řádek: zaplnění disku + volné místo
d.rectangle([2, 49, 78, 59], outline=1); d.rectangle([4, 51, 4 + int(72 * 0.38), 57], fill=1)
d.text((84, 48), "212GB", font=f8, fill=1)
# zvětšení na „pixely“ displeje
S = 7; px = Image.new("RGB", (128 * S, 64 * S), (2, 4, 10)); pd = ImageDraw.Draw(px)
for y in range(64):
    for x in range(128):
        if o.getpixel((x, y)):
            pd.rectangle([x * S + 1, y * S + 1, x * S + S - 1, y * S + S - 1], fill=(214, 232, 255))
# rámeček modulu
pad = 56; W, H = px.width + pad * 2, px.height + pad * 2
img = Image.new("RGB", (W, H), (18, 26, 46)); di = ImageDraw.Draw(img)
di.rounded_rectangle([8, 8, W - 9, H - 9], radius=28, fill=(10, 15, 30), outline=(42, 53, 85), width=3)
di.rounded_rectangle([pad - 14, pad - 14, pad + px.width + 13, pad + px.height + 13], radius=10, fill=(2, 4, 10))
img.paste(px, (pad, pad))
img = img.resize((int(W * 0.75), int(H * 0.75)), Image.LANCZOS)
os.makedirs(os.path.dirname(OUT), exist_ok=True); img.save(OUT, optimize=True); print(OUT, img.size)
