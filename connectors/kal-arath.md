# Close Quarters × Kal-Arath (connector, draft)

This connector lets you play *Kal-Arath* with Close Quarters combat. Keep everything else from Kal-Arath: character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and the bestiary. Whenever a fight starts, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of Kal-Arath for its stat blocks and tables. This document only says how to turn them into Close Quarters numbers. To get one stand-alone Kal-Arath rulebook, run `python3 build.py kal-arath` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-kal-arath.md](../build/close-quarters-kal-arath.md).

---

## Which dice?

**Close Quarters and Kal-Arath roll the same dice.** In a fight, every attack, defense and death roll is the Close Quarters roll, 2d6 + a bonus read against 7, and your bonus is your Kal-Arath stat − 1. That is exactly Kal-Arath's own 2d6 + stat, 8 or more, with the same double 6 and double 1. If you prefer, keep rolling 2d6 + stat against 8 and read a total of 7 as a success at a cost. What changes is what happens around the roll: you never roll damage dice, and harm, Footing and Wounds replace HP. Kal-Arath's 2d6 stays as it is for everything outside a fight: checks, the oracle, encounter and travel tables, and morale.


How this connector compares with plain Kal-Arath, encounter by encounter: [simulation notes](../simulation-notes.md#kal-arath).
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
| Any other +1 or −1 on a 2d6 roll (a skill, outnumbered) | **±1 on the roll**, as in Kal-Arath. |
| Kal-Arath's optional level modifier | **Not used.** Levels already raise your Footing and Wounds; a +1 per level on every attack and defense makes fights far too easy. |
| Advantage / disadvantage | Advantage / disadvantage (3d6, keep the best or worst two). |
| HP | {{wounds}} |
| Armour: {{armour-values}} | **Adds to max Footing**, not to Armour: it soaks hits the way Kal-Arath armour does. Your Armour (for defense) is 0. |
| Shield | As in Kal-Arath: {{shield}}. |
| Light weapon (d6, roll twice and take the worse) / normal weapon / heavy weapon (roll twice and take the better) / missile | **Light (1) / standard (2) / heavy (3)** harm. Missile weapons are standard. |

**Max Footing** {{max-footing}}, plus the core +1 for a solo hero. Start each fight at your maximum.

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
3. **Down:** when you've taken all your Wounds, use the Close Quarters Down roll with your death bonus, or Kal-Arath's own Death and Wounding table if you prefer its injuries.

---

## Abilities

- **Skills** that add to a 2d6 roll add the same to the Close Quarters roll.
- **Spells and pacts** keep their Kal-Arath effects; casting is an action, with the casting roll in the rules' §9. A spell's damage dice become harm the way weapons' do: one die is standard harm (2). *Not simulated.*
- **Fate point:** reroll any one roll, once per session.

---

## Experience and treasure

Keep Kal-Arath's experience and treasure rules unchanged: a fight earns what the same fight would earn in plain Kal-Arath, and loot comes from Kal-Arath's own tables and oracle. Count every defeated monster (§11), including those that fled on a failed morale check or surrendered.

---

## Between fights

Footing refills after every fight. Wounds carry over. Kal-Arath's recovery after a fight, and its healing, heal half as many Wounds as they would restore HP (rounded up).

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) work in Kal-Arath as written: their stat lines are already Close Quarters numbers, and like Kal-Arath's own enemies they fight a lone hero. Use them alongside the monsters you convert from Kal-Arath's own bestiary (rules, §0), and borrow their action blocks for those.

- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll **STR**, **AGI** or **TOU** (each − 1, as usual).
- **Morale** works as in Kal-Arath: 2d6 over the monster's morale score, it flees.
- **Sleep and charm magic** means Kal-Arath's sorcery that puts minds to sleep or bends them; undead shrug it off.
- **They're as deadly as Kal-Arath's own enemies.** A level 1 hero wins nearly three fights in four against a pair of wolves or four skeletons, about half against an orc war band, and almost never against an owlbear. Pick fights, use the terrain, and run. Never pick a fight with the town guard: two guards and their captain beat a level 1 hero more than three times in four. Talk, bribe, or flee before the whistle blows.

---

## How tough is it?

The [simulator](../simulation-notes.md#the-bestiary-against-a-kal-arath-warrior) ran each bestiary monster against a **Kal-Arath warrior** (STR +2, TOU +1, AGI +1, medium armour, sword, playing well). The "budget" is the biggest group the warrior beats at least 80% of the time; a 0 means even one is a worse bet than that, so check its win rate.

| Monster | Budget, level 1 | Level 3 | Level 5 | Typical fight (level 1) |
|---|---|---|---|---|
| Giant rat | 4 | 6 | 8+ | 6 rats: 62%, 3.2 rounds |
| Goblin | 4 | 6 | 6 | 4 goblins: 82%, 2.4 rounds |
| Skeleton archer | 2 | 4 | 6 | 3 archers: 68%, 3.5 rounds |
| Skeleton | 2 | 4 | 5 | 4 skeletons: 71%, 3.6 rounds |
| Bandit | 2 | 4 | 5 | 3 bandits: 65%, 2.8 rounds |
| Giant spider | 2 | 4 | 4 | 2 spiders: 84%, 2.2 rounds |
| Zombie | 2 | 4 | 4 | 4 zombies: 67%, 4.4 rounds |
| Ghoul | 1 | 3 | 4 | 2 ghouls: 80%, 3.1 rounds |
| Giant bat | 1 | 2 | 4 | 2 bats: 76%, 3.4 rounds |
| Wolf | 1 | 2 | 4 | 2 wolves: 72%, 3.5 rounds |
| Fishman | 1 | 2 | 4 | 3 fishmen: 44%, 3.7 rounds |
| Boar | 1 | 1 | 2 | 1 boar: 94%, 1.8 rounds |
| Harpy | 1 | 1 | 2 | 2 harpies: 55%, 3.5 rounds |
| Gargoyle | 1 | 1 | 1 | 2 gargoyles: 24%, 5.3 rounds |
| Wraith (silver weapon) | 0 | 1 | 1 | 1 wraith: 71%, 4.3 rounds |
| Mummy | 0 | 1 | 1 | 1 mummy: 57%, 6.7 rounds |
| Orc | 0 (with a captain) | 0 | 2 | 3 orcs + captain: 50%, 2.2 rounds |
| Cultist | 0 (with a priest) | 0 | 2 | 3 cultists + priest: 27%, 2.4 rounds |
| Ogre | 0 | 0 | 1 | 1 ogre: 51%, 4.2 rounds |
| Black bear | 0 | 0 | 0 | 1 bear: 32%, 2.8 rounds |
| Giant python | 0 | 0 | 0 | 1 python: 27%, 3.4 rounds |
| Guard | 0 (with a captain) | 0 | 0 | 2 guards + captain: 20%, 2.8 rounds |
| Giant scorpion | 0 | 0 | 0 | 1 scorpion: 19%, 3.1 rounds |
| Grizzly bear | 0 | 0 | 0 | 1 grizzly: 18%, 2.9 rounds |
| Owlbear | 0 | 0 | 0 | 1 owlbear: 9%, 2.3 rounds |
| Troll | 0 | 0 | 0 | 1 troll: 5%, 2.6 rounds |
| Ochre jelly | 0 | 0 | 0 | 1 ochre jelly: 4%, 4.7 rounds |

The bears, the giant scorpion, the giant python, the troll, the ochre jelly and the owlbear are beyond a lone warrior at any of these levels (an owlbear or a troll wins nine times in ten even against level 5): meet them with companions, or run. A cult with its priest is worse than it looks, too: Word of Pain gets past Footing, and a level 1 warrior has only 4 Wounds. The bosses (young dragon, hydra, vampire) are for a band of heroes: a lone warrior at level 5 beats the dragon almost never, the vampire 5% of the time and the hydra 19%.

The simulator doesn't model ambushes, flight, or weapons that can't hurt a monster, so spiders, harpies and wraiths are more dangerous at the table than these numbers suggest.

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the Kal-Arath rulebook.

- **title:** Close Quarters for Kal-Arath
- **intro:** These rules replace combat in *Kal-Arath*. Keep everything else from Kal-Arath (character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and its bestiary) and fight with these rules. You need your own copy of Kal-Arath for its stat blocks and tables.
- **base-bonus:** Your bonus is the stat Kal-Arath would roll, minus 1 (§0)
- **armour-threat:** Your armour adds to Footing instead (§0), so your own **Armour** is 0. A monster's **Armour** is half its Kal-Arath armour, and its **Threat** is half its number of HP dice, both rounded down (§0).
- **level-bonus:** **Level bonus.** None. Don't use Kal-Arath's optional level modifier: your levels already show in your Footing and Wounds. Every other +1 that Kal-Arath would add to a 2d6 roll (a skill, say) adds 1 here too.
- **attack-bonus:** **STR** − 1 (melee) or **AGI** − 1 (missiles)
- **defense-bonus:** **AGI** − 1 (you dodge; there's no blocking)
- **max-footing:** is 3 at levels 1–3, 4 at 4–6 and 5 at 7–9, plus your armour value ({{armour-values}})
- **starting-footing:** —
- **wounds:** You can take half your Kal-Arath HP in Wounds, rounded up.
- **death-bonus:** **TOU** − 1
- **casting:** roll 2d6 + **INT** − 1, the same odds as Kal-Arath's own casting roll. A total of 6 works, at a cost: the caster loses 1 Footing. A failure has whatever consequence Kal-Arath gives a failed casting
- **retreat-bonus:** AGI − 1
- **bestiary-title:** Close Quarters for Kal-Arath — Bestiary
- **roll-str:** rolls STR
- **roll-dex:** rolls AGI
- **roll-con:** rolls TOU

- **example-bonus:** > *Example:* Wren (STR +2, a +1 bonus) attacks a raider in heavy armour (Armour 1) from higher ground. She has 1 edge and 1 snag, a net of 0, so she rolls 2d6 + 1. Her level doesn't change the roll.
- **example-attack:** > *Example:* Brakka, a level 1 warrior with STR +2 and a sword, makes a Heavy Strike against a beast with 4d6 HP and armour 1 (Armour 0, Guard 1, Wounds 12) that she flanked earlier in the round, and Presses 1 Footing. Her roll adds up like this:
  > - **Attack bonus:** +1, her STR +2 minus 1.
  > - **Edges and snags:** 1 edge for the flank; the beast's Armour 0 gives no snags: a net of +1.
  > - **Press:** +1 for the 1 Footing she spends.
  > - **Level bonus:** none (Kal-Arath doesn't use one).
  > - **Step:** a Heavy Strike rolls with advantage (3d6, keep the best two), and costs 1 more Footing.
  >
  > So she rolls 2d6 + 1 (STR) + 1 (edges and snags) + 1 (Press) = 2d6 + 3, with advantage: 5, 4 and 2. She keeps the 5 and 4, a total of 12, five over 7. That's 2 harm for the sword plus 5 for the margin: 7 harm. The beast's Guard soaks 1, and it takes 6 Wounds: half of what it can take. The strike cost her 2 Footing in all.
- **example-defense:** > *Example:* A champion with a heavy blade and 5d6 HP (Threat 2, Harm 2) makes a heavy attack on Brakka, so she dodges with disadvantage. Her bonus is AGI +1 − 1 = 0, her Armour is 0 (her armour went into Footing), and its Threat 2 gives 2 snags: 2d6 − 2. She rolls 6, 6 and 2, keeps the 6 and 2, and totals 6: a success at a cost. She takes the Wager, hoping for a clean dodge. Tails: a failure. That's 2 + 1 for the heavy attack = 3 harm. Her last 1 Footing soaks 1, and she takes 2 Wounds. A heavy hit wounded her, so she rolls a d3 injury (the champion is no bigger than she is): a 1, and she's **Bleeding**. She's now In Debt, so she can't take the Wager again until the debt comes due.
- **example-footing:** > *Example:* Wren is a level 1 warrior with 7 HP and medium armour, on her own. Her maximum Footing is 3 + 2 for the armour + 1 solo = 6, and she can take 4 Wounds, half her HP. A blow that gets through takes Footing first, the way her armour would soak it in Kal-Arath; she doesn't take a Wound until her Footing is gone.
- **example-of-play:** > *Example of play: Brakka vs. a cave lion.* Brakka is a level 1 warrior with STR +2, AGI +1 and TOU +1, a sword and medium armour, on her own: attack bonus +1, defense bonus 0, Armour 0, Footing 3 + 2 + 1 = 6 and Wounds 4. The cave lion has 4d6 HP, armour 1, one bite and morale 8: **Threat 2, Armour 0, Guard 1, Wounds 12, Harm 1, 3 action dice**, with the wolf's block from the bestiary. She attacks at 2d6 + 1 and dodges at 2d6 − 2.
  > - **Round 1:** The lion rolls 1, 4 and 5. In Act 1 it **circles** her: +1 Guard, now 2. In Act 4 it **bites** first: she totals 6, a graze, and 1 Footing absorbs it. Her Standard Strike comes right after: 4 and 3 + 1 = 8, one over 7, for 3 harm. Guard soaks 2 and it takes 1 Wound. It's been hurt, so its Act 5 **Drag Down is disrupted.** *Lion: 1 of 12 Wounds taken, Guard 0. Brakka: Footing 5.*
  > - **Round 2:** The lion rolls 2, 3 and 5. Brakka sets her strike in Act 4 again, to hit before its Act 5. It **harries** her in Act 2 (she dodges with advantage: 8) and **snaps** in Act 3: advantage again, but she keeps a 3 and a 2, 3 after her −2, a failure. That's its Harm 1, +1 for being 2 under 5: 2 Footing. In Act 4 she rolls 6 and 5 + 1 = 12, five over 7: 7 harm, and with its Guard gone, it takes 7 Wounds (8 of 12). Its Act 5 Drag Down is disrupted again. More than half its HP to one hit is Kal-Arath's own morale trigger: in the Retreat phase, 2d6 against 8 comes up 9, and **the lion bolts.** *2 rounds; Brakka ends on 3 Footing, without a Wound.*

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **armour-values:** light 1, medium 2, heavy 3
- **shield:** sacrifice it to turn one failed defense into a success

**For the play aid:**

- **aid-game:** Kal-Arath play aid
- **aid-bonuses:** **Bonus = your stat − 1:** the same odds as Kal-Arath's 2d6 + stat, 8+. Skills and other +1s add 1; no level bonus.

  **Armour 0:** your armour adds to max Footing instead. **Shield:** {{shield}}.
- **aid-footing:** **Max Footing** {{max-footing}} · +1 solo · surprised 0
- **aid-wounds:** {{wounds}}
- **aid-abilities-title:** Sorcery, fate & surprise
- **aid-abilities:** | Spells | Casting is an action: {{casting}}. Lost if you take a Wound earlier in the round |
  | Fate point | Reroll any one roll, once per session |

---

*Kal-Arath is a game by Castle Grief. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
