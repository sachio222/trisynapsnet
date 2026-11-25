#!/bin/bash
# E36 quick looks: plateau-sized potentiation at recurrent synapses only, and at both at x2.
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
$PY -I scripts/e36_L.py --u 0.07 --lpp 1.567 --lrec 3 > results/logs/e36_L_u0.07_pp1.567_rec3.log 2>&1 &
$PY -I scripts/e36_L.py --u 0.07 --lpp 2 --lrec 3 > results/logs/e36_L_u0.07_pp2_rec3.log 2>&1 &
$PY -I scripts/e36_L.py --u 0.19 --lpp 3 --lrec 3 > results/logs/e36_L_u0.19_pp3_rec3.log 2>&1 &
wait
