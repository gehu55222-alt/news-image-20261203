#!/usr/bin/env python3
"""Render assets/entry.png: 3 December 2026's world news in one image.

Run once on a machine with Pillow and DejaVu fonts. The output is committed
to the repo; main.py (stdlib only) copies it to /output/entry.png, so the
graded program needs no Pillow, no fonts and no network.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

# palette
INK = (12, 22, 38)        # page background
CARD = (20, 36, 58)       # panel fill
LINE = (52, 84, 120)      # hairlines
GOLD = (236, 186, 84)
PAPER = (242, 245, 248)
GREY = (166, 184, 204)
RED = (226, 72, 58)
SEA = (28, 66, 104)
SHORE = (92, 82, 66)
SHORE_LINE = (130, 116, 92)
LINK = (126, 200, 227)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_lines(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# (bar colour, tag, headline, detail)
SECONDARY = [
    ((226, 72, 58), "UKRAINE",
     "Russian strike on a Kyiv shopping centre kills at least four",
     "Roof hit in Obolon; 25 were killed across Ukraine the day before."),
    ((120, 170, 230), "DIPLOMACY",
     "Germany summons Russia's ambassador after its Kyiv embassy is damaged",
     "Defence minister Pistorius warns the incident could escalate."),
    ((90, 190, 170), "NEPAL",
     "Nearly 4,000 missing in August's floods are confirmed dead",
     "Nepal's death toll from the disaster rises to 5,366."),
    ((240, 140, 60), "CLIMATE",
     "UN weather agency: this El Niño is the strongest on record",
     "Strongest since records began in the 1950s; set to last to March 2027."),
    ((170, 140, 220), "DEFENCE",
     "Denmark to sign a nuclear-deterrence declaration with France",
     "Copenhagen cites Russian sabotage, cyberattacks and assassinations in Europe."),
]


def strait(d, x, y, w, h):
    """Schematic Strait of Hormuz: Iran north, Arabia south, sea between."""
    d.rounded_rectangle([x, y, x + w, y + h], 12, fill=SEA)

    def pts(poly):
        return [(x + px * w, y + py * h) for px, py in poly]

    # northern shore (Iran)
    north = [(0, 0), (1, 0), (1, 0.28), (0.88, 0.33), (0.74, 0.28),
             (0.62, 0.32), (0.50, 0.24), (0.36, 0.26), (0.20, 0.20), (0, 0.28)]
    # southern shore (Arabian peninsula + Musandam)
    south = [(0, 0.80), (0.16, 0.66), (0.32, 0.64), (0.44, 0.54),
             (0.52, 0.42), (0.58, 0.46), (0.60, 0.64), (0.72, 0.72),
             (0.88, 0.80), (1, 0.86), (1, 1), (0, 1)]
    # Hormuz island
    isle = [(0.38, 0.36), (0.44, 0.34), (0.46, 0.38), (0.40, 0.40)]
    for poly in (north, south, isle):
        d.polygon(pts(poly), fill=SHORE, outline=SHORE_LINE)

    lab, small = font(BOLD, 15), font(REG, 13)
    d.text((x + 0.08 * w, y + 0.08 * h), "IRAN", font=lab, fill=PAPER)
    d.text((x + 0.10 * w, y + 0.86 * h), "UAE", font=lab, fill=PAPER)
    d.text((x + 0.70 * w, y + 0.88 * h), "OMAN", font=lab, fill=PAPER)
    d.text((x + 0.04 * w, y + 0.46 * h), "Persian Gulf", font=small, fill=GREY)
    d.text((x + 0.74 * w, y + 0.40 * h), "Gulf of Oman", font=small, fill=GREY)
    # strait label sits on the water, in the channel, not on land
    d.text((x + 0.52 * w, y + 0.35 * h), "Strait of", font=small, fill=GOLD)
    d.text((x + 0.52 * w, y + 0.35 * h + 15), "Hormuz", font=small, fill=GOLD)

    # dashed southern route the IRGC calls unauthorised
    route = [(0.28, 0.50), (0.44, 0.46), (0.54, 0.47), (0.62, 0.50)]
    rp = pts(route)
    for a, b in zip(rp, rp[1:]):
        for i in range(0, 8, 2):
            p = (a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8)
            q = (a[0] + (b[0] - a[0]) * (i + 1) / 8, a[1] + (b[1] - a[1]) * (i + 1) / 8)
            d.line([p, q], fill=(200, 220, 240), width=2)

    # burning tanker at the blast point
    cx, cy = x + 0.68 * w, y + 0.52 * h
    for r, c in ((34, (120, 40, 30)), (24, (200, 70, 40)),
                 (15, (245, 140, 50)), (7, (255, 220, 120))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    d.polygon([(cx - 26, cy + 10), (cx + 22, cy + 10), (cx + 30, cy + 4),
               (cx + 22, cy + 18), (cx - 22, cy + 18)], fill=(30, 30, 34))
    d.text((cx + 36, cy + 6), "tanker hits", font=small, fill=PAPER)
    d.text((cx + 36, cy + 21), "sea mine", font=small, fill=PAPER)


def main():
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    M = 40

    # masthead
    d.text((M, 26), "THE WORLD ON THURSDAY, 3 DECEMBER 2026",
           font=font(BOLD, 24), fill=GOLD)
    d.line([M, 64, W - M, 64], fill=LINE, width=2)

    # lead story
    top, lh = 80, 430
    d.rounded_rectangle([M, top, W - M, top + lh], 14, fill=CARD, outline=LINE)
    tx, tw = M + 24, 400
    tag_w = d.textlength("LEAD STORY", font=font(BOLD, 17))
    d.rectangle([tx, top + 24, tx + tag_w + 20, top + 50], fill=RED)
    d.text((tx + 10, top + 27), "LEAD STORY", font=font(BOLD, 17), fill=PAPER)
    d.text((tx, top + 64), "IRAN WAR  ·  STRAIT OF HORMUZ",
           font=font(BOLD, 16), fill=GOLD)
    y = top + 94
    for line in wrap_lines(d, "Oil tanker explodes after hitting a sea mine in "
                           "the Strait of Hormuz", font(BOLD, 36), tw):
        d.text((tx, y), line, font=font(BOLD, 36), fill=PAPER)
        y += 44
    y += 12
    for line in wrap_lines(d, "Iran's Revolutionary Guards say the tanker was "
                           "slipping out by a southern route they call "
                           "unauthorised, under US military air cover.",
                        font(REG, 19), tw):
        d.text((tx, y), line, font=font(REG, 19), fill=GREY)
        y += 26
    d.text((tx, top + lh - 40), "Source: Reuters", font=font(REG, 16), fill=LINK)
    strait(d, M + 448, top + 22, W - 2 * M - 448 - 22, lh - 44)

    # five more stories
    y = top + lh + 20
    d.text((M, y), "ALSO ON 3 DECEMBER", font=font(BOLD, 17), fill=GOLD)
    y += 30
    rh = 80
    for col, tag, head, det in SECONDARY:
        d.rounded_rectangle([M, y, M + 6, y + rh - 14], 3, fill=col)
        d.text((M + 20, y), tag, font=font(BOLD, 13), fill=col)
        d.text((M + 20, y + 17), head, font=font(BOLD, 21), fill=PAPER)
        d.text((M + 20, y + 43), det, font=font(REG, 16), fill=GREY)
        y += rh

    # footer: the day in one line
    d.line([M, H - 58, W - M, H - 58], fill=LINE, width=1)
    d.text((M, H - 44), "War reaches the shipping lanes, Europe braces "
           "against Russia, and the climate breaks another record.",
           font=font(REG, 16), fill=PAPER)
    d.text((M, H - 22), "Sources: Reuters, AP, BBC News, World "
           "Meteorological Organization", font=font(REG, 13), fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
