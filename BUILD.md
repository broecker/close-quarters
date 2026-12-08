# Building Close Quarters

This file explains how the pieces fit together: how the play aid, the rulebook, the bestiary and a connector become a stand-alone rulebook, bestiary and play aid for a game, how to add a connector, and how to keep the simulator in step when a rule changes.

## Where the truth lives

| Piece | What it's the source of |
|---|---|
| [`play-aid/play-aid.md`](play-aid/play-aid.md) | **The rules.** Every mechanic and number, on four printed pages, in the words players read at the table. |
| [`rules.md`](rules.md) | **The walkthrough**: the play aid explained, page by page, with examples. It adds no rules of its own. |
| [`bestiary.md`](bestiary.md) | **The monsters**: how to build an action block, and 36 ready-made monsters, written for BX. |
| [`connectors/*.md`](connectors/README.md) | **One game's numbers and procedures**: how its characters and monsters become Close Quarters numbers, which dice it keeps, how healing works. |
| [`simulation-notes.md`](simulation-notes.md) | **The results**: design notes and every simulated table, for the core rules, the bestiary and each connector. |
| [`open-questions.md`](open-questions.md) | **What's still undecided**, from the rules, the bestiary and the connectors. |
| [`simulator/close_quarters_sim.py`](simulator/close_quarters_sim.py) | **The evidence**: an implementation of the play aid that checks the numbers quoted in the documents. It follows the play aid, never the other way round. |
| [`pointcrawl/player-aid.md`](pointcrawl/player-aid.md) | **Point-crawl Dungeons' rules**, on five printed pages; [`pointcrawl.md`](pointcrawl/pointcrawl.md) walks through them, and [its simulator](pointcrawl/simulator/pointcrawl_sim.py) plays them. |
| [`build/`](build/) | **Generated** books, four per connector (`close-quarters-<game>.md`, `bestiary-<game>.md`, `play-aid-<game>.md` and its laid-out `play-aid-<game>.html`), and with `--pdf` a PDF of each. Never edit these by hand. |
| [`aid.py`](aid.py) | Lays out a play aid's Markdown as landscape Letter pages, measures every column, and prints it. |
| [`print_book.py`](print_book.py) | Prints a built rulebook or bestiary to a Letter PDF with page numbers. |

The rule of thumb: **change the play aid first, then the walkthrough, then the simulator, then rerun the numbers, then rebuild.**

---

## Building

```sh
python3 build.py                        # every connector -> build/; and Point-crawl Dungeons' player aid -> pointcrawl/player-aid.html
python3 build.py --pdf                  # the same, and print everything to PDF (needs Chrome or Chromium, and the Python package markdown)
python3 build.py kal-arath              # just one game
python3 build.py pointcrawl             # just Point-crawl Dungeons
python3 build.py --check                # exit with an error if anything generated is out of date
python3 build.py --tactics --pdf bx     # also a GM bestiary with the Tactics lines (build/bestiary-bx-tactics.pdf, not committed)
```

Python 3, no dependencies. For each connector the script reports:
- **fills that match no slot**: usually a typo in a slot name;
- **slots that kept the core text**: fine where the core wording already suits the game, a gap otherwise.

With `--pdf`, it also measures every column of every play aid in headless Chrome and warns when one is too long for its page (`WARNING: page 2 right column is 35px too long`). Fix those by moving a panel or cutting words, not by shrinking the type.

**Page budgets.** The combat play aid is four pages, the dungeon aid five; each game's rulebook should stay at about six pages, and the dungeon walkthrough at five. If a change pushes a book over, cut words.

---

## The play aid's Markdown

A play aid is ordinary Markdown that reads well on GitHub, with a few conventions that [`aid.py`](aid.py) turns into a layout:

- `# Title` once, at the top: printed in every page's corner (with the page number).
- `## Page title` starts a printed page.
- `<!-- column -->` starts the page's right-hand column. A page without one prints as one full-width column, for wide tables.
- `### Panel` starts a panel: a heading, then paragraphs, lists and pipe tables, with **bold** and *italics*. A panel never breaks across columns.
- A table whose header cells are all empty (`| | |`) prints without a header row: use it for two-column key–value tables.
- Text before the first `##` is a note for readers of the source, and isn't printed (wrap it in a `core-only` slot).

---

## How the merge works

### Slots in the play aid, `rules.md` and `bestiary.md`

Any text a game might need to change is wrapped in a slot marker, an HTML comment that's invisible when the Markdown is rendered:

```markdown
**2d6 + <!-- slot:attack-bonus -->your attack bonus<!-- /slot -->** + level bonus − the target's **Armour** …
```

Read on GitHub, the core files show the default text. In a built book, the slot holds the connector's text instead.

- A slot can be a few words inside a sentence, or whole paragraphs. Slots can contain other slots.
- `<!-- slot:core-only -->…<!-- /slot -->` is **always left out** of built books. Use it for text that only makes sense in the stand-alone core ("your connector says…").
- `<!-- slot:only-bx -->…<!-- /slot -->` is **kept only in that connector's books** (here, BX's). The bestiary uses it for the BX source line of each monster.
- Slots named `example-…` hold worked examples with BX numbers. A connector fills each one with the same example in its own game's numbers, or says `- **examples:** keep` to use the core's (BX does). A slot it does neither for is **left out** of its book.
- `<!-- slot:tactics -->…<!-- /slot -->` wraps a monster's *Tactics* line in the bestiary. It's left out of the books, so players don't get the monsters' playbook; `python3 build.py --tactics` also writes a GM copy, `build/bestiary-<game>-tactics.md` (and its PDF with `--pdf`), with every Tactics line in. The GM copies aren't committed. Give every new monster a Tactics line in this slot.
- A block slot can set the heading level of what fills it: `<!-- slot:which-dice level=2 -->`. Without it, a filling section sits one level below the heading it's under.
- In the play aid, a fill's references to a rules section (`(§1)`) are dropped, since the aid has no sections.

**Slots in `play-aid/play-aid.md`:**

| Slot | What the connector puts there |
|---|---|
| `aid-game` | The aid's title, printed in every page's corner ("Close Quarters for B/X") |
| `attack-bonus`, `defense-bonus`, `death-bonus`, `retreat-bonus` | The bonuses, as they read in "2d6 + …". Shared with the rulebook, so they're written once |
| `aid-bonuses` | How stats become bonuses, Armour values and level bonuses (a table is fine) |
| `aid-footing`, `aid-wounds` | Max Footing by level and its adjustments; how many Wounds a character has |
| `recover-gain` | How much Footing a Recover gives back ("d6"; Kal-Arath: "d6 + AGI (at least 1)"). Shared with the rulebook |
| `aid-abilities-title`, `aid-abilities` | The heading and a two-column table (`\| \| \|` header) for spells and class abilities |
| `roll-str` | What "rolls STR" becomes, in the Shove trick (shared with the bestiary) |
| `example-round` | The example of play: one round against two squads, in the game's own numbers |

**Slots in `rules.md`:**

| Slot | Where | What the connector puts there |
|---|---|---|
| `title`, `intro` | opening | The book's title; what it's for, and what to keep from the game |
| `which-dice` | after the intro | Which rolls use Close Quarters dice and which stay with the game |
| `characters`, `monsters` | §1 | Where each number comes from (the aid prints the numbers themselves) |
| `attack-bonus`, `defense-bonus`, `death-bonus`, `retreat-bonus` | §4, §5, §7 | As on the play aid |
| `recover-gain` | §3, §5 | As on the play aid |
| `casting`, `abilities` | §8 | Casting rolls; spells and class abilities |
| `the-encounter`, `experience-and-treasure`, `between-fights` | §9 | How fights start, what a fight is worth, and healing between fights |
| `example-attack`, `example-defense` | §4 | Worked examples in the game's own numbers (a fill starts with `> *Example:*`) |

**Slots in `bestiary.md`:**

| Slot | Where | What the connector puts there |
|---|---|---|
| `bestiary-title` | title | The bestiary's title |
| `using-the-bestiary` | after the stat lines | How the monsters fit the game: scaling for a party, stat names, morale |
| `roll-str`, `roll-dex`, `roll-con` | action blocks | What "rolls STR / DEX / CON" becomes in the game |
| `how-tough-is-it` | before the monsters | Encounter budgets for the game's own PCs |

The build fills all three files from the same connector, and links between them point to the same game's books: in `bestiary-kal-arath.md`, a link to the rules goes to `close-quarters-kal-arath.md`, and one to the play aid to `play-aid-kal-arath.md`. Fills in the play aid are Markdown like everything else; a fill can run over several lines, with the lines after the first indented by two spaces.

### What a connector provides

A connector is an ordinary, readable Markdown document. The build uses two kinds of content from it:

**Sections.** A `##` section whose heading matches a slot name fills that slot, heading and all, up to the next `---` line. These headings are standard:

| Section heading | Fills |
|---|---|
| `## Which dice?` | `which-dice` |
| `## Characters` | `characters` |
| `## Monsters` | `monsters` |
| `## Abilities` | `abilities` |
| `## The encounter` | `the-encounter` |
| `## Experience and treasure` | `experience-and-treasure` |
| `## Between fights` | `between-fights` |
| `## Using the bestiary` | `using-the-bestiary` (bestiary) |
| `## How tough is it?` | `how-tough-is-it` (bestiary) |

Any other section (a summary of how the game's own combat works) stays in the connector only. Simulation results and open questions don't go in the connector at all: they go in [`simulation-notes.md`](simulation-notes.md) and [`open-questions.md`](open-questions.md), one section per game.

**Fills.** A `## Fills` section, near the end, lists short texts for the in-sentence slots, one per line:

```markdown
## Fills

- **title:** Close Quarters for Kal-Arath
- **attack-bonus:** **STR** − 1 (melee) or **AGI** − 1 (missiles)
- **retreat-bonus:** AGI − 1
```

Write each fill so that it reads correctly in the core's sentence: build the book and read the result. A fill of `—` removes the slot's text. Relative links in fills and sections are rewritten so they still work from `build/`.

**One number, one place.** Anywhere in a connector's sections or fills, `{{name}}` stands for the fill called `name`. Use it whenever the same number or table would otherwise appear twice, in the Characters section, a rulebook fill and a play aid fill, say. The connectors keep these shared fills in a list headed **Numbers used in several places**; they needn't match any slot. A fix there reaches the rulebook, the bestiary and the play aid at once, and the build stops with an error if a `{{name}}` has no fill.

```markdown
- **armour-values:** light 1, medium 2, heavy 3
- **max-footing:** is 3 at levels 1–3, 4 at 4–6 and 5 at 7–9, plus your armour value ({{armour-values}})
```

---

## Adding a connector

1. Read [`connectors/README.md`](connectors/README.md) for how to design the conversion.
2. Copy an existing connector (Kal-Arath is the shortest complete one) to `connectors/<game>.md`.
3. Write the standard sections and the Fills. Every slot in the table above that the core wording doesn't already fit needs a fill.
4. `python3 build.py --pdf <game>`, and read `build/close-quarters-<game>.md` and the printed play aid from top to bottom. Look for sentences that don't read, doubled phrases, stray mentions of other games, and play aid columns that run too long.
5. Add the game to the simulator (below), and give it a section in `simulation-notes.md` (and `open-questions.md`, if it has any). For the bestiary sections, add the game's PCs to `host_pcs` and run `--bestiary` and `--budget` with `--bestiary-host`.
6. List it in `connectors/README.md` and the main `README.md`.

---

## When a rule changes

### 1. Change the play aid, then the walkthrough

Edit [`play-aid/play-aid.md`](play-aid/play-aid.md) first: it's where the rule lives. Then fix whatever [`rules.md`](rules.md) says about it (and a connector, if the rule touches its numbers). If the change touches wording a game might need to replace, put it in a slot. Rebuild with `--pdf` to check that the aid still fits its four pages.

### 2. Find the code

The simulator only knows the current rules: every number in it is the one the documents use, at the 2d6 scale.

| On the play aid | Where it lives in `close_quarters_sim.py` |
|---|---|
| **Rolls:** the 2d6 ladder, steps, edges and snags, costs | `Fight.roll`, `Fight.check` |
| **Rolls:** the Wager and In Debt | `Fight.coin` (and the calls to it after each roll) |
| **The round**, disruption | `Fight.play_round`, `Fight.enemy_dice`, `Fight.mark_hit`, `Fight.enemy_act` |
| **PC action block**, positions | `Fight.pc_act`, `Fight.pc_strike`, `Fight.reposition`, `Fight.use_aid`, `Fight.cast` |
| (not on the aid: how the PC chooses, in smart, simple and random play) | `Fight.plan_pc`, `Fight.option_plan`, `Fight.plan_random`, `Fight.choose_target` |
| **Attack**: weapon harm, margin, Guard, Cut through | `Fight.pc_strike`, `Fight.weapon_harm`, `Fight.hurt_unit` |
| **Defend** (block or dodge, riposte), **Monster harm**, pile-on, the cap of 4 | `Fight.defend`, `Fight.blocks`, `Fight.forced_check`, `Fight.harm_pc` |
| **Footing**: maximum, start, spending, off balance | `PC.setup`, `Fight.lose_f` |
| **Wounds**, **Down**, **Resist death**, **Injuries** | `Fight.run` (starting Wounds), `Fight.hurt_pc`, `Fight.go_down`, `Fight.resist_death`, `Fight.pc_injury`, `Fight.enemy_injury` |
| **Monster stat lines**, **Squads**, **Leaders**, **Big monsters**, **Swarms** | `Group`, `Unit`, `Fight.__init__` (starting Wounds), `Fight.hurt_unit` |
| **Monster tricks** and action blocks | `Fight.wolf_act`, `orc_act`, `captain_act`, `ogre_act`, `warden_act` (guard captain, with `arrive_reinforcements`); everything else through `Fight.gen_act` and the `MONSTERS` table |
| **Morale and retreat**, surprise | `Fight.morale`, `Fight.pc_retreat`, `Fight.surprise` |
| **Solo play**: commit first, smart enemies' 2d6 | `Fight.enemy_dice` |
| BX characters: ability bonuses, level bonuses | `WEAPONS`, `BUILDS`, `make_pc`, `Fight.nb`, `Fight.level_bonus` |
| Four Against Darkness | `FAD_*`, `fad_party`, `fad_convert`, `fad_native` (plain 4AD) |
| Kal-Arath | `KAL_*`, `kal_party`, `kal_convert`, `kal_native` (plain Kal-Arath) |
| The bestiary in each game: PCs, encounters, the party boss rule | `host_pcs`, `host_fight`, `HOST_ENCOUNTERS`, `HOST_LEVELS`, `LONE_MONSTERS` |

### 3. Try the change

Add a command-line switch for the new rule (`ap.add_argument("--my-rule", …)` in `main()`) so you can run the study with and without it:

```sh
cd simulator
python3 close_quarters_sim.py --levels 2000 --fighter-only              # as it is
python3 close_quarters_sim.py --levels 2000 --fighter-only --my-rule    # with the change
```

Use enough fights that the difference isn't noise: at 2,000 fights a cell, win rates move by a point or two from seed to seed. The studies the documents quote are `--levels`, `--bestiary` and `--budget` (with `--bestiary-host bx`, `fad` or `kal`), `--fad` and `--kal`.

### 4. Adopt it

When the change is decided, make it the simulator's only behaviour: remove the switch and the code for the old rule, so the simulator keeps describing the current rules and nothing else (git keeps the history). Then re-run the studies and rebuild:

```sh
python3 ../build.py                   # rebuild the books
```

Update every number the change moved: [`simulation-notes.md`](simulation-notes.md), the budget tables in `bestiary.md`, the connectors and Point-crawl Dungeons' player aid, and the play aid itself (or a connector's play aid fills) if it quotes the rule. Commit the Markdown, the simulator and `build/` together.

Point-crawl Dungeons works the same way: change [`pointcrawl/player-aid.md`](pointcrawl/player-aid.md), then [`pointcrawl.md`](pointcrawl/pointcrawl.md), then [its simulator](pointcrawl/simulator/pointcrawl_sim.py), and rebuild with `python3 build.py --pdf pointcrawl`.

### What the simulator doesn't cover

Spells beyond Sleep and Magic Missile, magic items, shields' special uses, corridors and marching order, most monster specials, escapes and fates under the taken-alive rule, and characters above level 1 in the 4AD and Kal-Arath studies. A rule in these areas can still change, but its notes should say it isn't simulated.

---

*Close Quarters © 2026 Markus Broecker, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).*
