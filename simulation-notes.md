# Close Quarters — Simulation notes

What the simulator found, for the core rules, the bestiary and each connector. Every number here comes from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) unless it says otherwise; [BUILD.md](BUILD.md) explains how to run it. The simulator plays the current rules only. The rules themselves are in [rules.md](rules.md), the monsters in [bestiary.md](bestiary.md), and the things still to decide in [open-questions.md](open-questions.md).

---

## Core rules (v0.6)

The simulator ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py)) runs these rules (the 2d6 core, with Cut through). These findings come from simulated BX characters; the sections below have the numbers for each connector and for the bestiary.

- **Why 2d6.** A d20 gives every result the same chance, so a +1 is worth the same 5% everywhere. On 2d6 most rolls land near 7: a +1 is worth 14–17% in the middle and much less at the edges, so a good fighter is reliable and a long shot stays a long shot. A total of 6 (the cost band) comes up about one roll in seven, close to the d20's three in twenty.
- **The conversion.** The 2d6 numbers were tuned so that fights come out about as they did on the d20. An ability score of 10–11 gives +0, and each 2 points more give +1. Armour, Threat, edges and snags are about half their d20 size (rounded up), and the limit is ±3. Press, flanking and footwork are worth 1 each, and harm grows by 1 for every point over 7. A solo level 1 fighter in chain and shield wins 95% against 2 wolves, 81% against 3 orcs and a captain, 89% against an ogre and 49% against two ogres (on the d20: 95%, 82%, 82% and 40%). Since v0.61, larger monsters have more Wounds, and the ogre numbers are 82% and 38%. Level bonuses come more slowly than on the d20 (see the BX connector), because a +1 on 2d6 is worth more.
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

### Recover without binding a wound

In v0.6, Recover could bind a wound instead (+1 Wound, stop Bleeding), and the smart PC did so when down to its last Wound. v0.61 drops that option; Bleeding now stops when anyone spends an action on it, and the smart PC spends its second die on that. With the same seeds, the BX level spread (2,000 fights per cell) and the BX, 4AD and Kal-Arath bestiary checks (600–1,000 per cell) all moved by no more than run-to-run noise (a few points at most), so the other tables in these notes stand.

### Success on 7 or on 8

Switch `--d6-target 8`: success on 8+, exactly 7 at a cost, everything else unchanged (seed 32, 1,000 fights per cell; same smart solo fighter as the bestiary section, before the v0.61 changes to big monsters). Win rate, then PC deaths per fight:

| Encounter | Level 1, 7+ | Level 1, 8+ | Level 4, 7+ | Level 4, 8+ | Level 7, 7+ | Level 7, 8+ |
|---|---|---|---|---|---|---|
| 3 orcs + captain | 81%, 0.16 | 57%, 0.36 | 89%, 0.10 | 70%, 0.26 | 98%, 0.02 | 95%, 0.05 |
| 1 ogre | 89%, 0.09 | 70%, 0.25 | 95%, 0.04 | 81%, 0.16 | 99%, 0.01 | 97%, 0.03 |
| 2 guards + captain | 75%, 0.19 | 46%, 0.45 | 87%, 0.11 | 58%, 0.36 | 98%, 0.01 | 91%, 0.08 |
| 1 owlbear (old) | 75%, 0.20 | 50%, 0.44 | 84%, 0.14 | 61%, 0.34 | 96%, 0.04 | 88%, 0.11 |
| 4 goblins | 96%, 0.04 | 87%, 0.11 | 98%, 0.02 | 94%, 0.05 | 100%, 0.00 | 99%, 0.01 |

- **8+ is one more snag on every PC roll**: attack, defense and death rolls alike. Deaths roughly double to triple at levels 1–4, and the 80% encounter budgets shrink (3 orcs with a captain at level 1 becomes 0; 4 wolves becomes 2).
- **The connectors lose their calibration.** A 4AD party at level 1 against a level 5 boss with 3 attacks goes from 98% wins and 0.20 deaths per fight to 79% and 0.90 (plain 4AD: 100% and 0.28); every Kal-Arath fight falls well below plain Kal-Arath.
- **8+ with every bonus 1 higher is the same game as 7+**: the same odds, cost band, harm and criticals. So the target is a question of feel; the difficulty is a separate choice.

## The bestiary against a BX fighter

Cut through keeps fights against hordes of 1-Wound monsters quick without changing who wins: in the d20 version's simulations, 4 skeletons went from 7.2 rounds to 5.1, and 4 goblins from 3.5 to 2.8, while win rates moved by 1–3 points. All the numbers in this document include it.

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary` for the fight table and `--budget` for the budget table). The PC is a smart solo fighter: STR 13+, a sword, chain and shield. Each cell is 1,000 fights (400 for the budget table). Win rate, then average rounds:

| Encounter | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 4 goblins | 97%, 2.9 rounds | 98%, 2.6 | 100%, 2.1 |
| 3 bandits | 96%, 3.5 | 98%, 3.3 | 100%, 2.8 |
| 3 orcs + captain | 80%, 3.4 | 89%, 3.2 | 98%, 2.4 |
| 1 ogre | 84%, 5.4 | 92%, 5.1 | 98%, 4.1 |
| 2 wolves | 95%, 3.8 | 99%, 3.7 | 100%, 2.9 |
| 1 black bear | 80%, 3.8 | 88%, 3.7 | 97%, 2.9 |
| 2 giant spiders | 98%, 2.5 | 99%, 2.3 | 100%, 2.0 |
| 4 skeletons | 92%, 4.2 | 97%, 4.2 | 100%, 3.1 |
| 2 ghouls | 96%, 3.7 | 98%, 3.4 | 100%, 2.6 |
| 1 wraith (silver) | 90%, 5.6 | 94%, 5.0 | 100%, 3.4 |
| 1 owlbear | 31%, 3.8 | 38%, 4.6 | 69%, 5.0 |
| 2 harpies | 89%, 3.9 | 95%, 3.8 | 99%, 3.1 |
| 2 guards + captain | 75%, 4.7 | 86%, 4.8 | 98%, 3.6 |
| 6 giant rats | 90%, 4.4 | 97%, 4.4 | 99%, 3.5 |
| 2 giant bats | 96%, 4.0 | 100%, 3.7 | 100%, 2.7 |
| 3 skeleton archers | 95%, 4.5 | 99%, 4.3 | 100%, 3.6 |
| 1 boar | 98%, 1.9 | 100%, 1.9 | 100%, 1.6 |
| 1 giant scorpion | 59%, 6.1 | 69%, 6.2 | 94%, 5.1 |
| 1 grizzly bear | 58%, 4.3 | 69%, 4.7 | 92%, 3.8 |

- **Big monsters (v0.61).** In v0.6, a monster larger than a human converted like any other, and a solo level 1 fighter beat an owlbear 76% of the time (95% at level 7), a grizzly 82% and a giant scorpion 80%; in plain BX, a rough duel model gives the same fighter about 2% against an owlbear (12% at level 4, 41% at level 7). Now larger monsters have **3 × HD − 1 Wounds** and **one more action die if they make three or more attacks a round**, and the owlbear has **Threat 4**. The fighter now beats the owlbear 31% / 38% / 69% at levels 1 / 4 / 7, the grizzly 58% / 69% / 92%, the giant scorpion 59% / 69% / 94%, the black bear 80% / 88% / 97% (was 94% / 96% / 99%) and the ogre 84% / 92% / 98% (was 88% / 94% / 98%). Tested alternatives: the extra die alone left the owlbear at 55% / 68% / 87%; both rules without Threat 4, at 45% / 53% / 82%.
- **Compared with the d20 version**, most fights come out within a few points. At level 1, orcs with a captain and harpies are a little harder. At level 4 most fights are a few points harder than they were, because level bonuses now come more slowly.
- **Undead fights run long** because they never break: the wraith takes 5.6 rounds, and 4 skeletons 4.2. The big monsters run a little long too (the ogre 5.4 rounds, the giant scorpion 6.1). Everything else lands in the 3–5 round target, or under it for fodder.
- **Guards and their captain** are about as dangerous as orcs with a captain, but the fights run longer (4.7 rounds at level 1): the captain's Guard and Shields Up soak a lot. Her reinforcements arrive in fewer than one fight in three, because she's often hurt before her call or down before help comes.
- **The giant scorpion's Armour is 3**, not the 4 that AC 2 converts to: at Armour 4 a fight with it ran past 7 rounds. Even at 3 it's the longest fight here (6.1 rounds at level 1, with 11 Wounds).
- **Rats, bats and skeleton archers grind.** Big packs of rats and fluttering bats take 4–5 rounds without being very dangerous to a fighter in chain; they're better as a complication than as the main fight.
- **A lone boar is easy** (98%, about 2 rounds) for a fighter in chain and shield: no Guard and thin hide. Its Ferocity isn't simulated, and a sounder of 2–3 is a fair fight at level 1.
- **Goblins and bandits are very easy** for a solo fighter, partly because they break quickly. That suits fodder, but if you want them scarier, field more of them or give them a leader.
- **Not modelled:** ambush, flight and reach, the bandits' second options (Dirt in the Eyes, Grab; the bandits always Flank and Gang Up), the Bones rule, a harpy's Song (it's simulated as a STR roll), crossbows, guards who run for help coming back, and weapons that can't hurt a monster.

---

### Taken alive (optional rule)

With `--captives`, the monsters marked **Takes captives** pull their blows: a failed going-Down roll leaves the PC dying instead of dead, and a lost fight ends in capture. People (goblins, bandits, orcs, guards) bind a dying prisoner's wounds; beasts leave it to the flip at dawn, which counts as half a death. The same fights as the table above (seed 21, 1,000 fights per cell); PC deaths per fight at level 1, without and with the rule:

| Encounter | Without | With | | Encounter | Without | With |
|---|---|---|---|---|---|---|
| 3 orcs + captain | 0.15 | 0.06 | | 1 grizzly | 0.35 | 0.19 |
| 2 guards + captain | 0.18 | 0.07 | | 1 owlbear | 0.55 | 0.29 |
| 1 ogre | 0.11 | 0.05 | | 1 giant scorpion | 0.32 | 0.15 |
| 3 bandits | 0.04 | 0.02 | | 2 harpies | 0.09 | 0.05 |

Win rates don't move, since the rule only starts once the PC is Down: about two thirds of what were deaths against people become captures, and about half against beasts. Undead, bears, boars and bats don't take captives, so their numbers are unchanged. **Not simulated:** escapes, clocks and fates, and surrender.

## B/X connector

All the numbers in the [core rules section](#core-rules-v06) and the [bestiary section](#the-bestiary-against-a-bx-fighter) use the B/X connector's conversions (the simulator's `BUILDS`, `make_pc` and `Fight.nb`).

**A smart solo fighter at each level** (sword, chain + shield; 1,000 fights per cell; win rate, then average rounds):

| Level | 2 wolves | 3 orcs + captain | 1 ogre | 2 ogres |
|---|---|---|---|---|
| 1 | 95%, 3.8 | 79%, 3.2 | 82%, 5.4 | 38%, 5.8 |
| 4 | 98%, 3.7 | 89%, 3.2 | 90%, 5.0 | 51%, 6.7 |
| 7 | 100%, 3.0 | 97%, 2.6 | 98%, 4.1 | 84%, 6.7 |

On the d20 core (v0.4), the same fighter won 95%, 82%, 82% and 40% at level 1. The 2d6 conversion was tuned to match (v0.6: 95%, 81%, 89% and 49%; the ogres are tougher since v0.61): an ability bonus of (score − 10) ÷ 2, success on 7, Armour and Threat halved and rounded up, and level bonuses every 4 levels for fighters. BX's own modifier table (−3 to +3) made fights too hard, and a level bonus every 3 levels made higher levels too easy.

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
| 8 goblins | 100% / 0.10 / 2.5 | 100% / 0.06 / 2.1 | 100% / 0.04 / 2.0 | 100% / 0.03 / 1.8 | 100% / 0.03 / 2.0 | 100% / 0.01 / 1.8 |
| 6 bandits | 100% / 0.04 / 2.1 | 100% / 0.03 / 1.8 | 100% / 0.03 / 1.9 | 100% / 0.01 / 1.7 | 100% / 0.01 / 1.8 | 100% / 0.01 / 1.6 |
| 5 orcs + captain | 100% / 0.14 / 1.9 | 100% / 0.07 / 1.6 | 100% / 0.06 / 1.6 | 100% / 0.03 / 1.5 | 100% / 0.04 / 1.6 | 100% / 0.02 / 1.5 |
| 1 ogre (boss) | 97% / 0.15 / 3.7 | 99% / 0.12 / 3.7 | 100% / 0.06 / 2.8 | 100% / 0.03 / 3.1 | 100% / 0.02 / 2.5 | 100% / 0.02 / 2.9 |
| 4 wolves | 100% / 0.03 / 2.8 | 100% / 0.02 / 2.4 | 100% / 0.01 / 2.5 | 100% / 0.00 / 2.2 | 100% / 0.01 / 2.3 | 100% / 0.01 / 2.1 |
| 1 black bear (boss) | 99% / 0.12 / 2.8 | 100% / 0.10 / 3.0 | 99% / 0.06 / 2.2 | 100% / 0.04 / 2.6 | 100% / 0.03 / 2.1 | 100% / 0.02 / 2.4 |
| 3 giant spiders | 100% / 0.03 / 1.8 | 100% / 0.02 / 1.5 | 100% / 0.01 / 1.6 | 100% / 0.01 / 1.4 | 100% / 0.01 / 1.6 | 100% / 0.00 / 1.4 |
| 6 skeletons | 100% / 0.07 / 2.6 | 100% / 0.05 / 2.0 | 100% / 0.03 / 2.2 | 100% / 0.02 / 1.8 | 100% / 0.02 / 2.1 | 100% / 0.01 / 1.7 |
| 4 ghouls | 100% / 0.03 / 2.6 | 100% / 0.02 / 2.2 | 100% / 0.01 / 2.1 | 100% / 0.01 / 1.9 | 100% / 0.00 / 2.0 | 100% / 0.00 / 1.9 |
| 1 wraith (boss, silver) | 98% / 0.13 / 3.4 | 100% / 0.08 / 3.5 | 100% / 0.04 / 2.5 | 100% / 0.02 / 2.7 | 100% / 0.02 / 2.3 | 100% / 0.01 / 2.6 |
| 1 owlbear (boss) | 76% / 0.66 / 4.5 | 92% / 0.44 / 4.8 | 92% / 0.27 / 3.6 | 99% / 0.13 / 3.8 | 99% / 0.11 / 3.0 | 100% / 0.05 / 3.3 |
| 3 harpies | 100% / 0.08 / 2.5 | 100% / 0.04 / 2.0 | 100% / 0.02 / 2.1 | 100% / 0.01 / 1.8 | 100% / 0.01 / 2.0 | 100% / 0.01 / 1.9 |
| 4 guards + captain | 98% / 0.10 / 2.5 | 100% / 0.04 / 2.0 | 100% / 0.04 / 2.0 | 100% / 0.01 / 1.7 | 100% / 0.02 / 1.9 | 100% / 0.00 / 1.7 |
| 10 giant rats | 100% / 0.15 / 3.3 | 100% / 0.08 / 2.4 | 100% / 0.05 / 2.6 | 100% / 0.03 / 2.2 | 100% / 0.04 / 2.4 | 100% / 0.02 / 2.1 |
| 5 giant bats | 100% / 0.06 / 3.7 | 100% / 0.03 / 3.0 | 100% / 0.01 / 2.9 | 100% / 0.01 / 2.5 | 100% / 0.01 / 2.6 | 100% / 0.00 / 2.4 |
| 5 skeleton archers | 100% / 0.03 / 2.2 | 100% / 0.03 / 1.7 | 100% / 0.01 / 2.0 | 100% / 0.01 / 1.6 | 100% / 0.01 / 1.9 | 100% / 0.01 / 1.5 |
| 3 boars | 100% / 0.08 / 2.4 | 100% / 0.04 / 2.1 | 100% / 0.04 / 2.1 | 100% / 0.01 / 1.8 | 100% / 0.01 / 2.1 | 100% / 0.01 / 1.8 |
| 1 giant scorpion (boss) | 90% / 0.38 / 4.9 | 98% / 0.20 / 4.9 | 99% / 0.08 / 3.5 | 100% / 0.05 / 3.8 | 100% / 0.04 / 3.1 | 100% / 0.02 / 3.3 |
| 1 grizzly bear (boss) | 89% / 0.38 / 3.8 | 97% / 0.21 / 4.0 | 98% / 0.13 / 3.0 | 100% / 0.08 / 3.3 | 100% / 0.05 / 2.7 | 100% / 0.05 / 3.0 |

- **Groups play like 4AD minions:** quick fights (1.5–3 rounds) with a small risk to one character.
- **The boss rule.** Unscaled, a lone ogre or owlbear lasts barely more than a round against four characters, and kills almost nobody. A lone monster gets **Wounds × (characters − 1)** and **+2 action dice, up to 4** (switch `--party-boss n-1:2:4`). Against four level 1 characters the ogre, black bear and wraith kill 0.08–0.12 PCs per fight, the grizzly and giant scorpion about 0.20, and the owlbear 0.44, in 3–5 rounds; a 4AD level 5 boss kills 0.12–0.24 (previous section).
- **Why × (characters − 1).** In v0.6 the rule was Wounds × characters and +2 dice, tuned when larger monsters had 2 × HD − 1 Wounds and at most 2 dice of their own. With v0.61's tougher big monsters that made the owlbear kill 0.92 PCs per fight against four characters, and the grizzly and scorpion about 0.45 (fights of 5–7 rounds). Capping the dice at 4 alone wasn't enough (owlbear 0.69); × 2 Wounds against four made bosses too easy again (0.09–0.15, owlbear 0.31).
- **Three characters** have a harder time, as they do in plain 4AD: bosses (× 2 Wounds) kill 0.12–0.15 PCs per fight at level 1, the grizzly and scorpion 0.38, and the owlbear 0.66. In plain 4AD, three characters lose 0.25–0.80 PCs per fight to the bosses in the previous section.
- **Not modelled:** spells (Sleep would end most group fights at once), magic items, corridors, ambush, flight, and weapons that can't hurt a monster.

---

## Kal-Arath

### The connector against plain Kal-Arath

The simulator compares each fight under plain Kal-Arath combat and under this connector, for one level 1 warrior (STR +2, TOU +1, AGI +1, medium armour, sword, no skills or fate points), with HP rolled (d6 + TOU) or taken at maximum ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py), switches `--kal 2000`, with `--kal-hp max` or `roll`). The enemies are shaped like Kal-Arath stat lines. Win rate and average rounds, 2,000 fights per cell:

| Encounter | Kal-Arath, max HP | Connector, max HP | Kal-Arath, rolled HP | Connector, rolled HP |
|---|---|---|---|---|
| 3 beasts, d6 HP each | 67%, 3.0 | 63%, 2.0 | 52%, 2.5 | 54%, 1.8 |
| 2 thugs, 2d6 HP, armour 1 | 58%, 4.2 | 50%, 3.1 | 43%, 3.3 | 39%, 2.7 |
| 2 wolves, 2d6 HP, 2 attacks | 45%, 2.7 | 38%, 2.2 | 36%, 2.2 | 33%, 1.9 |
| Duelist, 3d6 HP, armour 2, 2 attacks | 38%, 4.0 | 62%, 4.0 | 30%, 3.1 | 51%, 3.3 |
| Big beast, 4d6 HP, armour 1 | 65%, 5.4 | 58%, 3.1 | 51%, 4.5 | 49%, 2.7 |
| Champion, 5d6 HP, armour 2, heavy, 2 attacks | 8%, 3.3 | 12%, 3.3 | 4%, 2.6 | 10%, 2.7 |

- **The connector keeps Kal-Arath's lethality.** Win rates stay within about 10 points of plain Kal-Arath, except for the duelist, and the ordering of threats is the same: a level 1 hero alone is in real danger from almost anything.
- **The same roll.** Because the bonus is the stat − 1, a roll with no edges or snags succeeds exactly as often as in Kal-Arath; the differences come from Threat and Armour, harm, Footing and action dice. With a bonus equal to the stat, the hero won too easily. With the stat − 1 and monster Threat and Armour halved and rounded up, weak monsters were too hard, so they're rounded down.
- **Heavily armoured enemies are easier** under the connector (the duelist: 62% instead of 38%), because Guard soaks once while Kal-Arath armour soaks every hit.
- **Fights are shorter**: about 2–4 rounds instead of 3–5, because harm grows with a good roll.
- **Losses differ in kind:** in plain Kal-Arath every loss here is a trip to the Death and Wounding table (not modelled); under the connector three to four in five losses are deaths, the rest Down and dying or stable.
- **Not simulated:** skills, fate points, spells, shields, the level modifier, criticals and fumbles in plain Kal-Arath, monster specials, Kal-Arath's morale triggers (the simulator uses the core ones), and characters above level 1.

These numbers come from a first pass: the connector's numbers were tuned against a plain-Kal-Arath baseline that leaves out skills and fate, which make real characters sturdier. If your table plays Kal-Arath "pulp" (max HP, a skill or two), compare with the max-HP columns.

### The bestiary against a Kal-Arath warrior

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary-host kal`, with `--bestiary` for the fight table and `--budget` for the budget table). The PC is the same warrior as in the previous section, with average HP, at Kal-Arath levels 1, 3 and 5. Each cell is 1,000 fights (400 for the budget table). Win rate, then average rounds:

| Encounter | Level 1 | Level 3 | Level 5 |
|---|---|---|---|
| 4 goblins | 82%, 2.7 rounds | 93%, 3.2 | 97%, 3.0 |
| 3 bandits | 65%, 3.1 | 87%, 4.0 | 94%, 3.8 |
| 3 orcs + captain | 40%, 2.3 | 57%, 3.4 | 69%, 3.7 |
| 1 ogre | 39%, 4.2 | 62%, 5.5 | 78%, 6.5 |
| 2 wolves | 68%, 4.0 | 90%, 4.7 | 97%, 4.9 |
| 1 black bear | 31%, 2.9 | 46%, 3.9 | 60%, 4.7 |
| 2 giant spiders | 79%, 2.3 | 96%, 2.7 | 99%, 2.6 |
| 4 skeletons | 67%, 3.7 | 90%, 4.6 | 94%, 4.5 |
| 2 ghouls | 75%, 3.4 | 95%, 4.0 | 98%, 3.9 |
| 1 wraith (silver) | 63%, 5.1 | 74%, 6.3 | 83%, 5.9 |
| 1 owlbear | 9%, 2.5 | 12%, 3.8 | 20%, 4.9 |
| 2 harpies | 48%, 3.6 | 71%, 4.9 | 84%, 5.3 |
| 2 guards + captain | 16%, 2.8 | 32%, 4.3 | 42%, 5.4 |
| 6 giant rats | 56%, 3.4 | 81%, 4.8 | 92%, 5.1 |
| 2 giant bats | 74%, 3.6 | 94%, 4.3 | 99%, 4.1 |
| 3 skeleton archers | 65%, 3.7 | 90%, 4.7 | 97%, 4.7 |
| 1 boar | 92%, 2.1 | 100%, 2.1 | 100%, 2.0 |
| 1 giant scorpion | 11%, 3.0 | 20%, 4.8 | 29%, 6.0 |
| 1 grizzly bear | 16%, 2.7 | 21%, 4.2 | 34%, 5.1 |

- **Level 1 is lethal**, as in Kal-Arath: most of these are encounters a BX fighter in chain and shield wins 75–98% of the time. The Kal-Arath warrior has no shield, fewer Wounds and no Armour (their armour adds to Footing instead).
- **Levels help a lot.** By level 5, most of these fights are won 85% of the time or more; orcs with a captain, the ogre and the wraith stay dangerous, and the town guard is still a bad bet (42% at level 5).
- **The big beasts are deadly at any level** since v0.61 (Wounds 3 × HD − 1 for larger monsters, an extra die for three attacks, Threat 4 for the owlbear): a level 5 warrior beats a black bear 60% of the time, a grizzly 34%, a giant scorpion 29% and an owlbear 20% (v0.6: 90%, 79%, 76% and 67%). They're monsters for a band of heroes, or for running from.
- **Not modelled:** skills, fate points, spells, shields, ambush, flight, and weapons that can't hurt a monster.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
