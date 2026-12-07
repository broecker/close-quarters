# Close Quarters × Four Against Darkness (connector, draft)

This connector lets you play *Four Against Darkness* (4AD) with Close Quarters combat. Keep everything else from 4AD: dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling. Whenever 4AD says *fight*, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of 4AD for its tables and monster stats. This document only says how to turn them into Close Quarters numbers.

To get one stand-alone 4AD rulebook, run `python3 build.py four-against-darkness` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-four-against-darkness.md](../build/close-quarters-four-against-darkness.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is a Close Quarters 2d6 roll**: 2d6 + a bonus, read against 7, with the usual critical / success / cost / failure results. You never roll 4AD's single d6 to hit or to defend. 4AD's d6 stays for everything outside those rolls: generating rooms and encounters, reactions, the number of monsters, saves called for by a monster's special rule, morale, and treasure.


How this connector compares with plain 4AD, encounter by encounter: [simulation notes](../simulation-notes.md#four-against-darkness).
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
| No attributes | **Every bonus starts at {{base}}**: attacks, defenses, death rolls and any other check: roll 2d6 and add {{base}}. |
| Class bonus to a roll (usually the character's level) | **Add half of it, rounded up**, to that roll's bonus. A level 1 warrior attacks at +2; a level 3 rogue defends at +3; and so on, for every roll 4AD gives a class bonus. This replaces the Close Quarters level bonus. |
| Any other +1 on a 4AD roll (an item, a racial bonus against certain foes) | **+1 edge** on the 2d6 roll. |
| Roll several dice and keep the best, or a reroll | **Advantage** (roll 3d6, keep the best two), or reroll the 2d6. |
| Life points | {{wounds}} A level 1 warrior with 7 life can take 4 Wounds. Recalculate when life goes up. |
| One action per character each turn | **2 action dice**, as for every Close Quarters PC (rules, §2). That isn't two attacks: each weapon attacks once a round, so the second die goes on moving, Aid, Recover, Set Up or Withdraw. |
| Level | **Max Footing** {{max-footing}}. No solo bonus: you're running a party. |
| Light weapon / hand weapon / two-handed weapon | **Light (1) / standard (2) / heavy (3)** harm. Bows and slings: standard. |
| Light armour / heavy armour / shield | **Armour:** {{armour-values}}. |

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
| **Morale** | 4AD's own: once, when more than half are gone, d6 1–3 they flee | 4AD's own: once, when it has taken more than half its Wounds, d6 1–3 it flees |

- **Fight to the death:** never checks morale.
- **Special rules** (gaze attacks, poison, regeneration, breath weapons) work as 4AD describes. Where a special rule calls for a save, use 4AD's save as written, on a d6. Where it triggers "on its turn", use its Act 6.
- **Undead and immunities** carry over unchanged.

> *Example:* a group of five level 4 minions becomes two squads (2 and 3): **Threat 1, Armour 2, Guard 1, Wounds 1, Harm 1**. A level 5 boss with 6 life and 2 attacks becomes **Threat 3, Armour 3, Guard 2, Wounds 24, Harm 2, 3 action dice**. If it's an ogre-sized brute, Harm 3 and 4 dice.

### Action blocks

Use the block of the closest monster in the [bestiary](../bestiary.md) (wolf for pack animals, skeleton for skeletons, ogre for big brutes, and so on). For everything else, use one of these four templates. The tricks (Gain Guard, Crowd, Harry, Shove, Slam, Roar, Held, Finisher) are defined in the bestiary's toolbox.

| Act | Vermin | Minion | Monster | Brute (bigger than a human) |
|---|---|---|---|---|
| **1** | Crowd | Gain Guard | Gain Guard; you're knocked out of position | Roar and Crowd |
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
- **Spells** keep their 4AD effects; casting is an action. Against weird monsters and bosses, {{boss-life}}, so a spell that takes 2 life deals 8 harm. A spell that kills minions takes out that many squad members.
- **Healing magic** on characters: {{healing}}.

---

## Experience and treasure

Keep 4AD's experience and treasure rules unchanged: a fight counts toward XP rolls and levels exactly as the same encounter would in plain 4AD, and its treasure is rolled the same way. Wherever 4AD asks whether a monster was beaten, one that fled on a failed morale check or surrendered counts (§11).

---

## Between fights

Footing refills after every fight. Wounds carry over between fights like 4AD life, and heal the way 4AD life does: 2 life of healing = 1 Wound (round up), so a potion that heals d6 life heals half that many Wounds. Death and dying use the Close Quarters Down roll: 2d6 + 1.

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) are written for one hero on their own. A 4AD party is three or four characters, so use them like this:

- **Groups** (goblins, bandits, orcs, guards, cultists and their priest, fishmen, skeletons, skeleton archers, zombies, wolves, boars, giant rats, giant bats, ghouls, giant spiders, harpies, gargoyles) work as written: treat them as vermin or minions, in squads (rules, §8). A party handles about **twice as many** as a lone hero; the table below has the numbers.
- **Monsters that fight alone** (the ogre, black bear, grizzly bear, giant scorpion, owlbear, wraith, mummy, giant python and troll) are **bosses** for a party: multiply their **Wounds by one less than the number of characters** (× 3 against four, × 2 against three) and give them **+2 action dice, up to 4**. Against four characters an ogre has 33 Wounds and 4 dice, and an owlbear 42 Wounds and 4 dice; against three, 22 and 28. That puts most of them about level with a 4AD level 5 boss. The grizzly is a little worse, and the owlbear is the worst thing a level 1 party can meet.
- **The bosses** (young dragon, hydra, vampire) are built for a party. Use the dragon as written. Give the hydra one more head for each character beyond two (6 heads against three characters, 7 against four). Give the vampire the boss rule above for its first phase; its bats stay as written.
- **The ochre jelly isn't a boss:** it divides into a crowd of jellies on its own, so use it as written, like a group.
- **Swarms** (rats, bats, insects) work as written: they're 4AD vermin, one monster per swarm. Use a large swarm against a party.
- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll 2d6 + the attack, defense or death bonus.
- **Morale:** use the morale scores with the core rule (2d6 over the score, they flee), or 4AD's own morale roll if you prefer. *Never* still means never.
- **4AD's own monsters** convert with the tables in the rules' §0; borrow a bestiary action block for any of them.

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

The [build](../BUILD.md) puts these into the core rules' slots to make the 4AD rulebook.

- **title:** Close Quarters for Four Against Darkness
- **intro:** These rules replace combat in *Four Against Darkness*. Keep everything else from 4AD (dungeon generation, room contents, reactions, treasure, traps, quests, spells and levelling) and fight with these rules whenever 4AD says *fight*. You need your own copy of 4AD for its tables and monster stats.
- **base-bonus:** Every bonus starts at {{base}}, plus half your class's 4AD bonus for that roll (§0)
- **armour-threat:** Your **Armour** comes from what you wear ({{armour-values}}). A monster's **Armour** is half its level, rounded up; its **Threat** is half its level for weird monsters and bosses, and half of its level − 3 for vermin and minions, both rounded up (§0).
- **level-bonus:** **Level bonus.** In 4AD terms, your level bonus for a roll is half (rounded up) of whatever your class adds to it, usually your level: a warrior's goes on attacks, a rogue's on defense, and so on. Add it to that roll. Any other +1 that 4AD gives counts as 1 edge.
- **attack-bonus:** your **attack bonus** of {{base}}
- **defense-bonus:** your **defense bonus** of {{base}}
- **max-footing:** is 3 at 4AD levels 1–2, 4 at 3–4 and 5 at level 5; +1 in light armour or none
- **starting-footing:** —
- **wounds:** You can take half your 4AD life in Wounds, rounded up.
- **death-bonus:** **death bonus** of {{base}}
- **casting:** where 4AD has a spellcaster roll for a spell, make it a Close Quarters roll at {{base}} plus half the caster's level (rounded up); against a monster, its Armour counts as snags. A spell that simply works in 4AD works here too
- **bestiary-title:** Close Quarters for Four Against Darkness — Bestiary
- **roll-str:** rolls 2d6 + their attack bonus
- **roll-dex:** rolls 2d6 + their defense bonus
- **roll-con:** rolls 2d6 + their death bonus

- **example-bonus:** > *Example:* Wren, a level 1 warrior, attacks a level 3 minion (Armour 2) from higher ground. Her bonus is +1, and her class bonus (half her level, rounded up) adds 1 more. She has 1 edge and 2 snags, a net of −1, so she rolls 2d6 + 1 + 1 − 1 = 2d6 + 1. At level 3 her class bonus would be +2, making it 2d6 + 2.
- **example-attack:** > *Example:* Brakka, a level 1 warrior with a hand weapon, makes a Heavy Strike against a level 5 boss (Armour 3, Guard 2, Wounds 24) that she flanked earlier in the round, and Presses 1 Footing. Her roll adds up like this:
  > - **Attack bonus:** +1, like every 4AD character's.
  > - **Class bonus:** +1, half her level (1), rounded up; warriors add it to attacks.
  > - **Edges and snags:** 1 edge for the flank, 3 snags for the boss's Armour 3: a net of −2.
  > - **Press:** +1 for the 1 Footing she spends.
  > - **Step:** a Heavy Strike rolls with advantage (3d6, keep the best two), and costs 1 more Footing.
  >
  > So she rolls 2d6 + 1 (attack bonus) + 1 (class bonus) − 2 (edges and snags) + 1 (Press) = 2d6 + 1, with advantage: 5, 4 and 2. She keeps the 5 and 4, a total of 10, three over 7. That's 2 harm for the hand weapon plus 3 for the margin: 5 harm. The boss's Guard soaks 2, and it takes 3 Wounds, most of one 4AD life (4 Wounds). The strike cost her 2 Footing in all.
- **example-defense:** > *Example:* The same boss is an ogre-sized brute (Threat 3, Harm 3), and it makes a heavy attack on Brakka, so she defends with disadvantage. Her bonus is +1, and her Armour 2 (light armour and a shield) against its Threat 3 nets 1 snag: 2d6 + 0. She rolls 6, 4 and 2, keeps the 4 and 2, and totals 6: a success at a cost. She takes the Wager, hoping for a clean block. Tails: a failure. That's 3 + 1 for the heavy attack = 4 harm. Her last 2 Footing soak 2, and she takes 2 Wounds. A heavy hit from a larger attacker wounded her, so she rolls a d6 injury, and gets a broken arm. She's now In Debt, so she can't take the Wager again until the debt comes due.
- **example-footing:** > *Example:* Wren is a level 1 rogue in light armour with 4 life. Her maximum Footing is 3 + 1 for light armour = 4, with no solo bonus since she's in a party, and she can take 2 Wounds, half her life. A goblin's stab that gets through takes 1 Footing; she doesn't take a Wound until her Footing is gone.
- **example-of-play:** > *Example of play: the party vs. a boss.* A level 1 party meets a level 5 boss, an ogre-sized brute with 6 life and 2 attacks: **Threat 3, Armour 3, Guard 2, Wounds 24, Harm 3, 4 action dice**, with the Brute block (§0). Brakka the warrior (hand weapon, light armour and a shield: Armour 2, Footing 4, Wounds 4) attacks at 2d6 + 1 + 1 − 3 = 2d6 − 1 and defends at 2d6 + 1 + 2 − 3 = 2d6 + 0. Wren the rogue (light weapon, light armour: Armour 1, Footing 4, Wounds 2) attacks at 2d6 + 1 − 3 = 2d6 − 2 and defends at 2d6 + 1 + 1 + 1 − 3 = 2d6 + 0. A cleric and a wizard make up the party.
  > - **Round 1:** The boss rolls 1, 3, 5 and 5. In Act 1 it **roars and crowds in** (Guard 3), and the Roar puts a snag on the party's next defense. Its Act 3 light attack goes at Wren: advantage for the light attack, a snag for the Roar, and she keeps 6 and 3 for an 8: dodged. In Act 4 Brakka's Standard Strike totals 7, for 2 harm, all soaked by its Guard. Even so, the boss was hurt before Act 5, so both its **heavy attacks are disrupted**. In the same act, the wizard casts an attack spell at 2d6 + 1 + 1 − 3 = 2d6 − 1 and totals 7; a spell that takes 1 life deals 4 harm, and its last point of Guard soaks 1. *Boss: 3 of 24 Wounds taken, Guard 0.*
  > - **Round 2:** The boss rolls 2, 4, 4 and 6. The cleric readies **Aid**. In Act 2 the boss **Slams** Brakka; she rolls 2d6 + 2 and keeps her feet. In Act 4 it swings at both of them. Wren dodges. For Brakka, the cleric spends her Aid: one step up, so Brakka defends with advantage, keeps 4 and 2, and totals 6, at a cost. The graze costs her 1 Footing. Then Wren's Standard Strike comes up 6 and 5, 9 after her −2: two over 7, so 1 + 2 = 3 harm, and Brakka's 7 adds 2 more. Hurt again before Act 6, the boss loses its finisher. *Boss: 8 of 24 Wounds taken. Brakka: Footing 3.*
  > - **Round 3:** The boss rolls 5, 5, 6 and 6: everything heavy. The party has to hurt it first. Wren's Light Strike in Act 3 misses (she loses 1 Footing), but Brakka's Standard Strike in Act 4 shows 6 and 5, a 10: 5 harm, and all four heavy attacks are lost. *Boss: 13 of 24 Wounds taken,* more than half, so in the Retreat phase it checks 4AD's morale: a 2 on the d6, and **it flees.** *3 rounds, nobody hurt beyond Footing and a graze; the boss counts as beaten (§11).*

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **base:** +1
- **armour-values:** light 1, heavy 2, a shield +1
- **boss-life:** 1 life = 4 harm
- **healing:** 2 life heal 1 Wound (round up)

**For the play aid:**

- **aid-game:** 4AD play aid
- **aid-bonuses:** **Every bonus starts at {{base}}.** **Level bonus:** half (rounded up) of whatever your 4AD class adds to that roll, usually your level. Any other 4AD +1 is 1 edge.

  {{armour-threat}}
- **aid-footing:** **Max Footing** {{max-footing}} · no solo bonus (you're a party) · surprised 0
- **aid-wounds:** {{wounds}} Healing: {{healing}}. Against weird monsters and bosses, {{boss-life}}.
- **aid-abilities-title:** Spells & surprise
- **aid-abilities:** | Spells | Keep their 4AD effects. Casting is an action; lost if you take a Wound earlier in the round. Against weird monsters and bosses, {{boss-life}} |
  | Casting rolls | {{casting}} |

---

*Four Against Darkness is a game by Andrea Sfiligoi, published by Ganesha Games. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
