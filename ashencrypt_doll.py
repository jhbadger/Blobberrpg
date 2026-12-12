"""The Ashen Crypt's people on their character sheets: humans, slim elves
with pointed ears, broad, bearded dwarves and little barefoot halflings,
wearing and carrying what they have equipped."""

from blobber.doll import box, ellipse, flare, legs, mirror, shade, blend
from blobber.figures import (Dress, look_of, figure_hook, held, blade, haft,
                             clothes, pads, dome, greaves, shoes, WOOD, DARKWOOD,
                             STEEL, BRIGHT, IRON, GOLD)
from blobber.gfx import mix, rgb

LOOKS = {
    ('Brannoc', 'Fighter'): dict(man=True, build='mighty', skin='#e0b08c',
                                 hair='#5a3420', hairdo='short',
                                 eyes='#3868d0'),
    ('Hild', 'Paladin'): dict(man=False, skin='#f0c4a4', hair='#d8702c',
                              hairdo='braids', eyes='#2a8a4a'),
    ('Torvald', 'Fighter'): dict(man=True, skin='#dca07c', hair='#8a3a1c',
                                 beard='#a84c20', hairdo='short',
                                 eyes='#707888'),
    ('Pip Underbough', 'Rogue'): dict(man=True, skin='#ecc09c',
                                      hair='#8a5a2c', hairdo='curls',
                                      eyes='#6a3a22'),
    ('Mother Aveline', 'Priest'): dict(man=False, skin='#b07850',
                                       hair='#b0b0b8', hairdo='bun',
                                       lines=True, eyes='#6a3a22'),
    ('Elowen', 'Mage'): dict(man=False, skin='#f8dcc4', hair='#f0e0a0',
                             hairdo='long', eyes='#8040c0'),
}
SKINS = ['#f8dcc4', '#f0c8a8', '#dca880', '#c08858', '#98603c', '#6a4028']
HAIRS = ['#22202a', '#5a3420', '#8a3a1c', '#d8702c', '#e8c860', '#b0b0b8']
EYES = ['#6a3a22', '#3868d0', '#2a8a4a', '#707888']

# What each class wears under its armour: shirt, trousers, boots.
DRESS = {'Fighter': ('#a03838', '#5c4a3c', '#4a3020'),
         'Paladin': ('#e8e4d8', '#40507c', '#5a4030'),
         'Rogue':   ('#3c5c3c', '#3c3630', '#2e2620'),
         'Priest':  ('#e8dcc0', '#8a7a60', '#6a4c30'),
         'Mage':    ('#5a48a8', '#38306c', '#3c2c50')}

# Rows left out of the figure (see Dress.rows): how short they are.
SHORT = {'Dwarf': (30, 34, 38, 41) + tuple(range(46, 66, 2)),
         'Halfling': (28, 31, 34, 37, 40, 42) +
         tuple(y for y in range(46, 66) if y % 3)}


def make(c, rng, man=None):
    if man is None:
        man = rng.random() < 0.5
    dwarf = c.race == 'Dwarf'
    look = dict(man=man, skin=rng.choice(SKINS), hair=rng.choice(HAIRS),
                eyes=rng.choice(EYES))
    if c.race == 'Elf':
        look.update(skin=rng.choice(SKINS[:3] + ['#c8b8e0']),
                    hair=rng.choice(['#f0e0a0', '#e8e8f0', '#22202a',
                                     '#8a3a1c']),
                    eyes=rng.choice(['#8040c0', '#2a8a4a', '#c89020']))
    if man:
        look['hairdo'] = {'Elf': 'long', 'Halfling': 'curls'}.get(
            c.race, rng.choice(['short', 'short', 'bald', 'pixie']))
        if dwarf:
            look['beard'] = look['hair']
        elif c.race == 'Human' and rng.random() < 0.5:
            look['beard'] = look['hair']
    else:
        look['hairdo'] = rng.choice(
            ['braids', 'bun'] if dwarf else ['curls', 'bob']
            if c.race == 'Halfling' else ['long', 'bob', 'ponytail', 'bun'])
    strong = c.cls in ('Fighter', 'Paladin')
    look['build'] = {'Dwarf': 'bigman', 'Halfling': 'petite',
                     'Elf': 'petite' if not man else 'athletic'}.get(
        c.race, ('mighty' if strong else 'man') if man else
        'athletic' if strong else 'statuesque')
    return look


# -------------------------------------------------------------- the armour

def robes(d, c):
    f = d.fig
    main, trim = {'Mage': ('#5040a0', '#e8c850'),
                  'Priest': ('#ece4d0', '#d0a030')}.get(
        c.cls, ('#8a6a48', '#c8a878'))
    d.put('suit', (f.torso(23, 44, 1) - ellipse(20, 22, 3, 3.5)) |
          f.arms(24, 34) | f.arms(35, 41, 1), main)
    d.put('suit', f.arms(40, 41, 1), trim)
    d.put('skirt', flare(38, 66, f.half(42), 11), main)
    d.put('skirt', flare(65, 66, 11, 11), trim)
    d.put('belt', f.torso(35, 36, 1), trim)
    if c.cls == 'Mage':
        for x, y in ((14, 45), (24, 49), (16, 55), (26, 59), (12, 62),
                     (21, 62)):
            d.put('belt', {(x, y), (x + 1, y), (x - 1, y), (x, y + 1),
                           (x, y - 1)}, trim)
    else:                                   # folds, or a priest's stole
        for x in (16, 23):
            d.put('belt', box(x, 37, x + (c.cls == 'Priest'), 62),
                  trim if c.cls == 'Priest' else shade(main, 0.75))


def leather(d, c):
    f = d.fig
    d.put('over', f.torso(24, 42, 1) - ellipse(20, 23, 4, 3), '#8a5630')
    for y in range(26, 34, 2):              # laced up the front
        d.put('over', {(18, y), (21, y), (19, y + 1), (20, y + 1)},
              '#e0c090')
    d.put('over', pads(f, 3.4), '#744624')
    for x in range(12, 28, 4):              # a skirt of strips
        d.put('skirt', box(x, 43, x + 2, 49), '#744624')
        d.put('skirt', {(x + 1, 48)}, STEEL)
    d.put('belt', f.torso(36, 37, 1), '#4a2c18')
    d.put('belt', box(18, 36, 21, 37), GOLD)


def mail(d, light, dark, trim, low=51):
    """Rings of metal, to the thigh."""
    f = d.fig
    px = (f.torso(23, 44, 1) - ellipse(20, 22, 3, 2)) | f.arms(24, 36, 0)
    sk = flare(43, low, f.half(43) + 1, f.half(43) + 2)
    for where, shape in (('over', px), ('skirt', sk)):
        d.put(where, {(x, y): dark if (x + (y % 4 // 2)) % 2 and y % 2
                      else light for x, y in shape})
    d.put('skirt', flare(low, low, f.half(43) + 2, f.half(43) + 2), trim)
    d.put('belt', f.torso(36, 37, 1), '#5a3820')
    d.put('belt', box(18, 36, 21, 37), trim)


def chain(d, c):
    mail(d, '#a4b0be', '#66707e', '#8a94a0')


def elvenmail(d, c):
    mail(d, '#c8f0e0', '#78b8a8', GOLD, 49)
    d.put('belt', d.fig.torso(24, 24, 1), GOLD)
    # a leaf for a clasp
    d.put('belt', ellipse(20, 28, 1.8, 3.2), '#50b060')
    d.put('belt', box(20, 26, 20, 31), '#2c7038')


def plate(d, c):
    f = d.fig
    d.put('over', f.torso(23, 36, 1), STEEL)
    d.put('skirt', flare(37, 46, f.half(37), f.half(42) + 1), STEEL)
    d.put('over', f.arms(29, 44), '#8c98a8')
    d.put('belt', f.arms(36, 42, 1), STEEL)
    d.put('over', pads(f, 4.6), '#c8d4e2')
    d.put('over', box(19, 25, 19, 34), BRIGHT)      # the ridge
    for y in (37, 40, 43):
        d.put('skirt', f.torso(y, y, 0), '#7c8898')
    d.put('belt', f.torso(35, 35, 1), GOLD)
    d.put('boots', legs(45, 67), '#8c98a8')
    d.put('boots', greaves(45, 53) | greaves(59, 67) | shoes(), STEEL)
    d.put('boots', mirror(ellipse(17, 56.5, 3.2, 2.6)), BRIGHT)


ARMOUR = dict(robes=robes, leather=leather, chain=chain, plate=plate,
              elvenmail=elvenmail)


def tabard(d, main, trim):
    """A knight's, over the armour, with a sun on it."""
    px = box(15, 24, 24, 44) | flare(45, 54, 5, 6)
    d.put('belt', px, main)
    d.put('belt', box(15, 24, 15, 44) | box(24, 24, 24, 44) |
          box(14, 54, 25, 54), trim)
    d.put('belt', ellipse(20, 30, 2.5, 2.5) | box(19, 26, 20, 33) |
          box(16, 29, 23, 30), GOLD)
    d.put('belt', box(15, 37, 24, 38), '#5a3820')


# -------------------------------------------------- helms, shields, weapons

def helmet(d, iid):
    if iid == 'cap':
        d.put('helm', dome(8) | box(12, 9, 13, 15) | box(26, 9, 27, 15),
              '#8a5630')
        d.put('helm', box(12, 8, 27, 8), '#5c3818')
        d.put('helm', box(19, 2, 20, 7), '#a87040')
    elif iid in ('helm', 'minerhelm'):
        miner = iid == 'minerhelm'
        main = '#c09048' if miner else STEEL
        d.put('helm', dome(9, 8.6, 9.4), main)
        d.put('helm', box(11, 9, 28, 9), shade(main, 0.65))
        if miner:
            d.put('helm', box(10, 10, 29, 10), shade(main, 0.8))
            d.put('helm', ellipse(20, 5.5, 3, 3), IRON)
            d.put('glow', ellipse(20, 5.5, 2, 2), '#fff0a0')
            d.put('glow', {(15, 3), (24, 3), (14, 6), (25, 6), (19, 0),
                           (20, 0)}, '#ffe060')
        else:
            d.put('helm', box(19, 1, 20, 14), BRIGHT)
            d.put('helm', box(12, 10, 13, 17) | box(26, 10, 27, 17),
                  '#8c98a8')


def shield(d, iid):
    x = d.sx
    if iid == 'buckler':
        d.put('shield', ellipse(x, 41, 6, 6), WOOD)
        d.put('shield', ellipse(x, 41, 6, 6) - ellipse(x, 41, 4.8, 4.8),
              IRON)
        d.put('shield', ellipse(x, 41, 2, 2), STEEL)
    elif iid:
        px = {(q, y) for y in range(28, 55) for q in range(x - 7, x + 8)
              if abs(q - x) <= (6 if y < 40 else 6 - (y - 40) * 0.45)}
        d.put('shield', {(q, y): '#3858b0' if (q < x) == (y < 40)
                         else '#e8e4d8' for q, y in px})
        rim = {q for q in px if any((q[0] + i, q[1] + j) not in px
                                    for i, j in ((1, 0), (-1, 0), (0, 1),
                                                 (0, -1)))}
        d.put('shield', rim, GOLD)
        d.put('shield', ellipse(x + 0.5, 40.5, 2, 2), GOLD)


def hammer(head, trim, size=4):
    return haft(20) + [(19, 25, -size, size, head),
                       (19, 25, -size, -size, trim),
                       (19, 25, size, size, trim), (26, 26, -1, 1, trim)]


WEAPONS = {
    'dagger': blade(14, hilt=IRON, wide=0),
    'staff': haft(34, -24, WOOD, 1) + [(30, 34, -1, 2, '#a87848'),
                                       (-3, 3, 0, 1, DARKWOOD)],
    'club': haft(8) + [(8, 13, -1, 1, WOOD), (13, 22, -2, 2, '#9c6c40'),
                       (15, 15, -1, -1, DARKWOOD), (19, 19, 1, 1, DARKWOOD)],
    'mace': haft(16, -6) + [(17, 23, -2, 2, STEEL), (18, 22, -3, 3, STEEL),
                            (19, 19, -4, 4, IRON), (21, 21, -4, 4, IRON)],
    'shortsword': blade(21, hilt=IRON),
    'longsword': blade(32),
    'warhammer': hammer(STEEL, IRON, 3),
    'battleaxe': haft(26) + [(16, 25, -5, -1, STEEL), (14, 27, -6, -5,
                                                       BRIGHT),
                             (16, 25, 1, 3, STEEL), (15, 26, 4, 4, BRIGHT)],
    'embersword': [(-3, -3, -1, 1, '#5a2020'), (-2, 2, 0, 0, '#2c1414'),
                   (3, 3, -3, 3, '#5a2020'), (4, 30, -2, 2, '#e84818'),
                   (4, 32, -1, 1, '#ff9a20'), (4, 33, 0, 0, '#fff0a0')],
    'saintmace': haft(16, -6, '#f0ece0') + [
        (17, 24, -3, 3, GOLD), (18, 23, -4, 4, GOLD),
        (20, 21, -3, 3, '#ffffff'), (18, 23, 0, 0, '#ffffff'),
        (25, 27, 0, 0, GOLD)],
    'brokkhammer': hammer('#7c88a0', GOLD, 5) + [
        (20, 24, -2, -2, '#60d8ff'), (22, 22, -3, -1, '#60d8ff'),
        (20, 24, 2, 2, '#60d8ff'), (24, 24, 1, 3, '#60d8ff')],
}


def bow(d):
    """A short bow, its string to the left, and a quiver behind."""
    hx = d.hx - 2
    px = {}
    for t in range(-17, 18):
        u = round(5 * (t / 17.0) ** 2)
        px[(hx - u, 44 - t)] = px[(hx - u + 1, 44 - t)] = '#a06c38'
        px[(hx - 6, 44 - t)] = '#e8e4d8'
    d.put('held', px)
    d.put('behind', {(27 + (30 - y) // 5 + k, y): '#744624'
                     for y in range(20, 34) for k in range(5)})
    d.put('behind', box(29, 14, 29, 20) | box(32, 15, 32, 20), '#e8d8b0')
    d.put('behind', box(28, 13, 30, 15) | box(31, 14, 33, 16), '#c83838')


def crossbow(d):
    px = held(d.hx, [(-8, 14, 0, 1, WOOD), (15, 18, 0, 1, IRON),
                     (2, 20, 0, 0, STEEL), (-3, -1, 2, 3, IRON)])
    for u in range(-6, 8):
        y = 44 - 15 + abs(u) // 2
        px[(d.hx - 4 + u, y)] = px[(d.hx - 4 + u, y + 1)] = '#5c6470'
    d.put('held', px)


def weapon(d, iid):
    if iid == 'shortbow':
        bow(d)
    elif iid == 'crossbow':
        crossbow(d)
    elif iid:
        d.put('held', held(d.hx, WEAPONS.get(iid) or blade(24)))
        if iid == 'embersword':
            for t, u in ((12, -4), (19, 4), (26, -4), (33, 2), (30, 5)):
                d.put('glow', {(d.hx - 3 + u, 44 - t)},
                      '#ffc040')


def ring(d, iid):
    """On the shield hand: big enough to see, and what it does about the
    wearer."""
    if not iid:
        return
    gem, light = {'wardring': ('#50a0ff', '#a8d8ff'),
                  'runering': ('#ff8030', '#ffd890')}.get(
        iid, ('#e04060', '#ffc0d0'))
    d.put('glow', box(d.sx - 1, 43, d.sx + 1, 43), GOLD)
    d.put('glow', {(d.sx, 42), (d.sx, 43)}, gem)
    for x, y in ((4, 20), (35, 20), (3, 54), (36, 55), (33, 8), (6, 8)):
        d.put('aura', {(x, y), (x + 1, y), (x - 1, y), (x, y + 1),
                       (x, y - 1)}, light)


# ---------------------------------------------------------- the whole person

def dress(c):
    look = look_of(c, LOOKS, make)
    d = Dress(look, shut=not c.alive or c.status == 'asleep')
    f = d.fig
    d.cut = SHORT.get(c.race, ())
    shirt, trousers, boots = DRESS.get(c.cls, DRESS['Fighter'])
    half = c.race == 'Halfling'
    clothes(d, shirt, trousers, None if half else boots)
    d.put('belt', f.torso(37, 38), '#4a2c18')
    if half:                                # big, bare, hairy feet
        d.skip('legs', legs(60, 67))
        d.put('body', box(13, 67, 18, 69) | box(21, 67, 26, 69), d.skin)
        d.put('body', box(15, 67, 17, 67) | box(22, 67, 24, 67),
              look['hair'])
    if c.race == 'Elf':
        ear = {(26, 14), (27, 14), (26, 13), (27, 13), (28, 13), (27, 12),
               (28, 12), (29, 12), (28, 11), (29, 11), (30, 10), (29, 10),
               (30, 9), (31, 8)}
        d.put('ears', mirror(ear), d.skin)
        d.put('ears', mirror({(27, 13), (28, 12)}), shade(d.skin, 0.75))
    if c.race == 'Dwarf' and look.get('beard'):
        hair = look['beard']
        px = {(x, y) for y in range(15, 34) for x in range(12, 28)
              if abs(x - 19.5) < (7 if y < 22 else 7 - (y - 22) * 0.5)}
        px -= box(17, 16, 22, 17) | ellipse(20, 12, 5.5, 4.5)
        d.put('beard', {(x, y): hair if (x + y // 3) % 3 else
                        shade(hair, 0.75) for x, y in px})
        d.put('beard', box(15, 16, 24, 16), blend(hair, '#ffffff', 0.2))
        d.put('beard', box(18, 29, 21, 30), GOLD)
    fn = ARMOUR.get(c.equip.get('armor'))
    if fn:
        fn(d, c)
    if c.cls == 'Paladin':
        tabard(d, '#f0ece0', '#3858b0')
    elif c.cls == 'Priest':                 # a holy sign on a cord
        d.put('belt', {(16, 25), (17, 26), (18, 27), (23, 25), (22, 26),
                       (21, 27)}, '#6a4c30')
        d.put('belt', box(19, 28, 20, 33) | box(17, 29, 22, 30), GOLD)
    elif c.cls == 'Rogue':                  # a scarf, and a pouch
        d.put('belt', box(14, 21, 25, 23), '#a03030')
        d.put('belt', box(23, 24, 25, 31), '#a03030')
        d.put('belt', box(23, 38, 26, 42), '#8a5a30')
    helmet(d, c.equip.get('helm'))
    glove = c.equip.get('gloves')
    if glove:
        d.put('gloves', f.arms(37, 45, 1), '#8c98a8')
        d.put('gloves', f.arms(37, 38, 1), BRIGHT)
    weapon(d, c.equip.get('weapon'))
    if c.equip.get('weapon'):
        d.hand('#a8b4c4' if glove else None)
    shield(d, c.equip.get('shield'))
    ring(d, c.equip.get('ring'))
    return d


def backdrop(s, x, y, w, h):
    """The undercroft's wall, by torchlight."""
    floor = h - 26
    for r in range(0, floor, 15):
        for k in range(-1, w // 26 + 2):
            bx = k * 26 + (r // 15 % 2) * 13
            near = max(0.0, 1 - (abs(bx + 13 - w / 2) / w +
                                 abs(r - 60) / 170))
            col = mix('#24222e', '#6a5a58', near)
            s.rect(x + bx, y + r, 25, 14, mix(col, '#000000',
                                              (k * 7 + r) % 5 * 0.04))
    s.rect(x, y + floor, w, 26, rgb('#3a3230'))
    for k in range(3):
        s.rect(x, y + floor + k * 9, w, 1, rgb('#241e1e'))


figure = figure_hook(dress, backdrop)
