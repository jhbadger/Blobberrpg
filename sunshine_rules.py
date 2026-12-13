"""The rules of The Sunshine Squad, after the Super Babes role-playing
game: 600 character points to spend on statistics, powers and skills;
Power Points that pay for everything a heroine does and soak up what's
done to her; Hits To Kill behind them; Style, Fame and Blunder Points.

The statistics live in the engine's usual places: 'st' is MUSCLES, 'cn'
HEALTH, 'dx' MOVES, 'iq' BRAINS and 'lk' WILL, with 'looks' and 'per'
(PERSONALITY) besides.  Hit points are Hits To Kill (HTK), spell points
are Power Points (PP), a race is an origin and a class a kind of heroine.
c.pow is {power or skill: levels bought}, c.cp the points left to spend.
"""

import random

from blobber import rules
from blobber.rules import ITEMS, roll

# --------------------------------------------------------------- the stats

STATS = [('st', 'Muscles'), ('cn', 'Health'), ('dx', 'Moves'),
         ('looks', 'Looks'), ('iq', 'Brains'), ('lk', 'Will'),
         ('per', 'Personality')]
STAT_TEXT = {
    'st': 'How hard she hits, and a good many of her Hits To Kill.',
    'cn': 'Hits To Kill, and how fast her Power Points come back.',
    'dx': 'Hitting, not being hit, and moving first.',
    'looks': 'Makes people stop and stare; delicate if it is very high.',
    'iq': 'Striking at minds and machines, and shrugging off the same.',
    'lk': 'Getting up again: Power Points come back faster.',
    'per': 'The Whip: talking villains to a standstill.',
}
rules.STAT_NAMES.update(st='Muscles', iq='Brains', dx='Moves', cn='Health',
                        lk='Will')
rules.STAT_ABBR.update(st='MUS', iq='BRN', dx='MOV', cn='HEA', lk='WIL')

# (from this score, HTK bonus, what else it gives)
MUSCLES = [(0, -5, '-5'), (1, -4, '-4'), (3, -3, '-3'), (5, -2, '-2'),
           (7, -1, '-1'), (9, 0, '0'), (11, 1, '1'), (13, 2, '2'),
           (15, 3, '3'), (17, 5, '4'), (19, 7, '5'), (21, 10, '1d6'),
           (31, 20, '2d6'), (51, 30, '3d6'), (76, 40, '4d6'),
           (101, 50, '5d6'), (151, 60, '6d6'), (201, 70, '7d6')]
# PP regained each round of a fight
HEALTH = [(0, -5, 0), (1, -4, 0), (3, -3, 0), (5, -2, 0), (7, -1, 0),
          (9, 0, 0), (11, 1, 0), (13, 2, 0), (15, 3, 0), (17, 5, 0),
          (19, 7, 0), (21, 10, 0.1), (31, 25, 0.2), (51, 50, 0.25),
          (76, 75, 0.34), (101, 100, 0.5), (151, 125, 1), (201, 150, 2)]
# bonus to hit, hittability
MOVES = [(0, -4, (-4, 1)), (1, -3, (-3, 1)), (3, -2, (-2, 2)),
         (6, -1, (-1, 3)), (10, 0, (0, 4)), (13, 0, (0, 5)),
         (15, 1, (1, 6)), (17, 2, (2, 7)), (19, 3, (3, 8)), (21, 5, (4, 9)),
         (31, 10, (5, 10)), (51, 15, (5, 11)), (76, 20, (6, 12)),
         (101, 25, (6, 13)), (151, 30, (6, 14))]
LOOKS = [(0, 10, 0), (1, 5, 0), (3, 4, 0), (6, 3, 0), (9, 0, 0),
         (19, -1, 0), (21, -2, 0), (26, -3, 0), (51, -4, 0), (101, -5, 0)]
# bonus to strike a mind, how hard one is to strike
BRAINS = [(0, 10, (-5, 10)), (1, 5, (-3, 5)), (3, -2, (-2, 1)),
          (6, -1, (-1, 2)), (9, 0, (0, 3)), (12, 0, (0, 4)),
          (15, 0, (1, 5)), (17, 0, (2, 6)), (19, 1, (2, 7)),
          (21, 1, (3, 8)), (26, 2, (3, 9)), (51, 2, (4, 10)),
          (101, 3, (4, 11))]
WILL = [(0, -4, 0), (1, -3, 0), (3, -2, 0), (6, -1, 0), (9, 0, 0),
        (12, 1, 0.1), (15, 2, 0.2), (17, 3, 0.25), (19, 4, 0.5), (21, 5, 1),
        (26, 10, 2), (51, 15, 3), (101, 20, 4)]
TABLES = {'st': MUSCLES, 'cn': HEALTH, 'dx': MOVES, 'looks': LOOKS,
          'iq': BRAINS, 'lk': WILL, 'per': LOOKS}


def table(key, score):
    """(HTK bonus, the other thing) for a score."""
    out = TABLES[key][0]
    for row in TABLES[key]:
        if score >= row[0]:
            out = row
    return out[1], out[2]


# What level of attacker needs on a d20, over the target's hittability.
def need(level, hittability):
    edge = (8, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0, -1, -1, -2, -2, -3,
            -3, -4)[max(0, min(20, level))]
    return max(2, hittability + edge)


# ----------------------------------------------------------- what's for sale
#
# cost: CP for the first level; more: for each level after; max: how many.
# skill: learnt, so a plain Adventuress may have it.

P = {}


def power(pid, name, cost, text, more=0, max=1, unit='', skill=False):
    P[pid] = dict(name=name, cost=cost, more=more, max=max, unit=unit,
                  text=text, skill=skill)


power('inv', 'Invulnerability', 5, 'Takes a point off every blow, per '
      'point.', 5, 25, 'pt')
power('ff', 'Forcefield', 3, 'Takes a point off every blow while it is up; '
      '1 PP a round for every 2.', 3, 40, 'pt')
power('flight', 'Flight', 40, 'Punches anyone on the field, from any rank, '
      'and is harder to hit.')
power('heh', "Hit 'Em Harder", 20, 'Another d6 of damage with a punch.',
      20, 8, 'd6')
power('blast', 'Blast', 6, 'A bolt at one foe. 1 PP for each d6.', 6, 14,
      'd6')
power('big', 'Big Blast', 11, 'Hits a whole group. 3 PP for each d6.', 11,
      10, 'd6')
power('brain', 'Brain Blast', 8, 'Strikes one mind, whatever it is wearing. '
      '3 PP for each d6. No use on machines.', 8, 12, 'd6')
power('claws', 'Claws', 20, 'Halves armour, or with two levels ignores it.',
      20, 2)
power('growth', 'Growth', 80, 'Grows 11 feet taller for every two levels: '
      'harder blows and a better Whip, but easier to hit. 5 PP a level.', 30,
      9, 'lv')
power('heal', 'Healing', 50, 'I: 2 PP heal 1 HTK. II: and brings round the '
      'fallen. III: at 1 PP each.', 50, 3)
power('suck', 'Suck It Up', 100, 'Drinks energy: 4d6 from one foe, half of '
      'it hers to keep. Machines lose double.')
power('blind', 'Blinding Flash', 75, 'One group is dazzled for a round or '
      'two. 10 PP.')
power('illus', 'Illusions', 200, 'A whole group fights shadows for up to '
      'three rounds. 15 PP.')
power('minds', 'Control Minds', 300, 'One foe changes sides. 25 PP.')
power('machines', 'Control Machines', 150, 'One machine changes sides. 5 '
      'PP.')
power('invis', 'Invisibility', 35, 'Very hard to hit while it lasts. 10 PP '
      'a round.')
power('phase', 'Pass Through Stuff', 200, 'Takes the party through a wall. '
      '20 PP.')
power('places', 'Go Places', 100, 'Takes everyone home to the beach house. '
      '30 PP.')
power('regen', 'Immortality', 80, 'HTK come back by themselves, 1 a round.',
      25, 4, 'lv')
power('read', 'Read Minds', 30, 'Hears what someone is not saying. 2 PP.')
power('xray', 'See Through Things', 25, 'Puts the rooms all round on the '
      'map. 5 PP.')
power('dark', 'See in the Dark', 5, 'Darkness is no trouble.')
power('costume', 'Costume Change', 20, 'Changes clothes in the middle of a '
      'fight. 5 PP.')
power('martial', 'Martial Artist', 50, '+1 to hit and +1d6 with a punch.',
      50, 3, 'lv', skill=True)
power('acro', 'Acrobatics', 20, 'Reaches any foe, and is harder to hit.',
      skill=True)
power('aid', 'First Aid', 20, 'Patches everyone up for 2d6 HTK, once after '
      'each fight.', skill=True)
power('alarms', 'Alarms & Traps', 30, 'Opens locks and quiets alarms.',
      skill=True)
power('stealth', 'Stealth', 30, 'Fewer unwanted meetings, and the first '
      'move in most.', skill=True)
power('talk', 'Persuasion', 20, '+4 with the Whip.', skill=True)
power('sleuth', 'Detective Work', 20, 'Finds what is hidden.', skill=True)

ROMAN = ['', 'I', 'II', 'III']


def levels_cost(pid, n):
    p = P[pid]
    return 0 if n <= 0 else p['cost'] + p['more'] * (n - 1)


# ------------------------------------------------------- origins and kinds

ORIGINS = {
    'Adventuress': dict(cp=0, text='No powers at all, just nerve, practice '
                        'and a good tailor. No statistic over 20.'),
    'Scientific Accident': dict(cp=5, text='Never lick the apparatus.'),
    'Supernatural Accident': dict(cp=15, text='The wrong idol, the right '
                                  'moment.'),
    'Government': dict(cp=18, text='Your tax dollars at work.'),
    'Artificial Being': dict(cp=25, text='Built, grown or programmed.'),
    'Extraterrestrial': dict(cp=25, text='Not from around here.'),
    'Genetic Quirk': dict(cp=32, text='Born different, and dressed for it.'),
    'Supernatural Pupil': dict(cp=50, text='Years with a master of the '
                               'mystic arts.'),
    'Inventor': dict(cp=100, text='She built it herself. Starts with a suit '
                     'of powered armour and a ray pistol.',
                     gifts=['powersuit', 'raygun']),
}
BUDGET = 600
CP_LEVEL = 50

KINDS = {
    'Powerhouse': dict(
        abbr='Pow', text='Strong, tough, flies.',
        stats=(70, 51, 17, 14, 10, 17, 14), pow=dict(inv=8, flight=1, heh=2),
        gear=['leo_long', 'kneeboots', 'shortgloves', 'cape', 'domino']),
    'Acrobat': dict(
        abbr='Acr', text='Fast, and never where you swung.',
        stats=(31, 31, 51, 17, 12, 15, 17),
        pow=dict(acro=1, stealth=1, heh=2, martial=1, inv=4, claws=1),
        gear=['catsuit', 'ankleboots', 'shortgloves', 'domino']),
    'Blaster': dict(
        abbr='Bla', text='Bolts for one, bursts for a crowd.',
        stats=(12, 31, 21, 15, 14, 21, 14),
        pow=dict(blast=8, big=7, ff=15, flight=1),
        gear=['bodysuit', 'kneeboots', 'longgloves', 'visor']),
    'Mystic': dict(
        abbr='Mys', text='Shadows, secrets and surprises.',
        stats=(10, 25, 17, 16, 20, 26, 19),
        pow=dict(brain=7, illus=1, invis=1),
        gear=['strapless', 'fishnets', 'pumps', 'longcape', 'tophat']),
    'Mentalist': dict(
        abbr='Men', text='Strikes at the mind.',
        stats=(10, 25, 15, 15, 26, 26, 19),
        pow=dict(brain=10, read=1, ff=25, blind=1),
        gear=['jumpsuit', 'ankleboots', 'tiara']),
    'Medic': dict(
        abbr='Med', text='Keeps everyone else going.',
        stats=(11, 31, 17, 15, 17, 26, 19),
        pow=dict(heal=3, aid=1, brain=5, ff=20),
        gear=['nurse', 'tights', 'ankleboots', 'nursecap']),
    'Gadgeteer': dict(
        abbr='Gad', text='Has something for that.',
        stats=(11, 25, 19, 13, 26, 17, 13),
        pow=dict(machines=1, alarms=1, sleuth=1, aid=1),
        gear=['jumpsuit', 'combatboots', 'workgloves', 'visor', 'utility',
              'raygun']),
    'Giantess': dict(
        abbr='Gia', text='Grows on you.',
        stats=(40, 45, 13, 13, 10, 15, 15),
        pow=dict(growth=5, inv=8, heh=1),
        gear=['twopiece', 'kneeboots', 'shortgloves']),
}

rules.RACES.clear()
rules.RACES.update({k: dict(text=v['text']) for k, v in ORIGINS.items()})
rules.CLASSES.clear()
rules.CLASSES.update({k: dict(abbr=v['abbr'], hd=6, atk=0, gear={'all'},
                              skills=[], text=v['text'])
                      for k, v in KINDS.items()})

# a level for every so much experience, as the rules have it
XP = [0, 0, 1001, 2001, 3001, 4001, 6001, 8001, 10001, 15001, 20001, 25001]
rules.XP_TABLE[:] = XP
rules.MAX_LEVEL = len(XP) - 1
rules.GOLD_XP = 0
TITLES = ['New Kid on the Block', 'Rookie Heroine', 'Junior Heroine',
          'Mystery Woman', 'Vigilante', 'Heroine', 'Defender of Society',
          'Avenger of Evil', 'Sentinel of Justice', 'Big Leaguer', 'Champion',
          'Super Heroine']


def title(c):
    return TITLES[min(c.level, len(TITLES) - 1)]


# --------------------------------------------------------------- characters

def cost(c):
    """The CP a heroine's statistics, powers and origin come to."""
    return 2 * sum(getattr(c, k) for k, _ in STATS) + \
        ORIGINS[c.race]['cp'] + \
        sum(levels_cost(p, n) for p, n in c.pow.items())


def budget(c):
    return BUDGET + CP_LEVEL * (c.level - 1)


def stat_htk(c):
    return sum(table(k, getattr(c, k))[0] for k, _ in STATS)


def refresh(c):
    """Work out HTK and PP again, keeping whatever's been lost."""
    hurt, spent = c.maxhp - c.hp, c.maxsp - c.sp
    c.maxhp = max(5, stat_htk(c) + c.extra.get('htk', 4))
    c.maxsp = sum(getattr(c, k) for k, _ in STATS)
    if c.status == 'dead':
        c.hp = 0
    else:
        c.hp = max(1, c.maxhp - max(0, hurt))
    c.sp = max(0, c.maxsp - max(0, spent))


def new_character(c, rng):
    kind = KINDS[c.cls]
    for (k, _), v in zip(STATS, kind['stats']):
        setattr(c, k, v)
    c.pow = dict(kind['pow'])
    if c.race == 'Adventuress':
        c.pow = {k: n for k, n in c.pow.items() if P[k]['skill']}
        for k, _ in STATS:
            setattr(c, k, min(20, getattr(c, k)))
    c.bp = 0
    c.extra = {'htk': rng.randint(1, 6)}


def start_hp(c, rng):
    return max(5, stat_htk(c) + c.extra.get('htk', 4))


def level_up(c, rng):
    n = rng.randint(1, 6)
    c.extra['htk'] = c.extra.get('htk', 4) + n
    refresh(c)
    return ['%s, +%d HTK, %d character points to spend'
            % (title(c), n, budget(c) - cost(c))]


def max_pp(c, level):
    return sum(getattr(c, k) for k, _ in STATS)


def worn(c):
    """The pieces she has on, as item entries."""
    return [ITEMS[i] for i in c.equip.values() if i and i in ITEMS]


def lv(c, pid):
    """Levels of a power, with what her gadgets give her."""
    return c.pow.get(pid, 0) + sum(it.get('gives', {}).get(pid, 0)
                                   for it in worn(c))


def inv(c):
    """Points off every blow: her own and her costume's armour."""
    return lv(c, 'inv')


def hittability(c):
    h = table('dx', c.dx)[1][1] + sum(it.get('dodge', 0) for it in worn(c))
    return max(1, h + (1 if lv(c, 'flight') else 0) +
               (1 if lv(c, 'acro') else 0) - 2 * c.extra.get('stiff', 0))


def to_hit(c):
    return table('dx', c.dx)[1][0] + lv(c, 'martial') + \
        sum(it.get('hit', 0) for it in worn(c))


def weapon(c):
    iid = c.equip.get('weapon')
    return ITEMS.get(iid) if iid else None


def punch_dice(c, grown=0):
    """The dice of a punch, as (number of d6, plus)."""
    d, plus = 1, 0
    for s in (table('st', c.st)[1], GROWN[grown]):
        if 'd' in s:
            d += int(s.split('d')[0])
        else:
            plus += int(s)
    d += lv(c, 'heh') + lv(c, 'martial')
    wp = weapon(c)
    if wp and not wp.get('range'):
        d += wp.get('d6', 0)
    return d, plus


def dice(d, plus=0):
    return '%dd6%s' % (d, '%+d' % plus if plus else '')


# Growth: what each level adds to a blow, and takes from dodging it
GROWN = ['0', '5', '1d6', '2d6', '2d6', '3d6', '3d6', '4d6', '4d6', '5d6']


def grown_hit(n):
    return -(n + 1) // 3 if n else 0


def regen(c):
    """PP back each round of a fight, perhaps a fraction."""
    return max(table('cn', c.cn)[1], table('lk', c.lk)[1]) + 1


def take(c, dmg, shield=0):
    """Damage: armour, then PP, then HTK.  Returns the HTK lost."""
    dmg = max(0, dmg - inv(c) - shield)
    soak = min(c.sp, dmg)
    c.sp -= soak
    c.hp -= dmg - soak
    return dmg - soak


def save(c, kind, rng=random):
    """Roll under MOVES (a trap), HEALTH (gas, poison) or WILL."""
    stat = {'trap': c.dx, 'breath': c.dx, 'poison': c.cn,
            'paralyze': c.lk}.get(kind, c.lk)
    r = rng.randint(1, 20)
    return r != 20 and r <= min(19, stat)


# ------------------------------------------------------------ style and fame
#
# Colours count as matching when they're the same dye, or both near black,
# or both near white.

def _tone(col):
    r, g, b = (int(col[i:i + 2], 16) for i in (1, 3, 5))
    top, low = max(r, g, b), min(r, g, b)
    if top < 64:
        return 'black'
    if top - low < 28:
        return 'white' if top > 190 else 'grey'
    if top == r:
        return 'yellow' if g > r * 0.68 and g > b * 1.3 else \
            'pink' if b > r * 0.55 and b > g else \
            'orange' if g > b * 1.6 and g > r * 0.38 else 'red'
    if top == g:
        return 'teal' if b > g * 0.75 else 'green'
    return 'purple' if r > b * 0.6 and r > g else \
        'teal' if g > b * 0.8 else 'blue'


def colours_of(c, iid):
    return c.dyes.get(iid) or ITEMS[iid].get('colours', [])


STYLED = ('suit', 'legs', 'boots', 'gloves', 'cape', 'mask', 'belt')


def civvies(c):
    """In ordinary clothes, with nothing to give her away."""
    suit = c.equip.get('suit')
    if not suit or not ITEMS[suit].get('civvy'):
        return False
    return not any(c.equip.get(s) and not ITEMS[c.equip[s]].get('civvy')
                   for s in STYLED + ('weapon',))


def style(c):
    """How good the costume is, 0 to 8, and why: (score, [notes])."""
    pieces = [c.equip[s] for s in STYLED if c.equip.get(s)]
    if not c.equip.get('suit'):
        return 0, ['No costume at all']
    if civvies(c):
        return 0, ['In disguise: nobody looks twice']
    score, notes = 0, []
    tones = set()
    for iid in pieces:
        tones |= {_tone(x) for x in colours_of(c, iid)}
    if len(pieces) >= 3 and len(tones) <= 2:
        score += 3
        notes.append('Two colours, perfectly matched +3')
    elif len(pieces) >= 3 and len(tones) <= 3:
        score += 2
        notes.append('Colours work together +2')
    elif len(tones) > 5:
        score -= 1
        notes.append('Every colour in the box -1')
    themes = {}
    for iid in pieces + [i for i in (c.equip.get('weapon'),
                                     c.equip.get('gizmo')) if i]:
        for t in ITEMS[iid].get('themes', ()):
            themes[t] = themes.get(t, 0) + 1
    if themes:
        t = max(sorted(themes), key=lambda k: themes[k])
        if themes[t] >= 4:
            score += 3
            notes.append('A proper theme: %s +3' % t)
        elif themes[t] == 3:
            score += 2
            notes.append('Getting a theme: %s +2' % t)
    if c.equip.get('mask') and not ITEMS[c.equip['mask']].get('civvy'):
        score += 1
        notes.append('Secret identity +1')
    if c.equip.get('cape'):
        score += 1
        notes.append('Something to swish +1')
    n = len([i for i in pieces if ITEMS[i].get('torn')])
    if n:
        score -= min(3, n)
        notes.append('In need of mending -%d' % min(3, n))
    if not c.equip.get('boots'):
        score -= 1
        notes.append('Barefoot -1')
    return max(0, score), notes


def fame(c, g=None):
    f = c.level + c.extra.get('fame', 0)
    return f + (g.st.flags.get('squad_fame', 0) if g else 0)


def whip_bonus(c, g=None, grown=0):
    return c.per + fame(c, g) + c.level + style(c)[0] + \
        (4 if lv(c, 'talk') else 0) + max(0, grown - 1) + \
        (2 if c.looks >= 17 else 0) + \
        sum(it.get('whip', 0) for it in worn(c))


# ------------------------------------------------------------ blunder points
#
# The rules' "BE": a Blunder Point spent makes a thing certain, and runs the
# risk of a Blunder Event at the next night's rest.

MAX_BP = 3
EVENTS = [
    ('A tabloid links %s to a public figure. It is the Mayor. Neither of '
     'them has met the other.', None),
    ("The beach house's telephone number is one digit off a radio "
     "station's. %s spends the night taking requests.", 'tired'),
    ('The laundry goes wrong. Everything %s has on is now PINK.', 'pink'),
    ('%s wakes to a bad hair day. The bottle said "Honey Glow". The hair is '
     'green.', 'hair'),
    ("Three letters arrive for %s: I, R and S. The Squad's petty cash is "
     'audited.', 'audit'),
    ('%s wins the lottery, in costume, and cannot prove who she is. The '
     'charities ring up all the same.', None),
    ('%s is doorstepped by a man from the television. The interview is very '
     'dull, and everybody saw it.', 'fame-'),
    ('%s appears, by accident, in a jingle for Uncle Moe\'s Orange Drink. '
     'It catches on.', 'jingle'),
    ('%s comes down with an allergy, and sneezes until lunch.', 'tired'),
    ('A cult begins to worship %s. They are very polite, and bring '
     'casseroles.', 'heal'),
    ("%s's blind date turns out to be a reporter. The photograph is not "
     'flattering.', 'fame-'),
    ('A comedy programme does %s, with a wig and a bad accent. It is, '
     'annoyingly, quite funny.', 'fame+'),
]


def blunder(g, c):
    """At a night's rest: the Blunder Event, if it's her turn."""
    bp, c.bp = c.bp, 0
    if not bp or g.rng.randint(1, 20) > bp * 3:
        return None
    text, what = g.rng.choice(EVENTS)
    note = ''
    if what == 'pink':
        for s in STYLED:
            iid = c.equip.get(s)
            if iid and ITEMS[iid].get('colours'):
                c.dyes[iid] = ['#e878b0'] * len(ITEMS[iid]['colours'])
        note = ' (The dressing room can dye it back.)'
    elif what == 'hair':
        c.look['hair'] = '#4ab050'
        note = ' (The dressing room can put it right.)'
    elif what == 'audit':
        n = g.st.gold // 10
        g.st.gold -= n
        note = ' (%d dollars gone.)' % n
    elif what == 'tired':
        c.sp = c.maxsp // 2
        note = ' (Half her Power Points.)'
    elif what == 'jingle':
        g.st.gold += 150
        note = ' (150 dollars in royalties.)'
    elif what in ('fame-', 'fame+'):
        d = 1 if what == 'fame+' else -1
        c.extra['fame'] = c.extra.get('fame', 0) + d
        note = ' (Fame %+d.)' % d
    return 'BLUNDER EVENT! ' + text % c.name + note


# -------------------------------------------------------------------- items

rules.SLOTS = ('suit', 'legs', 'boots', 'gloves', 'cape', 'mask', 'belt',
               'weapon', 'gizmo')
rules.SLOT_OF.clear()
rules.SLOT_OF.update({s: s for s in rules.SLOTS})
rules.LOOT = ['cola', 'cola', 'bandage', 'smoothie', 'salts']
ITEMS.clear()

WHITE, BLACK, GREY = '#f4f0e8', '#22202a', '#8a8a98'
RED, ORANGE, YELLOW = '#c83048', '#e87830', '#f0c030'
GREEN, TEAL, BLUE, NAVY = '#3a9a50', '#28a0a0', '#3868d0', '#203070'
PURPLE, PINK, BROWN = '#7848b0', '#e878b0', '#8a5a30'
SILVER, GOLD = '#b8c4d0', '#e0b040'
DYES = [WHITE, SILVER, GREY, BLACK, RED, ORANGE, YELLOW, GOLD, GREEN, TEAL,
        BLUE, NAVY, PURPLE, PINK, BROWN]


def piece(iid, kind, name, shape, cols, price, themes='', text='', **kw):
    """Something to wear: shape is how sunshine_art draws it."""
    ITEMS[iid] = dict(kind=kind, name=name, shape=shape, colours=cols,
                      price=price, themes=tuple(themes.split()), text=text,
                      **kw)


# Suits.
piece('leotard', 'suit', 'Leotard', 'leotard', [RED, GOLD], 40, 'classic',
      'Where it all began.')
piece('leo_long', 'suit', 'Long-Sleeved Leotard', 'longleo', [BLUE, WHITE],
      45, 'classic star', 'Room for a nice big emblem.')
piece('strapless', 'suit', 'Stage Corset', 'strapless', [BLACK, PURPLE], 60,
      'magic night', 'Held up by stage magic.')
piece('twopiece', 'suit', 'Crop Top and Trunks', 'twopiece', [GREEN, YELLOW],
      35, 'jungle sport', 'For the heroine who may suddenly need the room.')
piece('bodysuit', 'suit', 'Bodysuit', 'bodysuit', [YELLOW, BLACK], 55,
      'classic tech', 'Neck to ankle, with a contrasting panel.')
piece('catsuit', 'suit', 'Catsuit', 'bodysuit', [ORANGE, WHITE], 60,
      'cat night', 'Purrfect, says the label.')
piece('tunic', 'suit', 'Belted Tunic', 'tunic', [WHITE, GOLD], 50,
      'classic myth', 'Very Mount Olympus.')
piece('jumpsuit', 'suit', 'Jumpsuit', 'jumpsuit', [SILVER, TEAL], 50,
      'tech space', 'Pockets!')
piece('nurse', 'suit', 'Candy-Striper Uniform', 'uniform', [WHITE, RED], 45,
      'medic', 'The stripes are traditional. The pockets are full of gauze.')
piece('robe', 'suit', 'Mystic Robe', 'robe', [PURPLE, GOLD], 70,
      'magic myth', 'Embroidered by someone who knew what it meant.')
piece('armor_scale', 'suit', 'Scale Mail Leotard', 'scale', [GOLD, RED], 260,
      'myth classic', 'Takes 3 points off every blow.', gives={'inv': 3})
piece('kevlar', 'suit', 'Kevlar Suit', 'kevlar', [NAVY, BLACK], 420,
      'tech night', 'Takes 5 points off every blow.', gives={'inv': 5})
piece('powersuit', 'suit', 'Powered Armour', 'armour', [RED, GOLD], 1500,
      'tech space', 'Takes 9 points off every blow and puts a d6 behind '
      'hers. Not light on its feet.', gives={'inv': 9, 'heh': 1}, dodge=-2)
piece('trench', 'suit', 'Trench Coat', 'trench', ['#b89868', BROWN], 60, '',
      'Collar up, nobody saw anything.', civvy=True)
piece('sundress', 'suit', 'Sundress', 'sundress', [YELLOW, WHITE], 30, '',
      'Just somebody visiting her grandmother.', civvy=True)
piece('gown', 'suit', 'Evening Gown', 'gown', [RED, GOLD], 120, 'night',
      'For charity balls and what interrupts them.', civvy=True)
piece('business', 'suit', 'Business Suit', 'business', [GREY, WHITE], 70, '',
      'Shoulder pads: the armour of 1994.', civvy=True)
piece('tee', 'suit', 'Squad T-Shirt and Shorts', 'tee', [WHITE, ORANGE], 10,
      '', 'From the gift shop. Proceeds to the roof fund.', civvy=True)

# Legs.
piece('tights', 'legs', 'Tights', 'tights', [WHITE], 10, 'classic',
      'Bring a spare pair.')
piece('fishnets', 'legs', 'Fishnets', 'fishnets', [BLACK], 12,
      'night magic', 'A stage tradition.')
piece('stripes', 'legs', 'Striped Stockings', 'stripes', [RED, WHITE], 14,
      'medic star', 'Candy cane or flag, as you please.')
piece('leggings', 'legs', 'Leggings', 'leggings', [BLACK], 15, 'sport night',
      'You can actually kick in these.')
piece('trousers', 'legs', 'Trousers', 'trousers', [NAVY], 25, 'tech',
      'Pockets, again.', civvy=True)
piece('skirt', 'legs', 'Flared Skirt', 'skirt', [RED, WHITE], 20,
      'classic star', 'Shorts underneath, always.')
piece('pleats', 'legs', 'Pleated Battle Skirt', 'pleats', [BROWN, GOLD], 45,
      'myth', 'Leather and brass: one point off every blow.',
      gives={'inv': 1})
piece('tigerlegs', 'legs', 'Tiger-Striped Tights', 'tiger', [ORANGE, BLACK],
      18, 'cat jungle', 'They were on sale.')
piece('leaflegs', 'legs', 'Vine Wraps', 'vines', [GREEN], 15, 'jungle',
      'Faux. No ferns were harmed.')
piece('kneepads', 'legs', 'Armoured Leggings', 'plated', [GREY, RED], 140,
      'tech space', 'Two points off every blow.', gives={'inv': 2})

# Boots.
piece('pumps', 'boots', 'Pumps', 'pumps', [BLACK], 15, 'magic night',
      'How does she run in those?', civvy=True)
piece('ankleboots', 'boots', 'Ankle Boots', 'ankle', [WHITE, GOLD], 20,
      'medic cat', 'Sensible heel.')
piece('kneeboots', 'boots', 'Knee Boots', 'knee', [RED, WHITE], 25,
      'classic star', 'The classic. Stripe down the front.')
piece('thighboots', 'boots', 'Thigh Boots', 'thigh', [BLACK, SILVER], 35,
      'night', 'They take four minutes to get on.')
piece('combatboots', 'boots', 'Combat Boots', 'combat', [BLACK, GREY], 30,
      'tech sport', 'One more point of damage, where it counts.')
piece('sandals', 'boots', 'Laced Sandals', 'sandals', [GOLD], 18,
      'myth jungle', 'Laced to the knee.', civvy=True)
piece('sneakers', 'boots', 'Sneakers', 'sneakers', [WHITE, RED], 15, 'sport',
      'Harder to hit, easier on the arches.', dodge=1, civvy=True)
piece('skates', 'boots', 'Rocket Skates', 'skates', [PINK, YELLOW], 380,
      'sport space', 'Two harder to hit, and quite loud.', dodge=2)
piece('jetboots', 'boots', 'Jet Boots', 'jet', [SILVER, RED], 900,
      'tech space', 'Gives FLIGHT to the flightless.', gives={'flight': 1})

# Gloves.
piece('shortgloves', 'gloves', 'Gloves', 'short', [WHITE], 10,
      'classic star medic', 'No fingerprints.')
piece('longgloves', 'gloves', 'Opera Gloves', 'long', [BLACK], 16,
      'night magic', 'For dramatic pointing.')
piece('gauntlets', 'gloves', 'Flared Gauntlets', 'gauntlets', [RED, GOLD], 30,
      'classic myth', 'They flare. That is the point of them.')
piece('workgloves', 'gloves', 'Rubber Work Gloves', 'gauntlets',
      [YELLOW, BLACK], 12, 'tech', 'Rated to forty thousand volts.')
piece('clawgloves', 'gloves', 'Clawed Gloves', 'claws', [ORANGE, WHITE], 160,
      'cat', 'Gives CLAWS: halves armour.', gives={'claws': 1})
piece('bracelets', 'gloves', 'Steel Bracelets', 'bracelets', [SILVER], 120,
      'myth star', 'One point off every blow, with a ping.',
      gives={'inv': 1})
piece('leafcuffs', 'gloves', 'Leaf Cuffs', 'bracelets', [GREEN], 12, 'jungle',
      'They grow on you.')
piece('powerfists', 'gloves', 'Power Fists', 'fists', [GREY, RED], 650,
      'tech space', "Another d6: HIT 'EM HARDER.", gives={'heh': 1})

# Capes, and other things on the back.
piece('cape', 'cape', 'Short Cape', 'short', [RED, GOLD], 25, 'classic star',
      'Mind the jet engines.')
piece('longcape', 'cape', 'Long Cape', 'long', [BLACK, PURPLE], 40,
      'classic magic night', 'The lining matters.')
piece('flagcape', 'cape', 'Star-Spangled Cape', 'flag', [NAVY, WHITE], 45,
      'star', 'Salute it.')
piece('scarf', 'cape', 'Long Scarf', 'scarf', [WHITE], 15, 'sport space',
      'Streams heroically even indoors.')
piece('leafcape', 'cape', 'Leaf Mantle', 'leaf', [GREEN, BROWN], 35, 'jungle',
      'Smells of rain.')
piece('labcoat', 'cape', 'Doctor\'s Coat', 'coat', [WHITE], 30, 'medic tech',
      'Worn open, for the swish.')
piece('wings', 'cape', 'Feathered Glider Wings', 'wings', [WHITE, GOLD], 850,
      'myth', 'Gives FLIGHT.', gives={'flight': 1})
piece('jetpack', 'cape', 'Jet Pack', 'jetpack', [SILVER, RED], 950,
      'tech space', 'Gives FLIGHT. Do not stand behind.',
      gives={'flight': 1})
piece('stealthcloak', 'cape', 'Stealth Cloak', 'long', [NAVY, BLACK], 480,
      'night', 'Three harder to hit.', dodge=3)

# Masks and headgear.
piece('domino', 'mask', 'Domino Mask', 'domino', [BLACK], 8, 'classic night',
      'Completely unrecognisable.')
piece('starmask', 'mask', 'Star-Spangled Mask', 'domino', [NAVY], 10,
      'classic star', 'Two eyeholes and a sense of duty.')
piece('cowl', 'mask', 'Cowl', 'cowl', [NAVY, WHITE], 20, 'classic night',
      'No peripheral vision whatever.')
piece('catears', 'mask', 'Cat-Eared Mask', 'catears', [ORANGE, PINK], 15,
      'cat', 'The ears are hers, or so she says.')
piece('tiara', 'mask', 'Tiara', 'tiara', [GOLD, RED], 40, 'myth star', 'Also '
      'a fair boomerang.', whip=1)
piece('visor', 'mask', 'Visor', 'visor', [TEAL], 30, 'tech space',
      'Everything is slightly blue.', hit=1)
piece('tophat', 'mask', 'Top Hat', 'tophat', [BLACK, PURPLE], 30, 'magic',
      'There is a rabbit. Do not ask.', whip=1)
piece('witchhat', 'mask', 'Pointed Hat', 'witch', [PURPLE, GOLD], 30,
      'magic night', 'Knows its own mind.')
piece('nursecap', 'mask', 'Nurse\'s Cap', 'nursecap', [WHITE, RED], 10,
      'medic', 'Pinned on with three pins.')
piece('helmet', 'mask', 'Crash Helmet', 'helmet', [RED, WHITE], 150,
      'tech sport space', 'One point off every blow.', gives={'inv': 1})
piece('wreath', 'mask', 'Wreath of Leaves', 'wreath', [GREEN, PINK], 12,
      'jungle myth', 'Watered daily.')
piece('psihelm', 'mask', 'Psi-Shield Circlet', 'tiara', [SILVER, TEAL], 420,
      'tech space magic', 'Adds two d6 to a BRAIN BLAST.',
      gives={'brain': 2})
piece('sunhat', 'mask', 'Straw Sun Hat', 'sunhat', ['#e8c878', RED], 12, '',
      'SPF 30.', civvy=True)
piece('shades', 'mask', 'Sunglasses', 'shades', [BLACK], 12, '',
      'It is Florida.', civvy=True)

# Belts.
piece('sash', 'belt', 'Sash', 'sash', [RED], 8, 'magic myth jungle', 'Tied '
      'at the hip.')
piece('buckle', 'belt', 'Big Buckle', 'buckle', [GOLD, RED], 15,
      'classic star sport', 'A buckle you can see from space.')
piece('tail', 'belt', 'Belt and Tail', 'tail', [ORANGE, WHITE], 18, 'cat',
      'Good for balance.')
piece('medbelt', 'belt', 'Medical Pouch Belt', 'utility', [WHITE, RED], 60,
      'medic', 'Gives FIRST AID.', gives={'aid': 1})
piece('utility', 'belt', 'Utility Belt', 'utility', [BROWN, GOLD], 140,
      'tech night', 'Gives ALARMS & TRAPS. Something for everything.',
      gives={'alarms': 1})
piece('chainbelt', 'belt', 'Chain Belt', 'chain', [SILVER], 20, 'night myth',
      'Jingles.')
piece('ffbelt', 'belt', 'Forcefield Belt', 'buckle', [TEAL, SILVER], 700,
      'tech space', 'Adds ten points to a FORCEFIELD, or is one.',
      gives={'ff': 10})

# Things to hold.
piece('flagstaff', 'weapon', 'Parade Staff', 'staff', [GOLD, RED], 90,
      'star', 'A d6 more, with a flourish.', d6=1, verb='whacks')
piece('magicstaff', 'weapon', 'Conjuror\'s Staff', 'orbstaff',
      [BROWN, PURPLE], 220, 'magic', 'Adds a d6 to a BLAST, a BIG BLAST and '
      'a BRAIN BLAST.', focus=1, verb='whacks')
piece('raygun', 'weapon', 'Ray Pistol', 'raygun', [SILVER, RED], 260,
      'tech space', 'Fires 4d6 at any range. No PP.', range=40, shot='4d6',
      verb='zaps')
piece('blaster', 'weapon', 'Pulse Blaster', 'raygun', [GREY, TEAL], 900,
      'tech space', 'Fires 7d6 at any range. No PP.', range=40, shot='7d6',
      verb='blasts')
piece('shieldw', 'weapon', 'Round Shield', 'shield', [BLUE, WHITE], 240,
      'star classic myth', 'Three points off every blow.', gives={'inv': 3})
piece('lasso', 'weapon', 'Golden Lariat', 'lasso', [GOLD], 180,
      'star myth', 'Off-balances better: five, not three.', trip=2,
      verb='lassoes')
piece('wrench', 'weapon', 'Three-Foot Wrench', 'wrench', [GREY, RED], 80,
      'tech', 'A d6 more. Fits most heads.', d6=1, verb='wrenches')
piece('megaphone', 'weapon', 'Megaphone', 'megaphone', [RED, WHITE], 110,
      'sport star', '+5 with the Whip.', whip=5)
piece('umbrella', 'weapon', 'Trick Umbrella', 'umbrella', [BLACK, RED], 130,
      'night magic', 'One harder to hit, and a d6 more.', d6=1, dodge=1,
      verb='prods', civvy=True)
piece('syringe', 'weapon', 'Giant Syringe', 'syringe', [SILVER, GREEN], 150,
      'medic', 'This may pinch. A d6 more, and a LOVE TAP seldom fails.',
      d6=1, tap=15, verb='jabs')
piece('hydrant', 'weapon', 'Fire Hydrant', 'hydrant', [RED, YELLOW], 200,
      'sport', 'Needs MUSCLES of 31. Two d6 more.', d6=2, muscles=31,
      verb='clobbers')

# Gizmos.
piece('wristradio', 'gizmo', 'Wrist Radio', 'watch', [GOLD], 30, 'tech '
      'classic', 'Keeps the Squad in step: she is better at combining '
      'attacks.', radio=True)
piece('pendant', 'gizmo', 'Crystal Pendant', 'pendant', [PURPLE], 240,
      'magic myth', 'One more PP back each round.', regen=1)
piece('nightgoggles', 'gizmo', 'Night Goggles', 'goggles', [GREEN], 70,
      'night tech', 'Gives SEE IN THE DARK.', gives={'dark': 1})
piece('medkit', 'gizmo', 'Shoulder Bag', 'bag', [WHITE, RED], 60, 'medic',
      'Adds 1d6 to First Aid.', aid=1)
piece('battery', 'gizmo', 'Battery Pack', 'pack', [YELLOW, BLACK], 520,
      'tech space', 'Three more PP back each round. Hums.', regen=3)
piece('camera', 'gizmo', 'Camera', 'camera', [BLACK, SILVER], 60, '',
      'Gives DETECTIVE WORK.', gives={'sleuth': 1}, civvy=True)
piece('luckycharm', 'gizmo', 'Lucky Bracelet', 'watch', [PINK], 300,
      'classic cat', 'One to hit, one to dodge.', hit=1, dodge=1)
piece('holobelt', 'gizmo', 'Image Inducer', 'pendant', [TEAL], 800,
      'tech space', 'Gives INVISIBILITY.', gives={'invis': 1})


def simple(iid, name, price, text, **kw):
    ITEMS[iid] = dict(kind='misc', name=name, price=price, text=text, **kw)


simple('cola', 'Orange Fizz', 12, '30 PP back.', use='points', amount='30',
       verb='drinks')
simple('smoothie', 'Power Smoothie', 35, '80 PP back.', use='points',
       amount='80', verb='drinks')
simple('bandage', 'Bandages', 15, '2d6+4 HTK back.', use='heal',
       amount='2d6+4', verb='uses')
simple('trauma', 'Trauma Kit', 60, '6d6+10 HTK back; brings round the '
       'fallen.', use='heal', amount='6d6+10', verb='uses', revive=True)
simple('sewkit', 'Sewing Kit', 30, 'Mends everything one heroine has on. '
       'There is solder in it.', use='mend', verb='uses')
simple('salts', 'Smelling Salts', 20, 'Brings round someone out cold.',
       use='salts', verb='uses')
simple('evergreen', 'Evergreen Capsule', 0, 'Twenty years off, for an hour '
       'or so: all PP and HTK back. Moreish.', use='evergreen',
       verb='swallows')
for _iid, _name, _text in [
        ('coat', 'Outsize Trench Coat', 'Size eighteen, long, with German '
         'cigarette cards in the lining.'),
        ('list', 'Shopping List', '"These are the ingredients that you are '
         'to get." Six chemicals with long names, and at the bottom: '
         'FARWELL LABS, PALOMA AND EDGEWATER.'),
        ('labpass', 'Farwell Labs Pass', 'For the night entrance.'),
        ('wingpass', 'Red Wing Pass', 'Opens the experimental wing.'),
        ('matchbook', 'Golden Palms Matchbook', 'A telephone number inside, '
         'disconnected, and "Canasta, Thurs."'),
        ('formula', 'Antidote Formula', 'Three pages of it, in a very neat '
         'hand.'),
        ('antidote', 'Evergreen Antidote', 'Forty doses, in a picnic '
         'flask.'),
        ('ticket', 'Gator Kingdom Season Ticket', 'Admits one. Expired '
         '1987. The turnstile is not fussy.'),
        ('photo', 'Old Photograph', 'Three girls on a farm gate, summer of '
         '1936. The tall one in the middle is laughing.'),
        ('gearkey', 'Brass Crank', 'The crank for the big fibreglass '
         'gator\'s jaws.'),
        ('keycard', 'Lair Keycard', 'A photograph of Dr. Vandergeist, '
         'blinking.')]:
    ITEMS[_iid] = dict(kind='quest', name=_name, price=0, text=_text)


# A costume takes a beating.  Every piece has a torn version, an item of its
# own ('cape~' for 'cape'), so it's saved, hangs in the wardrobe and is drawn
# like any other.  It has lost its powers and half its armour.

TEARS = ('suit', 'legs', 'boots', 'gloves', 'cape', 'mask', 'belt', 'gizmo')
GLASS = {'visor', 'shades', 'goggles', 'watch', 'pendant', 'camera', 'helmet',
         'tiara'}
METAL = {'armour', 'scale', 'plated', 'fists', 'jet', 'jetpack', 'bracelets',
         'utility', 'chain', 'pack', 'skates'}


def make_torn():
    """The torn versions of everything that hasn't got one yet."""
    for iid, it in list(ITEMS.items()):
        if it['kind'] not in TEARS or it.get('torn') or iid + '~' in ITEMS:
            continue
        shape = it['shape']
        word = 'Cracked' if shape in GLASS else \
            'Dented' if shape in METAL else 'Torn'
        bad = {k: v for k, v in it.items()
               if k not in ('gives', 'hit', 'regen', 'aid', 'radio')}
        armour = it.get('gives', {}).get('inv', 0) // 2
        ITEMS[iid + '~'] = dict(
            bad, name='%s %s' % (word, it['name']), shape=shape + '~',
            price=it['price'] // 4, torn=iid, dodge=min(0, it.get('dodge', 0)),
            gives={'inv': armour} if armour else {},
            text='%s in the line of duty.%s It wants mending.' % (
                word, ' It only takes %d off a blow now.' % armour if armour
                else ' It does nothing but look sorry for itself.'
                if it.get('gives') or it.get('hit') or it.get('regen')
                else ''))


def tear(c, dmg, rng):
    """A blow that got dmg through her armour may spoil what she's wearing:
    the name of the piece, or None."""
    if dmg < 15 or rng.randint(1, 100) > min(25, dmg // 3):
        return None
    whole = [s for s in TEARS if c.equip.get(s) and
             not ITEMS[c.equip[s]].get('torn')]
    if not whole:
        return None
    s = rng.choice(whole)
    iid = c.equip[s]
    c.equip[s] = iid + '~'
    if iid in c.dyes:
        c.dyes[iid + '~'] = list(c.dyes[iid])
    return ITEMS[iid]['name']


def torn_by(c):
    """The slots where she's wearing something torn."""
    return [s for s in TEARS if ITEMS.get(c.equip.get(s), {}).get('torn')]


def mend_worn(c, s):
    bad = c.equip[s]
    c.equip[s] = good = ITEMS[bad]['torn']
    if bad in c.dyes:
        c.dyes[good] = c.dyes.pop(bad)
    return ITEMS[good]['name']


def all_torn(g):
    """Everything that wants mending: (heroine or None, where, item)."""
    return [(c, s, c.equip[s]) for c in g.party for s in torn_by(c)] + \
        [(None, n, iid) for n, iid in enumerate(g.st.wardrobe)
         if ITEMS[iid].get('torn')]


def mend_price(iid):
    return max(5, ITEMS[ITEMS[iid]['torn']]['price'] // 8)


def mend(g, job):
    """Do one of all_torn's jobs; what was mended."""
    c, where, iid = job
    if c:
        return mend_worn(c, where)
    g.st.wardrobe[where] = ITEMS[iid]['torn']
    return ITEMS[ITEMS[iid]['torn']]['name']


def other_form(iid):
    """The torn version of a whole piece, and the other way about."""
    return ITEMS.get(iid, {}).get('torn') or iid + '~'


make_torn()


def describe(iid):
    it = ITEMS[iid]
    text = it.get('text', '')
    if it.get('themes'):
        text += '\nTheme: ' + ', '.join(it['themes']) + '.'
    if it.get('civvy'):
        text += '\nOrdinary clothes: fine for a disguise.'
    return text


# --------------------------------------------------------------- the enemy
#
# 'ac' is hittability here, and goes up; hp is PP and HTK together.  mook:
# no powers, so a Love Tap can put them out.  inv: points off every blow.
# brains: for the Whip and Brain Blast.  robot: no mind to strike or talk
# to.  acts: attacks in a round.  all: (chance, dice, words), an attack on
# everyone.  hold: the chance a hit leaves her off balance.

rules.MONSTERS.clear()


def foe(kid, name, plural, art, level, hp, ac, dmg, brains=8, inv=0, acts=1,
        **kw):
    rules.MONSTERS[kid] = dict(
        name=name, plural=plural, art=art, level=level, hp=hp, ac=ac, hits=1,
        dmg=dmg, brains=brains, inv=inv, acts=acts,
        xp=kw.pop('xp', 220 * level), gold=kw.pop('gold', '%dd20' % level),
        group=(1, 3), **kw)


foe('goon', 'Family Goon', 'Family Goons', 'goon', 1, '5d6+20', 4, '5d6+9',
    7, mook=True)
foe('gunsel', 'Triggerman', 'Triggermen', 'gunsel', 2, '5d6+24', 5, '9d6',
    8, mook=True, range=True, shoots='shoots at')
foe('bruiser', 'Leg-Breaker', 'Leg-Breakers', 'bruiser', 2, '10d6+42', 4,
    '12d6', 5)
foe('labrat', 'Enormous Lab Rat', 'Enormous Lab Rats', 'labrat', 1,
    '5d6+17', 6, '5d6+7', 3, mook=True)
foe('drone', 'Security Drone', 'Security Drones', 'drone', 2, '7d6+17', 8,
    '9d6', robot=True, range=True, shoots='zaps')
foe('guardbot', 'Guard Robot', 'Guard Robots', 'guardbot', 3, '14d6+68', 4,
    '14d6', robot=True, inv=5)
foe('creeper', 'Runaway Geranium', 'Runaway Geraniums', 'creeper', 3,
    '14d6+51', 3, '12d6', 2, hold=50)
foe('blob', 'Spilled Experiment', 'Spilled Experiments', 'spill', 2,
    '14d6+34', 3, '9d6', 1, all=(25, '6d6', 'splashes everybody!'))
foe('youngster', 'Made-Young Man', 'Made-Young Men', 'youngster', 3,
    '14d6+42', 6, '14d6', 9)
foe('moll', 'Gun Moll', 'Gun Molls', 'moll', 3, '10d6+42', 7, '14d6', 11,
    range=True, shoots='sprays lead at')
foe('silk', 'Silk-Suit Bodyguard', 'Silk-Suit Bodyguards', 'silk', 4,
    '17d6+68', 6, '16d6', 10, inv=3)
foe('gator', 'Alligator', 'Alligators', 'gator', 3, '14d6+68', 4, '14d6', 2,
    inv=3, hold=30)
foe('gatorman', 'Gator-Man', 'Gator-Men', 'gatorman', 4, '17d6+85', 5,
    '16d6', 5, inv=4)
foe('mascot', 'Animatronic Mascot', 'Animatronic Mascots', 'mascot', 4,
    '17d6+85', 4, '16d6', robot=True, inv=5,
    all=(20, '7d6', 'plays the Gator Kingdom song, very loudly!'))
foe('henchman', 'Henchman', 'Henchmen', 'henchman', 4, '10d6+34', 6, '14d6+7',
    8, mook=True, range=True, shoots='fires a ray rifle at')
foe('warbot', 'War Robot', 'War Robots', 'warbot', 6, '24d6+119', 5, '21d6',
    robot=True, inv=8)
foe('dupcol', 'Columbia Duplicate', 'Columbia Duplicates', 'dup_columbia', 6,
    '21d6+135', 9, '23d6', robot=True, inv=8)
foe('dupmar', 'Marmalade Duplicate', 'Marmalade Duplicates', 'dup_marmalade',
    6, '18d6+90', 11, '21d6', robot=True, inv=4, acts=2)
foe('dupkil', 'Kilowatt Duplicate', 'Kilowatt Duplicates', 'dup_kilowatt', 6,
    '18d6+75', 8, '18d6', robot=True, inv=5, range=True, shoots='blasts',
    all=(35, '12d6', 'lets go a burst of lightning!'))
foe('hilda', 'Iron Hilda', 'Iron Hildas', 'hilda', 5, '460', 7, '18d6', 10,
    inv=6, acts=2, unique=True, proper=True, hit=8, xp=3000, gold='0',
    all=(15, '7d6', 'throws a laboratory bench across the room!'))
foe('mama', 'Mama Bellacosa', 'Mama Bellacosas', 'mama', 6, '500', 8, '21d6',
    15, inv=4, acts=2, unique=True, proper=True, hit=8, xp=4200, gold='0', range=True,
    shoots='swings a tommy gun at',
    all=(20, '9d6', 'tells everybody to sit down and eat!'))
foe('snapper', 'Old Snapper', 'Old Snappers', 'snapper', 6, '540', 4, '22d6',
    2, inv=8, acts=2, unique=True, proper=True, hit=8, xp=4200, gold='0', hold=40)
foe('colossal', 'Colossal Marmalade', 'Colossal Marmalades', 'colossal', 8,
    '780', 5, '30d6', robot=True, inv=10, acts=2, unique=True, proper=True, hit=8, xp=6000,
    gold='0', all=(30, '13d6', 'coughs up a fur ball the size of a car!'))
foe('vander', 'Dr. Vandergeist', 'Dr. Vandergeists', 'exosuit', 8, '880', 6,
    '28d6', 30, inv=9, acts=2, unique=True, proper=True, hit=8, xp=8000, gold='0',
    range=True, shoots='fires a gauntlet at',
    all=(35, '16d6', 'sweeps the room with his Geist-Ray!'))

rules.HOOKS.update(new_character=new_character, start_hp=start_hp,
                   level_up=level_up, sp=max_pp, save=save, take=take)
