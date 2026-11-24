"""E12 lure-overlap solve, arithmetic on files already written (no model run).

1. The layer II lure-source overlap the module needs for p(old | lure) about
   0.40 at the foil anchor (p(old | foil) 0.026), from the picture_lo module's
   own signals on evaluation lists: the lure shift, in foil standard deviations,
   against the lure-source overlap of each closer-lure level (and repeats at 1,
   foils at the unrelated overlap), fitted per seed.
2. The lure-source overlap of the per-cycle code (event_lo, event_hi) from the
   two-stage solve, stated before their scores are read.
3. A threshold map, checked against the simulated stages: a stage holding share
   p turns an input pair overlap rho into
       phi(rho, p) = (P(X > t, Y > t) - p^2) / (p (1 - p)),  t = z(1 - p),
   for drive pairs that are bivariate normal with correlation rho (a stage's
   active-input counts correlate across cells by the input pair's overlap).
   It gives, per candidate cause, the value that would be needed.

Inputs: results/e12_fam_evaluation_picture_lo.json, results/e12_two_stage_solve.json,
results/e12_backward_solve.json. Writes results/e12_lure_overlap_solve.json and
results/e12_lure_overlap_solve.md.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402

RESULTS = REPO / "results"
TARGET_LURE_OLD = 0.40
P_FOIL = fm.P_OLD_FOIL
N01 = torch.distributions.Normal(0.0, 1.0)


def z(p):
    return N01.icdf(torch.tensor(float(p), dtype=torch.float64)).item()


def both_above(t, rho, n=20001):
    """P(X > t, Y > t) for a standard bivariate normal with correlation rho."""
    if rho >= 1.0:
        return 1.0 - N01.cdf(torch.tensor(t, dtype=torch.float64)).item()
    x = torch.linspace(t, t + 12.0, n, dtype=torch.float64)
    pdf = torch.exp(N01.log_prob(x))
    tail = 1.0 - torch.special.ndtr((t - rho * x) / math.sqrt(1.0 - rho * rho))
    return torch.trapezoid(pdf * tail, x).item()


def phi(rho, p):
    t = z(1.0 - p)
    return (both_above(t, rho) - p * p) / (p * (1.0 - p))


def inverse(target, p, lo=0.0, hi=0.999999):
    """rho with phi(rho, p) = target, by bisection (phi rises with rho)."""
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if phi(mid, p) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def chain(rho, shares):
    for p in shares:
        rho = phi(rho, p)
    return rho


def module_need(fam, setting, readout, overlaps, unrelated):
    """Per seed: the lure shift per level in foil sds, a line through
    (unrelated, 0), the five levels and (1, repeat shift), and the overlap at
    which the shift gives p(old | lure) = 0.40 at the foil anchor."""
    out = []
    for seed in sorted(fam["per_seed"], key=int):
        it = fam["per_seed"][seed]
        t = torch.tensor(it["types"])
        lv = torch.tensor(it["level"])
        f = torch.tensor(it["f"][setting][readout], dtype=torch.float64)
        foil = f[t == 2]
        mu, sd = foil.mean().item(), foil.std().item()
        thr, q = bh.threshold_for(foil, P_FOIL, above=True)
        # shift d at which 40% of a lure distribution shaped like the foils passes
        lo, hi = 0.0, 20.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if (foil + mid * sd > thr).double().mean().item() < TARGET_LURE_OLD:
                lo = mid
            else:
                hi = mid
        need_shift = 0.5 * (lo + hi)
        xs = [unrelated, 1.0]
        ys = [0.0, (f[t == 0].mean().item() - mu) / sd]
        levels = []
        for j in range(1, 6):
            s = (f[(t == 3) & (lv == j)].mean().item() - mu) / sd
            levels.append(s)
            xs.append(overlaps[j - 1])
            ys.append(s)
        X, Y = torch.tensor(xs, dtype=torch.float64), torch.tensor(ys, dtype=torch.float64)
        slope = ((X - X.mean()) * (Y - Y.mean())).sum() / ((X - X.mean()) ** 2).sum()
        icpt = Y.mean() - slope * X.mean()
        need = ((need_shift - icpt) / slope).item()
        out.append({"seed": int(seed), "need_shift_foil_sd": need_shift, "repeat_shift": ys[1],
                    "lure_shift_by_level": levels, "slope": slope.item(), "intercept": icpt.item(),
                    "needed_lure_overlap": need})
    needs = torch.tensor([r["needed_lure_overlap"] for r in out])
    return {"per_seed": out, "needed_mean": needs.mean().item(), "needed_sd": needs.std().item(),
            "need_shift_mean": sum(r["need_shift_foil_sd"] for r in out) / len(out),
            "lure_shift_C1_mean": sum(r["lure_shift_by_level"][0] for r in out) / len(out),
            "repeat_shift_mean": sum(r["repeat_shift"] for r in out) / len(out)}


def main():
    ts = json.loads((RESULTS / "e12_two_stage_solve.json").read_text())
    bs = json.loads((RESULTS / "e12_backward_solve.json").read_text())
    fam = json.loads((RESULTS / "e12_fam_evaluation_picture_lo.json").read_text())
    pic = ts["lec"]["picture|710|0.3559635789168586"]
    lo_over = [pic["lure"][str(j)] for j in range(1, 6)]
    res = {"inputs": {"vision_unrelated": bs["input"]["score"], "vision_lure": bs["input"]["lure"],
                      "layer2_picture_lo_unrelated": pic["score"], "layer2_picture_lo_lure": pic["lure"]}}
    # 1. module need
    res["module_need"] = {k: module_need(fam, "s20", k, lo_over, pic["score"]) for k in ("p1", "p2", "p3")}
    # the familiarity cells' mean rate by item type, with initial weights and after study
    rates = {}
    for key in ("fam_naive", "fam_after"):
        rows = []
        for it in fam["per_seed"].values():
            t = torch.tensor(it["types"])
            lv = torch.tensor(it["level"])
            x = torch.tensor(it["f"]["s20"][key], dtype=torch.float64)
            rows.append([x[t == 0].mean().item(), x[t == 2].mean().item(), x[(t == 3) & (lv == 1)].mean().item(),
                         x[(t == 3) & (lv == 5)].mean().item()])
        rates[key] = dict(zip(("repeat", "foil", "C1", "C5"), torch.tensor(rows).mean(0).tolist()))
    res["familiarity_rates"] = rates
    # 2. per-cycle lure overlap (stated before the event scores)
    res["event_prediction"] = {}
    for end, key in (("event_lo", "cycle|710|0.0275"), ("event_hi", "cycle|710|0.075")):
        r = ts["lec"][key]
        res["event_prediction"][end] = {"unrelated": r["score"], "lure": r["lure"],
                                        "union_unrelated": ts["lec"][
                                            "picture|710|0.3559635789168586" if end == "event_lo"
                                            else "picture|710|0.6988057880877978"]["score"]}
    # 3. threshold map against the simulations
    W = ts["windows"]
    sims = {"single stage, 7.5%, k 400": (bs["input"]["score"], [0.075], bs["points"]["400|0.075"]["per_drawing"]["score"]),
            "single stage, 7.5%, k 400, C1 lure": (bs["input"]["lure"]["1"], [0.075],
                                                   bs["points"]["400|0.075"]["per_drawing"]["lure"]["1"]),
            "two stages, picture_lo": (bs["input"]["score"], [W["picture"]["prh"], W["picture"]["lec"][0]],
                                       pic["score"]),
            "two stages, picture_lo, C1 lure": (bs["input"]["lure"]["1"], [W["picture"]["prh"], W["picture"]["lec"][0]],
                                                pic["lure"]["1"]),
            "two stages, cycle_lo": (bs["input"]["score"], [W["cycle"]["prh"], W["cycle"]["lec"][0]],
                                     ts["lec"]["cycle|710|0.0275"]["score"]),
            "two stages, cycle_lo, C1 lure": (bs["input"]["lure"]["1"], [W["cycle"]["prh"], W["cycle"]["lec"][0]],
                                              ts["lec"]["cycle|710|0.0275"]["lure"]["1"])}
    res["map_check"] = {k: {"input": a, "shares": s, "arithmetic": chain(a, s), "simulated": sim}
                        for k, (a, s, sim) in sims.items()}
    # 4. per candidate cause: what each would need
    need = res["module_need"]["p3"]["needed_mean"]
    shares = [W["picture"]["prh"], W["picture"]["lec"][0]]
    rows = {}
    # (a) the vision code's own lure overlap, both stages kept
    rows["vision code lure overlap (two stages, picture_lo)"] = {
        "needed": inverse(inverse(need, shares[1]), shares[0]), "in_use": bs["input"]["lure"]["1"]}
    # (b) no perirhinal stage: one stage at the share that keeps unrelated overlap 0.15
    one = None
    for p in [x / 1000.0 for x in range(10, 700, 5)]:
        if abs(phi(bs["input"]["score"], p) - pic["score"]) < 0.004:
            one = p
            break
    rows["one stage (no perirhinal stage)"] = {
        "share_for_unrelated_0.155": one, "lure_C1_arithmetic": phi(bs["input"]["lure"]["1"], one) if one else None,
        "needed": need}
    # (c) random in-degree: simulated single stage, per in-degree, at the share nearest unrelated 0.155
    best = {}
    for key, r in bs["points"].items():
        k, p = key.split("|")
        d = abs(r["per_drawing"]["score"] - pic["score"])
        if k not in best or d < best[k][0]:
            best[k] = (d, float(p), r["per_drawing"]["score"], r["per_drawing"]["lure"]["1"])
    rows["in-degree of a random stage (simulated, one stage)"] = {
        k: {"share": v[1], "unrelated": v[2], "lure_C1": v[3]} for k, v in sorted(best.items(), key=lambda x: int(x[0]))}
    # (d) a stage that keeps a pair's drive correlation: the lure drive correlation needed into layer II
    rows["drive correlation into layer II needed (picture_lo share)"] = {"needed": inverse(need, shares[1]),
                                                                          "in_use_prh_output_C1": None}
    res["causes"] = rows
    (RESULTS / "e12_lure_overlap_solve.json").write_text(json.dumps(res, indent=1))
    write_md(res)
    print(json.dumps({k: res[k] for k in ("map_check", "causes")}, indent=1)[:4000])
    print(json.dumps({k: {kk: v[kk] for kk in ("needed_mean", "needed_sd", "need_shift_mean", "lure_shift_C1_mean",
                                               "repeat_shift_mean")} for k, v in res["module_need"].items()}, indent=1))


def write_md(r):
    mn = r["module_need"]
    ep = r["event_prediction"]
    L = ["# Familiarity needs similar drawings to stay similar, and the measured layer II keeps too little of it",
         "", "Built by `scripts/e12_lure_overlap_solve.py` on files already written; no model run. Written on "
         "2026-11-24, after the picture_lo scored run and before any event_lo or event_hi score was read.", "",
         "At picture_lo the module called 0.4% to 2.3% of closer lures old in every foil-anchored cell (people 40.3%). "
         "Layer II lowered the overlap between unrelated drawings from the vision code's {:.3f} to {:.3f}, but it also "
         "lowered a C1 lure's overlap with its studied drawing from {:.3f} to {:.3f}. This file works out how much "
         "lure overlap the module would need, what the per-cycle code will give, and which part of the chain removes it."
         .format(r["inputs"]["vision_unrelated"], r["inputs"]["layer2_picture_lo_unrelated"],
                 r["inputs"]["vision_lure"]["1"], r["inputs"]["layer2_picture_lo_lure"]["1"]), "",
         "## 1. The lure overlap the module needs", "",
         "For each evaluation seed, the familiarity signal of each closer-lure level is expressed as a shift from the "
         "foils' mean in foil standard deviations. A line is fitted through foils (at the unrelated overlap, shift 0), "
         "the five lure levels (at their layer II overlaps from the two-stage solve) and repeats (overlap 1). The "
         "needed shift is the one at which 40% of a lure distribution shaped like the foils passes the foil-anchored "
         "criterion (2.6% of foils old).", "",
         "| Readout | Needed shift (foil sd) | C1 shift now | Repeat shift | Needed layer II lure overlap, mean ± sd over seeds |",
         "|---|---|---|---|---|"]
    for k, v in mn.items():
        L.append("| {} | {:.2f} | {:.2f} | {:.2f} | {:.3f} ± {:.3f} |".format(
            k.upper(), v["need_shift_mean"], v["lure_shift_C1_mean"], v["repeat_shift_mean"], v["needed_mean"],
            v["needed_sd"]))
    fr = r["familiarity_rates"]
    L += ["", "| Familiarity cells' mean rate | repeat | foil | C1 lure | C5 lure |", "|---|---|---|---|---|"]
    for k, lab in (("fam_naive", "initial weights"), ("fam_after", "after the list")):
        v = fr[k]
        L.append("| {} | {:.3f} | {:.3f} | {:.3f} | {:.3f} |".format(lab, v["repeat"], v["foil"], v["C1"], v["C5"]))
    L += ["", "After one list, a never-seen foil keeps only {:.0%} of its initial response. Repeats keep {:.0%}. "
          "Closer lures keep slightly more than foils, so the module rates them less familiar than drawings never "
          "seen (C1 shift −0.47 foil sd in P3). Most of the depression is shared by every drawing, as E11b found "
          "with the vision code, and it is larger here. An item's loss then tracks how much it overlaps the whole "
          "studied list more than how much it overlaps its own source. The distorted lures share less of that common "
          "part. The line in the table above takes the lure levels at face value, so its needed overlap mixes the two "
          "effects: overlap with the source and overlap with the whole list.".format(
              fr["fam_after"]["foil"] / fr["fam_naive"]["foil"], fr["fam_after"]["repeat"] / fr["fam_naive"]["repeat"])]
    L += ["", "C1 lures now overlap their studied drawing by {:.3f} in layer II. With the unrelated overlap held at "
          "{:.3f}, the module would need about {:.2f} (P3). That is about two thirds of the way from unrelated drawings "
          "to an exact repeat, against the vision code's 0.70 at a 0.37 unrelated overlap.".format(
              r["inputs"]["layer2_picture_lo_lure"]["1"], r["inputs"]["layer2_picture_lo_unrelated"],
              mn["p3"]["needed_mean"]), "",
          "## 2. Prediction for event_lo and event_hi, before their scores", "",
          "| Condition | Per-event unrelated overlap | Per-event lure overlap C1 / C5 | Union unrelated overlap (K1) |",
          "|---|---|---|---|"]
    for k, v in ep.items():
        L.append("| {} | {:.3f} | {:.3f} / {:.3f} | {:.3f} |".format(k, v["unrelated"], v["lure"]["1"], v["lure"]["5"],
                                                                   v["union_unrelated"]))
    L += ["", "The per-cycle code decorrelates lures as much as the picture code does, and more. Its C1 lure overlap, "
          "0.08 to 0.13, is about three times its unrelated overlap but far below the needed value. Prediction, "
          "written before the event scores: in the foil-anchored cells p(old | lure) stays below 0.10 at both event "
          "conditions, and H1 is falsified there.", "",
          "## 3. The threshold map against the simulated stages", "",
          "| Case | Input overlap | Shares | Arithmetic | Simulated |", "|---|---|---|---|---|"]
    for k, v in r["map_check"].items():
        L.append("| {} | {:.3f} | {} | {:.3f} | {:.3f} |".format(k, v["input"], ", ".join("{:.3f}".format(s) for s in v["shares"]),
                                                               v["arithmetic"], v["simulated"]))
    c = r["causes"]
    a = c["vision code lure overlap (two stages, picture_lo)"]
    b = c["one stage (no perirhinal stage)"]
    d = c["drive correlation into layer II needed (picture_lo share)"]
    L += ["", "The map uses only the pair overlap and the share. It tracks the simulations closely enough to rank "
          "the causes below.", "",
          "## 4. One row per candidate cause", "",
          "| Candidate | What it would need | Value in the model | Recorded range |", "|---|---|---|---|",
          "| The vision code's own lure overlap (both stages kept) | C1 lure overlap {:.3f} in the vision code | {:.3f} | "
          "see `e12_sources.json` addendum (similarity preservation) |".format(a["needed"], a["in_use"]),
          "| No perirhinal stage (one stage from the vision code) | lure overlap {:.2f} | one stage at share {:.3f} "
          "gives unrelated {:.3f} and C1 lure {:.3f} (arithmetic) | TE projects to entorhinal cortex mainly through "
          "perirhinal cortex (Suzuki and Amaral 1994b) |".format(b["needed"], b["share_for_unrelated_0.155"] or float("nan"),
                                                                 r["inputs"]["layer2_picture_lo_unrelated"],
                                                                 b["lure_C1_arithmetic"] or float("nan")),
          "| In-degree of a random stage | lure overlap {:.2f} at unrelated 0.155 | C1 lure {} across 10 to 1,600 "
          "inputs (one stage, simulated) | no recorded in-degree (`e12_sources.json`, not found) |".format(
              b["needed"], ", ".join("{:.2f} (k {})".format(v["lure_C1"], k) for k, v in
                                     c["in-degree of a random stage (simulated, one stage)"].items())),
          "| Random wiring itself: a stage that keeps more of a pair's drive correlation | drive correlation {:.3f} "
          "between a lure and its source entering layer II | the perirhinal stage passes on {:.3f} (arithmetic) | see "
          "addendum |".format(d["needed"], phi(r["inputs"]["vision_lure"]["1"], 0.41725174762601036)), "",
          "Reading the rows: in-degree barely moves the lure overlap, and dropping the perirhinal stage, which "
          "anatomy does not allow, would not reach the need either. What would reach it is a vision code whose lures "
          "overlap their sources far more than 0.70, or relay stages whose wiring keeps similar inputs on the same "
          "cells instead of drawing inputs at random. The next step is the recorded similarity preservation in "
          "perirhinal cortex, TE and LEC (source search running), not a run."]
    (RESULTS / "e12_lure_overlap_solve.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
