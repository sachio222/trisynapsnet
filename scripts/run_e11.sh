#!/bin/zsh
# E11 phases (docs/e11_protocol.md), three processes per phase, each phase
# waiting for its processes to finish.
#   P  physiology: eta per setting and checks C1 to C3, seeds 400 to 409
#   D  backward solve (diagnostic), seeds 400 and 401 with closer lures
#   B  familiarity signals on E10's background lists, seeds 0 to 9
#   E  familiarity signals on E10's evaluation lists, seeds 300 to 309
#   T  merge the part files and build the tables
set -e
cd "$(dirname "$0")/.."
export TSN_AHA4="${TSN_AHA4:-$HOME/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/aha4}"
PY="${PY:-$HOME/dev/.venvs/trisynapsnet-e10/bin/python}"
M="trisynapsnet.eval.familiarity"
L="results/logs"
case "$1" in
  P)
    "$PY" -m $M physiology --settings anchor rat --out $L/e11_physiology_part_a.json &
    "$PY" -m $M physiology --settings f9.7 --out $L/e11_physiology_part_b.json &
    "$PY" -m $M physiology --settings d22 --out $L/e11_physiology_part_c.json &
    wait
    "$PY" -m $M merge $L/e11_physiology_part_{a,b,c}.json --out results/e11_physiology.json
    ;;
  D)
    "$PY" scripts/e11_backward_solve.py
    ;;
  B)
    "$PY" -m $M run --split background --seeds 0 1 2 --out $L/e11_background_part_a.json &
    "$PY" -m $M run --split background --seeds 3 4 5 --out $L/e11_background_part_b.json &
    "$PY" -m $M run --split background --seeds 6 7 8 9 --out $L/e11_background_part_c.json &
    wait
    "$PY" -m $M merge $L/e11_background_part_{a,b,c}.json --out results/e11_background.json
    ;;
  E)
    "$PY" -m $M run --split evaluation --seeds 300 301 302 --out $L/e11_evaluation_part_a.json &
    "$PY" -m $M run --split evaluation --seeds 303 304 305 --out $L/e11_evaluation_part_b.json &
    "$PY" -m $M run --split evaluation --seeds 306 307 308 309 --out $L/e11_evaluation_part_c.json &
    wait
    "$PY" -m $M merge $L/e11_evaluation_part_{a,b,c}.json --out results/e11_evaluation.json
    ;;
  T)
    "$PY" scripts/make_e11_table.py
    ;;
  *) echo "usage: $0 P|D|B|E|T"; exit 1 ;;
esac
