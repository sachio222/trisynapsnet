"""E10 twenty-fifth amendment: every prediction scored for each of the three arms in turn (the table
script scores predictions 8, 9, 11 and 12 on its main condition only, so each arm takes that place
once), from the evaluation records and the calibration `scripts/e10_scored.py` wrote. Adds
"predictions_by_arm" to results/e10_candidates_scores.json and a table to results/e10_candidates.md.

    python scripts/e10_scored_predictions.py
"""

import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("e10_scored", REPO / "scripts" / "e10_scored.py")
es = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)

ORDER = ("H1", "H2", "H3", "H4", "H5", "6", "7", "8", "9", "10", "11", "12", "13", "14")


def by_arm(tab):
    cal = json.loads(es.OUT["calibration"].read_text())
    records = tab.load_split("evaluation")
    scores = tab.score_all(records, cal)
    out = {}
    for name in es.NAMES:
        tab.MAIN = name
        preds = tab.predictions(records, cal, scores)
        out[name] = {k: {"outcome": v, "numbers": t} for k, v, t in preds if k in ORDER}
    tab.MAIN = es.NAMES[0]
    return out


def table(out):
    lines = ["", "## Every prediction, each arm in the main condition's place", "",
             "| prediction | " + " | ".join(es.NAMES) + " |", "|---|" + "---|" * len(es.NAMES)]
    for k in ORDER:
        lines.append("| {} | ".format(k) + " | ".join(out[n].get(k, {}).get("outcome", "n/a") for n in es.NAMES) + " |")
    lines += ["", "Numbers behind each outcome are in `results/e10_candidates_scores.json` "
              "(predictions_by_arm).", ""]
    return "\n".join(lines)


def main():
    tab = es.table_module()
    out = by_arm(tab)
    sc = json.loads(es.OUT["scores"].read_text())
    sc["predictions_by_arm"] = out
    es.OUT["scores"].write_text(json.dumps(sc))
    es.OUT["tables"].write_text(es.OUT["tables"].read_text() + table(out))
    print(table(out))


if __name__ == "__main__":
    main()
