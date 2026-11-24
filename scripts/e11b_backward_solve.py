"""E11b diagnostic, before any E11b run: the per-picture response share at
which an unstudied drawing keeps its response after a list.

Background seed 410 (unused by any results file), lists 0 to 3, closer
lures C1 to C5. The anchored module of E11 (33,945 cells, 25% familiarity
cells, 710 inputs, familiarity cells' drop 44% at an immediate repeat) with
the threshold set so that a share s of cells respond to each picture with
initial weights, at a grid of s. For each s: eta (set on the same lists'
study drawings to delta_cell 0.44), the familiarity cells' loss of response
for foils, repeats and closer lures after study (1 - rate after / rate with
initial weights), the repeats' extra loss over foils by quartile of study
position, and P3's separation and p(old | lure) at a 3% foil criterion.
The grid is a diagnostic; none of its values is a run setting.

Writes results/e11b_backward_solve.json and .md.
"""

import json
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

GRID = (0.005, 0.01, 0.02, 0.05, 0.10, 0.20, 0.40)
SEED, LISTS = 410, 4
OUT = REPO / "results" / "e11b_backward_solve"


def module(codes, list_seed, s):
    a = fm.SETTINGS["anchor"]
    return pr.Perirhinal(codes.dim, pr.cell_count(codes.dim, a["ratio"]), a["share"],
                         pr.half_up(a["k_share"] * codes.dim),
                         seed=rc.derive("e11 perirhinal", list_seed), response_share=s)


def main():
    torch.set_num_threads(2)
    codes = bh.Codes(bh.encode_split("background"))
    enc = rc.Encoder("background")
    lv = json.loads((REPO / "results" / "e8b_lure_levels.json").read_text())
    mags = [x["magnitude"] for x in lv["levels"]]
    data = []
    for i in range(LISTS):
        lst, study, test = fm.build("background", SEED, i, codes)
        cc, clevel, cpaired = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
            "e8b distort", "background", fm.LOAD, fm.PER_CHAR, SEED, i))
        types = torch.cat([lst["types"], torch.full((len(clevel),), 3, dtype=torch.long)])
        paired = torch.cat([lst["paired"], cpaired])
        data.append((i, study, torch.cat([test, cc.float()]), types, paired))
    res = {}
    for s in GRID:
        t0 = time.time()
        ms = [module(codes, SEED * 1000 + i, s) for i, *_ in data[:2]]
        eta = pr.calibrate_eta(ms, [list(d[1]) for d in data[:2]], 0.44, tol=1e-4)
        grand = pr.immediate_drop(ms, [list(d[1]) for d in data[:2]], eta, cells="all")
        del ms
        after = {"repeat": 0.0, "foil": 0.0, "closer": 0.0}
        naive = dict.fromkeys(after, 0.0)
        quart = {q: [0.0, 0.0] for q in range(4)}
        f3, T = [], []
        foil_q = [0.0, 0.0]
        for i, study, test, types, paired in data:
            m = module(codes, SEED * 1000 + i, s)
            fm.study_list(m, study, eta)
            for j, x in enumerate(test):
                r = m.respond(x)
                r0 = m.respond(x, naive=True)
                a, n = r[m.plastic].sum().item(), r0[m.plastic].sum().item()
                t = int(types[j])
                key = {0: "repeat", 2: "foil", 3: "closer"}.get(t)
                if key:
                    after[key] += a
                    naive[key] += n
                if t == 0:
                    q = int(paired[j]) // 32
                    quart[q][0] += a
                    quart[q][1] += n
                if t == 2:
                    foil_q[0] += a
                    foil_q[1] += n
                f3.append(pr.readouts(r, m.plastic)["p3"])
                T.append(t)
            del m
        f3, T = torch.tensor(f3, dtype=torch.float64), torch.tensor(T)
        foil, lure, rep = f3[T == 2], f3[T == 3], f3[T == 0]
        thr = dict(zip(("theta", "q"), bh.threshold_for(foil, 0.03, above=True)))
        foil_loss = 1 - foil_q[0] / foil_q[1]
        row = {"eta": eta, "grand_mean_drop": grand,
               "loss": {k: 1 - after[k] / naive[k] for k in after},
               "repeat_extra_loss_by_study_quartile": [
                   (1 - quart[q][0] / quart[q][1]) - foil_loss for q in range(4)],
               "p3_repeat_shift_foil_sd": ((rep.mean() - foil.mean()) / foil.std()).item(),
               "p3_lure_shift_foil_sd": ((lure.mean() - foil.mean()) / foil.std()).item(),
               "p3_p_old_lure_at_3pct_foils": fm.p_pass(lure, thr).mean().item(),
               "p3_p_old_repeat_at_3pct_foils": fm.p_pass(rep, thr).mean().item()}
        res[str(s)] = row
        print("s {}: eta {:.4g}, foil loss {:.3f}, repeat loss {:.3f}, p3 lure old {:.3f}, rep old {:.3f} "
              "({:.0f} s)".format(s, eta, row["loss"]["foil"], row["loss"]["repeat"],
                                  row["p3_p_old_lure_at_3pct_foils"],
                                  row["p3_p_old_repeat_at_3pct_foils"], time.time() - t0), flush=True)
        OUT.with_suffix(".json").write_text(json.dumps(res, indent=1))
    L = ["# E11b diagnostic: response share against stimulus specificity of the familiarity drop", "",
         "Built by `scripts/e11b_backward_solve.py`, before any E11b run. Background seed 410, lists 0 to 3, "
         "closer lures C1 to C5; E11's anchored module with the threshold set so that a share s of cells "
         "respond to each picture with initial weights; familiarity cells' drop 44% at an immediate repeat. "
         "Loss: 1 − familiarity cells' summed rate after study / with initial weights. Extra loss of repeats "
         "over foils by study quartile, first-studied first. The grid is a diagnostic, not a run setting.", "",
         "| s | η | grand mean drop | foil loss | repeat loss | closer-lure loss | repeats' extra loss by quartile | "
         "P3 repeat shift (foil sd) | P3 lure shift | P3 p(old \\| lure) at 3% foils | P3 p(old \\| repeat) |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s, r in res.items():
        L.append("| {} | {:.4g} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {} | {:.2f} | {:.2f} | {:.3f} | {:.3f} |".format(
            s, r["eta"], r["grand_mean_drop"], r["loss"]["foil"], r["loss"]["repeat"], r["loss"]["closer"],
            ", ".join("{:+.3f}".format(v) for v in r["repeat_extra_loss_by_study_quartile"]),
            r["p3_repeat_shift_foil_sd"], r["p3_lure_shift_foil_sd"], r["p3_p_old_lure_at_3pct_foils"],
            r["p3_p_old_repeat_at_3pct_foils"]))
    OUT.with_suffix(".md").write_text("\n".join(L) + "\n")
    print("Wrote", OUT.with_suffix(".md"))


if __name__ == "__main__":
    main()
