# Connectors: using Close Quarters with other games

The core rules (the [play aid](../play-aid/play-aid.md), and the [rulebook](../rules.md) that walks through it) only know about bonuses, Armour, Threat, Guard, Footing, Wounds and harm. A **connector** is a short document that turns one game's characters and monsters into those numbers, so you can keep playing that game (its character creation, dungeons, tables and spells) and fight with Close Quarters.

| Connector | Game | Status |
|---|---|---|
| [bx.md](bx.md) | B/X D&D and its descendants (OSE, Black Sword Hack, White Hack) | The reference connector: the examples in the core rules and the play aid use its numbers (the other connectors rewrite them for their games) |
| [four-against-darkness.md](four-against-darkness.md) | *Four Against Darkness* (party of four, d6) | Draft, simulated against plain 4AD |
| [kal-arath.md](kal-arath.md) | *Kal-Arath* (solo sword and sorcery, 2d6) | Draft, simulated against plain Kal-Arath |
| [shadowdark.md](shadowdark.md) | *Shadowdark RPG* (B/X's cousin, d20, ascending AC) | Draft, based on the B/X connector; not yet simulated |

---

## Rulebooks

Each connector, combined with the core rules and the [bestiary](../bestiary.md), builds into a stand-alone rulebook, bestiary and play aid for its game: run `python3 build.py` from the top folder, and read the results in [build/](../build/). [BUILD.md](../BUILD.md) explains the standard sections and the Fills list a connector needs for that.

---

## What a connector must supply

Every connector answers the same questions ([core rules, §1](../rules.md#1-characters-and-monsters)):

**For each PC:** attack bonus (melee and ranged), defense bonus, death bonus, Armour, max Footing (and any starting adjustment), Wounds, weapon class (light, standard, heavy), and a level bonus if the game has one.

**For each monster:** Threat, Armour, Guard, Wounds, Harm, action dice, size, morale, smart or not, and an action block.

**And a few rules of the road:** which of the host game's dice still get rolled, how its spells, healing and special abilities fit the round, and what happens when a PC has taken all their Wounds.

---

## How to write one

**1. Keep the host game; replace only the fight.** Everything outside combat (exploration, reactions, saves called for by monsters, treasure, levelling) keeps the host's own dice. Say so at the top of the connector, in a "Which dice?" box: in a fight, every attack, defense and death roll is the Close Quarters 2d6 + bonus.

**2. Set the bonuses.** Pick a base bonus so that a typical starting character succeeds at their best roll about 70% of the time before edges and snags (+1 is 72%). Then translate the host's modifiers:

| Host dice | One point in the host is worth | Example |
|---|---|---|
| d20 ability scores (BX) | (score − 10) ÷ 2 | STR 14 is +2 |
| 2d6 + stat, 8+ (Kal-Arath) | 1 for 1, with the bonus one lower | A +2 stat is +1: the same odds as Kal-Arath's own roll |
| d6 + bonus (4AD) | 1 edge for one-off bonuses; level bonuses at half value, so high levels stay in danger | Base +1, + half the class bonus |
| d100 | 1 per 10 points above or below 50 | A stat of 60 is +1 |

Armour and Threat are on the same scale: each point is a snag, and 3 points is a big swing (from 58% to 92% or 17%). Most monsters have 0–3 of each.

**3. Convert life to Wounds.** Close Quarters hits deal 1–4 harm, and Footing soaks the first few. When the host's damage per hit is roughly twice Close Quarters harm (d6-based games), **PC Wounds = half the host's HP or life, rounded up**. Monster Wounds should take about as many hits to drop as in the host game: count hits-to-kill there and multiply by the 2–3 harm a typical Close Quarters hit deals.

**4. Footing.** Start at 3 and grow by 1 every third of the host's level range. If the host's armour **soaks damage** (Kal-Arath), add it to Footing; if it **makes you harder to hit** (BX), it's Armour.

**5. Monster action dice.** A Close Quarters monster spends some of its dice on positioning and tricks, and loses heavy attacks to disruption, so one die is fewer attacks than one attack in most games. In games where each attack forces a roll, give **attacks per round + 1** dice, and one more for big monsters. (BX keeps 1 die per monster, +1 per 3 HD for big ones: the core was tuned around it.)

**6. Harm.** 1 for ordinary attacks, 2 for dangerous ones, 3 for brutes and big monsters. Never more than 3 on a stat line; the core caps a single hit at 4.

**7. Specials, morale and checks.** Keep them as written. A check the host would roll ("8+ on 2d6", "save versus level 4") becomes a Close Quarters roll with the matching bonus, or stays on the host's dice if it's outside combat. Keep the host's morale procedure if it has one.

**8. The bestiary.** The ready-made monsters are written for one BX hero. Say how they fit the host game in a "Using the bestiary" section: what "rolls STR" becomes, how morale works, and whether they need scaling. A party needs bigger groups, and its lone monsters need more Wounds and dice (the 4AD connector gives them 4 × Wounds and +2 dice); a host whose heroes are frailer than BX's (Kal-Arath) can use them as written and say how deadly they are. Back it up with budgets from the simulator (`--budget --bestiary-host`).

**9. Action blocks.** Use the closest monster in the [bestiary](../bestiary.md), or the four templates (vermin, minion, monster, brute) in the [Four Against Darkness connector](four-against-darkness.md#action-blocks).

**Keep the book short.** The play aid prints every number a player needs, so the connector's Characters and Monsters sections only say where those numbers come from: a short list, not a second copy of the tables. A game's rulebook should stay at about six pages.

**One number, one place.** When the same number or table appears in more than one place (the Characters section, a rulebook fill, the play aid), write it once as a fill and use `{{name}}` everywhere else; see [BUILD.md](../BUILD.md#what-a-connector-provides).

**10. Calibrate with the simulator.** Add two things to [`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py): a function that plays a fight under the host's own combat rules (a plain baseline), and a function that converts the same encounter with your connector. Then compare win rates, deaths and rounds for a handful of typical encounters at low level. The 4AD (`--fad`) and Kal-Arath (`--kal`) studies are worked examples: `fad_convert` and `kal_convert` hold every conversion number in one place, so tuning means editing a few lines and re-running the study.

**What "good" looks like:**
- Win rates within about **10 points** of the host game at low level, and the **same ordering** of threats.
- Fights of **3–5 rounds** for real threats (minions and vermin can be quicker).
- Write down where it differs and why, in the game's section of [simulation-notes.md](../simulation-notes.md), and what isn't simulated.

---

## The three connectors side by side

| | BX | Four Against Darkness | Kal-Arath |
|---|---|---|---|
| **PC attack bonus** | STR or DEX: (score − 10) ÷ 2 | +1, + half the class bonus | STR or AGI − 1 |
| **PC defense bonus** | DEX (dodge) or STR (block), + Armour as edges | +1, + half the class bonus, + Armour as edges (always a block) | AGI − 1 (dodge) or STR − 2 (block) |
| **PC Armour** | Leather 1, chain 2, plate 3, shield +1 | Light 1, heavy 2, shield +1 | 0 (armour adds to Footing) |
| **PC Wounds** | 2–3 by class, ±CON | Half of life | Half of HP |
| **PC max Footing** | 3–6 by level, ±armour | 3–5 by level, +1 light armour | 3–5 by level, + armour value |
| **Monster Threat** | HD ÷ 2, rounded up | (L − 3) ÷ 2 (minor) or L ÷ 2 (major), rounded up | HP dice ÷ 2, rounded down |
| **Monster Armour** | (9 − AC) ÷ 2, rounded up | L ÷ 2, rounded up | Armour ÷ 2, rounded down |
| **Monster Wounds** | 2 × HD − 1 (3 × HD − 1 if larger) | 1 (minor) or 4 × life (major) | 3 × HP dice − 1 + armour |
| **Monster action dice** | 1; if big, 1 per 3 HD, +1 for 3+ attacks | 1 per squad (minor); attacks + 1, +1 if big (major) | Attacks + 1, +1 for 4+ HP dice |
| **Tuned for** | One hero, 3–5 rounds | A party of four, matching plain 4AD | One hero, matching plain Kal-Arath |

---

## Next candidates

- **D100 Dungeon** (Martin Knight): a d100 roll-under game where you attack against STR or DEX, monsters have an attack value, a defence that subtracts from damage, and HP, and hits land on body locations. A connector would turn each 10 points of a stat above or below 50 into ±1, treat defence like Kal-Arath armour (Guard, plus Armour), and turn the hit-location table into the injury roll.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
