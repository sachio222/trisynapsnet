#!/bin/zsh
# E13 step 3 probes (docs/e13_protocol.md, items 12 to 15): one process per call,
# variants run in order, each writing results/logs/e13_probe_<name>.json.
#   zsh scripts/run_e13_probe.sh <log name> <variant> [<variant> ...]
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
log=$1
shift
"$PY" scripts/e13_probe.py "$@" >> "results/logs/e13_probe_$log.log" 2>&1
