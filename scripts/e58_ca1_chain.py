"""E58 chain arithmetic: the CA1 patient's answers as a loss of recall signal.

Mitchnick and colleagues 2024, Table S1 (docs/sources/dg_partial_loss.md): case
BR, CA1 about 57% smaller, and her 13 controls. Under the two-question rule an
item is "recalled" when a signal exceeds a criterion, and only then called old
or similar. Equal-variance normal signal; d' against foils.

    python -I scripts/e58_ca1_chain.py
"""
import json
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
# old, similar, new (percent)
CTRL = {"target": (87.93, 9.54, 2.62), "lure": (42.23, 51.46, 5.38), "foil": (1.08, 8.38, 90.62)}
BR = {"target": (50.0, 7.81, 42.19), "lure": (25.0, 7.81, 67.82), "foil": (1.56, 0.0, 98.44)}
LEFT = 0.43


def rec(x):
    return (x[0] + x[1]) / (x[0] + x[1] + x[2])


out = {}
for name, d in (("controls", CTRL), ("BR", BR)):
    zf = N.inv_cdf(rec(d["foil"]))
    out[name] = {"recalled": {k: round(rec(v), 3) for k, v in d.items()}, "criterion_above_foil_mean": round(-zf, 2),
                 "dprime": {k: round(N.inv_cdf(rec(d[k])) - zf, 2) for k in ("target", "lure")},
                 "old_given_recalled": {k: round(v[0] / (v[0] + v[1]), 2) for k, v in d.items() if v[0] + v[1] > 0}}
c, b = out["controls"], out["BR"]
scale = LEFT ** 0.5
pred = {k: round(c["dprime"][k] * scale, 2) for k in ("target", "lure")}
out["ratio_BR_to_controls"] = {k: round(b["dprime"][k] / c["dprime"][k], 2) for k in ("target", "lure")}
out["sqrt_cells_left"] = round(scale, 3)
out["predicted_dprime"] = pred
for label, crit in (("BR_criterion", b["criterion_above_foil_mean"]), ("control_criterion", c["criterion_above_foil_mean"])):
    out["predicted_recalled_" + label] = {k: round(1 - N.cdf(crit - pred[k]), 2) for k in pred}
print(json.dumps(out, indent=1))
(RES / "e58_ca1_chain.json").write_text(json.dumps(out, indent=1))
