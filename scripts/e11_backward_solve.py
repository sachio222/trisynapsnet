"""E11 diagnostic: the familiarity drop and the combination each rule needs
(pre-run addition of docs/e11_protocol.md, 2026-11-24).

(a) On background lists of seeds 400 and 401 (8 lists each, closer lures
C1 to C5), the anchored module is run at a grid of delta_cell values. For
each readout, the criterion that gives p(old | foil) = 0.03 from
familiarity alone is set on the same lists' foils, and p(old | lure) on
closer lures is read; the delta_cell at which it reaches 0.40 is found by
linear interpolation on the grid. The grid is a diagnostic, never a run
setting.

(b) From E10's background answers of the hippocampus (cand_p0.30, R1 with
E10's thresholds, seeds 0 to 9, closer lures), the share of lures
familiarity must pass for p(old | lure) = 0.40 under rule A and rule B,
and the p(similar | lure) and LDI that follow.

Writes results/e11_backward_solve.json and .md.
"""

import json
import math
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402

GRID = (0.11, 0.22, 0.33, 0.44, 0.54, 0.66, 0.80)
SEEDS = (400, 401)
LISTS = 8
TARGET_LURE, TARGET_FOIL = 0.40, 0.03
OUT = REPO / "results" / "e11_backward_solve"


def z(p):
    return math.sqrt(2) * torch.erfinv(torch.tensor(2 * p - 1.0, dtype=torch.float64)).item()


def lists(codes, enc, magnitudes):
    for seed in SEEDS:
        for i in range(LISTS):
            lst, study, test = fm.build("background", seed, i, codes)
            cc, clevel, cpaired = rc.closer_lures(
                enc, codes, lst, magnitudes,
                ca3space.generator("e8b distort", "background", fm.LOAD, fm.PER_CHAR, seed, i))
            types = torch.cat([lst["types"], torch.full((len(clevel),), 3, dtype=torch.long)])
            level = torch.cat([torch.zeros(len(lst["types"]), dtype=torch.long), clevel])
            yield seed, i, study, torch.cat([test, cc.float()]), types, level


def part_a():
    codes = bh.Codes(bh.encode_split("background"))
    enc = rc.Encoder("background")
    lv = json.loads((REPO / "results" / "e8b_lure_levels.json").read_text())
    magnitudes = [x["magnitude"] for x in lv["levels"]]
    data = list(lists(codes, enc, magnitudes))
    cal_ms = [fm.module_for("anchor", codes.dim, s * 1000) for s in SEEDS]
    cal_xs = [list(d[2]) for d in data if d[1] == 0]
    out = {}
    for delta in GRID:
        t0 = time.time()
        eta = pr.calibrate_eta(cal_ms, cal_xs, delta, tol=1e-5)
        grand = pr.immediate_drop(cal_ms, cal_xs, eta, cells="all")
        sig = {k: [] for k in pr.READOUTS}
        types, level, depress = [], [], 0.0
        for seed, i, study, test, ty, lev in data:
            m = fm.module_for("anchor", codes.dim, seed * 1000 + i)
            fm.study_list(m, study, eta)
            s = fm.test_signals(m, test)
            for k in pr.READOUTS:
                sig[k] += s[k]
            types += ty.tolist()
            level += lev.tolist()
            depress = max(depress, 1.0 - m.min_factor)
        types, level = torch.tensor(types), torch.tensor(level)
        row = {"eta": eta, "grand_mean_drop": grand, "largest_single_viewing_depression": depress,
               "readouts": {}}
        for k in pr.READOUTS:
            v = torch.tensor(sig[k], dtype=torch.float64)
            foil, lure, rep = v[types == 2], v[types == 3], v[types == 0]
            thr = {"theta": None, "q": None}
            t, q = bh.threshold_for(foil, TARGET_FOIL, above=True)
            thr = {"theta": t, "q": q}
            p_lure = fm.p_pass(lure, thr).mean().item()
            by_level = [fm.p_pass(v[(types == 3) & (level == L)], thr).mean().item()
                        for L in range(1, 6)]
            row["readouts"][k] = {
                "p_old_lure": p_lure, "p_old_lure_by_level": by_level,
                "p_old_repeat": fm.p_pass(rep, thr).mean().item(),
                "d_lure_foil_sd": ((lure.mean() - foil.mean()) / foil.std()).item(),
                "d_repeat_foil_sd": ((rep.mean() - foil.mean()) / foil.std()).item(),
                "foil_cv": (foil.std() / foil.abs().mean()).item()}
        out[str(delta)] = row
        print("delta_cell {}: eta {:.4g}, grand {:.4f}, {} ({:.0f} s)".format(
            delta, eta, grand, {k: round(r["p_old_lure"], 3) for k, r in row["readouts"].items()},
            time.time() - t0), flush=True)
    needed = {}
    for k in pr.READOUTS:
        xs = [float(d) for d in GRID]
        ys = [out[str(d)]["readouts"][k]["p_old_lure"] for d in GRID]
        hit = None
        for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
            if (y0 - TARGET_LURE) * (y1 - TARGET_LURE) <= 0 and y1 != y0:
                hit = x0 + (TARGET_LURE - y0) * (x1 - x0) / (y1 - y0)
                break
        needed[k] = {"delta_cell": hit, "reached_on_grid": hit is not None,
                     "largest_p_old_lure_on_grid": max(ys)}
    return {"grid": out, "needed": needed}


def part_b():
    rec = json.loads((REPO / "results" / fm.E10_FILE.format("background")).read_text())
    cal = json.loads((REPO / "results" / "e10_candidates_calibration.json").read_text())
    thr = cal["conditions"][fm.HIPPOCAMPUS]["thresholds"]["r1"]["intact"]
    R_l, R_f = [], []
    for seed, items in rec["per_seed"].items():
        types = torch.tensor(items["types"])
        s = torch.tensor([float("nan") if x is None else x for x in items["signal"]["r1"]["intact"]])
        R = bh.respond(s, thr)
        R_l.append(R[types == 3])
        R_f.append(R[types == 2])
    Rl, Rf = torch.cat(R_l).mean(0), torch.cat(R_f).mean(0)
    o, sm, n = Rl.tolist()
    fo, fs, fn = Rf.tolist()
    out = {"hippocampus_lure": {"old": o, "similar": sm, "new": n},
           "hippocampus_foil": {"old": fo, "similar": fs, "new": fn},
           "ldi_hippocampus": sm - fs}
    pf_foil = (TARGET_FOIL - fo) / (1 - fo)            # rule A, foils old 0.03
    pA = (TARGET_LURE - o) / (1 - o)
    simA = (1 - pA) * sm
    out["rule_A"] = {"p_pass_lure": pA, "p_pass_foil": pf_foil,
                     "p_similar_lure_if_independent": simA,
                     "ldi_if_independent": simA - (1 - pf_foil) * fs,
                     "best_case_note": "if familiarity passes only lures the hippocampus calls new, "
                                       "rule A gives rule B's answers"}
    pB = (TARGET_LURE - o) / n if n > 0 else float("inf")
    pBf = (TARGET_FOIL - fo) / fn if fn > 0 else float("inf")
    out["rule_B"] = {"p_pass_among_new_lures": pB, "feasible": pB <= 1.0,
                     "p_pass_among_new_foils": pBf, "p_similar_lure": sm, "ldi": sm - fs,
                     "d_prime_new_lures_against_new_foils":
                         (z(min(pB, 0.999)) - z(pBf)) if 0 < pBf < 1 else None}
    out["rule_A"]["d_prime_lures_against_foils"] = z(pA) - z(pf_foil)
    return out


def write_md(res):
    a, b = res["a"], res["b"]
    L = ["# E11 diagnostic: the familiarity drop and combination people's false \"old\" answers would need",
         "",
         "Built by `scripts/e11_backward_solve.py` before any scored run. Part (a): the anchored module "
         "(33,945 cells, 25% familiarity cells, 710 inputs) on background lists of seeds 400 and 401 "
         "(16 lists, closer lures C1 to C5), at a grid of familiarity-cell drops; the grid is a diagnostic "
         "and none of its values is a run setting. Criterion: familiarity alone calls 3% of the same "
         "lists' foils old. Part (b): E10's hippocampus (`cand_p0.30`, R1, E10's thresholds) on its "
         "background lists, seeds 0 to 9, closer lures.",
         "",
         "Under equal-variance signal detection, p(old | lure) 0.40 at p(old | foil) 0.03 needs the "
         "lure mean {:.2f} foil standard deviations above the foil mean.".format(z(0.97) - z(0.60)),
         "",
         "## (a) p(old | lure) from familiarity alone at p(old | foil) 0.03",
         "",
         "| delta_cell | grand mean drop | eta | largest one-viewing synaptic depression | P1 | P2 | P3 | "
         "P2 lure shift (foil sd) | P2 repeat shift (foil sd) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for d, r in a["grid"].items():
        rr = r["readouts"]
        L.append("| {:.2f} | {:.3f} | {:.4g} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.2f} | {:.2f} |".format(
            float(d), r["grand_mean_drop"], r["eta"], r["largest_single_viewing_depression"],
            rr["p1"]["p_old_lure"], rr["p2"]["p_old_lure"], rr["p3"]["p_old_lure"],
            rr["p2"]["d_lure_foil_sd"], rr["p2"]["d_repeat_foil_sd"]))
    L += ["", "By level C1 to C5 at delta_cell 0.44 (P1, P2, P3):", ""]
    for k in pr.READOUTS:
        L.append("- {}: {}".format(k.upper(), ", ".join("{:.3f}".format(x) for x in
                                                         a["grid"]["0.44"]["readouts"][k]["p_old_lure_by_level"])))
    L += ["", "Needed delta_cell for p(old | lure) 0.40:", ""]
    for k, v in a["needed"].items():
        L.append("- {}: {}".format(k.upper(), "{:.3f}".format(v["delta_cell"]) if v["reached_on_grid"]
                                   else "not reached on the grid (largest {:.3f})".format(
                                       v["largest_p_old_lure_on_grid"])))
    L += ["", "## (b) What each combination rule needs", "",
          "Hippocampus alone on background closer lures: old {:.3f}, similar {:.3f}, new {:.3f}; "
          "foils old {:.3f}, similar {:.3f}, new {:.3f}; LDI {:.3f}.".format(
              *b["hippocampus_lure"].values(), *b["hippocampus_foil"].values(), b["ldi_hippocampus"]),
          "",
          "- Rule A (familiarity or recall): familiarity must pass {:.3f} of lures and {:.3f} of foils "
          "(d′ {:.2f}); if its passes are independent of the hippocampal answer, p(similar | lure) "
          "becomes {:.3f} and LDI {:.3f}.".format(b["rule_A"]["p_pass_lure"], b["rule_A"]["p_pass_foil"],
                                                   b["rule_A"]["d_prime_lures_against_foils"],
                                                   b["rule_A"]["p_similar_lure_if_independent"],
                                                   b["rule_A"]["ldi_if_independent"]),
          "- Rule B (recall first): familiarity must pass {:.3f} of the lures the hippocampus calls new "
          "({}), and {:.3f} of the foils it calls new; p(similar | lure) stays {:.3f} and LDI {:.3f}."
          .format(b["rule_B"]["p_pass_among_new_lures"],
                  "feasible" if b["rule_B"]["feasible"] else "more than all of them, so not reachable",
                  b["rule_B"]["p_pass_among_new_foils"], b["rule_B"]["p_similar_lure"], b["rule_B"]["ldi"])]
    (OUT.with_suffix(".md")).write_text("\n".join(L) + "\n")


def main():
    t0 = time.time()
    torch.set_num_threads(2)
    res = {"b": part_b()}
    print(json.dumps(res["b"]), flush=True)
    res["a"] = part_a()
    res["seconds"] = time.time() - t0
    OUT.with_suffix(".json").write_text(json.dumps(res, indent=1))
    write_md(res)
    print("Wrote", OUT.with_suffix(".md"))


if __name__ == "__main__":
    main()
