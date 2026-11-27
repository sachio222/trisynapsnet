#!/bin/bash
# E71: background then evaluation lists for each (condition, R) given, one after another.
cd "$(dirname "$0")/.."
PY=~/dev/.venvs/trisynapsnet-e10/bin/python
for pair in "$@"; do
  c=${pair%%:*}; r=${pair##*:}
  $PY -I scripts/e71_run.py --cond $c --r $r --split background --first-seed 0 --seeds 2 >> results/e71_log_${c}_R${r}.txt 2>&1
  $PY -I scripts/e71_run.py --cond $c --r $r --split evaluation --first-seed 500 --seeds 10 >> results/e71_log_${c}_R${r}.txt 2>&1
done
