#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Fresh drawing for the news-image-20261205 entry: a newspaper front page
whose lead story is Bitcoin crashing below $50,000, with six more stories
from the day and a numbers strip. Deterministic: same input, same bytes.
Run:  python3 generate.py   ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024

PAPER = (248, 244, 233)
INK = (18, 18, 18)
NAVY = (16, 35, 63)
RED = (178, 34, 34)
GOLD = (198, 148, 44)
GREY = (105, 105, 105)
LIGHT = (232, 226, 210)
CHART_RED = (192, 30, 30)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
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


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left",
               max_w=None):
    """Draw lines of text; returns the y just below the last line."""
    lh = leading if leading is not None else int(fnt.size * 1.22)
    for line in lines:
        if align == "center":
            lx = x + (max_w - draw.textlength(line, font=fnt)) // 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_masthead(draw):
    """Navy nameplate, date line, thin rules."""
    draw.rectangle([0, 0, W, 96], fill=NAVY)
    draw.text((W // 2, 18), "THE WORLD IN ONE IMAGE",
              font=SERIF_B(46), fill=(250, 247, 238), anchor="ma")
    draw.text((W // 2, 70), "S A T U R D A Y   5   D E C E M B E R   2 0 2 6",
              font=SANS_B(17), fill=GOLD, anchor="ma")
    rule(draw, 28, 112, W - 28, color=RED, width=3)
    rule(draw, 28, 118, W - 28, color=INK, width=1)


def draw_hero(draw):
    """Lead story: Bitcoin below $50,000, headline + deck."""
    y = 132
    draw.text((28, y), "MARKETS  •  LEAD STORY", font=SANS_B(19), fill=RED)
    y = 158
    y = text_block(draw, 28, y,
                   ["BITCOIN CRASHES", "BELOW $50,000"],
                   SERIF_B(62), leading=66)
    y += 6
    deck = ("Quantum fears wipe about $200bn off crypto in two days — "
            "the first trip under $50,000 since August 2024.")
    y = text_block(draw, 28, y, wrap(draw, deck, SANS(23), W - 56),
                   SANS(23), leading=30)
    return y + 8


def draw_chart(draw, top):
    """Line chart of Bitcoin's slide, Dec 3-5, with the $50,000 line."""
    x0, x1 = 118, W - 48
    y0, y1 = top + 34, top + 168
    draw.rectangle([28, top, W - 28, y1 + 44], outline=INK, width=2)
    draw.text((48, top + 8), "BITCOIN'S TWO-DAY SLIDE  (US DOLLARS)",
              font=SANS_B(17), fill=INK)
    lo, hi = 46000, 52000
    def px(v):
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)
    def py(v):
        return y1 - (y1 - y0) * (v - lo) / (hi - lo)
    for v, lab in ((50000, "$50,000"), (48000, "$48,000"),
                   (52000, "$52,000"), (46000, "$46,000")):
        draw.line([(x0, py(v)), (x1, py(v))], fill=(210, 205, 190), width=1)
        draw.text((x0 - 8, py(v) - 8), lab, font=SANS(14), fill=GREY,
                  anchor="ra")
    draw.line([(px(50000), y0), (px(50000), y1)], fill=RED, width=2)
    draw.text((px(50000) - 4, y0 - 26), "$50,000 line",
              font=SANS_B(14), fill=RED, anchor="ra")
    pts = [50900, 49369, 47856]  # Dec 3 close, Dec 4 low, Dec 5 low.
    # Map the three days across the plot: Dec 3, Dec 4, Dec 5.
    xs = [x0 + 30, (x0 + x1) // 2, x1 - 30]
    coords = [(xs[i], py(v)) for i, v in enumerate(pts)]
    draw.line(coords, fill=CHART_RED, width=5, joint="curve")
    for (cx, cy), v in zip(coords, pts):
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=CHART_RED,
                     outline=(255, 255, 255), width=2)
        draw.text((cx, cy - 26), f"${v:,}", font=SANS_B(17), fill=CHART_RED,
                  anchor="ma")
    for cx, lab in zip(xs, ("DEC 3", "DEC 4", "DEC 5")):
        draw.text((cx, y1 + 8), lab, font=SANS_B(15), fill=INK, anchor="ma")
    draw.text((48, y1 + 26),
              "Nine Bitcoin developers pledge post-quantum signature drafts "
              "by January 2027.",
              font=SANS(15), fill=GREY)
    return y1 + 48


STORIES = [
    ("LEBANON",
     "Grenade blast wounds soldiers",
     "Attack hits troops amid spreading Hezbollah protests."),
    ("BOLTON JAILED",
     "Ex-Trump adviser gets six months",
     "John Bolton sentenced over mishandled classified files."),
    ("KIM GOES HOME",
     "North Korea leader ends China visit",
     "Kim Jong Un concludes state visit after talks with Xi."),
    ("SAROV FIRE",
     "Five killed at nuclear centre",
     "Blaze erupts at Russia's main nuclear research site."),
    ("NOBEL SHAKE-UP",
     "Peace Prize chair ousted",
     "Norway declines to reappoint its chair — a first in 125 years."),
    ("GAZA FLOODS",
     "Winter rain swamps tent camps",
     "Storms flood shelters, wards and schools across Gaza."),
]

NUMBERS = [
    ("$47,856", "Bitcoin's low, lowest since Feb 2024"),
    ("4", "Crypto fear index, a record low"),
    ("6 mo", "Bolton's jail sentence"),
    ("5", "killed in the Sarov fire"),
    ("$2.8bn", "UN hunger appeal, Horn of Africa"),
    ("2 yrs", "González exile ends in Venezuela"),
]


def draw_stories(draw, top):
    """Two rows of three story cards."""
    col_w = (W - 56 - 2 * 16) // 3
    row_h = 148
    y = top
    for row in range(2):
        for col in range(3):
            kicker, head, deck = STORIES[row * 3 + col]
            x = 28 + col * (col_w + 16)
            draw.rectangle([x, y, x + col_w, y + row_h - 16],
                           outline=(190, 184, 168), width=1)
            draw.text((x + 12, y + 10), kicker, font=SANS_B(16), fill=RED)
            yy = y + 34
            yy = text_block(draw, x + 12, yy,
                            wrap(draw, head, SERIF_B(21), col_w - 24),
                            SERIF_B(21), leading=25)
            text_block(draw, x + 12, yy + 4,
                       wrap(draw, deck, SANS(16), col_w - 24),
                       SANS(16), leading=20)
        y += row_h
    return y


def draw_numbers(draw, top):
    """Navy numbers strip along the bottom: number over its label."""
    draw.rectangle([0, top, W, top + 96], fill=NAVY)
    col_w = W // 3
    for i, (num, lab) in enumerate(NUMBERS):
        col, row = i % 3, i // 3
        x = col * col_w + 24
        y = top + 8 + row * 46
        draw.text((x, y), num, font=SANS_B(19), fill=GOLD)
        draw.text((x, y + 22), lab, font=SANS(14),
                  fill=(235, 232, 222))
    return top + 96


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    y = draw_hero(draw)
    y = draw_chart(draw, y)
    y = draw_stories(draw, y + 6)
    draw_numbers(draw, y + 2)
    draw.text((W // 2, H - 22),
              "Sources: Reuters · BBC · Al Jazeera · Wall Street Journal",
              font=SANS(13), fill=GREY, anchor="ma")
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
