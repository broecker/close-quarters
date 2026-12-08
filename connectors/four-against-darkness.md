# Close Quarters × Four Against Darkness (connector, draft)

This connector lets you play *Four Against Darkness* (4AD) with Close Quarters combat. Keep everything else from 4AD: dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling. Whenever 4AD says *fight*, use the [Close Quarters core rules](../rules.md) and [play aid](../play-aid/play-aid.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of 4AD for its tables and monster stats. This document only says how to turn them into Close Quarters numbers.

To get one stand-alone 4AD rulebook, run `python3 build.py four-against-darkness` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-four-against-darkness.md](../build/close-quarters-four-against-darkness.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is 2d6 + a bonus**, read against 7: you never roll 4AD's single d6 to hit or to defend. 4AD's d6 stays for everything else: rooms and encounters, reactions, numbers of monsters, saves called for by a monster's special rule, morale and treasure. How this compares with plain 4AD, encounter by encounter: [simulation notes](../simulation-notes.md#four-against-darkness).

---

## How 4AD combat works (for reference)

- **Monsters have a level (L).** It's the target for every roll against them: you attack with d6 + bonuses and hit on L or more, and you defend with d6 + armour bonuses and avoid the attack if you beat L.
- **Monsters don't roll.** Each attacking monster forces one defense roll; a failed defense costs 1 life.
- **Vermin and minions** come in groups and have 1 life each: one attack can kill several (the total divided by L). **Weird monsters and bosses** have life points, and each hit takes 1.
- **Characters have no attributes.** A character is a class, a level (1–5), life points, equipment and a few class bonuses, most of which add the character's level to certain rolls.
- **Morale:** when a group has lost more than half its number, or a boss more than half its life, roll d6: on 1–3 they flee.
- **4AD's dice:** all of this is a single d6. Under the connector, combat rolls switch to 2d6 (see below).

---

## Characters

The play aid prints these numbers (page 2); here's where they come from.

- **Bonuses:** every bonus starts at {{base}}: attack, defense, death and any other check. A defense always counts as a **block**, so a critical one ripostes.
- **Level bonus:** where 4AD gives a class bonus to a roll (usually the character's level), add **half of it, rounded up**: a level 1 warrior attacks at +2, a level 3 rogue defends at +3. Any other +1 from 4AD (an item, a racial bonus) is **1 edge**; rolling several dice and keeping the best is **advantage**.
- **Armour:** {{armour-values}}.
- **Weapons:** light weapon **light** (1 harm) · hand weapon, bow, sling **standard** (2) · two-handed weapon **heavy** (3).
- **Max Footing** {{max-footing}}. No solo bonus: you're a party.
- **Wounds:** {{wounds}} Recalculate when your life goes up.
- **Two action dice**, as for every PC. That isn't two attacks: each weapon attacks once a round.

> *Example:* a level 1 warrior with light armour, a shield, a hand weapon and 7 life has **attack bonus +2, every other bonus +1, Armour 2, Footing 4, Wounds 4**. A level 1 wizard with 3 life and a light weapon has **every bonus +1, Armour 0, Footing 4, Wounds 2**.

---

## Monsters

| 4AD | Vermin and minions | Weird monsters and bosses |
|---|---|---|
| **Threat** | (L − 3) ÷ 2, rounded up (at least 0) | L ÷ 2, rounded up |
| **Armour** | L ÷ 2, rounded up | L ÷ 2, rounded up |
| **Guard** | Vermin 0, minions 1 | 2 |
| **Wounds** | 1 each | **4 × life** |
| **Harm** | 1 | 2; +1 if bigger than a human; +1 if its hits cost extra life (3 at most) |
| **Dice** | One per squad (up to 3 monsters: one each) | 4AD attacks + 1; +1 if bigger than a human |
| **Morale** | 4AD's: when more than half are gone, d6 1–3 they flee | 4AD's: past half its Wounds, d6 1–3 it flees |

Monsters that fight to the death never check morale. **Special rules** work as 4AD describes, with its own d6 saves; one that acts "on its turn" does so on its Act 6. For action blocks, use the closest monster in the [bestiary](../bestiary.md), or one of the [4AD action-block templates](four-against-darkness.md#action-blocks).

> *Example:* five level 4 minions are two squads (2 and 3): **Threat 1, Armour 2, Guard 1, Wounds 1, Harm 1**. A level 5 boss with 6 life and 2 attacks is **Threat 3, Armour 3, Guard 2, Wounds 24, Harm 2, 3 dice**; ogre-sized, Harm 3 and 4 dice.

---

## The encounter

1. **Reaction or first strike** as in 4AD. If the party attacks without waiting for a reaction, the monsters are **unaware** in the first round: each PC gets a free action against them. Wandering monsters that attack first get one free act (a die per group) before round 1.
2. **Corridors:** where 4AD lets only two monsters attack, only the first two PCs in the marching order fight in melee, and both have their **back to the wall**. The others shoot and cast.
3. **Rooms:** roll the solo terrain die the first time anyone Repositions.
4. **Fight** as a party: set all four PCs' dice before rolling the monsters'.

---

## Abilities

- **Class bonuses** add half their value, rounded up, to the rolls 4AD names (§1).
- **Spells** keep their 4AD effects; casting is an action. Against weird monsters and bosses, {{boss-life}}: a spell that takes 2 life deals 8 harm. A spell that kills minions takes out that many squad members.
- **Healing magic:** {{healing}}.

---

## Experience and treasure

Keep 4AD's rules: a fight counts towards XP rolls and levels exactly as the same encounter would in plain 4AD, and its treasure is rolled the same way. A monster that fled on a failed morale check or surrendered counts as beaten (§9).

---

## Between fights

Footing refills after every fight. Wounds carry over like 4AD life, and heal the way life does: {{healing}}, so a potion that heals d6 life heals half that many Wounds.

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) are written for one hero on their own. A 4AD party is three or four characters, so use them like this:

- **Groups** (goblins, bandits, orcs, guards, cultists and their priest, fishmen, skeletons, skeleton archers, zombies, wolves, boars, giant rats, giant bats, ghouls, giant spiders, harpies, gargoyles) work as written: treat them as vermin or minions, in squads. A party handles about **twice as many** as a lone hero; the table below has the numbers.
- **Monsters that fight alone** (the ogre, black bear, grizzly bear, giant scorpion, owlbear, wraith, mummy, giant python and troll) are **bosses** for a party: multiply their **Wounds by one less than the number of characters** (× 3 against four, × 2 against three) and give them **+2 action dice, up to 4**. Against four characters an ogre has 33 Wounds and 4 dice, and an owlbear 42 Wounds and 4 dice; against three, 22 and 28. That puts most of them about level with a 4AD level 5 boss. The grizzly is a little worse, and the owlbear is the worst thing a level 1 party can meet.
- **The bosses** (young dragon, hydra, vampire) are built for a party. Use the dragon as written. Give the hydra one more head for each character beyond two (6 heads against three characters, 7 against four). Give the vampire the boss rule above for its first phase; its bats stay as written.
- **The ochre jelly isn't a boss:** it divides into a crowd of jellies on its own, so use it as written, like a group.
- **Swarms** (rats, bats, insects) work as written: they're 4AD vermin, one monster per swarm. Use a large swarm against a party.
- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll 2d6 + the attack, defense or death bonus.
- **Morale:** use the morale scores with the core rule (2d6 over the score, they flee), or 4AD's own morale roll if you prefer. *Never* still means never.
- **4AD's own monsters** convert with the table in the rules (§1); borrow a bestiary action block for any of them, or use a template below.

### Action blocks

For 4AD monsters with no close match in the bestiary, use one of these four templates. The tricks (Gain Guard, Crowd, Harry, Shove, Slam, Roar, Held, Finisher) are on the play aid, under Monster tricks.

| Act | Vermin | Minion | Monster | Brute (bigger than a human) |
|---|---|---|---|---|
| **1** | Crowd | Gain Guard | Gain Guard; you're knocked out of position | Roar and Crowd |
| **2** | Harry | Shove | Shove | Slam |
| **3** | Light attack | Light attack | Light attack | Light attack |
| **4** | Standard attack | Standard attack | Standard attack | Standard attack |
| **5** | Swarm: heavy if another of them attacked you this round, else standard | Gang up: heavy if another of them attacked you this round, else standard | Heavy attack | Heavy attack; on a failed defense you're also **held** |
| **6** | Finisher | Finisher | Finisher | Finisher |

---

## How tough is it?

The [simulator](../simulation-notes.md#the-bestiary-against-a-4ad-party) ran each bestiary monster against a **4AD party** of three (warrior, cleric, wizard) or four (plus a rogue), playing well, without spells or magic items. The "budget" is the biggest group the party beats at least 95% of the time **and** with no more than 0.1 PC deaths per fight, about the risk of a 4AD minion fight. For the lone monsters it counts bosses; a 0 means even one boss is riskier than that. Each cell gives **three characters / four characters**.

| Monster | Budget, level 1 | Level 3 | Level 5 | PC deaths per fight, level 1 |
|---|---|---|---|---|
| Bandit | 9 / 10 | 10 / 12+ | 11 / 12+ | 6 bandits: 0.03 / 0.03 |
| Giant rat | 8 / 10 | 10 / 12+ | 12+ / 12+ | 10 rats: 0.11 / 0.06 |
| Giant bat | 8 / 9 | 10 / 12+ | 12+ / 12+ | 5 bats: 0.03 / 0.01 |
| Goblin | 8 / 9 | 10 / 12+ | 12+ / 12+ | 8 goblins: 0.08 / 0.06 |
| Cultist (with a priest) | 6 / 12+ | 12+ / 12+ | 12+ / 12+ | 6 cultists + priest: 0.06 / 0.03 |
| Skeleton archer | 6 / 8 | 9 / 11 | 10 / 12+ | 5 archers: 0.03 / 0.02 |
| Giant spider | 6 / 8 | 8 / 10 | 10 / 12+ | 3 spiders: 0.03 / 0.01 |
| Zombie | 6 / 8 | 8 / 11 | 10 / 12+ | 8 zombies: 0.14 / 0.07 |
| Skeleton | 6 / 7 | 8 / 10 | 10 / 12+ | 6 skeletons: 0.06 / 0.03 |
| Ghoul | 6 / 6 | 7 / 8 | 10 / 10 | 4 ghouls: 0.03 / 0.01 |
| Fishman | 5 / 6 | 8 / 8 | 10 / 12+ | 5 fishmen: 0.07 / 0.04 |
| Wolf | 5 / 6 | 7 / 8 | 8 / 9 | 4 wolves: 0.02 / 0.01 |
| Harpy | 4 / 6 | 6 / 9 | 8 / 8 | 3 harpies: 0.05 / 0.03 |
| Guard (with a captain) | 4 / 6 | 6 / 9 | 8 / 12+ | 4 guards + captain: 0.07 / 0.03 |
| Boar | 4 / 5 | 6 / 7 | 7 / 8 | 3 boars: 0.08 / 0.04 |
| Gargoyle | 4 / 4 | 5 / 6 | 6 / 8 | 3 gargoyles: 0.10 / 0.05 |
| Orc (with a captain) | 3 / 7 | 9 / 9 | 10 / 12+ | 5 orcs + captain: 0.11 / 0.05 |
| Ochre jelly | 0 / 1 | 1 / 1 | 1 / 2 | 1 ochre jelly: 0.12 / 0.04 |
| Wraith (boss, silver weapons) | 0 / 1 | 1 / 1 | 1 / 1 | 1 wraith: 0.11 / 0.07 |
| Ogre (boss) | 0 / 1 | 1 / 1 | 1 / 1 | 1 ogre: 0.18 / 0.10 |
| Giant scorpion (boss) | 0 / 1 | 1 / 1 | 1 / 1 | 1 scorpion: 0.20 / 0.11 |
| Black bear (boss) | 0 / 0 | 1 / 1 | 1 / 1 | 1 bear: 0.13 / 0.09 |
| Mummy (boss) | 0 / 0 | 1 / 1 | 1 / 1 | 1 mummy: 0.36 / 0.24 |
| Grizzly bear (boss) | 0 / 0 | 0 / 1 | 1 / 1 | 1 grizzly: 0.32 / 0.21 |
| Giant python (boss) | 0 / 0 | 0 / 1 | 1 / 1 | 1 python: 0.40 / 0.23 |
| Owlbear (boss) | 0 / 0 | 0 / 0 | 0 / 1 | 1 owlbear: 0.76 / 0.48 |
| Troll (boss) | 0 / 0 | 0 / 0 | 0 / 0 | 1 troll: 1.37 / 1.08 |

The bosses, scaled as above: win rate, then PC deaths per fight, for **three characters / four characters**.

| Boss | Level 1 | Level 3 | Level 5 |
|---|---|---|---|
| Young dragon | 64% / 92%, 0.94 / 0.41 | 90% / 99%, 0.32 / 0.14 | 98% / 100%, 0.16 / 0.05 |
| Hydra (6 / 7 heads) | 93% / 94%, 0.30 / 0.41 | 100% / 99%, 0.07 / 0.13 | 100% / 100%, 0.02 / 0.03 |
| Vampire | 71% / 88%, 0.73 / 0.49 | 93% / 99%, 0.21 / 0.08 | 99% / 100%, 0.08 / 0.02 |
| Vampire and 3 / 4 ghouls | 46% / 78%, 1.35 / 0.91 | 83% / 97%, 0.56 / 0.25 | 96% / 100%, 0.21 / 0.09 |

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the 4AD rulebook and play aid.

- **title:** Close Quarters for Four Against Darkness
- **intro:** These rules replace combat in *Four Against Darkness*. Keep everything else from 4AD (dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling) and fight with these rules whenever 4AD says *fight*. You need your own copy of 4AD for its tables and monster stats.
- **attack-bonus:** your attack bonus ({{base}}, plus your class bonus)
- **defense-bonus:** your defense bonus ({{base}}, plus your class bonus)
- **death-bonus:** your death bonus ({{base}})
- **retreat-bonus:** your defense bonus
- **casting:** Where 4AD has a spellcaster roll, make it at {{base}} plus half the caster's level (rounded up), with a monster's Armour as snags. A spell that simply works in 4AD works here too
- **bestiary-title:** Close Quarters for Four Against Darkness — Bestiary
- **roll-str:** rolls 2d6 + their attack bonus
- **roll-dex:** rolls 2d6 + their defense bonus
- **roll-con:** rolls 2d6 + their death bonus
- **example-attack:** > *Example:* Brakka, a level 1 warrior with a hand weapon, makes a Heavy Strike at a level 5 boss (Armour 3, Guard 2) that she flanked earlier in the round, and Presses 1 Footing. Her bonus is +1 (base) + 1 (half her level, for a warrior's attack) − 3 (Armour) + 1 (flank) + 1 (Press) = +1, with advantage. She rolls 5, 4 and 2 and keeps the 5 and 4: 10, three over 7. That's 2 harm for the hand weapon and 3 for the margin. Guard soaks 2, and the boss takes 3 Wounds, most of one 4AD life. The strike cost her 2 Footing.
- **example-defense:** > *Example:* The boss is an ogre-sized brute (Threat 3, Harm 3), and it Smashes at Brakka: a heavy attack, so she defends with disadvantage, at +1 (base) + 2 (Armour: light armour and a shield) − 3 (Threat) = +0. She rolls 6, 4 and 2 and keeps the 4 and 2: 6, a graze. She takes the Wager, hoping to block it cleanly. Tails: a failure, for 3 + 1 (heavy) = 4 harm. Her last 2 Footing soak 2, and she takes 2 Wounds. A heavy hit from a larger attacker wounded her, so she rolls a d6 injury. She's In Debt now.
- **example-round:** **Brakka** (a level 1 warrior: hand weapon, light armour and shield, attack +2, defense +1, Armour 2, Footing 4) and **Wren** (a level 1 rogue: light weapon, light armour, attack +1, defense +2, Armour 1, Footing 4) hold the front of a room for their party. Three **orcs** and two **goblins** from the bestiary come at them: two squads, one die each. Orcs: Threat 1, Armour 2, Guard 0, Wounds 1, Harm 1, morale 8. Goblins: Threat 0, Armour 2, Guard 1, Wounds 1, Harm 1, morale 7.

  **Set.** The party sets its dice first. Brakka: **2** (Dash, to Reposition) and **4** (Standard Strike). Wren: **1** (Aid) and **4** (Standard Strike). Then the squads' dice: orcs **5**, an Overhead Smash; goblins **4**, a Spear.

  **Act 1.** Wren readies her Aid. **Act 2.** Brakka Repositions; the terrain die shows 2, open ground, so she **flanks** the orcs.

  **Act 4.** Monsters act first: both goblins spear Wren, one defense roll with pile-on: 2d6 + 2 + 1 (Armour) − 1 (pile-on) = **2d6 + 2**. She rolls 3 and 1, a 6: a graze, and 1 Footing soaks it.

  Brakka strikes the orcs at 2d6 + 2 − 2 (Armour) + 1 (flank) = **2d6 + 1**, and Wren spends her Aid: advantage. She keeps a 5 and a 3: 9, two over 7, for **4 harm**. The first orc falls, and **3 cut through** to the second, who falls too. Wren stabs at the goblins, 2d6 + 1 − 2 = **2d6 − 1**: 6 and 3, an 8, for 1 + 1 = 2 harm. Guard soaks 1, and a goblin falls.

  **Act 5.** The last orc's Smash is **disrupted**: its squad was hurt this round.

  **Retreat.** The orcs roll 6 against their 8 and hold. Half the goblins are down: 10 against 7, and the last one **flees**.

  **End.** One round: three monsters out of five gone, for one point of Wren's Footing.

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **base:** +1
- **armour-values:** light 1, heavy 2, a shield +1
- **max-footing:** is 3 at 4AD levels 1–2, 4 at 3–4 and 5 at level 5; +1 in light armour or none
- **wounds:** half your 4AD life, rounded up: a level 1 warrior with 7 life can take 4.
- **boss-life:** 1 life = 4 harm
- **healing:** 2 life heal 1 Wound (round up)

**For the play aid:**

- **aid-game:** Close Quarters for 4AD
- **aid-bonuses:** **Every bonus starts at {{base}}.** Your defense always counts as a **block**. **Level bonus:** half (rounded up) of whatever your 4AD class adds to that roll, usually your level. Any other 4AD +1 is 1 edge.

  **Armour:** {{armour-values}}. **Monsters:** Armour L ÷ 2; Threat L ÷ 2 (weird monsters, bosses) or (L − 3) ÷ 2 (vermin, minions); all rounded up.
- **aid-footing:** **Max Footing** {{max-footing}} · no solo bonus (you're a party) · surprised: 0
- **aid-wounds:** **Wounds:** {{wounds}} Healing: {{healing}}.
- **aid-abilities-title:** Spells and surprise
- **aid-abilities:** | | |
  |---|---|
  | Spells | Keep their 4AD effects. Casting is an action; **lost if you take a Wound earlier in the round**. Against weird monsters and bosses, {{boss-life}} |
  | Casting rolls | {{casting}} |

---

*Four Against Darkness is a game by Andrea Sfiligoi, published by Ganesha Games. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
