#!/usr/bin/env bash
# E10: the hippocampal model's foundations rebuilt from measured physiology
# (docs/e10_protocol.md).
#
# Every run recalls each list under twenty-eight conditions, one result
# file per condition: E9's EC-on control and E9's model at 1.9 units
# (reproduction); the full model with every fix on (the main condition);
# six knockouts, the full model with one fix removed (DG record restored,
# E9's k-winners rule, mossy input at slice strength without feedforward
# inhibition, no direct EC input to CA1, synapses silent before learning,
# one CA3 cell type); and, each on the full model, the 1 Hz, 3 Hz and
# 10 Hz mossy values, CA3 targets of 5% and 14%, the slice threshold, 12% and 34%
# athorny cells, the lowest and highest measured potentiation, connection
# rates by depth, three other athorny thresholds, the upper bound on mossy
# facilitation, the other measured threshold spread and none, athorny cells
# without their onset burst, and
# feedforward inhibition to contacted cells only.
#
# Phase G: sets each region's inhibition gain once, on the study drawings
#          of the background lists (seeds 0 to 9), so that mean activity
#          equals its target; five processes, each setting a fifth of the
#          studies, then merged into results/e10_gains.json.
# Phase K: a check that the code runs: one background list, one seed, every
#          arm and condition, written under results/logs/ and scored by
#          nothing; reports time, memory and the reproduction conditions'
#          largest difference from E9's signals on that list.
# Phase A: background alphabets, 128 drawings, every arm, seeds 0 to 9 (the
#          same lists and wiring as E8b's to E9's calibration runs); then
#          scripts/make_e10_table.py --calibrate writes the thresholds and
#          runs the reproduction check (the reproduction conditions equal
#          E9's background signals and thresholds). The phase fails if the
#          check fails.
# Phase C: evaluation alphabets, 128 drawings, every arm, seeds 300 to 309;
#          refuses to start unless the phase-A check passed; scored once by
#          scripts/make_e10_table.py.
#
# Usage: scripts/run_e10.sh [G|K|A|C]
#   PYTHON=/path/to/python picks the interpreter.
# Phases K, A and C run three processes at once, each under 4 GB resident
# memory, writing to the same file prefix (one file per condition): the
# reproduction conditions with eight of the ranges, the full model with its
# knockouts and the contacted-cells check, and the other ten ranges.
# Every run writes its files after each seed and picks up after the last
# finished seed when started again; it stops if its peak resident memory
# passes 4 GB.
# Set TSN_AHA4 (or AHA4) when aha4 does not sit next to this repo.

set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PYTHON:-python}
PHASE=${1:?phase G, K, A or C}
mkdir -p results/logs
if [ -n "${AHA4:-}" ]; then export TSN_AHA4="$AHA4"; fi

run_one() {
    local name=$1
    shift
    echo "run ${name} ($(date +%H:%M:%S))"
    if "$PY" -m trisynapsnet.eval.foundations "$@" >> "results/logs/${name}.log" 2>&1; then
        echo "done ${name} ($(date +%H:%M:%S))"
    else
        echo "FAILED ${name} ($(date +%H:%M:%S)), see results/logs/${name}.log"
        return 1
    fi
}

REPRO="e9_ec e9_dg1.9"
FIXES="full ko_record ko_inhibition ko_mossy ko_ec_ca1 ko_naive ko_celltypes localffi"
RANGES_A="mossy0.86 mossy1.59 mossy3.02 target5 theta7.3 athorny12 spread0 noburst"
RANGES_B="target14 athorny34 ltp_low ltp_high rates_watson athorny_theta1 athorny_theta0.60 \
athorny_theta0.345 facil_high spread_watson"
# The studies phase G sets (one name per study key), in five parts run at
# once (each part holds every background list, about 2.5 GB).
GAINS1="full ko_record ko_inhibition ko_mossy ko_naive"
GAINS2="ko_celltypes localffi mossy0.86 mossy1.59 spread0"
GAINS3="mossy3.02 target5 target14 theta7.3 athorny12"
GAINS4="athorny34 ltp_low ltp_high rates_watson noburst"
GAINS5="athorny_theta1 athorny_theta0.60 athorny_theta0.345 facil_high spread_watson"

# Three runs at once: the reproduction conditions with eight ranges, the full
# model with the knockouts and the check, and the other ten ranges.
run_both() {
    local name=$1
    shift
    run_one "${name}_e9" "$@" --conditions $REPRO $RANGES_A &
    local a=$!
    run_one "${name}_e10" "$@" --conditions $FIXES &
    local b=$!
    run_one "${name}_ranges" "$@" --conditions $RANGES_B &
    local c=$!
    local ok=0
    wait $a || ok=1
    wait $b || ok=1
    wait $c || ok=1
    return $ok
}

needs_gains() {
    if [ ! -f results/e10_gains.json ]; then
        echo "set the gains first (phase G)" >&2
        exit 1
    fi
}

case $PHASE in
G)
    pids=""
    for i in 1 2 3 4 5; do
        names_var="GAINS$i"
        run_one "e10_gains_$i" gains --names ${!names_var} --out "results/logs/e10_gains_$i.json" &
        pids="$pids $!"
    done
    ok=0
    for p in $pids; do wait "$p" || ok=1; done
    if [ $ok -ne 0 ]; then exit 1; fi
    "$PY" -m trisynapsnet.eval.foundations gains --merge results/logs/e10_gains_[1-5].json \
        --out results/e10_gains.json
    ;;
K)
    needs_gains
    run_both e10_probe probe
    tail -1 results/logs/e10_probe_e9.log
    tail -1 results/logs/e10_probe_e10.log
    tail -1 results/logs/e10_probe_ranges.log
    ;;
A)
    needs_gains
    run_both e10_background_n128_d1 run --split background --load 128 \
        --out results/e10_background_n128_d1
    "$PY" scripts/make_e10_table.py --calibrate
    ;;
C)
    needs_gains
    if [ ! -f results/e10_calibration.json ]; then
        echo "calibrate first (phase A)" >&2
        exit 1
    fi
    if ! "$PY" scripts/make_e10_table.py --check; then
        echo "the reproduction check did not pass; the evaluation run does not start" >&2
        exit 1
    fi
    run_both e10_evaluation_n128_d1 run --split evaluation --first-seed 300 --load 128 \
        --out results/e10_evaluation_n128_d1
    "$PY" scripts/make_e10_table.py
    ;;
*)
    echo "Unknown phase $PHASE" >&2
    exit 1
    ;;
esac
