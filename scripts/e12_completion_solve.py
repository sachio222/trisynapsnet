"""E12: CA3 pattern completion as the source of false "old" answers to lures,
arithmetic on E10's scored candidate (cand_p0.30, evaluation seeds 300 to 309)
and E12's picture_lo hippocampus; no model run.

Per seed, on closer lures (C1 to C5) and the intact arm:
- R1 (CA1's returned code against the cue): where the "old" threshold sits in
  the lure distribution (in lure sds) and the shift of the lure distribution
  that would put 40% of lures above it;
- the threshold that would give p(old | lure) 0.40, and what it would do to
  repeats and foils (the decision rule against the signal);
- CA3 completion: the symmetric overlap of each lure's final CA3 state with its
  studied drawing's stored pattern, against the repeats', and the share of
  lures completed as closely as the median repeat or the 18.8th percentile.

Writes results/e12_completion_solve.json and results/e12_completion_solve.md.
"""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

RESULTS = REPO / "results"
TARGET = 0.40
FILES = {"E10 cand_p0.30": ("e10_evaluation_n128_d1_cand_p0.30.json", "e10_candidates_calibration.json", "cand_p0.30"),
         "E12 picture_lo": ("e12_evaluation_e12_lec_picture_lo.json", None, "e12_lec_picture_lo")}


def t64(v):
    return torch.tensor([float("nan") if x is None else x for x in v], dtype=torch.float64)


def above(x, thr):
    return (x > thr["old"]).double().mean().item() + thr["q_old"] * (x == thr["old"]).double().mean().item()


def per_seed(it, thr):
    t, lv = torch.tensor(it["types"]), torch.tensor(it["level"])
    r1 = t64(it["signal"]["r1"]["intact"])
    po = t64(it["ca3"]["intact"]["paired_overlap"])
    rep, foil, lure = r1[t == 0], r1[t == 2], r1[t == 3]
    out = {"p_old_lure": above(lure, thr), "p_old_repeat": above(rep, thr), "p_old_foil": above(foil, thr),
           "p_new_lure": (lure < thr["new"]).double().mean().item(),
           "lure_mean": lure.mean().item(), "lure_sd": lure.std().item(),
           "repeat_mean": rep.mean().item(), "foil_mean": foil.mean().item()}
    out["old_threshold_in_lure_sd"] = (thr["old"] - out["lure_mean"]) / out["lure_sd"]
    q60 = torch.quantile(lure, 1 - TARGET).item()
    out["shift_needed_lure_sd"] = (thr["old"] - q60) / out["lure_sd"]
    t40 = torch.quantile(lure, 1 - TARGET).item()
    out["rule_threshold_for_0.40"] = t40
    out["at_rule_threshold"] = {"p_old_repeat": (rep > t40).double().mean().item(),
                                "p_old_foil": (foil > t40).double().mean().item()}
    pr, pl = po[t == 0], po[t == 3]
    out["completion"] = {"repeat_median": pr.median().item(), "repeat_q188": torch.quantile(pr, 0.188).item(),
                         "lure_mean": pl.mean().item(), "lure_q90": torch.quantile(pl, 0.9).item(),
                         "lure_share_at_repeat_median": (pl >= pr.median()).double().mean().item(),
                         "lure_share_at_repeat_q188": (pl >= torch.quantile(pr, 0.188)).double().mean().item(),
                         "lure_share_over_half": (pl >= 0.5).double().mean().item(),
                         "by_level_mean": [po[(t == 3) & (lv == j)].mean().item() for j in range(1, 6)]}
    return out


def main():
    res = {}
    for name, (ev, cal, cond) in FILES.items():
        rec = json.loads((RESULTS / ev).read_text())
        if cal:
            thr = json.loads((RESULTS / cal).read_text())["conditions"][cond]["thresholds"]["r1"]["intact"]
        else:
            import importlib.util
            spec = importlib.util.spec_from_file_location("t12", REPO / "scripts" / "make_e12_table.py")
            T = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(T)
            hb = json.loads((RESULTS / "e12_background_e12_lec_picture_lo.json").read_text())
            thr = T.hippo_cal(hb, cond, None)["conditions"][cond]["thresholds"]["r1"]["intact"]
        rows = [per_seed(it, thr) for _, it in sorted(rec["per_seed"].items(), key=lambda x: int(x[0]))]

        def mean(f):
            v = torch.tensor([f(r) for r in rows], dtype=torch.float64)
            return [v.mean().item(), v.std().item()]
        res[name] = {"thresholds": thr, "per_seed": rows, "summary": {
            "p_old_lure": mean(lambda r: r["p_old_lure"]), "p_new_lure": mean(lambda r: r["p_new_lure"]),
            "old_threshold_in_lure_sd": mean(lambda r: r["old_threshold_in_lure_sd"]),
            "shift_needed_lure_sd": mean(lambda r: r["shift_needed_lure_sd"]),
            "rule_threshold": mean(lambda r: r["rule_threshold_for_0.40"]),
            "rule_p_old_repeat": mean(lambda r: r["at_rule_threshold"]["p_old_repeat"]),
            "rule_p_old_foil": mean(lambda r: r["at_rule_threshold"]["p_old_foil"]),
            "lure_mean": mean(lambda r: r["lure_mean"]), "lure_sd": mean(lambda r: r["lure_sd"]),
            "repeat_mean": mean(lambda r: r["repeat_mean"]), "foil_mean": mean(lambda r: r["foil_mean"]),
            "completion_repeat_median": mean(lambda r: r["completion"]["repeat_median"]),
            "completion_lure_mean": mean(lambda r: r["completion"]["lure_mean"]),
            "completion_lure_share_at_repeat_q188": mean(lambda r: r["completion"]["lure_share_at_repeat_q188"]),
            "completion_lure_share_over_half": mean(lambda r: r["completion"]["lure_share_over_half"]),
            "completion_by_level": [mean(lambda r, j=j: r["completion"]["by_level_mean"][j])[0] for j in range(5)]}}
    (RESULTS / "e12_completion_solve.json").write_text(json.dumps(res, indent=1))
    write_md(res)
    print(json.dumps({k: v["summary"] for k, v in res.items()}, indent=1))


def write_md(res):
    L = ["# CA3 completion against people's false \"old\" answers to lures", "",
         "Built by `scripts/e12_completion_solve.py` from the scored evaluation files (seeds 300 to 309, closer "
         "lures C1 to C5, intact hippocampus, no familiarity module); no model run. R1 is the cosine between the "
         "code CA1 returns and the cue's code. An answer is \"old\" above the old threshold and \"new\" below the new "
         "threshold, both set on background lists to people's p(old | repeat) 0.812 and p(new | foil) 0.820. "
         "Completion is the symmetric overlap of a lure's final CA3 state with its studied drawing's stored pattern.",
         "", "| | E10 cand_p0.30 | E12 picture_lo |", "|---|---|---|"]
    a, b = res["E10 cand_p0.30"]["summary"], res["E12 picture_lo"]["summary"]
    ta, tb = res["E10 cand_p0.30"]["thresholds"], res["E12 picture_lo"]["thresholds"]

    def row(label, k, f="{:.3f}"):
        L.append("| {} | {} ± {} | {} ± {} |".format(label, f.format(a[k][0]), f.format(a[k][1]), f.format(b[k][0]),
                                                     f.format(b[k][1])))
    L.append("| R1 old / new thresholds | {:.3f} / {:.3f} | {:.3f} / {:.3f} |".format(ta["old"], ta["new"], tb["old"],
                                                                                     tb["new"]))
    row("R1 mean, repeats", "repeat_mean")
    row("R1 mean, closer lures", "lure_mean")
    row("R1 sd, closer lures", "lure_sd")
    row("R1 mean, foils", "foil_mean")
    row("p(old \\| lure)", "p_old_lure")
    row("p(new \\| lure)", "p_new_lure")
    row("old threshold above the lure mean, in lure sd", "old_threshold_in_lure_sd", "{:.2f}")
    row("shift of the lure distribution for p(old \\| lure) 0.40, in lure sd", "shift_needed_lure_sd", "{:.2f}")
    row("threshold that gives p(old \\| lure) 0.40", "rule_threshold")
    row("... its p(old \\| repeat)", "rule_p_old_repeat")
    row("... its p(old \\| foil)", "rule_p_old_foil")
    row("CA3 completion, median repeat", "completion_repeat_median")
    row("CA3 completion, mean lure", "completion_lure_mean")
    row("lures completed at least as well as the 18.8th-percentile repeat", "completion_lure_share_at_repeat_q188")
    row("lures completed by half or more", "completion_lure_share_over_half")
    L.append("| completion by level C1 to C5 | {} | {} |".format(
        ", ".join("{:.3f}".format(x) for x in a["completion_by_level"]),
        ", ".join("{:.3f}".format(x) for x in b["completion_by_level"])))
    sep = (a["lure_mean"][0] - a["foil_mean"][0]) / a["lure_sd"][0]
    L += ["", "**Decision rule against signal.** Lowering E10's old threshold to {:.3f} would call 40% of lures old. "
          "It would also call {:.1%} of foils old (people 2.6%) and {:.1%} of repeats (people 81.2%). So a level change "
          "goes part of the way and overshoots on foils and repeats. People's pair of rates, 0.40 for lures and 0.026 "
          "for foils, means lure and foil answers sit z(0.40) − z(0.026) = 1.69 sd apart at the old criterion. E10's "
          "R1 puts lures {:.2f} lure sd above foils. The rest of the gap is in the signal: lures do not return the "
          "studied drawing's code. Only {:.1%} of E10's lures complete in CA3 as well as the 18.8th-percentile repeat "
          "(C1 completion averages {:.2f}, against a median repeat of {:.2f}). E12's layer II code lowers lure "
          "completion further (C1 {:.2f}).".format(
              a["rule_threshold"][0], a["rule_p_old_foil"][0], a["rule_p_old_repeat"][0], sep,
              a["completion_lure_share_at_repeat_q188"][0], a["completion_by_level"][0],
              a["completion_repeat_median"][0], b["completion_by_level"][0]), ""]
    rep, c1 = a["completion_repeat_median"][0], a["completion_by_level"][0]
    L += ["## Recorded CA3 completion for a changed input", "",
          "Arc catFISH in rats, in the model's overlap score (Vazdarjanova and Guzowski 2004, full text; "
          "`e12_sources.json`, group ca3_completion):", "",
          "| Epoch pair | CA3 | CA1 |", "|---|---|---|",
          "| same box twice (A/A) | 0.81 ± 0.03 | 0.76 ± 0.10 |",
          "| altered box (A/A′: objects swapped, rearranged, or the box moved to a new room) | about 0.60, by eye | about 0.47, by eye |",
          "| different room and box (A/B) | 0.02 ± 0.06 | 0.18 ± 0.08 |", "",
          "So CA3 keeps about 0.60 / 0.81 = 0.74 of its same-input overlap after a moderate change. CA1 keeps about "
          "0.62 of its own. Lee and colleagues 2004 and Neunuebel and Knierim 2014 point the same way: CA3 stays "
          "coherent with the original arrangement at cue mismatches where CA1 or DG do not (their correlation values "
          "are in figures only).", "",
          "In E10 a C1 lure's CA3 state overlaps the studied pattern by {:.2f}, against a median repeat of {:.2f}, "
          "so CA3 keeps {:.2f} of a repeat's completion. Recorded CA3 keeps about 0.74. With 2% of CA3 active, the "
          "symmetric overlap is close to the overlap score, so the two are on about the same scale. The input changes "
          "are not matched: an altered box and a distorted drawing are not the same size of change, and no "
          "source gives the entorhinal overlap of A/A′. So the comparison says only this: recorded CA3 completes a "
          "moderately changed input more fully than the model completes its most similar lure. The candidate cause is "
          "the completion signal, and its size is close to the gap found above (lures 0.87 sd above foils, people's "
          "rates imply 1.69). By the cheapest-check rule the next step is arithmetic on a CA3 completion "
          "parameter with a source-stated basis. None is in hand yet, so nothing is run.".format(c1, rep, c1 / rep), ""]
    (RESULTS / "e12_completion_solve.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
