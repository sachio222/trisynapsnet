"""E10 fourteenth amendment: feedforward inhibition from the perforant path (rho times the mean
perforant input over CA3 cells, subtracted from every cell while perforant input is on) and its
reduction to 0.68 at recall (Robert and colleagues 2025). Sixteen points; gains on background seeds
0 to 3, stored patterns on list 0 of seeds 30 to 39, recall on the first five (the reading with the
recall gain set again for dentate input off on the first two). CA3 activity only, no score.

    python scripts/e10_cortical_inhibition.py --part 0 --of 3 --out results/logs/e10_ci_1.json
    python scripts/e10_cortical_inhibition.py --merge results/logs/e10_ci_*.json
"""

import argparse
import contextlib
import importlib.util
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space  # noqa: E402
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_sweep", REPO / "scripts" / "e10_sweep.py")
sw = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sw)

OUT_JSON = REPO / "results" / "e10_cortical_inhibition.json"
OUT_MD = REPO / "results" / "e10_cortical_inhibition.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS, RESET_SEEDS = range(4), range(30, 40), range(30, 35), range(30, 32)
RHO_AT_REST = 2.7 * 18 / 57
RECALL_REDUCTION = 0.68
POINTS = [(th, rho, rf, f) for th in ("built", 21) for rho in (round(RHO_AT_REST, 4), 2.7)
          for rf in (RECALL_REDUCTION, 1.0) for f in (0.0785, 0.353)]
NAME = sw.NAME
STATE = {"rho": 0.0, "recall_factor": 1.0, "phase": "study"}
_step = fd.step_dynamics
_recall = fd.recall
_start = fd.Fire.start


def inhibited(ext):
    """The perforant input less the pooled feedforward inhibition of the current phase."""
    rho = STATE["rho"] * (STATE["recall_factor"] if STATE["phase"] == "recall" else 1.0)
    if not rho or ext is None or not torch.is_tensor(ext) or ext.dim() != 2:
        return ext
    return ext - rho * ext.mean(dim=1, keepdim=True)


def step(state, ext, rec, fire, n_steps, **kw):
    return _step(state, inhibited(ext), rec, fire, n_steps, **kw)


def start(self, E, iters=60):
    return _start(self, inhibited(E), iters)


def recall_in_phase(*a, **k):
    STATE["phase"] = "recall"
    try:
        return _recall(*a, **k)
    finally:
        STATE["phase"] = "study"


def settings(th, f):
    theta = fd.THETA_IN_VIVO if th == "built" else float(th) / fd.RECURRENT_EPSP_MV
    return fd._main(mossy=fd.units(9.6), facilitation=fd.FACILITATION, event_f=float(f),
                    theta=theta)


@contextlib.contextmanager
def rules(s, rho, recall_factor):
    STATE.update(rho=float(rho), recall_factor=float(recall_factor), phase="study")
    fd.step_dynamics, fd.recall, fd.Fire.start = step, recall_in_phase, start
    fd.adapted_rule = adapted_rule_unpatched
    try:
        with sw.sweep_rules(s):
            yield
    finally:
        fd.step_dynamics, fd.recall, fd.Fire.start = _step, _recall, _start
        fd.adapted_rule = _adapted_rule
        STATE.update(rho=0.0, recall_factor=1.0, phase="study")


_adapted_rule = fd.adapted_rule


def adapted_rule_unpatched(adapt, rearm=fd.REARM_MS):
    """The single-cell rate fit (fd.adapted_rule) made on the model's own dynamics: the pooled
    perforant inhibition is a network input and must not act on a single-cell f-I fit."""
    keep = fd.step_dynamics
    fd.step_dynamics = _step
    try:
        return _adapted_rule(adapt, rearm)
    finally:
        fd.step_dynamics = keep


def read(final, after, P, pick):
    out = {}
    n = len(pick)
    for j, keep in enumerate(sw.KEEPS):
        f, a = final[j * n:(j + 1) * n], after[j * n:(j + 1) * n]
        cov = (f @ P.T) / P.sum(1)[None].clamp_min(1)
        mine = cov[torch.arange(n), pick]
        ov = (f @ P.T) / torch.maximum(f.sum(1)[:, None], P.sum(1)[None]).clamp_min(1)
        out[keep] = {"cells": f.sum(1).mean().item(), "own": mine.mean().item(),
                     "others": ((cov.sum(1) - mine) / (P.shape[0] - 1)).mean().item(),
                     "best": (ov.argmax(1) == pick).float().mean().item(),
                     "active": (a.sum(1) > 0).float().mean().item()}
    return out


def recall_list(s, cfg, gains, X, seed, baseline, reset):
    ls = seed * 1000
    pick = torch.arange(0, X.shape[0], 2)[:sw.ITEMS]
    g = torch.Generator().manual_seed(77 + seed)
    test = torch.cat([sw.cue(X[pick], k, g) for k in sw.KEEPS])
    shared = fd.Shared(X, test, ls, cfg, baseline)
    st = fd.Study(shared, NAME, cfg, gains)
    pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=ls,
                      presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                      emax=cfg["pp_emax"], connections=shared.C)
    W = torch.zeros(cfg["ca3_units"], X.shape[1])
    W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
    learned_pp = W * shared.C.float()
    rec = st.potentiated["rec"] * st.S
    g0 = gains["ca3_recall"][NAME]["gain"]
    rows = {}

    def run(learned, arm, gain):
        gains["ca3_recall"][NAME]["gain"] = gain
        pp.W = learned_pp if learned else torch.zeros_like(learned_pp)
        w = fd.recurrent_weights((rec if learned else torch.zeros_like(rec)).clone(), st.S,
                                 s["naive"], s["rec_ltp"])
        _, final, after, _ = fd.recall(SimpleNamespace(pp=pp), test, NAME, st, arm, w)
        return final, after

    for learned in (True, False):
        tag = "learned" if learned else "none"
        on = read(*run(learned, "intact", g0), st.stored, pick)
        for k, v in on.items():
            rows["{}|intact|{}".format(tag, k)] = v
        for k, v in read(*run(learned, "no_dg", g0), st.stored, pick).items():
            rows["{}|no_dg|{}".format(tag, k)] = v
        if reset:
            target = on[1.0]["cells"]
            lo, hi = 0.0, g0
            for _ in range(7):
                mid = 0.5 * (lo + hi)
                f, _ = run(learned, "no_dg", mid)
                if f[:len(pick)].sum(1).mean().item() > target:
                    lo = mid
                else:
                    hi = mid
            gr = 0.5 * (lo + hi)
            for k, v in read(*run(learned, "no_dg", gr), st.stored, pick).items():
                v["gain"] = gr
                rows["{}|no_dg_reset|{}".format(tag, k)] = v
    gains["ca3_recall"][NAME]["gain"] = g0
    del shared, st, pp, rec
    fd.release_memory()
    return rows


def run_point(point, cfg, codes, base, baseline):
    th, rho, rf, f = point
    label = "theta {} rho {} recall x{} f {}".format(th, rho, rf, f)
    t0 = time.time()
    s = settings(th, f)
    with rules(s, rho, rf):
        gain_inputs = sw.list_inputs([(sd, sw.study_codes(codes, sd, 1.0)) for sd in GAIN_SEEDS],
                                     cfg)
        gs = sw.set_gain(s, cfg, gain_inputs, base)
        STATE["phase"] = "recall"     # the recall gain is set in the recall circuit
        gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, gain_inputs, base)
        STATE["phase"] = "study"
        del gain_inputs
        gains = json.loads(json.dumps(base))
        gains["ca3"][NAME] = {"gain": gs["gain"]}
        gains.setdefault("ca3_recall", {})[NAME] = {"gain": gr["gain"]}
        studies = {sd: sw.study_codes(codes, sd, 1.0) for sd in TEST_SEEDS}
        dist = sw.distinctness(s, cfg, sw.list_inputs(list(studies.items()), cfg), gains,
                               gs["gain"])
    per = []
    for sd in RECALL_SEEDS:
        with rules(s, rho, rf):
            per.append(recall_list(s, cfg, gains, studies[sd], sd, baseline, sd in RESET_SEEDS))
    keys = set().union(*per)
    mean = {}
    for k in sorted(keys):
        have = [r[k] for r in per if k in r]
        mean[k] = {m: sum(x[m] for x in have) / len(have) for m in have[0]}
        mean[k]["lists"] = len(have)
    return label, {"label": label, "theta": th, "rho": rho, "recall_factor": rf, "f": f,
                   "study": gs, "recall": gr, "distinct": dist,
                   "rows": {k.replace("|1.0", "|1.0"): v for k, v in mean.items()},
                   "per_list": per, "seconds": time.time() - t0}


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
        print("{:44s} ratio {:.2f} {} | DG on best {:.0%} | DG off best {:.0%} cells {:.0f} | reset "
              "best {:.0%} 75% {:.0%} own {:.2f} cells {:.0f} | {:.0f}s".format(
                  label, r["distinct"]["ratio"], "pass" if r["distinct"]["verdict"]["pass"] else
                  "fail", w["learned|intact|1.0"]["best"], w["learned|no_dg|1.0"]["best"],
                  w["learned|no_dg|1.0"]["cells"], w["learned|no_dg_reset|1.0"]["best"],
                  w["learned|no_dg_reset|0.75"]["best"], w["learned|no_dg_reset|1.0"]["own"],
                  w["learned|no_dg_reset|1.0"]["cells"], r["seconds"]), flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"], d["peak_rss_gb"])
    Path(args.out_json).write_text(json.dumps(out, indent=1))

    def pct(r, k, m):
        return "{:.0%}".format(r["rows"][k][m]) if k in r["rows"] else "n/a"

    rows = ["| point | overlap (first, last) | distinct | best, DG on | best, DG off | cells, DG "
            "off | best, DG off, gain reset: whole | 75% | 50% | own pattern returned, reset, 75% | "
            "no learning, reset, whole | active after cue, DG on |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in out["points"].items():
        d = r["distinct"]
        rows.append("| {} | {:.2f} ({:.2f}, {:.2f}) | {} | {} | {} | {:.0f} | {} | {} | {} | {} | {} | "
                    "{} |".format(k, d["ratio"], d["first"], d["last"],
                                  "pass" if d["verdict"]["pass"] else "fail",
                                  pct(r, "learned|intact|1.0", "best"),
                                  pct(r, "learned|no_dg|1.0", "best"),
                                  r["rows"]["learned|no_dg|1.0"]["cells"],
                                  pct(r, "learned|no_dg_reset|1.0", "best"),
                                  pct(r, "learned|no_dg_reset|0.75", "best"),
                                  pct(r, "learned|no_dg_reset|0.5", "best"),
                                  pct(r, "learned|no_dg_reset|0.75", "own"),
                                  pct(r, "none|no_dg_reset|1.0", "best"),
                                  pct(r, "learned|intact|1.0", "active")))
    Path(args.out_md).write_text("\n".join(
        ["# E10 fourteenth amendment: feedforward inhibition from the perforant path", "",
         "Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 30 to 39; recall on "
         "seeds 30 to 34 (64 cues each), the dentate-off reading with the gain set again on seeds 30 "
         "and 31. Chance for the best match is 1/128. CA3 activity only; no score.", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--of", type=int, default=1)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_ci.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
