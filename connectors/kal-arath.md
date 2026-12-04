# Close Quarters × Kal-Arath (connector, draft)

This connector lets you play *Kal-Arath* with Close Quarters combat. Keep everything else from Kal-Arath: character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and the bestiary. Whenever a fight starts, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of Kal-Arath for its stat blocks and tables. This document only says how to turn them into Close Quarters numbers. To get one stand-alone Kal-Arath rulebook, run `python3 build.py kal-arath` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-kal-arath.md](../build/close-quarters-kal-arath.md).

---

## Which dice?

**Close Quarters and Kal-Arath roll the same dice.** In a fight, every attack, defense and death roll is the Close Quarters roll, 2d6 + a bonus read against 7, and your bonus is your Kal-Arath stat − 1. That is exactly Kal-Arath's own 2d6 + stat, 8 or more, with the same double 6 and double 1. If you prefer, keep rolling 2d6 + stat against 8 and read a total of 7 as a success at a cost. What changes is what happens around the roll: you never roll damage dice, and harm, Footing and Wounds replace HP. Kal-Arath's 2d6 stays as it is for everything outside a fight: checks, the oracle, encounter and travel tables, and morale.

---

## How Kal-Arath combat works (for reference)

- **One roll for everything:** 2d6 + a stat (−1 to +2 at the start), and 8 or more succeeds. Double 6 is a critical, double 1 a critical failure.
- **Player-facing:** you attack with 2d6 + STR (melee) or AGI (missiles), and you dodge each enemy attack with 2d6 + AGI. Enemies hit unless you dodge.
- **Damage dice explode** (once), and **armour subtracts** from every hit: light 1, medium 2, heavy 3. A shield can be sacrificed to stop one hit.
- **Hit points are scarce:** a character starts with d6 + TOU. Enemies have a number of d6 for HP, an armour value, their attacks per round and a morale score.
- **At 0 HP** you roll on the Death and Wounding table.

---

## Characters

| Kal-Arath | Close Quarters |
|---|---|
| A stat (−1 to +3) | **Bonus = the stat − 1.** A +2 stat is a +1 bonus; a −1 stat is −2. |
| Melee attack: STR · missile attack: AGI · spells: INT | **Attack bonus** from that stat. |
| Dodge: AGI | **Defense bonus** = AGI − 1. There's no blocking with STR. |
| TOU for death and endurance | **Death bonus** = TOU − 1. |
| Any other +1 or −1 on a 2d6 roll (a skill, the optional level modifier, outnumbered) | **±1 on the roll**, as in Kal-Arath. |
| Advantage / disadvantage | Advantage / disadvantage (3d6, keep the best or worst two). |
| HP | **Wounds = half the character's HP, rounded up.** |
| Armour: light 1, medium 2, heavy 3 | **Adds to max Footing**, not to Armour: it soaks hits the way Kal-Arath armour does. Your Armour (for defense) is 0. |
| Shield | As in Kal-Arath: sacrifice it to turn one failed defense into a success. |
| Light weapon (d6, roll twice and take the worse) / normal weapon / heavy weapon (roll twice and take the better) / missile | **Light (1) / standard (2) / heavy (3)** harm. Missile weapons are standard. |

**Max Footing:** 3 at levels 1–3, 4 at 4–6, 5 at 7–9, **plus your armour value**, plus the core +1 for a solo hero. Start each fight at your maximum.

> *Example:* a level 1 warrior with STR +2, TOU +1, AGI +1, medium armour, a sword and 7 HP becomes **attack bonus +1, defense bonus 0, death bonus 0, Armour 0, max Footing 3 + 2 + 1 (solo) = 6, Wounds 4, standard weapon (2 harm)**.

---

## Monsters

| Kal-Arath | Close Quarters |
|---|---|
| **HP: nd6** (or a fixed number: divide it by 3.5 and round to get n) | **Threat = n ÷ 2, rounded down.** **Wounds = 3 × n − 1 + armour.** |
| **Armour** (0–3) | **Armour = armour ÷ 2, rounded down**, and **Guard = armour**. |
| **Attack damage** | **Harm 1** for a light or normal attack (d6); **Harm 2** for a heavy attack (roll twice, take the better) or more than one damage die. |
| **Attacks per round** | **Action dice = attacks + 1**, and **+1** more if it has 4 or more HP dice. |
| **Morale** | Unchanged: 2d6 over it, they flee. Check when they lose their leader, half their number, or half a monster's HP to one hit. **N/A** means it never checks. |
| **Specials** (poison, grapple, pack tactics, swoop) | As written. A special that calls for an 8+ check is the same roll (2d6 + the stat − 1, read against 7); one that gives you −2 on a roll gives 2 snags. |

**Action blocks:** use the block of the closest monster in the [bestiary](../bestiary.md) (wolf for pack hunters, skeleton for skeletons, ogre for big brutes), or the **Monster** template from the [Four Against Darkness connector](four-against-darkness.md#action-blocks) (the simulator uses that one).

> *Example:* an enemy with 3d6 HP, leather and shield (armour 2), a sword and two attacks a round becomes **Threat 1, Armour 1, Guard 2, Wounds 10, Harm 1, 3 action dice**. A beast with 4d6 HP, armour 1 and one bite becomes **Threat 2, Armour 0, Guard 1, Wounds 12, Harm 1, 3 action dice**.

---

## The encounter

1. **No initiative roll:** action dice replace it.
2. **Fight** with the Close Quarters round. Kal-Arath's backstab and ambush rules work as surprise: unaware enemies give each PC a free action.
3. **Down:** when your Wounds run out, use the Close Quarters Down roll with your death bonus, or Kal-Arath's own Death and Wounding table if you prefer its injuries.

---

## Abilities

- **Skills** that add to a 2d6 roll add the same to the Close Quarters roll.
- **Spells and pacts** keep their Kal-Arath effects; casting is an action, with the casting roll in the rules' §9. A spell's damage dice become harm the way weapons' do: one die is standard harm (2). *Not simulated.*
- **Fate point:** reroll any one roll, once per session.

---

## Between fights

Footing refills after every fight. Wounds carry over. Kal-Arath's recovery after a fight, and its healing, restore half as many Wounds as they would restore HP (rounded up).

---

## Simulation notes

The simulator compares each fight under plain Kal-Arath combat and under this connector, for one level 1 warrior (STR +2, TOU +1, AGI +1, medium armour, sword, no skills or fate points), with HP rolled (d6 + TOU) or taken at maximum ([`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py), switches `--v05 --kal 2000`, with `--kal-hp max` or `roll`). The enemies are shaped like Kal-Arath stat lines. Win rate and average rounds, 2,000 fights per cell:

| Encounter | Kal-Arath, max HP | Connector, max HP | Kal-Arath, rolled HP | Connector, rolled HP |
|---|---|---|---|---|
| 3 beasts, d6 HP each | 69%, 3.0 | 62%, 2.1 | 54%, 2.6 | 53%, 1.8 |
| 2 thugs, 2d6 HP, armour 1 | 57%, 4.2 | 50%, 3.2 | 45%, 3.4 | 39%, 2.6 |
| 2 wolves, 2d6 HP, 2 attacks | 46%, 2.8 | 40%, 2.2 | 36%, 2.2 | 33%, 1.9 |
| Duelist, 3d6 HP, armour 2, 2 attacks | 38%, 4.0 | 63%, 3.9 | 28%, 3.2 | 51%, 3.4 |
| Big beast, 4d6 HP, armour 1 | 67%, 5.2 | 58%, 3.1 | 51%, 4.5 | 50%, 2.7 |
| Champion, 5d6 HP, armour 2, heavy, 2 attacks | 7%, 3.3 | 12%, 3.2 | 6%, 2.6 | 9%, 2.8 |

- **The connector keeps Kal-Arath's lethality.** Win rates stay within about 10 points of plain Kal-Arath, except for the duelist, and the ordering of threats is the same: a level 1 hero alone is in real danger from almost anything.
- **The same roll.** Because the bonus is the stat − 1, a roll with no edges or snags succeeds exactly as often as in Kal-Arath; the differences come from Threat and Armour, harm, Footing and action dice. With a bonus equal to the stat, the hero won too easily. With the stat − 1 and monster Threat and Armour halved and rounded up, weak monsters were too hard, so they're rounded down.
- **Heavily armoured enemies are easier** under the connector (the duelist: 63% instead of 38%), because Guard soaks once while Kal-Arath armour soaks every hit.
- **Fights are shorter**: about 2–4 rounds instead of 3–5, because harm grows with a good roll.
- **Losses differ in kind:** in plain Kal-Arath every loss here is a trip to the Death and Wounding table (not modelled); under the connector three to four in five losses are deaths, the rest Down and dying or stable.
- **Not simulated:** skills, fate points, spells, shields, the level modifier, criticals and fumbles in plain Kal-Arath, monster specials, Kal-Arath's morale triggers (the simulator uses the core ones), and characters above level 1.

These numbers come from a first pass: the connector's numbers were tuned against a plain-Kal-Arath baseline that leaves out skills and fate, which make real characters sturdier. If your table plays Kal-Arath "pulp" (max HP, a skill or two), compare with the max-HP columns.

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) work in Kal-Arath as written: their stat lines are already Close Quarters numbers, and like Kal-Arath's own enemies they fight a lone hero. Use them alongside the monsters you convert from Kal-Arath's own bestiary (rules, §0), and borrow their action blocks for those.

- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll **STR**, **AGI** or **TOU** (each − 1, as usual).
- **Morale** works as in Kal-Arath: 2d6 over the monster's morale score, it flees.
- **Sleep and charm magic** means Kal-Arath's sorcery that puts minds to sleep or bends them; undead shrug it off.
- **They're as deadly as Kal-Arath's own enemies.** A level 1 hero wins about two fights in three against a pair of wolves or four skeletons, and fewer than half against an orc war band or an owlbear. Pick fights, use the terrain, and run. Never pick a fight with the town guard: two guards and their captain beat a level 1 hero more than four times in five. Talk, bribe, or flee before the whistle blows.

---

## How tough is it?

The simulator ran each bestiary monster against a **Kal-Arath warrior** (STR +2, TOU +1, AGI +1, medium armour, sword, playing well). The "budget" is the biggest group the warrior beats at least 80% of the time; a 0 means even one is a worse bet than that, so check its win rate.

| Monster | Budget, level 1 | Level 3 | Level 5 | Typical fight (level 1) |
|---|---|---|---|---|
| Giant rat | 4 | 6 | 7 | 6 rats: 55%, 3.3 rounds |
| Goblin | 2 | 5 | 6 | 4 goblins: 80%, 2.6 rounds |
| Bandit | 2 | 4 | 5 | 3 bandits: 62%, 3.0 rounds |
| Skeleton | 2 | 4 | 4 | 4 skeletons: 66%, 3.8 rounds |
| Skeleton archer | 2 | 4 | 6 | 3 archers: 62%, 3.7 rounds |
| Giant spider | 2 | 2 | 4 | 2 spiders: 80%, 2.3 rounds |
| Ghoul | 1 | 2 | 4 | 2 ghouls: 79%, 3.4 rounds |
| Wolf | 1 | 2 | 2 | 2 wolves: 62%, 4.0 rounds |
| Giant bat | 1 | 2 | 4 | 2 bats: 71%, 3.7 rounds |
| Harpy | 1 | 1 | 2 | 2 harpies: 49%, 3.5 rounds |
| Boar | 1 | 1 | 2 | 1 boar: 93%, 2.0 rounds |
| Orc | 0 (with a captain) | 0 | 1 | 3 orcs + captain: 44%, 2.3 rounds |
| Black bear | 0 | 1 | 1 | 1 bear: 66%, 2.8 rounds |
| Ogre | 0 | 0 | 1 | 1 ogre: 53%, 3.2 rounds |
| Wraith (silver weapon) | 0 | 0 | 1 | 1 wraith: 63%, 4.9 rounds |
| Owlbear | 0 | 0 | 0 | 1 owlbear: 39%, 3.5 rounds |
| Grizzly bear | 0 | 0 | 0 | 1 grizzly: 48%, 3.3 rounds |
| Giant scorpion | 0 | 0 | 0 | 1 scorpion: 40%, 3.7 rounds |
| Guard (with a captain) | 0 | 0 | 0 | 2 guards + captain: 17%, 2.8 rounds |

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.

---

## Bestiary simulation notes

These numbers come from [`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py) (switches `--v05 --bestiary-host kal`, with `--bestiary` for the fight table and `--budget` for the budget table). The PC is the same warrior as in this connector's simulation notes, with average HP, at Kal-Arath levels 1, 3 and 5. Each cell is 1,000 fights (400 for the budget table). Win rate, then average rounds:

| Encounter | Level 1 | Level 3 | Level 5 |
|---|---|---|---|
| 4 goblins | 80%, 2.6 rounds | 94%, 3.0 | 96%, 2.8 |
| 3 bandits | 62%, 3.0 | 85%, 3.9 | 94%, 3.8 |
| 3 orcs + captain | 44%, 2.3 | 55%, 3.3 | 69%, 3.8 |
| 1 ogre | 53%, 3.2 | 74%, 4.4 | 88%, 4.5 |
| 2 wolves | 62%, 4.0 | 90%, 4.8 | 96%, 4.9 |
| 1 black bear | 66%, 2.8 | 84%, 3.5 | 90%, 3.6 |
| 2 giant spiders | 80%, 2.3 | 95%, 2.7 | 98%, 2.6 |
| 4 skeletons | 66%, 3.8 | 88%, 4.7 | 93%, 4.6 |
| 2 ghouls | 79%, 3.4 | 93%, 4.2 | 98%, 3.9 |
| 1 wraith (silver) | 63%, 4.9 | 74%, 6.1 | 82%, 5.8 |
| 1 owlbear | 39%, 3.5 | 52%, 4.9 | 67%, 5.6 |
| 2 harpies | 49%, 3.5 | 71%, 4.8 | 86%, 5.4 |
| 2 guards + captain | 17%, 2.8 | 29%, 4.3 | 42%, 5.2 |
| 6 giant rats | 55%, 3.3 | 82%, 4.6 | 91%, 4.8 |
| 2 giant bats | 71%, 3.7 | 94%, 4.5 | 98%, 4.0 |
| 3 skeleton archers | 62%, 3.7 | 89%, 4.8 | 97%, 4.6 |
| 1 boar | 93%, 2.0 | 100%, 2.1 | 100%, 2.0 |
| 1 giant scorpion | 40%, 3.7 | 61%, 5.3 | 76%, 5.9 |
| 1 grizzly bear | 48%, 3.3 | 69%, 4.3 | 79%, 4.9 |

- **Level 1 is lethal**, as in Kal-Arath: these are the same encounters a BX fighter in chain and shield wins 76–98% of the time. The Kal-Arath warrior has no shield, fewer Wounds and no Armour (their armour adds to Footing instead).
- **Levels help a lot.** By level 5, most of these fights are won 85% of the time or more; orcs with a captain, the big beasts (owlbear, grizzly, giant scorpion) and the wraith stay dangerous, and the town guard is the worst of all (42% at level 5).
- **Not modelled:** skills, fate points, spells, shields, ambush, flight, and weapons that can't hurt a monster.

---

## Open questions

- Should armour also count toward Armour (to be hit less), not just Footing? Kal-Arath armour never stops a hit, only shrinks it, so this connector says no.
- How should Kal-Arath's crit effects (a weapon's special on double 6) map? Close Quarters criticals are the same double 6, so they could simply add to the critical's double harm.
- Pacts and spells: which spells deal damage, and how much harm should they do?

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the Kal-Arath rulebook.

- **title:** Close Quarters for Kal-Arath
- **intro:** These rules replace combat in *Kal-Arath*. Keep everything else from Kal-Arath (character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and its bestiary) and fight with these rules. You need your own copy of Kal-Arath for its stat blocks and tables.
- **base-bonus:** Your bonus is the stat Kal-Arath would roll, minus 1 (§0)
- **armour-threat:** Your armour adds to Footing instead (§0), so your own **Armour** is 0. A monster's **Armour** is half its Kal-Arath armour, and its **Threat** is half its number of HP dice, both rounded down (§0).
- **level-bonus:** **Level bonus.** Kal-Arath has none, unless you use its optional level modifier: each level you're above or below an enemy is ±1 on your rolls against it. Every other +1 that Kal-Arath would add to a 2d6 roll (a skill, say) adds 1 here too. Neither counts toward the ±3 limit.
- **attack-bonus:** **STR** − 1 (melee) or **AGI** − 1 (missiles)
- **defense-bonus:** **AGI** − 1 (you dodge; there's no blocking)
- **max-footing:** is 3 at levels 1–3, 4 at 4–6 and 5 at 7–9, plus your armour value (light 1, medium 2, heavy 3)
- **starting-footing:** —
- **wounds:** You have half your Kal-Arath HP in Wounds, rounded up (§0).
- **death-bonus:** **TOU** − 1
- **casting:** roll 2d6 + **INT** − 1, the same odds as Kal-Arath's own casting roll. A total of 6 works, at a cost: the caster loses 1 Footing. A failure has whatever consequence Kal-Arath gives a failed casting
- **retreat-bonus:** AGI − 1
- **bestiary-title:** Close Quarters for Kal-Arath — Bestiary
- **roll-str:** rolls STR
- **roll-dex:** rolls AGI
- **roll-con:** rolls TOU

---

*Kal-Arath is a game by Castle Grief. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
