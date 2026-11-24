"""E13 step 3 (docs/e13_protocol.md, items 9 to 15): one CA3 part at a
source-stated end, on E10's cand_p0.30, probed on one list.

Probe list: background seed 9, list 0, closer lures (E10's timed list, used
by no gain and no score); intact arm. For each variant the CA3 study and
recall gains are set again on background seed 0, list 0, to E10's targets, as
scripts/e10_candidate.py --probe does; `base_e10gains` keeps E10's own gains.

    python scripts/e13_probe.py base base_e10gains recw_lo ...
    python scripts/e13_probe.py --list

Each variant writes results/logs/e13_probe_<name>.json; the table is made by
scripts/e13_probe_table.py.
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

import torch  # noqa: E402

_spec = importlib.util.spec_from_file_location("e10_candidate", REPO / "scripts" / "e10_candidate.py")
cd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cd)
fd, ci, pl, sw, rc, bh, ca3space = cd.fd, cd.ci, cd.pl, cd.sw, cd.rc, cd.bh, cd.ca3space
from trisynapsnet.data import omniglot  # noqa: E402

LOGS = REPO / "results" / "logs"
P = 0.30
PROBE_LIST = (9, 0)
GAIN_LIST = 0
E10_GAINS = json.loads((REPO / "results" / "e10_candidate.json").read_text())["points"]["cand_p0.30"]

# One part at a time at a source-stated end (protocol item 9). "set": settings
# keys; "rec": factor on the unpotentiated recurrent unit (REC_BASE) at study
# and recall; "mossy_recall": factor on mossy excitation and its feedforward
# inhibition at recall; "facil_recall": mossy facilitation at recall.
VARIANTS = {
    "base": {},
    "base_e10gains": {"e10_gains": True},
    "recw_lo": {"rec": 0.27 / 0.56},                 # Guzman 2016, rat at about 34 C
    "recw_hi": {"rec": 0.87 / 0.56},                 # Watson 2025, mouse
    "conn_hi": {"rec": 1.47 / 0.92},                 # Watson 2025, corrected probability
    "rates_watson": {"set": {"rates": fd.WATSON_RATES}},
    "recltp_lo": {"set": {"rec_ltp": fd.REC_LTP_RANGE[0]}},
    "recltp_hi": {"set": {"rec_ltp": fd.REC_LTP_RANGE[1]}},
    "ppltp_lo": {"set": {"pp_ltp": fd.PP_LTP_RANGE[0]}},
    "apool_half": {"set": {"athorny_inhibition": fd.ATHORNY_INHIBITION_RANGE["apool_half"]}},
    "apool_double": {"set": {"athorny_inhibition": fd.ATHORNY_INHIBITION_RANGE["apool_double"]}},
    "inh0.86": {"set": {"recall_ratio": 0.86}},
    "spread_watson": {"set": {"theta_spread": fd.THETA_SPREAD_WATSON}},
    # addition 2: dentate output cut at retrieval as recorded (Madronal 2016)
    "mossy_recall0.2": {"mossy_recall": 0.2},
    "mossy_recall0.4": {"mossy_recall": 0.4},
    # protocol addition 1: plateau share at its recorded ends and the logical bound,
    # and the encoding state at recall
    "plateau0.05": {"p": 0.05},
    "plateau0.09": {"p": 0.09},
    "plateau1_bound": {"p": 1.0},
    "ach_recall": {"set": {"ach_recall": True}},
}


@contextlib.contextmanager
def patched(v):
    keep_rec, keep_ach, keep_fac = fd.REC_BASE, fd.ach_at, None
    m = v.get("mossy_recall")
    if "rec" in v:
        fd.REC_BASE = keep_rec * v["rec"]
    if m is not None:
        def ach_at(s, phase, _orig=keep_ach):
            f = _orig(s, phase)
            if phase == "recall":
                f = dict(f, mossy=f["mossy"] * m, ffi=f["ffi"] * m)
            return f
        fd.ach_at = ach_at
    try:
        yield
    finally:
        fd.REC_BASE, fd.ach_at = keep_rec, keep_ach


def measures(res, name):
    c = res["conditions"][name]
    t = torch.tensor(res["types"])
    lv = torch.tensor(res["level"])
    r1 = torch.tensor(c["signal"]["r1"]["intact"], dtype=torch.float64)
    po = torch.tensor(c["ca3"]["intact"]["paired_overlap"], dtype=torch.float64)
    cells = torch.tensor(c["ca3"]["intact"]["final_cells"], dtype=torch.float64)
    rep, foil, lure = r1[t == 0], r1[t == 2], r1[t == 3]
    rep_c = po[t == 0].median().item()
    chance = 68 / 3400
    out = {"r1": {"repeat": rep.mean().item(), "foil": foil.mean().item(), "lure": lure.mean().item(),
                  "lure_sd": lure.std().item(), "foil_sd": foil.std().item(),
                  "by_level": [r1[(t == 3) & (lv == k)].mean().item() for k in range(1, 6)]},
           "M2": ((lure.mean() - foil.mean()) / lure.std()).item(),
           "M3": ((rep.mean() - foil.mean()) / foil.std()).item(),
           "M4": ((rep.mean() - lure.mean()) / lure.std()).item(),
           "completion": {"repeat_median": rep_c,
                          "by_level": [po[(t == 3) & (lv == k)].mean().item() for k in range(1, 6)],
                          "other_drawer": po[t == 1].mean().item()},
           "cells": {"repeat": cells[t == 0].mean().item(), "foil": cells[t == 2].mean().item(),
                     "lure": cells[t == 3].mean().item()},
           "study": c.get("study")}
    out["completion"]["C1_norm"] = (out["completion"]["by_level"][0] - chance) / (rep_c - chance)
    return out


def run(name, threads):
    v = VARIANTS[name]
    torch.set_num_threads(threads)
    cfg, base, codes, baseline = cd.setup(threads)
    t0 = time.time()
    s = ci.settings("built", pl.BASE_F)
    s.update(v.get("set", {}))
    p = v.get("p", P)
    with patched(v), pl.plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION):
        if v.get("e10_gains"):
            gs = {"gain": E10_GAINS["study"]["gain"], "source": "results/e10_candidate.json"}
            gr = {"gain": E10_GAINS["recall"]["gain"], "source": "results/e10_candidate.json"}
        else:
            gin = sw.list_inputs([(GAIN_LIST, sw.study_codes(codes, GAIN_LIST, cd.SHARE))], cfg)
            gs = sw.set_gain(s, cfg, gin, base)
            gr = None
            if not s.get("recall_ratio") and not s.get("ach_recall"):
                ci.STATE["phase"] = "recall"
                sr = dict(s, ach=None, ach_recall=False)
                m = v.get("mossy_recall")
                if m is not None:
                    # the recall circuit's gain is set with the recall mossy drive
                    sr.update(mossy=s["mossy"] * m, ffi=None if s["ffi"] is None else s["ffi"] * m)
                gr = sw.set_gain(sr, cfg, gin, base)
                ci.STATE["phase"] = "study"
            del gin
            # set_gain registers and then removes its own settings under the same name
            fd.SETTINGS[ci.NAME] = s
        gains = json.loads(json.dumps(base))
        gains["ca3"][ci.NAME] = {"gain": gs["gain"]}
        if gr is not None:
            gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": gr["gain"]}
            gains["ca3_recall"][fd.recall_name(ci.NAME)] = {"gain": gr["gain"]}
        seed, li = PROBE_LIST
        lv = json.loads((fd.RESULTS / "e8b_lure_levels.json").read_text())
        encoder = rc.Encoder("background", str(omniglot.DEFAULT_CHECKPOINT))
        lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                            ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, seed, li))
        close = rc.closer_lures(encoder, codes, lst, [x["magnitude"] for x in lv["levels"]],
                                ca3space.generator("e8b distort", "background", rc.HUMAN_LOAD, 1, seed, li))
        res = fd.run_list(codes, lst, seed * 1000 + li, baseline, ["intact"], cfg, gains, close=close,
                          conditions=(ci.NAME,))
    out = {"variant": name, "spec": {k: (list(x) if isinstance(x, tuple) else x) for k, x in v.items()},
           "settings_changed": {k: s[k] for k in v.get("set", {})}, "p": p,
           "list": "background seed {} list {}".format(*PROBE_LIST),
           "gain_list": "background seed {} list 0".format(GAIN_LIST),
           "study_gain": gs, "recall_gain": gr if gr is not None else
           ({"gain": gs["gain"], "rule": "study gain (encoding state at recall)"} if s.get("ach_recall") else
            {"gain": gs["gain"] / s["recall_ratio"], "rule": "study gain / recall_ratio"}),
           "seconds": time.time() - t0, "peak_rss_gb": rc.peak_rss_gb(), **measures(res, ci.NAME)}
    path = LOGS / "e13_probe_{}.json".format(name)
    path.write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({k: out[k] for k in ("variant", "M2", "M3", "M4", "seconds")}),
          json.dumps(out["completion"]), flush=True)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("variants", nargs="*")
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args(argv)
    if a.list:
        print("\n".join(VARIANTS))
        return
    for name in a.variants:
        run(name, a.threads)


if __name__ == "__main__":
    main()
