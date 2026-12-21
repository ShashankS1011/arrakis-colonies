"""Draws the CurseForge logo and banner: python docs/curseforge/make_art.py

Original art only: procedural dunes, our own lettering and our own House banner textures.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
BANNERS = HERE.parents[1] / "pack/kubejs/assets/dune/textures/entity/banner"
HOUSES = ["harkonnen", "atreides", "corrino", "fremen", "contrebande"]
SS = 3  # supersampling

GLYPHS = {
    " ": "000 000 000 000 000 000 000",
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "C": "01111 10000 10000 10000 10000 10000 01111",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "I": "111 010 010 010 010 010 111",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "N": "10001 11001 11001 10101 10011 10011 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
}


def text_width(text, px):
    return sum(len(GLYPHS[c].split()[0]) + 1 for c in text) * px - px


def draw_text(draw, text, x, y, px, fill, shadow):
    for offset, colour in ((px * 0.55, shadow), (0, fill)):
        cx = x
        for char in text:
            rows = GLYPHS[char].split()
            for r, row in enumerate(rows):
                for c, bit in enumerate(row):
                    if bit == "1":
                        left, top = cx + c * px + offset, y + r * px + offset
                        draw.rectangle([left, top, left + px - 1, top + px - 1], fill=colour)
            cx += (len(rows[0]) + 1) * px


def gradient(width, height, stops):
    ys = np.linspace(0, 1, height)
    positions = [p for p, _ in stops]
    columns = [np.interp(ys, positions, [c[i] for _, c in stops]) for i in range(3)]
    rows = np.stack(columns, axis=1).astype(np.uint8)
    return Image.fromarray(np.repeat(rows[:, None, :], width, axis=1), "RGB").convert("RGBA")


def dune_line(width, base, amplitude, phase, period):
    xs = np.arange(width)
    t = xs / period + phase
    # sharp crests, wide troughs
    wave = 1 - np.abs(np.sin(t * math.pi)) ** 0.7
    wave = wave * (0.75 + 0.25 * np.sin(t * 1.9 + phase * 3))
    return base - amplitude * wave


def dunes(image, horizon):
    width, height = image.size
    layers = [
        (horizon, 0.055, 0.15, 0.55, (184, 98, 58), (150, 74, 50)),
        (horizon + 0.07, 0.075, 0.62, 0.70, (203, 122, 62), (146, 76, 46)),
        (horizon + 0.16, 0.095, 0.05, 0.90, (222, 148, 72), (143, 78, 42)),
        (horizon + 0.27, 0.10, 0.48, 1.15, (176, 103, 50), (92, 50, 34)),
    ]
    for base, amplitude, phase, period, light, dark in layers:
        line = dune_line(width, base * height, amplitude * height, phase, period * height)
        outline = [(x, float(y)) for x, y in enumerate(line)]
        mask = Image.new("L", image.size, 0)
        ImageDraw.Draw(mask).polygon(outline + [(width, height), (0, height)], fill=255)
        fill = gradient(width, height, [(0, light), (base - amplitude, light), (1, dark)])
        # shaded face: below each falling slope
        shade = Image.new("L", image.size, 0)
        brush = ImageDraw.Draw(shade)
        for x in range(1, width):
            if line[x] > line[x - 1]:
                brush.line([(x, line[x]), (x - 0.04 * height, line[x] + 0.12 * height)], fill=105, width=2)
        shade = shade.filter(ImageFilter.GaussianBlur(height * 0.004))
        fill.paste(Image.new("RGBA", image.size, dark + (255,)), (0, 0), shade)
        image.paste(fill, (0, 0), mask)
        ImageDraw.Draw(image).line(outline, fill=(255, 201, 126, 255), width=max(1, height // 320))


def scene(width, height, horizon):
    image = gradient(width, height, [(0, (24, 19, 52)), (0.3, (78, 37, 74)),
                                     (horizon - 0.12, (188, 78, 60)), (horizon, (246, 170, 88)), (1, (246, 170, 88))])
    rng = np.random.default_rng(7)
    draw = ImageDraw.Draw(image)
    for _ in range(int(width * height / 9000)):
        x, y = rng.uniform(0, width), rng.uniform(0, height * horizon * 0.55)
        r = rng.uniform(0.4, 1.2) * height / 500
        level = int(rng.uniform(140, 235))
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(level, level, min(255, level + 20), 255))
    return image


def moon(image, cx, cy, r, colour):
    halo = Image.new("RGBA", image.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse([cx - r * 1.5, cy - r * 1.5, cx + r * 1.5, cy + r * 1.5], fill=colour + (70,))
    image.alpha_composite(halo.filter(ImageFilter.GaussianBlur(r * 0.45)))
    draw = ImageDraw.Draw(image)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour + (255,))
    for dx, dy, s in ((-0.35, -0.2, 0.22), (0.25, 0.3, 0.16), (0.3, -0.35, 0.1)):
        x, y, q = cx + dx * r, cy + dy * r, s * r
        draw.ellipse([x - q, y - q, x + q, y + q], fill=tuple(int(c * 0.88) for c in colour) + (255,))


def pennant(house, width):
    """Front face of our banner texture, cut to a swallowtail and hung from a rod."""
    texture = Image.open(BANNERS / f"maison_{house}_toile.png").convert("RGBA")
    box = texture.getbbox()
    face = texture.crop((box[0], box[1], (box[0] + box[2]) // 2, box[3]))
    height = round(width * face.height / face.width)
    face = face.resize((width, height), Image.NEAREST)
    mask = Image.new("L", face.size, 0)
    ImageDraw.Draw(mask).polygon([(0, 0), (width, 0), (width, height), (width / 2, height * 0.9), (0, height)], fill=255)
    pad = width // 7
    out = Image.new("RGBA", (width + pad * 2, height + pad * 3), (0, 0, 0, 0))
    shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
    shadow.paste((20, 8, 12, 150), (pad + pad // 2, pad + pad // 2), mask)
    out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(pad * 0.4)))
    out.paste(face, (pad, pad), mask)
    ImageDraw.Draw(out).rounded_rectangle([pad // 2, pad - width // 14, width + pad * 3 // 2, pad],
                                          radius=width // 30, fill=(66, 40, 26, 255))
    return out


def banner():
    width, height = 1600 * SS, 500 * SS
    image = scene(width, height, 0.66)
    moon(image, int(width * 0.085), int(height * 0.2), int(height * 0.085), (244, 226, 196))
    moon(image, int(width * 0.925), int(height * 0.12), int(height * 0.04), (226, 196, 170))
    dunes(image, 0.66)
    draw = ImageDraw.Draw(image)
    title, px = "ARRAKIS COLONIES", 12 * SS
    draw_text(draw, title, (width - text_width(title, px)) // 2, int(height * 0.1), px, (255, 235, 196), (58, 24, 40))
    flag_width = 112 * SS
    gap = 62 * SS
    flags = [pennant(h, flag_width) for h in HOUSES]
    x = (width - sum(f.width for f in flags) - gap * 4) // 2
    for index, flag in enumerate(flags):
        image.alpha_composite(flag, (x, int(height * 0.36) + (abs(index - 2) * 9 * SS)))
        x += flag.width + gap
    image.convert("RGB").resize((1600, 500), Image.LANCZOS).save(HERE / "banner.png", optimize=True)


def logo():
    size = 400 * SS
    image = scene(size, size, 0.70)
    moon(image, int(size * 0.07), int(size * 0.075), int(size * 0.045), (244, 226, 196))
    moon(image, int(size * 0.93), int(size * 0.075), int(size * 0.028), (226, 196, 170))
    dunes(image, 0.70)
    draw = ImageDraw.Draw(image)
    for title, y, px in (("ARRAKIS", 0.055, 7), ("COLONIES", 0.21, 7)):
        px *= SS
        draw_text(draw, title, (size - text_width(title, px)) // 2, int(size * y), px, (255, 235, 196), (58, 24, 40))
    flags = [pennant(h, 54 * SS) for h in HOUSES]
    step = 74 * SS
    for index, flag in enumerate(flags):
        x = size // 2 + (index - 2) * step - flag.width // 2
        image.alpha_composite(flag, (x, int(size * 0.39) + abs(index - 2) * 14 * SS))
    image.convert("RGB").resize((400, 400), Image.LANCZOS).save(HERE / "logo.png", optimize=True)


if __name__ == "__main__":
    banner()
    logo()
