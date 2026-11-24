"""E11 tables: physiology checks, familiarity criteria and scored predictions.

    python scripts/make_e11_table.py --physiology   # results/e11_physiology.md only
    python scripts/make_e11_table.py                # results/e11.json and results/e11.md

Inputs: results/e11_physiology.json, results/e11_background.json,
results/e11_evaluation.json (trisynapsnet.eval.familiarity), E10's files for
the hippocampus (results/e10_{background,evaluation}_n128_d1_cand_p0.30.json,
results/e10_candidates_calibration.json, results/e10_candidates_scores.json).
Protocol: docs/e11_protocol.md.
"""

import argparse
import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402

RESULTS = REPO / "results"
HIPPO = fm.HIPPOCAMPUS
SETS = ("close", "drawer")
ARMS = ("intact", "no_perirhinal", "no_hippocampus", "ca1_partial")
ARM_NAMES = {"intact": "intact", "no_perirhinal": "perirhinal module removed",
             "no_hippocampus": "hippocampus removed", "ca1_partial": "57% of CA1 removed"}
YOUNG = {"old_lure": 0.403, "similar_lure": 0.476, "rec": 0.786, "ldi": 0.360}
H1_LIMIT = 0.253
TYPES = ("repeat", "lure", "foil")


def floats(v):
    return torch.tensor([float("nan") if x is None else x for x in v], dtype=torch.float64)


# ---------------------------------------------------------------- physiology

def physiology_summary(phys):
    out = {}
    for s, cfg in phys["settings"].items():
        rows = phys["per_list"][s]
        by_seed = {}
        for r in rows:
            by_seed.setdefault(r["seed"], []).append(r)
        seed_drop = [sum(r["drop_at_test"] for r in v) / len(v) for v in by_seed.values()]
        mean = lambda k: sum(r[k] for r in rows) / len(rows)  # noqa: E731
        c1 = mean("suppressed_share")
        c2 = sum(seed_drop) / len(seed_drop)
        quart = {q: sum(r["drop_by_study_quartile"][q] for r in rows) / len(rows) for q in "1234"}
        out[s] = {
            "n_cells": cfg["n_cells"], "k_in": cfg["k_in"], "share": cfg["share"],
            "delta_cell": cfg["delta"], "eta": cfg["eta"], "immediate_drop_cell": cfg["drop"],
            "immediate_drop_grand": cfg["grand_mean_drop"],
            "c1_suppressed_share": c1,
            "c1_suppressed_share_of_all_cells": mean("suppressed_share_of_all_cells"),
            "responsive_share": mean("responsive_share"),
            "c1_pass": fm.SUPPRESSED_RANGE[0] <= c1 <= fm.SUPPRESSED_RANGE[1],
            "c2_drop_at_test": c2, "c2_seeds_positive": sum(d > 0 for d in seed_drop),
            "c2_pass": all(d > 0 for d in seed_drop) and c2 <= cfg["grand_mean_drop"],
            "drop_by_study_quartile": quart,
            "increased_share": mean("increased_share"),
            "active_share_per_drawing": mean("active_share_per_drawing"),
            "pairwise_correlation_mean": mean("pairwise_correlation_mean"),
            "pairwise_correlation_sd": mean("pairwise_correlation_sd"),
            "largest_single_viewing_depression": max(r["largest_single_viewing_depression"] for r in rows),
            "mean_plastic_weight_after_study": mean("mean_plastic_weight_after_study"),
            "lists": len(rows)}
        out[s]["pass"] = out[s]["c1_pass"] and out[s]["c2_pass"]
    return out


def physiology_md(summary):
    L = ["# E11 physiology checks: the perirhinal module against recorded repetition suppression", "",
         "Built by `scripts/make_e11_table.py --physiology` from `results/e11_physiology.json`. Background "
         "lists of seeds 400 to 409 (8 per seed, 80 lists), no hippocampus; η set on the study drawings of "
         "list 0 of each seed. C1: share of cells that respond to at least one studied drawing whose rate "
         "at test falls below their rate at study over the list's repeats (one-sided sign test, p < 0.05); "
         "pass 9.7% to 25%. C2: grand mean drop of the repeats' rates from study to test; pass if positive "
         "in every seed and no larger than the immediate-repeat grand mean drop.", "",
         "| Setting | cells | familiarity share | δ_cell | grand mean drop at an immediate repeat | C1 suppressed | "
         "C1 | C2 drop at test (seeds > 0) | C2 |",
         "|---|---|---|---|---|---|---|---|---|"]
    for s, r in summary.items():
        L.append("| {} | {:,} | {:.1%} | {:.0%} | {:.2%} | {:.1%} | {} | {:.2%} ({}/10) | {} |".format(
            s, r["n_cells"], r["share"], r["delta_cell"], r["immediate_drop_grand"],
            r["c1_suppressed_share"], "pass" if r["c1_pass"] else "fail", r["c2_drop_at_test"],
            r["c2_seeds_positive"], "pass" if r["c2_pass"] else "fail"))
    L += ["", "Reported without a pass rule:", "",
          "| Setting | η | responsive cells | active per drawing | increases | pairwise correlation (sd) | "
          "largest one-viewing synaptic depression | mean plastic weight after study | drop at test by study "
          "quartile (first to last) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for s, r in summary.items():
        L.append("| {} | {:.4g} | {:.1%} | {:.1%} | {:.2%} | {:.3f} ({:.3f}) | {:.1%} | {:.4f} | {} |".format(
            s, r["eta"], r["responsive_share"], r["active_share_per_drawing"], r["increased_share"],
            r["pairwise_correlation_mean"], r["pairwise_correlation_sd"],
            r["largest_single_viewing_depression"], r["mean_plastic_weight_after_study"],
            ", ".join("{:.2%}".format(r["drop_by_study_quartile"][q]) for q in "1234")))
    L += ["", "Recorded values for comparison: changing cells after one viewing 9.7% (Fahy, Riches and Brown "
          "1993, of responsive cells) to 25% (Bogacz and Brown 2003); increases under 1% (Xiang and Brown "
          "1998); pairwise correlation between distant perirhinal cells 0.05, sd 0.313 (Erickson and "
          "colleagues 2000, as Bogacz and Brown 2003 report it); grand mean drop in TE at an immediate "
          "repeat 11% (Meyer and Rust 2018)."]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- scoring

def lure_set(types, level, similarity, which, edges):
    types = torch.as_tensor(types)
    if which == "drawer":
        keep = types < 3
        bins = bh.bin_of(floats(similarity), edges)
        return types, bins, keep
    keep = types != 1
    return torch.where(types == 3, torch.ones_like(types), types), torch.as_tensor(level), keep


def rates_from(P, types, bins, keep):
    P, types, bins = P[keep], types[keep], bins[keep]
    out = {}
    for t, name in enumerate(TYPES):
        m = P[types == t].mean(dim=0)
        out[name] = {"old": m[0].item(), "similar": m[1].item(), "new": m[2].item()}
    lv = sorted(set(bins[types == 1].tolist()))
    out["by_level"] = {"old": [P[(types == 1) & (bins == b), 0].mean().item() for b in lv],
                       "similar": [P[(types == 1) & (bins == b), 1].mean().item() for b in lv]}
    out["rec"] = out["repeat"]["old"] - out["foil"]["old"]
    out["ldi"] = out["lure"]["similar"] - out["foil"]["similar"]
    return out


def hippocampal_answers(items, arm, thr):
    n = len(items["types"])
    if arm == "no_hippocampus":
        R = torch.zeros(n, 3, dtype=torch.float64)
        R[:, 2] = 1.0
        return R
    sig = "ca1_partial" if arm == "ca1_partial" else "intact"
    return bh.respond(floats(items["signal"]["r1"][sig]), thr)


def answers(e10_items, f, arm, hthr, fthr, rule):
    R = hippocampal_answers(e10_items, arm, hthr)
    if arm == "no_perirhinal" or f is None:
        return R
    return fm.combine(R, fm.p_pass(f, fthr), rule)


def criteria(background, settings):
    """theta_F per setting, readout and anchor, from E10's background lists."""
    out = {}
    for s in settings:
        out[s] = {}
        for k in pr.READOUTS:
            types = torch.cat([torch.tensor(v["types"]) for v in background["per_seed"].values()])
            f = torch.cat([floats(v["f"][s][k]) for v in background["per_seed"].values()])
            out[s][k] = {a: fm.criterion(f[types == 0], f[types == 2], a) for a in fm.ANCHORS}
    return out


def summarise(vals):
    t = torch.tensor(vals, dtype=torch.float64)
    return {"mean": t.mean().item(), "std": t.std().item() if len(t) > 1 else 0.0, "values": vals}


def flat(r):
    out = {"rec": r["rec"], "ldi": r["ldi"]}
    for t in TYPES:
        for a in ("old", "similar", "new"):
            out["{} {}".format(t, a)] = r[t][a]
    for a in ("old", "similar"):
        for j, v in enumerate(r["by_level"][a]):
            out["lure {} L{}".format(a, j + 1)] = v
    return out


def score_cell(evaluation, e10, cal, setting, readout, anchor, rule, which, fthr_all):
    edges = cal["bin_edges"]
    hthr = cal["conditions"][HIPPO]["thresholds"]["r1"]["intact"]
    out = {arm: [] for arm in ARMS}
    for seed in sorted(evaluation["per_seed"], key=int):
        ev, hi = evaluation["per_seed"][seed], e10["per_seed"][seed]
        types, bins, keep = lure_set(hi["types"], hi["level"], hi["similarity"], which, edges)
        f = floats(ev["f"][setting][readout]) if setting else None
        fthr = fthr_all[setting][readout][anchor] if setting else None
        for arm in ARMS:
            P = answers(hi, f, arm, hthr, fthr, rule)
            out[arm].append(flat(rates_from(P, types, bins, keep)))
    return {arm: {k: summarise([p[k] for p in v]) for k in v[0]} for arm, v in out.items()}


def m(s, k):
    return s[k]["mean"]


def verdict(alt, null):
    return "supported" if alt else ("falsified" if null else "weakened")


def sign_test(k, n):
    """Two-sided sign test: k of n seeds with the predicted sign."""
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(max(k, n - k), n + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def per_seed_diff(a, b, k):
    return [x - y for x, y in zip(a[k]["values"], b[k]["values"])]


def predictions(sc, phys_pass):
    """H1 to H5 for one scored cell (closer lures)."""
    I, P = sc["intact"], sc["no_perirhinal"]
    out = {}
    o = m(I, "lure old")
    out["H1"] = (verdict(abs(o - YOUNG["old_lure"]) <= 0.15, o < H1_LIMIT),
                 "p(old | lure) {:.3f} (people 0.403; hippocampus alone {:.3f})".format(o, m(P, "lure old")))
    rec, ldi, fo = m(I, "rec"), m(I, "ldi"), m(I, "foil old")
    alt = abs(rec - YOUNG["rec"]) <= 0.10 and abs(ldi - YOUNG["ldi"]) <= 0.10 and fo <= 0.10
    null = rec < m(P, "rec") - 0.10 or ldi < m(P, "ldi") - 0.10
    out["H2"] = (verdict(alt, null), "REC {:.3f} (0.786; alone {:.3f}), LDI {:.3f} (0.360; alone {:.3f}), "
                 "p(old | foil) {:.3f}".format(rec, m(P, "rec"), ldi, m(P, "ldi"), fo))
    lv = [m(I, "lure old L{}".format(j)) for j in range(1, 6)]
    out["H3"] = (verdict(fm.falls(lv), lv[0] <= lv[-1]),
                 "p(old | lure) C1 to C5 " + ", ".join("{:.3f}".format(x) for x in lv))
    d_l = per_seed_diff(I, P, "lure old")
    d_r = per_seed_diff(I, P, "repeat old")
    ml, mr = sum(d_l) / len(d_l), sum(d_r) / len(d_r)
    out["H4"] = (verdict(ml > 0.05 and mr > 0.05, ml <= 0.05 and mr <= 0.05),
                 "removing the module lowers p(old | lure) by {:.3f} ({}/10 seeds, p = {:.3g}) and "
                 "p(old | repeat) by {:.3f} ({}/10, p = {:.3g})".format(
                     ml, sum(x > 0 for x in d_l), sign_test(sum(x > 0 for x in d_l), len(d_l)),
                     mr, sum(x > 0 for x in d_r), sign_test(sum(x > 0 for x in d_r), len(d_r))))
    for arm, label in (("no_hippocampus", "H5 (hippocampus removed)"), ("ca1_partial", "H5 (57% of CA1 removed)")):
        L = sc[arm]
        fall_o = per_seed_diff(I, L, "lure old")
        fall_s = per_seed_diff(I, L, "lure similar")
        fo_, fs_ = sum(fall_o) / len(fall_o), sum(fall_s) / len(fall_s)
        out[label] = (verdict(fo_ <= 0.05 and fs_ > 0.10, fo_ > 0.05),
                      "p(old | lure) {:.3f} against {:.3f} intact (fall {:+.3f}); p(similar | lure) falls by "
                      "{:.3f} ({}/10 seeds); p(new | lure) {:.3f}".format(
                          m(L, "lure old"), o, fo_, fs_, sum(x > 0 for x in fall_s), m(L, "lure new")))
    out["7"] = ("held" if phys_pass else "failed", "physiology checks C1 and C2")
    return out


def reproduction(e10_scores, none_cell):
    """Prediction 6: the module removed against E10's scored result."""
    ref = e10_scores["fixed"][HIPPO]["r1 close"]["intact"]
    mine = none_cell["no_perirhinal"]
    keys = {"rec": "rec", "ldi": "ldi"}
    for t in TYPES:
        for a in ("old", "similar", "new"):
            keys["{} {}".format(t, a)] = "rates {} {}".format(t, a)
    worst, checked = 0.0, 0
    for k, rk in keys.items():
        if rk in ref:
            worst = max(worst, abs(m(mine, k) - ref[rk]["mean"]))
            checked += 1
    return {"largest_difference": worst, "measures_checked": checked, "held": checked > 0 and worst < 1e-9}


def auc(a, b):
    a, b = a[:, None], b[None, :]
    return ((a > b).double().mean() + 0.5 * (a == b).double().mean()).item()


def aucs(evaluation, e10, setting):
    out = {}
    for k in pr.READOUTS:
        per = {"repeat-foil": [], "lure-foil": [], "repeat-lure": []}
        for seed in sorted(evaluation["per_seed"], key=int):
            t = torch.tensor(e10["per_seed"][seed]["types"])
            f = floats(evaluation["per_seed"][seed]["f"][setting][k])
            r, l, fo = f[t == 0], f[t == 3], f[t == 2]
            per["repeat-foil"].append(auc(r, fo))
            per["lure-foil"].append(auc(l, fo))
            per["repeat-lure"].append(auc(r, l))
        out[k] = {p: sum(v) / len(v) for p, v in per.items()}
    return out


def module_logs(evaluation, e10, setting):
    """Familiarity cells' drop from initial weights, by item type and level."""
    acc = {}
    for seed in evaluation["per_seed"]:
        ev, hi = evaluation["per_seed"][seed], e10["per_seed"][seed]
        t, lv = torch.tensor(hi["types"]), torch.tensor(hi["level"])
        a, n = floats(ev["f"][setting]["fam_after"]), floats(ev["f"][setting]["fam_naive"])
        groups = {"repeat": t == 0, "other-drawer lure": t == 1, "foil": t == 2}
        for j in range(1, 6):
            groups["C{}".format(j)] = (t == 3) & (lv == j)
        for g, sel in groups.items():
            acc.setdefault(g, []).append(1 - a[sel].sum().item() / n[sel].sum().item())
    return {g: sum(v) / len(v) for g, v in acc.items()}


# ---------------------------------------------------------------- tables

def fmt_cell(s, k):
    return "{:.3f} ± {:.3f}".format(s[k]["mean"], s[k]["std"])


def scored_md(res):
    L = ["# E11 scored run: a perirhinal familiarity module beside the E10 hippocampus", "",
         "Built by `scripts/make_e11_table.py` from `results/e11_evaluation.json`, `results/e11_background.json`, "
         "`results/e11_physiology.json` and E10's `cand_p0.30` files. Evaluation lists of seeds 300 to 309, "
         "closer lures C1 to C5 unless marked, means over seeds ± one standard deviation. Hippocampal answers: "
         "R1 with E10's thresholds for every arm. Familiarity criteria θ_F set on E10's background lists "
         "(seeds 0 to 9) on repeats (anchor 0.812 old) or foils (anchor 0.026 old), never on lures.", ""]
    L += ["Alignment with E10's items: largest similarity difference {:.2g}. Prediction 6 (module removed equals "
          "E10's score): largest difference {:.2g} over {} measures, {}.".format(
              res["alignment"], res["reproduction"]["largest_difference"],
              res["reproduction"]["measures_checked"], "held" if res["reproduction"]["held"] else "failed"), ""]
    L += ["## Anchored module: every prediction in each cell", "",
          "| Cell (rule, anchor, readout) | H1 | H2 | H3 | H4 | H5 (hippocampus removed) | H5 (57% of CA1) |",
          "|---|---|---|---|---|---|---|"]
    for key, c in res["cells"]["anchor"].items():
        p = c["predictions"]
        L.append("| {} | {} | {} | {} | {} | {} | {} |".format(
            key, *[p[h][0] for h in ("H1", "H2", "H3", "H4", "H5 (hippocampus removed)",
                                     "H5 (57% of CA1 removed)")]))
    L += ["", "## Anchored module: rates", "",
          "| Cell | p(old \\| lure) | p(similar \\| lure) | p(new \\| lure) | p(old \\| repeat) | p(old \\| foil) | REC | LDI |",
          "|---|---|---|---|---|---|---|---|",
          "| people (ages 20 to 39) | 0.403 | 0.476 | 0.083 | 0.812 | 0.026 | 0.786 | 0.360 |"]
    first = next(iter(res["cells"]["anchor"].values()))
    P = first["scores"]["close"]["no_perirhinal"]
    L.append("| hippocampus alone | " + " | ".join(fmt_cell(P, k) for k in (
        "lure old", "lure similar", "lure new", "repeat old", "foil old", "rec", "ldi")) + " |")
    for key, c in res["cells"]["anchor"].items():
        I = c["scores"]["close"]["intact"]
        L.append("| {} | ".format(key) + " | ".join(fmt_cell(I, k) for k in (
            "lure old", "lure similar", "lure new", "repeat old", "foil old", "rec", "ldi")) + " |")
    L += ["", "## Anchored module: lesion arms", "",
          "| Cell | arm | p(old \\| lure) | p(similar \\| lure) | p(new \\| lure) | p(old \\| repeat) | p(old \\| foil) | REC | LDI |",
          "|---|---|---|---|---|---|---|---|---|"]
    for key, c in res["cells"]["anchor"].items():
        for arm in ("no_hippocampus", "ca1_partial"):
            S = c["scores"]["close"][arm]
            L.append("| {} | {} | ".format(key, ARM_NAMES[arm]) + " | ".join(fmt_cell(S, k) for k in (
                "lure old", "lure similar", "lure new", "repeat old", "foil old", "rec", "ldi")) + " |")
    L += ["", "## Anchored module: details of each prediction", ""]
    for key, c in res["cells"]["anchor"].items():
        L.append("- **{}**: ".format(key) + "; ".join("{} {}: {}".format(h, v[0], v[1])
                                                     for h, v in c["predictions"].items()))
    L += ["", "## Range settings (reported, no separate verdicts)", "",
          "| Setting | cell | physiology | H1 | H2 | H3 | H4 | H5 (removed) | H5 (CA1) | p(old \\| lure) | REC | LDI |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for s, cells in res["cells"].items():
        if s == "anchor":
            continue
        for key, c in cells.items():
            p, I = c["predictions"], c["scores"]["close"]["intact"]
            L.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} | {:.3f} | {:.3f} | {:.3f} |".format(
                s, key, "pass" if res["physiology"][s]["pass"] else "fail",
                *[p[h][0] for h in ("H1", "H2", "H3", "H4", "H5 (hippocampus removed)",
                                    "H5 (57% of CA1 removed)")],
                m(I, "lure old"), m(I, "rec"), m(I, "ldi")))
    L += ["", "## Other-drawer lures (reported)", "",
          "| Cell | p(old \\| lure) | p(similar \\| lure) | REC | LDI |", "|---|---|---|---|---|"]
    for key, c in res["cells"]["anchor"].items():
        I = c["scores"]["drawer"]["intact"]
        L.append("| {} | {} |".format(key, " | ".join(fmt_cell(I, k) for k in
                                                      ("lure old", "lure similar", "rec", "ldi"))))
    L += ["", "## Familiarity signal alone (item 22) and module logs (item 23)", "",
          "| Setting | readout | AUC repeats against foils | lures against foils | repeats against lures |",
          "|---|---|---|---|---|"]
    for s, a in res["auc"].items():
        for k, v in a.items():
            L.append("| {} | {} | {:.3f} | {:.3f} | {:.3f} |".format(
                s, k.upper(), v["repeat-foil"], v["lure-foil"], v["repeat-lure"]))
    L += ["", "Familiarity cells' summed-rate drop from initial weights at test:", ""]
    for s, g in res["logs"].items():
        L.append("- {}: ".format(s) + ", ".join("{} {:.2%}".format(k, v) for k, v in g.items()))
    L += ["", "Familiarity criteria (θ_F, tie share q) from background lists:", ""]
    for s, c in res["criteria"].items():
        L.append("- {}: ".format(s) + "; ".join("{} {} {:.6g} (q {:.2f})".format(
            k.upper(), a, c[k][a]["theta"], c[k][a]["q"]) for k in pr.READOUTS for a in fm.ANCHORS))
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--physiology", action="store_true", help="physiology table only")
    args = ap.parse_args(argv)
    phys = json.loads((RESULTS / "e11_physiology.json").read_text())
    psum = physiology_summary(phys)
    (RESULTS / "e11_physiology.md").write_text(physiology_md(psum))
    if args.physiology:
        print(json.dumps({s: {k: v for k, v in r.items() if k in ("c1_suppressed_share", "c1_pass",
                                                                    "c2_drop_at_test", "c2_pass")}
                          for s, r in psum.items()}, indent=1))
        return psum
    bg = json.loads((RESULTS / "e11_background.json").read_text())
    ev = json.loads((RESULTS / "e11_evaluation.json").read_text())
    e10 = json.loads((RESULTS / fm.E10_FILE.format("evaluation")).read_text())
    cal = json.loads((RESULTS / "e10_candidates_calibration.json").read_text())
    e10_scores = json.loads((RESULTS / "e10_candidates_scores.json").read_text())
    settings = list(ev["settings"])
    crit = criteria(bg, settings)
    res = {"physiology": psum, "criteria": crit, "alignment": ev["alignment_max_diff"], "cells": {},
           "auc": {}, "logs": {}}
    for s in settings:
        res["cells"][s] = {}
        for rule in fm.RULES:
            for anchor in fm.ANCHORS:
                for k in pr.READOUTS:
                    key = "rule {}, {} anchor, {}".format(rule, anchor, k.upper())
                    sc = {w: score_cell(ev, e10, cal, s, k, anchor, rule, w, crit) for w in SETS}
                    res["cells"][s][key] = {"scores": sc,
                                            "predictions": predictions(sc["close"], psum[s]["pass"])}
        res["auc"][s] = aucs(ev, e10, s)
        res["logs"][s] = module_logs(ev, e10, s)
    first = next(iter(res["cells"]["anchor"].values()))
    res["reproduction"] = reproduction(e10_scores, first["scores"]["close"])
    (RESULTS / "e11.json").write_text(json.dumps(res))
    md = scored_md(res)
    old = RESULTS / "e11.md"
    marker, nxt = "## Result\n", "## Anchored module: every prediction in each cell"
    if old.is_file() and marker in old.read_text():
        # keep the hand-written result section across rebuilds
        text = old.read_text()
        block = text[text.index(marker):text.index(nxt)]
        md = md.replace(nxt, block + nxt, 1)
    old.write_text(md)
    print("Wrote results/e11.json and results/e11.md")
    return res


if __name__ == "__main__":
    main()
