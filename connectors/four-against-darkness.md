# Close Quarters × Four Against Darkness (connector, draft)

This connector lets you play *Four Against Darkness* (4AD) with Close Quarters combat. Keep everything else from 4AD: dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling. Whenever 4AD says *fight*, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of 4AD for its tables and monster stats. This document only says how to turn them into Close Quarters numbers.

To get one stand-alone 4AD rulebook, run `python3 build.py four-against-darkness` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-four-against-darkness.md](../build/close-quarters-four-against-darkness.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is a Close Quarters d20 roll-under** against a target number (TN), with the usual critical / success / cost / failure results. You never roll 4AD's d6 to hit or to defend. 4AD's d6 stays for everything outside those rolls: generating rooms and encounters, reactions, the number of monsters, saves called for by a monster's special rule, morale, and treasure.

---

## How 4AD combat works (for reference)

- **Monsters have a level (L).** It's the target for every roll against them: you attack with d6 + bonuses and hit on L or more, and you defend with d6 + armour bonuses and avoid the attack if you beat L.
- **Monsters don't roll.** Each attacking monster forces one defense roll; a failed defense costs 1 life.
- **Vermin and minions** come in groups and have 1 life each: one attack can kill several (the total divided by L). **Weird monsters and bosses** have life points, and each hit takes 1.
- **Characters have no attributes.** A character is a class, a level (1–5), life points, equipment and a few class bonuses, most of which add the character's level to certain rolls.
- **Morale:** when a group has lost more than half its number, or a boss more than half its life, roll d6: on 1–3 they flee.
- **4AD's dice:** all of this is d6. Under the connector, combat rolls switch to the d20 (see below).

---

## Characters

| 4AD | Close Quarters |
|---|---|
| No attributes | **Every TN starts at 12**: attacks, defenses, death rolls and any other check. Roll a d20 under it. |
| Class bonus to a roll (usually the character's level) | **Add it to that TN**, point for point. A warrior adds its level to attack TNs; a rogue adds its level to defense TNs; and so on, exactly as 4AD says. This replaces the Close Quarters level bonus. |
| Any other +1 on a 4AD roll (an item, a racial bonus against certain foes) | **+2 edges** on the d20 roll. A +1 on a d6 is worth much more than +1 on a d20. |
| Roll several dice and keep the best, or a reroll | **Advantage** (roll 2d20, pick one), or reroll the d20. |
| Life points | **Wounds = half the character's life, rounded up.** A level 1 warrior with 7 life has 4 Wounds. Recalculate when life goes up. |
| Level 1–2 / 3–4 / 5 | **Max Footing 3 / 4 / 5.** +1 in light armour or none. No solo bonus: you're running a party. |
| Light weapon / hand weapon / two-handed weapon | **Light (1) / standard (2) / heavy (3)** harm. Bows and slings: standard. |
| Light armour / heavy armour / shield | **Armour 2 / 4 / +1.** |

> *Example:* a level 1 4AD warrior with light armour, a shield, a hand weapon and 7 life becomes **TN 12, +1 to attack TNs, Armour 3, Footing 4, Wounds 4, standard weapon (2 harm)**. A level 1 wizard with 3 life and a light weapon becomes **TN 12, Armour 0, Footing 4, Wounds 2, light weapon (1 harm)**.

---

## Monsters

| 4AD | Vermin and minions | Weird monsters and bosses |
|---|---|---|
| **Threat** | L − 3 (minimum 0) | L |
| **Armour** | L | L |
| **Guard** | Vermin 0, minions 1 | 2 |
| **Wounds** | 1 each | **4 × life** |
| **Harm** | 1 | 2; **+1** if it's bigger than a human (trolls, ogres, giants, dragons); **+1** if 4AD says its hits cost extra life. Harm 3 at most. |
| **Action dice** | One die per squad (up to 3 monsters each get their own die; group more into squads of 2) | **4AD attacks + 1**, and **+1** more if it's bigger than a human |
| **Morale** | 4AD's own: once, when more than half are gone, d6 1–3 they flee | 4AD's own: once, when it has lost more than half its Wounds, d6 1–3 it flees |

- **Fight to the death:** never checks morale.
- **Special rules** (gaze attacks, poison, regeneration, breath weapons) work as 4AD describes. Where a special rule calls for a save, use 4AD's save as written, on a d6. Where it triggers "on its turn", use its Act 6.
- **Undead and immunities** carry over unchanged.

> *Example:* a group of five level 4 minions becomes two squads (2 and 3): **Threat 1, Armour 4, Guard 1, Wounds 1, Harm 1**. A level 5 boss with 6 life and 2 attacks becomes **Threat 5, Armour 5, Guard 2, Wounds 24, Harm 2, 3 action dice**. If it's an ogre-sized brute, Harm 3 and 4 dice.

### Action blocks

Use the block of the closest monster in the [bestiary](../bestiary.md) (wolf for pack animals, skeleton for skeletons, ogre for big brutes, and so on). For everything else, use one of these four templates. The tricks (Gain Guard, Harry, Shove, Slam, Roar, Held, Finisher) are defined in the bestiary's toolbox.

| Act | Vermin | Minion | Monster | Brute (bigger than a human) |
|---|---|---|---|---|
| **1** | Gain Guard | Gain Guard | Gain Guard; you're knocked out of position | Roar |
| **2** | Harry | Shove | Shove | Slam |
| **3** | Light attack | Light attack | Light attack | Light attack |
| **4** | Standard attack | Standard attack | Standard attack | Standard attack |
| **5** | Swarm: heavy if another of them attacked you this round, else standard | Gang up: heavy if another of them attacked you this round, else standard | Heavy attack | Heavy attack; on a failed defense you're also **held** |
| **6** | Finisher | Finisher | Finisher | Finisher |

---

## The encounter

1. **Reaction or first strike.** Follow 4AD. If the party attacks without waiting for a reaction, the monsters count as **unaware** in the first round: each PC gets one free action against them (the Close Quarters surprise rule). Wandering monsters that attack the party first get one free act of their own (roll one die per group) before round 1.
2. **Corridors.** Where 4AD lets only two monsters attack in a corridor, only the first two PCs in marching order fight in melee, and both count as having their **back to the wall**. The others can use ranged attacks and spells.
3. **Rooms.** Use the Close Quarters solo terrain roll (d6) the first time anyone Repositions.
4. **Fight** with the Close Quarters round, as a party: you set all four PCs' dice before rolling the monsters'.

---

## Abilities

- **Class bonuses** add to the TNs of the rolls 4AD names (§0).
- **Spells** keep their 4AD effects; casting is an action. Against weird monsters and bosses, 1 life = 4 harm, so a spell that takes 2 life deals 8 harm. A spell that kills minions takes out that many squad members.
- **Healing magic** on characters: 2 life = 1 Wound (round up).

---

## Between fights

Footing refills after every fight. Wounds carry over between fights like 4AD life, and heal the way 4AD life does: 2 life of healing = 1 Wound (round up), so a potion that heals d6 life heals half that many Wounds. Death and dying use the Close Quarters Down roll: d20 under 12.

---

## Simulation notes

The simulator compares each encounter under plain 4AD combat and under this connector, using the same party: a warrior, a cleric, a rogue and a wizard, playing well, without spells or magic items ([`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py), switches `--v04b --overflow --fad 2000`). Win rate / PC deaths per fight / rounds, 2,000 fights per cell:

| Encounter | Plain 4AD, level 1 | Connector, level 1 | Plain 4AD, level 3 | Connector, level 3 |
|---|---|---|---|---|
| 6 level 1 vermin | 100% / 0.00 / 1.0 | 100% / 0.02 / 1.4 | 100% / 0.00 / 1.0 | 100% / 0.01 / 1.3 |
| 4 level 2 vermin | 100% / 0.00 / 1.1 | 100% / 0.01 / 1.2 | 100% / 0.00 / 1.1 | 100% / 0.01 / 1.2 |
| 5 level 3 minions | 100% / 0.00 / 1.5 | 100% / 0.04 / 1.9 | 100% / 0.00 / 1.3 | 100% / 0.01 / 1.7 |
| 4 level 4 minions | 100% / 0.01 / 1.9 | 100% / 0.03 / 1.7 | 100% / 0.00 / 1.6 | 100% / 0.01 / 1.6 |
| 6 level 4 minions | 100% / 0.08 / 2.5 | 100% / 0.08 / 2.4 | 100% / 0.00 / 2.0 | 100% / 0.04 / 2.1 |
| Level 4 weird monster, 4 life | 100% / 0.00 / 1.8 | 100% / 0.04 / 2.4 | 100% / 0.00 / 1.6 | 100% / 0.01 / 2.2 |
| Level 5 weird monster, 4 life, 2 attacks | 100% / 0.03 / 2.6 | 100% / 0.11 / 2.8 | 100% / 0.00 / 1.9 | 100% / 0.04 / 2.4 |
| Level 5 boss, 6 life, big | 100% / 0.15 / 3.8 | 99% / 0.12 / 3.5 | 100% / 0.00 / 2.8 | 100% / 0.05 / 3.0 |
| Level 5 boss, 6 life, 3 attacks | 100% / 0.27 / 3.8 | 96% / 0.29 / 3.8 | 100% / 0.01 / 2.8 | 100% / 0.09 / 3.1 |
| Level 6 boss, 5 life, 2 attacks | 99% / 0.33 / 4.9 | 98% / 0.22 / 3.8 | 100% / 0.01 / 3.2 | 100% / 0.06 / 3.0 |

- **At level 1, the connector keeps 4AD's difficulty:** bosses kill about as many PCs as in plain 4AD, and minion fights stay quick.
- **Weird monsters hit a little harder** under the connector (0.04–0.11 deaths per fight instead of 0.00–0.03), because they act more often than their 4AD attack count.
- **Higher-level parties stay in more danger.** In plain 4AD, a level 3 party almost never loses anyone, because +3 on a d6 is enormous. Under the connector, +3 on a d20 is modest, so bosses still threaten level 3 characters.
- **Boss fights last 3–4 rounds**, a little shorter than plain 4AD's 3–5.
- **Not simulated:** spells, magic items, class abilities other than the warrior's, cleric's and rogue's level bonuses, corridors, the first-strike and wandering-monster rules (the simulator uses the Close Quarters surprise roll), and 4AD's special monster rules. The simulated 4AD baseline is plain combat: exploding 6s on attacks, 1s always failing, boss level dropping at half life, and morale.

---

## Open questions

- Is 4 Wounds per life point too much to track for big bosses (24 Wounds for a 6-life boss)? Boxes of four on the record sheet help.
- Should higher-level 4AD characters get more Footing to keep their 4AD safety, or is the extra danger welcome?
- How should the classes without a simple level bonus (barbarian, elf, dwarf, halfling) map in detail?

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the 4AD rulebook.

- **title:** Close Quarters for Four Against Darkness
- **intro:** These rules replace combat in *Four Against Darkness*. Keep everything else from 4AD (dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling) and fight with these rules whenever 4AD says *fight*. You need your own copy of 4AD for its tables and monster stats.
- **base-tn:** Every TN starts at 12, plus your class's 4AD bonus for that roll (§0)
- **armour-threat:** Your **Armour** comes from what you wear (light 2, heavy 4, a shield +1). A monster's **Armour** is its level; its **Threat** is its level for weird monsters and bosses, and its level − 3 for vermin and minions (§0).
- **level-bonus:** **Level bonus.** In 4AD terms, your level bonus for a roll is whatever your class adds to it (usually your level): a warrior's goes on attacks, a rogue's on defense, and so on. Add it to that TN; it doesn't count toward the ±6 limit. Any other +1 that 4AD gives counts as 2 edges.
- **attack-tn:** 12
- **defense-tn:** 12
- **max-footing:** is 3 at 4AD levels 1–2, 4 at 3–4 and 5 at level 5; +1 in light armour or none
- **starting-footing:** —
- **wounds:** You have half your 4AD life in Wounds, rounded up (§0).
- **death-tn:** **death TN** of 12

---

*Four Against Darkness is a game by Andrea Sfiligoi, published by Ganesha Games. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
