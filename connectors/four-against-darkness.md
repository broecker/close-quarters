# Close Quarters × Four Against Darkness (connector, draft)

This connector lets you play *Four Against Darkness* (4AD) with Close Quarters combat. Keep everything else from 4AD: dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling. Whenever 4AD says *fight*, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of 4AD for its tables and monster stats. This document only says how to turn them into Close Quarters numbers.

To get one stand-alone 4AD rulebook, run `python3 build.py four-against-darkness` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-four-against-darkness.md](../build/close-quarters-four-against-darkness.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is a Close Quarters 2d6 roll**: 2d6 + a bonus, read against 7, with the usual critical / success / cost / failure results. You never roll 4AD's single d6 to hit or to defend. 4AD's d6 stays for everything outside those rolls: generating rooms and encounters, reactions, the number of monsters, saves called for by a monster's special rule, morale, and treasure.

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

| 4AD | Close Quarters |
|---|---|
| No attributes | **Every bonus starts at +1**: attacks, defenses, death rolls and any other check. Roll 2d6 + 1. |
| Class bonus to a roll (usually the character's level) | **Add half of it, rounded up**, to that roll's bonus. A level 1 warrior attacks at +2; a level 3 rogue defends at +3; and so on, for every roll 4AD gives a class bonus. This replaces the Close Quarters level bonus. |
| Any other +1 on a 4AD roll (an item, a racial bonus against certain foes) | **+1 edge** on the 2d6 roll. |
| Roll several dice and keep the best, or a reroll | **Advantage** (roll 3d6, keep the best two), or reroll the 2d6. |
| Life points | **Wounds = half the character's life, rounded up.** A level 1 warrior with 7 life has 4 Wounds. Recalculate when life goes up. |
| One action per character each turn | **2 action dice**, as for every Close Quarters PC (rules, §2). That isn't two attacks: each weapon attacks once a round, so the second die goes on moving, Aid, Recover, Set Up or Withdraw. |
| Level 1–2 / 3–4 / 5 | **Max Footing 3 / 4 / 5.** +1 in light armour or none. No solo bonus: you're running a party. |
| Light weapon / hand weapon / two-handed weapon | **Light (1) / standard (2) / heavy (3)** harm. Bows and slings: standard. |
| Light armour / heavy armour / shield | **Armour 1 / 2 / +1.** |

> *Example:* a level 1 4AD warrior with light armour, a shield, a hand weapon and 7 life becomes **attack bonus +2, every other bonus +1, Armour 2, Footing 4, Wounds 4, standard weapon (2 harm)**. A level 1 wizard with 3 life and a light weapon becomes **every bonus +1, Armour 0, Footing 4, Wounds 2, light weapon (1 harm)**.

---

## Monsters

| 4AD | Vermin and minions | Weird monsters and bosses |
|---|---|---|
| **In short** | L1–3: Threat 0, Armour 1–2 · L4–5: Threat 1, Armour 2–3 · L6: Threat 2, Armour 3 | L1–2: 1 · L3–4: 2 · L5–6: 3 (Threat and Armour alike) |
| **Threat** | (L − 3) ÷ 2, rounded up (minimum 0) | L ÷ 2, rounded up |
| **Armour** | L ÷ 2, rounded up | L ÷ 2, rounded up |
| **Guard** | Vermin 0, minions 1 | 2 |
| **Wounds** | 1 each | **4 × life** |
| **Harm** | 1 | 2; **+1** if it's bigger than a human (trolls, ogres, giants, dragons); **+1** if 4AD says its hits cost extra life. Harm 3 at most. |
| **Action dice** | One die per squad (up to 3 monsters each get their own die; group more into squads of 2) | **4AD attacks + 1**, and **+1** more if it's bigger than a human |
| **Morale** | 4AD's own: once, when more than half are gone, d6 1–3 they flee | 4AD's own: once, when it has lost more than half its Wounds, d6 1–3 it flees |

- **Fight to the death:** never checks morale.
- **Special rules** (gaze attacks, poison, regeneration, breath weapons) work as 4AD describes. Where a special rule calls for a save, use 4AD's save as written, on a d6. Where it triggers "on its turn", use its Act 6.
- **Undead and immunities** carry over unchanged.

> *Example:* a group of five level 4 minions becomes two squads (2 and 3): **Threat 1, Armour 2, Guard 1, Wounds 1, Harm 1**. A level 5 boss with 6 life and 2 attacks becomes **Threat 3, Armour 3, Guard 2, Wounds 24, Harm 2, 3 action dice**. If it's an ogre-sized brute, Harm 3 and 4 dice.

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

- **Class bonuses** add half their value (rounded up) to the rolls 4AD names (§0).
- **Spells** keep their 4AD effects; casting is an action. Against weird monsters and bosses, 1 life = 4 harm, so a spell that takes 2 life deals 8 harm. A spell that kills minions takes out that many squad members.
- **Healing magic** on characters: 2 life = 1 Wound (round up).

---

## Between fights

Footing refills after every fight. Wounds carry over between fights like 4AD life, and heal the way 4AD life does: 2 life of healing = 1 Wound (round up), so a potion that heals d6 life heals half that many Wounds. Death and dying use the Close Quarters Down roll: 2d6 + 1.

---

## Simulation notes

The simulator compares each encounter under plain 4AD combat and under this connector, using the same party: a warrior, a cleric, a rogue and a wizard (or, for a party of three, a warrior, a cleric and a wizard), playing well, without spells or magic items ([`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py), switches `--v05 --fad 2000`, with `--fad-level 3` for level 3). Win rate / PC deaths per fight / rounds, 2,000 fights per cell:

| Encounter | Plain 4AD, level 1 | Connector, level 1 | Plain 4AD, level 3 | Connector, level 3 |
|---|---|---|---|---|
| 6 level 1 vermin | 100% / 0.00 / 1.0 | 100% / 0.02 / 1.3 | 100% / 0.00 / 1.0 | 100% / 0.01 / 1.3 |
| 4 level 2 vermin | 100% / 0.00 / 1.1 | 100% / 0.01 / 1.1 | 100% / 0.00 / 1.1 | 100% / 0.00 / 1.1 |
| 5 level 3 minions | 100% / 0.00 / 1.6 | 100% / 0.03 / 1.7 | 100% / 0.00 / 1.3 | 100% / 0.01 / 1.5 |
| 4 level 4 minions | 100% / 0.02 / 1.9 | 100% / 0.01 / 1.5 | 100% / 0.00 / 1.6 | 100% / 0.00 / 1.3 |
| 6 level 4 minions | 100% / 0.07 / 2.4 | 100% / 0.05 / 2.0 | 100% / 0.00 / 2.0 | 100% / 0.03 / 1.8 |
| Level 4 weird monster, 4 life | 100% / 0.00 / 1.8 | 100% / 0.01 / 2.0 | 100% / 0.00 / 1.6 | 100% / 0.01 / 1.8 |
| Level 5 weird monster, 4 life, 2 attacks | 100% / 0.04 / 2.6 | 99% / 0.08 / 2.7 | 100% / 0.00 / 1.9 | 100% / 0.03 / 2.1 |
| Level 5 boss, 6 life, big | 100% / 0.15 / 3.8 | 99% / 0.12 / 3.4 | 100% / 0.00 / 2.8 | 100% / 0.03 / 2.8 |
| Level 5 boss, 6 life, 3 attacks | 100% / 0.26 / 3.8 | 96% / 0.24 / 3.8 | 100% / 0.00 / 2.7 | 100% / 0.07 / 2.8 |
| Level 6 boss, 5 life, 2 attacks | 100% / 0.33 / 5.0 | 99% / 0.12 / 3.0 | 100% / 0.01 / 3.2 | 100% / 0.03 / 2.4 |

- **At level 1, the connector keeps 4AD's difficulty:** level 5 bosses kill about as many PCs as in plain 4AD, and minion fights stay quick.
- **The level 6 boss is easier** under the connector (0.12 deaths per fight instead of 0.33). In plain 4AD, a level 6 monster needs a 6 to hit, so even a warrior misses most of the time; on 2d6 its Armour 3 is a steep snag but not a wall.
- **Weird monsters hit a little harder** (0.01–0.08 deaths per fight instead of 0.00–0.04), because they act more often than their 4AD attack count.
- **Higher-level parties stay in a little more danger.** In plain 4AD, a level 3 party almost never loses anyone, because +3 on a d6 is enormous. Under the connector, class bonuses are halved, so bosses still kill a level 3 character now and then (0.03–0.07 deaths per fight).
- **A party of three** (warrior, cleric, wizard; `--fad-party warrior,cleric,wizard`) takes more risk, in plain 4AD and under the connector alike. At level 1, bosses kill 0.25–0.51 PCs per fight under the connector, against 0.25–0.80 in plain 4AD; the level 6 boss is again the exception (0.25 against 0.80). Minion fights stay safe (0.01–0.08 deaths).
- **The conversion.** A base bonus of +1, class bonuses halved and rounded up, and the d20 version's monster numbers halved and rounded up. A base of +0 made level 1 boss fights far deadlier than plain 4AD (0.47–0.84 deaths per boss fight; `--d6-fad-base 0`). Class bonuses at full value (`--d6-fad full`) keep a level 3 party almost as safe as in plain 4AD (0.01–0.04 deaths per boss fight); halving them keeps bosses a threat as the party levels, as the d20 version did.
- **Not simulated:** spells, magic items, class abilities other than the warrior's, cleric's and rogue's level bonuses, corridors, the first-strike and wandering-monster rules (the simulator uses the Close Quarters surprise roll), and 4AD's special monster rules. The simulated 4AD baseline is plain combat: exploding 6s on attacks, 1s always failing, boss level dropping at half life, and morale.

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) are written for one hero on their own. A 4AD party is three or four characters, so use them like this:

- **Groups** (goblins, bandits, orcs, guards, skeletons, skeleton archers, wolves, boars, giant rats, giant bats, ghouls, giant spiders, harpies) work as written: treat them as vermin or minions, in squads (rules, §8). A party handles about **twice as many** as a lone hero; the table below has the numbers.
- **Monsters that fight alone** (the ogre, black bear, grizzly bear, giant scorpion, owlbear and wraith) are **bosses** for a party: multiply their **Wounds by the number of characters** (3 or 4) and give them **+2 action dice**. Against four characters an ogre has 28 Wounds and 4 dice; against three, 21 Wounds and 4 dice. That puts them about level with a 4AD level 5 boss.
- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll 2d6 + the attack, defense or death bonus.
- **Morale:** use the morale scores with the core rule (2d6 over the score, they flee), or 4AD's own morale roll if you prefer. *Never* still means never.
- **4AD's own monsters** convert with the tables in the rules' §0; borrow a bestiary action block for any of them.

---

## How tough is it?

The simulator ran each bestiary monster against a **4AD party** of three (warrior, cleric, wizard) or four (plus a rogue), playing well, without spells or magic items. The "budget" is the biggest group the party beats at least 95% of the time **and** with no more than 0.1 PC deaths per fight, about the risk of a 4AD minion fight. For the lone monsters it counts bosses; a 0 means even one boss is riskier than that. Each cell gives **three characters / four characters**.

| Monster | Budget, level 1 | Level 3 | Level 5 | PC deaths per fight, level 1 |
|---|---|---|---|---|
| Giant rat | 8 / 10 | 12+ / 12+ | 12+ / 12+ | 10 rats: 0.15 / 0.08 |
| Goblin | 8 / 8 | 9 / 10 | 12+ / 12+ | 8 goblins: 0.10 / 0.04 |
| Bandit | 8 / 9 | 10 / 12+ | 11 / 12+ | 6 bandits: 0.05 / 0.04 |
| Skeleton archer | 7 / 8 | 9 / 10 | 12+ / 12+ | 5 archers: 0.04 / 0.02 |
| Giant bat | 6 / 8 | 10 / 12+ | 12+ / 12+ | 5 bats: 0.04 / 0.02 |
| Skeleton | 6 / 8 | 8 / 10 | 10 / 12+ | 6 skeletons: 0.09 / 0.04 |
| Giant spider | 6 / 7 | 8 / 10 | 10 / 12+ | 3 spiders: 0.02 / 0.02 |
| Ghoul | 5 / 6 | 7 / 9 | 9 / 10 | 4 ghouls: 0.03 / 0.02 |
| Wolf | 4 / 6 | 6 / 8 | 8 / 9 | 4 wolves: 0.03 / 0.02 |
| Harpy | 4 / 6 | 6 / 8 | 8 / 10 | 3 harpies: 0.07 / 0.04 |
| Orc (with a captain) | 3 / 6 | 7 / 11 | 9 / 12+ | 5 orcs + captain: 0.13 / 0.07 |
| Guard (with a captain) | 4 / 6 | 6 / 9 | 8 / 12+ | 4 guards + captain: 0.11 / 0.04 |
| Boar | 4 / 5 | 6 / 6 | 7 / 8 | 3 boars: 0.10 / 0.05 |
| Black bear (boss) | 0 / 1 | 1 / 1 | 1 / 1 | 1 bear: 0.15 / 0.09 |
| Ogre (boss) | 0 / 1 | 1 / 1 | 1 / 1 | 1 ogre: 0.16 / 0.08 |
| Grizzly bear (boss) | 0 / 0 | 1 / 1 | 1 / 1 | 1 grizzly: 0.34 / 0.19 |
| Giant scorpion (boss) | 0 / 0 | 0 / 1 | 1 / 1 | 1 scorpion: 0.31 / 0.16 |
| Wraith (boss, silver weapons) | 0 / 0 | 1 / 1 | 1 / 1 | 1 wraith: 0.26 / 0.09 |
| Owlbear (boss) | 0 / 0 | 0 / 1 | 1 / 1 | 1 owlbear: 0.45 / 0.22 |

---

## Bestiary simulation notes

These numbers come from [`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py) (switches `--v05 --bestiary-host fad`, with `--bestiary` for the fight table, `--budget` for the budget table, `--fad-party warrior,cleric,wizard` for three characters, and `--party-boss` for the boss rule). The parties are the ones in this connector's simulation notes, at 4AD levels 1, 3 and 5. Each cell is 1,000 fights (300 for the budget table). Win rate / PC deaths per fight / rounds:

| Encounter | 3 PCs, level 1 | 4 PCs, level 1 | 3 PCs, level 3 | 4 PCs, level 3 | 3 PCs, level 5 | 4 PCs, level 5 |
|---|---|---|---|---|---|---|
| 8 goblins | 100% / 0.10 / 2.5 | 100% / 0.04 / 2.0 | 100% / 0.06 / 2.1 | 100% / 0.04 / 1.8 | 100% / 0.02 / 1.9 | 100% / 0.01 / 1.8 |
| 6 bandits | 100% / 0.05 / 2.2 | 100% / 0.04 / 1.8 | 100% / 0.02 / 1.8 | 100% / 0.01 / 1.6 | 100% / 0.01 / 1.8 | 100% / 0.01 / 1.6 |
| 5 orcs + captain | 99% / 0.13 / 1.9 | 100% / 0.07 / 1.6 | 100% / 0.06 / 1.6 | 100% / 0.03 / 1.5 | 100% / 0.04 / 1.6 | 100% / 0.02 / 1.5 |
| 1 ogre (boss) | 97% / 0.16 / 3.5 | 100% / 0.08 / 3.3 | 100% / 0.07 / 2.8 | 100% / 0.04 / 2.8 | 100% / 0.01 / 2.4 | 100% / 0.01 / 2.5 |
| 4 wolves | 100% / 0.03 / 2.9 | 100% / 0.02 / 2.3 | 100% / 0.01 / 2.4 | 100% / 0.01 / 2.1 | 100% / 0.00 / 2.3 | 100% / 0.01 / 2.1 |
| 1 black bear (boss) | 98% / 0.15 / 2.8 | 100% / 0.09 / 2.7 | 100% / 0.05 / 2.2 | 100% / 0.02 / 2.3 | 100% / 0.02 / 2.1 | 100% / 0.03 / 2.1 |
| 3 giant spiders | 100% / 0.02 / 1.7 | 100% / 0.02 / 1.5 | 100% / 0.01 / 1.6 | 100% / 0.00 / 1.4 | 100% / 0.01 / 1.6 | 100% / 0.00 / 1.4 |
| 6 skeletons | 100% / 0.09 / 2.6 | 100% / 0.04 / 2.0 | 100% / 0.04 / 2.2 | 100% / 0.02 / 1.8 | 100% / 0.01 / 2.1 | 100% / 0.01 / 1.8 |
| 4 ghouls | 100% / 0.03 / 2.6 | 100% / 0.02 / 2.2 | 100% / 0.01 / 2.1 | 100% / 0.01 / 2.0 | 100% / 0.01 / 2.0 | 100% / 0.01 / 1.8 |
| 1 wraith (boss, silver) | 95% / 0.26 / 4.8 | 100% / 0.09 / 4.3 | 100% / 0.06 / 3.3 | 100% / 0.03 / 3.3 | 100% / 0.03 / 2.9 | 100% / 0.02 / 3.1 |
| 1 owlbear (boss) | 87% / 0.45 / 4.3 | 97% / 0.22 / 4.0 | 96% / 0.18 / 3.3 | 100% / 0.08 / 3.3 | 98% / 0.09 / 2.9 | 100% / 0.04 / 2.9 |
| 3 harpies | 99% / 0.07 / 2.5 | 100% / 0.04 / 2.1 | 100% / 0.03 / 2.1 | 100% / 0.01 / 1.9 | 100% / 0.02 / 2.0 | 100% / 0.01 / 1.9 |
| 4 guards + captain | 98% / 0.11 / 2.6 | 100% / 0.04 / 2.0 | 100% / 0.03 / 2.0 | 100% / 0.01 / 1.8 | 100% / 0.03 / 1.9 | 100% / 0.00 / 1.7 |
| 10 giant rats | 100% / 0.15 / 3.3 | 100% / 0.08 / 2.4 | 100% / 0.06 / 2.7 | 100% / 0.04 / 2.1 | 100% / 0.03 / 2.4 | 100% / 0.01 / 2.0 |
| 5 giant bats | 100% / 0.04 / 3.8 | 100% / 0.02 / 3.0 | 100% / 0.01 / 2.9 | 100% / 0.00 / 2.5 | 100% / 0.01 / 2.6 | 100% / 0.00 / 2.4 |
| 5 skeleton archers | 100% / 0.04 / 2.2 | 100% / 0.02 / 1.7 | 100% / 0.02 / 1.9 | 100% / 0.01 / 1.5 | 100% / 0.00 / 1.9 | 100% / 0.00 / 1.6 |
| 3 boars | 99% / 0.10 / 2.6 | 100% / 0.05 / 2.1 | 100% / 0.03 / 2.2 | 100% / 0.02 / 1.8 | 100% / 0.02 / 2.0 | 100% / 0.02 / 1.8 |
| 1 giant scorpion (boss) | 91% / 0.31 / 4.8 | 99% / 0.16 / 4.4 | 99% / 0.09 / 3.4 | 100% / 0.06 / 3.4 | 100% / 0.03 / 2.9 | 100% / 0.02 / 3.0 |
| 1 grizzly bear (boss) | 91% / 0.34 / 3.8 | 98% / 0.19 / 3.5 | 98% / 0.14 / 3.0 | 100% / 0.06 / 2.9 | 99% / 0.06 / 2.7 | 100% / 0.03 / 2.7 |

- **Groups play like 4AD minions:** quick fights (1.5–3 rounds) with a small risk to one character.
- **The boss rule.** Unscaled, a lone ogre or owlbear lasts barely more than a round against four characters, and kills almost nobody. With Wounds × 4 and +2 dice, the bosses here kill 0.08–0.22 PCs per fight at level 1 and last 3–4 rounds, close to the 4AD bosses in this connector's simulation notes (0.12–0.24 deaths, 3–4 rounds). × 3 Wounds and +1 die left them too easy (0.02–0.07 deaths).
- **Three characters** have a harder time, as they do in plain 4AD: bosses (× 3 Wounds, +2 dice) kill 0.15–0.45 PCs per fight at level 1. In plain 4AD, three characters lose 0.25–0.80 PCs per fight to the bosses in this connector's study, against 0.15–0.33 for four. Keeping × 4 Wounds against three characters made the owlbear kill 0.66 per fight.
- **Not modelled:** spells (Sleep would end most group fights at once), magic items, corridors, ambush, flight, and weapons that can't hurt a monster.

---

## Open questions

- Is 4 Wounds per life point too much to track for big bosses (24 Wounds for a 6-life boss)? Boxes of four on the record sheet help.
- Should class bonuses count in full, to keep 4AD's safety at higher levels, or is the extra danger welcome?
- How should the classes without a simple level bonus (barbarian, elf, dwarf, halfling) map in detail?

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the 4AD rulebook.

- **title:** Close Quarters for Four Against Darkness
- **intro:** These rules replace combat in *Four Against Darkness*. Keep everything else from 4AD (dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling) and fight with these rules whenever 4AD says *fight*. You need your own copy of 4AD for its tables and monster stats.
- **base-bonus:** Every bonus starts at +1, plus half your class's 4AD bonus for that roll (§0)
- **armour-threat:** Your **Armour** comes from what you wear (light 1, heavy 2, a shield +1). A monster's **Armour** is half its level, rounded up; its **Threat** is half its level for weird monsters and bosses, and half of its level − 3 for vermin and minions, both rounded up (§0).
- **level-bonus:** **Level bonus.** In 4AD terms, your level bonus for a roll is half (rounded up) of whatever your class adds to it, usually your level: a warrior's goes on attacks, a rogue's on defense, and so on. Add it to that roll; it doesn't count toward the ±3 limit. Any other +1 that 4AD gives counts as 1 edge.
- **attack-bonus:** your **attack bonus** of +1
- **defense-bonus:** your **defense bonus** of +1
- **max-footing:** is 3 at 4AD levels 1–2, 4 at 3–4 and 5 at level 5; +1 in light armour or none
- **starting-footing:** —
- **wounds:** You have half your 4AD life in Wounds, rounded up (§0).
- **death-bonus:** **death bonus** of +1
- **casting:** where 4AD has a spellcaster roll for a spell, make it a Close Quarters roll at +1 plus half the caster's level (rounded up); against a monster, its Armour counts as snags. A spell that simply works in 4AD works here too
- **bestiary-title:** Close Quarters for Four Against Darkness — Bestiary
- **roll-str:** rolls 2d6 + their attack bonus
- **roll-dex:** rolls 2d6 + their defense bonus
- **roll-con:** rolls 2d6 + their death bonus

---

*Four Against Darkness is a game by Andrea Sfiligoi, published by Ganesha Games. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
