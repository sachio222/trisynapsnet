"""E10 twenty-fifth amendment: the scored run of the two candidates and the no-CA3-learning control
(`cand_p0.09`, `cand_p0.30`, `cand_ctl`). Each arm runs through E10's own runner (foundations
cmd_run, every model arm, both lure sets) under its rules, with the study and recall gains set for it
on the gain lists. The reproduction conditions run through the runner unpatched. Scoring uses
`scripts/make_e10_table.py` with these arms in place of the protocol's condition list, written to
its own files, and adds the lure difference of each candidate against the control.

    python scripts/e10_scored.py --probe --arm 0            # one background list, scored by nothing
    python scripts/e10_scored.py --run background --arm 0
    python -m trisynapsnet.eval.foundations run --split background --conditions e9_ec
    python scripts/e10_scored.py --calibrate
    python scripts/e10_scored.py --run evaluation --arm 0
    python scripts/e10_scored.py --score
"""

import argparse
import contextlib
import importlib.util
import json
import statistics
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


cd = _load("e10_candidate", "e10_candidate.py")
fd, ci, pl, rc = cd.fd, cd.ci, cd.pl, cd.rc
RESULTS = REPO / "results"
ARMS3 = [("cand_p0.09", 0.09, False), ("cand_p0.30", 0.30, False), ("cand_ctl", 0.0, True)]
NAMES = tuple(a[0] for a in ARMS3)
FIRST_SEED = {"background": 0, "evaluation": 300}
OUT = {"calibration": RESULTS / "e10_candidates_calibration.json",
       "scores": RESULTS / "e10_candidates_scores.json", "tables": RESULTS / "e10_candidates.md"}
LURE = {"measures": ("ldi", "rates lure old"), "readout": "r1", "sets": ("close", "drawer")}


def arm_gains(name):
    """The study and recall gains set for an arm on background seeds 0 to 3."""
    if name == "cand_ctl":
        r = json.loads((RESULTS / "e10_passline.json").read_text())["runs"]["control"]
    else:
        r = json.loads((RESULTS / "e10_candidate.json").read_text())["points"][name]
    return r["study"]["gain"], r["recall"]["gain"]


@contextlib.contextmanager
def registered(i):
    """The arm's rules installed and its settings registered under its own name."""
    name, p, control = ARMS3[i]
    s = ci.settings("built", 0.0 if control else pl.BASE_F)
    with pl.plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
        fd.SETTINGS[name] = s
        try:
            yield name, s
        finally:
            fd.SETTINGS.pop(name, None)


def gains_for(name, base):
    gs, gr = arm_gains(name)
    g = json.loads(json.dumps(base))
    for key in (name, ci.NAME, fd.gain_name(name)):
        g["ca3"][key] = {"gain": gs}
    for key in (name, ci.NAME, fd.recall_name(name)):
        g.setdefault("ca3_recall", {})[key] = {"gain": gr}
    return g


def run(args):
    ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)     # the rate fit, outside every patch
    base = fd.load_gains(str(RESULTS / "e10_gains.json"))
    with registered(args.arm) as (name, s):
        gpath = RESULTS / "logs" / "e10_gains_{}.json".format(name)
        gpath.write_text(json.dumps(gains_for(name, base), indent=1))
        argv = ["run", "--split", args.run, "--first-seed", str(FIRST_SEED[args.run]), "--seeds",
                str(args.seeds), "--conditions", "full", "--gains", str(gpath), "--threads",
                str(args.threads), "--max-gb", "6"]
        if args.lists:
            argv += ["--lists", str(args.lists)]
        if args.out:
            argv += ["--out", args.out]
        a = fd.build_parser().parse_args(argv)
        a.conditions = [name]
        return fd.cmd_run(a)


def table_module():
    tab = _load("make_e10_table", "make_e10_table.py")
    tab.CONDITIONS = tuple(tab.REPRO) + NAMES
    # load_split's default list was bound when the module loaded; give it these arms
    tab.load_split.__defaults__ = (tab.CONDITIONS,)
    tab.NEW = NAMES
    tab.INHIBITION = NAMES
    tab.CELL_TYPES = NAMES
    tab.KNOCKOUTS, tab.RANGES = (), ()
    tab.MAIN = NAMES[0]
    tab.CALIBRATION, tab.SCORES, tab.TABLES = OUT["calibration"], OUT["scores"], OUT["tables"]
    for name, p, control in ARMS3:
        tab.CONDITION_NAMES[name] = ("no-CA3-learning control (twenty-fifth amendment)" if control else
                                     "evaluation candidate, plateau share {} (twenty-third amendment)".format(p))
    return tab


def lure_difference(fixed):
    """fixed: {arm: {(readout, set): {"intact": {measure: {"values": per seed}}}}}. For each candidate
    against the control: per-seed differences, their mean and sd, and whether |mean| > sd."""
    out = {}
    ctl = fixed["cand_ctl"]
    for name in NAMES[:2]:
        out[name] = {}
        for w in LURE["sets"]:
            key = (LURE["readout"], w)
            for m in LURE["measures"]:
                a = fixed[name][key]["intact"][m]["values"]
                b = ctl[key]["intact"][m]["values"]
                d = [x - y for x, y in zip(a, b)]
                mean = statistics.mean(d)
                sd = statistics.stdev(d) if len(d) > 1 else 0.0
                out[name]["{} {}".format(w, m)] = {"candidate": statistics.mean(a), "control": statistics.mean(b),
                                                   "differences": d, "mean": mean, "sd": sd,
                                                   "matters": abs(mean) > sd}
        out[name]["matters_on_closer_lures"] = any(out[name]["close {}".format(m)]["matters"]
                                                   for m in LURE["measures"])
    return out


def score(tab):
    tab.main([])
    sc = json.loads(OUT["scores"].read_text())
    fixed = {}
    for name in NAMES:
        fixed[name] = {}
        for k, v in sc["fixed"][name].items():
            r, w = k.split(" ")
            fixed[name][(r, w)] = v
    diff = lure_difference(fixed)
    sc["lure_difference_against_control"] = diff
    OUT["scores"].write_text(json.dumps(sc))
    lines = ["", "## CA3 learning on lures: each candidate against the no-CA3-learning control", "",
             "R1, young-adult criteria, intact model, evaluation seeds 300 to 309; per-seed differences "
             "(candidate minus control). It matters if the mean is larger in size than the sd over seeds "
             "(twenty-fifth amendment); closer lures decide, other-drawer lures are reported.", "",
             "| candidate | lures | measure | candidate | control | mean difference | sd | matters |",
             "|---|---|---|---|---|---|---|---|"]
    for name in NAMES[:2]:
        for w in LURE["sets"]:
            for m in LURE["measures"]:
                x = diff[name]["{} {}".format(w, m)]
                lines.append("| {} | {} | {} | {:.3f} | {:.3f} | {:+.3f} | {:.3f} | {} |".format(
                    name, "closer" if w == "close" else "other-drawer", "LDI" if m == "ldi" else "p(old | lure)",
                    x["candidate"], x["control"], x["mean"], x["sd"],
                    "yes" if x["matters"] else "no"))
    OUT["tables"].write_text(OUT["tables"].read_text() + "\n".join(lines) + "\n")
    return diff


def probe(args):
    """One background list (seed 0, list 0), every model arm, the arm alone, timed; not scored."""
    t0 = time.time()
    args.run, args.seeds, args.lists = "background", 1, 1
    args.out = str(RESULTS / "logs" / "e10_scored_probe")
    recs = run(args)
    name = ARMS3[args.arm][0]
    rec = recs[name]
    items = rec["per_seed"]["0"]
    out = {"arm": name, "seconds": time.time() - t0, "items": len(items["types"]),
           "arms": rec["arms"], "readouts": list(items["signal"]),
           "finite_r1_intact": all(v == v for v in items["signal"]["r1"]["intact"])}
    print(json.dumps(out), flush=True)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run", choices=("background", "evaluation"), default=None)
    ap.add_argument("--arm", type=int, default=0)
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--lists", type=int, default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--score", action="store_true")
    ap.add_argument("--threads", type=int, default=2)
    args = ap.parse_args(argv)
    if args.probe:
        return probe(args)
    if args.run:
        return run(args)
    tab = table_module()
    if args.calibrate:
        return tab.main(["--calibrate"])
    if args.score:
        return score(tab)
    ap.error("choose --probe, --run, --calibrate or --score")


if __name__ == "__main__":
    main()
