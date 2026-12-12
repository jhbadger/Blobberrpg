"""Dustwater's misfits on their character sheets.  The stock is plain to
see (a pure human, a beast gone upright, a walking plant, a machine), and
so is every mutation, born or won from the glowing ground: each trait and
each power in MUTATIONS changes the picture."""

import math

from blobber.doll import box, ellipse, flare, legs, mirror, shade, blend
from blobber.figures import (Dress, look_of, figure_hook, held, blade, haft,
                             clothes, pads, dome, shoes, greaves, WOOD,
                             STEEL, BRIGHT, IRON, GOLD, BLACK)
from blobber.gfx import mix, rgb

LOOKS = {
    ('Rook', 'Brawler'): dict(man=True, skin='#dca880', hair='#22202a',
                              hairdo='short', beard='#22202a',
                              eyes='#6a3a22'),
    ('Tusk', 'Brawler'): dict(man=True, beast='boar', skin='#8a6248',
                              eyes='#c89020'),
    ('Bolt', 'Tinker'): dict(man=True, skin='#b4c0cc', eyes='#40d8f0'),
    ('Vesper', 'Gunner'): dict(man=False, skin='#c8a8c8', hair='#4a2c6c',
                               hairdo='ponytail', eyes='#e0b020'),
    ('Sorrel', 'Scout'): dict(man=False, skin='#8ab858', hair='#b04a30',
                              bloom='#f07040', eyes='#4a3010'),
    ('Quill', 'Scout'): dict(man=True, skin='#a8c0b0', hair='#e8e4d8',
                             hairdo='pixie', eyes='#3868d0'),
}
SKINS = ['#f8dcc4', '#f0c8a8', '#dca880', '#c08858', '#98603c', '#6a4028']
ODD = ['#c8a8c8', '#a8c0b0', '#d89890', '#a0b4d0', '#c8c070', '#b0a090']
HAIRS = ['#22202a', '#5a3420', '#8a3a1c', '#d8702c', '#e8c860', '#b0b0b8']

# Beasts: fur, muzzle, the shape of the ears and the tail.
BEASTS = {
    'boar':   ('#8a6248', '#c89080', 'flop', 'curl'),
    'wolf':   ('#80848e', '#d0d0d0', 'point', 'brush'),
    'cat':    ('#d08a40', '#f4e0c0', 'point', 'long'),
    'bear':   ('#6a4630', '#b08a64', 'round', 'stub'),
    'rat':    ('#8c8078', '#d8b8b0', 'round', 'long'),
    'lizard': ('#6a9850', '#b8c880', 'none', 'thick'),
    'hare':   ('#b09878', '#f0e4d0', 'tall', 'stub'),
}


def make(c, rng, man=None):
    if man is None:
        man = rng.random() < 0.5
    big = 'gigantism' in c.traits or 'increased_str' in c.traits
    look = dict(man=man, skin=rng.choice(SKINS), hair=rng.choice(HAIRS),
                eyes=rng.choice(['#6a3a22', '#3868d0', '#2a8a4a',
                                 '#707888']),
                hairdo=rng.choice(['short', 'bald', 'pixie'] if man else
                                  ['long', 'bob', 'ponytail', 'braids',
                                   'pixie']))
    look['build'] = 'bigman' if 'gigantism' in c.traits else \
        'mighty' if big or c.cls == 'Brawler' else 'man' if man else \
        'athletic'
    if c.race == 'Mutant Human':
        look['skin'] = rng.choice(ODD)
    elif c.race == 'Mutant Animal':
        look['beast'] = rng.choice(sorted(BEASTS))
        look.update(skin=BEASTS[look['beast']][0], man=True, hairdo='bald',
                    eyes=rng.choice(['#c89020', '#6a3a22', '#50a040']))
    elif c.race == 'Mutant Plant':
        look.update(skin=rng.choice(['#8ab858', '#6aa870', '#b0b860']),
                    hair=rng.choice(['#3a7a30', '#5a9030', '#b04a30']),
                    bloom=rng.choice(['#f070a0', '#f0d040', '#f4f0f0',
                                      '#9060e0']),
                    hairdo='bald', eyes='#4a3010')
    elif c.race == 'Android':
        look.update(skin=rng.choice(['#b4c0cc', '#d8d4c8', '#c0a070']),
                    hairdo='bald', hair='#58626e',
                    eyes=rng.choice(['#40d8f0', '#ff6040', '#70f070']))
    elif man and rng.random() < 0.4:
        look['beard'] = look['hair']
    return look


# --------------------------------------------------------------- the stocks

def beast(d, look):
    kind = look['beast']
    fur, pale, ears, tail = BEASTS[kind]
    fur = look['skin']
    dark = shade(fur, 0.65)
    d.skip('face', box(14, 10, 25, 10) | box(13, 15, 26, 18))
    d.put('skin', ellipse(20, 12, 7.8, 8), fur)
    long_ = kind in ('wolf', 'lizard', 'rat')
    d.put('face', ellipse(20, 17.5, 4.6, 4 if long_ else 3.2), pale)
    d.put('face', box(18, 15, 21, 16), '#2a1e22')       # the nose
    d.put('face', box(17, 19, 22, 19), dark)
    if kind == 'boar':
        d.put('face', box(17, 14, 22, 17), '#d8988c')
        d.put('face', {(18, 15), (21, 15), (18, 16), (21, 16)}, '#5a2c2c')
        d.put('beard', mirror(box(14, 13, 14, 18) | {(15, 18), (16, 19)}),
              '#fff4d8')
        d.put('hairfront', box(18, 1, 21, 7) | {(17, 4), (22, 4)}, dark)
    elif kind in ('cat', 'rat', 'hare'):                # whiskers, teeth
        d.put('face', mirror({(13, 16), (14, 16), (13, 18), (14, 18)}),
              '#f4f0e8')
        if kind != 'cat':
            d.put('face', box(19, 19, 20, 21), '#fffbe8')
    elif kind == 'lizard':
        d.put('face', mirror({(17, 20), (19, 20)}), '#fffbe8')
        for y in range(3, 12, 3):
            d.put('hairfront', box(19, y, 20, y + 1), '#d0a030')
    elif kind == 'wolf':
        d.put('face', mirror({(17, 20), (17, 21)}), '#fffbe8')
    if ears == 'point':
        ear = {(x, y) for y in range(1, 9) for x in range(11, 18)
               if abs(x - 13.5) <= y / 2.2}
    elif ears == 'round':
        ear = ellipse(12, 6, 3.8, 3.8)
    elif ears == 'tall':
        ear = box(13, 1, 16, 8)
    elif ears == 'flop':
        ear = ellipse(11, 9, 3, 4)
    else:
        ear = set()
    d.put('ears', mirror(ear), fur)
    d.put('ears', mirror({(x, y) for x, y in ear if all(
        (x + i, y + j) in ear for i, j in ((1, 0), (-1, 0), (0, 1),
                                           (0, -1)))}), pale)
    d.put('behind', {
        'curl': ellipse(32, 45, 3.4, 3.4) - ellipse(32, 45, 1.6, 1.6),
        'brush': ellipse(32, 52, 3.6, 9),
        'long': box(31, 40, 32, 58) | box(32, 58, 37, 59) |
        box(36, 52, 37, 59),
        'stub': ellipse(30, 45, 2.6, 2.6),
        'thick': {(x, y) for y in range(42, 69)
                  for x in range(27 + (y - 42) // 4, 34 + (y - 42) // 7)},
    }[tail], fur if tail != 'stub' or kind != 'hare' else '#ffffff')
    # paws, and no boots to put on them
    d.skip('boots', box(0, 60, 39, 71))
    d.skip('legs', box(0, 59, 39, 71))
    d.put('body', shoes(1), fur)
    d.put('body', {(x, 69) for x in (15, 17, 22, 24)}, '#f0e8d8')


def plant(d, look):
    leaf = look['hair']
    d.skip('face', {(15, 16), (24, 16)})
    for k, (cx, cy) in enumerate(((11, 10), (28, 10), (13, 6), (26, 6),
                                  (20, 5), (10, 16), (29, 16))):
        d.put('hairback', ellipse(cx, cy, 4, 4.4),
              leaf if k % 2 else shade(leaf, 1.25))
    d.put('hairfront', box(14, 4, 25, 6) | {(15, 7), (18, 7), (21, 7),
                                            (24, 7), (14, 8), (25, 8)}, leaf)
    for i, j in ((-2, 0), (2, 0), (0, -2), (0, 2)):     # a flower
        d.put('ears', ellipse(26 + i, 5 + j, 1.8, 1.8),
              look.get('bloom', '#f070a0'))
    d.put('ears', box(25, 4, 26, 5), '#fff0a0')
    for side in (-1, 1):                                # tendrils
        for x, y in d.fig.arm(side, 32, 45):
            if (x * side + y) % 5 == 0:
                d.put('gloves', {(x, y)}, shade(leaf, 0.8))
    # it stands on its roots
    d.skip('boots', box(0, 60, 39, 71))
    d.skip('legs', box(0, 60, 39, 71))
    root = '#7a5a38'
    d.put('body', legs(62, 67) | shoes(1), root)
    d.put('body', mirror(box(10, 69, 14, 69) | box(12, 68, 14, 68) |
                         {(9, 70), (18, 70), (16, 70)}), root)


def android(d, look):
    f = d.fig
    seam = shade(d.skin, 0.55)
    glow = look['eyes']
    d.skip('face', box(12, 10, 27, 18))
    d.put('face', box(14, 11, 25, 14), '#1c242c')       # its visor
    d.put('face', box(16, 12, 17, 13) | box(22, 12, 23, 13), glow)
    d.put('face', {(17, 17), (19, 17), (20, 17), (22, 17)}, seam)
    d.put('face', box(19, 4, 19, 9) | mirror({(13, 16), (14, 17),
                                              (15, 18)}), seam)
    d.put('ears', mirror(box(12, 11, 12, 15)), seam)
    d.put('ears', box(28, 2, 28, 11), seam)             # an aerial
    d.put('glow', box(27, 1, 28, 2), glow)
    for y in (20, 22):
        d.put('body', box(18, y, 21, y), seam)
    # its own plating, not a shirt; a lamp in the chest; hinges
    d.skip('suit', box(0, 0, 39, 71))
    d.put('suit', f.torso(23, 43) | f.arms(24, 45), d.skin)
    d.put('suit', f.arms(34, 35) | f.torso(35, 35), seam)
    d.put('suit', ellipse(20, 29, 3, 3), seam)
    d.put('suit', ellipse(20, 29, 2, 2), glow)
    d.skip('boots', box(0, 0, 39, 71))
    d.put('boots', legs(57, 67) | shoes(), shade(d.skin, 0.85))
    d.put('boots', legs(57, 58, 1), seam)


# ------------------------------------------------------------ the mutations

def spots(qs):
    out = set()
    for x, y in qs:
        out |= box(x, y, x + 1, y + 1)
    return out


def eyes(d, col, pupil=None, white=None):
    for ex in (16, 22):
        d.put('ears', box(ex - 1, 11, ex + 2, 14), white or col)
        d.put('ears', box(ex, 12, ex + 1, 13), col)
        if pupil:
            d.put('ears', box(ex, 11, ex, 14), pupil)


def natural_armor(d):
    f = d.fig
    col = blend(shade(d.skin, 0.75), '#b0a080', 0.35)
    for side in (-1, 1):
        for x, y in f.arm(side, 30, 43, 1):
            if y % 4 != 3:
                d.put('gloves', {(x, y)}, col)
    d.put('gloves', pads(f, 4.2), col)
    d.put('ears', mirror(box(13, 5, 15, 8) | box(13, 15, 14, 18)), col)


def quickness(d):
    for y in (28, 36, 50, 58, 64):
        d.put('aura', box(0, y, 5 + y % 3, y) | box(33 - y % 4, y + 3, 39,
                                                    y + 3), '#e8f4ff')


def thermal_vision(d):
    eyes(d, '#ffd040', white='#d02818')


def night_vision(d):
    eyes(d, '#f8e040', pupil='#181008')


def echolocation(d):                    # a bat's ears
    ear = {(x, y) for y in range(0, 14) for x in range(3, 13)
           if y >= (12 - x) * 0.4 and x >= 3 + abs(y - 4) * 0.7}
    d.put('ears', mirror(ear), shade(d.skin, 0.85))
    d.put('ears', mirror({(x, y) for x, y in ear if 5 < x < 11 and
                          y % 3 and 3 < y < 11}), '#e0a0a0')


def regeneration(d):                    # fresh pink skin, closing up
    for x, y in ((14, 8), (22, 16)):
        d.put('face', {(x + k, y + k) for k in range(3)}, '#ff9098')
    x = d.sx
    d.put('gloves', {(x - 1 + k % 3, 32 + k) for k in range(10)}, '#ff9098')
    d.put('gloves', box(x - 1, 35, x + 1, 35) | box(x - 1, 39, x + 1, 39),
          '#ffe0d8')


def increased_str(d):                   # arms like a pair of hams
    f = d.fig
    for side in (-1, 1):
        arm = {(x, y) for x, y in f.arm(side, 25, 43, 2)}
        d.put('gloves', arm, d.skin)
        d.put('gloves', {(x, y) for x, y in arm if y in (32, 33)},
              shade(d.skin, 0.75))


def increased_dex(d):                   # a tail, to balance by
    path = [(27, 43), (29, 46), (31, 50), (32, 54), (32, 58), (31, 62),
            (32, 65), (35, 66), (37, 64), (37, 61)]
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        for k in range(5):
            x = round(x0 + (x1 - x0) * k / 4)
            y = round(y0 + (y1 - y0) * k / 4)
            d.put('behind', box(x, y, x + 1, y + 1), shade(d.skin, 0.9))


def gigantism(d):                       # shoulders, fists and feet
    f = d.fig
    d.put('gloves', pads(f, 5, 26) | f.arms(26, 46, 2) |
          ellipse(d.hx, 46, 4.2, 3.6) | ellipse(d.sx + 1, 46, 4.2, 3.6),
          d.skin)
    d.put('boots', box(10, 66, 18, 69) | box(21, 66, 29, 69), d.skin)


def combat_empathy(d):                  # feelers
    d.put('ears', mirror({(14, 4), (13, 3), (12, 2), (11, 1), (10, 1),
                          (9, 2)}), shade(d.skin, 0.7))
    d.put('glow', mirror(box(8, 2, 9, 3)), '#ffb0e0')


def mental_barrier(d):                  # a brow of bone
    d.put('hairfront', ellipse(20, 6, 7.4, 4), blend(d.skin, '#fff4e0',
                                                     0.55))
    d.put('hairfront', box(13, 8, 26, 9), shade(d.skin, 0.7))
    d.put('hairfront', box(16, 4, 16, 7) | box(20, 3, 20, 7) |
          box(23, 4, 23, 7), shade(d.skin, 0.8))


def rad_resist(d):                      # it shines out again
    d.put('glow', spots([(14, 16), (24, 7), (d.hx - 1, 38), (d.sx, 34)]),
          '#a0ff50')
    d.put('glow', box(23, 17, 23, 17) | {(15, 6)}, '#a0ff50')


def toxic_blood(d):                     # it's the wrong colour, too
    col = '#7a3cb0'
    d.put('ears', {(14, 13), (14, 14), (15, 15), (15, 16), (16, 17),
                   (14, 17), (25, 14), (25, 15), (24, 16), (24, 17),
                   (18, 20), (18, 21), (21, 21), (21, 22)}, col)
    for x, s in ((d.hx, 1), (d.sx, -1)):
        d.put('gloves', {(x + (k // 2 % 2) * s, 33 + k) for k in range(11)},
              col)


def plant_bark(d):
    f = d.fig
    bark, dark = '#7a5634', '#4e3620'
    for px, where in ((f.arms(27, 45), 'gloves'), (legs(46, 67), 'boots'),
                      (box(18, 19, 21, 23), 'body')):
        d.put(where, {(x, y): dark if (x * 3 + y // 5) % 4 == 0 else bark
                      for x, y in px})
    d.put('face', {(x, y): dark if (x + y // 4) % 3 == 0 else bark
                   for x, y in ellipse(20, 13, 6.5, 7.5)
                   if abs(x - 19.5) > 4.6 or y > 18})


def photosynthesis(d):                  # great leaves, held to the sun
    for cx, cy, a in ((5, 24, 1), (34, 24, -1), (7, 13, 1), (32, 13, -1)):
        px = {(x, y) for x, y in ellipse(cx, cy, 6, 6.5)
              if abs((x - cx) + a * (y - cy)) < 7}
        d.put('behind', px, '#58b040')
        d.put('behind', {(x, y) for x, y in px if (x - cx) == a * (y - cy)},
              '#b8f080')


def android_frame(d):                   # what every android has: rivets
    f = d.fig
    d.put('suit', mirror({(20 - f.half(26) + 1, 26),
                          (20 - f.half(40) + 1, 40)}), BLACK)


def beams(d, col, core):
    eyes(d, core, white=col)
    d.put('glow', mirror(box(9, 12, 12, 12) | box(6, 13, 10, 13)), col)


def third_eye(d, col, shut=False):
    if shut:
        d.put('glow', box(18, 7, 21, 7) | {(17, 6), (22, 6)}, col)
    else:
        d.put('glow', box(17, 6, 22, 7) | box(18, 5, 21, 8), '#f8fff0')
        d.put('glow', box(19, 5, 20, 8), col)
        d.put('glow', box(19, 6, 20, 7), '#102008')


def sonic(d):                           # rings from an open mouth
    d.put('beard', ellipse(20, 18, 2.6, 2.4), '#5a1420')
    for r in (11, 15):
        for x, y in ellipse(20, 18, r, r) - ellipse(20, 18, r - 1, r - 1):
            if abs(y - 18) < r * 0.5:
                d.put('aura', {(x, y)}, '#c0e0ff')


def venom(d):
    d.put('beard', {(18, 18), (21, 18), (18, 19), (21, 19)}, '#ffffff')
    d.put('beard', {(18, 20), (18, 21), (21, 20), (21, 21), (21, 22),
                    (18, 24)}, '#90e030')


def dust(d):                            # it never quite settles
    for k in range(60):
        a = k * 0.42
        d.put('aura', {(int(19.5 + (8 + k / 6) * math.cos(a)),
                        int(69 - k * 0.45 + 2 * math.sin(a)))}, '#d8a860')


def thorns(d):
    f = d.fig
    for y in (25, 29, 33, 37, 41):
        x = min(q for q, r in f.arm(-1, y, y))
        d.put('gloves', mirror({(x - 1, y), (x - 2, y - 1), (x, y)}),
              '#e0c878')


def spores(d):                          # puffballs, and what they puff
    for side in (0, 1):
        for q, y, r in ((9, 23, 2.6), (13, 22, 2), (6, 27, 2)):
            x = q if side == 0 else 40 - q
            d.put('belt', ellipse(x, y, r, r), '#e8d8a0')
            d.put('belt', {(int(x), int(y) - 1)}, '#a07840')
    d.put('glow', {(3, 18), (6, 14), (2, 10), (9, 11), (36, 18), (33, 13),
                   (37, 9), (30, 10), (34, 4), (5, 4)}, '#e8e070')


def swollen(d):                         # a brain too big for its skull
    d.put('hairfront', ellipse(20, 7, 9.4, 6), d.skin)
    d.put('hairfront', {(13, 4), (14, 5), (14, 6), (15, 7), (16, 2),
                        (17, 3), (17, 4), (24, 2), (23, 3), (23, 4),
                        (24, 5), (26, 5), (25, 6)}, '#b060c8')


def dread(d):                           # a shadow with its own ideas
    px = ellipse(25, 14, 13, 13) | flare(24, 60, 17, 12, 25)
    px |= box(12, 0, 14, 6) | box(35, 0, 37, 6)
    d.put('aura', px, '#4a2c6c')
    d.put('aura', box(34, 12, 36, 12), '#ff6080')


def floating(d):                        # bits of scrap, in orbit
    for x, y, w, h, c in ((2, 30, 2, 2, IRON), (35, 24, 2, 3, '#a86030'),
                          (1, 12, 3, 1, STEEL), (34, 8, 3, 2, '#a86030'),
                          (36, 48, 2, 2, STEEL)):
        d.put('glow', box(x, y, x + w, y + h), c)
        d.put('aura', box(x - 1, y - 1, x + w + 1, y + h + 1), '#a0a0ff')


def healing(d):                         # kind hands
    x = d.sx
    d.put('aura', ellipse(x + 0.5, 44, 6, 6), '#70f090')
    d.put('glow', box(x, 41, x, 47) | box(x - 3, 44, x + 3, 44), '#d8ffe0')


def adjusted(d):                        # clean new skin, sealed in lines
    d.put('ears', {(13, 12), (14, 11), (13, 16), (14, 17), (26, 12),
                   (25, 11), (26, 16), (25, 17)}, '#60e8d0')
    f = d.fig
    d.put('glow', f.arms(33, 33) | f.arms(39, 39), '#60e8d0')


def screen(d):                          # a bubble of force
    out = ellipse(20, 36, 19.5, 35.5) - ellipse(20, 36, 18.2, 34.2)
    d.put('aura', {(x, y) for x, y in out if (x + y) % 3}, '#80d0ff')


def lantern(d):                         # lit from inside
    d.put('aura', ellipse(20, 12, 15, 13) - ellipse(20, 12, 13, 11),
          '#ffffc0')
    for k in range(12):
        a = k * math.pi / 6
        d.put('aura', {(int(20 + 18 * math.cos(a)),
                        int(13 + 15 * math.sin(a)))}, '#ffff90')


def keen(d):                            # ears that miss nothing
    ear = ellipse(10, 13, 3.4, 5.4)
    d.put('ears', mirror(ear), d.skin)
    d.put('ears', mirror(ellipse(10, 13, 1.8, 3.4)), '#e0a090')


def homing(d):                          # a lodestone in the brow
    d.put('glow', box(19, 3, 20, 5), '#e04040')
    d.put('glow', box(19, 6, 20, 8), '#f4f4ff')
    d.put('glow', {(18, 5), (21, 5), (18, 6), (21, 6)}, '#c0c8d8')


def flicker(d):                         # not altogether here
    body = set(d.layers['skin'])
    for dx, col in ((-8, '#d8c8f8'), (8, '#d8c8f8'), (-5, '#ffffff'),
                    (5, '#ffffff')):
        d.put('aura', {(x + dx, y) for x, y in body if y % 3}, col)


MUTATIONS = {
    # traits
    'natural_armor': natural_armor, 'quickness': quickness,
    'thermal_vision': thermal_vision, 'night_vision': night_vision,
    'echolocation': echolocation, 'regeneration': regeneration,
    'increased_str': increased_str, 'increased_dex': increased_dex,
    'gigantism': gigantism, 'combat_empathy': combat_empathy,
    'mental_barrier': mental_barrier, 'rad_resist': rad_resist,
    'toxic_blood': toxic_blood, 'plant_bark': plant_bark,
    'photosynthesis': photosynthesis, 'android_frame': android_frame,
    # powers of the body
    'ERAY': lambda d: beams(d, '#ffe040', '#ffffff'), 'SHRK': sonic,
    'OPTE': lambda d: beams(d, '#ff3030', '#ffc0a0'),
    'GAMA': lambda d: third_eye(d, '#50e020'),
    'POIS': venom, 'TEMP': dust, 'THRN': thorns, 'SPOR': spores,
    # and of the mind
    'MTHR': swollen, 'FSCR': dread, 'TKIN': floating, 'HEAL': healing,
    'BADJ': adjusted, 'KDIR': screen,
    'PREC': lambda d: third_eye(d, '#ffe070', shut=True), 'LITE': lantern,
    'SENS': keen, 'DIRN': homing, 'TELE': flicker,
}
# These change the body itself, so they go on before the clothes' armour;
# the rest show over it.
UNDER = {'increased_str', 'gigantism', 'plant_bark'}


# ------------------------------------------------------------- the clothes

def leathers(d):
    f = d.fig
    d.put('over', (f.torso(23, 41, 1) - box(17, 23, 22, 41)) |
          f.arms(24, 41), '#6a4028')
    d.put('over', box(15, 23, 16, 28) | box(23, 23, 24, 28), '#8a5a3c')
    d.put('over', box(13, 36, 15, 36) | box(24, 36, 26, 36), STEEL)
    d.put('over', f.arms(40, 41), '#4a2c1c')


def tyres(d):
    f = d.fig
    for y in (25, 30, 35, 40):              # worn in a stack
        px = f.torso(y, y + 3, 2 if y == 25 else 1)
        d.put('over', {(x, q): '#54545e' if (x + q) % 3 == 0 else '#303038'
                       for x, q in px})
        d.put('over', f.torso(y + 4, y + 4), '#1c1c22')
    for side in (0, 1):
        p = ellipse(20 - f.half(25) - 1, 27, 5, 4.4)
        p = {(x, y) if side == 0 else (39 - x, y) for x, y in p}
        d.put('belt', {(x, y): '#54545e' if (x + y) % 3 == 0 else '#303038'
                       for x, y in p})
    d.put('boots', greaves(54, 59), '#303038')


def scrapmail(d):
    f = d.fig
    cols = ('#8c96a0', '#a86030', '#6c7480', '#b08848', '#7c5040')
    px = f.torso(24, 43, 1) | flare(43, 49, f.half(43) + 1, 10)
    d.put('over', {(x, y): BLACK if y % 5 == 0 and x % 4 == 1 else
                   cols[(x // 4 + y // 5 * 3) % 5] for x, y in px})
    d.put('belt', pads(f, 4.4), '#a86030')
    d.put('belt', mirror({(20 - f.half(25) - 2, 25)}), STEEL)
    d.put('boots', greaves(58, 65), '#8c96a0')


def riotgear(d):
    f = d.fig
    navy, pad = '#2c3858', '#1a2036'
    d.put('over', f.torso(23, 43, 1) | f.arms(24, 43), navy)
    d.put('belt', f.torso(25, 34) - box(18, 25, 21, 26), pad)
    d.put('belt', box(15, 29, 24, 31), '#e8ecf4')       # POLICE, once
    d.put('belt', {(x, 30) for x in range(16, 24, 2)}, pad)
    d.put('belt', pads(f, 4.2), pad)
    d.put('belt', f.arms(36, 40, 1), pad)
    d.put('legs', legs(45, 67), navy)
    d.put('boots', greaves(55, 65), pad)


def combat(d):
    f = d.fig

    def camo(px):
        return {(x, y): ('#5c6c40', '#48583a', '#7c7c50')[
            (int(2 * math.sin(x * 0.8) + 2 * math.cos(y * 0.7)) +
             (x + y) // 5) % 3] for x, y in px}
    d.put('legs', camo(legs(45, 67)))
    d.put('over', camo(f.torso(23, 43, 1) | f.arms(24, 43)))
    d.put('belt', camo(pads(f, 5)))
    d.put('belt', f.torso(26, 33, 0), '#3c4830')
    d.put('belt', box(14, 35, 17, 39) | box(22, 35, 25, 39), '#3c4830')
    d.put('belt', box(22, 27, 24, 28), '#e8e8e0')       # a star
    d.put('boots', camo(greaves(54, 60)))


ARMOUR = dict(leathers=leathers, tyres=tyres, scrapmail=scrapmail,
              riotgear=riotgear, combat=combat)


def gun(bottom, body, barrel, extra=()):
    return [(bottom, -1, 0, 2, '#7a5030'), (0, body, -1, 1, IRON),
            (body + 1, barrel, 0, 0, '#444c58')] + list(extra)


WEAPONS = {
    'knife': [(-2, 2, 0, 0, WOOD), (3, 3, -1, 1, IRON),
              (4, 12, 0, 1, STEEL), (4, 14, 0, 0, BRIGHT)],
    'pipe': [(-4, 24, 0, 1, '#8c949c'), (19, 25, -1, 2, '#70787f'),
             (22, 22, -1, 2, '#a86030')],
    'spear': [(-20, 26, 0, 0, '#a86030'), (8, 10, -1, 1, '#c8b890'),
              (27, 33, -1, 1, STEEL), (27, 36, 0, 0, BRIGHT)],
    'machete': [(-3, 2, 0, 1, '#302820'), (3, 22, -2, 1, STEEL),
                (3, 22, -2, -2, BRIGHT), (19, 24, -2, 0, STEEL)],
    'sledge': haft(22, -14) + [(19, 26, -4, 4, '#505862'),
                               (19, 26, -4, -4, STEEL),
                               (19, 26, 4, 4, STEEL)],
    'vibro': blade(28, '#80f0ff', '#ffffff', BLACK, 1, BLACK),
    'revolver': [(-2, 2, 0, 2, '#7a5030'), (2, 6, -1, 1, IRON),
                 (3, 5, -2, 2, STEEL), (7, 15, 0, 0, STEEL),
                 (15, 15, 1, 1, STEEL)],
    'shotgun': gun(-9, 7, 24, [(8, 24, -1, 0, '#444c58'),
                               (10, 15, -2, 1, '#7a5030')]),
    'rifle': gun(-11, 14, 31, [(6, 13, 2, 3, BLACK),
                               (12, 18, -1, 0, '#7a5030')]),
    'laser': [(-2, 2, 0, 2, '#d8dce4'), (2, 8, -1, 2, '#d8dce4'),
              (3, 7, -2, -2, '#e05030'), (9, 14, 0, 0, '#8890a0'),
              (14, 16, -1, 1, '#ff4040')],
    'flamer': gun(-6, 12, 25, [(0, 10, -5, -3, '#c04828'),
                               (24, 26, -1, 1, '#444c58')]),
}


def weapon(d, iid):
    if not iid:
        return
    x = d.hx - 3
    if iid == 'crossbow':                   # car springs and cable
        d.put('held', held(d.hx, [(-8, 13, 0, 1, WOOD),
                                  (2, 18, 0, 0, STEEL)]))
        for u in range(-6, 7):
            y = 29 + abs(u) // 2
            d.put('held', {(x + u, y), (x + u, y + 1)}, '#a86030')
            d.put('held', {(x + u, 37 - abs(u) // 2)}, '#e8e4d8')
        return
    d.put('held', held(d.hx, WEAPONS.get(iid) or WEAPONS['pipe']))
    if iid == 'vibro':                      # it hums
        for y in range(18, 40, 4):
            d.put('aura', {(x - 3, y), (x + 3, y + 2)}, '#b0f8ff')
    elif iid == 'flamer':
        d.put('glow', box(x - 1, 15, x + 1, 17), '#ff8020')
        d.put('glow', {(x, 13), (x, 14), (x, 16)}, '#ffe060')


def kit(d, c):
    """Hats, shields, gloves and luck."""
    f = d.fig
    glove = c.equip.get('gloves')
    if glove:
        d.put('gloves', f.arms(39, 46, 1), '#d8a848')
        d.put('gloves', f.arms(39, 39, 1), '#8a5a28')
    if c.equip.get('helm'):
        d.put('helm', dome(7, 8.6, 9), '#f0c020')
        d.put('helm', box(19, 1, 20, 7), '#fff0a0')
        d.put('helm', box(10, 8, 29, 9), '#d09c10')
    weapon(d, c.equip.get('weapon'))
    if c.equip.get('weapon'):
        d.hand('#d8a848' if glove else None)
    x = d.sx
    iid = c.equip.get('shield')
    if iid == 'riotshield':
        d.put('shield', box(x - 5, 26, x + 6, 57), '#48586c')
        d.put('shield', {(q, y): '#c8e4f0' if (q + y) % 9 < 2 else '#88a8bc'
                         for q, y in box(x - 4, 27, x + 5, 56)})
        d.put('shield', box(x - 4, 42, x + 5, 45), '#2c3858')
        d.put('shield', {(q, 43) for q in range(x - 3, x + 5, 2)}, '#ffffff')
    elif iid:
        d.put('shield', ellipse(x, 41, 6.5, 6.5), '#8c96a0')
        for k in range(6):
            a = k * math.pi / 3
            d.put('shield', {(int(x + 4 * math.cos(a)),
                              int(41 + 4 * math.sin(a)))}, '#444c58')
        d.put('shield', ellipse(x, 41, 2, 2), BRIGHT)
    if c.equip.get('ring'):                 # on a bootlace
        d.put('gloves', {(16, 24), (17, 25), (18, 26), (23, 24), (22, 25),
                         (21, 26)}, '#2c2420')
        d.put('gloves', ellipse(20, 29, 3, 3), '#d03030')
        d.put('gloves', box(19, 28, 20, 29), '#fff0f0')


DRESS = {'Brawler': ('#b8a888', '#4c5870', '#4a3424'),
         'Gunner': ('#8c3c34', '#5c5044', '#3c2c24'),
         'Tinker': ('#5878a0', '#6c6c5c', '#4a3c30'),
         'Scout': ('#6c7c50', '#6a5840', '#4a3424')}


def dress(c):
    look = look_of(c, LOOKS, make)
    awake = c.alive and c.status != 'asleep'
    d = Dress(look, shut=not awake)
    f = d.fig
    shirt, trousers, boots = DRESS.get(c.cls, DRESS['Scout'])
    clothes(d, shirt, trousers, boots, 59, 31)
    d.put('belt', f.torso(37, 38), '#3c2c20')
    d.put('belt', box(19, 37, 20, 38), GOLD)
    d.put('legs', box(15, 54, 17, 56), shade(trousers, 1.3))    # a patch
    if c.race == 'Mutant Animal':
        beast(d, look)
    elif c.race == 'Mutant Plant':
        plant(d, look)
    elif c.race == 'Android':
        if not awake:                       # its lamps go out
            look['eyes'] = '#39424c'
        android(d, look)
    odd = [m for m in list(c.traits) + list(c.powers) if m in MUTATIONS]
    for m in odd:
        if m in UNDER:
            MUTATIONS[m](d)
    fn = ARMOUR.get(c.equip.get('armor'))
    if fn:
        fn(d)
    for m in odd:
        if m not in UNDER:
            MUTATIONS[m](d)
    if not awake:
        d.skip('ears', box(14, 10, 25, 14))
    kit(d, c)
    return d


def backdrop(s, x, y, w, h):
    """The wastes at evening, and what's left of Carvel."""
    ground = h - 40
    for j in range(ground):
        s.rect(x, y + j, w, 1, mix('#6c5878', '#e8a868', j / ground))
    for k in range(13):                     # broken towers
        bx = k * 10 - 3
        t = 26 + (k * 37) % 41
        s.rect(x + bx, y + ground - t, 8, t, rgb('#8a6468'))
        s.rect(x + bx + 5, y + ground - t - 5, 3, 5, rgb('#8a6468'))
    s.rect(x, y + ground, w, 40, rgb('#a87848'))
    for k in range(26):
        s.rect(x + k * 47 % w, y + ground + 3 + k * 13 % 36, 5, 1,
               rgb('#8a5e38' if k % 3 else '#c89860'))


figure = figure_hook(dress, backdrop)
