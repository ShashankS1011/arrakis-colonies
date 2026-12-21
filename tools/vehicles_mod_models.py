"""Original vehicle models of the dune_vehicles mod (single source for Java and previews).

Friendly coordinates, in pixels (16 = 1 block): r = right, u = up, f = forward, origin on the
ground under the middle of the vehicle. Rotations (radians) use Rz*Ry*Rx on (r, u, f), which is
numerically the same as the ModelPart xRot/yRot/zRot used by the game.
"""
import math

BONES = {}


class Model:
    def __init__(self):
        self.bones = []

    def bone(self, name, pivot=(0, 0, 0), rot=(0, 0, 0), parent=None):
        b = {'name': name, 'pivot': list(pivot), 'rot': list(rot), 'parent': parent, 'cubes': []}
        self.bones.append(b)
        return b


def cube(b, r0, r1, u0, u1, f0, f1, mat):
    b['cubes'].append({'min': [r0, u0, f0], 'size': [r1 - r0, u1 - u0, f1 - f0], 'mat': mat})


def wheel(m, name, parent, r, u, f, width, radius):
    """Rounded voxel wheel spinning around its own axle."""
    w = m.bone(name, (r, u, f), parent=parent)
    h = width / 2
    # three slices give a stepped, round-looking tyre
    cube(w, r - h, r + h, u - radius, u + radius, f - radius + 4, f + radius - 4, 'tire')
    cube(w, r - h + 0.2, r + h - 0.2, u - radius + 2, u + radius - 2, f - radius + 2, f + radius - 2, 'tire')
    cube(w, r - h + 0.4, r + h - 0.4, u - radius + 4, u + radius - 4, f - radius, f + radius, 'tire')
    cube(w, r - h - 1, r - h + 1, u - 2, u + 2, f - 2, f + 2, 'metal')
    cube(w, r + h - 1, r + h + 1, u - 2, u + 2, f - 2, f + 2, 'metal')


def sandbike():
    m = Model()
    body = m.bone('body')
    cube(body, -3, 3, 6, 11, -5, 6, 'engine')
    cube(body, -2, 2, 4, 6, -8, 8, 'dark')              # keel
    cube(body, -4, 4, 11, 14, -1, 7, 'hull')            # tank
    cube(body, -2, 2, 14, 15, 0, 5, 'accent')
    cube(body, -3, 3, 11, 12, -10, -1, 'seat')
    cube(body, -3, 3, 12, 15, -12, -10, 'seat')         # backrest
    cube(body, -3, 3, 8, 11, -12, -5, 'hull')
    cube(body, -4, 4, 13, 14, -18, -12, 'accent')       # rear fender
    cube(body, -5, -3, 7, 8, -13, -6, 'metal')          # swing arms
    cube(body, 3, 5, 7, 8, -13, -6, 'metal')
    cube(body, -8, -5, 8, 13, -13, -6, 'cloth')         # panniers
    cube(body, 5, 8, 8, 13, -13, -6, 'cloth')
    cube(body, -6, -4, 5, 7, -15, -3, 'metal')          # exhausts
    cube(body, 4, 6, 5, 7, -15, -3, 'metal')
    cube(body, -7, -3, 7, 8, -2, 8, 'accent')           # foot boards
    cube(body, 3, 7, 7, 8, -2, 8, 'accent')
    wheel(m, 'wheel_rear', None, 0, 7, -15, 6, 7)
    fork = m.bone('fork', (0, 15, 8))
    cube(fork, -5, -3, 7, 16, 11, 13, 'metal')
    cube(fork, 3, 5, 7, 16, 11, 13, 'metal')
    cube(fork, -4, 4, 14, 18, 7, 12, 'hull')            # nose cowl
    cube(fork, -2, 2, 15, 17, 12, 13, 'lamp')
    cube(fork, -3, 3, 18, 21, 9, 10, 'glass')           # wind screen
    cube(fork, -9, 9, 16, 17, 6, 8, 'dark')             # handlebar
    cube(fork, -10, -8, 15, 18, 6, 8, 'seat')
    cube(fork, 8, 10, 15, 18, 6, 8, 'seat')
    wheel(m, 'wheel_front', 'fork', 0, 7, 13, 4, 7)
    return m


def buggy():
    m = Model()
    body = m.bone('body')
    cube(body, -11, 11, 6, 9, -21, 21, 'dark')          # floor pan
    for side in (-1, 1):
        a, b = sorted((side * 11, side * 13))
        cube(body, a, b, 7, 14, -7, 7, 'hull')          # side pods
        a, b = sorted((side * 9, side * 11))
        cube(body, a, b, 9, 15, -14, 11, 'hull')
    cube(body, -10, 10, 9, 15, 11, 19, 'hull')          # engine hood
    cube(body, -7, 7, 15, 16, 12, 18, 'accent')
    cube(body, -8, 8, 9, 13, 19, 23, 'hull')            # nose
    cube(body, -5, 5, 10, 12, 23, 24, 'engine')         # intake grille
    for side in (-1, 1):
        a, b = sorted((side * 5, side * 8))
        cube(body, a, b, 10, 13, 23, 24, 'lamp')
    cube(body, -11, 11, 6, 9, 23, 25, 'metal')          # bumper
    cube(body, -9, 9, 9, 17, -23, -15, 'cloth')         # cargo chest
    cube(body, -10, 10, 17, 18, -23, -15, 'accent')
    for f in (1, -11):
        for side in (-1, 1):
            a, b = sorted((side * 2, side * 8))
            cube(body, a, b, 9, 11, f - 4, f + 3, 'seat')
            cube(body, a, b, 11, 20, f - 6, f - 4, 'seat')
    cube(body, -7, -3, 15, 16, 8, 9, 'dark')            # steering wheel
    cube(body, -6, -4, 11, 15, 9, 10, 'metal')
    for side in (-1, 1):
        a, b = sorted((side * 9, side * 11))
        cube(body, a, b, 15, 32, 10, 12, 'metal')       # front posts
        cube(body, a, b, 15, 32, -15, -13, 'metal')     # rear posts
        cube(body, a, b, 30, 32, -13, 10, 'metal')      # roof rails
    cube(body, -9, 9, 30, 32, 10, 12, 'metal')
    cube(body, -9, 9, 30, 32, -15, -13, 'metal')
    cube(body, -9, 9, 31, 32, -13, 10, 'cloth')         # sun canopy
    cube(body, -9, 9, 15, 16, 10, 12, 'metal')
    cube(body, -9, 9, 16, 22, 11, 12, 'glass')
    cube(body, 8, 9, 32, 42, -15, -14, 'dark')          # antenna
    cube(body, 7, 10, 42, 44, -16, -13, 'accent')
    for name, r, f in (('wheel_fl', -15, 15), ('wheel_fr', 15, 15), ('wheel_rl', -15, -15), ('wheel_rr', 15, -15)):
        wheel(m, name, None, r, 8, f, 7, 8)
        side = 1 if r > 0 else -1
        a, b = sorted((side * 11, side * 19))
        cube(body, a, b, 17, 18, f - 7, f + 7, 'accent')   # fender
        a, b = sorted((side * 9, side * 12))
        cube(body, a, b, 7, 9, f - 1, f + 1, 'metal')      # axle
        a, b = sorted((side * 11, side * 12))
        cube(body, a, b, 9, 17, f - 7, f - 6, 'metal')
    return m


# wing name, side, root (r, u, f), inner length, outer length, chord
WINGS = [('wing_fr', 1, (8, 24, -11), 26, 24, 12), ('wing_fl', -1, (-8, 24, -11), 26, 24, 12),
         ('wing_rr', 1, (8, 20, -20), 22, 20, 10), ('wing_rl', -1, (-8, 20, -20), 22, 20, 10)]


def ornithopter():
    m = Model()
    body = m.bone('body')
    cube(body, -9, 9, 8, 11, -13, 17, 'dark')           # belly
    for side in (-1, 1):
        a, b = sorted((side * 7, side * 9))
        cube(body, a, b, 11, 18, -13, 15, 'hull')       # cockpit walls
        cube(body, a, b, 18, 19, -13, 15, 'accent')
        cube(body, a, b, 19, 24, 9, 10, 'metal')        # screen posts
    cube(body, -7, 7, 11, 18, 15, 22, 'hull')
    cube(body, -5, 5, 9, 15, 22, 29, 'hull')
    cube(body, -3, 3, 10, 13, 29, 34, 'accent')         # snout
    cube(body, -4, -2, 13, 16, 24, 28, 'eye')           # insect eyes
    cube(body, 2, 4, 13, 16, 24, 28, 'eye')
    cube(body, -7, 7, 18, 25, 14, 15, 'glass')          # wind screen
    cube(body, -7, 7, 25, 26, 13, 15, 'metal')
    for f in (6, -7):
        cube(body, -4, 4, 11, 12, f - 3, f + 3, 'seat')
        cube(body, -4, 4, 12, 20, f - 5, f - 3, 'seat')
    cube(body, -8, 8, 9, 26, -23, -13, 'hull')          # wing root thorax
    cube(body, -5, 5, 26, 28, -22, -14, 'engine')
    cube(body, -9, -8, 13, 19, -22, -15, 'engine')
    cube(body, 8, 9, 13, 19, -22, -15, 'engine')
    cube(body, -6, 6, 11, 23, -33, -23, 'accent')       # segmented abdomen
    cube(body, -5, 5, 12, 22, -41, -33, 'hull')
    cube(body, -4, 4, 13, 21, -48, -41, 'accent')
    cube(body, -2, 2, 15, 19, -55, -48, 'hull')
    tail = m.bone('tail', (0, 17, -54))
    cube(tail, 0, 0, 17, 31, -66, -52, 'fin')
    cube(tail, -12, 12, 17, 17, -66, -52, 'fan')
    for name, side, f in (('leg_fr', 1, 12), ('leg_fl', -1, 12), ('leg_rr', 1, -18), ('leg_rl', -1, -18)):
        leg = m.bone(name, (side * 8, 11, f))
        a, b = sorted((side * 8, side * 14))
        cube(leg, a, b, 9, 11, f - 1, f + 1, 'metal')
        a, b = sorted((side * 12, side * 14))
        cube(leg, a, b, 1, 9, f - 1, f + 1, 'metal')
        cube(leg, a, b, 0, 1, f - 4, f + 4, 'dark')     # skid
    for name, side, (r, u, f), inner, outer, chord in WINGS:
        w = m.bone(name, (r, u, f))
        a, b = sorted((r, r + side * inner))
        cube(w, a, b, u - 1, u + 1, f - 1, f + 1, 'metal')
        mat = 'wing_r' if side > 0 else 'wing_l'
        cube(w, a, b, u, u, f - chord, f, mat)
        joint = r + side * inner
        tip = m.bone(name + '_tip', (joint, u, f), parent=name)
        cube(tip, joint - 2, joint + 2, u - 2, u + 2, f - 2, f + 2, 'engine')   # hinge
        a, b = sorted((joint, joint + side * outer))
        cube(tip, a, b, u, u + 1, f - 1, f, 'metal')
        cube(tip, a, b, u, u, f - chord + 1, f, 'tip_r' if side > 0 else 'tip_l')
    return m


def pose(name, flying, phase=0.0):
    """Wing and leg rotations, identical to VehicleRenderer.java."""
    rots = {}
    if name != 'ornithopter':
        return rots
    for wing, side, *_ in WINGS:
        rear = wing.startswith('wing_r')
        if flying:
            p = phase + (1.6 if rear else 0.0)
            rots[wing] = (0.0, side * (0.12 if not rear else 0.38), side * (0.12 + 0.42 * math.sin(p)))
            rots[wing + '_tip'] = (0.0, side * 0.08, side * 0.32 * math.sin(p - 0.9))
        else:
            rots[wing] = (0.0, side * (1.22 if not rear else 1.38), side * (0.20 if not rear else 0.06))
            rots[wing + '_tip'] = (0.0, side * 0.12, side * -0.04)
    return rots


MODELS = {'sandbike': sandbike, 'buggy': buggy, 'ornithopter': ornithopter}
