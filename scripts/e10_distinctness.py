"""E10 distinctness check (docs/e10_protocol.md, eleventh amendment, change 24).

How much do a list's stored CA3 patterns overlap? For `full` the first list of
each background seed 0 to 9 (ten lists); for every other condition the probe
list (seed 0, list 0). Study only, at the gains in results/e10_gains.json: no
recall state, CA1 signal or answer is read, nothing is fitted.

Overlap ratio = mean shared cells over every pair of patterns / mean of
k_i k_j / N. `full` passes if the mean over its ten lists is at most 5.8 and the
mean ratio of the last 32 drawings is at most twice that of the first 32. The
share of memberships held by the top 6% of cells is reported beside 31 to 38%.

    python scripts/e10_distinctness.py --names full n2 --out results/logs/e10_distinct_1.json
    python scripts/e10_distinctness.py --merge results/logs/e10_distinct_*.json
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


def first_lists(lists):
    """The first list (index 0) of each seed."""
    return [l for l in lists if l["seed"] % 1000 == 0]


def run(args):
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    gains = json.loads(Path(args.gains).read_text())
    lists = first_lists(sc.lists_of(args.seeds, cfg))
    out = {"conditions": {}}
    for name in args.names:
        t0 = time.time()
        use = lists if name == "full" else lists[:1]
        rows = check(name, cfg, use, gains, args.batch)
        means = {key: mean_of(rows, key) for key in ("ratio", "first", "last", "top6",
                                                      "cells_mean", "cells_sd", "thorny_share",
                                                      "potentiated_recurrent_share",
                                                      "potentiated_perforant_share")}
        entry = {"lists": rows, "mean": means, "gain": gains["ca3"][fd.gain_name(name)]["gain"],
                 "seconds": time.time() - t0}
        if name == "full":
            entry["verdict"] = verdict(means["ratio"], means["first"], means["last"])
        out["conditions"][name] = entry
        print(name, json.dumps({"mean": means, "verdict": entry.get("verdict")}), flush=True)
    out["peak_rss_gb"] = rc.peak_rss_gb()
    Path(args.out).write_text(json.dumps(out, indent=1))


def merge(args):
    out = {"conditions": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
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
    text = ["# E10 distinctness check", "",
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


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--names", nargs="+", default=["full"], choices=list(fd.SETTINGS))
    p.add_argument("--seeds", type=int, default=10)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--batch", type=int, default=5)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_distinct.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
