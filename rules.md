# <!-- slot:title -->Close Quarters — Core Rules<!-- /slot --> (draft v0.5)

**Close Quarters** is a fast combat system for old-school fantasy games, built on stances, positioning and quick fights. It puts **action-die initiative**, **the Wager** and **Footing** on a **2d6** core: roll two dice, add a bonus, and read the total against 7. The rules are **player-facing**: the players make every roll, and monsters never roll. Initiative is ordered through action selection, and enemies can select their actions randomly; this makes the system solo-friendly.

<!-- slot:core-only -->
**What's new in v0.5:** the d20 roll-under is gone. Every roll is now **2d6 + a bonus**, read against 7 (§1), so results bunch up in the middle and each edge or snag counts for more. Armour, Threat and most edges and snags are about half their old size, and the limit on them is ±3. Everything else works as in v0.4, which brought Footing soaking harm, Wounds, monsters winning ties, disruption, extra dice for big monsters, the locked Wager and Cut through.
<!-- /slot -->

<!-- slot:intro -->
These are the **core rules**. They talk only about bonuses, Armour, Threat, Footing, Wounds and harm. A **connector** turns a particular game's characters and monsters into those numbers: see [connectors/](connectors/README.md) for [BX](connectors/bx.md), [Four Against Darkness](connectors/four-against-darkness.md) and [Kal-Arath](connectors/kal-arath.md), and for how to write a new one. The examples in these rules use the BX connector. The [bestiary](bestiary.md) has 21 ready-made monsters with action blocks.
<!-- /slot -->

<!-- slot:which-dice level=2 --><!-- /slot -->

---

## 0. Characters and monsters

<!-- slot:characters -->
**Each PC** needs these numbers, which come from your game's connector:

| Number | What it's for |
|---|---|
| **Attack bonus** | melee and ranged attacks |
| **Defense bonus** | dodging or blocking |
| **Death bonus** | Down and death rolls |
| **Armour** | edges on your defense |
| **Max Footing** | and any starting adjustment |
| **Wounds** | how much harm gets past Footing before you're Down |
| **Weapon** | light, standard or heavy |
| **Level bonus** | if the game has one |
<!-- /slot -->

<!-- slot:monsters -->
**Each monster** needs these:

| Number | What it's for |
|---|---|
| **Threat** | snags on a PC's defense |
| **Armour** | snags on a PC's attack |
| **Guard** | 0–3, a pool that soaks harm |
| **Wounds** | how much harm it takes to drop it |
| **Harm** | 1–3, what a failed defense against it costs |
| **Action dice** | 1 by default |
| **Size, morale, smart or not** | and an action block (see the [bestiary](bestiary.md)) |
<!-- /slot -->

<!-- slot:core-only -->
Everything else (the round, steps, the Wager, positions, harm, injuries, morale) is the same for every game.
<!-- /slot -->

---

## 1. Checks

Roll **2d6** and add your **bonus**. <!-- slot:base-bonus -->Your connector says where the bonus comes from (in BX, an ability score)<!-- /slot -->; then add your edges and subtract your snags (see below).

| Roll | Result |
|---|---|
| Double 6 | **Critical success**, whatever the total |
| Total 7 or more | **Success** |
| Total 6 | **Success at a cost** |
| Total 5 or less | **Failure**, with a consequence |
| Double 1 | **Critical failure**, whatever the total |

How often each result comes up, by bonus (successes include criticals, failures include critical failures):

| Bonus | −3 | −2 | −1 | 0 | +1 | +2 | +3 |
|---|---|---|---|---|---|---|---|
| **Success** | 17% | 28% | 42% | 58% | 72% | 83% | 92% |
| **At a cost** | 11% | 14% | 17% | 14% | 11% | 8% | 6% |
| **Failure** | 72% | 58% | 42% | 28% | 17% | 8% | 3% |

**Costs.** Outside combat, the GM (or the oracle, in solo play) chooses the price: time, noise, a used-up resource, or a minor harm.

In combat, the costs are fixed, so nobody has to invent one in the middle of a fight:

| Roll at a cost | The cost |
|---|---|
| **Attack** | **Graze:** you deal 1 harm, and you lose 1 Footing (§3). |
| **Defense** | **Graze:** you take 1 harm (§4). |
| **Other actions** (Hasty, Standard or Focused Actions, and rolls a monster forces on you) | Lose 1 Footing, **or** accept a cost from the situation: you drop something, an enemy closes in, or you can't take your free move. |
| **Retreat** | You escape, but drop something or take a graze (§7). |

<!-- slot:example-check -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* Wren (DEX 12, a +1 bonus) leaps a ditch and rolls 3 and 2: a total of 6, a success at a cost. She makes it across, but drops her torch in the mud. If she'd made that leap mid-fight to escape a wolf, the default cost would instead be 1 Footing: she lands badly.
<!-- /slot -->

### Edges and snags

Count the **edges** (in your favour) and **snags** (against you). Each net point adds or subtracts **1**, up to a maximum of **±3**.

- **Edges:** your Armour when defending, a position you hold (§2), flanking, a target that is unaware or prone, a useful background, the right tool.
- **Snags:** the enemy's Armour when you attack, its Threat when you defend, a larger foe, bad terrain, darkness.

<!-- slot:armour-threat -->**Armour** is how hard someone is to hit, and **Threat** is how dangerous a monster is; your connector gives both (in BX, Armour runs from 1 for leather to 3 for plate, and Threat is half the monster's HD).<!-- /slot -->

<!-- slot:level-bonus -->**Level bonus.** If your connector gives a level bonus, add it to the rolls it names, on top of edges and snags. It doesn't count toward the ±3 limit.<!-- /slot -->

<!-- slot:example-bonus -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* Wren (STR 14, a +2 bonus) attacks an orc (Armour 2) from higher ground. She has 1 edge and 2 snags, a net of −1, so she rolls 2d6 + 1. At level 5 her level bonus would make it 2d6 + 2.
<!-- /slot -->

### Advantage and disadvantage

Roll **3d6** and keep two of them.
- **Advantage:** keep the **two highest**.
- **Disadvantage:** keep the **two lowest**.

Doubles count on the two dice you keep: with advantage, two 6s among the three dice are a critical.

Think of your dice as a ladder of **steps**: disadvantage → normal → advantage. Advantage and disadvantage come from **when you act** (hasty or focused), from **Aid**, from being **off balance** (§5), and from specific abilities. Each source moves you one step, and you can't go past either end. Circumstances are always edges and snags, never steps.

### The Wager

After any roll you may **take the Wager**: flip a coin. **Heads** moves the result one step **up**, and **tails** moves it one step **down**:

> Critical failure ← Failure ← Success at a cost ← Success ← Critical

- Tails on a failure makes it a **critical failure**.
- Heads that turns a success into a critical, or that you flip on a natural critical, gives a **coin critical**. In an attack, that is a Coup de grâce (§3).
- Once you take the Wager, you are **In Debt**. **While you're In Debt, you can't take the Wager by choice.**
- **The debt comes due:** the GM can force you to flip once on any later roll; in solo play, your next failure forces the flip (§10). That forced flip clears the debt, and the Wager is yours to take again.

The Wager is always optional. It's a gamble, and on a failed defense tails can turn a bad hit into a terrible one.

---

## 2. The combat round

**Action dice:** a PC has 2 (minus any lost), a monster 1, a leader 2, and a big monster as many as its stat line says (§0).

| Phase | What happens |
|---|---|
| **1. Begin** | Everyone takes their action dice. |
| **2. Set** | The GM secretly sets each monster's die to an act on its action block (or rolls it, in solo play) and rolls its **footwork** (see below). The players set their dice to acts on the PC action block. |
| **3. Acts 1–6** | Count up from 1. In each act, **monsters with a die on that number act first**, then the PCs (in any order they like). Before spending a die, you may move a short distance. If both your dice show the same number, you take both actions. |
| **4. Retreat** | Monsters check morale or surrender, then PCs may retreat (§7). |
| **5. End** | Timed effects tick down, Bleeding deals its harm, and any Footing above maximum drops back to the maximum. |

There is **no initiative roll**. The act you pick *is* your initiative: earlier acts are hasty, later acts are focused. Monsters winning ties means that if you want to beat a monster's Act 5 attack, you have to act at 4 or earlier.

**Disruption.** If a monster takes harm before it acts (even a graze, and even if its Guard soaks it), its heavy attack (Acts 5–6) that round is **spoiled** and lost.

### PC action block

| Act | Option A | Option B |
|---|---|---|
| **1** | **Aid:** ready the die. Spend it at any point this round to move an ally's roll one step up. | **Draw:** draw or stow two ready items, or grab one nearby item. |
| **2** | **Dash:** move an extra short distance, or **Reposition** (see below). | **Hasty Action:** any non-attack action, rolled with **disadvantage**. |
| **3** | **Light Strike:** attack with **disadvantage**. Not possible with heavy weapons. | **Recover:** takes your whole round, and your other die can only Draw or stow. **Choose one:** restore your Footing to its maximum, **or** bind a wound (regain 1 Wound and stop Bleeding). |
| **4** | **Standard Strike:** a normal attack. | **Standard Action:** any action, rolled normally. |
| **5** | **Heavy Strike:** attack with **advantage**. Costs 1 Footing. Not possible with light weapons, or while off balance. | **Set Up:** ready the die and name a trigger. When the trigger happens, spend the die on a free Act 4 action. |
| **6** | **Focused Action:** any action, rolled with **advantage**. | **Withdraw:** ready the die. Spend it in the Retreat phase to retreat with advantage. |

Each weapon can attack **once per round**.

### Repositioning

Instead of just moving, you can spend a Dash to **Reposition** and take one of these:

| Position | Effect | How long |
|---|---|---|
| **High ground** (stairs, a rock, firm footing) | +1 edge on your attack and defense rolls. | Until you're knocked out of position |
| **Back to the wall** (a doorway, a tree, a corner) | Only one enemy can reach you at a time. Pile-on (§4) and pack bonuses (a wolf's Drag Down, a bandit's Flank) don't apply to you. | Until you're knocked out of position |
| **Flank** | Pick one enemy: +1 edge on your next attack against it this round. | This round |

You're **knocked out of position** when you fall prone, when you're shoved, or when an enemy repositions around you. You can hold high ground or a wall and still flank.

The scene decides what's on offer. In solo play, roll a d6 the first time you Reposition in a fight: **1–2** open ground (flank only), **3–4** one feature (your choice of high ground or a wall), **5–6** both.

**Monster footwork.** When monster dice are set, also roll a d6 for each monster. On a **5** it **flanks** you: its attacks this round add 1 snag to your defense (a wall cancels this). On a **6** it **crowds** you: when it acts, you're knocked out of position and it gains +1 Guard (up to 3).

---

## 3. Attacking

Roll 2d6 + <!-- slot:attack-bonus -->your **attack bonus** (melee or ranged)<!-- /slot -->, plus your level bonus, plus edges minus snags. The target's **Armour** counts as snags.

**Press.** Before you roll, you may spend Footing: each point adds **+1** to the roll, outside the ±3 limit. Pressing makes a hit more likely and, through the margin, a bigger one, but it uses up the Footing that keeps you standing.

**Harm.** There are no damage dice. A hit deals the weapon's harm:
- **Improvised:** 1, and can't cause injuries.
- **Light** (dagger, club, hand axe, sling): 1.
- **Standard** (sword, mace, spear, bow): 2.
- **Heavy** (two-handed weapons): 3. Can't make light strikes.

Add **+1 harm for every point your total is over 7.** A monster's **Guard** soaks harm first; the rest removes its **Wounds**. A monster with no Wounds left is out of the fight. Against a squad, leftover harm carries on (**Cut through**, §8).

| Result | Effect |
|---|---|
| **Coin critical** | **Coup de grâce:** the target is out of the fight however you choose (dead, fleeing or surrendered). Against leaders and big monsters, deal double harm and roll a d6 injury instead. |
| **Critical** (natural) | **Double** the weapon's harm, plus an **injury** roll (d6 on a heavy strike, otherwise d3). |
| **Success** | Weapon harm, plus the margin bonus. |
| **Success at a cost** | **Graze:** deal 1 harm, and you lose 1 Footing. |
| **Failure** | **Off balance:** lose 1 Footing, but not below 1. |
| **Critical failure** | **Fumble:** drop or break your weapon, fall prone, or hit the wrong target. |

<!-- slot:example-attack -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* Brakka (STR 14, a +2 bonus, sword) makes a Heavy Strike against an ogre (Armour 2, Guard 1), flanking it (1 edge), and Presses 1 Footing (+1). Her edges and snags net −1, so she rolls 2d6 + 2 − 1 + 1 = 2d6 + 2, with advantage: 5, 4 and 2. She keeps the 5 and 4, a total of 11, four over 7. That's 2 harm for the sword plus 4 for the margin: 6 harm. The ogre's Guard soaks 1, and 5 Wounds come off.
<!-- /slot -->

---

## 4. Defending

When a monster's action targets you, **you roll to defend**.

Roll 2d6 + <!-- slot:defense-bonus -->your **defense bonus** (in BX, DEX to dodge or STR to block)<!-- /slot -->, plus your level bonus, plus edges minus snags. Your **Armour** (shield included) counts as edges, and the attacker's **Threat** as snags.

The monster's timing sets your starting step: against a **light** attack you roll with **advantage**, and against a **heavy** attack with **disadvantage**. If you're off balance, start one step lower.

| Result | Effect |
|---|---|
| **Critical** | **Riposte:** you avoid the attack and deal your weapon's harm to the attacker. |
| **Success** | You avoid the attack. |
| **Success at a cost** | **Graze:** take 1 harm. |
| **Failure** | Take the monster's harm (below). If it was a **heavy** attack and you lose a Wound, roll an injury: d3, or d6 if the attacker is larger than you. |
| **Critical failure** | Take the monster's harm **+2**, and roll a d6 injury if you lose a Wound. |

**Monster harm** = the monster's Harm (on its stat line: 1 for most, 2 for a captain, 3 for an ogre), **+1** for a heavy attack, **+1** for each extra attacker in a pile-on, and **+1 for every 2 points** your total was below 5. **No single attack deals more than 4 harm.**

**Pile-on:** when a squad attacks you, make **one** defense roll. Each attacker after the first adds 1 snag (up to 2) and +1 harm. A PC with their **back to the wall** faces only one attacker.

<!-- slot:example-defense -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* An ogre (Threat 2, Harm 3) Smashes Brakka: a heavy attack, so she defends with disadvantage. Her bonus is +2 for STR, and her Armour 3 against its Threat 2 nets 1 edge: 2d6 + 3. She rolls 5, 2 and 1, keeps the 2 and 1, and totals 6: a success at a cost. She takes the Wager, hoping for a clean block. Tails: a failure. That's 3 + 1 for the heavy attack = 4 harm. Her 3 Footing soaks 3, and she loses 1 Wound. A heavy hit from a larger attacker cost her a Wound, so she rolls a d6 injury, and gets a broken arm. She's now In Debt, so she can't take the Wager again until the debt comes due.
<!-- /slot -->

---

## 5. Footing and Wounds

**Footing** is your balance and your guard. **It soaks harm first:** every point of harm you take removes 1 Footing, and only what's left over becomes Wounds.

**Maximum Footing** <!-- slot:max-footing -->comes from your connector, usually 3 for a beginning character and growing with level<!-- /slot -->. Add **+1 in solo play** (one hero on their own, not a solo player running a party).

**Starting Footing:** start each fight at your maximum<!-- slot:starting-footing -->, adjusted as your connector says (in BX, by DEX)<!-- /slot -->. Anything above the maximum lasts only for the first round. If you're **surprised**, you start at **0**. If you join a fight already under way, you arrive at your starting Footing.

**Spending and losing Footing:**
- **Soak:** harm comes off Footing first.
- **Press:** +1 per point on an attack roll (§3).
- **Heavy Strike:** costs 1.
- **Lose:** 1 on a graze you deal, and 1 on a failed attack (but not below 1). Some injuries take more.
- **Regain:** Recover, which takes your whole round and restores your Footing to its maximum (unless you choose to bind a wound instead). After the fight, Footing refills to its maximum.
- **At 0 Footing:** you are **off balance**. Harm goes straight to Wounds, your defense rolls start one step lower, and you can't make heavy strikes.

**Wounds** replace hit points. <!-- slot:wounds -->Your connector says how many you have: 2–4 for a beginning character is typical.<!-- /slot -->

<!-- slot:example-footing -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* Wren is a level 1 fighter in leather with DEX 12 and CON 13, playing solo. Her maximum Footing is 3 + 1 + 1 = 5, and she has 4 Wounds. A wolf bite that gets through takes 1 Footing; she doesn't lose a Wound until her Footing is gone.
<!-- /slot -->

---

## 6. Injuries, going Down, and death

**Injuries.** You roll an injury when a **heavy** attack costs you a Wound, when a critical failure on defense costs you a Wound, or when you score a natural critical on an attack (the monster rolls on your weapon's table). Roll **d3** for light and standard attacks, and **d6** for heavy strikes, larger attackers and critical failures.

| d6 | Bludgeoning | Slashing | Piercing |
|---|---|---|---|
| 1 | Staggered: −2 Footing | **Bleeding** | Pricked: −1 Footing |
| 2 | Battered: the armour becomes ill-fitting | A scar, resist death | Stuck: −2 Footing |
| 3 | Smashed face, resist death | Loses an ear or eye, resist death | Loses an eye, resist death |
| 4 | Resist death, then unconscious for d6 rounds | Resist death, then dies in d6 rounds unless healed | **Bleeding** |
| 5 | The item used to block is destroyed, broken arm, resist death | Loses a limb, Footing 0, resist death | Drops anything held, **pinned** |
| 6 | Knocked prone, Footing 0, a piece of armour destroyed | A smaller foe next to the target is hit too | A puncture wound, resist death, and anyone directly behind takes 2 harm |

Against **monsters**, Footing losses come off their Guard instead, and "resist death" means the monster is simply out of the fight.

**Resisting death from an injury:** roll 2d6 + your <!-- slot:death-bonus -->**death bonus** (in BX, CON)<!-- /slot -->, with disadvantage if you've already rolled against death since dawn.
- **Critical:** *Second wind*, get back a lost action die.
- **Success:** *Not today*, lose one action die until you rest.
- **Success at a cost:** as *Not today*, and death rolls take 1 snag until dawn.
- **Failure:** you're **Down** and dying (see below).
- **Critical failure:** you die.

**Going Down.** When your Wounds run out, you're **Down**: out of the fight. Roll 2d6 + your <!-- slot:death-bonus -->**death bonus** (in BX, CON)<!-- /slot --> (with disadvantage if you've already rolled against death since dawn):

| Result | Effect |
|---|---|
| **Critical** | *Second wind:* you get back up with 1 Wound and 0 Footing. |
| **Success** | Unconscious but stable. |
| **Success at a cost** | Dying. At dawn, flip a coin: heads means you wake with 1 Wound, tails means you die. |
| **Failure** or worse | Dead. |

Monsters that are still standing may finish off a downed PC (see the Act 6 finishers in the bestiary).

**Conditions:**
- **Off balance:** at 0 Footing (see §5).
- **Prone:** your Footing is 0 and can't be regained until you stand up, which uses your free move (or your Recover). Falling prone also knocks you out of position.
- **Held:** prone and at 0 Footing, and you can't move until you spend an action breaking free.
- **Bleeding:** take 1 harm at the end of each round, until you bind the wound (Recover) or someone spends an action on it.
- **Pinned:** you can't move until you spend an action breaking free.
- **Ill-fitting armour:** the armour's value is halved (round down) until it's refitted.
- **In Debt:** you can't take the Wager by choice until the debt comes due (§1).

---

## 7. Retreat and morale

**Monsters** check morale in the Retreat phase: roll 2d6 against the monster's morale score, and on a roll above it they flee or surrender. Check after the first death on their side, when half the group is down or a lone monster is at half its Wounds, and when their leader falls (−2 to morale). Monsters with morale *never* (undead, constructs) don't check.

**PCs** can retreat in the Retreat phase: roll 2d6 + <!-- slot:retreat-bonus -->your defense bonus<!-- /slot -->, with advantage if they have a Withdraw die readied. On a success you escape. On a success at a cost you escape, but drop something or take a graze. On a failure you're caught and stay in the fight. If every PC retreats, combat ends, though the enemies may come after you later.

---

## 8. Monsters, groups and leaders

**Monster stats** (§0):
- **Threat:** snags on a PC's defense.
- **Armour:** snags on a PC's attack.
- **Guard** (0–3) is a **pool**: it soaks harm before Wounds. It goes back up through the monster's own actions (Circle, Close Ranks, footwork).
- **Wounds:** how much harm it takes to drop it. Leaders get +1.
- **Harm:** 1, 2 or 3, what a failed defense against it costs.
- **Action dice:** 1, unless the stat line gives more.

- **Mobs:** monsters of the same type share **one die**. Everyone in the group who can reach a target takes the action. A group can split into **squads**, each with its own die.
- **Cut through:** when your hit takes out a member of a squad, any harm left over carries to the next member of the same squad (its Guard soaks first, as usual).
- **Leaders** have 2 dice and +1 Guard. **Command:** in any act, a leader can spend a die to have one squad act again on that number. If the leader is taken out before that act comes up, the extra action is lost.
- **Big monsters** (larger than a human) often get extra action dice (an ogre has 2). Their heavy hits cause d6 injuries.
- **Morale:** while the leader stands, the group uses the leader's morale. When the leader falls, the group checks at −2.

---

## 9. Surprise, spells and class abilities

- **Surprise:** <!-- slot:surprise -->each side rolls a d6, and 1–2 means surprised (unless your game has its own surprise rule)<!-- /slot -->. A surprised PC starts at 0 Footing. If only the monsters are surprised, each PC gets one free action against unaware enemies.
- **Spells:** casting is an action, and **if you lose a Wound earlier in the round, the spell is lost.**
- **Casting rolls:** <!-- slot:casting -->if your game rolls to cast a spell, make that roll as a Close Quarters roll with the bonus of the ability it names. If a spell simply works in your game, it works here too. Targets keep any saving throw your game gives them<!-- /slot -->.

<!-- slot:abilities -->
- **Spells and class abilities** come from your game; the connector says how they fit the round.
<!-- /slot -->

---

## 10. Solo play

1. **Commit first.** Set your dice, *then* roll the enemies' dice and their footwork.
2. **Up to 3 enemies** each get their own die. Group any more into squads.
3. **Intent is checked when the act comes up.** If a monster's action is impossible or pointless at that point, it steps down to the nearest lower act's action (or up, if nothing lower works).
4. **Smart enemies** roll 2d6 and use whichever result fits best. **Beasts and ordinary troops** roll 1d6.
5. **Solo heroes** get +1 maximum Footing. A solo player running a whole party doesn't get it.
6. **The debt comes due:** while you're In Debt, you can't take the Wager by choice, and your next failure forces a flip. The debt carries over between fights until it's paid.
7. **You roll morale** for the monsters.
8. **Terrain:** roll a d6 the first time you Reposition in a fight (§2).
9. *Easy mode:* roll the enemies' dice **before** you set your own, so you can see their attacks coming.

<!-- slot:example-of-play -->
> *Example of play<!-- slot:core-only --> (BX)<!-- /slot -->: Brakka vs. an ogre.* Brakka is a level 1 fighter with STR 14, DEX 12 and CON 13 (bonuses +2, +1 and +1), carrying a sword, chain and shield (Armour 3). She has Footing 4 and Wounds 4. The ogre has Wounds 7, Guard 1, Armour 2, Threat 2, Harm 3 and 2 action dice. They fight on open ground. She attacks at 2d6 + 2 − 2 (Armour) and defends at 2d6 + 2 + 3 − 2 (Armour against Threat): 2d6 + 0 and 2d6 + 3.
> - **Round 1:** The ogre rolls 2 and 5, and its footwork roll means it **crowds in** (Guard 2). It tries to **Grab** her in Act 2; she breaks free. She flanks it. In Act 5 the ogre acts first: its **Smash** comes in at disadvantage, and she still blocks it. Her Heavy Strike (2d6 + 1 with the flank, advantage) comes up 5, 2 and 1: a total of 8, one over 7, for 3 harm. Guard soaks 2. *Ogre: 6 Wounds.*
> - **Round 2:** The ogre's dice show 4 and 5: a Club and a Smash. She blocks the Club. Against the Smash she keeps a 2 and a 1: 6, at a cost. She **takes the Wager: tails**, a failure, for 4 harm: 3 Footing and 1 Wound. The d6 injury is a broken arm and a death roll, and she rolls double 6: *Second wind.* *Brakka: 3 Wounds, 0 Footing, and In Debt: no more Wagers until her next failure.*
> - **Round 3:** Off balance, she **Recovers** (whole round, Footing back to 4). The ogre's Act 3 Backhand meets a perfect parry, a double 6 and a **riposte** for 2 harm. Because it was hurt before Act 6, its second swing is **disrupted**. *Ogre: 4 Wounds.*
> - **Round 4:** She turns two Backhands aside. In Act 5 she **Presses** 1 Footing and makes a Heavy Strike at 2d6 + 1 with advantage, keeping a 6 and a 4: 11, four over 7. That's 6 harm, and **the ogre falls.** *4 rounds; Brakka ends on 3 Wounds and is still In Debt: her next failure, even in the next fight, forces the flip.*
<!-- /slot -->

---

## 11. Before and after the fight

<!-- slot:the-encounter -->
Use your game's own procedures for how fights start: reactions, surprise, first strikes and marching order.
<!-- /slot -->

<!-- slot:between-fights -->
**Between fights**, Footing refills to its maximum. Wounds carry over until they're healed; how healing works depends on your game.
<!-- /slot -->

---

<!-- slot:simulation-notes level=2 -->
## Simulation notes

Each connector has its own simulation notes, comparing it with the game it connects to; see [connectors/](connectors/README.md).
<!-- /slot -->

---

## Design notes (v0.5)

The simulator ([`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py)) runs these rules with the switch `--v05` (the 2d6 core, with Cut through). These findings come from simulated BX characters<!-- slot:core-only -->; each connector has its own numbers<!-- /slot -->.

- **Why 2d6.** A d20 gives every result the same chance, so a +1 is worth the same 5% everywhere. On 2d6 most rolls land near 7: a +1 is worth 14–17% in the middle and much less at the edges, so a good fighter is reliable and a long shot stays a long shot. A total of 6 (the cost band) comes up about one roll in seven, close to the d20's three in twenty.
- **The conversion.** The 2d6 numbers were tuned so that fights come out about as they did on the d20. An ability score of 10–11 gives +0, and each 2 points more give +1. Armour, Threat, edges and snags are about half their d20 size (rounded up), and the limit is ±3. Press, flanking and footwork are worth 1 each, and harm grows by 1 for every point over 7. A solo level 1 fighter in chain and shield wins 95% against 2 wolves, 81% against 3 orcs and a captain, 89% against an ogre and 49% against two ogres (on the d20: 95%, 82%, 82% and 40%). Level bonuses come more slowly than on the d20 (see the BX connector), because a +1 on 2d6 is worth more.
- **Fights last about 3–5 rounds**, as before.
- **Skill counts a little more.** Smart play beats simple play by about 9 points against 3 orcs and a captain, against about 3 on the d20: edges and snags, and so positioning and Press, matter more on a curve.
- **Criticals are rarer and fixed.** Double 6 and double 1 each come up once in 36 rolls (about once in 14 with advantage), whatever the bonus. On the d20, a critical meant rolling exactly the TN.

### Earlier findings (v0.4, d20)

These come from the d20 version (switches `--v04b --overflow`). The 2d6 core was tuned to match it, so they should still hold, but they haven't been re-run.

- Random play wins 5–35%. Smart play beats simple play by 7–16 points in hard fights. Most of that comes from targeting, positioning, the timing of Recover, and Pressing for kills.
- **Magic-users** with their spells win 83–100% of these fights, usually in round 1. Without spells they win 22–54%, so they're deliberately squishy.
- **Strike types:** always using Light Strikes is the weakest choice (14–82%). Standard and Heavy Strikes are about equal, and Heavy Strikes end fights about a round sooner. Disruption is worth 0–3 points; it's a small edge, not a dominant one.
- **Recover:** with the old +2 Footing, a level 1 fighter wins 70% against 3 orcs + captain. With "max Footing *or* bind a wound" it's 83%, and with "max *and* bind" 85%.
- **Footing** decides fights, because it's what keeps you standing. Across eight tested versions, *how* you spend Footing was worth only a few points, and simple rules of thumb capture most of it. The depth comes from targeting, positioning and timing instead.
- **The Wager** (switch `--wager-study`, 2,000 fights per case, debt carried between fights). Three rules were tested for taking the Wager while In Debt. With the **Wager locked** (this rule), a level 1 fighter wins 83% against 3 orcs + captain and owes about 0.5 flips after a fight. **Free Wagers** (debt doesn't stack) drop that to 79%. **Stacking debt** (each Wager owes one forced flip) gives 80%, but the debt runs away, to 7–13 owed flips, because debt is only paid on failures and a winning character rarely fails. Stacking with a cap of 2 matches the locked Wager, at the cost of tracking a counter.
- **Cut through** shortens fights against squads of 1-Wound monsters without changing who wins: 4 skeletons go from 7.2 rounds to 5.1, 4 goblins from 3.5 to 2.8, and win rates move by 1–3 points.

---

## Open questions (to tune in play)

- The cost band is a single total (6). Should it be 5–6, to make grazes more common?
- Should a double 1 still be a critical failure for someone with a big bonus, and a double 6 a critical for someone with a big penalty?
- Light Strikes are rarely worth taking. Should light weapons strike without disadvantage?
- Is Sleep too decisive in single encounters? Over a whole adventuring day it gets spent.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
