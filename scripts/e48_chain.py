"""E48 arithmetic on E38's saved lists (no model run): the decision rule the DG patient's answers require.

Chain (results/e48.md): "similar" is not a weak "old". An item is recalled when the retrieval-strength
readout B passes the "new" level. A recalled item is called "similar" when the dentate gyrus disagrees
with what was recalled (the item's DG pattern does not match its source's), and "old" otherwise, or when
familiarity passes its criterion. Without the DG there is no disagreement signal, so every recalled item
is "old".

Levels: "new" level on B where 0.820 of background foils fall below (intact arm); DG agreement when the
item's DG overlap with its source's DG pattern is at least M (repeats are exact copies here, overlap 1,
so any M below 1 gives the same answers; M = 0.9); familiarity as E38, criterion so that 2.6% of
background foils are old. The no-DG arm keeps the intact levels.

    python -I scripts/e48_chain.py

Writes results/e48_chain.json.
"""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_score as s37  # noqa: E402

RES = s37.RES
arr, fam = s37.arr, s37.fam
M = 0.9
CONDS = ("u0.07_T0.59", "u0.07_T0.68", "u0.19_T0.59", "u0.19_T0.68")


def B(lists, arm):
    return arr(lists, lambda x: [0.0 if v != v else v for v in x["ca3"][arm]["best_overlap"]])


def dgphi(lists):
    return arr(lists, lambda x: [0.0 if v != v else v for v in x["dg"]["phi_paired"]])


def answers(old, recalled, ty):
    out = {}
    for t, n in ((0, "repeat"), (1, "lure"), (2, "foil")):
        s = ty == t
        o, nw = float(np.mean(old[s])), float(np.mean(~recalled[s] & ~old[s]))
        out[n] = [o, 1 - o - nw, nw]
    return out


def main():
    res = {"people": {"lure": [0.403, 0.476, 0.083], "repeat_old": 0.812, "foil": [0.026, 0.154, 0.820]},
           "patient_BL_approx": {"lure": [0.75, 0.15, 0.10], "note": "old about 5 times similar; similar about 0.15 read by eye from Baker 2016 Figure 1; targets and foils in the control range"},
           "conditions": {}}
    for cond in CONDS:
        u = cond.split("_")[0]
        bg = json.loads((RES / "e37_background_{}_T0.41.json".format(u)).read_text())["lists"]
        ev = json.loads((RES / "e38_evaluation_{}.json".format(cond)).read_text())["lists"]
        tb, Tb = arr(bg, lambda x: x["types"]), arr(bg, lambda x: x["T"])
        te, Te = arr(ev, lambda x: x["types"]), arr(ev, lambda x: x["T"])
        meanT, mTb = float(np.nanmean(Te[te == 1])), float(np.nanmean(Tb[tb == 1]))
        bb, bd = B(bg, "intact"), dgphi(bg)
        tn = float(np.quantile(bb[tb == 2], 0.820))
        rng = np.random.default_rng(0)
        acc = {"intact": [], "no_dg": []}
        for _ in range(s37.DRAWS):
            Fb, Fe = fam(tb, Tb, mTb, rng), fam(te, Te, meanT, rng)
            cs = np.linspace(-2, 6, 801)
            f = tb == 2
            v = np.array([np.mean((bb[f] > tn) & ((bd[f] >= M) | (Fb[f] > c))) for c in cs])
            c = float(cs[int(np.argmin(np.abs(v - 0.026)))])
            for arm in ("intact", "no_dg"):
                b = B(ev, arm)
                rec = b > tn
                agree = (dgphi(ev) >= M) if arm == "intact" else np.ones_like(rec)
                old = rec & (agree | (Fe > c))
                acc[arm].append(answers(old, rec, te))
        row = {arm: {k: np.mean([a[k] for a in acc[arm]], axis=0).tolist() for k in ("repeat", "lure", "foil")} for arm in acc}
        res["conditions"][cond] = row
        print(cond)
        for arm, r in row.items():
            print("  {:7s} repeats old/sim/new {:.2f}/{:.2f}/{:.2f} | lures {:.2f}/{:.2f}/{:.2f} | foils {:.2f}/{:.2f}/{:.2f}".format(
                arm, *r["repeat"], *r["lure"], *r["foil"]))
    (RES / "e48_chain.json").write_text(json.dumps(res, indent=1))
    print("people: repeats old 0.81 | lures 0.40/0.48/0.08 | foils 0.03/0.15/0.82;  patient BL about: lures 0.75/0.15/0.10, repeats and foils normal")


if __name__ == "__main__":
    main()
