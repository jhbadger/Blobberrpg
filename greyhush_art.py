"""The Grey Hush's pictures and textures: the Hushfell and Lark's Rest,
Mirrormere and its drowned archive, the Cinder Steps, Gloaming Tor and its
lighthouse, and the creatures that live there.  The Songbell's pictures
(songbell_art.py) are used too: Thistledown, its ponies, Rime.  Importing
this module registers them with the engine."""

import math
import random

from blobber.textures import texture, T, fbm, overlay, glow_at, cracks
from blobber.art import picture
from blobber.gfx import rgb, mix, scale

from songbell_art import (RAMPS, GLOWS, mats, P, pony_face, pony_side,
                          glasses, drake, noise, rock, arch, hedge_px,
                          timber_plaster, window)

RAMPS.update({
    'heather':  ('#200c24', '#4a1e4e', '#74367a', '#9c58a2', '#c488c8'),
    'peat':     ('#140c08', '#2e1e14', '#4a3222', '#6a4a34', '#8c6a4e'),
    'mist':     ('#3a3a42', '#5c5c66', '#80808a', '#a6a6ae', '#ccccd2',
                 '#eeeef2'),
    'greycoat': ('#26262c', '#46464e', '#686870', '#8c8c94', '#b0b0b8',
                 '#d4d4da'),
    'frog':     ('#0e2208', '#1e4410', '#36701c', '#5a9a2c', '#8cc84c'),
    'heron':    ('#22262e', '#444c58', '#6a7484', '#96a0ae', '#c6ccd6',
                 '#f0f2f6'),
    'kelp':     ('#040a0c', '#0c1a20', '#163038', '#244a52', '#3a6a70'),
    'octo':     ('#1e0828', '#3e1250', '#62207a', '#8a38a2', '#b460c8',
                 '#dca0ec'),
    'crab':     ('#3a0c06', '#6e1c0e', '#a2341c', '#cc5a34', '#ec8a5a'),
    'eel':      ('#2a4a5a', '#5a8a9a', '#8ab8c6', '#b8e0ea', '#e8fcff'),
    'basalt':   ('#0c0a0c', '#1c1a1e', '#2e2a30', '#443e46', '#5e5660'),
    'brass':    ('#2a1a04', '#5a3c0a', '#8a6214', '#ba8c26', '#e4ba48',
                 '#fff0a0'),
    'sooty':    ('#141214', '#2c2828', '#4a4444', '#6a6262', '#8e8484'),
    'paper':    ('#4a3e2a', '#867456', '#b8a684', '#ddd0b0', '#f6eed8'),
})
GLOWS.update({'lava', 'sunfire', 'wispgreen', 'lampglow'})
RAMPS['lava'] = ('#4a0800', '#a01c00', '#e05000', '#ff9a10', '#ffe070')
RAMPS['sunfire'] = ('#6a1800', '#c04a00', '#ff8a10', '#ffc840', '#fff4b0',
                    '#ffffff')
RAMPS['wispgreen'] = ('#0a3a20', '#1a7040', '#40b070', '#90f0b0', '#e8fff0')
RAMPS['lampglow'] = ('#5a4000', '#a07a10', '#e0b030', '#fff080', '#ffffe0')


# ------------------------------------------------------------- ponies

@picture('pony_pip', 100, 90, height=0.42)
def _p(p):
    mats(p)
    pony_side(p, 10, 86, 0.75, 'peach', 'manered', eye='eyeblue')
    p.ellipse(66, 46, 6, 4, 'white', lum=0.9)


@picture('pony_dandelion', 100, 90, height=0.5)
def _p(p):
    mats(p)
    pony_side(p, 6, 86, 0.82, 'butter', 'manewhite', kind='pegasus',
              eye='eyeamber')
    p.ellipse(40, 44, 22, 12, 'sky', lum=0.55, tex=0.3)


@picture('pony_sleeper', 100, 90, height=0.55)
def _p(p):
    mats(p)
    pony_side(p, 4, 86, 0.9, 'greycoat', 'mist', eye='eyeviolet')
    for k in range(3):
        p.circle(86 + k * 5, 6 - k * 4, 2 + k, 'mist', lum=0.8)


@picture('pony_pumice', 100, 90, height=0.55)
def _p(p):
    mats(p)
    pony_side(p, 4, 86, 0.9, 'sooty', 'manered', eye='eyeamber')
    p.ellipse(52, 52, 22, 14, 'peat', lum=0.55)
    p.rect(72, 12, 14, 5, 'brass', lum=0.6)


@picture('sleeper', 180, 150)
def _p(p):
    mats(p)
    pony_side(p, 178, 132, 0.95, 'mist', 'greycoat', kind='pegasus',
              flip=True, eye='eyeviolet')
    pony_side(p, 92, 140, 1.0, 'greycoat', 'mist', flip=True)
    for k in range(10):
        r = random.Random(k)
        p.ellipse(r.uniform(10, 170), r.uniform(128, 146), r.uniform(14, 26),
                  r.uniform(3, 6), 'mist', lum=0.75 + 0.15 * r.random())
    for k in range(3):
        p.circle(8 + k * 6, 40 - k * 7, 2 + k, 'mist', lum=0.85)


@picture('drake_small', 120, 110, height=0.7)
def _p(p):
    mats(p)
    drake(p, 64, 56, 0.6)


@picture('vesper', 190, 180)
def _p(p):
    mats(p)
    for k in range(14):
        r = random.Random(k + 40)
        p.ellipse(r.uniform(0, 190), r.uniform(110, 180), r.uniform(16, 34),
                  r.uniform(6, 12), 'mist', lum=0.7 + 0.2 * r.random())
    pony_side(p, 176, 168, 1.6, 'greycoat', 'mist', kind='unicorn',
              flip=True, eye='eyeviolet')
    for k in range(9):
        r = random.Random(k + 70)
        x0, y0 = 64 + k * 3, 58 + k * 6
        p.line(x0, y0, x0 + 40 + 30 * r.random(), y0 - 26 + 16 * r.random(),
               'mist', 0.6 + 0.3 * r.random(), 1.5)
    p.circle(30, 40, 3, 'lampglow', lum=0.5)


# ------------------------------------------------------------- faces

@picture('pip_face')
def _p(p):
    mats(p)
    pony_face(p, 'peach', 'manered', 'eyeblue', lashes=True)
    p.circle(104, 26, 9, 'white', lum=0.9)
    p.rect(36, 140, 28, 8, 'white', lum=0.9)


@picture('dandelion_face')
def _p(p):
    mats(p)
    pony_face(p, 'butter', 'manewhite', 'eyeamber', kind='pegasus',
              lashes=True)
    p.poly([(30, 150), (150, 128), (160, 160), (24, 160)], 'sky', lum=0.55,
           tex=0.3)


@picture('thrift_face')
def _p(p):
    mats(p)
    pony_face(p, 'greycoat', 'mist', 'eyeviolet', old=True, lashes=True)
    p.line(68, 70, 90, 70, 'greycoat', 0.3, 3)
    for k in range(3):
        p.circle(130 + k * 8, 30 - k * 8, 3 + k, 'mist', lum=0.85)


@picture('ash_face')
def _p(p):
    mats(p)
    pony_face(p, 'greycoat', 'mist', 'eyeamber')
    p.line(132, 160, 150, 10, 'brass', 0.5, 3)
    p.ellipse(150, 12, 6, 8, 'brass', lum=0.45)


@picture('pumice_face')
def _p(p):
    mats(p)
    pony_face(p, 'sooty', 'manered', 'eyeamber', old=True)
    p.rect(60, 30, 50, 8, 'peat', lum=0.4)
    p.circle(72, 34, 9, 'brass', lum=0.6)
    p.circle(72, 34, 6, 'glass', lum=0.7)
    p.circle(96, 34, 9, 'brass', lum=0.6)
    p.circle(96, 34, 6, 'glass', lum=0.7)
    p.poly([(44, 140), (140, 130), (150, 160), (36, 160)], 'peat', lum=0.5)


def owl(p, cx, cy, s=1.0):
    p.ellipse(cx, cy + 10 * s, 34 * s, 44 * s, 'mist', tex=0.3)
    p.ellipse(cx, cy + 22 * s, 22 * s, 28 * s, 'cream', tex=0.3)
    for k in range(4):
        p.line(cx - 12 * s, cy + (14 + k * 10) * s, cx + 12 * s,
               cy + (16 + k * 10) * s, 'mist', 0.4, 1)
    for sd in (-1, 1):
        p.ellipse(cx + sd * 28 * s, cy + 14 * s, 12 * s, 30 * s, 'greycoat',
                  angle=sd * 0.2)
        p.poly([(cx + sd * 14 * s, cy - 34 * s), (cx + sd * 24 * s,
                cy - 52 * s), (cx + sd * 26 * s, cy - 30 * s)], 'mist',
               lum=0.5)
    p.ellipse(cx, cy - 26 * s, 30 * s, 24 * s, 'mist')
    for sd in (-1, 1):
        p.circle(cx + sd * 13 * s, cy - 26 * s, 11 * s, 'cream', lum=0.85)
        p.circle(cx + sd * 13 * s, cy - 26 * s, 7 * s, 'honey', lum=0.75)
        p.circle(cx + sd * 13 * s, cy - 26 * s, 4 * s, 'black', lum=0.1)
        p.circle(cx + sd * 11 * s, cy - 28 * s, 1.5 * s, 'white', lum=1.0)
    p.poly([(cx - 4 * s, cy - 18 * s), (cx + 4 * s, cy - 18 * s),
            (cx, cy - 8 * s)], 'honey', lum=0.6)
    for sd in (-1, 1):
        p.line(cx + sd * 8 * s, cy + 54 * s, cx + sd * 12 * s,
               cy + 60 * s, 'honey', 0.5, 2 * s)


@picture('owl', 100, 130, height=0.75)
def _p(p):
    mats(p)
    p.rect(30, 106, 40, 24, 'bark', lum=0.5, gradx=-0.3)
    owl(p, 50, 60, 0.85)


@picture('owl_face')
def _p(p):
    mats(p)
    owl(p, 90, 92, 1.4)


# ------------------------------------------------------- the Hushfell

@picture('rook', 140, 110)
def _p(p):
    mats(p)
    p.poly([(96, 60), (136, 84), (134, 96), (92, 72)], 'black', lum=0.4)
    p.ellipse(76, 60, 36, 24, 'black', tex=0.1)
    p.ellipse(84, 52, 24, 12, 'magpieblue', lum=0.35, angle=0.3)
    p.circle(42, 40, 16, 'black')
    p.poly([(30, 38), (4, 48), (30, 50)], 'cream', lum=0.55)
    p.circle(40, 34, 3, 'white', lum=0.9)
    p.circle(40, 34, 1.6, 'black', lum=0.1)
    for x in (70, 84):
        p.line(x, 80, x - 2, 100, 'black', 0.3, 2)


@picture('mistling', 130, 120)
def _p(p):
    mats(p)
    p.chain([(64, 110), (56, 90), (70, 70), (62, 50)], 6, 20, 'mist',
            tex=0.2)
    p.circle(62, 44, 24, 'mist', lum=0.8)
    for sd in (-1, 1):
        p.circle(62 + sd * 10, 40, 8, 'white', lum=0.95)
        p.circle(62 + sd * 10, 42, 5, 'black', lum=0.1)
        p.circle(60 + sd * 10, 39, 1.8, 'white', lum=1.0)
    p.ellipse(62, 58, 6, 4, 'mouth', lum=0.3)
    for sd in (-1, 1):
        p.chain([(62 + sd * 20, 54), (62 + sd * 40, 66),
                 (62 + sd * 46, 56)], 4, 1, 'mist', lum=0.7)


@picture('bogle', 140, 130)
def _p(p):
    mats(p)
    for sd in (-1, 1):
        p.limb(70 + sd * 14, 96, 70 + sd * 18, 124, 6, 5, 'peat')
        p.ellipse(70 + sd * 22, 126, 10, 4, 'peat')
    p.ellipse(70, 84, 26, 24, 'moss', tex=0.3)
    for sd in (-1, 1):
        p.limb(70 + sd * 22, 76, 70 + sd * 40, 94, 5, 4, 'peat')
    p.ellipse(70, 50, 26, 24, 'peat', tex=0.2)
    for sd in (-1, 1):
        p.poly([(70 + sd * 22, 46), (70 + sd * 42, 34),
                (70 + sd * 26, 56)], 'peat', lum=0.55)
    p.ellipse(70, 26, 32, 10, 'moss', tex=0.4)
    p.poly([(52, 26), (70, -4), (88, 26)], 'moss', lum=0.55, tex=0.4)
    for sd in (-1, 1):
        p.circle(70 + sd * 10, 46, 6, 'eyeamber', lum=0.7)
        p.circle(70 + sd * 10, 46, 3, 'black', lum=0.1)
    p.ellipse(70, 58, 6, 8, 'peat', lum=0.7)
    p.line(58, 66, 82, 64, 'mouth', 0.3, 2)
    p.line(78, 64, 84, 60, 'mouth', 0.3, 2)


@picture('heather', 120, 40, height=0.2)
def _p(p):
    mats(p)
    for k in range(16):
        r = random.Random(k)
        x = 8 + k * 7
        p.ellipse(x, 30, 8, 8 + 4 * r.random(), 'heather',
                  lum=0.4 + 0.3 * r.random(), tex=0.4)
    p.ellipse(60, 36, 58, 4, 'peat', lum=0.3)


@picture('thorn', 110, 150, height=1.1)
def _p(p):
    mats(p)
    p.limb(56, 150, 52, 70, 7, 4, 'peat', tex=0.3)
    p.limb(52, 90, 24, 50, 3, 2, 'peat')
    p.limb(54, 80, 90, 44, 3, 2, 'peat')
    for (x, y, rx) in ((30, 44, 22), (70, 30, 28), (92, 46, 16),
                       (50, 54, 20)):
        p.ellipse(x, y, rx, rx * 0.7, 'moss', tex=0.4)
    for k in range(10):
        r = random.Random(k)
        p.circle(r.uniform(14, 100), r.uniform(20, 64), 1.5, 'white',
                 lum=0.95)


@picture('verse_stone', 80, 120, height=1.0)
def _p(p):
    mats(p)
    p.poly([(14, 118), (20, 10), (40, 2), (62, 12), (68, 118)], 'mist',
           lum=0.5, gradx=-0.4, tex=0.2)
    for k in range(6):
        p.line(26, 30 + k * 12, 56, 30 + k * 12, 'greycoat', 0.25, 1.5)
    p.circle(40, 18, 5, 'lampglow', lum=0.6)


@picture('bigstone', 110, 170, height=1.5)
def _p(p):
    mats(p)
    p.poly([(14, 168), (22, 20), (54, 2), (86, 18), (96, 168)], 'mist',
           lum=0.5, gradx=-0.4, tex=0.25)
    for k in range(9):
        y = 34 + k * 14
        for j in range(4):
            p.circle(30 + j * 14 + (k % 2) * 6, y, 2, 'greycoat', lum=0.25)
        p.line(26, y + 4, 84, y + 4, 'greycoat', 0.3, 1)
    p.ellipse(56, 166, 50, 6, 'moss', lum=0.4)


# ------------------------------------------------------------ Mirrormere

def frog(p, cx, cy, s=1.0):
    for sd in (-1, 1):
        p.ellipse(cx + sd * 34 * s, cy + 26 * s, 22 * s, 10 * s, 'frog')
    p.ellipse(cx, cy, 44 * s, 32 * s, 'frog', tex=0.2)
    p.ellipse(cx, cy + 16 * s, 30 * s, 16 * s, 'butter', lum=0.6)
    for sd in (-1, 1):
        p.circle(cx + sd * 22 * s, cy - 26 * s, 12 * s, 'frog')
        p.circle(cx + sd * 22 * s, cy - 26 * s, 8 * s, 'honey', lum=0.7)
        p.rect(cx + sd * 22 * s - 6 * s, cy - 27 * s, 12 * s, 3 * s,
               'black', lum=0.1)
    p.line(cx - 30 * s, cy - 2 * s, cx + 30 * s, cy - 2 * s, 'mouth', 0.3,
           2 * s)
    for k in range(6):
        r = random.Random(k)
        p.circle(cx + r.uniform(-30, 30) * s, cy + r.uniform(-20, 0) * s,
                 3 * s, 'moss', lum=0.4)


@picture('frog', 150, 110, height=0.5)
def _p(p):
    mats(p)
    p.ellipse(75, 96, 66, 12, 'frog', lum=0.35, tex=0.3)
    frog(p, 75, 64, 1.0)


@picture('heron', 140, 190)
def _p(p):
    mats(p)
    for x in (60, 76):
        p.line(x, 120, x + 2, 186, 'honey', 0.45, 2.5)
    p.ellipse(72, 100, 30, 26, 'heron', tex=0.15)
    p.poly([(92, 90), (136, 130), (100, 116)], 'heron', lum=0.35)
    p.chain([(60, 86), (46, 60), (60, 36), (50, 20)], 7, 5, 'heron')
    p.ellipse(46, 18, 12, 9, 'heron', lum=0.8)
    p.line(44, 14, 70, 10, 'black', 0.2, 2)
    p.poly([(36, 16), (2, 22), (36, 22)], 'honey', lum=0.6)
    p.circle(44, 16, 2.5, 'honey', lum=0.8)
    p.circle(44, 16, 1.2, 'black', lum=0.1)


@picture('wisp', 120, 120)
def _p(p):
    mats(p)
    for k in range(4):
        r = random.Random(k)
        x, y = 20 + k * 26, 40 + 30 * r.random()
        p.circle(x, y, 14, 'wispgreen', lum=0.35)
        p.circle(x, y, 9, 'wispgreen', lum=0.7)
        p.circle(x, y, 4, 'wispgreen', lum=1.0)
        p.chain([(x, y + 10), (x + 6, y + 24), (x - 2, y + 36)], 4, 1,
                'wispgreen', lum=0.4)


@picture('snapper', 180, 120)
def _p(p):
    mats(p)
    p.ellipse(100, 70, 66, 40, 'moss', tex=0.35)
    for (x, y) in ((76, 56), (104, 48), (128, 62), (96, 76), (122, 84)):
        p.poly([(x - 14, y), (x, y - 10), (x + 14, y), (x + 8, y + 12),
                (x - 8, y + 12)], 'shell', lum=0.4)
    for x in (60, 140):
        p.ellipse(x, 104, 16, 10, 'kelp', lum=0.6)
    p.limb(40, 80, 22, 70, 14, 12, 'kelp', lum=0.6)
    p.ellipse(16, 66, 18, 15, 'kelp', lum=0.6)
    p.poly([(2, 66), (12, 58), (14, 76)], 'shell', lum=0.3)
    p.circle(18, 58, 3, 'eyeamber', lum=0.7)
    p.chain([(160, 80), (176, 90)], 5, 2, 'kelp', lum=0.6)


@picture('kelpie', 190, 170)
def _p(p):
    mats(p)
    for k in range(6):
        r = random.Random(k)
        p.ellipse(r.uniform(10, 180), r.uniform(150, 168), 30, 6, 'water',
                  lum=0.4 + 0.3 * r.random())
    pony_side(p, 14, 162, 1.7, 'kelp', 'manegreen', eye='eyemint')
    for k in range(5):
        p.chain([(120 - k * 8, 46 + k * 10), (126 - k * 8, 66 + k * 10),
                 (118 - k * 8, 84 + k * 10)], 2, 1, 'frog', lum=0.4)
    for k in range(6):
        p.circle(30 + k * 24, 140 + (k % 2) * 6, 2, 'water', lum=0.9)


@picture('reedclump', 90, 110, height=0.8)
def _p(p):
    mats(p)
    for k in range(14):
        r = random.Random(k)
        x = 10 + k * 5 + r.uniform(-3, 3)
        p.line(x, 110, x + r.uniform(-12, 12), 20 + 30 * r.random(),
               'grass', 0.4 + 0.3 * r.random(), 2)
    for k in range(4):
        x = 20 + k * 16
        p.ellipse(x, 30 + (k % 2) * 10, 4, 10, 'peat', lum=0.5)


@picture('willow', 140, 180, height=1.5)
def _p(p):
    mats(p)
    p.limb(70, 180, 66, 70, 10, 7, 'bark', tex=0.3)
    p.ellipse(70, 60, 60, 40, 'moss', tex=0.35)
    for k in range(20):
        x = 14 + k * 6
        p.line(x, 50 + (k % 3) * 6, x - 2, 130 + (k % 4) * 10, 'grass',
               0.45 + 0.04 * (k % 5), 1.5)


@picture('jetty', 140, 60, height=0.3)
def _p(p):
    mats(p)
    p.rect(10, 20, 120, 18, 'bark', lum=0.55, tex=0.3)
    for x in range(14, 130, 14):
        p.line(x, 20, x, 38, 'bark', 0.3, 1)
    for x in (18, 120):
        p.rect(x, 36, 8, 22, 'bark', lum=0.4)


@picture('boat', 130, 70, height=0.4)
def _p(p):
    mats(p)
    p.poly([(4, 30), (126, 26), (110, 60), (20, 62)], 'bark', lum=0.55,
           grad=0.3, tex=0.2)
    p.rect(20, 30, 92, 6, 'bark', lum=0.35)
    p.rect(56, 22, 12, 12, 'thatch', lum=0.6)


# ------------------------------------------------------ the archive

@picture('bookcrab', 150, 110)
def _p(p):
    mats(p)
    for sd in (-1, 1):
        for k in range(3):
            p.limb(75 + sd * 20, 70, 75 + sd * (50 + k * 8), 96 + k * 4,
                   3, 2, 'crab')
        p.limb(75 + sd * 30, 60, 75 + sd * 56, 40, 5, 4, 'crab')
        p.ellipse(75 + sd * 62, 34, 12, 9, 'crab')
    p.ellipse(75, 72, 30, 16, 'crab')
    p.poly([(30, 62), (75, 20), (120, 62), (75, 70)], 'redcap', lum=0.5,
           tex=0.2)
    p.poly([(34, 60), (75, 26), (75, 64)], 'paper', lum=0.75)
    p.line(75, 22, 75, 68, 'bark', 0.3, 2)
    for sd in (-1, 1):
        p.line(75 + sd * 8, 70, 75 + sd * 10, 58, 'crab', 0.5, 1.5)
        p.circle(75 + sd * 10, 56, 3, 'black', lum=0.1)


@picture('eel', 160, 90)
def _p(p):
    mats(p)
    pts = [(10 + k * 14, 46 + 18 * math.sin(k * 0.8)) for k in range(11)]
    p.chain(pts, 4, 9, 'eel', tex=0.1)
    x, y = pts[-1]
    p.circle(x - 4, y - 2, 2, 'black', lum=0.1)
    for k in range(6):
        p.circle(pts[k + 2][0], pts[k + 2][1], 2, 'white', lum=1.0)


@picture('octopus', 200, 190)
def _p(p):
    mats(p)
    for k in range(8):
        a = math.pi * (0.1 + 0.8 * k / 7)
        pts = [(100 + (20 + j * 14) * math.cos(a) * (1 if j % 2 else 0.9),
                110 + (16 + j * 12) * math.sin(a) + j * 4)
               for j in range(6)]
        p.chain(pts, 11, 3, 'octo', tex=0.1)
    p.ellipse(100, 70, 52, 56, 'octo', tex=0.1)
    p.poly([(52, 96), (100, 74), (148, 96), (100, 120)], 'rose', lum=0.5,
           tex=0.3)
    for sd in (-1, 1):
        p.ellipse(100 + sd * 22, 80, 13, 15, 'cream', lum=0.9)
        p.circle(100 + sd * 22, 82, 7, 'black', lum=0.1)
    p.circle(122, 80, 18, 'glass', lum=0.75)
    p.circle(122, 80, 15, 'eel', lum=0.85)
    p.line(138, 80, 150, 100, 'tin', 0.6, 1.5)
    p.rect(20, 120, 30, 20, 'redcap', lum=0.5, gradx=-0.3)
    p.rect(150, 130, 30, 22, 'sky', lum=0.5, gradx=-0.3)


@picture('bookworm', 110, 100, height=0.4)
def _p(p):
    mats(p)
    p.rect(10, 50, 90, 44, 'redcap', lum=0.45, gradx=-0.3)
    p.rect(14, 54, 82, 36, 'paper', lum=0.8)
    p.chain([(30, 70), (44, 56), (58, 40), (66, 30)], 6, 9, 'rose',
            tex=0.1)
    glasses(p, 66, 26, 6, half=False)
    p.circle(66, 28, 2, 'black', lum=0.1)


@picture('archstair', 110, 90, height=0.6)
def _p(p):
    mats(p)
    for k in range(5):
        p.rect(14 + k * 6, 20 + k * 14, 82 - k * 12, 14, 'rock',
               lum=0.75 - k * 0.1)
    p.rect(10, 4, 90, 14, 'water', lum=0.6, tex=0.3)


@picture('bookpile', 110, 90, height=0.5)
def _p(p):
    mats(p)
    cols = ['redcap', 'sky', 'mint', 'butter', 'lilac', 'peach']
    for k in range(7):
        w = 70 - (k % 3) * 8
        p.rect(20 + (k % 2) * 6, 80 - k * 10, w, 9, cols[k % 6], lum=0.55,
               gradx=-0.3)
        p.rect(20 + (k % 2) * 6 + w - 6, 81 - k * 10, 4, 7, 'paper',
               lum=0.8)


@picture('mailsack', 90, 80, height=0.45)
def _p(p):
    mats(p)
    p.ellipse(44, 52, 34, 26, 'thatch', lum=0.55, tex=0.2)
    p.poly([(32, 30), (44, 10), (56, 30)], 'thatch', lum=0.5)
    p.line(34, 28, 54, 28, 'redcap', 0.6, 3)
    for k in range(3):
        p.rect(30 + k * 6, 46 + k * 4, 22, 14, 'paper', lum=0.85)
    p.line(30, 54, 60, 58, 'redcap', 0.6, 1.5)


@picture('readingdesk', 140, 100, height=0.6)
def _p(p):
    mats(p)
    p.poly([(14, 40), (126, 40), (134, 56), (6, 56)], 'bark', lum=0.6,
           grad=0.2)
    for x in (16, 120):
        p.rect(x, 56, 8, 40, 'bark', lum=0.4)
    p.poly([(40, 40), (70, 30), (100, 40), (70, 48)], 'paper', lum=0.85)
    p.line(70, 30, 70, 48, 'bark', 0.4, 1)


# ------------------------------------------------------ the Cinder Steps

@picture('salamander', 160, 90)
def _p(p):
    mats(p)
    pts = [(150, 60), (130, 50), (100, 54), (70, 52), (44, 48)]
    p.chain(pts, 4, 14, 'lava', tex=0.1)
    for x in (66, 106):
        for sd in (-1, 1):
            p.limb(x, 56, x + sd * 10, 76, 4, 3, 'lava')
    p.ellipse(32, 46, 18, 12, 'lava')
    p.circle(28, 40, 3, 'black', lum=0.1)
    for k in range(6):
        p.circle(60 + k * 14, 46, 3, 'sunfire', lum=0.9)


@picture('ashgoat', 170, 150)
def _p(p):
    mats(p)
    for x in (70, 128):
        p.limb(x, 96, x, 140, 7, 6, 'sooty')
        p.ellipse(x, 142, 7, 4, 'hoof')
    p.ellipse(100, 84, 50, 28, 'sooty', tex=0.3)
    p.limb(64, 76, 50, 40, 14, 12, 'sooty')
    p.ellipse(42, 36, 18, 15, 'sooty')
    p.ellipse(28, 46, 10, 9, 'sooty')
    p.chain([(48, 24), (62, 8), (78, 14), (74, 32)], 5, 3, 'basalt')
    p.chain([(30, 56), (26, 76)], 5, 2, 'mist')
    p.ellipse(42, 32, 5, 3, 'eyeamber', lum=0.7)
    p.rect(40, 31, 5, 2, 'black', lum=0.1)


@picture('emberbeetle', 150, 110)
def _p(p):
    mats(p)
    for sd in (-1, 1):
        for k in range(3):
            p.limb(60 + k * 18, 70, 56 + k * 22, 98, 3, 2, 'basalt')
    p.ellipse(80, 60, 50, 30, 'basalt', tex=0.1)
    p.ellipse(80, 54, 44, 22, 'lava', lum=0.7)
    p.line(80, 32, 80, 80, 'basalt', 0.2, 2)
    for k in range(6):
        r = random.Random(k)
        p.circle(r.uniform(50, 110), r.uniform(42, 66), 3, 'sunfire',
                 lum=0.95)
    p.ellipse(30, 66, 16, 12, 'basalt')
    p.line(20, 60, 6, 46, 'basalt', 0.4, 1.5)
    p.line(24, 58, 16, 40, 'basalt', 0.4, 1.5)


@picture('cinderling', 140, 140)
def _p(p):
    mats(p)
    for sd in (-1, 1):
        p.limb(70 + sd * 16, 100, 70 + sd * 20, 134, 8, 7, 'basalt')
        p.limb(70 + sd * 30, 74, 70 + sd * 48, 100, 7, 6, 'basalt')
    p.ellipse(70, 82, 32, 28, 'basalt', tex=0.3)
    p.ellipse(70, 44, 26, 24, 'basalt', tex=0.3)
    for k in range(5):
        r = random.Random(k)
        p.line(50 + 40 * r.random(), 60 + 40 * r.random(),
               50 + 40 * r.random(), 60 + 40 * r.random(), 'lava', 0.8, 2)
    for sd in (-1, 1):
        p.circle(70 + sd * 10, 42, 5, 'sunfire', lum=0.95)
    p.line(62, 56, 78, 56, 'lava', 0.7, 2)


@picture('sunbird', 200, 190)
def _p(p):
    mats(p)
    for k in range(7):
        a = 0.3 + k * 0.18
        p.chain([(110, 110), (110 + 50 * math.cos(a), 110 + 50 *
                              math.sin(a)),
                 (110 + 90 * math.cos(a), 120 + 70 * math.sin(a))], 8, 3,
                'sunfire', lum=0.55 + 0.05 * k)
    for sd in (-1, 1):
        p.poly([(100, 80), (100 + sd * 90, 20), (100 + sd * 80, 60),
                (100 + sd * 94, 70), (100 + sd * 60, 90)], 'sunfire',
               lum=0.7 if sd > 0 else 0.55, grad=0.4)
    p.ellipse(100, 96, 34, 40, 'sunfire', tex=0.1)
    p.ellipse(96, 104, 20, 26, 'butter', lum=0.85)
    p.limb(94, 66, 84, 40, 12, 10, 'sunfire')
    p.circle(80, 32, 18, 'sunfire', lum=0.75)
    for k in range(5):
        p.line(80, 18, 70 + k * 6, -4 + (k % 2) * 4, 'lava', 0.8, 2)
    p.poly([(64, 30), (40, 38), (64, 40)], 'honey', lum=0.6)
    p.circle(76, 28, 4, 'black', lum=0.1)
    p.circle(75, 27, 1.5, 'white', lum=1.0)
    for k in range(6):
        r = random.Random(k)
        p.circle(r.uniform(40, 160), r.uniform(60, 140), 3, 'mist',
                 lum=0.6)


@picture('sunnest', 150, 60, height=0.35)
def _p(p):
    mats(p)
    p.ellipse(75, 40, 64, 18, 'basalt', tex=0.3)
    p.ellipse(75, 34, 46, 10, 'lava', lum=0.6)
    for k in range(5):
        p.circle(50 + k * 12, 32, 3, 'sunfire', lum=0.9)


@picture('hotspring', 130, 60, height=0.3)
def _p(p):
    mats(p)
    p.ellipse(65, 40, 60, 18, 'basalt', tex=0.3)
    p.ellipse(65, 38, 48, 12, 'water', lum=0.7)
    for k in range(4):
        p.chain([(40 + k * 16, 34), (36 + k * 16, 18), (44 + k * 16, 4)],
                3, 1, 'mist', lum=0.85)


@picture('vent', 110, 100, height=0.6)
def _p(p):
    mats(p)
    p.poly([(10, 98), (40, 40), (70, 40), (100, 98)], 'basalt', lum=0.5,
           tex=0.3)
    p.ellipse(55, 42, 16, 5, 'lava', lum=0.8)
    for k in range(5):
        p.circle(50 + (k % 2) * 10, 30 - k * 7, 6 + k * 2, 'mist',
                 lum=0.5)


@picture('deadtree', 100, 160, height=1.2)
def _p(p):
    mats(p)
    p.limb(50, 160, 48, 60, 6, 3, 'sooty', tex=0.3)
    p.limb(48, 90, 20, 50, 3, 1, 'sooty')
    p.limb(48, 76, 80, 34, 3, 1, 'sooty')
    p.limb(48, 64, 40, 20, 2, 1, 'sooty')


# ----------------------------------------------------- Gloaming Tor

@picture('hushling', 130, 180)
def _p(p):
    mats(p)
    p.poly([(20, 180), (44, 40), (66, 20), (88, 40), (110, 180)], 'mist',
           lum=0.55, grad=0.4, tex=0.2)
    p.ellipse(66, 34, 22, 26, 'mist', lum=0.65)
    for k in range(4):
        p.chain([(30 + k * 22, 120), (24 + k * 22, 150), (30 + k * 22,
                                                           178)],
                6, 2, 'mist', lum=0.4)
    for sd in (-1, 1):
        p.chain([(66 + sd * 22, 70), (66 + sd * 50, 100),
                 (66 + sd * 54, 130)], 7, 2, 'mist', lum=0.5)


@picture('lhstair', 100, 120, height=0.9)
def _p(p):
    mats(p)
    for k in range(7):
        y = 110 - k * 15
        x = 50 + 30 * math.sin(k * 0.9)
        p.rect(x - 22, y, 44, 10, 'rock', lum=0.7 - k * 0.05)
    p.limb(50, 120, 50, 0, 4, 4, 'brass')


# ------------------------------------------------- textures: the moor

@texture('heath')
def _t():
    rng = random.Random(2000)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#4a4a2a', '#7a7044', v), 0.85 + 0.2 * rng.random())
          for v in n]
    for _ in range(40):
        x, y = rng.randrange(T), rng.randrange(T)
        px[y * T + x] = rgb(rng.choice(['#8a4a8a', '#a868a8', '#6a8a3a']))
    return px


@texture('hushgrass')
def _t():
    rng = random.Random(2001)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#5a5a60', '#8a8a90', v), 0.9 + 0.12 * rng.random())
          for v in n]
    for _ in range(30):
        x, y = rng.randrange(T), rng.randrange(T)
        px[y * T + x] = rgb('#a0a0a8')
    return px


def moor_px(seed, grey=0.0):
    rng = random.Random(seed)
    n = fbm(rng, ((4, 0.4), (16, 0.4), (32, 0.2)))
    px = []
    for y in range(T):
        for x in range(T):
            v = n[y * T + x]
            if y < 18 + 10 * n[x]:
                c = mix('#3a1e3e', '#8a5a8e', v)
            else:
                c = mix('#3a362e', '#7a7464', v)
            px.append(mix(scale(c, 0.8 + 0.3 * v), '#8a8a92', grey))
    return cracks(px, seed + 1, 2, '#1a1816')


@texture('moorwall')
def _t():
    return moor_px(2002)


@texture('moorwall_b')
def _t():
    px = moor_px(2003, 0.15)
    p = P(2004)
    p.poly([(20, 64), (26, 22), (36, 14), (46, 24), (50, 64)], 'mist',
           lum=0.45, gradx=-0.4, tex=0.2)
    return overlay(px, p)


@texture('greycottage')
def _t():
    px = timber_plaster(2005, '#c8c4c8', '#4a4248')
    px = [mix(c, '#8a8a92', 0.35) for c in px]
    return window(px, 22, 36, 20, 16)


@texture('moorgate')
def _t():
    px = moor_px(2006)
    p = P(2007)
    for x in (10, 48):
        p.rect(x, 14, 6, 50, 'bark', lum=0.5, gradx=-0.3)
    for y in (24, 40, 56):
        p.rect(12, y, 40, 4, 'bark', lum=0.6)
    p.line(14, 56, 50, 24, 'bark', 0.55, 3)
    return overlay(px, p)


def mist_px(seed, thick=0.85):
    rng = random.Random(seed)
    n = fbm(rng, ((4, 0.5), (8, 0.3), (16, 0.2)))
    return [mix('#6a6a74', '#d8d8de', min(1.0, v * thick + 0.2))
            for v in n]


@texture('mistwall')
def _t():
    return mist_px(2008, 1.0)


@texture('mistwall_open')
def _t():
    px = mist_px(2009, 0.8)
    for y in range(T):
        for x in range(T):
            d = abs(x - 32) / (6 + y * 0.3)
            if d < 1 and y > 10:
                px[y * T + x] = mix(px[y * T + x], '#5a5030', 0.6 * (1 - d))
    rng = random.Random(2010)
    for k in range(6):
        y = 20 + k * 8
        x = 32 + rng.randint(-3, 3)
        glow_at(px, x, y, 3, '#c8c0a0', 0.8)
    return px


@texture('mistgate')
def _t():
    px = mist_px(2011, 1.0)
    p = P(2012)
    p.poly([(26, 64), (28, 20), (34, 8), (40, 20), (42, 64)], 'mist',
           lum=0.3, gradx=-0.2)
    return overlay(px, p)


@texture('standingstone_w')
def _t():
    px = moor_px(2013, 0.4)
    p = P(2014)
    p.poly([(14, 64), (18, 10), (32, 2), (46, 10), (50, 64)], 'mist',
           lum=0.5, gradx=-0.4, tex=0.2)
    for k in range(5):
        p.line(22, 18 + k * 8, 42, 18 + k * 8, 'greycoat', 0.3, 1)
    return overlay(px, p)


@texture('gh_moor')
def _t():
    rng = random.Random(2015)
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    px = [scale(mix('#6a5a72', '#a898ac', v), 0.9 + 0.15 * rng.random())
          for v in n]
    for _ in range(30):
        x, y = rng.randrange(1, T - 1), rng.randrange(1, T - 1)
        c = rgb(rng.choice(['#c8a0d0', '#e0d0e8', '#ffe8a0']))
        for (dx, dy) in ((0, 0), (1, 0), (0, 1)):
            px[(y + dy) * T + x + dx] = c
    return px


# ------------------------------------------------ textures: the mere

@texture('bog')
def _t():
    rng = random.Random(2020)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#2a3a1e', '#5a6a36', v), 0.85 + 0.2 * rng.random())
          for v in n]
    for _ in range(4):
        cx, cy = rng.randrange(T), rng.randrange(T)
        for y in range(T):
            for x in range(T):
                if (x - cx) ** 2 + (y - cy) ** 2 < 30:
                    px[y * T + x] = mix(px[y * T + x], '#3a5a6a', 0.6)
    return px


@texture('mere')
def _t():
    rng = random.Random(2021)
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    px = []
    for y in range(T):
        for x in range(T):
            v = n[y * T + x]
            if y < 30:
                c = mix('#4a6a70', '#a8c8c8', v)
            else:
                c = mix('#1a3a44', '#4a7a80', v * 0.7 +
                        0.3 * (math.sin(x / 3.0 + y) * 0.5 + 0.5))
            px.append(c)
    for _ in range(8):
        x, y = rng.randrange(4, 60), rng.randrange(34, 62)
        p_ = [(x + k, y) for k in range(-4, 5)]
        for (a, b) in p_:
            px[b * T + a % T] = rgb('#c8e8e8')
    return px


@texture('sunkstair')
def _t():
    px = rock(2022, '#5a6a6a', '#1a2a2a')
    p = P(2023)
    p.rect(8, 6, 48, 58, 'water', lum=0.3)
    for k in range(5):
        p.rect(14 + k * 3, 34 + k * 6, 36 - k * 6, 5, 'rock',
               lum=0.6 - k * 0.08)
    p.rect(8, 6, 4, 58, 'water', lum=0.7)
    p.rect(52, 6, 4, 58, 'water', lum=0.7)
    return overlay(px, p)


@texture('causeway')
def _t():
    rng = random.Random(2024)
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    return [mix('#1a3038', '#5a7a80', v * 0.6 + 0.2) for v in n]


@texture('causeway_open')
def _t():
    rng = random.Random(2025)
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    px = [mix('#1a3038', '#4a6a70', v * 0.5) for v in n]
    p = P(2026)
    for k in range(5):
        y = 60 - k * 11
        w = 14 - k * 2
        p.ellipse(32 + (k % 2) * 6 - 3, y, w, 3 + 2 * (5 - k) / 5, 'rock',
                  lum=0.7)
    return overlay(px, p)


# ---------------------------------------------- textures: the archive

def shelves(seed, wet=0.3):
    rng = random.Random(seed)
    px = [mix('#2a1a10', '#4a3420', rng.random() * 0.4)
          for _ in range(T * T)]
    cols = ['#7a2a24', '#2a4a7a', '#3a6a3a', '#8a7a3a', '#5a3a6a',
            '#7a5a3a']
    for shelf in range(4):
        y0 = shelf * 16
        x = 2
        while x < 62:
            w = rng.randint(2, 5)
            h = rng.randint(9, 13)
            c = rgb(rng.choice(cols))
            lean = rng.random() < 0.1
            for dx in range(w):
                for dy in range(h):
                    yy = y0 + 13 - dy
                    xx = x + dx + (dy // 4 if lean else 0)
                    if 0 <= xx < T and 0 <= yy < T:
                        f = 0.75 + 0.35 * (dx == 0)
                        px[yy * T + xx] = scale(c, f)
            x += w + (1 if rng.random() < 0.3 else 0)
        for x in range(T):
            px[(y0 + 14) * T + x] = rgb('#6a4a2a')
            px[(y0 + 15) * T + x] = rgb('#3a2414')
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    return [mix(c, '#2a4a3a', wet * n[i] if n[i] > 0.5 else 0)
            for i, c in enumerate(px)]


@texture('shelfwall')
def _t():
    return shelves(2030)


@texture('shelfwall_b')
def _t():
    px = shelves(2031, 0.5)
    rng = random.Random(2032)
    for _ in range(12):
        x = rng.randrange(T)
        for y in range(rng.randrange(T), T):
            if rng.random() < 0.7:
                px[y * T + x] = mix(px[y * T + x], '#6a9aa0', 0.5)
    return px


@texture('archwall')
def _t():
    px = rock(2033, '#5a6058', '#22261e')
    return [mix(c, '#2a4a3a', 0.2) for c in px]


@texture('archdoor')
def _t():
    px = rock(2034, '#5a6058', '#22261e')
    p = P(2035)
    p.ellipse(32, 24, 18, 16, 'shadow', lum=0.1)
    p.rect(14, 24, 36, 40, 'shadow', lum=0.1)
    return overlay(px, p)


@texture('wetfloor')
def _t():
    rng = random.Random(2036)
    px = []
    for y in range(T):
        for x in range(T):
            edge = x % 16 == 0 or y % 16 == 0
            c = '#2a2e2a' if edge else mix('#4a4e46', '#6a6e62',
                                           rng.random() * 0.5)
            px.append(rgb(c) if isinstance(c, str) else c)
    for _ in range(3):
        cx, cy = rng.randrange(T), rng.randrange(T)
        for y in range(T):
            for x in range(T):
                if (x - cx) ** 2 / 3 + (y - cy) ** 2 < 24:
                    px[y * T + x] = mix(px[y * T + x], '#5a8a90', 0.5)
    return px


@texture('archceil')
def _t():
    return [scale(c, 0.6) for c in rock(2037, '#4a5048', '#1a1e18')]


@texture('floodstair')
def _t():
    px = rock(2038, '#5a6058', '#22261e')
    p = P(2039)
    p.rect(8, 10, 48, 54, 'water', lum=0.35, tex=0.2)
    for k in range(4):
        p.line(12, 20 + k * 10, 52, 22 + k * 10, 'water', 0.6, 1)
    return overlay(px, p)


@texture('floodstair_open')
def _t():
    px = rock(2040, '#5a6058', '#22261e')
    p = P(2041)
    p.rect(8, 10, 48, 54, 'shadow', lum=0.1)
    for k in range(5):
        p.rect(14 + k * 3, 30 + k * 7, 36 - k * 6, 6, 'rock',
               lum=0.6 - k * 0.08)
    for x in (8, 52):
        p.rect(x, 10, 4, 54, 'water', lum=0.65)
    return overlay(px, p)


# ------------------------------------------ textures: the Cinder Steps

@texture('ashfloor')
def _t():
    rng = random.Random(2050)
    n = fbm(rng, ((8, 0.5), (32, 0.5)))
    px = [scale(mix('#3a3436', '#6a6060', v), 0.85 + 0.2 * rng.random())
          for v in n]
    return cracks(px, 2051, 2, glow='#e06020')


def basalt_px(seed):
    rng = random.Random(seed)
    n = fbm(rng, ((4, 0.4), (16, 0.4), (32, 0.2)))
    px = []
    for y in range(T):
        for x in range(T):
            col = (x // 11) % 2
            c = mix('#16141a', '#4a4450', 0.3 + 0.4 * n[y * T + x] +
                    0.15 * col)
            if x % 11 == 0:
                c = scale(c, 0.5)
            px.append(c)
    return px


@texture('basalt')
def _t():
    return basalt_px(2052)


@texture('basalt_b')
def _t():
    return cracks(basalt_px(2053), 2054, 3, glow='#f07020')


@texture('ashriver')
def _t():
    rng = random.Random(2055)
    n = fbm(rng, ((4, 0.5), (16, 0.5)))
    px = []
    for y in range(T):
        for x in range(T):
            v = n[y * T + x]
            flow = math.sin(x / 4.0 + y / 9.0 + v * 4) * 0.5 + 0.5
            c = mix('#4a4448', '#8a8086', v)
            if flow > 0.8:
                c = mix(c, '#ff6a10', (flow - 0.8) * 4)
            px.append(c)
    return px


@texture('ashriver_open')
def _t():
    rng = random.Random(2056)
    n = fbm(rng)
    px = [mix('#1a1618', '#3a3436', v) for v in n]
    p = P(2057)
    for k in range(5):
        y = 60 - k * 11
        p.ellipse(32 + (k % 2) * 6 - 3, y, 14 - k * 2, 4, 'basalt',
                  lum=0.7)
    return overlay(px, p)


@texture('basaltcliff')
def _t():
    px = basalt_px(2058)
    for y in range(T):
        for x in range(8, 56):
            v = 0.5 + 0.5 * math.sin((x * 0.7 + y) / 5.0)
            px[y * T + x] = mix(px[y * T + x], mix('#0a080c', '#5a5468', v),
                                0.7)
    return px


@texture('basaltcliff_open')
def _t():
    px = basalt_px(2059)
    p = P(2060)
    p.limb(32, 64, 30, 2, 1.5, 1.5, 'thatch')
    for y in range(8, 60, 10):
        p.line(28, y, 34, y + 2, 'thatch', 0.4, 1)
    return overlay(px, p)


# --------------------------------------------- textures: the lighthouse

@texture('lighthouse')
def _t():
    px = mist_px(2070, 0.9)
    p = P(2071)
    p.poly([(18, 64), (22, 4), (42, 4), (46, 64)], 'cream', lum=0.6,
           gradx=-0.4)
    for y in (16, 36):
        p.rect(20, y, 24, 6, 'redcap', lum=0.5, gradx=-0.3)
    p.ellipse(32, 46, 7, 9, 'shadow', lum=0.1)
    p.rect(25, 46, 14, 18, 'shadow', lum=0.1)
    return overlay(px, p)


@texture('rustgate')
def _t():
    px = mist_px(2072, 0.9)
    p = P(2073)
    for x in range(10, 56, 7):
        p.rect(x, 10, 3, 54, 'rust', lum=0.5)
    for y in (18, 40):
        p.rect(8, y, 48, 3, 'rust', lum=0.45)
    p.rect(28, 30, 8, 8, 'rust', lum=0.6)
    return overlay(px, p)


@texture('rustgate_open')
def _t():
    px = mist_px(2074, 0.7)
    p = P(2075)
    for x in range(4, 14, 4):
        p.rect(x, 10, 3, 54, 'rust', lum=0.4)
    for x in range(50, 60, 4):
        p.rect(x, 10, 3, 54, 'rust', lum=0.4)
    p.rect(20, 40, 24, 24, 'rock', lum=0.5)
    return overlay(px, p)


def lh_px(seed):
    rng = random.Random(seed)
    n = fbm(rng)
    px = []
    for y in range(T):
        for x in range(T):
            c = mix('#8a8478', '#c8c0b0', n[y * T + x])
            if y % 12 == 0 or (x + (y // 12) * 16) % 32 == 0:
                c = scale(c, 0.6)
            px.append(c)
    return px


@texture('lhwall')
def _t():
    return lh_px(2076)


@texture('lhwindow')
def _t():
    px = lh_px(2077)
    for y in range(12, 46):
        for x in range(20, 44):
            v = (y - 12) / 34
            px[y * T + x] = mix('#9a9aa4', '#d8d8de', v)
            if x in (20, 43, 32) or y in (12, 45, 28):
                px[y * T + x] = rgb('#5a3a1a')
    return px


@texture('lhdoor')
def _t():
    px = lh_px(2078)
    p = P(2079)
    p.ellipse(32, 24, 16, 14, 'bark', lum=0.45)
    p.rect(16, 24, 32, 40, 'bark', lum=0.45, gradx=-0.3)
    p.circle(42, 42, 2, 'brass', lum=0.8)
    return overlay(px, p)


@texture('lhfloor')
def _t():
    rng = random.Random(2080)
    px = []
    for y in range(T):
        for x in range(T):
            plank = (y // 8) % 2
            c = mix('#4a3420', '#7a5a38', rng.random() * 0.3 + 0.3 * plank)
            if y % 8 == 0:
                c = scale(c, 0.5)
            px.append(c)
    return px


@texture('lhceil')
def _t():
    return [scale(c, 0.5) for c in lh_px(2081)]


@texture('biglamp')
def _t():
    px = lh_px(2082)
    p = P(2083)
    p.rect(8, 50, 48, 14, 'brass', lum=0.5, gradx=-0.3)
    p.poly([(12, 50), (16, 10), (48, 10), (52, 50)], 'glass', lum=0.55,
           gradx=-0.3)
    for x in (16, 32, 48):
        p.line(x, 10, x, 50, 'brass', 0.6, 2)
    p.rect(12, 6, 40, 6, 'brass', lum=0.65)
    p.circle(32, 32, 8, 'brass', lum=0.35)
    return overlay(px, p)


# ------------------------------------------------- title, icon, ornament

@picture('gh_ornament', 44, 40)
def _p(p):
    mats(p)
    p.rect(4, 6, 36, 28, 'bark', lum=0.55, tex=0.2)
    p.rect(7, 9, 30, 22, 'lilac', lum=0.6)
    p.poly([(18, 30), (19, 12), (25, 12), (26, 30)], 'cream', lum=0.7)
    p.rect(17, 10, 10, 4, 'redcap', lum=0.6)
    p.circle(22, 10, 3, 'lampglow', lum=0.9)


@picture('gh_title', 200, 180)
def _p(p):
    mats(p)
    p.rect(0, 0, 200, 120, 'lilac', lum=0.45, grad=-0.4)
    for k in range(12):
        r = random.Random(k)
        p.ellipse(r.uniform(0, 200), r.uniform(70, 130), r.uniform(30, 60),
                  r.uniform(6, 12), 'mist', lum=0.55 + 0.3 * r.random())
    p.poly([(60, 120), (100, 60), (140, 120)], 'peat', lum=0.4)
    # the lighthouse, and its beam
    p.poly([(102, 70), (200, 20), (200, 60)], 'lampglow', lum=0.85)
    p.poly([(92, 120), (94, 50), (106, 50), (108, 120)], 'cream', lum=0.6,
           gradx=-0.4)
    for y in (64, 84, 104):
        p.rect(93, y, 14, 5, 'redcap', lum=0.5)
    p.rect(90, 42, 20, 8, 'brass', lum=0.6)
    p.circle(100, 38, 6, 'lampglow', lum=0.95)
    p.poly([(88, 34), (100, 24), (112, 34)], 'redcap', lum=0.55)
    p.rect(0, 120, 200, 60, 'heather', lum=0.5, grad=0.3, tex=0.15)
    for k in range(10):
        r = random.Random(k + 20)
        p.ellipse(r.uniform(0, 200), r.uniform(124, 140), r.uniform(20, 40),
                  r.uniform(3, 6), 'mist', lum=0.8)
    pony_side(p, 18, 172, 0.62, 'rose', 'manepurple', kind='unicorn')
    pony_side(p, 74, 176, 0.66, 'butter', 'manered')
    pony_side(p, 186, 172, 0.62, 'sky', 'manepink', kind='pegasus',
              flip=True)


@picture('gh_icon', 64, 64)
def _p(p):
    mats(p)
    p.rect(2, 2, 60, 60, 'lilac', lum=0.5, grad=-0.3)
    p.poly([(36, 20), (62, 6), (62, 22)], 'lampglow', lum=0.85)
    p.poly([(24, 60), (26, 20), (38, 20), (40, 60)], 'cream', lum=0.65,
           gradx=-0.4)
    for y in (30, 44):
        p.rect(25, y, 14, 4, 'redcap', lum=0.55)
    p.rect(22, 14, 20, 6, 'brass', lum=0.6)
    p.circle(32, 12, 5, 'lampglow', lum=0.95)
    p.ellipse(32, 58, 30, 6, 'mist', lum=0.75)

