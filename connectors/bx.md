# Close Quarters × BX (connector)

This connector is the original home of Close Quarters: B/X-style games (Basic/Expert, Old-School Essentials, Black Sword Hack, White Hack and their cousins). Every example in the [core rules](../rules.md) uses it, and the [bestiary](../bestiary.md) is written for it.

Keep your game's character creation, equipment, spells and adventure procedures. Use the core rules for fights, with these numbers. To get one stand-alone BX rulebook, run `python3 build.py bx` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-bx.md](../build/close-quarters-bx.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is 2d6 + a bonus**, read against 7, as in the core rules. The bonus comes from an ability score, the same way BX's own modifiers do. BX's to-hit tables, damage dice and hit points aren't used: harm and Wounds replace them. BX's own dice stay for everything else: reactions, surprise, morale, saving throws called for by spells and monsters, and treasure.

How these numbers were tuned, and how fights come out with them: [simulation notes](../simulation-notes.md#bx-connector).

---

## Characters

| Number | BX |
|---|---|
| **Attack bonus** | Your **STR** bonus for melee, your **DEX** bonus for missile attacks. |
| **Defense bonus** | Your **DEX** bonus to dodge, or your **STR** bonus to block or parry, whichever is better for the situation. |
| **Death bonus** | Your **CON** bonus. |
| **Other checks** | The bonus of the ability score that fits. |
| **Armour** | Worn armour: {{armour-values}}. In AC terms: (9 − AC) ÷ 2, rounded up. |
| **Weapon** | Dagger, club, hand axe, sling: **light** (1 harm). Sword, mace, spear, bow: **standard** (2). Two-handed weapons: **heavy** (3). |

**Ability bonus** = (score − 10) ÷ 2, rounded down:

{{ability-table}}

**Level bonus** (added to attack and defense rolls, outside the ±3 limit): {{level-steps}}. A fighter has +1 at level 5 and +2 at level 9.

**Maximum Footing:**

{{footing-table}}

Then {{footing-mods}} (plus the core +1 for a solo hero).

> *Optional, by class:* fighters reach each tier one level earlier. Magic-users reach each tier one level later.

**Starting Footing:** your maximum, {{start-mods}} (the extra point lasts only for the first round).

**Wounds:**

{{wounds-table}}

Then {{wounds-mods}}.

---

## Abilities

These were modelled in the simulator:
- **Thief, backstab:** {{backstab}}.
- **Magic-user, spells:** casting is an action on any act. Cast early (Act 2) and nothing can stop it; if you lose a Wound earlier in the round, the spell is lost. {{spell-notes}}

---

## Monsters

| BX stat | Becomes | Conversion |
|---|---|---|
| **HD** | **Threat**: snags on a PC's defense roll | **Threat = HD ÷ 2, rounded up.** Ignore pluses. Below 1 HD (½, 1−1) counts as 0. HD 1–2 is Threat 1, 3–4 is 2, 5–6 is 3. |
| **HD** | **Wounds** | **2 × HD − 1** (minimum 1), or **3 × HD − 1** for a monster larger than a human. A plus of +2 or more counts as one more HD (a wolf's 2+2 counts as 3). Leaders get +1. |
| **AC** | **Armour**: snags on a PC's attack roll | **Armour = (9 − AC) ÷ 2, rounded up** (or (AAC − 10) ÷ 2). AC 9 = 0, AC 8–7 = 1, AC 6–5 = 2, AC 4–3 = 3, AC 2–1 = 4. |
| **Damage** | **Harm** + damage type | Take the monster's biggest attack: an average of 3.5 or less (d6 and below) is **Harm 1**, 4–6 (d8, d10, 2d4) is **Harm 2**, 7 or more (2d6, 2d8) is **Harm 3**. Add **+1** if it makes several attacks a round **or** is larger than a human (only once, and Harm 3 at most). Tag it bludgeoning, slashing or piercing for injuries. |
| — | **Guard** (0–3): a pool that soaks harm before Wounds | Reckless brutes 0 · trained fighters and skittish creatures 1 · agile, flying or incorporeal creatures 2 · masters 3. Leaders get +1. |
| **Size** | **Larger** | Larger than a human: its heavy attacks cause d6 injuries, it has 3 × HD − 1 Wounds, and it gets **1 action die per 3 HD**, rounded up (an ogre has 2), **+1 if it makes three or more attacks a round** (a bear's claw, claw and bite: 3 dice). |
| **Morale** | Morale | Unchanged. Rolled in the Retreat phase. **Never** (undead, constructs) means it never checks. |
| **Intelligence** | Smart or not | **Smart** enemies roll 2d6 for their act in solo play and pick the one that fits best. Beasts and mindless monsters roll 1d6. |

**Leaders:** 2 action dice, +1 Guard, +1 Wound and the **Command** ability (core rules, §8).

> *Example:* a BX orc has HD 1, AC 6, a d6 weapon and morale 8. That becomes **Threat 1, Armour 2, Guard 0, Wounds 1, Harm 1** (slashing), morale 8. An ogre (HD 4+1, AC 5, club d10, morale 10) becomes **Threat 2, Armour 2, Guard 1, Wounds 11, Harm 3** (3 × 4 − 1 Wounds and +1 Harm for being larger; d10 alone is Harm 2), 2 action dice, larger, morale 10.

For action blocks, see the [bestiary](../bestiary.md): it explains how to build one and has 21 ready-made monsters.

---

## Experience and treasure

Keep B/X's experience rules. Every **defeated** monster (§11: taken out, routed by morale, or surrendered) is worth its B/X experience, by the Hit Dice in its B/X stat line (in brackets in the bestiary), with the usual bonus for special abilities. Treasure comes from the monster's treasure type, and is worth 1 XP per gold piece once it's brought home, as usual. Experience is shared among the PCs as your game shares it.

A monster that left the fight on its own (a guard running for help) hasn't been defeated yet.

---

## Between fights

Footing refills after every fight. Wounds stay lost until they're healed:
- **Rest:** a full day of rest heals 1 Wound.
- **Healing magic:** a *cure light wounds* spell or a *potion of healing* heals 2 Wounds. In general, 2 BX hit points of healing heal 1 Wound (round up).

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the BX rulebook.

- **title:** Close Quarters for B/X
- **intro:** These rules replace combat in B/X D&D and its descendants (Old-School Essentials, Black Sword Hack, White Hack). Keep your game's character creation, equipment, spells and adventure procedures, and fight with these rules. The [bestiary](../bestiary.md) has 21 ready-made monsters with action blocks.
- **base-bonus:** Your bonus usually comes from one of your ability scores (§0)
- **armour-threat:** **Armour** comes from what you wear ({{armour-values}}), and a monster's **Threat** is half its HD, rounded up (§0).
- **level-bonus:** **Level bonus.** Add your class's level bonus (§0) to your attack and defense rolls, on top of edges and snags. It doesn't count toward the ±3 limit.
- **attack-bonus:** your **STR** bonus for melee or your **DEX** bonus for missile attacks
- **defense-bonus:** your **DEX** bonus to dodge, or your **STR** bonus to block or parry
- **max-footing:** comes from your level (§0); {{footing-mods}}
- **starting-footing:** , {{start-mods}}
- **wounds:** Your class gives you 2 or 3 (§0); {{wounds-mods}}.
- **death-bonus:** **CON** bonus
- **retreat-bonus:** your DEX bonus
- **casting:** B/X has **no casting roll**: a memorized spell simply works, and INT doesn't affect it. Targets still make their B/X saving throws where the spell allows one. If your game adds a casting roll (some B/X descendants do), make it as a Close Quarters roll with the bonus of the ability it names, usually INT
- **bestiary-title:** Close Quarters for B/X — Bestiary
- **examples:** keep

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **armour-values:** leather 1, chain 2, plate 3, a shield +1
- **ability-table:** | Score | 3 | 4–5 | 6–7 | 8–9 | 10–11 | 12–13 | 14–15 | 16–17 | 18 |
  |---|---|---|---|---|---|---|---|---|---|
  | **Bonus** | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 |
- **level-steps:** +1 per 4 levels above 1st for fighters, per 5 for clerics and thieves, per 6 for magic-users
- **footing-table:** | Level | 1–3 | 4–6 | 7–9 | 10+ |
  |---|---|---|---|---|
  | **Max Footing** | 3 | 4 | 5 | 6 |
- **footing-mods:** +1 in light armour or none, −1 in plate
- **start-mods:** −1 if your DEX is 8 or less, +1 if it's 13 or more
- **wounds-table:** | Class | Fighter | Cleric | Thief | Magic-user |
  |---|---|---|---|---|
  | **Wounds** | 3 | 3 | 2 | 2 |
- **wounds-mods:** +1 for CON 13+, −1 for CON 8 or less (minimum 1), and +1 at levels 4, 7 and 10
- **spell-notes:** *Sleep* puts 2d8 HD of creatures to sleep, lowest HD first. *Magic Missile* deals 2 harm per missile, with 1 more missile every 5 levels; missiles always hit.
- **backstab:** against an enemy you're flanking, or one that's unaware of you, deal **double harm**

**For the play aid:**

- **aid-game:** B/X play aid
- **aid-bonuses:** **Armour:** {{armour-values}}

  {{ability-table}}

  **Level bonus:** {{level-steps}}.
- **aid-footing:** {{footing-table}}

  +1 solo · {{footing-mods}} · **start:** {{start-mods}} · surprised 0
- **aid-wounds:** {{wounds-table}}

  {{wounds-mods}}
- **aid-abilities-title:** Class abilities & surprise
- **aid-abilities:** | Thief | **Backstab:** {{backstab}} |
  | Magic-user | Casting is an action, with no roll; lost if you lose a Wound earlier in the round. {{spell-notes}} |

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
