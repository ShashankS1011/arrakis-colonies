"""Original 16x16 textures for the spice: cinnamon orange, as in the books.

DuneCraft (dunemm) ships it purple. Nothing here is read from that mod: every
pixel is drawn below, so the files can be published. They replace the mod's
textures through kubejs/assets/dunemm/.

Usage: python tools/epice_dune.py [output kubejs dir ...]
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image

N = 16
SABLE = [(212, 196, 150), (219, 206, 162), (226, 214, 173), (204, 186, 139)]
# dark rust -> cinnamon -> bright orange -> glint
EPICE = [(112, 48, 16), (152, 70, 20), (190, 94, 26), (219, 122, 38), (240, 158, 64), (255, 200, 112)]
METAL = [(38, 32, 30), (56, 48, 44), (78, 67, 60), (104, 91, 80)]


def toile():
    return Image.new("RGBA", (N, N), (0, 0, 0, 0))


def met(im, x, y, c):
    im.putpixel((x % N, y % N), tuple(c) + (255,))


def ton(v):
    return EPICE[max(0, min(len(EPICE) - 1, int(v)))]


def sable(r):
    im = toile()
    for y in range(N):
        for x in range(N):
            met(im, x, y, r.choice(SABLE))
    return im


def sable_epice():
    """Sand with wind-blown ribbons of spice; tiles on all four sides."""
    r = random.Random(11)
    im = sable(r)
    for y in range(N):
        for x in range(N):
            v = (math.sin((y * 2 + 2.2 * math.sin(x * math.tau / N)) * math.tau / N)
                 + 0.55 * math.sin((x + y) * math.tau / N) + r.uniform(-0.75, 0.75))
            if v > 0.25:
                met(im, x, y, ton(1.6 + v * 1.5 + r.uniform(-0.7, 0.7)))
    for _ in range(4):
        met(im, r.randrange(N), r.randrange(N), EPICE[5])
    return im


def bloc_epice():
    """Pressed spice: a packed brick, lit from the top left."""
    r = random.Random(23)
    im = toile()
    for y in range(N):
        for x in range(N):
            v = 2.4 + r.uniform(-0.9, 0.9) + (0.5 if (x // 4 + y // 4) % 2 else -0.2)
            if x == 0 or y == 0:
                v = 4.2 + r.uniform(-0.4, 0.4)
            elif x == 15 or y == 15:
                v = 0.6 + r.uniform(-0.4, 0.4)
            met(im, x, y, ton(v))
    return im


def terre(sillons, graine):
    r = random.Random(graine)
    im = sable(r)
    if sillons:
        for y in range(N):
            for x in (3, 4, 11, 12):
                met(im, x, y, (176, 146, 96) if x in (3, 11) else (190, 162, 110))
    for _ in range(38):
        met(im, r.randrange(N), r.randrange(N), ton(r.uniform(1, 5)))
    return im


def tas(im, r, cx, bas, demi, haut, clair=0.0):
    """A heap of powder: rounded cone, light from the left."""
    for y in range(bas - haut, bas + 1):
        t = (y - (bas - haut)) / haut
        larg = demi * (t ** 0.75) + 0.6
        for x in range(N):
            d = (x - cx) / larg
            if abs(d) <= 1:
                v = 3.6 - 1.9 * d - 1.1 * t + clair + r.uniform(-0.6, 0.6)
                if abs(d) > 0.86 or y == bas:
                    v = 0.5 + r.random()
                met(im, x, y, ton(v))


def objet_epice():
    r = random.Random(5)
    im = toile()
    tas(im, r, 7.5, 13, 6.4, 8, 0.4)
    for x, y in ((2, 11), (13, 10), (4, 7)):
        met(im, x, y, EPICE[3])
    met(im, 6, 7, EPICE[5])
    met(im, 8, 9, EPICE[5])
    return im


def carburant():
    """Refined spice: the same powder, sealed in a small metal canister."""
    r = random.Random(8)
    im = toile()
    for y in range(2, 15):
        for x in range(4, 12):
            bord = x in (4, 11) or y in (2, 14)
            im.putpixel((x, y), METAL[0 if bord else (3 if x < 7 else 2)] + (255,))
    for x in range(6, 10):
        met(im, x, 1, METAL[1])
    for y in range(5, 12):
        for x in range(6, 10):
            met(im, x, y, ton(4.6 - (y - 5) * 0.45 + r.uniform(-0.4, 0.4)))
    return im


def lampe(allumee):
    r = random.Random(31)
    im = toile()
    for y in range(N):
        for x in range(N):
            d = max(abs(x - 7.5), abs(y - 7.5))
            if d > 6.6:
                c = METAL[1 if (x + y) % 3 else 2]
            elif d > 5.6 or x in (7, 8) and d > 3 or y in (7, 8) and d > 3:
                c = METAL[0]
            else:
                v = (5.6 - d * 0.35) if allumee else (1.7 - d * 0.15)
                c = ton(v + r.uniform(-0.4, 0.4))
            met(im, x, y, c)
    return im


SORTIES = {
    "block/spice_sand": sable_epice,
    "block/spice_block": bloc_epice,
    "block/spiced_farmsand_top": lambda: terre(True, 41),
    "block/spiced_farmsand_side": lambda: terre(False, 42),
    "block/spice_lamp": lambda: lampe(False),
    "block/spice_lamp_off": lambda: lampe(False),
    "block/spice_lamp_on": lambda: lampe(True),
    "item/spice": objet_epice,
    "item/spice_fuel": carburant,
}

if __name__ == "__main__":
    racine = Path(__file__).resolve().parent.parent
    for d in sys.argv[1:] or [racine / "server/kubejs", racine / "pack/kubejs"]:
        for nom, f in SORTIES.items():
            p = Path(d) / "assets/dunemm/textures" / (nom + ".png")
            p.parent.mkdir(parents=True, exist_ok=True)
            f().save(p, optimize=True)
        print("spice textures ->", d)
