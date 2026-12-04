# Close Quarters × Kal-Arath (connector, draft)

This connector lets you play *Kal-Arath* with Close Quarters combat. Keep everything else from Kal-Arath: character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and the bestiary. Whenever a fight starts, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

You need your own copy of Kal-Arath for its stat blocks and tables. This document only says how to turn them into Close Quarters numbers. To get one stand-alone Kal-Arath rulebook, run `python3 build.py kal-arath` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-kal-arath.md](../build/close-quarters-kal-arath.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is a Close Quarters d20 roll-under** against a target number (TN). You never roll Kal-Arath's 2d6 to hit or dodge, and you never roll damage dice. Kal-Arath's 2d6 stays for everything outside those rolls: checks out of combat, the oracle, encounter and travel tables, and morale.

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
| A stat (−1 to +3) | **TN = 10 + 2 × the stat.** A +2 stat is TN 14; a −1 stat is TN 8. |
| Melee attack: STR · missile attack: AGI · spells: INT | **Attack TN** from that stat. |
| Dodge: AGI | **Defense TN** = 10 + 2 × AGI. There's no blocking with STR. |
| TOU for death and endurance | **Death TN** = 10 + 2 × TOU. |
| Any other +1 or −1 on a 2d6 roll (a skill, the optional level modifier, outnumbered) | **±2 on the TN.** |
| Advantage / disadvantage | Advantage / disadvantage. |
| HP | **Wounds = half the character's HP, rounded up.** |
| Armour: light 1, medium 2, heavy 3 | **Adds to max Footing**, not to Armour: it soaks hits the way Kal-Arath armour does. Your Armour (for defense) is 0. |
| Shield | As in Kal-Arath: sacrifice it to turn one failed defense into a success. |
| Light weapon (d6, roll twice and take the worse) / normal weapon / heavy weapon (roll twice and take the better) / missile | **Light (1) / standard (2) / heavy (3)** harm. Missile weapons are standard. |

**Max Footing:** 3 at levels 1–3, 4 at 4–6, 5 at 7–9, **plus your armour value**, plus the core +1 for a solo hero. Start each fight at your maximum.

> *Example:* a level 1 warrior with STR +2, TOU +1, AGI +1, medium armour, a sword and 7 HP becomes **attack TN 14, defense TN 12, death TN 12, Armour 0, max Footing 3 + 2 + 1 (solo) = 6, Wounds 4, standard weapon (2 harm)**.

---

## Monsters

| Kal-Arath | Close Quarters |
|---|---|
| **HP: nd6** (or a fixed number: divide it by 3.5 and round to get n) | **Threat = n.** **Wounds = 3 × n − 1 + armour.** |
| **Armour** (0–3) | **Armour = 2 × armour**, and **Guard = armour**. |
| **Attack damage** | **Harm 1** for a light or normal attack (d6); **Harm 2** for a heavy attack (roll twice, take the better) or more than one damage die. |
| **Attacks per round** | **Action dice = attacks + 1**, and **+1** more if it has 4 or more HP dice. |
| **Morale** | Unchanged: 2d6 over it, they flee. Check when they lose their leader, half their number, or half a monster's HP to one hit. **N/A** means it never checks. |
| **Specials** (poison, grapple, pack tactics, swoop) | As written. A special that calls for an 8+ check becomes a d20 roll under 10 + 2 × the stat; one that gives you −2 on a roll gives 4 snags. |

**Action blocks:** use the block of the closest monster in the [bestiary](../bestiary.md) (wolf for pack hunters, skeleton for skeletons, ogre for big brutes), or the **Monster** template from the [Four Against Darkness connector](four-against-darkness.md#action-blocks) (the simulator uses that one).

> *Example:* an enemy with 3d6 HP, leather and shield (armour 2), a sword and two attacks a round becomes **Threat 3, Armour 4, Guard 2, Wounds 10, Harm 1, 3 action dice**. A beast with 4d6 HP, armour 1 and one bite becomes **Threat 4, Armour 2, Guard 1, Wounds 12, Harm 1, 3 action dice**.

---

## The encounter

1. **No initiative roll:** action dice replace it.
2. **Fight** with the Close Quarters round. Kal-Arath's backstab and ambush rules work as surprise: unaware enemies give each PC a free action.
3. **Down:** when your Wounds run out, use the Close Quarters Down roll against your death TN, or Kal-Arath's own Death and Wounding table if you prefer its injuries.

---

## Abilities

- **Skills** that add to a 2d6 roll add 2 per point to the TN.
- **Spells and pacts** keep their Kal-Arath effects; casting is an action, and its TN is 10 + 2 × INT. A spell's damage dice become harm the way weapons' do: one die is standard harm (2). *Not simulated.*
- **Fate point:** reroll any one d20, once per session.

---

## Between fights

Footing refills after every fight. Wounds carry over. Kal-Arath's recovery after a fight, and its healing, restore half as many Wounds as they would restore HP (rounded up).

---

## Simulation notes

The simulator compares each fight under plain Kal-Arath combat and under this connector, for one level 1 warrior (STR +2, TOU +1, AGI +1, medium armour, sword, no skills or fate points), with HP rolled (d6 + TOU) or taken at maximum ([`simulator/close_quarters_sim.py`](../simulator/close_quarters_sim.py), switches `--v04b --overflow --kal 2000`, with `--kal-hp max` or `roll`). The enemies are shaped like Kal-Arath stat lines. Win rate and average rounds, 2,000 fights per cell:

| Encounter | Kal-Arath, max HP | Connector, max HP | Kal-Arath, rolled HP | Connector, rolled HP |
|---|---|---|---|---|
| 3 beasts, d6 HP each | 66%, 3.0 | 64%, 2.0 | 52%, 2.6 | 56%, 1.8 |
| 2 thugs, 2d6 HP, armour 1 | 56%, 4.1 | 50%, 3.9 | 45%, 3.4 | 38%, 3.3 |
| 2 wolves, 2d6 HP, 2 attacks | 48%, 2.7 | 47%, 2.7 | 36%, 2.2 | 38%, 2.2 |
| Duelist, 3d6 HP, armour 2, 2 attacks | 38%, 4.0 | 54%, 4.6 | 29%, 3.1 | 43%, 4.0 |
| Big beast, 4d6 HP, armour 1 | 67%, 5.3 | 58%, 3.8 | 51%, 4.5 | 49%, 3.3 |
| Champion, 5d6 HP, armour 2, heavy, 2 attacks | 8%, 3.4 | 14%, 3.7 | 6%, 2.7 | 9%, 3.0 |

- **The connector keeps Kal-Arath's lethality.** Win rates stay within about 10 points of plain Kal-Arath, and the ordering of threats is the same: a level 1 hero alone is in real danger from almost anything.
- **Heavily armoured enemies are a little easier** under the connector (the duelist: 54% instead of 38%), because Guard soaks once while Kal-Arath armour soaks every hit.
- **Losses differ in kind:** in plain Kal-Arath every loss here is a trip to the Death and Wounding table (not modelled); under the connector about four in five losses are deaths, the rest Down and dying or stable.
- **Not simulated:** skills, fate points, spells, shields, the level modifier, criticals and fumbles in plain Kal-Arath, monster specials, Kal-Arath's morale triggers (the simulator uses the core ones), and characters above level 1.

These numbers come from a first pass: the connector's numbers were tuned against a plain-Kal-Arath baseline that leaves out skills and fate, which make real characters sturdier. If your table plays Kal-Arath "pulp" (max HP, a skill or two), compare with the max-HP columns.

---

## Open questions

- Should armour also count toward Armour (to be hit less), not just Footing? Kal-Arath armour never stops a hit, only shrinks it, so this connector says no.
- How should Kal-Arath's crit effects (a weapon's special on double 6) map: to natural criticals, or to coin criticals?
- Pacts and spells: which spells deal damage, and how much harm should they do?

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the Kal-Arath rulebook.

- **title:** Close Quarters for Kal-Arath
- **intro:** These rules replace combat in *Kal-Arath*. Keep everything else from Kal-Arath (character creation, skills, pacts and spells, travel, foraging, settlements, the oracle and its bestiary) and fight with these rules. You need your own copy of Kal-Arath for its stat blocks and tables.
- **base-tn:** Your base TN is 10 + 2 × the stat Kal-Arath would roll (§0)
- **armour-threat:** Your armour adds to Footing instead (§0), so your own **Armour** is 0. A monster's **Armour** is twice its Kal-Arath armour, and its **Threat** is its number of HP dice (§0).
- **level-bonus:** **Level bonus.** Kal-Arath has none, unless you use its optional level modifier: each level you're above or below an enemy is ±2 on your TNs against it. Every other +1 that Kal-Arath would add to a 2d6 roll (a skill, say) adds 2 to the TN. Neither counts toward the ±6 limit.
- **attack-tn:** 10 + 2 × **STR** (melee) or **AGI** (missiles)
- **defense-tn:** 10 + 2 × **AGI** (you dodge; there's no blocking)
- **max-footing:** is 3 at levels 1–3, 4 at 4–6 and 5 at 7–9, plus your armour value (light 1, medium 2, heavy 3)
- **starting-footing:** —
- **wounds:** You have half your Kal-Arath HP in Wounds, rounded up (§0).
- **death-tn:** **death TN** of 10 + 2 × TOU

---

*Kal-Arath is a game by Castle Grief. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
