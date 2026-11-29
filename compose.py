#!/usr/bin/env python3
"""Compose the 28 Nov 2026 world-news summary image (1024x1024 PNG).

Procedural PIL composition: crisp real text, deterministic bytes.
No network, no AI-generated pixels — every element is drawn here.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)      # off-white newsprint
INK = (26, 26, 26)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
MUTED = (90, 86, 76)
RED = (178, 38, 30)
NAVY = (31, 42, 68)
GOLD = (184, 134, 11)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("01", "AFGHANISTAN", (178, 38, 30),
     "Blast beside Afghan school kills 10, wounds 110",
     "Depot blast beside a middle school in Kunar; most of the dead are students."),
    ("02", "TAIWAN", (14, 107, 122),
     "Taiwan votes as China sends 33 warplanes",
     "KMT holds Taipei and New Taipei; voters also decide a nuclear-energy referendum."),
    ("03", "SPAIN", (183, 121, 31),
     "Spain heads to snap election with right ahead",
     "PP leads final polls; with far-right Vox it could win a majority on Sunday."),
    ("04", "UKRAINE", (43, 76, 126),
     "Record drone night over Russia and Ukraine",
     "Moscow claims 1,246 drones downed; Kyiv proposes a Black Sea ceasefire."),
    ("05", "AUSTRALIA", (46, 125, 50),
     "Victoria landslide ends 12 years of Labor rule",
     "Conservatives sweep the state election; Jess Wilson is set to become premier."),
    ("06", "MYANMAR", (106, 61, 154),
     "Airstrike on wedding kills about 20",
     "Witnesses say a wedding venue was hit, in the latest deadly strike on civilians."),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
y = 42
d.text((W // 2, y), "THE WORLD", font=font(SERIF_B, 96), fill=INK, anchor="ma")
y = 158
d.line([(48, y), (W - 48, y)], fill=INK, width=3)
d.line([(48, y + 7), (W - 48, y + 7)], fill=RED, width=3)
y = 182
d.text((W // 2, y), "SATURDAY, 28 NOVEMBER 2026", font=font(SANS_B, 26), fill=RED, anchor="ma")
y = 216
d.text((W // 2, y), "THE DAY IN WORLD NEWS  —  SIX STORIES, ONE IMAGE",
       font=font(SANS, 20), fill=MUTED, anchor="ma")

# ---- story grid: 2 cols x 3 rows ----
MX, GUT = 44, 20
BW = (W - 2 * MX - GUT) // 2          # 458
BH = 196
TOP = 256
for i, (num, loc, color, head, summ) in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = MX + col * (BW + GUT)
    y0 = TOP + row * (BH + 14)
    x1, y1 = x0 + BW, y0 + BH
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=CARD, outline=BORDER, width=1)
    d.rectangle([x0, y0, x1, y0 + 6], fill=color)  # accent bar
    # number badge
    cx, cy, r = x0 + 34, y0 + 36, 17
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.text((cx, cy), num, font=font(SANS_B, 19), fill=(255, 255, 255), anchor="mm")
    # location tag
    d.text((x0 + 60, y0 + 36), loc, font=font(SANS_B, 20), fill=color, anchor="lm")
    # headline (serif bold, up to 2 lines)
    hf = font(SERIF_B, 29)
    tx = x0 + 22
    tw = BW - 44
    lines = wrap(d, head, hf, tw)[:2]
    hy = y0 + 62
    for ln in lines:
        d.text((tx, hy), ln, font=hf, fill=INK)
        hy += 35
    # summary (sans, up to 2 lines)
    sf = font(SANS, 19)
    sy = hy + 6
    for ln in wrap(d, summ, sf, tw)[:2]:
        d.text((tx, sy), ln, font=sf, fill=(64, 60, 52))
        sy += 25

# ---- markets strip ----
my0 = TOP + 3 * BH + 2 * 14 + 14   # 886
my1 = my0 + 64
d.rounded_rectangle([MX, my0, W - MX, my1], radius=6, fill=NAVY)
d.text((MX + 22, (my0 + my1) // 2), "MARKETS", font=font(SANS_B, 22), fill=(232, 196, 106), anchor="lm")
d.text((MX + 168, (my0 + my1) // 2),
       "S&P 500 +1.6%    ·    Shanghai +3.7%    ·    Brent $91    ·    Black Friday $13.1B",
       font=font(SANS, 18), fill=(255, 255, 255), anchor="lm")

# ---- footer ----
d.text((W // 2, H - 52), "Sources: AP · Reuters  —  One image, the day's world news.",
       font=font(SANS, 18), fill=MUTED, anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261128/entry.png",
         format="PNG", optimize=True)
print("saved entry.png", img.size)
