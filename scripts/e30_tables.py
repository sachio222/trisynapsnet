"""E30 tables: E29's tables per noise end (docs/e30_protocol.md), ranges over response
share s and lure fraction T, with the hippocampus-removed lure-minus-foil rate.

    python scripts/e30_tables.py SCORES EVAL_PARTS... --out results/e30_tables.md
"""

import argparse
import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

RUN = None
BASE = {("0.09", "a"): "9%, IT window", ("0.09", "b"): "9%, sustained 2 s",
        ("0.03", "a"): "3%, IT window", ("0.03", "b"): "3%, sustained 2 s"}
NOISE = {"low": "low noise end", "high": "high noise end"}
ENDS = {(n, f, w): "{}, {}".format(nn, name) for n, nn in NOISE.items() for (f, w), name in BASE.items()}
PEOPLE = {"rec": 0.786, "ldi": 0.360, "lure old": 0.403, "foil old": 0.026, "repeat old": 0.812}
PATIENTS = {"repeat old": 0.80, "lure old": 0.54, "foil old": 0.28}


def keys_for(n, f, w, keys):
    return [k for k in keys if k.startswith("{}_f{}_w{}_".format(n, f, w))]


def rng(cells, keys, readout, which, arm, m):
    v = [cells[k][readout][which][arm][m]["mean"] for k in keys]
    return min(v), max(v)


def fmt(lo, hi):
    return "{:.3f}".format(lo) if abs(hi - lo) < 0.0005 else "{:.3f} to {:.3f}".format(lo, hi)


def separations(ev, key):
    out = {}
    for r in ("p1", "p2", "p3"):
        t = torch.cat([torch.tensor(v["types"]) for v in ev["per_seed"].values()])
        f = torch.cat([torch.tensor(v["f"][key][r], dtype=torch.float64) for v in ev["per_seed"].values()])
        foil = f[t == 2]
        sd = foil.std().item()
        out[r] = {"repeat": (f[t == 0].mean().item() - foil.mean().item()) / sd,
                  "lure": (f[t == 3].mean().item() - foil.mean().item()) / sd}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scores")
    ap.add_argument("evaluation", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    sc = json.loads(Path(a.scores).read_text())
    ev = None
    for p in a.evaluation:
        d = json.loads(Path(p).read_text())
        if ev is None:
            ev = d
        else:
            ev["per_seed"].update(d["per_seed"])
    keys = list(sc["cells"])
    cells = sc["cells"]
    L = ["Evaluation seeds {}; criteria from background seeds {}. Means over seeds; each cell gives the "
         "range over response share s (0.051, 0.24) and lure fraction T (0.29, 0.41).".format(
             ", ".join(sc["evaluation_seeds"]), ", ".join(sc["background_seeds"])), ""]
    L += ["## Intact model, closer lures", "",
          "| End | Readout | REC | LDI | p(old \\| lure) | p(old \\| foil) | p(old \\| repeat) |",
          "|---|---|---|---|---|---|---|",
          "| people | | 0.786 | 0.360 | 0.403 | 0.026 | 0.812 |"]
    k0 = keys[0]
    E = cells[k0]["p1"]["close"]["no_perirhinal"]
    L.append("| perirhinal removed (E10 alone) | | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.3f} |".format(
        E["rec"]["mean"], E["ldi"]["mean"], E["lure old"]["mean"], E["foil old"]["mean"], E["repeat old"]["mean"]))
    for (n, f, w), name in ENDS.items():
        ks = keys_for(n, f, w, keys)
        for r in ("p1", "p2", "p3"):
            L.append("| {} | {} | {} |".format(name, r.upper(), " | ".join(
                fmt(*rng(cells, ks, r, "close", "intact", m))
                for m in ("rec", "ldi", "lure old", "foil old", "repeat old"))))
    L += ["", "## p(old | lure) by lure level, intact, closer lures", "",
          "| End | Readout | C1 | C2 | C3 | C4 | C5 |", "|---|---|---|---|---|---|---|"]
    L.append("| perirhinal removed | | {} |".format(" | ".join(
        "{:.3f}".format(E["lure old L{}".format(j)]["mean"]) for j in range(1, 6))))
    for (n, f, w), name in ENDS.items():
        ks = keys_for(n, f, w, keys)
        for r in ("p1", "p2", "p3"):
            L.append("| {} | {} | {} |".format(name, r.upper(), " | ".join(
                fmt(*rng(cells, ks, r, "close", "intact", "lure old L{}".format(j))) for j in range(1, 6))))
    L += ["", "## Hippocampus removed, closer lures", "",
          "| End | Readout | p(old \\| repeat) | p(old \\| lure) | p(old \\| foil) | lure minus foil |",
          "|---|---|---|---|---|---|",
          "| patients (Kirwan 2012, objects) | | 0.80 | 0.54 | 0.28 | 0.26 |"]
    for (n, f, w), name in ENDS.items():
        ks = keys_for(n, f, w, keys)
        for r in ("p1", "p2", "p3"):
            lmf = [cells[k][r]["close"]["no_hippocampus"]["lure old"]["mean"]
                   - cells[k][r]["close"]["no_hippocampus"]["foil old"]["mean"] for k in ks]
            L.append("| {} | {} | {} | {} |".format(name, r.upper(), " | ".join(
                fmt(*rng(cells, ks, r, "close", "no_hippocampus", m))
                for m in ("repeat old", "lure old", "foil old")), fmt(min(lmf), max(lmf))))
    L += ["", "## Hippocampus removed, separations from the rates (patients' measure)", "",
          "Phi^-1(p(old | repeat or lure)) - Phi^-1(p(old | foil)), rates clipped to 0.001 to 0.999.", "",
          "| End | Readout | repeats | lures |", "|---|---|---|---|",
          "| patients (Kirwan 2012) | | 1.42 | 0.68 |"]
    from statistics import NormalDist
    inv = lambda x: NormalDist().inv_cdf(min(max(x, 0.001), 0.999))
    for (n, f, w), name in ENDS.items():
        ks = keys_for(n, f, w, keys)
        for r in ("p1", "p2", "p3"):
            H = [cells[k][r]["close"]["no_hippocampus"] for k in ks]
            dr = [inv(h["repeat old"]["mean"]) - inv(h["foil old"]["mean"]) for h in H]
            dl = [inv(h["lure old"]["mean"]) - inv(h["foil old"]["mean"]) for h in H]
            L.append("| {} | {} | {} | {} |".format(name, r.upper(), fmt(min(dr), max(dr)), fmt(min(dl), max(dl))))
    L += ["", "## Other-drawer lures, intact", "",
          "| End | Readout | p(old \\| lure) | LDI |", "|---|---|---|---|"]
    for (n, f, w), name in ENDS.items():
        ks = keys_for(n, f, w, keys)
        for r in ("p1", "p2", "p3"):
            L.append("| {} | {} | {} | {} |".format(name, r.upper(),
                                                   fmt(*rng(cells, ks, r, "drawer", "intact", "lure old")),
                                                   fmt(*rng(cells, ks, r, "drawer", "intact", "ldi"))))
    L += ["", "## Familiarity separations, evaluation items, foil sd", "",
          "Patients' need: repeats 1.42, lures 0.68. Rule B reaches people's p(old | lure) at a lure "
          "separation of 3.77.", "",
          "| End | Readout | repeats over foils | closer lures over foils |", "|---|---|---|---|"]
    sep = {}
    for (n, f, w), name in ENDS.items():
        ks = keys_for(n, f, w, keys)
        for r in ("p1", "p2", "p3"):
            vals = [separations(ev, k)[r] for k in ks]
            sep["{} {}".format(name, r)] = vals
            L.append("| {} | {} | {} | {} |".format(
                name, r.upper(), fmt(min(v["repeat"] for v in vals), max(v["repeat"] for v in vals)),
                fmt(min(v["lure"] for v in vals), max(v["lure"] for v in vals))))
    L += ["", "## Model checks (first list of each evaluation seed)", "",
          "| List | s | mean count | ρ median | ρ pooled | P2 decrement | P1 at IT d, 1,024 cells |",
          "|---|---|---|---|---|---|---|"]
    for lk, rep in sc.get("checks", {}).items():
        for s, c in rep.items():
            L.append("| {} | {} | {:.3f} | {:.2f} | {:.2f} | {:.3f} | {:.2f} |".format(
                lk, s, c["mean_count"], c["rho_median"], c.get("rho_pooled", float("nan")),
                c["p2_decrement"], c["p1_it_d_1024_cells_z"]))
    Path(a.out).write_text("\n".join(L) + "\n")
    Path(a.out).with_suffix(".json").write_text(json.dumps({"separations": sep}))
    print("\n".join(L))


if __name__ == "__main__":
    main()
