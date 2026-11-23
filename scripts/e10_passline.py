"""E10 twenty-fourth amendment: the pass line, R1 and R3 separation of repeats from foils with
potentiation against without, on list 0 of background seeds 130 to 137 (no close lures), intact arm.
The no-potentiation control is the candidate with plateau share 0 and f = 0, with its own gains on
background seeds 0 to 3; it does not depend on p, so one control serves both candidates. Area under the ROC curve from scripts/make_e10_table.py.

    python scripts/e10_passline.py --candidate 0 --out results/logs/e10_passline_c0.json
    python scripts/e10_passline.py --control 1 --out results/logs/e10_passline_control.json
    python scripts/e10_passline.py --merge results/logs/e10_passline_*.json
"""

import argparse
import contextlib
import importlib.util
import json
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
tab = _load("make_e10_table", "make_e10_table.py")
pl, ci, sw, fd, bh, rc, ca3space = cd.pl, cd.ci, cd.sw, cd.fd, cd.bh, cd.rc, cd.ca3space

OUT_JSON = REPO / "results" / "e10_passline.json"
OUT_MD = REPO / "results" / "e10_passline.md"
LIST_SEEDS = range(130, 138)
READS = ("r1", "r3")


@contextlib.contextmanager
def model(p, control):
    """The candidate at plateau share p, or its no-potentiation control (p 0, f 0)."""
    s = ci.settings("built", 0.0 if control else pl.BASE_F)
    with pl.plateau_rule(0.0 if control else p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
        yield s


def separation(signal, types):
    """AUC of repeats (type 0) against foils (type 2)."""
    rep = [x for x, t in zip(signal, types) if t == 0]
    foil = [x for x, t in zip(signal, types) if t == 2]
    return tab.auc(rep, foil)


def run(args):
    name, p = cd.CANDIDATES[args.candidate]
    control = bool(args.control)
    cfg, base, codes, baseline = cd.setup(args.threads)
    t0 = time.time()
    with model(p, control) as s:
        gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, cd.SHARE)) for sd in range(4)], cfg)
        gs = sw.set_gain(s, cfg, gin, base)
        ci.STATE["phase"] = "recall"
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base)
        ci.STATE["phase"] = "study"
        del gin
        gains = json.loads(json.dumps(base))
        gains["ca3"][ci.NAME] = {"gain": gs["gain"]}
        gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": gr["gain"]}
        # set_gain's own sweep_rules removed the settings and the one-response inhibition on exit;
        # install them again for the lists
        with sw.sweep_rules(s):
            gains["ca3_recall"][fd.recall_name(ci.NAME)] = {"gain": gr["gain"]}
            per = lists(codes, cfg, gains, baseline)
    return finish(args, name, p, control, gs, gr, per, t0)


def lists(codes, cfg, gains, baseline):
    per = []
    for sd in LIST_SEEDS:
        if True:
            lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                                ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, sd, 0))
            res = fd.run_list(codes, lst, sd * 1000, baseline, ["intact"], cfg, gains,
                              conditions=(ci.NAME,))
            sig = res["conditions"][ci.NAME]["signal"]
            row = {"seed": sd}
            for r in READS:
                row[r] = separation(sig[r]["intact"], res["types"])
            per.append(row)
            print(json.dumps(row), flush=True)
    return per


def finish(args, name, p, control, gs, gr, per, t0):
    out = {"runs": {"control" if control else "{} candidate".format(name): {
        "candidate": name, "p": p, "control": control, "study": gs, "recall": gr, "per_list": per,
        "seconds": time.time() - t0}}}
    Path(args.out).write_text(json.dumps(out, indent=1, default=str))


def verdict(cand, ctl):
    out = {}
    for r in READS:
        a = [x[r] for x in cand["per_list"]]
        b = [x[r] for x in ctl["per_list"]]
        out[r] = {"candidate": a, "control": b, "wins": sum(x > y for x, y in zip(a, b)), "lists": len(a),
                  "mean_difference": sum(x - y for x, y in zip(a, b)) / len(a),
                  "pass": all(x > y for x, y in zip(a, b))}
    out["pass"] = all(out[r]["pass"] for r in READS)
    return out


def merge(args):
    runs = {}
    for f in args.merge:
        runs.update(json.loads(Path(f).read_text())["runs"])
    res = {"runs": runs, "verdicts": {}}
    lines = ["# E10 twenty-fourth amendment: the pass line", "",
             "Area under the ROC curve of repeats against foils, intact model, list 0 of background seeds 130 "
             "to 137 (no close lures), candidate against its no-potentiation control (plateau share 0, f = 0, "
             "own gains). Pass: larger on every list, for R1 and for R3. Gains and distinctness: twenty-third "
             "amendment.", "",
             "| candidate | readout | candidate AUC (mean, range) | control AUC (mean, range) | lists larger | mean "
             "difference | pass |", "|---|---|---|---|---|---|---|"]
    for name, _ in cd.CANDIDATES:
        c, k = runs.get("{} candidate".format(name)), runs.get("control")
        if not c or not k:
            continue
        v = verdict(c, k)
        res["verdicts"][name] = v
        for r in READS:
            a, b = v[r]["candidate"], v[r]["control"]
            lines.append("| {} | {} | {:.3f} ({:.3f} to {:.3f}) | {:.3f} ({:.3f} to {:.3f}) | {} of {} | {:+.3f} | {} |"
                         .format(name, r.upper(), sum(a) / len(a), min(a), max(a), sum(b) / len(b), min(b), max(b),
                                 v[r]["wins"], v[r]["lists"], v[r]["mean_difference"], "yes" if v[r]["pass"] else "no"))
        lines.append("| {} | both | | | | | **{}** |".format(name, "pass" if v["pass"] else "fail"))
    Path(args.out_json).write_text(json.dumps(res, indent=1, default=str))
    Path(args.out_md).write_text("\n".join(lines + [""]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--candidate", type=int, default=0)
    ap.add_argument("--control", type=int, default=0)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_passline.json"))
    ap.add_argument("--out-json", default=str(OUT_JSON))
    ap.add_argument("--out-md", default=str(OUT_MD))
    ap.add_argument("--merge", nargs="+", default=None)
    args = ap.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
