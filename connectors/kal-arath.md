# Close Quarters × Kal-Arath (connector, draft)

This connector lets you play *Kal-Arath* with Close Quarters combat. Keep everything else from Kal-Arath: character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and the bestiary. Whenever a fight starts, use the [Close Quarters core rules](../rules.md) and [play aid](../play-aid/play-aid.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of Kal-Arath for its stat blocks and tables. This document only says how to turn them into Close Quarters numbers. To get one stand-alone Kal-Arath rulebook, run `python3 build.py kal-arath` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-kal-arath.md](../build/close-quarters-kal-arath.md).

---

## Which dice?

**Close Quarters and Kal-Arath roll the same dice.** In a fight, every attack, defense and death roll is 2d6 + a bonus read against 7, and your bonus is your Kal-Arath stat − 1: exactly Kal-Arath's 2d6 + stat, 8 or more, with the same double 6 and double 1. (If you prefer, roll 2d6 + stat against 8, and read a total of 7 as a success at a cost.) What changes is around the roll: no damage dice, and harm, Footing and Wounds replace HP. Kal-Arath's 2d6 stays as it is outside a fight. How this compares with plain Kal-Arath: [simulation notes](../simulation-notes.md#kal-arath).

---

## How Kal-Arath combat works (for reference)

- **One roll for everything:** 2d6 + a stat (−1 to +2 at the start), and 8 or more succeeds. Double 6 is a critical, double 1 a critical failure.
- **Player-facing:** you attack with 2d6 + STR (melee) or AGI (missiles), and you dodge each enemy attack with 2d6 + AGI. Enemies hit unless you dodge.
- **Damage dice explode** (once), and **armour subtracts** from every hit: light 1, medium 2, heavy 3. A shield can be sacrificed to stop one hit.
- **Hit points are scarce:** a character starts with d6 + TOU. Enemies have a number of d6 for HP, an armour value, their attacks per round and a morale score.
- **At 0 HP** you roll on the Death and Wounding table.

---

## Characters

The play aid prints these numbers (page 2); here's where they come from.

- **Bonus = the stat − 1.** **Attack:** STR (melee) or AGI (missiles). **Defense:** dodge with **AGI − 1**, or block with **STR − 2**; only a block can riposte. **Death:** TOU. Spells: INT.
- **Level bonus:** none. Don't use Kal-Arath's optional level modifier: levels already raise your Footing and Wounds, and +1 a level makes fights far too easy. A skill or any other +1 on a 2d6 roll adds 1, as in Kal-Arath.
- **Armour** ({{armour-values}}) adds to your **max Footing** instead, and soaks hits the way Kal-Arath armour does. Your own Armour, on defense, is 0. **Shield:** {{shield}}.
- **Weapons:** light **1** harm · normal **2** · heavy **3** · missile weapons **2**.
- **Max Footing** {{max-footing}}, +1 for a solo hero. **Recover** gives back {{recover-gain}} Footing: agile heroes catch their balance faster.
- **Wounds:** {{wounds}}

> *Example:* a level 1 warrior with STR +2, TOU +1, AGI +1, medium armour, a sword and 7 HP has **attack +1, defense 0 (dodging with AGI − 1, or blocking with STR − 2), death 0, Armour 0, Footing 3 + 2 + 1 (solo) = 6, Wounds 4**.

---

## Monsters

| Kal-Arath | Close Quarters |
|---|---|
| **HP: nd6** (a fixed number ÷ 3.5, rounded, gives n) | **Threat = n ÷ 2**, rounded down. **Wounds = 3 × n − 1 + armour** |
| **Armour** 0–3 | **Armour = armour ÷ 2**, rounded down; **Guard = armour** |
| **Damage** | **Harm 1** for a light or normal attack; **Harm 2** for a heavy one, or more than one damage die |
| **Attacks per round** | **Action dice = attacks + 1**; +1 more with 4 or more HP dice |
| **Morale** | Unchanged: 2d6 over it, they flee. Check when they lose their leader, half their number, or half a monster's HP to one hit. N/A: never |
| **Specials** | As written. An 8+ check is the same roll (2d6 + stat − 1, against 7); −2 on a roll is 2 snags |

For action blocks, use the closest monster in the [bestiary](../bestiary.md), or the Monster template from the [4AD connector](four-against-darkness.md#action-blocks).

> *Example:* an enemy with 3d6 HP, armour 2, a sword and two attacks a round is **Threat 1, Armour 1, Guard 2, Wounds 10, Harm 1, 3 dice**. A beast with 4d6 HP, armour 1 and one bite is **Threat 2, Armour 0, Guard 1, Wounds 12, Harm 1, 3 dice**.

---

## The encounter

1. **No initiative roll:** action dice replace it.
2. Kal-Arath's **backstab and ambush** rules work as surprise: unaware enemies give each PC a free action.
3. **Down:** use the Close Quarters Down roll, or Kal-Arath's Death and Wounding table if you prefer its injuries.

---

## Abilities

- **Skills** that add to a 2d6 roll add the same here.
- **Spells and pacts** keep their Kal-Arath effects; casting is an action. A spell's damage die is standard harm (2). *Not simulated.*
- **Fate point:** reroll any one roll, once per session.

---

## Experience and treasure

Keep Kal-Arath's rules: a fight earns what the same fight would in plain Kal-Arath, and loot comes from its own tables and oracle. Count every defeated monster (§9), including those that fled or surrendered.

---

## Between fights

Footing refills after every fight. Wounds carry over. Kal-Arath's recovery and healing heal half as many Wounds as they would restore HP, rounded up.

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) work in Kal-Arath as written: their stat lines are already Close Quarters numbers, and like Kal-Arath's own enemies they fight a lone hero. Use them alongside the monsters you convert from Kal-Arath's own bestiary (rules, §1), and borrow their action blocks for those.

- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll **STR**, **AGI** or **TOU** (each − 1, as usual).
- **Morale** works as in Kal-Arath: 2d6 over the monster's morale score, it flees.
- **Sleep and charm magic** means Kal-Arath's sorcery that puts minds to sleep or bends them; undead shrug it off.
- **They're as deadly as Kal-Arath's own enemies.** A level 1 hero wins nearly three fights in four against a pair of wolves or four skeletons, a little under half against an orc war band, and almost never against an owlbear. Pick fights, use the terrain, and run. Never pick a fight with the town guard: two guards and their captain beat a level 1 hero more than three times in four. Talk, bribe, or flee before the whistle blows.

---

## How tough is it?

The [simulator](../simulation-notes.md#the-bestiary-against-a-kal-arath-warrior) ran each bestiary monster against a **Kal-Arath warrior** (STR +2, TOU +1, AGI +1, medium armour, sword, playing well). The "budget" is the biggest group the warrior beats at least 80% of the time; a 0 means even one is a worse bet than that, so check its win rate.

| Monster | Budget, level 1 | Level 3 | Level 5 | Typical fight (level 1) |
|---|---|---|---|---|
| Giant rat | 4 | 6 | 7 | 6 rats: 66%, 3.0 rounds |
| Goblin | 4 | 5 | 6 | 4 goblins: 80%, 2.4 rounds |
| Skeleton archer | 2 | 4 | 5 | 3 archers: 71%, 3.4 rounds |
| Skeleton | 2 | 4 | 4 | 4 skeletons: 69%, 3.3 rounds |
| Zombie | 2 | 4 | 4 | 4 zombies: 69%, 4.3 rounds |
| Bandit | 2 | 4 | 4 | 3 bandits: 66%, 2.7 rounds |
| Giant spider | 2 | 2 | 4 | 2 spiders: 80%, 2.1 rounds |
| Ghoul | 1 | 2 | 4 | 2 ghouls: 79%, 3.0 rounds |
| Giant bat | 1 | 2 | 4 | 2 bats: 72%, 3.1 rounds |
| Fishman | 1 | 2 | 4 | 3 fishmen: 48%, 3.7 rounds |
| Boar | 1 | 2 | 2 | 1 boar: 93%, 1.7 rounds |
| Wolf | 1 | 2 | 2 | 2 wolves: 70%, 3.2 rounds |
| Harpy | 1 | 1 | 2 | 2 harpies: 52%, 3.0 rounds |
| Mummy | 0 | 1 | 1 | 1 mummy: 52%, 6.6 rounds |
| Gargoyle | 0 | 1 | 1 | 2 gargoyles: 24%, 5.5 rounds |
| Cultist | 0 (with a priest) | 0 | 2 | 3 cultists + priest: 27%, 2.3 rounds |
| Wraith (silver weapon) | 0 | 0 | 1 | 1 wraith: 70%, 4.5 rounds |
| Orc | 0 (with a captain) | 0 | 1 | 3 orcs + captain: 46%, 2.0 rounds |
| Ogre | 0 | 0 | 0 | 1 ogre: 50%, 3.8 rounds |
| Black bear | 0 | 0 | 0 | 1 bear: 48%, 3.0 rounds |
| Grizzly bear | 0 | 0 | 0 | 1 grizzly: 31%, 3.1 rounds |
| Giant scorpion | 0 | 0 | 0 | 1 scorpion: 30%, 3.4 rounds |
| Giant python | 0 | 0 | 0 | 1 python: 29%, 3.7 rounds |
| Guard | 0 (with a captain) | 0 | 0 | 2 guards + captain: 22%, 2.5 rounds |
| Owlbear | 0 | 0 | 0 | 1 owlbear: 19%, 2.7 rounds |
| Troll | 0 | 0 | 0 | 1 troll: 8%, 2.9 rounds |
| Ochre jelly | 0 | 0 | 0 | 1 ochre jelly: 7%, 4.8 rounds |

The bears, the giant scorpion, the giant python, the troll, the ochre jelly and the owlbear are beyond a lone warrior at any of these levels (an owlbear or a troll wins nine times in ten even against level 5): meet them with companions, or run. A cult with its priest is worse than it looks, too: Word of Pain gets past Footing, and a level 1 warrior has only 4 Wounds. The bosses (young dragon, hydra, vampire) are for a band of heroes: a lone warrior at level 5 beats the dragon almost never, the vampire 6% of the time and the hydra 20%.

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the Kal-Arath rulebook and play aid.

- **title:** Close Quarters for Kal-Arath
- **intro:** These rules replace combat in *Kal-Arath*. Keep everything else from Kal-Arath (character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and its bestiary) and fight with these rules. You need your own copy of Kal-Arath for its stat blocks and tables.
- **attack-bonus:** **STR** − 1 (melee) or **AGI** − 1 (missiles)
- **defense-bonus:** **AGI** − 1 to dodge, or **STR** − 2 to block
- **death-bonus:** **TOU** − 1
- **retreat-bonus:** AGI − 1
- **recover-gain:** d6 + AGI (at least 1)
- **casting:** Roll 2d6 + **INT** − 1, the same odds as Kal-Arath's own casting roll. A total of 6 works, at a cost: the caster loses 1 Footing. A failure has whatever consequence Kal-Arath gives it
- **bestiary-title:** Close Quarters for Kal-Arath — Bestiary
- **roll-str:** rolls STR
- **roll-dex:** rolls AGI
- **roll-con:** rolls TOU
- **example-attack:** > *Example:* Brakka, a level 1 warrior with STR +2 and a sword, makes a Heavy Strike at a beast with 4d6 HP and armour 1 (Armour 0, Guard 1, Wounds 12) that she flanked earlier in the round, and Presses 1 Footing. Her bonus is +1 (STR − 1) + 1 (flank) + 1 (Press) = +3, with advantage. She rolls 5, 4 and 2 and keeps the 5 and 4: 12, five over 7. That's 2 harm for the sword and 5 for the margin. Guard soaks 1, and the beast takes 6 Wounds, half of what it can take. The strike cost her 2 Footing.
- **example-defense:** > *Example:* A champion with a heavy blade and 5d6 HP (Threat 2, Harm 2) makes a heavy attack on Brakka, so she blocks with disadvantage, at 0 (STR − 2) + 0 (Armour: hers went into Footing) − 2 (Threat) = −2. She rolls 6, 6 and 2 and keeps the 6 and 2: 6, a graze. She takes the Wager, hoping for a clean block. Tails: a failure, for 2 + 1 (heavy) = 3 harm. Her last point of Footing soaks 1, and she takes 2 Wounds. A heavy hit wounded her, so she rolls a d3 injury (the champion is no bigger than she is): Bleeding. She's In Debt now.
- **example-round:** **Brakka** is a level 1 warrior on her own: STR +2, AGI +1, TOU +1, a sword and medium armour, so attack +1, defense 0 (she blocks, with STR − 2), Armour 0, Footing 6 and 4 Wounds. Two **orcs** and two **goblins** from the bestiary rush her: two squads, one die each. Orcs: Threat 1, Armour 2, Guard 0, Wounds 1, Harm 1, morale 8. Goblins: Threat 0, Armour 2, Guard 1, Wounds 1, Harm 1, morale 7.

  **Set.** Brakka commits first: one die on **2** (Dash, to Reposition), one on **4** (Standard Strike). Then she rolls the squads' dice: orcs **5**, an Overhead Smash; goblins **4**, a Spear.

  **Act 2.** She Repositions. It's the fight's first, so she rolls for terrain: a 2, open ground. She **flanks** the orcs: +1 edge on her next attack against them.

  **Act 4.** Monsters act first. Both goblins thrust their spears: one defense roll, with pile-on. She blocks at 2d6 + 0 (STR − 2) + 0 (Armour) − 0 (Threat) − 1 (pile-on) = **2d6 − 1**. She rolls 4 and 3, a 6: a graze, and 1 Footing soaks it.

  Then her Strike goes at the orcs, to stop the Smash: 2d6 + 1 (STR − 1) − 2 (Armour) + 1 (flank) = **2d6 + 0**. She rolls 4 and 2, a 6: a graze. She **takes the Wager**: heads, a success. That's **2 harm**: the first orc (Guard 0, Wounds 1) falls, and **1 cuts through** to the second, who falls too. Brakka is now **In Debt**.

  **Act 5.** No orcs are left to Smash. (Had one survived, the harm to its squad would have **disrupted** it.)

  **Retreat.** Half their number is down, Kal-Arath's morale trigger: the goblins roll 9 against their 7, and **flee**.

  **End.** One round: two orcs down, two goblins gone, and Brakka on 5 Footing. Her next failure, even next fight, forces a flip.

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **armour-values:** light 1, medium 2, heavy 3
- **shield:** sacrifice it to turn one failed defense into a success
- **max-footing:** is 3 at levels 1–3, 4 at 4–6 and 5 at 7–9, plus your armour value ({{armour-values}})
- **wounds:** half your Kal-Arath HP, rounded up.

**For the play aid:**

- **aid-game:** Close Quarters for Kal-Arath
- **aid-bonuses:** **Bonus = your stat − 1:** the same odds as Kal-Arath's 2d6 + stat, 8+. Skills and other +1s add 1; no level bonus.

  **Defense:** dodge with AGI − 1, or block with **STR − 2**. **Armour 0:** your armour adds to max Footing instead. **Shield:** {{shield}}.
- **aid-footing:** **Max Footing** {{max-footing}} · +1 solo hero · surprised: 0
- **aid-wounds:** **Wounds:** {{wounds}}
- **aid-abilities-title:** Sorcery, fate and surprise
- **aid-abilities:** | | |
  |---|---|
  | Spells | Casting is an action; **lost if you take a Wound earlier in the round**. {{casting}} |
  | Fate point | Reroll any one roll, once per session |

---

*Kal-Arath is a game by Castle Grief. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
