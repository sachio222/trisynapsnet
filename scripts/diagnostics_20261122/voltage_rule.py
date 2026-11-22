"""Read-only arithmetic. A cell fires when a brief potential reaches its voltage threshold.
Threshold distance (mV) across cells ~ normal(mu, sd), fitted to ONE recording (Vyleta 2016,
slice, from -70 mV: 9.6 mV gives 0.12; third EPSP of three, 3.12 x 9.6 = 30.0 mV, gives 0.82).
Then predict the others without refitting."""
from statistics import NormalDist

N = NormalDist()
p1, p3 = 0.12, 0.82
e1, e3 = 9.6, 9.6 * 3.12
z1, z3 = N.inv_cdf(p1), N.inv_cdf(p3)
sd = (e3 - e1) / (z3 - z1)
mu = e1 - z1 * sd
print("fit to the slice: distance from -70 mV = {:.1f} mV, sd {:.1f}".format(mu, sd))
print("independent: Linaro and colleagues 2022 thorny first-spike threshold -44 mV (quartiles -48, -39), "
      "distance from -70 = 26, sd = {:.1f}".format((48 - 39) / 1.349))


def p(x, m):
    return 100 * N.cdf((x - m) / sd)


print("\nuncertainty of the fit: p = 0.12 +- 0.08 and 0.82 +- 0.09")
for a, b in ((0.04, 0.73), (0.12, 0.82), (0.20, 0.91)):
    s = (e3 - e1) / (N.inv_cdf(b) - N.inv_cdf(a))
    print("  p1 {:.2f} p3 {:.2f}: mu {:.1f}, sd {:.1f}".format(a, b, e1 - N.inv_cdf(a) * s, s))
for rest, what in ((-57, "Zucca in vivo rest, whole cell"), (-65, "typical in vivo, for range"),
                   (-70, "Vyleta rest")):
    m = mu - (rest + 70)
    print("\nrest {} ({}): distance {:.1f} mV".format(rest, what, m))
    for x, obs in ((0.18, "0.05 Hz, 1.7%"), (0.48, "1 Hz, 3.6%"), (0.89, "3 Hz, 5.7%"),
                   (1.69, "10 Hz, 18.1%")):
        print("  EPSP {:.2f} mV: predicted {:.1f}%  (Zucca {}; chance about 5.2%)".format(x, p(x, m), obs))
    print("  EPSP 9.6 mV: {:.1f}%   30 mV: {:.1f}%".format(p(9.6, m), p(30, m)))
