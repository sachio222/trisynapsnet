#!/bin/sh
# E52: background lists then unseen evaluation lists, two conditions side by side, then scoring.
cd "$(dirname "$0")/.." || exit 1
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
for c in u0.07_T0.68 u0.19_T0.68; do
  ( "$PY" -I scripts/e52_run.py --cond "$c" --split background --first-seed 0 --seeds 2 &&
    "$PY" -I scripts/e52_run.py --cond "$c" --split evaluation --first-seed 400 --seeds 10 ) >> "results/e52_log_$c.txt" 2>&1 &
done
wait
"$PY" -I scripts/e52_score.py
