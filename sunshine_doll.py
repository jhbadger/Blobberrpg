"""The Sunshine Squad's paper doll: every piece in the wardrobe, cut to fit
blobber/doll.py's figure, and the looks a heroine can choose.

Each shape in SHAPES takes the figure and the piece's two colours, and
returns [(where, {(x, y): colour})]: where in ORDER the layer goes."""

from blobber import doll as D
from blobber.doll import Figure, box, ellipse, flare, legs, feet, mirror, \
    shade, blend
from blobber.gfx import rgb
from blobber.rules import ITEMS

import sunshine_rules as R

# from the back to the front
ORDER = ['behind', 'cape', 'hairback', 'skin', 'under', 'legs', 'boots',
         'suit', 'emblem', 'skirt', 'over', 'belt', 'gizmo', 'clasp',
         'gloves', 'face', 'mask', 'hairfront', 'hat', 'held']

EMBLEMS = {
    'star': '...#.../..###../#######/.#####./.##.##.',
    'bolt': '...##../..##.../.####../...##../..#....',
    'heart': '.##.##./#######/.#####./..###../...#...',
    'sun': '#..#..#/..###../#######/..###../#..#..#',
    'moon': '..###../.##..../.##..../.##..../..###..',
    'paw': '.#.#.#./......./..###../.#####./.##.##.',
    'cross': '..###../..###../#######/..###../..###..',
    'flower': '..#.#../.#####./..###../.#####./..#.#..',
    'orange': '....##./..###../.#####./.#####./..###..',
    'rose': '..##.../.####../.###.../..#.#../..##...',
}
SKINS = [('#f8dcc4', 'Porcelain'), ('#f0c8a8', 'Fair'), ('#dca880', 'Tan'),
         ('#c08858', 'Olive'), ('#98603c', 'Brown'), ('#6a4028', 'Deep'),
         ('#a8d890', 'Green'), ('#b0a8e8', 'Lilac')]
HAIRS = [('#22202a', 'Black'), ('#5a3420', 'Brown'), ('#8a3a1c', 'Auburn'),
         ('#d8602c', 'Ginger'), ('#f0cc60', 'Blonde'),
         ('#f4f0e0', 'Platinum'), ('#b0b0b8', 'Silver'),
         ('#4870e0', 'Blue'), ('#4ab050', 'Green'), ('#e868a8', 'Pink'),
         ('#7848b0', 'Violet')]
EYES = [('#6a3a22', 'Brown'), ('#3868d0', 'Blue'), ('#2a8a4a', 'Green'),
        ('#707888', 'Grey'), ('#c89020', 'Amber'), ('#8040c0', 'Violet')]
LOOKS = [
    ('build', 'Build', [('statuesque', 'Statuesque'), ('petite', 'Petite'),
                        ('athletic', 'Athletic'), ('curvy', 'Curvy'),
                        ('mighty', 'Mighty')]),
    ('skin', 'Skin', SKINS),
    ('hair', 'Hair', HAIRS),
    ('hairdo', 'Hairdo', [('long', 'Long'), ('bob', 'Bob'),
                          ('ponytail', 'Ponytail'), ('pixie', 'Pixie'),
                          ('curls', 'Curls'), ('bun', 'Bun'),
                          ('braids', 'Braids'), ('big', 'Big (1994)')]),
    ('eyes', 'Eyes', EYES),
    ('emblem', 'Emblem', [('none', 'None')] + [(k, k.capitalize())
                                               for k in EMBLEMS]),
]
DEFAULT = dict(build='statuesque', skin='#f0c8a8', hair='#5a3420',
               hairdo='long', eyes='#3868d0', emblem='star')

SHAPES = {}


def shape(fn):
    SHAPES[fn.__name__.strip('_')] = fn
    return fn


def fill(px, col):
    return {q: col for q in px}


def emblem(name, col, cy=29):
    rows = EMBLEMS.get(name)
    if not rows:
        return {}
    return {(17 + x - (0 if x < 4 else 0), cy - 2 + y): col
            for y, r in enumerate(rows.split('/'))
            for x, ch in enumerate(r) if ch == '#'}


def brief(f, y0=42, cut=46):
    """The bottom of a leotard, cut up towards the hips."""
    out = set()
    for y in range(y0, cut + 1):
        w = max(2, round(f.half(42) - (y - y0) * 1.6))
        out |= {(x, y) for x in range(20 - w, 20 + w)}
    return out


def scoop(px, deep=3, wide=3.5):
    return px - ellipse(20, 23, wide, deep)


# ------------------------------------------------------------------- suits

def _body(f, sleeves=None, neck=True):
    px = f.torso(23, 41) | brief(f)
    if neck:
        px = scoop(px)
    if sleeves:
        px |= f.arms(24, sleeves)
    return px


def _waist(f, col):
    return fill(f.torso(34, 34) | f.torso(35, 35), col)


@shape
def leotard(f, a, b):
    d = fill(_body(f), a)
    d.update(_waist(f, b))
    return [('suit', d)]


@shape
def longleo(f, a, b):
    d = fill(_body(f, 42), a)
    d.update(fill(f.torso(24, 25) - ellipse(20, 23, 3.5, 3), b))
    d.update(fill(f.arms(41, 42), b))
    return [('suit', d)]


@shape
def strapless(f, a, b):
    d = fill((f.torso(27, 41) | brief(f)) - ellipse(20, 26, 2, 2), a)
    for y in range(29, 42, 2):
        d[(19, y)] = d[(20, y)] = b
    d.update(fill(f.torso(27, 27) - box(18, 27, 21, 27), b))
    return [('suit', d)]


@shape
def twopiece(f, a, b):
    d = fill(scoop(f.torso(23, 31)), a)
    d.update(fill(f.torso(31, 31), b))
    low = f.torso(38, 44) | legs(45, 47)
    d.update(fill(low, a))
    d.update(fill(f.torso(38, 38), b))
    return [('suit', d)]


@shape
def bodysuit(f, a, b):
    low = fill(f.torso(43, 44) | legs(45, 67), a)
    d = fill(f.torso(23, 44) | f.arms(24, 43), a)
    d.update({(x, y): b for (x, y) in f.torso(23, 44)
              if abs(x - 19.5) > f.half(y) - 2.2 and y > 26})
    low.update({(x, y): b for (x, y) in legs(45, 67)
                if (x, y) not in legs(45, 67, -1) and
                abs(x - 19.5) > 4})
    return [('legs', low), ('suit', d)]


@shape
def tunic(f, a, b):
    d = fill(scoop(f.torso(23, 44)) | f.arms(24, 27), a)
    for x in range(14, 27):
        d[(x, 24 + (x - 14) // 2)] = b
    sk = fill(flare(38, 49, 7, 10), a)
    sk.update(fill(flare(49, 49, 10, 10), b))
    d.update(_waist(f, b))
    return [('suit', d), ('skirt', sk)]


@shape
def jumpsuit(f, a, b):
    d = fill(f.torso(23, 44, 1) | f.arms(24, 42), a)
    low = fill(f.torso(43, 44) | legs(45, 66, 1), a)
    for y in range(24, 44):
        d[(19, y)] = b
    d.update(fill(box(23, 28, 26, 28) | box(13, 40, 16, 40) |
                  box(23, 40, 26, 40), b))
    d.update(_waist(f, b))
    return [('legs', low), ('suit', d)]


@shape
def uniform(f, a, b):
    d = fill(scoop(f.torso(23, 44), 4, 2.5) | f.arms(24, 29), a)
    sk = fill(flare(37, 51, 7, 10), a)
    for px in (d, sk):
        for (x, y) in list(px):
            if abs(x - 19.5) > 3.6 and x % 2 == 0:
                px[(x, y)] = blend(b, a, 0.25)
    for y in range(36, 50):             # the apron
        for x in range(16, 24):
            sk[(x, y)] = a
    d.update(fill(f.arms(29, 29), b))
    d.update(_waist(f, b))
    return [('suit', d), ('skirt', sk)]


@shape
def robe(f, a, b):
    d = fill(scoop(f.torso(23, 44, 1), 5, 2.5), a)
    sk = fill(flare(36, 65, 7, 11), a)
    for y in range(37, 66):
        for x in (19, 20):
            sk[(x, y)] = b
    sk.update(fill(flare(65, 65, 11, 11), b))
    arm = f.arms(24, 34) | f.arms(35, 41, 1)
    d.update(fill(arm, a))
    d.update(fill(f.arms(41, 41, 1), b))
    d.update(_waist(f, b))
    return [('suit', d), ('skirt', sk)]


@shape
def scale(f, a, b):
    d = fill(_body(f) | f.arms(24, 27, 1), a)
    for (x, y) in list(d):
        if (x + (y // 2) * 2) % 4 == 0 and y % 2:
            d[(x, y)] = shade(a, 0.7)
        elif (x + (y // 2) * 2) % 4 == 2 and y % 2 == 0:
            d[(x, y)] = blend(a, '#ffffff', 0.35)
    d.update(_waist(f, b))
    return [('suit', d)]


@shape
def kevlar(f, a, b):
    d = fill(f.torso(23, 44) | f.arms(24, 43), b)
    low = fill(f.torso(43, 44) | legs(), b)
    d.update(fill(f.torso(25, 32, 0) - box(19, 25, 20, 32), a))
    for y in (34, 37, 40):
        d.update(fill(f.torso(y, y + 1) - box(19, y, 20, y + 1), a))
    d.update(fill(f.arms(24, 28, 1), a))
    low.update(fill(legs(47, 53), a))
    return [('legs', low), ('suit', d)]


@shape
def armour(f, a, b):
    d = fill(f.torso(23, 44, 1), a)
    d.update(fill(f.arms(29, 38), b))
    d.update(fill(f.arms(36, 45, 1), a))
    pads = mirror(ellipse(20 - f.half(25) - 1.5, 26, 4, 3.6))
    d.update(fill(pads, a))
    d.update(fill(f.torso(33, 36, 1), b))
    d.update(fill(ellipse(20, 29, 2.6, 2.6), '#c0f8ff'))
    low = fill(legs(45, 67), b)
    low.update(fill(legs(57, 67, 1), a))
    low.update(fill(legs(46, 52, 1), a))
    shoe = fill(box(14, 66, 18, 69) | box(21, 66, 25, 69), a)
    return [('legs', low), ('suit', d), ('under', shoe)]


@shape
def trench(f, a, b):
    d = fill(f.torso(23, 44, 1) | f.arms(24, 43, 0), a)
    sk = fill(flare(37, 58, 8, 10), a)
    for y in range(24, 58):
        (d if y < 37 else sk)[(20, y)] = shade(a, 0.65)
    for k in range(5):
        for x in (17 - k // 2, 22 + k // 2):
            d[(x, 24 + k)] = d[(x + 1, 24 + k)] = shade(a, 0.8)
    for y in (29, 33, 40, 45):
        (d if y < 37 else sk)[(17, y)] = b
        (d if y < 37 else sk)[(23, y)] = b
    d.update(fill(f.torso(34, 35, 1), b))
    return [('suit', d), ('skirt', sk)]


@shape
def sundress(f, a, b):
    d = fill(f.torso(27, 38), a)
    d.update(fill(box(15, 24, 16, 27) | box(23, 24, 24, 27), a))
    sk = fill(flare(36, 53, 6, 12), a)
    for (x, y) in list(sk):
        if (x * 3 + y * 5) % 17 == 0:
            sk[(x, y)] = b
    sk.update(fill(flare(53, 53, 12, 12), b))
    d.update(_waist(f, b))
    return [('suit', d), ('skirt', sk)]


@shape
def gown(f, a, b):
    d = fill(f.torso(26, 40) - ellipse(20, 25, 2.5, 3), a)
    sk = set()
    for y in range(37, 69):
        w = f.half(min(44, y)) if y < 52 else 6 + (y - 52) // 2
        sk |= {(x, y) for x in range(20 - w, 20 + w)}
    sk = fill(sk, a)
    for y in range(50, 68):             # the slit
        sk.pop((23, y), None)
        if y > 56:
            sk.pop((24, y), None)
    for (x, y) in list(d):
        if (x + y) % 5 == 0:
            d[(x, y)] = b
    return [('suit', d), ('skirt', sk)]


@shape
def business(f, a, b):
    d = fill(f.torso(23, 41, 1) | f.arms(24, 43), a)
    d.update(fill(mirror(box(20 - f.half(25) - 3, 23, 20 - f.half(25) + 1,
                             25)), a))
    for k in range(8):                  # the blouse
        for x in range(17 + k // 2, 23 - k // 2):
            d[(x, 23 + k)] = b
    d[(20, 34)] = d[(20, 37)] = b
    sk = fill(flare(41, 53, 8, 7), shade(a, 0.9))
    return [('suit', d), ('skirt', sk)]


@shape
def tee(f, a, b):
    d = fill(scoop(f.torso(23, 41), 2) | f.arms(24, 30, 0), a)
    low = fill(f.torso(41, 44) |
               (legs(45, 51, 1) - box(19, 46, 20, 51)), b)
    return [('legs', low), ('suit', d)]


# -------------------------------------------------------------------- legs

@shape
def tights(f, a, b):
    return [('legs', fill(legs() | feet() | f.torso(42, 44), a))]


leggings = SHAPES['leggings'] = SHAPES['tights']


@shape
def fishnets(f, a, b):
    d = {}
    for (x, y) in legs() | f.torso(42, 44):
        if (x + y) % 3 == 0 or (x - y) % 3 == 0:
            d[(x, y)] = a
    return [('legs', d)]


@shape
def stripes(f, a, b):
    return [('legs', {(x, y): a if (y // 3) % 2 else b
                      for (x, y) in legs(48) | feet()})]


@shape
def trousers(f, a, b):
    d = fill(f.torso(39, 44) | legs(45, 67, 1), a)
    for y in range(46, 67):
        d[(17, y)] = d[(22, y)] = shade(a, 1.2)
    return [('legs', d)]


@shape
def skirt(f, a, b):
    d = fill(flare(37, 48, 7, 11), a)
    d.update(fill(flare(47, 48, 11, 11), b))
    return [('skirt', d)]


@shape
def pleats(f, a, b):
    d = {}
    for (x, y) in flare(38, 50, 7, 10):
        if y < 48 or x % 4 != 1:
            d[(x, y)] = shade(a, 0.7) if x % 4 == 1 else a
    for x in range(11, 30, 4):
        d[(x, 46)] = d[(x + 1, 46)] = b
    d.update(fill(flare(38, 39, 7, 7), b))
    return [('skirt', d)]


@shape
def tiger(f, a, b):
    d = fill(legs() | feet() | f.torso(42, 44), a)
    for (x, y) in list(d):
        if (y + abs(x - 20) // 2) % 5 == 0 and (x * 7 + y) % 4:
            d[(x, y)] = b
    return [('legs', d)]


@shape
def vines(f, a, b):
    d = {}
    for (x, y) in legs(47):
        k = (y + (x if x < 20 else -x)) % 7
        if k == 0:
            d[(x, y)] = shade(a, 0.7)
        elif k == 1 and (x + y) % 2:
            d[(x, y)] = blend(a, '#e0ff80', 0.3)
    return [('legs', d)]


@shape
def plated(f, a, b):
    d = fill(legs() | f.torso(42, 44), shade(a, 0.6))
    d.update(fill(legs(46, 53), a))
    d.update(fill(legs(58, 66), a))
    d.update(fill(mirror(ellipse(17, 56, 3, 2.4)), b))
    return [('legs', d)]


# ------------------------------------------------------------------- boots

def _shoe(grow=0):
    return box(15 - grow, 67, 18, 69) | box(21, 67, 24 + grow, 69)


@shape
def pumps(f, a, b):
    return [('boots', fill(box(15, 68, 18, 69) | box(21, 68, 24, 69), a))]


def _boot(top, grow=0):
    def fn(f, a, b):
        d = fill(legs(top, 67, grow) | _shoe(1), a)
        d.update(fill(legs(top, top + 1, grow), b))
        return [('boots', d)]
    return fn


SHAPES['ankle'] = _boot(62)
SHAPES['thigh'] = _boot(49)


@shape
def knee(f, a, b):
    d = fill(legs(56, 67) | _shoe(1), a)
    d.update(fill(legs(56, 57), b))
    d.update({(x, y): b for y in range(57, 68) for x in (17, 22)})
    return [('boots', d)]


@shape
def combat(f, a, b):
    d = fill(legs(59, 67, 1) | _shoe(1), a)
    d.update({(x, y): b for y in range(60, 67, 2) for x in (17, 18, 21, 22)})
    d.update(fill(box(14, 69, 18, 69) | box(21, 69, 25, 69), b))
    return [('boots', d)]


@shape
def sandals(f, a, b):
    d = fill(box(15, 69, 18, 69) | box(21, 69, 24, 69), a)
    for (x, y) in legs(57):
        if (x + y) % 5 == 0 or (x - y) % 5 == 0:
            d[(x, y)] = a
    return [('boots', d)]


@shape
def sneakers(f, a, b):
    d = fill(box(14, 66, 18, 69) | box(21, 66, 25, 69), a)
    d.update(fill(mirror(box(15, 67, 17, 67)), b))
    d.update(fill(legs(63, 65), '#f4f0e8'))
    return [('boots', d)]


@shape
def skates(f, a, b):
    d = fill(legs(60, 67, 0) | box(14, 66, 18, 68) | box(21, 66, 25, 68), a)
    d.update(fill(mirror(box(14, 69, 15, 70) | box(17, 69, 18, 70)),
                  b))
    d.update(fill(legs(60, 61), b))
    return [('boots', d)]


@shape
def jet(f, a, b):
    d = fill(legs(58, 67, 1) | _shoe(1), a)
    d.update(fill(legs(58, 59, 1), b))
    d.update(fill(mirror(box(12, 60, 13, 65)), b))
    fire = fill(mirror(box(12, 66, 13, 68)), '#ffb030')
    fire.update(fill(mirror(box(12, 69, 12, 70)), '#ffe890'))
    return [('boots', d), ('behind', fire)]


# ------------------------------------------------------------------ gloves

def _glove(y0, flared=0):
    def fn(f, a, b):
        d = fill(f.arms(y0, 45), a)
        if flared:
            d.update(fill(f.arms(y0, y0 + 2, flared), b))
        return [('gloves', d)]
    return fn


SHAPES['short'] = _glove(41)            # (a glove, or a cape: see below)
SHAPES['longglove'] = _glove(32)
SHAPES['gauntlets'] = _glove(36, 1)


@shape
def claws(f, a, b):
    d = fill(f.arms(39, 45), a)
    for side in (-1, 1):
        xs = sorted({x for x, y in f.arm(side, 45, 45)})
        for x in xs[::2] if len(xs) > 2 else xs:
            d[(x, 46)] = d[(x, 47)] = b
    d.update(fill(f.arms(39, 39, 1), b))
    return [('gloves', d)]


@shape
def bracelets(f, a, b):
    d = fill(f.arms(37, 41, 0), a)
    d.update(fill(f.arms(39, 39, 0), blend(a, '#ffffff', 0.5)))
    return [('gloves', d)]


@shape
def fists(f, a, b):
    d = fill(f.arms(37, 46, 1), a)
    d.update(fill(f.arms(38, 39, 1), b))
    return [('gloves', d)]


# ------------------------------------------------------------------- capes

def _clasp(f, b):
    return fill(mirror(box(20 - f.half(25) - 1, 23, 20 - f.half(25) + 2,
                           24)), b)


def _cape(y1, w1, trim=None):
    def fn(f, a, b):
        d = fill(flare(23, y1, f.half(25) + 1, w1), a)
        for (x, y) in list(d):
            if (x + (y // 9)) % 5 == 0 and y > 30:
                d[(x, y)] = shade(a, 0.82)
        if trim:
            d.update({(x, y): b for (x, y) in d
                      if (x, y + 2) not in d or (x - 1, y) not in d or
                      (x + 1, y) not in d})
        return [('cape', d), ('clasp', _clasp(f, a))]
    return fn


SHAPES['shortcape'] = _cape(50, 15)
SHAPES['long'] = _cape(66, 17, True)


@shape
def flag(f, a, b):
    out = _cape(58, 16)(f, a, b)
    d = out[0][1]
    for (x, y) in list(d):
        if y > 38:
            d[(x, y)] = '#c83048' if (x // 3) % 2 else b
        elif (x % 4, y % 4) in ((1, 1), (3, 3)):
            d[(x, y)] = b
    return out


@shape
def scarf(f, a, b):
    d = fill(box(15, 21, 24, 24), a)
    tail = fill({(x, y) for x in range(24, 38)
                 for y in range(22 + (x - 24) // 3, 26 + (x - 24) // 3)}, a)
    return [('clasp', d), ('cape', tail)]


@shape
def leaf(f, a, b):
    d = {}
    for (x, y) in flare(23, 54, f.half(25) + 1, 15):
        if y < 50 or (x // 3) % 2:
            d[(x, y)] = a if (x * 2 + y) % 7 else shade(a, 0.65)
    return [('cape', d), ('clasp', fill(
        {(x, y) for (x, y) in f.torso(23, 26, 1) if (x + y) % 3}, a))]


@shape
def coat(f, a, b):
    d = fill(flare(30, 56, f.half(25) + 1, 11), a)
    o = fill(f.arms(24, 43), a)
    o.update(fill({(x, y) for (x, y) in f.torso(23, 44, 1)
                   if abs(x - 19.5) > f.half(y) - 2.5}, a))
    o.update(fill(mirror({(x, y) for y in range(45, 56)
                          for x in range(20 - 9 - (y - 45) // 6, 14)}), a))
    return [('cape', d), ('over', o)]


@shape
def wings(f, a, b):
    d = {}
    for k in range(13):
        x = 12 - k
        top = 22 - (k if k < 7 else 13 - k) * 1.2
        for y in range(int(top), int(top) + 26 - abs(k - 5)):
            d[(x, y)] = a if (y + k * 2) % 6 else shade(a, 0.75)
        d[(x, int(top))] = b
    d.update({(39 - x, y): c for (x, y), c in list(d.items())})
    return [('behind', d)]


@shape
def jetpack(f, a, b):
    d = fill(mirror(box(8, 22, 12, 44) | box(9, 20, 11, 21)), a)
    d.update(fill(mirror(box(8, 30, 12, 31) | box(8, 44, 12, 45)), b))
    d.update(fill(mirror(box(9, 46, 11, 49)), '#ffb030'))
    d.update(fill(mirror(box(10, 50, 10, 52)), '#ffe890'))
    strap = fill(mirror(box(14, 24, 15, 33)), shade(a, 0.6))
    return [('behind', d), ('clasp', strap)]


# ------------------------------------------------------------------- masks

@shape
def domino(f, a, b):
    d = fill(ellipse(16.9, 13, 3.4, 2.5) | ellipse(23.1, 13, 3.4, 2.5) |
             box(18, 12, 21, 13), a)
    d = {q: c for q, c in d.items() if 13 <= q[0] <= 26}
    for x in (16, 17, 22, 23):
        for y in (12, 13, 14):
            d.pop((x, y), None)
    return [('mask', d)]


@shape
def cowl(f, a, b):
    d = ellipse(20, 11, 7.6, 8.6) | box(13, 12, 26, 18)
    d -= ellipse(20, 17.5, 4.5, 3)
    d = fill(d, a)
    for ex in (16, 22):
        for x in (ex, ex + 1):
            for y in (12, 13, 14):
                d.pop((x, y), None)
    d.update(fill(box(19, 4, 20, 9), b))
    return [('hat', d)]


@shape
def catears(f, a, b):
    d = domino(f, a, b)[0][1]
    ears = {(x, y) for y in range(-1, 6) for x in range(12, 18)
            if abs(x - 14) <= (y + 1) // 2}
    d2 = fill(mirror(ears), a)
    d2.update(fill(mirror(box(14, 2, 14, 4)), b))
    return [('mask', d), ('hat', d2)]


@shape
def tiara(f, a, b):
    d = fill(box(13, 7, 26, 8) | box(17, 5, 22, 7) | box(19, 3, 20, 5), a)
    d[(19, 6)] = d[(20, 6)] = b
    return [('hat', d)]


@shape
def visor(f, a, b):
    d = fill(box(13, 11, 26, 14), a)
    d.update(fill(box(14, 12, 18, 12), blend(a, '#ffffff', 0.6)))
    return [('mask', d)]


@shape
def tophat(f, a, b):
    d = fill(box(14, -6, 25, 3) | box(10, 4, 29, 5), a)
    d.update(fill(box(14, 1, 25, 3), b))
    return [('hat', {(x, y + 1): c for (x, y), c in d.items()})]


@shape
def witch(f, a, b):
    d = fill(box(9, 5, 30, 6), a)
    for y in range(-7, 5):
        w = 1 + (y + 7) // 2
        d.update(fill(box(20 - w + (1 if y < -2 else 0), y, 19 + w, y), a))
    d.update(fill(box(14, 3, 25, 4), b))
    return [('hat', d)]


@shape
def nursecap(f, a, b):
    d = fill(box(14, 1, 25, 5) | box(13, 2, 26, 4), a)
    d.update(fill(box(19, 1, 20, 4) | box(18, 2, 21, 3), b))
    return [('hat', d)]


@shape
def helmet(f, a, b):
    d = fill((ellipse(20, 10, 9, 9.5) | box(11, 10, 28, 17)) -
             box(14, 10, 25, 19), a)
    d.update(fill(box(19, 1, 20, 9), b))
    d.update(fill(box(14, 9, 25, 10), '#70c8e0'))
    return [('hat', d)]


@shape
def wreath(f, a, b):
    d = {}
    for x in range(11, 29):
        y = 6 - (2 if 15 <= x <= 24 else 1 if 13 <= x <= 26 else 0)
        for k in range(3):
            if (x + k) % 3:
                d[(x, y + k)] = a if (x + k) % 2 else shade(a, 0.75)
    for x in (13, 19, 25):
        d.update(fill(box(x, 4, x + 1, 5), b))
    return [('hat', d)]


@shape
def sunhat(f, a, b):
    d = fill(ellipse(20, 6, 14, 2.6) | ellipse(20, 3, 7.5, 5), a)
    d.update(fill(box(13, 3, 26, 4), b))
    return [('hat', d)]


@shape
def shades(f, a, b):
    d = fill(box(14, 12, 18, 14) | box(21, 12, 25, 14) | box(13, 12, 26, 12),
             a)
    d[(15, 13)] = d[(22, 13)] = '#707888'
    return [('mask', d)]


# ------------------------------------------------------------------- belts

@shape
def sash(f, a, b):
    d = fill(f.torso(36, 38, 1), a)
    d.update(fill(box(25, 38, 27, 50), a))
    return [('belt', d)]


@shape
def buckle(f, a, b):
    d = fill(f.torso(36, 38, 1), b)
    d.update(fill(ellipse(20, 37.5, 3.4, 2.6), a))
    return [('belt', d)]


@shape
def tail(f, a, b):
    d = fill(f.torso(37, 38, 1), a)
    t = set()
    pts = [(27, 42), (30, 45), (33, 46), (35, 43), (36, 38), (35, 33),
           (36, 29)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for k in range(6):
            t |= ellipse(x0 + (x1 - x0) * k / 5 + 0.5,
                         y0 + (y1 - y0) * k / 5 + 0.5, 1.5, 1.5)
    t = fill(t, a)
    t.update({q: b for q in t if q[1] < 32})
    return [('belt', d), ('behind', t)]


@shape
def utility(f, a, b):
    d = fill(f.torso(37, 39, 1), a)
    for x in (12, 15, 23, 26):
        d.update(fill(box(x, 38, x + 1, 41), shade(a, 1.25)))
        d[(x, 38)] = b
    d.update(fill(box(18, 37, 21, 39), b))
    return [('belt', d)]


@shape
def chain(f, a, b):
    d = {}
    for (x, y) in f.torso(36, 37, 1):
        if (x + y) % 2:
            d[(x, y)] = a
    for x in range(14, 26):
        y = 41 - abs(x - 20) // 2
        if x % 2:
            d[(x, y)] = a
    return [('belt', d)]


# ---------------------------------------------------------- things in hand
#
# In the hand on the right of the picture, round x 31, row 44.

@shape
def staff(f, a, b):
    d = fill(box(32, 12, 33, 69), a)
    d.update(fill(ellipse(33, 10, 2.6, 2.6), b))
    return [('held', d)]


@shape
def orbstaff(f, a, b):
    d = fill(box(32, 16, 33, 69), a)
    d.update(fill(ellipse(33, 12, 4, 4), b))
    d.update(fill(box(31, 10, 32, 11), blend(b, '#ffffff', 0.7)))
    return [('held', d)]


@shape
def raygun(f, a, b):
    d = fill(box(29, 46, 36, 48) | box(29, 48, 31, 51), a)
    d.update(fill(box(34, 45, 34, 49) | box(37, 47, 38, 47), b))
    return [('held', d)]


@shape
def shield(f, a, b):
    d = fill(ellipse(31, 38, 8, 8), a)
    d.update(fill(ellipse(31, 38, 6, 6), b))
    d.update(fill(ellipse(31, 38, 4, 4), a))
    d.update(fill(ellipse(31, 38, 1.6, 1.6), b))
    return [('held', d)]


@shape
def lasso(f, a, b):
    d = fill(ellipse(33, 49, 5, 7) - ellipse(33, 49, 3.6, 5.4), a)
    d.update(fill(ellipse(34, 48, 4, 6) - ellipse(34, 48, 2.8, 4.6), a))
    return [('held', d)]


@shape
def wrench(f, a, b):
    d = fill(box(32, 34, 33, 58), a)
    d.update(fill(box(30, 28, 35, 34) - box(32, 28, 33, 31), a))
    d.update(fill(box(32, 48, 33, 56), b))
    return [('held', d)]


@shape
def megaphone(f, a, b):
    d = {}
    for k in range(9):
        d.update(fill(box(29 + k, 45 - k // 2, 29 + k, 47 + k // 2), a))
    d.update(fill(box(37, 41, 38, 51), b))
    return [('held', d)]


@shape
def umbrella(f, a, b):
    d = fill(box(32, 46, 33, 66), a)
    for y in range(46, 64):
        w = 1 + (64 - y) // 7
        d.update(fill(box(33 - w, y, 32 + w, y), a))
    d.update(fill(box(32, 38, 33, 45) | box(34, 38, 35, 39), b))
    return [('held', d)]


@shape
def syringe(f, a, b):
    d = fill(box(31, 34, 35, 54), a)
    d.update(fill(box(32, 40, 34, 53), b))
    d.update(fill(box(30, 54, 36, 55) | box(33, 56, 33, 60) |
                  box(31, 61, 35, 61), shade(a, 0.7)))
    d.update(fill(box(33, 24, 33, 33), '#e8f0f8'))
    return [('held', d)]


@shape
def hydrant(f, a, b):
    d = fill(box(29, 48, 37, 66) | ellipse(33, 47, 4, 3) |
             box(28, 52, 38, 55) | box(28, 67, 38, 69), a)
    d.update(fill(box(30, 49, 36, 49) | ellipse(33, 54, 1.6, 1.6), b))
    return [('held', d)]


# ------------------------------------------------------------------ gizmos

@shape
def watch(f, a, b):
    d = fill(f.arm(-1, 41, 42), a)
    return [('gizmo', d)]


@shape
def pendant(f, a, b):
    d = {(16 + k // 2, 23 + k // 2): '#e0c060' for k in range(5)}
    d.update({(39 - x, y): c for (x, y), c in list(d.items())})
    d.update(fill(box(19, 26, 20, 27), a))
    return [('gizmo', d)]


@shape
def goggles(f, a, b):
    d = fill(box(13, 6, 26, 7), '#3a3440')
    d.update(fill(ellipse(17, 7, 2.6, 2.2) | ellipse(23, 7, 2.6, 2.2), a))
    return [('hat', d)]


@shape
def bag(f, a, b):
    d = {}
    for y in range(24, 43):
        x = 25 - (y - 24) // 2
        d[(x, y)] = d[(x + 1, y)] = shade(a, 0.7)
    d.update(fill(box(9, 42, 16, 49), a))
    d.update(fill(box(12, 43, 13, 48) | box(10, 45, 15, 46), b))
    return [('held', d)]


@shape
def pack(f, a, b):
    d = fill(mirror(box(9, 25, 12, 38)), a)
    d.update(fill(mirror(box(9, 30, 12, 31)), b))
    return [('behind', d)]


@shape
def camera(f, a, b):
    d = {(15 + k // 3, 24 + k): shade(a, 1.3) for k in range(7)}
    d.update({(39 - x, y): c for (x, y), c in list(d.items())})
    d.update(fill(box(16, 30, 23, 34), a))
    d.update(fill(ellipse(20, 32.5, 1.8, 1.8), b))
    return [('gizmo', d)]


# shapes whose names the gloves and the capes both want
BY_KIND = {('gloves', 'long'): 'longglove', ('cape', 'short'): 'shortcape'}
# where a piece lies if its shape doesn't say otherwise: hair goes over
# a mask, and a closed helmet or cowl over the hair
HIDES_HAIR = {'cowl', 'helmet'}


def rip(px, where):
    """A piece after a hard day: a ragged hem if it hangs, and rips, dents
    or cracks where it doesn't."""
    if not px:
        return px
    px = dict(px)
    low = max(y for _, y in px)
    top = min(y for _, y in px)
    if where in ('cape', 'skirt') and low - top > 8:
        deep = min(12, (low - top) // 3)
        for (x, y) in list(px):
            cut = (x * 7 + x // 3 * 5) % deep
            if x % 4 < 2 and y > low - cut or y > low - cut // 3:
                del px[(x, y)]
    spots = sorted(px, key=lambda p: ((p[0] * 31 + p[1] * 17) % 97, p))
    for x, y in spots[:max(1, min(4, len(px) // 60))]:
        for k in range(6):
            at = (x + k // 2 * (1 if x < 20 else -1) + k % 2, y + k)
            if at in px:
                px[at] = shade(px[at], 0.4)
                side = (at[0] + 1, at[1])
                if side in px and k % 2:
                    px[side] = blend(px[side], '#ffffff', 0.3)
    return px


def layers(look, pieces, height=D.DH):
    """The doll's layers: pieces is [(kind, shape, colours)]."""
    look = dict(DEFAULT, **(look or {}))
    fig = Figure(look['build'])
    stack = {k: [] for k in ORDER}
    for name, px in D.figure_layers(look, fig):
        stack[name].append((name, px))
    suited = False
    shapes = {s.rstrip('~') for _, s, _ in pieces}
    for kind, shp, cols in pieces:
        torn, shp = shp.endswith('~'), shp.rstrip('~')
        fn = SHAPES[BY_KIND.get((kind, shp), shp)]
        a = cols[0] if cols else '#f4f0e8'
        b = cols[1] if len(cols) > 1 else a
        for where, px in fn(fig, a, b):
            stack[where].append((kind, rip(px, where) if torn else px))
        if kind == 'suit':
            suited = True
            if look.get('emblem', 'none') != 'none' and \
                    not look.get('man') and shp not in (
                        'trench', 'business', 'gown', 'sundress', 'robe',
                        'strapless', 'armour'):
                stack['emblem'].append(
                    ('face', emblem(look['emblem'], b if D.blend(a, b, 0.5)
                                    != a else '#f4f0e8')))
    if not suited:
        # there's always something underneath
        tee_ = scoop(fig.torso(25, 37), 4)
        stack['under'].append(('suit', fill(tee_, '#f4f0e8')))
        stack['under'].append(('suit', fill(fig.torso(39, 44) |
                                            legs(45, 48), '#d8d4e0')))
    if shapes & HIDES_HAIR:
        stack['hairfront'] = []
    return [(n, px) for k in ORDER for n, px in stack[k]], look


ROOM = 8            # rows over the doll's head, for hats and big hair
_seen = {}


def rows(look, pieces):
    """The doll composed, with ROOM rows of space over her head."""
    key = repr((sorted((look or {}).items()), pieces))
    if key not in _seen:
        if len(_seen) > 60:
            _seen.clear()
        ls, look = layers(look, pieces)
        ls = [(n, {(x, y + ROOM): c for (x, y), c in px.items()})
              for n, px in ls]
        _seen[key] = D.compose(ls, D.DH + ROOM, skin=look['skin'],
                               plain=D.PLAIN)
    return _seen[key]


def pieces_of(c):
    return [(ITEMS[i]['kind'], ITEMS[i]['shape'],
             list(R.colours_of(c, i))) for s in R.rules.SLOTS
            for i in [c.equip.get(s)] if i]


LACQUER = '#f8ecdc'


def waxen(look, t=1.0):
    """Someone turning into a shop-window mannequin: t from 0 to 1."""
    look = dict(DEFAULT, **(look or {}))
    look.update(skin=blend(look['skin'], LACQUER, 0.55 * t),
                hair=blend(look['hair'], LACQUER, 0.12 * t),
                eyes=blend(look['eyes'], '#90a0b0', 0.8 * t),
                lips=blend(look.get('lips', '#d0506a'), '#e03858', t))
    return look


def look_of(c):
    """Her looks, and how far she has stiffened (see sunshine2_rules)."""
    if c.status == 'stoned':
        return waxen(c.look)
    n = c.extra.get('stiff', 0)
    return waxen(c.look, n / 3) if n else c.look


_images = {}


def doll(c):
    """A heroine as she is now, three times life size."""
    r = rows(look_of(c), pieces_of(c))
    key = id(r)
    if key not in _images or _images[key][0] is not r:
        if len(_images) > 12:
            _images.clear()
        _images[key] = (r, D.image(r[3:], 3) if not any(
            any(row) for row in r[:3]) else D.image(r[:-1], 3))
    return _images[key][1]


def backdrop(s, x, y, w, h):
    """A comic-book page: a sky of dots over a checkered floor."""
    s.rect(x, y, w, h, rgb('#58b8d8'))
    for j, yy in enumerate(range(y + 2, y + h - 34, 5)):
        for xx in range(x + (2 if j % 2 else 5), x + w - 2, 6):
            t = (yy - y) / h
            n = 1 if t < 0.35 else 2 if t < 0.65 else 3
            s.rect(xx, yy, n, n, rgb('#f8e8a0' if t > 0.4 else '#88d4e8'))
    s.rect(x, y + h - 34, w, 34, rgb('#e88a98'))
    for yy in range(y + h - 32, y + h, 4):
        s.rect(x, yy, w, 1, rgb('#f4b0b4'))
    s.rect(x, y + h - 35, w, 2, rgb('#2a1e2e'))


WARDROBE = dict(
    slots=[('suit', 'Suit'), ('legs', 'Legs'), ('boots', 'Boots'),
           ('gloves', 'Gloves'), ('cape', 'Back'), ('mask', 'Head'),
           ('belt', 'Belt'), ('weapon', 'In hand'), ('gizmo', 'Gizmo')],
    doll=doll, backdrop=backdrop, dyes=R.DYES, looks=LOOKS,
    describe=R.describe, stand_in=R.other_form)


def info(g, c):
    score, notes = R.style(c)
    d, plus = R.punch_dice(c)
    return [('Style', str(score)), ('The Whip', str(R.whip_bonus(c, g))),
            ('Punch', R.dice(d, plus)),
            ('Off every blow', '%d points' % R.inv(c)),
            ('Hittability', str(R.hittability(c)))] + \
        [(n, None) for n in notes]


def problem(c):
    wp = R.weapon(c)
    if wp and wp.get('muscles', 0) > c.st:
        return '%s cannot lift the %s: it takes MUSCLES of %d.' % (
            c.name, wp['name'], wp['muscles'])
    if not c.equip.get('suit'):
        return 'Not without a suit! This is a family beach.'
    return None


WARDROBE.update(info=info, problem=problem)
