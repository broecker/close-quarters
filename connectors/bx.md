# Close Quarters × BX (connector)

This connector is the original home of Close Quarters: B/X-style games (Basic/Expert, Old-School Essentials, Black Sword Hack, White Hack and their cousins). Every example in the [core rules](../rules.md) and the [play aid](../play-aid/play-aid.md) uses it, and the [bestiary](../bestiary.md) is written for it.

Keep your game's character creation, equipment, spells and adventure procedures. Use the core rules for fights, with these numbers. To get one stand-alone BX rulebook, run `python3 build.py bx` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-bx.md](../build/close-quarters-bx.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is 2d6 + a bonus** from an ability score, read against 7. B/X's to-hit tables, damage dice and hit points aren't used: harm and Wounds replace them. B/X's own dice stay for everything else: reactions, surprise, morale, saving throws and treasure.

---

## Characters

The play aid prints these numbers (page 2); here's where they come from.

- **Bonuses:** an ability score's bonus is (score − 10) ÷ 2, rounded down. **Attack:** STR (melee) or DEX (missiles). **Defense:** DEX to dodge, or STR to block or parry; only a block can riposte. **Death:** CON. Any other check: the ability that fits.
- **Level bonus** on attacks and defenses: {{level-steps}}.
- **Armour:** {{armour-values}}; in AC terms, (9 − AC) ÷ 2, rounded up.
- **Weapons:** dagger, club, hand axe, sling **light** (1 harm) · sword, mace, spear, bow **standard** (2) · two-handed weapons **heavy** (3).
- **Max Footing:** 3 at levels 1–3, 4 at 4–6, 5 at 7–9, 6 from 10; {{footing-mods}}; +1 for a solo hero. **Start** at your max, {{start-mods}} (the extra point lasts the first round).
- **Wounds:** fighters and clerics 3, thieves and magic-users 2; {{wounds-mods}}.

---

## Abilities

- **Thief, backstab:** {{backstab}}.
- **Magic-user, spells:** casting is an action on any act. Cast early (Act 2) and nothing can stop it; a Wound earlier in the round loses the spell. {{spell-notes}}

---

## Monsters

- **Threat** = HD ÷ 2, rounded up, ignoring pluses (below 1 HD: 0).
- **Armour** = (9 − AC) ÷ 2, rounded up (or (AAC − 10) ÷ 2).
- **Wounds** = 2 × HD − 1 (at least 1), or 3 × HD − 1 if it's larger than a human. A plus of +2 or more counts as one more HD.
- **Harm** from its biggest attack: d6 or less **1**, d8 to d10 (or 2d4) **2**, 2d6 or more **3**. **+1** if it attacks several times a round **or** is larger than a human (once, and 3 at most). Note its damage type for injuries.
- **Guard:** reckless brutes 0 · trained fighters and skittish creatures 1 · agile, flying or incorporeal creatures 2 · masters 3.
- **Larger than a human:** 1 action die per 3 HD, rounded up, +1 if it makes three or more attacks a round; its heavy hits cause d6 injuries, and it wears down (§7).
- **Morale** is unchanged. **Smart** monsters are the intelligent ones.
- **Leaders:** 2 action dice, +1 Guard (3 at most), +1 Wounds, and Command.

> *Example:* a B/X orc (HD 1, AC 6, d6 weapon, morale 8) becomes **Threat 1, Armour 2, Guard 0, Wounds 1, Harm 1**. An ogre (HD 4+1, AC 5, club d10, morale 10) becomes **Threat 2, Armour 2, Guard 1, Wounds 11, Harm 3** (d10 is 2, +1 for being larger), 2 action dice.

For action blocks, see the [bestiary](../bestiary.md): 36 ready-made monsters, and how to build your own.

---

## Experience and treasure

Keep B/X's rules. Every **defeated** monster (§9: taken out, routed by morale, or surrendered) is worth its B/X experience, by the Hit Dice in its B/X stat line (in brackets in the bestiary). Treasure comes from its treasure type, and counts for experience once it's brought home, as usual. A monster that left the fight on its own hasn't been defeated.

---

## Between fights

Footing refills after every fight. A full day of rest heals 1 Wound. Healing magic heals 1 Wound for every 2 hit points it would restore, rounded up: a *cure light wounds* or a *potion of healing* heals 2.

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the B/X rulebook and play aid.

- **title:** Close Quarters for B/X
- **intro:** These rules replace combat in B/X D&D and its descendants (Old-School Essentials, Black Sword Hack, White Hack). Keep your game's character creation, equipment, spells and adventure procedures, and fight with these rules. The [bestiary](../bestiary.md) has 36 ready-made monsters with action blocks.
- **attack-bonus:** your **STR** bonus (melee) or **DEX** bonus (missiles)
- **defense-bonus:** your **DEX** bonus to dodge, or **STR** bonus to block
- **death-bonus:** your **CON** bonus
- **retreat-bonus:** your DEX bonus
- **casting:** B/X has **no casting roll**: a memorised spell simply works. Targets still make their B/X saving throws. If your game adds a casting roll, make it with the bonus of the ability it names, usually INT
- **bestiary-title:** Close Quarters for B/X — Bestiary
- **examples:** keep

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **armour-values:** leather 1, chain 2, plate 3, a shield +1
- **level-steps:** +1 per 4 levels above 1st for fighters, per 5 for clerics and thieves, per 6 for magic-users
- **footing-mods:** +1 in leather or no armour, −1 in plate
- **start-mods:** −1 if your DEX is 8 or less, +1 if it's 13 or more
- **wounds-mods:** +1 for CON 13 or more, −1 for CON 8 or less (at least 1), and +1 at levels 4, 7 and 10
- **spell-notes:** *Sleep* puts 2d8 HD of creatures to sleep, lowest HD first. *Magic Missile* deals 2 harm per missile, with 1 more missile every 5 levels; missiles always hit.
- **backstab:** against an enemy you're flanking, or one that's unaware of you, deal **double harm**

**For the play aid:**

- **aid-game:** Close Quarters for B/X
- **aid-bonuses:** | Score | 3 | 4–5 | 6–7 | 8–9 | 10–11 | 12–13 | 14–15 | 16–17 | 18 |
  |---|---|---|---|---|---|---|---|---|---|
  | **Bonus** | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 |

  **Armour:** {{armour-values}}. **Level bonus:** {{level-steps}}.
- **aid-footing:** | Level | 1–3 | 4–6 | 7–9 | 10+ |
  |---|---|---|---|---|
  | **Max Footing** | 3 | 4 | 5 | 6 |

  {{footing-mods}} · +1 solo hero · **start:** {{start-mods}} · surprised: 0
- **aid-wounds:** | Class | Fighter | Cleric | Thief | Magic-user |
  |---|---|---|---|---|
  | **Wounds** | 3 | 3 | 2 | 2 |

  {{wounds-mods}}.
- **aid-abilities-title:** Spells, backstab and surprise
- **aid-abilities:** | | |
  |---|---|
  | Thief | **Backstab:** {{backstab}} |
  | Magic-user | Casting is an action, with no roll; **lost if you take a Wound earlier in the round**. {{spell-notes}} |

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
