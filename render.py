#!/usr/bin/env python3
"""Render the 7 December 2026 front page for news-image-20261207.

Draws a 1024x1024 broadsheet, "THE WORLD TODAY", with Pillow and DejaVu
fonts only. No network, no external assets, fully deterministic.
Every story names its source and date on the page.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 228)
INK = (22, 22, 20)
NAVY = (28, 47, 87)
RED = (158, 27, 27)
GOLD = (176, 124, 24)
GRAY = (90, 90, 82)
PANEL = (233, 226, 203)
RULE = (22, 22, 20)
LIGHT_RULE = (180, 172, 150)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif.ttf", s)  # no serif italic on this box
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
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


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_deadline_panel(draw, box):
    """Lead illustration: a clock racing to 11:59 over the Knesset dome."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL, outline=NAVY, width=2)
    draw.text((x0 + 14, y0 + 10), "JERUSALEM  —  11:59 PM",
              font=SANS_B(17), fill=NAVY)
    draw.text((x0 + 14, y0 + 34), "DEADLINE TO FORM A GOVERNMENT",
              font=SANS_B(13), fill=GRAY)
    # clock face
    cx, cy, r = x0 + 100, y0 + 148, 66
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
                 outline=INK, width=3)
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x2 = cx + (r - 10) * math.cos(a)
        y2 = cy + (r - 10) * math.sin(a)
        x3 = cx + (r - 2) * math.cos(a)
        y3 = cy + (r - 2) * math.sin(a)
        draw.line([(x2, y2), (x3, y3)], fill=INK, width=3)
    # hands: just before midnight (11:59)
    a_min = math.radians(59 * 6 - 90)
    draw.line([(cx, cy), (cx + (r - 16) * math.cos(a_min),
                          cy + (r - 16) * math.sin(a_min))], fill=INK, width=3)
    a_hr = math.radians((11 + 59 / 60) * 30 - 90)
    draw.line([(cx, cy), (cx + (r - 34) * math.cos(a_hr),
                          cy + (r - 34) * math.sin(a_hr))], fill=INK, width=5)
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    draw.text((cx - 44, cy + r + 8), "11:59", font=SANS_B(30), fill=RED)
    # Knesset dome silhouette, right of the clock
    dx, dy = x0 + 212, y0 + 178
    draw.rectangle([dx, dy + 34, dx + 88, dy + 62], fill=NAVY)
    draw.polygon([(dx - 5, dy + 36), (dx + 93, dy + 36),
                  (dx + 44, dy - 4), (dx + 44, dy - 4)], fill=NAVY)
    draw.ellipse([dx + 26, dy, dx + 62, dy + 36], fill=NAVY)
    for wx in (dx + 9, dx + 29, dx + 49, dx + 69):
        draw.rectangle([wx, dy + 42, wx + 9, dy + 56], fill=(250, 220, 120))
    draw.text((x0 + 14, y1 - 34), "ONE MINUTE TO MIDNIGHT",
              font=SANS_B(15), fill=INK)


def icon_tanker(draw, x, y, s):
    # hull
    draw.polygon([(x + 2, y + 26), (x + s - 2, y + 26), (x + s - 8, y + s - 4),
                  (x + 8, y + s - 4)], fill=NAVY)
    draw.rectangle([x + 10, y + 12, x + 30, y + 26], fill=NAVY)
    draw.line([(x + 20, y + 12), (x + 20, y + 2)], fill=NAVY, width=3)
    # flame
    fx, fy = x + s - 18, y + 6
    draw.polygon([(fx, fy + 16), (fx - 8, fy + 4), (fx - 2, fy + 8),
                  (fx + 2, fy - 6), (fx + 6, fy + 6), (fx + 10, fy + 2),
                  (fx + 8, fy + 16)], fill=RED)


def icon_ballot(draw, x, y, s):
    # ballot box with a marble dropping in
    draw.rectangle([x + 6, y + 22, x + s - 6, y + s - 4], fill=NAVY)
    draw.rectangle([x + 2, y + 16, x + s - 2, y + 22], fill=NAVY)
    draw.rectangle([x + s // 2 - 8, y + 17, x + s // 2 + 8, y + 21],
                   fill=PAPER)
    draw.ellipse([x + s // 2 - 6, y + 2, x + s // 2 + 6, y + 14],
                 fill=RED, outline=INK, width=1)
    draw.text((x + 12, y + 30), "39%", font=SANS_B(15), fill=(255, 255, 255))


def icon_flag(draw, x, y, s):
    # checkered flag on a pole
    draw.line([(x + 6, y + 2), (x + 6, y + s - 2)], fill=INK, width=3)
    fx, fy, fw, fh = x + 8, y + 4, s - 12, 30
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([fx + c * fw // 4, fy + r * fh // 3,
                                fx + (c + 1) * fw // 4,
                                fy + (r + 1) * fh // 3], fill=INK)
    draw.rectangle([fx, fy, fx + fw, fy + fh], outline=INK, width=2)
    # speed lines
    for i, yy in enumerate((y + 44, y + 50, y + 56)):
        draw.line([(x + 12, yy), (x + 12 + 26 - i * 6, yy)], fill=RED, width=3)


def icon_candle(draw, x, y, s):
    # candle flame over a small bowl of light
    fx, fy = x + s // 2, y + 12
    draw.polygon([(fx, fy + 14), (fx - 9, fy + 2), (fx - 3, fy + 4),
                  (fx, fy - 10), (fx + 3, fy + 4), (fx + 9, fy + 2)],
                 fill=GOLD)
    draw.rectangle([fx - 6, y + 26, fx + 6, y + 44], fill=NAVY)
    draw.ellipse([x + 4, y + 44, x + s - 4, y + s - 2], fill=PANEL,
                 outline=GOLD, width=2)


def story(draw, x, y, w, kicker, headline, body, source, icon=None):
    """One grid story cell; returns y below the cell."""
    text_w = w
    if icon is not None:
        icon(draw, x + w - 56, y + 2, 56)
        text_w = w - 66
    draw.text((x, y), kicker, font=SANS_B(14), fill=RED)
    y += 22
    y = para(draw, (x, y), headline, SERIF_B(24), text_w, 30)
    y += 3
    y = para(draw, (x, y), body, SANS(15), w, 20)
    y += 3
    draw.text((x, y), source, font=SERIF_I(13), fill=GRAY)
    return y + 17


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34
    R = W - M  # right edge 990

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = SERIF_B(62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 22), title, font=tf, fill=INK)
    rule(d, M, R, 96, 3)
    rule(d, M, R, 101, 1)
    dl = "MONDAY, 7 DECEMBER 2026"
    df = SANS_B(23)
    d.text(((W - d.textlength(dl, font=df)) / 2, 110), dl, font=df, fill=NAVY)
    left = "VOL. I — No. 37"
    right = "ONE DAY · ONE PAGE"
    d.text((M, 116), left, font=SANS(14), fill=GRAY)
    d.text((R - d.textlength(right, font=SANS(14)), 116), right,
           font=SANS(14), fill=GRAY)
    rule(d, M, R, 146, 3)

    # ---- lead story ----
    lx, lw = M, 596
    d.text((lx, 160), "★  LEAD STORY — ISRAEL", font=SANS_B(16), fill=RED)
    y = 186
    y = para(d, (lx, y), "ISRAEL'S MIDNIGHT GAMBLE",
             SERIF_B(46), lw, 54)
    y += 10
    y = para(d, (lx, y),
             "Former general Gadi Eisenkot raced a midnight deadline to "
             "tell President Herzog he can form a government that would "
             "oust PM Benjamin Netanyahu, after an election that produced "
             "no clear winner. Hours earlier, Israel said it killed Hamas "
             "military chief Nafez Sabih in an overnight Gaza City strike "
             "— the fifth Hamas military leader killed since October.",
             SANS(19), lw, 26)
    y += 6
    d.text((lx, y), "— NBC News, 6 Dec 2026", font=SERIF_I(15), fill=GRAY)
    draw_deadline_panel(d, (656, 160, R, 466))

    rule(d, M, R, 486, 2)

    # ---- 2x2 grid ----
    col_w = 466
    x2 = M + col_w + 24
    story(d, M, 498, col_w,
          "MIDDLE EAST",
          "FIVE TANKERS ABLAZE IN HORMUZ",
          "Iran's Revolutionary Guard says five tankers caught fire in the "
          "eastern Strait of Hormuz. The claims are unverified; UKMTO "
          "reports three vessels struck.",
          "— TBS News (Reuters), 6 Dec 2026",
          icon_tanker)
    story(d, x2, 498, col_w,
          "AFRICA",
          "BARROW WINS THIRD TERM",
          "President Adama Barrow wins a third term with 39.3% of the "
          "vote, ahead of Ousainou Darboe's 34.5%, in provisional results "
          "from all 53 constituencies.",
          "— Reuters, 6 Dec 2026",
          icon_ballot)
    rule(d, M, R, 672, 1, fill=LIGHT_RULE)
    story(d, M, 688, col_w,
          "SPORT",
          "VERSTAPPEN STEALS THE FINALE",
          "Max Verstappen passes Oscar Piastri on the penultimate lap to "
          "win the Abu Dhabi season finale. Kimi Antonelli takes the 2026 "
          "drivers' title.",
          "— Formula1.com, 6 Dec 2026",
          icon_flag)
    story(d, x2, 688, col_w,
          "AUSTRALIA",
          "BONDI REMEMBERS IN LIGHT",
          "A concert at Bondi Beach and 6,000 glowing clay vessels at "
          "Archer Park mark a year since the attack that killed 15. The "
          "main anniversary is 14 December.",
          "— NSW Government, Dec 2026",
          icon_candle)

    rule(d, M, R, 856, 2)

    # ---- also today strip ----
    d.text((M, 872), "ALSO TODAY", font=SANS_B(16), fill=RED)
    strip = [
        ("GULF — ", "US F-16 down near Hormuz, 4 Dec; cause disputed. "
         "(Al Jazeera, 5 Dec)"),
        ("EUROPE — ", "Le Pen meets Meloni in Rome today on political "
         "cooperation. (7 Dec)"),
        ("NEW ZEALAND — ", "Luxon takes finance in a reshuffle; "
         "Black Ferns Sevens win 41–10. (7 Dec)"),
        ("MARKETS — ", "The US Federal Reserve meets this week to set "
         "rates. (Dec 2026)"),
    ]
    sw = (R - M - 3 * 16) // 4
    for i, (lead, rest) in enumerate(strip):
        sx = M + i * (sw + 16)
        yy = 898
        yy = para(d, (sx, yy), lead, SANS_B(15), sw, 20)
        yy = para(d, (sx, yy), rest, SANS(15), sw, 20)
        if i < 3:
            d.line([(sx + sw + 8, 898), (sx + sw + 8, 960)],
                   fill=LIGHT_RULE, width=1)

    rule(d, M, R, 978, 1)
    foot = "THE WORLD TODAY  •  The news of Monday, 7 December 2026"
    ff = SANS(13)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 986), foot, font=ff, fill=GRAY)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
