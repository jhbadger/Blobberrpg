"""Fights in The Sunshine Squad: the Super Babes manoeuvres.

Everything costs Power Points.  A heroine gives her orders one at a time:
a Punch, a Haymaker, an Attack to Off-Balance, a Love Tap, the Whip (a
stern talking-to), her powers, or cover.  She may try to Do It Twice, and
may spend a Blunder Point to make certain of it all.  Heroines who combine
their attacks on one foe have them count as a single blow, so its armour
only helps once.
"""

from blobber import rules
from blobber.combat import CombatMode, called, cap
from blobber.game import Menu, INK_HI
from blobber.rules import ITEMS, Foe, Group, roll
from blobber.wardrobe import WardrobeMode
from blobber.words import w

import sunshine_rules as R
from sunshine_rules import P, lv

# the powers a heroine can turn on a foe, and what they ask for
ATTACKS = ('blast', 'big', 'brain', 'suck', 'blind', 'illus', 'minds',
           'machines')
# what can go into a Combination Attack: anything aimed at one foe to hurt it
COMBINES = ('punch', 'hay')
COMBINE_POWERS = ('blast', 'brain')


class Crook(Foe):
    """A foe, with what's been done to them."""

    def __init__(self, kind, rng):
        super().__init__(kind, rng)
        self.off = 0            # off balance: easier to hit, and harder
        self.dazed = 0          # rounds of doing nothing


class Gang(Group):
    def __init__(self, kind, n, dist, rng):
        super().__init__(kind, 0, dist, rng)
        self.foes = [Crook(kind, rng) for _ in range(n)]


class State:
    """What a fight has done to one heroine."""

    def __init__(self):
        self.ff = False         # forcefield up
        self.invis = False
        self.grown = 0
        self.cover = False
        self.off = 0
        self.out = 0            # rounds she'll be out cold
        self.frac = 0.0         # of a PP, on its way back
        self.talked = set()     # groups she has tried the Whip on
        self.twice = False
        self.blunder = False
        self.combine = False


def mental(c):
    return R.table('iq', c.iq)[1][0]


def quick(c):
    """How soon she acts, beside a d10."""
    return c.dx // 10 - 2 * c.extra.get('stiff', 0)


class BabesCombat(CombatMode):
    place = 'Super Battle!'

    def __init__(self, g, groups, on_win=None, can_run=True,
                 fled_back=False):
        super().__init__(g, groups, on_win, can_run, fled_back)
        self.groups = [Gang(grp.kind, len(grp.foes), grp.dist, g.rng)
                       for grp in self.groups]
        self.hs = {}
        self.combined = []      # who combined in the last round
        self.pool = None        # the blows of a Combination Attack so far
        for c in g.party:
            if c.status == 'asleep':
                c.status = 'ok'

    def h(self, c):
        return self.hs.setdefault(c.name, State())

    # ------------------------------------------------------------ orders

    def round_menu(self, g):
        self.phase = 'menu'
        self.orders = {}
        for s in self.hs.values():
            s.twice = s.blunder = s.combine = False
        opts = [('Fight!', 'fight'),
                ('Same again', 'again', bool(getattr(self, 'last', None))),
                ('Everyone just punches', 'punch'),
                ('Run for it', 'run', self.can_run)]
        g.push(Menu('Fight or run?', opts, lambda v: self.chose(g, v),
                    text='You face:\n' + self.groups_text(),
                    view=self.draw_view, place=self.place))

    def chose(self, g, v):
        if v == 'fight':
            self.order(g, 0)
        elif v in ('again', 'punch'):
            for i, c in enumerate(g.party):
                if not c.able:
                    continue
                old = getattr(self, 'last', {}).get(i) if v == 'again' \
                    else None
                self.orders[i] = old or self.easy(g, i)
                self.h(c).combine = bool(old) and c.name in self.combined
            self.go(g)
        else:
            able = g.able()
            quick = sum(c.dx for c in able) / max(1, len(able))
            top = max(grp.m['level'] for _, grp in self.live_groups())
            if g.rng.randint(1, 100) <= max(15, min(
                    90, 55 + quick - top * 4)):
                self.start_play(g, [('The Squad makes a tactical '
                                     'withdrawal!', None)], 'fled')
            else:
                self.start_play(
                    g, [('The way is cut off!', None)] +
                    self.simulate(g, party_acts=False), None)

    def easy(self, g, i):
        """What she does when told just to get on with it."""
        c = g.party[i]
        reach = self.reach(g, c, i)
        if not reach:
            for p in ('blast', 'brain'):
                live = [gi for gi, grp in self.live_groups()
                        if not (p == 'brain' and grp.m.get('robot'))]
                if lv(c, p) and live and c.sp >= self.cost(c, p) * 2:
                    return ('power', p, live[0])
            return ('cover',)
        return ('punch', reach[0][0])

    def go(self, g):
        self.last = dict(self.orders)
        self.combined = [c.name for c in g.party if self.h(c).combine]
        self.start_play(g, self.simulate(g), None)

    def rank(self, g, c):
        """Where she stands among those still standing."""
        able = [o for o in g.party if o.able]
        return able.index(c) if c in able else 9

    def reach(self, g, c, i=None):
        """The groups she can hit: the nearest for the first three on
        their feet, and any for a flier, an acrobat or a gun."""
        wp = R.weapon(c) or {}
        far = wp.get('range') or lv(c, 'flight') or lv(c, 'acro') or \
            self.h(c).grown > 4
        return [(gi, grp) for gi, grp in self.live_groups()
                if far or (grp.dist <= 10 and self.rank(g, c) < 3)]

    def cost(self, c, p):
        """The PP a power takes."""
        n = lv(c, p)
        return {'blast': n, 'big': n * 3, 'brain': n * 3, 'suck': 4,
                'blind': 10, 'illus': 15, 'minds': 25, 'machines': 5,
                'ff': 0, 'invis': 10, 'growth': 5 * n, 'costume': 5,
                'heal': 2}.get(p, 0)

    def dice_for(self, c, p):
        """The d6s of a power: as many as she has, or can pay for."""
        each = 1 if p == 'blast' else 3
        n = min(lv(c, p), c.sp // each)
        extra = (R.weapon(c) or {}).get('focus', 0) if n else 0
        return n, n * each, n + extra

    def order(self, g, i, sel=0):
        i = self.next_able(g, i)
        if i is None:
            self.go(g)
            return
        c = g.party[i]
        s = self.h(c)
        reach = self.reach(g, c, i)
        wp = R.weapon(c) or {}
        gun = wp.get('range')
        near = bool(reach)
        opts = [('%s\t%s' % (cap(wp.get('verb', 'Punch').rstrip('s'))
                             if not gun else 'Shoot (%s)' % wp['shot'],
                             '0' if gun else '2'), 'punch', near),
                ('Haymaker\t3', 'hay', near and c.sp >= 3 and not gun),
                ('Off-balance them\t1', 'trip', near and c.sp >= 1),
                ('Love Tap\t2', 'tap', near and c.sp >= 2 and any(
                    grp.m.get('mook') for _, grp in reach)),
                ('The Whip (%d)\t2' % R.whip_bonus(c, g, s.grown), 'whip',
                 c.sp >= 2 and any(gi not in s.talked and
                                   not grp.m.get('robot')
                                   for gi, grp in self.live_groups())),
                ('Take cover\t0', 'cover')]
        if self.powers(c):
            opts.append(('Powers...', 'powers'))
        if any(self.usable(iid) for iid in c.pack):
            opts.append(('Use something...', 'use'))
        opts.append(('Do It Twice: %s\t3' % ('YES' if s.twice else 'no'),
                     'twice', c.sp >= 5))
        opts.append(('Combine attacks: %s\t2' % (
            'YES' if s.combine else 'no'), 'combine',
            s.combine or c.sp >= 4))
        opts.append(('Blunder Point (%d of %d): %s' % (
            c.bp, R.MAX_BP, 'YES' if s.blunder else 'no'), 'blunder',
            s.blunder or c.bp < R.MAX_BP))

        def back():
            j = self.next_able(g, i - 1, -1) if i else None
            if j is None:
                self.round_menu(g)
            else:
                self.orders.pop(j, None)
                self.order(g, j)

        def done(order):
            self.orders[i] = order
            self.order(g, i + 1)

        def pick(v):
            if v in ('punch', 'hay', 'trip', 'tap', 'whip'):
                groups = reach
                if v == 'tap':
                    groups = [x for x in reach if x[1].m.get('mook')]
                elif v == 'whip':
                    groups = [x for x in self.live_groups() if
                              x[0] not in s.talked and
                              not x[1].m.get('robot')]
                if len(groups) == 1:
                    done((v, groups[0][0]))
                else:
                    self.choose_group(g, i, groups, lambda gi: done((v, gi)))
            elif v == 'cover':
                done(('cover',))
            elif v == 'powers':
                self.choose_power(g, i, done)
            elif v == 'use':
                self.choose_item(g, i, [j for j, iid in enumerate(c.pack)
                                        if self.usable(iid)])
            elif v == 'twice':
                s.twice = not s.twice
                self.order(g, i, 0)
            elif v == 'combine':
                s.combine = not s.combine
                self.order(g, i, 0)
            elif v == 'blunder':
                s.blunder = not s.blunder
                self.order(g, i, 0)

        text = self.groups_text()
        up = [t for t, on in (('forcefield up', s.ff),
                              ('invisible', s.invis),
                              ('%d feet tall' % (6 + 11 * s.grown // 2),
                               s.grown), ('off balance', s.off)) if on]
        if up:
            text += '\n(%s)' % ', '.join(up)
        for gi, grp in self.live_groups():
            team = [g.party[j].name for j in self.orders
                    if j != i and self.joins(g, j) == gi]
            if team:
                text += '\nCombining on the %s: %s.' % (
                    grp.m['name'] if len(grp.alive) == 1 else
                    grp.m['plural'], ', '.join(team))
        g.push(Menu("%s's turn" % c.name, opts, pick, text=text,
                    on_cancel=back, view=self.draw_view, place=self.place,
                    roster_sel=i, sel=sel))

    def powers(self, c):
        return [p for p in ATTACKS + ('heal', 'ff', 'growth', 'invis',
                                      'costume') if lv(c, p)]

    def choose_power(self, g, i, done):
        c = g.party[i]
        s = self.h(c)
        live = self.live_groups()
        robots = any(grp.m.get('robot') for _, grp in live)
        people = any(not grp.m.get('robot') for _, grp in live)
        opts = []
        for p in self.powers(c):
            name, cost = P[p]['name'], self.cost(c, p)
            ok = c.sp >= cost
            if p in ('blast', 'big', 'brain'):
                n, cost, d = self.dice_for(c, p)
                name = '%s %dd6' % (name, d)
                ok = n > 0
            if p in ('brain', 'minds'):
                ok = ok and people
            elif p == 'illus':
                ok = ok and people
            elif p == 'machines':
                ok = ok and robots
            elif p == 'ff':
                name += ': drop it' if s.ff else ': raise it'
                cost = (lv(c, 'ff') + 1) // 2
            elif p == 'growth':
                name += ': shrink back' if s.grown else ''
                cost = 0 if s.grown else cost
                ok = s.grown or ok
            elif p == 'invis':
                name += ': stop' if s.invis else ''
            opts.append(('%s\t%d' % (name, cost), p, bool(ok)))

        def pick(p):
            if p == 'heal':
                self.choose_ally(g, i, lambda t: done(('power', p, t)),
                                 'Heal whom?')
                return
            if p == 'costume':
                c.sp -= 5
                g.push(WardrobeMode(i, title='Costume Change!', only=True,
                                    then=lambda: self.order(g, i)))
                return
            if p in ('ff', 'invis', 'growth'):
                done(('power', p, None))
                return
            groups = [x for x in self.live_groups() if
                      (p != 'machines' or x[1].m.get('robot')) and
                      (p not in ('brain', 'minds', 'illus') or
                       not x[1].m.get('robot'))]
            if len(groups) == 1:
                done(('power', p, groups[0][0]))
            else:
                self.choose_group(g, i, groups,
                                  lambda gi: done(('power', p, gi)))
        g.push(Menu("%s's powers" % c.name, opts, pick,
                    text='%d of %d Power Points.' % (c.sp, c.maxsp),
                    on_cancel=lambda: self.order(g, i), view=self.draw_view,
                    place=self.place, roster_sel=i))

    def choose_ally(self, g, i, then, title='On whom?'):
        g.push(Menu(title, [('%s\t%d/%d' % (c.name, c.hp, c.maxhp), j)
                            for j, c in enumerate(g.party)], then,
                    on_cancel=lambda: self.order(g, i), view=self.draw_view,
                    place=self.place, roster_sel=i))

    def usable(self, iid):
        return ITEMS.get(iid, {}).get('use') in ('heal', 'points', 'salts',
                                                 'evergreen', 'thaw')

    def choose_item(self, g, i, usable):
        c = g.party[i]

        def pick(j):
            iid = c.pack[j]
            if ITEMS[iid]['use'] in ('heal', 'salts', 'thaw'):
                self.choose_ally(g, i, lambda t: self.give_order(
                    g, i, ('use', iid, t)), 'For whom?')
            else:
                self.give_order(g, i, ('use', iid, i))
        g.push(Menu('%s uses' % c.name,
                    [(ITEMS[c.pack[j]]['name'], j) for j in usable], pick,
                    on_cancel=lambda: self.order(g, i), view=self.draw_view,
                    place=self.place, roster_sel=i))

    def give_order(self, g, i, order):
        self.orders[i] = order
        self.order(g, i + 1)

    # ------------------------------------------------ combination attacks

    def joins(self, g, i):
        """The group party member i is combining her attack on, or None."""
        o = self.orders.get(i)
        if not o or not self.h(g.party[i]).combine:
            return None
        if o[0] in COMBINES:
            return o[1]
        if o[0] == 'power' and o[1] in COMBINE_POWERS:
            return o[2]
        return None

    def teams(self, g):
        """Who's combining with whom: lists of party numbers.  One heroine
        can combine with herself, if she's doing it twice."""
        by = {}
        for i, c in enumerate(g.party):
            gi = self.joins(g, i) if c.able else None
            if gi is not None:
                by.setdefault(gi, []).append(i)
        return [t for t in by.values()
                if len(t) > 1 or self.h(g.party[t[0]]).twice]

    def team_act(self, g, team, beats):
        """A Combination Attack.  Everyone pays 2 PP and has to roll her
        level and a bit; if anyone can't, the blows land one by one."""
        team = [i for i in team if g.party[i].able]
        paid = [i for i in team if g.party[i].sp >= 4]
        if len(paid) < (2 if len(team) > 1 else 1):
            paid = []
        missed = []
        for i in paid:
            c = g.party[i]
            c.sp -= 2
            radio = 2 if any(it.get('radio') for it in R.worn(c)) else 0
            if not self.h(c).blunder and \
                    g.rng.randint(1, 20) > min(19, c.level + 10 + radio):
                missed.append(c.name)
        if paid and not missed:
            names = [g.party[i].name for i in paid]
            beats.append(('%s: "%s!"' % (
                ' and '.join([', '.join(names[:-1])] * (len(names) > 1) +
                             names[-1:]),
                g.rng.choice(['Together', 'Now', 'Sunshine Squad, GO',
                              'On three. Three'])), ('sound', 'level')))
            self.pool = []
        elif missed:
            beats.append(('%s %s a beat behind. So much for teamwork.' % (
                ' and '.join(missed), 'is' if len(missed) == 1 else 'are'),
                None))
        for i in paid:
            self.pc_act(g, i, beats, ())
        pool, self.pool = self.pool, None
        if pool:
            self.land(pool, beats)
        for i in team:
            if i not in paid:
                self.pc_act(g, i, beats, ())

    def land(self, pool, beats):
        """The pooled blows, as one for each foe they fell on."""
        done = {}
        for c, grp, gi, f, dmg, ignore in pool:
            done.setdefault(id(f), []).append((c, grp, gi, f, dmg, ignore))
        for blows in done.values():
            _, grp, gi, f, _, _ = blows[0]
            if f.hp <= 0:
                continue
            took = self.harm(None, None, grp, gi, f,
                             sum(b[4] for b in blows), beats,
                             '%s takes it%s:' % (
                                 cap(called(grp.m)),
                                 ' all at once' if len(blows) > 1 else ''),
                             max(b[5] for b in blows))
            self.reel(grp, f, took, beats)

    # --------------------------------------------------------- the round

    def simulate(self, g, party_acts=True):
        rng = g.rng
        beats = []
        self.pre_round = {i: (c.hp, c.status, c.sp)
                          for i, c in enumerate(g.party)}
        # upkeep: what comes back, and what stays up
        for i, c in enumerate(g.party):
            s = self.h(c)
            s.cover = False
            if not c.alive:
                s.ff = s.invis = False
                s.grown = 0
                continue
            back = R.regen(c) + sum(it.get('regen', 0) for it in R.worn(c))
            s.frac += back
            c.sp = min(c.maxsp, c.sp + int(s.frac))
            s.frac -= int(s.frac)
            if lv(c, 'regen') and c.hp < c.maxhp:
                c.hp = min(c.maxhp, c.hp + lv(c, 'regen'))
            for what, price in (('ff', (lv(c, 'ff') + 1) // 2),
                                ('invis', 10)):
                if getattr(s, what):
                    if c.sp < price or c.status != 'ok':
                        setattr(s, what, False)
                        beats.append(("%s's %s gives out." % (
                            c.name, P[what]['name'].lower()), None))
                    else:
                        c.sp -= price
            beats.append(('', self.snap(g, i)))
        acts = []
        if party_acts:
            teams = self.teams(g)
            # a team waits for its slowest
            for t in teams:
                acts.append((min(quick(g.party[i]) + rng.randint(1, 10) -
                                 (self.orders[i][0] == 'hay') for i in t),
                             2, t, None))
            busy = [i for t in teams for i in t]
            for i, c in enumerate(g.party):
                if c.able and i in self.orders and i not in busy:
                    acts.append((quick(c) + rng.randint(1, 10) -
                                 (self.orders[i][0] == 'hay'), 0, i, None))
                    if self.orders[i][0] == 'cover':
                        self.h(c).cover = True
        for gi, grp in enumerate(self.groups):
            for f in grp.alive:
                for _ in range(grp.m.get('acts', 1)):
                    acts.append((grp.m['ac'] // 2 + rng.randint(1, 10), 1,
                                 gi, f))
        acts.sort(key=lambda a: -a[0])
        for _, who, a, b in acts:
            if who == 0:
                self.pc_act(g, a, beats, ())
            elif who == 2:
                self.team_act(g, a, beats)
            else:
                self.foe_act(g, a, b, beats, ())
            if not any(grp.alive for grp in self.groups) or \
                    not any(c.able for c in g.party):
                break
        for i, c in enumerate(g.party):
            s = self.h(c)
            s.off = max(0, s.off - 1)
            s.twice = s.blunder = s.combine = False
            if c.status == 'asleep':
                s.out -= 1
                if s.out <= 0:
                    c.status = 'ok'
                    beats.append(('%s shakes her head and gets up.' % c.name,
                                  self.snap(g, i)))
        for grp in self.groups:
            for f in grp.alive:
                f.dazed = max(0, f.dazed - 1)
                f.off = max(0, f.off - 1)
            if grp.alive and grp.dist > 10 and not grp.m.get('range'):
                grp.dist -= 10
        return beats

    # the heroines

    def target(self, g, c, gi, anyone=False):
        """The group she's after, or another if it's gone."""
        ok = dict(self.live_groups()) if anyone else dict(self.reach(g, c))
        grp = self.groups[gi] if gi in ok else None
        if grp is None or not grp.alive:
            for gi, grp in ok.items():
                if grp.alive:
                    return gi, grp
            return None, None
        return gi, grp

    def hits(self, g, c, f, m, plus=0):
        """Roll to hit with a body."""
        s = self.h(c)
        if s.blunder:
            return True
        r = g.rng.randint(1, 20)
        return r == 20 or (r != 1 and r + R.to_hit(c) + plus - s.off +
                           f.off + (3 if f.dazed else 0) +
                           R.grown_hit(s.grown) >=
                           R.need(c.level, m['ac']))

    def harm(self, g, c, grp, gi, f, dmg, beats, text, ignore=0):
        """Damage to a foe: ignore is 0 (armour works), 1 (half) or 2."""
        if self.pool is not None:
            # part of a Combination Attack: it lands with the rest
            self.pool.append((c, grp, gi, f, dmg, ignore))
            beats.append((text.rstrip(':').rstrip() + '...', ('sound', 'hit')))
            return 0
        armour = grp.m['inv']
        armour = 0 if ignore == 2 else armour // 2 if ignore else armour
        dmg = max(0, dmg + f.off - armour)
        f.off = 0
        f.hp -= dmg
        if not dmg:
            beats.append((text + ' It just bounces off.', ('miss',)))
            return 0
        beats.append(('%s %d points.' % (text, dmg), ('foe', gi)))
        if f.hp <= 0:
            self.kill(grp, gi, f, beats)
        return dmg

    def kill(self, grp, gi, f, beats):
        f.hp = 0
        self.kills.append(grp.kind)
        m = grp.m
        beats.append(('The %s %s' % (m['name'], m.get('death') or (
            'falls to bits!' if m.get('robot') else 'is out cold!')), None))
        if not grp.alive:
            beats.append(('', ('gone', gi)))

    def pc_act(self, g, i, beats, _):
        c = g.party[i]
        if not c.able or i not in self.orders:
            return
        s = self.h(c)
        o = self.orders[i]
        times = 1
        if s.blunder:
            c.bp += 1
            beats.append(('%s throws caution, and dignity, to the wind!'
                          % c.name, ('sound', 'level')))
        if s.twice and c.sp >= 3 and o[0] not in ('hay', 'cover'):
            c.sp -= 3
            r = g.rng.randint(1, 20)
            if s.blunder or (r < 20 and r <= c.dx):
                times = 2
                beats.append(('%s Does It Twice!' % c.name, None))
            else:
                beats.append(("%s tries to do two things at once, and can't."
                              % c.name, None))
        for _ in range(times):
            if c.able and any(grp.alive for grp in self.groups):
                self.do(g, i, c, s, o, beats)
                beats.append(('', self.snap(g, i)))

    def do(self, g, i, c, s, o, beats):
        rng = g.rng
        what = o[0]
        if what == 'cover':
            beats.append(('%s takes cover.' % c.name, None))
        elif what == 'power':
            self.use_power(g, i, c, s, o[1], o[2], beats)
        elif what == 'use':
            self.use_thing(g, i, c, o[1], o[2], beats)
        elif what == 'whip':
            self.whip(g, c, s, o[1], beats)
        else:
            gi, grp = self.target(g, c, o[1])
            if grp is None:
                beats.append(('%s has nobody within reach.' % c.name, None))
                return
            self.strike(g, c, s, what, gi, grp, rng, beats)

    def strike(self, g, c, s, what, gi, grp, rng, beats):
        m = grp.m
        f = max(grp.alive, key=lambda x: (x.off, -x.hp))
        wp = R.weapon(c) or {}
        if wp.get('muscles', 0) > c.st:
            wp = {}
        who = called(m)
        if what == 'punch' and wp.get('range'):
            if self.hits(g, c, f, m):
                self.harm(g, c, grp, gi, f, roll(wp['shot'], rng), beats,
                          '%s %s %s:' % (c.name, wp['verb'], who))
            else:
                beats.append(('%s misses %s.' % (c.name, who), ('miss',)))
            return
        price = {'punch': 2, 'hay': 3, 'trip': 1, 'tap': 2}[what]
        weary = c.sp < price
        c.sp = max(0, c.sp - price)
        plus = 0
        if what == 'hay':
            # winding up: her level and a bit, or under, on a d20
            if s.blunder or rng.randint(1, 20) <= c.level + 8:
                plus = 1
            else:
                beats.append(('%s winds up, and up, and falls over.'
                              % c.name, ('miss',)))
                return
        if not self.hits(g, c, f, m, plus):
            beats.append(('%s swings at %s and misses.' % (c.name, who),
                          ('miss',)))
            return
        if what == 'trip':
            f.off += 3 + wp.get('trip', 0)
            beats.append(('%s knocks %s off balance!' % (c.name, who),
                          ('sound', 'hit')))
            return
        if what == 'tap':
            odds = min(95, f.hp + m['level'] * 8 - wp.get('tap', 0) -
                       c.level * 4)
            if s.blunder or rng.randint(1, 100) > odds:
                beats.append(('%s taps %s, ever so gently, on the chin.'
                              % (c.name, who), ('foe', gi)))
                self.kill(grp, gi, f, beats)
            else:
                beats.append(('%s taps %s on the chin. It only annoys.'
                              % (c.name, who), ('miss',)))
            return
        d, plus = R.punch_dice(c, s.grown)
        if R.weapon(c) and not wp:
            d -= R.weapon(c).get('d6', 0)
        dmg = max(1, roll(R.dice(d, plus), rng))
        if weary:
            dmg = (dmg + 1) // 2
        verb = wp.get('verb', 'claws' if lv(c, 'claws') else 'punches')
        if what == 'hay':
            dmg *= 2
            verb = 'brings up a haymaker from the floor at'
        done = self.harm(g, c, grp, gi, f, dmg, beats,
                         '%s %s %s:' % (c.name, verb, who), lv(c, 'claws'))
        self.reel(grp, f, done, beats)

    def reel(self, grp, f, done, beats):
        """Struck for effect: a hard enough blow sends them flying."""
        if done >= 25 and f.hp > 0 and not grp.m.get('unique'):
            f.dazed = max(f.dazed, 1)
            beats.append(('They go through the nearest wall, and need a '
                          'moment.', ('sound', 'trap')))

    def whip(self, g, c, s, gi, beats):
        """Talking them out of it: PERSONALITY, FAME and Style against
        BRAINS, and how many there are to impress."""
        gi, grp = self.target(g, c, gi, anyone=True)
        if grp is None:
            return
        c.sp = max(0, c.sp - 2)
        s.talked.add(gi)
        m = grp.m
        mine = R.whip_bonus(c, g, s.grown) + g.rng.randint(1, 6)
        theirs = m['brains'] + m['level'] * 2 + g.rng.randint(1, 6) + \
            len(grp.alive)
        if s.blunder:
            mine = max(mine, theirs * 2)
        line = g.rng.choice([
            'Does your mother know where you are?', 'You, with the hair. Sit '
            'down.', 'I have had a very long day.', 'Is THAT what you wore '
            'to a robbery?', 'Crime does not pay, and neither does that '
            'tie.', "There's an easy way, and there's a fun way."])
        beats.append(('%s cracks the Whip: "%s"' % (c.name, line),
                      ('sound', 'menu')))
        name = m['name'] if len(grp.alive) == 1 else m['plural']
        if mine >= theirs * 3 and not m.get('unique'):
            for f in list(grp.alive):
                f.hp = 0
                self.kills.append(grp.kind)
            beats.append(('The %s put their hands up and apologise.' % name,
                          ('foe', gi)))
            beats.append(('', ('gone', gi)))
        elif mine >= theirs:
            n = g.rng.randint(1, 3) if mine >= theirs * 2 and \
                not m.get('unique') else 1
            for f in grp.alive:
                f.dazed = max(f.dazed, n + 1)
            beats.append(('The %s %s.' % (
                name, 'can only stare' if n == 1 else
                'stand there with nothing to say at all'), None))
        else:
            beats.append(('The %s %s unmoved.' % (
                name, 'is' if len(grp.alive) == 1 else 'are'), None))

    def use_power(self, g, i, c, s, p, tgt, beats):
        rng = g.rng
        cost = self.cost(c, p)
        if p == 'ff':
            s.ff = not s.ff
            if s.ff:
                c.sp = max(0, c.sp - (lv(c, 'ff') + 1) // 2)
            beats.append(("%s's forcefield %s." % (
                c.name, 'shimmers into being' if s.ff else 'winks out'),
                ('spell', '#60c0ff')))
            return
        if p == 'growth' and s.grown:
            s.grown = 0
            beats.append(('%s shrinks back to her own size.' % c.name, None))
            return
        if p == 'invis' and s.invis:
            s.invis = False
            beats.append(('%s reappears.' % c.name, None))
            return
        if c.sp < (2 if p == 'heal' else 1 if p in ('blast', 'big', 'brain')
                   else cost):
            beats.append((w('too_few', c.name), None))
            return
        if p == 'growth':
            c.sp -= cost
            s.grown = lv(c, 'growth')
            beats.append(('%s GROWS! %d feet, and the ceiling had better '
                          'watch itself.' % (c.name, 6 + 11 * s.grown // 2),
                          ('spell', '#80e060', 'level')))
            return
        if p == 'invis':
            c.sp -= cost
            s.invis = True
            beats.append(('%s fades from sight.' % c.name,
                          ('spell', '#a0a0ff')))
            return
        if p == 'heal':
            self.heal(g, c, tgt, beats)
            return
        gi, grp = self.target(g, c, tgt, anyone=True)
        if grp is None:
            return
        m = grp.m
        if m.get('robot') and p in ('brain', 'minds', 'illus') or \
                p == 'machines' and not m.get('robot'):
            beats.append(("%s's power finds nothing to take hold of."
                          % c.name, None))
            return
        name = m['name'] if len(grp.alive) == 1 else m['plural']
        if p in ('blast', 'big', 'brain'):
            _, pay, d = self.dice_for(c, p)
            c.sp -= pay
            col, what = {
                'blast': ('#ffe060', 'lets fly at'),
                'big': ('#ffa040', 'lets go everything at'),
                'brain': ('#d070ff', 'thinks very hard at')}[p]
            beats.append(('%s %s the %s!' % (c.name, what, name),
                          ('spell', col)))
            foes = grp.alive if p == 'big' else [max(
                grp.alive, key=lambda x: (x.off, -x.hp))]
            for f in list(foes):
                if p == 'brain':
                    r = rng.randint(1, 20)
                    hit = s.blunder or r == 20 or r + mental(c) + 4 >= \
                        R.need(c.level, R.table('iq', m['brains'])[1][1])
                else:
                    hit = self.hits(g, c, f, m, 2 if p == 'big' else 0)
                if hit:
                    self.harm(g, c, grp, gi, f, roll(R.dice(d), rng), beats,
                              '%s takes' % cap(called(m)),
                              2 if p == 'brain' else 0)
                else:
                    beats.append(('%s is missed.' % cap(called(m)),
                                  ('miss',)))
            return
        c.sp -= cost
        if p == 'suck':
            f = max(grp.alive, key=lambda x: x.hp)
            dmg = roll('4d6', rng) * (2 if m.get('robot') else 1)
            f.hp -= dmg
            c.sp = min(c.maxsp, c.sp + dmg // 2)
            beats.append(('%s drains %s: %d points.' % (c.name, called(m),
                                                        dmg),
                          ('spell', '#60ffff')))
            if f.hp <= 0:
                self.kill(grp, gi, f, beats)
            return
        edge = mental(c) + c.level - m['level'] * 2
        if p in ('minds', 'machines'):
            f = min(grp.alive, key=lambda x: -x.hp)
            if not m.get('unique') and (s.blunder or rng.randint(1, 20) <=
                                        13 + edge):
                beats.append(('%s %s %s, and it walks off the job.' % (
                    c.name, 'talks sweetly to the circuits of' if
                    p == 'machines' else 'looks deep into the eyes of',
                    called(m)), ('spell', '#ff80ff')))
                f.hp = 0
                self.kills.append(grp.kind)
                if not grp.alive:
                    beats.append(('', ('gone', gi)))
            else:
                beats.append(('%s shakes it off.' % cap(called(m)), None))
            return
        n = 0
        top = 2 if p == 'blind' else 3
        for f in grp.alive:
            if s.blunder or rng.randint(1, 20) <= (
                    10 if m.get('unique') else 16) + edge:
                f.dazed = max(f.dazed, 1 + rng.randint(
                    1, 1 if m.get('unique') else top))
                n += 1
        beats.append(('%s %s' % (c.name, 'goes off like a flashbulb!' if
                                 p == 'blind' else 'fills the room with '
                                 'things that are not there!'),
                      ('spell', '#ffffff' if p == 'blind' else '#b060ff')))
        beats.append(('%d of them %s.' % (
            n, 'can see nothing but spots' if p == 'blind' else
            'fight the shadows') if n else 'Nobody is taken in.', None))

    def heal(self, g, c, tgt, beats):
        """Healing: HTK for PP, a good handful at a time."""
        n = lv(c, 'heal')
        t = g.party[tgt]
        each = 1 if n >= 3 else 2
        if t.status == 'stoned' or t.status == 'dead' and n < 2:
            beats.append(('%s is past what %s can do.' % (t.name, c.name),
                          None))
            return
        amount = min(15 + 10 * n, c.sp // each, t.maxhp - t.hp)
        if t.status == 'asleep' or t.status == 'dead':
            t.status = 'ok'
            self.h(t).out = 0
            amount = max(1, amount)
        c.sp = max(0, c.sp - amount * each)
        t.hp = min(t.maxhp, t.hp + amount)
        beats.append(('%s lays a hand on %s: %d HTK.' % (
            c.name, 'herself' if t is c else t.name, amount),
            ('spell', '#70ff90', 'heal')))
        beats.append(('', self.snap(g, tgt)))

    def use_thing(self, g, i, c, iid, tgt, beats):
        if iid not in c.pack:
            beats.append(("%s can't find it." % c.name, None))
            return
        t = g.party[tgt]
        text = use_on(g, c, t, iid)
        if t.able:
            self.h(t).out = 0
        beats.append((text, ('sound', 'heal')))
        beats.append(('', self.snap(g, tgt)))

    # the other side

    def hurt(self, g, i, dmg, beats, text):
        c = g.party[i]
        s = self.h(c)
        shield = lv(c, 'ff') if s.ff else 0
        before = c.sp + c.hp
        lost = R.take(c, dmg + s.off, shield)
        s.off = 0
        took = before - c.sp - c.hp
        text = '%s %s' % (text, 'It bounces off.' if not took else
                          '%d points.' % took)
        rip = R.tear(c, took, g.rng)
        if rip:
            text += ' There goes the %s!' % rip
        if c.hp <= 0:
            c.hp = 0
            c.status = 'dead'
            beats.append((text, ('hurt', i, 0, 'dead', c.sp)))
            beats.append(('%s goes down!' % c.name, ('sound', 'die')))
            return True
        if lost:
            # in the HTK: roll under what's left, or it's lights out
            r = g.rng.randint(1, 100)
            over = r - c.hp - 30
            if over > 0:
                c.status = 'asleep'
                s.out = min(3, 1 + over // 12)
                beats.append((text, ('hurt', i, c.hp, c.status, c.sp)))
                beats.append(('%s is knocked cold!' % c.name, None))
                return False
        beats.append((text, ('hurt', i, c.hp, c.status, c.sp) if took else
                      ('miss',)))
        return False

    def foe_act(self, g, gi, f, beats, _):
        grp = self.groups[gi]
        m = grp.m
        rng = g.rng
        if f.hp <= 0:
            return
        if f.dazed:
            return
        up = [i for i, c in enumerate(g.party) if c.able]
        if not up:
            return
        if m.get('all') and rng.randint(1, 100) <= m['all'][0]:
            beats.append(('%s %s' % (
                m['name'] if m.get('proper') else 'The ' + m['name'],
                m['all'][2]),
                          ('spell', '#ff8040', 'trap')))
            for i in up:
                c = g.party[i]
                dmg = roll(m['all'][1], rng)
                if rules.save(c, 'breath', rng):
                    dmg //= 2
                self.hurt(g, i, dmg, beats, '%s:' % c.name)
            return
        if grp.dist > 10 and not m.get('range'):
            return
        targets = up if m.get('range') else up[:3]
        i = rng.choice(targets)
        c = g.party[i]
        s = self.h(c)
        verb = m.get('shoots', 'shoots at') if m.get('range') else \
            m.get('verb', 'swings at')
        r = rng.randint(1, 20)
        hard = R.hittability(c) + (5 if s.cover else 0) + \
            (8 if s.invis else 0) - (s.grown + 1) // 3
        if r == 20 or (r != 1 and r + s.off + m.get('hit', 5) - f.off >=
                       R.need(m['level'], hard)):
            took = self.hurt(g, i, roll(m['dmg'], rng), beats,
                             '%s %s %s:' % (cap(called(m)), verb, c.name))
            if not took and m.get('hold') and \
                    rng.randint(1, 100) <= m['hold']:
                s.off += 3
                beats.append(('%s is thrown off balance.' % c.name, None))
        else:
            beats.append(('%s %s %s and misses.' % (cap(called(m)), verb,
                                                    c.name), ('miss',)))

    # ---------------------------------------------------------- the end

    def win(self, g):
        super().win(g)
        for c in g.party:
            c.extra.pop('aided', None)
        self.shown = [t.replace('The foes are vanquished.',
                                'Justice, and good tailoring, prevail.')
                      .replace('survivor', 'heroine') for t in self.shown]
        tired = [c.name for c in g.party if c.status == 'dead']
        if tired:
            g.say('%s needs bringing round.' % ' and '.join(tired), INK_HI)


def use_on(g, c, t, iid):
    """c uses an item on t; what happened."""
    it = ITEMS[iid]
    use = it['use']
    if t.status == 'dead' and not it.get('revive') or \
            t.status == 'stoned' and use != 'thaw':
        return '%s is past the help of %s.' % (t.name, it['name'])
    c.pack.remove(iid)
    on = '' if t is c else ' on %s' % t.name
    if use == 'points':
        n = int(it['amount'])
        t.sp = min(t.maxsp, t.sp + n)
        return '%s %s the %s%s: %d PP.' % (c.name, it['verb'], it['name'],
                                           on, n)
    if use == 'thaw':
        t.extra.pop('stiff', None)
        if t.status == 'stoned':
            t.status, t.hp = 'ok', max(1, t.hp)
        return '%s %s the %s%s. %s can move again.' % (
            c.name, it['verb'], it['name'], on, t.name)
    if use == 'salts':
        if t.status == 'asleep':
            t.status = 'ok'
        return '%s %s the %s%s. Phew!' % (c.name, it['verb'], it['name'], on)
    if use == 'evergreen':
        t.hp, t.sp = t.maxhp, t.maxsp
        t.status = 'ok'
        if iid != 'evergreen':
            return '%s %s the %s, and feels marvellous.' % (
                c.name, it['verb'], it['name'])
        t.extra['evergreen'] = t.extra.get('evergreen', 0) + 1
        return '%s swallows the capsule, and feels seventeen.' % c.name
    n = roll(it['amount'], g.rng)
    t.status = 'ok'
    t.hp = min(t.maxhp, t.hp + n)
    return '%s %s the %s%s: %d HTK.' % (c.name, it['verb'], it['name'], on,
                                        n)
