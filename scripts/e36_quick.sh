#!/bin/bash
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
mkdir -p results/logs
lane() { for j in "$@"; do $PY -I scripts/e36_quick.py $j > "results/logs/e36_quick_$(echo $j | tr ' ' '_' | tr -d '-').log" 2>&1 || echo "FAILED $j" >> results/logs/e36_failed.txt; done; }
lane "--variant mr0.2 --cond u0.07_T0.41" "--variant base --cond u0.07_T0.41" &
lane "--variant mr0.2 --cond u0.19_T0.41" "--variant base --cond u0.19_T0.41" &
lane "--variant mr0.2 --cond u0.07_T0.29" "--variant mr0.2 --cond u0.19_T0.29" &
wait
