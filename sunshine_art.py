"""The Sunshine Squad's pictures and textures.  The people, friends and
crooks alike, are paper dolls in the same clothes the party wears;
everything else is painted.  Importing this module registers them all."""

import math
import random

from blobber import doll as D
from blobber import textures as tx
from blobber.art import picture, eye
from blobber.gfx import rgb, mix, scale
from blobber.paint import Painter
from blobber.textures import (texture, T, fbm, overlay, glow_at, plates)

import sunshine_doll as S
from sunshine_rules import (WHITE, BLACK, GREY, RED, ORANGE, YELLOW, GREEN,
                            TEAL, BLUE, NAVY, PURPLE, PINK, BROWN, SILVER,
                            GOLD)

RAMPS = {
    'pinks':  ('#6a2a48', '#a84870', '#e07898', '#f4a8b8', '#ffd8e0'),
    'mint':   ('#1c4a44', '#347a6c', '#5cb09c', '#94d8c4', '#d4f8ec'),
    'sunny':  ('#7a4a08', '#b87818', '#e8a830', '#f8d060', '#fff4b0'),
    'sea':    ('#0c3050', '#18588a', '#2e8cc0', '#60c0e0', '#c0f0f8'),
    'chrome': ('#2a2e38', '#566070', '#8c98a8', '#c4ccd8', '#f4f8fc'),
    'orange': ('#5a1e08', '#9a3c10', '#d8642c', '#f09048', '#ffc890'),
    'gator':  ('#14240c', '#2a4418', '#466a28', '#6c9440', '#a4c870'),
    'violet': ('#1c0c30', '#3a2060', '#5e3a94', '#8c64c8', '#c8a8f0'),
    'cream':  ('#6a5a3c', '#a08c60', '#d0bc8c', '#ece0b8', '#fffcec'),
    'neon':   ('#401040', '#a01880', '#ff40c0', '#ff90e0', '#ffe0f8'),
    'raygreen': ('#0a3010', '#1c7a28', '#40d050', '#90ff90', '#e8ffe0'),
}


def mats(p):
    for name, ramp in RAMPS.items():
        p.material(name, *ramp, glow=name in ('neon', 'raygreen'))
    p.glow |= {'neon', 'raygreen'}


def P(seed=1, w=T, h=T):
    p = Painter(w, h, seed)
    mats(p)
    return p


# ================================================================ people
#
# name: (look, [(kind, shape, colours), ...]).  Each gives three pictures:
# 'x' full length, 'x_face' from the waist up, and 'x_s' to stand in a
# square of the map.

MAN = dict(man=True, hairdo='short', emblem='none', build='man',
           hair='#3a2a20', skin='#f0c8a8', eyes='#4a3a30')
WOMAN = dict(emblem='none')


def man(**kw):
    return dict(MAN, **kw)


def woman(**kw):
    return dict(WOMAN, **kw)


def mans_suit(coat, shirt, tie=None):
    """A gentleman's suit, in pieces the doll knows."""
    return [('legs', 'trousers', [coat]), ('boots', 'pumps', [BLACK]),
            ('suit', 'mansuit', [coat, shirt, tie or RED])]


@S.shape
def mansuit(f, a, b):
    d = S.fill(f.torso(23, 44, 1) | f.arms(24, 43), a)
    for k in range(9):
        for x in range(17 + k // 3, 23 - k // 3):
            d[(x, 23 + k)] = b
    for y in range(24, 32):
        d[(19, y)] = d[(20, y)] = '#a02838'
    d[(20, 35)] = d[(20, 39)] = S.shade(a, 0.6)
    d[(15, 29)] = b
    return [('suit', d)]


@S.shape
def fedora(f, a, b):
    d = S.fill(S.ellipse(20, 6.5, 11, 2) | S.box(14, 0, 25, 6), a)
    d.update(S.fill(S.box(14, 4, 25, 5), b))
    for x in (18, 19, 20, 21):
        d.pop((x, 0), None)
    return [('hat', d)]


@S.shape
def cap(f, a, b):
    d = S.fill(S.box(13, 2, 26, 6) | S.box(12, 7, 27, 8), a)
    d.update(S.fill(S.box(19, 3, 20, 5), b))
    return [('hat', d)]


@S.shape
def shirt(f, a, b):
    d = S.fill(S.scoop(f.torso(23, 44), 2) | f.arms(24, 31), a)
    for y in range(26, 44, 4):
        d[(20, y)] = b
    return [('suit', d)]


@S.shape
def hawaiian(f, a, b):
    d = S.fill(S.scoop(f.torso(23, 45, 1), 3) | f.arms(24, 31), a)
    for (x, y) in list(d):
        if (x * 5 + y * 3) % 13 < 2:
            d[(x, y)] = b
        elif (x * 3 + y * 7) % 23 == 0:
            d[(x, y)] = '#f0c030'
    return [('suit', d)]


@S.shape
def vestjacket(f, a, b):
    d = S.fill(f.torso(23, 44, 1) - S.box(17, 23, 22, 44), a)
    d.update(S.fill(S.box(17, 25, 22, 44), b))
    d.update(S.fill(f.arms(24, 43), b))
    return [('suit', d)]


@S.shape
def tommygun(f, a, b):
    d = S.fill(S.box(24, 40, 38, 42) | S.box(29, 43, 30, 47), a)
    d.update(S.fill(S.ellipse(34, 45, 2.8, 2.8) | S.box(22, 41, 25, 45), b))
    return [('held', d)]


@S.shape
def rollingpin(f, a, b):
    d = S.fill(S.box(31, 34, 34, 48), a)
    d.update(S.fill(S.box(32, 30, 33, 33) | S.box(32, 49, 33, 52), b))
    return [('held', d)]


@S.shape
def satchel(f, a, b):
    d = {}
    for y in range(24, 44):
        x = 25 - (y - 24) // 2
        d[(x, y)] = d[(x + 1, y)] = b
    d.update(S.fill(S.box(7, 42, 17, 51), a))
    d.update(S.fill(S.box(7, 42, 17, 45), S.shade(a, 1.25)))
    d.update(S.fill(S.box(11, 45, 12, 47), GOLD))
    return [('held', d)]


@S.shape
def monocle(f, a, b):
    d = {q: GOLD for q in S.ellipse(23, 13.5, 2.8, 2.8) -
         S.ellipse(23, 13.5, 1.8, 1.8)}
    d.update({(26, y): GOLD for y in range(15, 22)})
    return [('mask', d)]


PEOPLE = {
    # friends
    'dottie': (woman(hair='#f4f0e0', hairdo='bun', lines=True,
                     skin='#dca880', build='petite'),
               [('suit', 'shirt', [TEAL, WHITE]), ('legs', 'trousers',
                                                   [WHITE]),
                ('boots', 'sneakers', [WHITE, RED]),
                ('cape', 'scarf', [ORANGE])]),
    'tailor': (woman(hair='#22202a', hairdo='big', skin='#6a4028',
                     build='curvy'),
               [('suit', 'business', [PURPLE, YELLOW]),
                ('boots', 'pumps', [PURPLE]), ('mask', 'shades', [BLACK])]),
    'gadgetman': (man(hair='#d8602c', build='man', skin='#f8dcc4'),
                  [('legs', 'trousers', [BROWN]),
                   ('boots', 'sneakers', [WHITE, RED]),
                   ('suit', 'shirt', [YELLOW, BROWN]),
                   ('mask', 'goggles', [GREEN])]),
    'doctor': (woman(hair='#22202a', hairdo='ponytail', skin='#c08858'),
               [('suit', 'shirt', [TEAL, WHITE]), ('legs', 'trousers',
                                                   [TEAL]),
                ('cape', 'coat', [WHITE]), ('boots', 'sneakers',
                                            [WHITE, BLUE])]),
    'waitress': (woman(hair='#e868a8', hairdo='curls', build='curvy'),
                 [('suit', 'uniform', [PINK, WHITE]),
                  ('boots', 'sneakers', [WHITE, PINK]),
                  ('mask', 'nursecap', [WHITE, PINK])]),
    'reporter': (woman(hair='#8a3a1c', hairdo='pixie'),
                 [('suit', 'trench', ['#b89868', BROWN]),
                  ('mask', 'fedora', [GREY, BLACK]),
                  ('gizmo', 'camera', [BLACK, SILVER])]),
    'cop': (man(moustache='#3a2a20', build='bigman', skin='#98603c',
                hair='#22202a'),
            [('legs', 'trousers', [NAVY]), ('boots', 'pumps', [BLACK]),
             ('suit', 'shirt', [BLUE, GOLD]), ('mask', 'cap', [NAVY, GOLD]),
             ('belt', 'utility', [BLACK, GOLD])]),
    'paramedic': (man(hair='#f0cc60', skin='#f8dcc4'),
                  [('legs', 'trousers', [NAVY]),
                   ('boots', 'combat', [BLACK, GREY]),
                   ('suit', 'shirt', [WHITE, RED]),
                   ('gizmo', 'bag', [RED, WHITE])]),
    'granny': (woman(hair='#b0b0b8', hairdo='bun', lines=True,
                     build='petite', skin='#f8dcc4'),
               [('suit', 'sundress', ['#a890c8', WHITE]),
                ('cape', 'shortcape', [PINK, WHITE]),
                ('boots', 'pumps', [BROWN])]),
    'artist': (man(hair='#5a3420', beard='#5a3420', build='man'),
               [('suit', 'tee', [BLACK, NAVY]), ('legs', 'trousers', [BLUE]),
                ('boots', 'sneakers', [WHITE, BLACK]),
                ('mask', 'shades', [BLACK])]),
    'manager': (man(hairdo='bald', moustache='#6a6a70', build='bigman'),
                [('legs', 'trousers', [BROWN]), ('boots', 'pumps', [BLACK]),
                 ('suit', 'shirt', [WHITE, GREY]),
                 ('belt', 'sash', [RED])]),
    'guard': (man(hair='#b0b0b8', lines=True, skin='#98603c'),
              [('legs', 'trousers', [GREY]), ('boots', 'combat',
                                              [BLACK, GREY]),
               ('suit', 'shirt', ['#b8c4d0', NAVY]),
               ('mask', 'cap', [GREY, GOLD])]),
    'scientist': (woman(hair='#5a3420', hairdo='bun', skin='#dca880'),
                  [('suit', 'shirt', [PINK, WHITE]), ('legs', 'trousers',
                                                      [BLACK]),
                   ('cape', 'coat', [WHITE]), ('mask', 'shades',
                                               ['#506080']),
                   ('boots', 'pumps', [BLACK])]),
    'doorman': (man(build='bigman', hair='#22202a'),
                [('legs', 'trousers', [RED]), ('boots', 'pumps', [BLACK]),
                 ('suit', 'mansuit', [RED, WHITE]),
                 ('mask', 'cap', [RED, GOLD])]),
    'sal': (man(lines=True, hair='#e8e4e0', skin='#dca880', build='bigman'),
            [('suit', 'hawaiian', [TEAL, WHITE]), ('legs', 'trousers',
                                                   [WHITE]),
             ('boots', 'sandals', [BROWN])]),
    'ranger': (woman(hair='#b0b0b8', hairdo='braids', lines=True,
                     skin='#98603c', build='athletic'),
               [('suit', 'shirt', ['#8a8a58', BROWN]), ('legs', 'trousers',
                                                        ['#6a6a40']),
                ('boots', 'combat', [BROWN, BLACK]),
                ('mask', 'sunhat', ['#c0a868', GREEN])]),
    'hildacell': (woman(hair='#f0cc60', hairdo='braids', build='mighty',
                        skin='#f8dcc4', eyes='#4080c0'),
                  [('suit', 'jumpsuit', [ORANGE, WHITE]),
                   ('boots', 'sneakers', [WHITE, GREY])]),
    # the Family and the rest
    'goon': (man(build='bigman'),
             mans_suit('#4a4a58', WHITE) + [('mask', 'fedora',
                                             ['#4a4a58', BLACK])]),
    'gunsel': (man(moustache='#22202a', hair='#22202a'),
               mans_suit('#6a4a34', YELLOW) + [
                   ('mask', 'fedora', ['#6a4a34', BLACK]),
                   ('weapon', 'raygun', ['#3a3a44', BLACK])]),
    'bruiser': (man(build='bigman', hairdo='bald', skin='#e0b090'),
                [('legs', 'trousers', ['#3a3440']),
                 ('boots', 'combat', [BLACK, GREY]),
                 ('suit', 'shirt', [WHITE, GREY]), ('gloves', 'fists',
                                                    [BROWN, GOLD]),
                 ('belt', 'sash', [BLACK])]),
    'youngster': (man(hair='#22202a', skin='#f8dcc4'),
                  [('suit', 'hawaiian', [PINK, GREEN]), ('legs', 'trousers',
                                                         [WHITE]),
                   ('boots', 'sneakers', [WHITE, TEAL]),
                   ('gizmo', 'pendant', [GOLD])]),
    'moll': (woman(hair='#f4f0e0', hairdo='curls', build='curvy'),
             [('suit', 'gown', [PURPLE, SILVER]), ('gloves', 'long',
                                                   [BLACK]),
              ('weapon', 'tommygun', ['#3a3a44', BROWN])]),
    'silk': (man(build='bigman', hair='#22202a', skin='#c08858'),
             mans_suit('#203858', '#22202a') + [('mask', 'shades',
                                                 [BLACK])]),
    'henchman': (man(),
                 [('suit', 'jumpsuit', [PURPLE, YELLOW]),
                  ('boots', 'combat', [BLACK, YELLOW]),
                  ('mask', 'helmet', [YELLOW, PURPLE]),
                  ('weapon', 'raygun', [SILVER, GREEN])]),
    'hilda': (woman(hair='#f0cc60', hairdo='braids', build='mighty',
                    skin='#f8dcc4', eyes='#4080c0'),
              [('suit', 'scale', [SILVER, NAVY]), ('legs', 'plated',
                                                   [GREY, NAVY]),
               ('boots', 'combat', [BLACK, GREY]),
               ('gloves', 'fists', [GREY, SILVER]),
               ('mask', 'tiara', [SILVER, RED]),
               ('gizmo', 'satchel', [BROWN, '#5a3a20'])]),
    'mama': (woman(hair='#22202a', hairdo='big', build='statuesque',
                   skin='#dca880', lips='#c01030'),
             [('suit', 'gown', [BLACK, RED]), ('gloves', 'long', [RED]),
              ('cape', 'shortcape', [WHITE, WHITE]),
              ('gizmo', 'pendant', [RED]),
              ('weapon', 'tommygun', [GOLD, BROWN])]),
    'mamaold': (woman(hair='#b0b0b8', hairdo='bun', build='petite',
                      skin='#dca880', lines=True),
                [('suit', 'sundress', [BLACK, GREY]),
                 ('cape', 'shortcape', [BLACK, BLACK]),
                 ('boots', 'pumps', [BLACK]),
                 ('weapon', 'rollingpin', ['#d8b078', BROWN])]),
    'vandergeist': (man(hairdo='bald', beard='#e8e4e0', lines=True,
                        skin='#f8dcc4'),
                    [('legs', 'trousers', [BLACK]), ('boots', 'pumps',
                                                     [BLACK]),
                     ('suit', 'mansuit', [PURPLE, WHITE]),
                     ('cape', 'coat', [WHITE]), ('mask', 'monocle',
                                                 [GOLD])]),
}


# ------------------------------------------------- the Squad, as published

SQUAD = {
    'Columbia': (dict(build='mighty', skin='#f0c8a8', hair='#5a3420',
                      hairdo='long', eyes='#3868d0', emblem='star'),
                 dict(suit='leo_long', legs='tights', boots='kneeboots',
                      gloves='gauntlets', cape='flagcape', mask='starmask',
                      belt='buckle', weapon='flagstaff', gizmo='wristradio'),
                 {'leo_long': [NAVY, WHITE], 'gauntlets': [RED, WHITE],
                  'buckle': [WHITE, RED], 'tights': [WHITE],
                  'flagstaff': [WHITE, RED]}),
    'Marmalade': (dict(build='athletic', skin='#dca880', hair='#d8602c',
                       hairdo='curls', eyes='#2a8a4a', emblem='paw'),
                  dict(suit='catsuit', boots='ankleboots',
                       gloves='clawgloves', mask='catears', belt='tail'),
                  {'ankleboots': [ORANGE, WHITE], 'catears': [ORANGE, WHITE]}
                  ),
    'Fern': (dict(build='statuesque', skin='#6a4028', hair='#22202a',
                  hairdo='big', eyes='#c89020', emblem='flower'),
             dict(suit='twopiece', legs='leaflegs', boots='sandals',
                  gloves='leafcuffs', mask='wreath', cape='leafcape'),
             {'sandals': [GOLD], 'leafcape': [GREEN, YELLOW],
              'wreath': [GREEN, YELLOW]}),
    'Kilowatt': (dict(build='statuesque', skin='#98603c', hair='#f0cc60',
                      hairdo='pixie', eyes='#8040c0', emblem='bolt'),
                 dict(suit='bodysuit', boots='combatboots',
                      gloves='workgloves', mask='visor', belt='buckle'),
                 {'combatboots': [BLACK, YELLOW], 'visor': [YELLOW],
                  'buckle': [BLACK, YELLOW]}),
    'Calamine': (dict(build='curvy', skin='#f8dcc4', hair='#e868a8',
                      hairdo='ponytail', eyes='#3868d0', emblem='cross'),
                 dict(suit='nurse', legs='stripes', boots='ankleboots',
                      gloves='shortgloves', mask='nursecap', belt='medbelt',
                      gizmo='medkit'),
                 {'ankleboots': [WHITE, RED]}),
    'Midnight Rose': (dict(build='petite', skin='#c08858', hair='#22202a',
                           hairdo='bob', eyes='#707888', emblem='rose'),
                      dict(suit='strapless', legs='fishnets', boots='pumps',
                           gloves='longgloves', cape='longcape',
                           mask='tophat', weapon='magicstaff'),
                      {'magicstaff': [BLACK, PURPLE]}),
}


def squad_pieces(name, tone=None):
    from blobber.rules import ITEMS
    look, wear, dyes = SQUAD[name]
    out = []
    for s in ('suit', 'legs', 'boots', 'gloves', 'cape', 'mask', 'belt',
              'weapon', 'gizmo'):
        iid = wear.get(s)
        if iid:
            cols = dyes.get(iid) or ITEMS[iid]['colours']
            if tone:
                cols = [D.blend(x, tone, 0.45) for x in cols]
            out.append((s, ITEMS[iid]['shape'], list(cols)))
    return dict(look), out


def _trim(rows):
    while rows and not any(rows[0]):
        rows = rows[1:]
    while rows and not any(rows[-1]):
        rows = rows[:-1]
    return rows


def full(look, pieces, size=3):
    return D.image(_trim(S.rows(look, pieces)), size)


def face(look, pieces):
    """From the waist up, four times the doll's size."""
    r = _trim(S.rows(look, pieces)[:S.ROOM + 38])
    return D.image(r[-46:], 4)


def _register(name, look, pieces):
    @picture(name, 120, 216)
    def _full(p):
        return full(look, pieces)

    @picture(name + '_face', 160, 160)
    def _face(p):
        return face(look, pieces)

    @picture(name + '_s', 80, 144, height=0.74)
    def _sprite(p):
        return D.image(_trim(S.rows(look, pieces)), 2)


for _name, (_look, _pieces) in PEOPLE.items():
    _register(_name, _look, _pieces)


def _duplicate(name):
    look, pieces = squad_pieces(name, '#8898a8')
    look.update(skin='#a8b4c0', hair=D.blend(look['hair'], '#607080', 0.5),
                eyes='#ff3020', lips='#607080')
    return look, pieces


for _n in ('Columbia', 'Marmalade', 'Kilowatt'):
    _register('dup_' + _n.lower(), *_duplicate(_n))
for _n in SQUAD:
    _register('sq_' + _n.lower().replace(' ', '_'), *squad_pieces(_n))


@picture('colossal', 160, 224)
def _p(p):
    """The giant robot, seen from about the third floor."""
    look, pieces = _duplicate('Marmalade')
    r = _trim(S.rows(look, pieces))
    img = D.image(r[:38], 6)
    return img


# where each of the party stands in the group picture, in marching order:
# the middle of her, and her feet
STAND = [(176, 186), (132, 194), (98, 186), (230, 172), (44, 180),
         (278, 194)]
_groups = {}


def group_picture(dressed, big=None, sunny=False):
    """The Squad together.  dressed: (look, pieces) for each of them; big:
    which one is fifty feet tall; sunny: on the beach, for the title."""
    from blobber.gfx import Image
    key = repr((dressed, big, sunny))
    if key in _groups:
        return _groups[key]
    w, h = 320, 224 if sunny else 210
    px = list(_beach()) if sunny else [None] * (w * h)
    down = h - 210
    back = [i for i in (4, 5, 2, 3, 1, 0) if i < len(dressed)]
    if big is not None and big != 2:
        back.remove(big)
        back.insert(0, big)
    for i in back:
        size = 3 if i == big else 2
        rows = D.SCALES[size](_trim(S.rows(*dressed[i])))
        x0 = STAND[i][0] - len(rows[0]) // 2
        y0 = max(STAND[i][1] + (40 if i == big else 0) - len(rows), 2) + down
        for j, row in enumerate(rows):
            for k, c in enumerate(row):
                x, y = x0 + k, y0 + j
                if c and 0 <= x < w and 0 <= y < h:
                    px[y * w + x] = rgb(c)
    if len(_groups) > 4:
        _groups.clear()
    img = _groups[key] = Image.from_pixels(w, h, px)
    return img


def squad_picture(party, sunny=False):
    """The group picture of a party, as they're dressed now."""
    tall = [i for i, c in enumerate(party[:6]) if c.pow.get('growth')]
    return group_picture([(S.look_of(c), S.pieces_of(c))
                          for c in party[:6]],
                         tall[0] if tall else None, sunny)


@picture('whole_squad', 320, 210)
def _p(p):
    """The six who start the game, as they start it."""
    return group_picture([squad_pieces(n) for n in SQUAD], 2)


_sky = []


def _beach():
    if _sky:
        return _sky
    for y in range(224):
        for x in range(320):
            a = math.atan2(y - 150, x - 160)
            ray = int((a + math.pi) / (2 * math.pi) * 28) % 2
            d = math.hypot(x - 160, y - 150)
            c = rgb('#f8c838' if ray else '#f09828')
            if d < 70:
                c = rgb('#fff0a0')
            elif d < 76:
                c = rgb('#ffffff')
            if y > 178:
                c = rgb('#2e8cc0' if (y // 4) % 2 else '#60c0e0')
            if y > 200:
                c = rgb('#f0dca0' if (x * 3 + y * 5) % 11 else '#d0b878')
            elif (x % 5 == 2 and y % 5 == 2) and d > 76 and y <= 178:
                c = mix(c, '#c83048', 0.5)
            _sky.append(c)
    return _sky


@picture('sun_title', 320, 224)
def _p(p):
    return group_picture([squad_pieces(n) for n in SQUAD], 2, True)


@picture('sun_icon', 64, 64)
def _p(p):
    mats(p)
    p.rect(2, 2, 60, 60, 'sea', lum=0.55, grad=0.3)
    for k in range(12):
        a = k * math.pi / 6
        p.limb(32 + 18 * math.cos(a), 32 + 18 * math.sin(a),
               32 + 27 * math.cos(a), 32 + 27 * math.sin(a), 3, 1, 'sunny')
    p.circle(32, 32, 17, 'sunny', bias=0.15)
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = 12 if k % 2 == 0 else 5
        pts.append((32 + r * math.cos(a), 32 + r * math.sin(a)))
    p.poly(pts, 'crimson', lum=0.6)


@picture('sun_ornament', 34, 26)
def _p(p):
    mats(p)
    for k in range(9):
        a = math.pi + k * math.pi / 8
        p.limb(17 + 8 * math.cos(a), 16 + 8 * math.sin(a),
               17 + 14 * math.cos(a), 16 + 14 * math.sin(a), 2, 1, 'sunny')
    p.circle(17, 15, 8, 'sunny', bias=0.15)
    p.circle(14, 14, 1, 'black', lum=0.1)
    p.circle(20, 14, 1, 'black', lum=0.1)
    p.chain([(14, 17), (17, 19), (20, 17)], 0.7, 0.7, 'crimson')


# ============================================================== monsters

@picture('labrat', 160, 150)
def _p(p):
    mats(p)
    p.chain([(122, 124), (146, 118), (152, 92), (142, 76)], 5, 1.5, 'pinks')
    p.ellipse(92, 108, 44, 32, 'white', tex=0.15)
    p.ellipse(52, 94, 28, 25, 'white', tex=0.15)
    p.ellipse(27, 104, 16, 11, 'white')
    p.circle(13, 106, 4.5, 'pinks')
    for x in (42, 68):
        p.ellipse(x, 68, 11, 13, 'pinks')
    eye(p, 38, 92, 5)
    for x in (48, 112):
        p.ellipse(x, 140, 13, 5, 'pinks')
    # a tag on one ear, and an unfortunate glow
    p.rect(70, 70, 10, 8, 'sunny', lum=0.7)
    p.ellipse(100, 92, 10, 6, 'raygreen', lum=0.6)
    p.ellipse(118, 108, 6, 8, 'raygreen', lum=0.5)


@picture('drone', 150, 130)
def _p(p):
    mats(p)
    for x in (26, 124):
        p.ellipse(x, 30, 24, 5, 'chrome', lum=0.85)
        p.rect(x - 2, 30, 4, 16, 'iron')
        p.limb(x, 46, 75, 62, 4, 6, 'chrome')
    p.ellipse(75, 66, 34, 22, 'chrome', bias=0.05)
    p.ellipse(75, 74, 30, 14, 'sea', lum=0.4)
    eye(p, 75, 72, 9)
    p.rect(70, 88, 10, 18, 'iron', lum=0.5)
    p.rect(72, 104, 6, 8, 'raygreen', lum=0.8)


@picture('guardbot', 150, 190)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.rect(75 + s * 26 - 14, 150, 28, 32, 'black', lum=0.4, gradx=-0.4)
        for k in range(4):
            p.circle(75 + s * 26, 154 + k * 8, 5, 'iron')
        p.limb(75 + s * 42, 74, 75 + s * 60, 118, 9, 8, 'chrome')
        p.ellipse(75 + s * 60, 126, 11, 12, 'iron')
        p.ellipse(75 + s * 40, 70, 15, 13, 'orange')
    p.rect(38, 62, 74, 88, 'chrome', lum=0.6, gradx=-0.5)
    p.rect(38, 104, 74, 8, 'orange', lum=0.6)
    p.rect(54, 74, 42, 20, 'shadow', lum=0.1)
    for k in range(4):
        p.rect(58 + k * 9, 78, 6, 12, 'raygreen', lum=0.4 + 0.15 * k)
    p.ellipse(75, 40, 24, 21, 'chrome', bias=0.05)
    p.rect(54, 34, 42, 10, 'shadow', lum=0.08)
    eye(p, 66, 39, 4)
    eye(p, 84, 39, 4)
    p.line(75, 20, 75, 6, 'iron', 0.6, 2)
    p.circle(75, 6, 4, 'crimson')


@picture('warbot', 180, 214)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.limb(90 + s * 24, 140, 90 + s * 34, 196, 15, 12, 'violet')
        p.ellipse(90 + s * 38, 204, 20, 8, 'iron')
        p.limb(90 + s * 54, 76, 90 + s * 66, 134, 15, 12, 'violet')
        p.ellipse(90 + s * 54, 66, 24, 19, 'sunny')
        for k in (-1, 1):
            p.limb(90 + s * 66 + k * 7, 140, 90 + s * 66 + k * 9, 162, 5, 2,
                   'iron')
    p.poly([(44, 56), (136, 56), (122, 146), (58, 146)], 'violet', lum=0.55,
           gradx=-0.4)
    p.circle(90, 92, 17, 'iron')
    p.circle(90, 92, 12, 'raygreen', lum=0.75)
    p.ellipse(90, 36, 25, 23, 'violet', bias=0.05)
    p.poly([(66, 30), (114, 30), (108, 44), (72, 44)], 'shadow', lum=0.08)
    eye(p, 80, 37, 5)
    eye(p, 100, 37, 5)
    for s in (-1, 1):
        p.limb(90 + s * 20, 22, 90 + s * 38, 4, 5, 1, 'sunny')


@picture('creeper', 160, 190)
def _p(p):
    mats(p)
    p.poly([(52, 148), (108, 148), (100, 188), (60, 188)], 'orange',
           lum=0.5, gradx=-0.3)
    p.rect(48, 142, 64, 10, 'orange', lum=0.6)
    for (x, y, r) in ((20, 70, 7), (140, 60, 7), (12, 120, 6),
                      (150, 116, 6)):
        p.chain([(80, 144), ((80 + x) / 2, y + 36), (x, y)], r, 3, 'leaf')
        p.ellipse(x, y, 12, 7, 'leaf', bias=0.1)
    p.limb(80, 144, 80, 70, 9, 7, 'leaf')
    for k in range(9):
        a = k * 2 * math.pi / 9
        p.ellipse(80 + 34 * math.cos(a), 54 + 30 * math.sin(a), 17, 14,
                  'crimson', tex=0.1)
    p.circle(80, 54, 24, 'pinks')
    p.ellipse(80, 62, 17, 10, 'shadow', lum=0.05)
    for k in range(6):
        p.poly([(65 + k * 5, 54), (70 + k * 5, 54), (67 + k * 5, 61)],
               'white', lum=0.9)
        p.poly([(66 + k * 5, 71), (71 + k * 5, 71), (68 + k * 5, 64)],
               'white', lum=0.8)
    eye(p, 70, 42, 4, 'eyegold')
    eye(p, 90, 42, 4, 'eyegold')


@picture('spill', 160, 130)
def _p(p):
    mats(p)
    p.ellipse(80, 100, 72, 24, 'raygreen', lum=0.4)
    p.ellipse(78, 78, 50, 40, 'raygreen', lum=0.5, tex=0.12)
    p.ellipse(62, 52, 24, 22, 'raygreen', lum=0.65)
    p.limb(116, 76, 146, 44, 10, 5, 'raygreen', lum=0.55)
    p.ellipse(66, 78, 20, 10, 'shadow', lum=0.1)
    for (x, y, r) in ((104, 60, 6), (92, 96, 8), (44, 94, 5), (118, 92, 4)):
        p.circle(x, y, r, 'raygreen', lum=0.9)
    eye(p, 54, 50, 6, 'eyegold')
    eye(p, 74, 48, 6, 'eyegold')
    p.rect(112, 100, 7, 18, 'glass', lum=0.8)


@picture('gator', 180, 110)
def _p(p):
    mats(p)
    p.chain([(116, 66), (150, 70), (174, 56)], 18, 3, 'gator', tex=0.2)
    p.ellipse(100, 70, 46, 22, 'gator', tex=0.25)
    p.ellipse(100, 84, 42, 10, 'cream', lum=0.55)
    p.limb(64, 66, 10, 72, 17, 9, 'gator', tex=0.2)
    p.limb(62, 80, 14, 88, 10, 6, 'gator', bias=-0.1)
    for k in range(8):
        p.poly([(14 + k * 6, 77), (18 + k * 6, 77), (16 + k * 6, 84)],
               'white', lum=0.95)
    for k in range(7):
        p.poly([(66 + k * 14, 52), (76 + k * 14, 52), (70 + k * 14, 42)],
               'gator', lum=0.35)
    eye(p, 56, 52, 5, 'eyegold')
    for x in (72, 124):
        p.limb(x, 82, x - 6, 102, 9, 6, 'gator')
        p.ellipse(x - 10, 104, 12, 4, 'gator')


@picture('snapper', 220, 170)
def _p(p):
    mats(p)
    p.chain([(150, 112), (190, 110), (214, 84)], 28, 4, 'gator', tex=0.2)
    p.ellipse(130, 112, 62, 36, 'gator', tex=0.25)
    p.ellipse(130, 136, 56, 16, 'cream', lum=0.5)
    p.poly([(78, 66), (4, 34), (2, 58), (76, 96)], 'gator', lum=0.55)
    p.poly([(78, 104), (8, 118), (10, 136), (80, 132)], 'gator', lum=0.4)
    p.poly([(76, 92), (14, 62), (18, 116), (78, 108)], 'crimson', lum=0.3)
    for k in range(9):
        x = 10 + k * 7
        p.poly([(x, 58 + k * 3.6), (x + 6, 61 + k * 3.6), (x + 2, 76 + k * 3)],
               'white', lum=0.95)
        p.poly([(x, 120 - k * 1.4), (x + 6, 119 - k * 1.4), (x + 3, 104)],
               'white', lum=0.85)
    for k in range(8):
        p.poly([(80 + k * 16, 84), (94 + k * 16, 84), (86 + k * 16, 66)],
               'gator', lum=0.3)
    eye(p, 70, 62, 8, 'eyegold')
    # a clock that went down with somebody's captain
    p.circle(126, 120, 11, 'gold')
    p.circle(126, 120, 8, 'white', lum=0.9)
    p.line(126, 120, 126, 114, 'black', 0.1, 1.5)
    p.line(126, 120, 131, 122, 'black', 0.1, 1.5)
    for x in (94, 160):
        p.limb(x, 136, x - 8, 160, 13, 8, 'gator')
        p.ellipse(x - 14, 163, 17, 5, 'gator')


@picture('gatorman', 160, 210)
def _p(p):
    mats(p)
    p.chain([(96, 150), (134, 170), (154, 200)], 13, 3, 'gator')
    for s in (-1, 1):
        p.limb(80 + s * 15, 140, 80 + s * 20, 194, 14, 10, 'gator', tex=0.2)
        p.ellipse(80 + s * 24, 202, 18, 6, 'gator')
        p.limb(80 + s * 34, 78, 80 + s * 52, 136, 13, 10, 'gator', tex=0.2)
        for k in (-1, 0, 1):
            p.limb(80 + s * 54 + k * 6, 142, 80 + s * 56 + k * 7, 154, 3, 1,
                   'white')
    p.ellipse(80, 102, 38, 46, 'gator', tex=0.2)
    p.ellipse(80, 108, 24, 38, 'cream', lum=0.55)
    p.rect(50, 138, 60, 18, 'blue', lum=0.45)
    p.ellipse(80, 42, 28, 24, 'gator', tex=0.15)
    p.ellipse(80, 58, 22, 14, 'gator', bias=0.1)
    p.rect(60, 62, 40, 5, 'shadow', lum=0.08)
    for k in range(6):
        p.poly([(61 + k * 7, 62), (66 + k * 7, 62), (63 + k * 7, 70)],
               'white', lum=0.95)
    for s in (-1, 1):
        p.circle(80 + s * 16, 24, 8, 'gator')
        eye(p, 80 + s * 16, 24, 5, 'eyegold')
        p.circle(80 + s * 6, 50, 1.8, 'shadow', lum=0.0)


@picture('mascot', 160, 210)
def _p(p):
    """Gus Gator, who used to sing every hour on the hour."""
    mats(p)
    for s in (-1, 1):
        p.limb(80 + s * 20, 150, 80 + s * 24, 190, 14, 12, 'gator')
        p.ellipse(80 + s * 28, 200, 22, 8, 'crimson')
        p.limb(80 + s * 40, 92, 80 + s * 62, 60 if s > 0 else 128, 11, 9,
               'gator')
        p.circle(80 + s * 64, 54 if s > 0 else 134, 13, 'white')
    p.ellipse(80, 116, 44, 46, 'gator')
    p.ellipse(80, 122, 30, 36, 'sunny', lum=0.6)
    p.poly([(58, 84), (102, 84), (80, 96)], 'crimson', lum=0.6)
    p.circle(80, 88, 5, 'crimson', lum=0.8)
    p.ellipse(80, 46, 36, 28, 'gator')
    p.ellipse(80, 60, 32, 16, 'gator', bias=0.12)
    p.rect(52, 62, 56, 10, 'shadow', lum=0.08)
    for k in range(7):
        p.rect(54 + k * 8, 62, 6, 5, 'white', lum=0.95)
    for s in (-1, 1):
        p.circle(80 + s * 15, 28, 12, 'white', lum=0.95)
        eye(p, 80 + s * 15, 29, 6)
    # the plush has worn away on one side
    p.ellipse(106, 110, 13, 20, 'iron', lum=0.4)
    for k in range(4):
        p.line(97, 98 + k * 8, 115, 100 + k * 8, 'chrome', 0.8, 1.5)
    p.rect(58, 8, 44, 8, 'sea', lum=0.5)
    p.rect(64, -6, 32, 16, 'sea', lum=0.6)


@picture('exosuit', 190, 222)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.limb(95 + s * 26, 146, 95 + s * 34, 202, 17, 15, 'chrome')
        p.ellipse(95 + s * 40, 212, 24, 9, 'violet')
        p.limb(95 + s * 58, 78, 95 + s * 74, 142, 15, 14, 'chrome')
        p.ellipse(95 + s * 58, 66, 27, 22, 'violet')
        p.ellipse(95 + s * 76, 152, 17, 16, 'violet')
        p.circle(95 + s * 76, 154, 7, 'raygreen', lum=0.8)
    p.poly([(42, 58), (148, 58), (128, 154), (62, 154)], 'chrome', lum=0.6,
           gradx=-0.4)
    p.poly([(62, 72), (128, 72), (95, 118)], 'violet', lum=0.5)
    p.circle(95, 88, 13, 'raygreen', lum=0.75)
    p.rect(64, 136, 62, 9, 'sunny', lum=0.6)
    # the doctor himself, under glass
    p.ellipse(95, 38, 33, 34, 'sea', lum=0.35)
    p.ellipse(95, 40, 17, 20, 'skin')
    p.ellipse(95, 54, 13, 10, 'white', lum=0.85)
    for s in (-1, 1):
        p.circle(95 + s * 7, 36, 2, 'black', lum=0.1)
        p.line(95 + s * 3, 31, 95 + s * 12, 28, 'white', 0.8, 2)
    p.line(74, 18, 84, 10, 'white', 0.95, 3)
    p.rect(58, 62, 74, 8, 'violet', lum=0.6)


# ---------------------------------------------------- things in the squares

@picture('palmtree', 110, 170, height=1.35)
def _p(p):
    mats(p)
    p.chain([(54, 168), (50, 120), (58, 70), (56, 44)], 7, 5, 'cream',
            tex=0.2)
    for k in range(9):
        p.line(48, 60 + k * 12, 62, 58 + k * 12, 'wood', 0.35, 1.5)
    for (x, y) in ((6, 40), (14, 14), (44, 2), (78, 6), (104, 30), (100, 62),
                   (10, 66)):
        p.chain([(56, 40), ((56 + x) / 2, (40 + y) / 2 - 12), (x, y)], 6, 2,
                'leaf', tex=0.2)
    for s in (-5, 5):
        p.circle(56 + s, 48, 6, 'wood')


@picture('deckchair', 80, 50, height=0.34)
def _p(p):
    mats(p)
    p.poly([(8, 12), (22, 8), (38, 34), (74, 34), (74, 40), (34, 40)],
           'orange', lum=0.6)
    for x in (30, 68):
        p.line(x, 38, x, 50, 'chrome', 0.7, 2.5)


@picture('sun_desk', 90, 70, height=0.42)
def _p(p):
    mats(p)
    p.rect(6, 34, 78, 36, 'wood', lum=0.5, gradx=-0.3)
    p.rect(2, 28, 86, 7, 'wood', lum=0.7)
    p.rect(24, 4, 34, 24, 'cream', lum=0.6)
    p.rect(28, 7, 26, 16, 'raygreen', lum=0.35)
    p.rect(62, 20, 14, 8, 'crimson', lum=0.6)


@picture('squadcar', 130, 70, height=0.5)
def _p(p):
    mats(p)
    p.rect(8, 30, 114, 24, 'white', lum=0.8, grad=-0.3)
    p.poly([(32, 30), (44, 12), (88, 12), (102, 30)], 'black', lum=0.45)
    p.poly([(38, 28), (47, 15), (64, 15), (64, 28)], 'sea', lum=0.8)
    p.poly([(68, 28), (68, 15), (86, 15), (95, 28)], 'sea', lum=0.8)
    p.rect(46, 34, 40, 14, 'blue', lum=0.6)
    p.rect(56, 6, 9, 6, 'crimson', lum=0.8)
    p.rect(66, 6, 9, 6, 'sea', lum=0.8)
    for x in (32, 98):
        p.circle(x, 56, 12, 'black')
        p.circle(x, 56, 5, 'chrome')


@picture('wreckage', 100, 56, height=0.38)
def _p(p):
    mats(p)
    p.poly([(4, 54), (20, 18), (40, 24), (60, 8), (84, 30), (98, 54)],
           'chrome', lum=0.4)
    for (x, y, m) in ((22, 34, 'crimson'), (40, 40, 'sunny'),
                      (58, 26, 'mint'), (70, 42, 'pinks'), (34, 22, 'sea'),
                      (80, 46, 'orange'), (50, 48, 'white')):
        p.rect(x, y, 12, 8, m, lum=0.6, gradx=-0.3)


@picture('labbench', 110, 76, height=0.46)
def _p(p):
    mats(p)
    p.rect(4, 38, 102, 36, 'chrome', lum=0.5, gradx=-0.3)
    p.rect(0, 32, 110, 7, 'white', lum=0.85)
    for (x, m, h) in ((16, 'raygreen', 18), (34, 'pinks', 24),
                      (54, 'sea', 14), (84, 'orange', 22)):
        p.ellipse(x, 28, 8, 7, m, lum=0.6)
        p.rect(x - 2, 30 - h, 5, h - 6, 'glass', lum=0.85)
    p.chain([(34, 8), (48, 4), (54, 16)], 1.5, 1.5, 'glass')


@picture('potplant', 60, 80, height=0.45)
def _p(p):
    mats(p)
    p.poly([(16, 54), (44, 54), (40, 78), (20, 78)], 'orange', lum=0.5)
    for k in range(7):
        a = math.pi + k * math.pi / 6
        p.chain([(30, 54), (30 + 14 * math.cos(a), 34 + 14 * math.sin(a)),
                 (30 + 26 * math.cos(a), 34 + 20 * math.sin(a))], 4, 2,
                'leaf')


@picture('cardtable', 100, 64, height=0.38)
def _p(p):
    mats(p)
    p.rect(46, 30, 8, 32, 'wood', lum=0.4)
    p.ellipse(50, 28, 46, 12, 'wood')
    p.ellipse(50, 26, 42, 10, 'leaf', lum=0.4)
    for (x, y) in ((24, 24), (38, 30), (60, 22), (74, 28)):
        p.rect(x, y - 2, 8, 5, 'white', lum=0.95)
    p.ellipse(50, 25, 6, 3, 'gold')


@picture('gatorstatue', 110, 150, height=0.95)
def _p(p):
    mats(p)
    p.rect(20, 124, 70, 26, 'cream', lum=0.5, gradx=-0.3)
    p.ellipse(55, 96, 28, 32, 'gator')
    p.ellipse(55, 100, 18, 26, 'sunny', lum=0.55)
    p.ellipse(55, 46, 26, 22, 'gator')
    p.ellipse(55, 58, 22, 11, 'gator', bias=0.1)
    p.rect(38, 60, 34, 6, 'shadow', lum=0.1)
    for s in (-1, 1):
        p.circle(55 + s * 11, 30, 7, 'white', lum=0.9)
        p.circle(55 + s * 11, 31, 3, 'black', lum=0.1)
        p.limb(55 + s * 26, 84, 55 + s * 44, 60, 7, 6, 'gator')


@picture('tube', 70, 140, height=0.82)
def _p(p):
    """A stasis tube, with somebody's outline in it."""
    mats(p)
    p.rect(8, 118, 54, 22, 'chrome', lum=0.5, gradx=-0.4)
    p.rect(8, 0, 54, 14, 'chrome', lum=0.55, gradx=-0.4)
    p.rect(12, 14, 46, 104, 'sea', lum=0.5, gradx=-0.4)
    p.ellipse(35, 42, 8, 10, 'sea', lum=0.2)
    p.poly([(24, 54), (46, 54), (42, 112), (28, 112)], 'sea', lum=0.2)
    p.rect(17, 18, 3, 94, 'white', lum=0.9)


@picture('locker', 64, 80, height=0.5)
def _p(p):
    mats(p)
    p.rect(8, 6, 48, 72, 'chrome', lum=0.55, gradx=-0.4)
    p.rect(31, 6, 2, 72, 'shadow', lum=0.2)
    for x in (14, 38):
        for k in range(4):
            p.rect(x, 14 + k * 4, 12, 2, 'shadow', lum=0.2)
    p.rect(26, 40, 4, 8, 'sunny')


@picture('locker_open', 64, 80, height=0.5)
def _p(p):
    mats(p)
    p.rect(8, 6, 48, 72, 'shadow', lum=0.15)
    p.rect(8, 6, 48, 3, 'chrome', lum=0.6)
    p.rect(8, 75, 48, 3, 'chrome', lum=0.5)
    p.poly([(0, 10), (8, 6), (8, 78), (0, 80)], 'chrome', lum=0.6)
    p.poly([(64, 10), (56, 6), (56, 78), (64, 80)], 'chrome', lum=0.45)
    p.rect(8, 40, 48, 3, 'chrome', lum=0.4)


# ============================================================== textures

def plain(seed, base, grain=0.1):
    """A painted wall, very slightly uneven."""
    n = fbm(random.Random(seed))
    return [scale(base, 1 - grain / 2 + grain * v) for v in n]


def band(px, y0, y1, colour):
    for y in range(y0, y1):
        for x in range(T):
            px[y * T + x] = rgb(colour)
    return px


def tiles(seed, a, b, size=16, line=None, grain=0.1):
    n = fbm(random.Random(seed))
    px = []
    for y in range(T):
        for x in range(T):
            c = a if (x // size + y // size) % 2 else b
            f = 1 - grain / 2 + grain * n[y * T + x]
            if line and (x % size == 0 or y % size == 0):
                c = line
            px.append(scale(c, f))
    return px


def door(px, m='chrome', x0=12, x1=52, y0=8, window=True, trim='orange'):
    p = P(3)
    p.rect(x0 - 3, y0 - 3, x1 - x0 + 6, T - y0 + 3, trim, lum=0.4)
    p.rect(x0, y0, x1 - x0, T - y0, m, lum=0.6, gradx=-0.3)
    p.rect(31, y0, 2, T - y0, 'shadow', lum=0.2)
    if window:
        for x in (x0 + 4, 36):
            p.rect(x, y0 + 8, 12, 14, 'sea', lum=0.7, gradx=-0.4)
    p.rect(28, 38, 2, 8, 'gold', lum=0.8)
    p.rect(34, 38, 2, 8, 'gold', lum=0.8)
    return overlay(px, p)


def lamp(px, y=10, col='#ff3020'):
    for yy in range(2, 6):
        for x in range(28, 36):
            px[yy * T + x] = rgb(col)
    glow_at(px, 32, 4, 14, col, 0.5)
    return px


# The beach house.

@texture('hq_wall')
def _t():
    px = plain(1001, '#9ad0c8')
    band(px, 40, 43, '#f09048')
    band(px, 43, 64, '#4c9c98')
    band(px, 60, 64, '#2c6868')
    return px


@texture('hq_window')
def _t():
    px = list(tx.get('hq_wall'))
    p = P(1002)
    p.rect(6, 8, 52, 30, 'white', lum=0.9)
    p.rect(9, 11, 46, 14, 'sea', lum=0.9)
    p.rect(9, 24, 46, 7, 'sea', lum=0.55)
    p.rect(9, 31, 46, 5, 'sunny', lum=0.85)
    p.circle(44, 17, 4, 'sunny', lum=0.95)
    p.rect(31, 11, 2, 25, 'white', lum=0.9)
    return overlay(px, p)


@texture('hq_door')
def _t():
    return door(list(tx.get('hq_wall')), 'white')


@texture('hq_den')
def _t():
    px = plates(1003, '#5a6878', '#202830', cols=(32, 32), rows=(32, 32))
    p = P(1004)
    p.rect(8, 8, 48, 26, 'shadow', lum=0.1)
    for k in range(5):
        p.line(8, 12 + k * 5, 56, 12 + k * 5, 'raygreen', 0.4, 1)
        p.line(12 + k * 10, 8, 12 + k * 10, 34, 'raygreen', 0.4, 1)
    p.circle(32, 20, 6, 'crimson', lum=0.7)
    p.rect(6, 40, 52, 12, 'chrome', lum=0.5)
    for k in range(8):
        p.rect(10 + k * 6, 44, 3, 3, ['crimson', 'sunny', 'raygreen'][k % 3],
               lum=0.8)
    return overlay(px, p)


@texture('hq_closet')
def _t():
    px = plain(1005, '#c8a078')
    p = P(1006)
    p.rect(2, 6, 60, 54, 'shadow', lum=0.2)
    p.rect(2, 10, 60, 2, 'chrome', lum=0.8)
    for k, m in enumerate(['crimson', 'sea', 'sunny', 'leaf', 'violet',
                           'orange', 'pinks', 'white']):
        x = 6 + k * 7
        p.poly([(x, 13), (x + 5, 13), (x + 6, 40 + (k % 3) * 5),
                (x - 1, 40 + (k % 3) * 5)], m, lum=0.6, gradx=-0.3)
    for k in range(5):
        p.ellipse(9 + k * 12, 57, 5, 2.5, ['crimson', 'white', 'black'][k % 3])
    return overlay(px, p)


@texture('hq_map')
def _t():
    px = list(tx.get('hq_wall'))
    p = P(1007)
    p.rect(4, 6, 56, 36, 'black', lum=0.4)
    p.rect(7, 9, 50, 30, 'sea', lum=0.45)
    p.poly([(16, 9), (30, 9), (40, 24), (44, 38), (36, 38), (26, 26),
            (14, 16)], 'sunny', lum=0.6)
    p.circle(38, 24, 2, 'crimson', lum=0.9)
    p.circle(30, 16, 1.5, 'crimson', lum=0.9)
    return overlay(px, p)


@texture('hq_bunks')
def _t():
    px = list(tx.get('hq_wall'))
    p = P(1008)
    for y in (12, 38):
        p.rect(4, y, 56, 10, 'white', lum=0.85)
        p.rect(4, y + 8, 56, 8, 'orange' if y > 20 else 'sea', lum=0.55)
        p.ellipse(12, y + 2, 7, 4, 'white', lum=0.98)
    for x in (3, 59):
        p.rect(x, 6, 3, 56, 'chrome', lum=0.6)
    return overlay(px, p)


@texture('hq_board')
def _t():
    px = list(tx.get('hq_wall'))
    p = P(1013)
    p.rect(5, 5, 54, 34, 'wood', lum=0.55)
    p.rect(8, 8, 48, 28, 'cream', lum=0.45, tex=0.1)
    for k, m in enumerate(['crimson', 'orange', 'leaf', 'sunny', 'pinks',
                           'violet']):
        x, y = 11 + (k % 3) * 15, 10 + (k // 3) * 13
        p.rect(x, y, 11, 11, 'white', lum=0.9)
        p.rect(x + 2, y + 6, 7, 4, m, lum=0.6)
        p.circle(x + 5, y + 4, 2, 'skin')
    return overlay(px, p)


@texture('hq_cell')
def _t():
    px = plates(1009, '#7890a0', '#2c3840', cols=(32, 32), rows=(32, 32))
    p = P(1010)
    p.rect(8, 6, 48, 54, 'shadow', lum=0.12)
    for k in range(6):
        p.rect(11 + k * 8, 6, 3, 54, 'raygreen', lum=0.7)
    return overlay(px, p)


@texture('hq_floor')
def _t():
    return tiles(1011, '#e8d8b8', '#d8b890', 16, '#b09068')


@texture('hq_ceil')
def _t():
    return band(plain(1012, '#e0e8e0'), 28, 36, '#fffce0')


# The town.

def stucco(seed, base, trim, win='#5890b0'):
    px = plain(seed, base, 0.16)
    band(px, 0, 4, trim)
    band(px, 58, 64, trim)
    for x0 in (8, 38):
        for y in range(14, 40):
            for x in range(x0, x0 + 18):
                e = x in (x0, x0 + 17) or y in (14, 39)
                px[y * T + x] = rgb('#f4f0e8') if e or x == x0 + 8 else \
                    scale(win, 1.2 - (y - 14) / 60 + (0.25 if (x + y) % 16 < 4
                                                      else 0))
    return px


@texture('stucco_a')
def _t():
    return stucco(1021, '#f0a8a0', '#f4e8d8')


@texture('stucco_b')
def _t():
    return stucco(1022, '#90d0b8', '#f4e8d8')


@texture('stucco_c')
def _t():
    return stucco(1023, '#f0d890', '#d87850')


@texture('seawall')
def _t():
    px = plain(1024, '#d8d0b8', 0.2)
    for y in range(0, 30):
        for x in range(T):
            px[y * T + x] = rgb('#58b0d8') if y < 18 else \
                rgb('#2878a8' if (x + y * 3) % 13 else '#c0e8f4')
    band(px, 30, 33, '#f4ecd0')
    return px


@texture('street')
def _t():
    n = fbm(random.Random(1025))
    px = [scale('#70707a', 0.85 + 0.25 * v) for v in n]
    for y in range(T):
        for x in range(30, 34):
            if y % 32 < 18:
                px[y * T + x] = rgb('#e8c850')
    return px


@texture('sidewalk')
def _t():
    return tiles(1026, '#c8bca8', '#c0b4a0', 32, '#908470', 0.16)


@texture('lawn')
def _t():
    n = fbm(random.Random(1027), ((8, 0.4), (16, 0.3), (32, 0.3)))
    return [scale(mix('#4a9838', '#80c050', v), 0.85 + 0.3 * v) for v in n]


def front(seed, base, awning, sign, icon, glass='sea'):
    """A shop: awning, sign, window and door."""
    px = plain(seed, base, 0.12)
    p = P(seed)
    p.rect(6, 4, 52, 13, sign, lum=0.5)
    p.rect(6, 4, 52, 1, 'white', lum=0.9)
    icon(p, 32, 10)
    for k in range(8):
        p.poly([(4 + k * 7, 19), (11 + k * 7, 19), (11 + k * 7, 27),
                (4 + k * 7, 27)], awning if k % 2 else 'white', lum=0.65)
    p.rect(6, 30, 28, 22, glass, lum=0.7, gradx=-0.4)
    p.rect(40, 29, 17, 35, 'wood', lum=0.5)
    p.rect(43, 33, 11, 16, glass, lum=0.75, gradx=-0.3)
    p.circle(42, 52, 1.5, 'gold', lum=0.9)
    return overlay(px, p)


def _scissors(p, x, y):
    p.line(x - 8, y - 4, x + 6, y + 3, 'chrome', 0.95, 2)
    p.line(x - 8, y + 4, x + 6, y - 3, 'chrome', 0.95, 2)
    for s in (-1, 1):
        p.circle(x + 9, y + s * 3, 2.5, 'sunny')


def _antenna(p, x, y):
    p.line(x, y + 5, x, y - 4, 'chrome', 0.95, 2)
    for r in (5, 9):
        for s in (-1, 1):
            p.line(x + s * r, y - 4, x + s * r, y + 2, 'sunny', 0.9, 1.5)


def _cross(p, x, y):
    p.rect(x - 2, y - 5, 4, 10, 'crimson', lum=0.7)
    p.rect(x - 5, y - 2, 10, 4, 'crimson', lum=0.7)


def _bird(p, x, y):
    p.ellipse(x, y, 7, 4, 'neon', lum=0.6)
    p.chain([(x + 5, y - 1), (x + 10, y - 4), (x + 12, y - 1)], 1.5, 1,
            'neon')


def _news(p, x, y):
    p.rect(x - 9, y - 4, 18, 9, 'white', lum=0.95)
    for k in range(3):
        p.rect(x - 7, y - 2 + k * 2, 14 - k * 3, 1, 'black', lum=0.2)


def _palm(p, x, y):
    p.rect(x - 1, y - 2, 2, 8, 'wood')
    for s in (-1, 1):
        p.chain([(x, y - 2), (x + s * 5, y - 5), (x + s * 9, y)], 1.5, 1,
                'raygreen')


def _sun(p, x, y):
    p.circle(x, y, 4.5, 'sunny', lum=0.85)
    for k in range(8):
        a = k * math.pi / 4
        p.line(x + 5 * math.cos(a), y + 5 * math.sin(a), x + 8 * math.cos(a),
               y + 7 * math.sin(a), 'sunny', 0.8, 1)


for _n, _args in {
        'front_boutique': (1031, '#e8c8d8', 'violet', 'violet', _scissors),
        'front_radio': (1032, '#b8c8b0', 'sunny', 'black', _antenna),
        'front_hosp': (1033, '#e8e8e8', 'sea', 'white', _cross),
        'front_diner': (1034, '#a0d8e0', 'neon', 'black', _bird),
        'front_news': (1035, '#d8c8a0', 'black', 'blue', _news),
        'front_palms': (1036, '#f0e0c0', 'leaf', 'black', _palm),
        'front_house': (1037, '#9ad0c8', 'orange', 'sea', _sun)}.items():
    texture(_n)(lambda a=_args: front(*a))


@texture('front_farwell')
def _t():
    """The drugstore, after Iron Hilda."""
    px = front(1038, '#d8e0d0', 'crimson', 'leaf', _cross, 'shadow')
    p = P(1039)
    p.poly([(38, 28), (60, 26), (62, 64), (36, 64), (42, 50), (36, 40)],
           'shadow', lum=0.05)
    for (x, y) in ((8, 34), (16, 46), (26, 32), (30, 48)):
        p.poly([(x, y), (x + 6, y + 2), (x + 2, y + 7)], 'sea', lum=0.9)
    p.line(2, 56, 62, 50, 'sunny', 0.9, 3)
    return overlay(px, p)


@texture('front_gate')
def _t():
    px = list(tx.get('seawall'))
    for y in range(6, 64):
        for x in range(T):
            if (x + y) % 8 == 0 or (x - y) % 8 == 0:
                px[y * T + x] = rgb('#a8b0b8')
            elif y >= 30:
                px[y * T + x] = scale('#3a5a34', 0.8 + ((x * 7 + y * 3) % 9)
                                      / 24)
    p = P(1040)
    p.rect(8, 14, 48, 18, 'sunny', lum=0.7)
    p.rect(8, 14, 48, 2, 'crimson', lum=0.6)
    p.rect(12, 20, 40, 3, 'black', lum=0.2)
    p.rect(16, 26, 32, 2, 'black', lum=0.2)
    return overlay(px, p)


# The drugstore.

@texture('store_wall')
def _t():
    px = plain(1041, '#e8ece0')
    band(px, 10, 14, '#c83048')
    band(px, 56, 64, '#8a9a88')
    return px


def shelf(seed, wreck=False):
    rng = random.Random(seed)
    px = plain(seed, '#b8c0b8')
    p = P(seed)
    p.rect(2, 4, 60, 58, 'shadow', lum=0.22)
    for j in range(4):
        y = 16 + j * 15
        x = 4
        while x < 58:
            w = rng.randint(4, 8)
            if not wreck or rng.random() < 0.35:
                h = rng.randint(6, 10)
                p.rect(x, y - h, w, h, rng.choice(
                    ['crimson', 'sea', 'sunny', 'white', 'mint', 'pinks',
                     'orange']), lum=0.6, gradx=-0.3)
            x += w + 1
        if not wreck or j != 1:
            p.rect(2, y, 60, 2, 'chrome', lum=0.7)
        else:
            p.line(2, y, 62, y + 12, 'chrome', 0.6, 2.5)
    return overlay(px, p)


@texture('store_shelf')
def _t():
    return shelf(1042)


@texture('store_wreck')
def _t():
    return shelf(1043, True)


@texture('store_floor')
def _t():
    return tiles(1044, '#e0dcd0', '#b8c8c0', 16, '#98a098')


@texture('store_ceil')
def _t():
    px = tiles(1045, '#e8e8e0', '#e0e0d8', 32, '#b0b0a8')
    for y in range(8, 24):
        for x in range(4, 60):
            px[y * T + x] = rgb('#ffffff')
    return px


# Farwell Labs.

def lab(seed, stripe):
    px = tiles(seed, '#d0dce0', '#c8d4dc', 16, '#98a8b0', 0.08)
    band(px, 30, 35, stripe)
    band(px, 58, 64, '#586870')
    return px


@texture('lab_wall')
def _t():
    return lab(1051, '#3888b0')


@texture('lab_window')
def _t():
    px = list(tx.get('lab_wall'))
    p = P(1052)
    p.rect(6, 8, 52, 34, 'chrome', lum=0.5)
    p.rect(9, 11, 46, 28, 'sea', lum=0.2)
    p.rect(9, 32, 46, 2, 'chrome', lum=0.6)
    for (x, m) in ((14, 'raygreen'), (25, 'pinks'), (36, 'sunny'),
                   (47, 'raygreen')):
        p.ellipse(x, 28, 4, 4, m, lum=0.7)
        p.rect(x - 1, 18, 3, 8, 'glass', lum=0.8)
    return overlay(px, p)


@texture('lab_door')
def _t():
    return door(list(tx.get('lab_wall')), 'chrome', trim='sea')


@texture('lab_locked')
def _t():
    return lamp(list(tx.get('lab_door')))


@texture('lab_floor')
def _t():
    return tiles(1053, '#8898a0', '#7c8c94', 32, '#506068')


@texture('lab_ceil')
def _t():
    px = tiles(1054, '#c0c8cc', '#b8c0c4', 32, '#8c9498')
    return band(px, 26, 38, '#f0fcff')


@texture('red_wall')
def _t():
    return lab(1055, '#c83048')


@texture('red_vats')
def _t():
    px = list(tx.get('red_wall'))
    p = P(1056)
    for x in (16, 48):
        p.rect(x - 11, 6, 22, 52, 'chrome', lum=0.45, gradx=-0.4)
        p.rect(x - 8, 11, 16, 40, 'raygreen', lum=0.45, gradx=-0.4)
        for k in range(5):
            p.circle(x - 4 + (k * 5) % 9, 16 + k * 7, 1.5, 'raygreen',
                     lum=0.95)
    return overlay(px, p)


@texture('red_door')
def _t():
    return door(list(tx.get('red_wall')), 'chrome', trim='crimson')


@texture('red_locked')
def _t():
    return lamp(list(tx.get('red_door')))


# Golden Palms.

@texture('palms_wall')
def _t():
    px = []
    for y in range(T):
        for x in range(T):
            c = '#e8d0a0' if (x // 8) % 2 else '#e0c088'
            if (x % 16 - 12) ** 2 + (y % 16 - 8) ** 2 < 7:
                c = '#c88858'
            px.append(rgb(c))
    band(px, 40, 43, '#8a5a30')
    for y in range(43, 64):
        for x in range(T):
            px[y * T + x] = scale('#a87848', 0.75 if x % 16 in (0, 15)
                                  else 1.05)
    return px


@texture('palms_art')
def _t():
    px = list(tx.get('palms_wall'))
    p = P(1061)
    p.rect(14, 6, 36, 32, 'gold', lum=0.6)
    p.rect(17, 9, 30, 26, 'crimson', lum=0.3)
    p.ellipse(32, 20, 6, 7, 'skin')
    p.ellipse(32, 14, 7, 4, 'white', lum=0.8)
    p.poly([(20, 35), (25, 28), (39, 28), (44, 35)], 'black', lum=0.35)
    return overlay(px, p)


@texture('palms_door')
def _t():
    return door(list(tx.get('palms_wall')), 'wood', window=False,
                trim='gold')


@texture('palms_locked')
def _t():
    return lamp(list(tx.get('palms_door')), col='#ffb020')


@texture('palms_floor')
def _t():
    n = fbm(random.Random(1062))
    px = []
    for y in range(T):
        for x in range(T):
            c = '#a03048'
            if (x + y) % 16 == 0 or (x - y) % 16 == 0:
                c = '#d8a040'
            elif (x % 16 - 8) ** 2 + (y % 16) ** 2 < 8:
                c = '#e0b860'
            px.append(scale(c, 0.8 + 0.3 * n[y * T + x]))
    return px


@texture('palms_ceil')
def _t():
    px = plain(1063, '#f0e4c8')
    p = P(1064)
    p.circle(32, 32, 9, 'gold', lum=0.7)
    p.circle(32, 32, 6, 'white', lum=1.0)
    return overlay(px, p)


# Gator Kingdom.

@texture('gk_wall')
def _t():
    rng = random.Random(1071)
    n = fbm(rng, ((8, 0.5), (16, 0.5)))
    px = [scale('#24401c', 0.6 + 0.9 * v) for v in n]
    p = P(1072)
    for k in range(7):
        x = k * 10 + rng.randint(0, 5)
        p.chain([(x, 64), (x + rng.randint(-5, 5), 36),
                 (x + rng.randint(-8, 8), 0)], 3.5, 2, 'wood', tex=0.2)
    for k in range(30):
        p.ellipse(rng.randint(0, 63), rng.randint(0, 40), 6, 3, 'leaf',
                  angle=rng.random() * 3)
    return overlay(px, p)


@texture('gk_sign')
def _t():
    px = list(tx.get('gk_wall'))
    p = P(1073)
    p.rect(4, 10, 56, 30, 'sunny', lum=0.55, tex=0.2)
    p.rect(4, 10, 56, 3, 'crimson', lum=0.5)
    p.rect(4, 37, 56, 3, 'crimson', lum=0.5)
    p.ellipse(16, 26, 8, 6, 'gator')
    p.circle(13, 21, 2.5, 'white', lum=0.9)
    p.rect(28, 20, 26, 4, 'gator', lum=0.4)
    p.rect(28, 28, 20, 4, 'gator', lum=0.4)
    for x in (10, 52):
        p.rect(x, 40, 4, 24, 'wood')
    return overlay(px, p)


@texture('gk_booth')
def _t():
    px = list(tx.get('gk_wall'))
    p = P(1074)
    for k in range(9):
        p.rect(4 + k * 6, 6, 6, 56, 'crimson' if k % 2 else 'cream',
               lum=0.5, tex=0.15)
    p.rect(14, 18, 36, 20, 'shadow', lum=0.1)
    p.rect(10, 38, 44, 4, 'wood', lum=0.6)
    return overlay(px, p)


@texture('gk_jaws')
def _t():
    """The way into the Tunnel of Gators, shut."""
    px = list(tx.get('gk_wall'))
    p = P(1075)
    p.ellipse(32, 26, 32, 26, 'gator', tex=0.15)
    for s in (-1, 1):
        p.circle(32 + s * 16, 8, 8, 'white', lum=0.9)
        p.circle(32 + s * 16, 10, 4, 'black', lum=0.1)
    p.rect(6, 26, 52, 38, 'crimson', lum=0.25)
    for k in range(6):
        x = 7 + k * 9
        p.poly([(x, 26), (x + 8, 26), (x + 4, 46)], 'white', lum=0.9)
        p.poly([(x, 64), (x + 8, 64), (x + 4, 46)], 'white', lum=0.75)
    return overlay(px, p)


@texture('gk_floor')
def _t():
    n = fbm(random.Random(1076), ((4, 0.5), (16, 0.5)))
    return [scale(mix('#6a5c38', '#4a6a30', v), 0.75 + 0.45 * v) for v in n]


@texture('gk_water')
def _t():
    n = fbm(random.Random(1077), ((8, 0.6), (16, 0.4)))
    return [scale(mix('#20483c', '#5a9048', max(0, v * 2 - 0.9)),
                  0.8 + 0.4 * v) for v in n]


# The lair.

@texture('lair_wall')
def _t():
    px = plates(1081, '#6a5a88', '#1c1430', cols=(32, 32), rows=(40, 24))
    for y in (38, 39):
        for x in range(T):
            px[y * T + x] = rgb('#70ff80')
    return px


@texture('lair_console')
def _t():
    rng = random.Random(1082)
    px = list(tx.get('lair_wall'))
    p = P(1083)
    p.rect(3, 6, 58, 30, 'black', lum=0.35)
    p.rect(7, 9, 28, 22, 'raygreen', lum=0.25)
    p.chain([(8, 24), (14, 14), (20, 27), (27, 12), (34, 22)], 1, 1,
            'raygreen', lum=0.9)
    for k in range(18):
        p.rect(39 + (k % 4) * 5, 10 + (k // 4) * 5, 3, 3, rng.choice(
            ['crimson', 'sunny', 'raygreen', 'sea']), lum=0.75)
    p.rect(2, 40, 60, 8, 'chrome', lum=0.5)
    return overlay(px, p)


@texture('lair_tubes')
def _t():
    px = list(tx.get('lair_wall'))
    p = P(1084)
    for x in (16, 48):
        p.rect(x - 11, 3, 22, 58, 'chrome', lum=0.4, gradx=-0.4)
        p.rect(x - 8, 8, 16, 46, 'sea', lum=0.45, gradx=-0.4)
        p.ellipse(x, 19, 4, 5, 'sea', lum=0.15)
        p.rect(x - 5, 25, 10, 26, 'sea', lum=0.15)
    return overlay(px, p)


@texture('lair_door')
def _t():
    return door(list(tx.get('lair_wall')), 'violet', window=False,
                trim='sunny')


@texture('lair_locked')
def _t():
    return lamp(list(tx.get('lair_door')))


@texture('lair_floor')
def _t():
    px = plates(1085, '#4a4460', '#181424', cols=(32, 32), rows=(32, 32),
                grime=0.2)
    return px


@texture('lair_ceil')
def _t():
    px = plates(1086, '#34304a', '#100c1c', cols=(64,), rows=(32, 32),
                rivets=False)
    return band(px, 14, 18, '#c8a8f0')


# --------------------------------------------------- the screen's surround

@texture('halftone')
def _t():
    """A comic-book page, rather enlarged."""
    px = []
    for y in range(T):
        for x in range(T):
            d = math.hypot((x + (4 if (y // 8) % 2 else 0)) % 8 - 4,
                           y % 8 - 4)
            px.append(rgb('#d87838' if d < 2.6 else '#f0b048'))
    return px


@texture('comicframe')
def _t():
    px = []
    for y in range(T):
        for x in range(T):
            d = math.hypot((x + (4 if (y // 8) % 2 else 0)) % 8 - 4,
                           y % 8 - 4)
            px.append(rgb('#3878b8' if d < 2.3 else '#2860a0'))
    return px
