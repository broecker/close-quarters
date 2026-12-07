# <!-- slot:title -->Close Quarters — Core Rules<!-- /slot --> (draft v0.62)

**Close Quarters** is a fast combat system for old-school fantasy games, built on stances, positioning and quick fights. It puts **action-die initiative**, **the Wager** and **Footing** on a **2d6** core: roll two dice, add a bonus, and read the total against 7. The rules are **player-facing**: the players make every roll, and monsters never roll. Initiative is ordered through action selection, and enemies can select their actions randomly; this makes the system solo-friendly.

<!-- slot:core-only -->
**What's new in v0.62:**
- **Set Up** is ready from the start of the round and strikes **before** its trigger resolves (§2), with an example.
- **The PC action block:** each die takes A or B from its act, in any mix (§2).
- **Squads** (§8): one type per squad, several squads each attack on their own die, Cut through carries to one more member of the same squad, and a wall doesn't stop missiles.
- **Big monsters wear down:** one action die fewer once they've taken half their Wounds (§8).
- **The bestiary** has nine new monsters (zombie, mummy, fishman, cultist and cult priest, giant python, troll, gargoyle, ochre jelly) and a **Bosses** section: phases, signature moves, body parts, and a young dragon, a hydra and a vampire.
- **Kal-Arath** drops the optional level modifier, and there's a draft **Shadowdark** connector.

**What's new in v0.61:**
- **After the fight** (§11) says what a fight leaves behind, and that experience and treasure come from your game.
- **Taken alive** (§10) is an optional rule for monsters that take prisoners instead of killing.
- **The bestiary's Tactics lines** are left out of the printed books; `build.py --tactics` makes a GM copy with them.
- **Wounds count up:** your Wounds score is how many you can take, and you tick them off as you take them (§5). Nothing changes in play; the old "lose a Wound" is now "take a Wound".
- **No limit on edges and snags:** the ±3 cap is gone (§1). It changed fewer than 2% of rolls.
- **Monster footwork is gone:** monsters reposition only through their action blocks, with the new **Flank** and **Crowd** tricks (§2). Big monsters Roar and Crowd in Act 1.
- **Recover** only restores Footing: binding a wound mid-fight is gone, and any action (yours or an ally's) stops Bleeding.
- **Action dice:** a PC always keeps at least 1, whatever injuries and poison take (§2).
- **The bestiary's "or" options** are now listed separately in their act: rolled on a d6, or picked by the situation (in reach or at range).
- **Swarms** (§8): rats, bats and insects as one monster that weapons barely hurt and that scatters at half its Wounds. Three of them in the bestiary.
- **Big monsters are tougher.** In the B/X conversion, a monster larger than a human has 3 × HD − 1 Wounds, and one more action die if it makes three or more attacks a round. The black bear, grizzly bear, giant scorpion and owlbear get 3 dice, and the owlbear Threat 4: a solo level 1 fighter now beats it about one time in four. Lone monsters against a 4AD party get Wounds × (characters − 1) and at most 4 dice.

**What's new in v0.6:**
- **A 2d6 core.** The d20 roll-under is gone. Every roll is now **2d6 + a bonus**, read against 7 (§1), so results bunch up in the middle and each edge or snag counts for more. Armour, Threat and most edges and snags are about half their old size.
- **Connectors.** These core rules no longer assume BX. A connector turns a game's characters and monsters into Close Quarters numbers, and each game gets its own rulebook, bestiary and play aid: B/X, Four Against Darkness and Kal-Arath so far.
- **Mobs, squads and Cut through** are all in §8, and **casting rolls** come from your game (§9).
- **The bestiary** has 21 monsters, and the design notes and open questions moved out of the rules into their own documents.

Everything else works as in v0.4: Footing soaking harm, Wounds, monsters winning ties, disruption, extra dice for big monsters, the locked Wager and Cut through.
<!-- /slot -->

<!-- slot:intro -->
These are the **core rules**. They talk only about bonuses, Armour, Threat, Footing, Wounds and harm. A **connector** turns a particular game's characters and monsters into those numbers: see [connectors/](connectors/README.md) for [BX](connectors/bx.md), [Four Against Darkness](connectors/four-against-darkness.md) and [Kal-Arath](connectors/kal-arath.md), and for how to write a new one. The examples in these rules use the BX connector. The [bestiary](bestiary.md) has 36 ready-made monsters with action blocks.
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
| **Wounds** | how many Wounds you can take before you're Down |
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

| Bonus | −6 or less | −5 | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 or more |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Success** | 3% | 3% | 8% | 17% | 28% | 42% | 58% | 72% | 83% | 92% | 97% |
| **At a cost** | 0% | 6% | 8% | 11% | 14% | 17% | 14% | 11% | 8% | 6% | 0% |
| **Failure** | 97% | 92% | 83% | 72% | 58% | 42% | 28% | 17% | 8% | 3% | 3% |

**Costs.** The costs are fixed, so nobody has to invent one in the middle of a fight:

| Roll at a cost | The cost |
|---|---|
| **Attack** | **Graze:** you deal 1 harm, and you lose 1 Footing (§3). |
| **Defense** | **Graze:** you take 1 harm (§4). |
| **Other actions** (Hasty, Standard or Focused Actions, and rolls a monster forces on you) | Lose 1 Footing, **or** accept a cost from the situation: you drop something, an enemy closes in, or you can't take your free move. |
| **Retreat** | You escape, but drop something or take a graze (§7). |

> *Example:* Wren swings her sword at a wolf. After the wolf's Armour, her bonus is +1. She rolls 3 and 2: a total of 6, a success at a cost. Her blade grazes it for 1 harm (the wolf's Guard soaks it), and she overreaches and loses 1 Footing. When the wolf bites back, she rolls a 6 again on her defense: another graze, and this time she takes the 1 harm, which her Footing soaks (§5).

### Edges and snags

Count the **edges** (in your favour) and **snags** (against you). Each net point adds or subtracts **1**. There's no limit: a pile of snags can make a roll very hard, though a double 6 always succeeds, and Pressing Footing (§3) can claw some of it back.

- **Edges:** your Armour when defending, a position you hold (§2), flanking, a target that is unaware or prone, a useful background, the right tool.
- **Snags:** the enemy's Armour when you attack, its Threat when you defend, a larger foe, bad terrain, darkness.

<!-- slot:armour-threat -->**Armour** is how hard someone is to hit, and **Threat** is how dangerous a monster is; your connector gives both (in BX, Armour runs from 1 for leather to 3 for plate, and Threat is half the monster's HD).<!-- /slot -->

<!-- slot:level-bonus -->**Level bonus.** If your connector gives a level bonus, add it to the rolls it names, on top of edges and snags.<!-- /slot -->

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

> Critical failure ↔ Failure ↔ Success at a cost ↔ Success ↔ Critical success

- Tails on a failure makes it a **critical failure**.
- Heads that turns a success into a critical, or that you flip on a natural critical, gives a **coin critical**. In an attack, that is a Coup de grâce (§3).
- Once you take the Wager, you are **In Debt**. **While you're In Debt, you can't take the Wager by choice.**
- **The debt comes due:** the GM can force you to flip once on any later roll; in solo play, your next failure forces the flip (§10). That forced flip clears the debt, and the Wager is yours to take again.

The Wager is always optional. It's a gamble, and on a failed defense tails can turn a bad hit into a terrible one.

---

## 2. The combat round

**Action dice:** a PC has 2, a monster 1, a leader 2, and a big monster as many as its stat line says (§0). A PC can lose dice, to an injury they survive by resisting death (§6) or to poison, but **a PC always keeps at least 1**: losses beyond that have no further effect until the lost dice come back.

| Phase | What happens |
|---|---|
| **1. Begin** | Everyone takes their action dice. |
| **2. Set** | The GM secretly sets each monster's die to an act on its action block (or rolls it, in solo play). The players set their dice to acts on the PC action block. |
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
| **3** | **Light Strike:** attack with **disadvantage**. Not possible with heavy weapons. | **Recover:** takes your whole round, and your other die can only Draw or stow. Restore your Footing to its maximum. |
| **4** | **Standard Strike:** a normal attack. | **Standard Action:** any action, rolled normally. |
| **5** | **Heavy Strike:** attack with **advantage**. Costs 1 Footing. Not possible with light weapons, or while off balance. | **Set Up:** name a trigger when you set your dice. The die is ready from the start of the round: when the trigger happens, take a free Act 4 action **before** the triggering action resolves. Unused, it's lost at the end of the round. |
| **6** | **Focused Action:** any action, rolled with **advantage**. | **Withdraw:** ready the die. Spend it in the Retreat phase to retreat with advantage. |

Each die takes **one option from its act's row**, A or B. The columns aren't separate pools: your two dice can take two A options, two B options or one of each, and both can sit on the same act.

Each weapon can attack **once per round**.

> *Example:* Wren has a spear and faces a boar. She sets one die to **Set Up**, with the trigger "when the boar comes at me". The boar's die shows 2, a **Charge**. As it comes at her in Act 2, her Set Up fires first: a Standard Strike, before the Charge lands. If the boar had rolled a 5 instead, a hit from her Set Up would have spoiled its Tusk Rip (see Disruption above). Either way her spear has now attacked, so she can't strike again this round.

### Repositioning

Instead of just moving, you can spend a Dash to **Reposition** and take one of these:

| Position | Effect | How long |
|---|---|---|
| **High ground** (stairs, a rock, firm footing) | +1 edge on your attack and defense rolls. | Until you're knocked out of position |
| **Back to the wall** (a doorway, a tree, a corner) | Each squad reaches you with only one of its members, so pile-on (§4) and pack bonuses (a wolf's Drag Down, a bandit's Flank) don't apply to you. Other squads still attack on their own dice, one member each, and missiles aren't stopped. | Until you're knocked out of position |
| **Flank** | Pick one enemy: +1 edge on your next attack against it this round. | This round |

You're **knocked out of position** when you fall prone, when you're shoved, or when an enemy repositions around you. You can hold high ground or a wall and still flank.

The scene decides what's on offer. In solo play, roll a d6 the first time you Reposition in a fight: **1–2** open ground (flank only), **3–4** one feature (your choice of high ground or a wall), **5–6** both.

**Monsters reposition with their actions.** A monster's action block says when it moves on you, usually in Acts 1–2. A **Flank** puts 1 snag on your defense against its side for the rest of the round (a wall cancels it); a **Crowd**, which only packs of small creatures and big monsters do, knocks you out of position and gives it +1 Guard. The bestiary's toolbox has these and the other tricks.

---

## 3. Attacking

Roll 2d6 + <!-- slot:attack-bonus -->your **attack bonus** (melee or ranged)<!-- /slot -->, plus your level bonus, plus edges minus snags. The target's **Armour** counts as snags.

**Press.** Before you roll, you may spend Footing: each point adds **+1** to the roll. Pressing makes a hit more likely and, through the margin, a bigger one, but it uses up the Footing that keeps you standing.

**Harm.** There are no damage dice. A hit deals the weapon's harm:
- **Improvised:** 1, and can't cause injuries.
- **Light** (dagger, club, hand axe, sling): 1.
- **Standard** (sword, mace, spear, bow): 2.
- **Heavy** (two-handed weapons): 3. Can't make light strikes.

Add **+1 harm for every point your total is over 7.** A monster's **Guard** soaks harm first; the rest becomes **Wounds** it takes. A monster that has taken all its Wounds is out of the fight. Against a squad, leftover harm carries on (**Cut through**, §8).

| Result | Effect |
|---|---|
| **Coin critical** | **Coup de grâce:** the target is out of the fight however you choose (dead, fleeing or surrendered). Against leaders and big monsters, deal double harm and roll a d6 injury instead. |
| **Critical** (natural) | **Double** the weapon's harm, plus an **injury** roll (d6 on a heavy strike, otherwise d3). |
| **Success** | Weapon harm, plus the margin bonus. |
| **Success at a cost** | **Graze:** deal 1 harm, and you lose 1 Footing. |
| **Failure** | **Off balance:** lose 1 Footing, but not below 1. |
| **Critical failure** | **Fumble:** drop or break your weapon, fall prone, or hit the wrong target. |

<!-- slot:example-attack -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* Brakka, a level 1 fighter with STR 14 and a sword, makes a Heavy Strike against an ogre (Armour 2, Guard 1) that she flanked earlier in the round, and Presses 1 Footing. Her roll adds up like this:
> - **Attack bonus:** +2 for STR 14.
> - **Edges and snags:** 1 edge for the flank, 2 snags for the ogre's Armour 2: a net of −1.
> - **Press:** +1 for the 1 Footing she spends.
> - **Level bonus:** none at level 1.
> - **Step:** a Heavy Strike rolls with advantage (3d6, keep the best two), and costs 1 more Footing.
>
> So she rolls 2d6 + 2 (STR) − 1 (edges and snags) + 1 (Press) = 2d6 + 2, with advantage: 5, 4 and 2. She keeps the 5 and 4, a total of 11, four over 7. That's 2 harm for the sword plus 4 for the margin: 6 harm. The ogre's Guard soaks 1, and it takes 5 Wounds. The strike cost her 2 Footing in all.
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
| **Failure** | Take the monster's harm (below). If it was a **heavy** attack and you take a Wound, roll an injury: d3, or d6 if the attacker is larger than you. |
| **Critical failure** | Take the monster's harm **+2**, and roll a d6 injury if you take a Wound. |

**Monster harm** = the monster's Harm (on its stat line: 1 for most, 2 for a captain, 3 for an ogre), **+1** for a heavy attack, **+1** for each extra attacker in a pile-on, and **+1 for every 2 points** your total was below 5. **No single attack deals more than 4 harm.**

**Pile-on:** when a squad attacks you, make **one** defense roll. Each attacker after the first adds 1 snag (up to 2) and +1 harm. Two squads that attack in the same act are two defense rolls, never one bigger pile-on. A PC with their **back to the wall** faces only one attacker from each squad, and none of this applies to missiles.

<!-- slot:example-defense -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* An ogre (Threat 2, Harm 3) Smashes Brakka: a heavy attack, so she defends with disadvantage. Her bonus is +2 for STR, and her Armour 3 against its Threat 2 nets 1 edge: 2d6 + 3. She rolls 5, 2 and 1, keeps the 2 and 1, and totals 6: a success at a cost. She takes the Wager, hoping for a clean block. Tails: a failure. That's 3 + 1 for the heavy attack = 4 harm. Her 3 Footing soaks 3, and she takes 1 Wound. A heavy hit from a larger attacker wounded her, so she rolls a d6 injury, and gets a broken arm. She's now In Debt, so she can't take the Wager again until the debt comes due.
<!-- /slot -->

---

## 5. Footing and Wounds

**Footing** is your balance and your guard. **It soaks harm first:** every point of harm you take removes 1 Footing, and only what's left over becomes **Wounds** you take.

**Maximum Footing** <!-- slot:max-footing -->comes from your connector, usually 3 for a beginning character and growing with level<!-- /slot -->. Add **+1 in solo play** (one hero on their own, not a solo player running a party).

**Starting Footing:** start each fight at your maximum<!-- slot:starting-footing -->, adjusted as your connector says (in BX, by DEX)<!-- /slot -->. Anything above the maximum lasts only for the first round. If you're **surprised**, you start at **0**. If you join a fight already under way, you arrive at your starting Footing.

**Spending and losing Footing:**
- **Soak:** harm comes off Footing first.
- **Press:** +1 per point on an attack roll (§3).
- **Heavy Strike:** costs 1.
- **Lose:** 1 on a graze you deal, and 1 on a failed attack (but not below 1). Some injuries take more.
- **Regain:** Recover, which takes your whole round and restores your Footing to its maximum. After the fight, Footing refills to its maximum.
- **At 0 Footing:** you are **off balance**. Harm goes straight to Wounds, your defense rolls start one step lower, and you can't make heavy strikes.

**Wounds** replace hit points, counted the other way: you **take** Wounds, and your Wounds score is how many you can take. <!-- slot:wounds -->Your connector gives your score: 2–4 for a beginning character is typical.<!-- /slot --> Tick one off each time you take a Wound; when you've taken as many as your score, you're **Down** (§6). Healing a Wound clears a tick. Monsters work the same way: an ogre with Wounds 11 is out when it has taken 11.

<!-- slot:example-footing -->
> *Example<!-- slot:core-only --> (BX)<!-- /slot -->:* Wren is a level 1 fighter in leather with DEX 12 and CON 13, playing solo. Her maximum Footing is 3 + 1 + 1 = 5, and she can take 4 Wounds. A wolf bite that gets through takes 1 Footing; she doesn't take a Wound until her Footing is gone.
<!-- /slot -->

---

## 6. Injuries, going Down, and death

**Injuries.** You roll an injury when a **heavy** attack gives you a Wound, when a critical failure on defense gives you a Wound, or when you score a natural critical on an attack (the monster rolls on your weapon's table). Roll **d3** for light and standard attacks, and **d6** for heavy strikes, larger attackers and critical failures.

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
- **Success:** *Not today*, lose one action die until you rest (but never your last one, §2).
- **Success at a cost:** as *Not today*, and death rolls take 1 snag until dawn.
- **Failure:** you're **Down** and dying (see below).
- **Critical failure:** you die.

**Going Down.** When you've taken all your Wounds, you're **Down**: out of the fight. Roll 2d6 + your <!-- slot:death-bonus -->**death bonus** (in BX, CON)<!-- /slot --> (with disadvantage if you've already rolled against death since dawn):

| Result | Effect |
|---|---|
| **Critical** | *Second wind:* heal 1 Wound and get back up, with 0 Footing. |
| **Success** | Unconscious but stable. |
| **Success at a cost** | Dying. At dawn, flip a coin: heads means you wake, healed of 1 Wound; tails means you die. |
| **Failure** or worse | Dead. |

Monsters that are still standing may finish off a downed PC (see the Act 6 finishers in the bestiary), unless they take captives (optional, §10).

**Conditions:**
- **Off balance:** at 0 Footing (see §5).
- **Prone:** your Footing is 0 and can't be regained until you stand up, which uses your free move (or your Recover). Falling prone also knocks you out of position.
- **Held:** prone and at 0 Footing, and you can't move until you spend an action breaking free.
- **Bleeding:** take 1 harm at the end of each round, until you or an ally spends an action pressing on the wound (a Hasty, Standard or Focused Action, no roll needed). Wounds you've taken only heal after the fight.
- **Pinned:** you can't move until you spend an action breaking free.
- **Ill-fitting armour:** the armour's value is halved (round down) until it's refitted.
- **In Debt:** you can't take the Wager by choice until the debt comes due (§1).

---

## 7. Retreat and morale

**Monsters** check morale in the Retreat phase: roll 2d6 against the monster's morale score, and on a roll above it they flee or surrender. Check after the first death on their side, when half the group is down or a lone monster has taken half its Wounds, and when their leader falls (−2 to morale). Monsters with morale *never* (undead, constructs) don't check.

**PCs** can retreat in the Retreat phase: roll 2d6 + <!-- slot:retreat-bonus -->your defense bonus<!-- /slot -->, with advantage if they have a Withdraw die readied. On a success you escape. On a success at a cost you escape, but drop something or take a graze. On a failure you're caught and stay in the fight. If every PC retreats, combat ends, though the enemies may come after you later.

---

## 8. Monsters, groups and leaders

**Monster stats** (§0):
- **Threat:** snags on a PC's defense.
- **Armour:** snags on a PC's attack.
- **Guard** (0–3) is a **pool**: it soaks harm before Wounds. It goes back up through the monster's own actions (Circle, Close Ranks, a Crowd).
- **Wounds:** how many Wounds it can take before it drops. Leaders get +1.
- **Harm:** 1, 2 or 3, what a failed defense against it costs.
- **Action dice:** 1, unless the stat line gives more.

- **Squads:** monsters of the same type fight in **squads** of two or three that share **one die** (stat lines say "1 die per squad"). Everyone in the squad who can reach the target takes the action, with one defense roll (pile-on, §4). In solo play, up to three enemies each get their own die instead (§10).
    - **One type per squad.** Skeletons and skeleton archers are separate squads, each with its own die and its own action block: four skeletons and two archers are three squads (2, 2 and 2).
    - **Several squads** each act on their own die, and each attack is its own defense roll. Pile-on counts only the squad that's attacking. A leader can Command any squad in the group, whatever its type.
- **Cut through:** when your hit takes out a member of a squad, any harm left over carries to **one more member of the same squad**, your choice among those you can reach. Every member has its own Guard pool, and that member's Guard soaks first, as usual. Harm carries on only once per hit, and never to another squad. It keeps fights against hordes of 1-Wound monsters quick. A swarm is one monster, so there's nothing to cut through.
- **Leaders** have 2 dice and +1 Guard. **Command:** in any act, a leader can spend a die to have one squad act again on that number. If the leader is taken out before that act comes up, the extra action is lost.
- **Big monsters** (larger than a human) often get extra action dice (an ogre has 2). Their heavy hits cause d6 injuries.
    - **They wear down:** once a big monster has taken half its Wounds, it rolls one action die fewer (never fewer than 1), unless its entry says otherwise. A troll that regenerates doesn't; a boss changes phase instead (see the bestiary).
- **Swarms** (rats, bats, insects: creatures too small to fight one at a time) are **one monster** for the whole mass, with Wounds 3, or Wounds 6 and one more action die for a large swarm that fills a room.
    - **Weapons barely hurt it:** a weapon hit, a riposte or a critical deals **1 harm**, whatever the margin. Fire does better: a torch counts as a standard weapon (2 harm, plus the margin), and area spells and anything else that hits everything around you deal their full harm.
    - **It's all over you:** you can't hold a position against it (high ground, back to the wall), and you defend against it with **1 snag**. Its attacks never cause injuries. To cast a spell while it's on you, first roll 2d6 + your death bonus; on a failure the spell is lost.
    - **It scatters, it doesn't rout:** a swarm never checks morale. Once it has taken half its Wounds (2 of 3, or 3 of 6), it breaks up and is gone.
- **Morale:** while the leader stands, the group uses the leader's morale. When the leader falls, the group checks at −2.

> *Example:* Brakka faces an orc captain and two squads of orcs. The squads roll 2 and 4, and the captain rolls 1 and 4. He keeps the 1 for his own block, **Close Ranks** (every orc gains +1 Guard), and spends the 4 on a **Command**. In Act 2 the first squad Shoves. In Act 4 the second squad **Chops**, and then, on the captain's command, the first squad Chops too: two standard attacks in the same act. If Brakka takes the captain out before Act 4, the extra Chop never comes, which makes him her first target.

---

## 9. Surprise, spells and class abilities

- **Surprise:** <!-- slot:surprise -->each side rolls a d6, and 1–2 means surprised (unless your game has its own surprise rule)<!-- /slot -->. A surprised PC starts at 0 Footing. If only the monsters are surprised, each PC gets one free action against unaware enemies.
- **Spells:** casting is an action, and **if you take a Wound earlier in the round, the spell is lost.**
- **Casting rolls:** <!-- slot:casting -->if your game rolls to cast a spell, make that roll as a Close Quarters roll with the bonus of the ability it names. If a spell simply works in your game, it works here too. Targets keep any saving throw your game gives them<!-- /slot -->.

<!-- slot:abilities -->
- **Spells and class abilities** come from your game; the connector says how they fit the round.
<!-- /slot -->

---

## 10. Solo play

1. **Commit first.** Set your dice, *then* roll the enemies' dice.
2. **Up to 3 enemies** each get their own die. Group any more into squads, one type per squad (§8).
3. **Intent is checked when the act comes up.** If a monster's action is impossible or pointless at that point, it steps down to the nearest lower act's action (or up, if nothing lower works).
4. **Smart enemies** roll 2d6 and use whichever result fits best. **Beasts and ordinary troops** roll 1d6.
5. **Solo heroes** get +1 maximum Footing. A solo player running a whole party doesn't get it.
6. **The debt comes due:** while you're In Debt, you can't take the Wager by choice, and your next failure forces a flip. The debt carries over between fights until it's paid.
7. **You roll morale** for the monsters.
8. **Terrain:** roll a d6 the first time you Reposition in a fight (§2).
9. *Easy mode:* roll the enemies' dice **before** you set your own, so you can see their attacks coming.

**Optional: taken alive.** In solo play a lost fight usually ends the story. With this rule, many monsters would rather take a beaten PC than kill them: the watch makes arrests, orcs and bandits take captives, and some beasts drag their prey home to their young. The bestiary marks these monsters **Takes captives** and says what happens to their prisoners.
- **Pulled blows.** When a captor puts you Down, a failure on the going-Down roll leaves you dying instead of dead. A critical failure still kills.
- **Taken, not finished off.** A captor's finisher against a downed PC doesn't kill. It binds, webs or drags them off, out of the fight. Friends who win the fight can still get them back.
- **Surrender.** In the Retreat phase, a PC facing only people who take captives can surrender instead of retreating. Beasts don't take prisoners.
- **Captive.** If the fight ends with you taken, surrendered, or Down while captors stand, you wake as their prisoner, healed of 1 Wound. People bind your wounds, so dying becomes stable; beasts don't, so a dying PC still flips at dawn. The captor's entry in the bestiary says where you wake, what you lose and how long you have.
- **Getting out.** Each try at escape (slipping your bonds, picking the lock, a bribe, waiting for the guard to doze) is a check. **Success:** you're out. **At a cost:** you're out, but without your gear or with the alarm raised. **Failure:** the captor's **clock** ticks down 1. When the clock runs out, the captor's **fate** comes: not death by itself, but a scene to survive, such as a trial, the fighting pit or the young waking up.

<!-- slot:example-of-play -->
> *Example of play<!-- slot:core-only --> (BX)<!-- /slot -->: Brakka vs. an ogre.* Brakka is a level 1 fighter with STR 14, DEX 12 and CON 13 (bonuses +2, +1 and +1), carrying a sword, chain and shield (Armour 3). She has Footing 4 and can take 4 Wounds. The ogre has Wounds 11, Guard 1, Armour 2, Threat 2, Harm 3 and 2 action dice. They fight on open ground. She attacks at 2d6 + 2 − 2 (Armour) and defends at 2d6 + 2 + 3 − 2 (Armour against Threat): 2d6 + 0 and 2d6 + 3.
> - **Round 1:** The ogre rolls 1 and 5. In Act 1 it **roars and crowds in** (Guard 2), and the Roar puts a snag on her next defense. She flanks it in Act 2. In Act 5 the ogre acts first: its **Smash** comes in at disadvantage, with the Roar's snag, and she still blocks it. Her Heavy Strike (2d6 + 1 with the flank, advantage) comes up 5, 2 and 1: a total of 8, one over 7, for 3 harm. Guard soaks 2. *Ogre: 1 of 11 Wounds taken.*
> - **Round 2:** The ogre's dice show 4 and 5: a Club and a Smash. She blocks the Club. Against the Smash she keeps a 2 and a 1: 6, at a cost. She **takes the Wager: tails**, a failure, for 4 harm: 3 Footing and a Wound. The d6 injury is a broken arm and a death roll, and she rolls double 6: *Second wind.* *Brakka: 1 of 4 Wounds taken, 0 Footing, and In Debt: no more Wagers until her next failure.*
> - **Round 3:** Off balance, she **Recovers** (whole round, Footing back to 4). The ogre's Act 3 Backhand meets a perfect parry, a double 6 and a **riposte** for 2 harm. Because it was hurt before Act 6, its second swing is **disrupted**. *Ogre: 3 of 11 Wounds taken.*
> - **Round 4:** She turns two Backhands aside. In Act 5 she **Presses** 1 Footing and makes a Heavy Strike at 2d6 + 1 with advantage, keeping a 6 and a 4: 11, four over 7. That's 6 harm. *Ogre: 9 of 11 Wounds taken.* With more than half its Wounds taken, it checks morale: 2d6 against 10 comes up 6, and it fights on.
> - **Round 5:** The ogre rolls 1 and 6: a Roar and a Crowd (Guard 1), then a finisher. The Roar puts a snag on her next defense, but her Standard Strike in Act 4 comes first: 2d6 + 0 shows 5 and 4, a 9, for 4 harm. Its Guard soaks 1, and **the ogre falls** before its last swing. *5 rounds; Brakka ends with 1 of 4 Wounds taken, and still In Debt: her next failure, even in the next fight, forces the flip.*
<!-- /slot -->

---

## 11. Before and after the fight

<!-- slot:the-encounter -->
Use your game's own procedures for how fights start: reactions, surprise, first strikes and marching order.
<!-- /slot -->

### After the fight

The fight is over when the last enemy is out, has fled or has given up, or when every PC is Down, has escaped or has been taken. Close Quarters only runs the fight itself: **experience, treasure and levelling come from your game**, and your connector says how they fit. What these rules add is what the fight leaves behind:
- **Lasting harm** carries over: injuries (a lost eye, a broken arm), ill-fitting armour until it's refitted, destroyed shields and armour, poison until it's treated, a dying PC's flip at dawn, death snags until dawn, and the Wager's debt until it comes due.
- **Who was beaten.** A monster that was taken out (by Wounds, an injury or a Coup de grâce), that fled on a failed morale check, or that surrendered counts as **defeated**, for experience or anything else your game counts. A monster that left the fight for its own reasons (a guard running for help, a bandit's Cut and Run) wasn't beaten, and may be back.
- **Loot.** What the monsters carried is yours to take: weapons, shields and the armour named in their stat lines. Armour off a beaten enemy is ill-fitting until it's refitted for its new owner. Coins, gems and magic come from your game's treasure rules.
- **Prisoners.** Monsters that surrendered can be questioned, ransomed, released or handed over. Your game's reaction or morale rules say how far they can be trusted.
- **If you lost:** every PC Down with monsters still standing is the end, unless the monsters take captives (optional, §10).

<!-- slot:experience-and-treasure level=3 -->
**Experience and treasure.** Use your game's own rules: a fight is worth what it would be worth in your game, counting every defeated monster. Your connector says if anything changes.
<!-- /slot -->

<!-- slot:between-fights level=3 -->
**Between fights**, Footing refills to its maximum. Wounds carry over until they're healed; how healing works depends on your game.
<!-- /slot -->

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
