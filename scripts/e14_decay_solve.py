"""E14 repeat spread from forgetting (protocol addition 2), arithmetic on
E10's scored files, no model run.

E10 answers every test item from the state at the end of study, so no
item's signal depends on its lag (results/e14_lag.json). People's task has
lags (Stark and colleagues 2013, Materials and Methods: 128 study pictures,
"2s each, 0.5s ISI"; "Immediately following the encoding task", 192 test
pictures, 2 s each, 0.5 s ISI). An item studied at position i (0 to 127) and
tested at position j (0 to 191) has lag (128 - i) x 2.5 s + j x 2.5 s; the
instructions before the test are not timed in the paper and are set to 0.

Forgetting is applied to R1's advantage over foils: for a repeat or closer
lure, R1' = m_foil + (R1 - m_foil) x exp(-lag / tau), with m_foil the list's
mean foil R1; foils are unchanged. Study position is the item's paired
index; each item's test position is drawn at random over the 192 slots
(seeded). For each tau, thresholds are set again on background lists
transformed the same way, and evaluation lists (closer lures) are scored.
Run for CA1's answer weight w = 1 (E10) and w = 0 (direct entorhinal route).
Writes results/e14_decay_solve.json.
"""
import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e14_route_blend as rb  # noqa: E402

N_STUDY, N_TEST, SPACING_S = 128, 192, 2.5
TAUS = [60, 120, 240, 360, 480, 600, 900, 1200, 1800, 3600, 7200, float("inf")]


def lags(rec_paired, seed, salt):
    paired = torch.tensor(rec_paired)
    g = torch.Generator().manual_seed(1000 * int(seed) + salt)
    j = torch.randint(N_TEST, (len(paired),), generator=g).double()
    return (N_STUDY - paired.double()) * SPACING_S + j * SPACING_S


def load(split, salt):
    rec = json.loads((REPO / "results" / "e10_{}_n128_d1_cand_p0.30.json".format(split)).read_text())
    base = rb.load(split)
    for seed, it in rec["per_seed"].items():
        base[seed]["lag"] = lags(it["paired"], seed, salt)
    return base


def forget(data, w, tau):
    out = {}
    for seed, d in data.items():
        s = rb.blend(d, w).clone()
        t = d["types"]
        m = s[t == 2].mean()
        f = torch.zeros_like(s) if tau == 0 else torch.exp(-d["lag"] / tau)
        keep = (t == 0) | (t == 1) | (t == 3)
        s = torch.where(keep, m + (s - m) * f, s)
        out[seed] = {"types": t, "a": s, "b": s}
    return out


def main():
    bg, ev = load("background", 1), load("evaluation", 2)
    alllag = torch.cat([d["lag"][d["types"] == 0] for d in ev.values()])
    rows = []
    for w in (1.0, 0.0):
        for tau in TAUS:
            b, e = forget(bg, w, tau), forget(ev, w, tau)
            thr = rb.thresholds(b, 1.0)
            s = rb.summary([rb.seed_scores(d, 1.0, thr) for d in e.values()])
            rows.append({"w": w, "tau_s": tau if math.isfinite(tau) else None, **s})
            print("w {:.0f} tau {:>6}  spread {:.2f}  REC {:.3f}  LDI {:.3f}  old|lure {:.3f}  "
                  "old|foil {:.3f}  M2 {:.2f}  M4 {:.2f}".format(
                      w, tau, s["sd_repeat_over_lure"][0], s["rec"][0], s["ldi"][0],
                      s["old_lure"][0], s["old_foil"][0], s["M2"][0], s["M4"][0]))
    out = {"what": "R1 advantage over foils decays as exp(-lag / tau); lags from Stark and "
                   "colleagues 2013's timing, instructions set to 0 s",
           "repeat_lag_s": {"mean": alllag.mean().item(),
                            "q188": torch.quantile(alllag, 0.188).item(),
                            "q812": torch.quantile(alllag, 0.812).item(),
                            "max": alllag.max().item()},
           "people": rb.PEOPLE, "rows": rows}
    (REPO / "results" / "e14_decay_solve.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out["repeat_lag_s"]))


if __name__ == "__main__":
    main()
