# <!-- slot:bestiary-title -->Close Quarters — Bestiary<!-- /slot --> (draft v0.61)

These are companion rules to the [Close Quarters combat rules](rules.md): how to build an action block, and ready-made monsters in four groups: humanoids, animals, undead and mythical beasts.

<!-- slot:core-only -->
The monsters are written for the BX connector, and each connector says how to use them in its game. `python3 build.py` makes one bestiary per game in [build/](build/), next to that game's rulebook (see [BUILD.md](BUILD.md)).
<!-- /slot -->

---

## Stat lines

Every monster here is already in Close Quarters numbers (Threat, Armour, Guard, Wounds, Harm, action dice)<!-- slot:only-bx -->, with its BX source in brackets<!-- /slot -->. Threat and Armour are on the 2d6 scale: each point is one snag on a PC's roll.<!-- slot:core-only --> To convert a monster from another game, use that game's connector: [BX](connectors/bx.md), [Four Against Darkness](connectors/four-against-darkness.md) or [Kal-Arath](connectors/kal-arath.md).<!-- /slot -->

**Two options for one act.** Where an act lists two options, roll a d6 for it when they show numbers (such as 1–3 and 4–6); otherwise each one says when it applies.

**Monsters don't resist death.** At 0 Wounds, or when an injury says "resist death", they're out of the fight.

<!-- slot:using-the-bestiary level=2 --><!-- /slot -->

---

## Building an action block

Every monster gets six acts. Following the same pattern for all of them keeps the blocks readable and lets you roll for them at random:

| Act | Purpose |
|---|---|
| **1–2** | Positioning, tricks and setting up. A good place for moves that **knock the PC out of position**, drain **Footing**, or regain **Guard**. |
| **3** | **Light attack.** The PC defends with advantage. |
| **4** | **Standard attack.** |
| **5** | **Heavy or signature attack.** The PC defends with disadvantage, the attack deals +1 harm, and it causes an injury if it gives the PC a Wound. A monster that's been hurt this round loses its Act 5–6 attack (disruption). |
| **6** | A finisher, a desperate move, or a morale or retreat option. |

Attacks don't list damage: a failed defense deals the monster's **Harm**, as in the rules (§4). An action block only lists what's special: extra effects on a failed defense, conditions, and Guard or Footing changes.

Where an option has a condition (for example "only against a prone PC"), say what happens when the condition isn't met.

**The toolbox.** Most monster tricks are one of these:

| Trick | Effect |
|---|---|
| **Gain Guard** | +1 Guard (up to 3). |
| **Flank** | Groups and packs. The PC is knocked out of position, and for the rest of the round defends against every one of them with 1 snag (a wall cancels the snag). |
| **Crowd** | Packs of small creatures and big monsters only. +1 Guard, and the PC is knocked out of position. |
| **Roar** | The next defense roll against this monster's side this round takes 1 snag. |
| **Shove** | The PC <!-- slot:roll-str -->rolls STR<!-- /slot -->. Failure: lose 1 Footing and get knocked out of position (prone if already at 0). Cost: lose 1 Footing. |
| **Slam** | As Shove, but a failure knocks the PC **prone**. Big monsters only. |
| **Harry** | A feint. The PC defends with advantage; on a cost or failure they lose 1 Footing instead of taking harm. |
| **Held** | On a failed defense, the PC is held: prone, at 0 Footing, and can't move until they spend an action breaking free. |
| **Finisher** | Heavy attack against a prone or off-balance PC, or kill a downed PC outright (a monster that **takes captives** carries them off instead, with the optional rule). Otherwise use Act 5. |

On 2d6, a single snag already moves a PC's chances by about one roll in seven, so a trick rarely needs more than **1 snag**. One that is meant to matter can also cost **Footing**, or move the PC's dice **one step down**.

<!-- slot:core-only -->
**Tactics.** Each monster ends with a *Tactics* line: how it fights, and how to beat it. Write one for every new monster, inside a `tactics` slot, so it stays out of the printed bestiary unless you build with `python3 build.py --tactics` (see [BUILD.md](BUILD.md)).
<!-- /slot -->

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
>
> <!-- slot:tactics -->*Tactics:* how it fights, and how to beat it.<!-- /slot -->

---

<!-- slot:how-tough-is-it level=2 -->
## How tough is it?

The [simulator](simulation-notes.md#the-bestiary-against-a-bx-fighter) ran each monster against a **solo fighter** (sword, chain and shield, playing well). The "budget" is the biggest group the fighter beats at least 80% of the time; a 0 means even one is a worse bet than that, so check its win rate. Use it to size encounters: halve it for a thief or magic-user without spells, and remember that a party of two or three can take much more.

| Monster | Solo budget, level 1 | Level 4 | Level 7 | Typical fight (level 1) |
|---|---|---|---|---|
| Goblin | 8+ | 8+ | 8+ | 4 goblins: 97%, 2.8 rounds |
| Giant rat | 8+ | 8+ | 8+ | 6 rats: 92%, 4.2 rounds |
| Bandit | 7 | 8+ | 8+ | 3 bandits: 96%, 3.3 rounds |
| Giant spider | 6 | 8+ | 8+ | 2 spiders: 98%, 2.2 rounds |
| Skeleton archer | 6 | 8+ | 8+ | 3 archers: 96%, 4.2 rounds |
| Skeleton | 6 | 7 | 8+ | 4 skeletons: 95%, 3.9 rounds |
| Ghoul | 6 | 6 | 8+ | 2 ghouls: 97%, 3.3 rounds |
| Orc | 5 (with a captain) | 8+ | 8+ | 3 orcs + captain: 85%, 2.9 rounds |
| Giant bat | 5 | 7 | 8+ | 2 bats: 97%, 3.7 rounds |
| Wolf | 4 | 5 | 8+ | 2 wolves: 96%, 3.5 rounds |
| Harpy | 2 | 4 | 7 | 2 harpies: 92%, 3.5 rounds |
| Boar | 2 | 4 | 6 | 1 boar: 99%, 1.9 rounds |
| Guard | 2 (with a captain) | 3 | 8+ | 2 guards + captain: 80%, 4.3 rounds |
| Wraith (silver weapon) | 1 | 1 | 3 | 1 wraith: 92%, 4.8 rounds |
| Ogre | 1 | 1 | 2 | 1 ogre: 85%, 5.5 rounds |
| Black bear | 0 | 1 | 2 | 1 bear: 80%, 4.1 rounds |
| Giant scorpion | 0 | 0 | 1 | 1 scorpion: 68%, 5.8 rounds |
| Grizzly bear | 0 | 0 | 1 | 1 grizzly: 55%, 4.5 rounds |
| Owlbear | 0 | 0 | 0 | 1 owlbear: 25%, 4.1 rounds |

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.
<!-- /slot -->

---

## Taken alive (optional)

With the optional **taken alive** rule (rules §10), monsters marked **Takes captives** don't kill a beaten PC: they take them. **People** (goblins, bandits, orcs, guards) bind a prisoner's wounds; **beasts** don't. You wake healed of 1 Wound. **Clock** is how many failed escape tries you get before the **fate** comes.

| Captor | Where you wake | What you lose | Clock | Fate |
|---|---|---|---|---|
| Goblin | A pit in the warren | Everything; it's shared out | 3 | **The cook-pot.** They haul you out: break free from 2 goblins, unarmed. |
| Bandit | Tied up in their camp | Weapons, money and anything worth selling | 4 | **Ransom.** Someone who knows you pays everything you own, or you're sold to the orcs. |
| Orc | Chained in their camp | Everything; it's shared out as loot | 3 | **The pit.** You fight an Orc Captain with a club for their sport. Win, and you're a slave, not supper. |
| Guard | A cell in the guardhouse | Weapons, armour and pack, locked in the guardroom | d6 (one try a day) | **The magistrate.** A fine of all you own, the stocks, or worse for a serious crime. |
| Ogre | A sack in its larder | Nothing; your gear is in a heap by the fire | 2 | **Supper.** It comes for you: fight it at 0 Footing, with whatever you can reach. |
| Wolf | The den | Your weapon, dropped where you fell | 2 | **The pups.** The pack brings its young: fight a wolf and d3 pups (giant rats). |
| Grizzly bear | Half-buried in its cache | Your weapon, dropped where you fell | 3 | **It comes back to feed:** fight it at 0 Footing. |
| Giant rat | Deep in the tunnels | Your pack, gnawed to rags | 2 | **The swarm:** 2d6 rats. |
| Giant spider | Cocooned in its web | Nothing; your gear is wrapped up with you | 2 | **It comes to feed.** You start held. |
| Giant scorpion | Its burrow | Your weapon, dropped where you fell | 2 | **The brood:** d6 young scorpions (giant rats with a Venom Bite). |
| Ghoul | Its larder, among the dead | Nothing they care about | 3 | **The feast:** the ghoul and d3 more. |
| Owlbear | Its nest | Your weapon, dropped where you fell | 2 | **The cubs:** d2 cubs (wolves). |
| Harpy | A nest on a crag | Your weapon, dropped where you fell | 2 | **The chicks:** d3 chicks (giant bats), on a narrow ledge. |

Leaders take captives along with their troops: an Orc Captain or a Guard Captain counts as an orc or a guard. Use the closest row for monsters from other games, and write a row when you build a monster of your own.

---

# Bestiary

## Humanoids

### Goblin
<!-- slot:only-bx -->*(BX: HD 1−1, AC 6, weapon d6, morale 7)*<!-- /slot -->
**Threat 0 · Armour 2 · Guard 1 · Wounds 1 · Harm 1** (slashing or piercing) · 1 die per squad · **Morale 7** (9 while their king stands) · **Takes captives** · In daylight, PCs gain 1 edge on defense rolls against goblins.

| Act | Action |
|---|---|
| **1** | **Scatter:** they duck behind cover and each other. +1 Guard. |
| **2** | **Trip:** a Shove from below. |
| **3** | **Stab:** light attack. |
| **4** | **Spear:** standard attack. |
| **5** | **Swarm:** heavy attack if another goblin has already attacked this PC this round, or the squad has 2 or more goblins. Otherwise a Spear. |
| **6** | **Cheap Shot:** a finisher. Otherwise Swarm. |

<!-- slot:tactics -->*Tactics:* fodder that breaks easily. Goblins are only dangerous in big numbers, or when a Trip lands and the Cheap Shots follow. Give them a boss (a hobgoblin, using the Orc Captain block) to hold them together.<!-- /slot -->

### Bandit
<!-- slot:only-bx -->*(BX: HD 1, AC 6, short sword d6 or short bow d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2** (leather + shield) **· Guard 1 · Wounds 1 · Harm 1** (slashing, or piercing at range) · 1 die · **Morale 8** · **Takes captives** · Smart.

| Act | Action |
|---|---|
| **1** | *Roll a d6:*<br>• **1–3 Your Purse or Your Life:** the bandit demands surrender. If a PC answers with an attack, the bandit gains +1 Guard.<br>• **4–6 Steady:** +1 Guard. |
| **2** | *Roll a d6:*<br>• **1–3 Flank:** the bandits spread out. The PC is knocked out of position, and for the rest of the round defends against every bandit with 1 snag.<br>• **4–6 Dirt in the Eyes:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->, and on a failure their next roll is one step worse. |
| **3** | **Quick Cut:** light attack. |
| **4** | • **In reach, Strike:** standard attack.<br>• **At range, Loose Arrow:** standard ranged attack. |
| **5** | *Roll a d6:*<br>• **1–4 Gang Up:** heavy attack if another bandit is next to the same PC. Otherwise a Strike.<br>• **5–6 Grab:** standard attack; on a failed defense, the PC is held instead of taking harm. |
| **6** | • **Someone helpless nearby, Hostage:** the bandit grabs them and makes demands.<br>• **Otherwise, Cut and Run:** if any bandit is hurt or down, this one flees without checking morale. Otherwise a Quick Cut. |

<!-- slot:tactics -->*Tactics:* cowardly opportunists. They set up with Flank so the Gang Up lands, and run as soon as it goes wrong.<!-- /slot -->

### Orc
<!-- slot:only-bx -->*(BX: HD 1, AC 6, weapon d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2** (crude armour + shield) **· Guard 0 · Wounds 1 · Harm 1** (slashing or piercing) · 1 die per squad · **Morale 8** · **Takes captives** · In daylight, PCs gain 1 edge on defense rolls against orcs.

| Act | Action |
|---|---|
| **1** | **War Cry:** a Roar. |
| **2** | **Shove:** they charge in. |
| **3** | **Hack:** light attack. |
| **4** | **Chop:** standard attack. |
| **5** | **Overhead Smash:** heavy attack. The squad's Guard drops to 0 until its next action. |
| **6** | **Stomp the Fallen:** a finisher, against prone or downed PCs only. **Otherwise Squabble:** with no leader present, the orc grabs loot or starts a fight with another orc. With a leader present, it makes an Overhead Smash instead. |

<!-- slot:tactics -->*Tactics:* the opposite of wolves. Orcs have no Guard and hit hard, but leave themselves open. They're usually fielded in squads, and a PC with their back to a doorway faces one orc at a time.<!-- /slot -->

### Orc Captain (leader)
<!-- slot:only-bx -->*(BX: orc leader, HD 2, AC 6, heavy blade d8, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2 · Guard 1 · Wounds 4 · Harm 2** (slashing) · **2 dice** · **Morale 8** (the group uses it while he stands) · **Takes captives** · Smart · Command.

| Act | Action |
|---|---|
| **1** | **Close Ranks!** Every orc within earshot gains +1 Guard. |
| **2** | **Drive Them On:** one squad makes a Shove right away (a free Command). |
| **3** | **Backhand:** light attack. |
| **4** | **Cleave:** standard attack. If it hits, the next orc to attack that PC this round adds 1 snag to the defense. |
| **5** | **Executioner's Blow:** heavy attack. Unlike ordinary orcs, he keeps his Guard. |
| **6** | • **A squad has fled, Rally:** he calls it back into the fight.<br>• **Otherwise, Hold the Line!** The group automatically passes its next morale check. |
| **Any** | **Command:** instead of using his own block, he has one squad act again at this act's number. |

<!-- slot:tactics -->*Tactics:* he usually puts one die on a group action and the other on a Command, so that a squad attacks twice. That makes him the top target. PCs who hurt him before his Command acts can cancel it. When he falls, the orcs check morale at −2.<!-- /slot -->

### Guard
<!-- slot:only-bx -->*(BX: fighter level 1, AC 5 (chain), spear d6 or crossbow d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 2** (chain) **· Guard 1 · Wounds 1 · Harm 1** (piercing) · 1 die per squad · **Morale 8** (the group uses its captain's 9 while she stands) · **Takes captives** · Smart.

| Act | Action |
|---|---|
| **1** | **Form Up:** +1 Guard. |
| **2** | **Hem In:** the guards spread around the PC. The PC is knocked out of position, and for the rest of the round defends against every guard with 1 snag. |
| **3** | **Spear Jab:** light attack. |
| **4** | • **In reach, Thrust:** standard attack.<br>• **At range, Crossbow:** standard ranged attack. |
| **5** | **Take Them Down:** heavy attack if another guard has already attacked this PC this round, or the squad has 2 or more guards. On a failed defense, the PC is also **held**: the guards want prisoners. Otherwise a Thrust. |
| **6** | **Stand Fast:** while their captain stands, +1 Guard. Without a captain, a guard that's hurt, or whose squad has lost someone, **runs for help**: it leaves the fight, and may come back later with more. Otherwise a Spear Jab. |

<!-- slot:tactics -->*Tactics:* the city watch, a lord's men-at-arms, the gate guards. They're disciplined and armoured, and would rather arrest than kill: Hem In sets up Take Them Down, and a held PC is a prisoner. Without a captain they don't fight to the last; they run for help, so a fight with the watch rarely stays small.<!-- /slot -->

### Guard Captain (leader)
<!-- slot:only-bx -->*(BX: fighter level 3, AC 5 (chain), sword d8, morale 9)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 2 · Wounds 6 · Harm 2** (slashing) · **2 dice** · **Morale 9** (the group uses it while she stands) · **Takes captives** · Smart · Command.

| Act | Action |
|---|---|
| **1** | **Shields Up!** She and every guard within earshot gain +1 Guard. |
| **2** | **Hem Them In!** Her guards close around one PC, as their Hem In: the PC is knocked out of position and defends against every guard with 1 snag this round. |
| **3** | **Pommel Strike:** light attack. |
| **4** | **Cut:** standard attack. |
| **5** | **Lunge:** heavy attack. |
| **6** | **Call for Reinforcements!** A whistle or a horn: **2 guards** arrive at the start of the round after next, as a new squad (a call in round 1 brings them at the start of round 3). She can call **twice** per fight; after that, **Hold the Line!**: the group automatically passes its next morale check. Like a heavy attack, the call is **spoiled** if she has been hurt earlier in the round, and guards still on their way turn back if she falls before they arrive. |
| **Any** | **Command:** instead of using her own block, she has one squad act again at this act's number. |

<!-- slot:tactics -->*Tactics:* she calls for help at the first chance (in solo play, she takes a 6 on either of her dice while she has calls left), so the clock starts at once. The PCs have three answers: hurt her early in the round to spoil the call, take her down before help arrives, or get out. When she falls, the guards check morale at −2, and the survivors run for help.<!-- /slot -->

### Ogre
<!-- slot:only-bx -->*(BX: HD 4+1, AC 5, club d10, morale 10)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 1 · Wounds 11 · Harm 3** (bludgeoning) · **2 dice** · Larger · **Morale 10** · **Takes captives**.

| Act | Action |
|---|---|
| **1** | **Roar and Loom:** a Roar and a Crowd. |
| **2** | **Grab:** a Slam. It hauls the PC off their feet and throws them down. |
| **3** | **Backhand:** light attack. |
| **4** | **Club:** standard attack. |
| **5** | **Smash:** heavy attack (d6 injury if it gives a Wound). |
| **6** | **Stomp:** a finisher, against prone or downed PCs. Otherwise a Smash. |

<!-- slot:tactics -->*Tactics:* two dice and Harm 3 make every round dangerous. Hurt it early in the round to spoil its Smash, keep your back to something solid, and don't stay prone.<!-- /slot -->

---

## Animals

### Wolf
<!-- slot:only-bx -->*(BX: HD 2+2, AC 7, bite d6, morale 8)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 2 · Wounds 5 · Harm 1** (piercing) · 1 die each (squads of 2 in larger packs) · **Morale 8** (6 when alone) · **Takes captives**.

| Act | Action |
|---|---|
| **1** | **Circle:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Harry.** |
| **3** | **Snap:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Drag Down:** heavy attack. On a failed defense, the PC is also knocked **prone**. If another wolf has already attacked this PC this round, the defense takes 1 snag (not with their back to the wall). |
| **6** | **Go for the Throat:** a finisher, with a d6 injury even though the wolf is smaller. Otherwise Drag Down. |

<!-- slot:tactics -->*Tactics:* pack hunters. Random rolls already produce the right behaviour: circling to break the PC's position, harrying to wear down Footing, then dragging prey down.<!-- /slot -->

### Black Bear
<!-- slot:only-bx -->*(BX: HD 4, AC 6, claw d3 / claw d3 / bite d6, morale 7)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 0 · Wounds 11 · Harm 2** (slashing; d6 bite, +1 for several attacks) · **3 dice** · Larger · **Morale 7**.

| Act | Action |
|---|---|
| **1** | **Rear Up:** a Roar and a Crowd. |
| **2** | **Swat:** a Shove. |
| **3** | **Claw:** light attack. |
| **4** | **Maul:** standard attack. |
| **5** | **Bear Hug:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Savage:** a finisher, also against a held PC. Otherwise a Bear Hug. |

<!-- slot:tactics -->*Tactics:* no Guard, so a bear goes down once you hit it often enough, usually in 3–4 rounds. Its three dice and the Hug make it dangerous at level 1. A wounded bear checks morale and often lumbers off.<!-- /slot -->

### Grizzly Bear
<!-- slot:only-bx -->*(BX: HD 5, AC 6, claw d4 / claw d4 / bite d8, hug 2d8, morale 8)*<!-- /slot -->
**Threat 3 · Armour 2 · Guard 0 · Wounds 14 · Harm 3** (slashing) · **3 dice** · Larger · **Morale 8** · **Takes captives**.

**Action block:** as the Black Bear: Rear Up, Swat, Claw, Maul, Bear Hug (held on a failed defense), Savage.

<!-- slot:tactics -->*Tactics:* a black bear with more of everything. Harm 3, three dice and 14 Wounds make it the most dangerous beast here after the owlbear, though it's likelier to break off when hurt.<!-- /slot -->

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

<!-- slot:tactics -->*Tactics:* no Guard and a thin hide, so a boar goes down in a couple of rounds, but it charges PCs off their feet and keeps fighting when it should be dead. Ready a spear with Set Up and let the Charge come to you. A sounder of three or four is a real fight. *Ferocity isn't simulated.*<!-- /slot -->

### Giant Rat
<!-- slot:only-bx -->*(BX: HD ½, AC 7, bite d3 + disease, morale 8)*<!-- /slot -->
**Threat 0 · Armour 1 · Guard 1 · Wounds 1 · Harm 1** (piercing) · 1 die per squad · **Morale 8** · **Takes captives** · Packs of 3–18.

**Filth:** after a fight in which a rat gave them a Wound, the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: fever; −1 max Footing until they've rested a full day. *Not simulated.*

| Act | Action |
|---|---|
| **1** | **Swarm Around:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Underfoot:** a Shove from below. |
| **3** | **Nip:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Swarm:** heavy attack if another rat has already attacked this PC this round, or the squad has 2 or more rats. Otherwise a Bite. |
| **6** | **Gnaw:** a finisher. Otherwise Swarm. |

<!-- slot:tactics -->*Tactics:* vermin. One rat is nothing; a pack keeps knocking the PC out of position and piling on. Put your back to a wall or a doorway so they come one at a time, and expect a long, grinding fight against a big pack.<!-- /slot -->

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

<!-- slot:tactics -->*Tactics:* more nuisance than threat. Bats flit in and out, wear down Footing with Swoops, and scatter as soon as they're hurt, so fights with them drag. Their real danger is everything else in the cave: bats are best as a complication, attacking while the PCs fight something worse.<!-- /slot -->

### Giant Spider
<!-- slot:only-bx -->*(BX: crab spider, HD 2, AC 7, bite d8 + poison, morale 7)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 1 · Wounds 3 · Harm 2** (piercing) · 1 die · **Morale 7** · **Takes captives** · Ambusher: it surprises on 1–4.

| Act | Action |
|---|---|
| **1** | **Skitter:** +1 Guard. It scuttles up a wall or into the dark. |
| **2** | **Web:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: they're stuck, lose 2 Footing, are knocked out of position, and can't move or Dash until they spend an action breaking free. Cost: lose 1 Footing. |
| **3** | **Leg Rake:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Venom Bite:** heavy attack. **Poison:** if it gives a Wound, the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: poisoned; lose an action die until the poison is treated or you rest. |
| **6** | **Wrap Up:** a finisher. Otherwise a Venom Bite. |

<!-- slot:tactics -->*Tactics:* the danger is the ambush and the poison, not the fight itself. A poisoned PC with one action die can't Recover and attack in the same fight.<!-- /slot -->

### Giant Scorpion
<!-- slot:only-bx -->*(BX: HD 4, AC 2, claw d10 / claw d10 / sting d4 + poison, morale 11)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 2** (its claws parry) **· Wounds 11 · Harm 3** (piercing) · **3 dice** · Larger · **Morale 11** · **Takes captives**.

| Act | Action |
|---|---|
| **1** | **Raise the Tail:** a Roar and a Crowd. |
| **2** | **Pincer Grab:** as a Slam, but a failure leaves the PC **held** in its claws. |
| **3** | **Pincer:** light attack. |
| **4** | **Claws:** standard attack. |
| **5** | **Sting:** heavy attack. **Poison:** if it gives a Wound, the PC <!-- slot:roll-con -->rolls CON<!-- /slot --> with 1 snag. Failure: poisoned; lose an action die until the poison is treated or you rest. |
| **6** | **Sting the Helpless:** a finisher. Otherwise the Sting. |

<!-- slot:tactics -->*Tactics:* a thick shell and two claws that hold a PC still for the Sting. Fights with it run long, so Press, flank and heavy strikes are the way in. *Deadlier:* in BX the sting is save-or-die. To match that, a failed poison roll puts the PC **Down**.<!-- /slot -->

---

## Swarms

Swarms follow the rules' swarm rule (§8): one monster for the whole mass, 1 harm from any weapon hit (a torch deals 2, plus the margin), no positions against it, 1 snag on your defense, no injuries from its attacks, a roll before casting, and gone once it has taken half its Wounds. A **large swarm** fills a room: Wounds 6 and one more action die.

### Rat Swarm
<!-- slot:only-bx -->*(BX: a pack of normal rats)*<!-- /slot -->
**Threat 0 · Armour 0 · Guard 0 · Wounds 3** (large: 6) **· Harm 1** (piercing) · 1 die (large: 2) · Swarm · **Filth**, as the giant rat.

| Act | Action |
|---|---|
| **1** | **Swarm Up:** they pour up the PC's legs. The PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: lose 2 Footing. Cost: lose 1 Footing. |
| **2** | **Underfoot:** a Shove. |
| **3** | **Nibble:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Engulf:** heavy attack. |
| **6** | **Feast:** heavy attack against a prone or off-balance PC. Otherwise a Bite. |

<!-- slot:tactics -->*Tactics:* a nuisance for anyone in armour, but a large swarm can bury a wizard. Swing a torch, or get out of the room: a swarm that has taken half its Wounds is gone.<!-- /slot -->

### Bat Swarm
<!-- slot:only-bx -->*(BX: a flock of normal bats; no damage, but they confuse)*<!-- /slot -->
**Threat 0 · Armour 0 · Guard 0 · Wounds 3** (large: 6) **· Harm 0:** a failed defense against it costs 1 Footing, never harm · 1 die (large: 2) · Swarm · Flies.

| Act | Action |
|---|---|
| **1** | **Whirl:** +1 Guard. |
| **2** | **Confusion:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: lose 2 Footing. Cost: lose 1 Footing. |
| **3** | **Flutter:** a Harry. |
| **4** | **In the Face:** a Harry. |
| **5** | **Blinding Cloud:** as Confusion. |
| **6** | **Into the Dark:** if it has taken a Wound, the swarm flies off. Otherwise a Harry. |

<!-- slot:tactics -->*Tactics:* harmless on its own, and it can't kill anyone. It strips Footing and spoils spells, so it's at its worst alongside something that can.<!-- /slot -->

### Insect Swarm
<!-- slot:only-bx -->*(BX: insect swarm, harmed by fire and smoke)*<!-- /slot -->
**Threat 1 · Armour 0 · Guard 0 · Wounds 3** (large: 6) **· Harm 1** (piercing) · 1 die (large: 2) · Swarm · Flies · **Smoke:** a PC standing in thick smoke can't be attacked by it.

| Act | Action |
|---|---|
| **1** | **Cloud:** +1 Guard. |
| **2** | **Into the Eyes:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: lose 2 Footing. Cost: lose 1 Footing. |
| **3** | **Sting:** light attack. |
| **4** | **Stings:** standard attack. |
| **5** | **Under the Armour:** standard attack; the PC's Armour doesn't count. |
| **6** | **Maddening:** heavy attack against a prone or off-balance PC. Otherwise Stings. |

<!-- slot:tactics -->*Tactics:* the most dangerous swarm: it gets under armour, and a large one can kill a lightly armoured PC who stands and fights. Use fire and smoke, or run. *Smoke and Under the Armour aren't simulated.*<!-- /slot -->

---

## Ghosts and undead

**Undead** are immune to sleep and charm magic, don't bleed, and never check morale.

### Skeleton
<!-- slot:only-bx -->*(BX: HD 1, AC 7, weapon d6, morale 12)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 1 · Wounds 1 · Harm 1** (slashing) · 1 die per squad · **Morale never** · Undead. **Bones:** piercing weapons deal 1 less harm to skeletons.

| Act | Action |
|---|---|
| **1** | **Shield Wall:** +1 Guard. |
| **2** | **Reassemble:** once per squad, a fallen skeleton rises again, its Wound healed, unless bludgeoning harm took it out. If none can, Shield Wall. |
| **3** | **Jab:** light attack. |
| **4** | **Hack:** standard attack. |
| **5** | **Relentless Blow:** heavy attack. |
| **6** | **No Mercy:** a finisher. Otherwise a Relentless Blow. |

<!-- slot:tactics -->*Tactics:* weak one at a time, but they never break, so a fight with them lasts until the last one falls. Maces and hammers stop them getting back up. *The Bones rule isn't simulated.*<!-- /slot -->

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

<!-- slot:tactics -->*Tactics:* on their own they're brittle; behind a line of Skeletons they're the real danger, wearing down Footing while the swordsmen hold. Close the distance, or put the swordsmen between you and the bows. *Behind the line and the Bones rule aren't simulated.*<!-- /slot -->

### Ghoul
<!-- slot:only-bx -->*(BX: HD 2, AC 6, claw d3 / claw d3 / bite d3 + paralysis, morale 9)*<!-- /slot -->
**Threat 1 · Armour 2 · Guard 1 · Wounds 3 · Harm 2** (slashing; d3, +1 for several attacks) · 1 die · **Morale 9** · **Takes captives** · Undead.

**Paralysis:** when a ghoul's claw or bite gets through (a failed defense), the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: **paralysed**. They're prone and at 0 Footing, and standing up again takes their free move. Elves are immune, in games that have them.

| Act | Action |
|---|---|
| **1** | **Lope:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Feint:** a Harry. |
| **3** | **Claw:** light attack, with paralysis. |
| **4** | **Claw and Bite:** standard attack, with paralysis. |
| **5** | **Feast:** heavy attack against a prone or off-balance PC. Otherwise Claw and Bite. |
| **6** | **Drag Off:** a finisher. A ghoul that downs a PC drags them away instead of killing them, if it can. |

<!-- slot:tactics -->*Tactics:* the claws are weak, but paralysis sets up the Feast. Keep your Footing up and they're manageable; in packs of 4 or more they get deadly.<!-- /slot -->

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

<!-- slot:tactics -->*Tactics:* low harm, but every touch makes the PC worse at surviving the next one, and the drain lasts beyond the fight. Without silver, a fighter can only hold it off by stripping its Guard and spoiling its Embrace, so the real answer is to run, or come back prepared. *Simulated with a silver weapon.*<!-- /slot -->

---

## Mythical beasts

### Owlbear
<!-- slot:only-bx -->*(BX: HD 5, AC 5, claw d8 / claw d8 / hug 2d8, morale 9)*<!-- /slot -->
**Threat 4** (one more than its HD gives: it's the top of the food chain) **· Armour 2 · Guard 0 · Wounds 14 · Harm 3** (slashing) · **3 dice** · Larger · **Morale 9** · **Takes captives**.

| Act | Action |
|---|---|
| **1** | **Screech:** a Roar and a Crowd. |
| **2** | **Barrel In:** a Slam. |
| **3** | **Rake:** light attack. |
| **4** | **Claws:** standard attack. |
| **5** | **Crushing Hug:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Rend:** a finisher, also against a held PC. Otherwise a Crushing Hug. |

<!-- slot:tactics -->*Tactics:* the deadliest thing in this list, at any level: a solo fighter wins only about one fight in four at level 1, and two in three at level 7. Three dice, Harm 3, Threat 4 and the Hug-and-Rend combination punish anyone who loses their Footing. Bring friends. Fight it from a wall or a doorway, and disrupt the Hug.<!-- /slot -->

### Harpy
<!-- slot:only-bx -->*(BX: HD 3, AC 7, claw d4 / claw d4 / weapon d6 + charm song, morale 7)*<!-- /slot -->
**Threat 2 · Armour 1 · Guard 2 · Wounds 5 · Harm 2** (slashing; d6, +1 for several attacks) · 1 die · **Morale 7** · **Takes captives** · Smart · Flies.

| Act | Action |
|---|---|
| **1** | **Take Wing:** +1 Guard. It circles out of melee reach until its next attack; only ranged attacks and reach weapons can hit it. |
| **2** | **Song:** the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: **charmed**; they walk toward the harpies, are knocked out of position, and lose 2 Footing. Cost: lose 1 Footing. |
| **3** | **Talons:** light attack. |
| **4** | **Dive:** standard attack. |
| **5** | **Snatch:** heavy attack. On a failed defense, the PC is lifted and dropped, and falls **prone**. |
| **6** | **Shriek and Scatter:** if any harpy is hurt or down, this one flies off. Otherwise Talons. |

<!-- slot:tactics -->*Tactics:* they fight from the air and sing PCs out of good positions. Bring a bow or a spear. In a flock, the songs come one after another. *Flight isn't simulated.*<!-- /slot -->

---

The fight tables behind the encounter budgets are in [simulation-notes.md](simulation-notes.md), and the things still to decide in [open-questions.md](open-questions.md).

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
