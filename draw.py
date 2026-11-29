#!/usr/bin/env python3
"""Build-time renderer for the news-image-20261128 entry.

Draws a newspaper front page, "The World in One Picture — Saturday
28 November 2026", entirely in code with Pillow. Deterministic: fixed
palette, fixed fonts, no timestamps, no randomness. Writes entry.png
next to this file. Build-time only; the graded program is main.py,
which only copies the bundled PNG.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1024, 1024
MARGIN = 26
RIGHT = W - MARGIN
CONTENT_W = RIGHT - MARGIN

PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (179, 39, 30)
BLUE = (27, 42, 74)
BLUE_LIGHT = (58, 84, 138)
CREAM = (247, 242, 231)
GREY = (90, 86, 78)
GOLD = (212, 175, 55)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_font(draw, text, fname, size, max_w):
    """Shrink a font until the text fits max_w; returns the font."""
    while size > 10:
        fnt = font(fname, size)
        if text_w(draw, text, fnt) <= max_w:
            return fnt
        size -= 1
    return font(fname, 10)


def fit_lines(draw, text, fname, size, max_w, max_lines):
    """Shrink a font until the wrapped text fits in max_lines lines."""
    while size > 14:
        fnt = font(fname, size)
        if len(wrap(draw, text, fnt, max_w)) <= max_lines:
            return fnt
        size -= 1
    return font(fname, 14)


def rule(draw, x0, x1, y, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_hero(draw, x, y, w, h):
    """Lead illustration: Taiwan silhouette, ballot box, jets."""
    draw.rectangle([x, y, x + w, y + h], fill=BLUE)
    # faint stars
    for sx, sy in [(28, 22), (70, 44), (330, 30), (360, 60), (200, 18),
                   (120, 70), (300, 90), (40, 100), (250, 48)]:
        draw.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1],
                     fill=(200, 210, 235))
    # island of Taiwan, stylised silhouette (cream), right of centre
    island = [(228, 62), (250, 48), (272, 52), (284, 70), (280, 100),
              (266, 128), (244, 142), (226, 122), (218, 90), (220, 70)]
    draw.polygon([(x + px, y + py) for px, py in island], fill=(232, 222, 196))
    draw.line([(x + 232, y + 74), (x + 262, y + 126)], fill=RED, width=2)
    # jets above the island (small cream silhouettes)
    for jx, jy, s in [(55, 26, 1.0), (315, 22, 0.85), (150, 16, 0.7)]:
        jw, jh = int(26 * s), int(9 * s)
        draw.polygon([(x + jx, y + jy), (x + jx + jw, y + jy + jh // 2),
                      (x + jx, y + jy + jh),
                      (x + jx + 6 * s, y + jy + jh // 2)],
                     fill=(235, 235, 235))
        draw.line([(x + jx - 8, y + jy + jh // 2), (x + jx, y + jy + jh // 2)],
                  fill=(235, 235, 235), width=2)
    # ballot box, lower left of the panel
    bx, by = x + 30, y + h - 62
    draw.rectangle([bx, by, bx + 78, by + 46], fill=(247, 242, 231),
                   outline=INK, width=2)
    draw.rectangle([bx - 6, by - 8, bx + 84, by + 2], fill=(247, 242, 231),
                   outline=INK, width=2)
    draw.line([(bx + 28, by - 3), (bx + 50, by - 3)], fill=INK, width=2)
    # ballot going into the slot
    draw.polygon([(bx + 34, by - 34), (bx + 52, by - 34), (bx + 48, by - 4),
                  (bx + 38, by - 4)], fill=(255, 255, 255), outline=INK)
    draw.line([(bx + 38, by - 26), (bx + 48, by - 26)], fill=RED, width=2)
    draw.line([(bx + 38, by - 20), (bx + 46, by - 20)], fill=INK, width=1)
    # red cross mark on the box front
    draw.text((bx + 30, by + 12), "✕", font=font(SANS_B, 22), fill=RED)


def draw_drones(draw, x, y, w, h):
    """Ukraine thumbnail: night sky, radar arcs, drone swarm."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
    for sx, sy in [(12, 14), (40, 30), (90, 10), (130, 26), (60, 48)]:
        draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                     fill=(220, 225, 240))
    # radar arcs from bottom left
    cx, cy = x + 8, y + h
    for r in (34, 56, 78):
        draw.arc([cx - r, cy - r, cx + r, cy + r], 270, 360,
                 fill=(90, 140, 90), width=2)
    draw.line([(cx, cy), (cx + 52, cy - 52)], fill=(120, 180, 120), width=2)
    # drone swarm: small dots with interceptor trails
    drones = [(62, 22), (84, 34), (104, 18), (76, 52), (112, 46),
              (92, 66), (120, 68), (68, 74)]
    for dx, dy in drones:
        draw.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2],
                     fill=(255, 220, 90))
    for tx, ty in [(84, 34), (104, 18), (112, 46)]:
        draw.line([(x + tx, y + ty), (x + tx - 26, y + ty + 30)],
                  fill=(255, 120, 80), width=2)
    draw.text((x + 8, y + h - 18), "1,246 DRONES DOWN",
              font=font(SANS_B, 10), fill=(255, 220, 90))


def draw_blast(draw, x, y, w, h):
    """Afghanistan thumbnail: school building, smoke plume, stretcher."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 224, 205))
    # smoke plume
    for sx, sy, r in [(92, 26, 13), (104, 14, 16), (116, 30, 11),
                      (100, 40, 14)]:
        draw.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r],
                     fill=(150, 145, 135))
    # school building
    draw.rectangle([x + 12, y + 48, x + 78, y + h - 8], fill=(250, 246, 236),
                   outline=INK, width=2)
    draw.polygon([(x + 8, y + 48), (x + 45, y + 30), (x + 82, y + 48)],
                 fill=RED)
    draw.rectangle([x + 38, y + 62, x + 52, y + h - 8], fill=(120, 90, 60))
    draw.rectangle([x + 20, y + 56, x + 30, y + 66], fill=BLUE_LIGHT)
    draw.rectangle([x + 60, y + 56, x + 70, y + 66], fill=BLUE_LIGHT)
    # stretcher carried by two figures, lower right
    draw.line([(x + 86, y + h - 26), (x + 122, y + h - 26)], fill=INK, width=3)
    for fx in (90, 118):
        draw.ellipse([x + fx - 3, y + h - 40, x + fx + 3, y + h - 34],
                     fill=INK)
        draw.line([(x + fx, y + h - 34), (x + fx, y + h - 24)], fill=INK,
                  width=2)
    draw.ellipse([x + 100, y + h - 33, x + 108, y + h - 27], fill=RED)


def draw_missile(draw, x, y, w, h):

    """Saudi thumbnail: skyline, missile trail, interceptor burst."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    # skyline
    base = y + h
    for bx, bw, bh in [(0, 26, 26), (30, 18, 38), (52, 30, 22), (86, 16, 34),
                       (106, 24, 28), (134, 20, 40), (158, 26, 24),
                       (188, 18, 32), (210, 24, 26), (238, 20, 36),
                       (262, 26, 24), (292, 20, 30)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(70, 80, 95))
    # missile trail arcing down from top right
    draw.line([(x + w - 20, y + 2), (x + w - 70, y + 34)], fill=INK, width=2)
    draw.ellipse([x + w - 26, y - 2, x + w - 14, y + 10], fill=INK)
    # interceptor burst where the trails meet
    cx, cy = x + w - 78, y + 38
    for ang in range(0, 360, 45):
        import math
        ex = cx + int(14 * math.cos(math.radians(ang)))
        ey = cy + int(14 * math.sin(math.radians(ang)))
        draw.line([(cx, cy), (ex, ey)], fill=RED, width=2)
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=GOLD)
    draw.line([(x + 20, y + h - 4), (cx, cy)], fill=RED, width=2)


def draw_clinic(draw, x, y, w, h):
    """Gaza thumbnail: clinic building, white flag, red cross emblem.

    Drawn for a short (~48px) slot: the building fills the panel.
    """
    draw.rectangle([x, y, x + w, y + h], fill=(233, 224, 205))
    # clinic building, centred and narrower than the panel
    draw.rectangle([x + 70, y + 6, x + w - 70, y + h - 4],
                   fill=(250, 246, 236), outline=INK, width=2)
    draw.rectangle([x + 86, y + 18, x + 104, y + 30], fill=BLUE_LIGHT)
    draw.rectangle([x + w - 104, y + 18, x + w - 86, y + 30], fill=BLUE_LIGHT)
    # red cross emblem on the clinic
    cx, cy = x + w // 2, y + 16
    draw.rectangle([cx - 4, cy - 11, cx + 4, cy + 11], fill=RED)
    draw.rectangle([cx - 11, cy - 4, cx + 11, cy + 4], fill=RED)
    # door
    draw.rectangle([x + w // 2 - 10, y + h - 14, x + w // 2 + 10, y + h - 4],
                   fill=(120, 90, 60))
    # white flag on a pole
    draw.line([(x + 14, y + 4), (x + 14, y + h - 4)], fill=INK, width=2)
    draw.polygon([(x + 14, y + 4), (x + 34, y + 8), (x + 14, y + 13)],
                 fill=(255, 255, 255), outline=INK)


def draw_podiums(draw, x, y, w, h):
    """Israel thumbnail: two podiums, a table, a rotation arrow.

    Drawn for a short (~48px) slot: arrow on top, heads and podiums
    below, table between them.
    """
    draw.rectangle([x, y, x + w, y + h], fill=(233, 224, 205))
    # rotation arrow above
    draw.arc([x + w // 2 - 30, y + 0, x + w // 2 + 30, y + 20], 200, 340,
             fill=RED, width=2)
    draw.polygon([(x + w // 2 + 26, y + 2), (x + w // 2 + 36, y + 9),
                  (x + w // 2 + 22, y + 11)], fill=RED)
    # table between the podiums
    draw.rectangle([x + w // 2 - 22, y + 34, x + w // 2 + 22, y + 38],
                   fill=(120, 90, 60))
    draw.line([(x + w // 2 - 17, y + 38), (x + w // 2 - 17, y + h - 2)],
              fill=INK, width=2)
    draw.line([(x + w // 2 + 17, y + 38), (x + w // 2 + 17, y + h - 2)],
              fill=INK, width=2)
    # two podiums facing each other
    for px in (x + 24, x + w - 66):
        draw.polygon([(px, y + h - 2), (px + 6, y + 30), (px + 36, y + 30),
                      (px + 42, y + h - 2)], fill=(70, 80, 95))
        draw.ellipse([px + 12, y + 16, px + 30, y + 30], fill=INK)
        draw.line([(px + 36, y + 32), (px + 48, y + 36)], fill=INK, width=2)
        draw.ellipse([px + 46, y + 34, px + 52, y + 40], fill=INK)


def brief_item(draw, x, y, w, label, text):
    """One IN BRIEF line: red square bullet, bold country, wrapped text."""
    draw.rectangle([x, y + 3, x + 8, y + 11], fill=RED)
    lab_fnt = font(SANS_B, 12)
    txt_fnt = font(SERIF, 12)
    prefix = label + " — "
    first_w = w - 16
    # wrap the text so the first line leaves room for the prefix
    words = text.split()
    lines, cur = [], ""
    limit = first_w - text_w(draw, prefix, lab_fnt)
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, txt_fnt) <= limit:
            cur = trial
        else:
            lines.append(cur)
            cur, limit = word, first_w
    if cur:
        lines.append(cur)
    draw.text((x + 16, y), prefix, font=lab_fnt, fill=INK)
    if lines:
        draw.text((x + 16 + text_w(draw, prefix, lab_fnt), y), lines[0],
                  font=txt_fnt, fill=INK)
        yy = y + 13
        for line in lines[1:]:
            draw.text((x + 16, yy), line, font=txt_fnt, fill=INK)
            yy += 13
        return yy
    return y + 13


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    name_fnt = fit_font(d, "THE WORLD IN ONE PICTURE", SERIF_B, 58, CONTENT_W)
    nw = text_w(d, "THE WORLD IN ONE PICTURE", name_fnt)
    d.text(((W - nw) / 2, 14), "THE WORLD IN ONE PICTURE", font=name_fnt,
           fill=INK)
    rule(d, MARGIN, RIGHT, 88, width=3)
    rule(d, MARGIN, RIGHT, 93, width=1)
    date_fnt = font(SANS_B, 15)
    d.text((MARGIN, 100), "SATURDAY, 28 NOVEMBER 2026", font=date_fnt, fill=INK)
    mid = "ONE DAY · ONE PAGE · ALL THE NEWS"
    d.text(((W - text_w(d, mid, date_fnt)) / 2, 100), mid, font=date_fnt,
           fill=INK)
    right = "PRICE: FREE"
    d.text((RIGHT - text_w(d, right, date_fnt), 100), right, font=date_fnt,
           fill=RED)

    # ---------- lead story ----------
    y = 126
    d.text((MARGIN, y), "TAIWAN · ELECTION UNDER PRESSURE",
           font=font(SANS_B, 17), fill=RED)
    head_fnt = fit_font(d, "TAIWAN VOTES AS WARPLANES CIRCLE", SERIF_B, 54,
                        CONTENT_W)
    head_lines = wrap(d, "TAIWAN VOTES AS WARPLANES CIRCLE", head_fnt,
                      CONTENT_W)
    yy = draw_lines(d, head_lines, MARGIN, 150, head_fnt, leading=60)
    rule(d, MARGIN, RIGHT, yy + 6, width=1)

    col_x, col_w = MARGIN, 545
    hero_x, hero_w = 600, RIGHT - 600
    deck = ("Islanders elect mayors in 22 cities and counties and vote on "
            "restarting nuclear power, as China sends 33 warplanes and "
            "eight warships around Taiwan — and the opposition takes Taipei "
            "in a tight mayoral race.")
    deck_lines = wrap(d, deck, font(SERIF, 20), col_w)
    deck_y = yy + 16
    yy = draw_lines(d, deck_lines, col_x, deck_y, font(SERIF, 20),
                    leading=25)
    body = ("Taiwan voted on Saturday in local elections across 22 cities "
            "and counties, with a referendum on reversing the nuclear-free "
            "homeland policy; Beijing sent 33 warplanes and eight warships "
            "around the island during the vote; the opposition won the "
            "Taipei mayoral contest in a tight race.")
    body_lines = wrap(d, body, font(SERIF, 17), col_w)
    draw_lines(d, body_lines, col_x, yy + 8, font(SERIF, 17), leading=21)

    # hero panel anchored to the deck top, never to a computed yy
    draw_hero(d, hero_x, deck_y, hero_w, 168)
    cap = ("Taiwan votes while 33 Chinese warplanes circle the island.")
    cap_lines = wrap(d, cap, font(SERIF, 13), hero_w)
    draw_lines(d, cap_lines, hero_x, deck_y + 174, font(SERIF, 13),
               fill=GREY, leading=16)

    # ---------- row 2: Ukraine + Afghanistan ----------
    rule(d, MARGIN, RIGHT, 466, width=2)
    row2_y = 474
    col2_w = (CONTENT_W - 18) // 2
    stories2 = [
        ("UKRAINE", "1,246 DRONES IN ONE NIGHT",
         "Russia claims a record 1,246 Ukrainian drones downed overnight, "
         "400+ bound for Moscow — unverified. Kyiv proposes a Black Sea "
         "ceasefire; Moscow has not replied.", draw_drones),
        ("AFGHANISTAN", "BLAST BESIDE A SCHOOL KILLS SEVEN",
         "A blast at a depot storing mining explosives beside a middle "
         "school in Asadabad killed seven students and injured up to 99; "
         "officials blame negligence.", draw_blast),
    ]
    for i, (kick, head, body_text, thumb_fn) in enumerate(stories2):
        x = MARGIN + i * (col2_w + 18)
        d.text((x, row2_y), kick, font=font(SANS_B, 14), fill=RED)
        hf = fit_lines(d, head, SERIF_B, 27, col2_w, 2)
        hl = wrap(d, head, hf, col2_w)
        draw_lines(d, hl, x, row2_y + 20, hf, leading=31)
        # fixed thumbnail slot so both columns line up
        thumb_y, thumb_h = 562, 86
        thumb_fn(d, x, thumb_y, 130, thumb_h)
        bl = wrap(d, body_text, font(SERIF, 14), col2_w - 148)
        draw_lines(d, bl[:5], x + 148, thumb_y, font(SERIF, 14), leading=17)
        if i == 0:
            d.line([(x + col2_w + 9, row2_y), (x + col2_w + 9, 650)],
                   fill=GREY, width=1)

    # ---------- row 3: Saudi, Gaza, Israel ----------
    rule(d, MARGIN, RIGHT, 652, width=2)
    row3_y = 660
    col3_w = (CONTENT_W - 36) // 3
    stories3 = [
        ("SAUDI ARABIA", "MISSILE AIMED AT RIYADH SHOT DOWN",
         "Saudi defences shot down a Houthi cruise missile aimed at Riyadh "
         "— the third weapon type fired in 72 hours.", draw_missile),
        ("GAZA", "TWO MSF STAFF KILLED IN GAZA",
         "An Israeli strike killed two MSF staff outside a clinic in Gaza "
         "City; 17 of the charity's staff have now been killed in Gaza.",
         draw_clinic),
        ("ISRAEL", "NETANYAHU OFFERS EISENKOT FIRST TURN AS PM",
         "Netanyahu says he would temporarily relinquish power in a unity "
         "government led first by Gadi Eisenkot.", draw_podiums),
    ]
    for i, (kick, head, body_text, thumb_fn) in enumerate(stories3):
        x = MARGIN + i * (col3_w + 18)
        d.text((x, row3_y), kick, font=font(SANS_B, 13), fill=RED)
        hf = fit_lines(d, head, SERIF_B, 23, col3_w, 2)
        hl = wrap(d, head, hf, col3_w)
        draw_lines(d, hl, x, row3_y + 18, hf, leading=25)
        # fixed thumbnail slot, then up to three lines of body
        thumb_y = 730
        thumb_fn(d, x, thumb_y, col3_w, 48)
        bl = wrap(d, body_text, font(SERIF, 12), col3_w)
        draw_lines(d, bl[:3], x, 784, font(SERIF, 12), leading=14)
        if i < 2:
            d.line([(x + col3_w + 9, row3_y), (x + col3_w + 9, 826)],
                   fill=GREY, width=1)

    # ---------- IN BRIEF ----------
    d.rectangle([MARGIN, 830, RIGHT, 858], fill=INK)
    d.text((MARGIN + 10, 834), "IN BRIEF", font=font(SANS_B, 18),
           fill=(255, 255, 255))
    d.text((RIGHT - text_w(d, "EIGHT MORE STORIES FROM SATURDAY",
                           font(SANS_B, 12)) - 10, 838),
           "EIGHT MORE STORIES FROM SATURDAY", font=font(SANS_B, 12),
           fill=(200, 200, 200))
    briefs_left = [
        ("KENYA", "Doomsday cult leader Paul Mackenzie found guilty of the "
         "manslaughter of 123 followers in Shakahola forest."),
        ("PERU", "Eight killed as a Peruvian Air Force helicopter crashes "
         "in the VRAEM valley; El Niño floods hit Peru and Ecuador."),
        ("UNITED STATES", "Black Friday online spending hits a record "
         "$13.1 billion, up 11%."),
        ("GERMANY", "Bundestag passes a record €556 billion budget for "
         "2027, with €210.4 billion in new borrowing."),
    ]
    briefs_right = [
        ("AUSTRALIA", "Conservatives win a landslide in Victoria's state "
         "election, ending 12 years of Labor rule."),
        ("ARGENTINA", "Congress votes to bar the central bank from "
         "printing money to pay the government's bills."),
        ("MYANMAR", "Airstrike on a wedding venue kills around 20, "
         "witnesses say."),
        ("SPAIN", "Spain votes Sunday in a snap general election, with "
         "conservatives ahead in final polls."),
    ]
    y = 864
    for label, text in briefs_left:
        y = brief_item(d, MARGIN, y, col2_w, label, text) + 2
    y = 864
    for label, text in briefs_right:
        y = brief_item(d, MARGIN + col2_w + 18, y, col2_w, label, text) + 2

    # ---------- footer ----------
    rule(d, MARGIN, RIGHT, 980, width=1)
    foot = ("Drawn entirely in code · No photographs · Headlines as reported "
            "on Saturday 28 November 2026")
    ff = font(SANS, 13)
    d.text(((W - text_w(d, foot, ff)) / 2, 988), foot, font=ff, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
