"""E13 step 0 (docs/e13_protocol.md, items 1 to 3): E10's runner on the E13
branch, with no layer II stage, against E10's scored file.

Compares every readout of every arm and every CA3 log of evaluation seed 300,
list 0 (results/logs/e13_baseline_cand_p0.30.json, written by
scripts/e10_scored.py --run evaluation --arm 1 --seeds 1 --lists 1) with the
first items of seed 300 in results/e10_evaluation_n128_d1_cand_p0.30.json.
Writes results/e13_baseline.json.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
NEW = REPO / "results" / "logs" / "e13_baseline_cand_p0.30.json"
OLD = REPO / "results" / "e10_evaluation_n128_d1_cand_p0.30.json"
OUT = REPO / "results" / "e13_baseline.json"


def same(a, b):
    if isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b):
        return True
    return a == b


def compare(new, old, path, out):
    if isinstance(new, dict):
        for k, v in new.items():
            compare(v, old.get(k), path + "/" + k, out)
    elif isinstance(new, list) and new and not isinstance(new[0], (dict, list)):
        ref = old[:len(new)]
        bad = sum(0 if same(x, y) else 1 for x, y in zip(new, ref))
        out["compared"] += len(new)
        if bad:
            out["different"][path] = bad
    elif isinstance(new, list):
        for i, (x, y) in enumerate(zip(new, old)):
            compare(x, y, "{}[{}]".format(path, i), out)


def main():
    new = json.loads(NEW.read_text())["per_seed"]["300"]
    old = json.loads(OLD.read_text())["per_seed"]["300"]
    n = len(new["types"])
    out = {"list": "evaluation seed 300, list 0", "items": n, "compared": 0, "different": {}}
    for key in ("types", "paired", "level", "similarity", "dg_paired_overlap", "dg_cells", "signal", "ca3"):
        compare(new[key], old[key], key, out)
    out["study_log_equal"] = new["study"][0] == old["study"][0]
    out["pass"] = not out["different"] and out["study_log_equal"]
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    sys.exit(0 if out["pass"] else 1)


if __name__ == "__main__":
    main()
