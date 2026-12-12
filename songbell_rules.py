"""The pony rules for The Songbell, after the storytelling game Tails of
Equestria, as far as a blobber can follow them.

- Every pony has three traits, Body, Mind and Charm, each a die from a d4
  to a d20, and talents with dice of their own.  A test rolls the trait's
  die and any talent dice that help, keeps the best, and has to reach the
  difficulty (2 is very easy, 6 hard, 12 "you gotta be kidding").  A 1 is
  bad luck; twice the difficulty is an amazing success.  A test too hard
  for any die a pony has is tried with the Exploding Hoof: roll the
  biggest die, and each time it shows its highest face roll the next die
  up, keeping the best.
- Stamina is Body plus Mind.  At none a pony faints, and a friend helps
  them up once the trouble is over.
- Friendship tokens change a roll that went wrong: one rolls again, two
  roll a d20 instead, three pass outright.  Friends may throw theirs in.
  They come with each new level, with amazing kindness, and from quirks.
- The Destiny Mark is a pony's special talent.  An Earth pony also has
  Stout Heart, a unicorn Telekinesis and a pegasus Fly.
- A quirk gets in the way (fear of the dark, shyness, a short fuse...),
  and whenever it really does, that pony earns a friendship token.
- Meeting creatures is not a fight.  The party may make friends (Charm),
  outwit them (Mind), slip away (Body), offer a gift, or, if it comes to
  it, scuffle: two sides roll, and the loser loses as much stamina as the
  winner rolled.  Nopony is ever killed, and a creature beaten in a
  scuffle only runs off; but friends made are worth twice the experience
  of creatures chased away.
- A new level raises the trait a pony used most, raises every talent
  they used, and brings a new talent or a better old one, as in the book.

Importing this module (which the game script does) changes the engine's
rules tables and hooks; the game script adds its items, creatures and
places on top.
"""

import random

from blobber import rules, font
import songbell_doll
from blobber.rules import Character, ITEMS, MONSTERS, roll
from blobber.game import (Menu, TextInput, INK, INK_DIM, INK_HI, INK_TITLE,
                          TX, TY, TW, TH)
from blobber.combat import CombatMode, a_, cap


def called(m):
    """'a squirrel'; a unique creature by its own name ('Rime', 'the
    Rockmole King')."""
    return m['name'] if m.get('unique') else a_(m['name'].lower())
from blobber.words import w

# ------------------------------------------------------------------ dice

STEPS = (4, 6, 8, 10, 12, 20)
# A d4 downgraded once more is still a d4, but rolled twice, keeping the
# worse.  It is written as a 3.
WORST = 3


def step(die, n=1):
    """A die n steps better (or worse, for n < 0)."""
    if die == WORST:
        i = -1
    else:
        i = max(i for i, s in enumerate(STEPS) if s <= max(4, die))
    j = i + n
    if j < 0:
        return WORST
    return STEPS[min(j, len(STEPS) - 1)]


def dname(die):
    return 'd4-' if die == WORST else 'd%d' % die


def roll_die(rng, die):
    if die == WORST:
        return min(rng.randint(1, 4), rng.randint(1, 4))
    return rng.randint(1, die)


DIFFICULTY = {2: 'very easy', 3: 'easy', 4: 'quite easy', 5: 'quite hard',
              6: 'hard', 7: 'very hard', 8: 'extremely hard',
              9: 'unbelievably hard', 10: 'indescribably hard',
              11: 'almost impossible', 12: 'you gotta be kidding!'}


def hardness(d):
    if d is None:
        return '-'
    return DIFFICULTY.get(max(2, d), 'has anypony done this?')


class Result:
    """A test's roll: the dice, what they showed, and how it went."""

    def __init__(self, dice, rolls, best, diff, exploded=False, how=''):
        self.dice, self.rolls, self.best, self.diff = dice, rolls, best, diff
        self.exploded = exploded
        self.how = how                  # 'token' etc., for the text
        self.ok = best >= diff and best > 1
        self.badluck = best <= 1
        self.amazing = self.ok and best >= 2 * diff

    def text(self):
        if self.how == 'pass':
            return 'Friendship carries it through!'
        parts = ', '.join('%s %d' % (dname(d), r)
                          for d, r in zip(self.dice, self.rolls))
        if self.exploded:
            parts = 'the Exploding Hoof: ' + parts
        out = 'Rolls %s. Needs %d (%s): ' % (parts, self.diff,
                                             hardness(self.diff))
        if self.amazing:
            return out + 'an amazing success!'
        if self.ok:
            return out + 'success!'
        if self.badluck:
            return out + 'bad luck!'
        return out + 'not enough.'


def test(rng, dice, diff):
    """Roll dice against a difficulty, keeping the best; an impossible
    test is tried with the Exploding Hoof."""
    dice = list(dice) or [4]
    top = max(dice, key=lambda d: 4 if d == WORST else d)
    if diff > (4 if top == WORST else top):
        die = top
        seq, rolls = [], []
        while True:
            r = roll_die(rng, die)
            seq.append(die)
            rolls.append(r)
            if die == WORST or r < die or die == 20:
                break
            die = step(die)
        return Result(seq, rolls, max(rolls), diff, exploded=True)
    rolls = [roll_die(rng, d) for d in dice]
    return Result(dice, rolls, max(rolls), diff)


# ------------------------------------------------------------- the ponies

rules.STATS = ('st', 'iq', 'lk')
rules.STAT_NAMES.update(st='Body', iq='Mind', lk='Charm')
rules.STAT_ABBR.update(st='BOD', iq='MND', lk='CHM')
TRAIT_OF = {'body': 'st', 'mind': 'iq', 'charm': 'lk', 'scuffle': 'st',
            'sneak': 'st', 'search': 'iq'}

rules.RACES.clear()
rules.RACES.update({
    'Earth Pony': dict(text='Strong and steady, and close to the land. '
                            'Stout Heart: Body one step better, and once '
                            'between rests a Body test gets an extra die.'),
    'Unicorn':    dict(text='Clever and magical. Telekinesis lifts and '
                            'moves things, lights the dark with the horn, '
                            'and flings things in a scuffle.'),
    'Pegasus':    dict(text='Quick and brave, with wings. Fly gets over '
                            'what others must climb, and away from what '
                            'others must face.'),
})
KIND_TALENT = {'Earth Pony': 'stout', 'Unicorn': 'telekinesis',
               'Pegasus': 'fly'}

VIRTUES = {
    'Kindness':   'gentle with every creature, however scary',
    'Honesty':    'always tells the truth, even the hard parts',
    'Generosity': 'shares whatever there is to share',
    'Loyalty':    'never leaves a friend behind',
    'Laughter':   'finds the funny side of anything',
    'Magic':      'brings the other five together',
}

# Talents.  'adds' says which tests the talent's die is rolled in, beside
# the trait's: body, mind, charm, scuffle, sneak (slipping away), search,
# or a tag a test carries (animal, climb, heavy...).  'race' limits it to
# one kind of pony.  'once' talents can be used once between rests.
TALENTS = {
    'stout':       dict(name='Stout Heart', race='Earth Pony',
                        adds=('body', 'scuffle'), once=True,
                        text='Once between rests, an extra die for a Body '
                             'test or a scuffle.'),
    'telekinesis': dict(name='Telekinesis', race='Unicorn', adds=(),
                        text='Moves things with magic, lights the horn in '
                             'the dark, and flings things in a scuffle.'),
    'fly':         dict(name='Fly', race='Pegasus', adds=('sneak',),
                        text='Flies over gaps and walls, and away from '
                             'trouble.'),
    'healing':     dict(name='Healing Touch', adds=(), once=True,
                        text='Once between rests, gives a pony back as '
                             'much stamina as the die rolls.'),
    'animals':     dict(name='Speak with Animals', adds=('animal',),
                        text='Talks with beasts, birds and creepy-crawlies:'
                             ' an extra die to befriend them.'),
    'flair:music': dict(name='Music', adds=('charm',),
                        text='Creative flair: an extra die for Charm.'),
    'flair:baking': dict(name='Baking', adds=('charm',),
                         text='Creative flair: an extra die for Charm.'),
    'flair:comedy': dict(name='Comedy', adds=('charm',),
                         text='Creative flair: an extra die for Charm.'),
    'flair:fashion': dict(name='Fashion', adds=('charm',),
                          text='Creative flair: an extra die for Charm.'),
    'knowledge:nature': dict(name='Nature Lore', adds=('mind',),
                             text='Keen knowledge: an extra die for Mind.'),
    'knowledge:history': dict(name='History', adds=('mind',),
                              text='Keen knowledge: an extra die for Mind.'),
    'knowledge:magic': dict(name='Magic Lore', adds=('mind',),
                            text='Keen knowledge: an extra die for Mind.'),
    'skill:bucking': dict(name='Bucking', adds=('scuffle', 'heavy'),
                          text='Special skill: an extra die to scuffle and '
                               'to shift heavy things.'),
    'skill:sneaking': dict(name='Sneaking', adds=('sneak',),
                           text='Special skill: an extra die to slip '
                                'away unseen.'),
    'skill:climbing': dict(name='Climbing', adds=('climb',),
                           text='Special skill: an extra die to climb.'),
    'sense':       dict(name='Pony Sense', adds=('search', 'sneak'),
                        text='A twitchy tail: an extra die to find hidden '
                             'ways and to slip off before trouble starts.'),
    'alltrades':   dict(name='Pony of All Trades', race='Earth Pony',
                        adds=('body', 'mind', 'charm', 'scuffle', 'sneak'),
                        once=True,
                        text='Once between rests, an extra die for any '
                             'test.'),
    'clouds':      dict(name='Cloud Wrangling', race='Pegasus', adds=(),
                        text='Moves clouds, fog and snow, and makes rain.'),
    'forcefield':  dict(name='Forcefield', race='Unicorn', adds=(),
                        text='A shield of magic: the party loses less '
                             'stamina in a scuffle.'),
    'stunray':     dict(name='Stun Ray', race='Unicorn', adds=(),
                        text='A ray from the horn that wears a creature '
                             'out, from any rank. A 1 backfires.'),
    'stare':       dict(name='The Stare', adds=(),
                        text='A look that freezes a creature, or, amazingly,'
                             ' calms it for good.'),
    'teleport':    dict(name='Teleport', race='Unicorn', adds=(),
                        text='Pops from place to place, even home.'),
    'locate':      dict(name='Locate', race='Unicorn', adds=(),
                        text='Finds the way: maps the land about.'),
}


def talent_name(tid):
    return TALENTS.get(tid, {}).get('name', tid)


# The Destiny Marks: each is a talent, and what the pony is known for.
# These are the engine's classes (the 'Mark' column on the roster).
MARKS = {
    'Healer':      ('healing', 'a leaf cupped round a heart'),
    'Musician':    ('flair:music', 'three bright notes'),
    'Baker':       ('flair:baking', 'a cherry pie'),
    'Clown':       ('flair:comedy', 'a bouncing ball and a grin'),
    'Designer':    ('flair:fashion', 'a needle and a ribbon'),
    'Naturalist':  ('knowledge:nature', 'an acorn and a magnifying glass'),
    'Scholar':     ('knowledge:history', 'an open book and a candle'),
    'Spellsmith':  ('knowledge:magic', 'a star in a circle of runes'),
    'Animal Friend': ('animals', 'a bird on a paw print'),
    'Bucker':      ('skill:bucking', 'a horseshoe and a burst'),
    'Shadow':      ('skill:sneaking', 'a crescent moon and a footprint'),
    'Climber':     ('skill:climbing', 'a mountain and a rope'),
    'Seer':        ('sense', 'a twitching tail and a spark'),
    'Handypony':   ('alltrades', 'a hammer, a spoon and a paintbrush'),
    'Steadfast':   ('stout', 'an oak tree in a storm'),
    'Weatherpony': ('clouds', 'a cloud with a sunbeam'),
    'Flier':       ('fly', 'a pair of swift wings'),
    'Warder':      ('forcefield', 'a glowing shield'),
    'Sparker':     ('stunray', 'a lightning bolt'),
    'Starer':      ('stare', 'one wide, unblinking eye'),
    'Blinker':     ('teleport', 'a ring of little stars'),
    'Finder':      ('locate', 'a compass rose'),
    'Mover':       ('telekinesis', 'a floating feather'),
}
rules.CLASSES.clear()
for _mark, (_tid, _emblem) in MARKS.items():
    rules.CLASSES[_mark] = dict(
        abbr=_mark[:2].upper(), hd=6, atk=1, magic=None, every=0,
        gear={'all'}, talent=_tid, emblem=_emblem,
        text=TALENTS[_tid]['text'])

# Quirks: what each does is in quirk_effect().
QUIRKS = {
    'dark':      ('Afraid of the Dark',
                  'Every test is one step worse in the dark.'),
    'bugs':      ('Scared of Creepy-Crawlies',
                  "Won't lead or scuffle against bugs and spiders, and "
                  'defends badly against them.'),
    'heights':   ('Afraid of Heights',
                  "Won't try anything high up: cliffs, ledges, bridges."),
    'shy':       ('Super-Shy',
                  'Leading a Charm test, two steps worse.'),
    'blunt':     ('Blunt',
                  "Won't lead a trick (no fibbing!), and proud creatures "
                  'take offence: Charm a step worse with them.'),
    'fuse':      ('Short Fuse',
                  'Scuffles a step better, but after a scuffle starts, '
                  'Charm is a step worse.'),
    'silly':     ('Too Silly',
                  'Grumpy creatures find you annoying (Charm a step '
                  'worse), playful ones love you (a step better).'),
    'shiny':     ('Oooh, Shiny!',
                  'Near anything that sparkles, Mind and sneaking are a '
                  'step worse.'),
    'glasses':   ('Needs Glasses',
                  'Searching, and scuffling quick creatures, a step '
                  'worse, unless wearing spectacles.'),
    'allergy':   ('Allergic to Flowers',
                  'Achoo! Slipping away among flowers is harder for the '
                  'whole party, unless they carry ponybalm.'),
    'proud':     ('Overconfident',
                  'Fails hard: leading a test that goes wrong costs a '
                  'stamina more.'),
    'forgetful': ('Forgetful',
                  'Forgets the plan: the first Mind test leading in each '
                  'encounter is a step worse.'),
}


def quirk_name(q):
    return QUIRKS.get(q, (q, ''))[0]


def wearing(c, iid):
    return iid in c.equip.values()


def carrying(g, iid):
    return bool(g.has_item(iid))


def quirk_effect(g, c, kind, tags, lead, state):
    """How a pony's quirk changes a test: (steps, blocked, note, token).
    steps moves the dice (negative is worse); blocked means they won't
    try; token is whether it really got in the way (and earns one).
    state is a dict for this encounter or obstacle ('scuffled', 'forgot')."""
    q = getattr(c, 'quirk', None)
    n = c.name
    if q == 'dark' and 'dark' in tags:
        return -1, False, '%s trembles in the dark.' % n, True
    if q == 'bugs' and 'bug' in tags and kind in ('charm', 'mind', 'body',
                                                  'scuffle', 'sneak'):
        if lead:
            return 0, True, '%s squeaks and hides behind a friend. Bugs!' \
                % n, True
        return -1, False, '%s squirms at the creepy-crawlies.' % n, True
    if q == 'heights' and 'high' in tags:
        return 0, True, "%s won't look down, let alone go near the edge." \
            % n, True
    if q == 'shy' and kind == 'charm' and lead:
        return -2, False, '%s goes pink and can barely whisper.' % n, True
    if q == 'blunt':
        if kind == 'mind' and lead and 'trick' in tags:
            return 0, True, '%s won\'t tell a fib, not even to them.' % n, \
                True
        if kind == 'charm' and 'proud' in tags:
            return -1, False, '%s says exactly what they think. Oops.' % n, \
                True
    if q == 'fuse':
        if kind == 'scuffle':
            return 1, False, '', False
        if kind == 'charm' and state.get('scuffled'):
            return -1, False, '%s is still cross from the scuffle.' % n, True
    if q == 'silly' and kind == 'charm':
        if 'grumpy' in tags:
            return -1, False, "%s's jokes go down badly." % n, True
        if 'playful' in tags:
            return 1, False, '%s has them giggling.' % n, False
    if q == 'shiny' and 'shiny' in tags and kind in ('mind', 'sneak'):
        return -1, False, "%s can't stop looking at the sparkles." % n, True
    if q == 'glasses' and not wearing(c, 'spectacles'):
        if kind == 'search' or (kind == 'scuffle' and 'quick' in tags):
            return -1, False, '%s squints. Everything is a blur.' % n, True
    if q == 'forgetful' and kind == 'mind' and lead and \
            not state.get('forgot:' + n):
        state['forgot:' + n] = True
        return -1, False, '%s forgets the middle of the plan.' % n, True
    return 0, False, '', False


def give_token(g, c, why, state=None):
    """A friendship token for a pony whose quirk got in the way (once per
    encounter or obstacle, if state is given)."""
    if state is not None:
        if state.get('token:' + c.name):
            return why
        state['token:' + c.name] = True
    c.tokens = getattr(c, 'tokens', 0) + 1
    g.sound.play('coin')
    return '%s (%s earns a friendship token.)' % (why, c.name)


class Dice:
    """What a pony rolls for a test."""

    def __init__(self, c, dice, labels, once, used, steps, blocked, note,
                 token):
        self.c, self.dice, self.labels = c, dice, labels
        self.once, self.used = once, used
        self.steps, self.blocked, self.note, self.token = \
            steps, blocked, note, token

    def describe(self):
        if self.blocked:
            return "won't"
        return '+'.join(dname(d) for d in self.dice)

    def best(self):
        if self.blocked:
            return 0
        return max(4 if d == WORST else d for d in self.dice)


def tags_here(g):
    """Tags the place gives a test: 'dark' in an unlit dungeon."""
    L = g.level
    out = set(L.spec.get('tags', ()))
    sq = L.sq(g.st.x, g.st.y)
    if sq.get('dark') or (not L.outdoor and g.st.light_turns <= 0 and
                          L.theme.get('ambient', 1.25) < 2.0):
        out.add('dark')
    out |= set(sq.get('tags', ()))
    return out


def warded(g):
    """Whether the party carries something that keeps the Hush off."""
    return any(ITEMS.get(iid, {}).get('ward') == 'hush'
               for c in g.party
               for iid in list(c.pack) + list(c.equip.values()) if iid)


def hush_steps(g, tags):
    """How many steps worse the Hush makes every test: one in the Hush,
    two in the deep Hush, one fewer with a ward."""
    n = 2 if 'deephush' in tags else 1 if 'hush' in tags else 0
    if n and warded(g):
        n -= 1
    return n


def pony_dice(g, c, kind, tags=(), lead=True, state=None, upgrade=0):
    """The dice a pony rolls for a test of kind (body, mind, charm,
    scuffle, sneak, search, or a talent's id, for a test only that talent
    can try), with the talents that help, the place, and their quirk."""
    tags = set(tags) | tags_here(g)
    talents = getattr(c, 'talents', {})
    spent = getattr(c, 'spent', [])
    dice, labels, once, used = [], [], [], []
    if kind in TALENTS:
        dice.append(talents.get(kind, 0) or 4)
        labels.append(talent_name(kind))
        used.append(kind)
    else:
        dice.append(getattr(c, TRAIT_OF[kind]))
        labels.append(rules.STAT_NAMES[TRAIT_OF[kind]])
    for tid, die in talents.items():
        if tid == kind or not die:
            continue
        t = TALENTS.get(tid, {})
        adds = set(t.get('adds', ()))
        helps = kind in adds or (adds & tags and kind in (
            'body', 'charm', 'mind', 'scuffle', 'sneak'))
        if tid == 'animals':
            helps = kind == 'charm' and 'animal' in tags
        if tid == 'skill:bucking':
            helps = kind == 'scuffle' or (kind == 'body' and 'heavy' in tags)
        if tid == 'skill:climbing':
            helps = 'climb' in tags and kind in ('body', 'fly')
        if not helps:
            continue
        if t.get('once'):
            if tid in spent:
                continue
            once.append(tid)
        die = talents[tid]
        for it in c.equip.values():
            if it and ITEMS.get(it, {}).get('upgrade') == tid:
                die = step(die)
        dice.append(die)
        labels.append(t['name'])
        used.append(tid)
    # a tool in hoof made for this sort of test
    for it in c.equip.values():
        up = ITEMS.get(it, {}).get('upgrade') if it else None
        if up and up in TALENTS and up == kind:
            dice[0] = step(dice[0])
    st = state if state is not None else {}
    steps, blocked, note, token = quirk_effect(g, c, kind, tags, lead, st)
    hush = hush_steps(g, tags)
    if hush:
        steps -= hush
        grey = 'The Hush dulls %s%s.' % (c.name, ' badly' if hush > 1
                                          else '')
        note = grey + (' ' + note if note else '')
    steps += upgrade
    if steps:
        dice = [step(d, steps) for d in dice]
    return Dice(c, dice, labels, once, used, steps, blocked, note, token)


def mark_used(c, dice, kind):
    """Remember what a pony practised, for the next level; and spend the
    once-between-rests talents."""
    used = getattr(c, 'used', None)
    if not isinstance(used, dict):
        used = c.used = {}
    trait = TRAIT_OF.get(kind)
    if trait:
        used[trait] = used.get(trait, 0) + 1
    tl = used.setdefault('talents', [])
    for tid in dice.used:
        if tid not in tl:
            tl.append(tid)
    for tid in dice.once:
        c.spent = getattr(c, 'spent', []) + [tid]


def best_pony(g, kind, tags=(), state=None, who=None):
    """The able pony with the best dice for a test (index, Dice)."""
    best = None
    for i, c in enumerate(g.party):
        if not c.able or (who and not who(c)):
            continue
        d = pony_dice(g, c, kind, tags, True, dict(state or {}))
        score = (0 if d.blocked else 1, d.best() + 0.5 * len(d.dice),
                 -i)
        if best is None or score > best[0]:
            best = (score, i, d)
    return (best[1], best[2]) if best else (None, None)


# ------------------------------------------------------ friendship tokens

def pool(g):
    return sum(getattr(c, 'tokens', 0) for c in g.party)


def pay(g, n, first):
    """Take n tokens, from the pony who rolled first and then from the
    friends with the most; returns the names of who gave."""
    who = []
    order = [first] + sorted([c for c in g.party if c is not first],
                             key=lambda c: -getattr(c, 'tokens', 0))
    while n > 0:
        for c in order:
            if n and getattr(c, 'tokens', 0) > 0:
                c.tokens -= 1
                n -= 1
                if c.name not in who:
                    who.append(c.name)
        if not any(getattr(c, 'tokens', 0) for c in order):
            break
    return who


def and_list(names):
    if len(names) <= 1:
        return ''.join(names)
    return ', '.join(names[:-1]) + ' and ' + names[-1]


def roll_with_friends(g, c, dice, diff, done, title, text='', view=None,
                      place=None):
    """Roll a test, and if it fails offer the party's friendship tokens
    until it passes or they accept it.  done(result) is called at the
    end."""
    r = test(g.rng, dice.dice, diff)
    show(g, c, dice, diff, r, done, title, text, view, place)


def show(g, c, dice, diff, r, done, title, text, view, place):
    r.line = '%s: %s' % (c.name, r.text())
    r.intro = text
    lines = ([text] if text else []) + [r.line]
    if r.ok:
        done(r)
        return
    have = pool(g)
    lines.append('The party has %d friendship token%s.'
                 % (have, '' if have == 1 else 's'))

    def pick(v):
        if v == 0:
            done(r)
            return
        names = pay(g, v, c)
        g.sound.play('magic')
        g.flash('#ffb0e0', 0.25)
        msg = '%s share%s their friendship.' % (and_list(names),
                                                '' if len(names) > 1 else 's')
        g.say(msg)
        if v == 1:
            nr = test(g.rng, dice.dice, diff)
        elif v == 2:
            nr = test(g.rng, [20], diff)
        else:
            nr = Result([20], [diff], max(2, diff), diff, how='pass')
            nr.amazing = False
        show(g, c, dice, diff, nr, done, title, msg, view, place)

    g.ask(title, [('Roll again\t1 token', 1, have >= 1),
                  ('Roll a d20 instead\t2 tokens', 2, have >= 2),
                  ('Pass anyway\t3 tokens', 3, have >= 3),
                  ('Accept it', 0)], pick, '\n'.join(lines),
          on_cancel=lambda: done(r), view=view, place=place)


# ------------------------------------------------------------ character

def new_character(c, rng):
    """Defaults for any pony the engine makes (the party's own come from
    PARTY and the creator)."""
    c.st, c.iq, c.lk = 6, 4, 6
    c.dx = c.cn = 0
    c.talents = {}
    mark = rules.CLASSES.get(c.cls, {}).get('talent')
    if mark:
        c.talents[mark] = 6
    kt = KIND_TALENT.get(c.race)
    if kt:
        c.talents[kt] = step(c.talents[kt]) if kt in c.talents else 6
    if c.race == 'Earth Pony':
        c.st = step(c.st)
    c.quirk = c.__dict__.get('quirk') or rng.choice(sorted(QUIRKS))
    c.virtue = c.__dict__.get('virtue') or rng.choice(sorted(VIRTUES))
    c.tokens = 2
    c.used, c.spent = {}, []
    c.emblem = rules.CLASSES.get(c.cls, {}).get('emblem', '')


def start_hp(c, rng):
    return stamina(c)


def stamina(c):
    """Body and Mind, added up."""
    return (4 if c.st == WORST else c.st) + (4 if c.iq == WORST else c.iq)


def no_points(c, level):
    return 0


def save(c, kind, rng):
    """The engine's saving throws (traps and the like) become tests."""
    die = c.iq if kind == 'paralyze' else c.st
    return roll_die(rng, die) >= 4


def level_up(c, rng):
    """A new level, as in the book: the trait used most goes up a step
    (keeping no trait more than two steps above the next); every talent
    used goes up a step; then one more talent goes up, or a new one is
    learned; stamina is Body plus Mind again; and friendship tokens."""
    notes = []
    used = getattr(c, 'used', {}) or {}
    traits = ['st', 'iq', 'lk']

    def rank(t):
        return STEPS.index(max(4, getattr(c, t)))
    order = sorted(traits, key=lambda t: (-used.get(t, 0), rank(t)))
    for t in order:
        others = sorted(rank(o) for o in traits if o != t)
        if getattr(c, t) < 20 and rank(t) + 1 <= others[-1] + 2:
            old = getattr(c, t)
            setattr(c, t, step(old))
            notes.append('%s %s to %s' % (rules.STAT_NAMES[t], dname(old),
                                          dname(getattr(c, t))))
            break
    talents = c.talents
    practised = [t for t in used.get('talents', []) if t in talents]
    for tid in practised:
        if talents[tid] < 20:
            talents[tid] = step(talents[tid])
            notes.append('%s to %s' % (talent_name(tid),
                                       dname(talents[tid])))
    mark = rules.CLASSES.get(c.cls, {}).get('talent')
    idle = [t for t in talents if t not in practised and talents[t] < 20]
    if mark in idle:
        idle.remove(mark)
        idle.insert(0, mark)
    if idle and rng.random() < 0.6:
        tid = idle[0]
        talents[tid] = step(talents[tid])
        notes.append('practises %s: %s' % (talent_name(tid),
                                           dname(talents[tid])))
    else:
        new = [t for t, d in TALENTS.items() if t not in talents and
               d.get('race', c.race) == c.race]
        if new:
            tid = rng.choice(sorted(new))
            talents[tid] = 4
            notes.append('learns %s (d4)' % talent_name(tid))
    old = c.maxhp
    c.maxhp = max(c.maxhp, stamina(c))
    c.hp = c.maxhp
    if c.maxhp > old:
        notes.append('stamina %d' % c.maxhp)
    c.tokens = getattr(c, 'tokens', 0) + 2
    notes.append('2 friendship tokens')
    c.used = {}
    return notes


rules.HOOKS.update(new_character=new_character, start_hp=start_hp,
                   level_up=level_up, sp=no_points, save=save)
rules.SLOT_OF['tool'] = 'weapon'
rules.BASE_AC = 0

# --------------------------------------------------------- the encounter


def armour(c):
    """Stamina a pony's barding and helmet keep off a scuffle's blow."""
    return sum(ITEMS.get(i, {}).get('guard', 0) for i in c.equip.values()
               if i)


APPROACH = {'charm': ('Make friends', 'friend', 'Charm'),
            'mind': ('Outwit them', 'trick', 'Mind'),
            'sneak': ('Slip away', 'escape', 'Body')}


class Encounter(CombatMode):
    """Meeting creatures, as the book would have it: talk first."""
    place = 'An encounter'

    def __init__(self, g, groups, on_win=None, can_run=True,
                 fled_back=False):
        super().__init__(g, groups, on_win, can_run, fled_back)
        self.g = g
        for grp in self.groups:
            grp.label = (lambda grp=grp: self.label(grp))
        self.state = {}             # quirks' memory, and 'scuffled'
        self.cross = 0              # how much harder peace has become
        self.peace = None           # how it ended peacefully, if it did
        self.calmed = []            # creatures calmed one by one
        self.helped = []

    # --------------------------------------------------------- drawing

    def draw(self, g, s):
        self.draw_view(g, s)
        y = TY
        s.text(TX + TW // 2, y, self.place, INK_TITLE, align='center')
        y += font.LINE + 4
        lines = []
        for text in self.shown:
            lines.extend(font.wrap(text, TW))
        n = (TY + TH - y) // font.LINE - 1
        show = lines[-n:]
        for i, line in enumerate(show):
            s.text(TX, y, line, INK if i >= len(show) - 6 else INK_DIM)
            y += font.LINE
        if self.phase in ('won', 'lost', 'fled', 'next'):
            s.text(TX + TW // 2, TY + TH - 10, '(press a key)', INK_DIM,
                   align='center')

    def names(self):
        """Who was met, for the log: 'Grumbleroot', 'a badger', '3
        squirrels'."""
        out = []
        for grp in self.groups:
            m, n = grp.m, len(grp.foes)
            if m.get('unique'):
                out.append(m['name'])
            elif n == 1:
                out.append(a_(m['name'].lower()))
            else:
                out.append('%d %s' % (n, m['plural'].lower()))
        return and_list(out)

    def label(self, grp):
        m, n = grp.m, len(grp.alive)
        name = m['name'] if m.get('unique') else \
            (a_(m['name'].lower()) if n == 1 else
             '%d %s' % (n, m['plural'].lower()))
        return name[0].upper() + name[1:] + \
            (', further off' if grp.dist > 10 else '')

    def groups_text(self):
        out = []
        for gi, grp in self.live_groups():
            m, n = grp.m, len(grp.alive)
            name = m['name'] if m.get('unique') else \
                (a_(m['name'].lower()) if n == 1 else
                 '%d %s' % (n, m['plural'].lower()))
            out.append(name[0].upper() + name[1:] +
                       (', further off' if grp.dist > 10 else ''))
        return '\n'.join(out)

    def lead(self):
        live = self.live_groups()
        return live[0][1].m if live else self.groups[0].m

    def tags(self):
        out = set()
        for gi, grp in self.live_groups():
            out |= set(grp.m.get('tags', ()))
        return out

    # ------------------------------------------------------------ flow

    def begin(self, g):
        names = self.names()
        g.say('You meet %s.' % names, INK_HI)
        meet = self.lead().get('meet')
        if meet:
            self.shown.append(meet)
        self.round_menu(g)

    def diff(self, kind):
        """How hard a peaceful way is: the hardest group's, a little more
        for a crowd, and more once they're cross."""
        key = APPROACH[kind][1]
        vals = []
        for gi, grp in self.live_groups():
            d = grp.m.get(key)
            if d is None:
                return None
            vals.append(d + (len(grp.alive) - 1) // 2)
        if not vals:
            return None
        d = max(vals) + (self.cross if kind != 'sneak' else 0)
        if kind == 'sneak' and 'flowers' in tags_here_or(self) and \
                any(getattr(c, 'quirk', '') == 'allergy' and c.able
                    for c in self.g.party) and \
                not carrying(self.g, 'ponybalm'):
            d += 2
        return d

    def gifts(self, g):
        """(pony index, pack index, item) the creatures would like."""
        likes = set()
        for gi, grp in self.live_groups():
            likes |= set(grp.m.get('likes', ()))
        out = []
        for i, c in enumerate(g.party):
            for j, iid in enumerate(c.pack):
                if iid in likes and all(iid != o[2] for o in out):
                    out.append((i, j, iid))
        return out

    def round_menu(self, g):
        self.g = g
        self.phase = 'menu'
        self.orders = {}
        opts = []
        for kind in ('charm', 'mind', 'sneak'):
            label = APPROACH[kind][0]
            d = self.diff(kind)
            ok = d is not None and (kind != 'sneak' or self.can_run)
            opts.append(('%s\t%s' % (label, hardness(d) if ok else '-'),
                         kind, ok))
        if self.gifts(g):
            opts.append(('Offer a gift', 'gift'))
        opts.append(('Scuffle!', 'scuffle'))
        m = self.lead()
        text = self.groups_text()
        mood = m.get('mood')
        if mood:
            text += '\n' + mood
        if self.cross:
            text += '\nThey are cross with you now.'
        g.push(Menu('What will you do?', opts, lambda v: self.chose(g, v),
                    text=text, view=self.draw_view, place=self.place))

    def chose(self, g, v):
        if v == 'scuffle':
            if not self.state.get('scuffled'):
                self.state['scuffled'] = True
                self.cross = min(2, self.cross + 1)
                self.shown.append('It comes to a scuffle!')
            self.order(g, 0)
        elif v == 'gift':
            self.choose_gift(g)
        else:
            self.choose_leader(g, v)

    def choose_leader(self, g, kind):
        tags = self.tags() | ({'trick'} if kind == 'mind' else set())
        best, _ = best_pony(g, kind, tags, self.state)
        opts = []
        for i, c in enumerate(g.party):
            if c.able:
                d = pony_dice(g, c, kind, tags, True, dict(self.state))
                opts.append(('%s\t%s' % (c.name, d.describe()), i))
        sel = [o[1] for o in opts].index(best) if best in \
            [o[1] for o in opts] else 0
        label, key, trait = APPROACH[kind]
        g.push(Menu('Who leads?', opts,
                    lambda i: self.attempt(g, kind, i, tags),
                    text='%s: a %s test, %s.' % (label, trait,
                                                 hardness(self.diff(kind))),
                    on_cancel=lambda: self.round_menu(g),
                    view=self.draw_view, place=self.place, sel=sel))

    def attempt(self, g, kind, i, tags):
        c = g.party[i]
        dice = pony_dice(g, c, kind, tags, True, self.state)
        if dice.blocked:
            text = dice.note
            if dice.token:
                text = give_token(g, c, dice.note, self.state)
            g.say(text)
            g.tell(text, lambda: self.choose_leader(g, kind),
                   view=self.draw_view, place=self.place)
            return
        intro = ''
        if dice.note:
            intro = give_token(g, c, dice.note, self.state) if dice.token \
                else dice.note
        d = self.diff(kind)
        heart = self.lead().get('heart')
        if heart and getattr(c, 'virtue', '') == heart and kind == 'charm':
            d -= 1
            intro = (intro + '\n' if intro else '') + \
                "%s's %s wins them over a little." % (c.name, heart.lower())
        mark_used(c, dice, kind)
        label = APPROACH[kind][0]
        roll_with_friends(g, c, dice, d,
                          lambda r: self.outcome(g, kind, c, r), label,
                          intro, self.draw_view, self.place)

    def outcome(self, g, kind, c, r):
        if r.ok:
            self.resolve(g, kind, c, r)
        else:
            self.failed(g, kind, c, r)

    def choose_gift(self, g):
        gifts = self.gifts(g)

        def give(k):
            i, j, iid = gifts[k]
            c = g.party[i]
            if iid in c.pack:
                c.pack.remove(iid)
            text = '%s offers the %s.' % (c.name, ITEMS[iid]['name'])
            if getattr(c, 'virtue', '') == 'Generosity':
                text = give_token(g, c, text + " It's what %s does best."
                                  % c.name)
            g.say(text)
            self.shown.append(text)
            self.resolve(g, 'gift', c, None)
        g.push(Menu('Offer which gift?',
                    [('%s\t%s' % (ITEMS[iid]['name'], g.party[i].name), k)
                     for k, (i, j, iid) in enumerate(gifts)], give,
                    text='They look at your saddlebags with interest.',
                    on_cancel=lambda: self.round_menu(g),
                    view=self.draw_view, place=self.place))

    def resolve(self, g, kind, c, r):
        """A peaceful end: friends made, a trick played, or away."""
        m = self.lead()
        names = self.names()
        if r is not None:
            self.shown.extend(([r.intro] if r.intro else []) + [r.line])
        if kind == 'sneak':
            self.shown.append(m.get('escaped', 'You slip away before they '
                                    'can stop you.'))
            self.help_up(g)
            g.sound.play('step')
            self.phase = 'fled'
            return
        if kind == 'mind':
            text = m.get('tricked', 'The %s are fooled, and wander off '
                         'scratching their heads.' % m['plural'])
        else:
            text = m.get('befriend', 'The %s decide you are friends after all.'
                         % m['plural'])
        self.shown.append(text)
        self.peace = kind
        if r and r.amazing:
            self.shown.append(give_token(g, c, 'An amazing success!'))
        self.finish(g, peaceful=True, amazing=bool(r and r.amazing) or
                    kind == 'gift')
        g.say('%s: peace with %s.' % (c.name, names))

    def failed(self, g, kind, c, r):
        m = self.lead()
        i = g.party.index(c)
        lines = []
        self.shown.append(r.line)
        if r.badluck:
            self.cross = min(2, self.cross + 1)
            lines.append(m.get('badluck', 'Bad luck! It all goes '
                                          'horribly wrong.'))
        temper = m.get('temper', 'cross')
        if temper == 'shy':
            lines.append(m.get('shy', 'The %s back away, unsure.'
                                      % m['plural']))
        else:
            dmg = roll(m.get('grump', '1d4'), g.rng) + (1 if r.badluck else 0)
            dmg = max(1, dmg - armour(c) - self.ward)
            if getattr(c, 'quirk', '') == 'proud':
                dmg += 1
                lines.append(give_token(g, c, '%s overreaches.' % c.name,
                                        self.state))
            react = m.get('react', 'The %s are not pleased with %%s.'
                          % m['plural'].lower())
            lines.append((react % c.name if '%s' in react else react) +
                         ' %s loses %d stamina.' % (c.name, dmg))
            c.hp -= dmg
            g.hurt_flash(i)
            g.sound.play('hurt')
            if c.hp <= 0:
                c.hp = 0
                c.status = 'dead'
                lines.append('%s is worn out, and faints!' % c.name)
        for line in lines:
            g.say(line)
        self.shown.extend(lines)
        if not any(p.able for p in g.party):
            self.shown.append('Everypony is worn out...')
            self.phase = 'lost'
            return
        g.tell('\n'.join(lines), lambda: self.round_menu(g),
               view=self.draw_view, place=self.place)

    def help_up(self, g):
        """Fainted friends are helped back up once it's over."""
        fainted = [c for c in g.party if c.status == 'dead']
        helpers = [c for c in g.party if c.able]
        for c in fainted:
            if helpers:
                c.status = 'ok'
                c.hp = max(1, c.hp)
                h = g.rng.choice(helpers)
                self.shown.append('%s helps %s back up.' % (h.name, c.name))

    def finish(self, g, peaceful, amazing=False):
        """Experience for everyone met: full for friends made or creatures
        calmed, half for those chased off in a scuffle."""
        g.roster_override = None
        xp = 0
        for gi, grp in enumerate(self.groups):
            for f in grp.foes:
                full = peaceful and f.hp > 0
                xp += grp.m['xp'] if full else grp.m['xp'] // 2
        xp += sum(MONSTERS[k]['xp'] // 2 for k in self.calmed)
        alive = [c for c in g.party if c.alive]
        share = xp // max(1, len(alive))
        before = {id(c): c.can_level() for c in alive}
        for c in alive:
            c.xp += share
        self.help_up(g)
        alive = [c for c in g.party if c.alive]
        if peaceful:
            gift = self.lead().get('gift')
            if gift and (amazing or g.rng.random() < 0.35):
                who = g.give_party(gift)
                if who:
                    self.shown.append(self.lead().get(
                        'gift_msg', 'They give you %s.'
                        % a_(ITEMS[gift]['name'])) + ' %s takes it.'
                        % who.name)
        if peaceful and self.peace in ('charm', 'gift'):
            # friends made, not just tricked: the story may remember
            for grp in self.groups:
                if grp.m.get('unique'):
                    g.set_flag('peace:' + grp.kind)
        self.shown.append('Each of you gains %d experience.' % share)
        for c in alive:
            if c.can_level() and not before.get(id(c)):
                self.shown.append(w('can_train', c.name))
        g.say('%d experience each.' % share)
        g.sound.play('coin')
        self.phase = 'won'

    # --------------------------------------------------------- scuffling

    def reach(self, g, c, i):
        """Groups a pony can scuffle with: close ones, from the front
        three; a pegasus swoops in from any rank."""
        front = i < 3 or 'fly' in getattr(c, 'talents', {})
        return [(gi, grp) for gi, grp in self.live_groups()
                if grp.dist <= 10 and front]

    def order(self, g, i):
        i = self.next_able(g, i)
        if i is None:
            self.start_play(g, self.simulate(g), None)
            return
        c = g.party[i]
        t = getattr(c, 'talents', {})
        reach = self.reach(g, c, i)
        live = self.live_groups()
        spent = getattr(c, 'spent', [])
        opts = [('Scuffle', 'scuffle', bool(reach))]
        if t.get('stunray'):
            opts.append(('Stun Ray\t%s' % dname(t['stunray']), 'stun',
                         bool(live)))
        if t.get('telekinesis'):
            opts.append(('Fling things\t%s' % dname(t['telekinesis']),
                         'fling', bool(live)))
        if t.get('stare'):
            opts.append(('The Stare\t%s' % dname(t['stare']), 'stare',
                         bool(live)))
        if t.get('forcefield'):
            opts.append(('Forcefield\t%s' % dname(t['forcefield']),
                         'field'))
        if t.get('healing'):
            opts.append(('Healing Touch\t%s' % dname(t['healing']), 'heal',
                         'healing' not in spent))
        opts.append(('Make peace\tCharm', 'peace'))
        usable = [j for j, iid in enumerate(c.pack)
                  if ITEMS.get(iid, {}).get('use') == 'heal']
        if usable:
            opts.append(('Have a snack', 'use'))
        opts.append(('Brace', 'brace'))

        def back():
            j = self.next_able(g, i - 1, -1)
            if j is None:
                self.round_menu(g)
            else:
                self.orders.pop(j, None)
                self.order(g, j)

        def then(order):
            self.orders[i] = order
            self.order(g, i + 1)

        def pick(v):
            groups = reach if v == 'scuffle' else live
            if v in ('scuffle', 'stun', 'fling', 'stare'):
                if len(groups) == 1:
                    then((v, groups[0][0]))
                else:
                    self.choose_group(g, i, groups,
                                      lambda gi: then((v, gi)))
            elif v == 'heal':
                self.choose_ally(g, i, lambda j: then(('heal', j)))
            elif v == 'use':
                g.push(Menu('%s eats' % c.name,
                            [(ITEMS[c.pack[j]]['name'], c.pack[j])
                             for j in usable],
                            lambda iid: then(('use', iid)),
                            on_cancel=lambda: self.order(g, i),
                            view=self.draw_view, place=self.place,
                            roster_sel=i))
            else:
                then((v,))

        g.push(Menu("%s's turn" % c.name, opts, pick,
                    text=self.groups_text(), on_cancel=back,
                    view=self.draw_view, place=self.place, roster_sel=i))

    def simulate(self, g, party_acts=True):
        rng = g.rng
        beats = []
        self.pre_round = {i: (c.hp, c.status, c.sp)
                          for i, c in enumerate(g.party)}
        self.engaged = set()
        self.braced = {i for i, o in self.orders.items() if o[0] == 'brace'}
        tags = self.tags()
        if party_acts:
            for i, c in enumerate(g.party):
                if c.able and i in self.orders:
                    self.pony_act(g, i, self.orders[i], tags, beats)
                if self.peace or not any(grp.alive for grp in self.groups):
                    return beats
        for gi, grp in enumerate(self.groups):
            for f in grp.alive:
                for _ in range(grp.m.get('acts', 1)):
                    if f.hp > 0 and any(c.able for c in g.party):
                        self.foe_act(g, gi, f, beats, tags)
        for grp in self.groups:
            for f in grp.alive:
                if f.asleep:
                    f.asleep -= 1
            if grp.alive and grp.dist > 10 and not grp.m.get('range'):
                grp.dist -= 10
        return beats

    def target(self, g, gi):
        grp = self.groups[gi] if gi is not None else None
        if grp is None or not grp.alive:
            live = self.live_groups()
            if not live:
                return None, None, None
            gi, grp = live[0]
        f = g.rng.choice(grp.alive)
        return gi, grp, f

    def scuffle_dice(self, g, c, tags, braced=False):
        d = pony_dice(g, c, 'scuffle', tags, False, self.state,
                      upgrade=2 if braced else 0)
        return d

    def pony_act(self, g, i, o, tags, beats):
        c = g.party[i]
        rng = g.rng
        kind = o[0]
        if kind == 'brace':
            beats.append(('%s braces, ready for anything.' % c.name, None))
        elif kind == 'scuffle':
            d = self.scuffle_dice(g, c, tags)
            if getattr(c, 'quirk', '') == 'bugs' and 'bug' in tags:
                text = give_token(g, c, '%s squeaks and hides from the '
                                  'creepy-crawlies.' % c.name, self.state)
                beats.append((text, ('snap', i, c.hp, c.status, c.sp)))
                return
            mark_used(c, d, 'scuffle')
            gi, grp, f = self.target(g, o[1])
            if f is None:
                return
            self.engaged.add(id(f))
            pr = test(rng, d.dice, 1).best
            fr = roll_die(rng, grp.m.get('body', 6))
            self.challenge(g, i, gi, grp, f, pr, fr, beats, True)
        elif kind in ('stun', 'fling', 'stare'):
            tid = {'stun': 'stunray', 'fling': 'telekinesis',
                   'stare': 'stare'}[kind]
            d = pony_dice(g, c, tid, tags, False, self.state)
            mark_used(c, d, None)
            gi, grp, f = self.target(g, o[1])
            if f is None:
                return
            pr = test(rng, d.dice, 1).best
            m = grp.m
            what = m.get('mind', 6) if kind == 'stare' else m.get('body', 6)
            fr = roll_die(rng, what)
            name = called(m)
            if kind == 'stare':
                if pr > fr:
                    if pr >= 2 * fr and not m.get('unique'):
                        f.hp = 0
                        self.calmed.append(grp.kind)
                        beats.append(('%s stares at %s (%d to %d). It '
                                      'calms right down, and wanders off '
                                      'quite happily.' % (c.name, name, pr,
                                                          fr),
                                      ('spell', '#c0a0ff')))
                        if not grp.alive:
                            beats.append(('', ('gone', gi)))
                    else:
                        f.asleep = 2
                        beats.append(('%s stares at %s (%d to %d), and it '
                                      'freezes.' % (c.name, name, pr, fr),
                                      ('spell', '#c0a0ff')))
                else:
                    beats.append(('%s stares at %s (%d to %d), but it '
                                  'stares right back.' % (c.name, name,
                                                          pr, fr), ('miss',)))
                return
            verb = 'zaps' if kind == 'stun' else 'flings pinecones at'
            colour = '#ffe060' if kind == 'stun' else '#c0a0ff'
            if kind == 'stun' and pr == 1:
                loss = max(1, fr - 1)
                self.hurt(g, i, loss, beats, '%s\'s Stun Ray backfires! %s '
                          'loses %d stamina.' % (c.name, c.name, loss))
            elif pr > fr:
                loss = pr - fr
                f.hp -= loss
                f.asleep = 0
                beats.append(('%s %s %s (%d to %d): it loses %d stamina.'
                              % (c.name, verb, name, pr, fr, loss),
                              ('spell', colour)))
                beats.append(('', ('foe', gi)))
                if f.hp <= 0:
                    self.kill(grp, gi, f, beats)
            else:
                beats.append(('%s %s %s (%d to %d), and misses.'
                              % (c.name, verb, name, pr, fr), ('miss',)))
        elif kind == 'field':
            d = pony_dice(g, c, 'forcefield', tags, False, self.state)
            mark_used(c, d, None)
            r = test(rng, d.dice, 5)
            if r.ok:
                self.ward = max(self.ward, 2 if r.amazing else 1)
                beats.append(('%s raises a shimmering forcefield round the '
                              'party (%d).' % (c.name, r.best),
                              ('spell', '#90b0ff')))
            else:
                beats.append(('%s\'s forcefield flickers and fails (%d).'
                              % (c.name, r.best), ('miss',)))
        elif kind == 'heal':
            if 'healing' in getattr(c, 'spent', []):
                beats.append(('%s has no healing left until a rest.'
                              % c.name, None))
                return
            d = pony_dice(g, c, 'healing', tags, False, self.state)
            mark_used(c, d, None)
            c.spent = getattr(c, 'spent', []) + ['healing']
            j = o[1]
            t = g.party[j]
            n = test(rng, d.dice, 1).best
            if t.status == 'dead':
                t.status = 'ok'
            t.hp = min(t.maxhp, t.hp + n)
            beats.append(('%s lays a gentle hoof on %s: %d stamina back.'
                          % (c.name, t.name, n), ('spell', '#70ff90',
                                                 'heal')))
            beats.append(('', ('snap', j, t.hp, t.status, t.sp)))
        elif kind == 'use':
            iid = o[1]
            if iid not in c.pack:
                beats.append(("%s can't find it." % c.name, None))
                return
            c.pack.remove(iid)
            n = roll(ITEMS[iid].get('amount', '1d4'), rng)
            c.hp = min(c.maxhp, c.hp + n)
            beats.append(('%s munches %s: %d stamina back.'
                          % (c.name, a_(ITEMS[iid]['name'].lower()), n),
                          ('snap', i, c.hp, c.status, c.sp)))
        elif kind == 'peace':
            tags_p = tags
            d = pony_dice(g, c, 'charm', tags_p, True, self.state)
            if d.blocked:
                beats.append((give_token(g, c, d.note, self.state), None))
                return
            if d.note:
                beats.append((give_token(g, c, d.note, self.state)
                               if d.token else d.note, None))
            mark_used(c, d, 'charm')
            diff = self.diff('charm')
            if diff is None:
                beats.append(("%s calls for peace, but they won't listen."
                              % c.name, ('miss',)))
                return
            diff += 1
            r = test(rng, d.dice, diff)
            if r.ok:
                self.peace = 'charm'
                self.peacemaker = c
                beats.append(('%s calls for everypony to stop (%s), and '
                              'they do.' % (c.name, r.best),
                              ('spell', '#ffb0e0', 'magic')))
            else:
                beats.append(('%s calls for peace (%d, needs %d), but '
                              'nopony listens.' % (c.name, r.best, diff),
                              ('miss',)))

    def challenge(self, g, i, gi, grp, f, pr, fr, beats, attacking):
        """A scuffle between pony i and foe f: the loser loses as much
        stamina as the winner rolled."""
        c = g.party[i]
        name = called(grp.m)
        if pr > fr:
            if attacking or i not in self.braced:
                f.hp -= pr
                f.asleep = 0
                beats.append(('%s and %s scuffle, %d to %d: %s loses %d.'
                              % (c.name, name, pr, fr, name, pr),
                              ('foe', gi)))
                if f.hp <= 0:
                    self.kill(grp, gi, f, beats)
            else:
                beats.append(('%s holds off %s, %d to %d.'
                              % (c.name, name, pr, fr), ('miss',)))
        elif fr > pr:
            loss = max(1, fr - armour(c) - self.ward)
            self.hurt(g, i, loss, beats, '%s and %s scuffle, %d to %d: %s '
                      'loses %d.' % (cap(name), c.name, fr, pr, c.name,
                                     loss))
        else:
            beats.append(('%s and %s circle each other, evenly matched.'
                          % (c.name, name), ('miss',)))

    def foe_act(self, g, gi, f, beats, tags):
        grp = self.groups[gi]
        m = grp.m
        if f.hp <= 0 or f.asleep or id(f) in self.engaged:
            return
        if grp.dist > 10 and not m.get('range'):
            return
        able = [i for i, c in enumerate(g.party) if c.able]
        front = [i for i in able if i < 3]
        targets = able if (m.get('range') and grp.dist > 10) else \
            (front or able)
        if not targets:
            return
        i = g.rng.choice(targets)
        c = g.party[i]
        d = self.scuffle_dice(g, c, tags, i in self.braced)
        pr = test(g.rng, d.dice, 1).best
        fr = roll_die(g.rng, m.get('body', 6))
        if m.get('range') and grp.dist > 10:
            if fr > pr:
                loss = max(1, fr // 2 - armour(c) - self.ward)
                self.hurt(g, i, loss, beats, '%s %s %s, %d to %d: %s loses '
                          '%d.' % (cap(called(m)), m.get('shoots', 'pelts'),
                                   c.name, fr, pr, c.name, loss))
            else:
                beats.append(('%s %s %s, and misses.'
                              % (cap(called(m)), m.get('shoots', 'pelts'),
                                 c.name), ('miss',)))
            return
        self.challenge(g, i, gi, grp, f, pr, fr, beats, False)

    def kill(self, grp, gi, f, beats):
        self.kills.append(grp.kind)
        beats.append((grp.m.get('flee', '%s has had enough, and runs off!'
                                % cap(called(grp.m))), None))
        if not grp.alive:
            beats.append(('', ('gone', gi)))

    def hurt(self, g, i, dmg, beats, text):
        c = g.party[i]
        c.hp -= dmg
        if c.hp <= 0:
            c.hp = 0
            c.status = 'dead'
            beats.append((text, ('hurt', i, 0, 'dead', c.sp)))
            beats.append(('%s is worn out, and faints!' % c.name,
                          ('sound', 'die')))
            return True
        beats.append((text, ('hurt', i, c.hp, c.status, c.sp)))
        return False

    def end_round(self, g):
        g.roster_override = None
        if self.peace:
            m = self.lead()
            self.shown.append(m.get('befriend', 'The %s decide you are '
                                    'friends after all.' % m['plural']))
            self.finish(g, peaceful=True)
            return
        if not any(grp.alive for grp in self.groups):
            self.win(g)
            return
        if not any(c.able for c in g.party):
            self.shown.append('Everypony is worn out...')
            self.phase = 'lost'
            g.sound.play('die')
            return
        self.phase = 'next'
        self.shown.append('')

    def win(self, g):
        self.shown.append(self.groups[0].m.get(
            'beaten', 'The last of them runs off.'))
        self.finish(g, peaceful=False)

    def key(self, g, k):
        if self.phase == 'menu' and g.mode is self:
            self.round_menu(g)
            return
        super().key(g, k)

    def click(self, g, x, y):
        self.key(g, 'enter')


def tags_here_or(enc):
    return tags_here(enc.g) | enc.tags()


# ------------------------------------------------------------- obstacles

def obstacle(g, x, y, sq, d):
    """A locked door with an 'obstacle' is something in the way that the
    ponies can get past with a test: ways [(how, difficulty, label)].
    how is body, mind or charm, or a talent only some ponies have.  A
    way with help=True can be tried together: every other able pony
    makes it a step easier (up to three)."""
    ob = sq.get('obstacle')
    if not ob:
        return False
    flag = g.sqkey(x, y, ':open')
    if g.flag(flag):
        g.pass_through(x, y, d)
        return True
    state = {}
    tags = set(ob.get('tags', ()))

    def who_can(how):
        return [c for c in g.party if c.able and
                (how in TRAIT_OF or getattr(c, 'talents', {}).get(how))]

    def way_diff(way):
        diff = way['diff']
        if way.get('help'):
            diff -= min(3, len(who_can(way['how'])) - 1)
        return max(2, diff)

    def show_menu():
        opts = []
        for k, way in enumerate(ob['ways']):
            how = way['how']
            ok = bool(who_can(how)) and (not way.get('needs') or
                                         carrying(g, way['needs']))
            note = hardness(way_diff(way)) if ok else \
                ('needs ' + ITEMS[way['needs']]['name'].lower()
                 if way.get('needs') and who_can(how) else
                 'nopony can')
            opts.append(('%s\t%s' % (way['label'], note), k, ok))
        opts.append(('Leave it for now', -1))
        g.ask(ob.get('title', 'In the way'), opts, chose, ob['text'],
              on_cancel=lambda: None)

    def chose(k):
        if k < 0:
            return
        way = ob['ways'][k]
        how = way['how']
        wtags = tags | set(way.get('tags', ()))
        kind = how if how in TRAIT_OF else how
        best, _ = best_pony(g, kind, wtags, state,
                            who=lambda c: c in who_can(how))
        opts = []
        for i, c in enumerate(g.party):
            if c in who_can(how):
                dd = pony_dice(g, c, kind, wtags, True, dict(state))
                opts.append(('%s\t%s' % (c.name, dd.describe()), i))
        ids = [o[1] for o in opts]
        g.ask('Who tries?', opts, lambda i: attempt(k, i),
              '%s: %s.' % (way['label'], hardness(way_diff(way))),
              on_cancel=show_menu, sel=ids.index(best) if best in ids else 0)

    def attempt(k, i):
        way = ob['ways'][k]
        how = way['how']
        c = g.party[i]
        wtags = tags | set(way.get('tags', ()))
        dice = pony_dice(g, c, how, wtags, True, state)
        if dice.blocked:
            text = give_token(g, c, dice.note, state) if dice.token \
                else dice.note
            g.say(text)
            g.tell(text, show_menu)
            return
        intro = ''
        if dice.note:
            intro = give_token(g, c, dice.note, state) if dice.token \
                else dice.note
        mark_used(c, dice, how if how in TRAIT_OF else None)

        def done(r):
            if r.ok:
                g.set_flag(flag)
                if ob.get('flag'):
                    g.set_flag(ob['flag'])
                g.sound.play('magic' if how not in TRAIT_OF else 'door')
                text = r.line + '\n\n' + (way.get('win') or
                                            ob.get('done', 'The way is open.'))
                if r.amazing:
                    text += '\n\n' + give_token(g, c, 'An amazing success!')
                g.say(text)
                g.tell(text, lambda: g.pass_through(x, y, d))
            else:
                text = way.get('fail', "It doesn't work.")
                hurt = way.get('hurt')
                if hurt:
                    n = max(1, roll(hurt, g.rng) + (1 if r.badluck else 0))
                    c.hp = max(0, c.hp - n)
                    g.hurt_flash(g.party.index(c))
                    g.sound.play('hurt')
                    text += ' %s loses %d stamina.' % (c.name, n)
                    if c.hp <= 0:
                        c.hp = 0
                        c.status = 'dead'
                        text += ' %s faints!' % c.name
                elif r.badluck:
                    text += ' Bad luck, too.'
                g.say(text)
                if g.check_wipe():
                    return
                g.tell(text)
        roll_with_friends(g, c, dice, way_diff(way), done, way['label'],
                          intro)

    show_menu()
    return True


# ------------------------------------------------------- outside a fight

def search(g):
    """F: the pony with the best Mind (Pony Sense and keen knowledge help)
    looks for hidden ways in the walls about."""
    L = g.level
    secrets = []
    for rel in (0, 1, 3):
        x, y = g.ahead(1, rel)
        sq = L.sq(x, y)
        if sq.get('secret') and not g.flag(g.sqkey(x, y, ':found')):
            secrets.append((x, y, sq))
    i, dice = best_pony(g, 'search')
    if i is None:
        return
    c = g.party[i]
    dice = pony_dice(g, c, 'search', (), True, {})
    if dice.note:
        g.say(dice.note)
    found = False
    for x, y, sq in secrets:
        mark_used(c, dice, 'search')
        if test(g.rng, dice.dice, sq.get('find', 4)).ok:
            g.set_flag(g.sqkey(x, y, ':found'))
            found = True
    if found:
        g.sound.play('magic')
        g.say('%s finds a hidden way!' % c.name, INK_HI)
    else:
        g.say('%s searches about and finds nothing.' % c.name)


def talents_menu(g):
    """C: talents used outside an encounter."""
    opts = []
    out = g.level.outdoor
    for i, c in enumerate(g.party):
        if not c.able:
            continue
        t = getattr(c, 'talents', {})
        spent = getattr(c, 'spent', [])
        if t.get('telekinesis'):
            opts.append(('%s: horn light' % c.name, (i, 'light'), not out))
        if t.get('healing'):
            opts.append(('%s: Healing Touch' % c.name, (i, 'heal'),
                         'healing' not in spent))
        if t.get('locate'):
            opts.append(('%s: Locate' % c.name, (i, 'locate'),
                         'locate' not in spent))
        if t.get('teleport'):
            opts.append(('%s: Teleport home' % c.name, (i, 'teleport'),
                         'teleport' not in spent))
        if t.get('sense'):
            opts.append(('%s: Pony Sense' % c.name, (i, 'sense'),
                         'sense' not in spent))
    if not opts:
        g.say(w('none_cast'))
        return

    def pick(v):
        i, what = v
        c = g.party[i]
        t = c.talents
        if what == 'light':
            die = t['telekinesis']
            g.st.light_r = 2.5 + die / 4.0
            g.st.light_turns = 150 + 15 * die
            g.sound.play('spell')
            g.flash('#fff0b0', 0.3)
            g.say("%s's horn glows, and lights the way." % c.name)
            g.mark_seen()
        elif what == 'heal':
            def heal(j):
                o = g.party[j]
                dice = pony_dice(g, c, 'healing', (), True, {})
                mark_used(c, dice, None)
                n = test(g.rng, dice.dice, 1).best
                c.spent = getattr(c, 'spent', []) + ['healing']
                if o.status == 'dead':
                    o.status = 'ok'
                o.hp = min(o.maxhp, o.hp + n)
                g.sound.play('heal')
                g.flash('#70ff90', 0.3)
                g.say('%s lays a gentle hoof on %s: %d stamina back.'
                      % (c.name, o.name, n))
            g.ask('Heal whom?', [(o.name, j, o.alive or o.status == 'dead')
                                 for j, o in enumerate(g.party)], heal,
                  on_cancel=lambda: None, roster_sel=i)
        elif what == 'locate':
            c.spent = c.spent + ['locate']
            seen = g.st.seen.setdefault(g.st.level, set())
            L = g.level
            r = 2 + t['locate'] // 2
            for y in range(g.st.y - r, g.st.y + r + 1):
                for x in range(g.st.x - r, g.st.x + r + 1):
                    if 0 <= x < L.w and 0 <= y < L.h:
                        seen.add(y * L.w + x)
            g.sound.play('spell')
            g.flash('#c0a0ff', 0.3)
            g.say("%s's horn hums like a compass: the land about is on "
                  'your map.' % c.name)
        elif what == 'teleport':
            dice = pony_dice(g, c, 'teleport', (), True, {})
            mark_used(c, dice, None)

            def done(r):
                c.spent = getattr(c, 'spent', []) + ['teleport']
                if r.ok:
                    lid, x, y, f = g.d.START
                    g.say('Pop! The whole party is home.', INK_HI)
                    g.flash('#ffffff', 0.4)
                    g.change_level(lid, x, y, f)
                else:
                    g.say('Pop! %s lands a few feet away, dizzy.' % c.name)
            roll_with_friends(g, c, dice, 7, done, 'Teleport home',
                              'Taking the whole party home is very hard.')
        elif what == 'sense':
            c.spent = c.spent + ['sense']
            g.st.sight = 60 + 10 * t['sense']
            g.sound.play('spell')
            g.say("%s's tail twitches: hidden ways will show themselves."
                  % c.name)
    g.ask(w('who_casts'), opts, pick, on_cancel=lambda: None)


def rested(g):
    for c in g.party:
        c.spent = []
        if c.status == 'dead':
            c.status = 'ok'
        c.hp = c.maxhp


def wipe(g):
    """When everypony is worn out, kindly folk carry them home."""
    from blobber.modes import ExploreMode
    lost = g.st.gold // 3
    g.st.gold -= lost
    for c in g.party:
        if c.status in ('dead', 'paralyzed', 'asleep', 'poisoned'):
            c.status = 'ok'
        c.hp = max(1, c.maxhp // 2)
    lid, x, y, f = g.d.START
    g.st.level, g.st.x, g.st.y, g.st.facing = lid, x, y, f
    g.st.prev = None
    g.roster_override = None
    g.replace_all(ExploreMode())
    g.mark_seen()
    text = getattr(g.d, 'DEATH', 'Everypony is worn out.')
    if lost:
        text += '\n\n(%d %s were lost along the way.)' % (lost, w('money'))
    g.say('You wake up at home.', INK_HI)
    g.save()
    g.tell(text, title='Home again')


def talk_gate(g, npc):
    """Animals can only be understood by a pony who speaks with them."""
    if npc.get('animal') and not any(
            getattr(c, 'talents', {}).get('animals') for c in g.party
            if c.able):
        return npc.get('noises', 'It chirps and chatters at you, but '
                       'nopony can understand a word. Somepony who can '
                       'speak with animals might.')
    return None


def roster_tokens(c):
    return '%s%d' % (font.HEART, getattr(c, 'tokens', 0))


def roster_quirk(c):
    name = quirk_name(getattr(c, 'quirk', ''))
    while name and font.width(name) > 96:
        name = name[:-1]
    return name


def sheet(g, c):
    width = 148
    stats = [(rules.STAT_NAMES[k], dname(getattr(c, k)))
             for k in ('st', 'iq', 'lk')]
    info = [('Stamina', '%d/%d' % (c.hp, c.maxhp)),
            ('Friendship', '%s %d' % (font.HEART, getattr(c, 'tokens', 0))),
            ('Virtue', getattr(c, 'virtue', '')),
            ('Condition', w(c.status))]
    mark = rules.CLASSES.get(c.cls, {})
    sections = []
    emblem = getattr(c, 'emblem', '') or mark.get('emblem', '')
    lines = [(line, None) for line in font.wrap(emblem.capitalize(), width)]
    sections.append(('Destiny Mark', lines))
    spent = getattr(c, 'spent', [])
    tl = []
    for tid, die in sorted(c.talents.items(),
                           key=lambda kv: (kv[0] != mark.get('talent'),
                                           talent_name(kv[0]))):
        name = talent_name(tid)
        if tid in spent:
            name += ' (spent)'
        tl.append((name, dname(die)))
    sections.append(('Talents', tl))
    q = getattr(c, 'quirk', None)
    if q:
        name, text = QUIRKS.get(q, (q, ''))
        sections.append(('Quirk', [(name, '')] +
                         [(line, None) for line in font.wrap(text, width)]))
    return dict(stats=stats, info=info, sections=sections)


# ------------------------------------------------------- making a pony

def create(g, back, view, place, then=None):
    """A new pony, step by step as in the book: kind, virtue, strong or
    brainy, Destiny Mark, quirk, name."""
    then = then or back
    pony = {}

    def kind():
        races = list(rules.RACES)
        g.ask('What kind of pony?', races, lambda r: (pony.update(race=r),
                                                      virtue()),
              '\n'.join('%s: %s' % (r, rules.RACES[r]['text'])
                        for r in races), on_cancel=back, view=view,
              place=place)

    def virtue():
        vs = list(VIRTUES)
        g.ask('Which virtue?', vs, lambda v: (pony.update(virtue=v),
                                              build()),
              'Your pony\'s heart. Creatures who value the same virtue '
              'warm to them more easily.\n\n' +
              '\n'.join('%s: %s.' % (v, VIRTUES[v]) for v in vs),
              on_cancel=kind, view=view, place=place)

    def build():
        earth = pony['race'] == 'Earth Pony'
        g.ask('Strong or brainy?',
              [('Strong: Body %s, Mind d4' % ('d8' if earth else 'd6'),
                'strong'),
               ('Brainy: Body %s, Mind d6' % ('d6' if earth else 'd4'),
                'brainy')],
              lambda v: (pony.update(build=v), mark()),
              'Is your pony strong and brave, good at running, climbing and '
              'lifting? Or brainy, better at thinking, puzzles and keeping '
              'calm?\n\nEverypony starts with Charm d6.',
              on_cancel=virtue, view=view, place=place)

    def mark():
        race = pony['race']
        opts = []
        for name, (tid, emblem) in MARKS.items():
            r = TALENTS[tid].get('race')
            if r and r != race:
                continue
            opts.append(('%s\t%s' % (name, talent_name(tid)), name))
        g.ask('Destiny Mark', opts, lambda m: (pony.update(mark=m),
                                               quirk()),
              'Your pony\'s special talent, d6, pictured in the Destiny '
              'Mark. (Choosing the talent your kind already has makes it '
              'd8.)', on_cancel=build, view=view, place=place)

    def quirk():
        qs = sorted(QUIRKS, key=lambda q: QUIRKS[q][0])
        g.ask('A quirk', [(QUIRKS[q][0], q) for q in qs],
              lambda q: (pony.update(quirk=q), name()),
              'Nopony is perfect. A quirk gets in the way now and then, and '
              'each time it really does, your pony earns a friendship '
              'token.', on_cancel=mark, view=view, place=place)

    def name():
        g.push(TextInput('A new pony', 'And what is this pony called?',
                         lambda nm: done(nm), maxlen=12, on_cancel=quirk,
                         view=view))

    def done(nm):
        c = grow(g, make_pony(g, nm, pony))
        mk = rules.CLASSES[c.cls]
        text = ('%s, %s %s\n\nBody %s   Mind %s   Charm %s\nStamina %d   '
                'Friendship tokens %d\n\nDestiny Mark: %s (%s %s)\n'
                'Virtue: %s\nQuirk: %s'
                % (c.name, 'an' if c.race[0] in 'AEIO' else 'a', c.race,
                   dname(c.st), dname(c.iq), dname(c.lk), c.maxhp, c.tokens,
                   mk['emblem'], talent_name(mk['talent']),
                   dname(c.talents[mk['talent']]), c.virtue,
                   quirk_name(c.quirk)))
        if c.level > 1:
            text += '\n\nLevel %d. Talents: %s.' % (c.level, ', '.join(
                '%s %s' % (talent_name(t), dname(v))
                for t, v in sorted(c.talents.items())))

        def pick(v):
            if v == 'keep':
                if len(g.party) < 6:
                    g.party.append(c)
                    where = 'joins the party'
                else:
                    g.st.roster.append(c)
                    where = 'waits at %s' % w('guild')
                g.sound.play('level')
                g.say('%s %s.' % (c.name, where))
                then()
            elif v == 'again':
                kind()
            else:
                back()
        g.ask('A new pony', [('Welcome them', 'keep'),
                             ('Start this pony again', 'again'),
                             ('Forget it', 'forget')], pick, text,
              on_cancel=back, view=view, place=place)

    kind()


def make_pony(g, name, spec):
    c = Character(name, spec['race'], spec['mark'])
    earth = spec['race'] == 'Earth Pony'
    if spec['build'] == 'strong':
        c.st, c.iq = (8 if earth else 6), 4
    else:
        c.st, c.iq = (6 if earth else 4), 6
    c.lk = 6
    c.dx = c.cn = 0
    tid = MARKS[spec['mark']][0]
    c.talents = {tid: 6}
    kt = KIND_TALENT[spec['race']]
    c.talents[kt] = 8 if kt == tid else 6
    c.virtue = spec['virtue']
    c.quirk = spec['quirk']
    c.tokens = 2
    c.used, c.spent = {}, []
    c.emblem = MARKS[spec['mark']][1]
    c.maxhp = c.hp = stamina(c)
    c.maxsp = c.sp = 0
    for iid in g.kits.get(c.cls, []) + g.kits.get(c.race, []):
        if c.give(iid) and ITEMS[iid]['kind'] in rules.SLOT_OF:
            c.equip_item(len(c.pack) - 1)
    return c


def grow(g, c, notes=None):
    """Bring a pony up to the game's starting level (START_LEVEL), a
    level at a time, as if they had been adventuring all along."""
    want = getattr(g.d, 'START_LEVEL', 1)
    grown = c.level < want
    c.xp = max(c.xp, rules.xp_for(want))
    while c.level < want:
        c.used = getattr(c, 'used', None) or {}
        c.level_up(g.rng)
    c.used = {}
    c.hp = c.maxhp
    if grown and notes is not None:
        notes.append('%s has grown up a lot this year (level %d).'
                     % (c.name, c.level))
    return c


def freshen(g, c):
    """A pony setting out on a new adventure: rested, every talent ready
    again (Stout Heart, Healing Touch and the rest), on their hooves, and
    carrying nothing this game doesn't know (the last quest's things
    stay behind)."""
    c.spent = []
    c.status = 'ok'
    for slot, iid in list(c.equip.items()):
        if iid and (iid not in ITEMS or ITEMS[iid]['kind'] == 'quest'):
            c.equip[slot] = None
    c.pack = [iid for iid in c.pack
              if iid in ITEMS and ITEMS[iid]['kind'] != 'quest']
    c.maxhp = max(c.maxhp, stamina(c))
    c.hp = c.maxhp
    c.tokens = max(2, getattr(c, 'tokens', 0))
    return c


# Where the last game's saves are looked for (None: the home folder, as
# the engine saves them); the tests point it elsewhere.
SAVE_DIR = None


def old_saves(g):
    """The saved games of the game this one follows (IMPORT = (id,
    title)), newest first: [(label, data)]."""
    import json
    import os
    import time
    from blobber import home_dir
    imp = getattr(g.d, 'IMPORT', None)
    if not imp:
        return []
    where = SAVE_DIR or home_dir()
    paths = [os.path.join(where, '.%s.json' % imp[0])] + \
        [os.path.join(where, '.%s-%d.json' % (imp[0], n))
         for n in range(1, g.SLOTS + 1)]
    out = []
    for path in paths:
        try:
            with open(path) as f:
                d = json.load(f)
            names = [c['name'] for c in d['party']]
            lv = max(c['level'] for c in d['party'])
        except (OSError, ValueError, KeyError, TypeError):
            continue
        if not names:
            continue
        when = d.get('saved_at', 0)
        label = '%s%s, level %d%s' % (
            ', '.join(names[:3]), '...' if len(names) > 3 else '', lv,
            ', the bell rung' if d.get('won') else '')
        out.append((when, label, time.strftime(
            '%d %b %H:%M', time.localtime(when)), d))
    out.sort(key=lambda t: -t[0])
    return [(label, when, d) for _, label, when, d in out]


def bring(g, d):
    """Bring the party (and the ponies waiting at the Town Hall) from a
    saved game of the last adventure.  The story remembers whom they made
    friends with (flags 'past:peace:...'), and the coins come too."""
    notes = []
    party = [freshen(g, Character.from_dict(c)) for c in d.get('party', [])]
    roster = [freshen(g, Character.from_dict(c))
              for c in d.get('roster', [])]
    party = [c for c in party if c.cls in rules.CLASSES and
             c.race in rules.RACES][:6]
    roster = [c for c in roster if c.cls in rules.CLASSES and
              c.race in rules.RACES]
    if not party:
        return None
    for c in party + roster:
        grow(g, c, notes)
    g.party[:] = party
    g.st.roster = roster
    g.st.gold = max(g.st.gold, int(d.get('gold', 0)))
    for k in list(g.st.flags):
        if k.startswith('past:'):
            del g.st.flags[k]
    for k, v in d.get('flags', {}).items():
        if k.startswith('peace:') or k in getattr(g.d, 'REMEMBER', ()):
            g.set_flag('past:' + k)
    if d.get('won'):
        g.set_flag('past:won')
    notes.append('Every talent is fresh again, and everypony is rested '
                 'and ready.')
    return notes


def begin(g):
    """After the story's first pages: the ponies of the village, ponies
    brought from the last adventure (IMPORT), or your own."""
    d = g.d
    for f in getattr(d, 'PAST', ()):
        g.set_flag(f)

    def pick(v):
        if v == 'own':
            g.party[:] = []
            own()
        elif v == 'import':
            choose_save()

    def choose_save():
        saves = old_saves(g)
        g.ask('Which ponies?', [('%s\t%s' % (label, when), k)
                                for k, (label, when, _) in enumerate(saves)],
              lambda k: brought(saves[k][2]),
              'Saved games of %s. The ponies come as they were, a year '
              'older, with their talents, quirks and friendship tokens, and '
              'whatever they carried (but not the last quest\'s things).'
              % d.IMPORT[1], on_cancel=ask_who)

    def brought(data):
        notes = bring(g, data)
        if notes is None:
            g.tell('No ponies could be brought from that game.', ask_who)
            return
        g.sound.play('level')
        g.save()
        g.say('Your party: %s.' % ', '.join(c.name for c in g.party))
        g.tell('\n'.join(notes), title='Old friends')

    def own():
        n = len(g.party)
        if n >= 6:
            finished()
            return
        g.tell('Pony %d of up to six.' % (n + 1) if n else
               'Make up to six ponies, one at a time, as the book says: '
               'kind, virtue, strong or brainy, Destiny Mark, quirk and '
               'name.', lambda: create(g, cancel, None, 'A new pony',
                                       then=more))

    def cancel():
        if g.party:
            more()
        else:
            own()

    def more():
        if len(g.party) >= 6:
            finished()
            return
        g.ask('Another pony?', [('Make another', True),
                                ('Set off with %d' % len(g.party), False)],
              lambda v: own() if v else finished(),
              ', '.join(c.name for c in g.party),
              on_cancel=finished)

    def finished():
        g.save()
        g.say('Your party: %s.' % ', '.join(c.name for c in g.party))

    def ask_who():
        opts = [(getattr(d, 'PARTY_LABEL', 'The ponies of Thistledown'),
                 'village')]
        imp = getattr(d, 'IMPORT', None)
        if imp:
            opts.append(('Bring your ponies from %s' % imp[1], 'import',
                         bool(old_saves(g))))
        opts.append(('Make your own ponies', 'own'))
        text = getattr(d, 'PARTY_TEXT', 'Six young ponies of the village are '
                       'ready to set out. Or you may make your own, as the '
                       'book describes.')
        if imp and not old_saves(g):
            text += '\n\n(No saved game of %s was found to bring ponies ' \
                    'from.)' % imp[1]
        g.ask('Who goes?', opts, pick, text, on_cancel=lambda: None)

    ask_who()


HOOKS = dict(locked_door=obstacle, search=search, cast_menu=talents_menu,
             rested=rested, wipe=wipe, talk_gate=talk_gate,
             roster_ac=roster_tokens, roster_pts=roster_quirk, sheet=sheet,
             figure=songbell_doll.figure, create=create, begin=begin)
