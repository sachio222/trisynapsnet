"""E10 sixteenth amendment: the plateau rule's time window at recurrent synapses. A plateau cell of
drawing i either returns to unpotentiated strength (depotentiate) or potentiates at once (potentiate)
every recurrent synapse onto it from cells active in drawing i - 1 or i + 1 and not in i; the window
step comes before the drawing's own potentiation. Six points: plateau share 0.09 and 0.3 by window
none, depotentiate, potentiate; entorhinal share 0.5. Gains on seeds 0 to 3; stored patterns on list 0
of seeds 50 to 59; recall on 50 to 54 (gain set again on 50 and 51). CA3 activity only, no score.

    python scripts/e10_window.py --part 0 --of 3 --out results/logs/e10_window_1.json
    python scripts/e10_window.py --merge results/logs/e10_window_*.json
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
from trisynapsnet.eval import ca1space  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_plateau", REPO / "scripts" / "e10_plateau.py")
pl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pl)
ci, sw = pl.ci, pl.sw

OUT_JSON = REPO / "results" / "e10_window.json"
OUT_MD = REPO / "results" / "e10_window.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS, RESET_SEEDS = range(4), range(50, 60), range(50, 55), range(50, 52)
SHARE = 0.5
POINTS = [(p, w) for p in (0.09, 0.3) for w in ("none", "depotentiate", "potentiate")]
WINDOW = {"mode": "none"}
STATE = {}


def setdiff(a, b):
    return a[~torch.isin(a, b)]


def window_step(self, b, pre, post):
    """Recurrent synapses from cells `pre` onto cells `post` of list b, set by the window mode."""
    if WINDOW["mode"] == "none" or len(pre) == 0 or len(post) == 0:
        return
    rows, cols = pre[:, None], post[None, :]
    conn = self.C[b][rows, cols]
    t = self.t[b]
    scale = self.w2[t[pre][:, None], t[post][None, :]]
    value = scale * (self.base if WINDOW["mode"] == "depotentiate" else self.potentiated)
    self.W[b, rows, cols] = torch.where(conn, value, self.W[b, rows, cols])


def potentiate(self, b, on, event=0, f=1.0, seed=None):
    key = (id(self), b)
    plat = on[pl.plateau(seed, event, len(on))]
    prev = STATE.get(key)
    if prev is not None and prev[0] == event - 1:
        on_prev, plat_prev = prev[1], prev[2]
        window_step(self, b, setdiff(on_prev, on), plat)
        window_step(self, b, setdiff(on, on_prev), plat_prev)
    pl.potentiate(self, b, on, event=event, f=f, seed=seed)
    STATE[key] = (event, on.clone(), plat)


def potentiated_set(stored, act, conn, idx, s, seed):
    """The synapses left potentiated under the plateau rule with the window, drawing after drawing,
    in the order study_sequence applies them."""
    f, pf, d = s["event_f"], fd.perforant_fraction(s), stored.shape[0]
    n, deg = idx.shape
    rec_set = torch.zeros(n, n, dtype=torch.bool)
    pp_set = torch.zeros(n, deg, dtype=torch.bool)
    conn = conn & ~torch.eye(n, dtype=torch.bool)
    prev = None
    for i in range(d):
        on = (stored[i] > 0).nonzero().flatten()
        k = len(on)
        plat = on[pl.plateau(seed, i, k)] if k else on
        if prev is not None and WINDOW["mode"] != "none" and k:
            on_prev, plat_prev = prev
            for pre, post in ((setdiff(on_prev, on), plat), (setdiff(on, on_prev), plat_prev)):
                if len(pre) and len(post):
                    c = conn[pre[:, None], post[None, :]]
                    cur = rec_set[pre[:, None], post[None, :]]
                    rec_set[pre[:, None], post[None, :]] = (cur & ~c if WINDOW["mode"] == "depotentiate"
                                                            else cur | c)
        if k == 0:
            prev = None
            continue
        sub = conn[on[:, None], on[None, :]]
        if f < 1.0:
            sub = sub & ((fd.event_draws(seed, i, "recurrent", (k, k)) < f)
                         | pl.plateau(seed, i, k)[None, :])
        rec_set[on[:, None], on[None, :]] |= sub
        pp_set[on] |= pl.hits(act[i][idx[on]], pf, seed, i)
        prev = (on, plat)
    return {"rec": rec_set.float(), "pp": pp_set.float(), "rec_set": rec_set, "pp_set": pp_set}


@contextlib.contextmanager
def window_rule(p, mode):
    """The plateau rule at share p with the window in `mode`; everything restored afterwards."""
    with pl.plateau_rule(p):
        WINDOW["mode"] = mode
        STATE.clear()
        fd.StudyRecurrent.potentiate, fd.potentiated_set = potentiate, potentiated_set
        try:
            yield
        finally:
            fd.StudyRecurrent.potentiate, fd.potentiated_set = pl.potentiate, pl.potentiated_set
            WINDOW["mode"] = "none"
            STATE.clear()


def run_point(point, cfg, codes, base, baseline):
    p, mode = point
    label = "plateau {} window {}".format(p, mode)
    t0 = time.time()
    s = ci.settings("built", pl.BASE_F)
    with window_rule(p, mode), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
        gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, SHARE)) for sd in GAIN_SEEDS], cfg)
        gs = sw.set_gain(s, cfg, gin, base)
        ci.STATE["phase"] = "recall"
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gin, base)
        ci.STATE["phase"] = "study"
        del gin
        gains = json.loads(json.dumps(base))
        gains["ca3"][ci.NAME] = {"gain": gs["gain"]}
        gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": gr["gain"]}
        studies = {sd: sw.study_codes(codes, sd, SHARE) for sd in TEST_SEEDS}
        inputs = sw.list_inputs(list(studies.items()), cfg)
        ec = sum(fd.overlap_ratio(i["act"]) for i in inputs) / len(inputs)
        p_ec = sum(i["act"].float().mean().item() for i in inputs) / len(inputs)
        dist = sw.distinctness(s, cfg, inputs, gains, gs["gain"])
        del inputs
    per = []
    for sd in RECALL_SEEDS:
        with window_rule(p, mode), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
            per.append(ci.recall_list(s, cfg, gains, studies[sd], sd, baseline, sd in RESET_SEEDS))
    mean = {}
    for k in sorted(set().union(*per)):
        have = [r[k] for r in per if k in r]
        mean[str(k)] = {m: sum(x[m] for x in have) / len(have) for m in have[0]}
        mean[str(k)]["lists"] = len(have)
    return label, {"label": label, "p": p, "window": mode, "share": SHARE, "ec_ratio": ec,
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
        print("{:36s} ratio {:.2f} {} | DG off reset best {:.0%} 75% {:.0%} 50% {:.0%} own {:.2f} (75% "
              "{:.2f}) others {:.2f} | same gain best {:.0%} | none {:.0%} | DG on 50%: {:.0%} | {:.0f}s"
              .format(label, r["distinct"]["ratio"],
                      "pass" if r["distinct"]["verdict"]["pass"] else "fail",
                      w["learned|no_dg_reset|1.0"]["best"], w["learned|no_dg_reset|0.75"]["best"],
                      w["learned|no_dg_reset|0.5"]["best"], w["learned|no_dg_reset|1.0"]["own"],
                      w["learned|no_dg_reset|0.75"]["own"], w["learned|no_dg_reset|1.0"]["others"],
                      w["learned|no_dg|1.0"]["best"], w["none|no_dg_reset|1.0"]["best"],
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

    order = {"none": 0, "depotentiate": 1, "potentiate": 2}
    rows = ["| plateau share | window | overlap (first, last) | distinct | DG off, gain reset: best match, "
            "whole | 75% cue | 50% cue | own pattern returned, whole (75% cue) | other patterns returned | "
            "DG off, recall gain: best match | no learning | DG on, 50% cue: learned (none) |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in sorted(out["points"].items(), key=lambda kv: (kv[1]["p"], order[kv[1]["window"]])):
        d = r["distinct"]
        rows.append("| {} | {} | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} | {} | {} ({}) | {} | {} | {} | {} ({}) "
                    "|".format(r["p"], r["window"], d["ratio"], d["first"], d["last"],
                               "pass" if d["verdict"]["pass"] else "fail",
                               pc(r, "learned|no_dg_reset|1.0", "best"),
                               pc(r, "learned|no_dg_reset|0.75", "best"),
                               pc(r, "learned|no_dg_reset|0.5", "best"),
                               pc(r, "learned|no_dg_reset|1.0", "own"),
                               pc(r, "learned|no_dg_reset|0.75", "own"),
                               pc(r, "learned|no_dg_reset|1.0", "others"),
                               pc(r, "learned|no_dg|1.0", "best"),
                               pc(r, "none|no_dg_reset|1.0", "best"),
                               pc(r, "learned|intact|0.5", "best"), pc(r, "none|intact|0.5", "best")))
    Path(args.out_md).write_text("\n".join(
        ["# E10 sixteenth amendment: the plateau rule's time window", "",
         "Entorhinal similarity about 0.09. Gains on background seeds 0 to 3; stored patterns on list 0 "
         "of seeds 50 to 59; recall on seeds 50 to 54 (64 cues each), the gain set again for dentate "
         "input off on seeds 50 and 51. Chance for the best match is 1/128. CA3 activity only; no "
         "score.", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--of", type=int, default=1)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_window.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
