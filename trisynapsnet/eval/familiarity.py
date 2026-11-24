"""E11: a perirhinal familiarity signal beside the E10 hippocampus.

Builds the perirhinal module (trisynapsnet.model.perirhinal) for every
list, studies the list's drawings once in study order, and reads the
familiarity signal of every test item. The hippocampal answers come from
E10's result files for `cand_p0.30`, item for item; this module never
reruns the hippocampus. Protocol: docs/e11_protocol.md.

Commands:
    probe        one background list (seed 400, list 0), every setting;
                 time and memory only, under results/logs/
    physiology   eta for each setting, then the physiology checks on
                 background lists of seeds 400 to 409 (part files)
    run          familiarity signals on E10's background (0 to 9) or
                 evaluation (300 to 309) lists (part files)
    merge        part files into one result file

Example:
    python -m trisynapsnet.eval.familiarity physiology --settings anchor rat
    python -m trisynapsnet.eval.familiarity run --split evaluation --seeds 300 301
"""

import argparse
import json
import math
import platform
import time
from pathlib import Path

import torch

from trisynapsnet.eval import behaviour as bh
from trisynapsnet.eval import ca3space
from trisynapsnet.eval import recognition as rc
from trisynapsnet.model import modules
from trisynapsnet.model import perirhinal as pr

RESULTS = bh.REPO / "results"
LOGS = RESULTS / "logs"
LOAD, PER_CHAR = rc.HUMAN_LOAD, 1
HIPPOCAMPUS = "cand_p0.30"
E10_FILE = "e10_{}_n128_d1_" + HIPPOCAMPUS + ".json"
PHYSIOLOGY_SEEDS = tuple(range(400, 410))
CALIBRATION_SEEDS = tuple(range(0, 10))
EVALUATION_SEEDS = tuple(range(300, 310))

# Item 13 of the protocol and its pre-run addition (2026-11-24): the anchored
# setting and each range end a source states, one at a time. delta is the
# drop of the familiarity cells' summed rate at an immediate repeat
# (delta_cell): 0.44 = TE's 11% grand mean carried by 25% of cells, 0.22 =
# TE's drop per signal-carrying unit (Meyer and Rust 2018).
_ANCHOR = {"ratio": 1.66, "share": 0.25, "k_share": modules.PP_SHARE, "delta": 0.44}
SETTINGS = {
    "anchor": dict(_ANCHOR),
    "rat": dict(_ANCHOR, ratio=0.47),
    "f9.7": dict(_ANCHOR, share=0.097),
    "d22": dict(_ANCHOR, delta=0.22),
    # E11b (docs/e11b_protocol.md): threshold set so a share s of cells
    # respond to each picture (Mruczek and Sheinberg 2012: 0.20 and 0.24).
    "s20": dict(_ANCHOR, response_share=0.20),
    "s24": dict(_ANCHOR, response_share=0.24),
    "s20_d22": dict(_ANCHOR, response_share=0.20, delta=0.22),
}
E11B = ("s20", "s24", "s20_d22")
S1_RANGE = (0.17, 0.47)       # Sawamura, Orban and Vogels 2006, computed
S1_PAIRS, S1_RD_MAX = 25, 0.2
# Physiology pass range for C1 (pre-run addition): share of responsive cells.
SUPPRESSED_RANGE = (0.097, 0.25)
SIGN_P = 0.05
# People's rates (Stark and colleagues 2013, Table 2, ages 20 to 39).
P_OLD_REPEAT, P_OLD_FOIL = 0.812, 0.026
ANCHORS = ("repeat", "foil")
RULES = ("A", "B")


# ---------------------------------------------------------------- decisions

def combine(R, pF, rule):
    """Answer probabilities (items, 3: old, similar, new) from the
    hippocampal answer R (items, 3) and the probability pF that the
    familiarity signal passes its criterion.

    A, familiarity or recall: old if either passes.
    B, recall first: the hippocampus's old and similar answers stand;
       familiarity decides only what the hippocampus calls new.
    """
    R = torch.as_tensor(R, dtype=torch.float64)
    pF = torch.as_tensor(pF, dtype=torch.float64).flatten()
    o, s, n = R[:, 0], R[:, 1], R[:, 2]
    if rule == "A":
        return torch.stack([pF + (1 - pF) * o, (1 - pF) * s, (1 - pF) * n], dim=1)
    if rule == "B":
        return torch.stack([o + n * pF, s, n * (1 - pF)], dim=1)
    raise ValueError(rule)


def criterion(repeat_signal, foil_signal, anchor):
    """theta_F from E10's rule on F alone: repeat anchor, p(old | repeat)
    0.812; foil anchor, p(old | foil) 0.026. Ties take the answer with
    probability q (behaviour.threshold_for)."""
    if anchor == "repeat":
        t, q = bh.threshold_for(repeat_signal, P_OLD_REPEAT, above=True)
    elif anchor == "foil":
        t, q = bh.threshold_for(foil_signal, P_OLD_FOIL, above=True)
    else:
        raise ValueError(anchor)
    return {"theta": t, "q": q, "anchor": anchor}


def p_pass(signal, thr):
    s = torch.as_tensor(signal, dtype=torch.float64).flatten()
    return (s > thr["theta"]).double() + thr["q"] * (s == thr["theta"]).double()


def sign_test_less(n_less, n_more):
    """One-sided sign test that decreases outnumber increases: P(X >= n_less)
    for X ~ Binomial(n_less + n_more, 1/2); 1 when there are no changes."""
    n = n_less + n_more
    if n == 0:
        return 1.0
    return sum(math.comb(n, k) for k in range(n_less, n + 1)) / 2 ** n


def _tail_table(n_max):
    """tail[n, k] = P(X >= k), X ~ Binomial(n, 1/2), for n, k <= n_max."""
    t = torch.ones(n_max + 1, n_max + 2, dtype=torch.float64)
    for n in range(n_max + 1):
        for k in range(n + 2):
            t[n, k] = sign_test_less(k, n - k) if k <= n else 0.0
    return t


def falls(levels):
    """C1 above C5, and no step to a less similar level rises by more than 0.05."""
    v = list(levels)
    return v[0] > v[-1] and all(b - a <= 0.05 for a, b in zip(v, v[1:]))


# ---------------------------------------------------------------- the module per list

def module_for(setting, n_in, list_seed):
    s = SETTINGS[setting]
    return pr.Perirhinal(n_in, pr.cell_count(n_in, s["ratio"]), s["share"],
                         pr.half_up(s["k_share"] * n_in),
                         seed=rc.derive("e11 perirhinal", list_seed),
                         response_share=s.get("response_share"))


def build(split, seed, i, codes):
    lst = bh.build_list(codes.n_characters, LOAD, PER_CHAR,
                        ca3space.generator("e8 list", split, LOAD, PER_CHAR, seed, i))
    study = codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()])
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    return lst, study, test


def study_list(m, study, eta):
    """Every studied drawing viewed once in study order; (drawings, cells)
    rates at each drawing's first viewing."""
    return torch.stack([m.view(x, eta) for x in study])


def test_signals(m, test):
    """Per test item: P1 to P3, and the familiarity cells' mean rate after
    study and with initial weights (protocol item 23)."""
    out = {k: [] for k in pr.READOUTS + ("fam_after", "fam_naive")}
    for x in test:
        r = m.respond(x)
        for k, v in pr.readouts(r, m.plastic).items():
            out[k].append(v)
        out["fam_after"].append(r[m.plastic].mean().item())
        out["fam_naive"].append(m.respond(x, naive=True)[m.plastic].mean().item())
    return out


def specificity(m, study, eta, list_seed, pairs=S1_PAIRS, rd_max=S1_RD_MAX):
    """E11b check S1 on the module's initial weights: pooled cross-adaptation
    ratio over random pairs of study drawings (Sawamura and colleagues'
    paradigm, trisynapsnet.model.perirhinal.cross_adaptation)."""
    g = torch.Generator().manual_seed(rc.derive("e11b pairs", list_seed))
    same = cross = 0.0
    for _ in range(pairs):
        i, j = torch.randperm(len(study), generator=g)[:2].tolist()
        r = pr.cross_adaptation(m, study[i], study[j], eta, rd_max)
        same += r["same_loss"]
        cross += r["cross_loss"]
    return {"s1_same_loss": same, "s1_cross_loss": cross}


def extra_loss_by_quartile(m, test, types, paired):
    """E11b check S2: repeats' loss over foils' loss of familiarity-cell rate
    from initial weights after study, by quartile of study position (first
    studied first); and the foils' loss."""
    def loss(rows):
        a = sum(m.respond(test[j])[m.plastic].sum().item() for j in rows)
        n = sum(m.respond(test[j], naive=True)[m.plastic].sum().item() for j in rows)
        return 1.0 - a / n if n > 0 else float("nan")
    foils = (types == 2).nonzero().flatten().tolist()
    fl = loss(foils)
    rep = (types == 0).nonzero().flatten()
    out = []
    for q in range(4):
        rows = [int(j) for j in rep if 32 * q <= int(paired[j]) < 32 * (q + 1)]
        out.append(loss(rows) - fl if rows else float("nan"))
    return {"s2_extra_loss_by_quartile": out, "foil_loss_after_list": fl}


def physiology(m, r_study, test, types, paired, list_seed, tail):
    """Protocol items 17 to 19 for one list."""
    rep = (types == 0).nonzero().flatten()
    ps = paired[rep]
    Rs = r_study[ps]
    Rt = torch.stack([m.respond(test[j]) for j in rep.tolist()])
    drove = Rs > 0
    less = ((Rt < Rs) & drove).sum(dim=0)
    more = ((Rt > Rs) & drove).sum(dim=0)
    n = less + more
    p_less = tail[n, less]
    p_more = tail[n, more]
    sup = p_less < SIGN_P
    inc = p_more < SIGN_P
    responsive = (r_study > 0).any(dim=0)
    quart = {}
    for q in range(4):
        sel = (ps >= 32 * q) & (ps < 32 * (q + 1))
        a = Rs[sel].sum().item()
        quart[str(q + 1)] = 1.0 - Rt[sel].sum().item() / a if a > 0 else float("nan")
    g = torch.Generator().manual_seed(rc.derive("e11 correlation", list_seed))
    cells = torch.randperm(m.n_cells, generator=g)[:500]
    X = r_study[:, cells].double()
    keep = X.std(dim=0) > 0
    C = torch.corrcoef(X[:, keep].T)
    off = C[~torch.eye(C.shape[0], dtype=torch.bool)]
    pw = m.w[m.plastic]
    return dict(extra_loss_by_quartile(m, test, types, paired), **{
            "suppressed_share": sup[responsive].double().mean().item(),
            "suppressed_share_of_all_cells": sup.double().mean().item(),
            "responsive_share": responsive.double().mean().item(),
            "suppressed_share_of_familiarity_cells": sup[m.plastic].double().mean().item(),
            "suppressed_fixed_cells": int(sup[~m.plastic].sum()),
            "increased_share": inc.double().mean().item(),
            "drop_at_test": 1.0 - Rt.sum().item() / Rs.sum().item(),
            "drop_by_study_quartile": quart,
            "active_share_per_drawing": (r_study > 0).double().mean(dim=1).mean().item(),
            "pairwise_correlation_mean": off.mean().item(),
            "pairwise_correlation_sd": off.std().item(),
            "largest_single_viewing_depression": 1.0 - m.min_factor,
            "mean_plastic_weight_after_study": pw.mean().item()})


# ---------------------------------------------------------------- commands

def _codes(split):
    return bh.Codes(bh.encode_split(split))


def calibrate(setting, codes, seeds=PHYSIOLOGY_SEEDS):
    """eta for a setting on the study drawings of list 0 of each
    physiology seed (initial weights, each drawing on its own)."""
    ms, xs = [], []
    for seed in seeds:
        _, study, _ = build("background", seed, 0, codes)
        ms.append(module_for(setting, codes.dim, seed * 1000))
        xs.append(list(study))
    eta = pr.calibrate_eta(ms, xs, SETTINGS[setting]["delta"])
    return {"eta": eta, "drop": pr.immediate_drop(ms, xs, eta),
            "grand_mean_drop": pr.immediate_drop(ms, xs, eta, cells="all"),
            "drawings": sum(len(x) for x in xs), "lists": [[s, 0] for s in seeds]}


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj))
    tmp.replace(path)


def describe(setting, n_in):
    s = SETTINGS[setting]
    return dict(s, n_cells=pr.cell_count(n_in, s["ratio"]), k_in=pr.half_up(s["k_share"] * n_in))


def cmd_probe(args):
    torch.set_num_threads(args.threads)
    codes = _codes("background")
    lst, study, test = build("background", 400, 0, codes)
    report = {"seed": 400, "list": 0, "settings": {}, "machine": platform.platform()}
    for setting in args.settings:
        t0 = time.time()
        m = module_for(setting, codes.dim, 400 * 1000)
        t_build = time.time() - t0
        t0 = time.time()
        pr.immediate_drop([m], [list(study)], 1.0)
        t_drop = time.time() - t0
        t0 = time.time()
        study_list(m, study, 1.0)
        t_study = time.time() - t0
        t0 = time.time()
        test_signals(m, test)
        t_test = time.time() - t0
        report["settings"][setting] = {
            "build_s": t_build, "one_drop_pass_s": t_drop, "study_s": t_study,
            "test_192_items_s": t_test, "peak_rss_gb": rc.peak_rss_gb()}
        print(setting, json.dumps(report["settings"][setting]), flush=True)
        del m
    if args.close:
        t0 = time.time()
        enc = rc.Encoder("background", args.checkpoint)
        lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
        rc.closer_lures(enc, codes, lst, [x["magnitude"] for x in lv["levels"]],
                        ca3space.generator("e8b distort", "background", LOAD, PER_CHAR, 400, 0))
        report["closer_lures_one_list_s"] = time.time() - t0
    report["peak_rss_gb"] = rc.peak_rss_gb()
    write_json(Path(args.out or LOGS / "e11_probe.json"), report)
    print("probe:", json.dumps(report), flush=True)
    return report


def cmd_physiology(args):
    torch.set_num_threads(args.threads)
    codes = _codes("background")
    tail = _tail_table(LOAD)
    out = {"experiment": "e11", "part": "physiology", "seeds": list(args.seeds),
           "settings": {}, "per_list": {}, "machine": platform.platform()}
    for setting in args.settings:
        t0 = time.time()
        cal = calibrate(setting, codes, args.seeds)
        out["settings"][setting] = dict(describe(setting, codes.dim), **cal)
        print("{} eta {:.6g} drop {:.4f} ({:.0f} s)".format(setting, cal["eta"], cal["drop"],
                                                            time.time() - t0), flush=True)
        rows = []
        for seed in args.seeds:
            for i in range(args.lists):
                t0 = time.time()
                lst, study, test = build("background", seed, i, codes)
                m = module_for(setting, codes.dim, seed * 1000 + i)
                s1 = specificity(m, study, cal["eta"], seed * 1000 + i)
                r_study = study_list(m, study, cal["eta"])
                row = physiology(m, r_study, test, lst["types"], lst["paired"], seed * 1000 + i, tail)
                row.update(s1)
                row.update(seed=seed, list=i)
                rows.append(row)
                del m, r_study
                print("  {} seed {} list {}: suppressed {:.3f}, drop {:.4f} ({:.0f} s, peak {:.2f} GB)"
                      .format(setting, seed, i, row["suppressed_share"], row["drop_at_test"],
                              time.time() - t0, rc.peak_rss_gb()), flush=True)
        out["per_list"][setting] = rows
        write_json(Path(args.out), out)
    out["peak_rss_gb"] = rc.peak_rss_gb()
    write_json(Path(args.out), out)
    return out


def e10_items(split, seed):
    path = RESULTS / E10_FILE.format(split)
    return json.loads(path.read_text())["per_seed"][str(seed)]


def cmd_run(args):
    torch.set_num_threads(args.threads)
    phys = json.loads(Path(args.physiology).read_text())
    etas = {s: phys["settings"][s]["eta"] for s in args.settings}
    codes = _codes(args.split)
    close = args.split == "evaluation"
    if close:
        enc = rc.Encoder(args.split, args.checkpoint)
        lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
        magnitudes = [x["magnitude"] for x in lv["levels"]]
    out = {"experiment": "e11", "split": args.split, "hippocampus": HIPPOCAMPUS,
           "settings": {s: dict(describe(s, codes.dim), eta=etas[s]) for s in args.settings},
           "per_seed": {}, "alignment_max_diff": 0.0, "machine": platform.platform()}
    start = time.time()
    for seed in args.seeds:
        ref = e10_items(args.split, seed)
        items = {"types": [], "paired": [], "level": [], "similarity": [],
                 "f": {s: {k: [] for k in pr.READOUTS + ("fam_after", "fam_naive")}
                       for s in args.settings}}
        offset = 0
        for i in range(args.lists):
            t0 = time.time()
            lst, study, test = build(args.split, seed, i, codes)
            types, paired = lst["types"].clone(), lst["paired"].clone()
            level = torch.zeros(len(types), dtype=torch.long)
            n_e10 = len(types) + (5 * 64)  # E10 kept every list's closer lures
            if close:
                ccodes, clevel, cpaired = rc.closer_lures(
                    enc, codes, lst, magnitudes,
                    ca3space.generator("e8b distort", args.split, LOAD, PER_CHAR, seed, i))
                test = torch.cat([test, ccodes.float()])
                types = torch.cat([types, torch.full((len(clevel),), 3, dtype=types.dtype)])
                paired = torch.cat([paired, cpaired])
                level = torch.cat([level, clevel])
            sim = bh.lure_similarity(test, study, paired)
            # alignment with E10's items (protocol item 16)
            n = len(types)
            ref_types = ref["types"][offset:offset + n]
            ref_paired = ref["paired"][offset:offset + n]
            ref_sim = torch.tensor([float("nan") if v is None else v
                                    for v in ref["similarity"][offset:offset + n]])
            if ref_types != types.tolist() or ref_paired != paired.tolist():
                raise SystemExit("seed {} list {}: items differ from E10's".format(seed, i))
            both = ~torch.isnan(sim)
            if not torch.equal(both, ~torch.isnan(ref_sim)):
                raise SystemExit("seed {} list {}: foils differ from E10's".format(seed, i))
            diff = (sim[both] - ref_sim[both]).abs().max().item() if both.any() else 0.0
            out["alignment_max_diff"] = max(out["alignment_max_diff"], diff)
            if diff >= 1e-5:
                raise SystemExit("seed {} list {}: similarity differs from E10's by {}".format(
                    seed, i, diff))
            offset += n_e10
            items["types"] += types.tolist()
            items["paired"] += paired.tolist()
            items["level"] += level.tolist()
            items["similarity"] += bh.round_list(sim.tolist())
            for s in args.settings:
                m = module_for(s, codes.dim, seed * 1000 + i)
                study_list(m, study, etas[s])
                sig = test_signals(m, test)
                for k, v in sig.items():
                    items["f"][s][k] += bh.round_list(v, 8)
                del m
            print("seed {} list {} ({:.0f} s, peak {:.2f} GB)".format(
                seed, i, time.time() - t0, rc.peak_rss_gb()), flush=True)
        out["per_seed"][str(seed)] = items
        out["seconds"] = time.time() - start
        out["peak_rss_gb"] = rc.peak_rss_gb()
        write_json(Path(args.out), out)
    return out


def cmd_merge(args):
    parts = [json.loads(Path(p).read_text()) for p in args.parts]
    out = parts[0]
    for p in parts[1:]:
        if "per_list" in p:
            out["settings"].update(p["settings"])
            out["per_list"].update(p["per_list"])
            out["peak_rss_gb"] = max(out.get("peak_rss_gb", 0), p.get("peak_rss_gb", 0))
        else:
            if p["settings"] != out["settings"]:
                raise SystemExit("parts were run with different settings")
            out["per_seed"].update(p["per_seed"])
            out["alignment_max_diff"] = max(out["alignment_max_diff"], p["alignment_max_diff"])
            out["seconds"] = out.get("seconds", 0) + p.get("seconds", 0)
            out["peak_rss_gb"] = max(out.get("peak_rss_gb", 0), p.get("peak_rss_gb", 0))
    write_json(Path(args.out), out)
    print("Wrote", args.out)


def build_parser():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)

    def common(q):
        q.add_argument("--settings", nargs="+", default=list(SETTINGS), choices=list(SETTINGS))
        q.add_argument("--threads", type=int, default=2)
        q.add_argument("--checkpoint", default=str(rc.omniglot.DEFAULT_CHECKPOINT))

    pr_ = sub.add_parser("probe")
    common(pr_)
    pr_.add_argument("--close", action="store_true")
    pr_.add_argument("--out", default=None)
    pr_.set_defaults(func=cmd_probe)
    ph = sub.add_parser("physiology")
    common(ph)
    ph.add_argument("--seeds", nargs="+", type=int, default=list(PHYSIOLOGY_SEEDS))
    ph.add_argument("--lists", type=int, default=8)
    ph.add_argument("--out", required=True)
    ph.set_defaults(func=cmd_physiology)
    r = sub.add_parser("run")
    common(r)
    r.add_argument("--split", required=True, choices=list(bh.SPLITS))
    r.add_argument("--seeds", nargs="+", type=int, required=True)
    r.add_argument("--lists", type=int, default=8)
    r.add_argument("--physiology", default=str(RESULTS / "e11_physiology.json"))
    r.add_argument("--out", required=True)
    r.set_defaults(func=cmd_run)
    mg = sub.add_parser("merge")
    mg.add_argument("parts", nargs="+")
    mg.add_argument("--out", required=True)
    mg.set_defaults(func=cmd_merge)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
