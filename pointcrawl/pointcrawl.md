# Point-crawl Dungeons (v0.63)

**Point-crawl Dungeons** builds a dungeon for solo play one room at a time, as you walk into it, from tables you roll on. You never know how many rooms are left: each room you map in an area makes it likelier to be that area's last. A **danger** die climbs towards each area's end and towards the heart, a **quest** gives you a reason to go in, and finishing the job means **fleeing** against the clock. The fights use [Close Quarters](../rules.md), with monsters from its [bestiary](../bestiary.md).

**The [player aid](player-aid.md) holds the rules.** Every rule and table is on its five pages. This walkthrough explains how they fit together, with an example of play and a tracking sheet at the end. Keep the aid beside you as you read; at the table, it's all you need. The [simulator](simulator/pointcrawl_sim.py) plays the same rules, and the numbers quoted here come from it.

**You need:** a d4, d6, d8, d10 and d12, two more d6 in different colours, pencil, squared paper and the tracking sheet.

---

## 1. Setup

*Player aid, page 1: [Setup](player-aid.md#setup).*

You decide almost nothing in advance. The **size** sets how many **areas** the dungeon has (one to three), not how many rooms: a small dungeon usually runs to about 7 rooms, a medium one 14, a large one 20, but every one is different. The **shape** (linear, branching or looping) picks the column you read on the layout tables. Each area gets a **theme**, which names its rooms, and a **holder**: beasts, or a faction with a name and something it wants. Two factions are at war, wary or allied.

Then roll the **quest** (§7), set a spare d6 aside as the **danger die**, showing 1, and draw room 1: the entrance, at danger 1, with one exit more than the table gives you. Light a torch, and go in.

---

## 2. Exploring

*Player aid, page 1: [Each move](player-aid.md#each-move) to [Danger](player-aid.md#danger).*

Play is a run of **moves**, each in the same order: choose what to do, declare whether you do it carefully, roll up whatever's new, spend the turns, arrive, deal with any monsters, and look around. A move can be going through an exit, walking a known route back, or something done in the room: searching, taking a treasure, disarming a trap, resting or digging.

**Through an unexplored exit,** roll the **connection** (what the way looks like and how many turns it takes) and **where it leads**: a new room, a loop back to a room you've mapped, or a blocked passage. An area that has three or more unexplored exits is **crowded**, and adds 2 to that roll, so branches tend to join up rather than sprawl. Two overrides keep every area open until it's meant to close: in a closed area every exit loops back, and an open area's last unexplored exit always leads somewhere new. A loop joins the nearest room that still has an unexplored exit, which turns two loose ends into a circuit; one time in six it's a one-way drop.

**The closing roll** is the heart of the generator. Every new room is rolled with two dice at once: the **closing die** and the **room die**. Add the closing die to the number of rooms mapped in the area: on **11 or more**, the area closes, and this is its last room. An area can't close before its fifth room, and grows likelier to end with every room. The last room of an area gets the **way on** to the next one; the last room of the deepest area is **the heart**, behind an iron-bound locked door.

The same die finds **the key**: a natural 1, from area 2 on, puts it in this room. The heart waits for the key, so if the deepest area would close first, the key turns up instead and the area stays open.

**Danger** comes from the closing roll too: the roll plus the area's modifier, kept to 1–5 (the heart is 6). So danger rises as an area nears its end, drops where the next area begins, and starts higher in deeper areas. It decides what a room is likely to hold (§5), how big its treasure is, and how often monsters wander. Write it in the room's circle; the danger die always shows the room you're in.

**Special rooms** skip the contents roll: the entrance, a faction's **guard post** (its area's first room), its **lair** (the room that closes its area), and the heart. The **map key** on the aid says how to draw each room and connection; distances don't matter, only what connects to what.

---

## 3. Layout

*Player aid, page 2: [Exits](player-aid.md#exits) to [Searching and secret exits](player-aid.md#searching-and-secret-exits).*

The shape works through two tables. **Exits** says how many new ways out a room has: linear dungeons have long corridors and dead ends, looping ones rarely dead-end and often join up. **Where it leads** says whether an exit opens a new room, loops back, or is blocked. Connections take a turn, or two for crawlways, long corridors and flooded passages; a chute drops you one way, and climbing back up takes three turns. Once you've mapped ten rooms, a dead end deep in the dungeon may hold a **second way out**.

**Secret exits.** Any room may hide one, found by searching (a turn each try, on any visit). The odds are low, unless you're **stuck**: with no unexplored exit to reach and no heart found yet, a search almost always finds one. A dead end or a one-way drop can delay you, but not strand you. A secret exit may be trapped, and a new room behind one always holds a treasure.

---

## 4. Traps, time and light

*Player aid, page 2: [Traps](player-aid.md#traps) and [Time, light and doors](player-aid.md#time-light-and-doors).*

Traps hide in three places: in a room (it goes off as you arrive), on a treasure (as you take it), and on a secret exit (as you open it). Before any of them goes off, you get one **clue roll**: on 1–2 you spot the clue and stop short. You can then disarm it, get past it, or leave it alone.

**Going carefully** is the choice you make before each move. A careful move takes twice the turns, and so burns twice the torch and brings twice the wandering checks; in return you spot traps on 1–4, and when a wandering check hits, you hear them first and slip away on 1–2. Moving carefully everywhere is slow and costly, so save it for where danger is high.

**Time** is counted in turns: one per connection, search, door or disarm. **A torch** lasts six turns, and you start with six. **Wandering monsters** come on a check every second turn, on a 1 (on 1–2 at danger 5 or more, or when you make noise). Doors can be stuck or locked, and forcing them is noisy; a thief picks locks quietly. Walking back along known routes costs the same turns and checks, so count the legs instead of playing each one.

---

## 5. Rooms

*Player aid, pages 3–4: [Rooms](player-aid.md#rooms) and [Features](player-aid.md#features-d12).*

A new room gets a **name** (d12) and a **feature** (d8) from its area's theme, so a crypt fills with ossuaries and cracked sarcophagi, and a mine with collapsed shafts and dropped picks. Then its **contents**: the room die plus its danger (+1 in a crypt or temple). Low totals are safe rooms where you can rest, the middle brings features, treasure and traps, and high totals bring monsters, with treasure and traps. In simulated dungeons, a third of danger 1 rooms are safe and only 1 in 20 holds monsters; at danger 5, more than half do.

**Features** (d12) are things to interact with: shrines, pools, murals, prisoners, a whispering skull. Most are gambles; some help you find the key or the lair. **Treasure** comes from your game's minor or major table, by danger.

---

## 6. Monsters

*Player aid, page 4: [Group sizes](player-aid.md#group-sizes) to [Factions](player-aid.md#factions-d4).*

Monsters come from the Close Quarters bestiary, and their numbers from its **budgets**: the biggest group of each monster that a solo fighter beats four times in five at that level (halve it for a thief or magic-user). A **room group**, a guard post and a lair's troops are sized from the budget; a wandering **patrol** is smaller. An owlbear is over budget at every level: a deadly guardian.

Areas no faction holds have **beasts**, rolled by your level, and a heart with no faction holds a **boss**. A **faction** has a leader, members, signs you find before you meet them, a name and a want. Goblins, bandits and orcs can be talked to: roll **reaction** when you meet them. The undead and beasts always attack. Factions take **captives**: one that beats you takes you to its lair, under the bestiary's taken-alive rule, instead of killing you.

---

## 7. The quest and the flight

*Player aid, page 5: [Quest and flight](player-aid.md#quest-and-flight).*

**The quest** gives you a patron and their offer, a goal inside, and the stakes outside. The stakes change nothing in play: they're what the world looks like when you come back, read from whichever side came true. Rescue, race and ritual goals come with a **quest clock**: mark a box each time you light a new torch. Once half the boxes are marked the dungeon stirs, and wandering checks hit on 1–2; when the last is marked, the goal fails and you must flee. A delver who heads straight for the heart, never searching or resting, beats the clock about four times in five (73–92%, by size and shape); every detour eats into that.

**Leaving** means walking out by the entrance or a second way out. You succeed when the goal is done and you're out.

**The flight.** Killing the heart's guardian, whatever your goal, or letting a quest clock fill, sets the dungeon against you. Count your **escape clock** from the shortest known way out, and run: no careful moves, passages that may have fallen in, pursuit on every turn, and harm for every turn past the clock. In simulated flights from the heart, delvers get out in time about four times in five (71–88%), whatever the dungeon's size or shape. A second way out found earlier can be the difference.

---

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
