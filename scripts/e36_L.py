"""E36 quick model look at a larger potentiation after a plateau (not a protocol run).

The candidate with dentate drive at recall x m, perforant potentiation Lpp and recurrent
potentiation Lrec (E10: 1.567 and 1.78, classic slice LTP), lures at the recorded spread
(e36_quick.keep_recorded). Gains are set again for the variant (as e35_probe gains), then
two probe and two background lists run, intact arm. Scored by e36_quick_score.py.

    python -I scripts/e36_L.py --u 0.07 --m 0.2 --lpp 3 --lrec 1.78 --T 0.29 0.41

Writes results/e36_gains_<tag>_u<u>.json and results/e36_quick_<tag>_<cond>.json.
"""

import argparse
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
import e35_probe as pr  # noqa: E402
import e36_quick as qk  # noqa: E402

fd, ci, rc, sc = pr.fd, pr.ci, pr.rc, pr.sc
RESULTS = REPO / "results"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--u", required=True, choices=["0.07", "0.19"])
    ap.add_argument("--m", type=float, default=0.2)
    ap.add_argument("--lpp", type=float, required=True)
    ap.add_argument("--lrec", type=float, default=1.78)
    ap.add_argument("--T", nargs="+", default=["0.29", "0.41"])
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    tag = "m{}_Lpp{}_Lrec{}".format(a.m, a.lpp, a.lrec)
    inp.keep_fractions = qk.keep_recorded
    v = {"mossy_recall": a.m} if a.m != 1.0 else {}
    over = {"pp_ltp": a.lpp, "rec_ltp": a.lrec}
    cfg, base = pr.e34.setup(a.threads)
    pr.e34.ARMS[:] = ["intact"]
    cd = sc.cd
    gpath = RESULTS / "e36_gains_{}_u{}.json".format(tag, a.u)
    cond0 = "u{}_T0.29".format(a.u)
    if not gpath.is_file():
        t0 = time.time()
        e34g = json.loads((RESULTS / "e34_gains_u{}.json".format(a.u)).read_text())
        base2 = json.loads(json.dumps(base))
        base2["dg"]["gain"] = e34g["dg"]["gain"]   # DG is unchanged by the variant
        gin = cd.sw.list_inputs([(sd, inp.ListInputs(cond0, "background", sd, 0).study) for sd in range(4)], cfg)
        with pr.patched(v), cd.candidate(0.30) as s:
            s.update(over)
            gs = cd.sw.set_gain(s, cfg, gin, base2)
            ci.STATE["phase"] = "recall"
            sr = dict(s, ach=None, ach_recall=False)
            if a.m != 1.0:
                sr.update(mossy=s["mossy"] * a.m, ffi=None if s["ffi"] is None else s["ffi"] * a.m)
            gr = cd.sw.set_gain(sr, cfg, gin, base2)
            ci.STATE["phase"] = "study"
        gpath.write_text(json.dumps({"tag": tag, "u": a.u, "dg": e34g["dg"], "study": gs, "recall": gr,
                                     "seconds": time.time() - t0}, indent=1, default=str))
        print("gains", tag, a.u, gs, gr, flush=True)
    r = json.loads(gpath.read_text())
    pairs = inp.mst_pairs()
    for T in a.T:
        cond = "u{}_T{}".format(a.u, T)
        rec = {"variant": tag, "condition": cond, "rel_sd": qk.REL_SD, "lists": []}
        with pr.patched(v), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(over)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = r["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": r["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": r["recall"]["gain"]}
            for split, seed, i in (("probe", 0, 0), ("probe", 1, 0), ("background", 0, 0), ("background", 0, 1)):
                out = pr.e34.one_list(cond, split, seed, i, cfg, g, name, pairs)
                out["split"] = split
                rec["lists"].append(out)
                print(tag, cond, split, seed, i, "{:.0f} s".format(out["seconds"]), flush=True)
        p = RESULTS / "e36_quick_{}_{}.json".format(tag, cond)
        p.write_text(json.dumps(rec))
        print("Wrote", p, flush=True)


if __name__ == "__main__":
    main()
