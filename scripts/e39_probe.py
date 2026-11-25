"""E39 probe (not a protocol run): does CA3 matter once a repeat is not an exact copy?

E34 to E38 show a repeat as the studied entorhinal code itself. Here a repeat keeps a
share r of its studied code beyond an unrelated picture (r = 1 is the exact copy), built
as lures are, and a lure keeps T x r, so T stays the lure's keep over a repeat's. Recorded
end for r: about 0.36, single IT units on single trials at half peak, a Poisson estimate
(results/e25.md: raw lure 0.10 to 0.16 over ratios 0.29 to 0.41). Everything else is
E37's model. Three evaluation-type lists per r, all arms; the signal is compared across
arms by area under the ROC curve, so no threshold is needed.

    python -I scripts/e39_probe.py --cond u0.07_T0.41 --r 1.0 0.8 0.6 0.36

Writes results/e39_probe_<cond>.json.
"""

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402
import e39_arms as ar  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
rc = inp.rc
RESULTS = r37.RESULTS
R = {"value": 1.0}


class NoisyInputs(inp.ListInputs):
    """ListInputs with repeats that keep R["value"] of the studied code and lures that keep
    T x R["value"]. The random draws of ListInputs come first and in the same order, so the
    study codes and foils are those of the E37 lists."""

    def __init__(self, cond, split, seed, index, pairs=None):
        r = R["value"]
        self.cond = cond
        self.u, self.T = inp.parse(cond)
        share, quantiles = inp.load_values()
        self.share = share
        pairs = pairs or inp.mst_pairs()
        tp = inp.keep_fractions(pairs, self.T)
        g = torch.Generator().manual_seed(rc.derive("e34 inputs", split, seed, index))
        N, LOAD = inp.N_UNITS, inp.LOAD
        half = LOAD // 2
        perm = torch.randperm(LOAD, generator=g)
        repeats, lures = sorted(perm[:half].tolist()), sorted(perm[half:].tolist())
        pick = torch.randint(0, len(pairs), (half,), generator=g).tolist()
        g0 = torch.randn(N, generator=g)
        E = torch.randn(LOAD, N, generator=g)
        E_lure = torch.randn(half, N, generator=g)
        E_foil = torch.randn(half, N, generator=g)
        E_base = torch.randn(inp.N_BASELINE, N, generator=g)
        E_rep = torch.randn(half, N, generator=g)
        c = inp.rho_for(self.u, share)
        self.c = c
        a, b = math.sqrt(c), math.sqrt(1.0 - c)

        def near(i, keep, noise):
            target = self.u + keep * (1.0 - self.u)
            q = min(1.0, max(0.0, (inp.rho_for(target, share) - c) / (1.0 - c)))
            return a * g0 + b * (q * E[i] + math.sqrt(1.0 - q * q) * noise), target

        Zs = a * g0 + b * E
        Zl, Zr = torch.empty(half, N), torch.empty(half, N)
        self.lure_T, self.lure_bin, self.lure_pair, self.lure_target = [], [], [], []
        for j, (i, pk) in enumerate(zip(lures, pick)):
            Zl[j], target = near(i, tp[pk] * r, E_lure[j])
            self.lure_T.append(tp[pk])
            self.lure_bin.append(pairs[pk]["bin"])
            self.lure_pair.append("{}:{}".format(pairs[pk]["set"], pairs[pk]["item"]))
            self.lure_target.append(target)
        rep_target = 1.0
        for j, i in enumerate(repeats):
            if r >= 1.0:
                Zr[j] = Zs[i]
            else:
                Zr[j], rep_target = near(i, r, E_rep[j])
        self.study = inp.to_code(Zs, share, quantiles)
        self.baseline = inp.to_code(a * g0 + b * E_base, share, quantiles).mean(dim=0)
        self.test = torch.cat([inp.to_code(Zr, share, quantiles), inp.to_code(Zl, share, quantiles),
                               inp.to_code(a * g0 + b * E_foil, share, quantiles)])
        self.bins = [0] * half + self.lure_bin + [0] * half
        self.Ts = [1.0] * half + self.lure_T + [float("nan")] * half
        self.target_phi = [rep_target] * half + self.lure_target + [float("nan")] * half
        self.pair_id = [""] * half + self.lure_pair + [""] * half
        self.lst = {"study": torch.tensor([[i, 0] for i in range(LOAD)]),
                    "test": torch.tensor([[LOAD + k, 0] for k in range(3 * half)]),
                    "types": torch.tensor([0] * half + [1] * half + [2] * half),
                    "paired": torch.tensor(repeats + lures + [-1] * half)}
        self.codes = inp.Codes(torch.cat([self.study, self.test]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    ap.add_argument("--r", type=float, nargs="+", required=True)
    ap.add_argument("--lists", type=int, default=3)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    inp.ListInputs = NoisyInputs
    cfg, base = pr.e34.setup(a.threads)
    pr.install_read_check()
    pr.e34.ARMS[:] = r37.ARMS
    u = a.cond.split("_")[0][1:]
    gz = json.loads(r37.gpath(u).read_text())
    pairs = inp.mst_pairs()
    path = RESULTS / "e39_probe_{}.json".format(a.cond)
    rec = {"condition": a.cond, "by_r": {}}
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        for r in a.r:
            R["value"] = r
            ls = [pr.e34.one_list(a.cond, "evaluation", 300, i, cfg, g, name, pairs) for i in range(a.lists)]
            cat = lambda f: np.array(sum([list(f(x)) for x in ls], []), dtype=float)
            ty = cat(lambda x: x["types"])
            phi = cat(lambda x: [v if v == v else 0.0 for v in x["input_phi"]])
            row = {"input_phi": {"repeat": float(phi[ty == 0].mean()), "lure": float(phi[ty == 1].mean())},
                   "ca3_phi": {}, "arms": {}}
            for arm in ("intact", "no_dg", "no_recurrent"):
                p = cat(lambda x: [v if v == v else 0.0 for v in x["ca3"][arm]["phi_paired"]])
                row["ca3_phi"][arm] = {"repeat": float(p[ty == 0].mean()), "lure": float(p[ty == 1].mean())}
            print("r {}: input phi repeat {:.2f} lure {:.2f}; CA3 phi intact repeat {:.2f} lure {:.2f}".format(
                r, row["input_phi"]["repeat"], row["input_phi"]["lure"], row["ca3_phi"]["intact"]["repeat"],
                row["ca3_phi"]["intact"]["lure"]), flush=True)
            for arm in r37.ARMS:
                x = cat(lambda x: x["r1"][arm])
                rep, lure, foil = x[ty == 0], x[ty == 1], x[ty == 2]
                row["arms"][arm] = {"repeat": float(np.median(rep)), "lure": float(np.median(lure)),
                                    "foil": float(np.median(foil)), "auc_repeat_over_lure": ar.auc(rep, lure),
                                    "auc_repeat_over_foil": ar.auc(rep, foil), "auc_lure_over_foil": ar.auc(lure, foil)}
                v = row["arms"][arm]
                print("   {:12s} signal repeat {:.2f} lure {:.2f} foil {:.2f}; AUC repeat>lure {:.3f} repeat>foil {:.3f} "
                      "lure>foil {:.3f}".format(arm, v["repeat"], v["lure"], v["foil"], v["auc_repeat_over_lure"],
                                                v["auc_repeat_over_foil"], v["auc_lure_over_foil"]), flush=True)
            rec["by_r"][str(r)] = row
            path.write_text(json.dumps(rec, indent=1))
    print("Wrote", path)


if __name__ == "__main__":
    main()
