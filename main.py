#!/usr/bin/env python3
"""Sum up 3 December 2026's world news in one image.

make.fun bounty: "Sum up 3 December's world news in one image"
(bounty/news-image-20261203).

Deterministic, offline, stdlib + Pillow only. No network access, no
current time, no randomness: running this script twice produces a
byte-identical PNG.

Usage:
    python3 main.py
Output:
    output/entry.png  (1024 x 1024, PNG, under 1 MiB)

Headlines were collected from reporting published on 3 December 2026
(see SOURCES in README.md). The text is baked into this file so the
program is fully self-contained and reproducible.
"""

import hashlib
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- constants

W, H = 1024, 1024
OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "output", "entry.png")

BG = (13, 27, 46)        # deep navy
CARD = (24, 44, 68)      # card navy
CARD_EDGE = (58, 96, 138)
GOLD = (232, 184, 88)
WHITE = (240, 244, 248)
MUTED = (168, 188, 208)
TAG = (126, 200, 227)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (tag, headline, detail, source)
STORIES = [
    ("MIDDLE EAST",
     "Tanker explodes after hitting a sea mine in the Strait of Hormuz",
     "IRGC navy says the tanker took an unauthorised route out of the strait.",
     "Reuters"),
    ("UKRAINE",
     "Russian strike hits a Kyiv shopping centre, killing at least four",
     "The roof was hit in Obolon; wider strikes killed five in Kyiv.",
     "Kyiv Mayor Vitali Klitschko / AP"),
    ("NEPAL",
     "Nepal declares nearly 4,000 flood missing legally dead",
     "3,915 missing since the August floods; death certificates can now issue.",
     "Nepal Disaster Authority / AP"),
    ("EUROPE",
     "Germany summons Russia's ambassador over Kyiv embassy damage",
     "Berlin called the damage to its embassy a provocative attack.",
     "Reuters"),
    ("GAZA",
     "Up to 500 troops could deploy to Gaza within 60 days, US general says",
     "Troops would join the US-led force, operating from a base in Rafah.",
     "AP / Reuters"),
    ("VENEZUELA",
     "Venezuela's Edmundo Gonzalez to return from exile after two years",
     "Recognised as the last election's winner, he returns on Thursday.",
     "AP"),
]


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:  # fall back to the bundled bitmap font if fonts move
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using the real font metrics."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_card(draw, x, y, w, h, idx, tag, headline, detail, source):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14,
                           fill=CARD, outline=CARD_EDGE, width=1)
    pad = 22
    f_tag = font(FONT_BOLD, 20)
    f_head = font(FONT_BOLD, 26)
    f_body = font(FONT_REG, 20)
    f_src = font(FONT_REG, 18)

    draw.text((x + pad, y + 18), f"{idx:02d}  ·  {tag}",
              font=f_tag, fill=GOLD)
    draw.line([x + pad, y + 52, x + w - pad, y + 52], fill=CARD_EDGE, width=1)

    lines = wrap(draw, headline, f_head, w - 2 * pad)
    cy = y + 64
    for line in lines:
        draw.text((x + pad, cy), line, font=f_head, fill=WHITE)
        cy += 30
    cy += 6
    for line in wrap(draw, detail, f_body, w - 2 * pad):
        draw.text((x + pad, cy), line, font=f_body, fill=MUTED)
        cy += 25
    draw.text((x + pad, cy + 8), f"Source: {source}",
              font=f_src, fill=TAG)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Header
    draw.text((48, 36), "WORLD NEWS  ·  3 DECEMBER 2026",
              font=font(FONT_BOLD, 30), fill=GOLD)
    draw.text((48, 78), "Six stories that defined the day",
              font=font(FONT_REG, 26), fill=MUTED)
    draw.line([48, 128, W - 48, 128], fill=CARD_EDGE, width=2)

    # 2 x 3 grid of story cards
    margin, gap = 48, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 242
    top = 152
    for i, (tag, headline, detail, source) in enumerate(STORIES):
        row, col = divmod(i, 2)
        draw_card(draw,
                  margin + col * (cw + gap), top + row * (ch + gap),
                  cw, ch, i + 1, tag, headline, detail, source)

    # Footer
    fy = top + 3 * ch + 2 * gap + 18
    draw.line([48, fy, W - 48, fy], fill=CARD_EDGE, width=1)
    draw.text((48, fy + 14),
              "Sources: Reuters, Associated Press, Kyiv city authorities, "
              "Nepal Disaster Authority",
              font=font(FONT_REG, 19), fill=MUTED)
    draw.text((48, fy + 42),
              "Headlines as reported on 3 December 2026  ·  Generated "
              "offline, deterministic",
              font=font(FONT_REG, 19), fill=MUTED)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    img.save(OUT_PATH, format="PNG", optimize=True)
    size = os.path.getsize(OUT_PATH)
    digest = hashlib.sha256(open(OUT_PATH, "rb").read()).hexdigest()
    print(f"Wrote {OUT_PATH} ({W}x{H}, {size} bytes, sha256 {digest[:16]}...)")


if __name__ == "__main__":
    main()
