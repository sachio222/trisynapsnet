"""E10 distinctness check (docs/e10_protocol.md, eleventh amendment, change 24).

How much do a list's stored CA3 patterns overlap? For `full` the first list of
each background seed 0 to 9 (ten lists); for every other condition the probe
list (seed 0, list 0). Study only, at the gains in results/e10_gains.json: no
recall state, CA1 signal or answer is read, nothing is fitted.

Overlap ratio = mean shared cells over every pair of patterns / mean of
k_i k_j / N. `full` passes if the mean over its ten lists is at most 5.8 and the
mean ratio of the last 32 drawings is at most twice that of the first 32. The
share of memberships held by the top 6% of cells is reported beside 31 to 38%.

With --first-seed, --list-index and --all-lists the check runs every named
condition on that list of each seed from --first-seed, and applies the rule to
each (twelfth amendment: list 0 of background seeds 10 to 19).

    python scripts/e10_distinctness.py --names full n2 --out results/logs/e10_distinct_1.json
    python scripts/e10_distinctness.py --merge results/logs/e10_distinct_*.json
    python scripts/e10_distinctness.py --names pp0 --first-seed 10 --all-lists --out f.json
"""

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_storage_check",
                                               REPO / "scripts" / "e10_storage_check.py")
sc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sc)

OUT_JSON = REPO / "results" / "e10_distinctness.json"
OUT_MD = REPO / "results" / "e10_distinctness.md"
RATIO_BAR, TREND_BAR, EDGE = 5.8, 2.0, 32
TOP6_REFERENCE = (0.31, 0.38)


def list_stats(P):
    """The check's numbers for one list's patterns, P (d, n) bool."""
    k = min(EDGE, P.shape[0])
    return {"ratio": fd.overlap_ratio(P), "first": fd.overlap_ratio(P[:k]),
            "last": fd.overlap_ratio(P[-k:]), "top6": fd.top_share(P),
            "cells_mean": P.sum(dim=1).float().mean().item(),
            "cells_sd": P.sum(dim=1).float().std().item(),
            "empty": int((P.sum(dim=1) == 0).sum())}


def mean_of(rows, key):
    v = [r[key] for r in rows if r[key] == r[key]]
    return sum(v) / len(v) if v else float("nan")


def verdict(ratio, first, last):
    """Change 24's rule on the means over lists: pass only if both parts do."""
    parts = {"ratio_ok": ratio <= RATIO_BAR, "trend_ok": last <= TREND_BAR * first}
    parts["pass"] = parts["ratio_ok"] and parts["trend_ok"]
    return parts


def check(name, cfg, lists, gains, batch=5, max_gb=sc.MAX_GB):
    """Stored patterns of every list of one condition, their statistics per list
    and, for their synapses, the share potentiated."""
    s = fd.SETTINGS[name]
    k = fd.target_count(s["target"], cfg["ca3_units"])
    gain = gains["ca3"][fd.gain_name(name)]["gain"]
    parts = sc.study_parts_of(name, cfg, lists, gains)
    sc.check_memory(max_gb)
    rows, thorny_share = [], []
    for bt in fd.batches_of(parts, batch):
        res = fd.run_batches([bt], s, gain, k, name)
        for b, seed in enumerate(bt["seeds"]):
            P = res[0][0][b].bool()
            row = list_stats(P)
            row["seed"] = seed
            th = bt["thorny"][b]
            tot = int(P.sum())
            row["thorny_share"] = int((P & th[None]).sum()) / max(tot, 1)
            conn = fd.recurrent_wiring(P.shape[1], th if s["athorny"] else None, s["rates"], seed)
            pot = fd.potentiated_set(P, bt["act"][b], conn, bt["idx"][b].long(), s, seed)
            row["potentiated_recurrent_share"] = (pot["rec_set"].sum().item()
                                                  / conn.sum().item())
            row["potentiated_perforant_share"] = (pot["pp_set"].sum().item()
                                                  / pot["pp_set"].numel())
            rows.append(row)
        del res
        fd.release_memory()
        sc.check_memory(max_gb)
    return rows


def first_lists(lists, index=0):
    """The list of that index of each seed (the first by default)."""
    return [l for l in lists if l["seed"] % 1000 == index]


def seed_range(args):
    return range(args.first_seed, args.first_seed + args.seeds)


def lists_for(seeds, index, cfg):
    """The study input of one list of each seed, built as the storage check
    builds every list."""
    n_ca3, n_dg = cfg["ca3_units"], cfg["dg_units"]
    lists, t0 = [], time.time()
    for seed, i, study in fd.gain_drawings(seeds=seeds):
        if i != index:
            continue
        ls = seed * 1000 + i
        dg = rc.StreamDG(study.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"],
                         seed=ls)
        lists.append({"seed": ls, "drive": dg.drive(study),
                      "act": study.detach().float().cpu() > 0,
                      "idx": fd.perforant_inputs_of(rc.wire_perforant(n_ca3, study.shape[1], ls))})
    print("lists ready ({:.0f} s)".format(time.time() - t0), flush=True)
    return lists


MEAN_KEYS = ("ratio", "first", "last", "top6", "cells_mean", "cells_sd", "thorny_share",
             "potentiated_recurrent_share", "potentiated_perforant_share")


def run(args):
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    gains = json.loads(Path(args.gains).read_text())
    lists = lists_for(seed_range(args), args.list_index, cfg)
    out = {"conditions": {}, "first_seed": args.first_seed, "seeds": args.seeds,
           "list_index": args.list_index, "all_lists": args.all_lists}
    for name in args.names:
        t0 = time.time()
        use = lists if name == "full" or args.all_lists else lists[:1]
        rows = check(name, cfg, use, gains, args.batch)
        means = {key: mean_of(rows, key) for key in MEAN_KEYS}
        entry = {"lists": rows, "mean": means, "gain": gains["ca3"][fd.gain_name(name)]["gain"],
                 "seconds": time.time() - t0}
        if name == "full" or args.all_lists:
            entry["verdict"] = verdict(means["ratio"], means["first"], means["last"])
        out["conditions"][name] = entry
        print(name, json.dumps({"mean": means, "verdict": entry.get("verdict")}), flush=True)
    out["peak_rss_gb"] = rc.peak_rss_gb()
    Path(args.out).write_text(json.dumps(out, indent=1))


def merge(args):
    out = {"conditions": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        for key in ("first_seed", "seeds", "list_index", "all_lists"):
            if key in d:
                out[key] = d[key]
        out["conditions"].update(d["conditions"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"], d["peak_rss_gb"])
    Path(args.out_json).write_text(json.dumps(out, indent=1))
    rows = ["| condition | lists | stored cells (sd) | overlap ratio | first 32 | last 32 | "
            "top 6% share | thorny share | potentiated recurrent | potentiated perforant |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for name, e in out["conditions"].items():
        m = e["mean"]
        rows.append("| `{}` | {} | {:.1f} ({:.1f}) | {:.2f} | {:.2f} | {:.2f} | {:.1%} | {:.1%} | "
                    "{:.2%} | {:.2%} |".format(name, len(e["lists"]), m["cells_mean"],
                                               m["cells_sd"], m["ratio"], m["first"], m["last"],
                                               m["top6"], m["thorny_share"],
                                               m["potentiated_recurrent_share"],
                                               m["potentiated_perforant_share"]))
    if out.get("first_seed") is not None and (out.get("first_seed") or out.get("all_lists")):
        return write_labelled(out, rows, args)
    text = ["# " + args.title, "",
            "Stored CA3 patterns, study only (`docs/e10_protocol.md`, eleventh amendment, change "
            "24): `full` on the first list of each background seed 0 to 9, the other conditions on "
            "the probe list. The overlap ratio is the mean number of cells two drawings share over "
            "every pair, divided by the mean of k_i k_j / N. Values are means over a condition's "
            "lists.", "", *rows, ""]
    v = out["conditions"].get("full", {}).get("verdict")
    if v:
        text += ["Rule for `full`: the ratio is at most {} ({}) and the last 32 drawings' ratio is "
                 "at most {} times the first 32's ({}). Result: **{}**. The recorded top 6% share "
                 "of memberships is {:.0%} to {:.0%}; no bar is set on it.".format(
                     RATIO_BAR, "met" if v["ratio_ok"] else "not met", TREND_BAR,
                     "met" if v["trend_ok"] else "not met", "pass" if v["pass"] else "fail",
                     *TOP6_REFERENCE), ""]
    Path(args.out_md).write_text("\n".join(text))


def write_labelled(out, rows, args):
    """The same table on other lists, with the rule's result for each condition."""
    a, n = out["first_seed"], out["seeds"]
    text = ["# " + args.title, "",
            "Stored CA3 patterns, study only, on list {} of background seeds {} to {} "
            "(`docs/e10_protocol.md`, change 24 as declared and the twelfth amendment). The "
            "overlap ratio is the mean number of cells two drawings share over every pair, "
            "divided by the mean of k_i k_j / N. Values are means over a condition's lists.".format(
                out["list_index"], a, a + n - 1), "", *rows, "",
            "Rule (change 24, unchanged): the ratio is at most {} and the last 32 drawings' ratio "
            "is at most {} times the first 32's. Both parts must hold.".format(RATIO_BAR,
                                                                              TREND_BAR), ""]
    for name, e in out["conditions"].items():
        v = e.get("verdict")
        if v:
            text.append("- `{}`: {} (ratio {}, trend {}).".format(
                name, "pass" if v["pass"] else "fail", "met" if v["ratio_ok"] else "not met",
                "met" if v["trend_ok"] else "not met"))
    text.append("")
    Path(args.out_md).write_text("\n".join(text))


def parser():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--names", nargs="+", default=["full"], choices=list(fd.SETTINGS))
    p.add_argument("--first-seed", type=int, default=0)
    p.add_argument("--seeds", type=int, default=10)
    p.add_argument("--list-index", type=int, default=0, help="which list of each seed")
    p.add_argument("--all-lists", action="store_true",
                   help="every named condition on every list, with the rule's result for each")
    p.add_argument("--title", default="E10 distinctness check")
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--batch", type=int, default=5)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_distinct.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    return p


def main(argv=None):
    args = parser().parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
