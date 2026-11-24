"""E11b tables (docs/e11b_protocol.md), from the functions of make_e11_table.py.

    python scripts/make_e11b_table.py --physiology   # results/e11b_physiology.md
    python scripts/make_e11b_table.py                # results/e11b.json and results/e11b.md

Inputs: results/e11b_physiology.json, results/e11b_background.json,
results/e11b_evaluation.json, and E10's cand_p0.30 files. P3 only.
"""

import argparse
import importlib.util
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e11t", REPO / "scripts" / "make_e11_table.py")
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
fm, RESULTS = T.fm, T.RESULTS
READOUT = "p3"
H = ("H1", "H2", "H3", "H4", "H5 (hippocampus removed)", "H5 (57% of CA1 removed)")
MEASURES = ("lure old", "lure similar", "lure new", "repeat old", "foil old", "rec", "ldi")


def physiology_summary(phys):
    out = T.physiology_summary(phys)
    for s, r in out.items():
        rows = phys["per_list"][s]
        same = sum(x["s1_same_loss"] for x in rows)
        cross = sum(x["s1_cross_loss"] for x in rows)
        r["s1_ratio"] = cross / same if same > 0 else float("nan")
        r["s1_pass"] = fm.S1_RANGE[0] <= r["s1_ratio"] <= fm.S1_RANGE[1]
        by_seed = {}
        for x in rows:
            q = x["s2_extra_loss_by_quartile"]
            by_seed.setdefault(x["seed"], []).append(q[3] - q[0])
        diffs = [sum(v) / len(v) for v in by_seed.values()]
        r["s2_last_minus_first"] = sum(diffs) / len(diffs)
        r["s2_seeds_in_direction"] = sum(d > 0 for d in diffs)
        r["s2_pass"] = r["s2_last_minus_first"] > 0 and r["s2_seeds_in_direction"] >= 8
        r["s2_by_quartile"] = [sum(x["s2_extra_loss_by_quartile"][q] for x in rows) / len(rows)
                               for q in range(4)]
        r["foil_loss_after_list"] = sum(x["foil_loss_after_list"] for x in rows) / len(rows)
        r["pass_all"] = r["pass"] and r["s1_pass"] and r["s2_pass"]
    return out


def physiology_md(summary):
    L = ["# E11b physiology checks: a perirhinal module with recorded response sparseness", "",
         "Built by `scripts/make_e11b_table.py --physiology` from `results/e11b_physiology.json`. Background lists "
         "of seeds 400 to 409 (80 lists), no hippocampus. S1: cross-adaptation, loss of A's response after one "
         "viewing of an equally effective B over its loss after A, pooled over 25 pairs per list from initial "
         "weights; pass 0.17 to 0.47 (Sawamura, Orban and Vogels 2006). S2: repeats' extra loss over foils, "
         "last-studied quarter minus first-studied quarter; pass if positive on the mean and in at least 8 of 10 "
         "seeds (TE's direction, Meyer and Rust 2018). C1 and C2 as in E11.", "",
         "| Setting | S1 ratio | S1 | S2 last minus first (seeds > 0) | S2 | C1 suppressed | C1 | C2 drop at test | C2 | "
         "new drawing's loss after the list (not recorded) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for s, r in summary.items():
        L.append("| {} | {:.3f} | {} | {:+.4f} ({}/10) | {} | {:.1%} | {} | {:.2%} | {} | {:.3f} |".format(
            s, r["s1_ratio"], "pass" if r["s1_pass"] else "fail", r["s2_last_minus_first"],
            r["s2_seeds_in_direction"], "pass" if r["s2_pass"] else "fail", r["c1_suppressed_share"],
            "pass" if r["c1_pass"] else "fail", r["c2_drop_at_test"], "pass" if r["c2_pass"] else "fail",
            r["foil_loss_after_list"]))
    L += ["", "Repeats' extra loss over foils by study quarter, first-studied first:", ""]
    for s, r in summary.items():
        L.append("- {}: {}".format(s, ", ".join("{:+.4f}".format(v) for v in r["s2_by_quartile"])))
    L += ["", "| Setting | η | δ_cell | grand mean drop at an immediate repeat | active per drawing | largest one-viewing "
          "synaptic depression |", "|---|---|---|---|---|---|"]
    for s, r in summary.items():
        L.append("| {} | {:.4g} | {:.0%} | {:.2%} | {:.1%} | {:.1%} |".format(
            s, r["eta"], r["delta_cell"], r["immediate_drop_grand"], r["active_share_per_drawing"],
            r["largest_single_viewing_depression"]))
    return "\n".join(L) + "\n"


def scored_md(res):
    L = ["# E11b scored run: a perirhinal module with recorded response sparseness beside the E10 hippocampus", "",
         "Built by `scripts/make_e11b_table.py`. Evaluation lists of seeds 300 to 309, closer lures C1 to C5, P3, "
         "means over seeds ± one standard deviation. Hippocampal answers: R1 with E10's thresholds. Criteria set on "
         "E10's background lists (seeds 0 to 9). Physiology marks: S1, S2, C1, C2 from `results/e11b_physiology.md`.",
         "", "Alignment with E10's items: largest similarity difference {:.2g}. Prediction 6: largest difference "
         "{:.2g} over {} measures, {}.".format(res["alignment"], res["reproduction"]["largest_difference"],
                                               res["reproduction"]["measures_checked"],
                                               "held" if res["reproduction"]["held"] else "failed"), "",
         "## Every prediction in each cell", "",
         "| Setting | physiology (S1, S2, C1, C2) | cell | " + " | ".join(H) + " |",
         "|---|---|---|" + "---|" * len(H)]
    for s, cells in res["cells"].items():
        p = res["physiology"][s]
        marks = ", ".join("pass" if p[k] else "fail" for k in ("s1_pass", "s2_pass", "c1_pass", "c2_pass"))
        for key, c in cells.items():
            L.append("| {} | {} | {} | ".format(s, marks, key) + " | ".join(c["predictions"][h][0] for h in H) + " |")
    L += ["", "## Rates", "", "| Setting | cell | arm | " + " | ".join(MEASURES) + " |",
          "|---|---|---|" + "---|" * len(MEASURES)]
    first = next(iter(next(iter(res["cells"].values())).values()))
    L.append("| people | | | 0.403 | 0.476 | 0.083 | 0.812 | 0.026 | 0.786 | 0.360 |")
    L.append("| hippocampus alone | | | " + " | ".join(T.fmt_cell(first["scores"]["close"]["no_perirhinal"], k)
                                              for k in MEASURES) + " |")
    for s, cells in res["cells"].items():
        for key, c in cells.items():
            for arm in ("intact", "no_hippocampus", "ca1_partial"):
                L.append("| {} | {} | {} | ".format(s, key, T.ARM_NAMES[arm]) + " | ".join(
                    T.fmt_cell(c["scores"]["close"][arm], k) for k in MEASURES) + " |")
    L += ["", "## Details", ""]
    for s, cells in res["cells"].items():
        for key, c in cells.items():
            L.append("- **{}, {}**: ".format(s, key) + "; ".join(
                "{} {}: {}".format(h, v[0], v[1]) for h, v in c["predictions"].items()))
    L += ["", "## P3 alone and module logs", "", "| Setting | AUC repeats against foils | lures against foils | "
          "repeats against lures |", "|---|---|---|---|"]
    for s, a in res["auc"].items():
        v = a[READOUT]
        L.append("| {} | {:.3f} | {:.3f} | {:.3f} |".format(s, v["repeat-foil"], v["lure-foil"], v["repeat-lure"]))
    L += ["", "Familiarity cells' summed-rate drop from initial weights at test:", ""]
    for s, g in res["logs"].items():
        L.append("- {}: ".format(s) + ", ".join("{} {:.2%}".format(k, v) for k, v in g.items()))
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--physiology", action="store_true")
    args = ap.parse_args(argv)
    phys = json.loads((RESULTS / "e11b_physiology.json").read_text())
    psum = physiology_summary(phys)
    (RESULTS / "e11b_physiology.md").write_text(physiology_md(psum))
    if args.physiology:
        return psum
    bg = json.loads((RESULTS / "e11b_background.json").read_text())
    ev = json.loads((RESULTS / "e11b_evaluation.json").read_text())
    e10 = json.loads((RESULTS / fm.E10_FILE.format("evaluation")).read_text())
    cal = json.loads((RESULTS / "e10_candidates_calibration.json").read_text())
    e10_scores = json.loads((RESULTS / "e10_candidates_scores.json").read_text())
    settings = list(ev["settings"])
    crit = T.criteria(bg, settings)
    res = {"physiology": psum, "criteria": crit, "alignment": ev["alignment_max_diff"], "cells": {},
           "auc": {}, "logs": {}}
    for s in settings:
        res["cells"][s] = {}
        for rule in fm.RULES:
            for anchor in fm.ANCHORS:
                key = "rule {}, {} anchor".format(rule, anchor)
                sc = {w: T.score_cell(ev, e10, cal, s, READOUT, anchor, rule, w, crit) for w in T.SETS}
                pred = T.predictions(sc["close"], psum[s]["pass"])
                p = psum[s]
                pred["7"] = ("held" if p["s1_pass"] and not p["s2_pass"] else "failed",
                             "S1 {} (ratio {:.3f}), S2 {} (last minus first {:+.4f})".format(
                                 "pass" if p["s1_pass"] else "fail", p["s1_ratio"],
                                 "pass" if p["s2_pass"] else "fail", p["s2_last_minus_first"]))
                res["cells"][s][key] = {"scores": sc, "predictions": pred}
        res["auc"][s] = T.aucs(ev, e10, s)
        res["logs"][s] = T.module_logs(ev, e10, s)
    first = next(iter(res["cells"][settings[0]].values()))
    res["reproduction"] = T.reproduction(e10_scores, first["scores"]["close"])
    (RESULTS / "e11b.json").write_text(json.dumps(res))
    md = scored_md(res)
    old = RESULTS / "e11b.md"
    marker, nxt = "## Result\n", "## Every prediction in each cell"
    if old.is_file() and marker in old.read_text():
        text = old.read_text()
        md = md.replace(nxt, text[text.index(marker):text.index(nxt)] + nxt, 1)
    old.write_text(md)
    print("Wrote results/e11b.json and results/e11b.md")
    return res


if __name__ == "__main__":
    main()
