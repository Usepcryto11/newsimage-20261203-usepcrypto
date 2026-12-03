#!/usr/bin/env python3
"""Draw the news-image-20261203 front page: one 1024x1024 PNG summing up
Thursday 3 December 2026's world news. Pure PIL, system fonts only, no
network, fully deterministic. Run: python3 draw.py [out.png]"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (31, 42, 68)
GREY = (90, 86, 78)
RULE = (18, 18, 18)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif-Bold.ttf")
SERIF_REG = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_width, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    leading = leading if leading is not None else int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame: thick border + thin inner rule.
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=4)
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=1)

    # ---------- Masthead ----------
    mast = font(SERIF, 62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 34), title, font=mast, fill=INK)
    # Small globe motif left of the title.
    cx, cy, r = 78, 66, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=3)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=1)
    d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=NAVY, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=NAVY, width=2)
    d.line([cx, cy - r, cx, cy + r], fill=NAVY, width=2)
    d.ellipse([cx - 12, cy - r, cx + 12, cy + r], outline=NAVY, width=2)
    # Mirror motif on the right.
    cx = W - 78
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=3)
    d.arc([cx - r, cy - r, cx + r, cy + r], 20, 160, fill=NAVY, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=NAVY, width=2)
    d.line([cx, cy - r, cx, cy + r], fill=NAVY, width=2)
    d.ellipse([cx - 12, cy - r, cx + 12, cy + r], outline=NAVY, width=2)

    d.line([40, 112, W - 40, 112], fill=RULE, width=2)
    date_f = font(SANS_BOLD, 23)
    date = "THURSDAY, 3 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 120), date, font=date_f, fill=RED)
    sub_f = font(SANS, 13)
    sub = "THE DAY'S WORLD NEWS  •  ONE PAGE  •  ALL THE STORIES THAT MATTERED"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 150), sub, font=sub_f, fill=GREY)
    d.line([40, 176, W - 40, 176], fill=RULE, width=3)
    d.line([40, 181, W - 40, 181], fill=RULE, width=1)

    # ---------- Lead story: Kim in Beijing ----------
    y = 196
    kick_f = font(SANS_BOLD, 14)
    d.text((40, y), "CHINA  •  DIPLOMACY", font=kick_f, fill=RED)
    y += 22
    head_f = font(SERIF, 29)
    y = text_block(d, 40, y, "Kim Jong Un arrives in Beijing for his first state "
                   "visit in 15 years", head_f, INK, W - 80, leading=35)
    y += 4
    sum_f = font(SANS, 16)
    y = text_block(d, 40, y, "Xi Jinping welcomes the North Korean leader, who "
                   "travelled by armoured train, and pledges \u201cunyielding\u201d "
                   "support, vowing stronger economic and diplomatic ties.",
                   sum_f, INK, W - 80, leading=21)
    d.line([40, y + 8, W - 40, y + 8], fill=RULE, width=2)

    # ---------- Two-column grid: stories 2-7 ----------
    stories = [
        ("OBITUARY  •  BUSINESS",
         "Warren Buffett dies at 96",
         "The legendary investor and Berkshire Hathaway chairman dies "
         "aged 96; tributes pour in from financial leaders worldwide."),
        ("UNITED STATES",
         "House votes 419\u20134 to force release of Epstein files",
         "The US House passes a measure compelling disclosure of more "
         "documents from the Epstein case."),
        ("INDIA",
         "India passes Delimitation Bill; parliament to grow to 850 seats",
         "Lok Sabha passes both bills with 363 votes, adding a 33% "
         "quota for women."),
        ("OBITUARY  •  FILM",
         "Michael Caine dies at 93",
         "The acclaimed British actor and two-time Academy Award winner "
         "dies aged 93."),
        ("LEBANON  •  UNITED NATIONS",
         "UN: Israel may have committed war crimes in Lebanon",
         "A UN investigation finds reasonable grounds to believe Israel "
         "committed war crimes and crimes against humanity."),
        ("MIGRATION",
         "Migrant boat sinks off Mauritania; dozens dead",
         "Dozens die and many are missing after a migrant boat capsizes "
         "off the Mauritanian coast amid a surge in deaths at sea."),
    ]
    col_w = 452
    xs = [40, 532]
    grid_top = y + 22
    row_h = 112
    cell_head = font(SERIF, 19)
    cell_sum = font(SANS, 14)
    for i, (kick, head, summ) in enumerate(stories):
        col, row = i % 2, i // 2
        x = xs[col]
        yy = grid_top + row * row_h
        d.text((x, yy), kick, font=kick_f, fill=RED)
        yy += 20
        yy = text_block(d, x, yy, head, cell_head, INK, col_w, leading=23)
        yy += 2
        text_block(d, x, yy, summ, cell_sum, INK, col_w, leading=18)
        # Vertical divider between columns.
        if col == 0:
            d.line([506, grid_top - 2, 506, grid_top + 3 * row_h - 14],
                   fill=(200, 192, 178), width=1)
        # Horizontal divider between rows.
        if row < 2:
            d.line([x, grid_top + (row + 1) * row_h - 12, x + col_w,
                    grid_top + (row + 1) * row_h - 12],
                   fill=(200, 192, 178), width=1)

    storm_top = grid_top + 3 * row_h + 2  # 688
    d.line([40, storm_top, W - 40, storm_top], fill=RULE, width=2)

    # ---------- Story 8: California storm (full width) ----------
    y = storm_top + 10
    d.rectangle([40, y, 48, y + 62], fill=RED)
    d.text((60, y), "WEATHER  •  CALIFORNIA", font=kick_f, fill=RED)
    y += 20
    y = text_block(d, 60, y, "Monster storm swamps California; 1 dead, "
                   "Los Angeles in emergency", font(SERIF, 21), INK,
                   W - 100, leading=25)
    y += 2
    text_block(d, 60, y, "Flash floods and landslides hit Southern California "
               "and Mexico \u2014 9+ inches of rain in 24 hours in Thousand "
               "Oaks; Death Valley records its wettest day ever.",
               font(SANS, 14), INK, W - 100, leading=18)

    # ---------- Footer strip: also today ----------
    foot_top = 800
    d.rectangle([28, foot_top, W - 28, H - 28], fill=NAVY)
    d.text((48, foot_top + 12), "ALSO TODAY", font=font(SANS_BOLD, 15),
           fill=(248, 244, 236))
    d.line([48, foot_top + 36, W - 48, foot_top + 36],
           fill=(120, 130, 155), width=1)
    items = [
        "November: first month 2\u00b0C above pre-industrial levels",
        "Germany plans a \u20ac6.7bn space defence package",
        "Israeli troops demolish six West Bank settler outposts",
        "Trump clears Syria to receive US military aid",
        "Rockefeller Center Christmas tree lights up tonight",
        "Oxford Word of the Year 2026: \u201cslopaganda\u201d",
        "World\u2019s largest wildlife crossing opens in California",
        "41 elephants die in Botswana\u2019s Kalahari reserve",
        "India\u2013New Zealand 2nd Test drawn; series ends 0\u20130",
        "Padres land Jarren Duran hours before MLB lockout",
    ]
    item_f = font(SANS, 13)
    col_x = [48, 532]
    yy = foot_top + 46
    for i, item in enumerate(items):
        x = col_x[i % 2]
        row = i // 2
        d.text((x, yy + row * 26), "\u2022  " + item, font=item_f,
               fill=(232, 230, 222))

    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
