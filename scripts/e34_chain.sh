#!/bin/sh
# E34: run conditions in turn, background seeds FIRST_BG.. then evaluation seeds, one process.
# usage: sh scripts/e34_chain.sh BG_FIRST BG_N EV_FIRST EV_N COND [COND ...]
cd "$(dirname "$0")/.." || exit 1
PY="$HOME/dev/.venvs/trisynapsnet-e10/bin/python"
BGF=$1; BGN=$2; EVF=$3; EVN=$4; shift 4
for c in "$@"; do
  "$PY" -I scripts/e34_run.py run --cond "$c" --split background --first-seed "$BGF" --seeds "$BGN" --threads 3 || exit 1
  "$PY" -I scripts/e34_run.py run --cond "$c" --split evaluation --first-seed "$EVF" --seeds "$EVN" --threads 3 || exit 1
done
echo CHAIN DONE "$@"
