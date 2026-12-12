"""The squad of the Iron Vigil on their character sheets: where each was
born shows in the face (a hive brand, a forge-world eye, war paint, the
pallor of the void), their calling in what they wear over their plate,
and their arms and armour as equipped."""

from blobber.doll import box, ellipse, flare, legs, mirror, shade
from blobber.figures import (Dress, look_of, figure_hook, held, clothes,
                             pads, greaves, shoes, STEEL, BRIGHT, IRON, GOLD,
                             BLACK)
from blobber.gfx import mix, rgb

LOOKS = {
    ('Dask', 'Assault'): dict(man=True, skin='#c08858', hair='#22202a',
                              hairdo='pixie', beard='#22202a',
                              eyes='#c89020'),
    ('Sgt Varro', 'Sergeant'): dict(man=True, skin='#dca880',
                                    hair='#b0b0b8', hairdo='short',
                                    lines=True, eyes='#707888'),
    ('Holm', 'Gunner'): dict(man=True, skin='#f0c8a8', hair='#d8702c',
                             hairdo='short', beard='#d8702c',
                             eyes='#3868d0'),
    ('Ferro', 'Techwright'): dict(man=True, skin='#98603c', hair='#22202a',
                                  hairdo='bald', eyes='#6a3a22'),
    ('Ansel', 'Confessor'): dict(man=True, skin='#f0c8a8', hair='#5a3420',
                                 hairdo='short', eyes='#2a8a4a'),
    ('Mira Vey', 'Psion'): dict(man=False, skin='#dcd4ec', hair='#e8e8f0',
                                hairdo='bob', eyes='#a040e0'),
}
SKINS = ['#f8dcc4', '#f0c8a8', '#dca880', '#c08858', '#98603c', '#6a4028']
HAIRS = ['#22202a', '#5a3420', '#8a3a1c', '#d8702c', '#e8c860', '#b0b0b8']


def make(c, rng, man=None):
    if man is None:
        man = rng.random() < 0.6
    void = c.race == 'Void-born'
    look = dict(man=man, hair=rng.choice(HAIRS), eyes=rng.choice(
        ['#6a3a22', '#3868d0', '#2a8a4a', '#707888']),
        skin=rng.choice(SKINS))
    if void:
        look.update(skin=rng.choice(['#dcd4ec', '#d4dcec', '#e8e0e8']),
                    eyes='#a040e0', hair=rng.choice(['#e8e8f0', '#22202a',
                                                     '#7848b0']))
    feral = c.race == 'Feral-born'
    look['hairdo'] = rng.choice(
        (['long', 'pixie'] if feral else ['short', 'short', 'bald'])
        if man else ['braids', 'long'] if feral else
        ['bob', 'pixie', 'bun', 'ponytail'])
    if man and not void and rng.random() < (0.8 if feral else 0.3):
        look['beard'] = look['hair']
    slight = c.cls in ('Techwright', 'Psion') or void
    look['build'] = ('man' if slight else 'bigman' if feral else 'mighty') \
        if man else ('statuesque' if slight else 'mighty' if feral else
                     'athletic')
    return look


# ----------------------------------------------------- where they were born

def born(d, c):
    if c.race == 'Hive-born':               # a tally brand under the eye
        for x in (21, 23, 25):
            d.put('ears', box(x, 15, x, 16), '#283858')
    elif c.race == 'Forge-born':            # a glass eye, in brass
        d.put('ears', box(21, 10, 25, 15), '#b08838')
        d.put('ears', box(22, 11, 24, 14), '#4a1010')
        d.put('ears', box(22, 12, 23, 13), '#ff5030')
        d.put('ears', box(25, 13, 27, 13) | box(26, 14, 26, 20), '#8a94a4')
    elif c.race == 'Feral-born':            # war paint, and a tooth charm
        d.put('ears', box(14, 14, 18, 15) | box(21, 14, 25, 15), '#c83020')
        d.put('ears', box(19, 5, 20, 10), '#c83020')
        for x in (16, 19, 22):
            d.put('beard', box(x, 23, x + 1, 25) | {(x, 26)}, '#f4ecd0')
    elif c.race == 'Void-born':             # great dark eyes, lit within
        for x in (15, 22):
            d.put('ears', box(x, 11, x + 2, 15), '#1c1030')
            d.put('ears', box(x + 1, 12, x + 1, 14), d.look['eyes'])
            d.put('ears', {(x, 12)}, '#ffffff')


# -------------------------------------------------------------- the armour

def harness(d):
    f = d.fig
    d.put('over', f.torso(26, 39, 1), '#6c7248')
    d.put('over', pads(f, 3), '#6c7248')
    d.put('belt', box(14, 24, 15, 38) | box(24, 24, 25, 38), '#3c3424')
    d.put('belt', f.torso(37, 39, 1), '#3c3424')
    for x in (13, 17, 21, 25):
        d.put('belt', box(x, 38, x + 1, 41), '#8c8458')
    d.put('boots', mirror(ellipse(17, 56, 3, 3)), '#6c7248')


def suit(d, main, trim, big=0):
    """Powered plate: main and trim, and big how much more of it."""
    f = d.fig
    dark = shade(main, 0.6)
    d.put('legs', legs(45, 67) | f.torso(42, 44), dark)
    d.put('boots', greaves(46, 53) | greaves(58, 67) | shoes(1 + big), main)
    d.put('boots', mirror(ellipse(17, 56, 3.2, 2.4)), trim)
    d.put('over', f.arms(28, 45), dark)
    d.put('belt', f.arms(36, 43, 1), main)
    d.put('belt', f.arms(36, 36, 1), trim)
    d.put('over', f.torso(23, 33, 1 + big) | f.torso(34, 36), main)
    d.put('skirt', f.torso(37, 44), dark)
    d.put('skirt', box(14, 39, 17, 45) | box(22, 39, 25, 45), main)
    d.put('over', box(13, 22, 26, 23), trim)            # the gorget
    r = 4.8 + big * 0.9
    outer = pads(f, r, 25)
    d.put('gloves', outer, trim)
    d.put('gloves', pads(f, r - 1.3, 25), main)
    # the Vigil's lamp, burning on the breast
    d.put('belt', box(19, 26, 20, 31) | box(18, 28, 21, 30), trim)
    d.put('belt', box(19, 28, 20, 29), '#ffb040')


def voidplate(d):
    suit(d, '#5c708c', '#b03030')


def siegeplate(d):
    suit(d, '#50545c', '#d09828', 1)
    for x in range(12, 28):                 # hazard stripes
        for y in (40, 41, 42):
            d.put('belt', {(x, y)}, '#e8b020' if (x + y) // 2 % 2 else
                  '#22222a')


def templar(d):
    suit(d, '#e4e0d0', GOLD, 1)
    d.put('skirt', flare(43, 58, 4, 5), '#b02828')
    d.put('skirt', flare(57, 58, 5, 5), GOLD)
    d.put('skirt', box(19, 46, 20, 54) | box(17, 48, 22, 49), '#f4ecd0')


ARMOUR = dict(harness=harness, voidplate=voidplate, siegeplate=siegeplate,
              templar=templar)

# -------------------------------------------------------------- the calling


def calling(d, c):
    """What shows what they do, over any armour."""
    f = d.fig
    if c.cls == 'Sergeant':                 # a cloak
        d.put('behind', flare(24, 64, 10, 14), '#a02828')
        d.put('behind', flare(63, 64, 14, 14), GOLD)
        d.put('belt', box(13, 23, 15, 25) | box(24, 23, 26, 25), GOLD)
    elif c.cls == 'Assault':                # a tally of boardings
        for x in (23, 25):
            d.put('belt', box(x, 26, x, 30), '#f4f0e0')
        d.put('belt', box(22, 28, 26, 28), '#f4f0e0')
        d.put('gloves', box(d.sx - 1, 34, d.sx + 1, 36), '#c83020')
    elif c.cls == 'Gunner':                 # a bandolier
        for k in range(16):
            x, y = 12 + k, 25 + k
            if abs(x - 19.5) < f.half(y) + 1:
                d.put('belt', {(x, y), (x + 1, y), (x, y + 1)},
                      GOLD if k % 3 else '#4a3424')
    elif c.cls == 'Techwright':             # a third arm, and tools
        d.put('behind', box(30, 12, 31, 28) | box(26, 26, 31, 28), IRON)
        d.put('behind', box(30, 10, 36, 12), '#b08838')
        d.put('behind', box(35, 12, 36, 17) | box(33, 16, 38, 17) |
              box(33, 18, 34, 20) | box(37, 18, 38, 20), STEEL)
        d.put('belt', box(12, 39, 15, 43), '#8a5a30')
        d.put('belt', box(13, 36, 13, 39), STEEL)
    elif c.cls == 'Confessor':              # a stole, and sealed vows
        d.put('belt', box(14, 24, 16, 48) | box(23, 24, 25, 48), '#f0e8d0')
        for x in (14, 23):
            d.put('belt', box(x, 44, x + 2, 46) | box(x + 1, 43, x + 1, 47),
                  '#b02828')
            d.put('belt', box(x, 48, x + 2, 48), GOLD)
    elif c.cls == 'Psion':                  # a mantle, and the mind's fire
        d.put('skirt', flare(40, 60, f.half(40), 9) - box(17, 44, 22, 60),
              '#4c3478')
        d.put('belt', box(12, 22, 27, 25), '#4c3478')
        d.put('glow', box(19, 7, 20, 9) | {(18, 8), (21, 8)}, '#e080ff')
        d.put('glow', {(19, 8), (20, 8)}, '#ffffff')
        for x, y in ((8, 8), (31, 6), (6, 15), (33, 14), (9, 2), (30, 1)):
            d.put('aura', {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)},
                  '#c070ff')


# -------------------------------------------------- helms, shields, weapons

def helmet(d, iid):
    if not iid:
        return
    for k in ('ears', 'face', 'hairfront', 'glow'):
        d.skip(k, box(11, 2, 28, 20))
    war = iid == 'warhelm'
    main = '#50545c' if war else '#8494a8'
    d.put('helm', ellipse(20, 12, 8.6, 9.4) | box(13, 14, 26, 20), main)
    d.put('helm', box(13, 11, 26, 14), BLACK)           # the visor
    d.put('helm', box(14, 12, 17, 13) | box(22, 12, 25, 13),
          '#ff5030' if war else '#60e0f0')
    d.put('helm', box(16, 17, 23, 20), shade(main, 0.7))
    for x in (17, 19, 21):
        d.put('helm', box(x, 17, x, 20), BLACK)
    if war:
        d.put('helm', box(18, 0, 21, 9), '#b03030')     # its crest
        d.put('helm', mirror(box(26, 9, 28, 16)), GOLD)
    else:
        d.put('helm', mirror(box(27, 11, 28, 16)), IRON)


def shield(d, iid):
    if not iid:
        return
    x = d.sx
    if iid == 'mercyshield':
        main, rim, sign = '#f0ece0', GOLD, GOLD
    else:
        main, rim, sign = '#5c6470', IRON, '#e8b020'
    d.put('shield', box(x - 5, 25, x + 6, 58), rim)
    d.put('shield', box(x - 4, 26, x + 5, 57), main)
    d.put('shield', box(x - 3, 29, x + 4, 31), BLACK)   # the slit
    if iid == 'mercyshield':                # a ship under a star
        d.put('shield', {(x + k, 46 + abs(k) // 2 * -1 + 2)
                         for k in range(-3, 5)} |
              box(x - 2, 48, x + 3, 49) | box(x, 39, x + 1, 47), sign)
        d.put('shield', box(x - 2, 41, x + 3, 42) | box(x, 36, x + 1, 37),
              sign)
    else:
        for y in range(50, 56):
            for q in range(x - 4, x + 6):
                if (q + y) // 2 % 2:
                    d.put('shield', {(q, y)}, sign)


GUN, GUNDARK = '#5c6674', '#343a46'


def gun(stock, body, barrel, extra=(), wide=1):
    """A long gun held upright: t rows of its stock, body and barrel."""
    return [(stock, -1, 0, 2, '#4a3a30'), (0, body, -wide, 1, GUN),
            (0, body, 1, 1, GUNDARK),
            (body + 1, barrel, 0, 0, GUNDARK)] + list(extra)


WEAPONS = {
    'knife': [(-2, 2, 0, 0, BLACK), (3, 3, -1, 1, IRON),
              (4, 12, 0, 1, STEEL), (4, 14, 0, 0, BRIGHT)],
    'sidearm': [(-2, 2, 0, 2, '#4a3a30'), (2, 5, -1, 2, GUN),
                (6, 13, -1, 0, GUN), (12, 14, -1, 0, GUNDARK)],
    'rifle': gun(-10, 12, 28, [(3, 8, -4, -2, GUNDARK),
                               (13, 20, -1, 1, '#4a3a30'),
                               (27, 28, -1, 0, GUNDARK)]),
    'scattergun': gun(-9, 8, 21, [(9, 21, -1, 1, GUNDARK),
                                  (11, 16, -2, 2, '#7a5030'),
                                  (21, 21, -1, 1, IRON)]),
    'repeater': gun(-8, 16, 30, [(17, 30, -2, 1, IRON),
                                 (18, 30, -1, -1, BLACK),
                                 (18, 30, 1, 1, BLACK),
                                 (2, 11, -5, -3, '#70603c'),
                                 (5, 5, -5, -3, GOLD), (8, 8, -5, -3, GOLD),
                                 (30, 31, -2, 2, GUNDARK)], 2),
    'flamer': gun(-8, 14, 24, [(0, 11, -5, -3, '#b04028'),
                               (12, 12, -4, -4, GOLD),
                               (24, 25, -1, 1, IRON)]),
    'maul': [(-8, 16, 0, 0, '#4a4a54'), (17, 26, -3, 3, IRON),
             (18, 18, -4, 4, '#60c8ff'), (21, 21, -4, 4, '#60c8ff'),
             (24, 24, -4, 4, '#60c8ff')],
    'axe': [(-10, 28, 0, 0, '#4a4a54'), (17, 27, -5, -1, STEEL),
            (15, 29, -6, -5, BRIGHT), (19, 25, 1, 3, IRON),
            (21, 22, 4, 5, IRON)],
    'thermal': [(-3, 2, 0, 0, BLACK), (3, 4, -2, 2, IRON),
                (5, 30, -1, 1, '#ff7020'), (5, 32, 0, 0, '#fff0b0')],
    'arcwelder': [(-3, 2, 0, 1, BLACK), (3, 12, -2, 2, '#c89028'),
                  (6, 8, -2, 2, BLACK), (13, 18, -1, 1, IRON),
                  (19, 20, 0, 0, STEEL)],
}


def weapon(d, iid):
    if not iid:
        return
    if iid == 'burninghand':                # the Saint's gauntlet, worn
        x = d.hx
        flame = {(x + u, y) for y in range(26, 48) for u in range(-6, 5)
                 if abs(u + 1) <= (y - 24) * 0.3 and (u * 5 + y * 3) % 7}
        d.put('glow', flame, '#ff8020')
        d.put('glow', {(a, b) for a, b in flame
                       if abs(a - x + 1) <= (b - 30) * 0.2}, '#ffe070')
        d.put('glow', box(x - 2, 37, x + 2, 43), GOLD)
        d.put('glow', box(x - 2, 43, x + 2, 46), '#fff0b0')
        return
    d.put('held', held(d.hx, WEAPONS.get(iid) or WEAPONS['rifle']))
    x = d.hx - 3
    if iid == 'flamer':
        d.put('glow', {(x, 17), (x, 18), (x - 1, 18), (x + 1, 18)},
              '#60a0ff')
        d.put('glow', {(x, 16), (x, 15)}, '#ffc040')
    elif iid == 'arcwelder':
        d.put('glow', {(x, 22), (x - 2, 20), (x + 2, 21), (x - 1, 18),
                       (x + 3, 17), (x, 19)}, '#a0f0ff')
    elif iid == 'maul':
        d.put('glow', {(x - 5, 17), (x + 5, 21), (x - 4, 15), (x + 2, 15)},
              '#c0f0ff')


def charm(d, iid):
    if not iid:
        return
    cord = {(15, 24), (16, 25), (17, 26), (24, 24), (23, 25), (22, 26)}
    d.put('gloves', cord, '#c8a040')
    if iid == 'wardicon':                   # a gilt panel, and its ward
        d.put('gloves', box(17, 27, 22, 34), GOLD)
        d.put('gloves', box(18, 28, 21, 33), '#3050a0')
        d.put('gloves', box(19, 29, 20, 32), '#fff0b0')
        for x, y in ((3, 22), (36, 22), (3, 56), (36, 56)):
            d.put('aura', box(x - 1, y, x + 1, y) | box(x, y - 1, x, y + 2),
                  '#ffe890')
    else:
        d.put('gloves', ellipse(20, 29, 3, 3), GOLD)
        d.put('gloves', box(19, 28, 20, 30), '#fff4c0')


def dress(c):
    look = look_of(c, LOOKS, make)
    d = Dress(look, shut=not c.alive or c.status == 'asleep')
    f = d.fig
    clothes(d, '#3c4250', '#343844', '#26262e', 59)     # the undersuit
    d.put('suit', f.torso(23, 24) - box(18, 23, 21, 23), '#5c6474')
    d.put('belt', f.torso(37, 38), '#26262e')
    if c.alive and c.status != 'asleep':
        born(d, c)
    fn = ARMOUR.get(c.equip.get('armor'))
    if fn:
        fn(d)
    calling(d, c)
    helmet(d, c.equip.get('helm'))
    plated = c.equip.get('armor') in ('voidplate', 'siegeplate', 'templar')
    glove = c.equip.get('gloves')
    if glove:                               # great steel fists
        d.put('gloves', f.arms(35, 46, 1), '#98a4b4')
        d.put('gloves', f.arms(35, 36, 1), '#e89028')
        d.put('gloves', f.arms(41, 41, 1), BLACK)
    charm(d, c.equip.get('ring'))
    weapon(d, c.equip.get('weapon'))
    if c.equip.get('weapon') not in (None, 'burninghand'):
        d.hand('#98a4b4' if glove else '#3c4250' if plated else None)
    shield(d, c.equip.get('shield'))
    return d


def backdrop(s, x, y, w, h):
    """A bay of the Unbending Vow: ribs, a lamp and a deck of plates."""
    floor = h - 24
    for j in range(floor):
        s.rect(x, y + j, w, 1, mix('#1c2430', '#3c4856', j / floor))
    for k in range(5):                      # an arch of light behind them
        s.rect(x + 24 + k * 2, y + 20 - k * 3, w - 48 - k * 4, floor - 20 +
               k * 3, mix('#3c4856', '#8a8468', k / 6))
    for q in (4, w - 14):
        s.rect(x + q, y, 10, floor, rgb('#4a5666'))
        s.rect(x + q, y, 2, floor, rgb('#708094'))
        for j in range(10, floor, 24):
            s.rect(x + q + 4, y + j, 3, 3, rgb('#242c38'))
    s.rect(x, y + floor, w, 24, rgb('#2c323c'))
    s.rect(x, y + floor, w, 2, rgb('#b08838'))
    for q in range(0, w, 18):
        s.rect(x + q, y + floor + 2, 1, 22, rgb('#1c2028'))


figure = figure_hook(dress, backdrop)
