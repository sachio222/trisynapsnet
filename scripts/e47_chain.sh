#!/bin/bash
# E47 chain (docs/e47_protocol.md). Phase "first": gains, backgrounds, evaluation seed 300 in the four
# conditions. Phase "rest": seeds 301 to 309. results/logs/e47_stop ends the rest (stop rule S1).
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
L=results/logs
run() { $PY -I scripts/e47_run.py run --cond $1 --split $2 --first-seed $3 --seeds $4 >> $L/e47_$1_$2.log 2>&1 || echo "FAILED $1 $2 $3" >> $L/e47_failed.txt; }
if [ "$1" = "first" ]; then
  $PY -I scripts/e47_run.py gains --u 0.07 > $L/e47_gains_u0.07.log 2>&1 &
  $PY -I scripts/e47_run.py gains --u 0.19 > $L/e47_gains_u0.19.log 2>&1 &
  wait
  (run u0.07_T0.59 background 0 5; run u0.07_T0.59 evaluation 300 1) &
  (run u0.19_T0.59 background 0 5; run u0.19_T0.59 evaluation 300 1) &
  (run u0.07_T0.68 evaluation 300 1; run u0.19_T0.68 evaluation 300 1) &
  wait
  echo "first done" >> $L/e47_marks.txt
else
  [ -f $L/e47_stop ] && exit 0
  run u0.07_T0.59 evaluation 301 9 &
  run u0.07_T0.68 evaluation 301 9 &
  (run u0.19_T0.59 evaluation 301 9; run u0.19_T0.68 evaluation 301 9) &
  wait
  echo "chain done" >> $L/e47_marks.txt
fi
