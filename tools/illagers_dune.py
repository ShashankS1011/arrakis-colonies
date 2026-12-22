"""Original Harkonnen skins for the pillager, vindicator, evoker and ravager.

Every pixel is drawn here from the model layout alone. No Mojang texture is
read, so the output can be redistributed with the pack.
usage: python tools/illagers_dune.py <assets root> [<assets root> ...]
"""
import os
import random
import sys
from PIL import Image

SKIN = (205, 203, 198)
BLACK = (24, 24, 28)
PLATE = (44, 45, 52)
STEEL = (84, 86, 96)
RED = (140, 22, 18)
BRIGHT = (196, 48, 30)


class Skin:
    def __init__(self, w, h, seed):
        self.im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        self.px = self.im.load()
        self.rnd = random.Random(seed)

    def dot(self, x, y, c, noise=0):
        n = self.rnd.randint(-noise, noise) if noise else 0
        self.px[x, y] = tuple(max(0, min(255, v + n)) for v in c) + (255,)

    def rect(self, x, y, w, h, c, noise=4):
        for j in range(h):
            for i in range(w):
                self.dot(x + i, y + j, c, noise)

    def box(self, u, v, w, h, d, c, noise=4):
        """Fill a model box and return the origin of each face."""
        f = {'top': (u + d, v, w, d), 'bottom': (u + d + w, v, w, d),
             'right': (u, v + d, d, h), 'front': (u + d, v + d, w, h),
             'left': (u + d + w, v + d, d, h), 'back': (u + 2 * d + w, v + d, w, h)}
        for name, (x, y, fw, fh) in f.items():
            k = {'top': 1.15, 'bottom': 0.7, 'right': 0.9, 'left': 0.9}.get(name, 1)
            self.rect(x, y, fw, fh, tuple(int(a * k) for a in c), noise)
        return f

    def band(self, f, row, c, faces=('right', 'front', 'left', 'back'), rows=1, noise=3):
        for n in faces:
            x, y, w, _ = f[n]
            self.rect(x, y + row, w, rows, c, noise)


def head(s, helmet, visor):
    f = s.box(0, 0, 8, 10, 8, SKIN, 3)
    x, y, w, h = f['front']
    if helmet:
        # helmet covers the skull, the face stays open
        x0, y0, a, b = f['top']
        s.rect(x0, y0, a, b, PLATE)
        s.rect(x0 + 3, y0, 2, b, RED)
        for n in ('right', 'left', 'back'):
            fx, fy, fw, fh = f[n]
            s.rect(fx, fy, fw, 7, PLATE)
            s.rect(fx, fy + 6, fw, 1, STEEL)
        s.rect(x, y, w, 3, PLATE)
        s.rect(x + 3, y, 2, 3, RED)
        s.rect(x, y + 3, 1, 5, PLATE)
        s.rect(x + 7, y + 3, 1, 5, PLATE)
        s.rect(x, y + 2, w, 1, STEEL)
    if visor:
        s.rect(x + 1, y + 4, 6, 2, BLACK, 2)
        for i in (1, 2, 5, 6):
            s.dot(x + i, y + 4, BRIGHT)
    else:
        for i in (1, 5):
            s.rect(x + i, y + 4, 2, 1, (120, 116, 114), 2)      # sunken brow
            s.dot(x + i, y + 5, (232, 232, 230))
            s.dot(x + i + 1, y + 5, (20, 18, 20))
    s.rect(x + 2, y + 8, 4, 1, (110, 82, 80), 2)
    s.box(24, 0, 2, 4, 2, (188, 185, 180), 3)
    if helmet:                                                   # breathing mask over the nose
        s.box(24, 0, 2, 4, 2, BLACK, 2)
        s.dot(26, 5, RED)
        s.dot(27, 5, RED)
    s.box(32, 0, 8, 12, 8, PLATE)                                # hat, normally hidden


def torso(s, robe):
    f = s.box(16, 20, 8, 12, 6, BLACK)
    x, y, w, h = f['front']
    s.rect(x + 1, y + 1, 6, 5, PLATE)
    s.rect(x + 3, y + 1, 2, 5, RED)
    s.band(f, 8, STEEL)
    s.rect(x + 3, y + 8, 2, 1, BRIGHT)
    # outer coat, 8x20x6
    c = s.box(0, 38, 8, 20, 6, BLACK)
    x, y, w, h = c['front']
    s.rect(x, y, w, 7, PLATE)
    s.band(c, 0, STEEL)
    for j in range(1, 6):                                        # chest chevron
        a = max(0, 4 - j)
        for i in (a, 7 - a):
            s.dot(x + i, y + j, RED, 5)
    s.band(c, 9, STEEL)
    s.rect(x + 3, y + 9, 2, 1, BRIGHT)
    bx, by, bw, bh = c['back']
    s.rect(bx + 1, by + 1, 6, 6, PLATE)
    s.rect(bx + 3, by + 1, 2, 6, RED)
    if robe:
        s.rect(x + 3, y + 10, 2, 10, RED)
        s.band(c, 19, RED)
        s.band(c, 18, BRIGHT, rows=1)
    else:                                                        # short coat, legs free
        for n in ('right', 'front', 'left', 'back'):
            fx, fy, fw, fh = c[n]
            for j in range(13, fh):
                for i in range(fw):
                    s.px[fx + i, fy + j] = (0, 0, 0, 0)
            s.rect(fx, fy + 12, fw, 1, RED)
        fx, fy, fw, fh = c['bottom']
        for j in range(fh):
            for i in range(fw):
                s.px[fx + i, fy + j] = (0, 0, 0, 0)


def limbs(s, sleeve):
    for f in (s.box(44, 22, 4, 8, 4, sleeve), s.box(40, 46, 4, 12, 4, sleeve)):
        s.band(f, 0, STEEL)
        s.band(f, 1, PLATE, rows=2)
        s.band(f, 3, RED)
        long = f['front'][3] == 12
        if long:
            s.band(f, 7, PLATE, rows=2)
            s.band(f, 10, BLACK, rows=2, noise=2)
    f = s.box(40, 38, 8, 4, 4, sleeve)
    s.rect(f['front'][0] + 1, f['front'][1] + 1, 6, 2, PLATE)
    f = s.box(0, 22, 4, 12, 4, BLACK)
    s.band(f, 4, PLATE, rows=2)
    s.band(f, 6, STEEL)
    s.band(f, 9, PLATE, rows=3)
    s.rect(f['front'][0] + 1, f['front'][1] + 9, 2, 1, RED)


def illager(seed, helmet, visor, robe, sleeve):
    s = Skin(64, 64, seed)
    head(s, helmet, visor)
    torso(s, robe)
    limbs(s, sleeve)
    return s.im


def ravager():
    s = Skin(128, 128, 9)
    hide = (52, 50, 54)
    f = s.box(0, 0, 16, 20, 16, hide, 6)
    x, y, w, h = f['front']
    s.rect(x, y, w, 7, PLATE)
    s.rect(x + 7, y, 2, 7, RED)
    s.rect(x, y + 7, w, 1, STEEL)
    for i in (2, 11):
        s.rect(x + i, y + 9, 3, 2, BLACK, 1)
        s.rect(x + i + 1, y + 9, 1, 2, BRIGHT)
    s.rect(x + 1, y + 17, 14, 2, (28, 20, 22), 2)
    for i in range(1, 15, 2):
        s.dot(x + i, y + 17, (206, 200, 184))
    tx, ty, tw, td = f['top']
    s.rect(tx, ty + 6, tw, 10, PLATE)
    s.rect(tx + 7, ty, 2, td, RED)
    s.box(0, 0, 4, 8, 4, (70, 64, 66), 4)
    s.box(74, 55, 2, 14, 4, (150, 146, 138), 6)
    s.box(0, 36, 16, 3, 16, (40, 36, 40), 5)
    s.box(68, 73, 10, 10, 18, hide, 6)
    # the body boxes stand on end: their back face is the top of the animal
    for u, v, bw, bh, bd in ((0, 55, 14, 16, 20), (0, 91, 12, 13, 18)):
        f = s.box(u, v, bw, bh, bd, hide, 6)
        for n in ('front', 'back'):
            x, y, w, h = f[n]
            s.rect(x + 1, y + 1, w - 2, h - 2, PLATE)
            s.rect(x + w // 2 - 1, y, 2, h, RED)
        for n in ('right', 'left'):
            x, y, w, h = f[n]
            s.rect(x, y + 2, w, 2, STEEL)
            s.rect(x, y + h - 4, w, 2, STEEL)
    for u in (96, 64):
        f = s.box(u, 0, 8, 37, 8, hide, 6)
        s.band(f, 14, PLATE, rows=8)
        s.band(f, 22, RED)
        s.band(f, 33, BLACK, rows=4)
    return s.im


def main():
    out = {'pillager': illager(1, True, True, False, PLATE),
           'vindicator': illager(2, False, False, False, BLACK),
           'evoker': illager(3, False, False, True, (92, 18, 16)),
           'ravager': ravager()}
    for root in sys.argv[1:]:
        d = os.path.join(root, 'minecraft/textures/entity/illager')
        os.makedirs(d, exist_ok=True)
        for n, im in out.items():
            im.save(os.path.join(d, n + '.png'))
        print(d)


if __name__ == '__main__':
    main()
