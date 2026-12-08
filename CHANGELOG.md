# Changelog

What changed in each version of Close Quarters and Point-crawl Dungeons. Section numbers in older entries refer to the rules as they were then.

## v0.63

**The play aids are the rules.** Everything a player needs is now on the play aids, and the rulebooks walk through them.

- **The combat play aid** is now the source of the rules: [`play-aid/play-aid.md`](play-aid/play-aid.md), Markdown that `build.py` fills with each game's numbers and lays out as **four** landscape Letter pages (it was two). It now holds every rule, including attack and defense results, squads, leaders, big monsters, swarms, the monster tricks, taken alive and after the fight, and an **example of play**: one round against two squads, in each game's own numbers.
- **The rulebook** ([rules.md](rules.md)) is a **walkthrough** of the play aid, section by section: each game's book went from 15 pages to 6. It adds no rules of its own. The Set Up, attack and defense examples stay, and the five-round example of play gave way to the aid's one round.
- **The connectors** say where each number comes from in short lists; the tables are printed on the play aid. The 4AD action-block templates moved to the 4AD bestiary.
- **The bestiary's toolbox** points to the play aid's Monster tricks instead of repeating them.
- **Point-crawl Dungeons** moves to v0.63 with the rest. Its player aid is now Markdown too ([`pointcrawl/player-aid.md`](pointcrawl/player-aid.md)), five pages, with every table in full (the old aid had only half the room names and none of the room features); it no longer says connections are trapped on doubles. [pointcrawl.md](pointcrawl/pointcrawl.md) is a five-page walkthrough (it was 17), with the example of play and the tracking sheet.
- **The build** lays out and measures play aids with the new [`aid.py`](aid.py) and warns when a column runs too long; `build.py pointcrawl` builds the dungeon aid.
- **The simulator** drops `--no-weary`, the last switch for an old rule.
- **Ripostes only on a block.** A critical defense ripostes only if you blocked (STR), not if you dodged (DEX). 4AD characters always count as blocking. Kal-Arath heroes dodge with AGI − 1 or block with **STR − 2** (at STR − 1 the connector got 15–20 points easier than plain Kal-Arath). BX, 4AD and Kal-Arath results don't change beyond noise.
- **Recover is +d6 Footing** (up to your maximum), and that round your other die can only go on Acts 1–3; it used to take the whole round and refill Footing completely. Against the old rule, a BX fighter loses 0–4 points (most at level 7, where a d6 rarely refills 5–6 Footing), the bestiary 0.4 on average, and 4AD nothing; Kal-Arath heroes, whose armour gives them 6–7 Footing, recover **d6 + AGI** (at least 1), which keeps them within a point of the old Recover except at level 5 (−2.6); a plain d6 cost them 4.7 points on average against the bestiary. Budgets in the bestiary, the connectors and Point-crawl Dungeons are re-run.
- **Prepare** (Act 1, with Aid): ready the die and pay 1 Footing, and your other die's roll that round moves one step up. It gives solo heroes a use for Act 1: a Standard Strike with advantage on Act 4, ahead of a monster's Act 5. Free, it made Heavy Strike nearly pointless (+7 points for Kal-Arath heroes); at 1 Footing it's a timing choice that pays against big monsters (owlbear +4 to +11) and changes little else.
- **A step past advantage becomes 1 edge** (nothing goes below disadvantage), so Aid and Prepare are never wasted, even on a Heavy Strike, for parties and solo heroes alike. No simulated result moves.
- Otherwise **no rule changed**. Where the old rules and the bestiary worded something differently (what a monster's Flank does when you get a wall back), the play aid follows the simulator.

## Point-crawl Dungeons v0.1

The first version: offline solo tables that build a dungeon one room at a time, with danger, traps, factions, a quest and a flight out, populated from the bestiary.

## v0.62
- **Set Up** is ready from the start of the round and strikes **before** its trigger resolves (old rules, §2), with an example.
- **The PC action block:** each die takes A or B from its act, in any mix (old rules, §2).
- **Squads** (old rules, §8): one type per squad, several squads each attack on their own die, Cut through carries to one more member of the same squad, and a wall doesn't stop missiles.
- **Big monsters wear down:** one action die fewer once they've taken half their Wounds (old rules, §8).
- **The bestiary** has nine new monsters (zombie, mummy, fishman, cultist and cult priest, giant python, troll, gargoyle, ochre jelly) and a **Bosses** section: phases, signature moves, body parts, and a young dragon, a hydra and a vampire.
- **Kal-Arath** drops the optional level modifier, and there's a draft **Shadowdark** connector.

## v0.61
- **After the fight** (old rules, §11) says what a fight leaves behind, and that experience and treasure come from your game.
- **Taken alive** (old rules, §10) is an optional rule for monsters that take prisoners instead of killing.
- **The bestiary's Tactics lines** are left out of the printed books; `build.py --tactics` makes a GM copy with them.
- **Wounds count up:** your Wounds score is how many you can take, and you tick them off as you take them (old rules, §5). Nothing changes in play; the old "lose a Wound" is now "take a Wound".
- **No limit on edges and snags:** the ±3 cap is gone (old rules, §1). It changed fewer than 2% of rolls.
- **Monster footwork is gone:** monsters reposition only through their action blocks, with the new **Flank** and **Crowd** tricks (old rules, §2). Big monsters Roar and Crowd in Act 1.
- **Recover** only restores Footing: binding a wound mid-fight is gone, and any action (yours or an ally's) stops Bleeding.
- **Action dice:** a PC always keeps at least 1, whatever injuries and poison take (old rules, §2).
- **The bestiary's "or" options** are now listed separately in their act: rolled on a d6, or picked by the situation (in reach or at range).
- **Swarms** (old rules, §8): rats, bats and insects as one monster that weapons barely hurt and that scatters at half its Wounds. Three of them in the bestiary.
- **Big monsters are tougher.** In the B/X conversion, a monster larger than a human has 3 × HD − 1 Wounds, and one more action die if it makes three or more attacks a round. The black bear, grizzly bear, giant scorpion and owlbear get 3 dice, and the owlbear Threat 4: a solo level 1 fighter now beats it about one time in four. Lone monsters against a 4AD party get Wounds × (characters − 1) and at most 4 dice.

## v0.6
- **A 2d6 core.** The d20 roll-under is gone. Every roll is now **2d6 + a bonus**, read against 7 (old rules, §1), so results bunch up in the middle and each edge or snag counts for more. Armour, Threat and most edges and snags are about half their old size.
- **Connectors.** These core rules no longer assume BX. A connector turns a game's characters and monsters into Close Quarters numbers, and each game gets its own rulebook, bestiary and play aid: B/X, Four Against Darkness and Kal-Arath so far.
- **Mobs, squads and Cut through** are all in §8, and **casting rolls** come from your game (old rules, §9).
- **The bestiary** has 21 monsters, and the design notes and open questions moved out of the rules into their own documents.

Everything else works as in v0.4: Footing soaking harm, Wounds, monsters winning ties, disruption, extra dice for big monsters, the locked Wager and Cut through.
