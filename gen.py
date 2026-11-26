"""Draw the front page for news-image-20261126 (Thursday, 26 November 2026).

Local-only generator (uses PIL). The graded program is main.py, which copies
the entry.png this script writes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 48
PAPER = (248, 244, 236)
INK = (25, 25, 25)
MUTED = (90, 86, 78)
RED = (168, 38, 28)
RULE = (25, 25, 25)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_width, line_height):
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_height
    return y


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y


def rule(draw, y, weight=2, x0=MARGIN, x1=W - MARGIN):
    draw.rectangle([x0, y, x1, y + weight], fill=RULE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    inner = W - 2 * MARGIN

    # --- Masthead ---
    rule(d, 32, 3)
    centered(d, 42, "THE WORLD TODAY", font(SERIF_B, 76), INK)
    centered(
        d, 132,
        "Thursday, 26 November 2026  ·  World news in one page",
        font(SANS, 24), MUTED,
    )
    rule(d, 166, 4)
    rule(d, 174, 1)

    # --- Lead story ---
    y = 192
    d.text((MARGIN, y), "TRADE WAR", font=font(SANS_B, 26), fill=RED)
    y += 38
    y = text_block(
        d, MARGIN, y,
        "US PROPOSES NEW TARIFFS ON 14 PARTNERS",
        font(SERIF_B, 60), INK, inner, 68,
    )
    y += 8
    y = text_block(
        d, MARGIN, y,
        "China, the EU, Japan and India in the firing line — India faces "
        "25%, second-highest of the fourteen.",
        font(SERIF, 29), INK, inner, 37,
    )
    y += 18
    rule(d, y, 2)
    y += 18

    # --- Secondary grid: 2 columns x 2 rows ---
    stories = [
        ("EGYPT", "Fuel tanker fire kills 31 on Cairo ring road",
         "A tanker blaze left at least 31 dead and about 21 injured."),
        ("MIDDLE EAST", "Houthis strike Saudi ports; oil climbs",
         "Attacks on Saudi ports and Ras Tanura pushed Brent crude to "
         "$91.19 a barrel."),
        ("SPACE", "FCC clears SpaceX's million-satellite plan",
         "US regulators approved the plan to put as many as one million "
         "satellites in orbit."),
        ("EUROPE", "EU leaders clash over €45bn loan for Ukraine",
         "Leaders fought over a €45 billion loan for Kyiv and the "
         "2028–2034 budget."),
    ]
    gap = 36
    col_w = (inner - gap) / 2
    row_h = 164
    row_y = y
    for idx, (kicker, head, body) in enumerate(stories):
        cx = MARGIN + (idx % 2) * (col_w + gap)
        cy = row_y + (idx // 2) * row_h
        d.text((cx, cy), kicker, font=font(SANS_B, 21), fill=RED)
        cy += 29
        cy = text_block(d, cx, cy, head, font(SERIF_B, 28), INK, col_w, 34)
        cy += 3
        text_block(d, cx, cy, body, font(SERIF, 21), MUTED, col_w, 27)
    y = row_y + 2 * row_h + 4
    rule(d, y, 2)
    y += 16

    # --- In brief ---
    d.text((MARGIN, y), "IN BRIEF", font=font(SANS_B, 22), fill=INK)
    y += 33
    briefs = [
        "Kim Jong Un calls for wider tactical nuclear deployment.",
        "Ukraine says five Russian aircraft hit at Savasleyka airbase.",
        "Rescuers search for 13 miners trapped in a flooded Bogor gold mine.",
        "Spain heads to snap elections on Sunday, 29 November.",
    ]
    for b in briefs:
        d.rectangle([MARGIN, y + 8, MARGIN + 10, y + 18], fill=RED)
        y = text_block(d, MARGIN + 24, y, b, font(SERIF, 24), INK, inner - 24, 30)
        y += 5

    img.save("entry.png", "PNG")
    print("wrote entry.png", img.size, "content ends at y =", y)


if __name__ == "__main__":
    main()
