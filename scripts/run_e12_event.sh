#!/bin/zsh
# E12 addition (docs/e12_protocol.md, 2026-11-24): conditions event_lo and
# event_hi, run as the runner's ends cycle_lo and cycle_hi. One job per call,
# so slots can be filled as they free up (at most three model processes).
#   g_lo g_hi    gains            e_lo e_hi    module eta
#   hb_lo hb_hi  hippocampus, background seeds 0 to 9
#   he_lo he_hi  hippocampus, evaluation seeds 300 to 309
#   fb_lo fb_hi  module, background      fe_lo fe_hi  module, evaluation
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
R="scripts/e12_run.py"
L="results/logs"
e="cycle_${1#*_}"
case "$1" in
  g_lo|g_hi) "$PY" $R gains --end $e >> $L/e12_gains_$e.log 2>&1 ;;
  e_lo|e_hi) "$PY" $R eta --end $e >> $L/e12_eta_$e.log 2>&1 ;;
  hb_lo|hb_hi) "$PY" $R hippo --end $e --split background --first-seed 0 --seeds 10 \
      --out-prefix results/e12_background >> $L/e12_hippo_background_$e.log 2>&1 ;;
  he_lo|he_hi) "$PY" $R hippo --end $e --split evaluation --first-seed 300 --seeds 10 \
      --out-prefix results/e12_evaluation >> $L/e12_hippo_evaluation_$e.log 2>&1 ;;
  fb_lo|fb_hi) "$PY" $R fam --end $e --split background --seeds 0 1 2 3 4 5 6 7 8 9 \
      --out results/e12_fam_background_$e.json >> $L/e12_fam_background_$e.log 2>&1 ;;
  fe_lo|fe_hi) "$PY" $R fam --end $e --split evaluation --seeds 300 301 302 303 304 305 306 307 308 309 \
      --out results/e12_fam_evaluation_$e.json >> $L/e12_fam_evaluation_$e.log 2>&1 ;;
  *) echo "usage: $0 g_lo|g_hi|e_lo|e_hi|hb_lo|hb_hi|he_lo|he_hi|fb_lo|fb_hi|fe_lo|fe_hi"; exit 1 ;;
esac
