"""E51 arithmetic (no run): what familiarity curve against lure similarity do recorded values give,
and does it supply the bin gradient E50 needs?

Line through two recorded points: a repeat (keep 1) has familiarity 1.42, the mean lure (keep 0.68)
has 0.68 (Kirwan 2012). Spread of keep across pairs: relative sd 0.062/0.315 (recorded, E36).
Criterion c = 0.904 and recall 0.98 from E50. People's bins from Stark 2013.
"""
import json
from pathlib import Path
from statistics import NormalDist

N = NormalDist()
RES = Path(__file__).resolve().parents[1] / "results"
MEAN, REL = 0.679, 0.062 / 0.315
C, REC = 0.904, 0.98
PEOPLE = [0.66, 0.52, 0.38, 0.30, 0.18]
NEED = [1.30, 0.95, 0.64, 0.40, 0.01]
MODEL_KEEP = [0.717, 0.710, 0.657, 0.650, 0.641]          # E50, keep by MST bin in the model's lists

slope = (1.42 - 0.68) / (1.0 - MEAN)
k0 = MEAN - 0.68 / slope
fam = lambda k: max(0.0, slope * (k - k0))
old = lambda mu: REC * (1 - N.cdf(C - mu))
sd = REL * MEAN
# quintile means of a normal, in sd
zq = [sum(N.inv_cdf((i + 0.5) / 1000) for i in range(a, a + 200)) / 200 for a in (800, 600, 400, 200, 0)]
out = {"slope": slope, "zero_at_keep": k0, "keep_sd": sd, "rows": []}
print("line: familiarity = {:.2f} x (keep - {:.2f}); keep sd across pairs {:.3f}".format(slope, k0, sd))
for b in range(5):
    k_sorted = MEAN + zq[b] * sd
    row = {"bin": b + 1, "people": PEOPLE[b], "needed_mu": NEED[b],
           "prop_sorted": old(0.68 * k_sorted / MEAN), "line_sorted_mu": fam(k_sorted), "line_sorted": old(fam(k_sorted)),
           "line_model_lists": old(fam(MODEL_KEEP[b]))}
    out["rows"].append(row)
    print("bin {} people {:.2f} | proportional, bins sorted by keep {:.2f} | line, sorted: mu {:.2f} old {:.2f} (needed mu {:.2f}) | line, model's lists {:.2f}".format(
        b + 1, PEOPLE[b], row["prop_sorted"], row["line_sorted_mu"], row["line_sorted"], NEED[b], row["line_model_lists"]))
rho = (MODEL_KEEP[0] - MODEL_KEEP[4]) / ((zq[0] - zq[4]) * sd)
out["bin_keep_range_ratio"] = rho
print("keep range across bins in the model's lists / range if bins were sorted by keep: {:.2f}".format(rho))
(RES / "e51_curve.json").write_text(json.dumps(out, indent=1))
