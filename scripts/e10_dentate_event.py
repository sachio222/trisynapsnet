"""E10 twentieth amendment: the nineteenth amendment's spiking cell with the expected number of active
mossy inputs per CA3 cell in one event set from recordings, 0.01 and 0.34 (change 33). DG's pattern
and the mossy wiring stay as they are; in each event each granule cell of the pattern fires with
probability E / (280 x the pattern's share of granule cells), per granule cell, at study, at recall
cues with dentate input on and in the gain searches. Four points (E by plateau share), entorhinal
share kept 0.36; gains on background seeds 0 to 3, stored patterns on list 0 of seeds 90 to 99,
recall on 90 to 94 (gain set again for dentate input off on 90 and 91). CA3 activity only.

    python scripts/e10_dentate_event.py --points 0 --out results/logs/e10_dentate_event_p0.json
    python scripts/e10_dentate_event.py --merge results/logs/e10_dentate_event_p*.json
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

_spec = importlib.util.spec_from_file_location("e10_spiking2", REPO / "scripts" / "e10_spiking2.py")
s2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s2)
sp, ci, pl, sw = s2.sp, s2.ci, s2.pl, s2.sw

OUT_JSON = REPO / "results" / "e10_dentate_event.json"
OUT_MD = REPO / "results" / "e10_dentate_event.md"
GAIN_SEEDS, TEST_SEEDS, RECALL_SEEDS, RESET_SEEDS = range(4), range(90, 100), range(90, 95), range(90, 92)
E_ENDS = (0.01, 0.34)          # 50 inputs x 0.021% to 0.67% of granule cells per theta cycle
E_BACKWARD = 0.020             # results/diagnostics_20261123/backward_mossy.json (not a run point)
SHARE = 0.36
POINTS = [(E, p) for E in E_ENDS for p in (0.09, 0.3)]
CELL = {"ttp_ms": s2.TTP_MS[0], "draw": "event", "athorny": s2.ATHORNY[0]}
DENTATE = {"E": None}
STATS = {"study": [], "test": []}
_study_parts = fd.study_parts
_study_init = fd.Study.__init__


def thin(D, in_degree, seed, phase):
    """The granule cells of DG's patterns D (events, n_dg) that fire in each event: each fires with
    probability E / (in_degree x the patterns' share of granule cells), from the seed and phase.
    Without the rule installed, D unchanged."""
    E = DENTATE["E"]
    if E is None:
        return D
    on = D > 0
    share = on.float().mean().item()
    if share <= 0:
        return D
    p = min(1.0, E / (in_degree * share))
    g = ca3space.generator("e10 dentate per event", int(seed), phase)
    keep = torch.rand(D.shape, generator=g) < p
    return D * keep


def _record(phase, mossy, Dt, mask):
    counts = fd.mossy_counts(mossy, Dt) * mask
    t = mask.flatten() > 0
    STATS[phase].append({"inputs": counts[:, t].mean().item(),
                         "silent": ((Dt > 0).sum(dim=1) == 0).float().mean().item()})


def study_parts(s, n_ca3, mossy, D, seed, bursts):
    """Replaces fd.study_parts: the study drive from the granule cells that fire in each event."""
    Dt = thin(D, mossy.in_degree, seed, "study")
    out = _study_parts(s, n_ca3, mossy, Dt, seed, bursts)
    if DENTATE["E"] is not None and isinstance(out, tuple) and len(out) == 5:
        _record("study", mossy, Dt, out[3].float()[None, :])
    return out


def study_init(self, shared, condition, cfg, gains, keep_weights=False):
    """Replaces fd.Study.__init__: as before, then the test events' mossy drive and counts from the
    granule cells that fire in each recall cue."""
    _study_init(self, shared, condition, cfg, gains, keep_weights)
    if DENTATE["E"] is None:
        return
    s = fd.SETTINGS[condition]
    mask = self.thorny.float()[None, :]
    Dt = thin(self.dg_test, shared.mossy.in_degree, shared.seed, "test")
    self.mossy_burst, self.mossy_single = fd.mossy_excitation(shared.mossy, Dt, shared.bursts_test,
                                                              s["mossy"], mask)
    self.mossy_count = fd.mossy_counts(shared.mossy, Dt) * mask
    _record("test", shared.mossy, Dt, mask)


@contextlib.contextmanager
def dentate_events(E):
    DENTATE["E"] = float(E)
    fd.study_parts, fd.Study.__init__ = study_parts, study_init
    try:
        yield
    finally:
        fd.study_parts, fd.Study.__init__ = _study_parts, _study_init
        DENTATE["E"] = None


def summary():
    out = {}
    for ph, rows in STATS.items():
        out["{}_inputs".format(ph)] = (sum(r["inputs"] for r in rows) / len(rows)) if rows else None
        out["{}_silent".format(ph)] = (sum(r["silent"] for r in rows) / len(rows)) if rows else None
        out["{}_lists".format(ph)] = len(rows)
    return out


def label_of(point):
    return "E {} plateau {} share {}".format(point[0], point[1], SHARE)


def run_point(point, cfg, codes, base, baseline):
    E, p = point
    label = label_of(point)
    t0 = time.time()
    s = ci.settings("built", pl.BASE_F)
    for v in STATS.values():
        v.clear()

    def installed():
        stack = contextlib.ExitStack()
        stack.enter_context(pl.plateau_rule(p))
        stack.enter_context(ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION))
        stack.enter_context(s2.spiking2(**CELL))
        stack.enter_context(dentate_events(E))
        return stack

    with installed():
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
        for v in STATS.values():
            v.clear()                       # the stored lists' own study drive from here
        dist = sw.distinctness(s, cfg, inputs, gains, gs["gain"])
        del inputs
    t_study = time.time() - t0
    per = []
    for sd in RECALL_SEEDS:
        with installed():
            per.append(s2.recall_list(s, cfg, gains, studies[sd], sd, baseline, sd in RESET_SEEDS))
    mean = {}
    for k in sorted(set().union(*per)):
        have = [r[k] for r in per if k in r]
        mean[str(k)] = {m: sum(x[m] for x in have) / len(have) for m in have[0]}
        mean[str(k)]["lists"] = len(have)
    return label, {"label": label, "E": E, "p": p, "share": SHARE, "cell": CELL, "ec_ratio": ec,
                   "ec_similarity": sw.similarity(ec, p_ec), "study": gs, "recall": gr,
                   "distinct": dist, "dentate": summary(), "rows": mean, "per_list": per,
                   "seconds": time.time() - t0, "seconds_gains_and_distinctness": t_study,
                   "commit": sp.commit()}


def run(args):
    torch.set_num_threads(args.threads)
    s2.fit_rate_rule()              # outside every patch
    cfg = rc.scaled_model(rc.DENOMINATOR)
    base = fd.load_gains(args.gains)
    codes = bh.Codes(bh.encode_split("background"))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    out = {"points": {}, "peak_rss_gb": 0.0}
    for i in args.points:
        label, r = run_point(POINTS[int(i)], cfg, codes, base, baseline)
        out["points"][label] = json.loads(json.dumps(r, default=str))
        out["peak_rss_gb"] = rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        w = r["rows"]
        print("{:30s} sim {:.2f} | gains {:.4g} {:.4g} ({} {}) cells {:.1f} | ratio {:.2f} {} | DG off reset "
              "best {:.0%} 75% {:.0%} own {:.2f} | none {:.0%} | same {:.0%} | inputs {:.3f} | {:.0f}s".format(
                  label, r["ec_similarity"], r["study"]["gain"], r["recall"]["gain"], r["study"]["reached"],
                  r["recall"]["reached"], r["study"]["cells"], r["distinct"]["ratio"],
                  "pass" if r["distinct"]["verdict"]["pass"] else "fail",
                  w["learned|no_dg_reset|1.0"]["best"], w["learned|no_dg_reset|0.75"]["best"],
                  w["learned|no_dg_reset|0.75"]["own"], w["none|no_dg_reset|1.0"]["best"],
                  w["learned|no_dg|1.0"]["same"], r["dentate"]["study_inputs"] or 0.0, r["seconds"]),
              flush=True)


def merge(args):
    out = {"points": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["points"].update(d["points"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"] or 0.0, d.get("peak_rss_gb") or 0.0)
    Path(args.out_json).write_text(json.dumps(out, indent=1))

    def pc(r, k, m):
        return "{:.0%}".format(r["rows"][k][m]) if k in r["rows"] and m in r["rows"][k] else "n/a"

    def num(x, fmt="{:.3f}"):
        return "n/a" if x is None else fmt.format(x)

    head = ("| active mossy inputs per thorny cell per event (E) | plateau share | entorhinal similarity "
            "| cells stored per drawing | study gain (reached) | recall gain (reached) | overlap (first, "
            "last) | distinct | DG off, gain reset: best match, whole | 75% cue | 50% cue | own pattern "
            "returned, 75% cue | other patterns | no learning, best match | DG off, recall gain: best "
            "match, whole (cells) | same cells DG on and off, whole | DG on: best match, whole (cells) | "
            "50% cue: learned (none) | active after cue, DG on | inputs per event, study (test) | events "
            "with no granule cell firing, study (test) | seconds |")
    rows = [head, "|" + "---|" * (head.count("|") - 1)]
    for _, r in sorted(out["points"].items(), key=lambda kv: (kv[1]["E"], kv[1]["p"])):
        d, dn = r["distinct"], r["dentate"]
        rows.append("| {} | {} | {:.2f} | {:.1f} | {:.4g} ({}) | {:.4g} ({}) | {:.2f} ({:.2f}, {:.2f}) | {} | "
                    "{} | {} | {} | {} | {} | {} | {} ({:.0f}) | {} | {} ({:.0f}) | {} ({}) | {} | {} ({}) | "
                    "{} ({}) | {:.0f} |".format(
                        r["E"], r["p"], r["ec_similarity"], r["study"]["cells"], r["study"]["gain"],
                        "yes" if r["study"]["reached"] else "no", r["recall"]["gain"],
                        "yes" if r["recall"]["reached"] else "no", d["ratio"], d["first"], d["last"],
                        "pass" if d["verdict"]["pass"] else "fail",
                        pc(r, "learned|no_dg_reset|1.0", "best"), pc(r, "learned|no_dg_reset|0.75", "best"),
                        pc(r, "learned|no_dg_reset|0.5", "best"), pc(r, "learned|no_dg_reset|0.75", "own"),
                        pc(r, "learned|no_dg_reset|0.75", "others"), pc(r, "none|no_dg_reset|1.0", "best"),
                        pc(r, "learned|no_dg|1.0", "best"), r["rows"]["learned|no_dg|1.0"]["cells"],
                        pc(r, "learned|no_dg|1.0", "same"), pc(r, "learned|intact|1.0", "best"),
                        r["rows"]["learned|intact|1.0"]["cells"], pc(r, "learned|intact|0.5", "best"),
                        pc(r, "none|intact|0.5", "best"), pc(r, "learned|intact|1.0", "active"),
                        num(dn.get("study_inputs")), num(dn.get("test_inputs")),
                        num(dn.get("study_silent"), "{:.0%}"), num(dn.get("test_silent"), "{:.0%}"),
                        r.get("seconds", 0.0)))
    label = ""
    if Path(args.cell_json).exists():
        c = json.loads(Path(args.cell_json).read_text())
        word = lambda b: "passed" if b else "failed"  # noqa: E731
        label = ("The cell is the nineteenth amendment's (perforant time to peak 10.48 ms, in-vivo distance "
                 "to threshold 2.87 ± 1.29 mV per event, athorny × 0.40). Its single-cell checks "
                 "(`results/e10_spiking2_cell.md`): check 1 (Vyleta, network mossy weights) {}; check 1 "
                 "as the seventeenth amendment wrote it {}; check 2 (Zucca, fitted to the same points) "
                 "{}. Every row below was run with these outcomes.".format(
                     word(c["check1_vyleta_slice_end"]["pass"]), word(c["check1_as_seventeenth"]["pass"]),
                     word(c["check2_zucca_main"]["pass"])))
    Path(args.out_md).write_text("\n".join(
        ["# E10 twentieth amendment: active mossy inputs per CA3 cell per event from recordings", "",
         label, "",
         "Gains on background seeds 0 to 3; stored patterns on list 0 of seeds 90 to 99; recall on seeds "
         "90 to 94 (64 cues each), with dentate input off and the gain set again on seeds 90 and 91. "
         "Entorhinal share kept 0.36. E is the expected number of active mossy inputs per thorny cell per "
         "event, 0.01 and 0.34 (the recorded range); 0.02 would let 2% of cells fire "
         "(`results/diagnostics_20261123/backward_mossy.json`) and is not a run point. Target 68 cells "
         "per pattern. Chance for the best match is 1/128. CA3 activity only; no score.", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--points", nargs="+", default=[])
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_dentate_event.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--cell-json", default=str(s2.CELL_JSON))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
