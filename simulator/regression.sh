#!/bin/sh
# Close Quarters regression suite: the numbers the rules documents quote, at a smaller sample size.
# Usage: sh regression.sh > after.txt ; diff baseline.txt after.txt
# Fixed seeds, so the same rules always give the same output.
set -e
cd "$(dirname "$0")"
SIM="python3 close_quarters_sim.py --v04b --overflow"
echo "== BX: level matrix (smart solo fighter)"
$SIM --levels 2000 --fighter-only --seed 1 | tail -4
echo "== BX: bestiary"
$SIM --bestiary 1000 --seed 2 | tail -13
echo "== Four Against Darkness, level 1"
$SIM --fad 2000 --seed 3 | tail -10
echo "== Kal-Arath, max HP"
$SIM --kal 2000 --seed 4 --kal-hp max | tail -6
