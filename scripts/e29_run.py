"""E29: the perirhinal familiarity stage built from recorded values, read
from the TE stand-in, scored with E10's hippocampus on the MST
(docs/e29_protocol.md).

    fam    familiarity signals on E10's lists (background or evaluation)
    score  criteria on background foils, rule B, arms; writes a score file

    python scripts/e29_run.py fam --split background --seeds 0 --out results/logs/x.json
    python scripts/e29_run.py score --background B.json --evaluation E.json --out S.json
"""

import argparse
import importlib.util
import json
import platform
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402
from trisynapsnet.model import perirhinal_recorded as prr  # noqa: E402

RESULTS = REPO / "results"
TE_DENSITY = 0.067
RESPONSE_SHARES = (0.051, 0.24)
DEC_SHARES = (0.09, 0.03)
WINDOWS = {"a": 200.0, "b": 2000.0}
T_LURES = (0.29, 0.41)
IT_D = 0.086          # E26 pooled d_vivo, for check 5
CHECK_UNITS = 1024


def key(f, w, s, t):
    return "f{}_w{}_s{}_T{}".format(f, w, s, t)


KEYS = [key(f, w, s, t) for f in DEC_SHARES for w in WINDOWS for s in RESPONSE_SHARES for t in T_LURES]


class TEStandIn(rc.Encoder):
    """E21's dense vision code: every filter pooled, interest filter on."""

    @torch.no_grad()
    def encode(self, images, batch=16):
        vc = self.vc
        outs = []
        for a in range(0, len(images), batch):
            z = vc.feature_map(images[a:a + batch], k=vc.encoder.out_channels)
            outs.append(F.max_pool2d(z, vc.pool, vc.pool).flatten(1))
        return torch.cat(outs)


def te_code(x):
    """Each picture's most active 6.7% of units, with their values."""
    x = x.clamp_min(0)
    return x * ec.top_share(x, TE_DENSITY).to(x.dtype)


def status_of(t):
    return prr.REPEAT if t == 0 else prr.FOIL if t == 2 else prr.LURE


def decremental_masks(n_cells, seed):
    g = torch.Generator().manual_seed(int(seed))
    perm = torch.randperm(n_cells, generator=g)
    out = {}
    for f in DEC_SHARES:
        m = torch.zeros(n_cells, dtype=torch.bool)
        m[perm[:ec.half_up(f * n_cells)]] = True
        out[f] = m
    return out


def list_signals(te_test, types, list_seed, checks=False):
    """Readouts for every key and test item of one list."""
    n_in = te_test.shape[1]
    sig = {k: {r: [] for r in ("p1", "p2", "p3")} for k in KEYS}
    report = {}
    masks = decremental_masks(prr.N_CELLS, rc.derive("e29 decremental", list_seed))
    for s in RESPONSE_SHARES:
        st = prr.RecordedPerirhinal(n_in, s, 0.09, rc.derive("e29 perirhinal", list_seed))
        resp = torch.stack([st.responders(x) for x in te_test])
        if checks:
            report[str(s)] = model_checks(st, resp, masks, list_seed)
        for f in DEC_SHARES:
            st.decremental = masks[f]
            for w, wms in WINDOWS.items():
                g = torch.Generator().manual_seed(rc.derive("e29 noise {} {} {}".format(s, f, w), list_seed))
                for j, t in enumerate(types):
                    stat = status_of(int(t))
                    xi = torch.randn(prr.N_CELLS, generator=g, dtype=torch.float64)
                    gain = 1.0 + prr.SIGMA_GAIN * torch.randn(1, generator=g, dtype=torch.float64).item()
                    for tl in T_LURES:
                        mu = st.mean_counts(resp[j], stat, tl, wms)
                        c = gain * (mu + torch.sqrt(prr.FANO * mu) * xi)
                        r = prr.readouts(c, st.decremental)
                        for k2, v in r.items():
                            sig[key(f, w, s, tl)][k2].append(v)
        del st
    return sig, report


def model_checks(st, resp, masks, list_seed):
    """Protocol step 5 on one list."""
    g = torch.Generator().manual_seed(rc.derive("e29 checks", list_seed))
    mu = torch.stack([st.mean_counts(r, prr.FOIL) for r in resp])            # pictures x cells
    noise_var = prr.FANO * mu.mean(dim=0)
    rho = (noise_var / mu.var(dim=0).clamp_min(1e-12)).median().item()
    dm = masks[0.09]
    st.decremental = dm
    rep = torch.stack([st.mean_counts(r, prr.REPEAT) for r in resp])
    p2_dec = 1.0 - rep[:, dm].sum().item() / mu[:, dm].sum().item()
    cells = torch.randperm(prr.N_CELLS, generator=g)[:CHECK_UNITS]
    nov, rpt = [], []
    for m in mu:
        for out, scale in ((nov, 1.0), (rpt, 1.0 - IT_D)):
            mm = m[cells] * scale
            xi = torch.randn(CHECK_UNITS, generator=g, dtype=torch.float64)
            gain = 1.0 + prr.SIGMA_GAIN * torch.randn(1, generator=g, dtype=torch.float64).item()
            out.append((gain * (mm + torch.sqrt(prr.FANO * mm) * xi)).sum().item())
    nov, rpt = torch.tensor(nov), torch.tensor(rpt)
    rho_pooled = (noise_var.sum() / mu.var(dim=0).sum()).item()
    return {"mean_count": mu.mean().item(), "rho_median": rho, "rho_pooled": rho_pooled,
            "p2_decrement": p2_dec,
            "p1_it_d_1024_cells_z": ((nov.mean() - rpt.mean()) / nov.std()).item(),
            "responder_share": resp.double().mean().item()}


def cmd_fam(args):
    torch.set_num_threads(args.threads)
    codes = bh.Codes(bh.encode_split(args.split))
    enc = TEStandIn(args.split)
    close = args.split == "evaluation"
    if close:
        lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
        mags = [x["magnitude"] for x in lv["levels"]]
    out = {"experiment": "e29", "split": args.split, "keys": KEYS, "per_seed": {},
           "checks": {}, "machine": platform.platform()}
    start = time.time()
    for seed in args.seeds:
        ref = fm.e10_items(args.split, seed)
        items = {"types": [], "paired": [], "level": [], "f": {k: {r: [] for r in ("p1", "p2", "p3")}
                                                                for k in KEYS}}
        offset = 0
        for i in range(args.lists):
            t0 = time.time()
            lst, _, _ = fm.build(args.split, seed, i, codes)
            idx = [codes.index(c, d) for c, d in lst["test"].tolist()]
            te = enc.encode(enc.images(idx))
            types, paired = lst["types"].clone(), lst["paired"].clone()
            level = torch.zeros(len(types), dtype=torch.long)
            n_e10 = len(types) + 5 * 64
            if close:
                cc, cl, cp = rc.closer_lures(enc, codes, lst, mags,
                                             ca3space.generator("e8b distort", args.split, fm.LOAD,
                                                                fm.PER_CHAR, seed, i))
                te = torch.cat([te, cc])
                types = torch.cat([types, torch.full((len(cl),), 3, dtype=types.dtype)])
                paired = torch.cat([paired, cp])
                level = torch.cat([level, cl])
            n = len(types)
            if (ref["types"][offset:offset + n] != types.tolist()
                    or ref["paired"][offset:offset + n] != paired.tolist()):
                raise SystemExit("seed {} list {}: items differ from E10's".format(seed, i))
            offset += n_e10
            sig, rep = list_signals(te_code(te), types.tolist(), seed * 1000 + i,
                                    checks=(i == 0 and args.checks))
            if rep:
                out["checks"]["{}_{}".format(seed, i)] = rep
                print("checks", json.dumps(rep), flush=True)
            items["types"] += types.tolist()
            items["paired"] += paired.tolist()
            items["level"] += level.tolist()
            for k in KEYS:
                for r in ("p1", "p2", "p3"):
                    items["f"][k][r] += bh.round_list(sig[k][r], 8)
            print("seed {} list {} ({:.0f} s, peak {:.2f} GB)".format(seed, i, time.time() - t0,
                                                                    rc.peak_rss_gb()), flush=True)
        out["per_seed"][str(seed)] = items
        out["seconds"] = time.time() - start
        fm.write_json(Path(args.out), out)
    return out


# ---------------------------------------------------------------- scoring

def _mk11():
    spec = importlib.util.spec_from_file_location("mk11", REPO / "scripts" / "make_e11_table.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ARMS = ("intact", "no_perirhinal", "no_hippocampus")


def merge(paths):
    out = None
    for p in paths:
        d = json.loads(Path(p).read_text())
        if out is None:
            out = d
        else:
            out["per_seed"].update(d["per_seed"])
            out["checks"].update(d.get("checks", {}))
    return out


def cmd_score(args):
    mk = _mk11()
    bg, ev = merge(args.background), merge(args.evaluation)
    e10 = json.loads((RESULTS / fm.E10_FILE.format("evaluation")).read_text())
    cal = json.loads((RESULTS / "e10_candidates_calibration.json").read_text())
    hthr = cal["conditions"][mk.HIPPO]["thresholds"]["r1"]["intact"]
    edges = cal["bin_edges"]
    res = {"background_seeds": sorted(bg["per_seed"], key=int),
           "evaluation_seeds": sorted(ev["per_seed"], key=int), "criteria": {}, "cells": {},
           "checks": ev.get("checks", {})}
    for k in KEYS:
        res["criteria"][k], res["cells"][k] = {}, {}
        for r in ("p1", "p2", "p3"):
            types = torch.cat([torch.tensor(v["types"]) for v in bg["per_seed"].values()])
            f = torch.cat([mk.floats(v["f"][k][r]) for v in bg["per_seed"].values()])
            thr = fm.criterion(f[types == 0], f[types == 2], "foil")
            res["criteria"][k][r] = thr
            cell = {}
            for which in mk.SETS:
                per = {a: [] for a in ARMS}
                for seed in res["evaluation_seeds"]:
                    e, hi = ev["per_seed"][seed], e10["per_seed"][seed]
                    n = len(e["types"])
                    hi_n = {"types": hi["types"][:n], "level": hi["level"][:n],
                            "similarity": hi["similarity"][:n],
                            "signal": {"r1": {"intact": hi["signal"]["r1"]["intact"][:n]}}}
                    if hi_n["types"] != e["types"]:
                        raise SystemExit("seed {}: items differ".format(seed))
                    ty, bins, keep = mk.lure_set(hi_n["types"], hi_n["level"], hi_n["similarity"],
                                                 which, edges)
                    fv = mk.floats(e["f"][k][r])
                    for arm in ARMS:
                        P = mk.answers(hi_n, fv, arm, hthr, thr, "B")
                        per[arm].append(mk.flat(mk.rates_from(P, ty, bins, keep)))
                cell[which] = {a: {m: mk.summarise([p[m] for p in v]) for m in v[0]}
                               for a, v in per.items()}
            res["cells"][k][r] = cell
    fm.write_json(Path(args.out), res)
    for k in KEYS:
        for r in ("p1", "p2", "p3"):
            c = res["cells"][k][r]["close"]
            I, H = c["intact"], c["no_hippocampus"]
            print("{} {}: REC {:.3f} LDI {:.3f} old|lure {:.3f} old|foil {:.3f} | no hippo rep {:.3f} "
                  "lure {:.3f} foil {:.3f}".format(
                      k, r, I["rec"]["mean"], I["ldi"]["mean"], I["lure old"]["mean"],
                      I["foil old"]["mean"], H["repeat old"]["mean"], H["lure old"]["mean"],
                      H["foil old"]["mean"]), flush=True)
    return res


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("fam")
    a.add_argument("--split", required=True, choices=list(bh.SPLITS))
    a.add_argument("--seeds", nargs="+", type=int, required=True)
    a.add_argument("--lists", type=int, default=8)
    a.add_argument("--threads", type=int, default=2)
    a.add_argument("--checks", action="store_true")
    a.add_argument("--out", required=True)
    a.set_defaults(func=cmd_fam)
    b = sub.add_parser("score")
    b.add_argument("--background", nargs="+", required=True)
    b.add_argument("--evaluation", nargs="+", required=True)
    b.add_argument("--out", required=True)
    b.set_defaults(func=cmd_score)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
