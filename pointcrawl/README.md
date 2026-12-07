# Point-crawl Dungeons (v0.1)

Offline, table-driven solo dungeons for Close Quarters. You roll up each room as you walk into it, and you never know how many are left: every room mapped in an area makes it likelier to be that area's last. A **danger** die (1–6) climbs towards each area's end and the heart, and sets how likely a room is to hold monsters, traps and treasure. A **quest** gives you a patron, a goal and narrative stakes, some goals race a clock, and killing the heart's guardian (or running out of time) means **fleeing** against an escape clock. Monsters come from the [Close Quarters bestiary](../bestiary.md).

| File | What it is |
|---|---|
| [pointcrawl.md](pointcrawl.md) | **The rules**: every table, the sequence of play, an example of play and a tracking sheet. The source of truth |
| [pointcrawl.pdf](pointcrawl.pdf) | The same rules as a Letter PDF (printed from the Markdown with [`print_book.py`](../print_book.py)) |
| [player-aid.pdf](player-aid.pdf) | Four landscape Letter pages: sequence of play and exploring; layout tables, traps and searching; rooms and monsters; quest and flight |
| [player-aid.html](player-aid.html) | The player aid's source. Print it from Chrome as Letter, landscape, no margins (it uses the Source Sans 3 and Crimson Text fonts) |
| [simulator/pointcrawl_sim.py](simulator/pointcrawl_sim.py) | The simulator behind the numbers in the rules (Python 3, no dependencies) |
| [simulator/render_dungeons.py](simulator/render_dungeons.py) | Draws simulated dungeons as maps, with the danger in each room (needs `networkx` and `matplotlib`) |
| [examples/](examples/) | [Six small](examples/small_dungeons.png) and [four medium](examples/medium_dungeons.png) dungeons drawn by the renderer |

## The simulator

From the `simulator/` folder:

```sh
python3 pointcrawl_sim.py --dungeons 2000   # rooms, turns, torches, contents and quest-clock odds per size and shape
python3 pointcrawl_sim.py --danger 3000     # what rooms hold at each danger level
python3 pointcrawl_sim.py --careful 2000    # normal vs careful movement
python3 pointcrawl_sim.py --flight 1500     # how often you escape the heart before the escape clock runs out
python3 pointcrawl_sim.py --one 7           # list the rooms of one dungeon
python3 render_dungeons.py --out ../examples
```

The explorer heads for the nearest unexplored exit in the open area until it finds the heart, then walks out by the shortest known route. It doesn't fight: monsters, traps and treasure are counted, not played. Like the Close Quarters simulator, it plays the current rules only.

## Change the Markdown first

As with the combat rules, [pointcrawl.md](pointcrawl.md) is the source. When a rule changes, change it there, then the simulator, rerun the numbers, and then update the player aid and reprint the PDFs:

```sh
python3 ../print_book.py pointcrawl.md      # -> pointcrawl.pdf
```

GitHub draws the flowchart in **Exploring** from its Mermaid source. For the PDF, replace that block with its one-paragraph summary before printing.

## License

The rules and the player aid are © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](../LICENSE). The simulator and renderer are under the [MIT License](simulator/LICENSE).
