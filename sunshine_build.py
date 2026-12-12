"""Spending Character Points: the screen where a heroine's statistics,
powers and skills are bought, and how a new one is made."""

from blobber import font
from blobber.game import (Mode, TextInput, draw_buttons, hit_button, RX, RY,
                          RW, RH)
from blobber.gfx import rgb
from blobber.rules import Character
from blobber.wardrobe import WardrobeMode, copy_of

import sunshine_rules as R
from sunshine_rules import P, STATS

GOLD = rgb('#ffd860')
TXT = rgb('#e8dcc0')
DIM = rgb('#9a8e78')
BAD = rgb('#ff9a80')
SEL = rgb('#4a3c26')
COL = (20, 210, 440)
ROWS = 18


class BuildMode(Mode):
    """Spend c's points.  new: she's being made, so anything can be sold
    back too; otherwise nothing goes below what she came in with."""
    full = True

    def __init__(self, c, done, cancel, new=False):
        self.orig = c
        self.c = copy_of(c)
        self.done, self.cancel, self.new = done, cancel, new
        self.floor = {} if new else dict(
            {k: getattr(c, k) for k, _ in STATS}, **c.pow)
        self.left = [('stat', k) for k, _ in STATS] + \
            [('pow', p) for p in P if P[p]['skill']]
        self.right = [('pow', p) for p in P if not P[p]['skill']]
        self.col, self.sel, self.top = 0, [0, 0], 0
        self.rows, self.btns = [], []

    def points(self):
        return R.budget(self.c) - R.cost(self.c)

    def list(self):
        return self.left if self.col == 0 else self.right

    def draw(self, g, s):
        c = self.c
        R.refresh(c)
        s.rect(8, 8, 624, 266, rgb('#1e1a16'))
        s.bevel(8, 8, 624, 266, rgb('#8a7a5a'), rgb('#0a0806'), 2)
        s.text(COL[0], 16, c.name, GOLD, scale=2)
        s.text(COL[1], 22, '%s %s, %s' % (c.race, c.cls.lower(),
                                          R.title(c)), DIM)
        left = self.points()
        s.text(620, 16, '%d CP' % left, GOLD if left >= 0 else BAD, scale=2,
               align='right')
        self.rows = []
        y = 40
        for n, (kind, k) in enumerate(self.left):
            if n == len(STATS):
                s.text(COL[0], y + 4, 'Skills', GOLD)
                y += 16
            self.row(s, 0, n, kind, k, y)
            y += font.LINE
        self.top = max(0, min(self.top, self.sel[1],
                              len(self.right) - ROWS))
        if self.sel[1] >= self.top + ROWS:
            self.top = self.sel[1] - ROWS + 1
        y = 40
        for n in range(self.top, min(len(self.right), self.top + ROWS)):
            self.row(s, 1, n, *self.right[n], y)
            y += font.LINE
        if self.top:
            s.text(COL[2] - 14, 30, font.UP, DIM)
        if self.top + ROWS < len(self.right):
            s.text(COL[2] - 14, y, font.DOWN, DIM)
        # what it all comes to
        y = 40
        d, plus = R.punch_dice(c)
        for a, b in [('Hits To Kill', str(c.maxhp)),
                     ('Power Points', str(c.maxsp)),
                     ('PP back a round', '%.1f' % R.regen(c)),
                     ('Punch', R.dice(d, plus)),
                     ('To hit', '%+d' % R.to_hit(c)),
                     ('Hittability', str(R.hittability(c))),
                     ('Off every blow', str(R.inv(c))),
                     ('The Whip', str(R.whip_bonus(c, g if g.st else
                                                   None)))]:
            s.text(COL[2], y, a, TXT)
            s.text(620, y, b, GOLD, align='right')
            y += font.LINE
        y += 8
        kind, k = self.list()[self.sel[self.col]]
        name = dict(STATS)[k] if kind == 'stat' else P[k]['name']
        text = R.STAT_TEXT[k] if kind == 'stat' else P[k]['text']
        s.text(COL[2], y, name, GOLD)
        y += font.LINE
        price = '2 CP a point.' if kind == 'stat' else '%d CP%s.' % (
            P[k]['cost'], '' if P[k]['max'] == 1 else
            ', then %d each, up to %d' % (P[k]['more'], P[k]['max']))
        for line in font.wrap(text + ' ' + price, 180):
            s.text(COL[2], y, line, TXT)
            y += font.LINE
        self.btns = draw_buttons(s, [
            ('-10', ','), ('-1', 'left'), ('+1', 'right'), ('+10', '.'),
            ('Skills' if self.col else 'Powers', 'tab'), ('Cancel', 'esc'),
            ('Done', 'enter')], 20, 254, 600)

    def row(self, s, col, n, kind, k, y):
        c = self.c
        x = COL[col]
        wide = 176 if col == 0 else 208
        if self.col == col and self.sel[col] == n:
            s.rect(x - 4, y - 1, wide + 8, font.LINE, SEL)
        if kind == 'stat':
            v = getattr(c, k)
            s.text(x, y, dict(STATS)[k], TXT)
            s.text(x + wide - 44, y, str(v), GOLD, align='right')
            s.text(x + wide, y, str(v * 2), DIM, align='right')
        else:
            v = c.pow.get(k, 0)
            s.text(x, y, P[k]['name'], TXT if v else DIM)
            if v:
                s.text(x + wide - 44, y, 'yes' if P[k]['max'] == 1 else
                       '%d%s' % (v, P[k]['unit']), GOLD, align='right')
            s.text(x + wide, y, str(R.levels_cost(k, v) if v else
                                    P[k]['cost']), DIM, align='right')
        self.rows.append((col, n, x - 4, y - 1, x + wide + 4,
                          y + font.LINE - 1))

    def change(self, g, d):
        kind, k = self.list()[self.sel[self.col]]
        c = self.c
        plain = c.race == 'Adventuress'
        if kind == 'stat':
            top = 20 if plain else 150
            cur, low = getattr(c, k), self.floor.get(k, 3)
        else:
            top = 0 if plain and not P[k]['skill'] else P[k]['max']
            cur, low = c.pow.get(k, 0), self.floor.get(k, 0)
        new = max(low, min(max(top, low), cur + d))
        step = 1 if new > cur else -1
        while new != cur:
            # as many as she can pay for
            self.put(kind, k, new)
            if step < 0 or self.points() >= 0:
                g.sound.play('menu')
                return
            new -= step
        self.put(kind, k, cur)
        g.sound.play('bump')

    def put(self, kind, k, v):
        if kind == 'stat':
            setattr(self.c, k, v)
        elif v:
            self.c.pow[k] = v
        else:
            self.c.pow.pop(k, None)

    def key(self, g, k):
        n = len(self.list())
        if k in ('up', 'w'):
            self.sel[self.col] = (self.sel[self.col] - 1) % n
        elif k in ('down', 's'):
            self.sel[self.col] = (self.sel[self.col] + 1) % n
        elif k in ('left', 'a', '-'):
            self.change(g, -1)
        elif k in ('right', 'd', '+', '='):
            self.change(g, 1)
        elif k in (',', '<'):
            self.change(g, -10)
        elif k in ('.', '>'):
            self.change(g, 10)
        elif k in ('tab', 'space'):
            self.col = 1 - self.col
        elif k == 'esc':
            g.pop(self)
            self.cancel()
        elif k == 'enter':
            if self.points() < 0:
                g.sound.play('bump')
                g.tell('She is %d Character Points over. Something has to '
                       'go.' % -self.points())
                return
            c = self.orig
            for key, _ in STATS:
                setattr(c, key, getattr(self.c, key))
            c.pow = self.c.pow
            R.refresh(c)
            if self.new:
                c.hp, c.sp = c.maxhp, c.maxsp
            g.pop(self)
            g.sound.play('level')
            self.done()

    def click(self, g, x, y):
        b = hit_button(self.btns, x, y)
        if b:
            self.key(g, b)
            return
        for col, n, x0, y0, x1, y1 in self.rows:
            if x0 <= x < x1 and y0 <= y < y1:
                if (self.col, self.sel[col]) == (col, n):
                    self.change(g, 1)
                self.col = col
                self.sel[col] = n


def create(g, back, view, name):
    """A new recruit: a name, an origin, a kind, points and clothes."""
    def got_name(nm):
        g.ask('Where do her powers come from?',
              [('%s\t%d CP' % (o, R.ORIGINS[o]['cp']), o)
               for o in R.ORIGINS], lambda o: got_origin(nm, o),
              on_cancel=back, view=view, place=name)

    def got_origin(nm, origin):
        kinds = list(R.KINDS)
        g.ask('What kind of heroine?', kinds,
              lambda k: build(nm, origin, k),
              R.ORIGINS[origin]['text'] + '\n\n' +
              '\n'.join('%s: %s' % (k, R.KINDS[k]['text']) for k in kinds),
              on_cancel=back, view=view, place=name)

    def build(nm, origin, kind):
        c = Character.roll_new(nm, origin, kind, g.rng)
        c.look = dict(build='statuesque', skin='#f0c8a8', hair='#5a3420',
                      hairdo='long', eyes='#3868d0', emblem='star')
        g.push(BuildMode(c, lambda: dress(c), back, new=True))

    def dress(c):
        gifts = R.KINDS[c.cls]['gear'] + R.ORIGINS[c.race].get('gifts', [])
        from blobber.rules import ITEMS, SLOT_OF
        for iid in gifts:
            slot = SLOT_OF[ITEMS[iid]['kind']]
            if c.equip.get(slot):
                g.st.wardrobe.append(c.equip[slot])
            c.equip[slot] = iid
        if len(g.party) < 6:
            g.party.append(c)
            g.say('%s joins the Squad!' % c.name)
            g.push(WardrobeMode(len(g.party) - 1, title='First costume',
                                only=True, then=back))
        else:
            g.st.roster.append(c)
            g.say('%s waits at the beach house.' % c.name)
            back()

    g.push(TextInput('A New Recruit', 'What does she call herself?',
                     got_name, maxlen=14, on_cancel=back, view=view))
