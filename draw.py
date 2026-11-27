#!/usr/bin/env python3
"""Draw the Nov 25 2026 world-news summary image (1024x1024 PNG).
Front-page style: masthead with the date, six story rows, footer with sources.
Run: python3 news26-draw.py  -> writes entry.png beside this file.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 248, 243)
INK = (25, 20, 25)
RED = (176, 58, 46)
GREY = (110, 108, 105)
RULE = (210, 206, 198)

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

STORIES = [
    ("EGYPT", (176, 58, 46),
     "Fuel tanker crash sparks fire on Cairo highway",
     "31 killed as a tanker crashes and burns outside the capital"),
    ("UNITED STATES", (214, 110, 20),
     "Trump unveils sweeping new tariffs on a dozen nations",
     "USTR proposes up to 25% on Indian goods; markets fall"),
    ("MIDDLE EAST", (38, 92, 168),
     "Houthis launch a fresh attack on Riyadh",
     "Yemen's rebels strike the Saudi capital again"),
    ("NORTH KOREA", (106, 62, 158),
     "Pyongyang expels Swiss envoy and shuts office",
     "North Korea orders Switzerland's diplomatic office closed"),
    ("SOUTH AFRICA", (24, 130, 110),
     "Court rules Ramaphosa impeachment report unlawful",
     "Judges throw out the report that sought the president's removal"),
    ("NATO", (30, 60, 110),
     "Alliance boosts air watch on its eastern flank",
     "Surveillance stepped up after missile crashes"),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead: dark band ----
d.rectangle([0, 0, W, 218], fill=INK)
d.text((48, 34), "THE WORLD IN ONE IMAGE", font=font(BOLD, 30), fill=(255, 255, 255))
d.text((48, 74), "26 NOVEMBER 2026", font=font(BOLD, 78), fill=(255, 255, 255))
d.text((48, 164), "THURSDAY  ·  SIX STORIES THAT DEFINED THE DAY",
       font=font(BOLD, 24), fill=(200, 196, 190))
# red rule under masthead
d.rectangle([0, 218, W, 226], fill=RED)

# ---- Story rows ----
x0, x1 = 48, 976
y = 252
row_h, gap = 112, 8
f_kick = font(BOLD, 22)
f_head = font(BOLD, 33)
f_det = font(REG, 25)
for i, (kick, color, head, det) in enumerate(STORIES):
    top = y + i * (row_h + gap)
    # left color bar
    d.rectangle([x0, top + 6, x0 + 10, top + row_h - 6], fill=color)
    # number
    d.text((x0 + 28, top + 4), f"{i+1:02d}", font=font(BOLD, 30), fill=color)
    # kicker
    d.text((x0 + 96, top + 8), kick, font=f_kick, fill=color)
    # headline: shrink font until it fits on one line (floor 27px)
    hl_size = 33
    while hl_size > 27 and d.textlength(head, font=font(BOLD, hl_size)) > x1 - (x0 + 96):
        hl_size -= 1
    f_head = font(BOLD, hl_size)
    d.text((x0 + 96, top + 36), head, font=f_head, fill=INK)
    # detail
    dl = wrap(d, det, f_det, x1 - (x0 + 96))
    d.text((x0 + 96, top + 76), dl[0] if dl else "", font=f_det, fill=GREY)
    # hairline between rows
    if i < len(STORIES) - 1:
        d.line([(x0, top + row_h + 2), (x1, top + row_h + 2)], fill=RULE, width=1)

# ---- Footer ----
fy = 252 + 6 * (row_h + gap) + 6
d.line([(x0, fy), (x1, fy)], fill=RULE, width=1)
d.text((x0, fy + 10),
       "Sources: Qatar Tribune · Reuters · NDTV · Big News Network · AP",
       font=font(REG, 20), fill=GREY)

img.save("entry.png", "PNG", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
