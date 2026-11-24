"""E16 step 2: the vision-code lure overlap needed for a layer II C1 lure
overlap of 0.636 (E12's need for the familiarity module, readout P3).

Part A, arithmetic: E12's threshold map (scripts/e12_lure_overlap_solve.py),
inverted through both stages at the picture_lo shares.

Part B, synthetic probe of the implemented chain: entorhinal.Stage, perirhinal
then layer II, 20,449 cells each, 710 random inputs per cell, picture_lo
shares. Inputs are binary at the vision code's active share (0.063): each
item's latent is sqrt(c) g0 + sqrt(1 - c) e_i, with g0 shared by all items,
and a lure's private part is sqrt(q) e_src + sqrt(1 - q) e_new; each item keeps
its top share of units. c is set so unrelated overlap is near the vision
code's 0.373; q runs a grid of lure overlaps. Two wiring seeds.

Writes results/e16_needed_input_overlap.json.
"""

import importlib.util
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.model import entorhinal as ec  # noqa: E402

spec = importlib.util.spec_from_file_location("e12lo", REPO / "scripts" / "e12_lure_overlap_solve.py")
lo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lo)

RES = REPO / "results"
OUT = RES / "e16_needed_input_overlap.json"
N, K = 20449, 710
N_STUDY, N_PER_LEVEL = 64, 16
TARGETS = (0.70, 0.80, 0.85, 0.90, 0.93, 0.95, 0.96, 0.97, 0.98, 0.99, 0.995)
WIRING_SEEDS = (1601, 1602)


def binarize(Z, share):
    return ec.top_share(Z, share).float()


def main():
    torch.set_num_threads(4)
    ts = json.loads((RES / "e12_two_stage_solve.json").read_text())
    bs = json.loads((RES / "e12_backward_solve.json").read_text())
    lof = json.loads((RES / "e12_lure_overlap_solve.json").read_text())
    need = lof["module_need"]["p3"]["needed_mean"]
    need_sd = lof["module_need"]["p3"]["needed_sd"]
    share_in = bs["input"]["active_share"]
    u_in = bs["input"]["score"]
    s_prh, s_lec = ts["windows"]["picture"]["prh"], ts["windows"]["picture"]["lec"][0]
    res = {"need_layer2": need, "need_layer2_sd": need_sd, "input_share": share_in, "input_unrelated": u_in,
           "shares": [s_prh, s_lec], "k_in": K, "cells": N}

    # Part A: the map inverse, and the need band (need +- sd)
    inv = lambda t: lo.inverse(lo.inverse(t, s_lec), s_prh)  # noqa: E731
    res["map"] = {"needed_input_lure": inv(need), "needed_band": [inv(need - need_sd), inv(need + need_sd)],
                  "unrelated_out": lo.chain(u_in, [s_prh, s_lec]),
                  "vision_C1_out": lo.chain(bs["input"]["lure"]["1"], [s_prh, s_lec])}
    print("map", json.dumps(res["map"]), flush=True)

    # Part B: synthetic inputs
    c = lo.inverse(u_in, share_in)  # latent correlation giving binary overlap u_in
    g = torch.Generator().manual_seed(16)
    g0 = torch.randn(N, generator=g, dtype=torch.float64)
    E = torch.randn(N_STUDY, N, generator=g, dtype=torch.float64)
    study_lat = c ** 0.5 * g0 + (1 - c) ** 0.5 * E
    lures, src, lev = [], [], []
    for j, t in enumerate(TARGETS):
        r = lo.inverse(t, share_in)  # total latent correlation for binary overlap t
        q = (r - c) / (1 - c)
        for i in range(N_PER_LEVEL):
            e_new = torch.randn(N, generator=g, dtype=torch.float64)
            lures.append(c ** 0.5 * g0 + (1 - c) ** 0.5 * (q ** 0.5 * E[i] + (1 - q) ** 0.5 * e_new))
            src.append(i)
            lev.append(j)
    X = binarize(torch.cat([study_lat, torch.stack(lures)]).float(), share_in)
    S, L = X[:N_STUDY], X[N_STUDY:]

    def level_scores(Sx, Lx):
        out = []
        for j in range(len(TARGETS)):
            v = [ec.pair_score(Lx[k], Sx[src[k]]) for k in range(len(lev)) if lev[k] == j]
            out.append(sum(v) / len(v))
        return out

    res["synthetic"] = {"latent_c": c, "input_unrelated": ec.score(S), "input_lure": level_scores(S, L),
                        "targets": list(TARGETS), "per_seed": {}}
    print("input", res["synthetic"]["input_unrelated"], [round(x, 3) for x in res["synthetic"]["input_lure"]],
          flush=True)
    for sd in WIRING_SEEDS:
        t0 = time.time()
        chain = ec.Chain([ec.Stage(N, N, K, s_prh, seed=sd), ec.Stage(N, N, K, s_lec, seed=sd + 100)])
        P, Q = chain(X)
        row = {"prh_unrelated": ec.score(P[:N_STUDY]), "prh_lure": level_scores(P[:N_STUDY], P[N_STUDY:]),
               "lec_unrelated": ec.score(Q[:N_STUDY]), "lec_lure": level_scores(Q[:N_STUDY], Q[N_STUDY:])}
        # interpolate the input overlap at which layer II lure overlap reaches need (and need +- sd)
        xin, yout = res["synthetic"]["input_lure"], row["lec_lure"]

        def cross(t):
            for a in range(len(yout) - 1):
                if (yout[a] - t) * (yout[a + 1] - t) <= 0 and yout[a + 1] != yout[a]:
                    return xin[a] + (t - yout[a]) * (xin[a + 1] - xin[a]) / (yout[a + 1] - yout[a])
            return None
        row["needed_input_lure"] = cross(need)
        row["needed_band"] = [cross(need - need_sd), cross(need + need_sd)]
        row["seconds"] = time.time() - t0
        res["synthetic"]["per_seed"][str(sd)] = row
        print(sd, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()
                              if not isinstance(v, list)}), [round(x, 3) for x in row["lec_lure"]],
              row["needed_band"], flush=True)
        OUT.write_text(json.dumps(res, indent=1))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
