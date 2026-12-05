"""The Vale of Amberlea: what both pony games, The Songbell and The Grey
Hush, share: the things a pony can carry, what each Destiny Mark starts
with, and the tunes.  A game copies these into the engine's tables and
adds its own."""

# Tools held in the hoof make a talent's die one step better ('upgrade');
# barding and hats keep off a stamina point or two in a scuffle ('guard').

ITEMS = {
    # tools of a pony's trade
    'lute':        dict(name='Lute', kind='tool', upgrade='flair:music',
                        price=30, text='Music one step better.'),
    'whisk':       dict(name='Silver Whisk', kind='tool',
                        upgrade='flair:baking', price=20,
                        text='Baking one step better.'),
    'jesterbells': dict(name='Jingle Bells', kind='tool',
                        upgrade='flair:comedy', price=15,
                        text='Comedy one step better.'),
    'sewingkit':   dict(name='Sewing Kit', kind='tool',
                        upgrade='flair:fashion', price=20,
                        text='Fashion one step better.'),
    'fieldguide':  dict(name='Field Guide', kind='tool',
                        upgrade='knowledge:nature', price=25,
                        text='Nature Lore one step better.'),
    'almanac':     dict(name='Old Almanac', kind='tool',
                        upgrade='knowledge:history', price=25,
                        text='History one step better.'),
    'runebook':    dict(name='Book of Runes', kind='tool',
                        upgrade='knowledge:magic', price=35,
                        text='Magic Lore one step better.'),
    'medbag':      dict(name='Doctor\'s Bag', kind='tool',
                        upgrade='healing', price=30,
                        text='Healing Touch one step better.'),
    'birdwhistle': dict(name='Bird Whistle', kind='tool',
                        upgrade='animals', price=20,
                        text='Speak with Animals one step better.'),
    'pitons':      dict(name='Climbing Pitons', kind='tool',
                        upgrade='skill:climbing', price=25,
                        text='Climbing one step better.'),
    'horseshoes':  dict(name='Iron Horseshoes', kind='tool',
                        upgrade='skill:bucking', price=30,
                        text='Bucking one step better.'),
    'wand':        dict(name='Crystal Horn-Ring', kind='tool',
                        upgrade='telekinesis', price=40,
                        text='Telekinesis one step better.'),
    # barding and hats
    'padded':      dict(name='Padded Barding', kind='armor', guard=1,
                        price=25,
                        text='Keeps off a stamina point in a scuffle.'),
    'quilted':     dict(name='Quilted Coat', kind='armor', guard=2,
                        price=70,
                        text='Keeps off two stamina points in a scuffle, '
                             'and it is ever so warm.'),
    'helmet':      dict(name='Riding Helmet', kind='helm', guard=1,
                        price=20,
                        text='Keeps off a stamina point in a scuffle.'),
    'woolhat':     dict(name='Woolly Hat', kind='helm', price=6,
                        text='A bobble hat. It does nothing at all, but '
                             'it looks lovely.'),
    'spectacles':  dict(name='Spectacles', kind='ring', price=25,
                        text='For a pony who needs glasses: no more '
                             'squinting.'),
    'clover':      dict(name='Four-Leaf Clover', kind='ring', price=0,
                        text='Lucky! Found, never bought.'),
    # snacks and supplies
    'apple':       dict(name='Apple', kind='potion', use='heal',
                        amount='1d4', price=2, verb='munches',
                        text='A crunchy apple: 1d4 stamina (Enter).'),
    'honeycake':   dict(name='Honey Cake', kind='potion', use='heal',
                        amount='1d6+1', price=5, verb='eats',
                        text='Sticky and sweet: 1d6+1 stamina (Enter). '
                             'Some creatures love them.'),
    'picnic':      dict(name='Picnic Basket', kind='potion', use='heal',
                        amount='2d4+3', price=10, verb='unpacks',
                        text='Sandwiches and lemonade: 2d4+3 stamina '
                             '(Enter).'),
    'ponybalm':    dict(name='Ponybalm', kind='potion', use='cure',
                        price=6, verb='dabs on',
                        text='Soothes sniffles and dizziness (Enter). '
                             'Carrying it keeps hay fever away.'),
    'lantern':     dict(name='Lantern', kind='torch', use='light',
                        light=3.5, turns=180, price=4, verb='lights',
                        text='Light in the dark (Enter).'),
    # gifts
    'ribbon':      dict(name='Silk Ribbon', kind='misc', price=4,
                        text='A long red ribbon. Birds adore them.'),
    'button':      dict(name='Brass Button', kind='misc', price=2,
                        text='A bright brass button. Shiny!'),
    'gem':         dict(name='Glittering Gem', kind='misc', price=30,
                        text='A gem that catches the light. Anything '
                             'that loves shiny things would love this.'),
    'musicbox':    dict(name='Music Box', kind='misc', price=0,
                        text='Granny Fern\'s music box. Wind it and it '
                             'plays the old Thistledown lullaby.'),
}
LOOT = ['apple', 'apple', 'honeycake', 'lantern', 'button',
                 'ribbon']

KITS = {
    'Musician': ['lute'], 'Baker': ['whisk'], 'Clown': ['jesterbells'],
    'Designer': ['sewingkit'], 'Naturalist': ['fieldguide'],
    'Scholar': ['almanac'], 'Spellsmith': ['runebook'],
    'Healer': ['medbag'], 'Animal Friend': ['birdwhistle'],
    'Climber': ['pitons'], 'Bucker': ['horseshoes'],
    'Earth Pony': ['padded'], 'Unicorn': ['padded'], 'Pegasus': ['padded'],
}

MUSIC = {
    'title': {
        'tempo': 96, 'bar': 6,
        'chords': 'D D G A  D Bm G A',
        'lead': ('triangle', 0.5, 0.1),
        'melody': """
            F#4 - - A4 - -    | D5 - - - C#5 B4   |
            B4 - - G4 - -     | A4 - - - - -      |
            F#4 - - A4 - -    | B4 - - D5 - B4    |
            A4 - - G4 - E4    | D4 - - - . .""",
        'voices': [('triangle', 0.5, 0.18, 'R2 - - F2 - -'),
                   ('square', 0.125, 0.02, '. T3 F3 . T3 F3')],
        'drums': '. . . . . .',
    },
    'town': {
        'tempo': 132, 'bar': 8,
        'chords': 'C F G C  Am F G C',
        'lead': ('square', 0.25, 0.05),
        'melody': """
            E4 - G4 - C5 - G4 -   | A4 - F4 - A4 - C5 -   |
            B4 - G4 - D5 - B4 -   | C5 - - - G4 - - -     |
            A4 - C5 - E5 - C5 -   | F4 - A4 - C5 - A4 -   |
            G4 - B4 - D5 - F5 -   | E5 - C5 - - - . .""",
        'voices': [('triangle', 0.5, 0.2, 'R2 - F2 - R2 - F2 -'),
                   ('square', 0.125, 0.02, '. T3 . F3 . T3 . F3')],
        'drums': 'k . h . s . h .',
    },
    'wood': {
        'tempo': 108, 'bar': 6,
        'chords': 'G G Em Em  C D G G',
        'lead': ('triangle', 0.5, 0.1),
        'melody': """
            D4 - G4 - B4 -    | D5 - - B4 - -     |
            E4 - G4 - B4 -    | E5 - - D5 - -     |
            C5 - - E4 - G4    | A4 - - F#4 - D4   |
            G4 - - B4 - -     | G4 - - - . .""",
        'voices': [('triangle', 0.5, 0.18, 'R2 - - F2 - -'),
                   ('square', 0.125, 0.015, '. . T3 . . F3')],
        'drums': 'k . . h . .',
    },
    'mine': {
        'tempo': 100, 'bar': 8,
        'chords': 'Am Am Dm Dm  E E Am Am',
        'lead': ('triangle', 0.5, 0.09),
        'melody': """
            A3 - C4 - E4 - C4 -   | A3 - - - E4 - - -     |
            D4 - F4 - A4 - F4 -   | D4 - - - . . . .      |
            E4 - G#4 - B4 - G#4 - | E4 - - - D4 - C4 -    |
            B3 - - - C4 - - -     | A3 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.2, 'R2 - - - F2 - - -'),
                   ('square', 0.125, 0.015, '. . . T3 . . . .')],
        'drums': 'k . . . h . . .',
    },
    'peak': {
        'tempo': 88, 'bar': 6,
        'chords': 'Em Em C C  Am Am B B',
        'lead': ('triangle', 0.5, 0.1),
        'melody': """
            B4 - - - E5 -     | D5 - B4 - - -     |
            C5 - - - G4 -     | E4 - - - - -      |
            A4 - - - C5 -     | E5 - - D5 C5 -    |
            B4 - - D#5 - -    | B4 - - - . .""",
        'voices': [('triangle', 0.5, 0.18, 'R2 - - - - -'),
                   ('square', 0.125, 0.012, '. . F3 . . T3')],
        'drums': '. . . . . .',
    },
    'combat': {
        'tempo': 168, 'bar': 8,
        'chords': 'F F C C  Dm Dm G C',
        'lead': ('square', 0.25, 0.05),
        'melody': """
            A4 - C5 - A4 - F4 -   | A4 - - - C5 - - -     |
            G4 - E4 - G4 - C5 -   | E5 - - - D5 - C5 -    |
            D5 - F4 - A4 - D5 -   | C5 - A4 - F4 - - -    |
            G4 - B4 - D5 - B4 -   | C5 - - - . . . .""",
        'voices': [('triangle', 0.5, 0.2, 'R2 - F2 - R2 - F2 -'),
                   ('square', 0.125, 0.02, 'T3 . F3 . T3 . F3 .')],
        'drums': 'k . h . s . h .',
    },
    'victory': {
        'tempo': 120, 'bar': 8,
        'chords': 'C F C G  C F G C',
        'lead': ('triangle', 0.5, 0.12),
        'melody': """
            C5 - - - E5 - G5 -    | A5 - - - G5 - F5 -    |
            E5 - - - C5 - E5 -    | D5 - - - - - - -      |
            C5 - - - E5 - G5 -    | A5 - - - C6 - A5 -    |
            G5 - - - D5 - B4 -    | C5 - - - - - . .""",
        'voices': [('triangle', 0.5, 0.2, 'R2 - - - F2 - - -'),
                   ('square', 0.125, 0.02, '. T3 . F3 . T3 . F3')],
        'drums': 'k . . . s . . .',
    },
}
