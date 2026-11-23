"""Unscored probe: the time step against the feedback inhibition delay. The twentieth amendment's
setting (nineteenth amendment's cell, E 0.34, plateau share 0.09, entorhinal share kept 0.36), recall
only, 64 whole cues of list 0 of background seed 0, no potentiation, dentate input off and on, at
five feedback inhibition gains. The step is set before any module computes its kernels; the
feedback inhibition delay (DELAY_MS) and the recurrent PSP latency (REC_MS, default one step) are held
with buffers, so a finer step need not shorten them.

    python scripts/diagnostics_20261123/step_probe.py DT_MS DELAY_MS [REC_MS]
"""
import importlib.util
import inspect
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import foundations as fd  # noqa: E402

DT, DELAY = float(sys.argv[1]), float(sys.argv[2])
fd.DT_MS = DT
import torch  # noqa: E402

spec = importlib.util.spec_from_file_location("de", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(spec)
spec.loader.exec_module(de)
s2, ci, pl, sw, bh, rc = de.s2, de.ci, de.pl, de.sw, de.bh, de.rc
REC = float(sys.argv[3]) if len(sys.argv) > 3 else DT
extra = int(round(DELAY / DT)) - 1
rextra = int(round(REC / DT)) - 1
if extra > 0 or rextra > 0:
    src = inspect.getsource(s2.simulate)
    old = "inh = ki * inh + (1.0 - ki) * gain * y.sum(dim=1, keepdim=True)"
    old_r = "        if prev.any():\n            R = R * kout + rec.delta(prev)\n"
    assert src.count(old) == 1 and src.count("    out = []\n") == 1 and src.count(old_r) == 1
    src = src.replace("    out = []\n", "    out = []\n    ybuf = []\n    pbuf = []\n")
    src = src.replace(old, "ybuf.append(y.sum(dim=1, keepdim=True)); ys = ybuf[-1 - EXTRA] if len(ybuf) > "
                           "EXTRA else torch.zeros_like(ybuf[-1]); inh = ki * inh + (1.0 - ki) * gain * ys")
    src = src.replace(old_r, "        pbuf.append(prev)\n        pr = pbuf[-1 - REXTRA] if len(pbuf) > REXTRA "
                             "else torch.zeros_like(prev)\n        if pr.any():\n"
                             "            R = R * kout + rec.delta(pr)\n")
    ns = dict(vars(s2), EXTRA=extra, REXTRA=rextra)
    exec(compile(src, "simulate_delayed", "exec"), ns)
    s2.simulate = ns["simulate"]

torch.set_num_threads(2)
s2.fit_rate_rule()
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
baseline = rc_baseline = __import__("trisynapsnet.eval.ca1space", fromlist=["x"]).background_reference(
    str(bh.CACHE))[0]
s = ci.settings("built", pl.BASE_F)
out = {"dt_ms": DT, "inhibition_delay_ms": DT * (extra + 1), "recurrent_latency_ms": DT * (rextra + 1), "rows": []}
t0 = time.time()
with pl.plateau_rule(0.09), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), s2.spiking2(**de.CELL), \
        de.dentate_events(0.34):
    X = sw.study_codes(codes, 0, de.SHARE)
    pick = torch.arange(0, X.shape[0], 2)[:sw.ITEMS]
    gains = json.loads(json.dumps(base))
    gains["ca3"][ci.NAME] = {"gain": 16384.0}
    gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": 16384.0}
    shared = fd.Shared(X, X[pick], 0, cfg, baseline)
    st = fd.Study(shared, ci.NAME, cfg, gains)
    pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=0,
                      presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                      emax=cfg["pp_emax"], connections=shared.C)
    pp.W = torch.zeros(cfg["ca3_units"], X.shape[1])
    w = fd.recurrent_weights(torch.zeros_like(st.potentiated["rec"] * st.S), st.S, s["naive"], s["rec_ltp"])
    for g in (2.0, 16.0, 128.0, 1024.0, 16384.0):
        gains["ca3_recall"][ci.NAME]["gain"] = g
        row = {"gain": g}
        for arm in ("no_dg", "intact"):
            with s2.context(phase="recall", ls=0, row=0):
                _, final, _, _ = fd.recall(SimpleNamespace(pp=pp), X[pick], ci.NAME, st, arm, w)
            row[arm] = final.sum(1).mean().item()
        out["rows"].append(row)
        print(json.dumps(row), flush=True)
out["seconds"] = time.time() - t0
print(json.dumps(out))
