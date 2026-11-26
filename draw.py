"""Draw the front page for Wednesday 25 November 2026.

A fresh Pillow program for the news-image-20261125 bounty.
It paints a newspaper front page, THE WORLD TODAY, with the
day's lead story (tankers hit by mines in the Strait of Hormuz)
and six more stories from around the world, then saves it as
entry.png: 1024 by 1024 pixels, RGB, under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
BG = (247, 241, 226)
PANEL = (255, 252, 244)
DARK = (22, 22, 22)
CRIMSON = (178, 34, 34)
DEEP = (26, 54, 92)
OCEAN = (24, 62, 102)
MUTED = (96, 90, 78)
AMBER = (216, 164, 44)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF_REG = FONT_DIR + "DejaVuSerif.ttf"
SANS_REG = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def text_wrap(canvas, words, face, max_w):
    """Split words into lines no wider than max_w pixels."""
    out = []
    for chunk in words.split("\n"):
        parts = chunk.split()
        if not parts:
            out.append("")
            continue
        line = parts[0]
        for word in parts[1:]:
            test = line + " " + word
            if canvas.textlength(test, font=face) <= max_w:
                line = test
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def paint_strait(canvas, left, top, right, bottom):
    """The Strait of Hormuz at dusk: sea, two tankers, mine blasts."""
    canvas.rectangle([left, top, right, bottom], fill=OCEAN)
    canvas.rectangle([left, top, right, top + 46], fill=(232, 146, 64))
    canvas.ellipse([left + 14, top + 6, left + 50, top + 42],
                   fill=(255, 224, 150))
    for wy in (top + 88, top + 118, top + 148):
        for wx in range(left + 8, right - 28, 44):
            canvas.arc([wx, wy, wx + 28, wy + 11], 0, 180,
                       fill=(150, 186, 220), width=2)
    for hx in (left + 28, left + 148):
        hy = bottom - 52
        canvas.polygon([(hx, hy), (hx + 96, hy), (hx + 110, hy - 18),
                        (hx + 74, hy - 18), (hx + 66, hy - 34),
                        (hx + 48, hy - 34), (hx + 40, hy - 18),
                        (hx + 10, hy - 18)], fill=(16, 22, 32))
        canvas.rectangle([hx + 52, hy - 46, hx + 58, hy - 34],
                         fill=(16, 22, 32))
    for ex, ey in ((left + 78, top + 62), (left + 208, top + 74)):
        for radius, colour in ((30, (255, 110, 18)),
                               (20, (255, 176, 40)),
                               (10, (255, 228, 110))):
            canvas.ellipse([ex - radius, ey - radius,
                            ex + radius, ey + radius], fill=colour)
        for sx, sy, sr in ((ex - 24, ey - 30, 11),
                           (ex + 2, ey - 42, 13),
                           (ex + 22, ey - 28, 9)):
            canvas.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                           fill=(118, 116, 110))
    canvas.rectangle([left, top, right, bottom], outline=DARK, width=2)


def main():
    page = Image.new("RGB", (SIZE, SIZE), BG)
    c = ImageDraw.Draw(page)

    c.rectangle([13, 13, SIZE - 14, SIZE - 14], outline=DARK, width=3)
    c.rectangle([21, 21, SIZE - 22, SIZE - 22], outline=DARK, width=1)

    # Masthead
    mast = load(SERIF_BOLD, 74)
    c.text((SIZE // 2, 96), "THE WORLD TODAY", font=mast,
           fill=DARK, anchor="mm")
    c.line([34, 140, SIZE - 34, 140], fill=DARK, width=3)
    dateline = load(SANS_BOLD, 29)
    c.text((SIZE // 2, 162), "WEDNESDAY, 25 NOVEMBER 2026",
           font=dateline, fill=CRIMSON, anchor="mm")
    tagline = load(SANS_REG, 15)
    c.text((SIZE // 2, 186), "ONE DAY'S WORLD NEWS IN ONE PAGE",
           font=tagline, fill=MUTED, anchor="mm")
    c.line([34, 200, SIZE - 34, 200], fill=DARK, width=2)

    # Lead story
    kicker = load(SANS_BOLD, 17)
    c.text((34, 218), "LEAD STORY  —  THE GULF", font=kicker, fill=CRIMSON)
    headline = load(SERIF_BOLD, 43)
    lead_lines = ["TANKERS HIT BY", "MINES IN THE", "STRAIT OF HORMUZ"]
    y = 242
    for line in lead_lines:
        c.text((34, y), line, font=headline, fill=DARK)
        y += 50
    deck_face = load(SANS_REG, 20)
    deck = ("Two oil tankers explode and catch fire after striking "
            "naval mines, Iran's Revolutionary Guard says. Shipping "
            "and oil fears spike as the Gulf crisis widens.")
    deck_lines = text_wrap(c, deck, deck_face, 620)
    y = 398
    for line in deck_lines:
        c.text((34, y), line, font=deck_face, fill=DARK)
        y += 26
    paint_strait(c, 688, 242, 990, 436)
    caption = load(SANS_REG, 13)
    c.text((839, 446), "Tankers burning in the Strait, as reported today",
           font=caption, fill=MUTED, anchor="mm")
    c.line([34, 488, SIZE - 34, 488], fill=DARK, width=2)

    # Six numbered stories
    items = [
        ("SAUDI ARABIA",
         "Houthis hit Ras Tanura refinery",
         "Yemen's Houthis say they struck the Saudi refinery; a day "
         "earlier a Riyadh tower strike injured 11 people."),
        ("GAZA",
         "Israel kills Hamas security chief in Gaza",
         "Mohammad Abuelouf, his wife and two children are killed in "
         "an airstrike on the al-Shati camp, medics say."),
        ("UKRAINE",
         "Russian strikes kill two in Odesa and hit Kyiv",
         "A strike on Odesa kills two and injures three; leaked "
         "figures put Russian dead at 490,334."),
        ("SUDAN",
         "RSF drone strikes kill 19 civilians",
         "Sudan's paramilitary Rapid Support Forces hit two cities, "
         "killing 19 and wounding 20, rights lawyers say."),
        ("SPACE",
         "China launches Pakistan's first astronaut",
         "Muhammad Zeeshan Ali lifts off on Shenzhou 24 to China's "
         "space station, with two Chinese crewmates."),
        ("TECH  •  UNITED STATES",
         "Huawei convicted; Wall Street slides",
         "A US jury finds Huawei guilty of trade-secret theft and "
         "bank fraud as shares fall on AI and tariff fears."),
    ]
    num_face = load(SANS_BOLD, 22)
    kick_face = load(SANS_BOLD, 13)
    head_face = load(SERIF_BOLD, 20)
    body_face = load(SANS_REG, 14)
    cw, ch = 464, 128
    gx, gy = 16, 6
    ox, oy = 34, 500
    for pos, (tag, head, body) in enumerate(items):
        px = ox + (pos % 2) * (cw + gx)
        py = oy + (pos // 2) * (ch + gy)
        c.rectangle([px, py, px + cw, py + ch], fill=PANEL,
                    outline=DARK, width=1)
        c.rectangle([px, py, px + 6, py + ch], fill=CRIMSON)
        bx, by = px + 20, py + 16
        c.ellipse([bx, by, bx + 34, by + 34], fill=DEEP)
        c.text((bx + 17, by + 18), str(pos + 1), font=num_face,
               fill=(255, 255, 255), anchor="mm")
        tx = px + 66
        c.text((tx, py + 18), tag, font=kick_face, fill=CRIMSON)
        wrapped_head = text_wrap(c, head, head_face, cw - 82)
        hy = py + 38
        for line in wrapped_head[:2]:
            c.text((tx, hy), line, font=head_face, fill=DARK)
            hy += 24
        wrapped_body = text_wrap(c, body, body_face, cw - 82)
        byy = hy + 2
        for line in wrapped_body[:2]:
            c.text((tx, byy), line, font=body_face, fill=(42, 42, 42))
            byy += 18

    # Also today
    ay = oy + 3 * ch + 2 * gy + 12
    c.line([34, ay, SIZE - 34, ay], fill=DARK, width=2)
    also_head = load(SANS_BOLD, 15)
    also_face = load(SANS_REG, 15)
    also = ("Pope Leo warns as COP31 climate talks end with no deal  •  "
            "Australia and Solomon Islands sign a treaty barring foreign "
            "military bases  •  Bangladesh raises garment pay to 17,000 "
            "taka  •  Fuel tanker blast in Giza kills 31  •  Macy's "
            "Thanksgiving parade put off to Saturday by storms")
    c.text((34, ay + 10), "ALSO TODAY", font=also_head, fill=CRIMSON)
    also_lines = text_wrap(c, also, also_face, SIZE - 68)
    yy = ay + 34
    for line in also_lines:
        c.text((34, yy), line, font=also_face, fill=DARK)
        yy += 21
    foot = load(SANS_REG, 13)
    c.text((SIZE // 2, SIZE - 30),
           "All stories reported on Wednesday 25 November 2026",
           font=foot, fill=MUTED, anchor="mm")

    page.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", page.size, page.mode)


if __name__ == "__main__":
    main()
