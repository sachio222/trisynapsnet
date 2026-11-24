"""E11 diagnostic: how much of each readout's lure signal comes from the
picture's drive alone (no learning) and how much from study.

Background lists of seeds 400 (lists 0 to 3), anchored module, closer
lures. For eta = 0 (no depression) and the anchored eta, the shift of each
readout's mean for repeats, closer lures by level and other-drawer lures
over the foil mean, in foil standard deviations, and the mean population
rate of each item type with initial weights. Writes
results/e11_sensory_check.json and .md.
"""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402

OUT = REPO / "results" / "e11_sensory_check"
SEED, LISTS = 400, 4


def main():
    torch.set_num_threads(2)
    phys = json.loads((REPO / "results" / "e11_physiology.json").read_text())
    eta_anchor = phys["settings"]["anchor"]["eta"]
    codes = bh.Codes(bh.encode_split("background"))
    enc = rc.Encoder("background")
    lv = json.loads((REPO / "results" / "e8b_lure_levels.json").read_text())
    mags = [x["magnitude"] for x in lv["levels"]]
    data = []
    for i in range(LISTS):
        lst, study, test = fm.build("background", SEED, i, codes)
        cc, clevel, _ = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
            "e8b distort", "background", fm.LOAD, fm.PER_CHAR, SEED, i))
        types = torch.cat([lst["types"], torch.full((len(clevel),), 3, dtype=torch.long)])
        level = torch.cat([torch.zeros(len(lst["types"]), dtype=torch.long), clevel])
        data.append((i, study, torch.cat([test, cc.float()]), types, level))
    res = {}
    for name, eta in (("no learning", 0.0), ("anchored", eta_anchor)):
        sig = {k: [] for k in pr.READOUTS + ("rate",)}
        T, Lv = [], []
        for i, study, test, types, level in data:
            m = fm.module_for("anchor", codes.dim, SEED * 1000 + i)
            if eta > 0:
                fm.study_list(m, study, eta)
            for x in test:
                r = m.respond(x)
                for k, v in pr.readouts(r, m.plastic).items():
                    sig[k].append(v)
                sig["rate"].append(m.respond(x, naive=True).mean().item())
            T += types.tolist()
            Lv += level.tolist()
        T, Lv = torch.tensor(T), torch.tensor(Lv)
        groups = {"repeat": T == 0, "other-drawer lure": T == 1}
        for j in range(1, 6):
            groups["C{}".format(j)] = (T == 3) & (Lv == j)
        out = {}
        for k in pr.READOUTS + ("rate",):
            v = torch.tensor(sig[k], dtype=torch.float64)
            foil = v[T == 2]
            if k == "rate":
                out[k] = {g: (v[s].mean() / foil.mean()).item() for g, s in groups.items()}
            else:
                out[k] = {g: ((v[s].mean() - foil.mean()) / foil.std()).item() for g, s in groups.items()}
        res[name] = out
        print(name, json.dumps(out), flush=True)
    OUT.with_suffix(".json").write_text(json.dumps(res, indent=1))
    L = ["# E11 diagnostic: drive alone against study in each familiarity readout", "",
         "Built by `scripts/e11_sensory_check.py`. Background seed 400, lists 0 to 3, anchored module, "
         "before any scored run. Shift of each readout's mean over the foil mean, in foil standard "
         "deviations (positive means more familiar than foils), with no learning (η = 0) and at the "
         "anchored η; and each item type's mean population rate with initial weights, over foils'.", ""]
    groups = list(res["no learning"]["p1"])
    L += ["| Readout | condition | " + " | ".join(groups) + " |",
          "|---|---|" + "---|" * len(groups)]
    for k in pr.READOUTS:
        for name in res:
            L.append("| {} | {} | ".format(k.upper(), name) +
                     " | ".join("{:+.2f}".format(res[name][k][g]) for g in groups) + " |")
    L.append("| rate with initial weights (over foils) | | " +
             " | ".join("{:.3f}".format(res["no learning"]["rate"][g]) for g in groups) + " |")
    OUT.with_suffix(".md").write_text("\n".join(L) + "\n")
    print("Wrote", OUT.with_suffix(".md"))


if __name__ == "__main__":
    main()
