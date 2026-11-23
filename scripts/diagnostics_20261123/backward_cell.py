"""Work backwards from recordings to what the cell must be. Arithmetic only, no model run.

1. In vivo (Zucca and colleagues 2017, anaesthetised mice; spike probability per light pulse within
   30 ms, averaged over cells): 1.7% at 0.05 Hz, 3.6% at 1 Hz, 5.7% at 3 Hz, 18.1% at 10 Hz, with mean
   EPSPs 0.18, 0.48, 0.89 and 1.69 mV. A cell spikes if its EPSP closes its distance to threshold; the
   distance is normal across cells and moments with mean m and sd s (background activity included).
   Fit m and s by least squares on the probit scale to the four points, and also solve exactly from two
   points (0.18 and 1.69 mV). Compare with the threshold estimated from Guzman and colleagues 2016:
   3.3 coincident unitary inputs in vivo (3.3 x 0.56 = 1.85 mV peaks; summed at 50 Hz with the 54.4 ms
   decay, 3.3 x 0.56 x 2.72 = 5.0 mV).
2. Slices (Vyleta, Borges-Merjane and Jonas 2016): one 9.6 mV mossy EPSP fires 12%, the third of three
   at 50 Hz fires 82%. With the slice threshold N(21.0, 9.7) mV, what peak depolarisation at the third
   gives 82%, and how does it compare with the linear sum of the three EPSPs (ratios 1, 2.57, 3.12)?
"""
import json
import sys
from statistics import NormalDist

N = NormalDist()
epsp = [0.18, 0.48, 0.89, 1.69]
p = [0.017, 0.036, 0.057, 0.181]
z = [N.inv_cdf(x) for x in p]
# probit model: z = (x - m) / s  ->  z = a + b x with b = 1/s, a = -m/s
n = len(epsp)
mx, mz = sum(epsp) / n, sum(z) / n
b = sum((x - mx) * (y - mz) for x, y in zip(epsp, z)) / sum((x - mx) ** 2 for x in epsp)
a = mz - b * mx
s, m = 1 / b, -a / b
fit = [N.cdf((x - m) / s) for x in epsp]
s2 = (epsp[3] - epsp[0]) / (z[3] - z[0])
m2 = epsp[0] - z[0] * s2
out = {"in_vivo": {"distance_to_threshold_mean_mV": m, "sd_mV": s,
                   "fit_probabilities": dict(zip(map(str, epsp), fit)),
                   "recorded": dict(zip(map(str, epsp), p)),
                   "two_point_solution_mV": {"mean": m2, "sd": s2},
                   "guzman_threshold_mV": {"peaks": 3.3 * 0.56, "summed_at_50Hz": 3.3 * 0.56 * 2.72}}}
mu, sd = 21.0, 9.7
need = mu + N.inv_cdf(0.82) * sd
linear = 9.6 * (1 + 2.57 + 3.12)
out["slice_burst"] = {"third_peak_needed_mV": need, "linear_sum_mV": linear, "ratio": need / linear,
                      "third_epsp_alone_mV": 9.6 * 3.12,
                      "one_input_check": N.cdf((9.6 - mu) / sd)}
json.dump(out, sys.stdout, indent=1)
print()
