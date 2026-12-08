# <!-- slot:title -->Close Quarters<!-- /slot --> (v0.63)

**Close Quarters** is a fast combat system for old-school fantasy games, built on stances, positioning and quick fights. Every roll is **2d6 + a bonus**, read against 7. The players make every roll, and monsters never roll. There's no initiative: you set two action dice on a six-act block, and the act you choose is your timing. Monsters can choose their acts at random, so it plays solo as well as with a GM.

**The [play aid](play-aid/play-aid.md) holds the rules.** Every rule and number is on its four pages. This book walks through them, page by page, and explains how they fit together. Keep the play aid beside you as you read; at the table, the aid is all you need.

<!-- slot:intro -->
These are the **core rules**, written for no game in particular. A **connector** turns a game's characters and monsters into Close Quarters numbers: see [connectors/](connectors/README.md) for [B/X](connectors/bx.md), [Four Against Darkness](connectors/four-against-darkness.md), [Kal-Arath](connectors/kal-arath.md) and [Shadowdark](connectors/shadowdark.md). The examples use B/X. The [bestiary](bestiary.md) has 36 ready-made monsters. What changed from version to version is in the [changelog](CHANGELOG.md).
<!-- /slot -->

<!-- slot:which-dice level=2 --><!-- /slot -->

---

## 1. Characters and monsters

<!-- slot:characters -->
**Each PC** needs a few numbers, which come from your game's connector: an **attack bonus**, a **defense bonus** and a **death bonus**; **Armour**; a maximum **Footing**; a **Wounds** score (how many Wounds you can take); a **weapon** (light, standard or heavy); and a **level bonus**, if the game has one.
<!-- /slot -->

<!-- slot:monsters -->
**Each monster** has **Threat** and **Armour** (snags on your defense and your attack), **Guard** (a pool that soaks harm), **Wounds**, **Harm** (what a failed defense costs you), its **action dice**, a morale score, and an **action block** of six acts. The [bestiary](bestiary.md) has ready-made ones.
<!-- /slot -->

---

## 2. Rolls

*Play aid, page 1: [Rolls](play-aid/play-aid.md#rolls).*

Every roll in a fight is **2d6 + a bonus**, from attacking to forcing a door with an orc at your back. A total of **7 or more** succeeds, **6** succeeds at a cost, and **5 or less** fails. Doubles beat totals: a **double 6** is a critical success and a **double 1** a critical failure, whatever the bonus. On a bell curve every point counts: near the middle, +1 is worth about one roll in seven.

**The bonus** is the base bonus for the roll (attack, defense or death, §1), plus your level bonus if your game has one, plus **edges** and minus **snags**. Each edge or snag is worth 1, with no limit. Armour and Threat are edges and snags too: an orc's Armour 2 is 2 snags on your attack, and your own Armour 3 is 3 edges on your defense.

**Steps** change the dice, not the bonus. With **advantage**, roll 3d6 and keep the best two; with **disadvantage**, keep the worst two. Only timing, Aid or Prepare, being off balance and abilities that say so give steps. Each moves you one step along disadvantage → normal → advantage, and you can't go past either end. Everything else is an edge or a snag.

**Costs** are fixed, so nobody has to invent one mid-fight: a **graze** on an attack or a defense, and 1 Footing or something from the scene on anything else.

**The Wager** is the coin you push your luck with. After any roll, you may flip: **heads** moves the result one step up the ladder, **tails** one step down. It can save a failure, or turn a success into a **coin critical**, which on an attack is a **Coup de grâce**. It can also turn a graze into a wound. Once you've taken it, you're **In Debt**: no more Wagers by choice until the debt comes due, as a flip you're *forced* to make. The GM picks the roll; playing solo, it's your next failure. The forced flip clears the debt, which otherwise follows you from fight to fight.

---

## 3. The round

*Play aid, page 1: [The round](play-aid/play-aid.md#the-round).*

Each round, everyone takes their **action dice**: 2 for a PC, 1 for a monster or a squad, 2 for a leader, and more for big monsters. The GM secretly sets each monster's die on an act of its action block; then the players set theirs on the **PC action block**. Then count up the acts from 1 to 6, and in each act the monsters with a die there act first, then the PCs.

**There's no initiative roll: the act you pick is your timing.** Early acts are quick but sloppy (a Light Strike on Act 3 rolls with disadvantage); late ones are slow but strong (a Heavy Strike on Act 5 rolls with advantage). Monsters win ties, so to get in ahead of a monster's Act 5, you have to act on 4 or earlier.

**Each die takes one option** from its act: A or B, in any mix, and both dice can sit on the same act. **Each weapon attacks once a round**, so your second die usually moves, aids, readies a counter or recovers. Three options are *readied* rather than used at once: **Aid** (spend it when an ally rolls, to give them a step) or **Prepare** (spend 1 Footing to give your own other die a step: a Standard Strike with advantage on Act 4, ahead of a monster's Act 5, at the price of both dice), **Set Up** (name a trigger; when it happens, you strike before it resolves) and **Withdraw** (an easier retreat at the end of the round). **Recover** gives you back <!-- slot:recover-gain -->d6<!-- /slot --> Footing, up to your maximum, but that round your other die can only go on Acts 1–3: a Light Strike, a Dash or Aid, never a Standard or Heavy Strike.

> *Example:* Wren, with a spear, sets one die to **Set Up**: "when the boar charges me". The boar's die shows 2, a Charge. As it comes at her in Act 2, her Set Up strikes first, before the Charge lands. Her spear has now attacked, so it can't strike again this round.

**Disruption** is the other reason to strike early. A monster that takes any harm before its die comes up (even a graze that its Guard soaks) loses its Act 5–6 attack that round.

**Positions.** A Dash can **Reposition** you: onto **high ground** (an edge on your attacks and defenses), with your **back to the wall** (each squad reaches you with only one member, so no pile-on), or onto one enemy's **flank** (an edge on your next attack against it). The scene decides what's on offer; playing solo, roll the terrain die the first time you Reposition in a fight. Monsters move too: their Flank and Crowd tricks knock you out of position, and winning it back costs you a die.

---

## 4. Attacking and defending

*Play aid, page 2: [Attack and defend](play-aid/play-aid.md#attack-and-defend).*

**Attacking.** Roll 2d6 + <!-- slot:attack-bonus -->your attack bonus<!-- /slot -->, with the target's Armour as snags. Before you roll you may **Press**: spend Footing for +1 a point. Pressing lands the hit that finishes a fight, but every point you spend is one less between you and a Wound.

There are no damage dice. A hit deals your weapon's **harm** (1 light, 2 standard, 3 heavy), **+1 for each point your total beat 7**. The monster's **Guard** soaks harm first, and the rest are Wounds it takes. When your hit takes out a member of a squad, the harm left over **cuts through** to one more member of that squad, so fights against crowds of weak monsters stay short. A natural critical doubles your weapon's harm and injures; a coin critical takes the target out (§2).

<!-- slot:example-attack -->
> *Example<!-- slot:core-only --> (B/X)<!-- /slot -->:* Brakka (STR 14, a +2 bonus, and a sword) makes a Heavy Strike at an ogre (Armour 2, Guard 1) that she flanked earlier in the round, and Presses 1 Footing. Her bonus is +2 − 2 (Armour) + 1 (flank) + 1 (Press) = +2, with advantage. She rolls 5, 4 and 2 and keeps the 5 and 4: 11, four over 7. That's 2 harm for the sword and 4 for the margin. Guard soaks 1, and the ogre takes 5 Wounds. The strike cost her 2 Footing.
<!-- /slot -->

**Defending.** When a monster attacks you, you roll to avoid it: 2d6 + <!-- slot:defense-bonus -->your defense bonus<!-- /slot -->, with your Armour as edges and its **Threat** as snags. Its timing sets your step: you avoid a **light** attack (Act 3) with advantage and a **heavy** one (Acts 5–6) with disadvantage. A critical avoids the attack, and if you **blocked** rather than dodged, you **riposte**: your weapon's harm back at the attacker. A graze costs 1 harm; a failure costs the monster's harm: its **Harm**, +1 for a heavy attack, +1 for each extra attacker, and more for a bad miss, but never more than 4. A heavy hit that wounds you also injures you (§6).

**Pile-on.** A squad attacks together, so you make one defense roll, with 1 snag (2 at most) and +1 harm for each attacker after the first. That's why a wall at your back matters: each squad gets only one member at you.

<!-- slot:example-defense -->
> *Example<!-- slot:core-only --> (B/X)<!-- /slot -->:* The ogre (Threat 2, Harm 3) Smashes at Brakka: a heavy attack, so she defends with disadvantage, at +2 (STR) + 3 (Armour) − 2 (Threat) = +3. She keeps a 2 and a 1: 6, a graze. She takes the Wager, hoping to block it cleanly. Tails: a failure, for 3 + 1 (heavy) = 4 harm. Her 3 Footing soak 3, and she takes a Wound. A heavy hit from a larger attacker wounded her, so she rolls a d6 injury. She's In Debt now.
<!-- /slot -->

---

## 5. Footing, Wounds and death

*Play aid, page 2: [Footing](play-aid/play-aid.md#footing), [Wounds](play-aid/play-aid.md#wounds) and the death rolls.*

**Footing** is your balance and your guard, and the heart of the system. **Harm comes off Footing first**, and only what's left over becomes Wounds. But Footing is also what you spend: on Pressing an attack, on a Heavy Strike or a Prepare, and you lose a point for a graze you deal or an attack that fails. At **0 you're off balance**: harm goes straight to Wounds, your defense is a step worse, and you can't make Heavy Strikes. The only way back mid-fight is to **Recover**: <!-- slot:recover-gain -->d6<!-- /slot --> Footing, and a round with nothing heavier than a Light Strike. Recovering at 1 Footing, before you're off balance, usually beats waiting for 0. Spend Footing to end a fight quickly, or keep it to stay on your feet: that's the choice every round.

Your maximum Footing comes from §1, **+1 for a hero fighting alone**. You start each fight at your maximum, or at 0 if you're surprised, and you're back to it after the fight.

**Wounds** count up: your Wounds score is how many you can take. When you've taken them all, you're **Down**: roll 2d6 + <!-- slot:death-bonus -->your death bonus<!-- /slot --> on the Down table, from *second wind* (back on your feet) to dead. Some injuries make you **resist death** with the same roll instead: on a success you fight on, *not today*, but lose an action die until you rest. Both are **death rolls**, and the second one since dawn has disadvantage: luck runs out. A monster still standing may finish off a downed PC on its Act 6.

---

## 6. Injuries and conditions

*Play aid, page 3: [Injuries](play-aid/play-aid.md#injuries), [Conditions](play-aid/play-aid.md#conditions).*

There are no hit points to whittle down, so the danger is in **injuries**. You roll one when a heavy attack or a critical failure gives you a Wound, and a monster rolls one when you score a natural critical against it. Roll a **d3** for light and standard attacks, so most injuries cost Footing or start bleeding; roll a **d6** for Heavy Strikes, larger attackers and critical failures, which reach the lost limbs and the death rolls. The column is the weapon's damage type. On a monster, Footing losses come off its Guard, and "resist death" takes it out.

The **conditions** on the aid say what injuries and tricks leave behind. Most last until someone spends an action on them.

---

## 7. Monsters

*Play aid, page 3: [Monster tricks](play-aid/play-aid.md#monster-tricks) to [Morale and retreat](play-aid/play-aid.md#morale-and-retreat).*

**Monsters never roll.** Each has an **action block** of six acts: tricks and positioning on Acts 1–2, a light attack on 3, a standard one on 4, a heavy or signature attack on 5, and a finisher or a way out on 6. The GM picks an act for each die (or rolls it, §8), and the PC rolls to defend. Most tricks are on the aid; the [bestiary](bestiary.md) explains how to build a block.

**Squads.** Monsters of one type fight in squads of two or three that share **one die**: all of them take the action, with one pile-on defense roll. Several squads each act on their own die, and each attack is a separate defense roll. Mixed groups are several squads: four skeletons and two archers are three squads.

**Leaders** have 2 dice, an extra point of Guard and an extra Wound, and **Command**: a die spent to make any squad act again on that number. Take the leader out before then, and the extra action never comes, which makes leaders the first target.

**Big monsters** get extra dice, injure with a d6, and **wear down**: once they've taken half their Wounds they roll one die fewer. **Swarms** of rats, bats or insects are one monster: weapons barely hurt them, fire does, and they're gone once they've taken half their Wounds.

**Morale.** In the Retreat phase, monsters roll 2d6 against their morale at their first death, at half the group down (or half a lone monster's Wounds), and when their leader falls (at −2). Over it, they flee or surrender. **PCs retreat** with 2d6 + <!-- slot:retreat-bonus -->your defense bonus<!-- /slot -->, with advantage if they readied Withdraw.

---

## 8. Solo play, spells and surprise

*Play aid, page 4: [Solo play and after the fight](play-aid/play-aid.md#solo-play-and-after-the-fight).*

**Solo play** needs no GM. Set your dice first, then roll the enemies' dice: a d6 each for beasts and ordinary troops, 2d6 for smart enemies, who use whichever die fits. An action that makes no sense when its act comes up steps down to the act below. A hero fighting alone gets +1 maximum Footing, you roll the monsters' morale, and your next failure while In Debt forces the flip. For an easier game, roll the enemies' dice before you set yours.

**Spells.** Casting is an action, and a Wound taken earlier in the round loses the spell. <!-- slot:casting -->If your game rolls to cast, make that roll as a Close Quarters roll with the bonus of the ability it names; if a spell simply works in your game, it works here too<!-- /slot -->.

<!-- slot:abilities -->
**Class abilities** come from your game; the connector says how they fit the round.
<!-- /slot -->

**Surprise.** Each side rolls a d6, and 1–2 is surprised. A surprised PC starts at 0 Footing; surprised monsters give each PC a free action.

**Taken alive** is optional, for games where losing a fight shouldn't always end the story. Monsters marked *takes captives* pull their blows, carry off a downed PC and accept surrender. A captive escapes with checks against the captor's clock; the bestiary says where you wake, what you lose and the captor's fate.

---

## 9. Before and after the fight

*Play aid, page 4: [After the fight](play-aid/play-aid.md#after-the-fight), and an example of play: a whole round against two squads.*

<!-- slot:the-encounter -->
Use your game's own procedures for how a fight starts: reactions, surprise and marching order.
<!-- /slot -->

Close Quarters runs only the fight. What it leaves behind is on the aid: who counts as **defeated** (fled and surrendered monsters count), the **lasting harm** that carries over, and the **loot**.

<!-- slot:experience-and-treasure level=3 -->
**Experience and treasure** come from your game: a fight is worth what it would be in your game, counting every defeated monster.
<!-- /slot -->

<!-- slot:between-fights level=3 -->
**Between fights**, Footing is back to its maximum, and Wounds carry over until they're healed, as your game heals.
<!-- /slot -->

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
