#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up Saturday 5 December 2026.

All stories were first reported on 5 December 2026 (UTC editions) or happened
that day; figures are as reported that morning. Rendered with Pillow only, so
every letter is placed exactly - no generated-text artefacts.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
NAVY = (14, 42, 71)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
GREY = (90, 90, 90)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def centre(draw, y, text, fnt, fill, x0=0, x1=W):
    tw = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - tw) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 22), "THE WORLD IN ONE PICTURE", font=font(FSB, 56), fill=WHITE)
d.rectangle([32, 100, W - 32, 104], fill=GOLD)
centre(d, 110, "SATURDAY  •  5 DECEMBER 2026", font(FB, 34), GOLD)

# ---------- lead story: F-16 ----------
lx, ly, lw, lh = 24, 164, W - 48, 296
d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=INK, width=3)
d.rectangle([lx, ly, lx + lw, ly + 44], fill=RED)
d.text((lx + 16, ly + 9), "MIDDLE EAST  —  LEAD STORY", font=font(FB, 22), fill=WHITE)
# illustration: sky, sea, jet, rescue boat (right third of the card)
ax0, ay0, ax1, ay1 = lx + 640, ly + 44, lx + lw, ly + lh
d.rectangle([ax0, ay0, ax1, ay1], fill=(168, 205, 232))
d.rectangle([ax0, ay0 + 150, ax1, ay1], fill=(28, 80, 130))
d.ellipse([ax0 + 250, ay0 + 18, ax0 + 300, ay0 + 68], fill=(255, 214, 90))
# jet silhouette: slim fuselage, swept wings, tail fin, flame trailing behind
jet_body = [(ax0 + 40, ay0 + 88), (ax0 + 200, ay0 + 84), (ax0 + 238, ay0 + 90),
            (ax0 + 200, ay0 + 96), (ax0 + 40, ay0 + 94)]
d.polygon(jet_body, fill=(40, 40, 40))
d.polygon([(ax0 + 95, ay0 + 90), (ax0 + 128, ay0 + 118), (ax0 + 150, ay0 + 118),
           (ax0 + 122, ay0 + 90)], fill=(40, 40, 40))  # main wing
d.polygon([(ax0 + 55, ay0 + 88), (ax0 + 70, ay0 + 64), (ax0 + 88, ay0 + 64),
           (ax0 + 76, ay0 + 88)], fill=(40, 40, 40))  # tail fin
d.polygon([(ax0 + 40, ay0 + 90), (ax0 + 12, ay0 + 94), (ax0 + 40, ay0 + 98)],
          fill=(255, 120, 40))  # flame trailing from the stricken jet
# rescue boat
d.polygon([(ax0 + 130, ay0 + 196), (ax0 + 235, ay0 + 196), (ax0 + 215, ay0 + 224),
           (ax0 + 150, ay0 + 224)], fill=(255, 255, 255))
d.rectangle([ax0 + 178, ay0 + 168, ax0 + 184, ay0 + 196], fill=(200, 40, 40))
d.polygon([(ax0 + 184, ay0 + 168), (ax0 + 214, ay0 + 178), (ax0 + 184, ay0 + 188)],
          fill=(255, 255, 255))
# lead text (left of the art)
tx = lx + 20
d.text((tx, ly + 60), "F-16 DOWN", font=font(FSB, 62), fill=INK)
d.text((tx, ly + 128), "IN THE GULF", font=font(FSB, 62), fill=INK)
for i, line in enumerate(wrap(d, "US fighter jet crashes near the Strait of Hormuz — pilot picked up safe by a drone boat.", font(FR, 24), 600)):
    d.text((tx, ly + 208 + i * 32), line, font=font(FR, 24), fill=GREY)

# ---------- story grid: 3 columns x 2 rows ----------
gx, gy = 24, 476
cw, ch, gap = 318, 244, 15
stories = [
    ("WASHINGTON", RED, "BOLTON JAILED FOR 6 MONTHS",
     "Ex-Trump adviser sentenced for mishandling classified material; $2.25m fine, pension lost.", "bars"),
    ("ASIA-PACIFIC", (204, 85, 0), "PAPUA RIOTS KILL 60+",
     "Unrest on independence anniversary kills more than 60 in Indonesia; thousands displaced.", "flame"),
    ("MARKETS", (0, 110, 60), "BITCOIN BELOW $50,000",
     "First time since 2024; worst week since 2022 as AI encryption fears spark a sell-off.", "coin"),
    ("DIPLOMACY", NAVY, "UKRAINE TALKS STALL",
     "US-mediated Russia–Ukraine talks in Abu Dhabi end without a deal; envoys move on.", "flags"),
    ("ECONOMY", (120, 60, 140), "INDIA HIKES RATES TO 6%",
     "Central bank lifts its key rate half a point to tame inflation.", "pct"),
    ("ALSO TODAY", (60, 60, 60), "IN BRIEF",
     "Trump seeks $1.5tn defence budget. King Charles on AI safety. Gukesh–Sindarov draw.", "dots"),
]


def icon(kind, x0, y0, s):
    """Small pictogram drawn with plain shapes, top-right of a card."""
    if kind == "bars":
        for i in range(4):
            d.rectangle([x0 + i * 14, y0, x0 + i * 14 + 7, y0 + s], fill=INK)
        d.rectangle([x0 - 4, y0 + s // 2 - 4, x0 + 52, y0 + s // 2 + 4], fill=RED)
    elif kind == "flame":
        d.polygon([(x0 + 26, y0), (x0 + 44, y0 + 22), (x0 + 52, y0 + 46),
                   (x0 + 26, y0 + s), (x0, y0 + 46), (x0 + 8, y0 + 22)],
                  fill=(230, 90, 20))
        d.polygon([(x0 + 26, y0 + 22), (x0 + 38, y0 + 38), (x0 + 26, y0 + s),
                   (x0 + 14, y0 + 38)], fill=(255, 200, 40))
    elif kind == "coin":
        d.ellipse([x0, y0, x0 + s, y0 + s], fill=(247, 147, 26))
        d.text((x0 + 13, y0 + 4), "B", font=font(FB, 40), fill=WHITE)
        d.line([x0 + 20, y0 + 2, x0 + 20, y0 + s - 2], fill=WHITE, width=3)
        d.line([x0 + 32, y0 + 2, x0 + 32, y0 + s - 2], fill=WHITE, width=3)
    elif kind == "flags":
        # globe: talks span the world
        d.ellipse([x0, y0, x0 + s, y0 + s], outline=NAVY, width=4)
        d.ellipse([x0 + 16, y0, x0 + s - 16, y0 + s], outline=NAVY, width=3)
        d.line([x0, y0 + s // 2, x0 + s, y0 + s // 2], fill=NAVY, width=3)
        d.arc([x0 - 6, y0 + 8, x0 + s + 6, y0 + s - 8], 200, 340, fill=NAVY, width=3)
    elif kind == "pct":
        d.text((x0, y0 - 6), "%", font=font(FB, 52), fill=(178, 34, 34))
        d.polygon([(x0 + 44, y0 + 40), (x0 + 52, y0 + 22), (x0 + 60, y0 + 40)],
                  fill=(0, 110, 60))
        d.rectangle([x0 + 49, y0 + 36, x0 + 55, y0 + 52], fill=(0, 110, 60))
    elif kind == "dots":
        for i, c in enumerate([(178, 34, 34), GOLD, NAVY]):
            d.ellipse([x0 + i * 18, y0 + 14, x0 + i * 18 + 12, y0 + 26], fill=c)


for idx, (kicker, colour, head, deck, kind) in enumerate(stories):
    cx = gx + (idx % 3) * (cw + gap)
    cy = gy + (idx // 3) * (ch + gap)
    d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=INK, width=2)
    d.rectangle([cx, cy, cx + cw, cy + 36], fill=colour)
    d.text((cx + 12, cy + 7), kicker, font=font(FB, 18), fill=WHITE)
    icon(kind, cx + cw - 66, cy + 48, 52)
    # headlines wrap inside the space left of the pictogram so nothing collides
    head_lines = wrap(d, head, font(FB, 27), cw - 24 - 72)
    for i, line in enumerate(head_lines[:3]):
        d.text((cx + 12, cy + 48 + i * 33), line, font=font(FB, 27), fill=INK)
    deck_top = cy + 48 + min(len(head_lines), 3) * 33 + 6
    for i, line in enumerate(wrap(d, deck, font(FR, 19), cw - 24)[:3]):
        d.text((cx + 12, deck_top + i * 25), line, font=font(FR, 19), fill=GREY)

# ---------- footer ----------
d.rectangle([0, H - 26, W, H], fill=NAVY)
centre(d, H - 22, "THE WORLD IN ONE PICTURE  •  5 DECEMBER 2026", font(FB, 15), WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
