"""E10 fifteenth amendment: a one-shot plateau rule (Li and colleagues 2024) on the fourteenth
amendment's cell and inhibition (threshold in use, rho 0.85, x0.68 at recall). Each stored cell has
a plateau in a drawing with probability p; a plateau cell potentiates every eligible recurrent and
perforant input at once, other stored cells keep f = 0.0785. Twelve points (p by entorhinal share);
gains on background seeds 0 to 3, stored patterns on list 0 of seeds 40 to 49, recall on 40 to 44
(gain set again for dentate input off on 40 and 41). CA3 activity only, no score.

    python scripts/e10_plateau.py --part 0 --of 3 --out results/logs/e10_plateau_1.json
    python scripts/e10_plateau.py --merge results/logs/e10_plateau_*.json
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

_spec = importlib.util.spec_from_file_location("e10_ci", REPO / "scripts" / "e10_cortical_inhibition.py")
ci = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ci)
sw = ci.sw

OUT_JSON = REPO / "results" / "e10_plateau.json"
OUT_MD = REPO / "results" / "e10_plateau.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS, RESET_SEEDS = range(4), range(40, 50), range(40, 45), range(40, 42)
BASE_F = 0.0785
POINTS = [(p, share) for p in (0.05, 0.09, 0.3, 1.0) for share in (1.0, 0.75, 0.5)]
PLATEAU = {"p": 0.0}
_potentiate = fd.StudyRecurrent.potentiate
_hits = fd.perforant_hits
_potentiated_set = fd.potentiated_set


def plateau(seed, drawing, k):
    """Which of a drawing's k stored cells (in index order) have a plateau."""
    if PLATEAU["p"] <= 0 or k == 0:
        return torch.zeros(k, dtype=torch.bool)
    g = ca3space.generator("e10 plateau", seed, drawing)
    return torch.rand(k, generator=g) < PLATEAU["p"]


def potentiate(self, b, on, event=0, f=1.0, seed=None):
    rows, cols = on[:, None], on[None, :]
    t = self.t[b, on]
    conn = self.C[b][rows, cols]
    if f < 1.0:
        pl = plateau(seed, event, len(on))
        conn = conn & ((fd.event_draws(seed, event, "recurrent", (len(on), len(on))) < f)
                       | pl[None, :])
    full = self.w2[t[:, None], t[None, :]] * self.potentiated
    self.W[b, rows, cols] = torch.where(conn, full, self.W[b, rows, cols])


def hits(eligible, pf, seed, drawing):
    base = _hits(eligible, pf, seed, drawing)
    return base | (eligible & plateau(seed, drawing, eligible.shape[0])[:, None])


def potentiated_set(stored, act, conn, idx, s, seed):
    """The synapses the study leaves potentiated under the plateau rule (no delayed expression)."""
    f, pf, d = s["event_f"], fd.perforant_fraction(s), stored.shape[0]
    n, deg = idx.shape
    rec_set = torch.zeros(n, n, dtype=torch.bool)
    pp_set = torch.zeros(n, deg, dtype=torch.bool)
    conn = conn & ~torch.eye(n, dtype=torch.bool)
    for i in range(d):
        on = (stored[i] > 0).nonzero().flatten()
        k = len(on)
        if k == 0:
            continue
        sub = conn[on[:, None], on[None, :]]
        if f < 1.0:
            sub = sub & ((fd.event_draws(seed, i, "recurrent", (k, k)) < f)
                         | plateau(seed, i, k)[None, :])
        rec_set[on[:, None], on[None, :]] |= sub
        pp_set[on] |= hits(act[i][idx[on]], pf, seed, i)
    return {"rec": rec_set.float(), "pp": pp_set.float(), "rec_set": rec_set, "pp_set": pp_set}


@contextlib.contextmanager
def plateau_rule(p):
    PLATEAU["p"] = float(p)
    fd.StudyRecurrent.potentiate, fd.perforant_hits = potentiate, hits
    fd.potentiated_set = potentiated_set
    try:
        yield
    finally:
        fd.StudyRecurrent.potentiate, fd.perforant_hits = _potentiate, _hits
        fd.potentiated_set = _potentiated_set
        PLATEAU["p"] = 0.0


def run_point(point, cfg, codes, base, baseline):
    p, share = point
    label = "plateau {} share {}".format(p, share)
    t0 = time.time()
    s = ci.settings("built", BASE_F)
    with plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
        gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, share)) for sd in GAIN_SEEDS], cfg)
        gs = sw.set_gain(s, cfg, gin, base)
        ci.STATE["phase"] = "recall"
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base)
        ci.STATE["phase"] = "study"
        del gin
        gains = json.loads(json.dumps(base))
        gains["ca3"][ci.NAME] = {"gain": gs["gain"]}
        gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": gr["gain"]}
        studies = {sd: sw.study_codes(codes, sd, share) for sd in TEST_SEEDS}
        inputs = sw.list_inputs(list(studies.items()), cfg)
        ec = sum(fd.overlap_ratio(i["act"]) for i in inputs) / len(inputs)
        p_ec = sum(i["act"].float().mean().item() for i in inputs) / len(inputs)
        dist = sw.distinctness(s, cfg, inputs, gains, gs["gain"])
        del inputs
    per = []
    for sd in RECALL_SEEDS:
        with plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
            per.append(ci.recall_list(s, cfg, gains, studies[sd], sd, baseline, sd in RESET_SEEDS))
    mean = {}
    for k in sorted(set().union(*per)):
        have = [r[k] for r in per if k in r]
        mean[str(k)] = {m: sum(x[m] for x in have) / len(have) for m in have[0]}
        mean[str(k)]["lists"] = len(have)
    return label, {"label": label, "p": p, "share": share, "ec_ratio": ec,
                   "ec_similarity": sw.similarity(ec, p_ec), "study": gs, "recall": gr,
                   "distinct": dist, "rows": mean, "per_list": per, "seconds": time.time() - t0}


def run(args):
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    base = fd.load_gains(args.gains)
    codes = bh.Codes(bh.encode_split("background"))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    out = {"points": {}, "peak_rss_gb": 0.0}
    for j, point in enumerate(POINTS):
        if j % args.of != args.part:
            continue
        label, r = run_point(point, cfg, codes, base, baseline)
        out["points"][label] = json.loads(json.dumps(r, default=str))
        out["peak_rss_gb"] = rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        w = r["rows"]
        print("{:26s} sim {:.2f} | ratio {:.2f} {} | DG off reset best {:.0%} 75% {:.0%} 50% {:.0%} own "
              "{:.2f} others {:.2f} | none {:.0%} | DG on 50%: {:.0%} | {:.0f}s".format(
                  label, r["ec_similarity"], r["distinct"]["ratio"],
                  "pass" if r["distinct"]["verdict"]["pass"] else "fail",
                  w["learned|no_dg_reset|1.0"]["best"], w["learned|no_dg_reset|0.75"]["best"],
                  w["learned|no_dg_reset|0.5"]["best"], w["learned|no_dg_reset|1.0"]["own"],
                  w["learned|no_dg_reset|1.0"]["others"], w["none|no_dg_reset|1.0"]["best"],
                  w["learned|intact|0.5"]["best"], r["seconds"]), flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"] or 0.0, d.get("peak_rss_gb") or 0.0)
    Path(args.out_json).write_text(json.dumps(out, indent=1))

    def pc(r, k, m):
        return "{:.0%}".format(r["rows"][k][m]) if k in r["rows"] else "n/a"

    rows = ["| plateau share | entorhinal similarity | overlap (first, last) | distinct | DG off, gain reset: "
            "best match, whole | 75% cue | 50% cue | own pattern returned, whole (75% cue) | other "
            "patterns returned | no learning, best match | DG on, 50% cue: learned (none) | active "
            "after cue, DG on |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in sorted(out["points"].items(), key=lambda kv: (kv[1]["p"], -kv[1]["share"])):
        d = r["distinct"]
        rows.append("| {} | {:.2f} | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} | {} | {} ({}) | {} | {} | {} ({}) "
                    "| {} |".format(
                        r["p"], r["ec_similarity"], d["ratio"], d["first"], d["last"],
                        "pass" if d["verdict"]["pass"] else "fail",
                        pc(r, "learned|no_dg_reset|1.0", "best"),
                        pc(r, "learned|no_dg_reset|0.75", "best"),
                        pc(r, "learned|no_dg_reset|0.5", "best"),
                        pc(r, "learned|no_dg_reset|1.0", "own"),
                        pc(r, "learned|no_dg_reset|0.75", "own"),
                        pc(r, "learned|no_dg_reset|1.0", "others"),
                        pc(r, "none|no_dg_reset|1.0", "best"),
                        pc(r, "learned|intact|0.5", "best"), pc(r, "none|intact|0.5", "best"),
                        pc(r, "learned|intact|1.0", "active")))
    Path(args.out_md).write_text("\n".join(
        ["# E10 fifteenth amendment: one-shot plateau rule", "",
         "Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 40 to 49; recall on "
         "seeds 40 to 44 (64 cues each), with dentate input off and the gain set again on seeds 40 "
         "and 41. Recorded plateau shares bearing on p: 0.05 to 0.09. Entorhinal similarity recorded: "
         "0.31 to 0.38 (rat lateral entorhinal layer II), 0.07 to 0.19 (cells projecting to CA3), "
         "0.04 to 0.07 (human units, photographs). Chance for the best match is 1/128. CA3 activity "
         "only; no score.", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--of", type=int, default=1)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_plateau.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
