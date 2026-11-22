#!/usr/bin/env bash
# E10: the hippocampal model's foundations rebuilt from measured physiology
# (docs/e10_protocol.md).
#
# Every run recalls each list under sixty conditions, one result file
# per condition: E9's EC-on control and E9's model at 1.9 units
# (reproduction); the full model with every fix on (the main condition);
# six knockouts, the full model with one fix removed (DG record restored,
# E9's k-winners rule, mossy input at slice strength without feedforward
# inhibition, no direct EC input to CA1, synapses silent before learning,
# one CA3 cell type); and, each on the full model, the 1 Hz, 3 Hz and
# 10 Hz mossy values, CA3 targets of 5% and 14%, the slice threshold, 12% and 34%
# athorny cells, the lowest and highest measured potentiation, connection
# rates by depth, three other athorny thresholds, the upper bound on mossy
# facilitation, the other measured threshold spread and none, athorny cells
# without their onset burst, half and twice the feedback inhibition onto
# athorny cells, and feedforward inhibition to contacted cells only.
#
# Phase G: sets each region's inhibition gain once, on the study drawings
#          of the background lists (seeds 0 to 9), so that mean activity
#          equals its target; six processes, each setting about a sixth of
#          the studies, then six setting the recall circuits' gains (each
#          condition without the encoding state, with adaptation), all merged
#          into results/e10_gains.json.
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
# Phases K, A and C run six processes at once, GROUP1 to GROUP6, six or
# seven conditions each, of about equal time, writing to the same file prefix
# (one file per condition); conditions that share a study run in the same
# process. Every run writes its files after each seed and picks up after
# the last finished seed when started again; it stops if its peak resident
# memory passes 6 GB (the machine has 10 cores and 64 GB).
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

# The sixty conditions in six groups, one process each.
GROUP1="e9_ec e9_dg1.9 full ko_ec_ca1 ach_recall ko_adapt adapt_tau50 adapt_athorny0.63 inh0.86"
GROUP2="ko_record ko_inhibition ko_mossy ko_naive ko_celltypes ko_ach ach_burst0 target14 ko_graded ko_rearm pp0"
GROUP3="localffi mossy0.86 mossy1.59 mossy3.02 target5 ach_rec0.524 ach_rec0.94 ach_burst1 n2 n14"
GROUP4="theta7.3 athorny12 athorny34 ltp_low ltp_high ach_rec0.52 ach_mossy1 adapt_study n27 eta0.82"
GROUP5="rates_watson athorny_theta1 athorny_theta0.60 athorny_theta0.345 facil_high ach_ffi0.293 ach_pp1.12 eta2.13 express_ca1 ach_mossy1.7"
GROUP6="spread_watson spread0 noburst apool_half apool_double ach_pp1 ach_fbi0.86 rearm130 rearm260 pp_f1"
# The studies phase G sets (one name per study key), in six parts run at
# once (each part holds every background list), balanced by the time each
# study took before.
GAINS1="noburst ko_naive ko_record athorny_theta0.345 ach_rec0.524 ach_rec0.94 ko_graded n2"
GAINS2="ko_celltypes athorny34 target5 theta7.3 ach_rec0.52 ach_pp1.12 adapt_study ko_rearm n14"
GAINS3="spread_watson mossy3.02 ltp_low athorny_theta0.60 ko_inhibition ach_mossy1 ach_fbi0.86 n27 eta0.82"
GAINS4="spread0 mossy1.59 apool_half mossy0.86 ltp_high ach_ffi0.293 eta2.13 express_ca1 pp_f1"
GAINS5="target14 athorny_theta1 full localffi facil_high ach_burst0 ach_mossy1.7 rearm130"
GAINS6="athorny12 ko_mossy apool_double rates_watson ko_ach ach_pp1 ach_burst1 rearm260 pp0"
# The recall circuits (ninth and tenth amendments): each condition's circuit
# without the encoding state, with adaptation, in six parts.
RGAINS1="full ko_record ko_mossy ko_naive ko_celltypes ko_graded n2"
RGAINS2="mossy0.86 mossy1.59 mossy3.02 target5 target14 ko_rearm n14"
RGAINS3="theta7.3 athorny12 athorny34 ltp_low ltp_high n27 eta0.82"
RGAINS4="rates_watson athorny_theta1 athorny_theta0.60 athorny_theta0.345 facil_high eta2.13 pp_f1"
RGAINS5="spread_watson spread0 noburst apool_half express_ca1 rearm130"
RGAINS6="apool_double ko_adapt adapt_tau50 adapt_athorny0.63 localffi rearm260 pp0"

# Six runs at once, one per group.
run_six() {
    local name=$1
    shift
    local pids=""
    for i in 1 2 3 4 5 6; do
        local names_var="GROUP$i"
        run_one "${name}_$i" "$@" --max-gb 6 --conditions ${!names_var} &
        pids="$pids $!"
    done
    local ok=0
    for p in $pids; do wait "$p" || ok=1; done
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
    for i in 1 2 3 4 5 6; do
        names_var="GAINS$i"
        run_one "e10_gains_$i" gains --names ${!names_var} --out "results/logs/e10_gains_$i.json" &
        pids="$pids $!"
    done
    ok=0
    for p in $pids; do wait "$p" || ok=1; done
    if [ $ok -ne 0 ]; then exit 1; fi
    pids=""
    for i in 1 2 3 4 5 6; do
        names_var="RGAINS$i"
        run_one "e10_rgains_$i" gains --recall --names ${!names_var} \
            --out "results/logs/e10_rgains_$i.json" &
        pids="$pids $!"
    done
    ok=0
    for p in $pids; do wait "$p" || ok=1; done
    if [ $ok -ne 0 ]; then exit 1; fi
    "$PY" -m trisynapsnet.eval.foundations gains --merge results/logs/e10_gains_[1-6].json \
        results/logs/e10_rgains_[1-6].json \
        --out results/e10_gains.json
    ;;
K)
    needs_gains
    run_six e10_probe probe
    for i in 1 2 3 4 5 6; do tail -1 "results/logs/e10_probe_$i.log"; done
    ;;
A)
    needs_gains
    run_six e10_background_n128_d1 run --split background --load 128 \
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
    run_six e10_evaluation_n128_d1 run --split evaluation --first-seed 300 --load 128 \
        --out results/e10_evaluation_n128_d1
    "$PY" scripts/make_e10_table.py
    ;;
*)
    echo "Unknown phase $PHASE" >&2
    exit 1
    ;;
esac
