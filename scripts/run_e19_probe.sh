#!/bin/zsh
# E19: one list on one seed (docs/e19_protocol.md, addition 2026-11-24).
# Background seed 0 (lists 0 to 7) for the criterion; evaluation seed 300
# list 0. dV 6.4 and 10.4 mV, d 0.13 and 0.21. Three processes at most.
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
L="results/logs"
JOBS="$L/e19_probe_jobs.txt"
: > "$JOBS"
for dv in 6.4 10.4; do
  for d in 0.13 0.21; do
    echo "fam --dv $dv --d $d --split background --seeds 0 --out results/e19_fam_background_dv${dv}_d${d}_probe.json" >> "$JOBS"
    echo "fam --dv $dv --d $d --split evaluation --seeds 300 --lists 1 --out results/e19_fam_evaluation_dv${dv}_d${d}_probe.json" >> "$JOBS"
  done
done
export PY L
xargs -P 3 -L 1 sh -c 'tag=$(echo "$*" | tr " /" "__" | cut -c1-80); "$PY" scripts/e19_run.py "$@" > "$L/e19_probe_$tag.log" 2>&1' sh < "$JOBS"
"$PY" scripts/e19_run.py score --tag probe > "$L/e19_probe_score.log" 2>&1
