#!/bin/zsh
# E18 step 2: one list on one seed (docs/e18_protocol.md). Background seed 0
# (lists 0 to 7) for the familiarity criterion; evaluation seed 300 list 0.
# Three processes at most.
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
L="results/logs"
mkdir -p $L
"$PY" scripts/e18_run.py fam --d 0.13 --split background --seeds 0 --out results/e18_fam_background_d0.13_probe.json > $L/e18_probe_bg_d0.13.log 2>&1 &
"$PY" scripts/e18_run.py fam --d 0.21 --split background --seeds 0 --out results/e18_fam_background_d0.21_probe.json > $L/e18_probe_bg_d0.21.log 2>&1 &
( "$PY" scripts/e18_run.py fam --d 0.13 --split evaluation --seeds 300 --lists 1 --out results/e18_fam_evaluation_d0.13_probe.json && \
  "$PY" scripts/e18_run.py fam --d 0.21 --split evaluation --seeds 300 --lists 1 --out results/e18_fam_evaluation_d0.21_probe.json ) > $L/e18_probe_eval.log 2>&1 &
wait
"$PY" scripts/e18_run.py score --tag probe > $L/e18_probe_score.log 2>&1
