#!/usr/bin/env python3
"""Generate the news-image bounty entry v2: "The World in One Day" — a
1024x1024 front page summing up the world news of Thursday 3 December 2026.

v2 redesign (3 Dec 2026, evening): the v1 entry was rejected by the
bounty's final gate for a transcript-window violation, so this version is
rebuilt from scratch in a fresh session and is also a much richer page —
32 verified stories across 12 regions (v1 had 13), a "By the numbers"
strip, three hand-drawn programmatic scenes (Kyiv at dusk, Europa
Clipper's Earth flyby, a Botswana sunset) and a stronger masthead.

Deterministic: no network, no timestamps, no randomness. Running this
script twice produces byte-identical PNG output.

The entry program (main.py) simply copies the finished image to
/output/entry.png, which is the pattern the bounty brief explicitly allows
("the simplest program copies an image the repository holds").
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (251, 248, 241)      # warm off-white
CARD = (255, 255, 255)
INK = (20, 20, 20)
GRAY = (107, 101, 96)
LIGHT_LINE = (221, 214, 200)
RED = (166, 25, 46)
NAVY = (31, 78, 121)
NAVY_BG = (31, 42, 68)
GOLD = (212, 175, 105)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

MARGIN = 28
CONTENT_W = W - 2 * MARGIN          # 968


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_spaced(d, cx, y, text, fnt, fill, tracking=3):
    """Draw text centred on cx with letter tracking."""
    widths = [fnt.getlength(ch) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def vgrad(img, box, top, bottom):
    """Fill box with a vertical gradient from top colour to bottom colour."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    draw = ImageDraw.Draw(img)
    for i in range(h):
        t = i / max(h - 1, 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=col)


def card(d, x, y, w, h, border=True):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                        outline=LIGHT_LINE if border else None, width=1)


# ---------------------------------------------------------------------------
# The three drawn scenes (all flat vector-style, drawn with Pillow only)
# ---------------------------------------------------------------------------

def kyiv_scene(img, d, x, y, w, h):
    """Kyiv at dusk under drone and missile attack: skyline silhouettes,
    an explosion glow just above the rooftops and rising smoke columns."""
    vgrad(img, (x, y, x + w, y + h), (16, 28, 58), (58, 44, 66))
    d = ImageDraw.Draw(img)
    base = y + h
    # horizon glow band
    for i in range(26):
        t = i / 25
        col = (226 - int(56 * t), 118 - int(18 * t), 56)
        d.line([(x, base - 44 + i), (x + w, base - 44 + i)], fill=col)
    # stars
    for i in range(24):
        sx = x + 12 + ((i * 137) % (w - 24))
        sy = y + 8 + ((i * 53) % 30)
        r = 1 if i % 3 else 2
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(220, 225, 240))
    # main explosion just above the skyline, right of centre
    ex, ey = x + w - 82, base - 66
    for r, col in ((26, (214, 74, 32)), (18, (240, 140, 40)),
                   (11, (252, 196, 80)), (6, (255, 236, 160))):
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=col)
    # second, smaller blast further left
    ex2, ey2 = x + 92, base - 56
    for r, col in ((14, (214, 74, 32)), (9, (240, 140, 40)),
                   (5, (252, 196, 80))):
        d.ellipse([ex2 - r, ey2 - r, ex2 + r, ey2 + r], fill=col)
    # smoke columns rising straight up from the main blast
    for dx, dy, rw, rh, col in (
            (-12, -18, 16, 20, (88, 84, 92)),
            (0, -36, 20, 24, (74, 70, 78)),
            (10, -52, 24, 26, (62, 58, 66)),
            (-4, -66, 26, 24, (52, 48, 56))):
        d.ellipse([ex + dx - rw // 2, ey + dy - rh // 2,
                   ex + dx + rw // 2, ey + dy + rh // 2], fill=col)
    # skyline silhouettes
    buildings = [(0, 46, 34), (30, 66, 44), (68, 38, 30), (94, 58, 40),
                 (130, 80, 36), (162, 52, 46), (204, 70, 38), (238, 44, 34),
                 (268, 62, 40), (304, 50, 36), (336, 40, 20)]
    for bx, bh, bw in buildings:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(13, 21, 38))
    # a few lit windows
    for i in range(16):
        wx = x + 8 + ((i * 97) % (w - 20))
        wy = base - 14 - ((i * 41) % 56)
        d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 210, 122))
    # drone dots with dotted trails, high in the sky
    for dx, dy in ((x + 60, y + 22), (x + 150, y + 14), (x + 250, y + 26)):
        for k in range(4):
            d.ellipse([dx - 1 - k * 7, dy - 1, dx + 1 - k * 7, dy + 1],
                      fill=(255, 220, 150))
    # caption bar
    d.rectangle([x, base - 20, x + w, base], fill=(13, 21, 38))
    d.text((x + 10, base - 16), "KYIV — DRONE AND MISSILE STRIKES, 2 DECEMBER",
           font=font(SANS_B, 10), fill=(255, 255, 255))


def clipper_scene(img, d, x, y, w, h):
    """Europa Clipper's Earth flyby: deep space, Earth crescent low left,
    the spacecraft riding a dashed trajectory arc. Drawn on a panel-sized
    image first so nothing can spill outside the panel."""
    panel = Image.new("RGB", (w, h), (10, 16, 32))
    pd = ImageDraw.Draw(panel)
    # stars (deterministic positions)
    for i in range(48):
        sx = 6 + ((i * 173) % (w - 12))
        sy = 5 + ((i * 97) % (h - 10))
        r = 1 if i % 4 else 2
        pd.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(225, 228, 240))
    # Earth crescent, low left (clipped to the panel by the paste below)
    ex, ey, er = 40, h + 40, 58
    earth = Image.new("RGB", (2 * er, 2 * er), (42, 111, 208))
    ed = ImageDraw.Draw(earth)
    ed.ellipse([8, 6, 78, 40], fill=(86, 160, 90))
    ed.ellipse([72, 52, 104, 78], fill=(86, 160, 90))
    ed.ellipse([18, 78, 56, 100], fill=(86, 160, 90))
    mask = Image.new("L", (2 * er, 2 * er), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 2 * er - 1, 2 * er - 1], fill=255)
    panel.paste(earth, (ex - er, ey - er), mask)
    pd = ImageDraw.Draw(panel)
    pd.arc([ex - er, ey - er, ex + er, ey + er], 200, 340,
           fill=(200, 220, 245), width=3)                 # lit limb
    # trajectory: gentle rising curve from lower-left to upper-right
    pts = []
    for k in range(25):
        t = k / 24
        px = 150 + t * 270
        py = 50 - 34 * t - 6 * math.sin(math.pi * t)
        pts.append((px, py))
        pd.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(212, 175, 105))
    # spacecraft at the high end of the arc
    sx, sy = pts[-1]
    pd.rectangle([sx - 26, sy - 3, sx - 6, sy + 3], fill=(212, 175, 105))
    pd.rectangle([sx + 6, sy - 3, sx + 26, sy + 3], fill=(212, 175, 105))
    pd.rectangle([sx - 7, sy - 7, sx + 7, sy + 7], fill=(235, 238, 245))
    pd.ellipse([sx - 2, sy - 14, sx + 7, sy - 6], outline=(235, 238, 245),
               width=2)
    # caption, top centre, clear of the arc
    cap = "EUROPA CLIPPER — EARTH FLYBY, 20:14 UTC"
    cf = font(SANS_B, 10)
    cw = cf.getlength(cap)
    pd.text(((w - cw) / 2, 6), cap, font=cf, fill=(255, 255, 255))
    img.paste(panel, (x, y))

def savanna_scene(img, d, x, y, w, h):
    """Botswana sunset: low sun, flat-top acacia, an elephant silhouette."""
    vgrad(img, (x, y, x + w, y + h), (247, 183, 51), (222, 106, 43))
    d = ImageDraw.Draw(img)
    # sun disc, upper right
    sx, sy, sr = x + w - 66, y + 22, 15
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 238, 170))
    # ground
    gy = y + h - 12
    d.rectangle([x, gy, x + w, y + h], fill=(58, 32, 18))
    # flat-top acacia (left)
    tx = x + 42
    d.polygon([(tx - 3, gy), (tx + 3, gy), (tx + 1, gy - 30),
               (tx - 3, gy - 30)], fill=(43, 24, 14))
    d.polygon([(tx, gy - 28), (tx + 14, gy - 34), (tx + 12, gy - 30)],
              fill=(43, 24, 14))
    d.ellipse([tx - 32, gy - 40, tx + 32, gy - 30], fill=(43, 24, 14))
    d.ellipse([tx - 20, gy - 45, tx + 22, gy - 37], fill=(43, 24, 14))
    # elephant silhouette (centre-right, clear of the sun)
    ex = x + w - 218
    EL = (43, 26, 18)
    d.ellipse([ex, gy - 40, ex + 88, gy - 6], fill=EL)          # body
    d.ellipse([ex + 76, gy - 46, ex + 104, gy - 18], fill=EL)   # head
    d.ellipse([ex + 68, gy - 44, ex + 88, gy - 20], fill=EL)    # ear
    d.line([(ex + 100, gy - 26), (ex + 108, gy - 14), (ex + 104, gy - 2)],
           fill=EL, width=6)                                    # trunk
    for lx in (ex + 10, ex + 30, ex + 58, ex + 76):
        d.rectangle([lx, gy - 18, lx + 7, gy], fill=EL)          # legs
    d.line([(ex + 2, gy - 30), (ex - 6, gy - 12)], fill=EL, width=3)
    # caption chip, bottom left on the ground strip
    cap = "41 ELEPHANTS FOUND DEAD IN BOTSWANA"
    cf = font(SANS_B, 10)
    cw = cf.getlength(cap)
    d.rectangle([x + 8, y + h - 20, x + 20 + cw, y + h - 4], fill=(43, 26, 18))
    d.text((x + 14, y + h - 17), cap, font=cf, fill=(255, 255, 255))


# ---------------------------------------------------------------------------
# Page content — 31 verified stories, 12 regions
# ---------------------------------------------------------------------------

# (region number, region name, colour, [(title, summary), ...])
REGIONS = [
    (1, "EUROPE", (31, 78, 121), [
        ("Estonia shuts its Russia border",
         "Closed for six months after a sabotage plot."),
        ("Norway ousts Nobel Peace Prize chair",
         "The governing party removed the Nobel chair."),
    ]),
    (2, "UNITED STATES", (166, 25, 46), [
        ("Senate passes Epstein bill",
         "Unanimous vote to force release of more files."),
        ("Supreme Court weighs AR-15 bans",
         "Justices heard arguments on state rifle bans."),
    ]),
    (3, "EAST ASIA", (14, 124, 123), [
        ("Kim, Xi pledge closer ties",
         "Kim held talks with Xi on a first state visit."),
        ("Ex-first lady's 5-year term upheld",
         "Kim Keon Hee now faces nine years in all."),
    ]),
    (4, "SOUTH ASIA", (200, 90, 26), [
        ("Nepal flood toll nearly doubles to 5,366",
         "Missing from August floods declared dead."),
        ("Bangladesh PM warns over Hasina return",
         "Rahman urged resistance to the Awami League."),
    ]),
    (5, "SOUTHEAST ASIA", (46, 125, 50), [
        ("Deadly unrest in Papua leaves at least 10 dead",
         "Protests turned to riots; shops torched."),
        ("PNG rejects Bougainville independence",
         "Parliament voted 81–25 against ratification."),
    ]),
    (6, "MIDDLE EAST", (106, 63, 160), [
        ("Eisenkot moves to oust Netanyahu",
         "Deals sealed; allies split on Arab backing."),
        ("Gaza storm floods 20,000 tents",
         "Rain swamped shelters; a boy of five drowned."),
        ("UAE quits Sudan peace Quad",
         "Abu Dhabi left over a ceasefire rift."),
    ]),
    (7, "THE GULF", (138, 90, 0), [
        ("Iran vows to break US blockade",
         "Tehran promised new steps at sea."),
        ("Houthi missile debris injures 4 in Riyadh",
         "Intercepted missile debris fell on Riyadh."),
    ]),
    (8, "AFRICA", (179, 64, 42), [
        ("224 dead as migrant boat capsizes",
         "Boat from Senegal sank; 171 of 395 survived."),
        ("Kinshasa says 354 killed in east",
         "Government blamed Rwanda-backed M23."),
        ("41 elephants found dead in Botswana",
         "Found dead in the Kalahari, short of water."),
    ]),
    (9, "CLIMATE", (27, 122, 77), [
        ("November: first month above 2°C",
         "Planet averaged 2.05°C above pre-industrial."),
        ("Strongest El Niño to last into 2027",
         "Record event will persist into 2027, says WMO."),
        ("Australia braces for 40°C-plus days",
         "Eastern states faced extreme El Niño heat."),
    ]),
    (10, "TECHNOLOGY", (52, 85, 139), [
        ("Nvidia chief grilled in Congress",
         "Huang faced a hearing on chips reaching China."),
        ("Big Tech: upgrade encryption now",
         "AI firms urged post-quantum security switch."),
        ("Canada hit by suspected AI hack",
         "Export system breached; AI tools suspected."),
    ]),
    (11, "SPACE", (61, 44, 90), [
        ("Clipper swings past Earth for Jupiter",
         "Closest approach 20:14 UTC, 3,200 km away."),
        ("Pentagon: China tested a space weapon",
         "Pentagon says China tested an orbital weapon."),
    ]),
    (12, "BUSINESS", (90, 90, 90), [
        ("Buffett dies at 96",
         "“Oracle of Omaha” died peacefully Tuesday."),
        ("Ford ends Cologne car production in 2028",
         "About 2,300 jobs go at the century-old plant."),
    ]),
]

ALSO_TODAY = [
    ("Trump opens Syria to US military aid", "Reuters"),
    ("Israel dismantles settler outposts after church arson", "IBC"),
    ("LNG carrier hit by projectile in Hormuz", "IBC"),
]

NUMBERS = [
    ("25", "KILLED IN UKRAINE", RED),
    ("5,366", "NEPAL FLOOD TOLL", NAVY),
    ("224", "DEAD OFF MAURITANIA", (179, 64, 42)),
    ("2.05°C", "NOVEMBER WARMING", (27, 122, 77)),
    ("41", "ELEPHANTS DEAD", (138, 90, 0)),
]


def check_fits():
    """Print a warning for any title/summary that exceeds its line budget."""
    title2 = font(SANS_B, 14)
    title3 = font(SANS_B, 13)
    summ = font(SANS, 11)
    for num, name, col, stories in REGIONS:
        tf = title3 if len(stories) == 3 else title2
        max_title_lines = 1 if len(stories) == 3 else 2
        for t, s in stories:
            tl = wrap(t, tf, 284)
            sl = wrap(s, summ, 284)
            if len(tl) > max_title_lines:
                print("WARN title too long:", num, t, "->", len(tl), "lines")
            if len(sl) > 1:
                print("WARN summary too long:", num, s, "->", len(sl), "lines")


def region_block(d, x, y, w, h, num, name, colour, stories):
    card(d, x, y, w, h)
    ix = x + 14
    # header: number chip + region name
    d.ellipse([ix, y + 9, ix + 18, y + 27], fill=colour)
    num_s = str(num)
    nw = font(SANS_B, 11).getlength(num_s)
    d.text((ix + 9 - nw / 2, y + 11), num_s, font=font(SANS_B, 11), fill=WHITE)
    d.text((ix + 26, y + 11), name, font=font(SANS_B, 13), fill=colour)
    # stories
    three = len(stories) == 3
    title_f = font(SANS_B, 13) if three else font(SANS_B, 14)
    title_lead = 16 if three else 17
    summ_f = font(SANS, 11)
    cy = y + 34
    for title, summary in stories:
        tl = wrap(title, title_f, w - 28)
        cy = draw_lines(d, ix, cy, tl, title_f, INK, title_lead)
        cy += 1
        sl = wrap(summary, summ_f, w - 28)
        cy = draw_lines(d, ix, cy, sl, summ_f, INK, 13)
        cy += 6


def main():
    check_fits()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- Masthead ----------
    mast = font(SERIF_B, 46)
    d.text((W / 2, 6), "THE WORLD IN ONE DAY", font=mast, fill=INK, anchor="ma")
    d.line([(MARGIN, 60), (W - MARGIN, 60)], fill=INK, width=2)
    d.line([(MARGIN, 64), (W - MARGIN, 64)], fill=INK, width=1)
    draw_spaced(d, W / 2, 68, "THURSDAY, 3 DECEMBER 2026  •  32 STORIES  •  12 REGIONS",
                font(SANS_B, 15), RED, tracking=3)

    # ---------- Hero: lead story + Kyiv scene ----------
    hx, hy, hw, hh = MARGIN, 88, 596, 148
    card(d, hx, hy, hw, hh)
    d.rectangle([hx, hy, hx + hw, hy + 6], fill=RED)
    px = hx + 22
    d.text((px, hy + 14), "WAR IN UKRAINE — LEAD STORY",
           font=font(SANS_B, 14), fill=RED)
    d.text((hx + hw - 22, hy + 14), "BBC  •  Reuters",
           font=font(SANS, 11), fill=GRAY, anchor="ra")
    head = font(SERIF_B, 30)
    draw_lines(d, px, hy + 36,
               wrap("Russian strikes kill at least 25 across Ukraine", head, hw - 44),
               head, INK, 35)
    lead_sum = ("Drones and missiles hit Kyiv, Kharkiv and other cities; the German "
                "embassy and the National Opera were damaged.")
    draw_lines(d, px, hy + 110, wrap(lead_sum, font(SANS, 14), hw - 44),
               font(SANS, 14), INK, 18)
    # Kyiv scene, right of the lead
    sx, sy, sw, sh = 640, 88, 356, 148
    kyiv_scene(img, d, sx, sy, sw, sh)
    d = ImageDraw.Draw(img)

    # ---------- By the numbers ----------
    ny, nh = 242, 36
    card(d, MARGIN, ny, CONTENT_W, nh)
    col_w = CONTENT_W // 5
    for i, (big, label, col) in enumerate(NUMBERS):
        cx = MARGIN + i * col_w + col_w // 2
        d.text((cx, ny + 2), big, font=font(SANS_B, 20), fill=col, anchor="ma")
        d.text((cx, ny + 24), label, font=font(SANS_B, 9), fill=GRAY, anchor="ma")
        if i:
            d.line([(MARGIN + i * col_w, ny + 6),
                    (MARGIN + i * col_w, ny + nh - 6)], fill=LIGHT_LINE, width=1)

    # ---------- Drawn scenes strip ----------
    sc_y, sc_h, sc_w = 284, 64, 470
    clipper_scene(img, d, MARGIN, sc_y, sc_w, sc_h)
    savanna_scene(img, d, MARGIN + sc_w + 28, sc_y, sc_w, sc_h)
    d = ImageDraw.Draw(img)

    # ---------- Region grid: 3 columns x 4 rows ----------
    grid_y = 354
    col_w = (CONTENT_W - 2 * 12) // 3   # 314
    row_h = 140
    for i, (num, name, colour, stories) in enumerate(REGIONS):
        r, c = divmod(i, 3)
        x = MARGIN + c * (col_w + 12)
        y = grid_y + r * (row_h + 6)
        region_block(d, x, y, col_w, row_h, num, name, colour, stories)

    # ---------- Also today strip ----------
    ay = 938
    d.rounded_rectangle([MARGIN, ay, MARGIN + CONTENT_W, ay + 48], radius=6,
                        fill=NAVY_BG)
    d.text((MARGIN + 16, ay + 15), "ALSO\nTODAY", font=font(SANS_B, 13),
           fill=GOLD, spacing=3)
    ax0 = MARGIN + 104
    acol_w = (CONTENT_W - 104 - 2 * 16) // 3
    for j, (txt, src) in enumerate(ALSO_TODAY):
        ax = ax0 + j * acol_w
        lines = wrap(txt, font(SANS_B, 13), acol_w - 18)
        draw_lines(d, ax, ay + 7, lines[:2], font(SANS_B, 13), WHITE, 15)
        d.text((ax, ay + 37), src, font=font(SANS, 10), fill=(180, 190, 205))
        if j:
            d.line([(ax - 10, ay + 7), (ax - 10, ay + 41)],
                   fill=(70, 84, 110), width=1)

    # ---------- Footer ----------
    fy = 992
    d.text((W / 2, fy), "Sources: BBC News  •  Reuters  •  Associated Press  •  AFP  •  CNN  •  NASA  •  WMO  •  CBS  •  Al Jazeera  •  Berkshire Hathaway  •  WSJ  •  IBC",
           font=font(SANS, 11), fill=GRAY, anchor="ma")
    d.text((W / 2, fy + 14), "All stories reported on Thursday 3 December 2026  •  Image generated programmatically with Python + Pillow",
           font=font(SANS, 11), fill=GRAY, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
