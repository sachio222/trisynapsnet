#!/bin/bash
# E38 chain (docs/e38_protocol.md): seed 300 in every condition, then seeds 301 to 309.
# A file results/logs/e38_stop_u<u> ends the remaining seeds at that overlap (stop rule S1).
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
L=results/logs
first() {
  $PY -I scripts/e38_run.py --cond $1 --first-seed 300 --seeds 1 >> $L/e38_$1.log 2>&1 || echo "FAILED $1 seed 300" >> $L/e38_failed.txt
  echo "$1 seed 300 done" >> $L/e38_marks.txt
}
rest() {
  [ -f $L/e38_stop_${1%%_*} ] && return
  $PY -I scripts/e38_run.py --cond $1 --first-seed 301 --seeds 9 >> $L/e38_$1.log 2>&1 || echo "FAILED $1 evaluation" >> $L/e38_failed.txt
  echo "$1 done" >> $L/e38_marks.txt
}
if [ "$1" = "first" ]; then
  first u0.07_T0.59 &
  first u0.07_T0.68 &
  (first u0.19_T0.59; first u0.19_T0.68) &
  wait
  echo "first done" >> $L/e38_marks.txt
else
  rest u0.07_T0.59 &
  rest u0.07_T0.68 &
  (rest u0.19_T0.59; rest u0.19_T0.68) &
  wait
  echo "chain done" >> $L/e38_marks.txt
fi
