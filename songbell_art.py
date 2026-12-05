"""The Songbell's pictures and textures: Thistledown and its ponies, the
Whisperwood, the old mine under Pebble Hill, Frostpeak and its ice cave,
and the creatures that live there.  Importing this module registers them
with the engine."""

import math
import random

from blobber.textures import texture, T, fbm, overlay, glow_at, cracks
from blobber.art import picture
from blobber.paint import Painter
from blobber.gfx import rgb, mix, scale

RAMPS = {
    # pony coats and manes
    'rose':     ('#4a1a2a', '#8a3a56', '#c86a8a', '#eca0b8', '#ffd0e0',
                 '#fff0f6'),
    'butter':   ('#4a3a10', '#8a6c20', '#c8a43a', '#ecd070', '#fff0a8',
                 '#fffbe0'),
    'sky':      ('#142a4a', '#2a5a8a', '#4a8ac8', '#7ab8ec', '#b4dcff',
                 '#eaf6ff'),
    'mint':     ('#103a2a', '#20684a', '#3a9a70', '#6ccaa0', '#a8ecc8',
                 '#e4fff0'),
    'lilac':    ('#2a1a4a', '#4a3080', '#7a5ab4', '#a88ad8', '#d4beff',
                 '#f4ecff'),
    'peach':    ('#4a2414', '#8a4a2a', '#c87a54', '#eca880', '#ffd4b4',
                 '#fff2e6'),
    'cream':    ('#4a4030', '#867a60', '#bcb090', '#e2d8bc', '#f8f0dc',
                 '#ffffff'),
    'mocha':    ('#20140c', '#4a301e', '#74503a', '#9c7458', '#c49c7c',
                 '#e6c8a8'),
    'slate':    ('#1a1e26', '#363e4c', '#566070', '#7c8696', '#a8b0bc',
                 '#d6dce4'),
    'manepink': ('#4a0a2a', '#8a1a52', '#c8347c', '#ec64a4', '#ffa0cc'),
    'manegold': ('#4a2a04', '#8a5a0c', '#c8901a', '#ecbc3a', '#ffe47a'),
    'manepurple': ('#1e0a3a', '#3e1a6a', '#6230a0', '#8c54cc', '#bc8cf0'),
    'maneteal': ('#04282a', '#0c5054', '#1a8084', '#36b0b0', '#7ce0dc'),
    'manered':  ('#3a0804', '#781810', '#b02c1c', '#e04a30', '#ff8a64'),
    'manebrown': ('#1a0c04', '#3e220e', '#64381c', '#8c5630', '#b47c4c'),
    'manewhite': ('#4a4a54', '#8a8a96', '#b8b8c4', '#e0e0ea', '#ffffff'),
    'manegreen': ('#0a2a0a', '#1a5018', '#2e7a2a', '#4ea844', '#86d470'),
    'eyeblue':  ('#0a1a4a', '#1a3a8a', '#3a6ad0', '#7aa8ff', '#e0f0ff'),
    'eyeviolet': ('#2a0a4a', '#4a1a8a', '#7a3ad0', '#b07aff', '#f0e0ff'),
    'eyeamber': ('#3a1a04', '#7a4004', '#c07a10', '#f0b040', '#fff0c0'),
    'eyemint':  ('#04302a', '#0a6050', '#1a9a80', '#50d0b0', '#d0fff0'),
    'hoof':     ('#1a1410', '#3a3028', '#5a4e44', '#7e7266', '#a49a8e'),
    # the land
    'grass':    ('#10260c', '#1e4416', '#326a22', '#4e9032', '#78b84c',
                 '#b0e080'),
    'moss':     ('#0e1e0a', '#1c3612', '#2e541c', '#467428', '#66963a'),
    'bark':     ('#1a1008', '#34220e', '#523618', '#744e26', '#986a38'),
    'thatch':   ('#3a2808', '#6a4c14', '#9a7424', '#c49c40', '#e8c468'),
    'plaster':  ('#5a5040', '#968a70', '#c8bca0', '#e8dec4', '#fcf6e6'),
    'brick':    ('#2a0e08', '#5a2216', '#8a3a24', '#b45a3a', '#d8825c'),
    'roof':     ('#2a0e14', '#561c26', '#82303a', '#ac4a50', '#d0706c'),
    'berry':    ('#140820', '#2e1240', '#4a1e62', '#6a3088', '#9450b0'),
    'honey':    ('#3a2004', '#7a4a08', '#c07c10', '#f0b030', '#ffe080'),
    'velvet':   ('#0c0a10', '#1e1a24', '#34303c', '#4c4656', '#6c6478'),
    'rock':     ('#16140f', '#33302a', '#524d44', '#757064', '#9a9488',
                 '#c4bfb2'),
    'snowy':    ('#4a5a6e', '#7e92aa', '#aec0d4', '#d4e2ee', '#f0f6fc',
                 '#ffffff'),
    'ice':      ('#0a2a4a', '#1a5084', '#3a80b8', '#6ab4e0', '#aee0fa',
                 '#f0fcff'),
    'frost':    ('#20304a', '#405a80', '#6c8cb4', '#9cbcdc', '#cce4f6',
                 '#ffffff'),
    'crystal':  ('#3a0a3a', '#7a1a6a', '#c03a9a', '#f07ac8', '#ffc0ec',
                 '#ffffff'),
    'shell':    ('#1a1a0a', '#36341a', '#56522c', '#7a7240', '#a09858'),
    'redcap':   ('#3a0404', '#7a0c0c', '#b81c1c', '#e04040', '#ff8080'),
    'magpieblue': ('#06081a', '#101838', '#1c2c5a', '#304a86', '#4c70b0'),
    'tin':      ('#2a2a2e', '#56565e', '#86868e', '#b4b4bc', '#e4e4ec'),
}
GLOWS = {'glowgreen', 'warmglow'}
RAMPS['glowgreen'] = ('#1a4a08', '#3a8a10', '#70d020', '#b8ff60', '#f0ffc0')
RAMPS['warmglow'] = ('#5a2a04', '#b06008', '#f0a020', '#ffd870', '#fff8d8')


def mats(p):
    for name, ramp in RAMPS.items():
        p.material(name, *ramp, glow=name in GLOWS)


def P(seed=1, w=T, h=T):
    p = Painter(w, h, seed)
    mats(p)
    return p


# ------------------------------------------------------------- ponies

def pony_face(p, coat, mane, eye='eyeblue', kind='earth', tail_mane=True,
              lashes=False, old=False):
    """A pony's head and shoulders, three-quarters from the left, as seen
    across a counter.  kind is earth, unicorn or pegasus."""
    # shoulders and neck
    p.ellipse(92, 172, 62, 44, coat, tex=0.04)
    if kind == 'pegasus':
        p.ellipse(136, 140, 30, 16, coat, angle=-0.5)
        for k in range(4):
            p.line(116 + k * 9, 150 - k * 4, 126 + k * 9, 132 - k * 6,
                   coat, 0.35, 1.2)
    p.limb(98, 150, 90, 100, 30, 24, coat)
    if tail_mane:
        p.chain([(110, 40), (124, 66), (126, 98), (118, 132)], 16, 7,
                mane, tex=0.25)
        for k in range(4):
            p.line(112 + k * 3, 52 + k * 18, 122 + k, 70 + k * 18, mane,
                   0.3, 1.0)
    # head
    p.ellipse(86, 72, 36, 33, coat, tex=0.03)
    p.ellipse(58, 94, 26, 19, coat, bias=0.06)
    # ear
    p.poly([(96, 48), (110, 12), (120, 50)], coat, lum=0.62, gradx=-0.3)
    p.poly([(101, 46), (110, 22), (115, 48)], 'rose', lum=0.5)
    if kind == 'unicorn':
        p.poly([(76, 44), (66, 2), (90, 40)], coat, lum=0.72, gradx=-0.4)
        for k in range(4):
            y = 36 - k * 9
            p.line(72 + k * -2, y, 86 - k * 3, y - 3, coat, 0.4, 1.2)
    # forelock
    p.chain([(108, 38), (90, 34), (72, 42), (62, 58)], 14, 5, mane,
            tex=0.2)
    p.chain([(100, 36), (86, 46), (80, 62)], 9, 3, mane, tex=0.2)
    # the eye: big, as ponies' are
    p.ellipse(80, 72, 11, 14, 'white', lum=0.95)
    p.ellipse(77, 74, 8, 11, eye)
    p.circle(76, 76, 4.5, 'black', lum=0.1)
    p.circle(73, 70, 2.6, 'white', lum=1.0)
    p.circle(79, 80, 1.3, 'white', lum=0.9)
    if lashes:
        for k in range(3):
            p.line(68 + k * 5, 59 - k, 64 + k * 5, 53 - k, 'black', 0.15, 1.2)
    if old:
        p.line(70, 58, 90, 58, coat, 0.35, 1.5)
        p.line(86, 88, 92, 84, coat, 0.4, 1.0)
    else:
        p.line(68, 60, 88, 58, coat, 0.45, 1.0)
    # muzzle
    p.circle(42, 92, 2.2, 'mouth', lum=0.3)
    p.line(44, 104, 56, 108, 'mouth', 0.35, 1.5)
    p.line(56, 108, 62, 105, 'mouth', 0.35, 1.5)


def glasses(p, x=78, y=72, r=13, m='tin', half=False):
    if half:
        p.line(x - r, y + 2, x + r, y + 2, m, 0.6, 2)
    for a in range(0, 360, 12):
        t = math.radians(a)
        if half and math.sin(t) < 0:
            continue
        p.circle(x + r * math.cos(t), y + r * math.sin(t), 1.3, m, lum=0.6)
    p.line(x + r, y - 2, x + r + 18, y - 8, m, 0.6, 1.5)


def pony_side(p, ox, oy, s, coat, mane, kind='earth', flip=False,
              eye='eyeblue', tail=None):
    """A whole pony standing side on, nose to the right (to the left if
    flip), its hooves on (ox, oy); s scales it (1 is about 100 wide)."""
    def X(x):
        return ox + (-x if flip else x) * s

    def Y(y):
        return oy + (y - 80) * s

    def pt(x, y):
        return (X(x), Y(y))
    tail = tail or mane
    # far legs, darker
    for x in (34, 66):
        p.limb(X(x), Y(52), X(x + 2), Y(77), 4.2 * s, 3.4 * s, coat,
               bias=-0.25)
        p.ellipse(X(x + 2), Y(78), 4.2 * s, 2.4 * s, 'hoof')
    p.chain([pt(24, 40), pt(12, 50), pt(10, 64), pt(16, 74)], 7 * s,
            3 * s, tail, tex=0.2)
    p.ellipse(X(48), Y(46), 27 * s, 15 * s, coat)
    for x in (28, 60):
        p.limb(X(x), Y(52), X(x), Y(78), 4.6 * s, 3.8 * s, coat)
        p.ellipse(X(x), Y(79), 4.6 * s, 2.6 * s, 'hoof')
    if kind == 'pegasus':
        p.ellipse(X(44), Y(38), 16 * s, 7 * s, coat,
                  angle=0.3 if not flip else -0.3)
        for k in range(3):
            p.line(X(34 + k * 7), Y(36), X(40 + k * 7), Y(42), coat, 0.35,
                   max(1, s))
    p.limb(X(66), Y(42), X(76), Y(22), 9 * s, 7 * s, coat)
    p.ellipse(X(80), Y(18), 13 * s, 11 * s, coat)
    p.ellipse(X(90), Y(24), 8 * s, 7 * s, coat, bias=0.05)
    p.poly([pt(74, 10), pt(77, -2), pt(82, 9)], coat, lum=0.6)
    if kind == 'unicorn':
        p.poly([pt(82, 8), pt(90, -12), pt(86, 9)], coat, lum=0.75)
    p.chain([pt(78, 6), pt(70, 14), pt(66, 28), pt(62, 42)], 7 * s, 3 * s,
            mane, tex=0.2)
    p.chain([pt(80, 7), pt(86, 12)], 4 * s, 2 * s, mane)
    p.ellipse(X(84), Y(17), 3.4 * s, 4.2 * s, 'white', lum=0.95)
    p.circle(X(85), Y(18), 2.4 * s, eye)
    p.circle(X(85.5), Y(18.5), 1.2 * s, 'black', lum=0.1)
    p.circle(X(94), Y(24), 0.9 * s, 'mouth', lum=0.3)


@picture('pony_tolly', 100, 90, height=0.55)
def _p(p):
    mats(p)
    pony_side(p, 4, 86, 0.9, 'slate', 'manewhite', flip=False)
    p.chain([(78, 60), (70, 76), (62, 88)], 1.5, 1.5, 'thatch')


@picture('pony_granny', 100, 90, height=0.55)
def _p(p):
    mats(p)
    pony_side(p, 4, 86, 0.9, 'lilac', 'manewhite', eye='eyeviolet')
    p.ellipse(46, 44, 20, 10, 'rose', lum=0.55, tex=0.3)
    p.circle(76, 16, 6, 'manewhite')


@picture('pony_flint', 100, 90, height=0.55)
def _p(p):
    mats(p)
    pony_side(p, 4, 86, 0.9, 'mocha', 'manegold', eye='eyeamber')
    p.ellipse(74, 20, 11, 6, 'honey')
    p.circle(82, 20, 3, 'warmglow', lum=0.9)


# ------------------------------------------------------------- the faces

@picture('mayor_face')
def _p(p):
    mats(p)
    pony_face(p, 'cream', 'manegold', 'eyemint', lashes=True)
    p.poly([(40, 160), (120, 112), (132, 124), (56, 172)], 'redcap',
           lum=0.6, grad=0.2)
    p.circle(92, 136, 7, 'honey')
    p.ellipse(92, 40, 30, 7, 'black', lum=0.3)
    p.rect(74, 6, 36, 34, 'black', lum=0.3, gradx=-0.3)
    p.rect(74, 30, 36, 5, 'redcap', lum=0.6)


@picture('barley_face')
def _p(p):
    mats(p)
    pony_face(p, 'peach', 'manebrown', 'eyeamber')
    p.ellipse(92, 42, 48, 10, 'thatch', tex=0.3)
    p.ellipse(92, 30, 26, 16, 'thatch', tex=0.3)
    p.line(36, 106, 20, 116, 'thatch', 0.7, 2)
    p.poly([(52, 150), (132, 150), (140, 160), (44, 160)], 'manebrown',
           lum=0.5)


@picture('hazel_face')
def _p(p):
    mats(p)
    pony_face(p, 'mint', 'manebrown', 'eyeamber', kind='unicorn',
              lashes=True)
    glasses(p, half=True)
    p.poly([(70, 36), (112, 28), (116, 42), (74, 48)], 'white', lum=0.85)
    p.rect(90, 32, 4, 10, 'redcap', lum=0.6)
    p.rect(87, 35, 10, 4, 'redcap', lum=0.6)


@picture('kettle_face')
def _p(p):
    mats(p)
    pony_face(p, 'butter', 'manered', 'eyeblue', lashes=True)
    p.poly([(50, 140), (136, 140), (144, 160), (44, 160)], 'white',
           lum=0.85)
    p.ellipse(96, 40, 34, 14, 'rose', lum=0.7)
    for k in range(5):
        p.circle(70 + k * 12, 32, 3, 'white', lum=0.95)


@picture('quill_face')
def _p(p):
    mats(p)
    pony_face(p, 'lilac', 'manepurple', 'eyeviolet', kind='unicorn')
    glasses(p)
    p.chain([(118, 20), (126, 46)], 1.2, 1.2, 'white', lum=0.8)
    p.poly([(116, 14), (130, 24), (124, 44), (118, 30)], 'white', lum=0.85)
    p.rect(40, 140, 44, 20, 'redcap', lum=0.45, gradx=-0.3)
    p.rect(44, 142, 3, 18, 'honey', lum=0.7)


@picture('tolly_face')
def _p(p):
    mats(p)
    pony_face(p, 'slate', 'manewhite', 'eyeblue', old=True)
    p.chain([(40, 110), (52, 126), (50, 140)], 9, 4, 'manewhite', tex=0.2)
    p.ellipse(90, 40, 32, 8, 'manebrown', lum=0.45)
    p.ellipse(92, 30, 22, 12, 'manebrown')


@picture('granny_face')
def _p(p):
    mats(p)
    pony_face(p, 'lilac', 'manewhite', 'eyeviolet', old=True, lashes=True)
    glasses(p, m='honey')
    p.circle(104, 26, 14, 'manewhite', tex=0.2)
    p.poly([(40, 150), (150, 130), (156, 160), (34, 160)], 'rose',
           lum=0.6, tex=0.3)
    for k in range(6):
        p.line(48 + k * 18, 150 - k * 3, 54 + k * 18, 160, 'rose', 0.35, 1)


@picture('flint_face')
def _p(p):
    mats(p)
    pony_face(p, 'mocha', 'manegold', 'eyeamber', old=True)
    p.ellipse(90, 44, 40, 14, 'honey')
    p.ellipse(90, 34, 30, 20, 'honey')
    p.circle(70, 38, 8, 'tin')
    p.circle(70, 38, 5, 'warmglow', lum=0.95)
    p.chain([(40, 110), (50, 128)], 7, 4, 'manegold')


@picture('nimbus_face')
def _p(p):
    mats(p)
    pony_face(p, 'sky', 'manewhite', 'eyeblue', kind='pegasus', old=True)
    p.ellipse(92, 40, 30, 8, 'tin')
    p.line(92, 34, 92, 4, 'tin', 0.6, 2)
    p.poly([(92, 6), (112, 10), (92, 14)], 'honey', lum=0.7)
    p.poly([(92, 6), (80, 10), (92, 14)], 'tin', lum=0.6)
    p.rect(60, 60, 40, 10, 'manebrown', lum=0.35)
    p.circle(72, 66, 8, 'ice', lum=0.7)
    p.circle(92, 66, 8, 'ice', lum=0.7)


@picture('tortoise_face')
def _p(p):
    mats(p)
    p.ellipse(110, 150, 70, 46, 'shell', tex=0.2)
    for (x, y) in ((86, 126), (118, 120), (140, 140), (100, 150)):
        p.poly([(x - 12, y), (x, y - 10), (x + 12, y), (x + 8, y + 12),
                (x - 8, y + 12)], 'shell', lum=0.45)
    for k in range(5):
        p.chain([(96 + k * 10, 112), (90 + k * 12, 96), (94 + k * 12, 84)],
                2, 1, 'grass')
    p.limb(70, 130, 52, 86, 16, 14, 'moss', tex=0.15)
    p.ellipse(46, 72, 28, 22, 'moss', tex=0.15)
    p.ellipse(42, 70, 8, 5, 'white', lum=0.85)
    p.ellipse(42, 72, 8, 3, 'moss', lum=0.35)
    p.circle(40, 71, 2.5, 'black', lum=0.1)
    p.line(22, 84, 40, 86, 'mouth', 0.3, 1.5)


# ---------------------------------------------------------- creatures

@picture('squirrel', 150, 140)
def _p(p):
    mats(p)
    p.chain([(96, 120), (128, 110), (138, 76), (124, 40), (100, 30)], 18, 24,
            'manered', tex=0.35)
    p.ellipse(80, 104, 26, 32, 'manered', tex=0.1)
    p.ellipse(74, 112, 14, 20, 'cream')
    p.ellipse(62, 66, 22, 20, 'manered')
    p.poly([(56, 50), (60, 30), (70, 48)], 'manered', lum=0.6)
    p.poly([(70, 48), (78, 30), (82, 52)], 'manered', lum=0.5)
    p.circle(56, 64, 6, 'black', lum=0.15)
    p.circle(54, 62, 2, 'white', lum=1.0)
    p.circle(42, 72, 3, 'mouth', lum=0.3)
    p.ellipse(66, 96, 8, 6, 'manered')
    p.circle(60, 98, 7, 'bark')
    for x in (66, 92):
        p.ellipse(x, 134, 12, 5, 'manered')


@picture('bee', 120, 110)
def _p(p):
    mats(p)
    p.ellipse(42, 34, 26, 14, 'glass', lum=0.85, angle=-0.4)
    p.ellipse(78, 30, 26, 14, 'glass', lum=0.8, angle=0.4)
    p.ellipse(62, 64, 34, 26, 'honey')
    for x in (46, 62, 78):
        p.rect(x - 4, 42, 7, 44, 'black', lum=0.25)
    p.poly([(94, 64), (110, 62), (96, 72)], 'black', lum=0.3)
    p.circle(32, 62, 18, 'black', lum=0.3)
    p.circle(26, 58, 6, 'white', lum=0.95)
    p.circle(25, 59, 3.5, 'black', lum=0.1)
    p.line(24, 46, 16, 30, 'black', 0.3, 1.5)
    p.line(32, 44, 34, 28, 'black', 0.3, 1.5)
    p.line(18, 70, 30, 72, 'mouth', 0.4, 1.5)


def bird(p, cx, cy, s=1.0, queen=False):
    def Q(x, y):
        return (cx + x * s, cy + y * s)
    p.poly([Q(30, 10), Q(78, 40), Q(80, 52), Q(34, 26)], 'magpieblue',
           lum=0.45)
    p.ellipse(cx, cy, 34 * s, 24 * s, 'black')
    p.ellipse(cx + 2 * s, cy + 8 * s, 22 * s, 14 * s, 'white')
    p.ellipse(cx + 8 * s, cy - 4 * s, 22 * s, 12 * s, 'magpieblue',
              angle=0.3)
    p.circle(cx - 30 * s, cy - 18 * s, 15 * s, 'black')
    p.circle(cx - 34 * s, cy - 21 * s, 4 * s, 'white', lum=0.95)
    p.circle(cx - 35 * s, cy - 21 * s, 2.4 * s, 'black', lum=0.1)
    p.poly([Q(-42, -16), Q(-62, -12), Q(-42, -9)], 'black', lum=0.35)
    for x in (-6, 8):
        p.line(cx + x * s, cy + 20 * s, cx + x * s, cy + 36 * s, 'black',
               0.3, 2 * s)
    if queen:
        p.poly([Q(-42, -30), Q(-40, -46), Q(-34, -36), Q(-30, -50),
                Q(-25, -36), Q(-20, -46), Q(-18, -30)], 'honey', lum=0.75)
        p.chain([Q(-12, -10), Q(4, 2), Q(-6, 22), Q(10, 36)], 3 * s, 2 * s,
                'redcap')
        p.circle(cx - 24 * s, cy - 6 * s, 3 * s, 'crystal', lum=0.8)


@picture('magpie', 140, 110)
def _p(p):
    mats(p)
    bird(p, 76, 58)


@picture('magpiequeen', 190, 170)
def _p(p):
    mats(p)
    p.ellipse(100, 150, 80, 18, 'bark', tex=0.4)
    for k in range(9):
        p.line(30 + k * 16, 142 + (k % 3) * 4, 46 + k * 16, 156, 'bark',
               0.35, 2)
    for k, m in enumerate(('redcap', 'tin', 'honey', 'crystal', 'sky')):
        p.circle(46 + k * 26, 140 - (k % 2) * 4, 4, m, lum=0.8)
    bird(p, 104, 92, 1.5, queen=True)


@picture('badger', 170, 120)
def _p(p):
    mats(p)
    for x in (60, 120):
        p.limb(x, 80, x, 108, 9, 8, 'velvet')
    p.ellipse(100, 70, 58, 30, 'slate', tex=0.3)
    p.ellipse(44, 74, 30, 22, 'manewhite')
    p.poly([(16, 80), (44, 54), (74, 66), (60, 74), (24, 86)], 'black',
           lum=0.3)
    p.ellipse(28, 70, 10, 5, 'black', lum=0.25, angle=-0.4)
    p.circle(28, 70, 3, 'eyeamber', lum=0.6)
    p.circle(16, 84, 4, 'black', lum=0.15)
    p.ellipse(52, 52, 7, 6, 'black', lum=0.3)
    p.line(20, 92, 34, 94, 'mouth', 0.4, 1.5)


@picture('puffcap', 110, 130)
def _p(p):
    mats(p)
    p.ellipse(55, 104, 22, 24, 'cream')
    p.ellipse(55, 56, 48, 34, 'redcap')
    for (x, y, r) in ((36, 40, 7), (64, 32, 6), (82, 50, 6), (24, 56, 4),
                      (54, 52, 4)):
        p.circle(x, y, r, 'white', lum=0.95)
    p.ellipse(55, 66, 40, 6, 'cream', lum=0.55)
    for s in (-1, 1):
        p.circle(55 + s * 8, 96, 4, 'black', lum=0.1)
        p.circle(54 + s * 8, 94, 1.5, 'white', lum=1.0)
        p.limb(55 + s * 20, 104, 55 + s * 30, 92, 4, 3, 'cream')
    p.line(48, 110, 62, 110, 'mouth', 0.4, 1.5)


@picture('troll', 190, 190)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.limb(95 + s * 28, 140, 95 + s * 32, 180, 16, 14, 'moss', tex=0.2)
        p.ellipse(95 + s * 34, 182, 20, 8, 'moss')
    p.ellipse(95, 110, 58, 54, 'moss', tex=0.3)
    p.ellipse(95, 124, 36, 30, 'manebrown', lum=0.5, tex=0.5)
    for s in (-1, 1):
        p.chain([(95 + s * 50, 82), (95 + s * 70, 120), (95 + s * 60, 150)],
                14, 12, 'moss', tex=0.2)
    p.ellipse(95, 56, 40, 34, 'moss', tex=0.2)
    for k in range(6):
        p.chain([(66 + k * 12, 28), (60 + k * 12, 12)], 3, 1, 'grass')
    p.ellipse(95, 68, 16, 20, 'rose', tex=0.1)
    p.chain([(95, 86), (95, 92)], 2, 4, 'grass')
    for s in (-1, 1):
        p.circle(95 + s * 18, 48, 7, 'white', lum=0.95)
        p.circle(95 + s * 17, 49, 3.5, 'black', lum=0.1)
        p.line(95 + s * 10, 38, 95 + s * 26, 40, 'manebrown', 0.3, 3)
    p.line(78, 90, 112, 90, 'mouth', 0.3, 2)
    p.poly([(84, 90), (88, 98), (92, 90)], 'white', lum=0.9)


@picture('bat', 160, 100)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.poly([(80, 46), (80 + s * 74, 20), (80 + s * 64, 42),
                (80 + s * 54, 36), (80 + s * 46, 58), (80 + s * 30, 52)],
               'berry', lum=0.4, grad=0.2)
        p.poly([(80 + s * 10, 34), (80 + s * 16, 14), (80 + s * 20, 34)],
               'velvet', lum=0.5)
    p.ellipse(80, 54, 16, 22, 'velvet')
    p.circle(80, 40, 13, 'velvet')
    for s in (-1, 1):
        p.circle(80 + s * 5, 38, 3, 'white', lum=0.95)
        p.circle(80 + s * 5, 39, 1.6, 'black', lum=0.1)
    p.poly([(76, 47), (78, 52), (80, 47)], 'white', lum=0.9)


def mole(p, cx, cy, s=1.0, king=False):
    def Q(x, y):
        return (cx + x * s, cy + y * s)
    p.ellipse(cx, cy, 30 * s, 36 * s, 'velvet', tex=0.2)
    p.ellipse(cx, cy + 6 * s, 18 * s, 24 * s, 'slate', lum=0.4)
    p.ellipse(cx, cy - 34 * s, 22 * s, 18 * s, 'velvet')
    p.ellipse(cx, cy - 22 * s, 9 * s, 7 * s, 'rose')
    p.circle(cx, cy - 26 * s, 4 * s, 'manepink')
    for k in (-1, 1):
        p.circle(cx + k * 9 * s, cy - 38 * s, 2 * s, 'black', lum=0.05)
        p.ellipse(cx + k * 26 * s, cy - 4 * s, 12 * s, 8 * s, 'rose',
                  angle=k * 0.5)
        for j in range(3):
            p.line(cx + k * (30 + j * 3) * s, cy - 8 * s,
                   cx + k * (36 + j * 3) * s, cy - 12 * s, 'cream', 0.8, 1)
    if king:
        p.poly([Q(-18, -46), Q(-16, -66), Q(-8, -54), Q(0, -70), Q(8, -54),
                Q(16, -66), Q(18, -46)], 'tin', lum=0.7)
        for x in (-8, 0, 8):
            p.circle(cx + x * s, cy - 50 * s, 2 * s, 'crystal', lum=0.8)
        p.poly([Q(-30, -10), Q(30, -10), Q(36, 30), Q(-36, 30)], 'redcap',
               lum=0.45, gradx=-0.3)
    else:
        p.ellipse(cx, cy - 44 * s, 20 * s, 10 * s, 'honey')
        p.line(cx + 34 * s, cy - 30 * s, cx + 30 * s, cy + 30 * s, 'bark',
               0.5, 3 * s)
        p.poly([Q(24, 28), Q(38, 28), Q(36, 44), Q(26, 44)], 'tin',
               lum=0.6)


@picture('mole', 120, 130)
def _p(p):
    mats(p)
    mole(p, 56, 84)


@picture('moleking', 180, 180)
def _p(p):
    mats(p)
    p.rect(20, 110, 140, 60, 'tin', lum=0.4, gradx=-0.3)
    for x in (40, 140):
        p.circle(x, 170, 10, 'black', lum=0.3)
    mole(p, 90, 110, 1.5, king=True)


@picture('beetle', 150, 110)
def _p(p):
    mats(p)
    for k in range(3):
        for s in (-1, 1):
            p.chain([(60 + k * 16, 64), (60 + k * 18 + s * 4, 84),
                     (54 + k * 20, 100)], 3, 2, 'black')
    p.ellipse(84, 56, 50, 34, 'sky')
    p.line(84, 24, 84, 88, 'black', 0.3, 2)
    p.circle(70, 42, 8, 'white', lum=0.9)
    p.ellipse(30, 66, 20, 18, 'black', lum=0.3)
    for s in (-1, 1):
        p.chain([(20, 58 + s * 8), (6, 54 + s * 18)], 3, 2, 'black')
        p.circle(26, 62 + s * 6, 4, 'white', lum=0.9)
        p.circle(25, 62 + s * 6, 2, 'black', lum=0.1)


@picture('rockling', 140, 140)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.ellipse(70 + s * 22, 124, 18, 12, 'rock', tex=0.2)
    p.ellipse(70, 86, 44, 40, 'rock', tex=0.3)
    p.ellipse(70, 40, 30, 24, 'rock', tex=0.3)
    for (x, y) in ((56, 20), (70, 12), (84, 22)):
        p.poly([(x - 6, y + 10), (x, y - 12), (x + 6, y + 10)], 'crystal',
               lum=0.75)
    for s in (-1, 1):
        p.circle(70 + s * 10, 42, 6, 'crystal', lum=0.95)
        p.circle(70 + s * 10, 42, 2.4, 'white', lum=1.0)
    p.line(62, 56, 78, 56, 'mouth', 0.3, 1.5)
    p.speckle('rock', 0.1, 0.15)


@picture('glowworm', 150, 100)
def _p(p):
    mats(p)
    for k in range(6):
        x = 120 - k * 18
        y = 60 + 10 * math.sin(k)
        p.circle(x, y, 14 - k, 'glowgreen', lum=0.5 + 0.08 * k)
    p.circle(130, 56, 16, 'glowgreen', lum=0.9)
    p.circle(126, 52, 4, 'black', lum=0.1)
    p.circle(136, 52, 4, 'black', lum=0.1)
    p.line(126, 64, 136, 64, 'mouth', 0.4, 1.5)


@picture('goat', 170, 150)
def _p(p):
    mats(p)
    for x in (70, 128):
        p.limb(x, 96, x, 140, 7, 6, 'cream')
        p.ellipse(x, 142, 7, 4, 'hoof')
    p.ellipse(100, 84, 50, 28, 'cream', tex=0.25)
    p.limb(64, 76, 50, 40, 14, 12, 'cream')
    p.ellipse(42, 36, 18, 15, 'cream')
    p.ellipse(28, 46, 10, 9, 'cream')
    p.chain([(48, 24), (62, 8), (78, 14), (74, 32)], 5, 3, 'rock')
    p.chain([(30, 56), (28, 70)], 4, 2, 'manewhite')
    p.ellipse(42, 32, 5, 3, 'eyeamber', lum=0.7)
    p.rect(40, 31, 5, 2, 'black', lum=0.1)
    p.chain([(146, 70), (156, 62)], 4, 2, 'cream')


@picture('snowhare', 130, 120)
def _p(p):
    mats(p)
    p.ellipse(72, 82, 34, 28, 'snowy', tex=0.1)
    p.circle(104, 74, 9, 'snowy')
    p.ellipse(46, 60, 18, 16, 'snowy')
    for s in (0, 8):
        p.ellipse(50 + s, 24, 6, 22, 'snowy', angle=0.1 * s)
        p.ellipse(50 + s, 26, 3, 16, 'rose', lum=0.6, angle=0.1 * s)
    p.circle(40, 58, 4, 'black', lum=0.1)
    p.circle(39, 56, 1.5, 'white', lum=1.0)
    p.circle(30, 66, 2.5, 'rose', lum=0.6)
    for x in (52, 86):
        p.ellipse(x, 108, 14, 5, 'snowy')


@picture('frostsprite', 120, 130)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.ellipse(60 + s * 26, 50, 24, 14, 'ice', lum=0.85, angle=s * -0.6)
    p.ellipse(60, 76, 12, 22, 'frost')
    p.circle(60, 46, 14, 'frost')
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.4
        p.line(60, 36, 60 + 20 * math.cos(a), 36 + 20 * math.sin(a), 'ice',
               0.9, 2)
    for s in (-1, 1):
        p.circle(60 + s * 5, 46, 3, 'ice', lum=0.2)
    p.line(55, 54, 65, 54, 'mouth', 0.4, 1)
    for k in range(10):
        r = random.Random(k)
        p.circle(r.uniform(10, 110), r.uniform(10, 120), 1.5, 'white',
                 lum=1.0)


@picture('snowbear', 190, 180)
def _p(p):
    mats(p)
    for s in (-1, 1):
        p.limb(95 + s * 36, 120, 95 + s * 40, 170, 18, 16, 'snowy')
        p.ellipse(95 + s * 42, 172, 20, 8, 'snowy')
    p.ellipse(95, 104, 62, 56, 'snowy', tex=0.15)
    for s in (-1, 1):
        p.chain([(95 + s * 50, 80), (95 + s * 74, 60), (95 + s * 80, 40)],
                16, 14, 'snowy')
    p.ellipse(95 + 80, 34, 16, 14, 'snowy')
    p.line(165, 30, 178, 26, 'bark', 0.4, 2)
    p.ellipse(95, 50, 36, 32, 'snowy')
    for s in (-1, 1):
        p.circle(95 + s * 28, 24, 10, 'snowy')
        p.circle(95 + s * 28, 24, 5, 'rose', lum=0.5)
        p.circle(95 + s * 13, 44, 4, 'black', lum=0.1)
    p.ellipse(95, 62, 14, 10, 'cream')
    p.circle(95, 58, 5, 'black', lum=0.1)
    p.line(86, 72, 104, 72, 'mouth', 0.3, 2)


def drake(p, cx, cy, s=1.0):
    def Q(x, y):
        return (cx + x * s, cy + y * s)
    for side, lum in ((-1, 0.55), (1, 0.7)):
        p.poly([Q(side * 8, -20), Q(side * 70, -64), Q(side * 64, -36),
                Q(side * 78, -24), Q(side * 56, -12), Q(side * 66, 4),
                Q(side * 30, -2)], 'ice', lum=lum, grad=0.3)
        for k in range(3):
            p.line(cx + side * 10 * s, cy - 18 * s,
                   cx + side * (60 + k * 6) * s, cy + (-50 + k * 24) * s,
                   'frost', 0.4, 1.5 * s)
    p.chain([Q(20, 30), Q(50, 46), Q(66, 34), Q(72, 18)], 10 * s, 3 * s,
            'frost')
    p.poly([Q(70, 22), Q(82, 10), Q(78, 26)], 'ice', lum=0.8)
    p.ellipse(cx, cy + 20 * s, 34 * s, 30 * s, 'frost', tex=0.1)
    p.ellipse(cx - 4 * s, cy + 26 * s, 20 * s, 22 * s, 'snowy', lum=0.85)
    for k in range(4):
        p.line(cx - 18 * s, cy + (14 + k * 8) * s, cx + 10 * s,
               cy + (14 + k * 8) * s, 'frost', 0.6, 1)
    for x in (-20, 16):
        p.ellipse(cx + x * s, cy + 50 * s, 12 * s, 7 * s, 'frost')
    p.limb(cx - 6 * s, cy - 6 * s, cx - 14 * s, cy - 30 * s, 12 * s,
           10 * s, 'frost')
    p.ellipse(cx - 18 * s, cy - 42 * s, 24 * s, 20 * s, 'frost')
    p.ellipse(cx - 36 * s, cy - 34 * s, 14 * s, 10 * s, 'frost')
    for k in (-1, 1):
        p.poly([Q(-10 + k * 8, -58), Q(-4 + k * 14, -82),
                Q(-2 + k * 8, -56)], 'ice', lum=0.85)
    p.ellipse(cx - 20 * s, cy - 44 * s, 7 * s, 9 * s, 'white', lum=0.95)
    p.ellipse(cx - 22 * s, cy - 43 * s, 5 * s, 7 * s, 'ice', lum=0.6)
    p.circle(cx - 23 * s, cy - 42 * s, 2.5 * s, 'black', lum=0.1)
    p.circle(cx - 24 * s, cy - 46 * s, 1.5 * s, 'white', lum=1.0)
    p.circle(cx - 44 * s, cy - 36 * s, 1.5 * s, 'mouth', lum=0.3)
    p.line(cx - 46 * s, cy - 28 * s, cx - 32 * s, cy - 28 * s, 'mouth', 0.4,
           1.2 * s)


@picture('drake', 190, 180)
def _p(p):
    mats(p)
    drake(p, 96, 104, 1.1)
    p.line(86, 70, 92, 112, 'manewhite', 0.6, 1.2)
    p.ellipse(92, 116, 7, 9, 'crystal', lum=0.75)


def hedgehog(p, cx, cy, s=1.0):
    for k in range(40):
        a = math.pi * (0.95 + 1.1 * k / 40)
        r = random.Random(k).uniform(0.9, 1.15)
        p.poly([(cx + 40 * s * math.cos(a - 0.1),
                 cy + 32 * s * math.sin(a - 0.1)),
                (cx + 58 * r * s * math.cos(a),
                 cy + 46 * r * s * math.sin(a)),
                (cx + 40 * s * math.cos(a + 0.1),
                 cy + 32 * s * math.sin(a + 0.1))], 'manebrown',
               lum=0.4 + 0.25 * random.Random(k + 99).random())
    p.ellipse(cx, cy, 44 * s, 34 * s, 'manebrown', tex=0.4)
    p.ellipse(cx - 42 * s, cy + 12 * s, 18 * s, 14 * s, 'peach')
    p.circle(cx - 58 * s, cy + 14 * s, 4 * s, 'black', lum=0.1)
    p.circle(cx - 42 * s, cy + 6 * s, 3.5 * s, 'black', lum=0.1)
    p.circle(cx - 43 * s, cy + 5 * s, 1.2 * s, 'white', lum=1.0)
    for x in (-24, 20):
        p.ellipse(cx + x * s, cy + 32 * s, 9 * s, 5 * s, 'peach')


@picture('hedgehog', 140, 110)
def _p(p):
    mats(p)
    hedgehog(p, 78, 64, 0.9)


@picture('thornhog', 200, 170)
def _p(p):
    mats(p)
    hedgehog(p, 112, 100, 1.5)
    for k in range(5):
        p.circle(60 + k * 22, 60 - (k % 2) * 10, 5, 'berry', lum=0.6)


@picture('tortoise', 120, 80, height=0.45)
def _p(p):
    mats(p)
    p.ellipse(66, 46, 44, 30, 'shell', tex=0.2)
    for (x, y) in ((50, 36), (74, 30), (90, 44), (62, 52)):
        p.poly([(x - 10, y), (x, y - 8), (x + 10, y), (x + 6, y + 9),
                (x - 6, y + 9)], 'shell', lum=0.45)
    for k in range(4):
        p.chain([(52 + k * 10, 20), (48 + k * 12, 6)], 2, 1, 'grass')
    p.ellipse(66, 70, 46, 6, 'moss')
    p.limb(26, 56, 14, 44, 8, 7, 'moss')
    p.ellipse(12, 40, 11, 9, 'moss')
    p.circle(8, 38, 2, 'black', lum=0.1)
    for x in (38, 92):
        p.ellipse(x, 72, 8, 6, 'moss')


# --------------------------------------------------------- things about

@picture('tree', 110, 170, height=1.4)
def _p(p):
    mats(p)
    p.limb(55, 170, 55, 90, 9, 6, 'bark', tex=0.3)
    for (x, y, r) in ((55, 50, 34), (30, 74, 26), (82, 72, 26),
                      (55, 86, 26), (42, 30, 20), (70, 28, 20)):
        p.circle(x, y, r, 'leaf', tex=0.35)
    p.speckle('leaf', 0.12, 0.15)


@picture('appletree', 110, 150, height=1.1)
def _p(p):
    mats(p)
    p.limb(55, 150, 55, 80, 8, 6, 'bark', tex=0.3)
    for (x, y, r) in ((55, 48, 32), (30, 66, 24), (80, 64, 24),
                      (55, 78, 22)):
        p.circle(x, y, r, 'leaf', tex=0.35)
    rng = random.Random(4)
    for _ in range(12):
        p.circle(rng.uniform(22, 88), rng.uniform(26, 86), 3.5, 'redcap',
                 lum=0.75)
    for k in range(6):
        p.circle(20 + k * 14, 40 + (k % 3) * 18, 2.5, 'rose', lum=0.9)


@picture('bigoak', 190, 200, height=1.7)
def _p(p):
    mats(p)
    p.limb(95, 200, 95, 100, 22, 14, 'bark', tex=0.35)
    p.limb(95, 130, 40, 90, 8, 5, 'bark')
    p.limb(95, 120, 150, 84, 8, 5, 'bark')
    for (x, y, r) in ((95, 56, 50), (44, 80, 36), (148, 76, 36),
                      (60, 34, 30), (130, 34, 30), (95, 96, 34)):
        p.circle(x, y, r, 'leaf', tex=0.35)
    rng = random.Random(9)
    for _ in range(14):
        x, y = rng.uniform(30, 160), rng.uniform(20, 110)
        p.line(x, y, x + rng.uniform(-4, 4), y + 14, 'redcap', 0.7, 2)
    for _ in range(10):
        p.circle(rng.uniform(30, 160), rng.uniform(20, 110), 2.5, 'tin',
                 lum=0.95)
    p.ellipse(95, 30, 30, 10, 'bark', tex=0.5)


@picture('snowpine', 100, 170, height=1.4)
def _p(p):
    mats(p)
    p.limb(50, 170, 50, 140, 6, 5, 'bark')
    for k in range(5):
        y = 140 - k * 26
        w = 46 - k * 8
        p.poly([(50 - w, y), (50, y - 40), (50 + w, y)], 'moss', lum=0.45,
               grad=0.3)
        p.poly([(50 - w + 4, y - 4), (50, y - 40), (50 + w - 6, y - 8),
                (50, y - 18)], 'snowy', lum=0.85)


@picture('flowers', 100, 50, height=0.25)
def _p(p):
    mats(p)
    rng = random.Random(3)
    for _ in range(18):
        x, y = rng.uniform(8, 92), rng.uniform(20, 46)
        p.line(x, y, x, y + 10, 'leaf', 0.6, 1.5)
        p.circle(x, y, 4, rng.choice(['rose', 'butter', 'lilac', 'white',
                                      'sky']), lum=0.75)
        p.circle(x, y, 1.5, 'honey', lum=0.9)


@picture('flowerbed', 120, 60, height=0.3)
def _p(p):
    mats(p)
    p.rect(8, 36, 104, 22, 'bark', lum=0.45, gradx=-0.3)
    rng = random.Random(5)
    for _ in range(26):
        x, y = rng.uniform(12, 108), rng.uniform(10, 36)
        p.line(x, y, x, y + 10, 'leaf', 0.6, 1.5)
        p.circle(x, y, 4.5, rng.choice(['rose', 'butter', 'manepink',
                                        'lilac']), lum=0.75)


@picture('mushrooms', 120, 50, height=0.25)
def _p(p):
    mats(p)
    for k in range(9):
        x = 10 + k * 12.5
        y = 30 + 8 * math.sin(k * 1.7)
        p.limb(x, y + 14, x, y, 3, 3, 'cream')
        p.ellipse(x, y, 8, 5, 'white')


@picture('well', 100, 110, height=0.7)
def _p(p):
    mats(p)
    p.ellipse(50, 88, 38, 14, 'rock', tex=0.3)
    p.rect(12, 70, 76, 20, 'rock', lum=0.5, gradx=-0.3, tex=0.3)
    p.ellipse(50, 70, 38, 10, 'rock', lum=0.6)
    p.ellipse(50, 70, 30, 7, 'water', lum=0.3)
    for x in (16, 84):
        p.rect(x - 3, 20, 6, 52, 'bark', lum=0.5, gradx=-0.3)
    p.poly([(4, 24), (50, 2), (96, 24)], 'roof', lum=0.55, grad=0.3)
    p.ellipse(50, 14, 30, 6, 'grass', lum=0.5, tex=0.4)
    p.line(50, 24, 50, 54, 'thatch', 0.5, 1.5)
    p.rect(44, 54, 12, 10, 'bark', lum=0.5)


@picture('signpost', 70, 120, height=0.7)
def _p(p):
    mats(p)
    p.rect(32, 30, 6, 90, 'bark', lum=0.5, gradx=-0.4)
    p.poly([(6, 16), (54, 16), (64, 24), (54, 32), (6, 32)], 'bark',
           lum=0.65, grad=-0.3)
    p.poly([(64, 42), (14, 42), (4, 50), (14, 58), (64, 58)], 'bark',
           lum=0.6, grad=-0.3)
    for y in (24, 50):
        p.line(16, y, 48, y, 'black', 0.2, 1)
    p.circle(30, 12, 6, 'leaf')


@picture('basket', 90, 60, height=0.35)
def _p(p):
    mats(p)
    p.poly([(10, 24), (80, 24), (74, 58), (16, 58)], 'thatch', lum=0.6,
           gradx=-0.3, tex=0.3)
    for y in range(28, 58, 6):
        p.line(12, y, 78, y, 'thatch', 0.35, 1)
    p.rect(8, 18, 74, 8, 'thatch', lum=0.7)
    p.rect(14, 12, 62, 8, 'redcap', lum=0.6)
    for x in range(18, 76, 12):
        p.rect(x, 12, 6, 8, 'white', lum=0.9)


@picture('basket_open', 90, 60, height=0.35)
def _p(p):
    mats(p)
    p.poly([(10, 24), (80, 24), (74, 58), (16, 58)], 'thatch', lum=0.6,
           gradx=-0.3, tex=0.3)
    p.ellipse(45, 24, 35, 6, 'shadow', lum=0.1)


@picture('stump', 100, 70, height=0.4)
def _p(p):
    mats(p)
    p.rect(18, 20, 64, 46, 'bark', lum=0.5, gradx=-0.4, tex=0.3)
    p.ellipse(50, 20, 32, 9, 'thatch', lum=0.65)
    p.ellipse(50, 20, 22, 6, 'bark', lum=0.35)
    p.ellipse(50, 20, 12, 3, 'shadow', lum=0.1)
    p.ellipse(50, 66, 40, 6, 'moss')
    p.circle(60, 18, 2, 'tin', lum=1.0)


@picture('bridge', 160, 70, height=0.5)
def _p(p):
    mats(p)
    p.poly([(4, 66), (30, 30), (130, 30), (156, 66), (136, 66), (120, 44),
            (40, 44), (24, 66)], 'rock', lum=0.55, gradx=-0.2, tex=0.3)
    p.rect(30, 22, 100, 10, 'bark', lum=0.6)
    for x in range(34, 130, 12):
        p.line(x, 22, x, 32, 'black', 0.2, 1)


@picture('minecart', 110, 80, height=0.45)
def _p(p):
    mats(p)
    p.poly([(8, 16), (102, 16), (92, 60), (18, 60)], 'tin', lum=0.5,
           gradx=-0.4, tex=0.15)
    for x in (22, 88):
        p.circle(x, 68, 10, 'black', lum=0.3)
        p.circle(x, 68, 4, 'tin', lum=0.7)
    p.ellipse(55, 16, 46, 6, 'rock', lum=0.4, tex=0.4)
    p.rect(6, 76, 98, 3, 'tin', lum=0.4)


@picture('crystal', 90, 90, height=0.5)
def _p(p):
    mats(p)
    for (x, h, w) in ((30, 60, 10), (46, 80, 13), (62, 54, 9), (20, 36, 7),
                      (72, 34, 7)):
        p.poly([(x - w, 90), (x - w * 0.6, 90 - h * 0.85), (x, 90 - h),
                (x + w * 0.6, 90 - h * 0.85), (x + w, 90)], 'crystal',
               lum=0.7, gradx=-0.5)
        p.line(x, 90 - h, x, 88, 'white', 0.9, 1)


@picture('throne', 120, 100, height=0.6)
def _p(p):
    mats(p)
    p.rect(14, 40, 92, 52, 'tin', lum=0.4, gradx=-0.3)
    p.rect(26, 52, 68, 20, 'redcap', lum=0.5)
    for x in (24, 96):
        p.circle(x, 94, 8, 'black', lum=0.3)


@picture('hut', 130, 120, height=0.85)
def _p(p):
    mats(p)
    p.rect(14, 46, 102, 72, 'bark', lum=0.5, gradx=-0.3, tex=0.3)
    for y in range(50, 118, 9):
        p.line(14, y, 116, y, 'bark', 0.3, 1)
    p.poly([(2, 50), (65, 6), (128, 50)], 'snowy', lum=0.8, grad=0.2)
    p.rect(50, 74, 30, 44, 'bark', lum=0.35)
    p.rect(88, 62, 18, 16, 'warmglow', lum=0.7)
    p.line(65, 6, 65, -10, 'tin', 0.6, 2)
    p.poly([(65, -8), (84, -4), (65, 0)], 'honey', lum=0.7)
    p.rect(98, 14, 10, 30, 'rock', lum=0.5)


@picture('crate', 90, 70, height=0.4)
def _p(p):
    mats(p)
    p.rect(8, 14, 74, 54, 'bark', lum=0.55, gradx=-0.3, tex=0.2)
    p.line(8, 14, 82, 68, 'bark', 0.35, 3)
    p.line(82, 14, 8, 68, 'bark', 0.35, 3)
    p.ellipse(45, 14, 40, 6, 'snowy', lum=0.9)


@picture('cairn', 80, 90, height=0.5)
def _p(p):
    mats(p)
    for (x, y, rx, ry) in ((40, 80, 34, 10), (40, 64, 26, 9), (40, 48, 20, 8),
                           (40, 34, 14, 7), (40, 22, 9, 6)):
        p.ellipse(x, y, rx, ry, 'rock', tex=0.2)
    p.ellipse(40, 16, 8, 3, 'snowy', lum=0.9)
    p.rect(48, 56, 24, 12, 'bark', lum=0.55)


@picture('icicles', 120, 120, height=0.9)
def _p(p):
    mats(p)
    rng = random.Random(7)
    for k in range(11):
        x = 6 + k * 10.8
        h = rng.uniform(40, 110)
        p.poly([(x - 5, 0), (x + 5, 0), (x, h)], 'ice', lum=0.75,
               gradx=-0.4)
    for k in range(6):
        x = 12 + k * 20
        h = rng.uniform(20, 40)
        p.poly([(x - 7, 120), (x + 7, 120), (x, 120 - h)], 'ice', lum=0.65)


@picture('hoard', 130, 70, height=0.4)
def _p(p):
    mats(p)
    p.ellipse(65, 56, 60, 18, 'tin', tex=0.5)
    rng = random.Random(12)
    for _ in range(24):
        p.circle(rng.uniform(14, 116), rng.uniform(42, 66), rng.uniform(2, 5),
                 rng.choice(['honey', 'tin', 'crystal', 'ice', 'redcap']),
                 lum=0.8)
    for k in range(4):
        p.circle(40 + k * 16, 34 + (k % 2) * 4, 3, 'rose', lum=0.8)


@picture('berries', 90, 50, height=0.25)
def _p(p):
    mats(p)
    p.poly([(14, 22), (76, 22), (70, 48), (20, 48)], 'thatch', lum=0.55,
           gradx=-0.3, tex=0.3)
    for k in range(12):
        p.circle(18 + (k % 6) * 11, 18 + (k // 6) * 6, 4, 'berry', lum=0.6)


@picture('berrybush', 110, 90, height=0.6)
def _p(p):
    mats(p)
    for (x, y, r) in ((55, 50, 34), (28, 62, 24), (82, 60, 24)):
        p.circle(x, y, r, 'moss', tex=0.4)
    rng = random.Random(6)
    for _ in range(26):
        x, y = rng.uniform(14, 96), rng.uniform(24, 80)
        p.circle(x, y, 3, rng.choice(['berry', 'berry', 'redcap']),
                 lum=0.6)
    for _ in range(14):
        x, y = rng.uniform(14, 96), rng.uniform(24, 80)
        p.line(x, y, x + 3, y - 3, 'cream', 0.8, 1)


# --------------------------------------------------- textures: Thistledown

def noise(seed, a, b, octaves=((4, 0.5), (16, 0.5)), lo=0.8, hi=1.15):
    rng = random.Random(seed)
    n = fbm(rng, octaves)
    return [scale(mix(a, b, v), lo + (hi - lo) * v) for v in n]


def timber_plaster(seed, plaster='#ece0c8', beam='#5a3a20'):
    rng = random.Random(seed)
    px = noise(seed, scale(plaster, 0.9), plaster, lo=0.92, hi=1.05)

    def bar(x0, y0, x1, y1, w=3):
        steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for k in range(steps):
            x = x0 + (x1 - x0) * k / max(1, steps - 1)
            y = y0 + (y1 - y0) * k / max(1, steps - 1)
            for dx in range(w):
                for dy in range(w):
                    xi, yi = int(x + dx - w // 2), int(y + dy - w // 2)
                    if 0 <= xi < T and 0 <= yi < T:
                        px[yi * T + xi] = scale(beam, 0.85 +
                                                0.3 * rng.random())
    for y in (1, 31, 62):
        bar(0, y, 63, y)
    for x in (1, 62):
        bar(x, 0, x, 63)
    bar(4, 31, 30, 4)
    bar(34, 4, 60, 31)
    return px


def window(px, x0, y0, w, h, lit=False, box=True):
    for y in range(y0 - 2, y0 + h + 2):
        for x in range(x0 - 2, x0 + w + 2):
            px[y * T + x] = rgb('#4a2e18')
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            glass = mix('#ffe8a0', '#f0a040', (y - y0) / h) if lit else \
                mix('#a8d0e8', '#486a8a', (y - y0) / h)
            if x == x0 + w // 2 or y == y0 + h // 2:
                glass = rgb('#4a2e18')
            px[y * T + x] = glass
    if box:
        rng = random.Random(x0 * 7 + y0)
        for x in range(x0 - 3, x0 + w + 3):
            for y in range(y0 + h + 2, y0 + h + 6):
                px[y * T + x] = rgb('#6a3a1a')
            for k in range(2):
                if rng.random() < 0.6:
                    y = y0 + h + rng.randint(-1, 2)
                    px[y * T + x] = rgb(rng.choice(['#ff7aa8', '#ffd040',
                                                    '#c070ff', '#ffffff',
                                                    '#60c040']))
    return px


@texture('cottage_a')
def _t():
    px = timber_plaster(901, '#f0e4cc')
    return window(px, 22, 36, 20, 16)


@texture('cottage_b')
def _t():
    px = timber_plaster(902, '#f4d8d0', '#6a4028')
    window(px, 8, 38, 14, 14, lit=True)
    return window(px, 42, 38, 14, 14)


def shopfront(seed, plaster, sign, icon):
    px = timber_plaster(seed, plaster)
    p = P(seed)
    p.rect(10, 6, 44, 20, 'bark', lum=0.6, gradx=-0.3)
    p.rect(12, 8, 40, 16, sign, lum=0.6)
    icon(p)
    p.rect(22, 34, 20, 30, 'bark', lum=0.45, gradx=-0.3)
    p.circle(38, 50, 1.5, 'honey', lum=0.9)
    overlay(px, p)
    window(px, 4, 38, 12, 12, lit=True, box=False)
    window(px, 48, 38, 12, 12, lit=True, box=False)
    return px


@texture('sb_hall')
def _t():
    def icon(p):
        p.poly([(26, 22), (32, 10), (38, 22)], 'honey', lum=0.8)
        p.rect(24, 20, 16, 3, 'honey', lum=0.8)
    return shopfront(910, '#e8e0f0', 'sky', icon)


@texture('sb_shop')
def _t():
    def icon(p):
        p.circle(26, 16, 5, 'redcap', lum=0.7)
        p.line(26, 11, 27, 8, 'bark', 0.4, 1)
        p.poly([(34, 20), (42, 20), (40, 12), (36, 12)], 'thatch', lum=0.7)
    return shopfront(911, '#f0e8c8', 'butter', icon)


@texture('sb_clinic')
def _t():
    def icon(p):
        p.rect(29, 9, 6, 14, 'redcap', lum=0.7)
        p.rect(25, 13, 14, 6, 'redcap', lum=0.7)
    return shopfront(912, '#e0f0e4', 'white', icon)


@texture('sb_kettle')
def _t():
    def icon(p):
        p.ellipse(32, 17, 9, 6, 'tin')
        p.line(40, 16, 46, 11, 'tin', 0.6, 2)
        p.rect(30, 9, 4, 3, 'tin', lum=0.7)
        p.line(36, 8, 38, 4, 'white', 0.9, 1)
    return shopfront(913, '#f8e0c8', 'rose', icon)


@texture('sb_library')
def _t():
    def icon(p):
        p.poly([(22, 12), (32, 14), (32, 22), (22, 20)], 'white', lum=0.9)
        p.poly([(42, 12), (32, 14), (32, 22), (42, 20)], 'white', lum=0.8)
        p.line(32, 14, 32, 22, 'bark', 0.3, 1)
    return shopfront(914, '#e8e0d0', 'lilac', icon)


@texture('sb_tower')
def _t():
    rng = random.Random(920)
    n = fbm(rng)
    px = []
    for y in range(T):
        for x in range(T):
            row = y // 8
            off = 8 if row % 2 else 0
            edge = (y % 8 == 0) or ((x + off) % 16 == 0)
            c = scale('#c8bca8', 0.8 + 0.3 * n[y * T + x])
            px.append(scale(c, 0.55) if edge else c)
    p = P(921)
    p.ellipse(32, 24, 14, 16, 'shadow', lum=0.1)
    p.rect(18, 24, 28, 22, 'shadow', lum=0.1)
    p.poly([(22, 40), (24, 22), (32, 14), (40, 22), (42, 40)], 'honey',
           lum=0.6, gradx=-0.4)
    p.ellipse(32, 40, 11, 3, 'honey', lum=0.45)
    p.circle(32, 43, 2.5, 'honey', lum=0.4)
    p.line(32, 10, 32, 15, 'tin', 0.5, 1)
    overlay(px, p)
    for x in range(10, 54):
        px[52 * T + x] = rgb('#6a5a4a')
    return px


@texture('sb_gate')
def _t():
    px = hedge_px(930)
    p = P(931)
    p.ellipse(32, 18, 20, 16, 'bark', lum=0.45)
    p.rect(12, 18, 40, 46, 'bark', lum=0.45)
    p.ellipse(32, 19, 16, 13, 'shadow', lum=0.15)
    p.rect(16, 19, 32, 45, 'shadow', lum=0.15)
    for x in range(18, 48, 7):
        p.rect(x, 28, 4, 36, 'thatch', lum=0.6, gradx=-0.3)
    p.rect(16, 34, 32, 3, 'thatch', lum=0.5)
    p.rect(16, 52, 32, 3, 'thatch', lum=0.5)
    for k in range(6):
        a = math.pi + k * math.pi / 5
        p.circle(32 + 20 * math.cos(a), 18 + 16 * math.sin(a), 2.5, 'rose',
                 lum=0.8)
    return overlay(px, p)


def hedge_px(seed):
    rng = random.Random(seed)
    n = fbm(rng, ((8, 0.4), (16, 0.35), (32, 0.25)))
    px = [scale(mix('#1e4a16', '#5a9a34', v), 0.75 + 0.45 * v) for v in n]
    for _ in range(40):
        x, y = rng.randrange(T), rng.randrange(T)
        px[y * T + x] = rgb('#a8e070')
    return px


@texture('hedge')
def _t():
    px = hedge_px(940)
    rng = random.Random(941)
    for _ in range(14):
        x, y = rng.randrange(1, T - 1), rng.randrange(1, T - 1)
        c = rgb(rng.choice(['#ffffff', '#ffd0e0', '#fff0a0']))
        for (dx, dy) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            px[(y + dy) * T + x + dx] = c
    return px


@texture('sb_grass')
def _t():
    rng = random.Random(950)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#3e7a26', '#7ab848', v), 0.85 + 0.25 * rng.random())
          for v in n]
    for _ in range(30):
        x, y = rng.randrange(T), rng.randrange(T)
        px[y * T + x] = rgb(rng.choice(['#ffffff', '#ffe070', '#ffa0c0']))
    return px


@texture('sb_meadow')
def _t():
    rng = random.Random(951)
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    px = [scale(mix('#6a9a52', '#a8cc80', v), 0.9 + 0.15 * rng.random())
          for v in n]
    for _ in range(40):
        x, y = rng.randrange(1, T - 1), rng.randrange(1, T - 1)
        c = rgb(rng.choice(['#ffffff', '#ffe8a0', '#ffc0d8', '#d8c0ff']))
        for (dx, dy) in ((0, 0), (1, 0), (0, 1)):
            px[(y + dy) * T + x + dx] = c
    return px


@texture('sb_frame')
def _t():
    rng = random.Random(952)
    px = []
    for y in range(T):
        for x in range(T):
            grain = math.sin(x / 3.0 + 2 * math.sin(y / 9.0)) * 0.5 + 0.5
            px.append(scale(mix('#8a4a3a', '#c07a5a', grain),
                            0.85 + 0.2 * rng.random()))
    for k in range(4):
        cx, cy = 8 + k * 16, 8 + (k % 2) * 48
        for a in range(5):
            t = a * math.tau / 5
            for r in range(3):
                x = int(cx + (r + 1) * math.cos(t)) % T
                y = int(cy + (r + 1) * math.sin(t)) % T
                px[y * T + x] = rgb('#ffb0c8')
        px[cy * T + cx] = rgb('#ffe070')
    return px


# ----------------------------------------------- textures: the Whisperwood

def trunks(seed, base, leaf):
    rng = random.Random(seed)
    n = fbm(rng, ((8, 0.5), (16, 0.3), (32, 0.2)))
    px = [scale(mix('#0e1e0a', leaf, v), 0.6 + 0.5 * v) for v in n]
    for _ in range(3):
        x0 = rng.randrange(T)
        w = rng.randint(6, 12)
        for y in range(T):
            for dx in range(w):
                x = (x0 + dx) % T
                bark = math.sin((dx + y * 0.15) * 1.7) * 0.5 + 0.5
                c = scale(base, 0.55 + 0.45 * bark * (1 - abs(dx - w / 2) /
                                                      w))
                if y < 28 + 10 * n[y * T + x]:
                    continue
                px[y * T + x] = c
    for y in range(T):
        for x in range(T):
            if y < 30 and n[y * T + x] > 0.5:
                px[y * T + x] = scale(leaf, 0.7 + 0.6 * n[y * T + x])
    return px


@texture('woodwall')
def _t():
    return trunks(960, '#6a4a2a', '#3e7a2a')


@texture('woodwall_b')
def _t():
    px = trunks(961, '#7a5a3a', '#4a8a30')
    rng = random.Random(962)
    for _ in range(10):
        x, y = rng.randrange(T), rng.randrange(40, T)
        px[y * T + x] = rgb('#ff90b8')
    return px


@texture('sb_moss')
def _t():
    rng = random.Random(963)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#2a4a1a', '#5a8a36', v), 0.85 + 0.2 * rng.random())
          for v in n]
    for _ in range(24):
        x, y = rng.randrange(T), rng.randrange(T)
        px[y * T + x] = rgb(rng.choice(['#e8e0c0', '#ff90b8', '#a07a40']))
    return px


@texture('reeds')
def _t():
    rng = random.Random(964)
    px = []
    for y in range(T):
        for x in range(T):
            wave = math.sin((x + 3 * math.sin(y / 6.0)) / 5.0)
            px.append(scale('#3a6a8a', 0.75 + 0.25 * wave))
    for _ in range(26):
        x = rng.randrange(T)
        top = rng.randint(4, 30)
        for y in range(top, T):
            px[y * T + x] = scale('#5a8a2a', 0.7 + 0.4 * rng.random())
        if rng.random() < 0.5:
            for y in range(top, top + 6):
                for dx in (0, 1):
                    px[y * T + (x + dx) % T] = rgb('#5a3418')
    return px


@texture('planks')
def _t():
    rng = random.Random(965)
    px = []
    for y in range(T):
        for x in range(T):
            board = y // 8
            c = scale('#9a6a3a', 0.8 + 0.08 * (board % 3) +
                      0.1 * rng.random())
            if y % 8 == 0:
                c = scale(c, 0.5)
            px.append(c)
    return px


@texture('fallen_log')
def _t():
    px = trunks(966, '#6a4a2a', '#3e7a2a')
    p = P(967)
    p.limb(-6, 44, 70, 38, 14, 13, 'bark', tex=0.35)
    p.ellipse(58, 38, 8, 13, 'thatch', lum=0.7)
    p.ellipse(58, 38, 4, 7, 'bark', lum=0.4)
    for x in range(4, 50, 9):
        p.line(x, 30, x + 4, 50, 'bark', 0.3, 1)
    p.limb(20, 30, 10, 12, 3, 1, 'bark')
    p.circle(10, 12, 5, 'leaf')
    return overlay(px, p)


def arch(px, seed, rim='bark', path='#7a6a4a'):
    """An opening through a wall, with the path beyond."""
    p = P(seed)
    p.ellipse(32, 30, 22, 24, 'shadow', lum=0.15)
    p.rect(10, 30, 44, 34, 'shadow', lum=0.15)
    overlay(px, p)
    for y in range(44, T):
        for x in range(12, 52):
            px[y * T + x] = scale(path, 0.7 + 0.3 * (y - 44) / 20)
    return px


@texture('log_open')
def _t():
    return arch(trunks(968, '#6a4a2a', '#3e7a2a'), 969, path='#5a7a3a')


@texture('mine_mouth')
def _t():
    rng = random.Random(970)
    n = fbm(rng)
    px = [scale(mix('#4a7a2a', '#7a6a4a', v), 0.8 + 0.3 * v) for v in n]
    p = P(971)
    p.rect(8, 10, 48, 54, 'shadow', lum=0.08)
    for x in (6, 54):
        p.rect(x, 10, 6, 54, 'bark', lum=0.55, gradx=-0.3)
    p.rect(4, 6, 56, 8, 'bark', lum=0.6)
    p.rect(14, 24, 36, 10, 'thatch', lum=0.7)
    p.line(18, 29, 46, 29, 'black', 0.2, 1)
    for x in (20, 30, 40):
        p.rect(x, 50, 2, 14, 'tin', lum=0.5)
    return overlay(px, p)


# ------------------------------------------------- textures: the old mine

def rock(seed, base='#6a5e50', dark='#2a241e'):
    rng = random.Random(seed)
    n = fbm(rng, ((4, 0.4), (8, 0.35), (32, 0.25)))
    px = [scale(mix(dark, base, v), 0.8 + 0.3 * v) for v in n]
    return cracks(px, seed + 1, 3, '#1a1612')


@texture('mine_wall')
def _t():
    return rock(980)


@texture('mine_timber')
def _t():
    px = rock(981)
    p = P(982)
    for x in (6, 52):
        p.rect(x, 8, 7, 56, 'bark', lum=0.55, gradx=-0.3, tex=0.2)
    p.rect(2, 4, 60, 8, 'bark', lum=0.6, tex=0.2)
    p.circle(32, 22, 4, 'tin', lum=0.4)
    p.circle(32, 22, 2.5, 'warmglow', lum=0.85)
    overlay(px, p)
    glow_at(px, 32, 22, 16, '#ffb040', 0.4)
    return px


@texture('mine_ore')
def _t():
    px = rock(983)
    rng = random.Random(984)
    for _ in range(7):
        cx, cy = rng.randrange(6, 58), rng.randrange(6, 58)
        col = rng.choice(['#ff80c8', '#a0e0ff', '#ffe070'])
        for _ in range(6):
            x, y = cx + rng.randint(-2, 2), cy + rng.randint(-2, 2)
            px[y * T + x] = rgb(col)
        glow_at(px, cx, cy, 5, col, 0.4)
    return px


@texture('mine_door')
def _t():
    px = rock(985)
    p = P(986)
    for x in (8, 50):
        p.rect(x, 6, 7, 58, 'bark', lum=0.55)
    p.rect(4, 4, 56, 7, 'bark', lum=0.6)
    p.rect(15, 11, 35, 53, 'bark', lum=0.4, gradx=-0.3)
    for x in range(19, 48, 7):
        p.line(x, 11, x, 64, 'black', 0.2, 1)
    return overlay(px, p)


@texture('mine_floor')
def _t():
    rng = random.Random(987)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#2a241e', '#5a5044', v), 0.8 + 0.3 * rng.random())
          for v in n]
    for y in (24, 40):
        for x in range(T):
            px[y * T + x] = rgb('#8a8a90')
            px[(y + 1) * T + x] = rgb('#4a4a50')
    for x in range(4, T, 12):
        for y in range(20, 46):
            for dx in range(4):
                px[y * T + x + dx] = rgb('#4a3020')
    return px


@texture('mine_ceil')
def _t():
    return [scale(c, 0.6) for c in rock(988)]


@texture('rockfall')
def _t():
    px = rock(989)
    p = P(990)
    rng = random.Random(991)
    for _ in range(16):
        x, y = rng.uniform(4, 60), rng.uniform(16, 60)
        p.ellipse(x, y, rng.uniform(5, 11), rng.uniform(4, 8), 'rock',
                  tex=0.3)
    p.limb(4, 16, 60, 30, 3, 3, 'bark')
    return overlay(px, p)


@texture('rockfall_open')
def _t():
    return arch(rock(992), 993, path='#4a4038')


@texture('chasm')
def _t():
    px = rock(994)
    for y in range(20, T):
        for x in range(T):
            d = (y - 20) / 44
            px[y * T + x] = scale(mix('#2a241e', '#000000', min(1, d * 1.6)),
                                  1.0)
    for x in range(T):
        px[20 * T + x] = rgb('#7a7064')
    p = P(995)
    p.limb(2, 22, 20, 44, 2, 2, 'bark')
    p.limb(62, 22, 46, 46, 2, 2, 'bark')
    return overlay(px, p)


@texture('chasm_bridge')
def _t():
    px = arch(rock(996), 997, path='#000000')
    for y in range(44, T):
        for x in range(12, 52):
            if (y - 44) % 5 < 3:
                px[y * T + x] = scale('#8a5a30', 0.7 + 0.3 * (y - 44) / 20)
    return px


# ---------------------------------------------- textures: Frostpeak, ice

@texture('snow')
def _t():
    rng = random.Random(1000)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#c8d8ec', '#ffffff', v), 0.92 + 0.08 * rng.random())
          for v in n]
    for _ in range(30):
        x, y = rng.randrange(T), rng.randrange(T)
        px[y * T + x] = rgb('#ffffff')
    return px


def cliff_px(seed, snow=0.0):
    rng = random.Random(seed)
    n = fbm(rng, ((4, 0.4), (16, 0.4), (32, 0.2)))
    px = []
    for y in range(T):
        band = math.sin(y / 6.0 + 3 * n[y * T]) * 0.5 + 0.5
        for x in range(T):
            c = mix('#3a4250', '#8a94a4', band * 0.5 + n[y * T + x] * 0.5)
            if n[y * T + x] + snow * (1 - y / T) > 0.85:
                c = mix(c, '#f0f6ff', 0.85)
            px.append(scale(c, 0.85 + 0.2 * n[(y * 7 + x) % (T * T)]))
    return cracks(px, seed + 1, 3, '#20262e')


@texture('cliff')
def _t():
    return cliff_px(1001, 0.25)


@texture('cliff_snow')
def _t():
    return cliff_px(1002, 0.6)


@texture('snowdrift')
def _t():
    px = cliff_px(1003, 0.3)
    for y in range(T):
        for x in range(T):
            top = 16 + 8 * math.sin(x / 9.0) + 4 * math.sin(x / 3.3)
            if y > top:
                px[y * T + x] = scale('#f0f6ff', 0.85 + 0.15 * (1 - (y - top)
                                                                / 50))
    return px


@texture('snow_open')
def _t():
    return arch(cliff_px(1004, 0.3), 1005, path='#e8f0fa')


@texture('icewall')
def _t():
    px = cliff_px(1006, 0.2)
    rng = random.Random(1007)
    for y in range(T):
        for x in range(8, 56):
            v = 0.5 + 0.5 * math.sin((x + y * 0.3) / 4.0)
            px[y * T + x] = mix(px[y * T + x], mix('#7ab8e0', '#e0f6ff', v),
                                0.8)
    for _ in range(5):
        x = rng.randrange(10, 54)
        for y in range(T):
            px[y * T + x] = rgb('#ffffff')
    return px


@texture('icewall_open')
def _t():
    px = cliff_px(1008, 0.2)
    p = P(1009)
    p.limb(32, 64, 30, 2, 1.5, 1.5, 'thatch')
    for y in range(8, 60, 10):
        p.line(28, y, 34, y + 2, 'thatch', 0.4, 1)
    return overlay(px, p)


@texture('cave_mouth')
def _t():
    px = cliff_px(1010, 0.5)
    p = P(1011)
    p.ellipse(32, 30, 24, 26, 'ice', lum=0.55)
    p.rect(8, 30, 48, 34, 'ice', lum=0.55)
    p.ellipse(32, 32, 18, 22, 'ice', lum=0.25)
    p.rect(14, 32, 36, 32, 'ice', lum=0.25)
    for k in range(7):
        x = 12 + k * 7
        p.poly([(x - 3, 8 + (k % 2) * 2), (x + 3, 8), (x, 22 + (k % 3) * 4)],
               'ice', lum=0.85)
    overlay(px, p)
    for y in range(52, T):
        for x in range(20, 44):
            if (x * 3 + y) % 11 == 0:
                px[y * T + x] = rgb('#ffffff')
    return px


def ice_px(seed, deep='#2a70b0', pale='#c8ecff'):
    rng = random.Random(seed)
    n = fbm(rng, ((4, 0.5), (8, 0.3), (32, 0.2)))
    px = []
    for y in range(T):
        for x in range(T):
            v = n[y * T + x]
            facet = (math.sin(x / 5.0 + v * 4) + math.sin(y / 7.0 - v * 3))
            px.append(mix(deep, pale, 0.4 + 0.3 * v + 0.15 * facet))
    for _ in range(6):
        x, y = rng.randrange(T), rng.randrange(T)
        a = rng.uniform(0, math.tau)
        for k in range(18):
            xi, yi = int(x + k * math.cos(a)) % T, int(y + k * math.sin(a)) % T
            px[yi * T + xi] = rgb('#ffffff')
    return px


@texture('ice_wall')
def _t():
    return ice_px(1020)


@texture('ice_wall_b')
def _t():
    px = ice_px(1021, '#3a5aa0', '#e0e8ff')
    rng = random.Random(1022)
    for _ in range(4):
        x, y = rng.randrange(8, 56), rng.randrange(8, 56)
        glow_at(px, x, y, 7, '#ffffff', 0.5)
    return px


@texture('ice_floor')
def _t():
    px = ice_px(1023, '#5a8ac0', '#f0f8ff')
    return [scale(c, 0.95) for c in px]


@texture('ice_ceil')
def _t():
    return [scale(c, 0.7) for c in ice_px(1024)]


@texture('ice_door')
def _t():
    px = ice_px(1025)
    p = P(1026)
    p.ellipse(32, 24, 18, 18, 'ice', lum=0.4)
    p.rect(14, 24, 36, 40, 'ice', lum=0.4)
    overlay(px, p)
    return px


@texture('icedoor')
def _t():
    px = ice_px(1027, '#7ab0e0', '#ffffff')
    p = P(1028)
    p.ellipse(32, 36, 12, 16, 'frost', lum=0.3)
    p.ellipse(28, 30, 5, 4, 'frost', lum=0.3)
    overlay(px, p)
    return px


@texture('icedoor_open')
def _t():
    px = ice_px(1029)
    p = P(1030)
    p.ellipse(32, 26, 20, 22, 'ice', lum=0.85)
    p.rect(12, 26, 40, 38, 'ice', lum=0.85)
    p.ellipse(32, 28, 16, 18, 'ice', lum=0.3)
    p.rect(16, 28, 32, 36, 'ice', lum=0.3)
    for k in range(4):
        p.circle(24 + k * 6, 56, 2, 'rose', lum=0.8)
    return overlay(px, p)


# ------------------------------------------ textures: Bramblehollow

@texture('brambles')
def _t():
    px = hedge_px(1040)
    rng = random.Random(1041)
    for _ in range(9):
        x, y = rng.uniform(0, T), rng.uniform(0, T)
        a = rng.uniform(0, math.tau)
        for k in range(40):
            xi, yi = int(x) % T, int(y) % T
            px[yi * T + xi] = rgb('#5a2a3a')
            if k % 6 == 0:
                px[yi * T + (xi + 1) % T] = rgb('#e0d0b0')
            a += rng.uniform(-0.4, 0.4)
            x += math.cos(a)
            y += math.sin(a)
    for _ in range(26):
        x, y = rng.randrange(1, T - 1), rng.randrange(1, T - 1)
        c = rgb(rng.choice(['#2a1040', '#3a1450', '#a01830']))
        for (dx, dy) in ((0, 0), (1, 0), (0, 1), (1, 1)):
            px[(y + dy) * T + x + dx] = c
    return px


# ------------------------------------------------- title, icon, ornament

@picture('sb_ornament', 44, 40)
def _p(p):
    mats(p)
    p.rect(4, 6, 36, 28, 'bark', lum=0.55, tex=0.2)
    p.rect(7, 9, 30, 22, 'rose', lum=0.7)
    p.poly([(14, 26), (17, 14), (22, 10), (27, 14), (30, 26)], 'honey',
           lum=0.65, gradx=-0.4)
    p.ellipse(22, 26, 9, 2.5, 'honey', lum=0.45)
    p.circle(22, 28, 2, 'honey', lum=0.5)


@picture('sb_title', 200, 180)
def _p(p):
    mats(p)
    p.rect(0, 0, 200, 120, 'rose', lum=0.75, grad=-0.4)
    p.circle(150, 60, 22, 'butter', lum=0.9)
    p.poly([(60, 40), (110, 20), (170, 50), (200, 30), (200, 120),
            (0, 120), (0, 60)], 'lilac', lum=0.55)
    p.poly([(110, 22), (124, 32), (116, 34)], 'snowy', lum=0.95)
    p.ellipse(40, 120, 90, 30, 'grass', lum=0.55)
    p.ellipse(170, 124, 80, 28, 'grass', lum=0.5)
    p.rect(0, 120, 200, 60, 'grass', lum=0.6, grad=0.3, tex=0.08)
    # the tower
    p.rect(86, 44, 28, 84, 'plaster', lum=0.65, gradx=-0.4)
    p.poly([(80, 46), (100, 18), (120, 46)], 'roof', lum=0.6, gradx=-0.3)
    p.rect(92, 54, 16, 18, 'shadow', lum=0.1)
    p.poly([(94, 70), (95, 60), (100, 55), (105, 60), (106, 70)], 'honey',
           lum=0.7, gradx=-0.4)
    for k in range(3):
        p.circle(100 + (k - 1) * 4, 72, 1.5, ('honey', 'tin', 'rose')[k],
                 lum=0.9)
    # three ponies, and a drake on the mountain
    pony_side(p, 18, 166, 0.62, 'rose', 'manepurple', kind='unicorn')
    pony_side(p, 74, 170, 0.66, 'butter', 'manered')
    pony_side(p, 186, 166, 0.62, 'sky', 'manepink', kind='pegasus',
              flip=True)
    drake(p, 146, 36, 0.18)


@picture('sb_icon', 64, 64)
def _p(p):
    mats(p)
    p.rect(2, 2, 60, 60, 'rose', lum=0.75, grad=-0.3)
    p.poly([(16, 50), (20, 22), (32, 10), (44, 22), (48, 50)], 'honey',
           lum=0.65, gradx=-0.4)
    p.ellipse(32, 50, 18, 5, 'honey', lum=0.45)
    p.circle(32, 54, 4, 'honey', lum=0.5)
    p.line(32, 4, 32, 11, 'bark', 0.4, 2)
    for k in range(3):
        p.circle(22 + k * 10, 58, 2, ('honey', 'tin', 'rose')[k], lum=0.9)
