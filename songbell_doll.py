"""The ponies' paper dolls, for The Songbell and The Grey Hush.

A pony stands side on, nose to the left, so the picture says what they
are at a glance: an earth pony has shaggy fetlocks, a unicorn a horn and
a pegasus wings.  The Destiny Mark is on the haunch, where nothing a pony
can wear covers it, and again, larger, in a plaque underneath.  Barding,
hats and trinkets are worn; a tool is held in a raised hoof (a unicorn's
floats in magic), unless it's the sort of tool that goes on: horseshoes,
the horn-ring, a cloak, a belt, bells, a monocle.

A pony's colours are in c.look (coat, mane, eyes, do), if it has any.
The village's six have theirs in LOOKS, and any other pony gets colours
from its name, so it always looks the same and nothing need be saved.

figure(g, s, c, x, y, w, h) is the engine's 'figure' hook.
"""

import math
import zlib

from blobber import font
from blobber.gfx import Image, mix, rgb
from blobber.paint import Painter
from songbell_art import mats

PW, PH = 124, 138               # the pony's picture
PLAQUE = 54                     # the height of the plaque under it
MX, MY = 92, 85                 # the middle of the mark
HX, HY = 19, 91                 # what's held is drawn round here
GROUND = 130

OUTLINE = rgb('#2a1e2e')

# ------------------------------------------------------- how they look

DOS = ('long', 'curly', 'short', 'braid')

LOOKS = {
    ('Bramble', 'Bucker'): ('mocha', 'manered', 'eyeamber', 'short'),
    ('Juniper', 'Animal Friend'): ('mint', 'manepurple', 'eyeviolet',
                                   'braid'),
    ('Marigold', 'Baker'): ('butter', 'manered', 'eyemint', 'curly'),
    ('Sterling', 'Spellsmith'): ('slate', 'maneteal', 'eyeblue', 'short'),
    ('Pennywhistle', 'Musician'): ('sky', 'manepink', 'eyeviolet', 'curly'),
    ('Fennel', 'Healer'): ('cream', 'manegreen', 'eyemint', 'long'),
}
# coats, each with the manes that show up against it
COATS = [
    ('rose', ('manepurple', 'maneteal', 'manewhite', 'manebrown')),
    ('butter', ('manered', 'manepink', 'maneteal', 'manebrown')),
    ('sky', ('manepink', 'manegold', 'manewhite', 'manepurple')),
    ('mint', ('manepurple', 'manered', 'manebrown', 'manepink')),
    ('lilac', ('manegold', 'maneteal', 'manewhite', 'manepurple')),
    ('peach', ('manebrown', 'maneteal', 'manepurple', 'manegreen')),
    ('cream', ('manered', 'manepink', 'manegreen', 'manebrown')),
    ('mocha', ('manegold', 'manewhite', 'maneteal', 'manepink')),
    ('slate', ('manepink', 'manegold', 'manered', 'manewhite')),
]
EYES = ('eyeblue', 'eyeviolet', 'eyeamber', 'eyemint')


def look_of(c):
    """(coat, mane, eyes, do) of a pony."""
    look = LOOKS.get((c.name, c.cls))
    if look is None:
        n = zlib.crc32(('%s/%s/%s' % (c.name, c.race, c.cls)).encode())
        coat, manes = COATS[n % len(COATS)]
        n //= len(COATS)
        mane = manes[n % len(manes)]
        n //= len(manes)
        look = (coat, mane, EYES[n % 4], DOS[n // 4 % 4])
    own = getattr(c, 'look', None) or {}
    return tuple(own.get(k, v) for k, v in
                 zip(('coat', 'mane', 'eyes', 'do'), look))


# --------------------------------------------------- the Destiny Marks

INKS = {'R': '#d83048', 'r': '#8a1830', 'P': '#ff8ab8', 'O': '#f08030',
        'Y': '#ffdc50', 'y': '#c8901c', 'G': '#50b848', 'g': '#24702c',
        'B': '#4088e8', 'b': '#24408c', 'C': '#90e4f8', 'V': '#a060e0',
        'v': '#5c2c98', 'W': '#ffffff', 'w': '#c4c8d4', 'K': '#2a2030',
        'k': '#7c7c8c', 'N': '#9a6434', 'n': '#5c3818', 'T': '#e8c890'}

MARK_ART = {
    'Healer': """
        ...RRR..RRR...
        ..RPPRRRRRRR..
        ..RPRRRRRRRR..
        ..RRRRRRRRRR..
        ..RRRRRRRRRR..
        G..RRRRRRRR..G
        GG..RRRRRR..GG
        GGG..RRRR..GGG
        GgGG..RR..GGgG
        GGgGG....GGgGG
        .GGgGG..GGgGG.
        ..GGgGGGGgGG..
        ...GGGggGGG...
        .....GggG.....""",
    'Musician': """
        .....VVVVVVVVV
        .....VVVVVVVVV
        .....V.......V
        .....V.......V
        .....V.......V
        .....V.......V
        ...VVV.....VVV
        ..VVVV....VVVV
        ...VV..YY..VV.
        .......YYY....
        .......Y.YY...
        .......Y..Y...
        .....YYY......
        ....YYYY......
        .....YY.......""",
    'Baker': """
        .......g......
        ......gg......
        .....RRR......
        ....RRPRR.....
        ....RRRRR.....
        ...TTRRRTT....
        ..TTTTTTTTTT..
        .TRTTRRTTRRTT.
        TTRRTTRRTTRRTT
        TTTTTTTTTTTTTT
        NNNNNNNNNNNNNN
        .wWwWwWwWwWwW.
        ..wWwWwWwWwW..
        ...wwwwwwww...""",
    'Clown': """
        ....RRRYYY....
        ..RRRRRYYYYY..
        .WRRRRRYYYYYB.
        .WWRRRRYYYYBB.
        WWWWKRRYYKBBBB
        WWWWKWRYBKBBBB
        WWWWKWWBBKBBBB
        GGGGGWWBBRRRRR
        GGGGGGWBRRRRRR
        GKGGGGGRRRRRKR
        .GKKGGGRRRKKR.
        .GGGKKKKKKRRR.
        ..GGGGGRRRRR..
        ....GGGRRR....""",
    'Designer': """
        ...........ww.
        ..........wKKw
        ..........wKKw
        .........www..
        PPP.....www...
        PRPPP..www....
        PP.PPPwww.....
        ....PPwwPPP...
        .....wwwPPPPP.
        ....www...PPP.
        ...www...PPP..
        ..www...PPP...
        .ww....PPPPPP.
        ww.......PPRP.""",
    'Naturalist': """
        ....wwwww.....
        ..wwCCCCCww...
        .wwCCnnCCCww..
        .wCCnnnnCCCw..
        wCCnNnNnnCCCw.
        wCCnnnnnnCCCw.
        wCCCTTTTCWCCw.
        wCCCTTTTCCWCw.
        .wCCCTTCCCCw..
        .wwCCCCCCCww..
        ..wwCCCCCwwnn.
        ....wwwww.nnnn
        ...........nnn
        ............n.""",
    'Scholar': """
        ......O.......
        .....OYO......
        .....OYO......
        ......Y.......
        .....WWW......
        .....WwW......
        .....WwW......
        BWWW.WwW.WWWB.
        BWWWWWwWWWWWB.
        BWkkkWbWkkkWB.
        BWWWWWbWWWWWB.
        BWkkkWbWkkkWB.
        BWWWWWbWWWWWB.
        BBBWWWbWWWBBB.
        ...BBBbBBB....""",
    'Spellsmith': """
        ....VVCVVV....
        ..VVV....VVV..
        .VC...YY...CV.
        .V....YY....V.
        VV....YY....VV
        V..YYYYYYYY..V
        C...YYYYYY...C
        V....YYYY....V
        VV..YYYYYY..VV
        .V..YY..YY..V.
        .VC.Y....Y.CV.
        ..VVV....VVV..
        ....VVVCVV....""",
    'Animal Friend': """
        ....BBB.......
        ...BBBBB......
        .OOBKBBB...BB.
        ...BBBBBBBBB..
        ...BCCCBBB....
        ....CCCB......
        .....O.O......
        ....NN.NN.....
        .NN.NN.NN.NN..
        .NN.......NN..
        ....NNNNN.....
        ...NNNNNNN....
        ...NNNNNNN....
        ....NN.NN.....""",
    'Bucker': """
        Y.....Y......Y
        .Y..........Y.
        ...www..www...
        ...wkw..wkw...
        ..www....www..
        ..wkw....wkw..
        ..www....www..
        ..wkw....wkw..
        ..www....www..
        ..wwww..wwww..
        ...wkwwwwkw...
        ....wwkkww....
        .Y...wwww...Y.
        Y.....YY.....Y""",
    'Shadow': """
        ....YYYY......
        ..YYYY........
        .YYYY.........
        .YYY..........
        YYYY....kkk...
        YYYY...kk.kk..
        YYYY..kk...kk.
        YYYY..kk...kk.
        .YYY..kk...kk.
        .YYYY..k...k..
        ..YYYY......Y.
        ...YYYYYYYYY..
        .....YYYYY....""",
    'Climber': """
        ......WW......
        .....WWWW.....
        .....WWWW.....
        ....WWwWkk....
        ....kkWwkk....
        ...kkkkkkkk...
        ...kkkkkkkkWW.
        .YYYYkkkkkWWWW
        .Y.YYYYkkkkkkk
        .YYYYkYYYkkkkk
        kkkkkkkkYYkkkk
        kkkkkkkkkYYkkk
        kkkkkkkkkkYkkk
        ..........YY..""",
    'Seer': """
        ..........Y...
        ..........Y...
        ....VVV.YYWYY.
        ...VVVVV..Y...
        ..VVV.VV..Y...
        ..VV..........
        ..VVV.........
        ...VVVV.......
        ....VVVVV.....
        ......VVVV....
        .Y.....VVV....
        YWY....VVV....
        .Y...VVVV.....
        ...VVVVV......
        ..VVV.........""",
    'Handypony': """
        kkkk.......RR.
        kkkkk.....RRR.
        kkkk......RRR.
        ..N.......kk..
        ..N..www..N...
        ..NNwwwww.N...
        ...Nwwwww.N...
        ...Nwwwww.N...
        ...N.www.N....
        ...NN.w..N....
        ....N.w..N....
        ....N.w..N....
        ....N.w.N.....
        ......w.N.....""",
    'Steadfast': """
        ....GGGG....C.
        ..GGGGGGGG..C.
        .GGGgGGGGGGC..
        GGGGGGGgGGGC..
        GgGGGGGGGGGG..
        GGGGGgGGGGgG..
        .GGGGGGGGGG.C.
        C.GGgNNGGG..C.
        C...nNNn...C..
        C....NN....C..
        ....nNN.......
        ....nNNN......
        ...nnNNNN.....
        .nnnnNNNNNN...""",
    'Weatherpony': """
        .......Y......
        ...Y...Y...Y..
        ....Y.....Y...
        .....YYYYY....
        ....YYYYYYY...
        YY..YYYYYYY.YY
        ...WWWWYYYY...
        ..WWWWWWYYY...
        .WWWWWWWWWW...
        WWWWWWWWWWWWW.
        WWWWWWWWWWWWWW
        WWWWWWWWWWWWWW
        .wwwwwwwwwwww.""",
    'Flier': """
        W...........W.
        WW.........WW.
        WWW.......WWW.
        WWWW.....WWWW.
        wWWWW...WWWWw.
        WwWWW...WWWwW.
        WWwWWW.WWWwWW.
        .WWwWWYWWwWW..
        .wWWwWYWwWWw..
        ..wWWWYWWWw...
        ...wWWYWWw....
        ....wWYWw.....
        ......Y.......""",
    'Warder': """
        YYYYYYYYYYYY..
        YBBBBBCCCCCY..
        YBBBBBCCCCCY..
        YBBBBWWCCCCY..
        YBBBWWWWCCCY..
        YBBWWWWWWCCY..
        YCCWWWWWWBBY..
        YCCCWWWWBBBY..
        .YCCCWWBBBY...
        .YCCCCBBBBY...
        ..YCCCBBBY....
        ...YCCBBY.....
        ....YYYY......
        .....YY.......""",
    'Sparker': """
        ......YYYYYY..
        .....YYYYYY...
        .....YYYYY....
        ....YYYYY.....
        ....YYYY......
        ...YYYYYYYY...
        ..OYYYYYYY....
        .....YYYY.....
        ....YYYY......
        ....YYY.......
        ...YYY........
        ...YY.........
        ..YY..........
        ..Y...........""",
    'Starer': """
        K...K....K...K
        .K..K....K..K.
        ....KKKKKK....
        ..KKWWWWWWKK..
        .KWWWGGGGWWWK.
        KWWWGGKKGGWWWK
        KWWWGKKWKGWWWK
        KWWWGKKKKGWWWK
        KWWWGGKKGGWWWK
        .KWWWGGGGWWWK.
        ..KKWWWWWWKK..
        ....KKKKKK....""",
    'Blinker': """
        ......YY......
        ..P..YYYY..C..
        .PPP..YY..CCC.
        ..P........C..
        ..............
        YY..........YY
        YYY........YYY
        YY..........YY
        ..............
        ..C........P..
        .CCC..YY..PPP.
        ..C..YYYY..P..
        ......YY......""",
    'Finder': """
        ......R.......
        ......Rr......
        .....RRr......
        ..Y..RRrr..Y..
        ...YYRRrrYY...
        ...YYRRrrYY...
        ..RRRRWWwwww..
        WWWWWWWWRRRRRR
        ..wwwwWWRRRR..
        ...YYwwWWYY...
        ...YYwwWWYY...
        ..Y..wwWW..Y..
        ......wW......
        ......wW......
        .......W......""",
    'Mover': """
        ..........WWW.
        ........WWWWC.
        .......WWWWCC.
        ......WWWCCC..
        .....WWWCCCB..
        ....WWWCCBB...
        ....WWCCCB....
        ...WWCCBB.....
        ...WCCB.......
        ...kC.........
        ..k....V......
        .k..V.....V...
        ..V....V......""",
}


def mark_pixels(mark):
    """A Destiny Mark as {(x, y): colour}, and its width and height."""
    rows = MARK_ART.get(mark, '.YY.\nYYYY\n.YY.').split()
    px = {(x, y): rgb(INKS[ch]) for y, row in enumerate(rows)
          for x, ch in enumerate(row) if ch != '.'}
    return px, max(len(r) for r in rows), len(rows)


def outlined(px):
    out = dict(px)
    for x, y in px:
        for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            out.setdefault(q, OUTLINE)
    return out


# ------------------------------------------------------- the materials

def cloths(p):
    p.material('pad', '#141c3a', '#26366a', '#3c5498', '#5c7cc4', '#90b0ec')
    p.material('coat_', '#3a0a14', '#701828', '#a83040', '#d0505c',
               '#f08a8c')
    p.material('oilskin', '#4a3000', '#8a5c04', '#c89010', '#f0c028',
               '#ffe878')
    p.material('cloak', '#0c0a1c', '#1c1838', '#302a58', '#4a427e',
               '#6e66a8')
    p.material('magic', '#5a2a9a', '#9a5ae0', '#d0a0ff', '#f4e0ff',
               '#ffffff', glow=True)


def reclothe(p, coat, test, m, bias=0.0):
    """Cloth over whatever of the body is where test(x, y) says, keeping
    the body's own shading, so it looks round."""
    for y in range(p.h):
        for x in range(p.w):
            i = y * p.w + x
            if p.mat[i] == coat and test(x, y):
                p.mat[i] = m
                p.lum[i] += bias


def seams(p, m, test, f=0.72):
    """Darken some of a cloth's pixels: its stitching."""
    for y in range(p.h):
        for x in range(p.w):
            i = y * p.w + x
            if p.mat[i] == m and test(x, y):
                p.lum[i] *= f


# ------------------------------------------------------------ the body

def leg(p, x, y0, coat, shod, shaggy, bias=0.0, r=7.0):
    """A straight leg down to the ground."""
    p.limb(x, y0, x, GROUND - 5, r, r - 1.2, coat, bias=bias)
    if shaggy:
        for k in range(-1, 2):
            p.limb(x + k * 4, GROUND - 14, x + k * 6, GROUND - 5, 3.5, 2,
                   'white', bias=bias)
    p.rect(x - r + 1, GROUND - 6, 2 * r - 2, 6, 'hoof', lum=0.55 + bias,
           gradx=-0.3)
    if shod:
        p.rect(x - r + 1, GROUND - 4, 2 * r - 2, 4, 'tin', lum=0.9 + bias)


def raised(p, coat, shod, shaggy):
    """The near foreleg, held up in front."""
    p.limb(51, 94, 37, 103, 7.5, 6.2, coat, bias=0.04)
    p.limb(37, 103, 28, 101, 6.2, 5.2, coat, bias=0.04)
    if shaggy:
        p.limb(31, 105, 27, 108, 3, 1.5, 'white')
        p.limb(34, 106, 31, 110, 3, 1.5, 'white')
    p.ellipse(25, 100, 4.5, 6, 'hoof')
    if shod:
        p.rect(20, 95, 3, 11, 'tin', lum=0.9)


def tail(p, mane, do):
    pts = [(108, 76), (117, 84), (117, 102), (110, 118)]
    if do == 'curly':
        for x, y, r in ((112, 80, 7), (116, 91, 8), (112, 103, 8),
                        (116, 113, 7), (110, 120, 5)):
            p.circle(min(x, 115), y, r, mane)
    elif do == 'braid':
        for k in range(6):
            p.ellipse(111 + (k % 2) * 3, 80 + k * 7, 6.5, 5, mane)
        p.rect(108, 115, 9, 3, 'redcap', lum=0.7)
        p.ellipse(112, 121, 5, 5, mane)
    elif do == 'short':
        p.chain(pts[:3], 7, 4, mane)
    else:
        p.chain(pts, 8, 3, mane)
        p.chain([(112, 80), (112, 100), (103, 120)], 5, 2, mane, bias=-0.1)
        p.line(114, 84, 115, 106, mane, 0.35, 1.2)


def mane_back(p, mane, do):
    """The mane down the back of the neck, behind the ear."""
    if do == 'curly':
        for x, y, r in ((58, 26, 9), (66, 36, 9), (67, 49, 9), (66, 62, 8),
                        (63, 72, 6)):
            p.circle(x, y, r, mane)
    elif do == 'braid':
        p.ellipse(58, 34, 10, 13, mane)
        for k in range(5):
            p.ellipse(65 - (k % 2) * 3, 46 + k * 7, 6.5, 5, mane)
        p.rect(60, 77, 8, 3, 'redcap', lum=0.7)
        p.ellipse(63, 83, 4, 4, mane)
    elif do == 'short':
        for k in range(6):
            x, y = 55 + k * 2.4, 22 + k * 9
            p.poly([(x - 6, y - 5), (x + 10, y - 1), (x + 1, y + 11)], mane,
                   lum=0.62 - 0.03 * k, gradx=0.25)
    else:
        p.chain([(52, 24), (66, 36), (68, 54), (63, 74), (68, 82)], 10, 3,
                mane)
        p.line(60, 28, 69, 46, mane, 0.35, 1.2)
        p.line(62, 42, 64, 66, mane, 0.35, 1.2)


def forelock(p, mane, do):
    if do == 'curly':
        for x, y, r in ((48, 24, 7), (39, 25, 6), (32, 30, 5)):
            p.circle(x, y, r, mane)
    elif do == 'short':
        p.poly([(54, 20), (34, 24), (28, 34), (40, 32), (52, 32)], mane,
               lum=0.6, gradx=-0.2)
    else:
        p.chain([(52, 22), (40, 25), (31, 34), (29, 43)], 7, 2, mane)
        p.line(46, 24, 34, 33, mane, 0.35, 1.0)


def wing(p, coat, bias=0.0, dx=0, dy=0):
    """A wing, half open, clear of the mark below it."""
    for x, y, r in ((103, 53, 4), (101, 42, 4.5), (94, 34, 4.5),
                    (84, 31, 4.5)):
        p.limb(72 + dx, 72 + dy, x + dx, y + dy, 7, r, coat, bias=bias)
        p.line(80 + dx, 66 + dy, x + dx, y + dy, coat, 0.45 + bias, 1.0)
    p.ellipse(74 + dx, 68 + dy, 10, 8, coat, angle=-0.6, bias=bias + 0.06)


def face(p, coat, eye, shut):
    # the eye: big, as ponies' are
    if shut:
        for k in range(9):
            p.circle(30 + k, 49 + 2.2 * math.sin(k * math.pi / 8), 0.9,
                     'black', lum=0.15)
    else:
        p.ellipse(34, 46, 6.5, 8.5, 'white', lum=0.95)
        p.ellipse(32.5, 47, 4.8, 6.8, eye)
        p.ellipse(32, 48, 2.6, 4, 'black', lum=0.1)
        p.circle(30.5, 44, 1.8, 'white', lum=1.0)
        p.chain([(27.5, 41), (31, 37.5), (36, 37), (40, 40), (44, 38.5)],
                0.8, 0.7, 'black', lum=0.15)        # the lid, and lashes
    p.circle(15.5, 57, 1.3, 'mouth', lum=0.4)
    p.chain([(15, 62), (20, 64), (26, 62), (28, 59)], 0.6, 0.6, 'mouth',
            lum=0.7)


# ----------------------------------------------------------- the clothes
# Each stops short of the haunch: the Destiny Mark always shows.

def barding(p, coat, iid):
    """What's on the barrel, over the body and under the neck."""
    if iid == 'padded':
        def on(x, y):
            return x <= 73 and 75 - abs(x - 54) / 5 <= y <= 99
        reclothe(p, coat, on, 'pad', 0.04)
        seams(p, 'pad', lambda x, y: (x + y) % 9 == 0 or (x - y) % 9 == 0)
        p.rect(71, 69, 3, 31, 'honey', lum=0.7)
    elif iid == 'quilted':
        def on(x, y):
            return x <= 74 and 72 <= y <= 110
        reclothe(p, coat, on, 'coat_', 0.04)
        seams(p, 'coat_', lambda x, y: y % 8 == 0 or
              (x + (y // 8 % 2) * 5) % 10 == 0)
        p.limb(74, 69, 74, 101, 2.4, 2.4, 'cream')
    elif iid == 'stormcoat':
        def on(x, y):
            return x <= 75 and 70 <= y <= 114
        reclothe(p, coat, on, 'oilskin')
        seams(p, 'oilskin', lambda x, y: x == 66, 0.6)
        p.limb(75, 69, 75, 105, 1.6, 1.6, 'pad', lum=0.35)
        for y in (80, 89, 98):
            p.rect(60, y, 6, 3, 'black', lum=0.35)
            p.circle(59, y + 1.5, 2, 'honey', lum=0.8)
    elif iid:                       # some barding this doesn't know
        reclothe(p, coat, lambda x, y: x <= 73 and 74 <= y <= 99, 'leather')


def collar(p, iid):
    """What the barding has round the neck, over it."""
    if iid == 'padded':
        p.chain([(42, 73), (54, 77), (66, 73)], 2.2, 2.2, 'honey', lum=0.65)
    elif iid == 'quilted':
        p.chain([(41, 70), (53, 74), (66, 70)], 4, 4, 'cream')
        p.circle(46, 86, 2, 'honey', lum=0.8)
        p.circle(45, 94, 2, 'honey', lum=0.8)
    elif iid == 'stormcoat':
        p.chain([(40, 68), (52, 73), (67, 68)], 4.5, 4.5, 'oilskin',
                bias=-0.06)
        p.line(39, 73, 53, 78, 'oilskin', 0.3, 1.2)
        p.line(53, 78, 68, 73, 'oilskin', 0.3, 1.2)


def hat(p, iid):
    if iid == 'woolhat':
        p.ellipse(45, 26, 16, 12, 'redcap')
        p.ellipse(44, 18, 12, 8, 'white', bias=-0.05)
        p.ellipse(45, 14, 9, 7, 'redcap')
        p.limb(30, 30, 59, 28, 4, 4, 'white')
        p.circle(47, 6, 5.5, 'white', tex=0.2)
    elif iid == 'helmet':
        p.ellipse(45, 25, 18, 15, 'velvet', bias=0.15)
        p.poly([(22, 33), (34, 25), (58, 28), (62, 33)], 'velvet', lum=0.35)
        p.line(22, 33, 62, 32, 'honey', 0.6, 1.5)
        p.circle(45, 10.5, 2, 'honey', lum=0.8)
        p.chain([(56, 34), (54, 52), (44, 66)], 1.2, 1.2, 'leather', lum=0.5)
    elif iid == 'brasshelm':
        p.chain([(38, 8), (50, 6), (61, 13), (66, 25)], 5, 4, 'redcap')
        p.ellipse(45, 25, 18, 15, 'honey')
        p.limb(26, 33, 63, 31, 2.8, 2.8, 'honey', bias=0.1)
        for k in range(5):
            p.circle(30 + k * 7.5, 32.6 - k * 0.4, 1.2, 'honey', lum=0.2)
        p.chain([(57, 34), (54, 52), (44, 66)], 1.2, 1.2, 'leather', lum=0.5)
    elif iid:
        p.ellipse(45, 24, 17, 12, 'leather')


def ring(p, x, y, rx, ry, m, lum=0.7, r=1.0):
    n = int(8 * max(rx, ry))
    for k in range(n):
        a = k * 2 * math.pi / n
        p.circle(x + rx * math.cos(a), y + ry * math.sin(a), r, m, lum=lum)


def trinket(p, iid):
    if iid == 'spectacles':
        p.line(42, 45, 56, 42, 'honey', 0.6, 1.6)
        ring(p, 33.5, 46.5, 9, 9.5, 'honey', 0.65, 1.1)
        p.line(24, 44, 20, 46, 'honey', 0.65, 1.6)
    elif iid == 'clover':               # tucked behind the ear
        p.line(58, 36, 64, 44, 'grass', 0.45, 1.6)
        for dx, dy in ((-3.5, -3.5), (3.5, -3.5), (-3.5, 3.5), (3.5, 3.5)):
            p.circle(58 + dx, 34 + dy, 3.8, 'grass', lum=0.8)
        p.circle(58, 34, 1.4, 'grass', lum=0.4)
    elif iid == 'frostscale':           # on a cord round the neck
        p.chain([(40, 70), (47, 80), (64, 70)], 1.0, 1.0, 'leather', lum=0.3)
        p.poly([(47, 78), (54, 86), (47, 98), (40, 86)], 'ice', lum=0.8,
               gradx=-0.4)
        p.line(47, 80, 47, 95, 'white', 0.95, 1.2)
    elif iid:
        p.chain([(40, 70), (47, 80), (64, 70)], 1.0, 1.0, 'leather', lum=0.3)
        p.circle(47, 84, 4, 'honey')


# ------------------------------------------------------------- the tools

# Tools that are worn, not held.  (The horn-ring only if there's a horn.)
WORN = {'horseshoes', 'shadowcloak', 'toolbelt', 'jesterbells', 'monocle'}


def book(p, m, emblem):
    p.rect(7, 78, 24, 27, 'white', lum=0.85)
    p.rect(6, 76, 23, 27, m, lum=0.55, gradx=-0.15)
    p.rect(26, 76, 3, 27, m, lum=0.3)
    emblem(16, 89)


def held(p, iid):
    """The tool in the hoof, about 28 by 34 round (HX, HY)."""
    x, y = HX, HY
    if iid == 'lute':
        p.limb(x - 2, y - 2, x - 10, y - 24, 2, 1.8, 'bark')
        p.line(x - 14, y - 22, x - 7, y - 26, 'bark', 0.5, 4)
        p.ellipse(x - 1, y + 4, 11, 13, 'thatch', angle=-0.3)
        p.circle(x - 2, y + 2, 3.5, 'bark', lum=0.15)
        p.line(x + 1, y + 12, x - 10, y - 22, 'white', 0.9, 1)
        p.line(x - 4, y + 12, x + 2, y + 11, 'bark', 0.3, 2)
    elif iid == 'whisk':
        p.limb(x + 4, y + 14, x, y, 2.4, 2, 'bark')
        for w in (8, 4.5, 1):
            ring(p, x - 4, y - 13, w, 13, 'tin', 0.85, 0.8)
    elif iid == 'sewingkit':
        p.rect(x - 11, y - 8, 20, 20, 'redcap', lum=0.6)
        for k in range(5):
            p.line(x - 11, y - 6 + k * 4, x + 9, y - 5 + k * 4, 'redcap',
                   0.35, 1)
        p.rect(x - 13, y - 13, 24, 5, 'thatch', lum=0.7)
        p.rect(x - 13, y + 11, 24, 5, 'thatch', lum=0.6)
        p.line(x - 10, y + 8, x + 6, y - 24, 'tin', 0.95, 1.8)
    elif iid == 'fieldguide':
        def leaf(a, b):
            p.ellipse(a, b, 5, 8, 'mint', lum=0.85, angle=0.5)
            p.line(a + 4, b - 7, a - 5, b + 9, 'grass', 0.3, 1)
        book(p, 'grass', leaf)
    elif iid == 'almanac':
        def sun(a, b):
            p.circle(a, b, 4.5, 'honey', lum=0.85)
            for k in range(8):
                t = k * math.pi / 4
                p.line(a + 6 * math.cos(t), b + 6 * math.sin(t),
                       a + 8.5 * math.cos(t), b + 8.5 * math.sin(t),
                       'honey', 0.85, 1.2)
        book(p, 'bark', sun)
    elif iid == 'runebook':
        def star(a, b):
            pts = []
            for k in range(10):
                r = 8.5 if k % 2 == 0 else 3.6
                t = k * math.pi / 5 - math.pi / 2
                pts.append((a + r * math.cos(t), b + r * math.sin(t)))
            p.poly(pts, 'butter', lum=0.8)
        book(p, 'manepurple', star)
    elif iid == 'medbag':
        ring(p, x - 1, y - 10, 7, 6, 'leather', 0.45, 1.4)
        p.poly([(x - 12, y - 9), (x + 10, y - 9), (x + 13, y + 13),
                (x - 15, y + 13)], 'white', lum=0.88, grad=-0.15)
        p.rect(x - 13, y - 10, 24, 3, 'leather', lum=0.5)
        p.rect(x - 3, y - 5, 5, 15, 'redcap', lum=0.65)
        p.rect(x - 8, y, 15, 5, 'redcap', lum=0.65)
    elif iid == 'birdwhistle':
        p.ellipse(x - 1, y, 10, 8, 'sky')
        p.circle(x - 8, y - 8, 6, 'sky')
        p.poly([(x - 13, y - 11), (x - 19, y - 8), (x - 13, y - 5)], 'honey',
               lum=0.75)
        p.circle(x - 10, y - 9, 1.3, 'black', lum=0.1)
        p.poly([(x + 6, y - 2), (x + 13, y - 11), (x + 10, y + 3)], 'sky',
               lum=0.45)
        p.circle(x, y - 1, 2, 'black', lum=0.15)
    elif iid == 'pitons':
        ring(p, x, y + 3, 11, 10, 'thatch', 0.7, 2.0)
        ring(p, x, y + 3, 7, 6, 'thatch', 0.5, 1.4)
        for dx in (-9, 0):
            p.poly([(x + dx - 1, y - 17), (x + dx + 5, y - 17),
                    (x + dx + 1, y + 15)], 'tin', lum=0.75, gradx=-0.4)
            ring(p, x + dx + 2, y - 19, 3, 3, 'tin', 0.8, 1.0)
    elif iid == 'wand':                 # nopony's horn to put it on
        ring(p, x, y, 9, 10, 'crystal', 0.75, 2.4)
    elif iid == 'compass':
        p.circle(x - 1, y, 13, 'honey')
        p.circle(x - 1, y, 10, 'white', lum=0.9)
        p.poly([(x + 5, y - 8), (x + 1, y + 2), (x - 3, y - 1)], 'redcap',
               lum=0.65)
        p.poly([(x - 7, y + 8), (x + 1, y + 2), (x - 3, y - 1)], 'black',
               lum=0.4)
        ring(p, x - 1, y - 16, 3, 3, 'honey', 0.7, 1)
    elif iid == 'weathervane':
        p.line(x, y + 14, x, y - 20, 'tin', 0.6, 2)
        p.line(x - 10, y + 2, x + 10, y + 2, 'tin', 0.7, 1.6)
        p.circle(x - 10, y + 2, 2, 'honey')
        p.circle(x + 10, y + 2, 2, 'honey')
        p.line(x - 12, y - 12, x + 12, y - 12, 'honey', 0.7, 2)
        p.poly([(x - 17, y - 12), (x - 9, y - 18), (x - 9, y - 6)], 'honey',
               lum=0.8)
        p.poly([(x + 8, y - 12), (x + 14, y - 18), (x + 14, y - 6)],
               'honey', lum=0.6)
        p.poly([(x - 5, y - 14), (x - 3, y - 23), (x + 5, y - 25),
                (x + 6, y - 14)], 'redcap', lum=0.6)
    elif iid == 'shieldcharm':
        p.poly([(x - 13, y - 12), (x - 1, y - 16), (x + 11, y - 12),
                (x + 9, y + 5), (x - 1, y + 15), (x - 11, y + 5)], 'honey',
               lum=0.65)
        p.poly([(x - 10, y - 9), (x - 1, y - 12), (x + 8, y - 9),
                (x + 6, y + 4), (x - 1, y + 11), (x - 8, y + 4)], 'ice',
               lum=0.65, gradx=-0.5)
        p.circle(x - 1, y - 2, 3, 'white', lum=0.95)
    elif iid == 'sparkrod':
        p.limb(x + 5, y + 14, x - 4, y - 8, 2.2, 2.2, 'velvet', bias=0.2)
        for k in range(3):
            p.line(x + 3 - k * 3, y + 4 - k * 5, x - 2 - k * 3, y + 5 - k * 5,
                   'honey', 0.8, 2)
        p.circle(x - 6, y - 13, 5.5, 'warmglow', lum=0.85)
        for k in range(6):
            t = k * math.pi / 3 + 0.3
            p.line(x - 6 + 7 * math.cos(t), y - 13 + 7 * math.sin(t),
                   x - 6 + 10 * math.cos(t), y - 13 + 10 * math.sin(t),
                   'warmglow', 0.95, 1.4)
    elif iid == 'starmap':
        p.rect(x - 13, y - 12, 25, 22, 'pad', lum=0.22)
        p.limb(x - 14, y - 13, x + 13, y - 13, 2.8, 2.8, 'cream')
        p.limb(x - 14, y + 11, x + 13, y + 11, 2.8, 2.8, 'cream')
        pts = [(x - 9, y - 5), (x - 3, y - 2), (x + 2, y - 6), (x + 8, y),
               (x + 3, y + 5)]
        for a, b in zip(pts, pts[1:]):
            p.line(a[0], a[1], b[0], b[1], 'ice', 0.5, 0.8)
        for a, b in pts:
            p.circle(a, b, 1.5, 'butter', lum=0.95)
    elif iid == 'tuningfork':
        p.limb(x, y + 14, x, y, 2, 2, 'tin')
        p.chain([(x - 6, y - 24), (x - 6, y - 3), (x, y + 1), (x + 6, y - 3),
                 (x + 6, y - 24)], 2, 2, 'tin', bias=0.1)
    elif iid:
        p.rect(x - 9, y - 9, 18, 18, 'leather', lum=0.55)


def worn_on_body(p, coat, iid):
    """Tools that go over the barding, under the neck and mane."""
    if iid == 'toolbelt':
        p.rect(60, 68, 7, 33, 'leather', lum=0.5, gradx=-0.2)
        p.rect(59, 80, 9, 8, 'honey', lum=0.75)
        p.rect(61, 82, 5, 4, 'leather', lum=0.2)
        # a hammer and a spanner hanging from it
        p.line(55, 88, 55, 104, 'bark', 0.65, 2.4)
        p.rect(50, 86, 11, 5, 'tin', lum=0.7)
        p.line(72, 90, 72, 103, 'tin', 0.75, 2.4)
        p.circle(72, 89, 3.4, 'tin', lum=0.75)
        p.circle(72, 87, 1.6, 'black', lum=0.1)
    elif iid == 'shadowcloak':
        # down over the shoulders, and along the back above the mark
        p.poly([(44, 66), (64, 66), (76, 72), (77, 108), (70, 104),
                (63, 111), (55, 105), (47, 110), (40, 100)], 'cloak',
               lum=0.5, gradx=-0.3)
        for a, b in ((52, 49), (60, 60), (69, 71)):
            p.line(a, 74, b, 103, 'cloak', 0.2, 1.4)


def worn_on_neck(p, iid):
    if iid == 'shadowcloak':
        p.chain([(39, 70), (52, 79), (68, 68)], 5.5, 6.5, 'cloak', bias=0.1)
        p.circle(45, 77, 3.2, 'tin', lum=0.85)
    elif iid == 'jesterbells':
        p.chain([(40, 70), (52, 78), (66, 70)], 2.6, 2.6, 'redcap', lum=0.6)
        for x, y in ((42, 77), (52, 84), (62, 78)):
            p.circle(x, y, 4, 'honey')
            p.line(x - 2, y + 1.5, x + 2, y + 1.5, 'black', 0.1, 1.2)


# ------------------------------------------------------ the whole pony

def paint(race, mark, look, worn, shut=False):
    """A pony as an Image, PW by PH.  worn is {slot: item id}."""
    coat, mane, eye, do = look
    tool = worn.get('weapon')
    arm = worn.get('armor')
    earth, unicorn, pegasus = (race == k for k in
                               ('Earth Pony', 'Unicorn', 'Pegasus'))
    ringed = tool == 'wand' and unicorn
    shod = tool == 'horseshoes' or bool(worn.get('gloves'))
    in_hoof = tool if tool and tool not in WORN and not ringed else None
    lifted = in_hoof and not unicorn

    p = Painter(PW, PH, 7)
    mats(p)
    cloths(p)
    if pegasus:
        wing(p, coat, -0.18, 5, -6)
    tail(p, mane, do)
    leg(p, 63, 92, coat, shod, earth, -0.2)
    leg(p, 83, 92, coat, shod, earth, -0.2)
    # the body, the near legs and the neck
    r = 1.5 if earth else 0
    p.ellipse(71, 84, 28, 16 + r, coat)
    p.circle(55, 84, 16 + r, coat)
    p.ellipse(MX, MY, 19, 18 + r / 2, coat, bias=0.04)
    leg(p, 98, 92, coat, shod, earth, r=7.5 + r / 2)
    if lifted:
        raised(p, coat, shod, earth)
    else:
        leg(p, 50, 92, coat, shod, earth, r=7 + r / 2)
    p.limb(54, 80, 49, 52, 12, 11, coat)            # the neck
    barding(p, coat, arm)
    if worn.get('shield'):              # a saddle
        p.ellipse(74, 70, 9, 5, 'leather')
        p.rect(72, 71, 4, 28, 'leather', lum=0.45)
    worn_on_body(p, coat, tool)
    collar(p, arm)
    worn_on_neck(p, tool)
    trinket_on_neck = worn.get('ring') not in (None, 'spectacles', 'clover')
    if trinket_on_neck:
        trinket(p, worn['ring'])
    mane_back(p, mane, do)
    if pegasus:
        wing(p, coat)
    p.ellipse(41, 43, 21, 20, coat)
    p.ellipse(23, 57, 13, 10.5, coat, bias=0.06)
    p.circle(44, 57, 4.5, 'rose', lum=0.55)         # a pink cheek
    face(p, coat, eye, shut)
    if not worn.get('helm'):
        forelock(p, mane, do)
    hat(p, worn.get('helm'))
    p.poly([(49, 31), (54, 9), (63, 30)], coat, lum=0.68, gradx=-0.3)
    p.poly([(53, 29), (55.5, 16), (60, 29)], 'rose', lum=0.5)
    if unicorn:
        p.poly([(30, 29), (17, 1), (40, 25)], 'butter', lum=0.75,
               gradx=-0.4)
        for k in range(4):
            p.line(21 + k * 2.8, 12 + k * 5, 26 + k * 3.3, 9 + k * 5,
                   'butter', 0.4, 1.2)
        if ringed:
            p.limb(21, 19, 33, 13, 3, 3, 'crystal')
            p.circle(26, 15, 2, 'white', lum=0.95)
    if tool == 'monocle':
        ring(p, 33.5, 46.5, 9, 9.5, 'tin', 0.9, 1.3)
        p.chain([(42, 50), (46, 60), (44, 72)], 0.8, 0.8, 'tin', lum=0.7)
    if not trinket_on_neck:
        trinket(p, worn.get('ring'))
    if in_hoof:
        held(p, in_hoof)
        if lifted:                      # the hoof goes over its edge
            p.ellipse(28, 103, 4, 4.5, 'hoof', bias=0.1)
    img = p.image(outline='#2a1e2e')

    px = img.pixels()
    if in_hoof and unicorn:
        glow(px)
    stamp, w, h = mark_pixels(mark)
    for (x, y), col in outlined(stamp).items():
        px[(MY - h // 2 + y) * PW + MX - w // 2 + x] = col
    return Image.from_pixels(PW, PH, px)


def glow(px):
    """Magic round what floats in front of a unicorn, and sparks of it
    from there to the horn."""
    near = [(x, y) for y in range(HY - 30, HY + 24) for x in range(0, 37)
            if px[y * PW + x] is not None and y > 69]
    halo = {}
    for x, y in near:
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                q = x + dx, y + dy
                if 0 <= q[0] < 37 and q[1] > 67 and \
                        px[q[1] * PW + q[0]] is None:
                    d = max(abs(dx), abs(dy))
                    halo[q] = min(d, halo.get(q, 9))
    for (x, y), d in halo.items():
        if d == 1 or (x + y) % 2:
            px[y * PW + x] = rgb('#e8c8ff' if d == 1 else '#b070f0')
    for x, y in ((4, 68), (9, 44), (12, 22), (5, 31), (33, 72), (10, 8)):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            i = (y + dy) * PW + x + dx
            if px[i] is None:
                px[i] = rgb('#ffffff' if dx == dy == 0 else '#d0a0ff')


_cache = {}


def image(c):
    """The picture of a pony as they are now."""
    worn = {k: v for k, v in c.equip.items() if v}
    key = (c.race, c.cls, look_of(c), tuple(sorted(worn.items())),
           not c.alive or c.status == 'asleep')
    img = _cache.get(key)
    if img is None:
        if len(_cache) > 60:
            _cache.clear()
        img = _cache[key] = paint(c.race, c.cls, look_of(c), worn, key[-1])
    return img


# ------------------------------------------------------- on the sheet

# The sky (top and bottom), the hills and the grass behind the pony; a
# game can have its own as DOLL_SCENE.
SCENE = ('#78b0e0', '#f4d8c8', '#88a878', '#5c8c48')


def backdrop(s, x, y, w, h, scene):
    top, low, hill, grass = scene
    horizon = h * 2 // 3
    for j in range(h):
        s.rect(x, y + j, w, 1, mix(top, low, min(1, j / horizon)))
    for i in range(w):
        t = horizon + 5 * math.sin(i / 17.0) + 3 * math.sin(i / 7.0 + 1)
        s.rect(x + i, y + int(t), 1, h - int(t), rgb(hill))
    s.rect(x, y + h - 22, w, 22, rgb(grass))
    for i in range(0, w, 5):
        s.rect(x + i, y + h - 24 + i * 7 % 4, 2, 3, rgb(grass))
        s.rect(x + i + 1, y + h - 16 + i * 11 % 13, 2, 1, mix(grass, hill,
                                                             0.6))


def figure(g, s, c, x, y, w, h):
    """Draw pony c in the box x, y, w, h: the pony, and their mark."""
    scene = getattr(g.d, 'DOLL_SCENE', SCENE)
    ph = h - PLAQUE
    s.set_clip(x, y, w, h)
    backdrop(s, x, y, w, ph, scene)
    img = image(c)
    for j, half in enumerate((50, 54, 52)):     # their shadow on the grass
        s.rect(x + w // 2 + 8 - half, y + ph - 11 + j * 2, 2 * half, 2,
               mix(scene[3], '#000000', 0.35))
    s.blit(img, x + (w - PW) // 2, y + ph - PH)
    # the plaque
    s.rect(x, y + ph, w, PLAQUE, mix(c_light(look_of(c)[0]), '#ffffff', 0.25))
    s.rect(x, y + ph, w, 1, rgb('#8a7a5a'))
    px, mw, mh = mark_pixels(c.cls)
    k = 3
    ox = x + 28 - mw * k // 2
    oy = y + ph + (PLAQUE - mh * k) // 2
    for (mx, my), col in outlined(px).items():
        s.rect(ox + mx * k, oy + my * k, k, k, col)
    tx = x + 56
    lines = c.cls.split()
    ty = y + ph + (PLAQUE - font.LINE * len(lines)) // 2 + 1
    for line in lines:
        s.text(tx, ty, line, OUTLINE)
        ty += font.LINE
    s.set_clip()
    s.frame(x - 1, y - 1, w + 2, h + 2, rgb('#8a7a5a'))


def c_light(coat):
    """A coat's lighter shade."""
    from songbell_art import RAMPS
    return RAMPS[coat][4]
