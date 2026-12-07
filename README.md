# Close Quarters

A fast, player-facing combat system for old-school fantasy games, built around stances, positioning and quick fights. The core rules work with any game through a **connector**: so far B/X D&D, *Four Against Darkness*, *Kal-Arath* and *Shadowdark RPG*.

- **No initiative roll.** You set your two action dice on a six-act block each round; the act you pick is your timing.
- **2d6 + a bonus**, read against 7: a bell curve with a success-at-a-cost band (a total of 6), criticals on doubles, and edges and snags worth ±1 each.
- **Footing** is your balance: it soaks harm before you lose Wounds, and you spend it to Press attacks and make Heavy Strikes.
- **The Wager:** flip a coin after any roll to push your luck one step up or down, then stay In Debt until a failure forces the next flip.
- **Monsters never roll.** Each has a six-act action block that a GM picks from or a solo player rolls for.
- Fights last about **3–5 rounds**, checked with a simulator.

## Contents

| File | What it is |
|---|---|
| [rules.md](rules.md) | The core combat rules (draft v0.62, 2d6), independent of any one game |
| [build/](build/) | **Ready-to-play books** for each game, a rulebook, a bestiary and a play aid, as Markdown and as print-ready PDFs: B/X ([rules](build/close-quarters-bx.md), [PDF](build/close-quarters-bx.pdf); [bestiary](build/bestiary-bx.md), [PDF](build/bestiary-bx.pdf)), Four Against Darkness ([rules](build/close-quarters-four-against-darkness.md), [PDF](build/close-quarters-four-against-darkness.pdf); [bestiary](build/bestiary-four-against-darkness.md), [PDF](build/bestiary-four-against-darkness.pdf)), Kal-Arath ([rules](build/close-quarters-kal-arath.md), [PDF](build/close-quarters-kal-arath.pdf); [bestiary](build/bestiary-kal-arath.md), [PDF](build/bestiary-kal-arath.pdf)), Shadowdark ([rules](build/close-quarters-shadowdark.md), [PDF](build/close-quarters-shadowdark.pdf); [bestiary](build/bestiary-shadowdark.md), [PDF](build/bestiary-shadowdark.pdf)). Generated; don't edit |
| [BUILD.md](BUILD.md) | How the core and a connector combine into a rulebook, and how to keep the simulator in step when a rule changes |
| [connectors/](connectors/README.md) | How to use Close Quarters with a particular game, and how to write a new connector |
| [connectors/bx.md](connectors/bx.md) | B/X D&D and its descendants (the reference connector) |
| [connectors/four-against-darkness.md](connectors/four-against-darkness.md) | *Four Against Darkness* (draft) |
| [connectors/kal-arath.md](connectors/kal-arath.md) | *Kal-Arath* (draft) |
| [connectors/shadowdark.md](connectors/shadowdark.md) | *Shadowdark RPG* (draft, not yet simulated) |
| [bestiary.md](bestiary.md) | How to build an action block, plus 36 ready-made monsters (written for BX; each connector says how to use them in its game) |
| [simulation-notes.md](simulation-notes.md) | Design notes and every simulated result: core rules, bestiary, each connector |
| [open-questions.md](open-questions.md) | What's still undecided |
| [play-aid/](play-aid/play-aid.html) | The template for the two-sided, foldable play aid (US Letter, landscape). Each game's play aid is built from it: B/X ([PDF](build/play-aid-bx.pdf)), Four Against Darkness ([PDF](build/play-aid-four-against-darkness.pdf)), Kal-Arath ([PDF](build/play-aid-kal-arath.pdf)), Shadowdark ([PDF](build/play-aid-shadowdark.pdf)) |
| [simulator/](simulator/) | The Python simulator used to balance the rules and the connectors |
| [pointcrawl/](pointcrawl/README.md) | **Point-crawl Dungeons** (v0.1): offline solo tables that build a dungeon one room at a time, with danger, traps, factions, a quest and a flight out, populated from the bestiary. [Rules](pointcrawl/pointcrawl.md) ([PDF](pointcrawl/pointcrawl.pdf)), a four-page [player aid](pointcrawl/player-aid.pdf), and their own simulator |

## The simulator

Python 3, no dependencies. From the `simulator/` folder:

```sh
python3 close_quarters_sim.py --log --enemy ogres --count 1   # one narrated fight
python3 close_quarters_sim.py --levels 1000 --fighter-only    # a BX fighter at levels 1, 4, 7
python3 close_quarters_sim.py --bestiary 1000                 # win rates for every monster at levels 1, 4, 7
python3 close_quarters_sim.py --budget 400                    # largest group a solo fighter beats 80% of the time
python3 close_quarters_sim.py --fad 2000                      # Four Against Darkness connector vs plain 4AD
python3 close_quarters_sim.py --kal 2000                      # Kal-Arath connector vs plain Kal-Arath
```

The simulator plays the current rules (v0.61) only; `--help` lists the options. Earlier versions, including the d20 core, are in the git history.

## Point-crawl Dungeons

[Point-crawl Dungeons](pointcrawl/README.md) (v0.1) gives Close Quarters somewhere to fight: a table-driven solo dungeon generator. You set only the dungeon's size; rooms appear one at a time as you explore, each new room makes its area likelier to end, and a danger die climbs towards the heart. It has its own [simulator](pointcrawl/simulator/pointcrawl_sim.py) (Python 3, no dependencies).

## License

The rules, connectors, bestiary, play aid and Point-crawl Dungeons are © 2026 Markus Broecker and licensed under [Creative Commons Attribution-ShareAlike 4.0](LICENSE) (CC BY-SA 4.0).

The simulator code (including Point-crawl Dungeons' simulator and renderer) is licensed under the [MIT License](simulator/LICENSE).
