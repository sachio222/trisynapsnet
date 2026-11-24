"""E19 step 1b: the Gaussian-rectification rule with recorded values (docs/e19_protocol.md).

Carandini 2004 (PLoS Biol 2:e264; cat V1, anaesthetized, 22 cells recorded
intracellularly) describes firing as R(V) = k [V - V_thresh]+^n applied to
the instantaneous potential, which is Gaussian around its stimulus mean with
sd sigma. Mean rate for a mean depolarization dV above rest:

    r(dV) = E[ (V - V_thresh)+^n ],  V ~ N(V_rest + dV, sigma).

If the stimulus-evoked depolarization scales with the depressed excitatory
drive, a depression d turns dV into (1 - d) dV, and the cell's drop is
1 - r((1 - d) dV) / r(dV).

Recorded values used (read in full text):
- population: V_thresh - V_rest = 8.0 +- 4.2 mV, n = 1.1 +- 0.6 (N = 22);
- example simple cell (Fig. 1): V_thresh - V_rest = 5.1 mV, n = 1.2,
  V_rest = -60.4 mV, sigma 3.3 mV at rest (regression intercept), 2.8 mV for
  V_mean -70 to -65 and 4.0 mV for V_mean -55 to -50; mean potentials binned
  up to -54 mV (273 points) and -50 mV (21 points), so dV of 6.4 and 10.4 mV.

Outputs: the drop at the example cell's values; and, for the population
ends of D and n, the drop on a grid of dV (2 to 30 mV; the drop is not
monotonic in dV, so no single needed dV is solved), to set beside the
example cell's 6.4 to 10.4 mV. Writes results/e19_gauss_rect.json.
"""

import json
import math
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DS = (0.13, 0.21)
DV_GRID = (2, 4, 6, 8, 10, 12, 15, 20, 25, 30)
TARGETS = {"f0.25": 0.44, "f0.16": 0.11 / 0.16, "f0.38": 0.11 / 0.38, "f1": 0.11}


def rate(dv, D, sigma, n, steps=4000):
    """E[(V - D)+^n] for V ~ N(dv, sigma), V measured from rest."""
    lo = max(D, dv - 8 * sigma)
    hi = max(D, dv + 8 * sigma)
    if hi <= D:
        return 0.0
    h = (hi - lo) / steps
    s = 0.0
    for i in range(steps):
        v = lo + (i + 0.5) * h
        s += (v - D) ** n * math.exp(-0.5 * ((v - dv) / sigma) ** 2)
    return s * h / (sigma * math.sqrt(2 * math.pi))


def drop(dv, d, D, sigma, n):
    r0 = rate(dv, D, sigma, n)
    return 1 - rate((1 - d) * dv, D, sigma, n) / r0 if r0 > 0 else float("nan")


def need_dv(delta, d, D, sigma, n):
    """Smallest-drop side: drop falls as dv grows; bisect dv in 0.01 to 200 mV."""
    lo, hi = 0.01, 200.0
    if drop(hi, d, D, sigma, n) > delta:
        return None
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if drop(mid, d, D, sigma, n) > delta:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    out = {"example_cell": [], "population_need": []}
    for sigma in (2.8, 3.3, 4.0):
        for dv in (6.4, 10.4):
            for d in DS:
                out["example_cell"].append({"D": 5.1, "n": 1.2, "sigma": sigma, "dV": dv, "d": d,
                                            "drop": drop(dv, d, 5.1, sigma, 1.2)})
    for D in (3.8, 8.0, 12.2):
        for n in (0.5, 1.1, 1.7):
            for d in DS:
                row = {"D": D, "n": n, "sigma": 3.3, "d": d,
                       "drop_by_dV": {str(v): drop(v, d, D, 3.3, n) for v in DV_GRID}}
                out["population_need"].append(row)
    (REPO / "results" / "e19_gauss_rect.json").write_text(json.dumps(out, indent=1))
    for r in out["example_cell"]:
        print(r)
    for r in out["population_need"]:
        print(r)


if __name__ == "__main__":
    main()
