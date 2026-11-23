"""Work backwards: what dentate drive at study lets 2% of CA3 cells fire when a cell sits
2.87 +- 1.29 mV from threshold in vivo (backward_cell.json)? Arithmetic only, no model run.

Values in the model: 280 mossy inputs per CA3 cell (recognition.MOSSY_IN_DEGREE, Watson and
colleagues, human); 2% of granule cells active per drawing (DG_TARGET, Ramirez-Amaya and
colleagues 2013); one mossy EPSP 9.6 mV in slices (Vyleta and colleagues 2016), x 0.756 at a
burst's first spike in the encoding state (nineteenth amendment probe). Rat value for comparison:
about 46 mossy inputs per CA3 pyramidal cell (Amaral, Ishizuka and Claiborne 1990), to be checked
against the source before any use.

1. Each active input alone is far above the distance to threshold, so a CA3 cell fires at study
   if it gets at least one active input. For 2% of CA3 cells to fire, the mean number of active
   inputs per cell must be -ln(0.98) = 0.0202, so the active share of granule cells per event is
   0.0202 / fan-in.
2. Alternatively, with 2% of granule cells active (5.6 inputs per cell), the summed input that
   puts only 2% of cells over threshold: mean x with P(N(x, sd_x) > distance) = 0.02.
3. In vivo, Zucca and colleagues 2017 recorded the population EPSP per light pulse of DG input
   at 0.18 to 1.69 mV; the model's summed drive at study is compared with that range.
"""
import json
import math
import sys
from statistics import NormalDist

N = NormalDist()
dist_mean, dist_sd = 2.870636291883506, 1.2856443195571234
unit = 9.6 * 0.756
target = 0.02
lam = -math.log(1 - target)
out = {"unit_epsp_at_study_mV": unit, "distance_to_threshold_mV": [dist_mean, dist_sd],
       "active_inputs_per_cell_for_2pct": lam}
for name, fan in (("human_280", 280), ("rat_46_unchecked", 46)):
    out["granule_share_needed_" + name] = lam / fan
    k = 0.02 * fan
    mean_drive = k * unit
    sd_drive = math.sqrt(k) * unit  # Poisson count of active inputs
    out["model_drive_2pct_granule_" + name] = {"active_inputs": k, "mean_mV": mean_drive,
                                               "sd_mV": sd_drive,
                                               "p_fire": 1 - N.cdf((dist_mean - mean_drive)
                                                                    / math.hypot(dist_sd, sd_drive))}
# summed drive (mean, no spread across cells) that fires 2% of cells
out["summed_drive_for_2pct_mV"] = dist_mean + N.inv_cdf(target) * dist_sd
out["zucca_population_epsp_mV"] = [0.18, 1.69]
json.dump(out, sys.stdout, indent=1)
print()
