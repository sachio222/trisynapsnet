"""E30 test with the patients' foil rate (docs/e30_protocol.md, addition of 2026-11-24).

High noise end, 200 ms window, hippocampus removed. The familiarity criterion is set on
background foils alone so that familiarity calls 0.28 of them old, the patients' foil rate
(Kirwan 2012). Repeat and lure rates are free.

    predict  Gaussian prediction from the three-seed separations measured at the 2.6%
             anchor (results/e30_scores_3seeds.json): p = Phi(d + Phi^-1(0.28))
    score    criteria at 0.28 on background seeds 0 to 9, scored on the ten evaluation seeds

    python scripts/e30_patient_anchor.py predict
    python scripts/e30_patient_anchor.py score --background B... --evaluation E... --out S.json
"""

import argparse
import importlib.util
import json
import sys
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
N01 = NormalDist()
P_FOIL_PATIENTS = 0.28
PATIENTS = {"repeat old": 0.80, "lure old": 0.54, "foil old": 0.28}


def inv(x):
    return N01.inv_cdf(min(max(x, 0.001), 0.999))


def high_a(keys):
    return [k for k in keys if k.startswith("high_") and "_wa_" in k]


def predict():
    sc = json.loads((REPO / "results" / "e30_scores_3seeds.json").read_text())
    out = {}
    for k in high_a(sc["cells"]):
        out[k] = {}
        for r in ("p1", "p2", "p3"):
            H = sc["cells"][k][r]["close"]["no_hippocampus"]
            f = inv(H["foil old"]["mean"])
            row = {}
            for m in ("repeat old", "lure old"):
                d = inv(H[m]["mean"]) - f
                row[m] = {"separation_at_2.6pct": d, "predicted_at_0.28": N01.cdf(d + N01.inv_cdf(P_FOIL_PATIENTS))}
            out[k][r] = row
    (REPO / "results" / "e30_patient_anchor_prediction.json").write_text(json.dumps(out, indent=1))
    for r in ("p1", "p2", "p3"):
        for m in ("repeat old", "lure old"):
            v = [out[k][r][m]["predicted_at_0.28"] for k in out]
            print(r, m, "predicted {:.2f} to {:.2f}".format(min(v), max(v)))


def score(args):
    spec = importlib.util.spec_from_file_location("e30_run", REPO / "scripts" / "e30_run.py")
    run = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(run)
    from trisynapsnet.eval import familiarity as fm
    fm.P_OLD_FOIL = P_FOIL_PATIENTS
    run.E29.KEYS[:] = high_a(run.KEYS)
    run.E29.cmd_score(args)
    sc = json.loads(Path(args.out).read_text())
    pred = json.loads((REPO / "results" / "e30_patient_anchor_prediction.json").read_text())
    for r in ("p1", "p2", "p3"):
        for m in ("repeat old", "lure old", "foil old"):
            v = [sc["cells"][k][r]["close"]["no_hippocampus"][m]["mean"] for k in sc["cells"]]
            p = [pred[k][r][m]["predicted_at_0.28"] for k in sc["cells"]] if m != "foil old" else [0.28]
            print("{} {}: scored {:.3f} to {:.3f}, predicted {:.2f} to {:.2f}, patients {:.2f}".format(
                r, m, min(v), max(v), min(p), max(p), PATIENTS[m]))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("predict")
    s = sub.add_parser("score")
    s.add_argument("--background", nargs="+", required=True)
    s.add_argument("--evaluation", nargs="+", required=True)
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    predict() if a.cmd == "predict" else score(a)


if __name__ == "__main__":
    main()
