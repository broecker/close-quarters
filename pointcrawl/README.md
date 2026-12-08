# Point-crawl Dungeons (v0.63)

Offline, table-driven solo dungeons for Close Quarters. You roll up each room as you walk into it, and you never know how many are left: every room mapped in an area makes it likelier to be that area's last. A **danger** die (1–6) climbs towards each area's end and the heart, and sets how likely a room is to hold monsters, traps and treasure. A **quest** gives you a patron, a goal and narrative stakes, some goals race a clock, and killing the heart's guardian (or running out of time) means **fleeing** against an escape clock. Monsters come from the [Close Quarters bestiary](../bestiary.md).

| File | What it is |
|---|---|
| [player-aid.md](player-aid.md) | **The rules**: every table and procedure, on five landscape Letter pages: setup and exploring; layout, traps and time; rooms; features and monsters; quest and flight. The source of truth |
| [player-aid.pdf](player-aid.pdf) | The player aid, printed (generated, with [player-aid.html](player-aid.html), by `python3 ../build.py --pdf pointcrawl`) |
| [pointcrawl.md](pointcrawl.md) | **The walkthrough**: the player aid explained page by page, an example of play and a tracking sheet. [pointcrawl.pdf](pointcrawl.pdf) is the same, printed |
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

## Change the player aid first

As with the combat rules, [player-aid.md](player-aid.md) is the source. When a rule changes, change it there, then [pointcrawl.md](pointcrawl.md) if it explains the rule, then the simulator; rerun the numbers, and rebuild:

```sh
python3 ../build.py --pdf pointcrawl      # -> player-aid.html, player-aid.pdf and pointcrawl.pdf
```

The build warns if a column of the player aid runs too long for its page. See [BUILD.md](../BUILD.md#the-play-aids-markdown) for the player aid's Markdown conventions.

## License

The rules and the player aid are © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](../LICENSE). The simulator and renderer are under the [MIT License](simulator/LICENSE).
