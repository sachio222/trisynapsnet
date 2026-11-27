"""E54 chain, arithmetic on saved lists (results/e49_support_*.json, results/e52_scores.json).

What share m of the CA3 cells a test item selects must the dentate gyrus still
choose for lures to be called old / similar / new as the DG patient calls them
(about 0.75 / 0.15 / 0.10, Baker and colleagues 2016)?

A selected set with share m chosen by mossy input and 1 - m by perforant input
has support  m^2 s_i + (1 - m)^2 s_n + 2 m (1 - m) s_x,  with s_i and s_n the
item's saved support in the intact and no-DG arms and s_x the support of
cross pairs, unknown, bounded below by the intact foil mean and above by
sqrt(s_i s_n). Recall mixes linearly. Familiarity as in E52 (lures N(0.68, 1)).

    python -I scripts/e54_chain.py
"""

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
RES = Path(__file__).resolve().parent.parent / "results"
PATIENT = (0.75, 0.15, 0.10)
MEANS = {0: 1.42, 1: 0.68, 2: 0.0}


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def answers(items, m, crit, bound, floor):
    out = {t: [0.0, 0.0, 0.0] for t in (0, 1, 2)}
    cnt = {t: 0 for t in (0, 1, 2)}
    for t, si, sn, bi, bn in items:
        sx = floor if bound == "low" else math.sqrt(max(si, 0) * max(sn, 0))
        sup = m * m * si + (1 - m) ** 2 * sn + 2 * m * (1 - m) * sx
        rec = m * (bi > crit["n"]) + (1 - m) * (bn > crit["n"])
        fam = 1 - phi(crit["c"] - MEANS[t])
        old = rec * (1.0 if sup > crit["s"] else fam)
        out[t][0] += old
        out[t][1] += rec - old
        out[t][2] += 1 - rec
        cnt[t] += 1
    return {t: [x / cnt[t] for x in out[t]] for t in out}


def main():
    scores = json.loads((RES / "e52_scores.json").read_text())
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        crit = scores[cond]["criteria"]
        d = json.loads((RES / "e49_support_{}.json".format(cond)).read_text())
        items = []
        for L in d["lists"]:
            for j, t in enumerate(L["types"]):
                items.append((t, L["intact"]["support"][j], L["no_dg"]["support"][j],
                              L["intact"]["best_overlap"][j], L["no_dg"]["best_overlap"][j]))
        floor = sum(x[1] for x in items if x[0] == 2) / sum(1 for x in items if x[0] == 2)
        res[cond] = {}
        for bound in ("low", "high"):
            rows, need = [], None
            for i in range(21):
                m = i / 20
                a = answers(items, m, crit, bound, floor)
                rows.append({"m": m, "repeat": a[0], "lure": a[1], "foil": a[2]})
                if need is None and a[1][1] >= PATIENT[1]:
                    need = m
            res[cond][bound] = {"rows": rows, "m_at_patient_similar": need}
            print(cond, "cross pairs", bound, "| m where lures similar reaches 0.15:", need)
            for r in rows[::2]:
                print("  m {:.1f} lures {:.2f}/{:.2f}/{:.2f} repeats {:.2f}/{:.2f}/{:.2f} foils {:.2f}/{:.2f}/{:.2f}".format(
                    r["m"], *r["lure"], *r["repeat"], *r["foil"]))
    (RES / "e54_chain.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
