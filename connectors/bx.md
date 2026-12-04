# Close Quarters × BX (connector)

This connector is the original home of Close Quarters: B/X-style games (Basic/Expert, Old-School Essentials, Black Sword Hack, White Hack and their cousins). Every example in the [core rules](../rules.md) uses it, and the [bestiary](../bestiary.md) is written for it.

Keep your game's character creation, equipment, spells and adventure procedures. Use the core rules for fights, with these numbers.

---

## Characters

| Core input | BX |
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

### Class abilities (proposed)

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

## Simulation notes

The level-spread numbers in the [core rules](../rules.md#simulation-notes-v04) and the monster tables in the [bestiary](../bestiary.md#simulation-notes) all use this connector (`--v04b --overflow` in the simulator). A smart level 1 fighter beats 2 wolves 96% of the time, 3 orcs and a captain 81–85%, and an ogre 83%, in 3–5 rounds.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
