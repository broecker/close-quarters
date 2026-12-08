# Close Quarters — Simulation notes

What the simulator found, for the core rules, the bestiary and each connector. Every number here comes from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) unless it says otherwise; [BUILD.md](BUILD.md) explains how to run it. The simulator plays the current rules only. The rules themselves are on the [play aid](play-aid/play-aid.md) (with a walkthrough in [rules.md](rules.md)), the monsters in [bestiary.md](bestiary.md), and the things still to decide in [open-questions.md](open-questions.md).

---

## Core rules (v0.6)

The simulator ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py)) runs these rules (the 2d6 core, with Cut through). These findings come from simulated BX characters; the sections below have the numbers for each connector and for the bestiary.

- **Why 2d6.** A d20 gives every result the same chance, so a +1 is worth the same 5% everywhere. On 2d6 most rolls land near 7: a +1 is worth 14–17% in the middle and much less at the edges, so a good fighter is reliable and a long shot stays a long shot. A total of 6 (the cost band) comes up about one roll in seven, close to the d20's three in twenty.
- **The conversion.** The 2d6 numbers were tuned so that fights come out about as they did on the d20. An ability score of 10–11 gives +0, and each 2 points more give +1. Armour, Threat, edges and snags are about half their d20 size (rounded up); since v0.61 there's no limit on their total. Press and flanking are worth 1 each, and harm grows by 1 for every point over 7. A solo level 1 fighter in chain and shield wins 95% against 2 wolves, 81% against 3 orcs and a captain, 89% against an ogre and 49% against two ogres (on the d20: 95%, 82%, 82% and 40%). Since v0.61, larger monsters have more Wounds and monsters only reposition through their action blocks; the numbers are now 96%, 84%, 84% and 40%. Level bonuses come more slowly than on the d20 (see the BX connector), because a +1 on 2d6 is worth more.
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

In v0.6, Recover could bind a wound instead (heal 1 Wound, stop Bleeding), and the smart PC did so when down to its last Wound. v0.61 drops that option; Bleeding now stops when anyone spends an action on it, and the smart PC spends its second die on that. With the same seeds, the BX level spread (2,000 fights per cell) and the BX, 4AD and Kal-Arath bestiary checks (600–1,000 per cell) all moved by no more than run-to-run noise (a few points at most), so the other tables in these notes stand.

### The ±3 limit on edges and snags (removed in v0.61)

Up to v0.6, edges minus snags counted for at most ±3, with Press and level bonuses added on top. The limit rarely did anything: with the same seeds, it changed 0% of the rolls in the BX level spread and the Kal-Arath connector study, 0.3% in the 4AD connector study, 1.5% in the BX bestiary check, 1.9% in the 4AD bestiary check and 5.7% in the Kal-Arath bestiary check (a warrior with Armour 0 against Threat 4 and a Roar). Without it, every result stayed within a point or two except the most lopsided fights: the owlbear against a level 7 BX fighter (69% to 65% win) and against a level 5 Kal-Arath warrior (16% to 10%). A fighter in plate against goblins hits the old limit on a third of their defense rolls, but wins exactly as often either way: at +3 or more, only a double 1 fails.

### Monster footwork (removed in v0.61)

Up to v0.6, every monster also rolled a d6 for **footwork** each round: on a 5 it flanked (1 snag on the PC's defense), on a 6 it crowded in (+1 Guard, the PC out of position). v0.61 drops the roll; monsters reposition only through their action blocks, with **Flank** and **Crowd** as toolbox tricks, and big monsters Roar and Crowd in Act 1. With the same seeds (1,000 fights per cell), a solo level 1 fighter now wins a few points more often against groups (3 orcs and a captain 85% instead of 82%, 2 guards and a captain 80% instead of 77%, 4 skeletons 95% instead of 92%), and the encounter budgets for groups grow by one or two (orcs with a captain from 3 to 5 at level 1). Lone big monsters come out about the same or a little harder, because their Crowd now comes every time they roll a 1. Groups are the place to look if the bestiary now feels too easy.

### Set Up: ready all round, fires before its trigger

Set Up used to be readied in Act 5, so it could only catch a monster's Act 6 action. It's now ready from the start of the round and strikes before its trigger resolves. Switch `--setup any` (smart PCs swap their strike for a Set Up that fires on the first monster action) or `--setup heavy` (it fires only on an Act 5–6 action, otherwise the die is lost); `--setup-share` sets how often they do it. BX bestiary check, smart solo fighter, seed 3, 600 fights per cell, win rate at levels 1 / 4 / 7:

| Encounter | Heavy Strikes (default) | Standard Strikes only | Set Up, any trigger | Set Up, heavy attacks only |
|---|---|---|---|---|
| 3 orcs + captain | 89 / 91 / 99% | 83 / 91 / 98% | 78 / 86 / 98% | 82 / 87 / 97% |
| 1 ogre | 83 / 90 / 99% | 84 / 90 / 99% | 82 / 88 / 99% | 75 / 83 / 98% |
| 1 owlbear | 24 / 34 / 65% | 32 / 42 / 76% | 28 / 37 / 73% | 22 / 35 / 62% |
| 2 guards + captain | 79 / 88 / 98% | 73 / 85 / 99% | 57 / 67 / 94% | 63 / 73 / 94% |
| 1 grizzly | 55 / 68 / 95% | 56 / 67 / 93% | 51 / 62 / 92% | 50 / 57 / 89% |

- **It isn't a hard counter to heavy attacks.** An Act 4 Standard Strike already lands before a monster's Act 5–6 attack and spoils it, so striking first buys little there. Used every round, Set Up does a little worse than plain Standard Strikes: an early trigger fires before the PC's own Flank, and against a group the first monster to act isn't always the one to hit.
- **It's a situational tool,** for an enemy that acts early (the boar's Act 2 Charge), one coming into reach, or an ally about to be hit. The simulator's PCs don't use it by default.
- The simulator used to fall back on a late Set Up when a planned Heavy Strike became impossible (Footing gone before Act 5). That move no longer exists, so the die is now lost; the BX bestiary check moved by run-to-run noise, so the tables stand.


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

### Ripostes only on a block (v0.63)

A critical defense ripostes only if the PC **blocked** (STR) rather than dodged (DEX). The simulated PC blocks when its STR bonus is at least as good as its DEX bonus, the same bonus it used before. Same seeds, old rule against new:

- **BX fighters** don't change beyond noise: in chain and shield they block anyway (level 1 against an ogre: 88% → 87%; two ogres: 38% → 39%; 2,000 fights a cell).
- **BX thieves** don't either (6,000 fights each, level 1: 2 wolves 73% → 74%, 3 orcs 50% → 49%, an ogre 49% → 48%): criticals are rare, and a light weapon's riposte deals 1 harm.
- **4AD** characters count as blocking, so the 4AD studies are unchanged.
- **Kal-Arath** heroes dodge with AGI − 1 or block with STR − 2. A strong warrior blocks at the bonus he defended with before, so the Kal-Arath studies are unchanged; agile heroes dodge and don't riposte (see the Kal-Arath sections).

### Recover: +d6 Footing (v0.63)

**Recover** used to take the whole round and put Footing back to its maximum. Now it gives **+d6 Footing**, up to the maximum, and the PC's other die can only go on Acts 1–3 that round (a Light Strike, a Dash or Reposition, Aid). The smart PC recovers at 1 Footing or less, striking first with its other die. Same seeds, old rule against new (2,000 fights a cell for the level spread):

- **BX fighter in chain and shield**, smart, against 2 wolves · 3 orcs + captain · an ogre · 2 ogres. Level 1: 96% → 96% · 86% → 85% · 87% → 87% · 39% → 39%. Level 4: 99% → 98% · 93% → 90% · 93% → 90% · 52% → 51%. Level 7: 100% → 100% · 99% → 97% · 99% → 97% · 86% → 82%.
- **The bestiary** (1,000 fights a cell): on average 0.4 points lower, with single fights moving by up to 7 points down and 9 up. Long fights at high level lose most, because a level 7 fighter's maximum Footing (5–6) is more than a d6 usually gives: the vampire at level 7 went from about 82% to 76%, the vampire with two ghouls from 56% to 46%. Budgets moved both ways (orcs 7 → 5 and boars 4 → 2 at level 4; wolves, spiders, ghouls, bats and zombies up by one).
- **4AD** parties barely notice (on average −0.1 points against plain-4AD enemies, +0.1 against the bestiary, the same deaths per fight): they rarely run out of Footing. The tables in the 4AD section below the comparison with plain 4AD are from v0.63; that comparison itself didn't move.
- **Kal-Arath** heroes needed a fix. With a plain d6 they won 4.7 points less against the bestiary on average (3.7 / 4.0 / 6.4 at levels 1 / 3 / 5), and up to 22 less in long fights (gargoyles at level 5: 74% → 52%): their armour adds to their Footing, so their maximum is 6–7, which a d6 rarely refills. So a Kal-Arath Recover is **d6 + AGI, at least 1**. Against the old Recover that's +0.2 / +0.3 / −2.6 at levels 1 / 3 / 5 (worst −11), and the connector study moves by 0–2 points (it's short fights). Adding the armour value instead overshot: +3.5 / +3.0 / +1.0, and the connector drifted from plain Kal-Arath (two thugs: 51% against 44%).
- **Tested and rejected:** a choice between the old full Recover and a quick +2 (no gain: the smart PC almost always took the full one); +2 or +3 as the only Recover (−7 and −4 points for a BX fighter); d3 + the DEX bonus (−7: a fighter's DEX bonus is usually 0, and thieves didn't gain either).
- **Re-tested with the free Prepare** (same seeds, against d6 + AGI). **A plain d6 for Kal-Arath heroes** still costs them: −4.2 against the bestiary (about −4 at every level, worst −12: the ogre at level 5 from 82% to 74%), −1.7 in the connector study with rolled HP and −4.0 with max HP, where Close Quarters falls below plain Kal-Arath in three of six fights (two thugs: 52% against 57%), and −1.9 against the bosses. Prepare's gains against big beasts don't cover it. **Half your maximum Footing, rounded up**, as one Recover for every game, is too little: a solo fighter at levels 1–3 has 4 and gets back 2. A BX fighter loses 1.5 in the level spread (worst −9), 2.1 against the bestiary (−4.7 at level 1) and 5.1 against the bosses (the hydra at level 1: −14); a Kal-Arath hero 5.7 against the bestiary (worst −18) and 2.8–3.6 in the connector; 4AD 0.3, but up to 16 against the bosses at level 1. Fights get a little shorter (by 0.1–0.5 rounds) only because the hero falls sooner. So the Recover stays a d6, with AGI added for Kal-Arath, where armour raises maximum Footing.

### Aid and Prepare (v0.63)

**Prepare** sits with Aid on Act 1, and the two are one rule: ready the die, and this round an ally's roll (Aid) or your other die's roll (Prepare) moves one step up. It's free, and the ladder stops at both ends. With a Standard Strike on Act 4 that's advantage before a monster's Act 5; a Heavy Strike gives advantage for 1 Footing too, but lands after it and leaves the second die for a Reposition or a flank. Win-rate changes in points, with average fight length in rounds, same seeds:

- **Against the rules without Prepare**, with the smart PC preparing against big monsters with 3 or more dice (not bosses): the BX level spread and the connectors don't move; against the bestiary +1.2 on average, the owlbear +11 to +16, the grizzly +4 to +9, the troll +6 to +9, the scorpion and black bear +4 to +7; a Kal-Arath warrior +2.4 on average, and **+10 to +22 against the big beasts**; 4AD +0.2. Fights get no longer (−0.05 rounds against the bestiary, +0.04 for Kal-Arath).
- **Free and used every round** (instead of a Reposition and a Heavy Strike) it made Heavy Strike nearly pointless: +6.8 points for a Kal-Arath warrior. Against small monsters a Reposition and a Heavy Strike still do better, so the smart PC keeps Prepare for big ones.
- **The tried alternatives:** Prepare at 1 Footing for a step, with a step past advantage turning into 1 edge, did about as well but needed two extra rules (a cost and the overflow). **Aid and Prepare at 1 edge** (free) were too weak to matter: preparing against big monsters cost 16 points against a level 7 troll (41% to 25%) and made the fight 2 rounds longer (4AD troll: 9 to 13 rounds), and never preparing lost the Kal-Arath gains against big beasts (owlbear −18 at level 5).
- **Aid** isn't in the studies: the smart PCs never take it. On a party's hard defense (heavy, or at disadvantage) it's the same step as before.
- The bestiary study's fights share one random stream, so cells after a changed one move by a point or two as well.

## The bestiary against a BX fighter

Cut through keeps fights against hordes of 1-Wound monsters quick without changing who wins: in the d20 version's simulations, 4 skeletons went from 7.2 rounds to 5.1, and 4 goblins from 3.5 to 2.8, while win rates moved by 1–3 points. All the numbers in this document include it.

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary` for the fight table and `--budget` for the budget table). The PC is a smart solo fighter: STR 13+, a sword, chain and shield. Each cell is 1,000 fights (1,000 for the budget table too). The table is from v0.63, with Recover at +d6 and a free Prepare; the notes below it were written for earlier versions, and their figures can differ from it by a few points. Win rate, then average rounds:

| Encounter | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 4 goblins | 96%, 2.7 rounds | 98%, 2.6 | 99%, 2.1 |
| 3 bandits | 96%, 3.4 | 98%, 3.2 | 99%, 2.7 |
| 3 orcs + captain | 83%, 2.9 | 90%, 3.0 | 97%, 2.4 |
| 1 ogre | 86%, 5.2 | 92%, 5.4 | 98%, 4.1 |
| 2 wolves | 96%, 3.5 | 98%, 3.5 | 99%, 2.9 |
| 1 black bear | 84%, 4.3 | 90%, 4.3 | 98%, 3.3 |
| 2 giant spiders | 98%, 2.4 | 99%, 2.2 | 100%, 1.8 |
| 4 skeletons | 94%, 4.0 | 97%, 3.8 | 99%, 3.0 |
| 2 ghouls | 98%, 3.3 | 98%, 3.3 | 99%, 2.6 |
| 1 wraith (silver) | 93%, 4.9 | 95%, 4.7 | 99%, 3.4 |
| 1 owlbear | 41%, 3.9 | 51%, 4.4 | 80%, 4.5 |
| 2 harpies | 90%, 3.4 | 92%, 3.4 | 98%, 2.7 |
| 2 guards + captain | 82%, 4.5 | 88%, 4.4 | 98%, 3.4 |
| 6 giant rats | 95%, 4.2 | 97%, 3.9 | 99%, 3.3 |
| 2 giant bats | 97%, 3.7 | 99%, 3.5 | 100%, 2.8 |
| 3 skeleton archers | 96%, 4.1 | 98%, 4.0 | 99%, 3.4 |
| 1 boar | 98%, 1.8 | 100%, 1.8 | 100%, 1.4 |
| 1 giant scorpion | 73%, 5.6 | 77%, 5.8 | 95%, 4.6 |
| 1 grizzly bear | 68%, 4.6 | 74%, 5.1 | 95%, 4.3 |
| 4 zombies | 92%, 5.2 | 96%, 5.1 | 99%, 4.1 |
| 1 mummy | 85%, 8.1 | 92%, 8.3 | 98%, 6.1 |
| 3 fishmen | 93%, 6.2 | 96%, 6.0 | 99%, 4.5 |
| 3 cultists + priest | 82%, 3.6 | 87%, 3.6 | 98%, 2.7 |
| 1 giant python | 71%, 5.3 | 76%, 5.7 | 95%, 4.9 |
| 1 troll | 22%, 6.6 | 30%, 8.3 | 46%, 11.9 |
| 1 ochre jelly | 34%, 8.8 | 40%, 9.8 | 67%, 11.4 |
| 2 gargoyles | 75%, 9.6 | 87%, 10.4 | 97%, 7.6 |

- **Big monsters (v0.61).** In v0.6, a monster larger than a human converted like any other, and a solo level 1 fighter beat an owlbear 76% of the time (95% at level 7), a grizzly 82% and a giant scorpion 80%; in plain BX, a rough duel model gives the same fighter about 2% against an owlbear (12% at level 4, 41% at level 7). Now larger monsters have **3 × HD − 1 Wounds** and **one more action die if they make three or more attacks a round**, and the owlbear has **Threat 4**. The fighter now beats the owlbear 25% / 34% / 64% at levels 1 / 4 / 7, the grizzly 55% / 66% / 94%, the giant scorpion 68% / 73% / 95%, the black bear 80% / 86% / 97% (was 94% / 96% / 99%) and the ogre 85% / 90% / 98% (was 88% / 94% / 98%), with monster footwork and the ±3 limit gone (below). Tested alternatives: the extra die alone left the owlbear at 55% / 68% / 87%; both rules without Threat 4, at 45% / 53% / 82%.
- **Compared with the d20 version**, most fights come out within a few points. At level 1, orcs with a captain and harpies are a little harder. At level 4 most fights are a few points harder than they were, because level bonuses now come more slowly.
- **Undead fights run long** because they never break: the wraith takes 4.8 rounds, and 4 skeletons 3.9. The big monsters run a little long too (the ogre 5.5 rounds, the giant scorpion 5.8). Everything else lands in the 3–5 round target, or under it for fodder.
- **Guards and their captain** are about as dangerous as orcs with a captain, but the fights run longer (4.3 rounds at level 1): the captain's Guard and Shields Up soak a lot. Her reinforcements arrive in fewer than one fight in three, because she's often hurt before her call or down before help comes.
- **The giant scorpion has Armour 2 and Guard 2**, not the Armour 4 that AC 2 converts to: at Armour 4 a fight with it ran past 7 rounds, and with v0.61's Wounds (11) and its Crowd, Armour 3 and Guard 1 ran 7 rounds too (55% at level 1). Armour 2 and Guard 2 (its claws parry) keep it about as dangerous (68% at level 1) in 5.8 rounds, still the longest fight here.
- **Rats, bats and skeleton archers grind.** Big packs of rats and fluttering bats take 4–5 rounds without being very dangerous to a fighter in chain; they're better as a complication than as the main fight.
- **A lone boar is easy** (98%, about 2 rounds) for a fighter in chain and shield: no Guard and thin hide. Its Ferocity isn't simulated, and a sounder of 2–3 is a fair fight at level 1.
- **Goblins and bandits are very easy** for a solo fighter, partly because they break quickly. That suits fodder, but if you want them scarier, field more of them or give them a leader.
- **Not modelled:** ambush, flight and reach, the bandits' second options (Dirt in the Eyes, Grab; the bandits always Flank and Gang Up), the Bones rule, a harpy's Song (it's simulated as a STR roll), crossbows, guards who run for help coming back, and weapons that can't hurt a monster.

---

### Swarms

A swarm is one monster for the whole mass (play aid: Swarms): Wounds 3 (a large swarm: 6, with one more die), 1 harm from any weapon hit, 1 snag on the PC's defense, no positions against it, no injuries from its attacks, and it scatters once it has taken half its Wounds. 2,000 fights per cell (`--enemy ratswarm`, `batswarm` or `insectswarm`; `--count 2` for a large swarm), level 1; win rate, PC deaths per fight, rounds:

| Swarm | BX fighter, chain + shield | BX magic-user, no spells | Kal-Arath warrior |
|---|---|---|---|
| Rat swarm | 100%, 0.00, 2.2 | 95%, 0.04, 2.5 | 97%, 0.02, 2.2 |
| Large rat swarm | 98%, 0.01, 3.4 | 79%, 0.16, 3.6 | 79%, 0.14, 3.2 |
| Bat swarm | 100%, 0.00, 2.6 | 100%, 0.00, 3.3 | 100%, 0.00, 2.5 |
| Large bat swarm | 100%, 0.00, 4.5 | 99%, 0.00, 6.3 | 100%, 0.00, 4.5 |
| Insect swarm | 100%, 0.00, 2.6 | 91%, 0.07, 3.1 | 94%, 0.04, 2.7 |
| Large insect swarm | 96%, 0.03, 5.1 | 60%, 0.30, 5.1 | 59%, 0.30, 4.5 |

- **For an armoured fighter, swarms are an annoyance:** a few rounds, almost never a Wound. They're dangerous to the lightly armoured: a large insect swarm kills a magic-user or a Kal-Arath warrior who stands and fights 0.30 times per fight.
- **Bats can't kill anyone** (Harm 0), but a large flock keeps a magic-user busy for 6 rounds.
- **First versions were tuned down:** with 2 dice for insects and a finisher that kills downed PCs, a large insect swarm killed a magic-user 0.47 times per fight; with Armour 1 and Guard 1, a large bat swarm lasted 11 rounds against a magic-user.
- **Not simulated:** torches and fire (2 harm, plus the margin), smoke, the insects' Under the Armour, the roll before casting, and running away, which is usually the right answer.

### Taken alive (optional rule)

With `--captives`, the monsters marked **Takes captives** pull their blows: a failed going-Down roll leaves the PC dying instead of dead, and a lost fight ends in capture. People (goblins, bandits, orcs, guards) bind a dying prisoner's wounds; beasts leave it to the flip at dawn, which counts as half a death. The same fights as the table above (seed 21, 1,000 fights per cell); PC deaths per fight at level 1, without and with the rule:

| Encounter | Without | With | | Encounter | Without | With |
|---|---|---|---|---|---|---|
| 3 orcs + captain | 0.10 | 0.04 | | 1 grizzly | 0.36 | 0.20 |
| 2 guards + captain | 0.14 | 0.05 | | 1 owlbear | 0.56 | 0.28 |
| 1 ogre | 0.11 | 0.06 | | 1 giant scorpion | 0.27 | 0.13 |
| 3 bandits | 0.03 | 0.02 | | 2 harpies | 0.06 | 0.04 |

Win rates don't move, since the rule only starts once the PC is Down: about two thirds of what were deaths against people become captures, and about half against beasts. Undead, bears, boars and bats don't take captives, so their numbers are unchanged. **Not simulated:** escapes, clocks and fates, and surrender.

### New monsters (after v0.61)

Zombies, the mummy, fishmen, cultists and their priest, the giant python, the troll, the ochre jelly and gargoyles, each run alone, in packs, and in mixed groups (`--study`, with `mix:` for mixed groups and `--weapon` for the PC's weapon). Same smart solo fighter, 1,000 fights per cell, win rate / PC deaths per fight / rounds at levels 1 / 4 / 7.

**Alone and in pairs:**

| Encounter | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 1 zombie | 100% / 0.00 / 1.4 | 100% / 0.00 / 1.4 | 100% / 0.00 / 1.3 |
| 1 fishman | 100% / 0.00 / 1.8 | 100% / 0.00 / 1.8 | 100% / 0.00 / 1.5 |
| Cult priest alone | 87% / 0.11 / 2.8 | 95% / 0.04 / 2.6 | 99% / 0.01 / 2.0 |
| 1 gargoyle | 95% / 0.04 / 4.9 | 99% / 0.01 / 4.5 | 100% / 0.00 / 3.2 |
| 2 mummies | 34% / 0.50 / 11.0 | 48% / 0.41 / 13.2 | 88% / 0.10 / 13.5 |
| 2 giant pythons | 15% / 0.62 / 4.4 | 19% / 0.60 / 5.3 | 51% / 0.37 / 7.4 |

**Mixed groups** (cultists always come with their priest):

| Encounter | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 2 skeletons + 2 skeleton archers | 89% / 0.09 / 5.7 | 95% / 0.04 / 5.6 | 98% / 0.02 / 4.9 |
| Mummy + 2 skeletons | 68% / 0.25 / 10.6 | 80% / 0.16 / 11.7 | 96% / 0.03 / 9.2 |
| Priest, 2 cultists + 2 zombies | 65% / 0.27 / 4.1 | 77% / 0.18 / 4.1 | 94% / 0.05 / 3.7 |
| Priest, 2 cultists + 2 fishmen | 67% / 0.26 / 4.5 | 80% / 0.16 / 4.5 | 93% / 0.06 / 3.9 |
| Priest, 2 cultists + a gargoyle | 68% / 0.25 / 4.3 | 86% / 0.11 / 4.1 | 97% / 0.03 / 3.4 |
| 3 zombies + a ghoul | 80% / 0.15 / 6.7 | 91% / 0.08 / 7.1 | 96% / 0.04 / 6.0 |
| Troll + 3 goblins | 12% / 0.67 / 6.0 | 17% / 0.65 / 6.8 | 33% / 0.52 / 12.2 |
| Ochre jelly + 2 zombies | 20% / 0.60 / 10.0 | 33% / 0.52 / 11.6 | 56% / 0.35 / 14.1 |

**The right weapon** (a torch is a standard weapon that burns; a mace is bludgeoning):

| Encounter | Sword | Torch | Mace |
|---|---|---|---|
| 1 troll | 19% / 22% / 43% | 17% / 22% / 55% | |
| 1 ochre jelly | 24% / 40% / 65% | 96% / 99% / 100% | 25% / 35% / 64% |
| 1 mummy | 85% / 92% / 99% (8.1 rounds) | 91% / 96% / 100% (5.4 rounds) | |
| 2 gargoyles | 73% / 84% / 98% (9.4 rounds) | | 86% / 93% / 99% (6.8 rounds) |

- **The priest is what makes a cult dangerous.** Alone she beats a level 1 fighter about one fight in eight; with cultists, and with zombies, fishmen or a gargoyle beside them, about one in three. Word of Pain gets past Footing, Unholy Fire gets past armour, and her Command doubles a squad's attacks. A 4AD party shrugs her off (99–100%), but a Kal-Arath warrior at level 1 wins only a quarter of the fights with 3 cultists and a priest, and 11–15% of the mixed ones.
- **Zombies are fodder** (budget 5 at level 1). Acting after the PCs means every tie goes to the hero, and an Act 4 strike spoils their Pile On.
- **Immunities change the fight, not just its length.** A torch turns the ochre jelly from one of the deadliest fights here (24%) into an easy one (96%), and halves a mummy fight. Against gargoyles, blades deal 1 less and crushing weapons 1 more: with a mace, two of them take 6.8 rounds and a level 1 fighter wins 86%; with a sword, 9.4 rounds and 73%. Without the +1 for crushing weapons, a mace still left the fight at 8 rounds.
- **The troll was too strong as converted.** At Threat 4 and 4 dice (what HD 6+3 gives) it beat a level 7 fighter 81% of the time with a sword or a torch alike, and regeneration hardly mattered. Threat 3, 3 dice and 2 Wounds back a round put it just above the owlbear, and make fire matter at level 7 (43% to 55%). For a 4AD party it's the worst boss in the book (1.04–1.35 deaths per fight at level 1).
- **The giant python** started with a Squeeze of Harm 2 and a STR roll against its Threat to break free: a held level 1 fighter died in two squeezes. A Squeeze of 1 Wound, and breaking free without the Threat, put it at 62–64% for a level 1 fighter, between the black bear and the grizzly (71% once big monsters wear down, below).
- **The ochre jelly isn't a 4AD boss.** With the boss rule (Wounds × 3) it took 12 rounds and killed 1.9 PCs per fight; as written it divides into a crowd of its own and a party handles it (99–100%).
- **Not simulated:** a troll getting back up, mummy rot, the water for fishmen, a gargoyle's ambush and flight, a python swallowing a PC, and acid against Kal-Arath armour (which adds to Footing).

### Big monsters wear down (after v0.61)

Big monsters now roll one action die fewer once they've taken half their Wounds (measured in v0.62, before the simulator dropped the old rule). Same solo fighter, 1,000 fights per cell, win rate at levels 1 / 4 / 7, without and with:

| Monster | Without | Wears down |
|---|---|---|
| Ogre | 86 / 92 / 99% | 89 / 93 / 100% |
| Black bear | 82 / 88 / 98% | 82 / 90 / 99% |
| Grizzly bear | 55 / 67 / 92% | 60 / 72 / 93% |
| Giant scorpion | 61 / 72 / 94% | 70 / 78 / 94% |
| Owlbear | 25 / 31 / 60% | 29 / 40 / 66% |
| Giant python | 62 / 73 / 91% | 68 / 76 / 94% |

- **A few points easier, a little shorter**, and the fight turns once the monster is hurt badly: that's the point. The owlbear is still the deadliest beast after the troll, which doesn't wear down (it regenerates).
- The bestiary tables in this document were rerun with it, and with the gargoyle's +1 harm from crushing weapons. Older rows moved by no more than run-to-run noise otherwise.

### Bosses (after v0.61)

Three bosses try out the boss tools: **phases** (the young dragon takes to the air, the vampire turns into bats), a **signature move** announced in Act 1 that lands at the end of Act 6 unless the boss is hurt first (Fire Breath, All Heads Strike, the Enthralling Gaze), and **body parts** (the hydra's heads are a squad). Injuries can't take a boss out; they cost it a die instead. Win rate / PC deaths per fight / rounds, 1,000 fights per cell, from v0.63 (Recover at +d6; the notes below were written for v0.62):

| Boss | Solo BX fighter, level 1 | Level 4 | Level 7 |
|---|---|---|---|
| Young dragon | 4% / 0.73 / 3.0 | 7% / 0.72 / 3.8 | 26% / 0.61 / 5.4 |
| Hydra, 5 heads | 36% / 0.48 / 5.4 | 46% / 0.41 / 6.4 | 76% / 0.19 / 7.1 |
| Hydra, 5 heads, torch | 47% / 0.41 / 4.9 | 57% / 0.33 / 5.6 | 89% / 0.09 / 5.4 |
| Vampire | 25% / 0.57 / 6.0 | 34% / 0.50 / 7.2 | 76% / 0.20 / 8.3 |
| Vampire and 2 ghouls | 10% / 0.68 / 4.6 | 15% / 0.65 / 6.1 | 46% / 0.44 / 9.3 |

| Boss | 4AD, 3 PCs, level 1 | 4 PCs, level 1 | 3 PCs, level 3 | 4 PCs, level 3 |
|---|---|---|---|---|
| Young dragon | 69% / 0.83 / 5.0 | 93% / 0.39 / 4.3 | 89% / 0.35 / 4.1 | 98% / 0.14 / 3.4 |
| Hydra, 6 / 7 heads | 93% / 0.31 / 4.1 | 96% / 0.40 / 4.0 | 99% / 0.10 / 3.0 | 100% / 0.13 / 2.9 |
| Vampire (boss rule) | 72% / 0.68 / 6.2 | 88% / 0.49 / 6.4 | 92% / 0.25 / 5.0 | 99% / 0.09 / 4.8 |
| Vampire and 3 / 4 ghouls | 51% / 1.26 / 6.8 | 81% / 0.87 / 6.5 | 82% / 0.61 / 6.4 | 97% / 0.27 / 5.3 |

- **For a 4AD party, the dragon and the hydra sit with the owlbear and the troll** (0.4–0.9 deaths per fight at level 1). The vampire as written was too easy for a party (99% and 0.06 deaths for four PCs): its bats scatter after a couple of hits from four heroes. With the boss rule in its first phase it's level with the dragon.
- **The hydra's regrowth** first brought back one head every round a head was cut off. A solo fighter can rarely cut off more than one a round, so the hydra never shrank: 2% at level 1, 8% at level 7, in 16 rounds. Now a head grows back only if exactly one was cut off that round, so Cut through (two at once) or a torch beats it, and the fight takes 5–7 rounds.
- **The young dragon** is out of reach for a solo fighter until level 7 (29%), and for a Kal-Arath warrior at any level. In the air, the simulated fighter waits with a Set Up for it to swoop.
- **A vampire "win" is driving it off**: once its bats scatter, it's back in its coffin.
- **A Kal-Arath warrior** beats none of them alone: at level 5, the dragon 0%, the vampire 6%, the hydra 20%.
- **Not simulated:** reach and ranged attacks against the dragon in the air, the dragon's Tail Sweep and Wing Buffet hitting more than one PC, and the coffin.

## B/X connector

All the numbers in the [core rules section](#core-rules-v06) and the [bestiary section](#the-bestiary-against-a-bx-fighter) use the B/X connector's conversions (the simulator's `BUILDS`, `make_pc` and `Fight.nb`).

**A smart solo fighter at each level** (sword, chain + shield; 1,000 fights per cell; win rate, then average rounds):

| Level | 2 wolves | 3 orcs + captain | 1 ogre | 2 ogres |
|---|---|---|---|---|
| 1 | 96%, 3.6 | 84%, 3.0 | 84%, 5.5 | 40%, 6.4 |
| 4 | 99%, 3.4 | 92%, 3.1 | 91%, 5.4 | 52%, 6.8 |
| 7 | 100%, 2.8 | 98%, 2.4 | 98%, 4.2 | 85%, 7.4 |

On the d20 core (v0.4), the same fighter won 95%, 82%, 82% and 40% at level 1. The 2d6 conversion was tuned to match (v0.6: 95%, 81%, 89% and 49%; since v0.61 the ogres are tougher and monster footwork is gone): an ability bonus of (score − 10) ÷ 2, success on 7, Armour and Threat halved and rounded up, and level bonuses every 4 levels for fighters. BX's own modifier table (−3 to +3) made fights too hard, and a level bonus every 3 levels made higher levels too easy.

Healing between fights isn't simulated: every simulated fight starts fresh.

---

## Four Against Darkness

### The connector against plain 4AD

The simulator compares each encounter under plain 4AD combat and under this connector, using the same party: a warrior, a cleric, a rogue and a wizard (or, for a party of three, a warrior, a cleric and a wizard), playing well, without spells or magic items ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py), switches `--fad 2000`, with `--fad-level 3` for level 3). Win rate / PC deaths per fight / rounds, 2,000 fights per cell:

| Encounter | Plain 4AD, level 1 | Connector, level 1 | Plain 4AD, level 3 | Connector, level 3 |
|---|---|---|---|---|
| 6 level 1 vermin | 100% / 0.00 / 1.0 | 100% / 0.02 / 1.3 | 100% / 0.00 / 1.0 | 100% / 0.01 / 1.2 |
| 4 level 2 vermin | 100% / 0.00 / 1.1 | 100% / 0.01 / 1.2 | 100% / 0.00 / 1.1 | 100% / 0.00 / 1.1 |
| 5 level 3 minions | 100% / 0.00 / 1.5 | 100% / 0.02 / 1.7 | 100% / 0.00 / 1.3 | 100% / 0.01 / 1.5 |
| 4 level 4 minions | 100% / 0.01 / 1.9 | 100% / 0.01 / 1.4 | 100% / 0.00 / 1.6 | 100% / 0.01 / 1.3 |
| 6 level 4 minions | 100% / 0.07 / 2.4 | 100% / 0.04 / 1.9 | 100% / 0.00 / 2.0 | 100% / 0.02 / 1.7 |
| Level 4 weird monster, 4 life | 100% / 0.00 / 1.8 | 100% / 0.01 / 2.0 | 100% / 0.00 / 1.6 | 100% / 0.01 / 1.8 |
| Level 5 weird monster, 4 life, 2 attacks | 100% / 0.03 / 2.6 | 100% / 0.08 / 2.6 | 100% / 0.00 / 1.9 | 100% / 0.02 / 2.1 |
| Level 5 boss, 6 life, big | 100% / 0.14 / 3.7 | 99% / 0.11 / 3.5 | 100% / 0.00 / 2.8 | 100% / 0.02 / 2.7 |
| Level 5 boss, 6 life, 3 attacks | 100% / 0.27 / 3.8 | 98% / 0.19 / 3.5 | 100% / 0.01 / 2.8 | 100% / 0.06 / 2.7 |
| Level 6 boss, 5 life, 2 attacks | 99% / 0.35 / 5.0 | 100% / 0.10 / 2.9 | 100% / 0.01 / 3.2 | 100% / 0.03 / 2.4 |

- **At level 1, the connector keeps 4AD's difficulty:** level 5 bosses kill about as many PCs as in plain 4AD, and minion fights stay quick.
- **The level 6 boss is easier** under the connector (0.10 deaths per fight instead of 0.35). In plain 4AD, a level 6 monster needs a 6 to hit, so even a warrior misses most of the time; on 2d6 its Armour 3 is a steep snag but not a wall.
- **Weird monsters hit a little harder** (0.01–0.08 deaths per fight instead of 0.00–0.03), because they act more often than their 4AD attack count.
- **Higher-level parties stay in a little more danger.** In plain 4AD, a level 3 party almost never loses anyone, because +3 on a d6 is enormous. Under the connector, class bonuses are halved, so bosses still kill a level 3 character now and then (0.02–0.06 deaths per fight).
- **A party of three** (warrior, cleric, wizard; `--fad-party warrior,cleric,wizard`) takes more risk, in plain 4AD and under the connector alike. At level 1, bosses kill 0.22–0.44 PCs per fight under the connector, against 0.23–0.81 in plain 4AD; the level 6 boss is again the exception (0.22 against 0.81). Minion fights stay safe (0.01–0.06 deaths).
- **The conversion.** A base bonus of +1, class bonuses halved and rounded up, and the d20 version's monster numbers halved and rounded up. A base of +0 made level 1 boss fights far deadlier than plain 4AD (0.47–0.84 deaths per boss fight; `--d6-fad-base 0`). Class bonuses at full value (`--d6-fad full`) keep a level 3 party almost as safe as in plain 4AD (0.01–0.04 deaths per boss fight); halving them keeps bosses a threat as the party levels, as the d20 version did.
- **Not simulated:** spells, magic items, class abilities other than the warrior's, cleric's and rogue's level bonuses, corridors, the first-strike and wandering-monster rules (the simulator uses the Close Quarters surprise roll), and 4AD's special monster rules. The simulated 4AD baseline is plain combat: exploding 6s on attacks, 1s always failing, boss level dropping at half life, and morale.

### The bestiary against a 4AD party

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary-host fad`, with `--bestiary` for the fight table, `--budget` for the budget table, `--fad-party warrior,cleric,wizard` for three characters, and `--party-boss` for the boss rule). The parties are the ones in the previous section, at 4AD levels 1, 3 and 5. Each cell is 600 fights (600 for the budget table too). The table is from v0.63, with Recover at +d6 and a free Prepare; the notes below it were written for v0.62. Win rate / PC deaths per fight / rounds:

| Encounter | 3 PCs, level 1 | 4 PCs, level 1 | 3 PCs, level 3 | 4 PCs, level 3 | 3 PCs, level 5 | 4 PCs, level 5 |
|---|---|---|---|---|---|---|
| 8 goblins | 100% / 0.12 / 2.4 | 100% / 0.06 / 2.0 | 100% / 0.05 / 1.9 | 100% / 0.03 / 1.6 | 100% / 0.03 / 1.7 | 100% / 0.01 / 1.5 |
| 6 bandits | 100% / 0.04 / 2.0 | 100% / 0.03 / 1.7 | 100% / 0.03 / 1.7 | 100% / 0.02 / 1.5 | 100% / 0.02 / 1.6 | 100% / 0.01 / 1.4 |
| 5 orcs + captain | 99% / 0.13 / 1.8 | 100% / 0.08 / 1.5 | 100% / 0.07 / 1.6 | 100% / 0.03 / 1.4 | 100% / 0.03 / 1.4 | 100% / 0.03 / 1.3 |
| 1 ogre (boss) | 98% / 0.11 / 3.8 | 100% / 0.06 / 4.0 | 100% / 0.02 / 3.0 | 100% / 0.02 / 3.3 | 100% / 0.02 / 2.6 | 100% / 0.01 / 3.1 |
| 4 wolves | 100% / 0.04 / 2.8 | 100% / 0.01 / 2.2 | 100% / 0.01 / 2.3 | 100% / 0.01 / 2.0 | 100% / 0.01 / 2.2 | 100% / 0.00 / 1.9 |
| 1 black bear (boss) | 99% / 0.08 / 3.0 | 100% / 0.07 / 3.0 | 100% / 0.03 / 2.4 | 100% / 0.02 / 2.8 | 100% / 0.02 / 2.1 | 100% / 0.02 / 2.5 |
| 3 giant spiders | 100% / 0.03 / 1.6 | 100% / 0.02 / 1.3 | 100% / 0.00 / 1.4 | 100% / 0.00 / 1.2 | 100% / 0.00 / 1.4 | 100% / 0.00 / 1.2 |
| 6 skeletons | 100% / 0.07 / 2.4 | 100% / 0.03 / 1.8 | 100% / 0.04 / 2.0 | 100% / 0.03 / 1.6 | 100% / 0.01 / 1.9 | 100% / 0.01 / 1.5 |
| 4 ghouls | 100% / 0.03 / 2.5 | 100% / 0.01 / 2.0 | 100% / 0.01 / 2.0 | 100% / 0.01 / 1.8 | 100% / 0.01 / 2.0 | 100% / 0.01 / 1.7 |
| 1 wraith (boss, silver) | 98% / 0.12 / 3.2 | 100% / 0.07 / 3.4 | 99% / 0.06 / 2.5 | 100% / 0.02 / 2.7 | 100% / 0.03 / 2.2 | 100% / 0.02 / 2.6 |
| 1 owlbear (boss) | 84% / 0.45 / 4.5 | 94% / 0.37 / 4.7 | 97% / 0.15 / 3.6 | 99% / 0.11 / 3.9 | 99% / 0.08 / 3.2 | 100% / 0.07 / 3.5 |
| 3 harpies | 100% / 0.06 / 2.3 | 100% / 0.04 / 1.9 | 100% / 0.03 / 1.9 | 100% / 0.02 / 1.6 | 100% / 0.02 / 1.8 | 100% / 0.01 / 1.6 |
| 4 guards + captain | 99% / 0.07 / 2.4 | 100% / 0.04 / 1.9 | 100% / 0.05 / 2.0 | 100% / 0.01 / 1.8 | 100% / 0.03 / 1.8 | 100% / 0.01 / 1.6 |
| 10 giant rats | 100% / 0.11 / 2.8 | 100% / 0.09 / 2.3 | 100% / 0.05 / 2.3 | 100% / 0.04 / 1.9 | 100% / 0.02 / 2.2 | 100% / 0.01 / 1.8 |
| 5 giant bats | 100% / 0.04 / 3.5 | 100% / 0.02 / 2.8 | 100% / 0.01 / 2.8 | 100% / 0.01 / 2.4 | 100% / 0.01 / 2.5 | 100% / 0.00 / 2.2 |
| 5 skeleton archers | 100% / 0.02 / 1.9 | 100% / 0.02 / 1.6 | 100% / 0.01 / 1.8 | 100% / 0.01 / 1.4 | 100% / 0.00 / 1.7 | 100% / 0.00 / 1.4 |
| 3 boars | 100% / 0.07 / 2.2 | 100% / 0.04 / 1.8 | 100% / 0.03 / 1.9 | 100% / 0.01 / 1.6 | 100% / 0.02 / 1.9 | 100% / 0.01 / 1.5 |
| 1 giant scorpion (boss) | 98% / 0.13 / 4.0 | 99% / 0.08 / 4.0 | 100% / 0.04 / 3.2 | 100% / 0.02 / 3.3 | 100% / 0.02 / 2.7 | 100% / 0.00 / 3.0 |
| 1 grizzly bear (boss) | 96% / 0.20 / 3.9 | 98% / 0.16 / 4.0 | 100% / 0.06 / 3.2 | 100% / 0.04 / 3.2 | 100% / 0.03 / 2.9 | 100% / 0.04 / 3.1 |
| 8 zombies | 99% / 0.18 / 4.5 | 100% / 0.07 / 3.2 | 100% / 0.07 / 3.3 | 100% / 0.04 / 2.7 | 100% / 0.03 / 3.0 | 100% / 0.01 / 2.5 |
| 1 mummy (boss) | 91% / 0.37 / 6.2 | 97% / 0.20 / 5.8 | 99% / 0.08 / 4.3 | 100% / 0.06 / 4.8 | 100% / 0.03 / 3.7 | 100% / 0.02 / 4.3 |
| 5 fishmen | 100% / 0.07 / 3.4 | 100% / 0.04 / 2.8 | 100% / 0.01 / 2.5 | 100% / 0.03 / 2.4 | 100% / 0.01 / 2.3 | 100% / 0.01 / 2.1 |
| 6 cultists + priest | 99% / 0.07 / 1.8 | 100% / 0.05 / 1.5 | 100% / 0.04 / 1.5 | 100% / 0.02 / 1.3 | 100% / 0.02 / 1.4 | 100% / 0.01 / 1.2 |
| 1 giant python (boss) | 94% / 0.24 / 4.2 | 99% / 0.14 / 4.3 | 99% / 0.06 / 3.4 | 100% / 0.02 / 3.4 | 100% / 0.03 / 3.0 | 100% / 0.02 / 3.2 |
| 1 troll (boss) | 56% / 1.13 / 9.0 | 76% / 0.93 / 9.0 | 81% / 0.56 / 8.9 | 96% / 0.23 / 7.3 | 94% / 0.26 / 7.5 | 99% / 0.11 / 6.3 |
| 1 ochre jelly | 100% / 0.11 / 5.1 | 100% / 0.04 / 3.7 | 100% / 0.04 / 4.5 | 100% / 0.01 / 3.4 | 100% / 0.03 / 4.4 | 100% / 0.01 / 3.4 |
| 3 gargoyles | 98% / 0.09 / 5.6 | 100% / 0.05 / 4.3 | 100% / 0.05 / 4.2 | 100% / 0.02 / 3.4 | 100% / 0.01 / 3.6 | 100% / 0.01 / 3.2 |

- **Groups play like 4AD minions:** quick fights (1.5–3 rounds) with a small risk to one character.
- **The boss rule.** Unscaled, a lone ogre or owlbear lasts barely more than a round against four characters, and kills almost nobody. A lone monster gets **Wounds × (characters − 1)** and **+2 action dice, up to 4** (switch `--party-boss n-1:2:4`). Against four level 1 characters the ogre, black bear, wraith and giant scorpion kill 0.08–0.12 PCs per fight, the grizzly 0.23, and the owlbear 0.60, in 3–5 rounds; a 4AD level 5 boss kills 0.11–0.19 (previous section).
- **Why × (characters − 1).** In v0.6 the rule was Wounds × characters and +2 dice, tuned when larger monsters had 2 × HD − 1 Wounds and at most 2 dice of their own. With v0.61's tougher big monsters that made the owlbear kill 0.92 PCs per fight against four characters, and the grizzly and scorpion about 0.45 (fights of 5–7 rounds). Capping the dice at 4 alone wasn't enough (owlbear 0.69); × 2 Wounds against four made bosses too easy again (0.09–0.15, owlbear 0.31).
- **Three characters** have a harder time, as they do in plain 4AD: bosses (× 2 Wounds) kill 0.10–0.18 PCs per fight at level 1, the grizzly 0.40, and the owlbear 0.81. In plain 4AD, three characters lose 0.23–0.81 PCs per fight to the bosses in the previous section.
- **Not modelled:** spells (Sleep would end most group fights at once), magic items, corridors, ambush, flight, and weapons that can't hurt a monster.

---

## Kal-Arath

### The connector against plain Kal-Arath

The simulator compares each fight under plain Kal-Arath combat and under this connector, for one level 1 warrior (STR +2, TOU +1, AGI +1, medium armour, sword, no skills or fate points), with HP rolled (d6 + TOU) or taken at maximum ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py), switches `--kal 2000`, with `--kal-hp max` or `roll`). The enemies are shaped like Kal-Arath stat lines. Win rate and average rounds, 2,000 fights per cell:

| Encounter | Kal-Arath, max HP | Connector, max HP | Kal-Arath, rolled HP | Connector, rolled HP |
|---|---|---|---|---|
| 3 beasts, d6 HP each | 67%, 3.0 | 71%, 1.8 | 52%, 2.5 | 60%, 1.6 |
| 2 thugs, 2d6 HP, armour 1 | 58%, 4.2 | 57%, 3.0 | 43%, 3.4 | 47%, 2.5 |
| 2 wolves, 2d6 HP, 2 attacks | 45%, 2.7 | 48%, 2.2 | 37%, 2.2 | 39%, 1.9 |
| Duelist, 3d6 HP, armour 2, 2 attacks | 37%, 4.1 | 66%, 3.6 | 29%, 3.1 | 60%, 3.1 |
| Big beast, 4d6 HP, armour 1 | 65%, 5.3 | 65%, 2.8 | 53%, 4.6 | 59%, 2.4 |
| Champion, 5d6 HP, armour 2, heavy, 2 attacks | 7%, 3.4 | 17%, 3.3 | 5%, 2.6 | 13%, 2.7 |

- **The connector keeps Kal-Arath's lethality.** Win rates stay within about 10 points of plain Kal-Arath, except for the duelist, and the ordering of threats is the same: a level 1 hero alone is in real danger from almost anything.
- **The same roll.** Because the bonus is the stat − 1, a roll with no edges or snags succeeds exactly as often as in Kal-Arath; the differences come from Threat and Armour, harm, Footing and action dice. With a bonus equal to the stat, the hero won too easily. With the stat − 1 and monster Threat and Armour halved and rounded up, weak monsters were too hard, so they're rounded down.
- **Heavily armoured enemies are easier** under the connector (the duelist: 66% instead of 37%), because Guard soaks once while Kal-Arath armour soaks every hit.
- **Fights are shorter**: about 2–4 rounds instead of 3–5, because harm grows with a good roll.
- **Block or dodge** (v0.63): a hero dodges with AGI − 1 or blocks with STR − 2, and only a block ripostes. Blocking at STR − 1, like every other roll, made the connector 15–20 points easier than plain Kal-Arath (two thugs: 58% instead of 43%); at STR − 2 a strong warrior blocks at the bonus he used to defend with, and the results are the same as before.
- **Losses differ in kind:** in plain Kal-Arath every loss here is a trip to the Death and Wounding table (not modelled); under the connector three to four in five losses are deaths, the rest Down and dying or stable.
- **Not simulated:** skills, fate points, spells, shields, criticals and fumbles in plain Kal-Arath, monster specials, Kal-Arath's morale triggers (the simulator uses the core ones), and characters above level 1.
- **Kal-Arath's optional level modifier is dropped.** A flat bonus on both attack and defense (level 1 solo warrior, 2,000 fights each): against two thugs +0/+1/+2/+3 wins 43/65/83/94%; against the 5d6 champion 12/26/49/73%. Each +1 is worth 15–20 points of win rate, and levels already raise Footing and Wounds, so the connector doesn't use it.

These numbers come from a first pass: the connector's numbers were tuned against a plain-Kal-Arath baseline that leaves out skills and fate, which make real characters sturdier. If your table plays Kal-Arath "pulp" (max HP, a skill or two), compare with the max-HP columns.

### The bestiary against a Kal-Arath warrior

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--bestiary-host kal`, with `--bestiary` for the fight table and `--budget` for the budget table). The PC is the same warrior as in the previous section, with average HP, at Kal-Arath levels 1, 3 and 5. Each cell is 1,000 fights (1,500 for the budget table). The table is from v0.63, with Recover at d6 + AGI and a free Prepare. Win rate, then average rounds:

| Encounter | Level 1 | Level 3 | Level 5 |
|---|---|---|---|
| 4 goblins | 80%, 2.4 rounds | 94%, 2.9 | 95%, 2.6 |
| 3 bandits | 66%, 2.7 | 86%, 3.4 | 91%, 3.4 |
| 3 orcs + captain | 46%, 2.0 | 60%, 2.9 | 68%, 3.3 |
| 1 ogre | 50%, 3.8 | 70%, 5.6 | 82%, 6.4 |
| 2 wolves | 70%, 3.2 | 91%, 4.3 | 95%, 4.3 |
| 1 black bear | 48%, 3.0 | 62%, 4.0 | 71%, 4.7 |
| 2 giant spiders | 80%, 2.1 | 95%, 2.5 | 96%, 2.5 |
| 4 skeletons | 69%, 3.3 | 87%, 4.2 | 92%, 4.1 |
| 2 ghouls | 79%, 3.0 | 95%, 3.8 | 98%, 3.6 |
| 1 wraith (silver) | 70%, 4.5 | 78%, 5.5 | 84%, 5.6 |
| 1 owlbear | 19%, 2.7 | 23%, 3.8 | 34%, 4.5 |
| 2 harpies | 52%, 3.0 | 74%, 4.3 | 82%, 4.5 |
| 2 guards + captain | 22%, 2.5 | 34%, 4.2 | 40%, 4.9 |
| 6 giant rats | 66%, 3.0 | 88%, 4.3 | 90%, 4.4 |
| 2 giant bats | 72%, 3.1 | 93%, 4.0 | 98%, 4.0 |
| 3 skeleton archers | 71%, 3.4 | 92%, 4.3 | 95%, 4.2 |
| 1 boar | 93%, 1.7 | 99%, 2.0 | 100%, 1.9 |
| 1 giant scorpion | 30%, 3.4 | 38%, 4.8 | 54%, 5.6 |
| 1 grizzly bear | 31%, 3.1 | 40%, 4.3 | 52%, 5.0 |
| 4 zombies | 69%, 4.3 | 90%, 5.6 | 95%, 5.6 |
| 1 mummy | 52%, 6.6 | 83%, 9.5 | 91%, 9.8 |
| 3 fishmen | 48%, 3.7 | 75%, 5.4 | 87%, 6.4 |
| 3 cultists + priest | 27%, 2.3 | 56%, 3.9 | 66%, 4.6 |
| 1 giant python | 29%, 3.7 | 47%, 5.6 | 57%, 6.6 |
| 1 troll | 8%, 2.9 | 13%, 4.1 | 15%, 5.2 |
| 1 ochre jelly | 7%, 4.8 | 14%, 7.7 | 21%, 9.7 |
| 2 gargoyles | 24%, 5.5 | 49%, 9.3 | 64%, 11.3 |

- **Level 1 is lethal**, as in Kal-Arath: most of these are encounters a BX fighter in chain and shield wins 75–98% of the time. The Kal-Arath warrior has no shield, fewer Wounds and no Armour (their armour adds to Footing instead).
- **Levels help a lot.** By level 5, most of these fights are won 85% of the time or more; orcs with a captain and the ogre stay dangerous, and the town guard is still a bad bet (40% at level 5).
- **The big beasts are deadly at any level** since v0.61 (Wounds 3 × HD − 1 for larger monsters, an extra die for three attacks, Threat 4 for the owlbear): a level 5 warrior beats a black bear 71% of the time, a grizzly 52%, a giant scorpion 54% and an owlbear 34% (v0.6: 90%, 79%, 76% and 67%). They're monsters for a band of heroes, or for running from.
- **Not modelled:** skills, fate points, spells, shields, ambush, flight, and weapons that can't hurt a monster.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
