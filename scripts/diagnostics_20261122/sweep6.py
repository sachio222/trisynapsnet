"""Recall at the recording-based cell: drive 9.6 mV with the measured burst build-up, feedforward
inhibition one response, threshold from recorded voltages, the vision network's code (share kept 1
or less). Read-only, unscored, background seeds 0 and 1 for the gains, seed 0 list 0 for recall.
Usage: sweep6.py out.json thresholdmV:f:share ..."""
import contextlib
import importlib.util
import io
import json
import sys
import time
from types import SimpleNamespace

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space, foundations as fd, recognition as rc  # noqa: E402

spec = importlib.util.spec_from_file_location("sw", "scripts/e10_sweep.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
torch.set_num_threads(2)
out, points = sys.argv[1], [p.split(":") for p in sys.argv[2:]]
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains("results/e10_gains.json")
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
res = {}
for th, f, share in points:
    t0 = time.time()
    s = fd._main(mossy=fd.units(9.6), theta=float(th) / fd.RECURRENT_EPSP_MV, event_f=float(f))
    studies = [(sd, sw.study_codes(codes, sd, float(share))) for sd in (0, 1)]
    inputs = sw.list_inputs(studies, cfg)
    gs = sw.set_gain(s, cfg, inputs, base)
    gr = sw.set_gain(dict(s, ach=None, ach_recall=False), cfg, inputs, base)
    gains = json.loads(json.dumps(base))
    gains["ca3"][sw.NAME] = {"gain": gs["gain"]}
    gains.setdefault("ca3_recall", {})[sw.NAME] = {"gain": gr["gain"]}
    d = sw.distinctness(s, cfg, inputs, gains, gs["gain"], batch=2)
    rows = sw.recall_rows(s, cfg, gains, studies[0][1], 0, baseline)
    ec = fd.overlap_ratio(inputs[0]["act"])
    print("=== threshold {} mV f {} share {} | EC {:.2f} | ratio {:.2f} ({:.2f}, {:.2f}) {} | study "
          "{:.1f} recall {:.1f} cells | {:.0f}s".format(
              th, f, share, ec, d["ratio"], d["first"], d["last"],
              "PASS" if d["verdict"]["pass"] else "fail", gs["cells"], gr["cells"],
              time.time() - t0), flush=True)
    for k in ("learned|intact|1.0", "learned|intact|0.75", "learned|no_dg|1.0",
              "learned|no_dg|0.75", "learned|no_dg|0.5", "none|intact|1.0", "none|no_dg|1.0"):
        r = rows[k]
        print("   {:22s} cells {:5.1f} own {:.2f} others {:.2f} best {:.0%} active {:.0%}".format(
            k, r["cells"], r["own"], r["others"], r["best"], r["active"]), flush=True)
    res[":".join((th, f, share))] = {"distinct": d, "rows": rows, "ec": ec}
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    fd.release_memory()
