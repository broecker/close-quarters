# Close Quarters — Monster Conversion & Bestiary (draft v0.4)

These are companion rules to the [Close Quarters combat rules](rules.md). They show how to convert any BX stat block, and include ready-made monsters in four groups: humanoids, animals, undead and mythical beasts.

---

## Converting a BX stat block

| BX stat | Becomes | Conversion |
|---|---|---|
| **HD** | **Threat**: snags on a PC's defense roll | **Threat = HD.** Ignore pluses. Below 1 HD (½, 1−1) counts as 0. |
| **HD** | **Wounds** | **2 × HD − 1** (minimum 1). A plus of +2 or more counts as one more HD (a wolf's 2+2 counts as 3). Leaders get +1. |
| **AC** | **Armour**: snags on a PC's attack roll | **Armour = 9 − AC** (or AAC − 10). AC 7 = 2, AC 6 = 3, AC 5 = 4, AC 3 = 6. |
| **Damage** | **Harm** + damage type | Take the monster's biggest attack: an average of 3.5 or less (d6 and below) is **Harm 1**, 4–6 (d8, d10, 2d4) is **Harm 2**, 7 or more (2d6, 2d8) is **Harm 3**. Add **+1** if it makes several attacks a round **or** is larger than a human (only once, and Harm 3 at most). Tag it bludgeoning, slashing or piercing for injuries. |
| — | **Guard** (0–3): a pool that soaks harm before Wounds | Reckless brutes 0 · trained fighters and skittish creatures 1 · agile, flying or incorporeal creatures 2 · masters 3. Leaders get +1. |
| **Size** | **Larger** | Larger than a human: its heavy attacks cause d6 injuries, and it gets **1 action die per 3 HD**, rounded up (an ogre has 2). |
| **Morale** | Morale | Unchanged. Rolled in the Retreat phase. **Never** (undead, constructs) means it never checks. |
| **Intelligence** | Smart or not | **Smart** enemies roll 2d6 for their act in solo play and pick the one that fits best. Beasts and mindless monsters roll 1d6. |

**Leaders:** 2 action dice, +1 Guard, +1 Wound and the **Command** ability (rules, §8).

**Monsters don't resist death.** At 0 Wounds, or when an injury says "resist death", they're out of the fight.

**Undead** are immune to Sleep and charm, don't bleed, and never check morale.

> *Example:* a BX orc has HD 1, AC 6, a d6 weapon and morale 8. That becomes **Threat 1, Armour 3, Guard 0, Wounds 1, Harm 1** (slashing), morale 8. An ogre (HD 4+1, AC 5, club d10, morale 10) becomes **Threat 4, Armour 4, Guard 1, Wounds 7, Harm 3** (d10 is Harm 2, +1 for being larger), 2 action dice, larger, morale 10.

---

## Building an action block

Every monster gets six acts. Following the same pattern for all of them keeps the blocks readable and lets you roll for them at random:

| Act | Purpose |
|---|---|
| **1–2** | Positioning, tricks and setting up. A good place for moves that **knock the PC out of position**, drain **Footing**, or regain **Guard**. |
| **3** | **Light attack.** The PC defends with advantage. |
| **4** | **Standard attack.** |
| **5** | **Heavy or signature attack.** The PC defends with disadvantage, the attack deals +1 harm, and it causes an injury if it costs a Wound. A monster that's been hurt this round loses its Act 5–6 attack (disruption). |
| **6** | A finisher, a desperate move, or a morale or retreat option. |

Attacks don't list damage: a failed defense deals the monster's **Harm**, as in the rules (§4). An action block only lists what's special: extra effects on a failed defense, conditions, and Guard or Footing changes.

Where an option has a condition (for example "only against a prone PC"), say what happens when the condition isn't met.

**The toolbox.** Most monster tricks are one of these:

| Trick | Effect |
|---|---|
| **Gain Guard** | +1 Guard (up to 3). Often with "the PC is knocked out of position." |
| **Roar** | The next defense roll against this monster's side this round takes 2 snags. |
| **Shove** | The PC rolls STR. Failure: lose 1 Footing and get knocked out of position (prone if already at 0). Cost: lose 1 Footing. |
| **Slam** | As Shove, but a failure knocks the PC **prone**. Big monsters only. |
| **Harry** | A feint. The PC defends with advantage; on a cost or failure they lose 1 Footing instead of taking harm. |
| **Held** | On a failed defense, the PC is held: prone, at 0 Footing, and can't move until they spend an action breaking free. |
| **Finisher** | Heavy attack against a prone or off-balance PC, or kill a downed PC outright. Otherwise use Act 5. |

Since each edge or snag is worth only 1, a trick that is meant to matter should give **2 snags**, cost **Footing**, or move the PC's dice **one step down**.

**Blank template:**

> **Name** *(BX: HD _, AC _, damage _, morale _)*
> Threat _ · Armour _ · Guard _ · Wounds _ · Harm _ (type) · Dice _ · Morale _ · *traits*
>
> | Act | Action |
> |---|---|
> | 1 | |
> | 2 | |
> | 3 | |
> | 4 | |
> | 5 | |
> | 6 | |

---

## Squads and Cut through

Monsters of one type fight in **squads** that share an action die (rules, §8). **Cut through:** when a hit takes out a member of a squad, any harm left over carries to the next member of the same squad.

Cut through keeps fights against hordes of 1-Wound monsters quick without changing who wins: in the simulator, 4 skeletons go from 7.2 rounds to 5.1, and 4 goblins from 3.5 to 2.8. Win rates move by 1–3 points. All the numbers below include it.

---

## How tough is it?

The simulator ran each monster against a **solo fighter** (sword, chain and shield, playing well). The "budget" is the biggest group the fighter beats at least 80% of the time. Use it to size encounters: halve it for a thief or magic-user without spells, and remember that a party of two or three can take much more.

| Monster | Solo budget, level 1 | Level 4 | Level 7 | Typical fight (level 1) |
|---|---|---|---|---|
| Goblin | 8+ | 8+ | 8+ | 4 goblins: 98%, 2.8 rounds |
| Bandit | 7 | 8+ | 8+ | 3 bandits: 99%, 3.3 rounds |
| Orc | 4 (with a captain) | 8+ | 8+ | 3 orcs + captain: 85%, 3.3 rounds |
| Skeleton | 6 | 8+ | 8+ | 4 skeletons: 95%, 5.1 rounds |
| Ghoul | 5 | 7 | 8+ | 2 ghouls: 98%, 3.5 rounds |
| Giant spider | 4 | 7 | 8+ | 2 spiders: 96%, 2.9 rounds |
| Wolf | 3 | 6 | 8+ | 2 wolves: 96%, 4.2 rounds |
| Harpy | 2 | 4 | 8+ | 2 harpies: 91%, 4.1 rounds |
| Black bear | 1 | 2 | 4 | 1 bear: 91%, 2.8 rounds |
| Ogre | 1 | 1 | 2 | 1 ogre: 83%, 4.4 rounds |
| Wraith (silver weapon) | 1 | 1 | 4 | 1 wraith: 89%, 5.7 rounds |
| Owlbear | 0 | 1 | 2 | 1 owlbear: 72%, 4.4 rounds |

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.

---

# Bestiary

## Humanoids

### Goblin
*(BX: HD 1−1, AC 6, weapon d6, morale 7)*
**Threat 0 · Armour 3 · Guard 1 · Wounds 1 · Harm 1** (slashing or piercing) · 1 die per squad · **Morale 7** (9 while their king stands) · In daylight, PCs gain 1 edge on defense rolls against goblins.

| Act | Action |
|---|---|
| **1** | **Scatter:** they duck behind cover and each other. +1 Guard. |
| **2** | **Trip:** a Shove from below. |
| **3** | **Stab:** light attack. |
| **4** | **Spear:** standard attack. |
| **5** | **Swarm:** heavy attack if another goblin has already attacked this PC this round, or the squad has 2 or more goblins. Otherwise a Spear. |
| **6** | **Cheap Shot:** a finisher. Otherwise Swarm. |

*Tactics:* fodder that breaks easily. Goblins are only dangerous in big numbers, or when a Trip lands and the Cheap Shots follow. Give them a boss (a hobgoblin, using the Orc Captain block) to hold them together.

### Bandit
*(BX: HD 1, AC 6, short sword d6 or short bow d6, morale 8)*
**Threat 1 · Armour 3** (leather + shield) **· Guard 1 · Wounds 1 · Harm 1** (slashing, or piercing at range) · 1 die · **Morale 8** · Smart.

| Act | Action |
|---|---|
| **1** | **Your Purse or Your Life:** the bandit demands surrender. If a PC answers with an attack, the bandit gains +1 Guard. **Or Steady:** +1 Guard. |
| **2** | **Flank:** the bandits spread out. The PC is knocked out of position, and for the rest of the round defends against every bandit with 2 snags. **Or Dirt in the Eyes:** the PC rolls DEX, and on a failure their next roll is one step worse. |
| **3** | **Quick Cut:** light attack. |
| **4** | **Strike:** standard attack. **Or Loose Arrow:** standard ranged attack. |
| **5** | **Gang Up:** heavy attack if another bandit is next to the same PC. Otherwise a Strike. **Or Grab:** on a failed defense, the PC is held instead of taking harm. |
| **6** | **Cut and Run:** if any bandit is hurt or down, this one flees without checking morale. Otherwise a Quick Cut. **Or Hostage:** it grabs a helpless person nearby and makes demands. |

*Tactics:* cowardly opportunists. They set up with Flank so the Gang Up lands, and run as soon as it goes wrong.

### Orc
*(BX: HD 1, AC 6, weapon d6, morale 8)*
**Threat 1 · Armour 3** (crude armour + shield) **· Guard 0 · Wounds 1 · Harm 1** (slashing or piercing) · 1 die per squad · **Morale 8** · In daylight, PCs gain 1 edge on defense rolls against orcs.

| Act | Action |
|---|---|
| **1** | **War Cry:** a Roar. |
| **2** | **Shove:** they charge in. |
| **3** | **Hack:** light attack. |
| **4** | **Chop:** standard attack. |
| **5** | **Overhead Smash:** heavy attack. The squad's Guard drops to 0 until its next action. |
| **6** | **Stomp the Fallen:** a finisher, against prone or downed PCs only. **Otherwise Squabble:** with no leader present, the orc grabs loot or starts a fight with another orc. With a leader present, it makes an Overhead Smash instead. |

*Tactics:* the opposite of wolves. Orcs have no Guard and hit hard, but leave themselves open. They're usually fielded in squads, and a PC with their back to a doorway faces one orc at a time.

### Orc Captain (leader)
*(BX: orc leader, HD 2, AC 6, heavy blade d8, morale 8)*
**Threat 2 · Armour 3 · Guard 1 · Wounds 4 · Harm 2** (slashing) · **2 dice** · **Morale 8** (the group uses it while he stands) · Smart · Command.

| Act | Action |
|---|---|
| **1** | **Close Ranks!** Every orc within earshot gains +1 Guard. |
| **2** | **Drive Them On:** one squad makes a Shove right away (a free Command). |
| **3** | **Backhand:** light attack. |
| **4** | **Cleave:** standard attack. If it hits, the next orc to attack that PC this round adds 2 snags to the defense. |
| **5** | **Executioner's Blow:** heavy attack. Unlike ordinary orcs, he keeps his Guard. |
| **6** | **Hold the Line!** The group automatically passes its next morale check. **Or** he calls a squad that has fled back into the fight. |
| **Any** | **Command:** instead of using his own block, he has one squad act again at this act's number. |

*Tactics:* he usually puts one die on a group action and the other on a Command, so that a squad attacks twice. That makes him the top target. PCs who hurt him before his Command acts can cancel it. When he falls, the orcs check morale at −2.

### Ogre
*(BX: HD 4+1, AC 5, club d10, morale 10)*
**Threat 4 · Armour 4 · Guard 1 · Wounds 7 · Harm 3** (bludgeoning) · **2 dice** · Larger · **Morale 10**.

| Act | Action |
|---|---|
| **1** | **Roar.** |
| **2** | **Grab:** a Slam. It hauls the PC off their feet and throws them down. |
| **3** | **Backhand:** light attack. |
| **4** | **Club:** standard attack. |
| **5** | **Smash:** heavy attack (d6 injury if it costs a Wound). |
| **6** | **Stomp:** a finisher, against prone or downed PCs. Otherwise a Smash. |

*Tactics:* two dice and Harm 3 make every round dangerous. Hurt it early in the round to spoil its Smash, keep your back to something solid, and don't stay prone.

---

## Animals

### Wolf
*(BX: HD 2+2, AC 7, bite d6, morale 8)*
**Threat 2 · Armour 2 · Guard 2 · Wounds 5 · Harm 1** (piercing) · 1 die each (squads of 2 in larger packs) · **Morale 8** (6 when alone).

| Act | Action |
|---|---|
| **1** | **Circle:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Harry.** |
| **3** | **Snap:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Drag Down:** heavy attack. On a failed defense, the PC is also knocked **prone**. If another wolf has already attacked this PC this round, the defense takes 2 snags (not with their back to the wall). |
| **6** | **Go for the Throat:** a finisher, with a d6 injury even though the wolf is smaller. Otherwise Drag Down. |

*Tactics:* pack hunters. Random rolls already produce the right behaviour: circling to break the PC's position, harrying to wear down Footing, then dragging prey down.

### Black Bear
*(BX: HD 4, AC 6, claw d3 / claw d3 / bite d6, morale 7)*
**Threat 4 · Armour 3 · Guard 0 · Wounds 7 · Harm 2** (slashing; d6 bite, +1 for several attacks) · **2 dice** · Larger · **Morale 7**.

| Act | Action |
|---|---|
| **1** | **Rear Up:** a Roar. |
| **2** | **Swat:** a Shove. |
| **3** | **Claw:** light attack. |
| **4** | **Maul:** standard attack. |
| **5** | **Bear Hug:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Savage:** a finisher, also against a held PC. Otherwise a Bear Hug. |

*Tactics:* no Guard, so a bear goes down fast once you hit it, usually in 2–3 rounds. Its two dice and the Hug make it dangerous at level 1. A wounded bear checks morale and often lumbers off.

> *Grizzly:* BX HD 5 and a 2d8 hug become **Threat 5, Wounds 9, Harm 3**, morale 8. Not simulated; expect something close to an owlbear.

### Giant Spider
*(BX: crab spider, HD 2, AC 7, bite d8 + poison, morale 7)*
**Threat 2 · Armour 2 · Guard 1 · Wounds 3 · Harm 2** (piercing) · 1 die · **Morale 7** · Ambusher: it surprises on 1–4.

| Act | Action |
|---|---|
| **1** | **Skitter:** +1 Guard. It scuttles up a wall or into the dark. |
| **2** | **Web:** the PC rolls DEX. Failure: they're stuck, lose 2 Footing, are knocked out of position, and can't move or Dash until they spend an action breaking free. Cost: lose 1 Footing. |
| **3** | **Leg Rake:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Venom Bite:** heavy attack. **Poison:** if it costs a Wound, the PC rolls CON (TN −1). Failure: poisoned; lose an action die until the poison is treated or you rest. |
| **6** | **Wrap Up:** a finisher. Otherwise a Venom Bite. |

*Tactics:* the danger is the ambush and the poison, not the fight itself. A poisoned PC with one action die can't Recover and attack in the same fight.

---

## Ghosts and undead

### Skeleton
*(BX: HD 1, AC 7, weapon d6, morale 12)*
**Threat 1 · Armour 2 · Guard 1 · Wounds 1 · Harm 1** (slashing) · 1 die per squad · **Morale never** · Undead. **Bones:** piercing weapons deal 1 less harm to skeletons.

| Act | Action |
|---|---|
| **1** | **Shield Wall:** +1 Guard. |
| **2** | **Reassemble:** once per squad, a fallen skeleton rises again with 1 Wound, unless bludgeoning harm took it out. If none can, Shield Wall. |
| **3** | **Jab:** light attack. |
| **4** | **Hack:** standard attack. |
| **5** | **Relentless Blow:** heavy attack. |
| **6** | **No Mercy:** a finisher. Otherwise a Relentless Blow. |

*Tactics:* weak one at a time, but they never break, so a fight with them lasts until the last one falls. Maces and hammers stop them getting back up. *The Bones rule isn't simulated.*

### Ghoul
*(BX: HD 2, AC 6, claw d3 / claw d3 / bite d3 + paralysis, morale 9)*
**Threat 2 · Armour 3 · Guard 1 · Wounds 3 · Harm 2** (slashing; d3, +1 for several attacks) · 1 die · **Morale 9** · Undead.

**Paralysis:** when a ghoul's claw or bite gets through (a failed defense), the PC rolls CON (TN −1). Failure: **paralysed**. They're prone and at 0 Footing, and standing up again takes their free move. Elves are immune.

| Act | Action |
|---|---|
| **1** | **Lope:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Feint:** a Harry. |
| **3** | **Claw:** light attack, with paralysis. |
| **4** | **Claw and Bite:** standard attack, with paralysis. |
| **5** | **Feast:** heavy attack against a prone or off-balance PC. Otherwise Claw and Bite. |
| **6** | **Drag Off:** a finisher. A ghoul that downs a PC drags them away instead of killing them, if it can. |

*Tactics:* the claws are weak, but paralysis sets up the Feast. Keep your Footing up and they're manageable; in packs of 4 or more they get deadly.

### Wraith
*(BX: HD 4, AC 3, touch d6 + energy drain, morale 12, harmed only by silver or magic)*
**Threat 4 · Armour 6 · Guard 2 · Wounds 7 · Harm 1** · 1 die · **Morale never** · Smart · Undead · Flies.

**Incorporeal:** ordinary weapons only take away its Guard, never its Wounds. They still disrupt its heavy attacks. Silver and magic weapons work normally.

**Drain:** when the wraith's attack gets through, the PC's **maximum Footing** drops by 1 (2 for the Embrace) until they rest a full day. It never drops below 1.

| Act | Action |
|---|---|
| **1** | **Through the Wall:** it sinks into stone and rises behind you. +1 Guard, and the PC is knocked out of position. |
| **2** | **Dread:** the PC rolls CON. Failure: lose 2 Footing and get knocked out of position. Cost: lose 1 Footing. |
| **3** | **Cold Touch:** light attack, with Drain. |
| **4** | **Grasp:** standard attack, with Drain. |
| **5** | **Draining Embrace:** heavy attack, with Drain 2. |
| **6** | **Claim:** a finisher. Otherwise the Embrace. |

*Tactics:* low harm, but every touch makes the PC worse at surviving the next one, and the drain lasts beyond the fight. Without silver, a fighter can only hold it off by stripping its Guard and spoiling its Embrace, so the real answer is to run, or come back prepared. *Simulated with a silver weapon.*

---

## Mythical beasts

### Owlbear
*(BX: HD 5, AC 5, claw d8 / claw d8 / hug 2d8, morale 9)*
**Threat 5 · Armour 4 · Guard 0 · Wounds 9 · Harm 3** (slashing) · **2 dice** · Larger · **Morale 9**.

| Act | Action |
|---|---|
| **1** | **Screech:** a Roar. |
| **2** | **Barrel In:** a Slam. |
| **3** | **Rake:** light attack. |
| **4** | **Claws:** standard attack. |
| **5** | **Crushing Hug:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Rend:** a finisher, also against a held PC. Otherwise a Crushing Hug. |

*Tactics:* the deadliest thing in this list for a level 1 character: a solo fighter wins only 72% against one. Two dice, Harm 3 and the Hug-and-Rend combination punish anyone who loses their Footing. Fight it from a wall or a doorway, and disrupt the Hug.

### Harpy
*(BX: HD 3, AC 7, claw d4 / claw d4 / weapon d6 + charm song, morale 7)*
**Threat 3 · Armour 2 · Guard 2 · Wounds 5 · Harm 2** (slashing; d6, +1 for several attacks) · 1 die · **Morale 7** · Smart · Flies.

| Act | Action |
|---|---|
| **1** | **Take Wing:** +1 Guard. It circles out of melee reach until its next attack; only ranged attacks and reach weapons can hit it. |
| **2** | **Song:** the PC rolls CON. Failure: **charmed**; they walk toward the harpies, are knocked out of position, and lose 2 Footing. Cost: lose 1 Footing. |
| **3** | **Talons:** light attack. |
| **4** | **Dive:** standard attack. |
| **5** | **Snatch:** heavy attack. On a failed defense, the PC is lifted and dropped, and falls **prone**. |
| **6** | **Shriek and Scatter:** if any harpy is hurt or down, this one flies off. Otherwise Talons. |

*Tactics:* they fight from the air and sing PCs out of good positions. Bring a bow or a spear. In a flock, the songs come one after another. *Flight isn't simulated.*

---

## Simulation notes

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switches `--v04b --overflow`, with `--bestiary` for the fight table and `--budget` for the budget table). The PC is a smart solo fighter: STR 13+, a sword, chain and shield. Each cell is 1,000 fights (400 for the budget table).

| Encounter | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| 4 goblins | 98%, 2.8 rounds | 100%, 2.3 | 100%, 2.1 |
| 3 bandits | 99%, 3.3 | 100%, 2.9 | 100%, 2.6 |
| 3 orcs + captain | 85%, 3.3 | 96%, 2.8 | 100%, 2.4 |
| 1 ogre | 83%, 4.4 | 95%, 3.7 | 100%, 3.0 |
| 2 wolves | 96%, 4.2 | 99%, 3.9 | 100%, 3.0 |
| 1 black bear | 91%, 2.8 | 98%, 2.4 | 100%, 2.1 |
| 2 giant spiders | 96%, 2.9 | 100%, 2.4 | 100%, 1.9 |
| 4 skeletons | 95%, 5.1 | 99%, 4.3 | 100%, 3.3 |
| 2 ghouls | 98%, 3.5 | 100%, 3.1 | 100%, 2.5 |
| 1 wraith (silver) | 89%, 5.7 | 97%, 4.6 | 100%, 3.3 |
| 1 owlbear | 72%, 4.4 | 87%, 4.2 | 98%, 3.4 |
| 2 harpies | 91%, 4.1 | 98%, 3.9 | 100%, 3.1 |

- **Undead fights run long** because they never break: 4 skeletons take 5.1 rounds even with Cut through (7.2 without it). Everything else lands in the 3–5 round target.
- **Goblins and bandits are very easy** for a solo fighter, partly because they break quickly. That suits fodder, but if you want them scarier, field more of them or give them a leader.
- **Not modelled:** ambush, flight and reach, the Bones rule, a harpy's Song (it's simulated as a STR roll), and weapons that can't hurt a monster.

---

## Open questions

- Should goblins be tougher (Threat 1), or stay fodder?
- Is the wraith's Drain harsh enough? BX energy drain costs whole levels; this only costs Footing until you rest.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
