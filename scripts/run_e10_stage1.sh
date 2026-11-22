#!/usr/bin/env bash
# E10, eleventh amendment, stage 1 (docs/e10_protocol.md): three processes at a
# time, 6 GB each. Stage 2 and phases A and C are not here.
#
#   scripts/run_e10_stage1.sh G    study and recall gains for the stage 1
#                                  conditions (and ko_celltypes' study gain,
#                                  which the storage check reads) into
#                                  results/logs/e10_s1_*.json
#   scripts/run_e10_stage1.sh M    merge them into results/e10_gains.json
#                                  (which then holds only gains set under the
#                                  eleventh amendment, beside DG's)
#   scripts/run_e10_stage1.sh K    phase K on the probe list, seven conditions
#   scripts/run_e10_stage1.sh D    distinctness check (full on ten lists)
#   scripts/run_e10_stage1.sh S    storage check, full and ko_celltypes
#
#   PYTHON=/path/to/python picks the interpreter. Set TSN_AHA4 as for run_e10.sh.

set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PYTHON:-python}
STEP=${1:?step G, M, K, D or S}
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
    (run_one e10_s1_g1 $G --names full n2 ko_celltypes --out results/logs/e10_s1_g1.json) & A=$!
    (run_one e10_s1_g2 $G --names ko_ach n14 --out results/logs/e10_s1_g2.json) & B=$!
    (run_one e10_s1_g3 $G --names ko_graded n27 --out results/logs/e10_s1_g3.json) & C=$!
    wait_all $A $B $C
    (run_one e10_s1_r1 $G --recall --names full n2 --out results/logs/e10_s1_r1.json) & A=$!
    (run_one e10_s1_r2 $G --recall --names n14 --out results/logs/e10_s1_r2.json) & B=$!
    (run_one e10_s1_r3 $G --recall --names ko_graded n27 --out results/logs/e10_s1_r3.json) & C=$!
    wait_all $A $B $C
    ;;
M)
    "$PY" -m trisynapsnet.eval.foundations gains --merge results/logs/e10_s1_g[1-3].json \
        results/logs/e10_s1_r[1-3].json --update --out results/e10_gains.json
    ;;
K)
    K="-m trisynapsnet.eval.foundations probe --max-gb 6 --out results/logs/e10_s1_probe"
    (run_one e10_s1_k1 $K --conditions full ko_ach inh0.86) & A=$!
    (run_one e10_s1_k2 $K --conditions ko_graded n2) & B=$!
    (run_one e10_s1_k3 $K --conditions n14 n27) & C=$!
    wait_all $A $B $C
    ;;
D)
    D="scripts/e10_distinctness.py"
    (run_one e10_s1_d1 $D --names full --out results/logs/e10_s1_d1.json) & A=$!
    (run_one e10_s1_d2 $D --names ko_ach ko_graded n2 --out results/logs/e10_s1_d2.json) & B=$!
    (run_one e10_s1_d3 $D --names n14 n27 inh0.86 --out results/logs/e10_s1_d3.json) & C=$!
    wait_all $A $B $C
    "$PY" $D --merge results/logs/e10_s1_d[1-3].json
    ;;
S)
    S="scripts/e10_storage_check.py"
    (run_one e10_s1_s1 $S --names full --out results/logs/e10_s1_s1.json) & A=$!
    (run_one e10_s1_s2 $S --names ko_celltypes --out results/logs/e10_s1_s2.json) & B=$!
    wait_all $A $B
    "$PY" $S --merge results/logs/e10_s1_s[1-2].json \
        --out-json results/e10_storage_check_eleventh.json \
        --out-md results/e10_storage_check_eleventh.md \
        --title "E10 storage check, eleventh amendment" \
        --note "Run again at the gains of the eleventh amendment; the seventh amendment's rule is printed and sets nothing here."
    ;;
*)
    echo "Unknown step $STEP" >&2
    exit 1
    ;;
esac
