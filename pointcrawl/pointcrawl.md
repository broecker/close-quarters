# Point-crawl Dungeons: Solo Tables (v0.1)

A table-driven, solo point-crawl dungeon generator for [Close Quarters](../rules.md). A [four-page player aid](player-aid.pdf) (US Letter, landscape) condenses these rules; the [simulator](simulator/) checks the numbers quoted here.

## Overview

You roll up each room only when you walk into it, and you never know how many rooms are left. Each new room in an area makes it likelier to be that area's last. A dungeon runs from 5 to about 30 rooms, depending on the size you roll.

Every room also has a **danger** from 1 to 6. It comes from the closing roll, so it climbs as an area nears its end and drops again at the start of the next one. Danger decides how likely a room is to hold monsters, traps and treasure, how often monsters wander and how big the treasure is.

The tables focus on layout: how many exits a room has, where each exit leads, and when passages loop back instead of opening new rooms. Contents are a light layer on top, and the monsters come from the [Close Quarters bestiary](../bestiary.md).

**You need:** d4, d6, d8, d10, d12, pencil, squared paper and the tracking sheet at the end of this file.

**How to draw the map.** It's a point-crawl, so distances don't matter, only what connects to what.

| On the map | Means |
|---|---|
| Circle with a number | A room. The number inside is its danger; write the room's order number beside it if you track rooms by number |
| Double circle | A way out: the entrance, or the second way out |
| Thick outline | A guard post or a lair |
| Star | The heart |
| Short line ending in **?** | An unexplored exit |
| Plain line | Open passage |
| One cross tick | Door |
| Two ticks | Stuck door |
| Three ticks | Short stair |
| Double line | Rope bridge |
| Dashed line | Crawlway or long corridor (2 turns); blue for a flooded passage |
| Arrow | Chute or one-way drop |
| Dotted line with **S** | Secret exit |
| Thick line with four ticks | Way on to the next area |
| Tick with a filled square | The iron-bound locked door to the heart |
| **X** across a line | Blocked |
| **T** beside a line or room | A known trap |

## Sequence of play

A delve is a run of moves, each played in the same order. The sections after this one give the details of each step.

### Once, at the start

1. **Setup** (next section), including the quest.
2. **Room 1**, the entrance, at danger 1: roll its name, its exits (+1) and, on a d6 roll of 1–2, a feature. Set the danger die to 1 and light a torch.

### Each move, in this order

1. **Choose** what you do: go through an exit of this room, travel back along a known route, or do something here (search for a secret exit, take a treasure, disarm a trap you've noticed, rest or dig).
2. **Declare** whether you do it normally or carefully (Traps).
3. **Unexplored exit?** Roll the connection and where it leads (Exploring). For a new room, roll the closing die and the room die together. The closing roll may make it a lair, the heart or the key room, and it sets the room's danger (Danger).
4. **Spend the turns.** Tick the torch for each turn (each new torch also marks a quest clock box), and make a wandering check every second turn, at the danger of the room you're leaving. Wandering monsters meet you on the way.
5. **Arrive.** In a new room, roll its name, feature and exits, and read its contents: room die + danger (Room tables). A trap there is on the way in: make the clue roll. Set the danger die to the room's danger.
6. **Deal with monsters**: a reaction roll if they might talk, or fight with Close Quarters.
7. **Look around.** Use the feature if you want; take the treasure (a trapped one needs its own clue roll). Then start the next move.

### The end of the delve

- **The goal** is your quest (Quest). The heart's treasure is yours too: reaching it takes the key, or forcing or picking the iron-bound door.
- **Flight.** When the heart's guardian falls or a quest clock fills, you flee against the escape clock (Flight).
- **Leaving** means walking out by the entrance or a second way out. Retracing your route costs the same turns and wandering checks as any other move.
- **Beaten** by a faction, you wake up captive in its lair. Beaten by beasts or the undead, you die. Then read the stakes.

## Setup

Setup decides the dungeon's size, its areas and who holds each area. How many rooms each area has, and where the key and the heart are, only emerge in play. Write the results on the tracking sheet.

1. **Size.** Roll d6 on the Size table. Size sets the number of areas, not the number of rooms.
2. **Shape.** Choose, or roll d6: 1–2 Linear (long corridors, few branches), 3–4 Branching (side passages and dead ends), 5–6 Looping (many ways round).
3. **Themes.** Roll d6 on the Theme table for each area (Room tables section). Reroll repeats.
4. **Holders.** For each area, roll on the Holder table to see whether a faction holds it. If one does, roll d4 for its type, name and want (Monsters section). Reroll a faction type that's already in the dungeon.
5. **Relations.** If there are two or more factions, roll d6 for each pair: 1–3 at war, 4–5 uneasy truce, 6 allies.
6. **The key and the heart.** Both turn up during play (The closing roll, in the Exploring section). The heart is the last room of the deepest area, behind an iron-bound locked door. The key always turns up before the heart.
7. **Danger die.** Set a spare d6 aside, showing 1. It marks the danger of the room you're in, and you need two other dice of different colours for new rooms: the closing die and the room die.
8. **Quest.** Roll the call, the goal and the stakes (Quest). If the goal has a clock, draw its boxes.

| d6 | Size | Areas | Rooms (usually) |
|---|---|---|---|
| 1–2 | Small | 1 | 5–10 (about 7) |
| 3–4 | Medium | 2 | 10–20 (about 14) |
| 5–6 | Large | 3 | 15–30 (about 20) |

| d6 | Area 1 (entrance) | Deeper areas |
|---|---|---|
| 1–2 | Beasts only | Beasts only |
| 3–4 | Beasts only | Faction |
| 5–6 | Faction | Faction |

**Special rooms.** Some rooms are set by their place in an area, and their contents replace the normal Contents roll.

| Room | What's there |
|---|---|
| Room 1 | The entrance: the way in and out. Nothing else, unless you roll a feature on a d6 roll of 1–2. |
| First room of a faction's area | Guard post: a room group of the faction. |
| The room that closes a faction's area | The lair: the leader, a room group and a major treasure. The way on to the next area starts here. |
| The key room | Wherever the closing roll puts the key. If monsters are here, they carry it. |
| The heart | The room that closes the deepest area. It's the lair of that area's faction, or holds a boss beast if the area has none. Always a major treasure. |

## Quest

Every delve starts with a reason to go in. At setup, roll the call (who sends you), the goal (what you must do inside) and the stakes (what it means outside). The patron's offer is your pay; any treasure you find is yours besides.

### The call (d6)

| d6 | Patron | What they offer |
|---|---|---|
| 1 | A village headman | Food and shelter: a safe base between delves |
| 2 | A temple | Healing, a blessing, maybe a minor relic |
| 3 | A local lord | Gold, and a favour owed |
| 4 | A scholar or sorcerer | A spell, a map or a secret |
| 5 | A merchant house | Gold, and better prices in town |
| 6 | Your own past | No pay: a debt, a vow, a lost friend or a recurring dream |

### The goal (d6)

| d6 | Goal | Where it is | When the quest clock fills |
|---|---|---|---|
| 1 | **Retrieve** a named object | In the heart, beside its treasure | No clock |
| 2 | **Rescue** lost delvers (d3 of them) and bring them out alive | With the key: they found it, then got caught | Their captors kill them and raise the alarm. Only remains to bring back, and you flee. |
| 3 | **Slay or banish** the thing that rules the dungeon | The heart's guardian: its boss, or its faction's leader | No clock |
| 4 | **Race** rivals to the prize | In the heart | The rivals reach it first and wake the dungeon behind them. You flee, and may meet them on the way out. |
| 5 | **Stop a ritual** that's waking something | In the heart | The thing wakes: the heart's guardian gains +1 action die, every room's danger rises by 1, and you flee. |
| 6 | **Destroy the source**, a corruption with an anchor in every area | Each area's last room, and the heart | No clock, but every anchor must go |

You succeed when the goal is done and you're out. You fail if you leave without it, die, or let a quest clock fill.

### The stakes (d6)

The stakes change nothing in the rules. They're what the world looks like when you come back: read the side that came true.

| d6 | At stake | If you succeed | If you fail |
|---|---|---|---|
| 1 | A village | Smoke rises from every chimney again, and the children dare the well. | By midsummer the doors hang open and the crows have the fields. |
| 2 | Your patron's house | Your patron's name is toasted in the hall, and yours in the same breath. | The house goes dark, and the servants slip away with the silver. |
| 3 | A faction's reach | Their banners come down, and the roads are quiet at night. | Their drums carry into the valley, and a second banner joins the first. |
| 4 | The roads | Wagons roll again, and the inn's lamps burn late. | Grass grows in the ruts as the last caravan leaves for the coast. |
| 5 | A spreading blight | Green returns to the wheat with the next rain. | The blight crosses the river, and the well water tastes of iron. |
| 6 | Your name | The songs get your name wrong, but they're sung. | Mothers use your name to frighten children. |

### The quest clock

Rescue, race and ritual goals come with a clock. Draw its boxes on the tracking sheet, and mark one each time you light a new torch.

| Boxes | Linear | Branching | Looping |
|---|---|---|---|
| Small | 2 | 3 | 3 |
| Medium | 4 | 5 | 6 |
| Large | 6 | 7 | 9 |

- **The dungeon stirs.** Once half the boxes are marked (rounded up), wandering checks hit on 1–2 everywhere: the rivals are close, or the chanting carries through the stone.
- **When the last box is marked**, the goal's failure plays out and you flee (Flight).
- A delver who heads straight for the heart, never searching or resting, beats the clock about three times in four. Every detour, search and careful move eats into that.

## Exploring

Each time you go through an unexplored exit, you roll what the connection is and where it leads. Only a new room gets rolled up, so the map grows one room at a time.

```mermaid
flowchart TD
    A[Go through an unexplored exit] --> C{Is the area closed?}
    C -- yes --> L[Loop back]
    C -- no --> D{Is this the area's last unexplored exit?}
    D -- yes --> N[New room]
    D -- no --> R[Roll d6 on Where it leads<br>+2 if the area is crowded]
    R --> N
    R --> L
    R --> B[Blocked]
```

The overrides keep every area open until its closing roll; the d6 decides the rest. Every turn spent moving also brings a wandering check.

### Starting

Draw room 1, the entrance. Roll its name and feature for area 1's theme. Roll on the Exits table and add 1: that many **?** exits leave room 1.

### Going through an unexplored exit

1. **Connection.** Roll 2d6 on the Connection table. It sets what the way looks like and how many turns it takes; connections themselves aren't trapped.
2. **Where it leads.** Roll d6 on the Where it leads table, in your shape's column. Add 2 if the area is **crowded**: it has 3 or more unexplored exits, this one included.
3. **New room.** Give it the next number and draw it past the exit. Roll the closing die and the room die together. Read the closing roll first (below), then the room's danger, then roll its name, feature and exits. Its contents are the room die + danger, unless it's a special room.
4. **Loop back.** The passage joins another room you've mapped in this area. Join the nearest room that has an unexplored exit and erase both **?** marks, unless that would leave the area with no unexplored exits. Otherwise, join the room in this area that takes the most moves to reach from here. If there's no room to join, treat the result as a new room, or as blocked in a closed area. On a d6 roll of 1, it's a one-way drop: draw an arrow. Climbing back up a one-way drop or a chute takes 3 turns.
5. **Blocked.** Rubble, a sealed gate or a collapsed floor. Cross out the exit.

Two cases skip the roll for where it leads:

- **Area closed.** In a closed area, every unexplored exit loops back.
- **Last exit.** If this is an open area's only unexplored exit, it always leads to a new room.

### The closing roll

Every new room might be the last one in its area, and each room mapped there makes that likelier. Roll d6 and add the number of rooms mapped in this area, the new one included. **On 11 or more, the area closes:** this is its last room. An area can't close before its fifth room, but keep rolling from the start, because the same die finds the key.

- **Not the deepest area.** The last room gets one extra exit, the **way on**. Roll its type on the Chokepoint table. The way on always leads to a new room, the first room of the next area.
- **The deepest area.** The last room is the heart. The connection you just came through becomes the iron-bound locked door, whatever you rolled for it.

**The key.** From area 2 on (from room 2 on in a small dungeon), a natural 1 on the closing roll means the key is in this room, if you haven't found it yet. The heart waits for the key: if the deepest area would close before the key has turned up, this room holds the key instead and the area stays open.

### Danger

A new room's danger is its closing roll total plus its area's modifier, kept between 1 and 5. The heart is always danger 6.

| Size | Area 1 | Area 2 | Area 3 |
|---|---|---|---|
| Small | −5 |  |  |
| Medium | −6 | −4 |  |
| Large | −6 | −5 | −3 |

- Write each room's danger beside it on the map, and set the danger die to the danger of the room you're in. Going back to a room brings back its danger.
- Danger rises as an area nears its end and drops again where the next area begins. Deeper areas start higher.
- Danger sets a room's contents (room die + danger), the size of its treasure (minor at danger 1–3, major at 4–6) and how often monsters wander (Time, light and doors).

### Searching and secret exits

Any room may hide one secret exit. Searching takes 1 turn, and you can search on any visit: a d6 roll of 1 finds the room's secret exit (1–2 in a dead end); a thief adds 1. Once a room's secret exit is found, it has no other.

**Stuck.** If you haven't found the heart and can't reach any unexplored exit in an open area, a search finds a secret exit on 1–5, and a thief always finds it. Dead ends and one-way drops can't strand you for long.

A secret exit is trapped on a d6 roll of 1 (1–2 at danger 4 or more): make the clue roll as you open it. Past that, it's an unexplored exit like any other, and a new room behind one always holds a treasure.

### Traps

Traps come from three places, and each gets one clue roll before it goes off.

- **Rooms:** a contents result with a trap puts it on the way in (Contents table). It goes off as you arrive.
- **Treasure:** a trapped treasure goes off as you take it.
- **Secret exits:** trapped on a 1 (1–2 at danger 4 or more); it goes off as you open the exit.

**Going carefully.** Before you roll for a move, or before you take a treasure, decide whether you do it carefully, and stick to it. A careful move takes twice the turns; taking a treasure carefully takes 1 turn. Every one of those turns burns torch and counts towards wandering checks. In return you notice traps more often (below), and when a wandering check comes up during a careful move, you hear them first: on a d6 roll of 1–2 you slip away and avoid the encounter.

**The clue roll.** When a trap is in your path, roll d6 before it goes off. On 1–2 you notice a clue and stop short; on 1–4 if you were careful; a thief adds 1. Otherwise it goes off: roll on the Traps table.

**A trap you've noticed.** Disarm it or get past it: 1 turn, then d6. On 1–3 (a thief 1–5) it's done; on a 6 it goes off; otherwise it's still there and you can try again. Or leave it: turn back, leave the treasure, or find another way round. A sprung or disarmed trap is gone. Mark a trap you know about on the map with a **T**.

### Time, light and doors

- **Turns.** Moving along a connection takes 1 turn, or 2 for a long one, and twice that when careful. Searching, forcing a door, disarming a trap, digging or resting takes 1 turn.
- **Wandering checks.** Make one every second turn: roll d6, and on a 1 roll on the Wandering table. At danger 5 or more, or for a noisy turn (forcing a door, an alarm), it's 1–2.
- **Light.** A torch lasts 6 turns. Start with one lit and five spare, unless your game says otherwise. You only get more by finding them.
- **Stuck doors.** Each try takes 1 turn and is noisy. It opens on 1–3 for a fighter, 1–2 for anyone else.
- **Locked doors.** Use the key; or pick the lock (thief only: 1 turn, quiet, opens on 1–3); or force it (1 turn, noisy, opens on 1–2 for a fighter, 1 for anyone else).
- **Going back.** Retracing known connections uses the same turns and wandering checks. Count the legs instead of playing each one out.

## Flight

The dungeon doesn't let go easily. You must flee when:

- **the heart's guardian falls**, whatever your goal: the dungeon's master is dead and the place convulses; or
- **a quest clock fills**: the rivals spring the heart, the captors raise the alarm, or the thing wakes.

**The escape clock.** Count the turns on your shortest known route to a way out: the entrance, or a second way out you've found. Add half that (rounded down) and 1. That's your escape clock, in turns. Climbing back up a chute counts as 3 turns.

**While fleeing:**

- No careful moves, no searching, no resting.
- **Collapse.** Before each connection, roll d6. On 1–2 it has fallen in: take a known detour, or dig through (1 turn).
- **Pursuit.** Make a wandering check every turn, on a 1. An encounter costs you a turn.
- **Out of time.** Every turn past the clock costs Harm 1, from falling stone, grasping hands or choking smoke. Keep running.
- Reaching a way out ends the flight.

In simulated flights from the heart, delvers get out in time about four times in five (74–88%), whatever the dungeon's size or shape.

## Layout tables

These four tables set the dungeon's shape. The Shape column is the one you chose at setup.

### Exits

The number of new exits from a room, not counting the one you came in by.

| d6 | Linear | Branching | Looping |
|---|---|---|---|
| 1 | 0 (dead end) | 0 (dead end) | 1 |
| 2 | 1 | 1 | 1 |
| 3 | 1 | 1 | 2 |
| 4 | 1 | 2 | 2 |
| 5 | 1 | 2 | 2 |
| 6 | 2 | 3 | 3 |

The heart never gets extra exits, and a lair gets only the way on. A room can have no more than 4 exits in all.

### Where it leads

Add 2 when the area is crowded (Exploring section).

| d6 | Linear | Branching | Looping |
|---|---|---|---|
| 1–3 | New room | New room | New room |
| 4 | New room | New room | Loop back |
| 5 | New room | Loop back | Loop back |
| 6 | Blocked | Blocked | Loop back |
| 7+ | Loop back | Loop back | Loop back |

### Connection (2d6)

Connections aren't trapped: traps come from room contents, treasure and secret exits.

| 2d6 | Connection | Turns |
|---|---|---|
| 2 | Chute: a one-way drop (draw an arrow; climbing back up takes 3 turns) | 1 |
| 3 | Rope bridge over a chasm | 1 |
| 4 | Narrow crawlway | 2 |
| 5 | Swollen, stuck door | 1 |
| 6 | Wooden door | 1 |
| 7–8 | Open passage | 1 |
| 9 | Wooden door | 1 |
| 10 | Short stair | 1 |
| 11 | Long, winding corridor | 2 |
| 12 | Flooded passage, chest-deep | 2 |

### Chokepoint (the way on)

| d6 | Way on to the next area | Turns |
|---|---|---|
| 1–2 | Stairs down | 2 |
| 3 | Long tunnel | 2 |
| 4 | Rope bridge over a chasm | 1 |
| 5 | Flooded passage | 2 |
| 6 | Shaft with a rusted ladder | 1 |

### Ways out

Once you've mapped 10 rooms, roll d6 when you map a new dead end in area 2 or deeper. On a 1, it holds a second way out: d4 1 a collapsed well shaft to daylight, 2 a cave mouth choked with brambles, 3 a sewer grate to the surface, 4 a crack in the rock that lets in wind. There is only ever one second way out.

## Room tables

Every new room gets a name (d12) and a feature (d8) from its area's theme, then a Contents roll. Reroll a name that's already on the map.

### Theme

| d6 | Theme |
|---|---|
| 1 | Ruined keep cellars |
| 2 | Natural caverns |
| 3 | Forgotten crypt |
| 4 | Flooded cistern |
| 5 | Abandoned mine |
| 6 | Temple of a dead god |

### Room name (d12)

| d12 | Keep cellars | Caverns | Crypt | Cistern | Mine | Temple |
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

### Room feature (d8)

| d8 | Keep cellars | Caverns | Crypt | Cistern | Mine | Temple |
|---|---|---|---|---|---|---|
| 1 | Rotting barrels line the walls | Cold water runs ankle-deep | Skulls stacked in careful patterns | Black water stands knee-deep | Rotten pit props creak overhead | The idol is smashed |
| 2 | Rusted manacles on iron rings | Stink of guano | A cold that has nothing to do with the season | Slick algae on the steps | Rails vanish under rubble | A mosaic of a many-eyed god |
| 3 | A fallen portcullis | Pale fungus glows faintly | Faded funeral murals | A drip that echoes endlessly | A seam of glittering ore | Braziers of old ash |
| 4 | Damp straw, scuttling rats | Water roaring nearby | Old incense in the air | A corroded bronze wheel | A broken lantern | Hymns carved on every pillar |
| 5 | A shield with its device scratched out | Loose scree underfoot | Cracked sarcophagus lids | Something long moves in the murk | Picks dropped mid-swing | A bell with no clapper |
| 6 | Soot-black ceiling | Fossil shells in the walls | Candle stubs, some recent | A high-water mark above your head | Bad air; torches gutter | Black pews facing nothing |
| 7 | A well breathing cold air | A breeze from above | Names chiselled off every plaque | A chain hanging into the water | Chalk tally marks | Rotted prayer ribbons |
| 8 | Wine stains like old blood | Glistening flowstone | Thick dust, one set of tracks | Warm, wet air | Slow knocking from below | A carved eye that follows you |

### Contents (room die + danger)

Add the room die and the room's danger, +1 in a crypt or temple area. Special rooms (the entrance, guard posts, lairs and the heart) skip this roll. Monsters are a room group of the area's faction, or beasts if it has none.

| Total | Contents |
|---|---|
| 2–3 | Safe: empty, and a good place to rest (wandering checks on d8 while you rest) |
| 4 | Empty |
| 5 | Empty, but a treasure is hidden here |
| 6 | Feature (d12) |
| 7 | Trap on the way in (d10) |
| 8 | Monsters |
| 9 | Trapped treasure |
| 10 | Monsters with treasure |
| 11 | Feature; monsters with treasure |
| 12+ | Monsters with treasure, and a trap on the way in |

### Traps (d10)

Roll on this table when a trap goes off. **Clues** (d6), for when you notice one first: 1 scorch marks, 2 bones in the way, 3 one flagstone cleaner than the rest, 4 tiny holes in the wall, 5 fresh oil on a hinge, 6 a thin draught from a crack.

| d10 | Trap | Effect |
|---|---|---|
| 1 | Pit | Roll DEX to leap clear; on a failure take Harm 1 (bludgeoning) and spend a turn climbing out. |
| 2 | Poison darts | Roll DEX; on a failure take Harm 1 (piercing), then roll CON or be poisoned (lose an action die until you rest). |
| 3 | Scything blade | Roll DEX; on a failure take Harm 2 (slashing), with an injury if it costs a Wound. |
| 4 | Falling block | Roll DEX; on a failure take Harm 2 (bludgeoning) and drop your torch (1 turn to relight). |
| 5 | Alarm wire | Bells jangle ahead. Make a noisy wandering check at once. |
| 6 | Weighted net | Roll DEX; on a failure you're held, and cutting free takes a turn. |
| 7 | Glyph of dread | Roll CON; on a failure you start your next fight with 1 less Footing. |
| 8 | Choking gas | Roll CON; on a failure lose an action die until you rest. |
| 9 | Crumbling floor | Roll DEX; on a failure take Harm 1 and land prone at 0 Footing. |
| 10 | Sealing trap | Slabs slam down and water pours in. Roll STR to force a way out; each failure costs a turn and Harm 1. |

### Features (d12)

| d12 | Feature |
|---|---|
| 1 | A shrine to a forgotten saint. Leave a treasure and roll d6: 1–3 nothing; 4–5 heal 1 Wound; 6 start your next fight with +1 Footing. |
| 2 | A whispering skull. Before you take an unexplored exit from here, roll where it leads and the next room's contents in advance. The skull warns you of monsters. |
| 3 | A pool of black water. Drink and roll d6: 1–2 roll CON or be poisoned; 3–5 nothing; 6 heal all Wounds. |
| 4 | A mural of these halls. On your next closing roll in this area, roll twice and use either result. |
| 5 | A dead adventurer. Searching the body (1 turn) gives 2 torches and a note about the key: if it isn't on the map yet, the next new room holds it. |
| 6 | A prisoner of the nearest faction. Freeing them (1 turn) shows you the way to that faction's lair: add 2 to your next closing roll in its area. With no factions: old bones in chains. |
| 7 | A humming black altar. Touch it and roll d6: 1–2 Harm 1; 3–4 nothing; 5–6 your weapon counts as magic until you leave. |
| 8 | A statue with an open palm. Place a coin and roll d6: 1–3 the hand snaps shut on it; 4–6 a drawer opens (minor treasure). |
| 9 | A defensible nook with an old campfire. Resting here, make wandering checks on d8 instead of d6. |
| 10 | A garden of pale fungus. Eat and roll d6: 1–2 sick (lose an action die until you rest); 3–6 a meal, heal 1 Wound. |
| 11 | A chest crushed under fallen rock. Digging it out takes 2 turns and gives a minor treasure. |
| 12 | Huge bones of something long dead. One tooth would fetch a good price above. |

### Treasure

Roll the treasure itself on your game's minor or major treasure table: minor at danger 1–3, major at danger 4–6 and in lairs and the heart. For where it lies, roll d6: 1 in a rotted chest, 2 under a loose flagstone, 3 among old bones, 4 in a hidden niche, 5 on a fallen adventurer, 6 in an iron-bound strongbox.

## Monsters

Group sizes come from each monster's **budget**: the biggest group a solo fighter beats 80% of the time at that level, from the [Close Quarters bestiary](../bestiary.md#how-tough-is-it) (v0.62). Halve the budget, rounding down, for a thief or magic-user. Stat lines and action blocks are in the bestiary.

### Budgets

An 8 means 8 or more.

| Monster | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| [Goblin](../bestiary.md#goblin) | 8 | 8 | 8 |
| [Bandit](../bestiary.md#bandit) | 6 | 8 | 8 |
| [Orc](../bestiary.md#orc) | 4 | 7 | 8 |
| [Skeleton](../bestiary.md#skeleton) | 6 | 7 | 8 |
| [Zombie](../bestiary.md#zombie) | 5 | 6 | 8 |
| [Ghoul](../bestiary.md#ghoul) | 6 | 6 | 8 |
| [Wraith](../bestiary.md#wraith) (with a silver weapon) | 1 | 1 | 2 |
| [Giant spider](../bestiary.md#giant-spider) | 6 | 7 | 8 |
| [Wolf](../bestiary.md#wolf) | 4 | 5 | 8 |
| [Giant bat](../bestiary.md#giant-bat) | 5 | 6 | 8 |
| [Boar](../bestiary.md#boar) | 2 | 4 | 6 |
| [Harpy](../bestiary.md#harpy) | 2 | 4 | 7 |
| [Black bear](../bestiary.md#black-bear) | 0 | 1 | 2 |
| [Ogre](../bestiary.md#ogre) | 1 | 1 | 2 |
| [Owlbear](../bestiary.md#owlbear) | 0 | 0 | 0 |

Leaders have no budget of their own: the [Orc Captain](../bestiary.md#orc-captain-leader) leads orcs and, as a hobgoblin chief, goblins; the [Guard Captain](../bestiary.md#guard-captain-leader) leads bandits; a wraith leads the undead.

### Group size

| Budget | Room group (also guard posts and lairs) | Patrol (wandering) |
|---|---|---|
| 0 | 1: over budget, deadly | 1 |
| 1 | 1 | 1 |
| 2 | d2 | 1 |
| 3–4 | d2+1 | d2 |
| 5–6 | d3+1 at budget 5, d3+2 at budget 6 | d2+1 |
| 7 | d4+2 | d3+1 |
| 8 | d3+3 | d3+1 |

A lair is the faction's leader plus a room group. A boss in the heart is half its budget, rounded up, with a minimum of 1.

### Beasts (d6)

Use these in areas no faction holds, and when a wandering roll calls for a beast.

| d6 | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 1 | Wolves | Wolves | Wolves |
| 2 | Wolves | Giant spiders | Harpies |
| 3 | Giant spiders | Harpies | Boars |
| 4 | Giant bats | Boars | Black bear |
| 5 | Boars | Black bear | Ogre |
| 6 | Harpies | Ogre | Ogre |

**Boss in the heart** (deepest area holds no faction), d6. Level 1: 1–2 black bear, 3–5 ogre, 6 owlbear. Level 4: 1–2 black bear, 3–4 ogre, 5–6 owlbear. Level 7: 1–2 ogre, 3–5 owlbear, 6 wraith. The owlbear is over budget at every level: a deadly guardian.

### Factions (d4)

| d4 | Faction | Members | Leader | Signs you find |
|---|---|---|---|---|
| 1 | Goblins | Goblins | Hobgoblin chief (Orc Captain block; goblins have Morale 9 while he stands) | Soot drawings, gnawed bones, the reek of goblin |
| 2 | Bandits | Bandits | Bandit captain (Guard Captain block) | A cold campfire, dice, a fresh boot print |
| 3 | Orcs | Orcs | Orc captain | Totems of bone and rusted iron |
| 4 | Undead | d6: 1–3 skeletons, 4–5 zombies, 6 ghouls | A wraith | Bones laid out with care, a grave-cold draught |

| d4 | Goblin tribe | Bandit gang | Orc warband | Undead |
|---|---|---|---|---|
| 1 | Split-Ear tribe | Red Hand gang | Broken Tusk | Hollow Court |
| 2 | Rat-Tooth tribe | Salt Knives | Iron Jaw | Unquiet Choir |
| 3 | Mudlick clan | Lantern Men | Bleeding Eye | Pale Procession |
| 4 | Ninefinger tribe | Crowmoor Cutthroats | Ash Dogs | Grey Watch |

| d4 | Goblins want | Bandits want | Orcs want | Undead want |
|---|---|---|---|---|
| 1 | Food, any food | A buyer for stolen goods | A worthy fight | The living gone from their halls |
| 2 | Shiny things, and will trade coin | Safe passage out: the law waits above | Plunder to keep their captain in charge | Their master's true name spoken aloud |
| 3 | Their rivals driven out | A ransom for the captive they hold | Revenge on their rivals | An old oath kept |
| 4 | A new chief | The treasure in the heart | Strong backs to dig the deep tunnels | Nothing: they only hunger |

**Captives.** Factions take prisoners. If one beats you, you wake up in its lair instead of dying: use the bestiary's optional [taken alive](../bestiary.md#taken-alive-optional) rule for what you lose and how long you have to escape.

**Reaction.** Roll 2d6 when you meet goblins, bandits, orcs or harpies: 2 they attack at once; 3–5 hostile; 6–8 wary, but will listen; 9–11 no attack, open to a deal; 12 friendly. The undead and beasts are always hostile.

### Wandering monsters (d6)

| d6 | Encounter |
|---|---|
| 1–3 | A patrol of the faction holding this area; in a beast area, roll on the Beasts table |
| 4–5 | Beasts: roll on the Beasts table, patrol size |
| 6 | Signs only (d6): 1 footsteps that stop when you stop, 2 warm droppings, 3 a far-off scream, 4 a dropped torch still smoking, 5 fresh claw marks, 6 the smell of cooking meat |

## Example of play

A level 1 fighter goes into a medium dungeon. In a few rolls the map gets a trap, a dead end, a loop, and the way down to the second area.

**Setup.** Size roll 4: medium, so 2 areas. Shape: Branching. Themes: area 1 Natural caverns, area 2 Forgotten crypt. Holders: area 1 beasts only; area 2 a faction, the undead, called the Hollow Court, who want an old oath kept.

1. **Room 1**, Bone-strewn den, danger 1: a breeze from above. Exits roll 4, which is 2, +1 for the entrance: three **?** exits.
2. **East exit**, moving normally. Connection 3 + 4 = 7, an open passage, 1 turn. With 3 unexplored exits the area is crowded, so where it leads is 2 + 2 = 4: a new room. Closing die 5 + 2 rooms = 7: the area stays open, and the new room's danger is 7 − 6 = 1.
3. **Room 2**, Mushroom forest. Room die 6 + danger 1 = 7: a trap on the way in. The clue roll is a 4, so the fighter walks into it: a pit, but DEX holds. Exits roll 1: a dead end. Searching it takes turn 2, which brings a wandering check (5, nothing), and the search roll of 4 finds no secret exit.
4. **Back to room 1, north exit.** Connection 5 + 5 = 10, a short stair. Two unexplored exits are left, so the area isn't crowded. Where it leads: 3, a new room. Closing die 6 + 3 = 9: danger 3.
5. **Room 3**, Underground stream. Room die 5 + danger 3 = 8: monsters. The Beasts table gives giant spiders, budget 6, so d3+2: a 1 on the d3, 3 spiders. Exits roll 4: two more exits.
6. **Room 3, west exit.** A wooden door. The area is crowded again (3 exits): 3 + 2 = 5, loop back. Room 1 still has an unexplored exit, and joining it leaves room 3's other exit open, so the door joins room 1's last exit. Rooms 1 and 3 now connect two ways.
7. Room 3's last exit is now the area's only unexplored exit, so it must lead to a new room. Rooms 4 and 5 follow. Room 5's closing roll is 6 + 5 = 11: area 1 closes, at danger 5 (11 − 6, kept to 5). It gets the way on: stairs down.
8. **Room 6**, Ossuary, is the first room of the crypt: the Hollow Court's guard post. Its closing die is a natural 1, so the key is here, carried by one of 4 skeletons (budget 6, d3+2). Its danger is 1 + 1 − 4, kept to 1: a quiet start to the crypt. From here, the crypt's danger climbs room by room towards the heart.

## Tracking sheet

Copy or print this, and keep the map on a separate sheet of squared paper.

| Dungeon |  |
|---|---|
| Size and number of areas |  |
| Shape |  |
| Level and hero |  |
| Key found in room |  |
| Heart (room) |  |
| Second way out (room) |  |

| Quest |  |
|---|---|
| Patron and their offer |  |
| Goal |  |
| Stakes |  |
| Quest clock (boxes) | ☐ ☐ ☐ ☐ ☐ ☐ ☐ ☐ ☐ |
| Escape clock (turns) |  |

| Area | Theme | Holder (faction, name, want) | Rooms mapped | Closed at room | Way on (type) |
|---|---|---|---|---|---|
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |

| Faction pair | Relation |
|---|---|
|  |  |
|  |  |
|  |  |

| Turn | Torch turns left | Spare torches | Key found | Notes |
|---|---|---|---|---|
|  |  |  |  |  |

| Room | Name | Area | Danger | Contents | Cleared or taken |
|---|---|---|---|---|---|
| 1 |  | 1 | 1 | Entrance |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |
| 5 |  |  |  |  |  |
| 6 |  |  |  |  |  |
| 7 |  |  |  |  |  |
| 8 |  |  |  |  |  |

---

Point-crawl Dungeons is © 2026 Markus Broecker and licensed under [CC BY-SA 4.0](../LICENSE), like the rest of Close Quarters.
