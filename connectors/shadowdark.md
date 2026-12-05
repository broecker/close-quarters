# Close Quarters × Shadowdark (connector, draft)

This connector lets you play *Shadowdark RPG* with Close Quarters combat. Keep everything else from Shadowdark: character creation, ancestries, talents, gear, spells, the torch timer, light and darkness, and its adventure procedures. Whenever a fight starts, use the [Close Quarters core rules](../rules.md) with the conversions below. See the [connector guide](README.md) for how connectors work in general.

Shadowdark is a close cousin of B/X: the same four classes, the same ability modifiers and similar hit dice. Most of this connector follows the [B/X connector](bx.md); what changes is ascending AC, monster levels, the spellcasting check, talents instead of a level bonus, and dying. You need your own copy of Shadowdark for its monsters, spells and tables. To get one stand-alone Shadowdark rulebook, run `python3 build.py shadowdark` (see [BUILD.md](../BUILD.md)); the result is [build/close-quarters-shadowdark.md](../build/close-quarters-shadowdark.md).

---

## Which dice?

In a fight, **every attack, defense and death roll is 2d6 + a bonus**, read against 7, as in the core rules. Shadowdark's d20 attack rolls, damage dice and hit points aren't used: harm and Wounds replace them. The d20 stays for everything outside those rolls: initiative isn't needed (action dice replace it), but reactions, checks called for by monsters and spells, morale and treasure keep Shadowdark's own dice.

**Checks inside a fight.** When a monster or spell calls for a Shadowdark check against a DC, roll 2d6 + the stat's bonus, read against 7, with snags for the DC: **DC 9: none · DC 12: 1 snag · DC 15: 2 snags · DC 18: 3 snags.** That keeps Shadowdark's odds within a few points.

---

## Characters

| Number | Shadowdark |
|---|---|
| **Attack bonus** | Your **STR** modifier for melee, your **DEX** modifier for ranged attacks. |
| **Defense bonus** | Your **DEX** modifier to dodge, or your **STR** modifier to block or parry, whichever is better for the situation. (Your DEX already counts here, so it doesn't go into your Armour.) |
| **Death bonus** | Your **CON** modifier. |
| **Other checks** | The modifier of the stat that fits. |
| **Armour** | Worn armour: {{armour-values}}. In AC terms: (the armour's AC − 10) ÷ 2, rounded up, without your DEX. |
| **Weapon** | Dagger, club, sling: **light** (1 harm). Longsword, mace, spear, bows: **standard** (2). Greataxe, greatsword and other two-handed weapons: **heavy** (3). |

**Bonus = your Shadowdark stat modifier**, (score − 10) ÷ 2, rounded down:

{{ability-table}}

**Level bonus:** none. Shadowdark characters grow through **talents**, not a to-hit table: a talent or item that adds to attack rolls adds the same to your Close Quarters attack roll (on top of edges and snags), and one that adds a weapon die to damage (a backstab, say) doubles that hit's harm. Talents that add +1 to damage don't change harm.

**Maximum Footing:**

{{footing-table}}

Then {{footing-mods}} (plus the core +1 for a solo hero).

**Starting Footing:** your maximum, {{start-mods}} (the extra point lasts only for the first round).

**Wounds** (how many you can take):

{{wounds-table}}

Then {{wounds-mods}}.

**Luck tokens** work as in Shadowdark, with two uses:
- **Reroll** any 2d6 roll. Reroll first, then decide whether to take the Wager on the new result; a result the coin has already moved can't be rerolled. When the debt comes due on a failure, you may reroll before the forced flip, and flip only if it's still a failure.
- **Clear the debt:** spend a luck token at any time to stop being In Debt (core rules, §1), without flipping. You can take the Wager by choice again.

> *Example:* a level 1 fighter with STR 14, DEX 12 and CON 13, a longsword, chainmail and a shield becomes **attack bonus +2, defense bonus +2 (STR to block), death bonus +1, Armour 3, Footing 3 (start 4), Wounds 4, standard weapon (2 harm)**. A level 1 wizard with INT 16 and no armour becomes **every bonus from its stat, Armour 0, Footing 4, Wounds 2**, and casts at +3.

---

## Abilities

- **Thief, backstab:** {{backstab}}.
- **Spells:** casting is an action on any act, and **if you take a Wound earlier in the round, the spell is lost**, as in the core rules. {{casting}}.
- **Spell effects** stay as Shadowdark writes them. Damage dice become harm the way weapons' do: a spell that deals d4 or d6 per target is 1 harm, d8 or d10 is 2, and d12 or more, or several dice, is 3. A spell that hits several targets hits each of them.

---

## Monsters

Shadowdark stat blocks give a level (LV), AC, HP, attacks with damage, stat modifiers and an alignment. Monsters range from LV 0–3 (weak: d4 or d6 attacks, one or two of them) to LV 10 and up (mighty and unique: d12 or several dice per attack, four or five attacks, legendary or magical powers).

| Shadowdark stat | Becomes | Conversion |
|---|---|---|
| **LV** | **Threat**: snags on a PC's defense roll | **Threat = LV ÷ 2, rounded up** (LV 0 is Threat 0). LV 1–2 is Threat 1, 3–4 is 2, 5–6 is 3, 7–8 is 4. |
| **LV** | **Wounds** | **2 × LV − 1** (minimum 1), or **3 × LV − 1** for a monster larger than a human. Leaders get +1. Ignore the HP number. |
| **AC** | **Armour**: snags on a PC's attack roll | **Armour = (AC − 10) ÷ 2, rounded up.** AC 10 = 0, AC 11–12 = 1, AC 13–14 = 2, AC 15–16 = 3, AC 17–18 = 4. |
| **Damage** | **Harm** + damage type | Take the biggest attack: **d4 or d6 is Harm 1, d8 or d10 is Harm 2, d12 or several dice is Harm 3.** Add **+1** if it makes several attacks a round **or** is larger than a human (only once, and Harm 3 at most). Tag it bludgeoning, slashing or piercing for injuries. |
| — | **Guard** (0–3): a pool that soaks harm before Wounds | Reckless brutes 0 · trained fighters and skittish creatures 1 · agile, flying or incorporeal creatures 2 · masters 3. Leaders get +1, to a maximum of 3. |
| **Attacks, size** | **Action dice** | **1.** A monster larger than a human gets **1 per 3 LV**, rounded up, **+1 if it makes three or more attacks a round**, and its heavy attacks cause d6 injuries. **At least 2 dice from LV 7, and at least 3 from LV 10.** |
| **Morale** | Morale | Shadowdark's own: at half its number (or half its Wounds, alone), the group makes a DC 15 WIS check, using the leader's modifier, and flees on a failure. Rolled in the Retreat phase. Monsters Shadowdark makes immune to morale never check. |
| **INT, alignment** | Smart or not | **Smart** enemies (INT modifier +0 or better, or anything that plans) roll 2d6 for their act in solo play and pick the one that fits best. Beasts and mindless monsters roll 1d6. |
| **Specials** | As written | Poison, paralysis, breath weapons and the like work as Shadowdark describes; a check they call for becomes a Close Quarters roll with snags for the DC (above). Where a special acts "on its turn", use its Act 6. |

**Leaders:** 2 action dice, +1 Guard, +1 to their Wounds score and the **Command** ability (core rules, §8).

> *Example:* a LV 1 bandit (AC 13, a d6 weapon) becomes **Threat 1, Armour 2, Guard 1, Wounds 1, Harm 1** (slashing). A LV 4 brute larger than a human (AC 13, two d6 claws) becomes **Threat 2, Armour 2, Guard 0, Wounds 11, Harm 2** (d6, +1 for several attacks or its size), **2 action dice**, larger.

For action blocks, use the closest monster in the [bestiary](../bestiary.md), or one of the templates in the [Four Against Darkness connector](four-against-darkness.md#action-blocks).

---

## The encounter

1. **No initiative roll:** action dice replace it.
2. **Surprise:** use Shadowdark's own surprise rule; surprised creatures are unaware (core rules, §9).
3. **Light:** a torch is a light weapon in a fight (1 harm) and a standard one against a swarm (core rules, §8). Darkness is a snag on every roll that needs sight.
4. **Down:** when you've taken all your Wounds, use the Close Quarters Down roll (core rules, §6). If you prefer Shadowdark's **death timer**, use it instead: you're dying for d4 + your CON modifier rounds (at least 1); at the start of each of your turns roll 2d6, and on a double 6 you rise, healed of 1 Wound; an ally at close range stabilizes you with an INT roll with 2 snags (DC 15).

---

## Experience and treasure

Keep Shadowdark's experience and treasure rules unchanged: a fight earns what the same fight would earn in plain Shadowdark, and loot comes from its own tables. Count every defeated monster (§11), including those that fled on a failed morale check or surrendered.

---

## Between fights

Footing refills after every fight. Wounds carry over. Shadowdark's rest restores Wounds the way it restores hit points, and healing magic heals 1 Wound for every 2 hit points it would restore (round up).

---

## Using the bestiary

The monsters in the [bestiary](../bestiary.md) work in Shadowdark as written: their stat lines are already Close Quarters numbers, at about the same strength as Shadowdark monsters of their level.

- **Rolls:** where a monster makes the PC roll STR, DEX or CON, roll 2d6 + that stat's modifier.
- **Morale:** use the morale score with the core rule (2d6 over it, they flee), or Shadowdark's DC 15 WIS check if you prefer.
- **Sleep and charm magic** means Shadowdark's spells that put minds to sleep or bend them; undead shrug it off.

*Not simulated yet:* this connector uses the B/X connector's character numbers, which were checked against B/X fights, but there's no plain-Shadowdark baseline in the simulator.

---

## Fills

The [build](../BUILD.md) puts these into the core rules' slots to make the Shadowdark rulebook.

- **title:** Close Quarters for Shadowdark
- **intro:** These rules replace combat in *Shadowdark RPG*. Keep everything else from Shadowdark (character creation, talents, gear, spells, light and its adventure procedures) and fight with these rules. You need your own copy of Shadowdark for its monsters, spells and tables.
- **base-bonus:** Your bonus is your Shadowdark stat modifier (§0)
- **armour-threat:** **Armour** comes from what you wear ({{armour-values}}), and a monster's **Armour** is (its AC − 10) ÷ 2 and its **Threat** half its level, both rounded up (§0).
- **level-bonus:** **Level bonus.** Shadowdark has none: talents and items that add to your attack rolls add the same here, on top of edges and snags.
- **attack-bonus:** your **STR** modifier for melee or your **DEX** modifier for ranged attacks
- **defense-bonus:** your **DEX** modifier to dodge, or your **STR** modifier to block or parry
- **max-footing:** comes from your level (§0); {{footing-mods}}
- **starting-footing:** , {{start-mods}}
- **wounds:** You can take 2 or 3, by class (§0); {{wounds-mods}}.
- **death-bonus:** **CON** modifier
- **retreat-bonus:** your DEX modifier
- **casting:** the **spellcasting check** becomes a Close Quarters roll: 2d6 + your INT modifier (wizards) or WIS modifier (priests), with 1 snag for a tier 2 or 3 spell and 2 for tier 4 or 5. A failure loses the spell until you rest, as in Shadowdark; a double 1 is Shadowdark's natural 1 (a wizard's mishap, a priest's penance) and a double 6 its natural 20. Holding a focus spell is the same roll each round
- **bestiary-title:** Close Quarters for Shadowdark — Bestiary
- **examples:** keep
- **example-bonus:** > *Example:* Wren (STR 14, a +2 modifier) attacks an orc (Armour 2) from higher ground. She has 1 edge and 2 snags, a net of −1, so she rolls 2d6 + 1. If she takes a talent that adds +1 to her melee attacks, it becomes 2d6 + 2.

**Numbers used in several places** (the build puts them in wherever `{{name}}` appears above):

- **armour-values:** leather 1, chainmail 2, plate 3, a shield +1
- **ability-table:** | Score | 3 | 4–5 | 6–7 | 8–9 | 10–11 | 12–13 | 14–15 | 16–17 | 18 |
  |---|---|---|---|---|---|---|---|---|---|
  | **Bonus** | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 |
- **footing-table:** | Level | 1–3 | 4–6 | 7–9 | 10 |
  |---|---|---|---|---|
  | **Max Footing** | 3 | 4 | 5 | 6 |
- **footing-mods:** +1 in leather or no armour, −1 in plate
- **start-mods:** −1 if your DEX modifier is −1 or worse, +1 if it's +1 or better
- **wounds-table:** | Class | Fighter | Priest | Thief | Wizard |
  |---|---|---|---|---|
  | **Wounds** | 3 | 3 | 2 | 2 |
- **wounds-mods:** +1 for a CON modifier of +1 or better, −1 for −1 or worse (minimum 1), and +1 at levels 4, 7 and 10
- **backstab:** against an enemy you're flanking, or one that's unaware of you, deal **double harm**

**For the play aid:**

- **aid-game:** Shadowdark play aid
- **aid-bonuses:** **Armour:** {{armour-values}}. **Monsters:** Armour (AC − 10) ÷ 2, Threat LV ÷ 2, both rounded up.

  {{ability-table}}

  **Level bonus:** none; talents that add to attack rolls add here. **Checks:** DC 9 none · DC 12 1 snag · DC 15 2 · DC 18 3.
- **aid-footing:** {{footing-table}}

  +1 solo · {{footing-mods}} · **start:** {{start-mods}} · surprised 0
- **aid-wounds:** {{wounds-table}}

  {{wounds-mods}}
- **aid-abilities-title:** Class abilities, spells & luck
- **aid-abilities:** | Thief | **Backstab:** {{backstab}} |
  | Spells | {{casting}}. Lost if you take a Wound earlier in the round |
  | Luck token | Reroll any 2d6 roll (before the Wager), **or** clear your debt without flipping |

---

*Shadowdark RPG is a game by Kelsey Dionne, published by The Arcane Library. This connector is unofficial and contains no text or tables from it.*

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
