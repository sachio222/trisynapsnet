"""E14 repeat spread (protocol addition 1), arithmetic on E10's scored
evaluation file (cand_p0.30, seeds 300 to 309), no model run.

People's p(old | repeat) 0.812 and p(old | lure) 0.403 put the old threshold
0.885 repeat sd below the repeat mean and 0.245 lure sd above the lure mean.
In E10 repeats' R1 varies far less than lures' R1, so a threshold that
misses 18.8% of repeats sits well above most lures. This file measures, per
arm, the repeat sd of R1 against the lure sd (closer lures), the repeat sd
of CA3 completion, and over repeats the slope of R1 on CA3 completion. It
solves for the repeat sd of CA3 completion that would make the repeat sd of
R1 equal the lure sd, if R1 followed completion along that slope with the
rest of its spread unchanged. Writes results/e14_repeat_spread.json.
"""
import json
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"


def f(x):
    return torch.tensor([float("nan") if v is None else v for v in x], dtype=torch.float64)


def main():
    rec = json.loads((RES / "e10_evaluation_n128_d1_cand_p0.30.json").read_text())
    arms = rec["arms"]
    per = {a: {"ratio": [], "rep_sd": [], "lure_sd": []} for a in arms}
    comp = {"rep_sd": [], "lure_sd": [], "slope": [], "corr": [], "resid_sd": []}
    # people's two rates as quantiles: the old threshold is the 18.8th
    # percentile of repeats and the 59.7th percentile of closer lures
    quant = {"r1_repeat_q188": [], "r1_lure_q597": [], "comp_repeat_q188": [],
             "comp_lure_q597": [], "comp_repeat_min_share_below_lure_q597": []}
    for seed, it in sorted(rec["per_seed"].items()):
        t = torch.tensor(it["types"])
        for a in arms:
            r = f(it["signal"]["r1"][a])
            rs, ls = r[t == 0].std().item(), r[t == 3].std().item()
            per[a]["ratio"].append(rs / ls)
            per[a]["rep_sd"].append(rs)
            per[a]["lure_sd"].append(ls)
        r = f(it["signal"]["r1"]["intact"])[t == 0]
        c = f(it["ca3"]["intact"]["paired_overlap"])[t == 0]
        cl = f(it["ca3"]["intact"]["paired_overlap"])[t == 3]
        cov = ((r - r.mean()) * (c - c.mean())).mean()
        slope = (cov / c.var(unbiased=False)).item()
        comp["slope"].append(slope)
        comp["corr"].append(torch.corrcoef(torch.stack([r, c]))[0, 1].item())
        comp["rep_sd"].append(c.std().item())
        comp["lure_sd"].append(cl.std().item())
        comp["resid_sd"].append((r - slope * c).std().item())
        rl = f(it["signal"]["r1"]["intact"])[t == 3]
        quant["r1_repeat_q188"].append(torch.quantile(r, 0.188).item())
        quant["r1_lure_q597"].append(torch.quantile(rl, 0.597).item())
        quant["comp_repeat_q188"].append(torch.quantile(c, 0.188).item())
        quant["comp_lure_q597"].append(torch.quantile(cl, 0.597).item())
        quant["comp_repeat_min_share_below_lure_q597"].append(
            (c <= torch.quantile(cl, 0.597)).double().mean().item())
    mean = lambda v: torch.tensor(v).mean().item()  # noqa: E731
    out = {"r1_by_arm": {a: {k: mean(v) for k, v in d.items()} for a, d in per.items()},
           "intact_completion": {k: mean(v) for k, v in comp.items()},
           "quantiles_for_people_rates": {k: mean(v) for k, v in quant.items()}}
    ic = out["intact_completion"]
    lure_sd = out["r1_by_arm"]["intact"]["lure_sd"]
    # repeat R1 variance = slope^2 var(c) + residual variance; solve var(c)
    need_var = (lure_sd ** 2 - ic["resid_sd"] ** 2) / ic["slope"] ** 2
    out["needed_repeat_completion_sd"] = need_var ** 0.5 if need_var > 0 else None
    out["needed_over_current"] = (out["needed_repeat_completion_sd"] / ic["rep_sd"]
                                  if out["needed_repeat_completion_sd"] else None)
    (RES / "e14_repeat_spread.json").write_text(json.dumps(out, indent=1))
    for a, d in out["r1_by_arm"].items():
        print("{:14s} repeat sd {:.4f} lure sd {:.4f} ratio {:.2f}".format(
            a, d["rep_sd"], d["lure_sd"], d["ratio"]))
    print(json.dumps({k: v for k, v in out.items() if k != "r1_by_arm"}, indent=1))


if __name__ == "__main__":
    main()
