"""What every issue of The Sunshine Squad has in common: the heroines, the
words and the look of the thing, the tunes, the beach house's rooms, the
clothes shops, and powers used outside a fight.

An issue is a game script (sunshine, sunshine2) that takes what it wants
from here, and has its own levels and story."""

import json
import os

from blobber import rules
from blobber.game import INK_HI
from blobber.modes import picture_view, scene_with
from blobber.rules import Character, ITEMS, roll
from blobber.wardrobe import WardrobeMode
from blobber.words import w
import sunshine_rules as R
from sunshine_rules import lv
import sunshine_art as A
from sunshine_build import BuildMode, create
from sunshine_combat import use_on
from sunshine_doll import WARDROBE

CHROME = dict(background='halftone', bg_shade=0.95, frame='comicframe',
              bevel=('#ffffff', '#102848'), moss=False,
              ornament='sun_ornament', paper=('#f8ecc8', '#e0a860'),
              roller=('#8a1830', '#f07088'))

HELP = """Walk: arrow keys or W A S D (Q and E step sideways).
Enter or Space: deal with what's in front of you, or here.
C: %s.   1-6: a heroine's sheet; then C for her wardrobe.
M: map.   F: search.   Esc: the game menu.

Everything in a fight costs Power Points (PP), and blows take PP before \
Hits To Kill (HTK). PP come back as you walk.
Haymaker: double damage, if it comes off. Off-balance: easier to hit, \
and harder. Love Tap: puts out anyone without powers. The Whip: a stern \
word, and Style helps.
Combine attacks: two or more on the same foes, as one blow, so armour \
only helps them once.
Do It Twice, if she's quick. A Blunder Point makes sure, but at night you \
may have to pay for it."""

WORDS = {
    'continue': 'The story so far...',
    'new_game': 'Start at issue #1',
    'credit': 'After the rules of Super Babes',
    'money': 'dollars',
    'found_money': 'The police find %d dollars in the reward fund.',
    'chest_money': 'Inside is %d dollars.',
    'magic': 'power', 'Magic': 'Powers', 'points': 'Power Points',
    'Points': 'Power Points', 'pts': 'PP', 'sp': 'PP',
    'cast': 'Use a power', 'casts': 'uses', 'cast_short': 'Power',
    'who_casts': 'Who uses a power?',
    'none_cast': 'Nobody has a power that would help here.',
    'too_few': '%s is too worn out to do that.',
    'help_cast': 'use a power',
    'class': 'Kind', 'roster_ac': 'Inv', 'roster_hits': 'HTK',
    'can_train': '%s has made a new level! See the board at the beach '
                 'house.',
    'trainable': 'New level!',
    'is_killed': '%s goes down!',
    'ok': 'Fighting fit', 'asleep': 'Out cold', 'dead': 'Down',
    'poisoned': 'Woozy', 'paralyzed': 'Stunned',
    'is_poisoned': '%s feels woozy!', 'is_cured': '%s feels better.',
    'poison_kills': '%s goes down!',
    'guild': 'the beach house', 'Guild': 'The Squad Board',
    'g_train': 'Make new levels',
    'g_add': 'Call somebody in',
    'g_remove': 'Leave somebody at %s',
    'g_create': 'Try out a new recruit',
    'g_order': 'Change who stands where',
    'g_retire': 'Let a reserve go',
    'training': 'A New Level!',
    'temple': 'Mercy General', 'shop': 'The Blue Flamingo',
    'heal_wounds': 'Treat everyone', 'raise': 'Admit',
    'healed': 'Dr. Reyes stitches, splints and tuts.',
}

rules.skilled = lambda c, what: bool(
    lv(c, 'alarms') if what in ('traps', 'locks') else lv(c, 'sleuth'))

# -------------------------------------------------------------- the Squad


def heroine(name, origin, kind, stats, pow, hp=4, pack=()):
    look, wear, dyes = A.SQUAD[name]
    return dict(
        name=name, race=origin, cls=kind,
        gear=[wear[s] for s in rules.SLOTS if s in wear], pack=list(pack),
        set=dict(zip([k for k, _ in R.STATS], stats), pow=pow, look=look,
                 dyes=dyes, bp=0, extra={'htk': hp}))


PARTY = [
    heroine('Columbia', 'Government', 'Powerhouse',
            (76, 51, 20, 16, 12, 21, 16),
            dict(inv=10, flight=1, heh=2, talk=1), pack=['bandage']),
    heroine('Marmalade', 'Genetic Quirk', 'Acrobat',
            (35, 40, 52, 18, 12, 15, 18),
            dict(claws=1, inv=4, dark=1, acro=1, stealth=1, heh=1,
                 martial=1), pack=['cola']),
    heroine('Fern', 'Scientific Accident', 'Giantess',
            (40, 45, 14, 13, 10, 14, 15),
            dict(growth=5, inv=10, heh=1), pack=['cola']),
    heroine('Kilowatt', 'Scientific Accident', 'Blaster',
            (15, 25, 21, 16, 16, 21, 16),
            dict(blast=8, big=8, ff=15, suck=1, flight=1),
            pack=['cola', 'cola']),
    heroine('Calamine', 'Supernatural Accident', 'Medic',
            (12, 31, 18, 18, 18, 31, 20),
            dict(heal=3, brain=5, aid=1, ff=15, talk=1),
            pack=['salts', 'bandage', 'trauma']),
    heroine('Midnight Rose', 'Supernatural Pupil', 'Mystic',
            (10, 25, 20, 20, 20, 31, 20),
            dict(brain=8, read=1, invis=1, xray=1, stealth=1, alarms=1,
                 costume=1), pack=['cola', 'cola']),
]

WARDROBE['start'] = [
    'tee', 'tee', 'sundress', 'sundress', 'trench', 'business', 'sunhat',
    'shades', 'leotard', 'cape', 'domino', 'tights', 'leggings', 'skirt',
    'trousers', 'sneakers', 'pumps', 'longgloves', 'scarf', 'sash']

PLAIN = ['stucco_a', 'stucco_b', 'stucco_c']      # walls without doors

# what the shops have: Madame Odette's rail, and Skip's back room
FASHIONS = [
    'leotard', 'leo_long', 'strapless', 'twopiece', 'bodysuit', 'catsuit',
    'tunic', 'jumpsuit', 'nurse', 'robe', 'armor_scale', 'trench',
    'sundress', 'gown', 'business', 'tights', 'fishnets', 'stripes',
    'leggings', 'trousers', 'skirt', 'pleats', 'tigerlegs', 'leaflegs',
    'pumps', 'ankleboots', 'kneeboots', 'thighboots', 'combatboots',
    'sandals', 'sneakers', 'shortgloves', 'longgloves', 'gauntlets',
    'bracelets', 'leafcuffs', 'cape', 'longcape', 'flagcape', 'scarf',
    'leafcape', 'labcoat', 'domino', 'starmask', 'cowl', 'catears',
    'tiara', 'tophat', 'witchhat', 'nursecap', 'wreath', 'sunhat',
    'shades', 'sash', 'buckle', 'tail', 'chainbelt', 'lasso', 'umbrella',
    'flagstaff', 'luckycharm']
GADGETS = [
    'kevlar', 'powersuit', 'kneepads', 'skates', 'jetboots', 'workgloves',
    'clawgloves', 'powerfists', 'jetpack', 'stealthcloak', 'visor',
    'helmet', 'psihelm', 'utility', 'medbelt', 'ffbelt', 'raygun',
    'blaster', 'shieldw', 'wrench', 'megaphone', 'syringe', 'wristradio',
    'nightgoggles', 'medkit', 'battery', 'camera', 'holobelt']

# ------------------------------------------------------- the beach house
#
# An issue adds its own 'X' (the front door), 'k' (the radio), 'd' (Dottie)
# and 'J' (the spare room).

HQ_THEME = dict(wall='hq_wall', door='hq_door', floor='hq_floor',
                ceil='hq_ceil', ambient=6.0, variants=[('hq_window', 0.3)])
HQ_MAP = [
    "###D##CC##M##",
    "#....#..#...#",
    "#....#..#...#",
    "###+##++##+##",
    "R...........B",
    "#.k..t...d..B",
    "##+##ooo##+##",
    "#...#ooo#...#",
    "#.J.#ooo#...X",
    "#####ooo#####",
]
HQ_LEGEND = {
    'o': dict(solid=True, wall='hq_window'),
    'D': dict(solid=True, wall='hq_den', hook='den'),
    'C': dict(solid=True, wall='hq_closet', hook='closet'),
    'M': dict(solid=True, wall='hq_map', hook='briefing'),
    'R': dict(solid=True, wall='hq_board', shop='guild',
              name='The Squad Board', art='whole_squad', backdrop='hq_wall',
              greeting='Six photographs, a rota for the washing up, and a '
                       'list of who has made a new level. New levels bring '
                       'Character Points: spend them in the Danger Den, '
                       'north-west.'),
    'B': dict(solid=True, wall='hq_bunks', shop='bunks', name='The Bunks'),
    't': dict(sprite='potplant'),
}

# ---------------------------------------------------------------- music

MUSIC = {
    'title': {      # surf guitar, more or less
        'tempo': 330, 'bar': 8,
        'chords': 'Em Em Am Em  C B Em B',
        'lead': ('square', 0.25, 0.06),
        'melody': """
            E4 E4 G4 A4 B4 - A4 G4   | B4 - E5 - D5 B4 A4 G4  |
            A4 A4 C5 D5 E5 - D5 C5   | B4 - - - G4 - - -      |
            C5 - G4 - C5 D5 E5 -     | D#5 - B4 - F#4 - A4 -  |
            G4 - B4 A4 G4 - F#4 -    | B4 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.22, 'R2 . R2 R2 F2 . R2 .'),
                   ('square', 0.125, 0.025, '. T4 F4 . . T4 F4 .')],
        'drums': 'k h s k k h s h',
    },
    'hq': {         # a lazy afternoon
        'tempo': 200, 'bar': 8,
        'chords': 'F Dm Gm C  F Dm Bb C',
        'lead': ('triangle', 0.5, 0.09),
        'melody': """
            A4 - C5 - - - A4 -    | F4 - - - D4 - F4 -    |
            G4 - Bb4 - - - D5 -   | C5 - - - - - . .      |
            A4 - C5 - F5 - E5 -   | D5 - - - A4 - - -     |
            Bb4 - D5 - C5 - Bb4 - | G4 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.18, 'R2 - - F2 - - R2 -'),
                   ('square', 0.125, 0.02, '. . T4 . . T4 . .')],
        'drums': 'k . h . s . h h',
    },
    'city': {       # the theme tune of a programme about speedboats
        'tempo': 250, 'bar': 8,
        'chords': 'Am F G Am  Am F G E',
        'lead': ('square', 0.25, 0.055),
        'melody': """
            A4 - . C5 . E5 - -    | F5 - E5 - C5 - - -    |
            D5 - . B4 . G4 - -    | A4 - - - - - . .      |
            A4 - . C5 . E5 - -    | A5 - G5 - F5 - E5 -   |
            D5 - . E5 . D5 - B4   | G#4 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.22, 'R2 R2 R3 R2 R2 R3 R2 R3'),
                   ('square', 0.125, 0.02, 'T4 . . T4 . . F4 .')],
        'drums': 'k . s . k k s .',
    },
    'lab': {        # tiptoe
        'tempo': 210, 'bar': 8,
        'chords': 'Em Em C B  Em Am B Em',
        'lead': ('square', 0.125, 0.05),
        'melody': """
            E4 . G4 . A#4 - B4 -  | . . E4 . G4 - F#4 -   |
            C4 . E4 . G4 - A4 -   | F#4 - - - . . . .     |
            E4 . G4 . B4 - E5 -   | C5 . A4 . E4 - - -    |
            D#4 . F#4 . A4 - C5 - | B4 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.2, 'R2 . . R2 . . F2 .')],
        'drums': 'k . h . h . s h',
    },
    'palms': {      # bossa nova for a hotel lobby
        'tempo': 230, 'bar': 8,
        'chords': 'Dm G C Am  Dm G C A',
        'lead': ('triangle', 0.5, 0.09),
        'melody': """
            F4 - A4 - - C5 - -    | B4 - - A4 - - G4 -    |
            E4 - G4 - - B4 - -    | A4 - - - - - . .      |
            F4 - A4 - - D5 - -    | C5 - - B4 - - A4 -    |
            G4 - - E4 - - - -     | C#5 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.18, 'R2 - - F2 F2 - - R2'),
                   ('square', 0.125, 0.02, 'T4 . F4 . . T4 . F4')],
        'drums': 'h . h s . h s .',
    },
    'gator': {      # something with a lot of teeth and a banjo
        'tempo': 270, 'bar': 8,
        'chords': 'Gm Gm Cm Gm  Eb D Gm D',
        'lead': ('square', 0.125, 0.06),
        'melody': """
            G4 D4 G4 Bb4 D5 - Bb4 - | G4 - F4 - D4 - - -    |
            C5 G4 C5 Eb5 G5 - Eb5 - | D5 - Bb4 - G4 - - -   |
            Eb5 - Bb4 - G4 - Bb4 -  | A4 - F#4 - D4 - F#4 - |
            G4 Bb4 D5 G5 F5 - D5 -  | A4 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.2, 'R2 . F2 . R2 . F2 .')],
        'drums': 'k . s . k . s h',
    },
    'lair': {
        'tempo': 190, 'bar': 8,
        'chords': 'Cm Ab G Cm  Fm Cm G G',
        'lead': ('square', 0.25, 0.05),
        'melody': """
            C4 - - Eb4 G4 - - -   | Ab4 - - G4 Eb4 - - -  |
            B3 - - D4 G4 - F4 -   | Eb4 - - - C4 - - -    |
            F4 - - Ab4 C5 - - -   | G4 - - Eb4 C4 - - -   |
            D4 - F4 - Ab4 - B4 -  | G4 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.22, 'R2 R2 . R2 . R2 R2 .'),
                   ('square', 0.125, 0.02, '. . T4 . . . F4 .')],
        'drums': 'k . k . s . . .',
    },
    'combat': {     # go-go boots
        'tempo': 340, 'bar': 8,
        'chords': 'A A D A  E D A E',
        'lead': ('square', 0.25, 0.06),
        'melody': """
            A4 - C#5 A4 E5 - C#5 -  | A4 C#5 E5 A5 G5 - E5 - |
            D5 - F#5 D5 A5 - F#5 -  | E5 - C#5 - A4 - - -    |
            E5 - G#5 E5 B5 - G#5 -  | A5 - F#5 - D5 - F#5 -  |
            E5 C#5 A4 C#5 E5 - A5 - | G#5 - - - E5 - - -""",
        'voices': [('triangle', 0.5, 0.22, 'R2 R3 R2 R3 R2 R3 F2 F3'),
                   ('square', 0.125, 0.025, 'T4 . F4 . T4 . F4 .')],
        'drums': 'k h s h k k s s',
    },
    'victory': {
        'tempo': 260, 'bar': 8, 'loop': False,
        'chords': 'C F G C',
        'lead': ('square', 0.25, 0.07),
        'melody': """
            G4 - C5 - E5 - G5 -   | A5 - F5 - C5 - A5 -   |
            B5 - - G5 - - D6 -    | C6 - - - - - . .""",
        'voices': [('triangle', 0.5, 0.22, 'R2 - R2 - R2 - R2 -'),
                   ('square', 0.25, 0.03, 'T4 - F4 - T4 - F4 -')],
        'drums': 'k . s . k k s .',
    },
}

VIEW_HQ = picture_view('dottie_face', texture='hq_window')


_saved = {}


def saved_party(g):
    """The party in the saved game, for the title screen."""
    try:
        key = (g.save_path, os.stat(g.save_path).st_mtime_ns)
        if key not in _saved:
            with open(g.save_path) as f:
                party = [Character.from_dict(c)
                         for c in json.load(f)['party']]
            _saved.clear()
            _saved[key] = party
        return _saved[key]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def squad_art(g, name):
    """The group picture, with everyone as they're dressed now."""
    if name == 'sun_title':
        party = saved_party(g)
    elif name == 'whole_squad' and g.st:
        party = g.party
    else:
        return None
    return A.squad_picture(party, name == 'sun_title') if party else None


def reward(g, xp, text, fame=0):
    """Experience for something other than hitting people."""
    g.award_xp(xp)
    if fame:
        g.set_flag('squad_fame', (g.flag('squad_fame') or 0) + fame)
    g.sound.play('level')
    each = xp // max(1, len(g.living()))
    return '%s\n\n(%d experience each%s.)' % (
        text, each, ', and a little more FAME' if fame else '')


def closet(g, sq, nxt):
    g.push(WardrobeMode(0, title='The costume room', then=nxt))


def den(g, sq, nxt):
    """The Danger Den: spending Character Points."""
    def pick(i):
        c = g.party[i]
        back = (lambda: den(g, sq, nxt))
        g.push(BuildMode(c, lambda: (g.save(), back()), back))
    g.ask('The Danger Den',
          [('%s\t%d CP' % (c.name, R.budget(c) - R.cost(c)), i)
           for i, c in enumerate(g.party)], pick,
          'The old racquetball court, with lasers. A heroine can practise '
          'here until something gives: usually a wall. Who trains?',
          on_cancel=nxt, view=picture_view('whole_squad', texture='hq_den'))


def bunks(g, sq):
    view = picture_view('dottie_face', texture='hq_bunks')

    def pick(v):
        if not v:
            return
        lines = []
        for c in g.party:
            if c.status == 'dead':
                continue
            c.status = 'ok'
            c.sp = c.maxsp
            c.hp = min(c.maxhp, c.hp + max(8, c.maxhp // 2))
            c.extra.pop('aided', None)
            c.extra.pop('stiff', None)
            note = R.blunder(g, c)
            if note:
                lines.append(note)
        g.set_flag('rested', (g.flag('rested') or 0) + 1)
        g.save()
        g.sound.play('heal')
        text = 'Morning, gulls, and pancakes. Power Points are back, ' \
               'bruises are fading, and the game is saved.'
        down = [c.name for c in g.party if c.status == 'dead']
        if down:
            text += '\n\n%s should be in a hospital, not a bunk.' % \
                ' and '.join(down)
        # Dottie is handy with a needle, and a soldering iron
        jobs = sorted(R.all_torn(g), key=lambda j: -R.mend_price(j[2]))
        done = [ITEMS[iid]['torn'] for _, _, iid in jobs[:2]]
        for job in jobs[:2]:
            R.mend(g, job)
        if done:
            lines.append('Dottie sat up with her sewing box. The %s %s as '
                         'good as new.%s' % (
                             ' and the '.join(ITEMS[i]['name'] for i in done),
                             'is' if len(done) == 1 else 'are',
                             ' There is more in the basket.'
                             if len(jobs) > 2 else ''))
        for l in lines:
            g.say(l, INK_HI)
        g.save()
        g.tell('\n\n'.join([text] + lines), view=view, title='Good Morning!')
    n = sum(c.bp for c in g.party)
    g.ask('The Bunks', [('Sleep until morning', True), ('Not yet', False)],
          pick, 'Three bunk beds and one blanket worth fighting for.' +
          ('\n\nBetween you there are %d Blunder Points owing. They tend to '
           'come due in the night.' % n if n else ''),
          on_cancel=lambda: None, view=view)
    return True


def boutique(g, sq):
    """A shop for clothes: a changing room with the stock in it."""
    view = picture_view(sq['art'], texture=sq['backdrop'])

    def back():
        boutique(g, sq)

    def sell():
        seen = sorted(set(g.st.wardrobe), key=lambda i: ITEMS[i]['name'])

        def sold(iid):
            g.st.wardrobe.remove(iid)
            g.st.gold += ITEMS[iid]['price'] // 2
            g.sound.play('coin')
            sell()
        if not seen:
            g.tell('Nothing is hanging up at home to sell.', back, view=view)
            return
        g.ask('Sell what?', [('%s\t%d' % (ITEMS[i]['name'],
                                         ITEMS[i]['price'] // 2), i)
                             for i in seen], sold, 'Only what nobody has '
              'on.', on_cancel=back, view=view)

    jobs = R.all_torn(g)
    bill = sum(R.mend_price(iid) for _, _, iid in jobs)

    def mend():
        # the cheap jobs first, as far as the money goes
        done = []
        for job in sorted(jobs, key=lambda j: (j[0] is None,
                                               R.mend_price(j[2]))):
            price = R.mend_price(job[2])
            if price <= g.st.gold:
                g.st.gold -= price
                done.append(R.mend(g, job))
        g.sound.play('coin')
        left = len(jobs) - len(done)
        g.tell('Good as new: %s.%s' % (
            ', '.join(done), '\n\nThe rest will have to wait until you '
            'can pay for it.' if left else ''), back, view=view,
            title='Mending')

    def pick(v):
        if v == 'mend':
            mend()
        elif v == 'try':
            g.push(WardrobeMode(0, stock=sq['stock'], title=sq['name'],
                                then=back))
        elif v == 'sell':
            sell()
    g.sound.play('door')
    g.ask(sq['name'], [('Try things on', 'try'), ('Sell old things', 'sell'),
                       ('Mend everything torn\t%d' % bill, 'mend',
                        not sq.get('empty') and
                        any(R.mend_price(j[2]) <= g.st.gold for j in jobs)),
                       ('Leave', 'no')], pick, sq['greeting'] +
          '\n\nYou have %d dollars.' % g.st.gold, on_cancel=lambda: None,
          view=view, place=sq['name'])
    return True


def interview(g, sq, stages, opener, ready, dull):
    """The newspaper: an interview for each thing worth one."""
    view = picture_view(sq['art'], texture=sq['backdrop'])
    news = [s for s in stages if g.flag(s) and not g.flag('news:' + s)]

    def pick(v):
        if not v:
            return
        g.set_flag('news:' + news[0])
        c = max(g.party, key=lambda c: c.per + R.style(c)[0] * 3)
        good = g.rng.randint(1, 20) + R.style(c)[0] >= 8
        pay = 120 if good else 60
        g.st.gold += pay
        g.set_flag('squad_fame', (g.flag('squad_fame') or 0) +
                   (2 if good else 1))
        g.sound.play('coin')
        g.tell('%s does the talking. %s\n\nThe Courier pays %d dollars, and '
               'the Squad is %s.' % (
                   c.name, 'It makes the front page, with a picture, in '
                   'colour.' if good else 'It makes page nine, beside the '
                   'tide tables. "FRANKLY RATHER DULL," says the letters '
                   'page.', pay, 'a good deal more famous' if good else
                   'slightly more famous'), view=view, title=sq['name'])
    g.ask(sq['name'], [('Give an interview', True, bool(news)),
                       ('Leave', False)], pick,
          opener + (ready if news else dull) + '\n\nFame helps with the '
          'Whip.', on_cancel=lambda: None, view=view, place=sq['name'])


def slip_by(g, sq, nxt, fooled, title, how, passed, spotted):
    """Some guards (sq['gang'], with sq['look'] to say what's seen), who
    are no trouble to a party that has fooled them."""
    flag = g.sqkey(what=':won')
    if g.flag(flag):
        nxt()
        return

    def won():
        g.set_flag(flag)
        nxt()

    def fight():
        g.start_combat(list(sq['gang']), on_win=won, fled_back=True)
    if not fooled:
        g.tell(sq['look'] + '\n\n' + spotted, fight)
        return

    def leave_be():
        g.set_flag(flag)
        n = sum(rules.MONSTERS[k]['xp'] * m for k, m in sq['gang'])
        g.tell(reward(g, n, passed), nxt)
    g.ask(title, [(how, True), ('Start something', False)],
          lambda v: leave_be() if v else fight(), sq['look'],
          on_cancel=leave_be)


def disguised(g):
    return all(R.civvies(c) for c in g.able())


# --------------------------------------------- powers outside a fight

FIELD = ('heal', 'aid', 'xray', 'read', 'phase', 'places')


def field_powers(g):
    """Who can use what, here and now."""
    out = []
    for i, c in enumerate(g.party):
        if not c.able:
            continue
        for p in FIELD:
            if not lv(c, p) or (p == 'aid' and c.extra.get('aided')):
                continue
            out.append((i, p, {'heal': 1 if lv(c, 'heal') >= 3 else 2,
                               'aid': 0, 'xray': 5, 'read': 2, 'phase': 20,
                               'places': 30}[p]))
    return out


def cast_menu(g):
    opts = [('%s: %s\t%d' % (g.party[i].name, R.P[p]['name'], pp), (i, p, pp),
             g.party[i].sp >= pp) for i, p, pp in field_powers(g)]
    if not opts:
        g.say(w('none_cast'))
        return
    g.ask(w('who_casts'), opts, lambda v: use_power(g, *v),
          on_cancel=lambda: None)


def use_power(g, i, p, pp):
    c = g.party[i]
    if p == 'heal':
        def heal(j):
            t = g.party[j]
            if t.status in ('dead', 'stoned'):
                if lv(c, 'heal') < 2 or t.status == 'stoned':
                    g.say('%s is past what %s can do.' % (t.name, c.name))
                    return
                t.status, t.hp = 'ok', 0
            n = min(t.maxhp - t.hp, c.sp // pp)
            if n <= 0:
                g.say('%s needs no healing.' % t.name)
                return
            t.hp += n
            if t.status in ('asleep', 'poisoned'):
                t.status = 'ok'
            c.sp -= n * pp
            g.sound.play('heal')
            g.flash('#70ff90', 0.3)
            g.say('%s heals %s of %d HTK.' % (c.name, 'herself' if t is c
                                              else t.name, n))
            cast_menu(g)
        g.ask('Heal whom?', [('%s\t%d/%d' % (t.name, t.hp, t.maxhp), j,
                              t.hp < t.maxhp)
                             for j, t in enumerate(g.party)] +
              [('Nobody', None)],
              lambda j: heal(j) if j is not None else None,
              on_cancel=lambda: None, roster_sel=i)
        return
    if p == 'aid':
        c.extra['aided'] = True
        extra = sum(it.get('aid', 0) for it in R.worn(c))
        for t in g.party:
            if t.alive:
                t.hp = min(t.maxhp, t.hp + roll('%dd6' % (2 + extra), g.rng))
                if t.status == 'poisoned':
                    t.status = 'ok'
        g.sound.play('heal')
        g.say('%s goes round with the iodine. (Again after the next fight.)'
              % c.name)
        return
    if p == 'read':
        sq = g.active(g.level.sq(*g.ahead(1)))
        who = sq.get('talk') or sq
        mind = who.get('mind')
        if not mind:
            g.say('There is nobody in front of you to read.')
            return
        c.sp -= pp
        g.sound.play('spell')
        g.flash('#d070ff', 0.3)
        g.tell('%s listens, politely, to what is not being said.\n\n"%s"'
               % (c.name, mind), title=who.get('name', ''),
               view=scene_with(who.get('art', 'unknown')))
        return
    if p == 'phase':
        phase(g, c, pp)
        return
    c.sp -= pp
    g.sound.play('magic')
    if p == 'xray':
        g.flash('#80e0ff', 0.3)
        g.locate_quietly = True
        st, L = g.st, g.level
        seen = st.seen.setdefault(st.level, set())
        for y in range(st.y - 5, st.y + 6):
            for x in range(st.x - 5, st.x + 6):
                if 0 <= x < L.w and 0 <= y < L.h:
                    seen.add(y * L.w + x)
                    if L.sq(x, y).get('secret'):
                        g.set_flag(g.sqkey(x, y, ':found'))
        g.say('%s looks through the walls. The rooms nearby are on your map.'
              % c.name)
    elif p == 'places':
        g.flash('#ffffff', 0.4)
        g.say('The world turns inside out, and smells of pancakes.')
        g.change_level(*g.d.START)


def phase(g, c, pp):
    """The whole party through a wall, if there's another side."""
    L = g.level
    x, y = g.ahead(1)
    bx, by = g.ahead(2)
    sq = L.sq(x, y)
    if not sq.get('solid') or L.outdoor or sq.get('nopick') or \
            sq.get('goto') or sq.get('hook') or \
            not (0 < x < L.w - 1 and 0 < y < L.h - 1) or \
            L.sq(bx, by).get('solid') or L.sq(bx, by).get('block'):
        g.say('There is no way through there.')
        return
    c.sp -= pp
    g.sound.play('spell')
    g.say('Holding hands, the Squad walks through the wall.')
    g.move_to(bx, by, quiet=True)


def locked_door(g, x, y, sq, d):
    """A lock: the key, a light touch, or Columbia."""
    key = sq.get('key', '')
    if key and g.has_item(key):
        g.set_flag(g.sqkey(x, y, ':open'))
        g.say('You open it with the %s.' % g.item_name(key))
        g.pass_through(x, y, d)
        return True
    text = sq.get('locked_msg', 'The door is locked.')
    if sq.get('nopick'):
        g.sound.play('bump')
        g.tell(text)
        return True
    opts = []
    sneak = max((c for c in g.able() if lv(c, 'alarms')),
                key=lambda c: c.dx + c.level * 4, default=None)
    strong = max(g.able(), key=lambda c: c.st, default=None)
    if sneak:
        opts.append(('%s works on the lock' % sneak.name, 'pick'))
    if strong:
        opts.append(('%s opens it, the other way' % strong.name, 'force'))
    opts.append(('Leave it', 'leave'))

    def opened():
        g.set_flag(g.sqkey(x, y, ':open'))
        g.pass_through(x, y, d)

    def alarm(say):
        g.say(say)
        gang = sq.get('alarm')
        if gang and not g.flag(g.sqkey(x, y, ':alarm')):
            g.set_flag(g.sqkey(x, y, ':alarm'))
            g.sound.play('trap')
            g.tell(say + '\n\nAn alarm goes off, and company comes.',
                   lambda: g.start_combat(list(gang)))
            return True
        return False

    def pick(v):
        if v == 'pick':
            if g.rng.randint(1, 100) <= 45 + sneak.dx + sneak.level * 5:
                g.say('%s has it open in a moment, and the alarm never '
                      'knows.' % sneak.name)
                opened()
            else:
                alarm('"Ah," says %s.' % sneak.name)
        elif v == 'force':
            if strong.st >= 31:
                g.set_flag(g.sqkey(x, y, ':open'))
                if not alarm('%s hands you the door.' % strong.name):
                    g.pass_through(x, y, d)
            else:
                g.say('%s bruises a shoulder on it.' % strong.name)
                g.sound.play('bump')
    g.ask('A Locked Door', opts, pick, text, on_cancel=lambda: None)
    return True


def search(g):
    L = g.level
    sure = any(lv(c, 'sleuth') or lv(c, 'xray') for c in g.able())
    found = False
    for rel in (0, 1, 3):
        x, y = g.ahead(1, rel)
        if L.sq(x, y).get('secret') and \
                not g.flag(g.sqkey(x, y, ':found')) and \
                (sure or g.rng.randint(1, 100) <= 45):
            g.set_flag(g.sqkey(x, y, ':found'))
            found = True
    if found:
        g.sound.play('magic')
        g.say('A hidden door!', INK_HI)
    else:
        g.say('You look behind everything, and find dust.')


def step(g):
    """Catching their breath: Power Points come back on the move."""
    for c in g.party:
        if not c.alive:
            continue
        c.sp = min(c.maxsp, c.sp + max(1, c.maxsp // 80))
        if lv(c, 'regen') and g.st.steps % 2 == 0:
            c.hp = min(c.maxhp, c.hp + lv(c, 'regen'))
        c.extra['sight'] = 4.5 if lv(c, 'dark') else 0


def use_item(g, ci, pi):
    """The things the engine doesn't know how to use."""
    c = g.party[ci]
    it = ITEMS[c.pack[pi]]
    if it.get('use') not in ('points', 'salts', 'evergreen', 'heal', 'mend',
                             'thaw'):
        return False
    if not c.able:
        g.say('%s is in no state to.' % c.name)
        return True
    iid = c.pack[pi]
    if it['use'] == 'mend':
        torn = [(j, t) for j, t in enumerate(g.party) if R.torn_by(t)]
        if not torn:
            g.say('Nobody has so much as a loose button.')
            return True

        def sew(j):
            if iid in c.pack:
                c.pack.remove(iid)
                t = g.party[j]
                g.sound.play('heal')
                g.say("%s mends %s's %s." % (
                    c.name, t.name, ', '.join(R.mend_worn(t, s)
                                              for s in R.torn_by(t))))
        g.ask('Mend whose things?',
              [('%s\t%d torn' % (t.name, len(R.torn_by(t))), j)
               for j, t in torn], sew, on_cancel=lambda: None)
        return True

    def on(j):
        if iid in c.pack:
            g.sound.play('heal')
            g.say(use_on(g, c, g.party[j], iid))
    if it['use'] in ('heal', 'salts', 'thaw'):
        g.ask('Use the %s on whom?' % it['name'],
              [('%s\t%d/%d' % (t.name, t.hp, t.maxhp), j)
               for j, t in enumerate(g.party)], on, on_cancel=lambda: None)
    else:
        on(ci)
    return True


def wipe(g):
    """Everyone down: they wake up in Mercy General."""
    lost = g.st.gold // 4
    g.st.gold -= lost
    for c in g.party:
        c.status = 'ok'
        c.hp = max(1, c.maxhp // 2)
        c.sp = c.maxsp
    g.change_level('city', 15, 8, 2)
    g.tell('You wake in a row of beds at MERCY GENERAL. "Six of you," says '
           'Dr. Reyes. "One bus."\n\nThe bill comes to %d dollars. Whoever '
           'it was got away, this time.' % lost, title='Meanwhile...',
           view=picture_view('doctor_face', texture='lab_wall'))


def sheet(g, c):
    """A heroine's sheet."""
    score, _ = R.style(c)
    d, plus = R.punch_dice(c)
    stats = [(name, str(getattr(c, k))) for k, name in R.STATS]
    wp = R.weapon(c)
    info = [('HTK', '%d/%d' % (c.hp, c.maxhp)),
            ('Power Points', '%d/%d' % (c.sp, c.maxsp)),
            ('Punch', wp['shot'] + ' (gun)' if wp and wp.get('range') else
             R.dice(d, plus)),
            ('Off every blow', str(R.inv(c))),
            ('Hittability', str(R.hittability(c))),
            ('Style', str(score)),
            ('Fame', str(R.fame(c, g))),
            ('Blunder Points', '%d/%d' % (c.bp, R.MAX_BP))]
    left = R.budget(c) - R.cost(c)
    if left >= 10:
        info.append(('To spend', '%d CP' % left))

    def rows(skill):
        out = []
        for p in R.P:
            if R.P[p]['skill'] != skill or not lv(c, p):
                continue
            n, unit = lv(c, p), R.P[p]['unit']
            out.append((R.P[p]['name'], '%d%s' % (n, unit) if unit else
                        R.ROMAN[n] if p == 'heal' else ''))
        return out
    sections = [('Powers', rows(False)), ('Skills', rows(True))]
    return dict(stats=stats, info=info,
                sections=[s for s in sections if s[1]])

# the hooks any issue wants; each adds its own
HOOKS = {
    'art': squad_art,
    'den': den, 'closet': closet, 'shop:bunks': bunks,
    'shop:boutique': boutique, 'cast_menu': cast_menu,
    'locked_door': locked_door, 'search': search, 'step': step,
    'use_item': use_item, 'wipe': wipe, 'sheet': sheet, 'create': create,
    'roster_ac': lambda c: str(R.inv(c)),
}
