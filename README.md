# Close Quarters

A fast, player-facing combat system for BX-style fantasy games, built around stances, positioning and quick fights.

- **No initiative roll.** You set your two action dice on a six-act block each round; the act you pick is your timing.
- **d20 roll-under** with a success-at-a-cost band, and edges and snags worth ±1 each.
- **Footing** is your balance: it soaks harm before you lose Wounds, and you spend it to Press attacks and make Heavy Strikes.
- **The Wager:** flip a coin after any roll to push your luck one step up or down, then stay In Debt until a failure forces the next flip.
- **Monsters never roll.** Each has a six-act action block that a GM picks from or a solo player rolls for.
- Fights last about **3–5 rounds**, checked with a simulator.

## Contents

| File | What it is |
|---|---|
| [rules.md](rules.md) | The combat rules (draft v0.4) |
| [bestiary.md](bestiary.md) | How to convert BX monsters, plus 12 ready-made monsters with action blocks |
| [four-against-darkness.md](four-against-darkness.md) | Connector: use Close Quarters combat in *Four Against Darkness* (draft) |
| [play-aid/](play-aid/) | A two-sided, foldable play aid (US Letter, landscape): [PDF](play-aid/close-quarters-play-aid.pdf) and [HTML source](play-aid/play-aid.html) |
| [simulator/](simulator/) | The Python simulator used to balance the rules |

## The simulator

Python 3, no dependencies. From the `simulator/` folder:

```sh
python3 close_quarters_sim.py --v04b --overflow --log --enemy ogres --count 1 --party fighter --fights 1   # one narrated fight
python3 close_quarters_sim.py --v04b --overflow --bestiary 1000   # win rates for every monster at levels 1, 4, 7
python3 close_quarters_sim.py --v04b --overflow --budget 400      # largest group a solo fighter beats 80% of the time
```

`--v04b --overflow` selects the current rules; the other switches are earlier experiments, kept for comparison.

## License

The rules, bestiary and play aid are © 2026 Markus Broecker and licensed under [Creative Commons Attribution-ShareAlike 4.0](LICENSE) (CC BY-SA 4.0).

The simulator code is licensed under the [MIT License](simulator/LICENSE).
