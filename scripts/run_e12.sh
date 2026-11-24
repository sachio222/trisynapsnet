#!/bin/zsh
# E12 phases (docs/e12_protocol.md), at most three processes at once, each
# phase waiting for its processes. Only the ends that passed the probe
# (picture_lo, picture_hi) are run.
#   G  gains for both ends, and the module's eta for both ends
#   B  hippocampus on background seeds 0 to 9 (both ends) and the module on them
#   Bh, Bf  the hippocampus part and the module part of B, run apart
#   Eh_*, Bf_*, Ef_*  one end of one part, so slots can be filled as they free up
#   E  hippocampus on evaluation seeds 300 to 309 (both ends) and the module on them
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
R="scripts/e12_run.py"
L="results/logs"
case "$1" in
  G)
    "$PY" $R gains --end picture_lo >> $L/e12_gains_picture_lo.log 2>&1 &
    "$PY" $R gains --end picture_hi >> $L/e12_gains_picture_hi.log 2>&1 &
    ( "$PY" $R eta --end picture_lo && "$PY" $R eta --end picture_hi ) >> $L/e12_eta.log 2>&1 &
    wait
    ;;
  B)
    "$PY" $R hippo --end picture_lo --split background --first-seed 0 --seeds 10 \
        --out-prefix results/e12_background >> $L/e12_hippo_background_picture_lo.log 2>&1 &
    "$PY" $R hippo --end picture_hi --split background --first-seed 0 --seeds 10 \
        --out-prefix results/e12_background >> $L/e12_hippo_background_picture_hi.log 2>&1 &
    ( "$PY" $R fam --end picture_lo --split background --seeds 0 1 2 3 4 5 6 7 8 9 \
          --out results/e12_fam_background_picture_lo.json && \
      "$PY" $R fam --end picture_hi --split background --seeds 0 1 2 3 4 5 6 7 8 9 \
          --out results/e12_fam_background_picture_hi.json ) >> $L/e12_fam_background.log 2>&1 &
    wait
    ;;
  E)
    "$PY" $R hippo --end picture_lo --split evaluation --first-seed 300 --seeds 10 \
        --out-prefix results/e12_evaluation >> $L/e12_hippo_evaluation_picture_lo.log 2>&1 &
    "$PY" $R hippo --end picture_hi --split evaluation --first-seed 300 --seeds 10 \
        --out-prefix results/e12_evaluation >> $L/e12_hippo_evaluation_picture_hi.log 2>&1 &
    ( "$PY" $R fam --end picture_lo --split evaluation --seeds 300 301 302 303 304 305 306 307 308 309 \
          --out results/e12_fam_evaluation_picture_lo.json && \
      "$PY" $R fam --end picture_hi --split evaluation --seeds 300 301 302 303 304 305 306 307 308 309 \
          --out results/e12_fam_evaluation_picture_hi.json ) >> $L/e12_fam_evaluation.log 2>&1 &
    wait
    ;;
  Bh)
    "$PY" $R hippo --end picture_lo --split background --first-seed 0 --seeds 10 \
        --out-prefix results/e12_background >> $L/e12_hippo_background_picture_lo.log 2>&1 &
    "$PY" $R hippo --end picture_hi --split background --first-seed 0 --seeds 10 \
        --out-prefix results/e12_background >> $L/e12_hippo_background_picture_hi.log 2>&1 &
    wait
    ;;
  Bf)
    "$PY" $R fam --end picture_lo --split background --seeds 0 1 2 3 4 5 6 7 8 9 \
        --out results/e12_fam_background_picture_lo.json >> $L/e12_fam_background.log 2>&1
    "$PY" $R fam --end picture_hi --split background --seeds 0 1 2 3 4 5 6 7 8 9 \
        --out results/e12_fam_background_picture_hi.json >> $L/e12_fam_background.log 2>&1
    ;;
  Eh_lo|Eh_hi)
    e="picture_${1#Eh_}"
    "$PY" $R hippo --end $e --split evaluation --first-seed 300 --seeds 10 \
        --out-prefix results/e12_evaluation >> $L/e12_hippo_evaluation_$e.log 2>&1
    ;;
  Bf_lo|Bf_hi)
    e="picture_${1#Bf_}"
    "$PY" $R fam --end $e --split background --seeds 0 1 2 3 4 5 6 7 8 9 \
        --out results/e12_fam_background_$e.json >> $L/e12_fam_background_$e.log 2>&1
    ;;
  Ef_lo|Ef_hi)
    e="picture_${1#Ef_}"
    "$PY" $R fam --end $e --split evaluation --seeds 300 301 302 303 304 305 306 307 308 309 \
        --out results/e12_fam_evaluation_$e.json >> $L/e12_fam_evaluation_$e.log 2>&1
    ;;
  *) echo "usage: $0 G|B|Bh|Bf|E|Eh_lo|Eh_hi|Bf_lo|Bf_hi|Ef_lo|Ef_hi"; exit 1 ;;
esac
