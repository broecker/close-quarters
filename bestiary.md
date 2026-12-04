# <!-- slot:bestiary-title -->Close Quarters — Bestiary<!-- /slot --> (draft v0.5)

These are companion rules to the [Close Quarters combat rules](rules.md): how to build an action block, and ready-made monsters in four groups: humanoids, animals, undead and mythical beasts.

<!-- slot:core-only -->
The monsters are written for the BX connector, and each connector says how to use them in its game. `python3 build.py` makes one bestiary per game in [build/](build/), next to that game's rulebook (see [BUILD.md](BUILD.md)).
<!-- /slot -->

---

## Stat lines

Every monster here is already in Close Quarters numbers (Threat, Armour, Guard, Wounds, Harm, action dice)<!-- slot:only-bx -->, with its BX source in brackets<!-- /slot -->. Threat and Armour are on the 2d6 scale: each point is one snag on a PC's roll.<!-- slot:core-only --> To convert a monster from another game, use that game's connector: [BX](connectors/bx.md), [Four Against Darkness](connectors/four-against-darkness.md) or [Kal-Arath](connectors/kal-arath.md).<!-- /slot -->

**Monsters don't resist death.** At 0 Wounds, or when an injury says "resist death", they're out of the fight.

**Undead** are immune to sleep and charm magic, don't bleed, and never check morale.

<!-- slot:using-the-bestiary level=2 --><!-- /slot -->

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
| **Roar** | The next defense roll against this monster's side this round takes 1 snag. |
| **Shove** | The PC <!-- slot:roll-str -->rolls STR<!-- /slot -->. Failure: lose 1 Footing and get knocked out of position (prone if already at 0). Cost: lose 1 Footing. |
| **Slam** | As Shove, but a failure knocks the PC **prone**. Big monsters only. |
| **Harry** | A feint. The PC defends with advantage; on a cost or failure they lose 1 Footing instead of taking harm. |
| **Held** | On a failed defense, the PC is held: prone, at 0 Footing, and can't move until they spend an action breaking free. |
| **Finisher** | Heavy attack against a prone or off-balance PC, or kill a downed PC outright. Otherwise use Act 5. |

On 2d6, a single snag already moves a PC's chances by about one roll in seven, so a trick rarely needs more than **1 snag**. One that is meant to matter can also cost **Footing**, or move the PC's dice **one step down**.

**Blank template:**

> **Name**<!-- slot:only-bx --> *(BX: HD _, AC _, damage _, morale _)*<!-- /slot -->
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

Cut through keeps fights against hordes of 1-Wound monsters quick without changing who wins: in the d20 version's simulations, 4 skeletons went from 7.2 rounds to 5.1, and 4 goblins from 3.5 to 2.8, while win rates moved by 1–3 points. All the numbers below include it.

---

<!-- slot:how-tough-is-it level=2 -->
## How tough is it?

The simulator ran each monster against a **solo fighter** (sword, chain and shield, playing well). The "budget" is the biggest group the fighter beats at least 80% of the time. Use it to size encounters: halve it for a thief or magic-user without spells, and remember that a party of two or three can take much more.

| Monster | Solo budget, level 1 | Level 4 | Level 7 | Typical fight (level 1) |
|---|---|---|---|---|
| Giant rat | 8+ | 8+ | 8+ | 6 rats: 91%, 4.5 rounds |
| Goblin | 7 | 8+ | 8+ | 4 goblins: 97%, 2.8 rounds |
| Bandit | 6 | 8+ | 8+ | 3 bandits: 96%, 3.5 rounds |
| Skeleton archer | 6 | 7 | 8+ | 3 archers: 94%, 4.4 rounds |
| Skeleton | 5 | 6 | 8+ | 4 skeletons: 93%, 4.2 rounds |
| Giant spider | 5 | 6 | 8+ | 2 spiders: 97%, 2.5 rounds |
| Ghoul | 4 | 6 | 8+ | 2 ghouls: 97%, 3.5 rounds |
| Wolf | 4 | 5 | 8+ | 2 wolves: 96%, 3.8 rounds |
| Giant bat | 4 | 6 | 8+ | 2 bats: 97%, 3.9 rounds |
| Orc | 2 (with a captain) | 6 | 8+ | 3 orcs + captain: 82%, 3.2 rounds |
| Harpy | 2 | 4 | 6 | 2 harpies: 87%, 3.8 rounds |
| Boar | 2 | 2 | 6 | 1 boar: 98%, 2.1 rounds |
| Guard | 1 (with a captain) | 3 | 7 | 2 guards + captain: 78%, 4.8 rounds |
| Black bear | 1 | 1 | 4 | 1 bear: 94%, 2.7 rounds |
| Ogre | 1 | 1 | 2 | 1 ogre: 88%, 3.8 rounds |
| Grizzly bear | 1 | 1 | 2 | 1 grizzly: 82%, 3.4 rounds |
| Giant scorpion | 1 | 1 | 2 | 1 scorpion: 80%, 4.8 rounds |
| Wraith (silver weapon) | 1 | 1 | 2 | 1 wraith: 91%, 5.3 rounds |
| Owlbear | 0 | 1 | 1 | 1 owlbear: 76%, 4.0 rounds |

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.
<!-- /slot -->

---

# Bestiary

## Humanoids

### Goblin
<!-- slot:only-bx -->*(BX: HD 1−1, AC 6, weapon d6, morale 7)*<!-- /slot -->
**Threat 0 · Armour 2 · Guard 1 · Wounds 1 · Harm 1** (slashing or piercing) · 1 die per squad · **Morale 7** (9 while their king stands) · In daylight, PCs gain 1 edge on defense rolls against goblins.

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
<!-- slot:only-bx -->*(BX: HD 1, AC 6, short sword d6 or short bow d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2** (leather + shield) **· Guard 1 · Wounds 1 · Harm 1** (slashing, or piercing at range) · 1 die · **Morale 8** · Smart.

| Act | Action |
|---|---|
| **1** | **Your Purse or Your Life:** the bandit demands surrender. If a PC answers with an attack, the bandit gains +1 Guard. **Or Steady:** +1 Guard. |
| **2** | **Flank:** the bandits spread out. The PC is knocked out of position, and for the rest of the round defends against every bandit with 1 snag. **Or Dirt in the Eyes:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->, and on a failure their next roll is one step worse. |
| **3** | **Quick Cut:** light attack. |
| **4** | **Strike:** standard attack. **Or Loose Arrow:** standard ranged attack. |
| **5** | **Gang Up:** heavy attack if another bandit is next to the same PC. Otherwise a Strike. **Or Grab:** on a failed defense, the PC is held instead of taking harm. |
| **6** | **Cut and Run:** if any bandit is hurt or down, this one flees without checking morale. Otherwise a Quick Cut. **Or Hostage:** it grabs a helpless person nearby and makes demands. |

*Tactics:* cowardly opportunists. They set up with Flank so the Gang Up lands, and run as soon as it goes wrong.

### Orc
<!-- slot:only-bx -->*(BX: HD 1, AC 6, weapon d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2** (crude armour + shield) **· Guard 0 · Wounds 1 · Harm 1** (slashing or piercing) · 1 die per squad · **Morale 8** · In daylight, PCs gain 1 edge on defense rolls against orcs.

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
<!-- slot:only-bx -->*(BX: orc leader, HD 2, AC 6, heavy blade d8, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2 · Guard 1 · Wounds 4 · Harm 2** (slashing) · **2 dice** · **Morale 8** (the group uses it while he stands) · Smart · Command.

| Act | Action |
|---|---|
| **1** | **Close Ranks!** Every orc within earshot gains +1 Guard. |
| **2** | **Drive Them On:** one squad makes a Shove right away (a free Command). |
| **3** | **Backhand:** light attack. |
| **4** | **Cleave:** standard attack. If it hits, the next orc to attack that PC this round adds 1 snag to the defense. |
| **5** | **Executioner's Blow:** heavy attack. Unlike ordinary orcs, he keeps his Guard. |
| **6** | **Hold the Line!** The group automatically passes its next morale check. **Or** he calls a squad that has fled back into the fight. |
| **Any** | **Command:** instead of using his own block, he has one squad act again at this act's number. |

*Tactics:* he usually puts one die on a group action and the other on a Command, so that a squad attacks twice. That makes him the top target. PCs who hurt him before his Command acts can cancel it. When he falls, the orcs check morale at −2.

### Guard
<!-- slot:only-bx -->*(BX: fighter level 1, AC 5 (chain), spear d6 or crossbow d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2** (chain) **· Guard 1 · Wounds 1 · Harm 1** (piercing) · 1 die per squad · **Morale 8** (the group uses its captain's 9 while she stands) · Smart.

| Act | Action |
|---|---|
| **1** | **Form Up:** +1 Guard. |
| **2** | **Hem In:** the guards spread around the PC. The PC is knocked out of position, and for the rest of the round defends against every guard with 1 snag. |
| **3** | **Spear Jab:** light attack. |
| **4** | **Thrust:** standard attack. **Or Crossbow:** standard ranged attack. |
| **5** | **Take Them Down:** heavy attack if another guard has already attacked this PC this round, or the squad has 2 or more guards. On a failed defense, the PC is also **held**: the guards want prisoners. Otherwise a Thrust. |
| **6** | **Stand Fast:** while their captain stands, +1 Guard. Without a captain, a guard that's hurt, or whose squad has lost someone, **runs for help**: it leaves the fight, and may come back later with more. Otherwise a Spear Jab. |

*Tactics:* the city watch, a lord's men-at-arms, the gate guards. They're disciplined and armoured, and would rather arrest than kill: Hem In sets up Take Them Down, and a held PC is a prisoner. Without a captain they don't fight to the last; they run for help, so a fight with the watch rarely stays small.

### Guard Captain (leader)
<!-- slot:only-bx -->*(BX: fighter level 3, AC 5 (chain), sword d8, morale 9)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 2 · Wounds 6 · Harm 2** (slashing) · **2 dice** · **Morale 9** (the group uses it while she stands) · Smart · Command.

| Act | Action |
|---|---|
| **1** | **Shields Up!** She and every guard within earshot gain +1 Guard. |
| **2** | **Hem Them In!** Her guards close around one PC, as their Hem In: the PC is knocked out of position and defends against every guard with 1 snag this round. |
| **3** | **Pommel Strike:** light attack. |
| **4** | **Cut:** standard attack. |
| **5** | **Lunge:** heavy attack. |
| **6** | **Call for Reinforcements!** A whistle or a horn: **2 guards** arrive at the start of the round after next, as a new squad (a call in round 1 brings them at the start of round 3). She can call **twice** per fight; after that, **Hold the Line!**: the group automatically passes its next morale check. Like a heavy attack, the call is **spoiled** if she has been hurt earlier in the round, and guards still on their way turn back if she falls before they arrive. |
| **Any** | **Command:** instead of using her own block, she has one squad act again at this act's number. |

*Tactics:* she calls for help at the first chance (in solo play, she takes a 6 on either of her dice while she has calls left), so the clock starts at once. The PCs have three answers: hurt her early in the round to spoil the call, take her down before help arrives, or get out. When she falls, the guards check morale at −2, and the survivors run for help.

### Ogre
<!-- slot:only-bx -->*(BX: HD 4+1, AC 5, club d10, morale 10)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 1 · Wounds 7 · Harm 3** (bludgeoning) · **2 dice** · Larger · **Morale 10**.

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
<!-- slot:only-bx -->*(BX: HD 2+2, AC 7, bite d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 2 · Wounds 5 · Harm 1** (piercing) · 1 die each (squads of 2 in larger packs) · **Morale 8** (6 when alone).

| Act | Action |
|---|---|
| **1** | **Circle:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Harry.** |
| **3** | **Snap:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Drag Down:** heavy attack. On a failed defense, the PC is also knocked **prone**. If another wolf has already attacked this PC this round, the defense takes 1 snag (not with their back to the wall). |
| **6** | **Go for the Throat:** a finisher, with a d6 injury even though the wolf is smaller. Otherwise Drag Down. |

*Tactics:* pack hunters. Random rolls already produce the right behaviour: circling to break the PC's position, harrying to wear down Footing, then dragging prey down.

### Black Bear
<!-- slot:only-bx -->*(BX: HD 4, AC 6, claw d3 / claw d3 / bite d6, morale 7)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 0 · Wounds 7 · Harm 2** (slashing; d6 bite, +1 for several attacks) · **2 dice** · Larger · **Morale 7**.

| Act | Action |
|---|---|
| **1** | **Rear Up:** a Roar. |
| **2** | **Swat:** a Shove. |
| **3** | **Claw:** light attack. |
| **4** | **Maul:** standard attack. |
| **5** | **Bear Hug:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Savage:** a finisher, also against a held PC. Otherwise a Bear Hug. |

*Tactics:* no Guard, so a bear goes down fast once you hit it, usually in 2–3 rounds. Its two dice and the Hug make it dangerous at level 1. A wounded bear checks morale and often lumbers off.

### Grizzly Bear
<!-- slot:only-bx -->*(BX: HD 5, AC 6, claw d4 / claw d4 / bite d8, hug 2d8, morale 8)*<!-- /slot -->
**Threat 3 · Armour 2 · Guard 0 · Wounds 9 · Harm 3** (slashing) · **2 dice** · Larger · **Morale 8**.

**Action block:** as the Black Bear: Rear Up, Swat, Claw, Maul, Bear Hug (held on a failed defense), Savage.

*Tactics:* a black bear with more of everything. Harm 3 and 9 Wounds make it nearly as dangerous as an owlbear, though it's likelier to break off when hurt.

### Boar
<!-- slot:only-bx -->*(BX: HD 3, AC 7, tusk 2d4, morale 9)*<!-- /slot -->
**Threat 2 · Armour 1 · Guard 0 · Wounds 5 · Harm 2** (piercing) · 1 die each · **Morale 9** · **Ferocity:** when a boar is taken out, it makes one last Gore at once.

| Act | Action |
|---|---|
| **1** | **Paw the Ground:** a Roar. |
| **2** | **Charge:** a Slam. A boar is low and heavy enough to knock a PC flat. |
| **3** | **Hook:** light attack. |
| **4** | **Gore:** standard attack. |
| **5** | **Tusk Rip:** heavy attack. On a failed defense, the PC is also **Bleeding**. |
| **6** | **Trample:** a finisher. Otherwise a Tusk Rip. |

*Tactics:* no Guard and a thin hide, so a boar goes down in a couple of rounds, but it charges PCs off their feet and keeps fighting when it should be dead. Ready a spear with Set Up and let the Charge come to you. A sounder of three or four is a real fight. *Ferocity isn't simulated.*

### Giant Rat
<!-- slot:only-bx -->*(BX: HD ½, AC 7, bite d3 + disease, morale 8)*<!-- /slot -->
**Threat 0 · Armour 1 · Guard 1 · Wounds 1 · Harm 1** (piercing) · 1 die per squad · **Morale 8** · Packs of 3–18.

**Filth:** after a fight in which a rat cost them a Wound, the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: fever; −1 max Footing until they've rested a full day. *Not simulated.*

| Act | Action |
|---|---|
| **1** | **Swarm Around:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Underfoot:** a Shove from below. |
| **3** | **Nip:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Swarm:** heavy attack if another rat has already attacked this PC this round, or the squad has 2 or more rats. Otherwise a Bite. |
| **6** | **Gnaw:** a finisher. Otherwise Swarm. |

*Tactics:* vermin. One rat is nothing; a pack keeps knocking the PC out of position and piling on. Put your back to a wall or a doorway so they come one at a time, and expect a long, grinding fight against a big pack.

### Giant Bat
<!-- slot:only-bx -->*(BX: HD 2, AC 6, bite d4, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2 · Guard 2 · Wounds 3 · Harm 1** (piercing) · 1 die each (squads of 2 in bigger flocks) · **Morale 8** · Flies.

| Act | Action |
|---|---|
| **1** | **Flutter:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Swoop:** a Harry. |
| **3** | **Nip:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Latch On:** heavy attack. On a failed defense, the PC is also **Bleeding**. |
| **6** | **Scatter:** if it or its squad has been hurt, it flies off into the dark. Otherwise a Nip. |

*Tactics:* more nuisance than threat. Bats flit in and out, wear down Footing with Swoops, and scatter as soon as they're hurt, so fights with them drag. Their real danger is everything else in the cave: bats are best as a complication, attacking while the PCs fight something worse.

### Giant Spider
<!-- slot:only-bx -->*(BX: crab spider, HD 2, AC 7, bite d8 + poison, morale 7)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 1 · Wounds 3 · Harm 2** (piercing) · 1 die · **Morale 7** · Ambusher: it surprises on 1–4.

| Act | Action |
|---|---|
| **1** | **Skitter:** +1 Guard. It scuttles up a wall or into the dark. |
| **2** | **Web:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: they're stuck, lose 2 Footing, are knocked out of position, and can't move or Dash until they spend an action breaking free. Cost: lose 1 Footing. |
| **3** | **Leg Rake:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Venom Bite:** heavy attack. **Poison:** if it costs a Wound, the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: poisoned; lose an action die until the poison is treated or you rest. |
| **6** | **Wrap Up:** a finisher. Otherwise a Venom Bite. |

*Tactics:* the danger is the ambush and the poison, not the fight itself. A poisoned PC with one action die can't Recover and attack in the same fight.

### Giant Scorpion
<!-- slot:only-bx -->*(BX: HD 4, AC 2, claw d10 / claw d10 / sting d4 + poison, morale 11)*<!-- /slot -->
**Threat 2 · Armour 3 · Guard 1 · Wounds 7 · Harm 3** (piercing) · **2 dice** · Larger · **Morale 11**.

| Act | Action |
|---|---|
| **1** | **Raise the Tail:** a Roar. |
| **2** | **Pincer Grab:** as a Slam, but a failure leaves the PC **held** in its claws. |
| **3** | **Pincer:** light attack. |
| **4** | **Claws:** standard attack. |
| **5** | **Sting:** heavy attack. **Poison:** if it costs a Wound, the PC <!-- slot:roll-con -->rolls CON<!-- /slot --> with 1 snag. Failure: poisoned; lose an action die until the poison is treated or you rest. |
| **6** | **Sting the Helpless:** a finisher. Otherwise the Sting. |

*Tactics:* a thick shell and two claws that hold a PC still for the Sting. Fights with it run long, so Press, flank and heavy strikes are the way in. *Deadlier:* in BX the sting is save-or-die. To match that, a failed poison roll puts the PC **Down**.

---

## Ghosts and undead

### Skeleton
<!-- slot:only-bx -->*(BX: HD 1, AC 7, weapon d6, morale 12)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 1 · Wounds 1 · Harm 1** (slashing) · 1 die per squad · **Morale never** · Undead. **Bones:** piercing weapons deal 1 less harm to skeletons.

| Act | Action |
|---|---|
| **1** | **Shield Wall:** +1 Guard. |
| **2** | **Reassemble:** once per squad, a fallen skeleton rises again with 1 Wound, unless bludgeoning harm took it out. If none can, Shield Wall. |
| **3** | **Jab:** light attack. |
| **4** | **Hack:** standard attack. |
| **5** | **Relentless Blow:** heavy attack. |
| **6** | **No Mercy:** a finisher. Otherwise a Relentless Blow. |

*Tactics:* weak one at a time, but they never break, so a fight with them lasts until the last one falls. Maces and hammers stop them getting back up. *The Bones rule isn't simulated.*

### Skeleton Archer
<!-- slot:only-bx -->*(BX: skeleton, HD 1, AC 7, short bow d6, morale 12)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 1 · Wounds 1 · Harm 1** (piercing) · 1 die per squad · **Morale never** · Undead. **Bones:** piercing weapons deal 1 less harm to skeletons. **Behind the line:** while Skeletons stand between the archers and a PC, the PC has to Dash past them to reach the archers in melee.

| Act | Action |
|---|---|
| **1** | **Nock:** +1 Guard. They step back behind the line. |
| **2** | **Pinning Shot:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: knocked out of position, and lose 2 Footing. Cost: lose 1 Footing. |
| **3** | **Snap Shot:** light ranged attack. |
| **4** | **Loose:** standard ranged attack. |
| **5** | **Volley:** heavy ranged attack if another archer has already shot at this PC this round, or the squad has 2 or more archers. Otherwise Loose. |
| **6** | **Point Blank:** a finisher. Otherwise a Volley. |

*Tactics:* on their own they're brittle; behind a line of Skeletons they're the real danger, wearing down Footing while the swordsmen hold. Close the distance, or put the swordsmen between you and the bows. *Behind the line and the Bones rule aren't simulated.*

### Ghoul
<!-- slot:only-bx -->*(BX: HD 2, AC 6, claw d3 / claw d3 / bite d3 + paralysis, morale 9)*<!-- /slot -->
**Threat 1 · Armour 2 · Guard 1 · Wounds 3 · Harm 2** (slashing; d3, +1 for several attacks) · 1 die · **Morale 9** · Undead.

**Paralysis:** when a ghoul's claw or bite gets through (a failed defense), the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: **paralysed**. They're prone and at 0 Footing, and standing up again takes their free move. Elves are immune, in games that have them.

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
<!-- slot:only-bx -->*(BX: HD 4, AC 3, touch d6 + energy drain, morale 12, harmed only by silver or magic)*<!-- /slot -->
**Threat 2 · Armour 3 · Guard 2 · Wounds 7 · Harm 1** · 1 die · **Morale never** · Smart · Undead · Flies.

**Incorporeal:** ordinary weapons only take away its Guard, never its Wounds. They still disrupt its heavy attacks. Silver and magic weapons work normally.

**Drain:** when the wraith's attack gets through, the PC's **maximum Footing** drops by 1 (2 for the Embrace) until they rest a full day. It never drops below 1.

| Act | Action |
|---|---|
| **1** | **Through the Wall:** it sinks into stone and rises behind you. +1 Guard, and the PC is knocked out of position. |
| **2** | **Dread:** the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: lose 2 Footing and get knocked out of position. Cost: lose 1 Footing. |
| **3** | **Cold Touch:** light attack, with Drain. |
| **4** | **Grasp:** standard attack, with Drain. |
| **5** | **Draining Embrace:** heavy attack, with Drain 2. |
| **6** | **Claim:** a finisher. Otherwise the Embrace. |

*Tactics:* low harm, but every touch makes the PC worse at surviving the next one, and the drain lasts beyond the fight. Without silver, a fighter can only hold it off by stripping its Guard and spoiling its Embrace, so the real answer is to run, or come back prepared. *Simulated with a silver weapon.*

---

## Mythical beasts

### Owlbear
<!-- slot:only-bx -->*(BX: HD 5, AC 5, claw d8 / claw d8 / hug 2d8, morale 9)*<!-- /slot -->
**Threat 3 · Armour 2 · Guard 0 · Wounds 9 · Harm 3** (slashing) · **2 dice** · Larger · **Morale 9**.

| Act | Action |
|---|---|
| **1** | **Screech:** a Roar. |
| **2** | **Barrel In:** a Slam. |
| **3** | **Rake:** light attack. |
| **4** | **Claws:** standard attack. |
| **5** | **Crushing Hug:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Rend:** a finisher, also against a held PC. Otherwise a Crushing Hug. |

*Tactics:* the deadliest thing in this list for a level 1 character: a solo fighter wins only 76% against one. Two dice, Harm 3 and the Hug-and-Rend combination punish anyone who loses their Footing. Fight it from a wall or a doorway, and disrupt the Hug.

### Harpy
<!-- slot:only-bx -->*(BX: HD 3, AC 7, claw d4 / claw d4 / weapon d6 + charm song, morale 7)*<!-- /slot -->
**Threat 2 · Armour 1 · Guard 2 · Wounds 5 · Harm 2** (slashing; d6, +1 for several attacks) · 1 die · **Morale 7** · Smart · Flies.

| Act | Action |
|---|---|
| **1** | **Take Wing:** +1 Guard. It circles out of melee reach until its next attack; only ranged attacks and reach weapons can hit it. |
| **2** | **Song:** the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: **charmed**; they walk toward the harpies, are knocked out of position, and lose 2 Footing. Cost: lose 1 Footing. |
| **3** | **Talons:** light attack. |
| **4** | **Dive:** standard attack. |
| **5** | **Snatch:** heavy attack. On a failed defense, the PC is lifted and dropped, and falls **prone**. |
| **6** | **Shriek and Scatter:** if any harpy is hurt or down, this one flies off. Otherwise Talons. |

*Tactics:* they fight from the air and sing PCs out of good positions. Bring a bow or a spear. In a flock, the songs come one after another. *Flight isn't simulated.*

---

<!-- slot:bestiary-simulation-notes level=2 -->
## Simulation notes

These numbers come from [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) (switch `--v05`, with `--bestiary` for the fight table and `--budget` for the budget table). The PC is a smart solo fighter: STR 13+, a sword, chain and shield. Each cell is 1,000 fights (400 for the budget table). Win rate, then average rounds:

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
<!-- /slot -->

---

## Open questions

- Should goblins be tougher (Threat 1), or stay fodder?
- Is the wraith's Drain harsh enough? In many old-school games energy drain costs whole levels; this only costs Footing until you rest.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
