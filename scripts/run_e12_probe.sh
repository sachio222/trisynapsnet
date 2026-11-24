#!/bin/zsh
# E12 event probe (docs/e12_protocol.md, addition of 2026-11-24, second):
# the hippocampus at one event end on two background lists (seed 0; R1
# thresholds) and two evaluation lists (seed 300), then the probe score.
#   zsh scripts/run_e12_probe.sh cycle_lo
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
case "$1" in
  cycle_lo|cycle_hi) ;;
  *) echo "usage: $0 cycle_lo|cycle_hi"; exit 1 ;;
esac
"$PY" scripts/e12_run.py hippo --end $1 --split background --first-seed 0 --seeds 1 --lists 2 \
    --out-prefix results/logs/e12_eventprobe_background >> results/logs/e12_eventprobe_$1.log 2>&1
"$PY" scripts/e12_run.py hippo --end $1 --split evaluation --first-seed 300 --seeds 1 --lists 2 \
    --out-prefix results/logs/e12_eventprobe_evaluation >> results/logs/e12_eventprobe_$1.log 2>&1
"$PY" scripts/e12_event_probe_score.py $1 >> results/logs/e12_eventprobe_$1.log 2>&1
