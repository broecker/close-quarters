# Connectors: using Close Quarters with other games

The [core rules](../rules.md) only know about target numbers, Armour, Threat, Guard, Footing, Wounds and harm. A **connector** is a short document that turns one game's characters and monsters into those numbers, so you can keep playing that game (its character creation, dungeons, tables and spells) and fight with Close Quarters.

| Connector | Game | Status |
|---|---|---|
| [bx.md](bx.md) | B/X D&D and its descendants (OSE, Black Sword Hack, White Hack) | The reference connector: every example in the core rules uses it |
| [four-against-darkness.md](four-against-darkness.md) | *Four Against Darkness* (party of four, d6) | Draft, simulated against plain 4AD |
| [kal-arath.md](kal-arath.md) | *Kal-Arath* (solo sword and sorcery, 2d6) | Draft, simulated against plain Kal-Arath |

---

## Rulebooks

Each connector, combined with the core rules, builds into one stand-alone rulebook for its game: run `python3 build.py` from the top folder, and read the result in [build/](../build/). [BUILD.md](../BUILD.md) explains the standard sections and the Fills list a connector needs for that.

---

## What a connector must supply

Every connector answers the same questions ([core rules, §0](../rules.md#0-what-your-connector-supplies)):

**For each PC:** attack TN (melee and ranged), defense TN, death TN, Armour, max Footing (and any starting adjustment), Wounds, weapon class (light, standard, heavy), and a level bonus if the game has one.

**For each monster:** Threat, Armour, Guard, Wounds, Harm, action dice, size, morale, smart or not, and an action block.

**And a few rules of the road:** which of the host game's dice still get rolled, how its spells, healing and special abilities fit the round, and what happens at 0 Wounds.

---

## How to write one

**1. Keep the host game; replace only the fight.** Everything outside combat (exploration, reactions, saves called for by monsters, treasure, levelling) keeps the host's own dice. Say so at the top of the connector, in a "Which dice?" box: in a fight, every attack, defense and death roll is a d20 roll-under.

**2. Set the target numbers.** Pick a base TN so that a typical starting character succeeds at their best roll about 60–70% of the time before edges and snags (TN 12–14). Then translate the host's modifiers:

| Host dice | One point in the host is worth | Example |
|---|---|---|
| d20 (BX) | 1 on the TN | Ability scores are TNs directly |
| 2d6 + stat (Kal-Arath) | 2 on the TN | TN = 10 + 2 × stat |
| d6 + bonus (4AD) | 2 edges for one-off bonuses; level bonuses 1 for 1, so high levels don't break the d20 | Base TN 12, + level |
| d100 | 1 on the TN per 5 points | A stat of 50 is TN 10 |

**3. Convert life to Wounds.** Close Quarters hits deal 1–4 harm, and Footing soaks the first few. When the host's damage per hit is roughly twice Close Quarters harm (d6-based games), **PC Wounds = half the host's HP or life, rounded up**. Monster Wounds should take about as many hits to drop as in the host game: count hits-to-kill there and multiply by the 2–3 harm a typical Close Quarters hit deals.

**4. Footing.** Start at 3 and grow by 1 every third of the host's level range. If the host's armour **soaks damage** (Kal-Arath), add it to Footing; if it **makes you harder to hit** (BX), it's Armour.

**5. Monster action dice.** A Close Quarters monster spends some of its dice on positioning and tricks, and loses heavy attacks to disruption, so one die is fewer attacks than one attack in most games. In games where each attack forces a roll, give **attacks per round + 1** dice, and one more for big monsters. (BX keeps 1 die per monster, +1 per 3 HD for big ones: the core was tuned around it.)

**6. Harm.** 1 for ordinary attacks, 2 for dangerous ones, 3 for brutes and big monsters. Never more than 3 on a stat line; the core caps a single hit at 4.

**7. Specials, morale and checks.** Keep them as written. A check the host would roll ("8+ on 2d6", "save versus level 4") becomes a d20 roll under the matching TN, or stays on the host's dice if it's outside combat. Keep the host's morale procedure if it has one.

**8. Action blocks.** Use the closest monster in the [bestiary](../bestiary.md), or the four templates (vermin, minion, monster, brute) in the [Four Against Darkness connector](four-against-darkness.md#action-blocks).

**9. Calibrate with the simulator.** Add two things to [`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py): a function that plays a fight under the host's own combat rules (a plain baseline), and a function that converts the same encounter with your connector. Then compare win rates, deaths and rounds for a handful of typical encounters at low level. The 4AD (`--fad`) and Kal-Arath (`--kal`) studies are worked examples: each has knobs for every conversion number, so you can tune without editing code.

**What "good" looks like:**
- Win rates within about **10 points** of the host game at low level, and the **same ordering** of threats.
- Fights of **3–5 rounds** for real threats (minions and vermin can be quicker).
- Write down where it differs and why, in the connector's simulation notes, and what isn't simulated.

---

## The three connectors side by side

| | BX | Four Against Darkness | Kal-Arath |
|---|---|---|---|
| **PC attack TN** | STR or DEX | 12 + class bonus | 10 + 2 × STR or AGI |
| **PC defense TN** | DEX or STR, + Armour | 12 + class bonus, + Armour | 10 + 2 × AGI |
| **PC Wounds** | 2–3 by class, ±CON | Half of life | Half of HP |
| **PC max Footing** | 3–6 by level, ±armour | 3–5 by level, +1 light armour | 3–5 by level, + armour value |
| **Monster Threat** | HD | L − 3 (minor) or L (major) | HP dice |
| **Monster Armour** | 9 − AC | L | 2 × armour |
| **Monster Wounds** | 2 × HD − 1 | 1 (minor) or 4 × life (major) | 3 × HP dice − 1 + armour |
| **Monster action dice** | 1, +1 per 3 HD if big | 1 per squad (minor); attacks + 1, +1 if big (major) | Attacks + 1, +1 for 4+ HP dice |
| **Tuned for** | One hero, 3–5 rounds | A party of four, matching plain 4AD | One hero, matching plain Kal-Arath |

---

## Next candidates

- **D100 Dungeon** (Martin Knight): a d100 roll-under game where you attack against STR or DEX, monsters have an attack value, a defence that subtracts from damage, and HP, and hits land on body locations. A connector would divide the stats by 5 for TNs, treat defence like Kal-Arath armour (Guard, plus Armour), and turn the hit-location table into the injury roll.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
