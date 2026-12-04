# Close Quarters — Simulation notes

What the simulator found, for the core rules, the bestiary and each connector. Every number here comes from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) unless it says otherwise; [BUILD.md](BUILD.md) explains how to run it. The simulator plays the current rules only. The rules themselves are in [rules.md](rules.md), the monsters in [bestiary.md](bestiary.md), and the things still to decide in [open-questions.md](open-questions.md).

---

## Core rules (v0.6)

The simulator ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py)) runs these rules (the 2d6 core, with Cut through). These findings come from simulated BX characters; the sections below have the numbers for each connector and for the bestiary.

- **Why 2d6.** A d20 gives every result the same chance, so a +1 is worth the same 5% everywhere. On 2d6 most rolls land near 7: a +1 is worth 14–17% in the middle and much less at the edges, so a good fighter is reliable and a long shot stays a long shot. A total of 6 (the cost band) comes up about one roll in seven, close to the d20's three in twenty.
- **The conversion.** The 2d6 numbers were tuned so that fights come out about as they did on the d20. An ability score of 10–11 gives +0, and each 2 points more give +1. Armour, Threat, edges and snags are about half their d20 size (rounded up), and the limit is ±3. Press, flanking and footwork are worth 1 each, and harm grows by 1 for every point over 7. A solo level 1 fighter in chain and shield wins 95% against 2 wolves, 81% against 3 orcs and a captain, 89% against an ogre and 49% against two ogres (on the d20: 95%, 82%, 82% and 40%). Level bonuses come more slowly than on the d20 (see the BX connector), because a +1 on 2d6 is worth more.
- **Fights last about 3–5 rounds**, as before.
- **Skill counts a little more.** Smart play beats simple play by about 9 points against 3 orcs and a captain, against about 3 on the d20: edges and snags, and so positioning and Press, matter more on a curve.
- **Criticals are rarer and fixed.** Double 6 and double 1 each come up once in 36 rolls (about once in 14 with advantage), whatever the bonus. On the d20, a critical meant rolling exactly the TN.

### Spells

Magic is the most host-dependent part of any game, so these are BX tests of **when** a spell goes off, not rules yet (switches `--cast`, `--mu-spell`, `--mm-at-will`, `--mm-harm`). A solo level 1 magic-user, smart play, 800 fights per cell; win %:

| Magic-user | 2 wolves | 3 orcs + captain | 1 ogre | 2 ogres |
|---|---|---|---|---|
| Sleep, any act (cast on Act 2; current rule) | 98% | 97% | 97% | 80% |
| Sleep, Act 3 (like a Light Strike) | 93% | 86% | 90% | 69% |
| Sleep, Act 5, 1 Footing, spoiled by any harm (like a Heavy Strike) | 77% | 46% | 65% | 33% |
| One Magic Missile per fight (any timing) | 42–44% | 22–25% | 32–35% | 4–7% |
| At-will Magic Missile, Act 3, 1 harm | 58% | 23% | 46% | 6% |
| At-will Magic Missile, Act 3, 2 harm | 73% | 50% | 67% | 17% |
| No spells | 42% | 24% | 35% | 6% |
| *Fighter in chain and shield* | *95%* | *85%* | *88%* | *49%* |

- **Light Strike timing is a mild cost:** about 2% of Sleeps are spoiled, and Sleep still ends most fights in round 1. **Heavy Strike timing** spoils 16% and makes the magic-user weaker than the fighter. Most of that cost is the timing: Act 5 and spoiled by harm, without the Footing cost, comes out within a few points.
- **In a party** (a fighter and a magic-user against 6 orcs + captain / 2 ogres): Sleep wins 99% / 98% on any act, 96% / 94% on Act 3, 83% / 78% on Act 5, against 78% / 69% without spells.
- **Magic Missile** at level 1 is one 2-harm hit per fight, worth nothing measurable whatever the timing. At levels 4–7 (2–3 casts, 2 missiles at 7+), Act 3 timing costs 0–7 points and Act 5 timing 15–27.
- **An at-will Magic Missile** needs 2 harm to matter; at 1 harm the orc captain's Guard soaks it and fights drag.

### Earlier findings (v0.4, d20)

These come from the d20 version, which the simulator no longer plays: to re-run them, check out commit `ea9642e` and use the switches `--v04b --overflow`. The 2d6 core was tuned to match it, so they should still hold, but they haven't been re-run.

- Random play wins 5–35%. Smart play beats simple play by 7–16 points in hard fights. Most of that comes from targeting, positioning, the timing of Recover, and Pressing for kills.
- **Magic-users** with their spells win 83–100% of these fights, usually in round 1. Without spells they win 22–54%, so they're deliberately squishy.
- **Strike types:** always using Light Strikes is the weakest choice (14–82%). Standard and Heavy Strikes are about equal, and Heavy Strikes end fights about a round sooner. Disruption is worth 0–3 points; it's a small edge, not a dominant one.
- **Recover:** with the old +2 Footing, a level 1 fighter wins 70% against 3 orcs + captain. With "max Footing *or* bind a wound" it's 83%, and with "max *and* bind" 85%.
- **Footing** decides fights, because it's what keeps you standing. Across eight tested versions, *how* you spend Footing was worth only a few points, and simple rules of thumb capture most of it. The depth comes from targeting, positioning and timing instead.
- **The Wager** (`--wager-study` in the same commit, 2,000 fights per case, debt carried between fights). Three rules were tested for taking the Wager while In Debt. With the **Wager locked** (this rule), a level 1 fighter wins 83% against 3 orcs + captain and owes about 0.5 flips after a fight. **Free Wagers** (debt doesn't stack) drop that to 79%. **Stacking debt** (each Wager owes one forced flip) gives 80%, but the debt runs away, to 7–13 owed flips, because debt is only paid on failures and a winning character rarely fails. Stacking with a cap of 2 matches the locked Wager, at the cost of tracking a counter.
- **Cut through** shortens fights against squads of 1-Wound monsters without changing who wins: 4 skeletons go from 7.2 rounds to 5.1, 4 goblins from 3.5 to 2.8, and win rates move by 1–3 points.

---

## The bestiary against a BX fighter

Cut through keeps fights against hordes of 1-Wound monsters quick without changing who wins: in the d20 version's simulations, 4 skeletons went from 7.2 rounds to 5.1, and 4 goblins from 3.5 to 2.8, while win rates moved by 1–3 points. All the numbers in this document include it.

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary` for the fight table and `--budget` for the budget table). The PC is a smart solo fighter: STR 13+, a sword, chain and shield. Each cell is 1,000 fights (400 for the budget table). Win rate, then average rounds:

| Encounter | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 4 goblins | 97%, 2.8 rounds | 99%, 2.8 | 100%, 2.2 |
| 3 bandits | 96%, 3.5 | 98%, 3.3 | 100%, 2.8 |
| 3 orcs + captain | 82%, 3.2 | 88%, 3.2 | 97%, 2.4 |
| 1 ogre | 88%, 3.8 | 94%, 3.7 | 98%, 3.0 |
| 2 wolves | 96%, 3.8 | 99%, 3.5 | 100%, 2.9 |
| 1 black bear | 94%, 2.7 | 96%, 2.7 | 99%, 2.1 |
| 2 giant spiders | 97%, 2.5 | 99%, 2.4 | 100%, 2.0 |
| 4 skeletons | 93%, 4.2 | 97%, 4.1 | 100%, 3.1 |
| 2 ghouls | 97%, 3.5 | 99%, 3.5 | 100%, 2.6 |
| 1 wraith (silver) | 91%, 5.3 | 95%, 5.1 | 99%, 3.5 |
| 1 owlbear | 76%, 4.0 | 81%, 4.1 | 95%, 3.5 |
| 2 harpies | 87%, 3.8 | 94%, 3.8 | 99%, 2.9 |
| 2 guards + captain | 78%, 4.8 | 85%, 4.6 | 98%, 3.6 |
| 6 giant rats | 91%, 4.5 | 96%, 4.4 | 99%, 3.5 |
| 2 giant bats | 97%, 3.9 | 99%, 3.8 | 100%, 2.8 |
| 3 skeleton archers | 94%, 4.4 | 99%, 4.1 | 100%, 3.6 |
| 1 boar | 98%, 2.1 | 100%, 1.9 | 100%, 1.7 |
| 1 giant scorpion | 80%, 4.8 | 89%, 4.8 | 98%, 3.7 |
| 1 grizzly bear | 82%, 3.4 | 88%, 3.5 | 98%, 2.6 |

- **Compared with the d20 version**, most fights come out within a few points. At level 1, big monsters (ogre, bear, owlbear) are a little easier, and orcs with a captain and harpies a little harder. At level 4 most fights are a few points harder than they were, because level bonuses now come more slowly.
- **Undead fights run long** because they never break: the wraith takes 5.3 rounds, and 4 skeletons 4.2. Everything else lands in the 3–5 round target, or under it for fodder.
- **Guards and their captain** are about as dangerous as orcs with a captain, but the fights run longer (4.8 rounds at level 1): the captain's Guard and Shields Up soak a lot. Her reinforcements arrive in fewer than one fight in three, because she's often hurt before her call or down before help comes.
- **The giant scorpion's Armour is 3**, not the 4 that AC 2 converts to: at Armour 4 a fight with it ran past 7 rounds. Even at 3 it's one of the longest fights here (4.8 rounds).
- **Rats, bats and skeleton archers grind.** Big packs of rats and fluttering bats take 4–5 rounds without being very dangerous to a fighter in chain; they're better as a complication than as the main fight.
- **A lone boar is easy** (98%, about 2 rounds) for a fighter in chain and shield: no Guard and thin hide. Its Ferocity isn't simulated, and a sounder of 2–3 is a fair fight at level 1.
- **Goblins and bandits are very easy** for a solo fighter, partly because they break quickly. That suits fodder, but if you want them scarier, field more of them or give them a leader.
- **Not modelled:** ambush, flight and reach, the Bones rule, a harpy's Song (it's simulated as a STR roll), crossbows, guards who run for help coming back, and weapons that can't hurt a monster.

---

### Taken alive (optional rule)

With `--captives`, the monsters marked **Takes captives** pull their blows: a failed going-Down roll leaves the PC dying instead of dead, and a lost fight ends in capture. People (goblins, bandits, orcs, guards) bind a dying prisoner's wounds; beasts leave it to the flip at dawn, which counts as half a death. The same fights as the table above (seed 21, 1,000 fights per cell); PC deaths per fight at level 1, without and with the rule:

| Encounter | Without | With | | Encounter | Without | With |
|---|---|---|---|---|---|---|
| 3 orcs + captain | 0.15 | 0.06 | | 1 grizzly | 0.15 | 0.08 |
| 2 guards + captain | 0.17 | 0.06 | | 1 owlbear | 0.19 | 0.12 |
| 1 ogre | 0.07 | 0.03 | | 1 giant scorpion | 0.12 | 0.05 |
| 3 bandits | 0.04 | 0.02 | | 2 harpies | 0.10 | 0.06 |

Win rates don't move, since the rule only starts once the PC is Down: about two thirds of what were deaths against people become captures, and a third to a half against beasts. Undead, bears, boars and bats don't take captives, so their numbers are unchanged. **Not simulated:** escapes, clocks and fates, and surrender.

## B/X connector

All the numbers in the [core rules section](#core-rules-v06) and the [bestiary section](#the-bestiary-against-a-bx-fighter) use the B/X connector's conversions (the simulator's `BUILDS`, `make_pc` and `Fight.nb`).

**A smart solo fighter at each level** (sword, chain + shield; 1,000 fights per cell; win rate, then average rounds):

| Level | 2 wolves | 3 orcs + captain | 1 ogre | 2 ogres |
|---|---|---|---|---|
| 1 | 95%, 3.9 | 81%, 3.3 | 89%, 4.0 | 49%, 4.9 |
| 4 | 98%, 3.7 | 90%, 3.1 | 93%, 3.9 | 61%, 5.4 |
| 7 | 100%, 2.9 | 97%, 2.5 | 99%, 3.0 | 88%, 5.2 |

On the d20 core (v0.4), the same fighter won 95%, 82%, 82% and 40% at level 1. The 2d6 conversion was tuned to match: an ability bonus of (score − 10) ÷ 2, success on 7, Armour and Threat halved and rounded up, and level bonuses every 4 levels for fighters. BX's own modifier table (−3 to +3) made fights too hard, and a level bonus every 3 levels made higher levels too easy.

Healing between fights isn't simulated: every simulated fight starts fresh.

---

## Four Against Darkness

### The connector against plain 4AD

The simulator compares each encounter under plain 4AD combat and under this connector, using the same party: a warrior, a cleric, a rogue and a wizard (or, for a party of three, a warrior, a cleric and a wizard), playing well, without spells or magic items ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py), switches `--fad 2000`, with `--fad-level 3` for level 3). Win rate / PC deaths per fight / rounds, 2,000 fights per cell:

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

### The bestiary against a 4AD party

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary-host fad`, with `--bestiary` for the fight table, `--budget` for the budget table, `--fad-party warrior,cleric,wizard` for three characters, and `--party-boss` for the boss rule). The parties are the ones in the previous section, at 4AD levels 1, 3 and 5. Each cell is 1,000 fights (300 for the budget table). Win rate / PC deaths per fight / rounds:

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
- **The boss rule.** Unscaled, a lone ogre or owlbear lasts barely more than a round against four characters, and kills almost nobody. With Wounds × 4 and +2 dice, the bosses here kill 0.08–0.22 PCs per fight at level 1 and last 3–4 rounds, close to the 4AD bosses in the previous section (0.12–0.24 deaths, 3–4 rounds). × 3 Wounds and +1 die left them too easy (0.02–0.07 deaths).
- **Three characters** have a harder time, as they do in plain 4AD: bosses (× 3 Wounds, +2 dice) kill 0.15–0.45 PCs per fight at level 1. In plain 4AD, three characters lose 0.25–0.80 PCs per fight to the bosses in the previous section, against 0.15–0.33 for four. Keeping × 4 Wounds against three characters made the owlbear kill 0.66 per fight.
- **Not modelled:** spells (Sleep would end most group fights at once), magic items, corridors, ambush, flight, and weapons that can't hurt a monster.

---

## Kal-Arath

### The connector against plain Kal-Arath

The simulator compares each fight under plain Kal-Arath combat and under this connector, for one level 1 warrior (STR +2, TOU +1, AGI +1, medium armour, sword, no skills or fate points), with HP rolled (d6 + TOU) or taken at maximum ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py), switches `--kal 2000`, with `--kal-hp max` or `roll`). The enemies are shaped like Kal-Arath stat lines. Win rate and average rounds, 2,000 fights per cell:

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

### The bestiary against a Kal-Arath warrior

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary-host kal`, with `--bestiary` for the fight table and `--budget` for the budget table). The PC is the same warrior as in the previous section, with average HP, at Kal-Arath levels 1, 3 and 5. Each cell is 1,000 fights (400 for the budget table). Win rate, then average rounds:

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

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
