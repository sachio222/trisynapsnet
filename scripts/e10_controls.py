"""E10 controls on the overlap of stored CA3 patterns (docs/e10_protocol.md, thirteenth amendment:
post hoc). One change to `full` at a time, the study gain set again for each (mean 68 stored cells
over the same four lists, background seeds 0 to 3, list 0), study only: no recall state, CA1 signal
or score. Every control listed is reported; none is chosen.

    python scripts/e10_controls.py --part 0 --of 3 --out results/logs/e10_controls_1.json
    python scripts/e10_controls.py --merge results/logs/e10_controls_*.json
"""

import argparse
import contextlib
import importlib.util
import io
import json
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_distinctness",
                                               REPO / "scripts" / "e10_distinctness.py")
dt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dt)

OUT_JSON = REPO / "results" / "e10_controls.json"
OUT_MD = REPO / "results" / "e10_controls.md"
SEEDS = 4
NAME = "_control"
_potentiate = fd.StudyRecurrent.potentiate
_ffi = fd.feedforward_inhibition


def permute_code(p, seed):
    """An independent entorhinal code per drawing, with the same number of active units."""
    g = torch.Generator().manual_seed(1000 + seed)
    a = p["act"].clone()
    for i in range(a.shape[0]):
        a[i] = a[i][torch.randperm(a.shape[1], generator=g)]
    p["act"] = a


def drop_hubs(p, seed):
    """Entorhinal units active in more than half of the drawings removed."""
    a = p["act"].clone()
    a[:, a.float().mean(0) > 0.5] = False
    p["act"] = a


def keep_share(share):
    """Each drawing keeps a random share of its active units; the rest become random units."""
    def edit(p, seed):
        g = torch.Generator().manual_seed(2000 + seed)
        a = p["act"].clone()
        for i in range(a.shape[0]):
            on = a[i].nonzero().flatten()
            on = on[torch.randperm(len(on), generator=g)]
            drop = on[int(share * len(on)):]
            off = (~a[i]).nonzero().flatten()
            add = off[torch.randperm(len(off), generator=g)[:len(drop)]]
            a[i, drop] = False
            a[i, add] = True
        p["act"] = a
    return edit


def swap_hubs(p, seed):
    """Units active in more than half of the drawings replaced by random other units."""
    g = torch.Generator().manual_seed(3000 + seed)
    a = p["act"].clone()
    hub = a.float().mean(0) > 0.5
    for i in range(a.shape[0]):
        drop = (a[i] & hub).nonzero().flatten()
        off = (~a[i] & ~hub).nonzero().flatten()
        add = off[torch.randperm(len(off), generator=g)[:len(drop)]]
        a[i, drop] = False
        a[i, add] = True
    p["act"] = a


def one_inhibition(p, seed):
    """One feedforward response per thorny cell, whatever its number of active inputs."""
    level = fd._mossy(fd.GRANULE_FIELD_HZ)["ffi"]
    p["ffi"] = torch.where(p["ffi"] > 0, torch.tensor(level), torch.tensor(0.0))


def restricted(mode):
    """StudyRecurrent.potentiate with the eligible pairs limited by postsynaptic cell type."""
    def potentiate(self, b, on, event=0, f=1.0, seed=None):
        rows, cols = on[:, None], on[None, :]
        t = self.t[b, on]
        conn = self.C[b][rows, cols]
        if f < 1.0:
            conn = conn & (fd.event_draws(seed, event, "recurrent", (len(on), len(on))) < f)
        post, pre = (t == 1)[None, :], (t == 1)[:, None]
        conn = conn & {"onto_thorny": post, "thorny_pairs": post & pre,
                       "no_athorny_pairs": post | pre}[mode]
        full = self.w2[t[:, None], t[None, :]] * self.potentiated
        self.W[b, rows, cols] = torch.where(conn, full, self.W[b, rows, cols])
    return potentiate


def controls():
    """{name: (settings, edit of the parts or None, restriction of potentiation or None)}."""
    M, A, one = fd._main, fd._ach, fd.SETTINGS["ko_celltypes"]
    nopot = dict(rec_ltp=1.0, pp_ltp=1.0)
    flat = (1.0, 1.0, 1.0)
    base1 = fd.units(fd.ZUCCA_EPSP_MV[1])
    c = {
        "full": (M(), None, None),
        "no potentiation": (M(**nopot), None, None),
        "perforant potentiation only": (M(rec_ltp=1.0), None, None),
        "recurrent potentiation only": (M(pp_f=0.0), None, None),
        "EC codes independent": (M(), permute_code, None),
        "EC independent, no potentiation": (M(**nopot), permute_code, None),
        "EC independent, recurrent potentiation only": (M(pp_f=0.0), permute_code, None),
        "EC hub units dropped": (M(), drop_hubs, None),
        "no threshold spread": (M(theta_spread=None), None, None),
        "no threshold spread, no potentiation": (M(theta_spread=None, **nopot), None, None),
        "one cell type": (one, None, None),
        "one cell type, EC independent": (one, permute_code, None),
        "one cell type, no threshold spread": (dict(one, theta_spread=None), None, None),
        "one cell type, no potentiation": (dict(one, **nopot), None, None),
        "one cell type, recurrent potentiation only": (dict(one, pp_f=0.0), None, None),
        "one cell type, perforant potentiation only": (dict(one, rec_ltp=1.0), None, None),
        "one cell type, recurrent only, EC independent": (dict(one, pp_f=0.0), permute_code, None),
        "no recurrent input at study": (M(ach=A(rec=0.0)), None, None),
        "no perforant input at study": (M(ach=A(pp=0.0)), None, None),
        "mossy at 10 Hz": (fd.SETTINGS["mossy3.02"], None, None),
        "mossy x3": (M(ach=A(mossy=3 * 0.756)), None, None),
        "mossy factor 1.0": (fd.SETTINGS["ach_mossy1"], None, None),
        "mossy factor 1.7": (fd.SETTINGS["ach_mossy1.7"], None, None),
        "facilitation high": (fd.SETTINGS["facil_high"], None, None),
        "athorny inhibition x2": (M(athorny_inhibition=2 * fd.ATHORNY_INHIBITION), None, None),
        "no athorny burst": (M(burst=False), None, None),
        "mossy inhibition local": (fd.SETTINGS["localffi"], None, None),
        "no mossy feedforward inhibition": (M(ffi=None, spread=None), None, None),
        "recurrent factor 0.2 at study": (M(ach=A(rec=0.2)), None, None),
        "recurrent LTP 1.55": (M(rec_ltp=1.55), None, None),
        "potentiation onto thorny only": (M(), None, "onto_thorny"),
        "potentiation thorny pairs only": (M(), None, "thorny_pairs"),
        "no athorny-to-athorny potentiation": (M(), None, "no_athorny_pairs"),
        "onto thorny only, EC independent": (M(), permute_code, "onto_thorny"),
        "onto thorny only, recurrent potentiation only": (M(pp_f=0.0), None, "onto_thorny"),
        "onto thorny only, n = 2": (M(event_f=fd.event_fraction(2)), None, "onto_thorny"),
        "n = 2": (M(event_f=fd.event_fraction(2)), None, None),
        "one cell type, half of the EC code kept": (one, keep_share(0.5), None),
        "one cell type, EC hub units swapped": (one, swap_hubs, None),
        "onto thorny only, half of the EC code kept": (M(), keep_share(0.5), "onto_thorny"),
        "facilitation once: 0.48 mV with burst ratios": (M(mossy=base1), None, None),
        "facilitation once: 1.283 mV, no burst ratio": (M(facilitation=flat), None, None),
        "one inhibitory response per event": (M(), one_inhibition, None),
        "0.48 mV with burst ratios, one response": (M(mossy=base1), one_inhibition, None),
        "1.283 mV no burst ratio, one response": (M(facilitation=flat), one_inhibition, None),
    }
    return c


def run(args):
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    gains = fd.load_gains(args.gains)
    lists = dt.lists_for(range(SEEDS), 0, cfg)
    out = {"controls": {}, "peak_rss_gb": 0.0}
    for j, (name, (s, edit, mode)) in enumerate(controls().items()):
        if j % args.of != args.part:
            continue
        t0 = time.time()
        fd.SETTINGS[NAME] = s
        fd.StudyRecurrent.potentiate = restricted(mode) if mode else _potentiate
        try:
            parts = dt.sc.study_parts_of(NAME, cfg, lists, gains)
            for p in parts:
                if edit:
                    edit(p, p["seed"])
            with contextlib.redirect_stdout(io.StringIO()):
                g, mean, ok, res = fd.calibrate_study_gain(fd.batches_of(parts, SEEDS), s, 68, name,
                                                           rel_tol=1e-2, start=1.0)
            P = res[0][0].bool()
            th = torch.stack([p["thorny"] for p in parts])
            rows = [dt.list_stats(P[b]) for b in range(SEEDS)]
            m = {k: dt.mean_of(rows, k) for k in ("ratio", "first", "last", "top6")}
            m.update(gain=g, cells=mean, reached=ok,
                     thorny=(P & th[:, None]).sum().item() / max(P.sum().item(), 1),
                     ec_ratio=sum(fd.overlap_ratio(p["act"]) for p in parts) / SEEDS,
                     verdict=dt.verdict(m["ratio"], m["first"], m["last"]))
            out["controls"][name] = m
        finally:
            fd.StudyRecurrent.potentiate = _potentiate
            fd.SETTINGS.pop(NAME, None)
        del res, P, parts
        fd.release_memory()
        out["peak_rss_gb"] = rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        print("{:46s} ratio {:6.2f} ({:5.2f}, {:6.2f}) thorny {:.2f} {:.0f}s".format(
            name, m["ratio"], m["first"], m["last"], m["thorny"], time.time() - t0), flush=True)


def merge(args):
    out = {"controls": {}, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["controls"].update(d["controls"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"], d["peak_rss_gb"])
    order = list(controls())
    out["controls"] = {k: out["controls"][k] for k in order if k in out["controls"]}
    Path(args.out_json).write_text(json.dumps(out, indent=1))
    rows = ["| control | overlap ratio (first 32, last 32) | top 6% share | stored cells | thorny "
            "share | EC ratio | passes the rule |", "|---|---|---|---|---|---|---|"]
    for k, m in out["controls"].items():
        rows.append("| {} | {:.2f} ({:.2f}, {:.2f}) | {:.1%} | {:.1f} | {:.1%} | {:.2f} | {} |".format(
            k, m["ratio"], m["first"], m["last"], m["top6"], m["cells"], m["thorny"],
            m["ec_ratio"], "yes" if m["verdict"]["pass"] else "no"))
    Path(args.out_md).write_text("\n".join(
        ["# E10 controls on the overlap of stored patterns", "",
         "One change to `full` at a time, the study gain set again for each, background seeds 0 to "
         "3, list 0, study only. Post hoc and unscored (thirteenth amendment).", "", *rows, ""]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--of", type=int, default=1)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_controls.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
