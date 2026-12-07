# <!-- slot:bestiary-title -->Close Quarters — Bestiary<!-- /slot --> (draft v0.62)

These are companion rules to the [Close Quarters combat rules](rules.md): how to build an action block, and ready-made monsters in four groups (humanoids, animals, undead and mythical beasts), swarms, and three bosses.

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
| Goblin | 8+ | 8+ | 8+ | 4 goblins: 96%, 2.8 rounds |
| Giant rat | 8+ | 8+ | 8+ | 6 rats: 93%, 4.1 rounds |
| Bandit | 6 | 8+ | 8+ | 3 bandits: 96%, 3.4 rounds |
| Giant spider | 6 | 7 | 8+ | 2 spiders: 98%, 2.3 rounds |
| Skeleton | 6 | 7 | 8+ | 4 skeletons: 95%, 4.0 rounds |
| Ghoul | 6 | 6 | 8+ | 2 ghouls: 98%, 3.3 rounds |
| Skeleton archer | 5 | 7 | 8+ | 3 archers: 96%, 4.1 rounds |
| Giant bat | 5 | 6 | 8+ | 2 bats: 98%, 3.6 rounds |
| Zombie | 5 | 6 | 8+ | 4 zombies: 93%, 5.2 rounds |
| Orc | 4 (with a captain) | 7 | 8+ | 3 orcs + captain: 85%, 3.0 rounds |
| Fishman | 4 | 6 | 8+ | 3 fishmen: 91%, 5.9 rounds |
| Wolf | 4 | 5 | 8+ | 2 wolves: 96%, 3.6 rounds |
| Cultist | 3 (with a priest) | 6 | 8+ | 3 cultists + priest: 78%, 3.6 rounds |
| Harpy | 2 | 4 | 7 | 2 harpies: 91%, 3.7 rounds |
| Boar | 2 | 4 | 6 | 1 boar: 99%, 1.9 rounds |
| Guard | 2 (with a captain) | 3 | 7 | 2 guards + captain: 78%, 4.4 rounds |
| Gargoyle | 1 | 2 | 4 | 2 gargoyles: 73%, 9.4 rounds |
| Ogre | 1 | 1 | 2 | 1 ogre: 89%, 5.4 rounds |
| Wraith (silver weapon) | 1 | 1 | 2 | 1 wraith: 93%, 4.8 rounds |
| Mummy | 1 | 1 | 2 | 1 mummy: 83%, 8.0 rounds |
| Black bear | 0 | 1 | 2 | 1 bear: 81%, 4.1 rounds |
| Giant scorpion | 0 | 0 | 1 | 1 scorpion: 69%, 5.8 rounds |
| Grizzly bear | 0 | 0 | 1 | 1 grizzly: 60%, 4.7 rounds |
| Giant python | 0 | 0 | 1 | 1 python: 71%, 5.6 rounds |
| Owlbear | 0 | 0 | 0 | 1 owlbear: 31%, 4.1 rounds |
| Troll | 0 | 0 | 0 | 1 troll: 17%, 8.4 rounds |
| Ochre jelly | 0 | 0 | 0 | 1 ochre jelly: 28%, 9.0 rounds |

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.

**Bosses** are built for a party, or for a hero at the height of their powers. The same solo fighter's win rate:

| Boss | Level 1 | Level 4 | Level 7 |
|---|---|---|---|
| Young dragon | 6% | 7% | 29% |
| Hydra, 5 heads | 29% (42% with a torch) | 46% (61%) | 83% (91%) |
| Vampire (driven off) | 27% | 41% | 83% |
| Vampire and 2 ghouls | 9% | 18% | 55% |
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
| Fishman | A sea cave below the tide line | Everything; it goes down to the deep | 3 | **The offering.** At low tide they bring you to the water's edge for the thing that lives below: fight a Giant Python, unarmed. |
| Cultist | Chained beneath the altar | Weapons, armour and holy symbols | 3 | **The rite.** At midnight you're the sacrifice: break free from the priest and 2 cultists, at 0 Footing. |
| Troll | Its cave, among the bones | Your weapon, dropped where you fell | 2 | **Supper.** It comes back hungry: fight it at 0 Footing. |
| Owlbear | Its nest | Your weapon, dropped where you fell | 2 | **The cubs:** d2 cubs (wolves). |
| Harpy | A nest on a crag | Your weapon, dropped where you fell | 2 | **The chicks:** d3 chicks (giant bats), on a narrow ledge. |

Leaders take captives along with their troops: an Orc Captain, a Guard Captain or a Cult Priest counts as an orc, a guard or a cultist. Use the closest row for monsters from other games, and write a row when you build a monster of your own.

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

### Fishman
<!-- slot:only-bx -->*(BX: HD 2, AC 6, trident d6+1, morale 9)*<!-- /slot -->
**Threat 1 · Armour 2** (scales) **· Guard 1 · Wounds 3 · Harm 2** (piercing) · 1 die per squad · **Morale 9** · **Takes captives** · Amphibious.

**Slippery:** fishmen can't be held, pinned or knocked prone. **In the water:** a PC standing in water waist-deep or deeper defends against them with 1 snag.

| Act | Action |
|---|---|
| **1** | **Slip Away:** +1 Guard, and the PC is knocked out of position. |
| **2** | **Cast the Net:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: **held** in the net. Cost: lose 1 Footing. |
| **3** | **Trident Jab:** light attack. |
| **4** | **Trident:** standard attack. |
| **5** | **Spear the Netted:** heavy attack against a held, prone or off-balance PC. Otherwise a Trident. |
| **6** | **Drag Under:** a finisher. A downed PC is dragged into the water and drowns at the end of the next round unless someone pulls them out. Otherwise a Spear the Netted. |

<!-- slot:tactics -->*Tactics:* they net a PC and spear them while they're down. Keep your Footing up and fight them on dry land: three of them are a fair fight for a level 1 fighter (91%), but the Drag Under makes any fall near deep water deadly. *The water and drowning aren't simulated.*<!-- /slot -->

### Cultist
<!-- slot:only-bx -->*(BX: acolyte, HD 1, AC 9, dagger d4, morale 7)*<!-- /slot -->
**Threat 1 · Armour 0 · Guard 0 · Wounds 1 · Harm 1** (piercing) · 1 die per squad · **Morale 7** · **Takes captives**.

**Fanatics:** while their priest stands, cultists never check morale.

| Act | Action |
|---|---|
| **1** | **Chant:** a Roar. |
| **2** | **Lay Hands On:** a Shove. |
| **3** | **Slash:** light attack. |
| **4** | **Stab:** standard attack. |
| **5** | **Many Knives:** heavy attack if another cultist has already attacked this PC this round, or the squad has 2 or more cultists. Otherwise a Stab. |
| **6** | **Blood for the Master:** if their priest stands, one cultist cuts its own throat. It dies, and the priest gains +2 Guard (up to 3) and heals 1 Wound. Otherwise Many Knives. |

<!-- slot:tactics -->*Tactics:* weak on their own, but fanatical: they never break while the priest stands, and they bleed themselves to feed her. Kill the priest first.<!-- /slot -->

### Cult Priest (leader)
<!-- slot:only-bx -->*(BX: cleric level 3, AC 7, mace d6, spells, morale 9)*<!-- /slot -->
**Threat 2 · Armour 1 · Guard 1 · Wounds 6 · Harm 1** (bludgeoning) · **2 dice** · **Morale 9** · **Takes captives** · Smart.

| Act | Action |
|---|---|
| **1** | **Dark Ward:** the priest and every cultist gain +1 Guard. |
| **2** | **Word of Pain:** the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: they take **1 Wound**, and Footing doesn't soak it. Cost: lose 1 Footing. |
| **3** | **Backhand:** light attack. |
| **4** | **Mace:** standard attack. |
| **5** | **Unholy Fire:** heavy ranged attack. It's magic: the PC's Armour doesn't count. |
| **6** | **Raise the Faithful:** once a fight, a fallen cultist gets up as a **Zombie** and joins the fight. If none has fallen, Unholy Fire. |
| **Any** | **Command:** instead of using her own block, she has one squad act again at this act's number. |

<!-- slot:tactics -->*Tactics:* the real fight. Word of Pain gets past Footing, Unholy Fire gets past armour, and she makes her cultists act twice. The priest alone beats a level 1 fighter about one fight in eight; with three cultists, one in five. Reach her early, before she raises the dead.<!-- /slot -->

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

### Giant Python
<!-- slot:only-bx -->*(BX: rock python, HD 5, AC 6, bite d4 / squeeze 2d4, morale 8)*<!-- /slot -->
**Threat 3 · Armour 2 · Guard 1 · Wounds 14 · Harm 2** (bludgeoning; the squeeze has its own rule) · **2 dice** · Larger · **Morale 8**.

**Coils:** a PC caught in its coils is **held**, and each of the python's actions becomes a **Squeeze** instead: the PC takes **1 Wound**, with no roll, and stays at 0 Footing. To break free, the PC spends an action and <!-- slot:roll-str -->rolls STR<!-- /slot -->; the python's Threat doesn't count against it. Until then, that's all they can do.

| Act | Action |
|---|---|
| **1** | **Coil:** a Crowd. |
| **2** | **Lunge:** a Slam. |
| **3** | **Snap:** light attack. |
| **4** | **Strike:** standard attack. |
| **5** | **Wrap:** heavy attack. On a failed defense, the PC is caught in its **coils**. |
| **6** | **Swallow:** a finisher: it swallows a downed PC whole, and they die unless the python is killed within d6 rounds. Otherwise a Wrap. |

<!-- slot:tactics -->*Tactics:* it wins by holding on. In its coils, every action it takes is a Wound with no roll, and breaking free takes a plain STR roll. Disrupt the Wrap, or bring a friend who can hit it while you struggle. A level 1 fighter wins about seven fights in ten; two pythons are a death trap (15%).<!-- /slot -->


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

### Zombie
<!-- slot:only-bx -->*(BX: HD 2, AC 8, claw d8, morale 12, always loses initiative)*<!-- /slot -->
**Threat 1 · Armour 1 · Guard 0 · Wounds 3 · Harm 2** (bludgeoning) · 1 die per squad · **Morale never** · Undead.

**Slow:** zombies act **after** the PCs in each act, not before. A PC who hurts one before its Act 5–6 attack spoils it, as usual.

| Act | Action |
|---|---|
| **1** | **Shamble In:** +1 Guard. They press in, shoulder to shoulder. |
| **2** | **Grasping Hands:** a Shove. On a failure, the PC is also **held**. |
| **3** | **Claw:** light attack. |
| **4** | **Bludgeon:** standard attack. |
| **5** | **Pile On:** heavy attack if another zombie has already attacked this PC this round, or the squad has 2 or more zombies. Otherwise a Bludgeon. |
| **6** | **Feed:** a finisher, also against a held PC. Otherwise a Pile On. |

<!-- slot:tactics -->*Tactics:* slow fodder. Every tie goes to the PCs, so an Act 4 strike lands before an Act 4 Bludgeon, and a hurt zombie loses its Pile On. A level 1 fighter beats four of them more than nine times in ten. The danger is Grasping Hands in a crowd, which sets up the Feed.<!-- /slot -->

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

### Mummy
<!-- slot:only-bx -->*(BX: HD 5+1, AC 3, touch d12 + disease, morale 12, harmed only by fire and magic, and those deal half damage)*<!-- /slot -->
**Threat 3 · Armour 3 · Guard 1 · Wounds 9 · Harm 2** (bludgeoning) · 1 die · **Morale never** · Undead.

**Wrappings of the dead:** ordinary weapons deal **half harm**, rounded up, before its Guard soaks. Fire (a torch counts as a standard weapon) and magic weapons deal full harm.

**Mummy rot:** a Wound from a mummy doesn't heal by rest or magic until the PC is cured of the rot (a cure disease spell, or however your game handles disease).

| Act | Action |
|---|---|
| **1** | **Ancient Curse:** the PC <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: **cursed**, with 1 snag on every roll against this mummy for the rest of the fight (a second curse adds nothing). Cost: lose 1 Footing. |
| **2** | **Lurch:** a Shove. |
| **3** | **Rotting Touch:** light attack, with rot. |
| **4** | **Crushing Grip:** standard attack, with rot. |
| **5** | **Strangle:** heavy attack, with rot. On a failed defense, the PC is also **held**. |
| **6** | **Entomb:** a finisher, also against a held PC. Otherwise a Strangle. |

<!-- slot:tactics -->*Tactics:* a slow siege. A sword deals half harm, so the fight runs about 8 rounds, and the curse makes every one of them harder. A torch halves that (91% and 5 rounds at level 1, against 83% and 8 with a sword). Two mummies are beyond a level 1 fighter (34%). *Rot isn't simulated.*<!-- /slot -->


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

<!-- slot:tactics -->*Tactics:* the deadliest beast here after the troll: a solo fighter wins only about three fights in ten at level 1, and seven in ten at level 7. Three dice, Harm 3, Threat 4 and the Hug-and-Rend combination punish anyone who loses their Footing. Bring friends. Fight it from a wall or a doorway, and disrupt the Hug.<!-- /slot -->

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

### Troll
<!-- slot:only-bx -->*(BX: HD 6+3, AC 4, claw d6 / claw d6 / bite d10, regenerates 3 hp a round, morale 10)*<!-- /slot -->
**Threat 3 · Armour 3 · Guard 0 · Wounds 20 · Harm 3** (slashing) · **3 dice** · Larger · **Morale 10** · **Takes captives**.

*Its HD would give Threat 4 and 4 dice. It's one step lower on both, because its regeneration already makes it tougher than its HD suggests.*

**Regenerates:** at the end of each round it heals **2 Wounds**, unless fire or acid hurt it that round. It doesn't wear down. Taken out, it isn't dead: it gets up again with 1 Wound after d6 rounds, unless its body is burned. A torch counts as a standard weapon.

| Act | Action |
|---|---|
| **1** | **Lick Its Wounds:** it heals 1 Wound (not if fire hurt it this round), then a Crowd. |
| **2** | **Grab and Hurl:** a Slam. |
| **3** | **Claw:** light attack. |
| **4** | **Claw, Claw:** standard attack. |
| **5** | **Crushing Bite:** heavy attack. On a failed defense, the PC is also **held**. |
| **6** | **Tear Apart:** a finisher, also against a held PC. Otherwise a Crushing Bite. |

<!-- slot:tactics -->*Tactics:* three dice, Harm 3 and 20 Wounds, and it heals 2 every round you don't burn it. A lone fighter rarely wins (17% at level 1, 40% at level 7); fire matters once you can hurt it fast enough (55% with a torch at level 7). Burn the body afterwards, or it gets up again. *Getting up isn't simulated.*<!-- /slot -->

### Gargoyle
<!-- slot:only-bx -->*(BX: HD 4, AC 5, claw d3 / claw d3 / bite d6 / horn d4, morale 11, harmed only by magic weapons)*<!-- /slot -->
**Threat 2 · Armour 2 · Guard 2 · Wounds 7 · Harm 2** (piercing; d6, +1 for several attacks) · 1 die · **Morale 11** · Flies.

**Stone hide:** slashing and piercing weapons deal 1 harm less (at least 1), and bludgeoning weapons, which crack stone, deal **1 harm more**. Magic blades deal full harm. **Still as stone:** it waits among statues and carvings, and surprises PCs on a 1–4 instead of 1–2.

| Act | Action |
|---|---|
| **1** | **Spread Wings:** a Roar, and +1 Guard. |
| **2** | **Drop from Above:** a Shove. |
| **3** | **Claw:** light attack. |
| **4** | **Claws and Horn:** standard attack. |
| **5** | **Rending Dive:** heavy attack. |
| **6** | **Turn to Stone:** if it's been hurt this round, it freezes and gains +2 Guard (up to 3); this isn't an attack, so disruption doesn't stop it. Otherwise a Rending Dive. |

<!-- slot:tactics -->*Tactics:* a sword barely scratches it, and Turn to Stone undoes a good round, so with a sword, fights with gargoyles grind on (two of them take 9 rounds, and a level 1 fighter wins 73%). Bring a mace or a hammer: crushing weapons crack them (86% in 7 rounds). The ambush is the real danger. *Flight and surprise aren't simulated.*<!-- /slot -->

### Ochre Jelly
<!-- slot:only-bx -->*(BX: HD 5, AC 8, touch 2d6 acid, morale 12, harmed only by fire and cold; weapons and lightning divide it)*<!-- /slot -->
**Threat 3 · Armour 1 · Guard 0 · Wounds 9 · Harm 3** (acid; bludgeoning injuries) · 1 die · **Morale never** · Mindless.

**Divides:** a weapon doesn't wound a jelly that can still take 3 or more Wounds. Instead, the harm that gets past its Guard splits off a **new jelly** with a Wounds score equal to that harm (at most 3), and the old jelly's Wounds score drops by as much (it can always take at least 1 more). The new jelly has the same stat line and its own die. A jelly that can take only 1 or 2 more Wounds doesn't divide: weapons wound it as usual. Fire and cold wound any jelly (a torch counts as a standard weapon).

**Acid:** a failed defense against it eats the PC's armour: −1 Armour for the rest of the fight, down to 0 (in games where armour adds to Footing instead, −1 maximum Footing).

| Act | Action |
|---|---|
| **1** | **Flow Around:** the PC is knocked out of position. |
| **2** | **Engulf the Feet:** a Shove. On a failure, the PC is also **held**. |
| **3** | **Lash:** light attack, with acid. |
| **4** | **Acid Touch:** standard attack, with acid. |
| **5** | **Envelop:** heavy attack, with acid. |
| **6** | **Dissolve:** a finisher. Otherwise an Envelop. |

<!-- slot:tactics -->*Tactics:* the puzzle monster. A sword only cuts it into more jellies, each with its own die: a level 1 fighter with a sword wins little more than one fight in four, and one with a torch 96 in a hundred. Burn it, or cut it into small pieces and finish them one at a time. Its acid eats your armour, so don't trade blows with it.<!-- /slot -->


## Bosses

A boss is the fight at the end of an adventure: a big monster with more going on than extra dice and Wounds. Build one from these tools, as the three below do:

- **Phases.** A boss has two action blocks. The moment it has taken half its Wounds, it changes: it Roars, and from then on its dice use the second block. That's when the fight turns, so a phase change is a good place for the boss to take to the air, change shape, or call for help. A boss changes phase instead of wearing down.
- **A signature move.** An Act 1 option announces it ("it draws breath"), and it lands at the **end of Act 6**, after everyone has acted, unless the boss has been hurt by then this round: then it's spoiled, like a heavy attack (rules, §2). The PCs know it's coming and have five acts to stop it. A boss readies one signature move a round; a second 1 on its dice is a Roar.
- **Body parts.** Heads, arms or tentacles fight as a squad of parts (rules, §8): each part has its own Wounds, each squad its own die, and Cut through carries harm from one part to the next. Every part cut off is one attack less, so the boss weakens as the fight goes on.
- **Hard to finish.** An injury never takes a boss out. An injury that would costs it one action die for the rest of the fight instead (never fewer than 1).

<!-- slot:core-only -->
**Against a party,** use bosses as written: they're built for a group. The connectors say how to scale them for their games.
<!-- /slot -->

### Young Dragon (boss)
<!-- slot:only-bx -->*(BX: young red dragon, HD 7, AC 2, claw d6 / claw d6 / bite 2d8, fire breath, morale 10)*<!-- /slot -->
**Threat 4 · Armour 3 · Guard 1 · Wounds 20 · Harm 3** (slashing) · **4 dice** (3 in the air) · Larger · **Morale 10** · Smart · Flies · Fireproof · Boss.

*AC 2 would give Armour 4. Like the giant scorpion, it gets 3, or fights with it drag on.*

**Fire Breath** (signature move): every PC in front of it defends against a heavy attack. It's fire: Armour doesn't count.

**Fireproof:** fire never hurts it: a torch deals no harm, and fire spells don't touch it.

**Phase 2, into the air:** at half its Wounds it takes wing. From then on it has **3 dice**, and melee only reaches it in an act in which it attacks: a PC who acts after it in that act, or who has a Set Up waiting ("when it swoops"), can hit it. Ranged attacks and reach weapons hit it as usual.

| Act | On the ground | In the air |
|---|---|---|
| **1** | **Draw Breath:** Fire Breath at the end of Act 6. | **Draw Breath:** Fire Breath at the end of Act 6. |
| **2** | **Tail Sweep:** a Slam. | **Wing Buffet:** a Shove. |
| **3** | **Claw:** light attack. | **Rake:** light attack. |
| **4** | **Bite:** standard attack. | **Dive:** standard attack. |
| **5** | **Rend:** heavy attack. | **Snatch:** heavy attack. On a failed defense, the PC is carried up and dropped, and falls **prone**. |
| **6** | **Pin and Devour:** a finisher. Otherwise a Rend. | **Stoop:** a finisher. Otherwise a Snatch. |

<!-- slot:tactics -->*Tactics:* hurt it before Act 6 every round, or the breath lands on everyone. Once it's in the air, it only comes within reach to attack, so wait for it with a Set Up. A lone fighter almost never wins (6% at level 1, 29% at level 7). A party of four level 1 4AD heroes wins nine fights in ten, but loses someone four times in ten.<!-- /slot -->

### Hydra (boss)
<!-- slot:only-bx -->*(BX: hydra with 5 heads, HD 5 (one per head), AC 5, bite d10 per head, morale 11)*<!-- /slot -->
**Each head: Threat 3 · Armour 2 · Guard 1 · Wounds 2 · Harm 2** (piercing) · **5 heads**, in squads of 2, 2 and 1, 1 die per squad · Larger · **Morale 11** · Boss.

**Heads:** the hydra is its heads. It dies when the last one falls, and Cut through carries harm from one head to the next in the same squad. A bigger hydra has more heads, and 1 Threat per 2 heads, rounded up.

**Regrowth:** at the end of a round in which **exactly one** head was cut off, that head grows back, unless fire touched the hydra that round. Cut off two in one round, or burn the stump (a torch counts as a standard weapon), and they stay gone.

**All Heads Strike** (signature move): every head strikes one PC at once: one heavy defense roll, with pile-on for every head after the first.

| Act | Action (each squad of heads) |
|---|---|
| **1** | **Rear Up:** All Heads Strike at the end of Act 6. If another squad has already reared up this round, a Hiss. |
| **2** | **Hiss:** a Roar. |
| **3** | **Snap:** light attack. |
| **4** | **Bite:** standard attack. |
| **5** | **Many Mouths:** heavy attack if another head has already bitten this PC this round, or the squad has 2 heads. Otherwise a Bite. |
| **6** | **Tear:** a finisher. Otherwise Many Mouths. |

<!-- slot:tactics -->*Tactics:* Cut through is the answer: two heads cut off in one round don't grow back, and a torch stops the regrowth altogether. Hurt any head before Act 6 and the All Heads Strike is spoiled. A solo fighter wins 29% at level 1 with a sword (42% with a torch), and 83% at level 7 (91%).<!-- /slot -->

### Vampire (boss)
<!-- slot:only-bx -->*(BX: vampire, HD 8, AC 2, touch d6 + energy drain, charming gaze, turns into bats or mist, morale 11)*<!-- /slot -->
**Threat 4 · Armour 3 · Guard 2 · Wounds 15 · Harm 2** (piercing) · **3 dice** · **Morale 11** · Smart · Undead · Boss.

**Enthralling Gaze** (signature move): the PC it's watching <!-- slot:roll-con -->rolls CON<!-- /slot -->. Failure: **enthralled**, and **held** where they stand. Cost: lose 2 Footing.

**Drink:** when its bite gets through, it heals 2 Wounds.

**Phase 2, a cloud of bats:** at half its Wounds it bursts into a **large swarm** of bats (rules, §8): weapons deal 1 harm to it, and it scatters once it has taken half its Wounds. As a swarm it has **Wounds 6** of its own, **Threat 1 · Armour 0 · Guard 0 · Harm 1**, 2 dice, and its bites still drink. When the swarm scatters, the vampire is gone: back to its coffin, where it rises again at the next dusk unless the PCs find it first. Ending it for good is an adventure, not a fight.

| Act | The vampire | The bats |
|---|---|---|
| **1** | **Gaze:** the Enthralling Gaze at the end of Act 6. | **Flutter:** +1 Guard. |
| **2** | **Mist Step:** +1 Guard, and the PC is knocked out of position. | **Blind:** the PC <!-- slot:roll-dex -->rolls DEX<!-- /slot -->. Failure: lose 2 Footing and get knocked out of position. Cost: lose 1 Footing. |
| **3** | **Claw:** light attack. | **Nip:** light attack, with Drink. |
| **4** | **Strike:** standard attack. | **Bites:** standard attack, with Drink. |
| **5** | **Bite:** heavy attack, with Drink. | **Swarm Over:** standard attack, with Drink. |
| **6** | **Drink Deep:** a finisher. Otherwise a Bite. | **Feed:** heavy attack against a prone or off-balance PC. Otherwise Bites. |

<!-- slot:tactics -->*Tactics:* the gaze holds a PC for the Drink Deep, and every bite heals it, so keep hurting it and spoil the gaze. The bats are harder to hurt (1 harm a blow) but break quickly. A solo fighter drives it off 27% of the time at level 1 and 83% at level 7; with two ghouls at its side, 9% and 55%. Driven off isn't beaten: find the coffin.<!-- /slot -->

---

The fight tables behind the encounter budgets are in [simulation-notes.md](simulation-notes.md), and the things still to decide in [open-questions.md](open-questions.md).

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
