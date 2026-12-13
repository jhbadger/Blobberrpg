"""Window Dressing's pictures: the new clothes, the women the Mannequin
Maniac has put in shop windows (before and after), his staff, and the shops
themselves.  Drawn like the first issue's (sunshine_art.py)."""

import random

from blobber import doll as D
from blobber import textures as tx
from blobber.art import picture, eye
from blobber.gfx import rgb, scale
from blobber.textures import texture, T, fbm, overlay

import sunshine_doll as S
import sunshine_art as A
from sunshine_art import (P, mats, man, woman, mans_suit, plain, band, tiles,
                          door, lamp, front, _register, _trim)
from sunshine_rules import (WHITE, BLACK, GREY, RED, ORANGE, YELLOW, GREEN,
                            TEAL, BLUE, NAVY, PURPLE, PINK, BROWN, SILVER,
                            GOLD)

shape, fill, box, ellipse, mirror, flare, legs, shade, blend = (
    S.shape, S.fill, S.box, S.ellipse, S.mirror, S.flare, S.legs, S.shade,
    S.blend)

# =============================================================== clothes


@shape
def ballgown(f, a, b):
    d = fill(f.torso(26, 39) - ellipse(20, 25, 3, 2.5), a)
    d.update(fill(mirror(ellipse(20 - f.half(25) - 1, 26, 3, 2.4)), a))
    sk = {}
    for (x, y) in flare(37, 69, 6, 17):
        sk[(x, y)] = shade(a, 0.82) if (x * 2 + (y // 12)) % 7 == 0 else a
    for x in range(3, 37):              # a looped flounce
        y = 60 + abs(x % 8 - 4)
        if (x, y) in sk:
            sk[(x, y)] = sk[(x, y + 1)] = b
    d.update(fill(f.torso(37, 38), b))
    return [('suit', d), ('skirt', sk)]


@shape
def cocktail(f, a, b):
    d = fill(f.torso(26, 41) | box(16, 23, 17, 26) | box(22, 23, 23, 26), a)
    sk = fill(flare(38, 52, 7, 9), a)
    for (x, y) in list(d) + list(sk):
        if (x * 5 + y * 3) % 19 == 0:
            (d if (x, y) in d else sk)[(x, y)] = b
    return [('suit', d), ('skirt', sk)]


@shape
def swimsuit(f, a, b):
    d = fill(f.torso(25, 44) | legs(45, 49) | box(16, 22, 17, 25) |
             box(22, 22, 23, 25), a)
    for (x, y) in list(d):
        if y > 25 and 1.5 < abs(x - 19.5) - f.half(min(y, 44)) + 4 < 3:
            d[(x, y)] = b
    return [('suit', d)]


@shape
def wetsuit(f, a, b):
    low = fill(f.torso(43, 44) | legs(45, 62), a)
    d = fill(f.torso(22, 44) | f.arms(24, 41), a)
    d.update(fill(f.torso(25, 30), b))
    d.update(fill(f.arms(39, 41), b))
    low.update(fill(legs(60, 62), b))
    for y in range(23, 40):
        d[(20, y)] = shade(a, 1.8)
    return [('legs', low), ('suit', d)]


@shape
def boardshorts(f, a, b):
    d = fill(f.torso(23, 41) | f.arms(24, 36), a)
    d.update(fill(f.arms(35, 36), b))
    low = fill(f.torso(41, 44) | (legs(45, 56, 1) - box(19, 46, 20, 57)), b)
    for (x, y) in list(low):
        if (x * 3 + y * 5) % 17 < 2:
            low[(x, y)] = a
    return [('legs', low), ('suit', d)]


@shape
def pyjamas(f, a, b):
    d = fill(f.torso(23, 45, 1) | f.arms(24, 43), a)
    low = fill(f.torso(43, 44) | legs(45, 67, 1), a)
    for px in (d, low):
        for (x, y) in list(px):
            if x % 4 == 0:
                px[(x, y)] = blend(a, b, 0.6)
    for y in range(27, 45, 4):
        d[(20, y)] = b
    for k in range(4):
        d[(17 + k // 2, 23 + k)] = d[(22 - k // 2, 23 + k)] = b
    d.update(fill(box(23, 30, 25, 30) | f.arms(43, 43), b))
    return [('legs', low), ('suit', d)]


@shape
def nightgown(f, a, b):
    d = fill(S.scoop(f.torso(23, 44, 1), 2) | f.arms(24, 42), a)
    sk = fill(flare(36, 66, 7, 12), a)
    for (x, y) in list(sk):
        if x % 5 == 0 and y > 42:
            sk[(x, y)] = shade(a, 0.86)
    sk.update(fill(flare(65, 66, 12, 12), b))
    d.update(fill(f.arms(41, 42), b))
    d.update(fill(box(18, 26, 21, 27) | box(17, 28, 17, 30) |
                  box(22, 28, 22, 30), b))
    return [('suit', d), ('skirt', sk)]


@shape
def masterpiece(f, a, b):
    low = fill(f.torso(43, 44) | legs(45, 67), a)
    d = fill(f.torso(23, 44) | f.arms(24, 43), a)
    for k in range(9):
        for x in (19 - k // 2, 20 + k // 2):
            d[(x, 36 - k)] = b
    for (x, y) in legs(45, 67):
        if (x, y) not in legs(45, 67, -1) and abs(x - 19.5) > 4:
            low[(x, y)] = b
    d.update(fill(f.torso(23, 24) | f.arms(24, 25, 1) | f.torso(37, 38), b))
    sk = fill(flare(40, 62, 7, 13) - flare(40, 62, 5, 4), blend(a, b, 0.18))
    sk.update({(x, y): b for (x, y) in sk if y > 60})
    return [('legs', low), ('suit', d), ('skirt', sk)]


@shape
def bunnies(f, a, b):
    d = fill(mirror(ellipse(16, 67.5, 3.6, 2.6)), a)
    d.update(fill(mirror(box(14, 62, 14, 65) | box(17, 62, 17, 65)), a))
    d.update(fill(mirror(box(13, 69, 18, 69)), b))
    for x in (15, 17, 22, 24):
        d[(x, 67)] = '#2a1e2e'
    return [('boots', d)]


@shape
def flipflops(f, a, b):
    d = fill(box(14, 69, 18, 70) | box(21, 69, 25, 70), a)
    d.update(fill(mirror(box(15, 67, 17, 67)), b))
    return [('boots', d)]


@shape
def divemask(f, a, b):
    d = fill(box(13, 10, 26, 15), b)
    glass = fill(box(14, 11, 25, 14), blend(a, '#e8ffff', 0.35))
    d.update({q: c for q, c in glass.items() if q[0] not in (19, 20)})
    d.update(fill(box(28, 3, 28, 17), a))
    return [('mask', d)]


@shape
def surfboard(f, a, b):
    d = {}
    for y in range(10, 69):
        w = min(4, (y - 9) // 2 + 1, (70 - y) // 2 + 1)
        d.update(fill(box(34 - w, y, 33 + w, y), a))
        d[(33, y)] = d[(34, y)] = b
    return [('held', d)]


@shape
def shears(f, a, b):
    d = {}
    for k in range(22):
        for s in (-1, 1):
            d[(33 + s * (k // 8), 42 - k)] = a
            d[(33 + s * (k // 8) + 1, 42 - k)] = shade(a, 1.2)
    d.update(fill((ellipse(30.5, 47, 3, 4) - ellipse(30.5, 47, 1.4, 2.2)) |
                  (ellipse(36.5, 47, 3, 4) - ellipse(36.5, 47, 1.4, 2.2)),
                  b))
    return [('held', d)]


# what only other people wear

@shape
def joints(f, a, b):
    """A mannequin's: neck, shoulders, wrists and knees."""
    d = {q: a for q in f.arms(33, 33) | f.arms(42, 42)}
    d.update({q: a for q in legs(56, 56)})
    d.update({(x, 21): a for x in range(18, 22)})
    return [('legs', {q: c for q, c in d.items() if q[1] > 44}),
            ('gloves', {q: c for q, c in d.items() if 23 < q[1] <= 44}),
            ('clasp', {q: c for q, c in d.items() if q[1] <= 23})]


@shape
def stand(f, a, b):
    d = fill(ellipse(20, 70, 12, 1.6), a)
    d.update(fill(box(19, 48, 20, 69), b))
    return [('behind', d)]


@shape
def apron(f, a, b):
    d = fill(f.torso(28, 44, -1) | flare(40, 56, 6, 7), a)
    d.update({q: a for q in box(16, 23, 16, 28) | box(23, 23, 23, 28)})
    d.update(fill(box(16, 44, 23, 44) | box(16, 44, 16, 49) |
                  box(23, 44, 23, 49), b))
    return [('over', d)]


@shape
def sprayer(f, a, b):
    d = fill(box(29, 40, 35, 52), a)
    d.update(fill(box(30, 36, 34, 39) | box(24, 41, 29, 43) |
                  box(27, 34, 30, 36), b))
    d.update(fill(box(30, 45, 34, 47), '#ffd8b0'))
    return [('held', d)]


@shape
def atomiser(f, a, b):
    d = fill(ellipse(33, 46, 4, 4.4), a)
    d.update(fill(box(32, 39, 34, 41) | box(28, 39, 31, 40), b))
    d.update(fill(ellipse(38, 41, 1.8, 2), b))
    return [('held', d)]


@shape
def lampgun(f, a, b):
    """The lacquer lamp: a salon dryer on a very long flex."""
    d = fill(ellipse(34, 36, 5.4, 6.5), a)
    d.update(fill(ellipse(31.5, 36, 3, 5), '#ffe8a0'))
    d.update(fill(box(32, 43, 35, 50), b))
    flex = {(36 + (y // 3) % 2, y): b for y in range(50, 69)}
    return [('held', d), ('behind', flex)]


@shape
def tape(f, a, b):
    """A tape measure round the neck."""
    d = {}
    for y in range(22, 44):
        for x in (14, 15, 24, 25):
            d[(x, y)] = b if y % 3 == 0 and x in (14, 25) else a
    d.update(fill(box(15, 21, 24, 22), a))
    return [('clasp', d)]


@shape
def santacoat(f, a, b):
    d = fill(f.torso(23, 46, 3) | f.arms(24, 43, 1), a)
    d.update(fill(box(18, 23, 21, 46) | f.arms(41, 43, 1), b))
    d.update(fill(f.torso(38, 40, 3), '#2a2430'))
    d.update(fill(box(18, 38, 21, 40), GOLD))
    low = fill(legs(45, 60, 1), a)
    return [('legs', low), ('suit', d)]


@shape
def santahat(f, a, b):
    d = {}
    for k in range(9):
        d.update(fill(box(13 + k, 5 - k, 26 - k // 3, 5 - k), a))
    d.update(fill(box(12, 5, 27, 7) | ellipse(28, -1, 2.4, 2.4), b))
    return [('hat', d)]


@shape
def topknot(f, a, b):
    d = fill(box(14, 1, 25, 4) | box(18, -2, 21, 1), a)
    d.update(fill(box(14, 4, 25, 5), b))
    return [('hat', d)]


# ================================================================ people

JOINTS = ('gizmo', 'joints', ['#b89878'])
STAND = ('cape', 'stand', ['#b8c0c8', '#8890a0'])


def wax(look, pieces, jointed=True):
    return S.waxen(look), list(pieces) + ([JOINTS] if jointed else [])


# The missing.  Each is drawn twice: as herself, and 'm_' as what the
# Maniac made of her, in what he put her in.
MISSING = {
    'bea': (woman(hair='#8a3a1c', hairdo='pixie', skin='#f0c8a8'),
            [('suit', 'gown', [GREEN, GOLD]), ('gloves', 'long', [BLACK]),
             ('boots', 'pumps', [BLACK])]),
    'judge': (woman(hair='#b0b0b8', hairdo='bob', skin='#98603c',
                    build='curvy', lines=True),
              [('suit', 'ballgown', [PURPLE, SILVER])]),
    'darleen': (woman(hair='#22202a', hairdo='ponytail', skin='#dca880',
                    build='athletic'),
              [('suit', 'cocktail', [RED, GOLD]), ('boots', 'pumps', [RED]),
               ('mask', 'sunhat', [RED, BLACK])]),
    'guard2': (woman(hair='#f0cc60', hairdo='ponytail', build='athletic',
                     skin='#dca880'),
               [('suit', 'swimsuit', [RED, WHITE]),
                ('boots', 'flipflops', [WHITE, RED]),
                ('mask', 'shades', [BLACK])]),
    'wilma': (woman(hair='#b0b0b8', hairdo='braids', lines=True,
                    skin='#98603c', build='athletic'),
              [('suit', 'boardshorts', [GREEN, YELLOW]),
               ('mask', 'sunhat', ['#e8c878', GREEN]),
               ('weapon', 'surfboard', [WHITE, GREEN])]),
    'coach': (woman(hair='#22202a', hairdo='curls', build='mighty',
                    skin='#6a4028'),
              [('suit', 'wetsuit', [NAVY, ORANGE]),
               ('mask', 'divemask', [TEAL, BLACK])]),
    'marge': (woman(hair='#e868a8', hairdo='curls', build='curvy'),
              [('suit', 'robe', [TEAL, WHITE]),
               ('boots', 'bunnies', [PINK, WHITE])]),
    'okafor': (woman(hair='#5a3420', hairdo='bun', skin='#dca880'),
               [('suit', 'pyjamas', [YELLOW, WHITE]),
                ('boots', 'bunnies', [WHITE, PINK])]),
    'librarian': (woman(hair='#d8602c', hairdo='long', build='petite',
                        skin='#f8dcc4'),
                  [('suit', 'nightgown', [WHITE, BLUE]),
                   ('mask', 'topknot', [WHITE, BLUE])]),
    'odette2': (woman(hair='#22202a', hairdo='big', skin='#6a4028',
                      build='curvy'),
                [('suit', 'business', [PURPLE, YELLOW]),
                 ('boots', 'pumps', [PURPLE]),
                 ('mask', 'shades', [BLACK])]),
}
for _n, (_look, _pieces) in MISSING.items():
    _register(_n, _look, _pieces)
    _look, _pieces = wax(_look, _pieces)
    _register('m_' + _n, _look, _pieces + [STAND])

# Plaster, and nothing but: the ones that were always mannequins.
for _n, _hair, _pieces in (
        ('plaster_a', '#f0e4d0', [('suit', 'sundress', [BLUE, WHITE])]),
        ('plaster_b', '#f0e4d0', [('suit', 'twopiece', [ORANGE, WHITE]),
                                  ('legs', 'skirt', [TEAL, WHITE])]),
        ('plaster_c', '#f0e4d0', [('suit', 'robe', [BLUE, WHITE])]),
        ('plaster_d', '#f0e4d0', mans_suit('#5a6878', WHITE))):
    _register(_n, dict(man=_n == 'plaster_d', build='man' if _n ==
                       'plaster_d' else 'statuesque', skin='#f4ecdc',
                       hair=_hair, hairdo='bald', eyes='#d8ccb8',
                       lips='#d8ccb8', emblem='none'),
              _pieces + [JOINTS, STAND])

PEOPLE = {
    'editor': (man(hairdo='bald', lines=True, moustache='#b0b0b8',
                   build='bigman', skin='#f8dcc4'),
               [('legs', 'trousers', [BROWN]), ('boots', 'pumps', [BLACK]),
                ('suit', 'shirt', [WHITE, GREY]), ('belt', 'sash', [RED])]),
    'harbour': (man(hair='#b0b0b8', beard='#b0b0b8', lines=True,
                    skin='#c08858'),
                [('legs', 'trousers', [NAVY]), ('boots', 'combat',
                                                [BLACK, GREY]),
                 ('suit', 'shirt', [YELLOW, NAVY]),
                 ('mask', 'cap', [NAVY, WHITE])]),
    'hilda2': (woman(hair='#f0cc60', hairdo='braids', build='mighty',
                     skin='#f8dcc4', eyes='#4080c0'),
               [('suit', 'sundress', [BLUE, WHITE]),
                ('boots', 'sneakers', [WHITE, GREY]),
                ('cape', 'scarf', [RED])]),
    # the staff
    'dummy': (S.waxen(woman(hair='#d8602c', hairdo='bob')),
              [('suit', 'cocktail', [TEAL, WHITE]), ('gloves', 'long',
                                                     [WHITE]),
               ('boots', 'pumps', [TEAL]), JOINTS]),
    'surfer': (S.waxen(woman(hair='#f0cc60', hairdo='long',
                             build='athletic')),
               [('suit', 'boardshorts', [PINK, TEAL]),
                ('boots', 'flipflops', [YELLOW, PINK]),
                ('weapon', 'surfboard', [YELLOW, PINK]), JOINTS]),
    'sleeper': (S.waxen(woman(hair='#5a3420', hairdo='braids')),
                [('suit', 'nightgown', ['#c8d4f0', BLUE]),
                 ('mask', 'topknot', ['#c8d4f0', BLUE]), JOINTS]),
    'spritzer': (S.waxen(woman(hair='#22202a', hairdo='bun',
                               build='petite')),
                 [('suit', 'business', [PINK, WHITE]),
                  ('boots', 'pumps', [PINK]),
                  ('weapon', 'atomiser', ['#d8a0e8', GOLD]), JOINTS]),
    'floorwalker': (S.waxen(man(hair='#22202a', moustache='#22202a')),
                    mans_suit('#2a2c38', '#f4f0e8') + [
                        ('gloves', 'short', [WHITE]), JOINTS]),
    'santa': (dict(S.waxen(man(hair='#f4f0e8', beard='#f4f0e8',
                               build='bigman')), eyes='#ff3020'),
              [('suit', 'santacoat', [RED, WHITE]),
               ('boots', 'combat', [BLACK, GREY]),
               ('mask', 'santahat', [RED, WHITE]),
               ('gloves', 'fists', [BLACK, GREY])]),
    'clerk': (man(hair='#8a3a1c'),
              [('legs', 'trousers', [GREY]), ('boots', 'sneakers',
                                              [WHITE, GREY]),
               ('suit', 'shirt', ['#b8c4d0', GREY]),
               ('belt', 'apron', [PURPLE, YELLOW]),
               ('weapon', 'sprayer', [RED, SILVER])]),
    'lackey': (man(hair='#f0cc60'),
               [('legs', 'trousers', [RED]), ('boots', 'pumps', [BLACK]),
                ('suit', 'mansuit', [RED, WHITE]),
                ('mask', 'cap', [RED, GOLD]),
                ('weapon', 'sprayer', [SILVER, GOLD])]),
    'vera': (woman(hair='#f4f0e0', hairdo='bob', build='statuesque',
                   skin='#f8dcc4', eyes='#707888', lips='#c01030'),
             [('suit', 'business', [BLACK, WHITE]),
              ('legs', 'tights', [BLACK]), ('boots', 'pumps', [RED]),
              ('gloves', 'short', [RED]), ('cape', 'shortcape',
                                           [BLACK, RED]),
              ('weapon', 'shears', [SILVER, RED])]),
    'maniac': (man(hair='#22202a', moustache='#22202a', lines=True,
                   skin='#f4e0d0', eyes='#8040c0', build='man'),
               mans_suit('#5a2a6a', '#f0d860') + [
                   ('mask', 'monocle', [GOLD]),
                   ('gizmo', 'tape', [YELLOW, BLACK]),
                   ('gloves', 'short', [WHITE]),
                   ('weapon', 'lampgun', [SILVER, '#3a3440'])]),
}
for _n, (_look, _pieces) in PEOPLE.items():
    _register(_n, _look, _pieces)


def _without_her(pieces):
    """Clothes with nobody in them."""
    worn_ = {k for k, _, _ in pieces}
    ls, look = S.layers(dict(emblem='none', build='curvy'), pieces)
    ls = [(n, {(x, y + S.ROOM): c for (x, y), c in px.items()})
          for n, px in ls if n in worn_]
    return _trim(D.compose(ls, D.DH + S.ROOM, plain=D.PLAIN))


@picture('emptygown', 150, 220)
def _p(p):
    return D.image(_without_her([
        ('suit', 'ballgown', [BLACK, RED]),
        ('gloves', 'longglove', [RED])]), 4)


@picture('emptygown_s', 80, 144, height=0.74)
def _p(p):
    return D.image(_without_her([
        ('suit', 'ballgown', [BLACK, RED]),
        ('gloves', 'longglove', [RED])]), 2)


# =============================================================== creatures

@picture('hangers', 160, 150)
def _p(p):
    mats(p)
    for (x, y, r) in ((44, 44, 24), (108, 34, 20), (78, 84, 28),
                      (126, 98, 22), (34, 112, 22)):
        m = 'wood' if r > 22 else 'chrome'
        p.line(x - r, y + r * .6, x, y, m, 0.65, 4)
        p.line(x, y, x + r, y + r * .6, m, 0.8, 4)
        p.line(x - r, y + r * .6, x + r, y + r * .6, m, 0.5, 4)
        p.chain([(x, y), (x, y - 8), (x + 6, y - 13), (x + 1, y - 18),
                 (x - 5, y - 14)], 1.6, 1.4, 'chrome', lum=0.85)


@picture('sprayer', 160, 160)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.line(80, 30, 80 + s * 46, 24, 'chrome', 0.7, 3)
        p.ellipse(80 + s * 44, 22, 30, 4, 'glass', lum=0.8)
    p.rect(54, 46, 52, 76, 'crimson', lum=0.55, gradx=-0.4)
    p.rect(54, 66, 52, 26, 'cream', lum=0.7, gradx=-0.3)
    p.ellipse(80, 46, 26, 9, 'chrome', lum=0.6)
    p.rect(70, 28, 20, 14, 'white', lum=0.9, gradx=-0.4)
    p.rect(58, 32, 14, 6, 'black', lum=0.3)
    eye(p, 80, 79, 9, 'eyegold')
    p.ellipse(80, 122, 26, 8, 'chrome', lum=0.4)
    for s in (-1, 1):
        p.limb(80 + s * 22, 122, 80 + s * 30, 146, 4, 2, 'chrome')
    for (x, y, r) in ((44, 34, 5), (32, 28, 7), (18, 36, 5), (30, 42, 4)):
        p.circle(x, y, r, 'orange', lum=0.85)


@picture('dressform', 150, 215)
def _p(p):
    """A tailor's dummy, stuck all over with pins."""
    mats(p)
    p.rect(72, 140, 6, 56, 'wood', lum=0.5)
    for s in (-1, 1):
        p.limb(75, 184, 75 + s * 34, 206, 5, 4, 'wood')
    p.ellipse(75, 76, 38, 30, 'cream', tex=0.1)
    p.ellipse(75, 102, 27, 26, 'cream', tex=0.1, bias=-0.05)
    p.ellipse(75, 128, 36, 24, 'cream', tex=0.1, bias=-0.05)
    p.rect(66, 34, 18, 18, 'cream', lum=0.6)
    p.ellipse(75, 33, 10, 6, 'wood', lum=0.7)
    p.line(75, 46, 75, 150, 'black', 0.3, 1.5)
    for y in (88, 104, 126):
        p.line(44, y, 106, y, 'crimson', 0.6, 1.5)
    rng = random.Random(7)
    for k in range(26):
        x, y = rng.randint(44, 106), rng.randint(56, 144)
        p.line(x, y, x + rng.randint(-9, 9), y - 9, 'chrome', 0.95, 1.2)
        p.circle(x, y, 2, rng.choice(['crimson', 'sea', 'sunny']), lum=0.8)
    for s in (-1, 1):
        p.ellipse(75 + s * 14, 70, 6, 8, 'shadow', lum=0.05)
        p.circle(75 + s * 14, 71, 2.5, 'crimson', lum=0.9)


@picture('till', 180, 190)
def _p(p):
    mats(p)
    p.rect(26, 128, 128, 34, 'gold', lum=0.4, gradx=-0.3)
    p.rect(14, 140, 152, 22, 'wood', lum=0.5)
    p.rect(22, 144, 136, 14, 'shadow', lum=0.1)
    for k in range(12):
        p.circle(30 + k * 11, 150, 5, 'chrome' if k % 3 else 'gold', lum=0.8)
    p.poly([(38, 128), (46, 62), (134, 62), (142, 128)], 'gold', lum=0.55)
    p.rect(44, 30, 92, 34, 'gold', lum=0.5, gradx=-0.3)
    p.rect(51, 36, 78, 21, 'black', lum=0.15)
    for s in (-1, 1):
        eye(p, 90 + s * 20, 46, 9, 'eyegold')
    for j in range(4):
        for k in range(6):
            p.circle(56 + k * 13.5 - j, 76 + j * 13, 4.6, 'white' if j < 3
                     else 'crimson', lum=0.85)
    p.line(148, 100, 168, 66, 'chrome', 0.8, 5)
    p.circle(168, 62, 8, 'crimson', lum=0.7)
    for s in (-1, 1):
        p.limb(90 + s * 44, 162, 90 + s * 54, 182, 7, 5, 'chrome')
        p.ellipse(90 + s * 58, 185, 13, 5, 'black', lum=0.3)


@picture('kahuna', 220, 224)
def _p(p):
    """The inflatable surfer from over the door, and cross about it."""
    mats(p)
    p.ellipse(176, 120, 15, 98, 'sunny', lum=0.6)
    p.rect(174, 28, 4, 184, 'crimson', lum=0.6)
    for s in (-1, 1):
        p.limb(96 + s * 24, 150, 96 + s * 34, 196, 25, 17, 'orange',
               bias=0.05)
        p.ellipse(96 + s * 40, 206, 26, 13, 'orange')
    p.limb(140, 92, 170, 116, 20, 15, 'orange')
    p.limb(52, 92, 24, 56, 20, 15, 'orange')
    p.circle(20, 46, 17, 'orange', bias=0.1)
    p.ellipse(96, 108, 52, 54, 'orange', bias=0.05)
    p.ellipse(96, 152, 50, 24, 'sea', lum=0.55)
    for (x, y) in ((62, 148), (88, 160), (116, 146), (134, 158)):
        p.circle(x, y, 6, 'white', lum=0.9)
    p.circle(96, 42, 36, 'orange', bias=0.1)
    p.ellipse(96, 14, 36, 14, 'sunny', lum=0.75)
    for s in (-1, 1):
        p.ellipse(96 + s * 15, 37, 14, 10, 'black', lum=0.15)
        p.ellipse(96 + s * 15 - 4, 34, 4, 2.5, 'white', lum=0.95)
    p.poly([(72, 52), (120, 52), (108, 70), (84, 70)], 'white', lum=0.95)
    p.line(72, 60, 120, 60, 'black', 0.2, 1.5)
    p.circle(96, 112, 5, 'black', lum=0.3)          # the valve
    p.ellipse(74, 92, 9, 15, 'white', lum=0.9, angle=0.4)


@picture('kahuna_s', 100, 130, height=0.95)
def _p(p):
    from blobber import art
    return art.get('kahuna').scaled(110, 112)


@picture('ted', 220, 224)
def _p(p):
    """Mister Snuggles.  Seven foot of plush, and the night watchman."""
    mats(p)
    for s in (-1, 1):
        p.circle(110 + s * 38, 28, 17, 'wood', tex=0.2)
        p.circle(110 + s * 38, 28, 10, 'pinks', lum=0.6)
        p.ellipse(110 + s * 40, 196, 30, 24, 'wood', tex=0.25)
        p.ellipse(110 + s * 44, 200, 17, 15, 'pinks', lum=0.65)
        p.limb(110 + s * 52, 108, 110 + s * 82, 70 if s < 0 else 150, 22, 18,
               'wood', tex=0.25)
    p.ellipse(110, 138, 62, 60, 'wood', tex=0.25)
    p.ellipse(110, 146, 40, 42, 'cream', lum=0.5, tex=0.15)
    p.circle(110, 58, 44, 'wood', tex=0.2, bias=0.05)
    p.ellipse(110, 72, 22, 17, 'cream', lum=0.6)
    p.ellipse(110, 63, 8, 5, 'black', lum=0.25)
    p.line(110, 68, 110, 80, 'black', 0.2, 2)
    p.line(98, 84, 122, 78, 'black', 0.2, 2)
    eye(p, 92, 50, 8, 'eyegold')                    # one glass, one button
    p.circle(128, 50, 8, 'black', lum=0.4)
    for (x, y) in ((125, 47), (131, 47), (125, 53), (131, 53)):
        p.circle(x, y, 1.2, 'white', lum=0.9)
    p.poly([(76, 24), (150, 20), (168, 0), (112, 2)], 'sea', lum=0.6)
    p.rect(74, 20, 78, 8, 'white', lum=0.9)
    p.circle(172, 6, 9, 'white', lum=0.95)
    p.poly([(82, 104), (110, 112), (82, 122)], 'crimson', lum=0.6)
    p.poly([(138, 104), (110, 112), (138, 122)], 'crimson', lum=0.6)
    p.circle(110, 113, 7, 'crimson', lum=0.8)
    for k in range(6):
        p.line(74 + k * 5, 150 + k * 2, 78 + k * 5, 158 + k * 2, 'black',
               0.2, 1.5)


@picture('ted_s', 100, 130, height=0.9)
def _p(p):
    from blobber import art
    return art.get('ted').scaled(110, 112)


# ============================================================== furniture

def _rack(p, cols):
    p.rect(8, 26, 64, 3, 'chrome', lum=0.8)
    for x in (9, 68):
        p.rect(x, 26, 3, 78, 'chrome', lum=0.6)
        p.rect(x - 6, 102, 15, 3, 'chrome', lum=0.5)
    for k, m in enumerate(cols):
        x = 14 + k * 9
        p.poly([(x, 30), (x + 8, 30), (x + 9, 74 + (k % 3) * 7),
                (x - 1, 74 + (k % 3) * 7)], m, lum=0.6, gradx=-0.3)


@picture('rack', 80, 108, height=0.62)
def _p(p):
    mats(p)
    _rack(p, ['crimson', 'violet', 'sunny', 'leaf', 'sea', 'pinks'])


@picture('surfrack', 80, 120, height=0.75)
def _p(p):
    mats(p)
    for k, m in enumerate(['sunny', 'crimson', 'sea']):
        p.ellipse(18 + k * 22, 60, 10, 52, m, lum=0.6)
        p.rect(17 + k * 22, 10, 2, 100, 'white', lum=0.9)
    p.rect(2, 84, 76, 6, 'wood', lum=0.5)


@picture('bed', 110, 80, height=0.42)
def _p(p):
    mats(p)
    p.rect(4, 10, 8, 66, 'wood', lum=0.5)
    p.rect(98, 30, 8, 46, 'wood', lum=0.5)
    p.rect(10, 44, 90, 22, 'white', lum=0.85)
    p.rect(40, 40, 62, 26, 'violet', lum=0.6)
    p.ellipse(26, 40, 15, 8, 'white', lum=0.98)


@picture('crates', 100, 90, height=0.5)
def _p(p):
    mats(p)
    for (x, y, w) in ((4, 40, 46), (50, 46, 42), (22, 4, 40)):
        p.rect(x, y, w, w - 4, 'wood', lum=0.5, tex=0.2)
        p.line(x, y, x + w, y + w - 4, 'wood', 0.75, 3)
        p.rect(x, y, w, 4, 'wood', lum=0.7)


@picture('plinth', 90, 60, height=0.28)
def _p(p):
    mats(p)
    p.rect(12, 14, 66, 40, 'cream', lum=0.55, gradx=-0.3)
    p.ellipse(45, 14, 34, 8, 'white', lum=0.9)
    p.rect(30, 30, 30, 12, 'gold', lum=0.7)


@picture('counter', 100, 80, height=0.45)
def _p(p):
    mats(p)
    p.rect(4, 26, 92, 50, 'wood', lum=0.45, gradx=-0.2)
    p.rect(10, 34, 80, 24, 'sea', lum=0.7)
    p.rect(2, 22, 96, 6, 'chrome', lum=0.8)
    for k, m in enumerate(['violet', 'sunny', 'pinks', 'crimson', 'mint']):
        p.rect(14 + k * 16, 8 + (k % 2) * 4, 9, 14 - (k % 2) * 4, m, lum=0.7)
        p.circle(18 + k * 16, 6 + (k % 2) * 4, 2.5, 'gold', lum=0.9)


# ============================================================= textures

def _gown_sign(p, x, y):
    p.poly([(x - 3, y - 5), (x + 3, y - 5), (x + 8, y + 5), (x - 8, y + 5)],
           'white', lum=0.9)


def _wave(p, x, y):
    for k in range(3):
        p.chain([(x - 14 + k * 10, y + 3), (x - 9 + k * 10, y - 4),
                 (x - 5 + k * 10, y + 2)], 2, 1.5, 'sea', lum=0.9)


def _moon(p, x, y):
    p.circle(x, y, 5, 'sunny', lum=0.9)
    p.circle(x + 3, y - 1, 4.4, 'violet', lum=0.2)
    for (a, b) in ((-12, -2), (12, 2), (15, -3)):
        p.circle(x + a, y + b, 1.2, 'white', lum=1)


for _n, _args in {
        'front_monique': (2031, '#e8dcc8', 'black', 'crimson', _gown_sign),
        'front_wipeout': (2032, '#f0c860', 'sea', 'white', _wave),
        'front_whispers': (2033, '#c8b8e0', 'violet', 'violet', _moon),
        }.items():
    def _front(a=_args):
        px = front(*a)
        p = P(a[0] + 50)                # somebody standing in the window
        p.ellipse(20, 35, 2.2, 2.8, 'cream', lum=0.8)
        p.poly([(17, 39), (23, 39), (25, 52), (15, 52)], 'crimson' if a[0] ==
               2031 else 'orange' if a[0] == 2032 else 'white', lum=0.6)
        return overlay(px, p)
    texture(_n)(_front)


@texture('stone_hall')
def _t():
    px = plain(2041, '#b8b0a4', 0.2)
    for y in (0, 21, 42):
        band(px, y, y + 1, '#8a8276')
    for y in range(T):
        for x in (0, 1, 30, 31):
            px[y * T + x] = scale('#d0c8ba', 0.9 + (x % 2) * 0.1)
    return px


@texture('front_halloran')
def _t():
    """Halloran's: revolving doors, shut since 1979."""
    px = list(tx.get('stone_hall'))
    p = P(2042)
    p.rect(2, 3, 60, 12, 'black', lum=0.25)
    p.rect(2, 3, 60, 1, 'gold', lum=0.8)
    p.rect(2, 14, 60, 1, 'gold', lum=0.8)
    for k in range(9):
        p.rect(7 + k * 6, 6, 3, 6, 'gold', lum=0.75)
    p.rect(10, 20, 44, 44, 'gold', lum=0.45)
    p.rect(13, 23, 38, 41, 'sea', lum=0.25, gradx=-0.4)
    p.rect(31, 23, 2, 41, 'gold', lum=0.7)
    for y in (34, 48):
        p.line(8, y + 5, 56, y - 4, 'wood', 0.6, 4)
    return overlay(px, p)


@texture('halloran_window')
def _t():
    """His own windows.  Somebody has cleaned them."""
    px = list(tx.get('stone_hall'))
    p = P(2043)
    p.rect(3, 6, 58, 50, 'gold', lum=0.5)
    p.rect(5, 8, 54, 46, 'violet', lum=0.25)
    for k in range(5):
        p.poly([(5 + k * 11, 8), (16 + k * 11, 8), (10 + k * 11, 16)],
               'crimson', lum=0.5)
    for x, m in ((18, 'white'), (44, 'leaf')):
        p.ellipse(x, 24, 3, 4, 'cream', lum=0.75)
        p.poly([(x - 4, 29), (x + 4, 29), (x + 8, 52), (x - 8, 52)], m,
               lum=0.6)
        p.line(x + 4, 31, x + 10, 24, 'cream', 0.7, 2)
    return overlay(px, p)


@texture('works_front')
def _t():
    px = _planks(2044, '#6a7078')
    p = P(2045)
    p.rect(8, 18, 48, 46, 'chrome', lum=0.4)
    for k in range(9):
        p.rect(8, 20 + k * 5, 48, 1, 'black', lum=0.2)
    p.rect(10, 4, 44, 10, 'cream', lum=0.6)
    for k in range(6):
        p.rect(14 + k * 6, 7, 4, 4, 'black', lum=0.2)
    return overlay(px, p)


def _planks(seed, base, wide=8):
    n = fbm(random.Random(seed))
    px = []
    for y in range(T):
        for x in range(T):
            f = 0.6 if x % wide == 0 else 0.85 + 0.3 * n[(y // 2) * T + x]
            px.append(scale(base, f))
    return px


@texture('dress_wall')
def _t():
    px = []
    for y in range(T):
        for x in range(T):
            c = '#e8d8d4' if (x // 4) % 2 else '#dcc4c4'
            px.append(rgb(c))
    band(px, 0, 4, '#c8a050')
    band(px, 52, 64, '#f4ece0')
    return band(px, 52, 53, '#c8a050')


def _window(base, seed, dresses):
    px = list(tx.get(base))
    p = P(seed)
    p.rect(4, 8, 56, 42, 'gold', lum=0.5)
    p.rect(6, 10, 52, 38, 'shadow', lum=0.25)
    for k, m in enumerate(dresses):
        x = 15 + k * 17
        p.ellipse(x, 18, 2.5, 3, 'cream', lum=0.8)
        p.poly([(x - 3, 23), (x + 3, 23), (x + 6, 45), (x - 6, 45)], m,
               lum=0.6, gradx=-0.3)
    return overlay(px, p)


@texture('dress_show')
def _t():
    return _window('dress_wall', 2051, ['crimson', 'leaf', 'violet'])


@texture('dress_curtain')
def _t():
    px = []
    for y in range(T):
        for x in range(T):
            v = 0.62 + 0.4 * abs((x % 10) / 5 - 1)
            px.append(scale('#a02848', v * (1.1 if y < 6 else 1)))
    return band(band(px, 6, 8, '#e0b860'), 61, 64, '#e0b860')


@texture('dress_floor')
def _t():
    n = fbm(random.Random(2052))
    return [scale('#c8a8b4' if (x // 2 + y // 2) % 7 else '#b890a0',
                  0.85 + 0.25 * n[y * T + x]) for y in range(T)
            for x in range(T)]


@texture('surf_wall')
def _t():
    px = _planks(2053, '#78c8d0')
    return band(band(px, 44, 47, '#f8f0d8'), 47, 50, '#f07838')


@texture('surf_show')
def _t():
    px = list(tx.get('surf_wall'))
    p = P(2054)
    for k, m in enumerate(['sunny', 'orange', 'pinks', 'mint']):
        p.ellipse(10 + k * 15, 32, 6, 28, m, lum=0.6)
        p.rect(9 + k * 15, 5, 2, 54, 'white', lum=0.9)
    return overlay(px, p)


@texture('surf_floor')
def _t():
    n = fbm(random.Random(2055), ((4, 0.5), (16, 0.5)))
    return [scale('#e8d4a0', 0.82 + 0.3 * v) for v in n]


@texture('slumber_wall')
def _t():
    px = plain(2056, '#8078b8', 0.08)
    rng = random.Random(2057)
    for _ in range(14):
        x, y = rng.randint(2, 61), rng.randint(2, 44)
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            px[(y + dy) * T + x + dx] = rgb('#f0e0a0')
    return band(band(px, 50, 64, '#e8e0f4'), 50, 52, '#b0a0d8')


@texture('slumber_show')
def _t():
    px = list(tx.get('slumber_wall'))
    p = P(2058)
    p.rect(4, 10, 56, 40, 'white', lum=0.8)
    p.rect(6, 12, 52, 36, 'shadow', lum=0.3)
    for j in range(3):
        for k in range(5):
            p.rect(8 + k * 10, 15 + j * 11, 8, 7, ['pinks', 'mint', 'sea',
                                                   'cream', 'violet'][
                (j + k) % 5], lum=0.65)
        p.rect(6, 22 + j * 11, 52, 2, 'white', lum=0.9)
    return overlay(px, p)


@texture('slumber_door')
def _t():
    return door(list(tx.get('slumber_wall')), 'violet', trim='cream')


@texture('slumber_floor')
def _t():
    n = fbm(random.Random(2059), ((2, 0.5), (8, 0.5)))
    return [scale('#b0a0d0', 0.8 + 0.35 * v) for v in n]


@texture('shop_ceil')
def _t():
    px = plain(2060, '#f0ece4')
    p = P(2061)
    p.circle(32, 32, 7, 'sunny', lum=0.95)
    p.circle(32, 32, 4, 'white', lum=1)
    return overlay(px, p)


@texture('works_wall')
def _t():
    px = _planks(2062, '#7a7468', 16)
    return band(px, 30, 34, '#504a40')


@texture('works_shelf')
def _t():
    """Shelves of wig stands."""
    px = list(tx.get('works_wall'))
    p = P(2063)
    p.rect(3, 4, 58, 56, 'shadow', lum=0.2)
    hair = ['black', 'wood', 'sunny', 'orange', 'pinks', 'white']
    for j in range(3):
        for k in range(4):
            x, y = 11 + k * 14, 13 + j * 19
            p.ellipse(x, y, 4, 5, 'cream', lum=0.75)
            p.rect(x - 1, y + 4, 3, 4, 'cream', lum=0.6)
            p.ellipse(x, y - 3, 5, 3.5, hair[(j * 4 + k * 5) % 6], lum=0.5)
        p.rect(3, 21 + j * 19, 58, 2, 'wood', lum=0.6)
    return overlay(px, p)


@texture('works_vat')
def _t():
    px = list(tx.get('works_wall'))
    p = P(2064)
    p.rect(8, 6, 48, 56, 'chrome', lum=0.45, gradx=-0.5)
    p.rect(14, 16, 36, 26, 'orange', lum=0.7, gradx=-0.3)
    for (x, y, r) in ((22, 34, 3), (34, 28, 4), (42, 36, 2), (28, 22, 2)):
        p.circle(x, y, r, 'sunny', lum=0.95)
    p.rect(8, 10, 48, 3, 'black', lum=0.3)
    p.rect(26, 0, 12, 8, 'chrome', lum=0.5)
    return overlay(px, p)


@texture('works_door')
def _t():
    return door(list(tx.get('works_wall')), 'chrome', window=False,
                trim='wood')


@texture('works_floor')
def _t():
    n = fbm(random.Random(2065))
    rng = random.Random(2066)
    px = [scale('#8a8478', 0.8 + 0.3 * v) for v in n]
    for _ in range(60):
        px[rng.randrange(T * T)] = rgb(rng.choice(
            ['#f0b070', '#e8dcc8', '#d05060']))
    return px


@texture('works_ceil')
def _t():
    return band(_planks(2067, '#4a463e', 16), 28, 32, '#302c28')


@texture('hall_wall')
def _t():
    px = []
    for y in range(T):
        for x in range(T):
            c = '#7a3a4a'
            if (x % 16 - 8) ** 2 + (y % 16 - 8) ** 2 < 10:
                c = '#a86a58'
            px.append(rgb(c))
    band(px, 0, 5, '#d0a850')
    band(px, 40, 64, '#4a2c24')
    band(px, 40, 42, '#d0a850')
    for x in (0, 31):
        for y in range(42, T):
            px[y * T + x] = rgb('#2e1a16')
    return px


@texture('hall_show')
def _t():
    return _window('hall_wall', 2071, ['white', 'sea', 'sunny'])


@texture('hall_mirror')
def _t():
    px = list(tx.get('hall_wall'))
    p = P(2072)
    p.rect(14, 6, 36, 50, 'gold', lum=0.65)
    p.rect(17, 9, 30, 44, 'sea', lum=0.75, gradx=-0.4)
    p.line(20, 40, 36, 12, 'white', 0.95, 3)
    return overlay(px, p)


@texture('hall_door')
def _t():
    return door(list(tx.get('hall_wall')), 'wood', trim='gold')


@texture('hall_lift')
def _t():
    px = list(tx.get('hall_wall'))
    p = P(2073)
    p.rect(8, 6, 48, 58, 'gold', lum=0.55)
    p.rect(12, 16, 40, 48, 'shadow', lum=0.2)
    for k in range(7):
        p.line(12 + k * 7, 16, 12 + k * 7, 64, 'gold', 0.7, 1.5)
    p.ellipse(32, 11, 8, 4, 'cream', lum=0.9)
    p.line(32, 13, 37, 9, 'black', 0.2, 1.5)
    return overlay(px, p)


@texture('hall_locked')
def _t():
    return lamp(list(tx.get('hall_lift')), col='#ffb020')


@texture('hall_floor')
def _t():
    return tiles(2074, '#e8e0d4', '#3a343c', 16, None, 0.14)


@texture('hall_ceil')
def _t():
    px = plain(2075, '#d8ccb4')
    p = P(2076)
    p.circle(32, 32, 14, 'gold', lum=0.6)
    p.circle(32, 32, 11, 'cream', lum=0.75)
    for (x, y) in ((24, 26), (40, 26), (32, 40)):
        p.circle(x, y, 3, 'white', lum=1)
    return overlay(px, p)


# ======================================================= the shop window

def _window_px(w, h):
    """A lit window, with bunting and a floor to stand on."""
    px = [None] * (w * h)
    for y in range(h):
        for x in range(w):
            if y > h - 44:
                c = scale('#b87848', 1.1 - (x * 3 // 40 % 2) * 0.1)
            else:
                c = scale('#5a3a80' if (x // 20) % 2 else '#523474',
                          0.75 + 0.5 * max(0, 1 - abs(x - w / 2) / (w * 0.6))
                          * (y / h))
            px[y * w + x] = c
    for k in range(w // 20 + 1):
        for y in range(16):
            for x in range(20 - y * 5 // 4):
                q = k * 20 + x + y * 5 // 8
                if q < w:
                    px[(y + 6) * w + q] = rgb([RED, YELLOW, TEAL,
                                               ORANGE][k % 4])
    for y in range(h):
        for x in range(w):
            if min(x, y, w - 1 - x, h - 1 - y) < 5:
                px[y * w + x] = rgb('#d0a850' if min(
                    x, y, w - 1 - x, h - 1 - y) not in (0, 4) else '#6a4a20')
    return px


WHERE = [(137, 192), (186, 182), (88, 182), (235, 192), (40, 192),
         (281, 182)]
_windows = {}


def window_picture(figures, w=320, h=210):
    """Figures ((look, pieces), already waxen or not) in a shop window."""
    from blobber.gfx import Image
    key = repr((figures, w, h))
    if key in _windows:
        return _windows[key]
    px = _window_px(w, h)
    order = sorted(range(min(6, len(figures))), key=lambda i: WHERE[i][1])
    for i in order:
        cx, feet = WHERE[i]
        feet += h - 210
        for dy in range(9):             # a plinth each
            half = 25
            for x in range(cx - half, cx + half):
                y = feet - 2 + dy
                if 0 <= x < w and y < h - 5:
                    px[y * w + x] = rgb('#f4ecd8' if dy < 3 else '#b8a888')
        rows = D.SCALES[2](_trim(S.rows(*figures[i])))
        x0, y0 = cx - len(rows[0]) // 2, feet - len(rows)
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                if c and 5 <= x0 + k < w - 5 and 5 <= y0 + j < h:
                    px[(y0 + j) * w + x0 + k] = rgb(c)
    if len(_windows) > 4:
        _windows.clear()
    img = _windows[key] = Image.from_pixels(w, h, px)
    return img


# What the Maniac would put each of the party in, window by window.
DISPLAYS = {
    'dress': [[('suit', 'ballgown', [RED, WHITE])],
              [('suit', 'gown', [ORANGE, GOLD])],
              [('suit', 'sundress', [GREEN, YELLOW]),
               ('mask', 'sunhat', ['#e8c878', GREEN])],
              [('suit', 'cocktail', [YELLOW, WHITE])],
              [('suit', 'ballgown', [PINK, WHITE])],
              [('suit', 'gown', [PURPLE, SILVER])]],
    'surf': [[('suit', 'wetsuit', [NAVY, RED]),
              ('weapon', 'surfboard', [WHITE, RED])],
             [('suit', 'boardshorts', [ORANGE, TEAL])],
             [('suit', 'wetsuit', [GREEN, YELLOW])],
             [('suit', 'boardshorts', [YELLOW, BLACK])],
             [('suit', 'sundress', [PINK, WHITE]),
              ('mask', 'sunhat', ['#e8c878', PINK])],
             [('suit', 'wetsuit', [BLACK, PURPLE]),
              ('mask', 'divemask', [TEAL, BLACK])]],
    'slumber': [[('suit', 'robe', [RED, WHITE])],
                [('suit', 'pyjamas', [ORANGE, WHITE])],
                [('suit', 'nightgown', [WHITE, GREEN])],
                [('suit', 'pyjamas', [YELLOW, WHITE])],
                [('suit', 'robe', [PINK, WHITE])],
                [('suit', 'nightgown', ['#d0c0f0', PURPLE])]],
}
SHOES = ('boots', 'pumps', [BLACK])


def decor_picture(party, theme='dress'):
    """What becomes of a Squad that loses."""
    out = []
    for c, pieces in zip(party[:6], DISPLAYS[theme]):
        out.append(wax(c.look, pieces + [SHOES]))
    return window_picture(out)


def _title_figures():
    """The title: a window with some familiar faces in it, and him."""
    out = [PEOPLE['maniac']]
    for k, n in enumerate(('Columbia', 'Marmalade')):
        out.append(wax(A.SQUAD[n][0], DISPLAYS['dress'][k]))
    out.append(wax(*A.squad_pieces('Kilowatt')))
    out.append(wax(*MISSING['bea']))
    out.append(wax(A.SQUAD['Fern'][0], DISPLAYS['dress'][2]))
    return out


@picture('sun2_title', 320, 224)
def _p(p):
    return window_picture(_title_figures(), 320, 224)


@picture('decor', 320, 210)
def _p(p):
    return window_picture([wax(*A.squad_pieces(n)) for n in A.SQUAD])


@picture('sun2_icon', 64, 64)
def _p(p):
    """A mannequin's face, in a window."""
    mats(p)
    p.rect(0, 0, 64, 64, 'violet', lum=0.35)
    p.ellipse(32, 60, 26, 14, 'crimson', lum=0.6)
    p.rect(26, 40, 12, 14, 'cream', lum=0.6)
    p.ellipse(32, 27, 18, 18, 'orange', lum=0.5)
    p.ellipse(32, 29, 13, 16, 'cream', lum=0.8)
    p.poly([(18, 22), (46, 22), (42, 10), (22, 10)], 'orange', lum=0.6)
    for s in (-1, 1):
        p.ellipse(32 + s * 6, 29, 3.2, 2, 'sea', lum=0.5)
        p.line(32 + s * 10, 26, 32 + s * 3, 26, 'black', 0.1, 1.4)
    p.ellipse(32, 38, 4, 2, 'crimson', lum=0.6)
    p.line(25, 48, 39, 48, 'wood', 0.4, 1.4)


@picture('lamp', 160, 180)
def _p(p):
    mats(p)
    p.rect(74, 70, 10, 90, 'chrome', lum=0.6)
    p.ellipse(79, 164, 40, 9, 'chrome', lum=0.5)
    p.ellipse(84, 50, 44, 38, 'chrome', lum=0.65)
    p.ellipse(58, 56, 18, 28, 'sunny', lum=0.9)
    p.rect(94, 84, 22, 34, 'crimson', lum=0.55)
    p.line(105, 94, 122, 82, 'black', 0.3, 3)
    p.circle(123, 80, 5, 'raygreen', lum=0.8)
