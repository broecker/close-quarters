# Point-crawl Dungeons · v0.63

<!-- slot:core-only -->
**This is the source of the Point-crawl Dungeons rules.** Every rule and table is on these five pages; [pointcrawl.md](pointcrawl.md) walks through them with an example, and the [simulator](simulator/pointcrawl_sim.py) plays them. `python3 build.py pointcrawl` lays them out as five landscape Letter pages, most of them in two columns ([BUILD.md](../BUILD.md)). In this file, `##` starts a printed page, `###` a panel, and `<!-- column -->` the right-hand column.
<!-- /slot -->

## Setup and exploring

### Setup

1. **Size** (d6, below): the number of areas. Rooms per area emerge in play.
2. **Shape:** choose or d6: 1–2 linear · 3–4 branching · 5–6 looping.
3. **Theme** for each area (d6, Rooms); reroll repeats.
4. **Holder** for each area (d6, below). A faction: roll its type, name and want (d4 each, Monsters); reroll a type already here.
5. **Factions**, each pair, d6: 1–3 at war · 4–5 uneasy truce · 6 allies.
6. **Quest:** the call, the goal and the stakes (Quest). Draw a quest clock if the goal has one.
7. **Dice:** a danger die showing 1, and two more in different colours: the **closing die** and the **room die**.
8. **Room 1**, the entrance, at danger 1: name, exits (+1) and a feature on a d6 roll of 1–2. Light a torch.

| d6 | Size | Areas | Rooms, usually | Area 1 holder | Deeper areas |
|---|---|---|---|---|---|
| 1–2 | Small | 1 | 5–10 (about 7) | Beasts | Beasts |
| 3–4 | Medium | 2 | 10–20 (about 14) | Beasts | Faction |
| 5–6 | Large | 3 | 15–30 (about 20) | Faction | Faction |

### Each move

1. **Choose:** an exit from this room, a known route, or something here (search, take a treasure, disarm, rest, dig).
2. **Declare** whether you do it normally or **carefully** (Traps).
3. **Unexplored exit?** Roll the connection and where it leads. A new room: roll the closing die and the room die together.
4. **Spend the turns:** tick the torch; a wandering check every second turn, at the danger of the room you're leaving.
5. **Arrive.** A new room: its danger, name, feature, exits and contents (room die + danger). A trap on the way in: clue roll. Set the danger die.
6. **Monsters:** a reaction roll if they might talk, or fight with Close Quarters.
7. **Look around:** use the feature, take the treasure (trapped: clue roll).

### Special rooms

These skip the contents roll.

| | |
|---|---|
| Room 1 | The entrance: the way in and out |
| Guard post | The first room of a faction's area: a room group |
| Lair | The room that closes a faction's area: leader, room group, major treasure; the way on starts here |
| Key room | Where the closing roll puts the key. Monsters here carry it |
| The heart | Closes the deepest area, behind the iron-bound door: its faction's lair, or a boss. Danger 6, major treasure |

<!-- column -->

### Through an unexplored exit

1. **Connection** (2d6, page 2): what the way looks like, and its turns.
2. **Where it leads** (d6, page 2, your shape's column); **+2 if the area is crowded:** 3 or more unexplored exits, this one included. But in a **closed area**, every exit loops back, and an open area's **last** unexplored exit always leads to a new room.
3. **New room:** the next number. Closing roll, then danger, then name, feature, exits and contents.
4. **Loop back:** join the nearest room in this area that has an unexplored exit, and erase both **?**, unless that leaves the area none. Otherwise join the room in this area farthest away in moves. Nothing to join: a new room (blocked, in a closed area). On a d6 roll of 1, it's a one-way drop.
5. **Blocked:** cross the exit out.

### The closing roll

**d6 + rooms mapped in this area**, the new one included. **11 or more: the area closes** with this room. (An area can't close before its fifth room.)

- **Not the deepest area:** the room gets one more exit, the **way on** (page 2), always to a new room: the next area's first.
- **The deepest area:** this room is **the heart**. The connection you came through becomes the **iron-bound locked door**.
- **The key:** from area 2 on (room 2 on, in a small dungeon), a natural **1** puts the key here, if it isn't found yet. If the deepest area would close before the key turns up, this room holds the key instead and the area stays open.

### Danger

A new room's **danger = its closing roll + its area's modifier**, kept to 1–5. The heart is 6. Write it beside the room; the danger die shows the room you're in.

| Size | Area 1 | Area 2 | Area 3 |
|---|---|---|---|
| Small | −5 | | |
| Medium | −6 | −4 | |
| Large | −6 | −5 | −3 |

Danger sets the **contents** (room die + danger), the **treasure** (minor at 1–3, major at 4–6) and the **wandering checks** (1–2 at danger 5+).

### Map key

**Rooms:** a circle with its danger inside · double circle: a way out · thick ring: guard post or lair · star: the heart · a stub with **?**: an unexplored exit.

**Ways:** plain line: open · 1 tick: door · 2 ticks: stuck door · 3 ticks: stair · double line: rope bridge · dashed: crawlway or long corridor (blue: flooded) · arrow: chute or drop · dotted **S**: secret exit · 4 ticks: way on · filled square: the iron-bound door · **X**: blocked · **T**: a known trap.

## Layout, traps and time

### Exits

New exits from a room, besides the one you came in by. The heart has none, a lair only the way on, and no room more than 4 in all.

| d6 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Linear | 0 | 1 | 1 | 1 | 1 | 2 |
| Branching | 0 | 1 | 1 | 2 | 2 | 3 |
| Looping | 1 | 1 | 2 | 2 | 2 | 3 |

### Where it leads

d6, **+2 if the area is crowded**. N: new room · L: loop back · B: blocked.

| d6 | 1–3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|
| Linear | N | N | N | B | L |
| Branching | N | N | L | B | L |
| Looping | N | L | L | L | L |

### Connection (2d6)

Connections are never trapped.

| 2d6 | Connection | Turns |
|---|---|---|
| 2 | Chute: a one-way drop (climbing back up: 3 turns) | 1 |
| 3 | Rope bridge over a chasm | 1 |
| 4 | Narrow crawlway | 2 |
| 5 | Swollen, stuck door | 1 |
| 6, 9 | Wooden door | 1 |
| 7–8 | Open passage | 1 |
| 10 | Short stair | 1 |
| 11 | Long, winding corridor | 2 |
| 12 | Flooded passage, chest-deep | 2 |

### Way on (d6)

To the next area: **1–2** stairs down (2 turns) · **3** long tunnel (2) · **4** rope bridge over a chasm (1) · **5** flooded passage (2) · **6** shaft with a rusted ladder (1).

### Searching and secret exits

Any room may hide **one** secret exit. **Search** (1 turn, any visit): found on a d6 roll of **1** (1–2 in a dead end); a thief adds 1.

**Stuck:** no unexplored exit you can reach in an open area, and no heart yet: found on **1–5**; a thief always finds it.

A secret exit is **trapped** on a 1 (1–2 at danger 4+). Past it, it's an unexplored exit like any other, and a new room behind it always holds a treasure.

<!-- column -->

### Traps

**Where:** in a room's contents (on the way in, as you arrive) · a trapped treasure (as you take it) · a trapped secret exit (as you open it).

**Carefully:** decide before you roll for a move or take a treasure. A careful move takes **twice the turns**; taking a treasure carefully takes **1 turn**. You notice traps more often, and when a wandering check hits during a careful move, you hear them first: on a d6 roll of **1–2** you slip away.

**Clue roll,** before it goes off, d6: **1–2** you notice it and stop short (**1–4** careful; a thief adds 1). Otherwise it goes off (d10, below).

**Clues** (d6): 1 scorch marks · 2 bones in the way · 3 one clean flagstone · 4 tiny holes in the wall · 5 fresh oil on a hinge · 6 a thin draught.

**A noticed trap:** disarm or pass it, 1 turn, d6: **1–3** done (thief **1–5**), **6** it goes off, otherwise try again. Or go round it. Mark a known trap **T**. A sprung or disarmed trap is gone.

### Traps (d10)

| d10 | Trap | Effect |
|---|---|---|
| 1 | Pit | Roll DEX; failure: Harm 1 (bludgeoning), 1 turn to climb out |
| 2 | Poison darts | Roll DEX; failure: Harm 1 (piercing), then roll CON or be **poisoned** |
| 3 | Scything blade | Roll DEX; failure: Harm 2 (slashing), an injury if it costs a Wound |
| 4 | Falling block | Roll DEX; failure: Harm 2 (bludgeoning), your torch goes out (1 turn) |
| 5 | Alarm wire | Bells jangle ahead: a noisy wandering check at once |
| 6 | Weighted net | Roll DEX; failure: held, a turn to cut free |
| 7 | Glyph of dread | Roll CON; failure: −1 Footing in your next fight |
| 8 | Choking gas | Roll CON; failure: poisoned |
| 9 | Crumbling floor | Roll DEX; failure: Harm 1, prone at 0 Footing |
| 10 | Sealing trap | Water pours in: roll STR; each failure costs a turn and Harm 1 |

**Poisoned:** lose an action die until you rest.

### Time, light and doors

| | |
|---|---|
| Turns | A connection: 1, or 2 if long; double if careful. Searching, forcing a door, disarming, digging, resting: 1 |
| Wandering | A check every second turn: d6, **1** (1–2 at danger 5+, or on a noisy turn) |
| Torches | 6 turns each. Start with one lit and five spare; more only by finding them |
| Stuck door | Each try: 1 turn, noisy. Opens on 1–3 for a fighter, 1–2 for anyone else |
| Locked door | The key · pick it (thief, 1 turn, quiet, 1–3) · force it (1 turn, noisy, fighter 1–2, others 1) |
| Going back | Known connections, same turns and checks. Count the legs |

## Rooms

### Room names (d12), by the area's theme (d6)

| d12 | 1 Keep cellars | 2 Natural caverns | 3 Forgotten crypt | 4 Flooded cistern | 5 Abandoned mine | 6 Temple of a dead god |
|---|---|---|---|---|---|---|
| 1 | Guardroom | Dripping grotto | Ossuary | Cistern basin | Ore-cart junction | Nave |
| 2 | Wine cellar | Bat roost | Burial niches | Pump room | Collapsed shaft | Offering shrine |
| 3 | Collapsed armoury | Mushroom forest | Embalming room | Sluice gate | Miners' bunks | Vestry |
| 4 | Barracks | Underground stream | Mourners' hall | Drowned gallery | Smelter | Choir loft |
| 5 | Cold kitchen | Crystal pocket | Sealed tomb | Overflow channel | Timbered gallery | Font room |
| 6 | Well room | Bone-strewn den | Reliquary | Aqueduct arch | Lift cage | Scriptorium |
| 7 | Dungeon cells | Sinkhole | Bone chapel | Filter beds | Powder store | Cloister |
| 8 | Interrogation room | Echoing gallery | Sarcophagus hall | Valve chamber | Foreman's office | Altar of the black sun |
| 9 | Storeroom | Mudflat | Charnel pit | Silted reservoir | Flooded sump | Bell chamber |
| 10 | Chapel undercroft | Glow-worm cave | Priest's cell | Maintenance walkway | Rich vein | Penitents' cells |
| 11 | Steward's vault | Narrow fissure | Hall of masks | Drain grate | Tool cache | Treasury |
| 12 | Smugglers' landing | Stalagmite field | Statue gallery | Inspection shaft | Deep adit | Oracle's pit |

Reroll a name that's already on the map.

### Room features (d8), by theme

| d8 | Keep cellars | Caverns | Crypt | Cistern | Mine | Temple |
|---|---|---|---|---|---|---|
| 1 | Rotting barrels line the walls | Cold water, ankle-deep | Skulls in careful stacks | Black water stands knee-deep | Rotten pit props creak | The idol is smashed |
| 2 | Manacles on iron rings | Stink of guano | An unseasonable cold | Slick algae on the steps | Rails vanish under rubble | Mosaic of a many-eyed god |
| 3 | A fallen portcullis | Faintly glowing fungus | Faded funeral murals | A drip that echoes endlessly | A seam of glittering ore | Braziers of old ash |
| 4 | Damp straw, scuttling rats | Water roaring nearby | Old incense in the air | A corroded bronze wheel | A broken lantern | Hymns carved on pillars |
| 5 | A shield, its device scratched out | Loose scree underfoot | Cracked sarcophagus lids | Something long in the murk | Picks dropped mid-swing | A bell with no clapper |
| 6 | Soot-black ceiling | Fossil shells in the walls | Candle stubs, some recent | A high-water mark overhead | Bad air; torches gutter | Pews facing nothing |
| 7 | A well breathing cold air | A breeze from above | Names chiselled off | A chain hanging into the water | Chalk tally marks | Rotted prayer ribbons |
| 8 | Wine stains like old blood | Glistening flowstone | Thick dust, one set of tracks | Warm, wet air | Slow knocking from below | A carved eye that follows |

### Contents: room die + danger

+1 in a crypt or temple. Monsters: a room group of the area's faction, or beasts.

| Total | Contents | Total | Contents |
|---|---|---|---|
| 2–3 | **Safe:** empty; rest with wandering checks on a d8 | 8 | Monsters |
| 4 | Empty | 9 | Trapped treasure |
| 5 | A hidden treasure | 10 | Monsters with treasure |
| 6 | Feature (d12) | 11 | Feature; monsters with treasure |
| 7 | Trap on the way in | 12+ | Monsters with treasure; trap on the way in |

**Treasure:** your game's minor table at danger 1–3, major at 4–6, in lairs and the heart. Where, d6: 1 a rotted chest · 2 under a flagstone · 3 among bones · 4 a hidden niche · 5 on a dead adventurer · 6 an iron strongbox.

## Features and monsters

### Features (d12)

| | |
|---|---|
| 1 Shrine | Leave a treasure, d6: 1–3 nothing · 4–5 heal 1 Wound · 6 +1 Footing next fight |
| 2 Whispering skull | Before an unexplored exit from here, roll where it leads and the next room's contents in advance |
| 3 Black pool | Drink, d6: 1–2 roll CON or be poisoned · 3–5 nothing · 6 heal all Wounds |
| 4 Mural | Your next closing roll in this area: roll twice, use either |
| 5 Dead adventurer | Search (1 turn): 2 torches, and if the key isn't found, the next new room holds it |
| 6 Prisoner | Of the nearest faction. Free them (1 turn): +2 to your next closing roll in its area. No factions: old bones |
| 7 Black altar | Touch it, d6: 1–2 Harm 1 · 3–4 nothing · 5–6 your weapon is magic until you leave |
| 8 Statue | Place a coin, d6: 1–3 the hand snaps shut on it · 4–6 a drawer opens: minor treasure |
| 9 Camp nook | Resting here, wandering checks on a d8 |
| 10 Fungus | Eat, d6: 1–2 poisoned · 3–6 a meal: heal 1 Wound |
| 11 Crushed chest | Dig 2 turns: minor treasure |
| 12 Giant bones | A tooth fetches a good price above |

### Group sizes

**Budget:** the biggest group a solo fighter beats 80% of the time (bestiary, v0.62). Halve it for a thief or magic-user. 8 means 8 or more.

| Monster | L1 | L4 | L7 | Monster | L1 | L4 | L7 |
|---|---|---|---|---|---|---|---|
| Goblin | 8 | 8 | 8 | Giant spider | 6 | 7 | 8 |
| Bandit | 6 | 8 | 8 | Wolf | 4 | 5 | 8 |
| Orc | 4 | 7 | 8 | Giant bat | 5 | 6 | 8 |
| Skeleton | 6 | 7 | 8 | Boar | 2 | 4 | 6 |
| Zombie | 5 | 6 | 8 | Harpy | 2 | 4 | 7 |
| Ghoul | 6 | 6 | 8 | Black bear | 0 | 1 | 2 |
| Wraith (silver) | 1 | 1 | 2 | Ogre | 1 | 1 | 2 |
| Owlbear | 0 | 0 | 0 | | | | |

| Budget | 0 | 1 | 2 | 3–4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Room group | 1 (deadly) | 1 | d2 | d2+1 | d3+1 | d3+2 | d4+2 | d3+3 |
| Patrol | 1 | 1 | 1 | d2 | d2+1 | d2+1 | d3+1 | d3+1 |

Guard posts are a room group. A **lair** is the leader and a room group. A **boss** in the heart: half its budget, rounded up, at least 1.

<!-- column -->

### Wandering monsters (d6)

**1–3** a patrol of this area's faction (beasts, if none) · **4–5** beasts, patrol size · **6** signs only, d6: 1 footsteps that stop when you stop · 2 warm droppings · 3 a far-off scream · 4 a smoking torch · 5 fresh claw marks · 6 cooking meat.

### Beasts (d6)

| d6 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| L1 | Wolves | Wolves | Spiders | Bats | Boars | Harpies |
| L4 | Wolves | Spiders | Harpies | Boars | Bear | Ogre |
| L7 | Wolves | Harpies | Boars | Bear | Ogre | Ogre |

**Boss** (the heart, no faction), d6. L1: 1–2 black bear · 3–5 ogre · 6 owlbear. L4: 1–2 black bear · 3–4 ogre · 5–6 owlbear. L7: 1–2 ogre · 3–5 owlbear · 6 wraith.

### Factions (d4)

| d4 | Faction | Leader | Signs |
|---|---|---|---|
| 1 | Goblins | Hobgoblin chief (Orc Captain block; goblins have Morale 9 while he stands) | Soot drawings, gnawed bones, the reek of goblin |
| 2 | Bandits | Bandit captain (Guard Captain block) | A cold campfire, dice, a fresh boot print |
| 3 | Orcs | Orc captain | Totems of bone and rusted iron |
| 4 | Undead: d6 1–3 skeletons, 4–5 zombies, 6 ghouls | A wraith | Bones laid out with care, a grave-cold draught |

| d4 | Name | Wants |
|---|---|---|
| Goblins | 1 Split-Ear · 2 Rat-Tooth · 3 Mudlick · 4 Ninefinger | 1 food, any food · 2 shiny things, and will trade coin · 3 their rivals driven out · 4 a new chief |
| Bandits | 1 Red Hand · 2 Salt Knives · 3 Lantern Men · 4 Crowmoor Cutthroats | 1 a buyer for stolen goods · 2 safe passage out: the law waits above · 3 a ransom for their captive · 4 the treasure in the heart |
| Orcs | 1 Broken Tusk · 2 Iron Jaw · 3 Bleeding Eye · 4 Ash Dogs | 1 a worthy fight · 2 plunder, to keep their captain in charge · 3 revenge on their rivals · 4 strong backs to dig the deep tunnels |
| Undead | 1 Hollow Court · 2 Unquiet Choir · 3 Pale Procession · 4 Grey Watch | 1 the living gone from their halls · 2 their master's true name spoken · 3 an old oath kept · 4 nothing: they only hunger |

**Captives:** a faction that beats you takes you to its lair instead of killing you (bestiary: taken alive).

## Quest and flight

### Quest: the call (d6)

| d6 | Patron | Offers |
|---|---|---|
| 1 | A village headman | Food and shelter: a safe base |
| 2 | A temple | Healing, a blessing, maybe a relic |
| 3 | A local lord | Gold, and a favour owed |
| 4 | A scholar or sorcerer | A spell, a map or a secret |
| 5 | A merchant house | Gold, and better prices in town |
| 6 | Your own past | No pay: a debt, a vow, a lost friend |

### The goal (d6)

| d6 | Goal | Where | When the quest clock fills |
|---|---|---|---|
| 1 | **Retrieve** an object | The heart | No clock |
| 2 | **Rescue** d3 delvers | With the key | They're killed, the alarm is raised: flee |
| 3 | **Slay** the ruler | The heart's guardian | No clock |
| 4 | **Race** rivals | The heart | They wake the dungeon: flee; you may meet them |
| 5 | **Stop a ritual** | The heart | Guardian +1 die, every danger +1: flee |
| 6 | **Destroy the source** | Each area's last room, and the heart | No clock |

**Success:** the goal done, and out. **Failure:** you leave without it, die, or a quest clock fills.

### The quest clock

Rescue, race and ritual goals. Mark a box each time you light a new torch.

| Boxes | Linear | Branching | Looping |
|---|---|---|---|
| Small | 2 | 3 | 3 |
| Medium | 4 | 5 | 6 |
| Large | 6 | 7 | 9 |

**Half marked** (rounded up): the dungeon stirs, wandering checks hit on 1–2 everywhere. **All marked:** the goal's failure plays out, and you flee.

### The end of the delve

Your goal is your quest (above); the heart's treasure is yours too. Leave by the entrance or a second way out: going back costs turns and wandering checks like any move. **Flee** when the heart's guardian falls or a quest clock fills (Flight). **Beaten** by a faction: you wake captive in its lair. By beasts or the undead: you die.

<!-- column -->

### The stakes (d6)

No effect in play: read the side that came true when you're back.

| d6 | If you succeed | If you fail |
|---|---|---|
| 1 **A village** | Smoke rises from every chimney again, and the children dare the well. | By midsummer the doors hang open and the crows have the fields. |
| 2 **Your patron's house** | Your patron's name is toasted in the hall, and yours in the same breath. | The house goes dark, and the servants slip away with the silver. |
| 3 **A faction's reach** | Their banners come down, and the roads are quiet at night. | Their drums carry into the valley, and a second banner joins the first. |
| 4 **The roads** | Wagons roll again, and the inn's lamps burn late. | Grass grows in the ruts as the last caravan leaves for the coast. |
| 5 **A spreading blight** | Green returns to the wheat with the next rain. | The blight crosses the river, and the well water tastes of iron. |
| 6 **Your name** | The songs get your name wrong, but they're sung. | Mothers use your name to frighten children. |

### Reaction (2d6)

Goblins, bandits, orcs, harpies: **2** attack at once · **3–5** hostile · **6–8** wary, will listen · **9–11** no attack, open to a deal · **12** friendly. The undead and beasts are always hostile.

### Flight

**Flee** when the heart's guardian falls (whatever your goal) or a quest clock fills. **Escape clock:** the turns on your shortest known route to a way out, + half that (rounded down) + 1. A chute climbed back up counts 3 turns.

- No careful moves, searching or resting.
- **Collapse:** before each connection, d6: on 1–2 it's fallen in. Take a known detour, or dig through (1 turn).
- **Pursuit:** a wandering check every turn, on a 1. An encounter costs a turn.
- **Out of time:** each turn past the clock, Harm 1. Keep running.

### A second way out

Once 10 rooms are mapped, each new dead end in area 2 or deeper holds one on a d6 roll of 1 (only ever one), d4: **1** a collapsed well shaft to daylight · **2** a cave mouth choked with brambles · **3** a sewer grate · **4** a crack in the rock that lets in wind.

*Point-crawl Dungeons © 2026 Markus Broecker, CC BY-SA 4.0.*
