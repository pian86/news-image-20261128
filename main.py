#!/usr/bin/env python3
"""make.fun bounty entry: Sum up 28 November's world news in one image.

Draws the 1024x1024 newspaper-front-page infographic procedurally
with PIL (crisp real text — no AI-generated pixels, no embedded image
data) and writes it to /output/entry.png.

Layout, top to bottom: masthead ("THE WORLD" + date line), a 2x3 grid
of story cards (one per headline), a navy markets strip, and a sources
footer.

No network access. Deterministic: the same drawing code always
produces identical bytes.
"""

import os
from dataclasses import dataclass

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# Page geometry
# ---------------------------------------------------------------------------
PAGE_W, PAGE_H = 1024, 1024

# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------
PAPER = (248, 244, 236)      # off-white newsprint
INK = (26, 26, 26)           # headline / masthead text
CARD = (255, 255, 255)       # story card background
BORDER = (216, 210, 196)     # story card outline
MUTED = (90, 86, 76)         # subtitle / footer text
SUMMARY_INK = (64, 60, 52)   # story summary text
WHITE = (255, 255, 255)      # number badge text, markets text
RED = (178, 38, 30)
NAVY = (31, 42, 68)
GOLD = (184, 134, 11)
MARKETS_LABEL = (232, 196, 106)  # "MARKETS" label on the navy strip

# ---------------------------------------------------------------------------
# Font files
# ---------------------------------------------------------------------------
SERIF_BOLD_PATH = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_PATH = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# ---------------------------------------------------------------------------
# Type sizes
# ---------------------------------------------------------------------------
TITLE_SIZE = 96        # masthead "THE WORLD"
DATE_SIZE = 26         # "SATURDAY, 28 NOVEMBER 2026"
SUBTITLE_SIZE = 20     # "THE DAY IN WORLD NEWS ..."
BADGE_SIZE = 19        # story number inside the circle badge
LOCATION_SIZE = 20     # story location tag (e.g. "AFGHANISTAN")
HEADLINE_SIZE = 29     # story headline
SUMMARY_SIZE = 19      # story summary
MARKETS_LABEL_SIZE = 22  # "MARKETS"
MARKETS_TEXT_SIZE = 18   # markets strip content
FOOTER_SIZE = 18       # sources footer

# ---------------------------------------------------------------------------
# Masthead layout
# ---------------------------------------------------------------------------
TITLE_Y = 42           # masthead title baseline (anchor "ma")
RULE_Y = 158           # first rule under the title
RULE_X = 48            # rule inset from the page edge
RULE_WIDTH = 3
RULE_GAP = 7           # second (red) rule sits this far below the first
DATE_Y = 182
SUBTITLE_Y = 216

# ---------------------------------------------------------------------------
# Story grid layout (2 columns x 3 rows)
# ---------------------------------------------------------------------------
GRID_MARGIN_X = 44     # page side margin (MX)
GRID_GUTTER = 20       # gap between the two columns (GUT)
GRID_TOP = 256         # top of the first row (TOP)
CARD_H = 196           # card height (BH)
CARD_ROW_GAP = 14      # vertical gap between rows
CARD_W = (PAGE_W - 2 * GRID_MARGIN_X - GRID_GUTTER) // 2  # 458

# ---------------------------------------------------------------------------
# Story card internals
# ---------------------------------------------------------------------------
CARD_RADIUS = 6        # rounded corners
ACCENT_BAR_H = 6       # coloured strip across the top of the card
BADGE_CX_OFF = 34      # number badge centre, x offset from card left
BADGE_CY_OFF = 36      # number badge centre, y offset from card top
BADGE_R = 17           # number badge radius
LOCATION_X_OFF = 60    # location tag x offset from card left
TEXT_X_OFF = 22        # headline/summary text x offset from card left
TEXT_W = CARD_W - 44   # headline/summary wrap width (414)
HEADLINE_Y_OFF = 62    # first headline line, y offset from card top
HEADLINE_LINE_H = 35   # headline line height
SUMMARY_GAP = 6        # gap between last headline line and summary
SUMMARY_LINE_H = 25    # summary line height
MAX_TEXT_LINES = 2     # headline and summary are each capped at 2 lines

# ---------------------------------------------------------------------------
# Markets strip layout
# ---------------------------------------------------------------------------
MARKETS_TOP = GRID_TOP + 3 * CARD_H + 2 * CARD_ROW_GAP + CARD_ROW_GAP  # 886
MARKETS_H = 64
MARKETS_LABEL_X_OFF = 22   # "MARKETS" x offset from strip left
MARKETS_TEXT_X_OFF = 168   # markets content x offset from strip left

# ---------------------------------------------------------------------------
# Footer layout
# ---------------------------------------------------------------------------
FOOTER_BOTTOM_OFF = 52  # footer baseline sits this far above the bottom

# ---------------------------------------------------------------------------
# Static copy
# ---------------------------------------------------------------------------
MASTHEAD_TITLE = "THE WORLD"
DATE_LINE = "SATURDAY, 28 NOVEMBER 2026"
SUBTITLE_LINE = "THE DAY IN WORLD NEWS  —  SIX STORIES, ONE IMAGE"
MARKETS_LINE = "S&P 500 +1.6%    ·    Shanghai +3.7%    ·    Brent $91    ·    Black Friday $13.1B"
FOOTER_LINE = "Sources: AP · Reuters  —  One image, the day's world news."

# ---------------------------------------------------------------------------
# Fonts, loaded once at import (never re-loaded per draw call)
# ---------------------------------------------------------------------------


def _load_font(path, size):
    return ImageFont.truetype(path, size)


FONTS = {
    "title": _load_font(SERIF_BOLD_PATH, TITLE_SIZE),
    "date": _load_font(SANS_BOLD_PATH, DATE_SIZE),
    "subtitle": _load_font(SANS_PATH, SUBTITLE_SIZE),
    "badge": _load_font(SANS_BOLD_PATH, BADGE_SIZE),
    "location": _load_font(SANS_BOLD_PATH, LOCATION_SIZE),
    "headline": _load_font(SERIF_BOLD_PATH, HEADLINE_SIZE),
    "summary": _load_font(SANS_PATH, SUMMARY_SIZE),
    "markets_label": _load_font(SANS_BOLD_PATH, MARKETS_LABEL_SIZE),
    "markets_text": _load_font(SANS_PATH, MARKETS_TEXT_SIZE),
    "footer": _load_font(SANS_PATH, FOOTER_SIZE),
}


# ---------------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Story:
    """One front-page story: number badge, location tag, accent colour,
    headline and one-line summary."""

    number: str
    location: str
    color: tuple
    headline: str
    summary: str


STORIES = [
    Story("01", "AFGHANISTAN", (178, 38, 30),
          "Blast beside Afghan school kills 10, wounds 110",
          "Depot blast beside a middle school in Kunar; most of the dead are students."),
    Story("02", "TAIWAN", (14, 107, 122),
          "Taiwan votes as China sends 33 warplanes",
          "KMT holds Taipei and New Taipei; voters also decide a nuclear-energy referendum."),
    Story("03", "SPAIN", (183, 121, 31),
          "Spain heads to snap election with right ahead",
          "PP leads final polls; with far-right Vox it could win a majority on Sunday."),
    Story("04", "UKRAINE", (43, 76, 126),
          "Record drone night over Russia and Ukraine",
          "Moscow claims 1,246 drones downed; Kyiv proposes a Black Sea ceasefire."),
    Story("05", "AUSTRALIA", (46, 125, 50),
          "Victoria landslide ends 12 years of Labor rule",
          "Conservatives sweep the state election; Jess Wilson is set to become premier."),
    Story("06", "MYANMAR", (106, 61, 154),
          "Airstrike on wedding kills about 20",
          "Witnesses say a wedding venue was hit, in the latest deadly strike on civilians."),
]


# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(draw):
    """Newspaper name, double rule, date line and subtitle."""
    draw.text((PAGE_W // 2, TITLE_Y), MASTHEAD_TITLE,
              font=FONTS["title"], fill=INK, anchor="ma")
    draw.line([(RULE_X, RULE_Y), (PAGE_W - RULE_X, RULE_Y)],
              fill=INK, width=RULE_WIDTH)
    draw.line([(RULE_X, RULE_Y + RULE_GAP), (PAGE_W - RULE_X, RULE_Y + RULE_GAP)],
              fill=RED, width=RULE_WIDTH)
    draw.text((PAGE_W // 2, DATE_Y), DATE_LINE,
              font=FONTS["date"], fill=RED, anchor="ma")
    draw.text((PAGE_W // 2, SUBTITLE_Y), SUBTITLE_LINE,
              font=FONTS["subtitle"], fill=MUTED, anchor="ma")


def draw_story_card(draw, story, x0, y0):
    """One story card: white rounded card, coloured accent bar on top,
    number badge + location tag, headline (up to 2 lines) and summary
    (up to 2 lines). The summary starts right below the headline, so its
    y position depends on how many headline lines were drawn."""
    x1, y1 = x0 + CARD_W, y0 + CARD_H
    draw.rounded_rectangle([x0, y0, x1, y1], radius=CARD_RADIUS,
                           fill=CARD, outline=BORDER, width=1)
    draw.rectangle([x0, y0, x1, y0 + ACCENT_BAR_H], fill=story.color)

    # number badge
    cx, cy = x0 + BADGE_CX_OFF, y0 + BADGE_CY_OFF
    draw.ellipse([cx - BADGE_R, cy - BADGE_R, cx + BADGE_R, cy + BADGE_R],
                 fill=story.color)
    draw.text((cx, cy), story.number,
              font=FONTS["badge"], fill=WHITE, anchor="mm")

    # location tag
    draw.text((x0 + LOCATION_X_OFF, y0 + BADGE_CY_OFF), story.location,
              font=FONTS["location"], fill=story.color, anchor="lm")

    # headline (serif bold, up to 2 lines)
    tx = x0 + TEXT_X_OFF
    hy = y0 + HEADLINE_Y_OFF
    for line in wrap(draw, story.headline, FONTS["headline"], TEXT_W)[:MAX_TEXT_LINES]:
        draw.text((tx, hy), line, font=FONTS["headline"], fill=INK)
        hy += HEADLINE_LINE_H

    # summary (sans, up to 2 lines)
    sy = hy + SUMMARY_GAP
    for line in wrap(draw, story.summary, FONTS["summary"], TEXT_W)[:MAX_TEXT_LINES]:
        draw.text((tx, sy), line, font=FONTS["summary"], fill=SUMMARY_INK)
        sy += SUMMARY_LINE_H


def draw_story_grid(draw):
    """2x3 grid of story cards, filled left to right, top to bottom."""
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = GRID_MARGIN_X + col * (CARD_W + GRID_GUTTER)
        y0 = GRID_TOP + row * (CARD_H + CARD_ROW_GAP)
        draw_story_card(draw, story, x0, y0)


def draw_markets_strip(draw):
    """Navy strip with the day's market numbers."""
    my0 = MARKETS_TOP
    my1 = my0 + MARKETS_H
    mid_y = (my0 + my1) // 2
    draw.rounded_rectangle([GRID_MARGIN_X, my0, PAGE_W - GRID_MARGIN_X, my1],
                           radius=CARD_RADIUS, fill=NAVY)
    draw.text((GRID_MARGIN_X + MARKETS_LABEL_X_OFF, mid_y), "MARKETS",
              font=FONTS["markets_label"], fill=MARKETS_LABEL, anchor="lm")
    draw.text((GRID_MARGIN_X + MARKETS_TEXT_X_OFF, mid_y), MARKETS_LINE,
              font=FONTS["markets_text"], fill=WHITE, anchor="lm")


def draw_footer(draw):
    """Sources line centred near the bottom of the page."""
    draw.text((PAGE_W // 2, PAGE_H - FOOTER_BOTTOM_OFF), FOOTER_LINE,
              font=FONTS["footer"], fill=MUTED, anchor="ma")


def main():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)

    draw_masthead(draw)
    draw_story_grid(draw)
    draw_markets_strip(draw)
    draw_footer(draw)

    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", format="PNG", optimize=True)
    print("saved /output/entry.png", img.size)


if __name__ == "__main__":
    main()
