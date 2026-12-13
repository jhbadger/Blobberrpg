"""Each game's own story, checked from start to finish: the endings and
the side quests.  for_game(name) gives the checks for a game; a game with
none here still gets every generic test in test_game.py."""

import util
from blobber.talk import answer


def npc(g, lid, ch):
    return g.levels[lid].legend[ch]['talk']


# ---------------------------------------------------------- The Ashen Crypt

def ashen_ending(t, gd):
    g = util.new_game(gd, strong=True)
    g.party[0].equip['weapon'] = 'embersword'
    g.change_level('crypt3', 12, 16, 2)
    g.modes = g.modes[:1]
    g.walk(0)                       # onto the throne
    util.fight_out(g)
    t.assertTrue(g.flag('kingdead'))
    t.assertTrue(g.has_item('crown'))
    g.move_to(12, 18)               # the portal home
    g.key('1')
    t.assertEqual(g.st.level, 'town')
    g.modes = g.modes[:1]
    g.st.x, g.st.y, g.st.facing = 14, 7, 0
    g.walk(0)                       # into the temple
    for _ in range(3):
        g.key('enter')
    t.assertTrue(g.st.won)


def ashen_mine(t, gd):
    g = util.new_game(gd, strong=True)
    brokk = npc(g, 'mine', 'b')
    t.assertIn('KING', answer(g, brokk, 'hammer'))
    g.change_level('mine', 17, 11, 2)
    g.modes = g.modes[:1]
    g.walk(0)
    util.fight_out(g)
    t.assertTrue(g.flag('koboldking'))
    t.assertTrue(g.has_item('brokkhammer'))
    gold = g.st.gold
    answer(g, brokk, 'hammer')
    answer(g, brokk, 'hammer')      # rewards come once
    t.assertTrue(g.has_item('runering'))
    t.assertEqual(g.st.gold, gold + 150)


def ashen_prisoner(t, gd):
    g = util.new_game(gd)
    nim = npc(g, 'crypt2', 'n')
    gold = g.st.gold
    t.assertIn('FOOTSTEPS', answer(g, nim, 'riddle'))
    t.assertEqual(g.st.gold, gold - 20)
    g.give_party('bonekey')
    answer(g, nim, 'out')
    t.assertTrue(g.flag('nimfree'))
    t.assertFalse(g.active(g.levels['crypt2'].sq(10, 3)).get('block'))


# -------------------------------------------------------------- Benediction

def bene_ending(t, gd):
    g = util.new_game(gd, strong=True)
    g.party[0].give('burninghand')
    g.party[0].equip_item(len(g.party[0].pack) - 1)
    g.party[1].give('litany')
    g.st.supplies['rounds'] = 999
    g.change_level('deck3', 12, 11, 2)
    g.modes = g.modes[:1]
    g.set_flag('guards')
    g.walk(0)                       # the Burning Hand opens the bone wall
    t.assertEqual((g.st.x, g.st.y), (12, 13))
    g.st.x, g.st.y, g.st.facing = 13, 16, 2
    g.walk(0)
    util.fight_out(g)
    t.assertTrue(g.flag('matriarch'))
    t.assertTrue(g.has_item('heart'))
    g.move_to(13, 18)
    g.key('1')
    t.assertEqual(g.st.level, 'ship')
    g.modes = g.modes[:1]
    g.st.x, g.st.y, g.st.facing = 3, 3, 0
    g.walk(0)                       # report to Command
    for _ in range(3):
        g.key('enter')
    t.assertTrue(g.st.won)


def bene_pilgrims(t, gd):
    g = util.new_game(gd, strong=True)
    g.change_level('mercy', 7, 8, 2)
    g.modes = g.modes[:1]
    g.walk(0)
    for _ in range(3):
        g.key('enter')
    g.modes = g.modes[:1]
    t.assertTrue(g.has_item('tomasicon'))
    g.st.x, g.st.y, g.st.facing = 14, 9, 2
    g.set_flag(g.sqkey(14, 10, ':open'))
    g.walk(0)
    util.fight_out(g)
    t.assertTrue(g.flag('captain'))
    t.assertTrue(g.has_item('mercyshield'))
    answer(g, npc(g, 'deck1', 'i'), 'tomas')
    t.assertTrue(g.flag('ilse_safe'))
    t.assertFalse(g.has_item('tomasicon'))


# ---------------------------------------------------------------- Dustwater

def dust_ending(t, gd):
    g = util.new_game(gd, strong=True)
    g.st.supplies.update(rounds=999, bolts=999)
    g.change_level('water', 17, 12, 0)
    g.modes = g.modes[:1]
    g.walk(0)                       # into the sump
    util.fight_out(g)
    t.assertTrue(g.flag('snapper'))
    t.assertTrue(g.has_item('filtercore'))
    g.change_level('bunk2', 3, 4, 0)
    g.modes = g.modes[:1]
    g.walk(0)                       # the seed bank
    for _ in range(4):
        g.key('1')
        g.key('enter')
    g.modes = g.modes[:1]
    t.assertTrue(g.has_item('seeds'))
    g.st.x, g.st.y, g.st.facing = 9, 10, 0
    g.walk(0)                       # the Guardian
    util.fight_out(g)
    t.assertTrue(g.flag('guardian'))
    t.assertTrue(g.has_item('fusioncell'))
    g.move_to(10, 11)               # the lift home
    g.key('1')
    t.assertEqual(g.st.level, 'village')
    g.modes = g.modes[:1]
    g.st.x, g.st.y, g.st.facing = 6, 4, 0
    g.walk(0)                       # into the purifier
    pages = g.mode.pages if hasattr(g.mode, 'pages') else []
    t.assertTrue(g.st.won)
    t.assertEqual(len(pages), 4)    # with the seeds' page
    t.assertFalse(g.has_item('filtercore'))


def dust_purifier_waits(t, gd):
    g = util.new_game(gd)
    g.give_party('filtercore')
    g.st.x, g.st.y, g.st.facing = 6, 4, 0
    g.walk(0)
    t.assertFalse(g.st.won)
    t.assertTrue(g.has_item('filtercore'))


def dust_bunker_way(t, gd):
    g = util.new_game(gd, strong=True)
    g.change_level('waste', 7, 5, 0)
    g.modes = g.modes[:1]
    g.walk(0)                       # Rusk's camp
    util.fight_out(g)
    t.assertTrue(g.flag('rusk'))
    t.assertTrue(g.has_item('keycard'))
    g.st.x, g.st.y, g.st.facing = 27, 19, 2
    g.walk(0)                       # the keycard opens the hatch
    g.modes = g.modes[:1]
    t.assertEqual((g.st.x, g.st.y), (27, 21))
    # the lower door wants the soldier's word
    g.change_level('bunk1', 17, 9, 2)
    g.modes = g.modes[:1]
    g.walk(0)
    for ch in 'sunrise':
        g.key(ch)
    g.key('enter')
    t.assertTrue(g.flag('bunkercode'))
    g.modes = g.modes[:1]
    g.walk(0)
    t.assertEqual((g.st.x, g.st.y), (17, 11))


def dust_mutation_rules(t, gd):
    import random
    from blobber import rules
    g = util.new_game(gd)
    rook, tusk, bolt, vesper = g.party[:4]
    t.assertEqual(bolt.maxhp, 50)               # androids are built so
    t.assertGreaterEqual(rook.maxhp, 60)
    t.assertEqual(rules.bonus(3), -3)
    t.assertEqual(rules.bonus(18), 3)
    t.assertEqual(tusk.ac(), 9 - 3 - 2)         # hide and leathers
    t.assertEqual(rook.maxsp, 0)                # no mutations, no focus
    t.assertGreater(vesper.maxsp, 0)
    t.assertIn('ERAY', vesper.spells())
    # radiation: five failed saves give a mutant something new
    before = len(vesper.traits) + len(vesper.powers)
    vesper.radfail = 4
    rng = random.Random(3)
    sq = dict(rad=1)
    real_save = rules.HOOKS['save']
    rules.HOOKS['save'] = lambda c, kind, r: False
    try:
        rook.hp = vesper.hp = 999
        g.ev_radiation(sq, lambda: None)
    finally:
        rules.HOOKS['save'] = real_save
    t.assertEqual(len(vesper.traits) + len(vesper.powers), before + 1)
    t.assertEqual(rook.traits, [])              # pure humans only burn
    t.assertEqual(bolt.hp, 50)                  # androids don't even burn
    # a new character of each stock
    for race in rules.RACES:
        c = rules.Character.roll_new('X', race, 'Scout', rng)
        t.assertGreater(c.maxhp, 0)
        if race.startswith('Mutant'):
            t.assertTrue(c.traits or c.powers)
        notes = c.level_up(rng)
        t.assertTrue(notes)


def dust_hermit(t, gd):
    g = util.new_game(gd)
    grue = npc(g, 'city', 'n')
    t.assertIn('ANTITOX', answer(g, grue, 'medicine'))
    g.give_party('antitox')
    gold = g.st.gold
    answer(g, grue, 'medicine')
    t.assertTrue(g.has_item('grenade'))
    t.assertFalse(g.has_item('antitox'))
    t.assertEqual(g.st.gold, gold + 25)


# ------------------------------------------------------------ The Songbell

def _encounter(g):
    from blobber.combat import CombatMode
    return next(m for m in g.modes if isinstance(m, CombatMode))


def _bump(g, lid, x, y, facing):
    g.change_level(lid, x, y, facing)
    g.modes = g.modes[:1]
    g.walk(0)


def song_ending(t, gd):
    """A gift of the music box makes Rime a friend; the three chimes at
    the tower ring the bell, and the ending remembers him."""
    g = util.new_game(gd)
    g.give_party('musicbox')
    _bump(g, 'cave', 2, 1, 3)               # onto Rime's hoard
    g.key('enter')                          # past the meeting
    enc = _encounter(g)
    enc.chose(g, 'gift')
    g.key('enter')                          # the music box
    for _ in range(6):
        g.key('enter')
    t.assertTrue(g.flag('peace:rime'))
    t.assertTrue(g.has_item('bloomchime'))
    g.give_party('dawnchime')
    g.give_party('rainchime')
    g.change_level('town', 9, 4, 0)
    g.modes = g.modes[:1]
    g.walk(0)                               # the tower door
    t.assertTrue(g.st.won)
    pages = g.mode.pages
    t.assertTrue(any(p['title'] == 'A new friend' for p in pages))


def song_tricked(t, gd):
    """Tricking Rime gets the chime, but he is no friend."""
    import songbell_rules as R
    g = util.new_game(gd)
    _bump(g, 'cave', 2, 1, 3)
    g.key('enter')
    enc = _encounter(g)
    enc.resolve(g, 'mind', g.party[0], None)
    t.assertTrue(g.flag('rime') or enc.phase == 'won')
    t.assertFalse(g.flag('peace:rime'))
    t.assertEqual(R.called(gd.rules.MONSTERS['rime']), 'Rime')


def song_tower_waits(t, gd):
    g = util.new_game(gd)
    g.give_party('dawnchime')
    g.st.x, g.st.y, g.st.facing = 9, 4, 0
    g.walk(0)
    t.assertFalse(g.st.won)
    t.assertTrue(g.has_item('dawnchime'))


def song_obstacle(t, gd):
    """The fallen tree in the Whisperwood is a test, and stays open."""
    g = util.new_game(gd, seed=4)
    g.party[3].talents['telekinesis'] = 20      # lift it with magic
    _bump(g, 'wood', 21, 5, 0)
    t.assertEqual(g.mode.title, 'A fallen tree')
    g.mode.sel = 1
    g.key('enter')                              # lift it with magic
    g.key('enter')                              # Sterling tries
    for _ in range(4):
        g.key('enter')
    t.assertTrue(g.flag(g.sqkey(21, 4, ':open')))
    g.modes = g.modes[:1]
    t.assertEqual((g.st.x, g.st.y), (21, 3))


def song_animals(t, gd):
    """Only a pony who speaks with animals understands the tortoise."""
    from blobber.talk import talk
    g = util.new_game(gd)
    sq = g.levels['wood'].legend['o']
    for c in g.party:
        c.talents.pop('animals', None)
    g.st.level = 'wood'
    talk(g, sq)
    t.assertIn('speak with animals', g.mode.text)


def song_pip(t, gd):
    g = util.new_game(gd)
    fern = npc(g, 'town', 'g')
    t.assertIn('BRAMBLEHOLLOW', answer(g, fern, 'pip'))
    t.assertFalse(g.has_item('musicbox'))
    g.set_flag('pip')
    answer(g, fern, 'pip')
    t.assertTrue(g.has_item('musicbox'))
    t.assertTrue(g.flag('pip_home'))


def song_rules(t, gd):
    """Ponies are made as the book makes them, and grow by what they
    used."""
    import songbell_rules as R
    g = util.new_game(gd)
    c = R.make_pony(g, 'Test', dict(race='Earth Pony', build='strong',
                                    mark='Steadfast', virtue='Loyalty',
                                    quirk='dark'))
    t.assertEqual((c.st, c.iq, c.lk), (8, 4, 6))
    t.assertEqual(c.talents['stout'], 8)        # the kind's own talent
    t.assertEqual(c.maxhp, 12)
    t.assertEqual(R.step(4, -1), R.WORST)
    t.assertEqual(R.step(12), 20)
    r = R.test(g.rng, [4], 9)                   # the Exploding Hoof
    t.assertTrue(r.exploded)
    c.used = {'lk': 5, 'talents': ['stout']}
    c.tokens = 0
    R.level_up(c, g.rng)
    t.assertEqual(c.lk, 8)
    t.assertEqual(c.talents['stout'], 10)
    t.assertEqual(c.tokens, 2)


def pony_dolls(t, gd):
    """The picture on the sheet shows a pony's kind, their mark and
    everything they can have on."""
    import songbell_doll as D
    import songbell_rules as R
    from blobber.modes import SheetMode
    from blobber.rules import Character, ITEMS, SLOT_OF
    t.assertEqual(set(D.MARK_ART), set(R.MARKS))
    for mark in R.MARKS:
        px, w, h = D.mark_pixels(mark)          # (and every ink is known)
        t.assertTrue(w <= 16 and h <= 16, mark)
    stamps = {tuple(sorted(D.mark_pixels(m)[0].items())) for m in R.MARKS}
    t.assertEqual(len(stamps), len(R.MARKS))

    def rows(race='Unicorn', mark='Healer', **equip):
        c = Character('Test', race, mark)
        c.equip.update(equip)
        return D.paint(race, mark, ('rose', 'maneteal', 'eyeblue', 'long'),
                       {k: v for k, v in c.equip.items() if v}).pixels()
    stamp, w, h = D.mark_pixels('Healer')
    for race in R.KIND_TALENT:
        seen = [rows(race)]
        for iid, it in ITEMS.items():
            slot = SLOT_OF.get(it['kind'])
            if not slot:
                continue
            px = rows(race, **{slot: iid})
            t.assertNotIn(px, seen, '%s on %s' % (iid, race))
            seen.append(px)
            for (x, y), col in stamp.items():   # nothing hides the mark
                t.assertEqual(px[(D.MY - h // 2 + y) * D.PW +
                                 D.MX - w // 2 + x], col, iid)
    t.assertEqual(len({tuple(rows(r)) for r in R.KIND_TALENT}), 3)
    # an old saved pony, with no look of its own, always looks the same
    c = Character('Zinnia', 'Pegasus', 'Flier')
    t.assertEqual(D.look_of(c), D.look_of(Character.from_dict(c.to_dict())))
    g = util.new_game(gd)
    g.push(SheetMode(0))
    for _ in g.party:
        g.frame()
        g.key('right')


def people_dolls(t, gd):
    """The picture on the sheet shows everyone's race or stock, whatever
    they have equipped, and (in Dustwater) each of their mutations."""
    import importlib
    from blobber import rules
    from blobber.modes import SheetMode
    from blobber.rules import Character, ITEMS, SLOT_OF
    M = importlib.import_module(gd.ID + '_doll')

    def rows(race, cls, traits=(), powers=(), status='ok', **equip):
        c = Character('Test', race, cls)
        c.traits, c.powers, c.status = list(traits), list(powers), status
        c.equip.update(equip)
        return M.dress(c).rows()
    cls = list(rules.CLASSES)[0]
    kinds = [rows(race, cls) for race in rules.RACES]
    t.assertEqual(len({str(k) for k in kinds}), len(kinds))
    for race in rules.RACES:
        seen = [rows(race, cls)]
        t.assertNotEqual(rows(race, cls, status='dead'), seen[0])
        for iid, it in ITEMS.items():
            if it['kind'] in SLOT_OF:
                px = rows(race, cls, **{SLOT_OF[it['kind']]: iid})
                t.assertNotIn(px, seen, '%s on %s' % (iid, race))
                seen.append(px)
    if rules.TRAITS:
        powers = [k for k, s in rules.SPELLS.items()
                  if s['school'] == 'mutation']
        t.assertEqual(set(M.MUTATIONS), set(rules.TRAITS) | set(powers))
        for race in rules.RACES:
            if not race.startswith('Mutant'):
                continue
            seen = [rows(race, cls)]
            for k in list(rules.TRAITS) + powers:
                px = rows(race, cls, powers=[k]) if k in powers else \
                    rows(race, cls, traits=[k])
                t.assertNotIn(px, seen, '%s on %s' % (k, race))
                seen.append(px)
    # nothing on the sheet is written over anything else, however much or
    # little is in the pack
    from blobber import font
    from blobber.gfx import Surface
    g = util.new_game(gd)
    g.push(SheetMode(0))
    longest = sorted(ITEMS, key=lambda i: -len(ITEMS[i]['name']))
    plain = Surface.text
    for c in g.party:
        for n in (0, 1, rules.PACK):
            c.pack = longest[:n]
            drawn = []

            def text(s, x, y, words, colour, shadow=None, scale=1,
                     align='left'):
                wide = plain(s, x, y, words, colour, shadow, scale, align)
                if words and align == 'left' and x > 340 and y < 250:
                    drawn.append((x, y, x + wide, y + font.HEIGHT, words))
                return wide
            Surface.text = text
            try:
                g.frame()
            finally:
                Surface.text = plain
            for i, a in enumerate(drawn):
                for b in drawn[:i]:
                    t.assertFalse(a[0] < b[2] and b[0] < a[2] and
                                  a[1] < b[3] and b[1] < a[3], (a, b))
        g.key('right')


# ------------------------------------------------------------ The Grey Hush

def _songbell_save(gd, where, **kw):
    """A saved game of The Songbell in folder where: the village ponies at
    level 3, one fainted, talents spent, carrying a chime."""
    import json
    import os
    g = util.new_game(gd)
    for c in g.party:
        c.level, c.xp = 3, 80
        c.spent = list(c.talents)
    g.party[0].status, g.party[0].hp = 'dead', 0
    g.party[1].pack.append('dawnchime')
    g.party[1].pack.append('musicbox')
    g.st.flags = dict(kw.get('flags', {'peace:rime': True, 'pip_home': True,
                                       'rime': True}))
    g.st.won = kw.get('won', True)
    g.st.gold = 77
    d = g.st.to_json()
    with open(os.path.join(where, '.songbell.json'), 'w') as f:
        json.dump(d, f)
    return d


def hush_import(t, gd):
    """Ponies come from a Songbell save with their talents fresh, up to
    fifth level, without last year's quest, and the story remembers whom
    they befriended."""
    import tempfile
    import songbell_rules as R
    R.SAVE_DIR = tempfile.mkdtemp(prefix='blobber-import-')
    try:
        _songbell_save(gd, R.SAVE_DIR, flags={'pip_home': True})
        g = util.new_game(gd)
        names = [c.name for c in g.party]
        g.hooks['begin'](g)
        t.assertTrue(g.flag('past:peace:rime'))         # the story's canon
        t.assertEqual(g.mode.title, 'Who goes?')
        g.mode.sel = 1
        g.key('enter')                                  # bring your ponies
        t.assertEqual(g.mode.title, 'Which ponies?')
        g.key('enter')                                  # the only save
        t.assertEqual([c.name for c in g.party], names)
        for c in g.party:
            t.assertEqual(c.spent, [])
            t.assertEqual(c.status, 'ok')
            t.assertEqual(c.hp, c.maxhp)
            t.assertGreaterEqual(c.level, 5)
            t.assertGreaterEqual(c.tokens, 2)
        t.assertFalse(g.has_item('dawnchime'))
        t.assertTrue(g.has_item('musicbox'))
        t.assertEqual(g.st.gold, max(gd.GOLD, 77))
        t.assertTrue(g.flag('past:pip_home'))
        t.assertTrue(g.flag('past:won'))
        t.assertFalse(g.flag('past:peace:rime'))        # not this party
        t.assertIn('fresh again', g.mode.text)
    finally:
        R.SAVE_DIR = None


def hush_no_rime(t, gd):
    """Rime lives in Thistledown only if somepony made friends with him."""
    g = util.new_game(gd)
    g.st.level, g.st.x, g.st.y, g.st.facing = 'town', 11, 4, 0
    g.walk(0)                                   # into Rime's square
    t.assertEqual((g.st.x, g.st.y), (11, 3))
    g.set_flag('past:peace:rime')
    g.st.x, g.st.y = 11, 4
    g.walk(0)
    t.assertEqual((g.st.x, g.st.y), (11, 4))
    t.assertEqual(g.mode.title, 'Rime')


def _vesper(g, how):
    g.change_level('lamp', 10, 3, 0)
    g.modes = g.modes[:1]
    g.walk(0)                                   # into the lamp room
    g.key('enter')                              # past the meeting
    enc = _encounter(g)
    if how == 'gift':
        enc.chose(g, 'gift')
        g.key('enter')
    else:
        g.pop()                                 # the choice is made here
        enc.resolve(g, how, g.party[0], None)
    for _ in range(6):
        g.key('enter')
    g.modes = g.modes[:1]


def hush_ending(t, gd):
    """The letters make Vesper remember; with ember, lens and song the
    lamp is lit, and the ending remembers her sister."""
    g = util.new_game(gd)
    g.give_party('letters')
    _vesper(g, 'gift')
    t.assertTrue(g.flag('peace:vesper'))
    g.give_party('ember')
    g.give_party('lens')
    g.set_flag('song')
    g.st.x, g.st.y, g.st.facing = 10, 2, 0
    g.walk(0)                                   # the great lamp
    t.assertTrue(g.st.won)
    titles = [p['title'] for p in g.mode.pages]
    t.assertIn('Sisters', titles)


def hush_tricked(t, gd):
    g = util.new_game(gd)
    _vesper(g, 'mind')
    t.assertTrue(g.flag('vesper'))
    t.assertFalse(g.flag('peace:vesper'))
    for iid in ('ember', 'lens'):
        g.give_party(iid)
    g.set_flag('song')
    g.st.x, g.st.y, g.st.facing = 10, 2, 0
    g.walk(0)
    t.assertTrue(g.st.won)
    titles = [p['title'] for p in g.mode.pages]
    t.assertNotIn('Sisters', titles)


def hush_lamp_waits(t, gd):
    g = util.new_game(gd)
    g.set_flag('vesper')
    g.give_party('ember')
    g.set_flag('song')
    g.st.level, g.st.x, g.st.y, g.st.facing = 'lamp', 10, 2, 0
    g.walk(0)
    t.assertFalse(g.st.won)
    t.assertIn('MOONGLASS', g.mode.text)
    t.assertTrue(g.has_item('ember'))


def hush_stones(t, gd):
    """Three riddles, three verses, and the great stone teaches the
    song."""
    g = util.new_game(gd)
    g.change_level('moor', 16, 11, 0)
    g.modes = g.modes[:1]
    g.walk(0)                                   # the first stone asks
    g.mode.value = 'MIST'
    g.key('enter')
    t.assertTrue(g.flag('riddle1'))
    g.modes = g.modes[:1]
    g.walk(0)                                   # through, to the niche
    t.assertTrue(g.flag('verse1'))
    g.set_flag('verse2')
    g.set_flag('verse3')
    g.modes = g.modes[:1]
    g.st.x, g.st.y, g.st.facing = 18, 11, 1
    g.walk(0)                                   # onto the great stone
    t.assertTrue(g.flag('song'))


def hush_mist(t, gd):
    """The heart of the Hush opens at once to the Moonglass."""
    g = util.new_game(gd, seed=3)
    for c in g.party:
        c.iq = 20                               # no failing a roll
    g.give_party('lens')
    g.change_level('moor', 12, 3, 0)
    g.modes = g.modes[:1]
    g.walk(0)
    t.assertEqual(g.mode.title, 'The heart of the Hush')
    g.key('enter')                              # look through the lens
    g.key('enter')                              # whoever is best
    g.key('enter')                              # and through
    t.assertTrue(g.flag('moor:12,2:open'))
    t.assertEqual((g.st.level, g.st.x, g.st.y), ('moor', 12, 1))


def hush_rules(t, gd):
    """The Hush makes every test a step worse (two deep in it), a
    Hearthlight a step better; new ponies are grown to fifth level."""
    import songbell_rules as R
    g = util.new_game(gd)
    c = g.party[3]                              # Sterling, Mind d12
    g.st.level = 'town'
    t.assertEqual(R.pony_dice(g, c, 'mind').dice[0], 12)
    t.assertEqual(R.pony_dice(g, c, 'mind', ['hush']).dice[0], 10)
    t.assertEqual(R.pony_dice(g, c, 'mind', ['deephush']).dice[0], 8)
    g.give_party('hearthlamp')
    t.assertEqual(R.pony_dice(g, c, 'mind', ['hush']).dice[0], 12)
    t.assertEqual(R.pony_dice(g, c, 'mind', ['deephush']).dice[0], 10)
    g.st.level, g.st.x, g.st.y = 'moor', 1, 3   # standing in the grey
    t.assertIn('hush', R.tags_here(g))
    p = R.grow(g, R.make_pony(g, 'Test', dict(
        race='Pegasus', build='brainy', mark='Musician', virtue='Laughter',
        quirk='shy')))
    t.assertEqual(p.level, 5)
    t.assertGreaterEqual(p.xp, gd.rules.xp_for(5))
    t.assertEqual(p.hp, p.maxhp)


# ----------------------------------------------------- The Sunshine Squad

def sun_go(g, lid, ch, d=0):
    """Deal with a square as if walked onto, or bumped if it's solid."""
    x, y = g.levels[lid].find(ch)
    dx, dy = [(0, -1), (1, 0), (0, 1), (-1, 0)][d]
    if g.st.level != lid:
        g.change_level(lid, x - dx, y - dy, d)
    g.modes = g.modes[:1]
    g.st.x, g.st.y, g.st.facing = x - dx, y - dy, d
    g.walk(0)


def sun_strong(gd):
    g = util.new_game(gd, strong=True)
    for c in g.party:
        c.st, c.pow['inv'] = 200, 60
        c.sp = c.maxsp = 2000
    return g


def sun_wear(g, names):
    """Put on ordinary clothes, through the dressing room."""
    from blobber.wardrobe import WardrobeMode
    for i, suit in enumerate(names):
        m = WardrobeMode(i)
        g.push(m)
        g.key('x')                              # strip
        m.trial.equip['suit'] = suit
        g.key('enter')
        g.modes = g.modes[:1]


def sun_ending(t, gd):
    g = sun_strong(gd)
    t.assertIn('FARWELL DRUGS', gd.objective(g))
    sun_go(g, 'city', 'L')                      # no reason to break in yet
    g.modes = g.modes[:1]
    t.assertEqual(g.st.level, 'city')
    sun_go(g, 'store', 'e', 3)                  # the coat, and its owners
    util.fight_out(g)
    t.assertTrue(g.has_item('list'))
    sun_go(g, 'city', 'L')
    g.key('1')
    t.assertEqual(g.st.level, 'lab1')
    sun_go(g, 'lab1', 's', 3)
    util.fight_out(g)
    t.assertTrue(g.has_item('wingpass'))
    sun_go(g, 'lab1', '=', 1)
    t.assertEqual((g.st.x, g.st.y), (15, 9))    # the pass opened it
    sun_go(g, 'lab2', 'H', 1)
    util.fight_out(g)
    t.assertTrue(g.flag('hilda_caught'))
    sun_go(g, 'city', 'P')
    g.key('1')
    t.assertEqual(g.st.level, 'palms')
    sun_go(g, 'palms', 'M', 1)
    util.fight_out(g)
    t.assertTrue(g.flag('know_gator'))
    sun_go(g, 'city', 'G', 1)
    g.key('1')
    t.assertEqual(g.st.level, 'gator')
    sun_go(g, 'gator', 'J', 2)                  # shut, without the crank
    g.modes = g.modes[:1]
    t.assertEqual(g.st.level, 'gator')
    sun_go(g, 'gator', 'z', 1)
    util.fight_out(g)
    t.assertTrue(g.has_item('gearkey'))
    sun_go(g, 'gator', 'J', 2)
    g.key('1')
    t.assertEqual(g.st.level, 'lair')
    sun_go(g, 'lair', '=', 1)                   # wants its keycard
    g.modes = g.modes[:1]
    t.assertEqual(g.st.x, 13)
    for ch, d in (('A', 3), ('C', 1), ('k', 1), ('=', 1), ('V', 0)):
        sun_go(g, 'lair', ch, d)
        if util.in_combat(g) or len(g.modes) > 1:
            util.fight_out(g)
    t.assertTrue(g.flag('dups_won') and g.flag('colossal_won'))
    t.assertTrue(g.flag('vander_won'))
    t.assertFalse(g.st.won)
    sun_go(g, 'hq', 'M')
    t.assertTrue(g.st.won)


def sun_side(t, gd):
    """Hilda's old friend, and the cure for Golden Palms."""
    g = util.new_game(gd)
    lotte, hilda = npc(g, 'store', 'g'), npc(g, 'hq', 'J')
    answer(g, lotte, 'lotte')
    t.assertFalse(g.has_item('photo'))
    g.set_flag('hilda_caught')
    answer(g, lotte, 'lotte')
    t.assertTrue(g.has_item('photo'))
    t.assertIn('Lotte Adler', answer(g, hilda, 'photo'))
    t.assertTrue(g.flag('hilda_reformed'))
    okafor, mama = npc(g, 'lab2', 'f'), npc(g, 'palms', 'q')
    g.give_party('formula')
    answer(g, okafor, 'formula')
    t.assertTrue(g.has_item('antidote'))
    gold = g.st.gold
    answer(g, mama, 'antidote')
    t.assertTrue(g.flag('cured'))
    t.assertEqual(g.st.gold, gold + 1000)


def sun_disguise(t, gd):
    """Nobody at Golden Palms troubles heroines in ordinary clothes."""
    g = util.new_game(gd)
    sun_go(g, 'palms', 'g', 1)
    t.assertFalse(gd.disguised(g))
    g.key('enter')
    t.assertTrue(util.in_combat(g))
    g = util.new_game(gd)
    sun_wear(g, ['tee', 'tee', 'sundress', 'trench', 'business'])
    t.assertFalse(gd.disguised(g))              # all but one
    g.st.wardrobe.append('gown')
    sun_wear(g, ['tee', 'tee', 'sundress', 'trench', 'business', 'gown'])
    t.assertTrue(gd.disguised(g))
    sun_go(g, 'palms', 'g', 1)
    g.key('1')
    g.modes = g.modes[:1]
    t.assertFalse(util.in_combat(g))
    t.assertGreater(g.party[0].xp, 0)
    sun_go(g, 'palms', 'g', 1)                  # and they stay that way
    t.assertEqual(len(g.modes), 1)


def sun_wardrobe(t, gd):
    """Trying on, buying, dyeing, outfits, and saving it all."""
    import collections
    from blobber.wardrobe import WardrobeMode
    g = util.new_game(gd)
    c = g.party[3]                              # Kilowatt

    def clothes():
        return collections.Counter(
            g.st.wardrobe + [i for o in g.party
                             for i in o.equip.values() if i])
    had = clothes()
    stock = gd.CITY['legend']['R']['stock']
    inv, gold = gd.R.inv(c), g.st.gold

    def shop():
        m = WardrobeMode(3, stock=stock)
        g.push(m)
        g.frame()
        m.trial.equip['suit'] = 'kevlar'
        return m
    shop()
    g.key('enter')                              # can't afford it
    t.assertNotEqual(c.equip['suit'], 'kevlar')
    g.modes = g.modes[:1]
    g.st.gold = 1000
    shop()
    g.key('esc')                                # or thinks better of it
    t.assertEqual((g.st.gold, clothes()), (1000, had))
    shop()
    g.key('c')                                  # in another colour
    g.key('enter')
    t.assertEqual(c.equip['suit'], 'kevlar')
    t.assertEqual(g.st.gold, 1000 - gd.ITEMS['kevlar']['price'])
    t.assertEqual(clothes(), had + collections.Counter(['kevlar']))
    t.assertGreater(gd.R.inv(c), inv)
    t.assertIn('kevlar', c.dyes)
    t.assertTrue(g.save())
    look, dyes, wardrobe = c.look, c.dyes, list(g.st.wardrobe)
    c.look, c.dyes, g.st.wardrobe = {}, {}, []
    t.assertTrue(g.load())
    c = g.party[3]
    t.assertEqual((c.look, c.dyes, g.st.wardrobe), (look, dyes, wardrobe))


def sun_rules(t, gd):
    R = gd.R
    g = util.new_game(gd)
    for c in g.party:
        t.assertLessEqual(R.cost(c), R.budget(c), c.name)
        t.assertGreaterEqual(R.style(c)[0], 5, c.name)
    # blows take armour, then Power Points, then Hits To Kill
    c = g.party[0]
    hp, sp, inv = c.hp, c.sp, R.inv(c)
    t.assertFalse(c.take(inv + 12))
    t.assertEqual((c.hp, c.sp), (hp, sp - 12))
    c.sp = 5
    c.take(inv + 12)
    t.assertEqual((c.hp, c.sp), (hp - 7, 0))
    # points can be spent, but never overspent
    from sunshine_build import BuildMode
    done = []
    m = BuildMode(c, lambda: done.append(1), lambda: None)
    g.push(m)
    for _ in range(40):
        g.key('.')
    t.assertGreaterEqual(m.points(), 0)
    g.key('enter')
    t.assertEqual(done, [1])
    t.assertLessEqual(R.cost(c), R.budget(c))
    # everyone down is a hospital bill, not the end
    g.st.gold = 400
    for c in g.party:
        c.hp, c.status = 0, 'dead'
    gd.wipe(g)
    t.assertEqual(g.st.gold, 300)
    t.assertTrue(all(c.able for c in g.party))


def sun_recruit(t, gd):
    """A new heroine of every origin and kind fits her points."""
    R = gd.R
    from blobber.rules import Character
    g = util.new_game(gd)
    for origin in R.ORIGINS:
        for kind in R.KINDS:
            c = Character.roll_new('Test', origin, kind, g.rng)
            t.assertGreater(c.maxhp, 0)
    g.party.pop()
    back = []
    gd.create(g, lambda: back.append(1), None, 'The Squad')
    for ch in 'zed':
        g.key(ch)
    for _ in range(4):                          # name, origin, kind, points
        g.frame()
        g.key('enter')
    t.assertEqual(g.party[-1].name.lower(), 'zed')
    t.assertLessEqual(R.cost(g.party[-1]), R.budget(g.party[-1]))
    g.frame()
    g.key('enter')                              # and what she wears
    t.assertEqual(back, [1])
    t.assertTrue(g.party[-1].equip.get('suit'))


def sun_powers(t, gd):
    """Every power and manoeuvre, in a fight."""
    from sunshine_combat import BabesCombat
    R = gd.R
    g = util.new_game(gd)
    for p in R.P:
        for gang in ([('goon', 3)], [('warbot', 1)]):
            g.start_combat(gang)
            m = next(x for x in g.modes if isinstance(x, BabesCombat))
            c = g.party[0]
            c.pow[p], c.sp, c.maxsp, c.hp = 1, 500, 500, c.maxhp
            c.status = 'ok'
            if p in m.powers(c) and p != 'costume':
                m.orders = {0: ('power', p, 0)}
                for _ in range(2):
                    if any(grp.alive for grp in m.groups):
                        t.assertTrue(m.simulate(g), p)
            g.modes = g.modes[:1]
    for what in ('punch', 'hay', 'trip', 'tap', 'whip'):
        g.start_combat([('goon', 3)])
        m = next(x for x in g.modes if isinstance(x, BabesCombat))
        m.orders = {0: (what, 0)}
        t.assertTrue(m.simulate(g), what)
        g.modes = g.modes[:1]


def sun_combine(t, gd):
    """A Combination Attack lands as one blow, and armour counts once."""
    from sunshine_combat import BabesCombat

    def fight(level, gang=(('warbot', 1),), who=(0, 2), what=('punch', 0)):
        g = util.new_game(gd)
        g.start_combat(list(gang))
        m = next(x for x in g.modes if isinstance(x, BabesCombat))
        for i in who:
            c = g.party[i]
            c.level, c.sp = level, 100
            m.h(c).combine = True
            m.orders[i] = what
        m.hits = lambda *a: True
        for grp in m.groups:
            for f in grp.foes:
                f.hp, f.dazed = 5000, 9         # it just stands there
        return g, m

    together = 0
    for seed in range(60):
        g, m = fight(1)
        g.rng.seed(seed)
        sp = g.party[0].sp
        t.assertEqual(m.teams(g), [[0, 2]])
        beats = m.simulate(g)
        blows = [b for b, _ in beats if b.endswith(' points.')]
        if any('all at once' in b for b in blows):
            together += 1
            t.assertEqual(len(blows), 1)
        t.assertLess(g.party[0].sp, sp)         # it was paid for
        t.assertIsNone(m.pool)
    t.assertTrue(5 < together < 50, together)   # hard at first level
    # the arithmetic: two blows, one lot of armour
    g, m = fight(1)
    f = m.groups[0].foes[0]
    c, inv = g.party[0], m.groups[0].m['inv']
    m.land([(c, m.groups[0], 0, f, 20, 0), (c, m.groups[0], 0, f, 15, 0)], [])
    t.assertEqual(f.hp, 5000 - 35 + inv)
    # only with someone else, on the same foes, or twice over
    g, m = fight(1, who=(0,))
    t.assertEqual(m.teams(g), [])
    m.h(g.party[0]).twice = True
    t.assertEqual(m.teams(g), [[0]])
    g, m = fight(1, what=('cover',))
    t.assertEqual(m.teams(g), [])
    g, m = fight(1, gang=(('goon', 2), ('drone', 2)))
    m.orders[2] = ('punch', 1)
    t.assertEqual(m.teams(g), [])
    # a Blunder Point makes sure, and Same Again remembers the team
    g, m = fight(1)
    for i in (0, 2):
        m.h(g.party[i]).blunder = True
    m.go(g)
    t.assertEqual(m.combined, ['Columbia', 'Fern'])
    t.assertTrue(any('all at once' in b for b, _ in m.beats))
    g.modes = g.modes[:1]
    m.round_menu(g)
    m.chose(g, 'again')
    t.assertEqual(m.combined, ['Columbia', 'Fern'])


def sun_picture(t, gd):
    """The group picture, on the title too, shows what they have on."""
    g = util.new_game(gd)
    before = g.picture('whole_squad')
    t.assertIs(g.picture('whole_squad'), before)
    sun_wear(g, ['tee'])
    after = g.picture('whole_squad')
    t.assertIsNot(after, before)
    g.save()
    title = g.picture('sun_title')
    sun_wear(g, ['sundress'])
    t.assertIs(g.picture('sun_title'), title)   # not until it's saved
    g.save()
    t.assertIsNot(g.picture('sun_title'), title)
    g.party[:] = g.party[:2]                    # and any number of them
    g.picture('whole_squad')
    with open(g.save_path, 'w') as f:
        f.write('nonsense')
    g.picture('sun_title')


def sun_torn(t, gd):
    """Costumes get torn, look it, do less, and can be mended."""
    import random
    R, ITEMS = gd.R, gd.ITEMS
    g = util.new_game(gd)
    c = g.party[0]
    inv = R.inv(c)
    for iid in [i for i in ITEMS if ITEMS[i].get('torn')]:
        t.assertIn(ITEMS[iid]['torn'], ITEMS)
        t.assertTrue(R.describe(iid))
    # a light blow never does it, and every piece goes in the end
    rng = random.Random(1)
    t.assertFalse(any(R.tear(c, 14, rng) for _ in range(300)))
    before, score = dict(c.equip), R.style(c)[0]
    whole = g.picture('whole_squad')
    torn = [R.tear(c, 100, rng) for _ in range(300)]
    t.assertEqual(len([x for x in torn if x]), len(R.torn_by(c)))
    t.assertEqual(set(R.torn_by(c)),
                  {s for s in R.TEARS if before.get(s)})
    t.assertEqual(c.equip['weapon'], before['weapon'])
    t.assertLess(R.style(c)[0], score)
    t.assertIsNot(g.picture('whole_squad'), whole)
    t.assertEqual(R.colours_of(c, 'leo_long~'), R.colours_of(c, 'leo_long'))
    # a torn gadget does nothing, and torn armour does half
    c.equip['suit'], c.equip['cape'] = 'kevlar~', 'jetpack~'
    t.assertEqual(R.inv(c), inv + 2)
    # it's saved like that; a night at home mends two pieces, free
    t.assertTrue(g.save() and g.load())
    c = g.party[0]
    n = len(R.torn_by(c))
    t.assertGreater(n, 2)
    g.modes = g.modes[:1]
    g.hooks['shop:bunks'](g, gd.HQ['legend']['B'])
    g.key('1')
    t.assertEqual(len(R.torn_by(c)), n - 2)
    # a shop mends the lot, for money
    g.modes = g.modes[:1]
    g.st.wardrobe.append('wings~')
    g.st.gold = 1000
    shop = gd.CITY['legend']['T']
    bill = sum(R.mend_price(i) for _, _, i in R.all_torn(g))
    squad_shop = g.hooks['shop:boutique']
    squad_shop(g, shop)
    g.key('3')
    t.assertEqual((R.all_torn(g), g.st.gold), ([], 1000 - bill))
    t.assertIn('wings', g.st.wardrobe)
    t.assertEqual(c.dyes['leo_long'], R.colours_of(g.party[0], 'leo_long'))
    # and a sewing kit mends whatever one of them has on
    g.modes = g.modes[:1]
    for s in ('suit', 'boots'):
        c.equip[s] += '~'
    c.pack = ['sewkit']
    g.hooks['use_item'](g, 0, 0)
    g.key('1')
    t.assertEqual((R.torn_by(c), c.pack), ([], []))


# ---------------------------------------------------- The Sunshine Squad #2

def win_ending(t, gd):
    """The whole story: three shops, the works, Halloran's, everyone home."""
    g = sun_strong(gd)
    for c in g.party:                           # dressed for the weather
        c.equip.update(suit='raincoat', cape='oilcape')
        t.assertEqual(gd.Q.dry(c), 85)
    t.assertIn('COURIER', gd.objective(g))
    sun_go(g, 'city', 'M')                      # no reason to break in yet
    g.modes = g.modes[:1]
    t.assertEqual(g.st.level, 'city')
    sun_go(g, 'city', 'N')
    t.assertTrue(g.flag('case') and g.has_item('notebook'))
    sun_go(g, 'city', 'G', 1)                   # nor the number of the shed
    g.modes = g.modes[:1]
    t.assertEqual(g.st.level, 'city')
    for door, lid, boss, slip in (('M', 'dress', 'w', 'slip_dress'),
                                  ('W', 'surf', 'k', 'slip_surf'),
                                  ('S', 'slumber', 'u', 'slip_slumber')):
        sun_go(g, 'city', door, 2 if door == 'M' else 0)
        g.key('1')
        t.assertEqual(g.st.level, lid)
        sun_go(g, lid, boss, 1)
        util.fight_out(g)
        t.assertTrue(g.has_item(slip) and g.flag(lid + '_won'), lid)
    sun_go(g, 'dress', 'a', 0)                  # nothing to be done for her
    t.assertIn('freckles', g.mode.text)
    g.modes = g.modes[:1]
    t.assertFalse(g.flag('saved:bea'))
    sun_go(g, 'city', 'G', 1)
    g.key('1')
    t.assertEqual(g.st.level, 'works')
    sun_go(g, 'works', 'V', 3)
    util.fight_out(g)
    t.assertTrue(g.has_item('lamp') and g.has_item('shears'))
    sun_go(g, 'city', 'R')
    g.modes = g.modes[:1]
    t.assertTrue(g.has_item('reviver') and not g.has_item('lamp'))
    sun_go(g, 'city', 'X', 2)                   # boarded up, as far as we know
    g.modes = g.modes[:1]
    t.assertEqual(g.st.level, 'city')
    who = [(lid, ch, sq['who']) for lid, L in gd.LEVELS.items()
           for ch, sq in L['legend'].items() if sq.get('who')]
    t.assertEqual(sorted(w for _, _, w in who), sorted(gd.ALL_LOST))

    def restore(lid, ch, w):
        x, y = g.levels[lid].find(ch)
        g.change_level(lid, x, y, 0)
        g.modes = g.modes[:1]
        sun_go(g, lid, ch, 0)
        t.assertEqual((g.st.x, g.st.y), (x, y + 1))     # she's in the way
        g.key('1')
        g.modes = g.modes[:1]
        t.assertTrue(g.flag('saved:' + w), w)
        g.walk(0)                               # and now she isn't
        t.assertEqual((g.st.x, g.st.y), (x, y))

    restore('dress', 'a', 'bea')
    t.assertTrue(g.flag('know_halloran') and g.flag('odette_taken'))
    sun_go(g, 'city', 'T')                      # Madame Odette has gone
    t.assertIn('nobody here', g.mode.text)
    g.modes = g.modes[:1]
    sun_go(g, 'city', 'X', 2)
    g.key('1')
    t.assertEqual(g.st.level, 'hall1')
    sun_go(g, 'hall1', '=', 3)                  # the lift wants its key
    g.modes = g.modes[:1]
    t.assertEqual(g.st.x, 2)
    sun_go(g, 'hall1', 'T', 1)
    util.fight_out(g)
    sun_go(g, 'hall1', '=', 3)
    t.assertEqual(g.st.x, 0)
    g.modes = g.modes[:1]
    sun_go(g, 'hall2', 'p', 1)
    t.assertIn('COLUMBIA', g.mode.text)
    g.modes = g.modes[:1]
    sun_go(g, 'hall2', 'M', 1)
    util.fight_out(g)
    t.assertTrue(g.flag('maniac_won'))
    t.assertIn('9', gd.objective(g))
    sun_go(g, 'hq', 'M')                        # not until everyone's home
    g.key('1')
    t.assertFalse(g.st.won)
    for lid, ch, w in who:
        if w != 'bea':
            restore(lid, ch, w)
    t.assertTrue(g.has_item('masterpiece'))
    sun_go(g, 'hq', 'M')
    t.assertTrue(g.st.won)
    t.assertIn('Everybody Home', [p.get('title') for p in g.mode.pages])
    # with some of them still out there, it ends another way
    g.st.won = False
    g.st.flags.pop('saved:marge')
    g.modes = g.modes[:1]
    gd.ending(g)
    t.assertTrue(any('MARGE' in p['text'] for p in g.mode.pages))


def win_lacquer(t, gd):
    """Three coats make a mannequin; what keeps it off, and takes it off."""
    Q, R = gd.Q, gd.R
    from sunshine_combat import use_on
    g = util.new_game(gd)
    c = g.party[1]
    quick = R.hittability(c)
    t.assertFalse(Q.stiffen(c))
    t.assertLess(R.hittability(c), quick)
    for _ in range(40):                         # it flakes off
        g.st.steps += 1
        g.hooks['step'](g)
    t.assertFalse(c.extra.get('stiff'))
    t.assertEqual([Q.stiffen(c) for _ in range(3)], [False, False, True])
    t.assertEqual(c.status, 'stoned')
    t.assertFalse(c.alive)
    t.assertIn('set hard', str(g.hooks['sheet'](g, c)['info']))
    g.party[0].pack = ['trauma', 'remover']     # bandages are no use
    use_on(g, g.party[0], c, 'trauma')
    t.assertEqual((c.status, g.party[0].pack), ('stoned',
                                                ['trauma', 'remover']))
    use_on(g, g.party[0], c, 'remover')
    t.assertEqual(c.status, 'ok')

    g = util.new_game(gd)
    g.start_combat([('spritzer', 1)])
    m = next(x for x in g.modes if isinstance(x, Q.WindowCombat))
    m.foe_now = dict(gd.rules.MONSTERS['spritzer'], lacquer=100)
    c = g.party[3]

    def coats(suit, ff=False):
        n = 0
        c.equip, m.h(c).ff = {'suit': suit}, ff
        for _ in range(250):
            m.hurt(g, 3, 1, [], 'Psst:')
            n += c.extra.pop('stiff', 0)
        return n
    t.assertEqual(coats('tee'), 250)
    t.assertTrue(60 < coats('raincoat') < 120)
    t.assertEqual(coats('tee', True), 0)


def win_decor(t, gd):
    """A Squad that loses to the Maniac's people goes in a window: bought
    back twice, and then sold."""
    from blobber.modes import GameOverMode
    g = util.new_game(gd)

    def fall(lid, x, y):
        g.change_level(lid, x, y, 0)
        g.modes = g.modes[:1]
        for c in g.party:
            c.hp, c.status = 0, 'dead'
        t.assertTrue(g.check_wipe())
    g.st.gold = 1000
    fall('city', 9, 8)                          # in the street: a hospital
    t.assertEqual((g.st.level, g.st.gold), ('city', 750))
    looks = []
    for n, (lid, x, y) in enumerate((('dress', 6, 8), ('slumber', 7, 10))):
        fall(lid, x, y)
        t.assertIn('window', g.mode.text)
        looks.append(g.picture('decor'))
        g.frame()
        while 'Dottie' not in g.mode.text:
            g.key('enter')
        t.assertEqual(g.st.level, 'hq')
        t.assertTrue(all(c.able and c.hp == c.maxhp for c in g.party))
    t.assertEqual(g.st.gold, 0)
    t.assertIsNot(looks[0], looks[1])           # in that shop's clothes
    fall('works', 4, 10)
    for _ in range(9):
        if isinstance(g.mode, GameOverMode):
            break
        g.key('enter')
    t.assertIsInstance(g.mode, GameOverMode)
    g.frame()


def win_posing(t, gd):
    """In what the shop sells, the staff take them for stock."""
    g = util.new_game(gd)
    sun_go(g, 'slumber', 'y', 1)
    g.key('enter')
    t.assertTrue(util.in_combat(g))
    g = util.new_game(gd)
    suits = ['pyjamas', 'nightgown', 'bathrobe'] * 2
    g.st.wardrobe += suits
    sun_wear(g, suits[:5])
    t.assertFalse(gd.posing(g, 'slumber'))      # one is still in fishnets
    sun_wear(g, suits)
    t.assertTrue(gd.posing(g, 'slumber'))
    t.assertFalse(gd.posing(g, 'surf'))         # wrong shop
    xp = g.party[0].xp
    sun_go(g, 'slumber', 'y', 1)
    g.key('1')
    t.assertGreater(g.party[0].xp, xp)
    g.modes = g.modes[:1]
    g.party[0].equip['suit'] += '~'             # nobody displays a torn one
    t.assertFalse(gd.posing(g, 'slumber'))


def win_import(t, gd):
    """The Squad come from a save of the first issue, and the story knows
    what they did."""
    import json
    import os
    import tempfile
    R = gd.R
    gd.SAVE_DIR = tempfile.mkdtemp(prefix='blobber-import-')
    g = util.new_game(gd)
    for c in g.party:                           # the six as they come
        t.assertEqual(c.level, 7)
        t.assertTrue(50 <= R.budget(c) - R.cost(c) < 100, c.name)
        t.assertEqual((c.hp, c.sp), (c.maxhp, c.maxsp))
    g.hooks['begin'](g)
    t.assertTrue(g.flag('past:hilda'))
    t.assertIn('No saved game', g.mode.text)
    g.key('1')
    g.modes = g.modes[:1]
    try:
        g.save()
        with open(g.save_path) as f:
            d = json.load(f)
        a, b = d['party'][:2]
        a.update(level=9, xp=10500, status='dead', hp=0)
        a['equip']['cape'] = 'flagcape~'
        a['pack'] = ['cola', 'formula', 'evergreen']
        b.update(level=2, xp=1500)
        d.update(gold=4321, won=True, wardrobe=['gown~', 'wings'],
                 flags={'cured': True, 'squad_fame': 11})
        with open(os.path.join(gd.SAVE_DIR, '.sunshine.json'), 'w') as f:
            json.dump(d, f)
        g = util.new_game(gd)
        g.hooks['begin'](g)
        g.key('2')
        g.key('1')
        a, b = g.party[:2]
        t.assertEqual((a.level, b.level), (9, 7))
        t.assertTrue(a.able and a.hp == a.maxhp)
        t.assertEqual(a.equip['cape'], 'flagcape')
        t.assertEqual(a.pack, ['cola', 'remover'])
        t.assertEqual(g.st.gold, 4321)
        t.assertEqual(g.st.wardrobe, ['gown', 'wings'])
        t.assertTrue(g.flag('past:cured'))
        t.assertFalse(g.flag('past:hilda'))     # not by this Squad
        t.assertEqual(g.flag('squad_fame'), 11)
    finally:
        gd.SAVE_DIR = None


SCENARIOS = {
    'ashencrypt': [('the ending', ashen_ending), ('the Old Mine', ashen_mine),
                   ("Nim's cage", ashen_prisoner),
                   ('the party on their sheets', people_dolls)],
    'benediction': [('the ending', bene_ending),
                    ('the Mercy of Kessa', bene_pilgrims),
                    ('the squad on their sheets', people_dolls)],
    'dustwater': [('the ending', dust_ending),
                  ('the purifier waits for both', dust_purifier_waits),
                  ('the way into the bunker', dust_bunker_way),
                  ('mutations and radiation', dust_mutation_rules),
                  ("Grue's medicine", dust_hermit),
                  ('the misfits on their sheets', people_dolls)],
    'songbell': [('the ending', song_ending),
                 ('a tricked drake', song_tricked),
                 ('the tower waits for all three', song_tower_waits),
                 ('the fallen tree', song_obstacle),
                 ('the tortoise', song_animals),
                 ("Granny Fern's Pip", song_pip),
                 ('the pony rules', song_rules),
                 ('the ponies on their sheets', pony_dolls)],
    'greyhush': [('ponies brought from The Songbell', hush_import),
                 ('Rime only if befriended', hush_no_rime),
                 ('the ending', hush_ending),
                 ('a tricked keeper', hush_tricked),
                 ('the lamp waits for all three', hush_lamp_waits),
                 ('the standing stones', hush_stones),
                 ('the heart of the Hush', hush_mist),
                 ('the Hush and growing', hush_rules),
                 ('the ponies on their sheets', pony_dolls)],
    'sunshine': [('the ending', sun_ending),
                 ('old friends and the cure', sun_side),
                 ('in disguise', sun_disguise),
                 ('the wardrobe', sun_wardrobe),
                 ('points, blows and bills', sun_rules),
                 ('a new recruit', sun_recruit),
                 ('every power', sun_powers),
                 ('combination attacks', sun_combine),
                 ('the group picture', sun_picture),
                 ('torn costumes', sun_torn)],
    'sunshine2': [('the ending', win_ending),
                  ('lacquer', win_lacquer),
                  ('store decor', win_decor),
                  ('striking a pose', win_posing),
                  ('a Squad from the first issue', win_import),
                  ('every power', sun_powers)],
}


def for_game(name):
    return SCENARIOS.get(name, [])
