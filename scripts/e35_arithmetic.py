"""E35 arithmetic (before any model run): what DG and CA3 activity would the
model need for its lure keep to match recorded hippocampal units, and where
does that need sit beside the recorded activity?

1. Recorded target. Jannuzi and colleagues 2026 (E25 file results/e25_jannuzi_lures.json):
   binary T over a Poisson repeat, hippocampal units (CA3 and DG together) and IT
   units from the same monkeys and images. The target is the ratio HC / IT, the
   share of the input's lure keep that the hippocampus keeps. The recordings'
   own read share (the share of units above half peak on an image, a_u) is
   carried beside it.
2. Model now. E34 evaluation keep fractions (results/e34_scores.json) and the
   same ratio, stage keep / input keep.
3. Threshold arithmetic. A stage is read as cells whose summed drive passes a
   threshold set so a share f fires. Two items whose drives correlate rho share
   P(both) = Phi2(z, z; rho), z = Phi^-1(1 - f); phi = (P(both)/f - f)/(1 - f).
   rho for lure and unrelated pairs is solved from the model's own DG phi at its
   own share (E34), then held while f changes, giving the f at which the model's
   DG would keep the recorded share of its input's lure keep. CA3 the same, from
   CA3's phi (repeat-normalised as in E34).
   This treats each stage as one threshold on a Gaussian drive; it is a
   solving aid, checked by how well it reproduces E34's own unrelated phi.

Writes results/e35_arithmetic.json.
"""

import json
import math
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
OUT = RES / "e35_arithmetic.json"


def ndtri(p):
    """Inverse standard normal CDF (Acklam's rational approximation, refined)."""
    from statistics import NormalDist
    return NormalDist().inv_cdf(p)


def both_above(z, rho, n=400):
    """P(X > z, Y > z) for standard bivariate normal with correlation rho,
    by integrating over X with Gauss-Legendre nodes on [z, z + 9]."""
    from statistics import NormalDist
    nd = NormalDist()
    x, w = np.polynomial.legendre.leggauss(n)
    a, b = z, z + 9.0
    t = 0.5 * (b - a) * x + 0.5 * (b + a)
    s = math.sqrt(max(1e-12, 1 - rho * rho))
    pdf = np.exp(-0.5 * t * t) / math.sqrt(2 * math.pi)
    tail = np.array([1 - nd.cdf((z - rho * ti) / s) for ti in t])
    return float(0.5 * (b - a) * np.sum(w * pdf * tail))


def phi_out(f, rho):
    z = ndtri(1 - f)
    p = both_above(z, rho)
    return (p / f - f) / (1 - f)


def solve_rho(f, phi_target):
    lo, hi = -0.2, 0.9999
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if phi_out(f, mid) < phi_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def keep_at(f, rho_l, rho_u, rep=1.0):
    pl, pu = phi_out(f, rho_l), phi_out(f, rho_u)
    return (pl - pu) / (rep - pu), pl, pu


def main():
    jl = json.loads((RES / "e25_jannuzi_lures.json").read_text())
    w = "150_500ms_stored"
    rec = {}
    for m in ("FR", "VE", "FV"):
        row = {}
        for cut in ("all_pairs", "most_similar_third"):
            hc, it = jl["HC_" + m][w][cut], jl["IT_" + m][w][cut]
            row[cut] = {"HC_T": hc["binary_T_over_repeat"], "IT_T": it["binary_T_over_repeat"],
                        "ratio": hc["binary_T_over_repeat"] / it["binary_T_over_repeat"],
                        "HC_read_share_a_u": hc["binary_a_u"], "IT_read_share_a_u": it["binary_a_u"]}
        rec[m] = row
    ratios = [rec[m][c]["ratio"] for m in ("FR", "VE") for c in ("all_pairs", "most_similar_third")]
    target = {"ratio_min": min(ratios), "ratio_max": max(ratios),
              "basis": "HC / IT binary T over a Poisson repeat, monkeys FR and VE, all pairs and most similar third, 150 to 500 ms"}

    sc = json.loads((RES / "e34_scores.json").read_text())
    f_dg, f_ca3 = 600 / 30000, 67 / 3400  # E34 evaluation: 600.1 DG cells, 66.5 to 67.2 CA3 cells
    model, solve = {}, {}
    grid = [0.01, 0.02, 0.03, 0.04, 0.06, 0.08, 0.10, 0.14, 0.18, 0.25, 0.35]
    for cond, v in sc.items():
        if not (isinstance(v, dict) and "keep" in v):
            continue
        k = v["keep"]
        Tin = k["input"]["T"]
        row = {"input_T": Tin, "dg_T": k["dg"]["T"], "ca3_T": k["ca3"]["T"],
               "dg_ratio": k["dg"]["T"] / Tin, "ca3_ratio": k["ca3"]["T"] / Tin}
        model[cond] = row
        out = {}
        for stage, f in (("dg", f_dg), ("ca3", f_ca3)):
            s = k[stage]
            rep = s["repeat_phi"]
            # CA3 phi are taken relative to its repeat: lure and unrelated phi scaled by 1/rep
            pl, pu = s["lure_phi"] / rep, s["unrelated_phi"] / rep
            rl, ru = solve_rho(f, pl), solve_rho(f, pu)
            curve = {str(g): keep_at(g, rl, ru)[0] / Tin for g in grid}
            need = {}
            for lab, r in (("ratio_min", target["ratio_min"]), ("ratio_max", target["ratio_max"])):
                lo, hi = f, 0.49
                if keep_at(hi, rl, ru)[0] / Tin < r:
                    need[lab] = None
                    continue
                for _ in range(40):
                    mid = 0.5 * (lo + hi)
                    if keep_at(mid, rl, ru)[0] / Tin < r:
                        lo = mid
                    else:
                        hi = mid
                need[lab] = 0.5 * (lo + hi)
            out[stage] = {"share_now": f, "rho_lure": rl, "rho_unrelated": ru,
                          "check_ratio_at_share_now": keep_at(f, rl, ru)[0] / Tin,
                          "ratio_by_share": curve, "share_needed": need}
        solve[cond] = out

    recorded_activity = {
        "dg": {"value": "about 2% of granule cells Arc-positive after exploring (Ramirez-Amaya and colleagues 2013, abstract, as read for E10); "
                        "feedback inhibition saturates near 4% active (Braganza and colleagues 2020, Results)",
               "range": [0.02, 0.04], "note": "the 4% is the share at which inhibition stops growing, used as the upper end"},
        "ca3": {"value": "2% per event (stored-pattern size, E8b to E10); 14% to 18% active over minutes in one environment "
                         "(Alme and colleagues 2014, 0.14; Vazdarjanova and Guzowski 2004, about 18%; E10 sources), an upper bound on one event",
                "range": [0.02, 0.18]},
    }
    res = {"recorded": rec, "target": target, "model_E34": model, "solve": solve,
           "recorded_activity": recorded_activity}
    OUT.write_text(json.dumps(res, indent=1))
    print(json.dumps(target, indent=1))
    for c in model:
        print(c, {k: round(v, 3) for k, v in model[c].items()})
        for st in ("dg", "ca3"):
            o = solve[c][st]
            print("  ", st, "check", round(o["check_ratio_at_share_now"], 3), "need",
                  {k: (round(v, 3) if v else None) for k, v in o["share_needed"].items()},
                  "curve", {k: round(v, 2) for k, v in o["ratio_by_share"].items()})
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
