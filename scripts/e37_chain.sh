#!/bin/bash
# E37 chain (docs/e37_protocol.md): gains, then three lanes. A file results/logs/e37_stop ends the lanes (stop rule S1).
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
L=results/logs
$PY -I scripts/e37_run.py gains --u 0.07 > $L/e37_gains_u0.07.log 2>&1 &
$PY -I scripts/e37_run.py gains --u 0.19 > $L/e37_gains_u0.19.log 2>&1 &
wait
cond() {
  [ -f $L/e37_stop ] && return
  $PY -I scripts/e37_run.py run --cond $1 --split background --first-seed 0 --seeds 5 >> $L/e37_$1.log 2>&1 || echo "FAILED $1 background" >> $L/e37_failed.txt
  $PY -I scripts/e37_run.py run --cond $1 --split evaluation --first-seed 300 --seeds 1 >> $L/e37_$1.log 2>&1 || echo "FAILED $1 seed 300" >> $L/e37_failed.txt
  echo "$1 seed 300 done" >> $L/e37_marks.txt
  [ -f $L/e37_stop ] && return
  $PY -I scripts/e37_run.py run --cond $1 --split evaluation --first-seed 301 --seeds 9 >> $L/e37_$1.log 2>&1 || echo "FAILED $1 evaluation" >> $L/e37_failed.txt
  echo "$1 done" >> $L/e37_marks.txt
}
cond u0.07_T0.41 &
(cond u0.07_T0.29; cond u0.19_T0.29) &
cond u0.19_T0.41 &
wait
echo "chain done" >> $L/e37_marks.txt
