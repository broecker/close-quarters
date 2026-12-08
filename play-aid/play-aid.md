# <!-- slot:aid-game -->Close Quarters play aid<!-- /slot --> · v0.63

<!-- slot:core-only -->
**This is the source of the Close Quarters rules.** Every rule is on these four pages; the [rulebook](../rules.md) walks through them, and the [simulator](../simulator/close_quarters_sim.py) plays them. `python3 build.py` fills in each game's numbers and prints it as four landscape Letter pages, two columns each ([BUILD.md](../BUILD.md)). In this file, `##` starts a printed page, `###` a panel, and `<!-- column -->` the right-hand column.
<!-- /slot -->

## Rolls

### Roll 2d6 + bonus

| Double 6 | 7 or more | 6 | 5 or less | Double 1 |
|---|---|---|---|---|
| **Critical** | **Success** | **Success at a cost** | **Failure** | **Critical failure** |

| Bonus | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|---|---|---|
| Success | 17% | 28% | 42% | 58% | 72% | 83% | 92% | 97% |

A double 6 always succeeds and a double 1 always fails, whatever the bonus.

### Edges and snags

Each **edge** is +1 and each **snag** −1, with no limit.

| | |
|---|---|
| Edges | Your Armour when you defend · a position you hold · flanking · an unaware or prone target · the right tool or background |
| Snags | The target's Armour when you attack · a monster's Threat when you defend · pile-on · bad terrain · darkness · a larger foe |

Level bonus and Press go on top.

### Steps: advantage and disadvantage

**Advantage:** roll 3d6, keep the **best two**. **Disadvantage:** 3d6, keep the **worst two**. Doubles count on the kept dice.

Disadvantage → normal → advantage. Each source (timing, Aid or Prepare, off balance, an ability) moves you one step. A step past advantage is **1 edge** instead; nothing goes below disadvantage. Circumstances are edges and snags, never steps.

### Costs

| | |
|---|---|
| Attack | **Graze:** deal 1 harm, lose 1 Footing |
| Defense | **Graze:** take 1 harm |
| Retreat | Escape, but drop something or take a graze |
| Anything else | Lose 1 Footing, or a cost from the scene: drop something, an enemy closes in, no free move |

### The Wager

After any roll you may flip a coin: **heads** one result up, **tails** one down.

**Critical failure ↔ Failure ↔ Cost ↔ Success ↔ Critical**

Heads onto a critical, or on a natural critical, is a **coin critical** (on an attack: **Coup de grâce**). Tails on a failure is a critical failure.

**In Debt:** after a Wager you can't take another by choice. The debt comes due on a forced flip: the GM calls it on any later roll; in solo play, your next failure. That flip clears it. Debt carries over between fights.

<!-- column -->

### The round

| | |
|---|---|
| 1 Begin | Take your action dice: **PC 2** (never fewer than 1) · monster 1 · squad 1 · leader 2 · big monster per its stat line |
| 2 Set | The GM sets each monster's die on its block, secretly (solo: roll it). Then PCs set theirs. |
| 3 Acts 1–6 | Count up. In each act **monsters act first**, then PCs in any order. A short move before each die |
| 4 Retreat | Monsters check morale, then PCs may retreat |
| 5 End | Bleeding, timers; Footing above max drops back |

### PC action block

| Act | Option A | Option B |
|---|---|---|
| **1** | **Aid / Prepare:** ready it; this round, +1 step on an ally's roll, or (1 Footing) your other die's | **Draw:** draw or stow two items, or grab one nearby |
| **2** | **Dash:** an extra short move, or **Reposition** | **Hasty Action:** any non-attack action, disadvantage |
| **3** | **Light Strike:** disadvantage; not with a heavy weapon | **Recover:** <!-- slot:recover-gain -->d6<!-- /slot --> Footing (up to max); other die on Acts 1–3 only |
| **4** | **Standard Strike** | **Standard Action:** any action |
| **5** | **Heavy Strike:** advantage, costs 1 Footing; not light weapons, not off balance | **Set Up:** name a trigger. Ready all round: when it happens, take an Act 4 action **before** the trigger resolves |
| **6** | **Focused Action:** any action, advantage | **Withdraw:** ready it; retreat with advantage |

Each die takes A **or** B from its act, in any mix; both dice can share an act. **Each weapon attacks once per round.** Unused readied dice are lost at the end of the round.

### Disruption

A monster that takes any harm before it acts (a graze, even if Guard soaks it) loses its **Act 5–6 attack** this round.

### Positions

**Reposition** (a Dash) to take one:

| | |
|---|---|
| High ground | +1 edge on your attack and defense rolls |
| Back to the wall | Each squad reaches you with **one** member: no pile-on, no pack bonuses. Missiles aren't stopped |
| Flank | +1 edge on your next attack against one enemy this round |

High ground and the wall last until you're **knocked out of position**: prone, shoved, or an enemy moves around you. You can hold one and still flank. **Solo terrain**, at the fight's first Reposition, d6: **1–2** open ground (flank only) · **3–4** one feature · **5–6** both.

## Attack and defend

### Attack

Roll 2d6 + <!-- slot:attack-bonus -->your attack bonus<!-- /slot --> + level bonus − the target's **Armour** ± edges and snags. **Press:** spend Footing before you roll, +1 each.

| Result | Effect |
|---|---|
| **Coin critical** | **Coup de grâce:** the target is out: dead, fled or surrendered. Leaders and big monsters: double harm, d6 injury |
| **Critical** | **Double** weapon harm (no margin), and an injury: d6 on a Heavy Strike, else d3 |
| **Success** | Weapon harm **+1 per point over 7** |
| **Cost** | **Graze:** deal 1 harm, lose 1 Footing |
| **Failure** | Lose 1 Footing (not below 1) |
| **Critical failure** | **Fumble:** drop or break your weapon, fall prone, or hit the wrong target |

**Weapon harm:** improvised 1 (no injuries) · light 1 · standard 2 · heavy 3 (no Light Strikes).

**Guard** soaks first; the rest are Wounds. **Cut through:** a hit that drops a squad member carries leftover harm to one more of the **same** squad, once (its Guard soaks first).

### Your numbers

<!-- slot:aid-bonuses -->
Your bonuses, Armour and level bonus come from your game's connector.
<!-- /slot -->

### Defend

Roll 2d6 + <!-- slot:defense-bonus -->your defense bonus<!-- /slot --> + level bonus + your **Armour** (shield included) − the monster's **Threat** ± edges and snags.

**Step:** advantage against a **light** attack (Act 3), disadvantage against a **heavy** one (Acts 5–6); off balance, one lower.

| Result | Effect |
|---|---|
| **Critical** | Avoid it. If you **blocked**, **riposte**: deal your weapon's harm to it |
| **Success** | You avoid it |
| **Cost** | **Graze:** take 1 harm |
| **Failure** | Take the monster's harm. Heavy attack and you take a Wound: injury, d3 (d6 if it's larger than you) |
| **Critical failure** | Take its harm **+2**; d6 injury if you take a Wound |

### Monster harm

**Harm** (its stat line) **+1** heavy attack · **+1** per extra attacker · **+1** per 2 points your total was under 5 · **at most 4** from one attack.

**Pile-on:** a squad that attacks you makes **one** defense roll; each attacker after the first adds +1 harm and 1 snag (2 snags at most). Two squads in the same act are two rolls.

<!-- column -->

### Footing

<!-- slot:aid-footing -->
**Max Footing** comes from your game's connector, usually 3 at first level · +1 for a solo hero · surprised: start at 0
<!-- /slot -->

**Start** each fight at your max (anything above max lasts the first round). Joining a fight late: your starting Footing.

| | |
|---|---|
| Soak | Each point of harm takes 1 Footing first; only the rest are Wounds |
| Spend | **Press** +1 per point · **Heavy Strike** 1 · **Prepare** 1 |
| Lose | 1 on a graze you deal · 1 on a failed attack (not below 1) · some injuries |
| Regain | **Recover** <!-- slot:recover-gain -->d6<!-- /slot -->, other die on Acts 1–3 only · all of it after the fight |
| **At 0** | **Off balance:** harm goes straight to Wounds, defense one step lower, no Heavy Strikes |

### Wounds

<!-- slot:aid-wounds -->
Your **Wounds** score (how many you can take) comes from your game's connector, usually 2–4 at first level.
<!-- /slot -->

Tick a Wound each time you take one. All taken: you're **Down**. Healing clears a tick. Monsters count their Wounds the same way.

### Down: 2d6 + <!-- slot:death-bonus -->your death bonus<!-- /slot -->

| Result | Effect |
|---|---|
| **Critical** | **Second wind:** heal 1 Wound, stand up at 0 Footing |
| **Success** | Unconscious but stable |
| **Cost** | Dying: flip at dawn. Heads: wake, heal 1 Wound. Tails: dead |
| **Failure or worse** | Dead |

### Resist death (from an injury): 2d6 + <!-- slot:death-bonus -->your death bonus<!-- /slot -->

| Result | Effect |
|---|---|
| **Critical** | **Second wind:** get back a lost action die |
| **Success** | **Not today:** lose an action die until you rest |
| **Cost** | Not today, and 1 snag on death rolls until dawn |
| **Failure** | Down and dying |
| **Critical failure** | Dead |

**Death rolls** (Down and resist death) have **disadvantage** if you've already made one since dawn. A monster still standing may finish off a downed PC (its Act 6).

## Injuries and monsters

### Injuries

Roll when a **heavy attack** or a defense **critical failure** gives you a Wound, or on your natural **critical** (your weapon's column). **d3** for light and standard attacks; **d6** for Heavy Strikes, larger attackers and critical failures.

| d6 | Bludgeoning | Slashing | Piercing |
|---|---|---|---|
| **1** | Staggered: −2 Footing | **Bleeding** | Pricked: −1 Footing |
| **2** | Armour **ill-fitting** | A scar; resist death | Stuck: −2 Footing |
| **3** | Smashed face; resist death | Ear or eye lost; resist death | Eye lost; resist death |
| **4** | Resist death; out d6 rounds | Resist death; dies in d6 rounds unless healed | **Bleeding** |
| **5** | Blocking item smashed, arm broken; resist death | Limb lost, Footing 0; resist death | Drops what it holds; **pinned** |
| **6** | **Prone**, Footing 0, armour piece destroyed | A smaller foe beside it is hit too | Puncture; resist death; 2 harm to whoever's behind |

**Monsters:** Footing losses come off their Guard, and "resist death" takes them out.

### Conditions

| | |
|---|---|
| Off balance | At 0 Footing: harm goes to Wounds, defense one step lower, no Heavy Strikes |
| Prone | Footing 0 until you stand (your free move, or Recover); out of position |
| Held | Prone at 0 Footing; can't move until you spend an action breaking free |
| Pinned | Can't move until you spend an action breaking free |
| Bleeding | 1 harm at the end of each round, until anyone spends an action on it |
| Ill-fitting | Armour halved (round down) until refitted |
| In Debt | No Wager by choice until a forced flip |

### Monster tricks

| | |
|---|---|
| Gain Guard | +1 Guard (3 at most) |
| Flank | Groups and packs. Knocks you out of position; this round you defend against them with 1 snag, unless you get a wall back |
| Crowd | Small packs, big monsters. Knocks you out of position; +1 Guard |
| Roar | Your next defense against its side this round takes 1 snag |
| Shove | The PC <!-- slot:roll-str -->rolls STR<!-- /slot -->. **Failure:** lose 1 Footing, out of position (prone if at 0). **Cost:** lose 1 Footing |
| Slam | Big monsters. As Shove, but a failure knocks you **prone** |
| Harry | A feint: defend with advantage; a cost or failure costs 1 Footing, not harm |
| Held | A failed defense leaves you **held** as well |
| Finisher | Heavy attack on a prone or off-balance PC, or kills a downed one (captors carry them off). Else its Act 5 |

<!-- column -->

### Monster stat lines

| | |
|---|---|
| Threat | Snags on your defense |
| Armour | Snags on your attack |
| Guard | 0–3, a pool that soaks harm first. Monsters regain it through their own acts |
| Wounds | How many it can take before it's out |
| Harm | 1–3, what a failed defense costs you |
| Dice | 1, unless the stat line says more |
| Morale | 2d6 over it: they flee or surrender. *Never:* no check |

### Squads

Monsters of **one type** fight in squads of 2–3 that share **one die**. Everyone in the squad who can reach the target takes the action, with one defense roll (pile-on). **Several squads** each act on their own die, and each attack is its own defense roll.

### Leaders

**2 dice, +1 Guard, +1 Wounds.** **Command:** spend a die in any act to have any one squad act again on that number. Taken out before that act comes: the extra action is lost. While a leader stands, the group uses its morale.

### Big monsters

Larger than a human: extra action dice per its stat line, and its heavy hits cause **d6** injuries. **Worn down:** once it has taken half its Wounds, one die fewer (never below 1), unless its entry says otherwise.

### Swarms

Rats, bats, insects: **one monster** for the whole mass, Wounds 3 (a large swarm fills a room: Wounds 6, +1 die).

- Any weapon hit, riposte or critical deals **1 harm**. A **torch** is a standard weapon against it (2 + margin); area spells deal full harm.
- It's all over you: no positions, **1 snag** on your defense, its attacks cause no injuries. To cast while it's on you, first roll 2d6 + your death bonus; a failure loses the spell.
- It never checks morale: at half its Wounds (2 of 3, 3 of 6) it scatters, gone.

### Morale and retreat

**Monsters** check in the Retreat phase, 2d6 against morale: at their **first death**, at **half the group down** (a lone monster: half its Wounds), and when the **leader falls** (−2).

**PCs** may retreat: 2d6 + <!-- slot:retreat-bonus -->your defense bonus<!-- /slot -->, advantage with Withdraw. **Success:** you escape. **Cost:** you escape, but drop something or take a graze. **Failure:** caught. If every PC escapes, the fight is over, though the enemy may follow.

## Solo play and after the fight

### Solo play

1. **Commit first:** set your dice, then roll the enemies'.
2. Up to **3 enemies** get a die each; group more into squads, one type per squad.
3. **Smart** enemies roll 2d6 and use the one that fits; beasts and troops roll 1d6.
4. An act that's impossible or pointless when it comes up **steps down** to the nearest lower act (up, if nothing lower works).
5. **Solo hero:** +1 max Footing (not for a player running a party).
6. You roll the monsters' morale. Your next failure while In Debt forces the flip.
7. *Easy mode:* roll the enemies' dice before you set yours.

### <!-- slot:aid-abilities-title -->Spells and surprise<!-- /slot -->

<!-- slot:aid-abilities -->
| | |
|---|---|
| Spells | Casting is an action; **lost if you take a Wound earlier in the round**. Casting rolls and effects come from your game |
<!-- /slot -->

**Surprise:** d6 each side, 1–2 surprised. A surprised PC starts at 0 Footing. Surprised monsters: each PC gets one free action against them.

### Taken alive (optional)

Monsters marked **Takes captives** (bestiary) would rather take you than kill you.

- **Pulled blows:** when a captor puts you Down, a failed Down roll leaves you dying, not dead. A critical failure still kills.
- **Carried off:** a captor's finisher binds or drags a downed PC away instead of killing. Friends who win can get them back.
- **Surrender:** in the Retreat phase, if you face only people who take captives (beasts don't).
- **Captive:** taken, surrendered, or Down while captors stand: you wake as their prisoner, healed of 1 Wound. People stabilise the dying; beasts don't.
- **Escape:** each try is a check. **Success:** out. **Cost:** out, without your gear or with the alarm raised. **Failure:** the captor's **clock** ticks down 1; at 0 comes its **fate**, a scene to survive. The bestiary gives each captor's clock and fate.

### After the fight

The fight is over when every enemy is out, fled or surrendered, or every PC is Down, escaped or taken.

- **Defeated:** taken out, fled on a failed morale check, or surrendered. A monster that left on its own (running for help) wasn't beaten.
- **Lasting harm:** injuries, ill-fitting or destroyed armour, poison, a dying PC's dawn flip, death-roll snags until dawn, and your debt.
- **Loot:** weapons, shields and armour from their stat lines; armour off an enemy is ill-fitting until refitted. Prisoners can be questioned, ransomed or released.
- **Experience, treasure and healing** come from your game.

<!-- column -->

### Example: one round against two squads

<!-- slot:example-round -->
**Brakka** is a level 1 B/X fighter on her own: STR 14, DEX 11, CON 13, a sword (2 harm), chain and shield (Armour 3), Footing 4, 4 Wounds. Two **orcs** and two **goblins** rush her: two squads, one die each. Orcs: Threat 1, Armour 2, Guard 0, Wounds 1, Harm 1, morale 8. Goblins: Threat 0, Armour 2, Guard 1, Wounds 1, Harm 1, morale 7.

**Set.** Brakka commits first: one die on **2** (Dash, to Reposition), one on **4** (Standard Strike). Then she rolls the squads' dice: orcs **5**, an Overhead Smash; goblins **4**, a Spear.

**Act 2.** She Repositions. It's the fight's first, so she rolls for terrain: a 2, open ground. She **flanks** the orcs: +1 edge on her next attack against them.

**Act 4.** Monsters act first. Both goblins thrust their spears: one defense roll, with pile-on. She blocks at 2d6 + 2 (STR) + 3 (Armour) − 0 (Threat) − 1 (pile-on) = **2d6 + 4**. She rolls 2 and 1, a 7: blocked.

Then her Strike goes at the orcs, to stop the Smash: 2d6 + 2 (STR) − 2 (Armour) + 1 (flank) = **2d6 + 1**. She rolls 3 and 2, a 6: a graze, 1 harm, and she'd lose 1 Footing. She **takes the Wager**: heads, a success. That's **2 harm**: the first orc (Guard 0, Wounds 1) falls, and **1 cuts through** to the second, who falls too. Brakka is now **In Debt**.

**Act 5.** No orcs are left to Smash. (Had one survived, the harm to its squad would have **disrupted** it.)

**Retreat.** Their side's first death: the goblins check morale. They roll 9, over their 7, and **flee**.

**End.** One round: two orcs down, two goblins gone, and Brakka still has all 4 Footing. Her next failure, even next fight, forces a flip.
<!-- /slot -->

*Close Quarters © 2026 Markus Broecker, CC BY-SA 4.0.*
