"""E11c diagnostic: the input overlap at which one-viewing depression stays
picture specific, and the overlap P3 would need.

Background seed 410 (lists 0 to 3, closer lures C1 to C5), E11b's module at
s = 0.20 (33,945 cells, 25% familiarity cells, 710 inputs, delta_cell 0.44).
The TE stand-in's overlap between drawings is lowered by E10's control: for
each character, a random share 1 - k of all unit positions is chosen and the
code's values at those positions are permuted among themselves (count and
values of active units unchanged). The permutation is keyed by character,
so a repeat and its closer lures keep their relation to the studied drawing
while different characters share less. A permuted code is a control, not a
model of TE.

Overlap: E10's Arc similarity score over active units (x > 0),
(ratio - 1) / (1/p - 1), ratio = mean shared active units over the number
expected by chance, p = active share; over pairs of study drawings.

Writes results/e11c_overlap_solve.json and .md.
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
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402

KEEP = (1.0, 0.75, 0.5, 0.36, 0.25, 0.0)
SEED, LISTS, S = 410, 4, 0.20
OUT = REPO / "results" / "e11c_overlap_solve"


def permute(x, character, keep):
    if keep >= 1.0:
        return x
    g = torch.Generator().manual_seed(rc.derive("e11c permute", character))
    moved = (torch.rand(len(x), generator=g) >= keep).nonzero().flatten()
    y = x.clone()
    y[moved] = x[moved[torch.randperm(len(moved), generator=g)]]
    return y


def score(codes):
    A = codes > 0
    ratio = fd.overlap_ratio(A)
    p = A.float().mean().item()
    return (ratio - 1.0) / (1.0 / p - 1.0), ratio, p


def module(dim, list_seed):
    a = fm.SETTINGS["anchor"]
    return pr.Perirhinal(dim, pr.cell_count(dim, a["ratio"]), a["share"], pr.half_up(a["k_share"] * dim),
                         seed=rc.derive("e11 perirhinal", list_seed), response_share=S)


def main():
    torch.set_num_threads(2)
    codes = bh.Codes(bh.encode_split("background"))
    enc = rc.Encoder("background")
    lv = json.loads((REPO / "results" / "e8b_lure_levels.json").read_text())
    mags = [x["magnitude"] for x in lv["levels"]]
    raw = []
    for i in range(LISTS):
        lst, study, test = fm.build("background", SEED, i, codes)
        cc, clevel, cpaired = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
            "e8b distort", "background", fm.LOAD, fm.PER_CHAR, SEED, i))
        chars_study = lst["study"][:, 0].tolist()
        chars_test = lst["test"][:, 0].tolist() + [chars_study[j] for j in cpaired.tolist()]
        types = torch.cat([lst["types"], torch.full((len(clevel),), 3, dtype=torch.long)])
        paired = torch.cat([lst["paired"], cpaired])
        raw.append((i, study, torch.cat([test, cc.float()]), types, paired, chars_study, chars_test))
    res = {}
    for keep in KEEP:
        t0 = time.time()
        data = []
        for i, study, test, types, paired, cs, ct in raw:
            st = torch.stack([permute(x, c, keep) for x, c in zip(study, cs)])
            te = torch.stack([permute(x, c, keep) for x, c in zip(test, ct)])
            data.append((i, st, te, types, paired))
        sc, ratio, p = score(torch.cat([d[1] for d in data[:2]]))
        sim_lure = bh.lure_similarity(data[0][2], data[0][1], data[0][4])
        ms = [module(codes.dim, SEED * 1000 + d[0]) for d in data[:2]]
        eta = pr.calibrate_eta(ms, [list(d[1]) for d in data[:2]], 0.44, tol=1e-4)
        del ms
        after = {"repeat": 0.0, "foil": 0.0, "closer": 0.0}
        naive = dict.fromkeys(after, 0.0)
        f3, T = [], []
        for i, st, te, types, paired in data:
            m = module(codes.dim, SEED * 1000 + i)
            fm.study_list(m, st, eta)
            for j, x in enumerate(te):
                r, r0 = m.respond(x), m.respond(x, naive=True)
                key = {0: "repeat", 2: "foil", 3: "closer"}.get(int(types[j]))
                if key:
                    after[key] += r[m.plastic].sum().item()
                    naive[key] += r0[m.plastic].sum().item()
                f3.append(pr.readouts(r, m.plastic)["p3"])
                T.append(int(types[j]))
            del m
        f3, T = torch.tensor(f3, dtype=torch.float64), torch.tensor(T)
        foil, lure, rep = f3[T == 2], f3[T == 3], f3[T == 0]
        t, q = bh.threshold_for(foil, 0.03, above=True)
        thr = {"theta": t, "q": q}
        row = {"overlap_score": sc, "overlap_ratio": ratio, "active_share": p, "eta": eta,
               "closer_lure_cosine_to_source": sim_lure[~torch.isnan(sim_lure)].mean().item(),
               "loss": {k: 1 - after[k] / naive[k] for k in after},
               "p3_repeat_shift_foil_sd": ((rep.mean() - foil.mean()) / foil.std()).item(),
               "p3_lure_shift_foil_sd": ((lure.mean() - foil.mean()) / foil.std()).item(),
               "p3_p_old_lure_at_3pct_foils": fm.p_pass(lure, thr).mean().item(),
               "p3_p_old_repeat_at_3pct_foils": fm.p_pass(rep, thr).mean().item()}
        res[str(keep)] = row
        print("keep {}: score {:.3f}, foil loss {:.3f}, repeat loss {:.3f}, lure shift {:.2f}, lure old {:.3f} "
              "({:.0f} s)".format(keep, sc, row["loss"]["foil"], row["loss"]["repeat"],
                                  row["p3_lure_shift_foil_sd"], row["p3_p_old_lure_at_3pct_foils"],
                                  time.time() - t0), flush=True)
        OUT.with_suffix(".json").write_text(json.dumps(res, indent=1))
    L = ["# E11c diagnostic: input overlap against the specificity of one-viewing depression", "",
         "Built by `scripts/e11c_overlap_solve.py`. Background seed 410, lists 0 to 3, closer lures C1 to C5; "
         "E11b's module at s = 0.20, familiarity cells' drop 0.44 at an immediate repeat. Overlap lowered by "
         "E10's permutation control, keyed by character (share k of each code kept in place); a control, not a "
         "model of TE. Overlap score: E10's Arc similarity score over active units, pairs of study drawings. "
         "Loss: 1 − familiarity cells' summed rate after study / with initial weights. P3 at a 3% foil "
         "criterion; 1.63 foil standard deviations would give p(old | lure) 0.40.", "",
         "| share kept k | overlap score | closer-lure cosine to source | foil loss after the list | repeat loss | "
         "closer-lure loss | P3 repeat shift | P3 lure shift | P3 p(old \\| lure) | P3 p(old \\| repeat) |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in res.items():
        L.append("| {} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.2f} | {:.2f} | {:.3f} | {:.3f} |".format(
            k, r["overlap_score"], r["closer_lure_cosine_to_source"], r["loss"]["foil"], r["loss"]["repeat"],
            r["loss"]["closer"], r["p3_repeat_shift_foil_sd"], r["p3_lure_shift_foil_sd"],
            r["p3_p_old_lure_at_3pct_foils"], r["p3_p_old_repeat_at_3pct_foils"]))
    OUT.with_suffix(".md").write_text("\n".join(L) + "\n")
    print("Wrote", OUT.with_suffix(".md"))


if __name__ == "__main__":
    main()
