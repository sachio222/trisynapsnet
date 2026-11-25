"""E36 step 4 arithmetic: recorded-like lure keep spread (step 3) together with a CA3 that
separates less (step 2, the "share" reading: each lure's CA3 phi mapped to a drive
correlation at CA3's 2% share and read back at share f). Solves f for hippocampus-alone
p(new | lure) 0.083 and reports the CA3 keep ratio there beside recorded 0.72 to 1.23, with
p(old | lure), p(similar | lure) and LDI as checks.

Writes results/e36_combined.json.
"""

import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import e35_arithmetic as ar  # noqa: E402
import e36_keep_need as kn  # noqa: E402

RES = REPO / "results"
OUT = RES / "e36_combined.json"
SPREADS = {"recorded_m2": 0.062 / 0.315, "x3_m2": 3 * 0.062 / 0.315}
SHARES = [0.02, 0.04, 0.08, 0.14, 0.25, 0.35, 0.49]


def load_T(cond):
    d = json.loads((RES / "e34_evaluation_{}.json".format(cond)).read_text())
    T = []
    for x in d["lists"]:
        T += x["T"]
    return np.array(T, dtype=float)


def main():
    sc = json.loads((RES / "e34_scores.json").read_text())
    rng = np.random.default_rng(0)
    res = {"conditions": {}}
    for cond in kn.CONDS:
        r1b, tyb, _, _ = kn.load("background", cond)
        r1e, tye, phie, _ = kn.load("evaluation", cond)
        Te = load_T(cond)
        to = float(np.quantile(r1b[tyb == 0], 1 - kn.P_OLD_REP))
        tn = float(np.quantile(r1b[tyb == 2], kn.P_NEW_FOIL))
        A = np.vstack([np.ones_like(phie), phie]).T
        coef, *_ = np.linalg.lstsq(A, r1e, rcond=None)
        resid = r1e - A @ coef
        L = tye == 1
        rep, unr = phie[tye == 0].mean(), phie[tye == 2].mean()
        tin = sc[cond]["keep"]["input"]["T"]
        foil_sim = float(np.mean((r1e[tye == 2] > tn) & (r1e[tye == 2] <= to)))
        rel = np.clip(phie[L] / rep, -0.05, 0.999)
        grid = np.round(np.unique(np.quantile(rel, np.linspace(0, 1, 41))), 4)
        rho = np.interp(rel, grid, [ar.solve_rho(kn.F_CA3, float(g)) if g > -0.02 else 0.0 for g in grid])
        rg = np.linspace(rho.min(), rho.max(), 25)
        lt = Te[L]
        order = np.argsort(lt)
        lt_s = lt[order]
        meanT = float(lt.mean())
        draws = {}
        for name, relsd in SPREADS.items():
            d = np.clip(rng.normal(meanT, relsd * meanT, 20000), 0, 1)
            pick = []
            for d0 in d:
                lo, hi = np.searchsorted(lt_s, d0 - 0.01), np.searchsorted(lt_s, d0 + 0.01)
                pick.append(order[rng.integers(lo, hi)] if hi > lo else order[min(lo, len(lt_s) - 1)])
            draws[name] = np.array(pick)

        def at(f):
            ph = np.array([ar.phi_out(f, float(r)) for r in rg])
            return np.interp(rho, rg, ph) * rep

        out = {"spreads": {}}
        for name, idx in draws.items():
            rows = {}
            for f in SHARES:
                phl = at(f)
                r1l = coef[0] + coef[1] * phl + resid[L]
                r = r1l[idx]
                old, new = float(np.mean(r > to)), float(np.mean(r <= tn))
                ratio = ((phl[idx].mean() - unr) / (rep - unr)) / (lt[idx].mean())
                rows[str(f)] = {"old": old, "similar": 1 - old - new, "new": new,
                                "ldi": 1 - old - new - foil_sim, "ca3_ratio": float(ratio)}
            out["spreads"][name] = rows
        out["input_T_mean"] = tin
        res["conditions"][cond] = out
    OUT.write_text(json.dumps(res, indent=1))
    for c, o in res["conditions"].items():
        print(c)
        for n, rows in o["spreads"].items():
            print("  ", n, " ".join("f{}: new {:.2f} old {:.2f} LDI {:.2f} ratio {:.2f} |".format(
                f, r["new"], r["old"], r["ldi"], r["ca3_ratio"]) for f, r in rows.items()))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
