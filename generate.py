#!/usr/bin/env python3
"""Generate the news-image bounty entry: a 1024x1024 infographic of the
world news of Thursday 3 December 2026.

Deterministic: no network, no timestamps, no randomness. Running this
script twice produces byte-identical PNG output.

The entry program (main.py) simply copies the finished image to
/output/entry.png, which is the pattern the bounty brief explicitly allows
("the simplest program copies an image the repository holds").
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
CONTENT_W = W - 2 * MARGIN

PAPER = (251, 248, 241)      # warm off-white
CARD = (255, 255, 255)
INK = (20, 20, 20)
GRAY = (107, 101, 96)
LIGHT_LINE = (221, 214, 200)
RED = (166, 25, 46)
NAVY = (31, 78, 121)
NAVY_BG = (31, 42, 68)
GOLD = (212, 175, 105)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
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


def card(d, x, y, w, h, border=True):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                        outline=LIGHT_LINE if border else None, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- Masthead ----------
    mast = font(SERIF_B, 58)
    d.text((W / 2, 22), "THE WORLD TODAY", font=mast, fill=INK, anchor="ma")
    # thin rules flanking the masthead
    d.line([(MARGIN, 90), (W - MARGIN, 90)], fill=INK, width=2)
    d.line([(MARGIN, 94), (W - MARGIN, 94)], fill=INK, width=1)
    draw_spaced(d, W / 2, 104, "THURSDAY, 3 DECEMBER 2026",
                font(SANS_B, 21), RED, tracking=4)
    sub = font(SERIF, 16)
    d.text((W / 2, 130), "The day's world news — every story verified from the day's reporting",
           font=sub, fill=GRAY, anchor="ma")

    # ---------- Lead story ----------
    lx, ly, lw, lh = MARGIN, 160, CONTENT_W, 180
    card(d, lx, ly, lw, lh)
    d.rectangle([lx, ly, lx + lw, ly + 6], fill=RED)  # red top bar
    px = lx + 22
    d.text((px, ly + 18), "WAR IN UKRAINE", font=font(SANS_B, 16), fill=RED)
    d.text((px, ly + 44), "Russian strikes kill at least 25 across Ukraine",
           font=font(SERIF_B, 37), fill=INK)
    lead_sum = ("Drones and missiles hit Kyiv, Kharkiv and other cities; the German "
                "embassy and the National Opera were damaged. At NATO, the US "
                "warned the war could spread.")
    draw_lines(d, px, ly + 96, wrap(lead_sum, font(SANS, 19), lw - 44),
               font(SANS, 19), INK, 26)
    d.text((lx + lw - 22, ly + lh - 28), "BBC  •  Reuters",
           font=font(SANS, 13), fill=GRAY, anchor="ra")

    # ---------- Story grid: 3 x 3 ----------
    stories = [
        ("OBITUARY — BUSINESS",
         "Buffett dies at 96",
         "The \u201cOracle of Omaha\u201d died peacefully Tuesday, Berkshire "
         "Hathaway said. Tributes poured in.",
         "Berkshire Hathaway  •  CNN"),
        ("UNITED STATES",
         "Senate passes Epstein bill",
         "The Senate unanimously approved a bill forcing the release of more "
         "Epstein files.",
         "Reuters  •  AP"),
        ("ASIA",
         "Kim, Xi pledge closer ties",
         "Kim Jong Un held talks with Xi Jinping in Beijing on his first state "
         "visit to China.",
         "Reuters"),
        ("DISASTER — ASIA",
         "Nepal flood toll nearly doubles to 5,366",
         "Thousands missing after August\u2019s floods were declared dead, "
         "sharply raising the toll.",
         "BBC  •  Reuters"),
        ("CLIMATE",
         "Strongest El Ni\u00f1o on record to last into 2027",
         "The UN weather agency says the record event will persist into 2027, "
         "prolonging extreme heat and floods.",
         "Reuters  •  WMO"),
        ("INDONESIA",
         "Deadly unrest in Papua leaves at least 10 dead",
         "Independence-anniversary protests turned into riots; homes and shops "
         "were torched in Jayapura.",
         "Reuters  •  AP"),
        ("TECHNOLOGY",
         "Nvidia chief grilled in Congress",
         "Jensen Huang faced a public hearing on chips reaching China after "
         "his top lawyer contradicted him.",
         "Reuters  •  BBC"),
        ("TECHNOLOGY",
         "Big Tech\u2019s urgent call: upgrade encryption now",
         "OpenAI, Anthropic and Microsoft urged a switch to post-quantum "
         "security as AI threatens current encryption.",
         "BBC  •  Reuters"),
        ("AFRICA — ENVIRONMENT",
         "41 elephants found dead in Botswana",
         "The elephants died in the Central Kalahari, apparently from lack of "
         "water after a pump failure.",
         "BBC  •  CBS"),
    ]

    col_w = (CONTENT_W - 2 * 14) // 3   # 312
    row_h = 172
    grid_y = 352
    kicker_f = font(SANS_B, 13)
    head_f = font(SANS_B, 20)
    sum_f = font(SANS, 14)
    src_f = font(SANS, 11)

    for i, (kick, head, summ, src) in enumerate(stories):
        r, c = divmod(i, 3)
        x = MARGIN + c * (col_w + 14)
        y = grid_y + r * (row_h + 12)
        card(d, x, y, col_w, row_h)
        ix = x + 14
        d.text((ix, y + 12), kick, font=kicker_f, fill=NAVY)
        hl = wrap(head, head_f, col_w - 28)
        draw_lines(d, ix, y + 33, hl[:2], head_f, INK, 24)
        sl = wrap(summ, sum_f, col_w - 28)
        draw_lines(d, ix, y + 33 + 24 * len(hl[:2]) + 6, sl[:3], sum_f, INK, 19)
        d.text((x + col_w - 14, y + row_h - 22), src, font=src_f, fill=GRAY,
               anchor="ra")

    # ---------- Also today strip ----------
    ay = 904
    d.rounded_rectangle([MARGIN, ay, MARGIN + CONTENT_W, ay + 68], radius=6,
                        fill=NAVY_BG)
    d.text((MARGIN + 16, ay + 24), "ALSO\nTODAY", font=font(SANS_B, 15),
           fill=GOLD, spacing=4)
    also = [
        ("US Supreme Court weighs bans on AR-15-style rifles", "Reuters"),
        ("Norway ousts Nobel Peace Prize chair in rare move", "BBC"),
        ("Trump opens Syria to US military aid", "Reuters"),
    ]
    ax0 = MARGIN + 108
    acol_w = (CONTENT_W - 108 - 2 * 16) // 3
    for j, (txt, src) in enumerate(also):
        ax = ax0 + j * acol_w
        lines = wrap(txt, font(SANS_B, 15), acol_w - 18)
        draw_lines(d, ax, ay + 11, lines[:2], font(SANS_B, 15), (255, 255, 255), 19)
        d.text((ax, ay + 48), src, font=font(SANS, 11), fill=(180, 190, 205))
        if j:
            d.line([(ax - 10, ay + 10), (ax - 10, ay + 58)],
                   fill=(70, 84, 110), width=1)

    # ---------- Footer ----------
    fy = 982
    d.text((W / 2, fy), "Sources: BBC News  •  Reuters  •  Associated Press  •  Berkshire Hathaway  •  WMO  •  CBS",
           font=font(SANS, 12), fill=GRAY, anchor="ma")
    d.text((W / 2, fy + 18), "All stories reported on Thursday 3 December 2026  •  Image generated programmatically with Python",
           font=font(SANS, 12), fill=GRAY, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
