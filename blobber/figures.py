"""Pictures of the party on their character sheets, for a game of people
(or nearly) whose equipment is the engine's own: no dressing room, just
what they have on.  (A game with a WARDROBE doesn't need this.)

A game's doll module makes its 'figure' hook with

    figure = figure_hook(dress, backdrop)

where dress(c) returns a Dress, the figure of doll.py with the game's
clothes put on it a layer at a time, and backdrop(s, x, y, w, h) draws
what's behind.  Pictures are kept, and drawn again only when something
about the character that could show has changed.

A character's looks are c.look if it has any, or the game's own for its
people, or made up from the name, race and class, so that anyone rolled
up always looks the same and old saved games need nothing new.
"""

import json
import random
import zlib

from . import doll as D
from .doll import DW, DH, Figure, box, ellipse, legs, mirror, shade
from .gfx import rgb

# From the back to the front.  The aura is light, shadow or dust: it has no
# outline, and shows only where nothing else is.
ORDER = ('behind', 'hairback', 'skin', 'body', 'legs', 'boots',
         'suit', 'skirt', 'over', 'belt', 'gloves', 'face', 'beard',
         'hairfront', 'ears', 'helm', 'shield', 'held', 'grip', 'glow')
PLAIN = D.PLAIN + ('held', 'glow', 'beard')


def look_of(c, named, make):
    """A character's looks: their own (c.look), or named[name, class], and
    make(c, rng, man) for anything those don't say; man is whether they're
    a man, or None for make to choose."""
    rng = random.Random(zlib.crc32(('%s/%s/%s' % (c.name, c.race,
                                                  c.cls)).encode()))
    own = dict(named.get((c.name, c.cls), {}))
    own.update(getattr(c, 'look', None) or {})
    look = make(c, rng, own.get('man'))
    if own:
        look.pop('beard', None)     # nobody is given one unasked
    look.update(own)
    return look


class Dress:
    """Someone being dressed: the body to begin with, then put() after
    put().  hx is the column of the hand that holds the weapon (on the
    left of the picture), row 44; sx that of the shield hand."""

    def __init__(self, look, shut=False):
        self.look = look
        self.fig = Figure(look.get('build'))
        self.skin = look['skin']
        self.hx = 18 - self.fig.prof[1]
        self.sx = DW - 1 - self.hx
        self.cut = ()               # rows left out, for the short
        self.layers = {k: {} for k in ORDER + ('aura',)}
        for name, px in D.figure_layers(look, self.fig):
            self.layers[name].update(px)
        if shut:
            self.shut_eyes()

    def shut_eyes(self):
        self.skip('face', box(14, 10, 25, 14))
        self.put('face', box(15, 13, 17, 13) | box(22, 13, 24, 13),
                 D.OUTLINE)

    def put(self, where, px, colour=None):
        """Put on some pixels: a set and its colour, or a dict."""
        if colour is not None:
            px = dict.fromkeys(px, colour)
        self.layers[where].update(px)

    def skip(self, where, px):
        """Take some pixels out of a layer."""
        for q in px:
            self.layers[where].pop(q, None)

    def hand(self, colour=None):
        """The fingers, over what they hold."""
        self.put('grip', box(self.hx - 4, 43, self.hx + 1, 45),
                 colour or self.skin)

    def rows(self):
        """The finished pixels.  Leaving out the cut rows makes someone
        shorter, clothes and all; what's in the hands only moves."""
        def moved(y):
            return y + sum(r > y for r in self.cut)
        n = sum(r > 44 for r in self.cut)
        out = []
        for name in ORDER:
            px = self.layers[name]
            if self.cut and name in ('held', 'shield', 'grip'):
                px = {(x, y + n): c for (x, y), c in px.items()
                      if y + n < DH - 2}
            elif self.cut:
                px = {(x, moved(y)): c for (x, y), c in px.items()
                      if y not in self.cut}
            out.append((name, px))
        grid = D.compose(out, plain=PLAIN, skin=self.skin)
        for (x, y), c in self.layers['aura'].items():
            if 0 <= x < DW and 0 <= y < DH and grid[y][x] is None:
                grid[y][x] = c
        return grid


# ------------------------------------------------- things held in the hand

def held(hx, parts):
    """A weapon held upright, just clear of the arm: parts are
    (t0, t1, u0, u1, colour), where t goes up from the hand (and down,
    below nought) and u across, left to right."""
    out = {}
    for t0, t1, u0, u1, col in parts:
        for t in range(t0, t1 + 1):
            for u in range(u0, u1 + 1):
                out[(hx - 3 + u, 44 - t)] = col
    return out


WOOD, DARKWOOD = '#8a5c34', '#5c3a20'
STEEL, BRIGHT, IRON = '#b4c0d0', '#eef4ff', '#6c7480'
GOLD, BLACK = '#e8b838', '#2c2c36'


def blade(length, col=STEEL, edge=BRIGHT, hilt=GOLD, wide=1, grip=DARKWOOD):
    """A sword or a knife."""
    return [(-3, -3, -1, 1, hilt), (-2, 2, 0, 0, grip),
            (3, 3, -2 - wide, 2 + wide, hilt),
            (4, length - 2, -wide, wide, col), (4, length, 0, 0, edge)]


def haft(top, bottom=-10, col=WOOD, wide=0):
    """The shaft of a staff, an axe or a hammer."""
    return [(bottom, top, 0, wide, col)]


# ------------------------------------------------------------- the clothes

def shoes(grow=1):
    return box(15 - grow, 67, 18, 69) | box(21, 67, 24 + grow, 69)


def greaves(y0, y1):
    """Plates on both legs, with daylight between them."""
    return legs(y0, y1, 1) - box(19, 45, 20, 67)


def clothes(d, shirt, trousers, boots=None, top=60, sleeves=40):
    """Plain clothes, under any armour."""
    f = d.fig
    d.put('legs', f.torso(42, 44) | legs(45, 67), trousers)
    d.put('suit', (f.torso(23, 43) - ellipse(20, 22, 3, 2.5)) |
          f.arms(24, sleeves), shirt)
    if boots:
        d.put('boots', legs(top, 67, 0) | shoes(), boots)
        d.put('boots', legs(top, top + 1, 1), shade(boots, 1.25))


def pads(f, r=4.0, y=26):
    """Round plates on both shoulders."""
    return mirror(ellipse(20 - f.half(25) - 1.2, y, r, r * 0.85))


def dome(brow=9, rx=8.2, ry=9.0, cy=11):
    """A helmet's crown, down to the brow."""
    return {(x, y) for x, y in ellipse(20, cy, rx, ry) if y <= brow}


# ------------------------------------------------------------- on the sheet

def figure_hook(dress, backdrop, frame='#8a7a5a'):
    """A 'figure' hook: see the top of the file."""
    cache = {}

    def image(c):
        d = c.to_dict()
        key = json.dumps([d.get(k) for k in (
            'name', 'race', 'cls', 'equip', 'traits', 'powers', 'look')] +
            [c.alive and c.status != 'asleep'], sort_keys=True)
        img = cache.get(key)
        if img is None:
            if len(cache) > 60:
                cache.clear()
            img = cache[key] = D.image(dress(c).rows(), 3)
        return img

    def figure(g, s, c, x, y, w, h):
        s.set_clip(x, y, w, h)
        backdrop(s, x, y, w, h)
        img = image(c)
        s.blit(img, x + (w - img.w) // 2, y + h - img.h - 1)
        s.set_clip()
        s.frame(x - 1, y - 1, w + 2, h + 2, rgb(frame))
    figure.height = 222
    figure.image = image
    return figure
