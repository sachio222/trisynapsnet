"""E89 arithmetic: what the dentate gyrus must hand CA3 for CA3 to keep the recorded lure similarity.

Two sparse threshold stages with Gaussian drives (no model run):

- Entorhinal code, share p = 0.0621. An item keeping kappa of its source shares
  s = kappa (1 - p) + p of the source's active units; a zero-mean random
  projection gives drives that correlate s across cells.
- A stage at share f turns drive correlation q into O_f(q) = P(both above t) / f,
  the share of the source's active cells active again (t = upper f quantile).
- DG: 2% active, drive correlation s (random projection, the model's DG).
- CA3: 2% active, feedforward drive = mossy (DG code) + perforant (entorhinal),
  drive correlation c = a d + (1 - a) s, with a the mossy share of drive variance.
- CA3 keep = (O(c_lure) - O(c_foil)) / (O(c_rep) - O(c_foil)); keep ratio =
  CA3 keep / entorhinal keep, the measure of results/e86.md (input keep T).

Steps: (1) solve a from E87's no-recurrent arm (exact-copy repeats); (2) check
that a against E88 (recorded repeat variability, other saved numbers); (3) with
a, solve the DG lure share CA3 needs for the recorded ratio, for each DG repeat
share; (4) set the E63 loop and the random DG beside that need; (5) the mossy
share that would give the recorded ratio with the random DG.

    python -I scripts/e89_dg_need.py
"""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P_EC, F = 0.0621, 0.02
T_IN = 0.681  # entorhinal lure keep (E47 input keep)
SQ2 = math.sqrt(2.0)


def Phi(x):
    return 0.5 * (1.0 + math.erf(x / SQ2))


def phi(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def quantile_upper(f):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 1.0 - Phi(mid) > f:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


T_CUT = quantile_upper(F)


def overlap(q, f=F, t=None):
    """Share of the source's active cells active again, drives correlated q."""
    t = T_CUT if t is None else t
    if q >= 1.0:
        return 1.0
    if q <= -1.0:
        return 0.0
    r = math.sqrt(1.0 - q * q)
    n, hi = 4000, t + 12.0
    h = (hi - t) / n
    s = 0.0
    for i in range(n + 1):
        x = t + i * h
        w = 0.5 if i in (0, n) else 1.0
        s += w * phi(x) * (1.0 - Phi((t - q * x) / r))
    return s * h / f


def ec_share(kappa):
    return kappa * (1 - P_EC) + P_EC


def ca3_keep(a, d_r, d_l, d_f, s_r, s_l, s_f):
    o = [overlap(a * d + (1 - a) * s) for d, s in ((d_r, s_r), (d_l, s_l), (d_f, s_f))]
    return (o[1] - o[2]) / (o[0] - o[2]), o[0]


def random_dg(R, T=T_IN):
    s_r, s_l, s_f = ec_share(R), ec_share(T * R), P_EC
    return (overlap(s_r), overlap(s_l), overlap(s_f)), (s_r, s_l, s_f)


def bisect(fn, lo, hi, target, n=60):
    flo = fn(lo) - target
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        fm = fn(mid) - target
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    out: dict = {"constants": {"p_ec": P_EC, "f": F, "t_in": T_IN}}

    # (1) mossy share a from E87, no recurrent synapses, exact copies
    e87 = {"u0.07": 0.255, "u0.19": 0.312}
    (dR, dL, dF), (sR, sL, sF) = random_dg(1.0)
    out["dg_random_exact"] = {"repeat": dR, "lure": dL, "foil": dF,
                              "keep": (dL - dF) / (dR - dF)}
    fit = {}
    for lvl, k in e87.items():
        a = bisect(lambda a: ca3_keep(a, dR, dL, dF, sR, sL, sF)[0], 0.0, 1.0, k)
        fit[lvl] = a
    out["mossy_share_fit_e87"] = fit
    a_mid = sum(fit.values()) / len(fit)

    # (2) check against E88 (full dynamics; E87 showed the loop leaves keep within 0.02)
    e88 = {("u0.07", 0.8): 0.368, ("u0.07", 0.67): 0.403,
           ("u0.19", 0.8): 0.494, ("u0.19", 0.67): 0.508}
    chk = []
    for (lvl, R), meas in e88.items():
        (dr, dl, df), (sr, sl, sf) = random_dg(R)
        k, rep = ca3_keep(fit[lvl], dr, dl, df, sr, sl, sf)
        chk.append({"level": lvl, "R": R, "a": fit[lvl], "dg_repeat": dr, "dg_lure": dl,
                    "predicted_ratio": k / T_IN, "measured_ratio_e88": meas,
                    "ca3_ff_repeat": rep})
    out["check_e88"] = chk

    # (3) DG lure share needed for the recorded ratio, per DG repeat share
    need = []
    for R in (1.0, 0.8, 0.67):
        s_r, s_l, s_f = ec_share(R), ec_share(T_IN * R), P_EC
        d_f = overlap(P_EC)
        for d_r in (0.59, 0.73, 0.84, 0.9, 1.0):
            for a in sorted(set([round(min(fit.values()), 3), round(a_mid, 3),
                                 round(max(fit.values()), 3)])):
                row: dict = {"R": R, "dg_repeat": d_r, "a": a}
                for target in (0.72, 0.9):
                    def fn(dl):
                        return ca3_keep(a, d_r, dl, d_f, s_r, s_l, s_f)[0] / T_IN
                    top = fn(d_r)
                    row[f"dg_lure_for_{target}"] = (bisect(fn, d_f, d_r, target)
                                                   if top >= target else None)
                    if row[f"dg_lure_for_{target}"] is not None:
                        dl = row[f"dg_lure_for_{target}"]
                        row[f"dg_keep_ratio_for_{target}"] = (dl - d_f) / (d_r - d_f) / T_IN
                row["ca3_ff_repeat"] = ca3_keep(a, d_r, 0.0, d_f, s_r, s_l, s_f)[1]
                need.append(row)
    out["need"] = need

    # (4) E63 loop outputs (b = 0.5, w >= 4) and the random DG, R 0.8
    s_r, s_l, s_f = ec_share(0.8), ec_share(T_IN * 0.8), P_EC
    d_f = overlap(P_EC)
    cand = []
    for name, lvl, d_r, d_l in (("random DG", "u0.07", overlap(s_r), overlap(s_l)),
                                ("random DG", "u0.19", overlap(s_r), overlap(s_l)),
                                ("E63 loop", "u0.07", 0.895, 0.38),
                                ("E63 loop", "u0.19", 0.96, 0.50)):
        k, rep = ca3_keep(fit[lvl], d_r, d_l, d_f, s_r, s_l, s_f)
        cand.append({"mechanism": name, "level": lvl, "dg_repeat": d_r, "dg_lure": d_l,
                     "dg_keep_ratio": (d_l - d_f) / (d_r - d_f) / T_IN,
                     "ca3_ratio": k / T_IN, "ca3_ff_repeat": rep})
    out["candidates_R0.8"] = cand

    # (5) mossy share giving the recorded ratio with the random DG, and the repeat cost
    mos = []
    for R in (1.0, 0.8, 0.67):
        (dr, dl, df), (sr, sl, sf) = random_dg(R)
        for target in (0.72, 0.9):
            def fn(a):
                return ca3_keep(a, dr, dl, df, sr, sl, sf)[0] / T_IN
            a = bisect(fn, 0.0, 1.0, target) if fn(0.0) >= target else None
            row = {"R": R, "target": target, "a_needed": a}
            if a is not None:
                row["ca3_ff_repeat"] = ca3_keep(a, dr, dl, df, sr, sl, sf)[1]
            row["ca3_ff_repeat_at_fit"] = ca3_keep(a_mid, dr, dl, df, sr, sl, sf)[1]
            mos.append(row)
    out["mossy_share_for_ratio"] = mos

    # (6) power law on saved CA3 numbers: phi_X - phi_F = A * kappa_X ** k,
    # kappa the share of the studied entorhinal code the item keeps (R, T R).
    # k from E87 (R 1, full dynamics), predictions for E88 (R 0.8, 0.67).
    res = ROOT / "results"
    e87f = {lvl: json.loads((res / f"e87_lure_{lvl}.json").read_text()) for lvl in ("u0.07", "u0.19")}
    pw = []
    for lvl in ("u0.07", "u0.19"):
        cond = f"{lvl}_T0.68"
        for arm in ("0.74", "control", "none"):
            r1 = e87f[lvl][cond][arm]
            keep1 = r1["ca3_keep"]
            k = math.log(keep1) / math.log(T_IN)
            row = {"level": lvl, "arm": arm, "k": k, "keep_R1": keep1,
                   "phi_repeat_R1": r1["phi_repeat"]}
            if arm != "none":
                for R in (0.8, 0.67):
                    r = json.loads((res / f"e88_repeat_R{R}_{lvl}.json").read_text())[cond][arm]
                    pred = r1["phi_foil"] + (r1["phi_repeat"] - r1["phi_foil"]) * R ** k
                    row[f"R{R}"] = {"phi_repeat_pred": pred, "phi_repeat_meas": r["phi_repeat"],
                                    "keep_pred": keep1, "keep_meas": r["ca3_keep"]}
            pw.append(row)
    out["power_law"] = pw
    # exponents implied by the recorded keep ratio (CA3 keep = T ** k)
    out["k_for_ratio"] = {str(x): math.log(x * T_IN) / math.log(T_IN) for x in (0.72, 0.9, 1.0, 1.23)}
    # DG stage exponent: E47 DG lure keep 0.41 at input keep 0.681; repeat 0.8 in, 0.59 out (E62)
    out["k_dg_model"] = {"from_lure": math.log(0.41) / math.log(T_IN),
                         "from_repeat": math.log(0.59) / math.log(0.8)}
    # DG exponents implied by recorded repeat reliability (in, out): Cholvin 2021 blocks, 2026 days
    out["k_dg_recorded"] = {"blocks_0.67_0.77": math.log(0.77) / math.log(0.67),
                            "days_0.785_0.89": math.log(0.89) / math.log(0.785),
                            "runs_0.37_0.515": math.log(0.515) / math.log(0.37)}

    # (7) a stable per-cell excitability bias in DG drive, variance share w:
    # drive correlation c = w + (1 - w) s for every pair, foils included.
    # Reported: DG repeat (R 0.8) and its exponent, DG lure keep (foil-subtracted)
    # and its exponent, foil overlap. Recorded beside it: repeat exponent 0.48 to 0.67.
    bias = []
    for w in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        def dg(s, w=w):
            return overlap(w + (1 - w) * s)
        d_f = dg(P_EC)
        d_r8, d_r1, d_l = dg(ec_share(0.8)), dg(ec_share(1.0)), dg(ec_share(T_IN))
        rep_n = (d_r8 - d_f) / (d_r1 - d_f)
        keep = (d_l - d_f) / (d_r1 - d_f)
        bias.append({"w": w, "dg_foil": d_f, "dg_repeat_R0.8": d_r8,
                     "repeat_norm": rep_n, "k_repeat": math.log(rep_n) / math.log(0.8),
                     "dg_lure_keep": keep, "k_lure": math.log(keep) / math.log(T_IN)})
    out["excitability_bias"] = bias

    path = ROOT / "results" / "e89_dg_need.json"
    path.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
