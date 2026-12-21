"""Spaceport pad and parked House ships, written as structure templates shipped by KubeJS.
All ships are original designs built from vanilla blocks. Nose points north (-z), ramp at the rear.
Ship templates hold no air, so they can be placed on the pad without erasing it.
Usage : python gen_ships.py [data_namespace_dir]"""
import sys, os
from nbtlib import File, Compound, List, Int, String

OUT = (sys.argv[1] if len(sys.argv) > 1 else 'server/kubejs/data/dune') + '/structure'


def mc(n):
    return 'minecraft:' + n


class T:
    def __init__(s):
        s.b = {}

    def set(s, x, y, z, st):
        s.b[(x, y, z)] = mc(st)

    def fill(s, x1, y1, z1, x2, y2, z2, st):
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                for z in range(z1, z2 + 1):
                    s.set(x, y, z, st)

    def save(s, name):
        mn = [min(k[i] for k in s.b) for i in range(3)]
        mx = [max(k[i] for k in s.b) for i in range(3)]
        pal, idx, blocks = [], {}, []
        for (x, y, z), st in sorted(s.b.items()):
            if st not in idx:
                nm, _, pr = st.partition('[')
                c = {'Name': String(nm)}
                if pr:
                    c['Properties'] = Compound({k: String(v) for k, v in (kv.split('=') for kv in pr[:-1].split(','))})
                idx[st] = len(pal)
                pal.append(Compound(c))
            blocks.append(Compound({'state': Int(idx[st]), 'pos': List[Int]([Int(x - mn[0]), Int(y - mn[1]), Int(z - mn[2])])}))
        size = [mx[i] - mn[i] + 1 for i in range(3)]
        os.makedirs(OUT, exist_ok=True)
        File({'DataVersion': Int(3955), 'size': List[Int]([Int(v) for v in size]), 'palette': List[Compound](pal),
              'blocks': List[Compound](blocks), 'entities': List[Compound]([])}, gzipped=True).save(f'{OUT}/{name}.nbt')
        print(name, len(blocks), 'blocks', size)


# ---------- hull ----------
def interp(prof, z):
    for (za, a), (zb, b) in zip(prof, prof[1:]):
        if za <= z <= zb:
            return a + (b - a) * (z - za) / (zb - za)
    return 0


def hull(t, width, top, bottom, mat, power=2.0):
    """width/top/bottom: (z, value) profiles. Superellipse cross-section sampled twice per block,
    so half-covered cells become slabs. Only the shell is written."""
    z0, z1 = width[0][0], width[-1][0]

    def inside(x, y, z):
        w, hi, lo = interp(width, z), interp(top, z), interp(bottom, z)
        if w <= 0 or hi <= lo:
            return False
        mid, r = (hi + lo) / 2, (hi - lo) / 2
        return (abs(x) / w) ** power + (abs(y - mid) / r) ** power <= 1.0

    cells = {}
    for z in range(z0, z1 + 1):
        for x in range(-12, 13):
            for y in range(0, 16):
                lowr, upr = inside(x, y + .25, z), inside(x, y + .75, z)
                if lowr or upr:
                    cells[(x, y, z)] = 'full' if lowr and upr else ('bottom' if lowr else 'top')
    for (x, y, z), kind in cells.items():
        n = [(x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)]
        if all(cells.get(p) == 'full' for p in n):
            continue
        full, slab = mat(x, y, z)
        if kind == 'full' or not slab:
            t.set(x, y, z, full)
        else:
            t.set(x, y, z, f'{slab}[type={kind}]')


def legs(t, spots, height, strut, foot):
    for x, z in spots:
        for y in range(0, height):
            t.set(x, y, z, strut)
        t.fill(x - 1, 0, z - 1, x + 1, 0, z + 1, foot)


def ramp(t, z0, floor_y, stair, half=1):
    """Steps going down to the south from the deck at floor_y."""
    for i in range(floor_y + 1):
        for x in range(-half, half + 1):
            t.set(x, floor_y - i, z0 + i, f'{stair}[facing=north,half=bottom]')


def deck(t, y, zs, half, st):
    for z in range(*zs):
        for x in range(-half, half + 1):
            if (x, y, z) not in t.b:
                t.set(x, y, z, st)


def doorway(t, floor_y, z_from, z_to, half=1):
    for z in range(z_from, z_to + 1):
        for x in range(-half, half + 1):
            for y in range(floor_y + 1, floor_y + 3):
                t.b.pop((x, y, z), None)


# ---------- Harkonnen: black, swollen, spined ----------
def harkonnen():
    t = T()

    def mat(x, y, z):
        if y == 5:
            return ('red_nether_bricks', 'red_nether_brick_slab')
        if z in (-4, 2):
            return ('polished_deepslate', 'polished_deepslate_slab')
        return ('polished_blackstone_bricks', 'polished_blackstone_brick_slab')

    hull(t, [(-8, 1.0), (-5, 3.5), (0, 5.3), (4, 5.3), (7, 3.5), (8, 2.6)],
         [(-8, 5.0), (-4, 7.4), (1, 9.0), (5, 8.4), (8, 6.6)],
         [(-8, 4.0), (-4, 2.6), (0, 2.0), (5, 2.0), (8, 3.0)], mat, power=2.2)
    deck(t, 3, (-3, 9), 3, 'deepslate_tiles')
    doorway(t, 3, 5, 8)
    ramp(t, 9, 3, 'polished_blackstone_brick_stairs')
    legs(t, [(-4, -2), (4, -2), (-4, 5), (4, 5)], 3, 'polished_basalt[axis=y]', 'polished_blackstone')
    for z in (-2, 0, 2, 4):
        for y in (10,):
            t.set(0, y - (1 if z == -2 else 0), z, 'polished_blackstone_brick_wall')
    for x in (-3, 3):
        t.fill(x, 4, 8, x, 5, 9, 'polished_basalt[axis=z]')
        t.set(x, 4, 10, 'magma_block')
        t.set(x, 5, 10, 'magma_block')
    for x in (-1, 0, 1):
        t.set(x, 6, -7, 'red_stained_glass')
    t.set(0, 8, 1, 'redstone_lamp[lit=true]')
    t.set(-2, 4, 1, 'barrel[facing=up]')
    t.set(2, 4, 1, 'barrel[facing=up]')
    t.save('ship_harkonnen')


# ---------- Atreides: slim hull, swept hawk wings, green and grey ----------
def atreides():
    t = T()

    def mat(x, y, z):
        if y <= 3:
            return ('polished_andesite', 'polished_andesite_slab')
        if x == 0 and y >= 6:
            return ('dark_prismarine', 'dark_prismarine_slab')
        return ('smooth_stone', 'smooth_stone_slab')

    hull(t, [(-10, 0.6), (-6, 2.3), (-1, 3.4), (5, 3.4), (8, 2.6)],
         [(-10, 4.8), (-6, 6.2), (-1, 7.6), (5, 7.4), (8, 6.4)],
         [(-10, 3.8), (-5, 2.4), (0, 2.0), (8, 2.4)], mat)
    # wings: swept back, rising tips
    for side in (-1, 1):
        for i in range(3, 9):
            x = side * i
            z_from, z_to = -3 + (i - 3), 3 + (i - 3) // 2
            y = 4 if i < 7 else 5
            for z in range(z_from, z_to + 1):
                st = 'dark_prismarine_slab[type=bottom]' if z > z_from else 'smooth_stone_slab[type=bottom]'
                t.b.setdefault((x, y, z), mc(st))
        t.fill(side * 9, 5, 3, side * 9, 6, 6, 'dark_prismarine')
    deck(t, 3, (-4, 9), 2, 'dark_oak_planks')
    doorway(t, 3, 5, 8)
    ramp(t, 9, 3, 'polished_andesite_stairs')
    legs(t, [(-2, -3), (2, -3), (-2, 5), (2, 5)], 3, 'iron_bars', 'polished_andesite')
    for x in (-1, 0, 1):
        t.set(x, 5, -8, 'light_blue_stained_glass')
    for x in (-2, 2):
        t.set(x, 4, 8, 'polished_deepslate')
        t.set(x, 4, 9, 'sea_lantern')
    t.fill(0, 8, 4, 0, 9, 6, 'dark_prismarine')
    t.set(0, 9, 4, 'dark_prismarine_slab[type=bottom]')
    t.set(0, 7, 0, 'lantern[hanging=true]')
    t.set(-2, 4, 0, 'barrel[facing=up]')
    t.save('ship_atreides')


# ---------- Corrino: white and gold, domed imperial yacht ----------
def corrino():
    t = T()

    def mat(x, y, z):
        if y == 4:
            return ('gold_block', None)
        if y >= 8:
            return ('purpur_block', 'purpur_slab')
        return ('smooth_quartz', 'smooth_quartz_slab')

    disc = [(-7, 0.8), (-6, 3.6), (-4, 5.8), (-1, 6.8), (1, 6.8), (4, 5.8), (6, 3.8), (7, 2.4)]
    hull(t, disc,
         [(-7, 5.0), (-4, 7.2), (-1, 9.6), (1, 9.6), (4, 7.6), (7, 6.0)],
         [(-7, 4.0), (-4, 2.6), (0, 2.0), (4, 2.6), (7, 3.0)], mat)
    deck(t, 3, (-4, 8), 3, 'purpur_block')
    doorway(t, 3, 4, 7)
    ramp(t, 8, 3, 'quartz_stairs')
    legs(t, [(-4, -2), (4, -2), (-4, 3), (4, 3)], 3, 'quartz_pillar[axis=y]', 'gold_block')
    t.set(0, 10, 0, 'gold_block')
    t.set(0, 11, 0, 'end_rod[facing=up]')
    for x, z in [(-6, 0), (6, 0), (-4, -4), (4, -4)]:
        t.set(x, 5, z, 'purple_stained_glass')
    for x in (-1, 0, 1):
        t.set(x, 5, -6, 'purple_stained_glass')
    t.set(0, 8, 0, 'lantern[hanging=true]')
    t.save('ship_corrino')


# ---------- Smugglers: patched boxy tramp freighter, mismatched pods ----------
def smugglers():
    t = T()

    def mat(x, y, z):
        k = (((x + 12) // 3) * 7 + (y // 2) * 13 + ((z + 12) // 3) * 5) % 11
        if k < 2:
            return ('exposed_copper', None)
        if k < 4:
            return ('brown_terracotta', None)
        if k == 4:
            return ('oxidized_cut_copper', 'oxidized_cut_copper_slab')
        return ('waxed_exposed_cut_copper', 'waxed_exposed_cut_copper_slab') if k < 7 else ('light_gray_terracotta', None)

    hull(t, [(-7, 2.0), (-5, 3.3), (5, 3.3), (7, 2.8)],
         [(-7, 5.6), (-5, 7.2), (5, 7.2), (7, 6.6)],
         [(-7, 3.4), (-5, 2.0), (7, 2.0)], mat, power=4.0)
    # one large pod on the left, a small one on the right
    for z in range(0, 7):
        t.fill(-6, 3, z, -5, 4, z, 'barrel[facing=north]' if z in (0, 6) else 'spruce_planks')
    t.fill(-4, 4, 2, -4, 4, 4, 'polished_andesite')
    t.fill(4, 4, -1, 5, 4, 1, 'polished_andesite')
    t.fill(5, 3, -2, 6, 5, 3, 'weathered_copper')
    deck(t, 2, (-4, 8), 2, 'spruce_planks')
    doorway(t, 2, 4, 8)
    ramp(t, 8, 2, 'spruce_stairs')
    legs(t, [(-2, -4), (2, -4), (-2, 5), (2, 5)], 2, 'iron_bars', 'deepslate_tiles')
    for x in (-1, 0, 1):
        t.set(x, 5, -7, 'gray_stained_glass')
        t.set(x, 6, -6, 'gray_stained_glass')
    t.fill(-2, 4, 8, -2, 5, 8, 'blast_furnace[facing=south,lit=true]')
    t.fill(2, 4, 8, 2, 4, 8, 'blast_furnace[facing=south,lit=true]')
    t.fill(1, 8, 2, 2, 8, 3, 'waxed_copper_grate')
    for x in (-3, 3):
        t.fill(x, 7, 4, x, 7, 7, 'brown_terracotta')
        t.fill(x, 8, 5, x, 8, 7, 'exposed_copper')
        t.fill(x, 9, 6, x, 9, 7, 'exposed_copper')
    t.set(-2, 8, -3, 'lightning_rod[facing=up]')
    t.set(0, 6, 0, 'lantern[hanging=true]')
    t.set(-2, 3, 1, 'barrel[facing=up]')
    t.set(2, 3, -1, 'barrel[facing=up]')
    t.save('ship_smugglers')


# ---------- Guild: bronze-orange spindle shuttle ----------
def guild():
    t = T()

    def mat(x, y, z):
        if z in (-5, 0, 5):
            return ('waxed_copper_block', None)
        if y == 5 and abs(z) < 5:
            return ('orange_stained_glass', None)
        return ('waxed_cut_copper', 'waxed_cut_copper_slab')

    hull(t, [(-9, 0.6), (-6, 2.8), (-2, 4.3), (2, 4.3), (6, 2.8), (9, 1.6)],
         [(-9, 5.6), (-5, 8.0), (0, 9.4), (5, 8.0), (9, 6.0)],
         [(-9, 4.6), (-5, 2.8), (0, 2.0), (5, 2.8), (9, 4.2)], mat)
    deck(t, 3, (-4, 10), 2, 'dark_prismarine')
    doorway(t, 3, 4, 9)
    ramp(t, 10, 3, 'waxed_cut_copper_stairs')
    legs(t, [(-3, -1), (3, -1), (-2, 4), (2, 4), (0, -5)], 3, 'polished_deepslate_wall', 'polished_deepslate')
    t.set(0, 8, 0, 'lantern[hanging=true]')
    t.set(0, 10, 0, 'lightning_rod[facing=up]')
    t.set(0, 5, -9, 'sea_lantern')
    t.set(-2, 4, 0, 'barrel[facing=up]')
    t.save('ship_guild')


# ---------- spaceport pad ----------
# 55 x 55, floor at template y=2 (two foundation layers below). The script relies on:
#   centre column (27, 27), terminal lodestone at (27, 4, 23), arrival spot (27, 3, 27).
def spaceport():
    t = T()
    S, C = 55, 27
    for x in range(S):
        for z in range(S):
            dx, dz = x - C, z - C
            r = max(abs(dx), abs(dz))
            t.set(x, 0, z, 'stone_bricks')
            t.set(x, 1, z, 'stone_bricks')
            if r >= 26:
                st = 'deepslate_tiles'
            elif abs(dx) <= 2 or abs(dz) <= 2:
                st = 'polished_andesite'
            else:
                st = 'stone_bricks' if (x + z) % 9 else 'cracked_stone_bricks'
            d2 = dx * dx + dz * dz
            if 12 <= d2 <= 20:
                st = 'waxed_cut_copper'
            elif d2 < 3:
                st = 'chiseled_stone_bricks'
            if (abs(dx) == 25 and dz % 7 == 0) or (abs(dz) == 25 and dx % 7 == 0) or (r == 3 and abs(dx) == abs(dz)):
                st = 'sea_lantern'
            t.set(x, 2, z, st)
            for y in range(3, 16):
                t.set(x, y, z, 'air')
    # low perimeter wall with four gates
    for i in range(S):
        if abs(i - C) <= 3:
            continue
        for x, z in [(i, 0), (i, S - 1), (0, i), (S - 1, i)]:
            t.set(x, 3, z, 'stone_brick_wall')
            if i % 8 == 0:
                t.set(x, 4, z, 'lantern')
    # corner beacons
    for x, z in [(1, 1), (S - 2, 1), (1, S - 2), (S - 2, S - 2)]:
        t.fill(x, 3, z, x, 7, z, 'polished_deepslate_wall')
        t.set(x, 8, z, 'sea_lantern')
    # Guild booth north of the arrival spot
    zb = C - 4
    for x in (C - 3, C + 3):
        t.fill(x, 3, zb - 1, x, 6, zb - 1, 'waxed_copper_block')
    t.fill(C - 3, 7, zb - 1, C + 3, 7, zb, 'waxed_cut_copper_slab[type=bottom]')
    t.fill(C - 2, 3, zb - 1, C + 2, 6, zb - 1, 'orange_stained_glass_pane[east=true,west=true]')
    t.set(C, 3, zb, 'polished_deepslate')
    t.set(C, 4, zb, 'lodestone')
    for x in (C - 2, C + 2):
        t.set(x, 6, zb, 'lantern[hanging=true]')
    t.save('spaceport')


if __name__ == '__main__':
    for f in (spaceport, harkonnen, atreides, corrino, smugglers, guild):
        f()
