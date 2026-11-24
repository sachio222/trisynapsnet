"""E18: E12's picture_lo module with fixed-size LTD on the synapses active at
study (trisynapsnet.model.perirhinal.FixedLTD; docs/e18_protocol.md).

    fam     the module's signals on background or evaluation lists, one end
            (d = 0.13 or 0.21); writes a file in E12's fam format, setting
            name "d0.13" or "d0.21". On evaluation lists it also measures
            delta_cell and the single-adapter transfer ratio T on initial
            weights, per list.
    score   familiarity criteria (foil anchor and repeat anchor, background
            file) and the scored cells against E12's hippocampus, for the
            seeds and lists the evaluation file holds.

    python scripts/e18_run.py fam --d 0.13 --split background --seeds 0 --out results/e18_fam_background_d0.13_probe.json
    python scripts/e18_run.py fam --d 0.13 --split evaluation --seeds 300 --lists 1 --out results/e18_fam_evaluation_d0.13_probe.json
    python scripts/e18_run.py score --tag probe
"""

import argparse
import importlib.util
import json
import platform
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RESULTS = REPO / "results"
RUN = _load("e12_run", "e12_run.py")
END = "picture_lo"
ENDS = (0.13, 0.21)
T_SOURCES = 32
ITEMS_PER_LIST = 512


def setting(d):
    return "d{}".format(d)


def module(list_seed):
    s = fm.SETTINGS[RUN.SETTING]
    return pr.FixedLTD(RUN.N, pr.cell_count(RUN.N, s["ratio"]), s["share"], pr.half_up(s["k_share"] * RUN.N),
                       seed=rc.derive("e11 perirhinal", list_seed), response_share=s["response_share"])


def physiology(m, study, test, types, level, paired, d):
    """delta_cell on the list's study drawings and T for the first T_SOURCES
    closer-lure sources, on initial weights."""
    out = {"delta_cell": pr.fixed_drop(m, list(study), d)}
    close = (types == 3).nonzero().flatten()
    foils = (types == 2).nonzero().flatten().tolist()
    sources = []
    for j in close.tolist():
        if int(paired[j]) not in sources:
            sources.append(int(paired[j]))
    pairs = []
    for n, s in enumerate(sources[:T_SOURCES]):
        tests = []
        for lv in range(1, 6):
            j = [k for k in close.tolist() if int(paired[k]) == s and int(level[k]) == lv][0]
            tests.append(test[j])
        tests.append(test[foils[n % len(foils)]])
        pairs.append((study[s], tests))
    same, cross = pr.fixed_transfer(m, pairs, d)
    out["T"] = {"C{}".format(j + 1): cross[j] / same for j in range(5)}
    out["T"]["foil"] = cross[5] / same
    out["same_loss"], out["cross_loss"] = same, cross
    return out


def cmd_fam(args):
    torch.set_num_threads(args.threads)
    codes = bh.Codes(bh.encode_split(args.split))
    layers = RUN.Layers(END)
    close = args.split == "evaluation"
    if close:
        enc = rc.Encoder(args.split, args.checkpoint)
        lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
        mags = [x["magnitude"] for x in lv["levels"]]
    name = setting(args.d)
    keys = pr.READOUTS + ("fam_after", "fam_naive")
    out = {"experiment": "e18", "split": args.split, "end": END, "setting": name, "d": args.d,
           "lists": args.lists, "per_seed": {}, "physiology": [], "machine": platform.platform()}
    start = time.time()
    for seed in args.seeds:
        items = {"types": [], "paired": [], "level": [], "f": {name: {k: [] for k in keys}}}
        for i in range(args.lists):
            t0 = time.time()
            lst, study, test = fm.build(args.split, seed, i, codes)
            types, paired = lst["types"].clone(), lst["paired"].clone()
            level = torch.zeros(len(types), dtype=torch.long)
            if close:
                cc, cl, cp = rc.closer_lures(enc, codes, lst, mags, ca3space.generator(
                    "e8b distort", args.split, fm.LOAD, fm.PER_CHAR, seed, i))
                test = torch.cat([test, cc.float()])
                types = torch.cat([types, torch.full((len(cl),), 3, dtype=types.dtype)])
                paired = torch.cat([paired, cp])
                level = torch.cat([level, cl])
            ls = seed * 1000 + i
            m = module(ls)
            S, X = RUN.fam_codes(layers, study, ls), RUN.fam_codes(layers, test, ls)
            if close:
                ph = physiology(m, S, X, types, level, paired, args.d)
                ph.update(seed=seed, list=i)
                out["physiology"].append(ph)
                print("seed {} list {} physiology {}".format(seed, i, json.dumps(ph["T"])), flush=True)
            r_study = fm.study_list(m, S, args.d)
            sig = fm.test_signals(m, X)
            for k, v in sig.items():
                items["f"][name][k] += bh.round_list(v, 8)
            items["types"] += types.tolist()
            items["paired"] += paired.tolist()
            items["level"] += level.tolist()
            pw = m.w[m.plastic]
            out.setdefault("lists_log", []).append({
                "seed": seed, "list": i, "study_active_familiarity_share": (r_study[:, m.plastic] > 0).double().mean().item(),
                "study_active_by_quartile": [(r_study[32 * q:32 * (q + 1)][:, m.plastic] > 0).double().mean().item()
                                             for q in range(4)],
                "mean_plastic_weight": pw.mean().item()})
            del m
            print("seed {} list {} ({:.0f} s, peak {:.2f} GB)".format(seed, i, time.time() - t0, rc.peak_rss_gb()),
                  flush=True)
        out["per_seed"][str(seed)] = items
        out["seconds"] = time.time() - start
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(out))
    return out


def sliced(hip, fam):
    """E12's hippocampal items cut to the lists the module file holds."""
    n = ITEMS_PER_LIST * fam["lists"]
    out = {"per_seed": {}}
    for seed in fam["per_seed"]:
        h = hip["per_seed"][seed]
        out["per_seed"][seed] = {"types": h["types"][:n], "paired": h["paired"][:n], "level": h["level"][:n],
                                 "similarity": h["similarity"][:n],
                                 "signal": {"r1": {a: h["signal"]["r1"][a][:n] for a in ("intact", "ca1_partial")}}}
    return out


def cmd_score(args):
    T12 = _load("make_e12_table", "make_e12_table.py")
    T11 = T12.T11
    f = T12.files(END)
    hb, he = json.loads(f["hb"].read_text()), json.loads(f["he"].read_text())
    name = RUN.condition(END)
    edges = json.loads(T12.T10.E8B.E8_CALIBRATION.read_text())["bin_edges"]
    cal = T12.hippo_cal(hb, name, edges)
    T11.HIPPO = name
    res = {"tag": args.tag, "ends": {}}
    for d in ENDS:
        s = setting(d)
        fb = json.loads((RESULTS / "e18_fam_background_{}_{}.json".format(s, args.tag)).read_text())
        fe = json.loads((RESULTS / "e18_fam_evaluation_{}_{}.json".format(s, args.tag)).read_text())
        hip = sliced(he, fe)
        T12.aligned(fe, hip)
        crit = T11.criteria(fb, [s])
        cells = {}
        for rule in fm.RULES:
            for anchor in fm.ANCHORS:
                for k in pr.READOUTS:
                    key = "rule {}, {} anchor, {}".format(rule, anchor, k.upper())
                    cells[key] = T11.score_cell(fe, hip, cal, s, k, anchor, rule, "close", crit)
        ph = fe["physiology"]
        mean = lambda key: sum(p["T"][key] for p in ph) / len(ph)  # noqa: E731
        res["ends"][s] = {"criteria": crit, "cells": cells,
                          "T": {k: mean(k) for k in ("C1", "C2", "C3", "C4", "C5", "foil")},
                          "delta_cell": sum(p["delta_cell"] for p in ph) / len(ph),
                          "lists_log": fe.get("lists_log", []) + fb.get("lists_log", [])}
        # the module-free reference: E12's hippocampus on the same items
        res["ends"][s]["hippocampus_alone"] = T11.score_cell(fe, hip, cal, s, "p3", "foil", "B", "close", crit)[
            "no_perirhinal"]
    out = RESULTS / "e18_scores_{}.json".format(args.tag)
    out.write_text(json.dumps(res, indent=1))
    for s, r in res["ends"].items():
        print(s, "T", json.dumps(r["T"]), "delta_cell", r["delta_cell"])
        for key, c in r["cells"].items():
            if "foil anchor" not in key:
                continue
            nh, it = c["no_hippocampus"], c["intact"]
            print("  {}: no hippocampus lure {:.3f} foil {:.3f} excess {:.3f} | intact REC {:.3f} LDI {:.3f} "
                  "lure {:.3f}".format(key, nh["lure old"]["mean"], nh["foil old"]["mean"],
                                       nh["lure old"]["mean"] - nh["foil old"]["mean"], it["rec"]["mean"],
                                       it["ldi"]["mean"], it["lure old"]["mean"]))
    print("Wrote", out)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    q = sub.add_parser("fam")
    q.add_argument("--d", type=float, choices=ENDS, required=True)
    q.add_argument("--split", choices=("background", "evaluation"), required=True)
    q.add_argument("--seeds", nargs="+", type=int, required=True)
    q.add_argument("--lists", type=int, default=8)
    q.add_argument("--threads", type=int, default=2)
    q.add_argument("--checkpoint", default=str(rc.omniglot.DEFAULT_CHECKPOINT))
    q.add_argument("--out", required=True)
    q.set_defaults(func=cmd_fam)
    s = sub.add_parser("score")
    s.add_argument("--tag", required=True)
    s.set_defaults(func=cmd_score)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
