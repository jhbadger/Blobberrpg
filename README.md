# Blobber

An engine for *blobbers*: first-person, party-based dungeon crawlers in
the style of the 1980s, where a party of six moves as one through a maze
of squares, seen through a window on the world, with a scroll of messages
beside it and the party's roster below. It's written in Python and Tk
with nothing to install. Everything is drawn in code, sound and music
included, so there are no image or sound files.

There are seven games so far: a sword-and-sorcery dungeon crawl, a
far-future boarding action, a trek across a post-apocalyptic wasteland,
a gentle quest for six young ponies, its harder sequel, a comic-book
caper with six costumed heroines, and that one's second issue:

```bash
./ashencrypt
```

```bash
./benediction
```

```bash
./dustwater
```

```bash
./songbell
```

```bash
./greyhush
```

```bash
./sunshine
```

```bash
./sunshine2
```

If Python reports `No module named '_tkinter'`, install your Python's Tk
package (`brew install python-tk` with Homebrew Python on macOS, or
`sudo apt install python3-tk` on Debian and Ubuntu).

## The Ashen Crypt

Hollowmere is a market town on the edge of the Fenwold. Beneath its ruined
chapel lies Morvane, the Ashen King, and he is waking: the dead walk in
the churchyard, and grey ash falls on the rooftops every night. Take the
party down through three levels (the Undercroft, the Catacombs and the
Ashen Halls), destroy the King, and bring his crown to the temple to be
unmade.

- **Hollowmere** is a little walled town seen in 3D, like the city in the
  classic blobbers. Walk into a shop's door to go in:
  - the Adventurers' Guild trains characters to new levels, creates new
    adventurers, swaps them in and out of the party and changes the
    marching order;
  - Greta's Armoury buys and sells;
  - the Temple heals, cures and raises the dead;
  - the Cracked Bell inn restores hit points and spell points, has gossip,
    and saves the game;
  - Thessaly the Sage gives hints for a price.
- **The party**: Brannoc (fighter), Hild (paladin), Torvald (fighter), Pip
  (rogue, with a bow so he can shoot from the back row), Mother Aveline
  (priest) and Elowen (mage). At the Guild you can roll up others.
- **The dungeon** has doors, locked doors (keys, picking, forcing), hidden
  doors, a riddle door, magical darkness, a spinner, teleport traps, pits,
  a place where magic dies, fountains, chests (some trapped), guardians
  and a final battle.
- **People to talk to**: Old Tam and Wenna the gravedigger in the streets,
  the ghost of Warden Hobb in the Undercroft, and Nim the grave robber,
  caged by ghouls in the Catacombs.
- **The Old Mine**, through a shaft in the town wall: an optional level
  of kobolds, spiders and slimes, where the ghost of Brokk the dwarf
  wants his rune-hammer back from the Kobold King.
- **Character sheets** have a picture of each adventurer in whatever they
  have equipped: slim elves with pointed ears, stout bearded dwarves, and
  halflings barefoot and half the size (`ashencrypt_doll.py`).

## Benediction

The forty-first millennium of the Imperium of Terra. The cathedral-ship
Benediction, lost for nine hundred years with the body and relics of Saint
Orsolya of the Burning Hand, has drifted back out of the void, and
something has made a nest in it. A squad of the Order of the Iron Vigil,
loyal servants of the Holy Emperor, docks the strike ship Unbending Vow
against the wreck. Their orders are to cleanse it of the alien Brood and
bring home the Saint's three relics: her Burning Hand, her Litany and her
Heart.

- **The Unbending Vow** is the squad's home between sorties:
  - Command, where the Castellan grants promotions and inducts recruits;
  - the Armoury, for rifles, scatterguns, heavy repeaters, flamers, shock
    mauls, plate, ammunition, medi-packs, grenades and melta charges;
  - the Infirmary, which treats, purifies and revives;
  - the Barracks, to rest, rearm and save;
  - the Archive, for hints.
- **The squad**: Dask (Assault), Sergeant Varro, Holm (Gunner, with a
  heavy repeater), Ferro (Techwright, who bypasses locks and finds hidden
  hatches), Ansel (Confessor: healing rites, the Rite of Abjuration that
  frees the hollowed, and the Emperor's Wrath against the alien) and Mira
  Vey (Psion: psy-lances, mind storms, barriers and far sight). Rifles and
  pistols fire from any rank, using up the squad's ammunition. The flamer
  burns a whole group at once.
- **The wreck** has three decks: the rusting cargo holds, the gilded
  nave, and the hive the Brood has grown in the ship's heart. Waiting on
  them are hollowed crew, choir gunners, rogue sentinels, stalkers,
  spitters, brood guards, ravagers, whisperers, an Iron Warden still
  guarding the Saint's reliquary, and the Brood Matriarch.

- **People to talk to**: Novice Edda and Shipwright Corra aboard the Vow,
  and Ilse, a pilgrim hiding on the cargo deck.
- **The Mercy of Kessa**, the pilgrims' ship docked to the wreck: an
  optional level, Ilse's brother, and Captain Varga, hollowed by the Brood.
- **Character sheets** show each of the squad in their armour, with the
  marks of where they were born (a hive brand, a forge-world eye, war
  paint, the void's pallor) and of their calling (`benediction_doll.py`).

It's entirely the engine with the game's own words, rules, art and music.
The engine itself wasn't forked to make it.

## Dustwater

A hundred and some years after the bombs, the village of Dustwater lives
on what its old purifier can pull out of one bitter well, and the
purifier is failing. A band of the village's misfits (pure humans,
mutants, a walking plant and an android) set out across the wastes for
a new filter core, from the waterworks under the ruined city of Carvel,
and a fresh fusion cell, from the sealed military bunker the old maps
call Facility Nine.

The rules follow the *Mutant Future* role-playing game:

- **Stocks, not classes**: Pure Human, Mutant Human, Mutant Animal,
  Mutant Plant and Android. A character's role (Brawler, Gunner, Tinker,
  Scout) is only what they're good at.
- **Hit points** are as many dice as Constitution: d8s for a pure human,
  d6s for anyone else, and fifty for an android. Levels don't add hit
  points; each brings one random gain instead (+1 damage, +1 to hit, or
  a point of an ability), as in *Mutant Future*.
- *Mutant Future*'s **ability bonuses**, **armour classes** (9 is
  unarmoured), **attack table** and **saving throws** (energy, poison,
  stun and radiation, by level).
- **Mutations** are either powers, which use focus (Willpower and level):
  Energy Ray, Mental Blast, Fear Generation, Empathic Healing, Force
  Screen, Spore Cloud, Thorn Volley, Teleport and more. Or they are
  traits that just work: Natural Armour, Quickness, Night Vision,
  Regeneration, Bark Skin, Mental Barrier and others. Mutants rolled up
  at the Elder's hut get theirs at random, by stock.
- **Radiation**: glowing ground burns everyone who walks on it (half on
  a save). A mutant who fails five saves gains a new mutation. Pure
  humans only burn, and androids don't even notice.
- **You can see it all** on the character sheets: the picture shows
  beasts, walking plants and androids for what they are, what everyone
  has equipped, and every mutation they have, new ones too
  (`dustwater_doll.py`).

The world:

- **Dustwater** is a ring of scrap shacks round the purifier. The Elder
  recognises experience and takes on volunteers, Hagen's Trading Post
  sells pipe guns to laser pistols, Mother Bryony heals, the Bunkhouse
  rests and saves, and Mags gives hints.
- **The Wastes** lie between the sites: a big outdoor map of dunes,
  rocks, a broken road, Kingpin Rusk's raider camp, a nomad's spring and
  a patch of glowing ground with an army cache in the middle of it.
- **The Ruins of Carvel**, an outdoor maze of burned towers with an ant
  nest, an old hermit, and a dead soldier still holding his orders. Under
  it are **the Waterworks**, where Old Snapper sits on the spare filters.
- **Facility Nine**: the keycard opens its hatch, and the soldier's
  password opens the lower level, where Guardian Unit Nine still guards
  the reactor.
- **People to talk to**: Sef the nomad in the wastes, Old Grue in
  Carvel, and K-7, the bunker's maintenance robot.
- An optional **seed bank** in the bunker changes the ending.

## The Songbell

In the Vale of Amberlea the village of Thistledown keeps the Songbell,
whose three chimes wake the sun, call the rain and bring the spring
flowers. One frosty night the chimes went missing, and six young ponies
set out to bring them home: one from the magpie queen of the
Whisperwood, one from the Rockmole King under Pebble Hill, and one from
whoever lives in the ice at the top of Frostpeak.

The rules follow the storytelling game *Tails of Equestria* (the rules
module is `songbell_rules.py`):

- **Ponies are made as the book makes them**: a kind (earth pony,
  unicorn or pegasus, each with its own talent), a virtue, strong or
  brainy (Body and Mind dice), Charm d6, a **Destiny Mark** (a special
  talent at d6, d8 if it's the kind's own), a **quirk**, and a name.
  Stamina is Body plus Mind. Start with the six ponies of the village,
  or make your own.
- **Tests** roll the trait's die and any talent dice that help, keeping
  the best, against a difficulty from "very easy" to "you gotta be
  kidding!". A 1 is bad luck, twice the difficulty an amazing success,
  and a test beyond every die is tried with the Exploding Hoof.
- **Friendship tokens** (the hearts on the roster): one rolls again, two
  roll a d20, three pass outright, and friends may chip in theirs. They
  come with levels, amazing successes, and quirks that really got in the
  way.
- **Quirks matter**: afraid of the dark, super-shy, too silly, scared of
  creepy-crawlies, allergic to flowers and more each change the dice now
  and then, and earn a token when they do.
- **Meeting creatures isn't fighting.** Make friends (Charm), outwit
  them (Mind), slip away (Body) or offer a gift they like; a pony whose
  virtue the creature values does better. Scuffling is the last resort:
  nopony is badly hurt (fainted ponies are helped up afterwards), and
  friends made are worth twice the experience of creatures chased off.
  Whether you befriend the frost drake or only trick him changes the
  ending.
- **Obstacles** (a fallen tree, a rockfall, a chasm, an icy cliff) are
  tests too, with a way for most kinds of pony: heave together, lift it
  by magic, fly a rope over, or think of something.
- **Growing up**, as in the book: the trait a pony used most goes up a
  step, every talent used goes up, and they practise another or learn a
  new one.
- **See your ponies**: each character sheet has a picture of the pony,
  with a horn, wings or an earth pony's shaggy fetlocks, whatever barding,
  hat, trinket and tool they have on, and their Destiny Mark on the flank.
  The pictures are in `songbell_doll.py`, and The Grey Hush uses them too.

The world: **Thistledown** (the Town Hall, Barley's store, Dr Hazel's
clinic, the Cosy Kettle and the Library), **the Whisperwood** with its
troll bridge and wise old tortoise, **the Old Mine** under Pebble Hill,
**the Frostpeak Path** and its **Ice Cave**, and the side trip to
**Bramblehollow**, where Granny Fern's grandfoal is lost.

## The Grey Hush

The sequel to The Songbell, for ponies who have grown. A year after the
bell rang again, a grey mist comes down off the Hushfell moors: where it
lies, colours fade, music falls flat, and ponies forget their friends'
names, and at last their own. Once a lamp on Gloaming Tor kept it away.
Lighting it again takes an ember from the Sunbird of the Cinder Steps,
the Moonglass lens from the archive drowned under Mirrormere, and the
Keeper's Song, which the standing stones of the Hushfell keep in three
riddles. And somepony is up in the lighthouse, forgetting very hard.

- **Bring your ponies from The Songbell.** At the start, choose a saved
  game of The Songbell (the autosave or any slot) and its party comes as
  it was: talents, quirks, friendship tokens, coins and what they
  carried, but not last year's chimes. Every once-between-rests talent
  (Stout Heart, Healing Touch, Pony of All Trades) is fresh again, and
  fainted ponies are up. Ponies below fifth level grow to it. The story
  remembers whom they made friends with: Rime only lives in Thistledown
  if they befriended him, and Granny Fern's Pip only if they found her.
  Or take the village's six, a year on at fifth level, or make new ponies,
  who are grown to fifth level.
- **Harder.** Creatures are cleverer and crosser (a kelpie nopony has
  fooled in a hundred years, an octopus who reads, a vain fire-bird),
  obstacles want higher talents (Locate, Teleport, Cloud Wrangling,
  Forcefield), and riddles must be answered in words.
- **The Hush**: in the grey mist every test is a step worse, and on
  Gloaming Tor two steps, unless somepony carries a Hearthlight lantern.
- Whether the keeper of the lighthouse is befriended or only tricked
  changes the ending.

The world: **Thistledown** again, **the Hushfell** with the lost hamlet
of Lark's Rest and its standing stones, **Mirrormere** and **the Sunken
Archive** beneath it, **the Cinder Steps** up to a crater rim, and
**Gloaming Tor** and its **Lighthouse**. The things of the Vale and the
tunes the two games share are in `songbell_vale.py`.

## The Sunshine Squad

Port Valencia, Florida, 1994. Somebody very strong has wrecked a
drugstore looking for chemicals it never stocked, and six costumed
heroines in a leaky beach house get the call. The trail runs through a
laboratory at night, a retirement community whose residents have stopped
being old, and an alligator park that closed in 1987. It loosely follows
"Old Age, Old Ways", the sample adventure in the rulebook, with
characters and places of its own.

**The wardrobe.** What a heroine wears is chosen on a paper doll. Open
her sheet (1 to 6) and press C, or use the costume room at the beach
house:

- Nine places to fill (suit, legs, boots, gloves, back, head, belt, in
  hand, gizmo) from about a hundred pieces, each of which can be dyed, as
  well as her build, skin, hair, eyes and emblem. Anything nobody has on
  hangs in one wardrobe the Squad shares.
- Clothes count. Kevlar and powered armour stop blows, gadgets give
  powers, and two or three colours that go together, with a theme and a
  mask, give **Style**, which helps the Whip.
- Ordinary clothes, with no masks, capes or gadgets, are a **disguise**.
  At Golden Palms it gets the Squad past most of the fights.
- At A Stitch in Time and Radio Barn you see the stock on her before you
  pay. Up to twelve outfits a heroine can be remembered by name.
- Hard blows can **tear** what a heroine is wearing (and crack a visor, or
  dent a jet pack). It shows on the doll. A torn piece has lost its powers
  and half its armour, and costs her Style. Dottie mends two pieces a
  night for nothing, Madame Odette mends the lot for money, and a Sewing
  Kit does it on the spot.
- The group picture on the title screen, at the beach house and at the end
  shows the Squad as you've dressed them.

The rules follow *Super Babes: The Femforce Role-Playing Game* (the rules
module is `sunshine_rules.py`):

- **Character Points**: 600 to spend on seven statistics, powers and
  skills, fewer for some origins. Try out a recruit of your own at the
  Squad Board; each new level brings 50 more, spent in the Danger Den.
- **Power Points** pay for everything and soak up blows after armour.
  Only when they're gone do blows take Hits To Kill. They come back
  slowly on the move, and all at once in the bunks.
- **Manoeuvres**: the Haymaker, Attack to Off-Balance, the Love Tap, and
  the Whip, a telling-off that can end a fight by itself. A quick heroine
  can Do It Twice.
- **Combination Attacks**: two or more heroines turn on Combine and hit
  the same foes. If each makes her roll (easier at higher levels, or with
  a Wrist Radio), their blows land as one, so armour counts only once.
  It's worth it against robots, and wasted on a goon.
- **Blunder Points** (the book has another name for them) make one
  action certain, and may have to be paid for in the night.
- Left out for simplicity: some of the book's powers.

The world: **the Beach House**, **Port Valencia** and its shops,
**Farwell Drugs**, **Farwell Labs** and its Red Wing, **Golden Palms**,
**Gator Kingdom** and what's underneath it. Being kind to the right
people, and finding a certain formula, changes the ending.

## The Sunshine Squad #2: Window Dressing

The sequel to The Sunshine Squad. It is 1995, the shops of Port Valencia
have never had such lifelike mannequins, and nine women are missing. The
**Mannequin Maniac** is fixing them with a lacquer lamp and selling them: to
a dress shop, a beach shop and a shop for nightclothes. The Squad has to
find him, stop him and bring everyone back, or end up in a window
themselves.

- **Bring your Squad from the first issue.** At the start, choose a saved
  game (the autosave or any slot) and its party comes as it was: powers,
  clothes, money and fame, with anything torn mended. Anyone below seventh
  level grows to it. The story remembers whether they were kind to Hilda,
  and cured Golden Palms. Or take the six as they are a few months on.
- **Lacquer** stiffens whoever it lands on, making her slower and easier to
  hit, and at the third coat she is a mannequin. It shows on her doll. It
  wears off in time if she isn't finished; Nail Polish Remover, a night's
  sleep or the hospital takes it all off. A forcefield keeps it out, and
  raincoats, wetsuits and oilskins keep off a good part of it.
- **Striking a pose.** If all of you wear what a shop sells, with nothing
  torn and no masks or capes, its staff take you for the stock.
- **Store decor.** A Squad that loses in the street wakes in hospital, as
  before. One that loses to the Maniac's people goes on display, in that
  shop's clothes. Dottie can buy you back twice. The third time you've been
  sold.
- **The missing** can be found from the start (Read Minds tells a woman from
  a dummy), but not helped until you have something to help them with. How
  many you bring home changes the ending.

The world: **the Beach House** and **Port Valencia** again, **Chez
Monique**, **Wipeout Surf & Swim**, **Whispers**, the **Halloran Display
Co.** on Pier 9, and two floors of **Halloran's**, the department store
that closed in 1979. What both issues share is in `sunshine_squad.py`; this
one's own rules are in `sunshine2_rules.py`.

### Keys

| Key | |
| --- | --- |
| Arrows or W A S D | walk and turn (Q and E step sideways) |
| Enter or Space | deal with what's ahead or here: doors, shops, people, chests |
| C | cast a spell |
| 1 to 6 | a character's sheet: equip, use, trade and drop items |
| M | the map |
| F | search for hidden doors |
| Esc | the game menu: save, sound, music, fight speed, quit |
| ? | help |

With the mouse or a touch screen, tap the left or right third of the view
to turn, the middle to walk, and the bottom of the middle to step back.
The buttons under the scroll do what the keys do (act, cast, map, search,
help, menu). Tap a roster line to open that character's sheet, which has
buttons of its own, and tap choices on the scroll. Names and riddle
answers have an on-screen keyboard. F11 toggles full screen. The window
scales to fit whatever size you give it, and a window taller than it is
wide (a phone held upright) gets the upright layout: the view on top, the
scroll under it and a narrower roster at the bottom. The character sheet
stays wide.

### Apps

```bash
./benediction --build-app ~/Applications
```

This writes a macOS app with the game's icon (`Benediction.app`, or `The
Ashen Crypt.app`) into the folder, next to the script if no folder is
given. The app holds a copy of the game and the engine and starts with
the Python that built it, so rebuild it after changing either.
`--icon-png SIZE [OUT.png]` writes just the icon.

```bash
./benediction --build-android ~/benediction-android
```

This writes a Buildozer project for an Android app: the game as
`main.py`, the engine, the icon, a `buildozer.spec` (kept if you've
edited it), and the same `build.sh` and `tar` the tilerpgs use. Then run
`build.sh` there to build in Docker; the APK lands in `bin/`, signed with
a debug key kept in `~/.android-keys/org.blobber.<game>/` (back it up: a
phone won't update the app from a build signed with another). The app uses
a Kivy front end (`blobber/kivyshell.py`), since Android has no Tk.
`--kivy` runs that front end on the desktop too, if Kivy is installed.

### On Android

The games run in Pydroid 3 like the tilerpgs: open a game's script, such
as `ashencrypt` (with the `blobber` folder, and the game's own modules,
such as `benediction_art.py`, beside it) and press Run. Pydroid only opens a
window for a script that imports `tkinter` itself, which is why each game
script does. For sound, install `pyjnius` (Android's own player) or
`pygame` (SDL's mixer) from Pydroid's pip; without either the game is
silent.

Walk into someone, or press Enter facing them, to talk. As in the
tilerpgs, ask about NAME, JOB or anything you type; words in CAPITALS in
what they say join the list of things to ask about. Some people want
something, and give something back.

In a fight the party chooses to fight or run. Each character then gets an
order (attack, defend, cast or use an item) and the round plays out a line
at a time. Only the first three in the marching order can fight hand to
hand; anyone with a bow or crossbow can shoot from any rank, using up the
party's arrows (the Armoury sells more).

Each game saves itself to `~/.<game>.json` (`~/.ashencrypt.json`,
`~/.sunshine.json` and so on) whenever you change level, rest at the inn or
barracks, or quit; Continue on the title screen picks up from there. The
game menu (Esc) also saves in and loads from six slots, at any time
outside a fight, and the title screen can load them too.

## The engine

`blobber/` holds the engine, which knows nothing about any one game:

| Module | What it does |
| --- | --- |
| `gfx.py` | the 640×400 framebuffer, images with transparency, the dithering helpers |
| `font.py` | the bitmap font |
| `view.py` | the 3D view: precomputed slots for every wall, floor and ceiling a square can show, distance shading, sprites, sky |
| `textures.py` | wall, floor and ceiling textures drawn in code (brick, stone blocks, flagstones, cobbles, half-timbered houses, shop fronts, doors) |
| `paint.py` | a painter for pictures: shaded spheres, limbs and polygons, mapped to colour ramps with ordered dithering and outlined |
| `art.py` | monsters, townsfolk and things in squares, painted with `paint.py` |
| `rules.py` | dice, races, classes, items, spells, monsters, characters |
| `world.py` | levels and their legends |
| `game.py` | the party's state, the screen layout, walking, square events, magic, saving, menus |
| `modes.py` | title, exploring, map, character sheet, game over, ending |
| `combat.py` | fights |
| `town.py` | Guild, shop, temple, inn and sage |
| `doll.py` | paper dolls: bodies, hairdos and layers of clothes, drawn as pixels |
| `figures.py` | dolls for the character sheets of games without a wardrobe |
| `wardrobe.py` | the dressing room: choosing, dyeing and buying clothes on a doll |
| `talk.py` | people to talk to, by keyword |
| `sound.py` | synthesized sound effects and the music player (afplay, paplay/aplay, Android's MediaPlayer through pyjnius, pygame's mixer, or winsound) |
| `music.py` | chiptune tunes in the tilerpgs' notation, and their synthesizer |
| `words.py` | every word the engine puts on screen, which a game can change |
| `balance.py` | a simulated player that measures a game's difficulty |
| `tkshell.py` | the Tk window |
| `kivyshell.py` | the Kivy window, for the Android app |
| `layout.py` | the upright layout, made from the wide screen, with taps mapped back |
| `build.py` | the icon, the macOS app and the Android project |

The whole screen, text included, is drawn into one framebuffer in pure
Python, and the front end only shows the result. So a Kivy front end (for
Android, like the tilerpgs) only has to blit the same bytes into a
texture.

The view has no raycasting at run time. Since the party always stands in
the middle of a square facing one of four ways, every screen pixel a wall
face, floor or ceiling can cover is worked out once. After that, drawing a
wall is a few cached byte copies, so a step takes about a millisecond.

### Making a game

A game is a script that defines a handful of names and calls
`blobber.run()`. See `ashencrypt` for a complete one. `benediction` shows a
game that replaces the whole fantasy ruleset, and `dustwater` one that
changes how characters work. Each keeps its own art in a module beside
the script (`ashencrypt_art.py`, `benediction_art.py`,
`dustwater_art.py`), which the app builders pack along with it.

- `ID`, `TITLE`, `SUBTITLE`, `TITLE_ART`, `ICON` (a picture), `INTRO`
  (pages), `WELCOME`, `DEATH`
- `PARTY`: the starting party, `GOLD`, and `START = (level, x, y, facing)`
  (facing is 0 to 3 for north, east, south and west)
- `LEVELS`: each level has a `name`, a `map` (rows of characters), a
  `legend` (what each character means), a `theme` (textures, light, fog),
  random `encounters` and their `rate`, and `outdoor=True` for a level
  under the sky
- `HINTS` for the sage, and `HOOKS` for anything the engine doesn't do
  itself (the sample uses one for its ending)
- `SUPPLIES`: the ammunition the party starts with, such as
  `{'arrows': 40}`
- `IMPORT`, `(id, title)` of a game this one follows: `blobber/carry.py`
  finds its saved games, so a `begin` hook can offer to bring a party
- `DEATH_ART`: a picture for the end of the party, in place of the bones
- `WORDS`: the engine's on-screen words this game changes (see below)
- `CHROME`: how the screen round the view looks: textures to tile for the
  background and the frame, the ornament over the view, the scroll's
  colours, and whether moss grows on the frame
- `KITS`: what each class starts with
- `MUSIC`: tunes to add or replace; a level picks one with `music=`
- changes to the rules tables: `rules.ITEMS.update(...)`,
  `rules.MONSTERS.update(...)`, `rules.XP_TABLE`, `rules.LOOT` and so on

The rules tables are a stock fantasy set. Every entry can be replaced, and
a few fields make them fit other settings:

- classes: `skills`, any of `'locks'`, `'traps'` and `'search'` (the
  Rogue's in the stock set, the Techwright's in Benediction)
- items: `verb` ("drinks", "slashes", "fires"), `range` in feet for a
  weapon that works from any rank, `ammo` naming the supply each shot
  uses, and `area` for a weapon that hits a whole group. An item of kind
  `'ammo'` adds `amount` to that supply when bought.
- monsters: `tags` that spells single out (Turn Undead looks for
  `'undead'`; a game could tag `'robot'`), `range` with `shoots` ("hurls
  fire at"), `unique` ("the Ashen King", immune to sleep and turning),
  `acts` (actions a round, for bosses) and `death` (what's said when it
  falls)
- spells: `tag` for a turning spell, `bane` for one that does double
  damage to a tag, `immune` for tags a sleep spell can't touch
- `rules.UNLIVING`: tags whose monsters are "destroyed" rather than killed

A game whose rules work differently can go further (`dustwater` does all
of this to follow *Mutant Future*):

- `rules.BONUS_TABLE`, a list giving the bonus for each ability score;
  `rules.BASE_AC`, the armour class of someone with no armour; and
  `rules.GOLD_XP`, experience for each piece of gold found
- `rules.STAT_NAMES` and `rules.STAT_ABBR`, to rename the five abilities
- a class's `atk_table`: its attack bonus at each level
- a monster's `atk`: its attack bonus, if not its level plus one
- `rules.TRAITS`: passive traits a character can have (`ac`, `hit`,
  `dmg`, `attacks`, `regen`, `sight` and immunities to poison, radiation
  and stunning). A character's `traits` list names theirs, and its
  `powers` list names spells of their own, whatever their class.
- `rules.HOOKS`: functions that replace parts of the stock rules: how a
  new character is made (`new_character`, `start_hp`), what a level
  brings (`level_up`), spell points (`sp`), saving throws (`save`), and
  what happens when radiation gets the better of someone
  (`on_radiation`), and what damage does to them (`take`)
- `HOOKS` can also have a `step`, called after every step the party
  takes, a `use_item`, which returns true if it dealt with an item in
  its own way, and an `art`, which can give its own version of a picture
  (The Sunshine Squad's group picture shows the party as dressed)
- `HOOKS` can have a `figure(g, s, c, x, y, w, h)`, which draws a picture
  of character `c` in that box on their sheet, beside the equipment and
  pack (`songbell_doll.py` is an example). It needs no wardrobe. The box
  is 124 by 192, or as tall as the function's `height` attribute (up to
  222). For people, `blobber/figures.py` makes the hook from a function
  that dresses `doll.py`'s figure (`ashencrypt_doll.py` is an example).

### A wardrobe

A game with a `WARDROBE` gets paper dolls: a doll on each character's
sheet, a dressing room (C on the sheet), and a wardrobe of spare clothes
the party shares, saved with the game. It's a dict:

- `slots`: the places on the doll, as `(slot, label)` pairs, where each
  slot is one of `rules.SLOTS`
- `doll`: a function giving the picture of a character as dressed
- `info`: lines to show beside the doll, such as armour
- `describe`: what to say about a piece
- `problem`: why a character can't go out like that, or `None`
- `looks`: what can be changed about the body, and `dyes`: the colours
- `stand_in`: another item that will do when an outfit is put back on
- `start`: the clothes in the wardrobe at the start, and `backdrop`

`blobber/doll.py` draws bodies and hair and puts layers of clothes on
them, and the game draws its own clothes. `sunshine_doll.py` is an
example. To open the dressing room from a hook, push
`WardrobeMode(i)`; with `stock=[...]` it's a shop where clothes are tried
on before they're bought. The docstring of `blobber/wardrobe.py` has the
details.

### Words

Everything the engine itself says, from "gold" and "spell points" to "Cast
a spell", "Raise", "the Guild", the conditions ("Poisoned") and the title
menu, is in `blobber/words.py`. A game with another setting names only the
ones it changes:

```python
WORDS = {'money': 'credits', 'points': 'psi points', 'Points': 'Psi points',
         'pts': 'Psi Pts', 'sp': 'PP', 'cast': 'Use psionics',
         'guild': 'Command', 'raise': 'Revive'}
```

### Music

Tunes are written as in the tilerpgs: a chord per bar, a melody of eighth
notes (`F#4` starts a note, `-` holds it, `.` rests), voices that repeat a
one-bar pattern of chord tones (`R2`, `T4`, `F3`) and a drum pattern
(`k s h`). The engine plays `title`, `town`, `dungeon`, `combat` and
`victory` (once) when they suit, and the sample adds `halls` for its last
level. Tunes render in the background on the first run and are cached in
`~/.cache/<game>`.

A legend entry is a dict. The keys, all documented in `world.py`, include
`solid`, `wall`, `floor`, `ceil`, `sprite`, `door` (`True` or
`'locked'`) with `key`, `secret`, `riddle`, `goto` (stairs and portals),
`msg`, `fight`, `chest`, `item`, `fountain`, `trap`, `spin`, `teleport`,
`dark`, `antimagic`, `rad` (radiation), `shop`, `hook`, `talk` with
`block` (someone standing there; see `blobber/talk.py`), `requires` and
`unless` (switch a square on or off by a flag).

A spell or item can name the `colour` it washes the view with when it's
used; otherwise the colour follows what it does (fire orange, healing
green, holy gold). A monster's breath can name its `breath_colour` and
`breath_hurt` ("%s is splashed for %d.").

New textures and pictures are functions registered with
`@textures.texture('name')` and `@art.picture('name', w, h, height)`.

### Testing

```bash
./run_tests.py
```

This runs every test, the engine's and then each game's, each game in its
own Python (a game rewrites the engine's rules tables). It takes about four
minutes. `--long` plays 40 random games per game instead of 4, `--no-gui`
skips the tests that open windows, and naming a game tests just that one.
Set `KIVY_PYTHON` to a Python with Kivy installed to test the Kivy window
too.

Most of the tests in `tests/test_game.py` are generic, so a new game gets
them for nothing:

- the self-test (below);
- every level drawn wide and upright;
- saving, loading and save slots;
- a fuzz test: random keys and taps;
- no text drawn over other text, on sheets, menus, shops, conversations
  and fights, with small numbers and with big ones;
- every guardian beaten by a strong party;
- every topic of every conversation asked, before and after its condition
  is met.

`tests/scenarios.py` adds each game's own story: the endings and the side
quests, played from start to finish.

### Checking a game

```bash
./ashencrypt --selftest
```

This checks every level: legend characters, textures, pictures, items,
monsters, stairs that land in walls, and squares that can't be reached.
It also draws every texture and picture once and plays a fight.

```bash
./ashencrypt --shot out.png --keys "enter,enter,enter,enter,up,left"
```

This plays a list of keys without a window and saves the screen as a PNG.

```bash
./ashencrypt --balance 20
```

This plays the game's fights with a simulated player over 20 campaigns.
The player heals the hurt, casts its best spells when a fight is worth it,
goes back to town to rest, train and buy better gear, and dives deeper as
the party grows. The report gives the number of random fights to reach
each level, then each fixed fight's chance of winning (and rounds taken,
and hit points left) for the parties those campaigns had at each level. A
real player is less tidy than the simulated one, so aim for fights the
simulation wins comfortably at the level a player arrives.

Other flags are `--mute`, `--nomusic`, and `--scale 2` to choose the
window's size.
