# Close Quarters × Shadowdark (connector, draft)

This connector lets you play *Shadowdark RPG* with Close Quarters combat. Keep everything else from Shadowdark: character creation, ancestries, talents, gear, spells, the torch timer, light and darkness, and its adventure procedures. Whenever a fight starts, use the [Close Quarters core rules](../rules.md) and [play aid](../play-aid/play-aid.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

Shadowdark is a close cousin of B/X: the same four classes, the same ability modifiers and similar hit dice. Most of this connector follows the [B/X connector](bx.md); what changes is ascending AC, monster levels, the spellcasting check, talents instead of a level bonus, and dying. You need your own copy of Shadowdark for its monsters, spells and tables. To get one stand-alone Shadowdark rulebook, run `python3 build.py shadowdark` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-shadowdark.md](../build/close-quarters-shadowdark.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is 2d6 + a bonus**, read against 7: harm and Wounds replace Shadowdark's attack rolls, damage dice and hit points, and action dice replace initiative. Reactions, morale and treasure keep Shadowdark's dice. **A check against a DC** in a fight is 2d6 + the stat's modifier with snags for the DC, **DC 9 none · DC 12 1 snag · DC 15 2 · DC 18 3**: within a few points of Shadowdark's odds.

---

## Characters

The play aid prints these numbers (page 2); here's where they come from.

- **Bonus = your Shadowdark stat modifier.** **Attack:** STR (melee) or DEX (ranged). **Defense:** DEX to dodge, or STR to block or parry; only a block can riposte. **Death:** CON. Any other check: the stat that fits.
- **Level bonus:** none. Talents and items that add to attack rolls add the same here; one that adds a weapon die of damage (a backstab) doubles that hit's harm.
- **Armour:** {{armour-values}}; in AC terms, (the armour's AC − 10) ÷ 2, rounded up, without your DEX.
- **Weapons:** **light** 1 harm (dagger, club, sling) · **standard** 2 (longsword, mace, spear, bows) · **heavy** 3 (two-handed weapons).
- **Max Footing:** 3 at levels 1–3, 4 at 4–6, 5 at 7–9, 6 at 10; {{footing-mods}}; +1 for a solo hero. **Start** at your max, {{start-mods}} (the extra point lasts the first round).
- **Wounds:** fighters and priests 3, thieves and wizards 2; {{wounds-mods}}.
- **Luck tokens:** {{luck}}.

---

## Abilities

- **Thief, backstab:** {{backstab}}.
- **Spells:** casting is an action on any act, and a Wound taken earlier in the round loses the spell. {{casting}}.
- **Spell damage** per target: d4 or d6 is 1 harm, d8 or d10 is 2, d12 or several dice is 3.

---

## Monsters

- **Threat** = LV ÷ 2, rounded up (LV 0: 0).
- **Armour** = (AC − 10) ÷ 2, rounded up.
- **Wounds** = 2 × LV − 1 (at least 1), or 3 × LV − 1 if it's larger than a human. Ignore its HP.
- **Harm** from its biggest attack: d4 or d6 **1**, d8 or d10 **2**, d12 or several dice **3**. **+1** if it attacks several times a round **or** is larger than a human (once, 3 at most). Note its damage type.
- **Guard:** reckless brutes 0 · trained fighters and skittish creatures 1 · agile, flying or incorporeal creatures 2 · masters 3.
- **Action dice:** 1. Larger than a human: 1 per 3 LV, rounded up, +1 for three or more attacks a round, and its heavy hits cause d6 injuries. At least 2 dice from LV 7, and 3 from LV 10.
- **Morale:** Shadowdark's: at half its number (or Wounds), a DC 15 WIS check; a failure flees. **Smart:** INT +0 or better. **Specials** work as written; "on its turn" is its Act 6.
- **Leaders:** 2 action dice, +1 Guard (3 at most), +1 Wounds, and Command.

> *Example:* a LV 1 bandit (AC 13, d6 weapon) becomes **Threat 1, Armour 2, Guard 1, Wounds 1, Harm 1**. A LV 4 brute larger than a human (AC 13, two d6 claws) becomes **Threat 2, Armour 2, Guard 0, Wounds 11, Harm 2, 2 dice**.

For action blocks, use the closest monster in the [bestiary](../bestiary.md), or a template from the [4AD connector](four-against-darkness.md#action-blocks).

---

## The encounter

1. **Surprise:** use Shadowdark's rule; surprised creatures are unaware.
2. **Light:** a torch is a light weapon (1 harm), and a standard one against a swarm. Darkness is a snag on every roll that needs sight.
3. **Down:** use the Close Quarters Down roll, or Shadowdark's **death timer**: d4 + your CON modifier rounds (at least 1), rolling 2d6 at the start of each; a double 6 brings you back with 1 Wound healed. An ally beside you stabilises you with an INT roll with 2 snags.

---

## Experience and treasure

Keep Shadowdark's rules, counting every defeated monster (§9), including those that fled or surrendered.

---

## Between fights

Footing refills after every fight; Wounds carry over. Rest restores Wounds as it restores hit points, and healing magic heals 1 Wound per 2 hit points (round up).

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) work in Shadowdark as written: their stat lines are already Close Quarters numbers, at about the same strength as Shadowdark monsters of their level.

- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll 2d6 + that stat's modifier.
- **Morale:** use the morale score with the core rule (2d6 over it, they flee), or Shadowdark's DC 15 WIS check if you prefer.
- **Sleep and charm magic** means Shadowdark's spells that put minds to sleep or bend them; undead shrug it off.

*Not simulated yet:* this connector uses the B/X connector's character numbers, which were checked against B/X fights, but there's no plain-Shadowdark baseline in the simulator.

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the Shadowdark rulebook and play aid.

- **title:** Close Quarters for Shadowdark
- **intro:** These rules replace combat in *Shadowdark RPG*. Keep everything else from Shadowdark (character creation, talents, gear, spells, light and its adventure procedures) and fight with these rules. You need your own copy of Shadowdark for its monsters, spells and tables.
- **attack-bonus:** your **STR** modifier (melee) or **DEX** modifier (ranged)
- **defense-bonus:** your **DEX** modifier to dodge, or **STR** modifier to block
- **death-bonus:** your **CON** modifier
- **retreat-bonus:** your DEX modifier
- **casting:** The **spellcasting check** is 2d6 + INT (wizards) or WIS (priests), with 1 snag for a tier 2–3 spell and 2 for tier 4–5. A failure loses the spell until you rest; a double 1 is Shadowdark's natural 1 (a mishap or a penance), a double 6 its natural 20. Holding focus is the same roll each round
- **bestiary-title:** Close Quarters for Shadowdark — Bestiary
- **examples:** keep
- **example-round:** **Brakka** is a level 1 Shadowdark fighter on her own: STR 14, DEX 11, CON 13, a longsword (2 harm), chainmail and shield (Armour 3), Footing 4, 4 Wounds. Two **orcs** and two **goblins** from the bestiary rush her: two squads, one die each. Orcs: Threat 1, Armour 2, Guard 0, Wounds 1, Harm 1, morale 8. Goblins: Threat 0, Armour 2, Guard 1, Wounds 1, Harm 1, morale 7.

  **Set.** Brakka commits first: one die on **2** (Dash, to Reposition), one on **4** (Standard Strike). Then she rolls the squads' dice: orcs **5**, an Overhead Smash; goblins **4**, a Spear.

  **Act 2.** She Repositions. It's the fight's first, so she rolls for terrain: a 2, open ground. She **flanks** the orcs: +1 edge on her next attack against them.

  **Act 4.** Monsters act first. Both goblins thrust their spears: one defense roll, with pile-on. She blocks at 2d6 + 2 (STR) + 3 (Armour) − 0 (Threat) − 1 (pile-on) = **2d6 + 4**. She rolls 2 and 1, a 7: blocked.

  Then her Strike goes at the orcs, to stop the Smash: 2d6 + 2 (STR) − 2 (Armour) + 1 (flank) = **2d6 + 1**. She rolls 3 and 2, a 6: a graze, 1 harm, and she'd lose 1 Footing. She **takes the Wager**: heads, a success. That's **2 harm**: the first orc (Guard 0, Wounds 1) falls, and **1 cuts through** to the second, who falls too. Brakka is now **In Debt**; a luck token could clear it.

  **Act 5.** No orcs are left to Smash. (Had one survived, the harm to its squad would have **disrupted** it.)

  **Retreat.** Their side's first death: the goblins check morale. They roll 9, over their 7, and **flee**.

  **End.** One round: two orcs down, two goblins gone, and Brakka still has all 4 Footing.

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **armour-values:** leather 1, chainmail 2, plate 3, a shield +1
- **footing-mods:** +1 in leather or no armour, −1 in plate
- **start-mods:** −1 if your DEX modifier is −1 or worse, +1 if it's +1 or better
- **wounds-mods:** +1 for a CON modifier of +1 or better, −1 for −1 or worse (at least 1), and +1 at levels 4, 7 and 10
- **backstab:** against an enemy you're flanking, or one that's unaware of you, deal **double harm**
- **luck:** reroll any 2d6 roll before you decide on the Wager (when the debt comes due on a failure, you may reroll before the forced flip), **or** spend one to clear your debt without flipping

**For the play aid:**

- **aid-game:** Close Quarters for Shadowdark
- **aid-bonuses:** | Score | 3 | 4–5 | 6–7 | 8–9 | 10–11 | 12–13 | 14–15 | 16–17 | 18 |
  |---|---|---|---|---|---|---|---|---|---|
  | **Modifier** | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 |

  **Armour:** {{armour-values}}. **Level bonus:** none; talents that add to attacks add here. **Checks:** DC 9 none · 12: 1 snag · 15: 2 · 18: 3.
- **aid-footing:** | Level | 1–3 | 4–6 | 7–9 | 10 |
  |---|---|---|---|---|
  | **Max Footing** | 3 | 4 | 5 | 6 |

  {{footing-mods}} · +1 solo hero · **start:** {{start-mods}} · surprised: 0
- **aid-wounds:** | Class | Fighter | Priest | Thief | Wizard |
  |---|---|---|---|---|
  | **Wounds** | 3 | 3 | 2 | 2 |

  {{wounds-mods}}.
- **aid-abilities-title:** Spells, luck and surprise
- **aid-abilities:** | | |
  |---|---|
  | Thief | **Backstab:** {{backstab}} |
  | Spells | 2d6 + INT or WIS; 1 snag for tier 2–3, 2 for tier 4–5. Failure: lost until you rest. **Lost if you take a Wound earlier in the round** |
  | Luck token | Reroll any 2d6 roll (before the Wager), or clear your debt without a flip |

---

*Shadowdark RPG is a game by Kelsey Dionne, published by The Arcane Library. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
