"""A paper doll: a figure 40 pixels wide, drawn in code and dressed a
layer at a time.

This is the dress-up doll of the tilerpgs (Hand-Me-Downs and Some
Assembly Required), given longer, more heroic legs and made into a
blobber Image.  A game draws its doll as layers, each a dict {(x, y):
colour}, from the back (a cape, the hair behind her) to the front (a
mask, a hat), and compose() stacks them, shades each layer at its own
edges and puts a dark outline round the lot.

The figure's coordinates are fixed, so everything cut to them fits: the
head is centred on x 20 (the figure is symmetric about 19.5), the eyes at
x 16 and 22, rows 12 to 14, the mouth at x 19 and 20 on row 17; the neck
runs from row 19, the torso from 23 to 44, the arms from 24 to 45, the
legs from 45 to 67 and the feet on 68 and 69.

What she looks like and what she wears is the game's own; what's here are
the shapes the clothes are cut to, and figure_layers() for the body.  The
screen where a player dresses someone is wardrobe.py.
"""

from .gfx import Image, rgb

DW, DH = 40, 72             # the doll's size
LEG0, KNEE, LEG1 = 45, 56, 67
OUTLINE = '#2a1e2e'         # round her, and her lashes
DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))

# Half the width of the torso: at the neck (row 23), the shoulders
# (24-26), the chest (27-31), the waist (32-35), over the hips (36-38)
# and the hips (39-44).
BUILDS = {'petite':     (5, 7, 6, 5, 5, 6),
          'athletic':   (6, 8, 7, 6, 6, 7),
          'curvy':      (6, 8, 8, 5, 7, 8),
          'statuesque': (6, 8, 7, 5, 6, 7),
          'mighty':     (7, 9, 8, 7, 7, 7),
          'man':        (7, 8, 8, 7, 7, 7),
          'bigman':     (7, 9, 9, 9, 8, 8)}

HAIRDOS = ('long', 'bob', 'ponytail', 'pixie', 'curls', 'bun', 'braids',
           'big')


def shade(c, f):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(max(0, min(255, int(v * f)))
                                   for v in (r, g, b))


def blend(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(x + (y - x) * t)
                                   for x, y in zip(ca, cb))


# ---------------------------------------------------------------- shapes

def ellipse(cx, cy, rx, ry):
    """The pixels whose centres are inside an ellipse."""
    return {(x, y) for y in range(int(cy - ry) - 1, int(cy + ry) + 2)
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2)
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1}


def box(x0, y0, x1, y1):
    """The pixels from x0, y0 to x1, y1, both included."""
    return {(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}


def flare(y0, y1, w0, w1, cx=20):
    """A skirt or a cape: from half-width w0 at row y0 to w1 at y1."""
    out = set()
    for y in range(y0, y1 + 1):
        t = (y - y0) / max(1, y1 - y0)
        w = round(w0 + (w1 - w0) * t)
        for x in range(cx - w, cx + w):
            out.add((x, y))
    return out


def legs(y0=LEG0, y1=LEG1, grow=0):
    """Both legs, between rows y0 and y1."""
    out = set()
    for y in range(max(LEG0, y0), min(LEG1, y1) + 1):
        w = 4 if y < KNEE else 3
        if KNEE + 2 <= y <= KNEE + 6:
            w = 3.5                     # the calf
        for x in range(int(19 - w) - grow, 19 + grow):
            out.add((x, y))
        for x in range(21 - grow, int(21 + w + 0.5) + grow):
            out.add((x, y))
    return out


def feet():
    return box(15, 68, 18, 69) | box(21, 68, 24, 69)


def mirror(qs):
    """Pixels, and their reflection on the other side."""
    return set(qs) | {(DW - 1 - x, y) for x, y in qs}


class Figure:
    """A shape: the torso's half-widths (a BUILDS value), and the arms
    that hang beside it."""

    def __init__(self, build='statuesque'):
        self.prof = BUILDS.get(build, BUILDS['statuesque'])

    def half(self, y):
        n, s, c, w, u, h = self.prof
        return (0 if y < 23 or y > 44 else n if y == 23 else s if y <= 26
                else c if y <= 31 else w if y <= 35 else u if y <= 38
                else h)

    def torso(self, y0=23, y1=44, grow=0):
        out = set()
        for y in range(max(23, y0), min(44, y1) + 1):
            w = self.half(y) + grow
            out |= {(x, y) for x in range(20 - w, 20 + w)}
        return out

    def arm(self, side, y0=24, y1=45, grow=0):
        """One arm (side -1 the left of the picture, 1 the right)."""
        s = self.prof[1]
        out = set()
        for y in range(max(24, y0), min(45, y1) + 1):
            x0 = 20 - s - (2 if y < 31 else 3)
            for x in range(x0 - grow, x0 + 3 + grow):
                out.add((x if side < 0 else DW - 1 - x, y))
        return out

    def arms(self, y0=24, y1=45, grow=0):
        return self.arm(-1, y0, y1, grow) | self.arm(1, y0, y1, grow)


# ------------------------------------------------------------- the body

def _hair_back(do):
    if do == 'long':
        return ellipse(20, 11, 9, 9) | {
            (x, y) for y in range(10, 38) for x in range(11, 29)
            if y < 34 or 13 <= x < 27}
    if do == 'bob':
        return ellipse(20, 11, 9, 9) | box(11, 10, 28, 21)
    if do == 'ponytail':
        return ellipse(20, 11, 8, 8.5) | {
            (x, y) for y in range(5, 30) for x in range(27, 31)
            if y < 26 or x < 30}
    if do == 'braids':
        return ellipse(20, 11, 8, 8.5) | {
            (x, y) for y in range(7, 34)
            for x in list(range(7, 11)) + list(range(29, 33))
            if not (y > 30 and x in (7, 32))}
    if do == 'curls':
        return ellipse(20, 10, 11, 10) | ellipse(12, 15, 4.5, 5) | \
            ellipse(28, 15, 4.5, 5)
    if do == 'big':                         # it took a whole can of spray
        return ellipse(20, 10, 11.5, 10.5) | mirror(
            ellipse(10.5, 19, 4.5, 10) | ellipse(9, 14, 3, 5))
    if do == 'bun':
        return ellipse(20, 11, 8, 8.5) | ellipse(20, 2.5, 4, 3.2)
    if do == 'pixie':
        return ellipse(20, 11, 8.2, 8.5)
    if do == 'short':
        return ellipse(20, 10.5, 7.6, 7.5)
    return set()                            # bald


def figure_layers(look, fig=None):
    """The body as four layers: the hair behind, the skin, the face and
    the hair in front.  look is a dict of colours and names: skin, hair,
    eyes (colours), hairdo (see HAIRDOS, or 'short' and 'bald'), build,
    and beard, moustache, lines (an old face) and man."""
    fig = fig or Figure(look.get('build'))
    skin = look.get('skin', '#f0c8a8')
    hair = look.get('hair', '#22202a')
    do = look.get('hairdo', 'long')
    back = {q: hair for q in _hair_back(do)}
    body = ellipse(20, 13, 6.5, 7.5) | box(18, 19, 21, 23)
    body |= fig.torso() | fig.arms() | legs() | feet()
    sk = {q: skin for q in body}
    face, front = {}, {}
    eye = look.get('eyes', '#6a3a22')
    man = look.get('man')
    for ex in (16, 22):
        for dx in (0, 1):
            for y in (12, 13, 14):
                face[(ex + dx, y)] = eye
        face[(ex, 12)] = '#ffffff'
        face[(ex + 1, 14)] = shade(eye, 0.6)
        for dx in ((0, 1) if man else (-1, 0, 1, 2)):
            face[(ex + dx, 11)] = OUTLINE
        if man:
            for dx in (-1, 0, 1, 2):
                face[(ex + dx, 10)] = shade(hair, 0.8)
    if not man:
        for q in ((15, 16), (24, 16)):
            face[q] = blend(skin, '#ff7a9a', 0.45)
    lips = shade(skin, 0.6) if man else look.get('lips', '#d0506a')
    face[(19, 17)] = face[(20, 17)] = lips
    if man:
        face[(18, 17)] = face[(21, 17)] = lips
    if look.get('lines'):
        for q in ((15, 15), (24, 15), (17, 16), (22, 16), (18, 8), (19, 8),
                  (20, 8), (21, 8)):
            face[q] = shade(skin, 0.82)
    beard = look.get('beard')
    if beard:
        for (x, y) in ellipse(20, 17.5, 6, 4.5):
            if y >= 15 and not (y in (16, 17) and 18 <= x <= 21):
                face[(x, y)] = beard
    if look.get('moustache'):
        for x in range(17, 23):
            face[(x, 16)] = look['moustache']
    if do not in ('bald', 'short'):
        for y in range(4, 10):              # bangs
            for x in range(13, 27):
                if y < 8 or (x + y) % 3:
                    front[(x, y)] = hair
        for y in range(9, 18 if do != 'pixie' else 14):
            for x in (13, 26):              # and locks beside the face
                front[(x, y)] = hair
            if do in ('long', 'bob', 'big', 'curls'):
                for x in (12, 27):
                    front[(x, y)] = hair
    elif do == 'short':
        for y in range(4, 8):
            for x in range(13, 27):
                front[(x, y)] = hair
        for q in box(13, 8, 13, 11) | box(26, 8, 26, 11):
            front[q] = hair
    return [('hairback', back), ('skin', sk), ('face', face),
            ('hairfront', front)]


# ------------------------------------------------------------ finishing

PLAIN = ('face', 'skin', 'hairfront', 'hairback')


def compose(layers, height=DH, plain=PLAIN, skin=None, outline=OUTLINE):
    """The doll: height rows of DW colours (None for clear).  layers is
    [(name, {(x, y): colour}), ...] from the back; a layer whose name is
    in plain isn't shaded at its edges.  A colour of '_skin' is skin."""
    grid = [[None] * DW for _ in range(height)]
    for name, px in layers:
        for (x, y), c in px.items():
            if not (0 <= x < DW and 0 <= y < height):
                continue
            if c == '_skin':
                c = skin
            edge = name not in plain and \
                any((x + dx, y + dy) not in px for dx, dy in DIRS)
            grid[y][x] = shade(c, 0.78) if edge else c
    out = [row[:] for row in grid]
    for y in range(height):
        for x in range(DW):
            if grid[y][x] is None and any(
                    0 <= x + dx < DW and 0 <= y + dy < height and
                    grid[y + dy][x + dx] is not None for dx, dy in DIRS):
                out[y][x] = outline
    return out


def scale2x(rows):
    """Twice the size, with the diagonals smoothed (Scale2x)."""
    h, w = len(rows), len(rows[0])
    out = []
    for y in range(h):
        a, b = [], []
        row = rows[y]
        for x in range(w):
            p = row[x]
            u = rows[y - 1][x] if y else p
            d = rows[y + 1][x] if y < h - 1 else p
            lf = row[x - 1] if x else p
            r = row[x + 1] if x < w - 1 else p
            if u != d and lf != r:
                a += [lf if lf == u else p, r if u == r else p]
                b += [lf if lf == d else p, r if d == r else p]
            else:
                a += [p, p]
                b += [p, p]
        out += [a, b]
    return out


def scale3x(rows):
    """Three times the size, with the diagonals smoothed (Scale3x)."""
    h, w = len(rows), len(rows[0])
    out = []
    for y in range(h):
        o = ([], [], [])
        for x in range(w):
            def at(dx, dy):
                return rows[min(h - 1, max(0, y + dy))][
                    min(w - 1, max(0, x + dx))]
            a, b, c = at(-1, -1), at(0, -1), at(1, -1)
            d, e, f = at(-1, 0), rows[y][x], at(1, 0)
            g, i_, j = at(-1, 1), at(0, 1), at(1, 1)
            if b != i_ and d != f:
                o[0].extend((d if d == b else e,
                             b if (d == b and e != c) or (b == f and e != a)
                             else e, f if b == f else e))
                o[1].extend((d if (d == b and e != g) or (d == i_ and e != a)
                             else e, e,
                             f if (b == f and e != j) or (i_ == f and e != c)
                             else e))
                o[2].extend((d if d == i_ else e,
                             i_ if (d == i_ and e != j) or (i_ == f and e != g)
                             else e, f if i_ == f else e))
            else:
                for k in range(3):
                    o[k].extend((e, e, e))
        out += list(o)
    return out


SCALES = {1: lambda r: r, 2: scale2x, 3: scale3x,
          4: lambda r: scale2x(scale2x(r)), 6: lambda r: scale2x(scale3x(r))}


def image(rows, scale=3):
    """Rows of colours as an Image, 1, 2, 3, 4 or 6 times the size."""
    rows = SCALES[scale](rows)
    cols = {None: None}
    px = []
    for row in rows:
        for c in row:
            if c not in cols:
                cols[c] = rgb(c)
            px.append(cols[c])
    return Image.from_pixels(len(rows[0]), len(rows), px)
