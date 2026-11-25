#!/bin/bash
# E36 quick looks at the potentiation size, three processes at once.
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
$PY -I scripts/e36_L.py --u 0.07 --lpp 3 --lrec 3 > results/logs/e36_L_u0.07_pp3_rec3.log 2>&1 &
$PY -I scripts/e36_L.py --u 0.07 --lpp 3 --lrec 1.78 > results/logs/e36_L_u0.07_pp3_rec1.78.log 2>&1 &
$PY -I scripts/e36_L.py --u 0.19 --lpp 5 --lrec 5 > results/logs/e36_L_u0.19_pp5_rec5.log 2>&1 &
wait
