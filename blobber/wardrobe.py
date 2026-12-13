"""The dressing room: what everyone wears, chosen on a paper doll.

A game whose party dresses this way has a WARDROBE dict:

  slots     [(slot, label), ...], the rows of clothes, in order (each slot
            is in rules.SLOTS, and rules.SLOT_OF says what kinds go there)
  doll      doll(c): a 120x216 Image of the character c as they are now
            (c.equip, c.look and c.dyes); see doll.py
  info      info(g, c): [(label, value), ...] about what c has on, to the
            right of the doll (optional)
  describe  describe(iid): a few words about a piece (optional)
  problem   problem(c): why c can't go out like that, or None (optional)
  dyes      colours the C and V keys go through (optional)
  looks     [(key, label, [(value, name), ...]), ...]: rows for the
            character's own looks, kept in c.look (optional)
  stand_in  stand_in(iid): another item that will do for iid when an
            outfit is put back on, such as a torn version of it (optional)
  start     item ids in the wardrobe when the game begins (optional)
  backdrop  backdrop(s, x, y, w, h): draws what's behind the doll

The clothes nobody has on hang in State.wardrobe, which the whole party
shares, and take no room in anyone's pack: give_party() puts any item that
goes in a wardrobe slot there.  Dyes belong to the wearer: c.dyes is
{item id: [main, trim]}.

WardrobeMode(i) dresses party member i.  With stock (item ids), it's the
changing room of a shop: everything in stock can be tried on, and 'Done'
pays for what's still on and isn't the party's yet.
"""

import json

from .game import (Mode, TextInput, draw_buttons, hit_button, RX, RY, RW, RH,
                   TX, TY, TW, TH, VX, VY, VW, VH, INK)
from .gfx import rgb
from . import font
from .rules import Character, ITEMS, SLOT_OF, can_use
from .words import w

DOLL_X, DOLL_Y, DOLL_W, DOLL_H = 22, 18, 132, 222
ROW_X, ROW_W = 164, 236
INFO_X, INFO_W = 412, 212

GOLD = rgb('#ffd860')
TXT = rgb('#e8dcc0')
DIM = rgb('#9a8e78')

DYES = ['#f4f0e8', '#22202a', '#8a8a98', '#c83048', '#e87830', '#f0c030',
        '#3a9a50', '#28a0a0', '#3868d0', '#203070', '#7848b0', '#e878b0',
        '#8a5a30']


def spec(g):
    return getattr(g.d, 'WARDROBE', None)


def is_clothes(g, iid):
    """Whether an item hangs in the wardrobe rather than in a pack."""
    wd = spec(g)
    return bool(wd) and SLOT_OF.get(ITEMS.get(iid, {}).get('kind')) in \
        [s for s, _ in wd['slots']]


def copy_of(c):
    return Character.from_dict(json.loads(json.dumps(c.to_dict())))


def draw_doll(g, s, c, x, y, w_=DOLL_W, h_=DOLL_H):
    """A character's doll, in front of the game's backdrop."""
    wd = spec(g)
    if wd.get('backdrop'):
        wd['backdrop'](s, x, y, w_, h_)
    else:
        s.rect(x, y, w_, h_, rgb('#34304a'))
    img = wd['doll'](c)
    s.set_clip(x, y, w_, h_)
    s.blit(img, x + (w_ - img.w) // 2, y + h_ - img.h - 2)
    s.set_clip()
    s.frame(x - 1, y - 1, w_ + 2, h_ + 2, rgb('#8a7a5a'))


class WardrobeMode(Mode):
    full = True

    def __init__(self, i=0, stock=None, title='', then=None, only=None):
        self.i = i
        self.stock = stock
        self.title = title
        self.then = then
        self.only = only            # can't switch to anyone else
        self.sel = 0
        self.trial = None
        self.btns = self.rows = self.arrows = []

    @property
    def roster_sel(self):
        return self.i

    # ------------------------------------------------------------- state

    def begin(self, g):
        """Start dressing party member self.i, on a copy."""
        c = g.party[self.i]
        self.trial = copy_of(c)
        self.own = list(g.st.wardrobe) + [
            c.equip[s] for s, _ in spec(g)['slots'] if c.equip.get(s)]

    def rows_of(self, g):
        wd = spec(g)
        return [('slot', s, label) for s, label in wd['slots']] + \
            [('look', k, label) for k, label, _ in wd.get('looks', [])]

    def choices(self, g, row):
        """What a row goes through: item ids (None for nothing), or the
        values of a look."""
        kind, key, _ = row
        if kind == 'look':
            return [v for v, _ in dict((k, vs) for k, _, vs in
                                       spec(g)['looks'])[key]]
        out = [None]
        for iid in self.own + list(self.stock or []):
            if SLOT_OF.get(ITEMS[iid]['kind']) == key and iid not in out \
                    and can_use(self.trial.cls, ITEMS[iid]):
                out.append(iid)
        return out

    def unpaid(self, g):
        """The pieces being tried on that the party doesn't own."""
        own = list(self.own)
        out = []
        for s, _ in spec(g)['slots']:
            iid = self.trial.equip.get(s)
            if iid in own:
                own.remove(iid)
            elif iid:
                out.append(iid)
        return out

    def cost(self, g):
        return sum(ITEMS[i].get('price', 0) for i in self.unpaid(g))

    def changed(self, g):
        c = g.party[self.i]
        t = self.trial
        return (t.equip, t.look, t.dyes) != (c.equip, c.look, c.dyes)

    def commit(self, g):
        """Keep the new clothes; False (having said why) if it can't be."""
        if not self.trial:
            self.begin(g)
        wd = spec(g)
        why = wd['problem'](self.trial) if wd.get('problem') else None
        cost = self.cost(g)
        if not why and cost > g.st.gold:
            why = 'That comes to %d %s, and you have %d.' % (
                cost, w('money'), g.st.gold)
        if why:
            g.sound.play('bump')
            g.tell(why, view=self.view)
            return False
        if cost:
            g.st.gold -= cost
            g.sound.play('coin')
            g.say('%s buys %s for %d %s.' % (
                self.trial.name, ', '.join(ITEMS[i]['name']
                                           for i in self.unpaid(g)),
                cost, w('money')))
        left = self.own + self.unpaid(g)
        for s, _ in wd['slots']:
            if self.trial.equip.get(s):
                left.remove(self.trial.equip[s])
        c = g.party[self.i]
        c.equip, c.look, c.dyes = (self.trial.equip, self.trial.look,
                                   self.trial.dyes)
        g.st.wardrobe = left
        self.begin(g)
        return True

    # ----------------------------------------------------------- drawing

    def view(self, g, s):
        """What a menu over the dressing room shows in the view."""
        s.rect(VX, VY, VW, VH, rgb('#1e1a16'))
        draw_doll(g, s, self.trial, VX + (VW - DOLL_W) // 2, VY + 1)

    def value_name(self, g, row):
        kind, key, _ = row
        if kind == 'slot':
            iid = self.trial.equip.get(key)
            return ITEMS[iid]['name'] if iid else '-'
        vals = dict((k, vs) for k, _, vs in spec(g)['looks'])[key]
        return dict(vals).get(self.trial.look.get(key), vals[0][1])

    def swatches(self, g, row):
        kind, key, _ = row
        if kind == 'look':
            v = self.trial.look.get(key)
            return [v] if isinstance(v, str) and v.startswith('#') else []
        iid = self.trial.equip.get(key)
        return self.colours(iid) if iid else []

    def colours(self, iid):
        return list(self.trial.dyes.get(iid) or
                    ITEMS[iid].get('colours', ()))

    def draw(self, g, s):
        if self.trial is None:
            self.begin(g)
        wd = spec(g)
        t = self.trial
        x0, y0, ww, hh = 8, 8, 624, 266
        s.rect(x0, y0, ww, hh, rgb('#1e1a16'))
        s.bevel(x0, y0, ww, hh, rgb('#8a7a5a'), rgb('#0a0806'), 2)
        draw_doll(g, s, t, DOLL_X, DOLL_Y)
        y = 18
        s.text(ROW_X, y, t.name, GOLD, scale=2)
        room = ROW_W - font.width(t.name) * 2 - 8
        s.text(ROW_X + ROW_W, y + 6,
               font.fit(self.title or 'Dressing room', room), DIM,
               align='right')
        y += 24
        rows = self.rows_of(g)
        self.sel = min(self.sel, len(rows) - 1)
        self.rows, self.arrows = [], []
        unpaid = self.unpaid(g)
        step = min(font.LINE, (DOLL_Y + DOLL_H - y - 4) // len(rows))
        for n, row in enumerate(rows):
            if row[0] == 'look' and rows[n - 1][0] == 'slot':
                s.rect(ROW_X, y + 1, ROW_W, 1, rgb('#4a3e2a'))
                y += 4
            if n == self.sel:
                s.rect(ROW_X - 3, y - 1, ROW_W + 6, step, rgb('#4a3c26'))
            s.text(ROW_X, y, row[2], GOLD if n == self.sel else DIM)
            s.text(ROW_X + 52, y, font.LEFT, GOLD if n == self.sel else DIM)
            s.text(ROW_X + ROW_W - 8, y, font.RIGHT,
                   GOLD if n == self.sel else DIM)
            worn = row[0] == 'look' or t.equip.get(row[1])
            s.text(ROW_X + 64, y, self.value_name(g, row),
                   rgb('#ff9a80') if row[0] == 'slot' and
                   t.equip.get(row[1]) in unpaid else TXT if worn else DIM)
            sw = self.swatches(g, row)
            for j, c in enumerate(reversed(sw)):
                s.rect(ROW_X + ROW_W - 21 - j * 10, y, 8, 8, rgb(c))
            self.rows.append((n, y))
            y += step
        # about it all
        y = 18
        row = rows[self.sel]
        iid = t.equip.get(row[1]) if row[0] == 'slot' else None
        if iid:
            it = ITEMS[iid]
            for line in font.wrap(it['name'], INFO_W):
                s.text(INFO_X, y, line, GOLD)
                y += font.LINE
            text = wd['describe'](iid) if wd.get('describe') else \
                it.get('text', '')
            for line in font.wrap(text, INFO_W):
                s.text(INFO_X, y, line, TXT)
                y += font.LINE
            if iid in unpaid:
                s.text(INFO_X, y, 'Price: %d %s' % (it.get('price', 0),
                                                    w('money')),
                       rgb('#ff9a80'))
        elif row[0] == 'slot':
            n = len(self.choices(g, row)) - 1
            s.text(INFO_X, y, 'Nothing here.' if n else
                   'Nothing to wear here.', DIM)
            if n:
                s.text(INFO_X, y + font.LINE, '%d to choose from.' % n, DIM)
        y = 104
        s.rect(INFO_X, y - 5, INFO_W, 1, rgb('#4a3e2a'))
        for a, b in (wd['info'](g, t) if wd.get('info') else []):
            if b is None:
                for line in font.wrap(a, INFO_W):
                    s.text(INFO_X, y, line, DIM)
                    y += font.LINE
                continue
            s.text(INFO_X, y, a, TXT)
            s.text(INFO_X + INFO_W, y, b, GOLD, align='right')
            y += font.LINE
        y = DOLL_Y + DOLL_H - 10
        if self.stock is not None:
            cost = self.cost(g)
            s.text(INFO_X, y, 'You have %d %s.' % (g.st.gold, w('money')),
                   TXT)
            if cost:
                s.text(INFO_X + INFO_W, y, 'To pay: %d' % cost,
                       rgb('#ff9a80'), align='right')
        b = [('Colour', 'c'), ('Trim', 'v'), ('Strip', 'x'),
             ('Outfits', 'o')]
        if self.only is None and len(g.party) > 1:
            b.append(('Next ' + font.RIGHT, 'tab'))
        b += [('Cancel', 'esc'),
              ('Buy' if self.unpaid(g) else 'Done', 'enter')]
        self.btns = draw_buttons(s, b, x0 + 12, y0 + hh - 20, ww - 24)

    # -------------------------------------------------------------- keys

    def cycle(self, g, d):
        row = self.rows_of(g)[self.sel]
        vals = self.choices(g, row)
        store = self.trial.equip if row[0] == 'slot' else self.trial.look
        cur = store.get(row[1])
        n = vals.index(cur) if cur in vals else 0
        store[row[1]] = vals[(n + d) % len(vals)]
        g.sound.play('menu')

    def dye(self, g, which):
        row = self.rows_of(g)[self.sel]
        iid = self.trial.equip.get(row[1]) if row[0] == 'slot' else None
        cols = self.colours(iid) if iid else []
        if which >= len(cols):
            g.sound.play('bump')
            return
        dyes = spec(g).get('dyes', DYES)
        n = dyes.index(cols[which]) if cols[which] in dyes else -1
        cols[which] = dyes[(n + 1) % len(dyes)]
        self.trial.dyes[iid] = cols
        g.sound.play('menu')

    def switch(self, g, i):
        """Dress someone else, keeping what's been chosen here."""
        if self.only is not None or not 0 <= i < len(g.party) or i == self.i:
            return
        if self.changed(g) and not self.commit(g):
            return
        self.i = i
        self.begin(g)

    def outfits(self, g):
        c = g.party[self.i]
        opts = [('Wear "%s"' % name, ('wear', name))
                for name in sorted(c.outfits)]
        opts.append(('Remember this outfit', ('save', None),
                     len(c.outfits) < 12))
        if c.outfits:
            opts.append(('Forget an outfit', ('drop', None)))
        opts.append(('Back', ('back', None)))

        def save(name):
            t = self.trial
            c.outfits[name] = json.loads(json.dumps(
                dict(equip=t.equip, look=t.look, dyes=t.dyes)))

        def pick(v):
            what, name = v
            if what == 'wear':
                self.wear(g, c.outfits[name])
            elif what == 'save':
                g.push(TextInput('Outfits', 'What shall it be called?', save,
                                 initial='Outfit %d' % (len(c.outfits) + 1),
                                 on_cancel=lambda: None, view=self.view))
            elif what == 'drop':
                g.ask('Forget which?', [(n, n) for n in sorted(c.outfits)],
                      lambda n: c.outfits.pop(n), on_cancel=lambda: None,
                      view=self.view)
        g.ask('Outfits', opts, pick, on_cancel=lambda: None, view=self.view)

    def wear(self, g, outfit):
        """Put on a remembered outfit, as far as the pieces are here."""
        outfit = json.loads(json.dumps(outfit))
        missing = []
        for s, _ in spec(g)['slots']:
            iid = outfit['equip'].get(s)
            if iid and iid not in self.own and spec(g).get('stand_in'):
                # another form of it will do (a torn one, say)
                other = spec(g)['stand_in'](iid)
                if other in self.own:
                    iid = other
            if iid and iid not in self.own:
                missing.append(ITEMS[iid]['name'] if iid in ITEMS else iid)
                iid = None
            self.trial.equip[s] = iid
        self.trial.look.update(outfit['look'])
        self.trial.dyes.update(outfit['dyes'])
        if missing:
            g.tell("These aren't in the wardrobe now: %s."
                   % ', '.join(missing), view=self.view)

    def key(self, g, k):
        if self.trial is None:
            self.begin(g)
        n = len(self.rows_of(g))
        if k in ('up', 'w'):
            self.sel = (self.sel - 1) % n
        elif k in ('down', 's'):
            self.sel = (self.sel + 1) % n
        elif k in ('left', 'a'):
            self.cycle(g, -1)
        elif k in ('right', 'd', 'space'):
            self.cycle(g, 1)
        elif k == 'c':
            self.dye(g, 0)
        elif k == 'v':
            self.dye(g, 1)
        elif k == 'x':
            for s, _ in spec(g)['slots']:
                self.trial.equip[s] = None
        elif k == 'o':
            self.outfits(g)
        elif k == 'tab':
            self.switch(g, (self.i + 1) % len(g.party))
        elif len(k) == 1 and k in '123456':
            self.switch(g, int(k) - 1)
        elif k == 'enter':
            if not self.changed(g) or self.commit(g):
                self.close(g)
        elif k == 'esc':
            self.close(g)

    def close(self, g):
        g.pop(self)
        if self.then:
            self.then()

    def click(self, g, x, y):
        if self.trial is None:
            self.begin(g)
        b = hit_button(self.btns, x, y)
        if b:
            self.key(g, b)
            return
        if RY <= y < RY + RH:
            self.switch(g, (y - RY - 19) // 15)
            return
        for n, ry in self.rows:
            if ry - 1 <= y < ry + font.LINE - 1 and \
                    ROW_X - 3 <= x < ROW_X + ROW_W + 3:
                self.sel = n
                if x < ROW_X + 64 and x >= ROW_X + 46:
                    self.cycle(g, -1)
                elif x >= ROW_X + ROW_W - 12:
                    self.cycle(g, 1)
                return


def check(gdef, art_errors=None):
    """Problems with a game's WARDROBE, for the self-test."""
    from . import rules
    wd = getattr(gdef, 'WARDROBE', None)
    if not wd:
        return []
    out = []
    for s, _ in wd['slots']:
        if s not in rules.SLOTS:
            out.append('wardrobe: %r is not in rules.SLOTS' % s)
    for iid in wd.get('start', []):
        if iid not in ITEMS:
            out.append('wardrobe: no item %r' % iid)
    for key, _, vals in wd.get('looks', []):
        if not vals:
            out.append('wardrobe: nothing to choose for %r' % key)
    return out
