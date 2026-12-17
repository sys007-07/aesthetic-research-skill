# -*- coding: utf-8 -*-
"""Generate palette boards (PNG) from assets/palettes.json.

Usage:
    python scripts/make_palette_boards.py

Requires: Pillow (`pip install pillow`). Uses Windows fonts when available,
falls back to Pillow's default font elsewhere.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(BASE, "assets")
PALETTES_JSON = os.path.join(ASSETS, "palettes.json")

WINDOWS_FONTS = os.environ.get("WINDIR", "C:/Windows") + "/Fonts"

FONT_CANDIDATES = {
    "kai": ["STKAITI.TTF", "simkai.ttf", "Kaiti.ttc"],
    "serif": ["STSONG.TTF", "NotoSerifSC-VF.ttf", "simsun.ttc"],
    "sans": ["msyh.ttc", "NotoSansSC-VF.ttf", "simhei.ttf"],
    "mono": ["consola.ttf", "cour.ttf"],
    "latin": ["georgia.ttf", "times.ttf"],
}


def font(kind, size):
    for name in FONT_CANDIDATES.get(kind, []):
        path = os.path.join(WINDOWS_FONTS, name)
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def blend(c1, c2, t):
    return tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3))


def luminance(rgb):
    vals = []
    for c in rgb:
        c = c / 255.0
        vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * vals[0] + 0.7152 * vals[1] + 0.0722 * vals[2]


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def on_color(bg, light=(255, 252, 244), dark=(20, 18, 15)):
    return dark if contrast(bg, light) < contrast(bg, dark) else light


def text(draw, xy, s, f, fill, anchor="la"):
    draw.text(xy, s, font=f, fill=fill, anchor=anchor)


def draw_board(palette, index, total, out_path):
    W, H = 1600, 1000
    cols = palette["colors"]
    bg = hex_to_rgb(cols[0]["hex"])
    surface = hex_to_rgb(cols[1]["hex"])
    ink = hex_to_rgb(cols[2]["hex"])
    primary = hex_to_rgb(cols[3]["hex"])
    accent = hex_to_rgb(cols[4]["hex"])

    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)

    # faint grid — a nod to the grid system
    line = blend(bg, ink, 0.075)
    for x in range(0, W + 1, 80):
        d.line([(x, 0), (x, H)], fill=line, width=1)
    for y in range(0, H + 1, 80):
        d.line([(0, y), (W, y)], fill=line, width=1)

    # header
    text(d, (84, 64), "VISUAL TASTE RESEARCH  /  PALETTE", font("sans", 22), primary)
    text(d, (84, 104), palette["name"], font("kai", 82), ink)
    text(d, (88, 212), palette["english"].upper(), font("latin", 30), blend(ink, bg, 0.25))
    text(d, (W - 84, 70), f"{index:02d} / {total:02d}", font("mono", 26), blend(ink, bg, 0.35), anchor="ra")

    # seal
    seal_size = 76
    sx, sy = W - 84 - seal_size, 118
    d.rounded_rectangle([sx, sy, sx + seal_size, sy + seal_size], radius=8, fill=accent)
    text(d, (sx + seal_size / 2, sy + seal_size / 2 - 4), "色", font("kai", 42), on_color(accent), anchor="mm")

    # mood tags
    tag_x = 88
    tag_y = 268
    f_small = font("sans", 18)
    for tag in palette.get("mood", [])[:5]:
        tb = d.textbbox((0, 0), tag, font=f_small)
        tw = tb[2] - tb[0]
        d.rounded_rectangle([tag_x, tag_y, tag_x + tw + 28, tag_y + 34], radius=17,
                            outline=blend(ink, bg, 0.55), width=1)
        text(d, (tag_x + 14, tag_y + 6), tag, f_small, blend(ink, bg, 0.15))
        tag_x += tw + 38

    # swatches
    left, right = 84, W - 84
    gap = 18
    n = len(cols)
    sw = (right - left - gap * (n - 1)) / n
    top, bottom = 352, 788
    for i, c in enumerate(cols):
        x0 = left + i * (sw + gap)
        x1 = x0 + sw
        rgb = hex_to_rgb(c["hex"])
        d.rounded_rectangle([x0, top, x1, bottom], radius=16, fill=rgb,
                            outline=blend(rgb, ink, 0.14), width=1)
        fg = on_color(rgb)
        # role label inside top
        text(d, (x0 + 18, top + 18), c["role"].upper(), font("sans", 16), blend(fg, rgb, 0.25))
        # hex inside bottom
        text(d, (x0 + 18, bottom - 48), c["hex"].upper(), font("mono", 26), fg)
        # names below
        text(d, (x0, bottom + 22), c["name"], font("kai", 31), ink)
        text(d, (x0, bottom + 66), c["nameEn"], font("sans", 18), blend(ink, bg, 0.35))

    # use case + footer
    text(d, (84, 916), "适用：" + palette.get("useCase", ""), font("sans", 21), blend(ink, bg, 0.18))
    text(d, (W - 84, 918), "visual-taste-research  ·  60 / 30 / 10  ·  body text contrast ≥ 4.5:1",
         font("sans", 18), blend(ink, bg, 0.45), anchor="ra")

    img.save(out_path, "PNG", optimize=True)


def draw_overview(palettes, out_path):
    W, H = 1600, 1080
    bg = (18, 25, 21)
    ink = (243, 232, 208)
    gold = (201, 164, 104)
    muted = (147, 168, 156)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)

    # faint grid
    line = blend(bg, gold, 0.08)
    for x in range(0, W + 1, 80):
        d.line([(x, 0), (x, H)], fill=line)
    for y in range(0, H + 1, 80):
        d.line([(0, y), (W, y)], fill=line)

    text(d, (80, 62), "VISUAL TASTE RESEARCH  /  PALETTE LIBRARY", font("sans", 22), gold)
    text(d, (80, 98), "六套配色", font("kai", 76), ink)
    text(d, (390, 142), "Six curated palettes for web, UI, poster & deck", font("latin", 26), muted)
    text(d, (W - 80, 96), "sys007-07  ·  2026", font("mono", 22), muted, anchor="ra")

    cols_n, gap = 3, 26
    card_w = (W - 160 - gap * (cols_n - 1)) / cols_n
    card_h = 372
    start_y = 240
    for i, p in enumerate(palettes[:6]):
        cx = 80 + (i % cols_n) * (card_w + gap)
        cy = start_y + (i // cols_n) * (card_h + gap)
        # card paper
        bgc = hex_to_rgb(p["colors"][0]["hex"])
        inkc = hex_to_rgb(p["colors"][2]["hex"])
        d.rounded_rectangle([cx, cy, cx + card_w, cy + card_h], radius=14, fill=bgc,
                            outline=blend(bgc, inkc, 0.18), width=1)
        # swatch stripes
        n = len(p["colors"])
        strip_y0, strip_y1 = cy + 24, cy + 190
        sx0 = cx + 24
        sw_w = (card_w - 48 - (n - 1) * 6) / n
        for j, c in enumerate(p["colors"]):
            x = sx0 + j * (sw_w + 6)
            d.rounded_rectangle([x, strip_y0, x + sw_w, strip_y1], radius=8, fill=hex_to_rgb(c["hex"]))
        # info
        text(d, (cx + 26, cy + 214), p["name"], font("kai", 36), inkc)
        text(d, (cx + 26, cy + 266), p["english"], font("latin", 20), blend(inkc, bgc, 0.35))
        hexline = "  ".join(c["hex"].upper() for c in p["colors"][:4])
        text(d, (cx + 26, cy + 306), hexline, font("mono", 16), blend(inkc, bgc, 0.25))
        text(d, (cx + 26, cy + 336), p["useCase"][:22], font("sans", 15), blend(inkc, bgc, 0.45))

    text(d, (80, H - 52), "skills/visual-taste-research/assets/palettes.json  ·  MIT", font("mono", 18), blend(ink, bg, 0.45))
    img.save(out_path, "PNG", optimize=True)


def main():
    with open(PALETTES_JSON, encoding="utf-8") as f:
        data = json.load(f)
    palettes = data["palettes"]
    for i, p in enumerate(palettes, start=1):
        out = os.path.join(ASSETS, p["board"])
        draw_board(p, i, len(palettes), out)
        print("wrote", out)
    overview = os.path.join(ASSETS, "palette-overview.png")
    draw_overview(palettes, overview)
    print("wrote", overview)


if __name__ == "__main__":
    main()
