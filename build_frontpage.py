#!/usr/bin/env python3
"""Render the front page of THE WORLD for Saturday, 5 December 2026.

Fresh, deterministic renderer: same fonts, same strings, same layout on
every run, so two runs produce byte-identical PNG output. Run it with
`python3 build_frontpage.py` from this directory; it writes entry.png
next to this file. main.py then copies that file to /output/entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 36
COLW = W - 2 * MARGIN  # 952

PAPER = (248, 244, 233)   # newsprint off-white
INK = (17, 17, 17)        # near-black
RULE = (17, 17, 17)
RED = (122, 31, 31)       # dark red, used only for kickers
GREY = (90, 90, 90)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill=INK, leading=None):
    """Draw lines top-down; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, x0, x1, width=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)
    return y + width


def centered(draw, text, y, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.2)


def story(draw, x, y, width, kicker, headline, body, head_size=23,
          body_size=17):
    """One column story: red kicker, bold headline, regular body."""
    kfont = font(SANS_BOLD, 13)
    hfont = font(SERIF_BOLD, head_size)
    bfont = font(SERIF, body_size)
    y = draw_lines(draw, [kicker], x, y, kfont, fill=RED,
                   leading=int(kfont.size * 1.3))
    y += 2
    y = draw_lines(draw, wrap(draw, headline, hfont, width), x, y, hfont,
                   leading=int(hfont.size * 1.12))
    y += 3
    y = draw_lines(draw, wrap(draw, body, bfont, width), x, y, bfont,
                   leading=int(bfont.size * 1.28))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # ---- Masthead -----------------------------------------------------
    y = 20
    y = centered(d, "THE WORLD", y, font(SERIF_BOLD, 88))
    y += 2
    # Dateline row.
    dl = font(SANS_BOLD, 15)
    dr = font(SANS, 15)
    d.text((MARGIN, y), "SATURDAY, 5 DECEMBER 2026", font=dl, fill=INK)
    right = "WORLD EDITION  \u2022  No. 339"
    d.text((W - MARGIN - d.textlength(right, font=dr), y), right,
           font=dr, fill=INK)
    y += 22
    y = rule(d, y, MARGIN, W - MARGIN, width=3)
    y += 3
    y = rule(d, y, MARGIN, W - MARGIN, width=1)
    y += 10

    # ---- Lead story ---------------------------------------------------
    y = draw_lines(d, ["UKRAINE PEACE TALKS"], MARGIN, y,
                   font(SANS_BOLD, 16), fill=RED,
                   leading=int(16 * 1.3))
    y += 4
    hfont = font(SERIF_BOLD, 40)
    y = draw_lines(d, wrap(d, "ABU DHABI TALKS END WITHOUT BREAKTHROUGH",
                           hfont, COLW), MARGIN, y, hfont,
                   leading=int(40 * 1.1))
    y += 5
    sfont = font(SERIF_ITALIC, 20)
    y = draw_lines(d, wrap(d, "US envoys fly to Moscow and Dublin as Kyiv "
                           "rejects calls to surrender the Donbas",
                           sfont, COLW), MARGIN, y, sfont,
                   leading=int(20 * 1.25))
    y += 7
    bfont = font(SERIF, 18)
    lead = ("ABU DHABI \u2014 US-mediated talks between Russia and Ukraine "
            "ended in Abu Dhabi without a breakthrough, after two days of "
            "trilateral negotiations over territory and security guarantees. "
            "Washington said the gap between the sides had narrowed, but "
            "Moscow's chief negotiator, Vladimir Medinsky, held to an "
            "uncompromising line on territory, and Kyiv firmly rejected any "
            "proposal to surrender the Donbas. US envoys Jared Kushner and "
            "Steve Witkoff now travel to Moscow to consult President "
            "Vladimir Putin, while other mediators head to Dublin to meet "
            "President Volodymyr Zelensky. The talks did yield one result: "
            "a large-scale prisoner exchange.")
    y = draw_lines(d, wrap(d, lead, bfont, COLW), MARGIN, y, bfont,
                   leading=int(18 * 1.28))
    y += 8
    y = rule(d, y, MARGIN, W - MARGIN, width=1)
    y += 10

    # ---- Two-column stories ------------------------------------------
    left_x = MARGIN
    right_x = MARGIN + COLW // 2 + 12
    half = COLW // 2 - 12  # 464

    y1 = story(d, left_x, y, half, "WASHINGTON",
               "Trump Rejects Iran Deal, Blames Rivals for Midterm Losses",
               "President Donald Trump said the US does not need a peace "
               "deal with Iran, and blamed political opponents for "
               "Republican midterm losses.")
    y2 = story(d, right_x, y, half, "RUSSIA",
               "Blast Kills Five at Russia's Sarov Nuclear Arms Centre",
               "An explosion at Russia's largest nuclear research centre "
               "killed five people. Officials insisted there was no "
               "radiation risk.")
    y = max(y1, y2) + 9
    y = rule(d, y, MARGIN, W - MARGIN, width=1)
    y += 10

    y1 = story(d, left_x, y, half, "TECHNOLOGY",
               "Nvidia Delays Filing After Finding \u201cMaterial "
               "Weaknesses\u201d",
               "Nvidia could not file its quarterly report on time after "
               "finding \u201cmaterial weaknesses\u201d in its internal "
               "controls. Shares fell more than 7%.")
    y2 = story(d, right_x, y, half, "THE WAR IN UKRAINE",
               "Drone Strikes Kill Civilians as Kyiv Deepens Defence Ties",
               "Cross-border drone strikes caused civilian casualties this "
               "week, while Kyiv deepened European defence ties to expand "
               "drone production.")
    y = max(y1, y2) + 9

    # ---- In brief (3 columns x 2 rows) -------------------------------
    box_top = y
    box_bottom = H - 64
    d.rectangle([MARGIN, box_top, W - MARGIN, box_bottom], outline=INK,
                width=1)
    y = box_top + 8
    y = draw_lines(d, ["IN BRIEF"], MARGIN + 12, y,
                   font(SANS_BOLD, 15), fill=RED, leading=18)
    y += 2
    rule(d, y, MARGIN + 12, W - MARGIN - 12, width=1)
    y += 8
    briefs = [
        ("EU SENDS \u20ac1.8BN", "Brussels approved nearly \u20ac1.8bn to "
         "strengthen Ukraine's air defences."),
        ("INDIA LIFTS RATES", "The Reserve Bank of India raised its repo "
         "rate to 6%."),
        ("F-16 DOWN", "A US F-16 crashed near the Strait of Hormuz; the "
         "pilot was rescued."),
        ("FORT HOOD", "The US Army carried out its first execution in 65 "
         "years."),
        ("PAPUA", "The death toll in unrest in Papua, Indonesia, climbed "
         "to 62."),
        ("KUNO", "Four cheetah cubs born at Kuno lift India's cheetah "
         "count to 66."),
    ]
    bfont = font(SERIF, 15)
    blfont = font(SANS_BOLD, 13)
    bx = MARGIN + 12
    bw = (COLW - 24 - 32) // 3
    rows = [(briefs[0], briefs[1], briefs[2]),
            (briefs[3], briefs[4], briefs[5])]
    for row in rows:
        row_top = y
        row_bottom = y
        for i, (label, text) in enumerate(row):
            bx0 = bx + i * (bw + 16)
            yy = draw_lines(d, [label], bx0, row_top, blfont, fill=RED,
                            leading=16)
            yy = draw_lines(d, wrap(d, text, bfont, bw), bx0, yy, bfont,
                            leading=int(15 * 1.25))
            row_bottom = max(row_bottom, yy)
        y = row_bottom + 4
    if y > box_bottom - 4:
        raise SystemExit("layout overflow: briefs end at y=%d, box ends %d"
                         % (y, box_bottom))

    # ---- Footer --------------------------------------------------------
    ffont = font(SANS, 13)
    foot = ("Compiled from wire reports \u2014 every story verified against "
            "multiple sources  \u2022  THE WORLD")
    fw = d.textlength(foot, font=ffont)
    d.text(((W - fw) / 2, H - 46), foot, font=ffont, fill=GREY)

    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
