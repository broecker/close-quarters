# Close Quarters × BX (connector)

This connector is the original home of Close Quarters: B/X-style games (Basic/Expert, Old-School Essentials, Black Sword Hack, White Hack and their cousins). Every example in the [core rules](../rules.md) uses it, and the [bestiary](../bestiary.md) is written for it.

Keep your game's character creation, equipment, spells and adventure procedures. Use the core rules for fights, with these numbers. To get one stand-alone BX rulebook, run `python3 build.py bx` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-bx.md](../build/close-quarters-bx.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is a d20 roll-under** against a target number, as in the core rules. BX's to-hit tables, damage dice and hit points aren't used: harm and Wounds replace them. BX's own dice stay for everything else: reactions, surprise, morale, saving throws called for by spells and monsters, and treasure.

---

## Characters

| Number | BX |
|---|---|
| **Attack TN** | **STR** for melee, **DEX** for missile attacks. |
| **Defense TN** | **DEX** to dodge, or **STR** to block or parry, whichever is better for the situation. |
| **Death TN** | **CON**. |
| **Other checks** | The ability score that fits. |
| **Armour** | **9 − AC** from descending AC (or AAC − 10). Leather 2, chain 4, plate 6, a shield +1. |
| **Weapon** | Dagger, club, hand axe, sling: **light** (1 harm). Sword, mace, spear, bow: **standard** (2). Two-handed weapons: **heavy** (3). |

**Level bonus** (added to attack and defense TNs, outside the ±6 limit):
- **Fighters:** +1 per 2 levels above 1st (+1 at level 3, +2 at 5, +3 at 7).
- **Clerics and thieves:** +1 per 3 levels above 1st.
- **Magic-users:** +1 per 4 levels above 1st.

**Maximum Footing:**

| Level | 1–3 | 4–6 | 7–9 | 10+ |
|---|---|---|---|---|
| **Max Footing** | 3 | 4 | 5 | 6 |

Then **+1 in light armour or none** and **−1 in plate** (plus the core +1 for a solo hero).

> *Optional, by class:* fighters reach each tier one level earlier. Magic-users reach each tier one level later.

**Starting Footing:** your maximum, **−1 if DEX is 8 or less**, **+1 if DEX is 13 or more** (the extra point lasts only for the first round).

**Wounds:**

| Class | Fighter | Cleric | Thief | Magic-user |
|---|---|---|---|---|
| **Wounds** | 3 | 3 | 2 | 2 |

**+1 for CON 13+**, **−1 for CON 8 or less** (minimum 1), and **+1 at levels 4, 7 and 10.**

---

## Abilities

These were modelled in the simulator:
- **Thief, backstab:** against an enemy you're flanking, or one that's unaware of you, deal **double harm**.
- **Magic-user, spells:** casting is an action on any act. Cast early (Act 2) and nothing can stop it; if you lose a Wound earlier in the round, the spell is lost. *Sleep* puts 2d8 HD of creatures to sleep, lowest HD first. *Magic Missile* deals 2 harm per missile, with 1 more missile every 5 levels; missiles always hit.

---

## Monsters

| BX stat | Becomes | Conversion |
|---|---|---|
| **HD** | **Threat**: snags on a PC's defense roll | **Threat = HD.** Ignore pluses. Below 1 HD (½, 1−1) counts as 0. |
| **HD** | **Wounds** | **2 × HD − 1** (minimum 1). A plus of +2 or more counts as one more HD (a wolf's 2+2 counts as 3). Leaders get +1. |
| **AC** | **Armour**: snags on a PC's attack roll | **Armour = 9 − AC** (or AAC − 10). AC 7 = 2, AC 6 = 3, AC 5 = 4, AC 3 = 6. |
| **Damage** | **Harm** + damage type | Take the monster's biggest attack: an average of 3.5 or less (d6 and below) is **Harm 1**, 4–6 (d8, d10, 2d4) is **Harm 2**, 7 or more (2d6, 2d8) is **Harm 3**. Add **+1** if it makes several attacks a round **or** is larger than a human (only once, and Harm 3 at most). Tag it bludgeoning, slashing or piercing for injuries. |
| — | **Guard** (0–3): a pool that soaks harm before Wounds | Reckless brutes 0 · trained fighters and skittish creatures 1 · agile, flying or incorporeal creatures 2 · masters 3. Leaders get +1. |
| **Size** | **Larger** | Larger than a human: its heavy attacks cause d6 injuries, and it gets **1 action die per 3 HD**, rounded up (an ogre has 2). |
| **Morale** | Morale | Unchanged. Rolled in the Retreat phase. **Never** (undead, constructs) means it never checks. |
| **Intelligence** | Smart or not | **Smart** enemies roll 2d6 for their act in solo play and pick the one that fits best. Beasts and mindless monsters roll 1d6. |

**Leaders:** 2 action dice, +1 Guard, +1 Wound and the **Command** ability (core rules, §8).

> *Example:* a BX orc has HD 1, AC 6, a d6 weapon and morale 8. That becomes **Threat 1, Armour 3, Guard 0, Wounds 1, Harm 1** (slashing), morale 8. An ogre (HD 4+1, AC 5, club d10, morale 10) becomes **Threat 4, Armour 4, Guard 1, Wounds 7, Harm 3** (d10 is Harm 2, +1 for being larger), 2 action dice, larger, morale 10.

For action blocks, see the [bestiary](../bestiary.md): it explains how to build one and has 12 ready-made monsters.

---

## Between fights

Footing refills after every fight. Wounds stay lost until they're healed:
- **Rest:** a full day of rest heals 1 Wound.
- **Healing magic:** a *cure light wounds* spell or a *potion of healing* heals 2 Wounds. In general, 2 BX hit points of healing heal 1 Wound (round up).

---

## Simulation notes

All the numbers in the design notes and in the [bestiary](../bestiary.md#simulation-notes) use these conversions (`--v04b --overflow` in the simulator).

**A smart solo fighter at each level** (sword, chain + shield; 1,000 fights per cell; win rate, then average rounds; run before Cut through, which shifts these by 1–2 points):

| Level | 2 wolves | 3 orcs + captain | 1 ogre | 2 ogres |
|---|---|---|---|---|
| 1 | 96%, 4.3 | 81%, 3.4 | 83%, 4.1 | 42%, 4.8 |
| 4 | 100%, 3.8 | 95%, 3.0 | 93%, 3.7 | 63%, 5.2 |
| 7 | 100%, 3.0 | 99%, 2.6 | 99%, 3.1 | 93%, 5.2 |

Healing between fights isn't simulated: every simulated fight starts fresh.

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the BX rulebook.

- **title:** Close Quarters for B/X
- **intro:** These rules replace combat in B/X D&D and its descendants (Old-School Essentials, Black Sword Hack, White Hack). Keep your game's character creation, equipment, spells and adventure procedures, and fight with these rules. The [bestiary](../bestiary.md) has 12 ready-made monsters with action blocks.
- **base-tn:** Your base TN is usually one of your ability scores (§0)
- **armour-threat:** **Armour** is 9 − AC (leather 2, chain 4, plate 6, a shield +1), and a monster's **Threat** is its HD (§0).
- **level-bonus:** **Level bonus.** Add your class's level bonus (§0) to your attack and defense TNs, on top of edges and snags. It doesn't count toward the ±6 limit.
- **attack-tn:** **STR** for melee or **DEX** for missile attacks
- **defense-tn:** **DEX** to dodge, or **STR** to block or parry
- **max-footing:** is 3 at levels 1–3, 4 at 4–6, 5 at 7–9 and 6 at 10+; +1 in light armour or none, −1 in plate
- **starting-footing:** , −1 if your DEX is 8 or less, +1 if it's 13 or more
- **wounds:** Fighters and clerics have 3, thieves and magic-users 2; +1 for CON 13+, −1 for CON 8 or less (minimum 1), and +1 at levels 4, 7 and 10.
- **death-tn:** **CON**
- **retreat-tn:** DEX
- **examples:** keep

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
