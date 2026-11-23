"""E10 twenty-third amendment: the evaluation candidate (rate cell with the corrected fit, threshold in
use, mossy 9.6 mV with the burst ratios and one feedforward response per event, cortical feedforward
inhibition rho 0.85 x 0.68 at recall, the one-shot plateau rule at p 0.09 or 0.30, no window, the
vision network's entorhinal code). Checks on background lists, and a timed list with every arm.

    python scripts/e10_candidate.py --probe 0            # gains of candidate 0 on one gain list
    python scripts/e10_candidate.py --check 0 --out results/logs/e10_candidate_p0.json
    python scripts/e10_candidate.py --time 0 --gains-from results/logs/e10_candidate_p0.json \
        --out results/logs/e10_candidate_time_p0.json
    python scripts/e10_candidate.py --merge results/logs/e10_candidate_p0.json results/logs/e10_candidate_p1.json
"""

import argparse
import contextlib
import importlib.util
import json
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.data import omniglot  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_plateau", REPO / "scripts" / "e10_plateau.py")
pl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pl)
ci, sw = pl.ci, pl.sw

OUT_JSON = REPO / "results" / "e10_candidate.json"
OUT_MD = REPO / "results" / "e10_candidate.md"
CANDIDATES = [("cand_p0.09", 0.09), ("cand_p0.30", 0.30)]
SHARE = 1.0                         # the vision network's code, unscrambled
SEEDS = {"GAIN_SEEDS": range(4), "TEST_SEEDS": range(130, 140), "RECALL_SEEDS": range(130, 135),
         "RESET_SEEDS": range(130, 132)}
TIME_LIST = (9, 0)                  # background calibration seed 9, list 0


@contextlib.contextmanager
def lists():
    keep = {k: getattr(pl, k) for k in SEEDS}
    for k, v in SEEDS.items():
        setattr(pl, k, v)
    try:
        yield
    finally:
        for k, v in keep.items():
            setattr(pl, k, v)


@contextlib.contextmanager
def candidate(p):
    """The candidate's rules installed: plateau rule at p, cortical inhibition, one feedforward
    response per event and the candidate's settings as fd.SETTINGS[ci.NAME]."""
    s = ci.settings("built", pl.BASE_F)
    with pl.plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
        yield s


def setup(threads):
    torch.set_num_threads(threads)
    ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)        # the rate fit, outside every patch
    cfg = rc.scaled_model(rc.DENOMINATOR)
    base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
    codes = bh.Codes(bh.encode_split("background"))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    return cfg, base, codes, baseline


def probe(i, args):
    name, p = CANDIDATES[i]
    cfg, base, codes, baseline = setup(args.threads)
    t0 = time.time()
    with candidate(p) as s:
        gin = sw.list_inputs([(0, sw.study_codes(codes, 0, SHARE))], cfg)
        gs = sw.set_gain(s, cfg, gin, base)
        ci.STATE["phase"] = "recall"
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base)
        ci.STATE["phase"] = "study"
    out = {"candidate": name, "p": p, "gain_list": "background seed 0, list 0", "study": gs,
           "recall": gr, "seconds": time.time() - t0, "K": {k: v for k, v in
                                                            next(iter(fd._ADAPTED_RULES.values())).items()
                                                            if k in ("thorny", "athorny")}}
    print(json.dumps(out, default=str))
    return out


def check(i, args):
    name, p = CANDIDATES[i]
    cfg, base, codes, baseline = setup(args.threads)
    with lists():
        label, r = pl.run_point((p, SHARE), cfg, codes, base, baseline)
    r["candidate"] = name
    out = {"points": {name: json.loads(json.dumps(r, default=str))}, "peak_rss_gb": rc.peak_rss_gb()}
    Path(args.out).write_text(json.dumps(out, indent=1))
    w = r["rows"]
    print("{} gains {:.4g} ({}) {:.4g} ({}) ratio {:.2f} {} | DG on best {:.0%} own {:.2f} | none {:.0%} | DG off "
          "best {:.0%} reset {:.0%} | {:.0f}s".format(
              name, r["study"]["gain"], r["study"]["reached"], r["recall"]["gain"], r["recall"]["reached"],
              r["distinct"]["ratio"], "pass" if r["distinct"]["verdict"]["pass"] else "fail",
              w["learned|intact|1.0"]["best"], w["learned|intact|1.0"]["own"], w["none|intact|1.0"]["best"],
              w["learned|no_dg|1.0"]["best"], w["learned|no_dg_reset|1.0"]["best"], r["seconds"]), flush=True)


def time_list(i, args):
    """One background calibration list with every arm, the candidate alone, timed; not scored."""
    name, p = CANDIDATES[i]
    cfg, base, codes, baseline = setup(args.threads)
    r = json.loads(Path(args.gains_from).read_text())["points"][name]
    seed, li = TIME_LIST
    lv = json.loads((fd.RESULTS / "e8b_lure_levels.json").read_text())
    encoder = rc.Encoder("background", str(omniglot.DEFAULT_CHECKPOINT))
    with candidate(p):
        gains = json.loads(json.dumps(base))
        gains["ca3"][ci.NAME] = {"gain": r["study"]["gain"]}
        gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": r["recall"]["gain"]}
        gains["ca3_recall"][fd.recall_name(ci.NAME)] = {"gain": r["recall"]["gain"]}
        lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                            ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, seed, li))
        close = rc.closer_lures(encoder, codes, lst, [x["magnitude"] for x in lv["levels"]],
                                ca3space.generator("e8b distort", "background", rc.HUMAN_LOAD, 1, seed, li))
        t0 = time.time()
        res = fd.run_list(codes, lst, seed * 1000 + li, baseline, list(fd.ARMS), cfg, gains, close=close,
                          conditions=(ci.NAME,))
        dt = time.time() - t0
    out = {"candidate": name, "p": p, "list": "background seed {} list {}".format(seed, li),
           "arms": list(fd.ARMS), "seconds": dt, "peak_rss_gb": rc.peak_rss_gb(),
           "study_log": res["conditions"][ci.NAME].get("study")}
    Path(args.out).write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({k: out[k] for k in ("candidate", "seconds", "peak_rss_gb")}), flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"], d.get("peak_rss_gb") or 0.0)
    times = {}
    for f in args.times or []:
        t = json.loads(Path(f).read_text())
        times[t["candidate"]] = t
    out["timed_lists"] = times
    Path(args.out_json).write_text(json.dumps(out, indent=1))

    def pc(r, k, m):
        return "{:.0%}".format(r["rows"][k][m]) if k in r["rows"] else "n/a"

    head = ("| candidate | p | study gain (cells, reached) | recall gain (cells, reached) | overlap (first, last) "
            "| distinct | DG on: best match, whole | 75% | 50% | own pattern returned, whole (75%) | other "
            "patterns | no potentiation, DG on: best, whole (50%) | DG off, recall gain: best, whole (cells) | "
            "DG off, gain reset: best, whole | 75% | no potentiation, DG off reset | active after cue, DG on "
            "| seconds |")
    rows = [head, "|" + "---|" * (head.count("|") - 1)]
    for name, r in out["points"].items():
        d = r["distinct"]
        rows.append("| {} | {} | {:.4g} ({:.1f}, {}) | {:.4g} ({:.1f}, {}) | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} "
                    "| {} | {} ({}) | {} | {} ({}) | {} ({:.0f}) | {} | {} | {} | {} | {:.0f} |".format(
                        name, r["p"], r["study"]["gain"], r["study"]["cells"],
                        "yes" if r["study"]["reached"] else "no", r["recall"]["gain"], r["recall"]["cells"],
                        "yes" if r["recall"]["reached"] else "no", d["ratio"], d["first"], d["last"],
                        "pass" if d["verdict"]["pass"] else "fail",
                        pc(r, "learned|intact|1.0", "best"), pc(r, "learned|intact|0.75", "best"),
                        pc(r, "learned|intact|0.5", "best"), pc(r, "learned|intact|1.0", "own"),
                        pc(r, "learned|intact|0.75", "own"), pc(r, "learned|intact|1.0", "others"),
                        pc(r, "none|intact|1.0", "best"), pc(r, "none|intact|0.5", "best"),
                        pc(r, "learned|no_dg|1.0", "best"), r["rows"]["learned|no_dg|1.0"]["cells"],
                        pc(r, "learned|no_dg_reset|1.0", "best"), pc(r, "learned|no_dg_reset|0.75", "best"),
                        pc(r, "none|no_dg_reset|1.0", "best"), pc(r, "learned|intact|1.0", "active"),
                        r["seconds"]))
    lines = ["# E10 twenty-third amendment: checks of the evaluation candidate on background lists", "",
             "Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 130 to 139; recall on seeds "
             "130 to 134 (64 cues each), with dentate input off and the gain set again on seeds 130 and 131. "
             "The candidate: rate cell with the corrected fit, threshold in use, mossy 9.6 mV with the burst "
             "ratios, cortical feedforward inhibition ρ 0.85 × 0.68 at recall, plateau rule at p, no window, "
             "the vision network's entorhinal code. Target 68 cells. Chance for the best match is 1/128. "
             "CA3 activity only; no score.", "", *rows, ""]
    if times:
        lines += ["## One list with every arm, timed (not scored)", "",
                  "| candidate | list | seconds | peak memory (GB) |", "|---|---|---|---|"]
        for name, t in times.items():
            lines.append("| {} | {} | {:.0f} | {:.2f} |".format(name, t["list"], t["seconds"], t["peak_rss_gb"]))
        lines.append("")
    Path(args.out_md).write_text("\n".join(lines))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--probe", type=int, default=None)
    p.add_argument("--check", type=int, default=None)
    p.add_argument("--time", type=int, default=None)
    p.add_argument("--gains-from", default=None)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_candidate.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    p.add_argument("--times", nargs="+", default=None)
    args = p.parse_args(argv)
    if args.merge:
        return merge(args)
    if args.probe is not None:
        return probe(args.probe, args)
    if args.check is not None:
        return check(args.check, args)
    if args.time is not None:
        return time_list(args.time, args)
    p.error("choose --probe, --check, --time or --merge")


if __name__ == "__main__":
    main()
