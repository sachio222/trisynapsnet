#!/bin/bash
# E35 probe chain: at most 3 processes at once (docs/e35_protocol.md).
cd "$(dirname "$0")/.."
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
L=results/logs
lane() { for job in "$@"; do $PY -I scripts/e35_probe.py $job > "$L/e35_$(echo $job | tr ' ' '_' | tr -d '-').log" 2>&1 || echo "FAILED $job" >> $L/e35_failed.txt; done; }
lane "run --variant base --cond u0.07_T0.29" "run --variant base --cond u0.07_T0.41" "gains --variant mr0.4 --u 0.07" "run --variant mr0.4 --cond u0.07_T0.29" "run --variant mr0.4 --cond u0.07_T0.41" "gains --variant mr0.2 --u 0.19" "run --variant mr0.2 --cond u0.19_T0.29" "run --variant mr0.2 --cond u0.19_T0.41" &
lane "run --variant base --cond u0.19_T0.29" "run --variant base --cond u0.19_T0.41" "gains --variant mr0.4 --u 0.19" "run --variant mr0.4 --cond u0.19_T0.29" "run --variant mr0.4 --cond u0.19_T0.41" "gains --variant mr0.2 --u 0.07" "run --variant mr0.2 --cond u0.07_T0.29" "run --variant mr0.2 --cond u0.07_T0.41" &
lane "gains --variant dg4 --u 0.07" "run --variant dg4 --cond u0.07_T0.29" "run --variant dg4 --cond u0.07_T0.41" "gains --variant dg4 --u 0.19" "run --variant dg4 --cond u0.19_T0.29" "run --variant dg4 --cond u0.19_T0.41" &
wait
echo done > $L/e35_chain_done.txt
