"""Window Dressing: what issue #2 adds to the Sunshine Squad's rules.

More levels to make, new clothes, the Mannequin Maniac's staff, and
lacquer.  A lacquered heroine stiffens by stages, slower and easier to hit
each time, and at the third she is a shop-window mannequin until somebody
gets it off her.  A forcefield keeps it off altogether; a wetsuit or a
raincoat keeps off a good half.
"""

from blobber import rules
from blobber.rules import ITEMS
import sunshine_rules as R
from sunshine_rules import (piece, simple, foe, lv, WHITE, SILVER,
                            BLACK, RED, ORANGE, YELLOW, GOLD, TEAL,
                            BLUE, NAVY, PURPLE, PINK)
from sunshine_combat import BabesCombat

# the book's table runs on
R.XP += [32001, 40001, 50001]
rules.XP_TABLE[:] = R.XP
rules.MAX_LEVEL = len(R.XP) - 1
R.TITLES += ['Household Name', 'Living Legend', 'Balloon in the Parade']

START_LEVEL = 7

# ------------------------------------------------------------- the clothes
#
# shop: whose window it belongs in (see sunshine2's posing); dry: how often
# in a hundred it keeps the lacquer off.

for _iid, _shops in (('gown', 'dress'), ('sundress', 'dress surf'),
                     ('business', 'dress')):
    ITEMS[_iid]['shop'] = _shops

piece('ballgown', 'suit', 'Ball Gown', 'ballgown', [TEAL, WHITE], 160, '',
      'Yards and yards of it. Doors are a problem.', civvy=True, shop='dress')
piece('cocktail', 'suit', 'Cocktail Dress', 'cocktail', [BLACK, SILVER], 90,
      'night', 'Goes anywhere. Has been everywhere.', civvy=True,
      shop='dress')
piece('swimsuit', 'suit', 'Racing Swimsuit', 'swimsuit', [NAVY, YELLOW], 35,
      'sport classic', 'Chlorine-proof, with go-faster stripes.', civvy=True,
      shop='surf')
piece('wetsuit', 'suit', 'Wetsuit', 'wetsuit', [BLACK, TEAL], 480,
      'sport tech', 'Takes 4 points off every blow, and lacquer runs off it: '
      'half of it, anyway.', gives={'inv': 4}, dry=50, shop='surf')
piece('rashguard', 'suit', 'Rash Guard and Board Shorts', 'boardshorts',
      [ORANGE, TEAL], 40, 'sport', 'For falling off things in.', civvy=True,
      shop='surf')
piece('pyjamas', 'suit', 'Flannel Pyjamas', 'pyjamas', [BLUE, WHITE], 35, '',
      'Buttoned to the chin. Two pockets, for biscuits.', civvy=True,
      shop='slumber')
piece('nightgown', 'suit', 'Cotton Nightgown', 'nightgown', [WHITE, PINK],
      40, '', 'To the ankle, with a ribbon. Good for haunting a landing.',
      civvy=True, shop='slumber')
piece('bathrobe', 'suit', 'Terry Bathrobe', 'robe', [PINK, WHITE], 45, '',
      'Belted twice round. Like wearing a towel with ambitions.',
      civvy=True, shop='slumber')
piece('raincoat', 'suit', 'Yellow Raincoat', 'trench', [YELLOW, NAVY], 220,
      '', 'Two thirds of the lacquer runs off it. No armour at all.',
      civvy=True, dry=65)
piece('masterpiece', 'suit', "Odette's Masterpiece", 'masterpiece',
      [WHITE, GOLD], 4000, 'classic star myth magic night sport tech medic '
      'cat jungle space', 'One of a kind, and it goes with everything. Takes '
      '8 points off every blow, keeps off half the lacquer, and gives a PP '
      'back each round.', gives={'inv': 8}, dry=50, regen=1)
piece('slippers', 'boots', 'Bunny Slippers', 'bunnies', [PINK, WHITE], 15,
      '', 'Silent. Judgemental.', civvy=True, dodge=1)
piece('flipflops', 'boots', 'Flip-Flops', 'flipflops', [ORANGE, TEAL], 8, '',
      'Flip. Flop.', civvy=True)
piece('sleepmask', 'mask', 'Sleep Mask', 'domino', [PURPLE, PINK], 10,
      'night', 'Pushed up, mostly. There are eyeholes. Do not ask why.',
      civvy=True)
piece('divemask', 'mask', 'Diving Mask', 'divemask', [TEAL, BLACK], 40,
      'sport', 'A quarter of the lacquer misses.', dry=25)
piece('oilcape', 'cape', 'Oilskin Cape', 'long', [NAVY, YELLOW], 180,
      'classic', 'A quarter of the lacquer runs off it.', dry=25)
piece('boa', 'cape', 'Feather Boa', 'scarf', [PINK], 60, 'magic night',
      'Adds one to the Whip. Sheds.', whip=1)
piece('surfboard', 'weapon', 'Surfboard', 'surfboard', [WHITE, RED], 320,
      'sport', 'Needs MUSCLES of 31. Two d6 more, and two points off every '
      'blow from behind it.', d6=2, muscles=31, gives={'inv': 2},
      verb='wipes out')
piece('shears', 'weapon', "Vera's Shears", 'shears', [SILVER, RED], 900,
      'night tech', 'Three d6 more. They were made for cutting people '
      'dead.', d6=3, verb='snips')
piece('tapewhip', 'weapon', 'Steel Tape Measure', 'lasso', [YELLOW], 260,
      'tech classic', 'Off-balances better, and 25 feet long.', trip=3,
      verb='snaps')

R.make_torn()

# --------------------------------------------------------- and the rest

simple('remover', 'Nail Polish Remover', 25, 'Takes the lacquer off, all of '
       'it, even from somebody who has gone quite stiff.', use='thaw',
       verb='uses')
rules.LOOT[:] = ['cola', 'smoothie', 'smoothie', 'bandage', 'remover',
                 'sewkit']
simple('cannoli', 'Box of Cannoli', 0, 'All PP and HTK back. Mama '
       'Bellacosa made them herself.', use='evergreen', verb='eats')
for _iid, _name, _text in [
        ('notebook', "Bea's Notebook", '"Nobody sells that many mannequins. '
         'Nobody MAKES that many. Monique\'s got eleven new ones. Wipeout '
         'has nine. Whispers, six. All since the fourth. All different '
         'FACES. Who makes one of each?" The last page says: "Going in '
         'tonight."'),
        ('slip_dress', "Delivery Slip: Chez Monique", '"1 (one) lady, '
         'evening, standing." The address has been torn off. What is left '
         'says PIER.'),
        ('slip_surf', 'Delivery Slip: Wipeout', '"1 (one) lady, sporting, '
         'waving." The address has been torn off. What is left says 9.'),
        ('slip_slumber', 'Delivery Slip: Whispers', '"1 (one) lady, drowsy, '
         'candlestick." The address has been torn off. What is left says '
         'HALLORAN DISPLAY CO.'),
        ('lamp', 'Lacquer Lamp', 'A salon hair dryer, a paint sprayer and '
         'something that hums. One lever. It says FIX.'),
        ('reviver', 'The Un-Fixer', 'The lacquer lamp, with Skip\'s lever on '
         'it. It says FIX, and under that, in biro, UN.'),
        ('floorkey', "Floorwalker's Key", 'For the workroom lift at '
         'Halloran\'s. It is on a ribbon with a whistle.')]:
    ITEMS[_iid] = dict(kind='quest', name=_name, price=0, text=_text)

# ------------------------------------------------------ the Maniac's staff
#
# lacquer: the chance in a hundred that a hit stiffens whoever it lands on

foe('dummy', 'Walking Mannequin', 'Walking Mannequins', 'dummy', 5,
    '16d6+85', 5, '17d6', robot=True, inv=6, lacquer=8)
foe('hangers', 'Flight of Coat Hangers', 'Flights of Coat Hangers',
    'hangers', 4, '8d6+35', 9, '15d6', robot=True, mook=True)
foe('clerk', 'Stock Clerk', 'Stock Clerks', 'clerk', 5, '10d6+45', 6,
    '16d6', 8, mook=True, range=True, shoots='squirts lacquer at',
    lacquer=25)
foe('surfer', 'Boardwalk Dummy', 'Boardwalk Dummies', 'surfer', 6,
    '18d6+95', 6, '20d6', robot=True, inv=6, hold=30)
foe('sleeper', 'Sleepwalking Dummy', 'Sleepwalking Dummies', 'sleeper', 6,
    '20d6+110', 4, '20d6', robot=True, inv=6, hold=45, lacquer=10)
foe('spritzer', 'Perfume Girl', 'Perfume Girls', 'spritzer', 7, '15d6+85', 8,
    '17d6', robot=True, inv=5, range=True, shoots='spritzes', lacquer=40)
foe('sprayer', 'Spray Drone', 'Spray Drones', 'sprayer', 6, '11d6+55', 9,
    '17d6', robot=True, range=True, shoots='sprays', lacquer=45, inv=3)
foe('dressform', "Tailor's Dummy", "Tailor's Dummies", 'dressform', 7,
    '18d6+110', 5, '20d6', robot=True, inv=7, range=True,
    shoots='fires pins at', all=(25, '11d6', 'goes off like a pincushion '
                                 'in a cannon!'))
foe('floorwalker', 'Floorwalker', 'Floorwalkers', 'floorwalker', 8,
    '23d6+140', 7, '24d6', robot=True, inv=8, lacquer=15)
foe('till', 'Runaway Cash Register', 'Runaway Cash Registers', 'till', 8,
    '24d6+170', 4, '24d6', robot=True, inv=11, gold='20d20',
    all=(30, '13d6', 'pays out, in quarters, at speed!'))
foe('lackey', 'Lift Attendant', 'Lift Attendants', 'lackey', 7, '14d6+75', 7,
    '20d6', 9, mook=True, range=True, shoots='squirts lacquer at',
    lacquer=30)
foe('emptygown', 'Empty Gown', 'Empty Gowns', 'emptygown', 8, '520', 8,
    '20d6', robot=True, inv=6, acts=2, unique=True, hit=8, xp=6500,
    gold='0', hold=30, lacquer=12,
    all=(25, '9d6', 'twirls, and everything in the shop goes round with '
         'it!'))
foe('kahuna', 'Big Kahuna', 'Big Kahunas', 'kahuna', 8, '560', 5, '21d6',
    robot=True, inv=8, acts=2, unique=True, hit=8, xp=6500, gold='0',
    all=(30, '9d6', 'bounces, and the whole shop jumps!'))
foe('ted', 'Mister Snuggles', 'Mister Snuggleses', 'ted', 8, '540', 4,
    '21d6', robot=True, inv=9, acts=2, unique=True, proper=True, hit=8,
    xp=6500, gold='0', hold=60)
foe('vera', 'Vera Similitude', 'Vera Similitudes', 'vera', 9, '700', 9,
    '22d6', 18, inv=8, acts=2, unique=True, proper=True, hit=9, xp=9000,
    gold='0', range=True, shoots='turns the lamp on', lacquer=22,
    all=(20, '10d6', 'throws a whole tray of pins!'))
foe('santa', 'Window Santa', 'Window Santas', 'santa', 9, '850', 6, '25d6',
    robot=True, inv=10, acts=2, unique=True, hit=9, xp=9000, gold='0',
    all=(30, '11d6', 'says HO. HO. HO. and the windows come in!'))
foe('maniac', 'Mannequin Maniac', 'Mannequin Maniacs', 'maniac', 11, '960',
    8, '24d6', 26, inv=10, acts=2, unique=True, hit=9, xp=14000, gold='0',
    range=True, shoots='turns the great lamp on', lacquer=17,
    all=(30, '11d6', 'cries "HOLD THAT POSE!" and floods the room with '
         'light!'))


# --------------------------------------------------------------- lacquer

STAGES = ['', '%s feels it setting: her elbows have gone.',
          '%s can hardly bend. Her smile has stuck.']


def dry(c):
    """How often in a hundred her clothes keep the lacquer off."""
    return min(85, sum(it.get('dry', 0) for it in R.worn(c)
                       if not it.get('torn')))


def stiffen(c, beats=None):
    """Another coat.  True if that has finished her."""
    n = c.extra.get('stiff', 0) + 1
    if n >= 3:
        c.extra.pop('stiff', None)
        c.status = 'stoned'
        text = '%s stops, one hand out, smiling. She is a MANNEQUIN.' % c.name
    else:
        c.extra['stiff'] = n
        text = STAGES[n] % c.name
    if beats is not None:
        beats.append((text, ('spell', LACQUERED, 'trap')))
    return n >= 3


LACQUERED = '#ffd8b0'


class WindowCombat(BabesCombat):
    """A fight with lacquer flying about."""

    foe_now = None

    def foe_act(self, g, gi, f, beats, x):
        self.foe_now = self.groups[gi].m
        try:
            super().foe_act(g, gi, f, beats, x)
        finally:
            self.foe_now = None

    def hurt(self, g, i, dmg, beats, text):
        c = g.party[i]
        sealed = lv(c, 'ff') and self.h(c).ff
        out = super().hurt(g, i, dmg, beats, text)
        m = self.foe_now or {}
        if c.alive and m.get('lacquer') and not sealed and \
                g.rng.randint(1, 100) <= m['lacquer'] and \
                g.rng.randint(1, 100) > dry(c):
            s = self.h(c)
            if stiffen(c, beats):
                s.ff = s.invis = False
                s.grown = 0
            beats.append(('', self.snap(g, i)))
        return out

    def win(self, g):
        super().win(g)
        stiff = [c.name for c in g.party if c.status == 'stoned']
        if stiff:
            g.say('%s cannot move a finger. Nail polish remover should do '
                  'it.' % ' and '.join(stiff))


# ----------------------------------------------------- last year's heroines

# What each of the Squad has been working on since issue #1: what she puts
# her new points into, in turn.
PLANS = {
    'Columbia': ['inv', 'st', 'cn', 'inv', 'heh'],
    'Marmalade': ['inv', 'dx', 'cn', 'st', 'martial', 'inv'],
    'Fern': ['inv', 'cn', 'growth', 'st', 'inv'],
    'Kilowatt': ['blast', 'big', 'cn', 'ff', 'lk', 'inv'],
    'Calamine': ['cn', 'brain', 'ff', 'lk', 'inv'],
    'Midnight Rose': ['brain', 'cn', 'lk', 'inv', 'dx'],
}


def practise(c, keep=0):
    """Spend her character points as PLANS has it, but for keep of them."""
    plan = PLANS.get(c.name, ['inv', 'cn', 'lk'])
    stats = {k for k, _ in R.STATS}
    stuck = k = 0
    while stuck < len(plan):
        what = plan[k % len(plan)]
        k += 1
        old = getattr(c, what) if what in stats else c.pow.get(what, 0)
        if what in stats:
            setattr(c, what, old + 3)
        elif old < R.P[what]['max']:
            c.pow[what] = old + 1
        if R.budget(c) - R.cost(c) < keep:
            if what in stats:
                setattr(c, what, old)
            elif old:
                c.pow[what] = old
            else:
                c.pow.pop(what, None)
        now = getattr(c, what) if what in stats else c.pow.get(what, 0)
        stuck = stuck + 1 if now == old else 0
    R.refresh(c)


def grow(c, rng):
    """Bring a heroine up to the level this story starts at."""
    c.xp = max(c.xp, rules.xp_for(START_LEVEL))
    while c.level < START_LEVEL:
        c.level_up(rng)
    c.status, c.hp, c.sp = 'ok', c.maxhp, c.maxsp


def freshen(c):
    """Ready for a new issue: nothing left over from the last one."""
    for slot, iid in list(c.equip.items()):
        if iid and iid not in ITEMS:
            c.equip[slot] = None
        elif iid and ITEMS[iid].get('torn'):
            R.mend_worn(c, slot)        # they have had all winter
    c.pack = [i for i in c.pack if i in ITEMS and
              ITEMS[i]['kind'] != 'quest' and i != 'evergreen']
    for k in ('aided', 'evergreen', 'stiff'):
        c.extra.pop(k, None)
    return c
