#!/usr/bin/env python3
"""Draw the front page for Friday 4 December 2026 as a 1024x1024 PNG.

Build-time only: run `python3 draw.py` (needs Pillow + Liberation fonts)
to regenerate entry.png. The graded entrypoint is main.py, which only
copies the committed entry.png (Python standard library only).

Layout safety: every text fragment is drawn through draw_line(), which
records its bounding box; check_layout() then asserts that no two boxes
intersect and that every box sits inside the canvas. The script exits
non-zero on any overlap or off-canvas box.
"""

import hashlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952 usable width

PAPER = (248, 244, 236)
INK = (20, 20, 20)
GREY = (90, 86, 78)
RED = (155, 27, 30)
RULE = (40, 40, 40)
LIGHT_RULE = (180, 174, 162)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

RECTS = []  # (x0, y0, x1, y1, label)


def font(path, size):
    return ImageFont.truetype(path, size)


def record(x, y, w, h, label):
    RECTS.append((x, y, x + w, y + h, label))


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns lines that each fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, path, start_size, max_w, max_lines, min_size=12):
    """Largest font size (<= start_size) whose wrap fits max_lines."""
    size = start_size
    while size > min_size:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
    fnt = font(path, min_size)
    return fnt, wrap(draw, text, fnt, max_w)


def draw_line(draw, x, y, text, fnt, fill=INK, label=""):
    """Draw one line of text and record its box. Returns its width."""
    w = int(draw.textlength(text, font=fnt))
    h = fnt.size
    draw.text((x, y), text, font=fnt, fill=fill)
    record(x, y, w, h, label or text[:40])
    return w


def draw_block(draw, x, y, lines, fnt, fill=INK, leading=None, label=""):
    """Draw wrapped lines stacked; returns the y just below the block."""
    lh = leading if leading is not None else int(fnt.size * 1.18)
    for i, line in enumerate(lines):
        draw_line(draw, x, y + i * lh, line, fnt, fill, f"{label}:{i}")
    return y + len(lines) * lh


def hrule(draw, x, y, w, weight=2, fill=RULE):
    draw.rectangle([x, y, x + w, y + weight - 1], fill=fill)


# ---------------------------------------------------------------- content
MASTHEAD = "THE WORLD TODAY"
DATE_LINE = "FRIDAY, 4 DECEMBER 2026"
EDITION = "WORLD EDITION  \u00b7  No. 338"
TAGLINE = "All the world's news \u2014 on one page."

LEAD_KICKER = "NVIDIA IN THE SENATE  \u00b7  LEAD STORY"
LEAD_HEADLINE = ("Senators grill Nvidia chief over China chips "
                 "and spy affair")
LEAD_DECK = ("Jensen Huang faced more than three hours of questioning "
             "from both parties over an affair with an executive "
             "suspected of Chinese intelligence ties \u2014 and how US "
             "chips reached China despite export controls.")
LEAD_BODY = ("Huang, the lone witness before the Senate Banking Committee "
             "on Thursday, told senators that Nvidia\u2019s most advanced "
             "AI chips were smuggled into China. The grilling, joined by "
             "Republicans as well as Democrats, came less than a month "
             "after Huang acknowledged the relationship. The hearing "
             "closed with the chairman calling a vote on subpoenaing "
             "Commerce Secretary Howard Lutnick if he does not appear "
             "on 17 December.")
LEAD_STATS = [
    ("3+ hrs", "Senate grilling"),
    ("1", "lone witness"),
    ("Dec 17", "Lutnick date sought"),
    ("China", "chips \u2018smuggled\u2019 there"),
]

CARDS = [
    ("UKRAINE",
     "Russian strike on Kyiv mall kills four",
     "A missile hit the roof of the Oasis mall in Obolon on Thursday, "
     "the third straight day of daytime strikes on the capital. At "
     "least 24 civilians were killed across Ukraine the day before, "
     "including at an opera house."),
    ("MIDDLE EAST",
     "Oil slides as Hormuz attacks go on",
     "Brent crude fell 2.5% to $93 a barrel on Thursday as rising US "
     "supplies eased fears of disruption. Iran kept up attacks on "
     "tankers in the Strait of Hormuz into December, and Houthis "
     "targeted Saudi energy sites."),
    ("UNITED STATES",
     "Trump signs 63 pardons and commutations",
     "The White House said the batch, the largest of his second term, "
     "covers drug offences and Clean Air Act violations. His "
     "second-term clemency total now passes 220 \u2014 the most since "
     "Bill Clinton."),
    ("PHILIPPINES",
     "Duterte takes stand at impeachment trial",
     "Vice President Sara Duterte is expected to testify on Friday, "
     "denying claims she amassed unexplained wealth, in a trial that "
     "could end her 2028 presidential ambitions."),
    ("AUSTRALIA",
     "Sydney swelters in first summer heatwave",
     "Temperatures were forecast to hit 39\u00b0C in the harbour city "
     "and pass 40\u00b0C in western suburbs on Friday, with total fire "
     "bans across Greater Sydney and the Blue Mountains."),
    ("INDIA",
     "India passes bills to redraw parliament",
     "Parliament passed bills paving the way for more MPs, from 543 to "
     "about 850, and women\u2019s reservation in legislatures. The "
     "central bank\u2019s rate decision is due on Friday."),
]

BRIEFS = [
    "Rupiah hits record low of 18,437 per dollar; Bank Indonesia steps in.",
    "Monash IVF says a data breach exposed patients\u2019 health records.",
    "EU ministers agree to tighten visa rules for Russians.",
    "Kim Jong Un ends first China state visit; ties at a \u2018new higher stage\u2019.",
    "Billionaires\u2019 wealth hits a record near $20 trillion, UBS says.",
    "F1 season finale begins in Abu Dhabi; title decided on Sunday.",
]

FOOTER = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 USA Today  "
          "\u2014  All stories first reported 3\u20134 December 2026.")


# ---------------------------------------------------------------- drawing
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    meta = font(SANS, 15)
    draw_line(d, MARGIN, 28, DATE_LINE, meta, GREY, "meta:date")
    w_ed = int(d.textlength(EDITION, font=meta))
    draw_line(d, W - MARGIN - w_ed, 28, EDITION, meta, GREY, "meta:edition")

    name_fnt = font(SERIF_BOLD, 82)
    name_w = int(d.textlength(MASTHEAD, font=name_fnt))
    draw_line(d, (W - name_w) // 2, 48, MASTHEAD, name_fnt, INK, "masthead")
    hrule(d, MARGIN, 140, CW, 3)
    hrule(d, MARGIN, 146, CW, 1)

    # --- lead story ----------------------------------------------------
    y = 160
    kick = font(SANS_BOLD, 17)
    draw_line(d, MARGIN, y, LEAD_KICKER, kick, RED, "lead:kicker")
    y += 30

    head_fnt, head_lines = fit(d, LEAD_HEADLINE, SERIF_BOLD, 50, CW, 2)
    y = draw_block(d, MARGIN, y, head_lines, head_fnt, INK,
                   leading=int(head_fnt.size * 1.08), label="lead:headline")
    y += 8

    deck_fnt, deck_lines = fit(d, LEAD_DECK, SERIF_ITALIC, 23, CW, 2)
    y = draw_block(d, MARGIN, y, deck_lines, deck_fnt, INK,
                   leading=int(deck_fnt.size * 1.22), label="lead:deck")
    y += 8

    body_fnt, body_lines = fit(d, LEAD_BODY, SERIF, 19, CW, 3)
    y = draw_block(d, MARGIN, y, body_lines, body_fnt, INK,
                   leading=int(body_fnt.size * 1.28), label="lead:body")
    y += 12

    # stats strip inside the lead block
    hrule(d, MARGIN, y, CW, 1, LIGHT_RULE)
    y += 8
    stat_num = font(SERIF_BOLD, 22)
    stat_lab = font(SANS, 14)
    col_w = CW // 4
    for i, (num, lab) in enumerate(LEAD_STATS):
        x = MARGIN + i * col_w
        if i:
            d.line([x - 10, y, x - 10, y + 34], fill=LIGHT_RULE, width=1)
        draw_line(d, x, y, num, stat_num, RED, f"stat:{i}:num")
        nw = int(d.textlength(num, font=stat_num))
        draw_line(d, x + nw + 8, y + 5, lab, stat_lab, GREY,
                  f"stat:{i}:lab")
    y += 40
    hrule(d, MARGIN, y, CW, 2)
    y += 14

    # --- six cards, 3 columns x 2 rows --------------------------------
    gutter = 20
    card_w = (CW - 2 * gutter) // 3
    card_h = 165
    for row in range(2):
        for col in range(3):
            kicker, headline, body = CARDS[row * 3 + col]
            x = MARGIN + col * (card_w + gutter)
            cy = y + row * (card_h + 10)
            hrule(d, x, cy, card_w, 2)
            cy += 10
            kf = font(SANS_BOLD, 14)
            draw_line(d, x, cy, kicker, kf, RED, f"card{row}{col}:kicker")
            cy += 22
            hf, hl = fit(d, headline, SERIF_BOLD, 23, card_w, 2)
            cy = draw_block(d, x, cy, hl, hf, INK,
                            leading=int(hf.size * 1.12),
                            label=f"card{row}{col}:headline")
            cy += 5
            bf, bl = fit(d, body, SERIF, 15, card_w, 4)
            draw_block(d, x, cy, bl, bf, INK,
                       leading=int(bf.size * 1.25),
                       label=f"card{row}{col}:body")
    y += 2 * card_h + 10 + 10

    # --- In Brief ------------------------------------------------------
    hrule(d, MARGIN, y, CW, 2)
    y += 10
    brief_head = font(SANS_BOLD, 17)
    draw_line(d, MARGIN, y, "IN BRIEF", brief_head, RED, "brief:head")
    y += 26
    brief_fnt = font(SANS, 14)
    col_w = (CW - gutter) // 2
    for i, item in enumerate(BRIEFS):
        col = i % 2
        r = i // 2
        x = MARGIN + col * (col_w + gutter)
        by = y + r * 22
        bullet = "\u2022  "
        lines = wrap(d, bullet + item, brief_fnt, col_w)
        draw_block(d, x, by, lines[:2], brief_fnt, INK,
                   leading=17, label=f"brief:{i}")
    y += 3 * 22 + 6

    # --- footer --------------------------------------------------------
    hrule(d, MARGIN, y, CW, 1, LIGHT_RULE)
    y += 8
    foot = font(SANS, 12)
    fw = int(d.textlength(FOOTER, font=foot))
    draw_line(d, (W - fw) // 2, y, FOOTER, foot, GREY, "footer")

    return img


def check_layout():
    """No two recorded text boxes may intersect; all must be on-canvas."""
    overlaps = []
    for i in range(len(RECTS)):
        x0, y0, x1, y1, lab = RECTS[i]
        if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
            overlaps.append(f"OFF-CANVAS {lab}: {(x0, y0, x1, y1)}")
        for j in range(i + 1, len(RECTS)):
            a0, b0, a1, b1, lab2 = RECTS[j]
            if x0 < a1 and a0 < x1 and y0 < b1 and b0 < y1:
                overlaps.append(f"OVERLAP {lab} <-> {lab2}")
    return overlaps


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("entry.png")
    img = render()
    problems = check_layout()
    print(f"text boxes recorded: {len(RECTS)}")
    print(f"layout problems: {len(problems)}")
    for p in problems:
        print("  " + p)
    if problems:
        sys.exit(1)
    img.save(out, format="PNG")
    data = out.read_bytes()
    print(f"wrote {out} ({len(data)} bytes)")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
