# Close Quarters

A fast, player-facing combat system for old-school fantasy games, built around stances, positioning and quick fights. The core rules work with any game through a **connector**: so far B/X D&D, *Four Against Darkness*, *Kal-Arath* and *Shadowdark RPG*.

- **No initiative roll.** You set your two action dice on a six-act block each round; the act you pick is your timing.
- **2d6 + a bonus**, read against 7: a bell curve with a success-at-a-cost band (a total of 6), criticals on doubles, and edges and snags worth ±1 each.
- **Footing** is your balance: it soaks harm before you lose Wounds, and you spend it to Press attacks and make Heavy Strikes.
- **The Wager:** flip a coin after any roll to push your luck one step up or down, then stay In Debt until a failure forces the next flip.
- **Monsters never roll.** Each has a six-act action block that a GM picks from or a solo player rolls for.
- Fights last about **3–5 rounds**, checked with a simulator.

## Contents

**Start with the play aid.** It holds every rule on four pages; the rulebook walks through it.

| File | What it is |
|---|---|
| [play-aid/play-aid.md](play-aid/play-aid.md) | **The rules** (v0.63): the four-page play aid, in Markdown, independent of any one game |
| [rules.md](rules.md) | The rulebook: a six-page walkthrough of the play aid, with examples |
| [build/](build/) | **Ready-to-play books** for each game: a play aid, a rulebook and a bestiary, as Markdown and as print-ready PDFs. B/X ([play aid](build/play-aid-bx.pdf), [rules](build/close-quarters-bx.pdf), [bestiary](build/bestiary-bx.pdf)), Four Against Darkness ([play aid](build/play-aid-four-against-darkness.pdf), [rules](build/close-quarters-four-against-darkness.pdf), [bestiary](build/bestiary-four-against-darkness.pdf)), Kal-Arath ([play aid](build/play-aid-kal-arath.pdf), [rules](build/close-quarters-kal-arath.pdf), [bestiary](build/bestiary-kal-arath.pdf)), Shadowdark ([play aid](build/play-aid-shadowdark.pdf), [rules](build/close-quarters-shadowdark.pdf), [bestiary](build/bestiary-shadowdark.pdf)). Generated; don't edit |
| [connectors/](connectors/README.md) | How to use Close Quarters with a particular game, and how to write a new connector: [B/X](connectors/bx.md) (the reference), [Four Against Darkness](connectors/four-against-darkness.md), [Kal-Arath](connectors/kal-arath.md) and [Shadowdark](connectors/shadowdark.md) (drafts; Shadowdark not yet simulated) |
| [bestiary.md](bestiary.md) | How to build an action block, plus 36 ready-made monsters (written for BX; each connector says how to use them in its game) |
| [pointcrawl/](pointcrawl/README.md) | **Point-crawl Dungeons**: solo tables that build a dungeon one room at a time, populated from the bestiary. A five-page [player aid](pointcrawl/player-aid.pdf) and a five-page [walkthrough](pointcrawl/pointcrawl.pdf) |
| [BUILD.md](BUILD.md) | How the play aid, the rulebook and a connector combine into a game's books, and how to keep the simulator in step when a rule changes |
| [simulation-notes.md](simulation-notes.md) | Design notes and every simulated result: core rules, bestiary, each connector |
| [open-questions.md](open-questions.md) | What's still undecided |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each version |
| [simulator/](simulator/) | The Python simulator used to balance the rules and the connectors |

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

The simulator plays the current rules (v0.63, as the play aid states them) only; `--help` lists the options. Earlier versions, including the d20 core, are in the git history.

## Point-crawl Dungeons

[Point-crawl Dungeons](pointcrawl/README.md) gives Close Quarters somewhere to fight: a table-driven solo dungeon generator. You set only the dungeon's size; rooms appear one at a time as you explore, each new room makes its area likelier to end, and a danger die climbs towards the heart. Its [player aid](pointcrawl/player-aid.md) holds the rules, and it has its own [simulator](pointcrawl/simulator/pointcrawl_sim.py) (Python 3, no dependencies).

## License

The rules, connectors, bestiary, play aid and Point-crawl Dungeons are © 2026 Markus Broecker and licensed under [Creative Commons Attribution-ShareAlike 4.0](LICENSE) (CC BY-SA 4.0).

The simulator code (including Point-crawl Dungeons' simulator and renderer) is licensed under the [MIT License](simulator/LICENSE).
