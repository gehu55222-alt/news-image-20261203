#!/usr/bin/env python3
"""Render assets/entry.png: 3 December 2026's world news in one image.

Run this once on a machine with Pillow and DejaVu fonts. The output is
committed to the repo; main.py (stdlib only) copies it to /output/entry.png,
so the graded program needs no Pillow, no fonts and no network.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

BG = (12, 22, 38)
PANEL = (20, 36, 58)
EDGE = (52, 84, 120)
GOLD = (236, 186, 84)
WHITE = (242, 245, 248)
MUTED = (166, 184, 204)
RED = (226, 72, 58)
SEA = (28, 66, 104)
LAND = (92, 82, 66)
LAND_EDGE = (130, 116, 92)

B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


# Secondary stories: (colour, tag, headline, detail)
STORIES = [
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
     "UN weather agency: this El Nino is the strongest on record",
     "Strongest since records began in the 1950s; set to last to March 2027."),
    ((170, 140, 220), "DEFENCE",
     "Denmark to sign a nuclear-deterrence pact with France",
     "Copenhagen cites Russian sabotage, cyberattacks and killings in Europe."),
]


def strait_map(d, x0, y0, w, h):
    """Schematic Strait of Hormuz: Iran north, Musandam/UAE/Oman south."""
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 12, fill=SEA)

    def P(pts):
        return [(x0 + px * w, y0 + py * h) for px, py in pts]

    iran = P([(0, 0), (1, 0), (1, .30), (.86, .36), (.72, .30), (.60, .34),
              (.50, .26), (.38, .28), (.22, .22), (0, .30)])
    arabia = P([(0, .78), (.18, .64), (.34, .62), (.46, .52), (.52, .40),
                (.57, .44), (.58, .62), (.70, .70), (.86, .78), (1, .84),
                (1, 1), (0, 1)])
    island = P([(.40, .38), (.45, .36), (.47, .40), (.42, .42)])
    for poly in (iran, arabia, island):
        d.polygon(poly, fill=LAND, outline=LAND_EDGE)

    lab = f(B, 15)
    sm = f(R, 13)
    d.text((x0 + .08 * w, y0 + .08 * h), "IRAN", font=lab, fill=WHITE)
    d.text((x0 + .10 * w, y0 + .86 * h), "UAE", font=lab, fill=WHITE)
    d.text((x0 + .70 * w, y0 + .88 * h), "OMAN", font=lab, fill=WHITE)
    d.text((x0 + .04 * w, y0 + .44 * h), "Persian Gulf", font=sm, fill=MUTED)
    d.text((x0 + .76 * w, y0 + .42 * h), "Gulf of Oman", font=sm, fill=MUTED)
    d.text((x0 + .53 * w, y0 + .62 * h), "Strait of", font=sm, fill=GOLD)
    d.text((x0 + .53 * w, y0 + .62 * h + 15), "Hormuz", font=sm, fill=GOLD)

    # southern route the IRGC calls unauthorised (dashed)
    route = P([(.30, .50), (.46, .46), (.55, .47), (.62, .49)])
    for a, b in zip(route, route[1:]):
        n = 8
        for i in range(n):
            if i % 2 == 0:
                p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
                q = (a[0] + (b[0] - a[0]) * (i + 1) / n,
                     a[1] + (b[1] - a[1]) * (i + 1) / n)
                d.line([p, q], fill=(200, 220, 240), width=2)

    # burning tanker at the blast point
    cx, cy = x0 + .67 * w, y0 + .51 * h
    for r, c in ((34, (120, 40, 30)), (24, (200, 70, 40)),
                 (15, (245, 140, 50)), (7, (255, 220, 120))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    d.polygon([(cx - 26, cy + 10), (cx + 22, cy + 10), (cx + 30, cy + 4),
               (cx + 22, cy + 18), (cx - 22, cy + 18)], fill=(30, 30, 34))
    d.text((cx + 34, cy + 6), "tanker hits", font=sm, fill=WHITE)
    d.text((cx + 34, cy + 21), "sea mine", font=sm, fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 40

    # masthead
    d.text((M, 26), "THE WORLD ON THURSDAY, 3 DECEMBER 2026",
           font=f(B, 24), fill=GOLD)
    d.line([M, 64, W - M, 64], fill=EDGE, width=2)

    # lead story
    top, lh = 80, 430
    d.rounded_rectangle([M, top, W - M, top + lh], 14, fill=PANEL, outline=EDGE)
    tx, tw = M + 24, 400
    lw = d.textlength("LEAD STORY", font=f(B, 17))
    d.rectangle([tx, top + 24, tx + lw + 20, top + 50], fill=RED)
    d.text((tx + 10, top + 27), "LEAD STORY", font=f(B, 17), fill=WHITE)
    d.text((tx, top + 64), "IRAN WAR  ·  STRAIT OF HORMUZ",
           font=f(B, 16), fill=GOLD)
    y = top + 94
    for line in wrap(d, "Oil tanker explodes after hitting a sea mine in "
                        "the Strait of Hormuz", f(B, 36), tw):
        d.text((tx, y), line, font=f(B, 36), fill=WHITE)
        y += 44
    y += 12
    for line in wrap(d, "Iran's Revolutionary Guards say the tanker was "
                        "slipping out by a southern route they call "
                        "unauthorised, under US military air cover.",
                     f(R, 19), tw):
        d.text((tx, y), line, font=f(R, 19), fill=MUTED)
        y += 26
    d.text((tx, top + lh - 40), "Source: Reuters", font=f(R, 16),
           fill=(126, 200, 227))
    strait_map(d, M + 448, top + 22, W - 2 * M - 448 - 22, lh - 44)

    # five more stories
    y = top + lh + 20
    d.text((M, y), "ALSO ON 3 DECEMBER", font=f(B, 17), fill=GOLD)
    y += 30
    rh = 80
    fh, fd, ft = f(B, 21), f(R, 16), f(B, 13)
    for col, tag, head, det in STORIES:
        d.rounded_rectangle([M, y, M + 6, y + rh - 14], 3, fill=col)
        d.text((M + 20, y), tag, font=ft, fill=col)
        d.text((M + 20, y + 17), head, font=fh, fill=WHITE)
        d.text((M + 20, y + 43), det, font=fd, fill=MUTED)
        y += rh

    # footer: the day in one line
    d.line([M, H - 58, W - M, H - 58], fill=EDGE, width=1)
    d.text((M, H - 44), "War reaches the shipping lanes, Europe braces "
           "against Russia, and the climate breaks another record.",
           font=f(R, 16), fill=WHITE)
    d.text((M, H - 22), "Sources: Reuters, AP, BBC News, World "
           "Meteorological Organization", font=f(R, 13), fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
