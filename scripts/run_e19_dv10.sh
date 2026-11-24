#!/bin/zsh
# E19, addition during the probe: dV 10.4 mV evaluation lists only, started
# as slots free up so that at most 3 model processes run at once; then the
# dV 6.4 mV score once its four files exist.
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
L="results/logs"
running() { pgrep -f "e19_run.py fam" | wc -l | tr -d ' ' }
for d in 0.13 0.21; do
  while [ "$(running)" -ge 3 ]; do sleep 20; done
  "$PY" scripts/e19_run.py fam --dv 10.4 --d $d --split evaluation --seeds 300 --lists 1 \
    --out results/e19_fam_evaluation_dv10.4_d${d}_probe.json > $L/e19_probe_eval_dv10.4_d${d}.log 2>&1 &
  sleep 5
done
wait
while [ "$(running)" -ge 1 ]; do sleep 20; done
"$PY" scripts/e19_run.py score --tag probe --dv 6.4 > $L/e19_probe_score.log 2>&1
