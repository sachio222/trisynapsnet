"""E12: the shared part of the module's depression as its own candidate cause,
arithmetic on files already written (no model run).

1. Measured: familiarity cells' mean rate by item type with initial weights and
   after the list (picture_lo, evaluation seeds 300 to 309), and the spread of
   foils' rates (coefficient of variation) before and after.
2. Chance arithmetic: the share of a never-seen drawing's active synapses onto
   responding familiarity cells that the list has already depressed at least
   once, 1 - (1 - a s)^M, for input share a, response share s = 0.20 and M = 128
   studied drawings.
3. Picture-specific depression: if a viewing lowered only the response to that
   picture and to pictures in proportion to their excess overlap with it, a
   test item x would lose delta x (o_x - u) / (1 - u) of its initial response,
   with o_x its overlap with its source, u the unrelated overlap and delta the
   drop at an immediate repeat (0.44, delta_cell). Foils then keep their initial
   rates and spread. The lure shift in foil sds is
       delta * mean0 / sd0 * (o - u) / (1 - u),
   and p(old | lure) at the foil anchor is 1 - Phi(z(1 - 0.026) - shift), for
   lure and foil rates with the foils' spread (Gaussian). Solved for the overlap
   that gives 0.40. delta at test after a list is not measured below 0.44
   (Meyer and Rust 2018 give the fall with n-back in a figure only), so 0.44 is
   an upper end only.

Writes results/e12_shared_depression_solve.json and replaces the section between
markers in results/e12_lure_overlap_solve.md.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

RESULTS = REPO / "results"
N01 = torch.distributions.Normal(0.0, 1.0)
DELTA, S, M, P_FOIL, TARGET = 0.44, 0.20, 128, 0.026, 0.40
SHARES = {"vision code (units with a positive value)": 0.062, "cycle_lo": 0.0275, "cycle_hi": 0.075,
          "picture_lo": 0.3559635789168586, "picture_hi": 0.6988057880877978}
MARK0, MARK1 = "<!-- shared depression: begin -->", "<!-- shared depression: end -->"


def Phi(x):
    return N01.cdf(torch.tensor(float(x), dtype=torch.float64)).item()


def z(p):
    return N01.icdf(torch.tensor(float(p), dtype=torch.float64)).item()


def main():
    fam = json.loads((RESULTS / "e12_fam_evaluation_picture_lo.json").read_text())
    ts = json.loads((RESULTS / "e12_two_stage_solve.json").read_text())
    pic = ts["lec"]["picture|710|0.3559635789168586"]
    u, lures = pic["score"], [pic["lure"][str(j)] for j in range(1, 6)]
    per_seed = []
    for seed, it in sorted(fam["per_seed"].items(), key=lambda x: int(x[0])):
        t = torch.tensor(it["types"])
        lv = torch.tensor(it["level"])
        n0 = torch.tensor(it["f"]["s20"]["fam_naive"], dtype=torch.float64)
        a1 = torch.tensor(it["f"]["s20"]["fam_after"], dtype=torch.float64)
        row = {"seed": int(seed)}
        for name, m in (("repeat", t == 0), ("foil", t == 2), ("C1", (t == 3) & (lv == 1)), ("C5", (t == 3) & (lv == 5))):
            row[name] = {"naive": n0[m].mean().item(), "after": a1[m].mean().item(),
                         "kept": (a1[m].mean() / n0[m].mean()).item()}
        row["foil_cv_naive"] = (n0[t == 2].std() / n0[t == 2].mean()).item()
        row["foil_cv_after"] = (a1[t == 2].std() / a1[t == 2].mean()).item()
        s_rep = DELTA * n0[t == 2].mean().item() / n0[t == 2].std().item()
        row["picture_specific_repeat_shift"] = s_rep
        zt = z(1 - P_FOIL)
        row["picture_specific_p_old_lure"] = [1 - Phi(zt - s_rep * (o - u) / (1 - u)) for o in lures]
        need_shift = zt - z(1 - TARGET)
        row["picture_specific_needed_overlap"] = u + (1 - u) * need_shift / s_rep
        per_seed.append(row)

    def mean(f):
        v = [f(r) for r in per_seed]
        return sum(v) / len(v), (sum((x - sum(v) / len(v)) ** 2 for x in v) / (len(v) - 1)) ** 0.5

    res = {"per_seed": per_seed, "unrelated": u, "lure_overlaps": lures,
           "chance_depressed_share": {k: 1 - (1 - a * S) ** M for k, a in SHARES.items()}}
    res["summary"] = {
        "kept": {k: mean(lambda r, k=k: r[k]["kept"])[0] for k in ("repeat", "foil", "C1", "C5")},
        "foil_cv_naive": mean(lambda r: r["foil_cv_naive"]), "foil_cv_after": mean(lambda r: r["foil_cv_after"]),
        "repeat_shift": mean(lambda r: r["picture_specific_repeat_shift"]),
        "p_old_lure_C1": mean(lambda r: r["picture_specific_p_old_lure"][0]),
        "p_old_lure_C5": mean(lambda r: r["picture_specific_p_old_lure"][4]),
        "needed_overlap": mean(lambda r: r["picture_specific_needed_overlap"])}
    # the per-cycle code under picture-specific depression, with picture_lo's initial spread (assumed)
    rs = res["summary"]["repeat_shift"][0]
    res["event_under_picture_specific"] = {}
    for end, key in (("event_lo", "cycle|710|0.0275"), ("event_hi", "cycle|710|0.075")):
        r = ts["lec"][key]
        uu = r["score"]
        res["event_under_picture_specific"][end] = {
            "unrelated": uu, "C1": r["lure"]["1"],
            "p_old_lure_C1": 1 - Phi(z(1 - P_FOIL) - rs * (r["lure"]["1"] - uu) / (1 - uu))}
    (RESULTS / "e12_shared_depression_solve.json").write_text(json.dumps(res, indent=1))
    write_md(res)
    print(json.dumps(res["summary"], indent=1), json.dumps(res["chance_depressed_share"], indent=1),
          json.dumps(res["event_under_picture_specific"], indent=1))


def write_md(r):
    s = r["summary"]
    L = [MARK0, "", "## 5. A fifth candidate: depression shared by every drawing", "",
         "Built by `scripts/e12_shared_depression_solve.py`, arithmetic on the picture_lo evaluation files.", "",
         "In the module, homosynaptic depression weakens a synapse whenever its input and its cell are both active "
         "during a studied drawing. With a dense input, a never-seen drawing uses synapses that earlier drawings "
         "already weakened, so it loses response too. After one list the familiarity cells keep, of their initial "
         "rate: repeats {:.1%}, foils {:.1%}, C1 lures {:.1%}, C5 lures {:.1%}. The foils' rates also spread more "
         "after the list: their coefficient of variation is {:.3f} with initial weights and {:.3f} after.".format(
             s["kept"]["repeat"], s["kept"]["foil"], s["kept"]["C1"], s["kept"]["C5"], s["foil_cv_naive"][0],
             s["foil_cv_after"][0]), "",
         "**Chance arithmetic.** The share of a never-seen drawing's active synapses onto responding cells that a "
         "128-drawing list has already depressed at least once is 1 − (1 − a × 0.20)^128:", "",
         "| Input | Share active a | Share already depressed |", "|---|---|---|"]
    for k, v in r["chance_depressed_share"].items():
        L.append("| {} | {:.3f} | {:.3f} |".format(k, {"vision code (units with a positive value)": 0.062,
                                                       "cycle_lo": 0.0275, "cycle_hi": 0.075,
                                                       "picture_lo": 0.356, "picture_hi": 0.699}[k], v))
    L += ["", "At the picture shares, nearly every synapse a foil uses has been depressed. Even per cycle, half or "
          "more have. So with homosynaptic depression and a list of 128 drawings, most of the loss is shared at "
          "any recorded share, and the denser the input, the more of it is shared.", "",
          "**Picture-specific depression.** If a viewing lowered only the response to that drawing, and to others "
          "in proportion to their overlap with it above chance, foils would keep their initial rates and spread. "
          "With δ = 0.44 at test, a repeat would then shift by {:.1f} ± {:.1f} foil sd (initial foil spread of "
          "each seed). A lure at overlap o would shift by that much × (o − u)/(1 − u), with u = {:.3f}.".format(
              s["repeat_shift"][0], s["repeat_shift"][1], r["unrelated"]), "",
          "| | Value (mean ± sd over seeds) |", "|---|---|",
          "| p(old \\| lure), C1 at the current overlap {:.3f} | {:.3f} ± {:.3f} |".format(
              r["lure_overlaps"][0], s["p_old_lure_C1"][0], s["p_old_lure_C1"][1]),
          "| p(old \\| lure), C5 at {:.3f} | {:.3f} ± {:.3f} |".format(r["lure_overlaps"][4], s["p_old_lure_C5"][0],
                                                                  s["p_old_lure_C5"][1]),
          "| lure overlap needed for p(old \\| lure) 0.40 | {:.3f} ± {:.3f} |".format(s["needed_overlap"][0],
                                                                              s["needed_overlap"][1])]
    for k, v in r["event_under_picture_specific"].items():
        L.append("| {} (initial spread assumed equal to picture_lo's), C1 at {:.3f} | p(old \\| lure) {:.3f} |".format(
            k, v["C1"], v["p_old_lure_C1"]))
    L += ["", "So with shared depression removed, the current layer II lure overlap ({:.2f}) would come close. "
          "Picture-specific depression needs {:.2f}, against the 0.64 that the fitted line asks for with shared "
          "depression in place. Of the five candidates, this one moves the outcome furthest at the current overlap. "
          "Two limits:".format(r["lure_overlaps"][0], s["needed_overlap"][0]), "",
          "- δ at test after a whole list is taken at the immediate-repeat value, 0.44, which is an upper end. Meyer "
          "and Rust 2018 show the decrement falling with the number of intervening images only in a figure, so the "
          "lower end is unknown until it is read.",
          "- A rule that depresses only picture-specific responses is not yet a measured synaptic rule. Its basis has "
          "to come from recorded responses to never-seen images late in a session (Koyano and colleagues 2023: a new "
          "set introduced mid-session \"initially elicited strong sustained responses\"; Li, Miller and Desimone "
          "1993: the decrement \"was stimulus specific\"). It also needs a mechanism that keeps it picture-specific "
          "with dense input.", "",
          "**Recorded bounds on the shared loss** (`e12_sources.json`, group novel_response_session):", "",
          "- No source read reports the response to never-seen images by their position in a session.",
          "- The decrement is stimulus-specific: \"The decrement in response with familiarity was stimulus specific and "
          "bridged > 150 presentations of other stimuli ... There was no significant change in response to stimuli "
          "that were already familiar\" (Li, Miller and Desimone 1993, abstract only).",
          "- New novel sets introduced late \"initially elicited strong sustained responses\", while responses to "
          "familiar images did not change over 4 weeks (P = 0.25) (Koyano and colleagues 2023; values in a supplement "
          "not read).",
          "- Meyer and Rust 2018 kept a session only if the grand mean rate changed less than 2-fold across it, and "
          "34 of 37 sessions passed, with about 300 to 500 novel images shown twice each. That is an inclusion rule, "
          "not a measurement, so it bounds the shared loss loosely, at under about half.",
          "- Mohan and colleagues 2024 (preprint) report rates to highly familiar images \"near-constant\" over about 25 "
          "repetitions, an 11% decline by their fit. Those fit numbers were read through a summary, not verbatim, and "
          "need a recheck against the PDF.", "",
          "Every recorded bound puts a never-seen picture's loss over a session at under about half. Most put it far "
          "lower. The module's 89% lies outside all of them, so this cause is real. But no source gives a mechanism "
          "or two stated ends for the shared part. And at the most favourable end, fully picture-specific depression "
          "with δ 0.44, the arithmetic gives p(old | lure) {:.2f} at the current overlap. That is below 0.253, the "
          "lower edge of E11's H1 band, and any δ below 0.44 lowers it further. By the cheapest-check rule this "
          "candidate is not run: even its best case falls short at the current overlap. It would need the lure "
          "overlap raised as well, to {:.2f} at δ 0.44.".format(s["p_old_lure_C1"][0], s["needed_overlap"][0]), "",
          MARK1]
    p = RESULTS / "e12_lure_overlap_solve.md"
    t = p.read_text()
    block = "\n".join(L) + "\n"
    if MARK0 in t:
        t = t[:t.index(MARK0)] + block + t[t.index(MARK1) + len(MARK1) + 1:]
    else:
        t = t.rstrip("\n") + "\n\n" + block
    p.write_text(t)


if __name__ == "__main__":
    main()
