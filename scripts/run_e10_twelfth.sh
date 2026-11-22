#!/usr/bin/env bash
# E10, twelfth amendment (docs/e10_protocol.md): the two ends of the perforant
# rate, three processes at most, 6 GB each. No background or evaluation run.
#
#   scripts/run_e10_twelfth.sh G    study and recall gains of pp0 and pp_f1
#   scripts/run_e10_twelfth.sh M    add them to results/e10_gains.json
#   scripts/run_e10_twelfth.sh H    held-out distinctness check: full, pp0 and
#                                   pp_f1 on list 0 of background seeds 10 to 19
#   scripts/run_e10_twelfth.sh K    phase K on the probe list, pp0 and pp_f1
#   scripts/run_e10_twelfth.sh S    storage check, pp0
#
#   PYTHON=/path/to/python picks the interpreter. Set TSN_AHA4 as for run_e10.sh.

set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PYTHON:-python}
STEP=${1:?step G, M, H, K or S}
mkdir -p results/logs

run_one() {
    local name=$1
    shift
    echo "run ${name} ($(date +%H:%M:%S))"
    if "$PY" "$@" >> "results/logs/${name}.log" 2>&1; then
        echo "done ${name} ($(date +%H:%M:%S))"
    else
        echo "FAILED ${name} ($(date +%H:%M:%S)), see results/logs/${name}.log"
        return 1
    fi
}

wait_all() {
    local ok=0
    for p in "$@"; do wait "$p" || ok=1; done
    return $ok
}

case $STEP in
G)
    G="-m trisynapsnet.eval.foundations gains --batch 5"
    (run_one e10_t12_g1 $G --names pp0 --out results/logs/e10_t12_g1.json) & A=$!
    (run_one e10_t12_g2 $G --names pp_f1 --out results/logs/e10_t12_g2.json) & B=$!
    (run_one e10_t12_r1 $G --recall --names pp0 --out results/logs/e10_t12_r1.json) & C=$!
    wait_all $A $B $C
    (run_one e10_t12_r2 $G --recall --names pp_f1 --out results/logs/e10_t12_r2.json) & A=$!
    wait_all $A
    ;;
M)
    "$PY" -m trisynapsnet.eval.foundations gains --merge results/logs/e10_t12_g[12].json \
        results/logs/e10_t12_r[12].json --update --out results/e10_gains.json
    ;;
H)
    H="scripts/e10_distinctness.py --first-seed 10 --list-index 0 --all-lists"
    (run_one e10_t12_h1 $H --names full --out results/logs/e10_t12_h1.json) & A=$!
    (run_one e10_t12_h2 $H --names pp0 --out results/logs/e10_t12_h2.json) & B=$!
    (run_one e10_t12_h3 $H --names pp_f1 --out results/logs/e10_t12_h3.json) & C=$!
    wait_all $A $B $C
    "$PY" scripts/e10_distinctness.py --merge results/logs/e10_t12_h[1-3].json \
        --title "E10 distinctness check, held-out lists" \
        --out-json results/e10_distinctness_seeds10to19.json \
        --out-md results/e10_distinctness_seeds10to19.md
    ;;
K)
    K="-m trisynapsnet.eval.foundations probe --max-gb 6 --out results/logs/e10_t12_probe"
    (run_one e10_t12_k1 $K --conditions pp0) & A=$!
    (run_one e10_t12_k2 $K --conditions pp_f1) & B=$!
    wait_all $A $B
    ;;
S)
    S="scripts/e10_storage_check.py"
    run_one e10_t12_s1 $S --names pp0 --out results/logs/e10_t12_s1.json
    # beside the eleventh amendment's full and ko_celltypes, at the same gains
    "$PY" $S --merge results/logs/e10_s1_s1.json results/logs/e10_s1_s2.json \
        results/logs/e10_t12_s1.json --out-json results/e10_storage_check_twelfth.json \
        --out-md results/e10_storage_check_twelfth.md \
        --title "E10 storage check, twelfth amendment" \
        --note "full and ko_celltypes are the eleventh amendment's runs, unchanged; pp0 is this one. The seventh amendment's decision line compares full with one cell type as before and sets nothing here."
    ;;
*)
    echo "Unknown step $STEP" >&2
    exit 1
    ;;
esac
