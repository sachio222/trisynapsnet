"""E34 scoring (docs/e34_protocol.md, predictions 1 to 5).

R1 thresholds per condition and arm on background lists (young adults' p(old | repeat)
0.812 and p(new | foil) 0.820; Stark and colleagues 2013, Table 2), applied to the
evaluation lists. Lesion arms are scored with the intact model's thresholds ("fixed",
a lesion does not retune the criterion) and with their own ("own").

Keep fraction of a stage (input, DG, CA3 final state), E25's measure in phi form:
T = (mean phi(lure, source) - mean phi(foil, unrelated studied)) /
    (mean phi(repeat, source) - mean phi(foil, unrelated studied)).

    python -I scripts/e34_score.py            # every condition with both files
Writes results/e34_scores.json.
"""

import json
import math
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
from trisynapsnet.eval import behaviour as bh  # noqa: E402

RESULTS = REPO / "results"
OUT = RESULTS / "e34_scores.json"
P_OLD_REPEAT, P_NEW_FOIL = 0.812, 0.820
LESIONS = ("no_dg", "no_ca3", "no_recurrent", "ca1_partial")


def load(split, cond):
    p = RESULTS / "e34_{}_{}.json".format(split, cond)
    return json.loads(p.read_text()) if p.is_file() else None


def cat(lists, key, arm=None):
    out = []
    for x in lists:
        out += x[key][arm] if arm is not None else x[key]
    return out


def thresholds(bg, arm):
    sig = torch.tensor(cat(bg["lists"], "r1", arm), dtype=torch.float64)
    types = torch.tensor(cat(bg["lists"], "types"))
    return bh.calibrate(sig[types == 0], sig[types == 2], P_OLD_REPEAT, P_NEW_FOIL)


def mean(v):
    v = [x for x in v if x is not None and not (isinstance(x, float) and math.isnan(x))]
    return statistics.mean(v) if v else float("nan")


def summary(vals):
    v = [x for x in vals if not math.isnan(x)]
    if not v:
        return {"mean": float("nan"), "sd": float("nan"), "n": 0}
    return {"mean": statistics.mean(v), "sd": statistics.stdev(v) if len(v) > 1 else 0.0, "n": len(v)}


def spearman(x, y):
    def ranks(a):
        order = sorted(range(len(a)), key=lambda i: a[i])
        r = [0.0] * len(a)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and a[order[j + 1]] == a[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2.0
            i = j + 1
        return r
    rx, ry = ranks(x), ranks(y)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else float("nan")


def keep(lists, getter):
    """E25 keep fraction from per-item phi values (source, reference)."""
    rep, lure, foil = [], [], []
    by_bin = {b: [] for b in range(1, 6)}
    for x in lists:
        ps, pr = getter(x)
        for k, t in enumerate(x["types"]):
            if t == 0:
                rep.append(ps[k])
            elif t == 1:
                lure.append(ps[k])
                by_bin[x["bins"][k]].append(ps[k])
            else:
                foil.append(pr[k])
    r, f = mean(rep), mean(foil)
    d = r - f
    return {"repeat_phi": r, "lure_phi": mean(lure), "unrelated_phi": f,
            "T": (mean(lure) - f) / d if d else float("nan"),
            "T_by_bin": {b: ((mean(v) - f) / d if d and v else float("nan")) for b, v in by_bin.items()}}


def per_seed(lists):
    seeds = {}
    for x in lists:
        seeds.setdefault(x["seed"], []).append(x)
    return seeds


def rates_block(lists, arm, thr):
    """Per seed rates, REC, LDI and per-bin answers for one arm."""
    rows = []
    for seed, ls in sorted(per_seed(lists).items()):
        sig = torch.tensor(cat(ls, "r1", arm), dtype=torch.float64)
        types = torch.tensor(cat(ls, "types"))
        bins = torch.tensor(cat(ls, "bins"))
        r = bh.rates(sig, types, thr)
        p = bh.respond(sig, thr)
        row = {"rec": bh.rec(r), "ldi": bh.ldi(r)}
        for t in ("repeat", "lure", "foil"):
            for a in ("old", "similar", "new"):
                row["{}_{}".format(t, a)] = r[t][a]
        for b in range(1, 6):
            sel = (types == 1) & (bins == b)
            row["bin{}_old".format(b)] = p[sel, 0].mean().item()
            row["bin{}_similar".format(b)] = p[sel, 1].mean().item()
            row["bin{}_new".format(b)] = p[sel, 2].mean().item()
            row["bin{}_r1".format(b)] = sig[sel].mean().item()
        rows.append(row)
    return {k: summary([r[k] for r in rows]) for k in rows[0]}


def score_condition(cond):
    bg, ev = load("background", cond), load("evaluation", cond)
    if bg is None or ev is None:
        return None
    L = ev["lists"]
    arms = ev["arms"]
    thr = {a: thresholds(bg, a) for a in arms}
    res = {"thresholds": thr, "n_lists": {"background": len(bg["lists"]), "evaluation": len(L)},
           "seeds": sorted(per_seed(L)), "arms": {}}
    for a in arms:
        res["arms"][a] = {"own": rates_block(L, a, thr[a])}
        if a != "intact":
            res["arms"][a]["fixed"] = rates_block(L, a, thr["intact"])
    # lure signal against keep fraction, per lure (intact R1)
    T, r1 = [], []
    for x in L:
        for k, t in enumerate(x["types"]):
            if t == 1:
                T.append(x["T"][k])
                r1.append(x["r1"]["intact"][k])
    res["spearman_r1_T"] = spearman(T, r1)
    res["spearman_r1_bin"] = spearman([-b for x in L for k, b in enumerate(x["bins"]) if x["types"][k] == 1],
                                      r1)
    # keep fractions
    res["keep"] = {"input": keep(L, lambda x: (x["input_phi"], x["input_phi_ref"])),
                   "dg": keep(L, lambda x: (x["dg"]["phi_paired"], x["dg"]["phi_ref"])),
                   "ca3": keep(L, lambda x: (x["ca3"]["intact"]["phi_paired"], x["ca3"]["intact"]["phi_ref"]))}
    # completion of repeats: own stored pattern is the best match, and phi with it
    own, ph = [], []
    for x in L:
        c = x["ca3"]["intact"]
        for k, t in enumerate(x["types"]):
            if t == 0:
                own.append(1.0 if c["paired_overlap"][k] >= c["best_overlap"][k] - 1e-9 else 0.0)
                ph.append(c["phi_paired"][k])
    res["repeat_completion"] = {"own_best_share": mean(own), "phi_mean": mean(ph)}
    st = [x["study"] for x in L if x.get("study")]
    res["study"] = {"dg_cells_mean": mean([s["dg_cells_mean"] for s in st]),
                    "stored_cells_mean": mean([s["stored_cells_mean"] for s in st])}
    res["input_unrelated"] = mean([x["input_unrelated"] for x in L])
    return res


def main():
    out = {}
    for cond in inp.CONDITIONS:
        r = score_condition(cond)
        if r is None:
            continue
        out[cond] = r
        a = r["arms"]["intact"]["own"]
        print(cond, "REC {:.3f} LDI {:.3f} p(old|lure) {:.3f} p(sim|lure) {:.3f}".format(
            a["rec"]["mean"], a["ldi"]["mean"], a["lure_old"]["mean"], a["lure_similar"]["mean"]),
            "bins sim", [round(a["bin{}_similar".format(b)]["mean"], 3) for b in range(1, 6)],
            "keep DG {:.3f} CA3 {:.3f}".format(r["keep"]["dg"]["T"], r["keep"]["ca3"]["T"]))
    OUT.write_text(json.dumps(out, indent=1))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
