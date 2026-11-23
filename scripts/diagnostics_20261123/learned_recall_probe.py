"""Unscored probe for the twenty-second amendment: the recall gain set on the recall circuit. One gain
list (list 0 of background seed 0, entorhinal share kept 0.36), the nineteenth amendment's cell,
E 0.01, rho 0.85 (x 0.68 at recall), plateau share P, the recurrent potentiation ratio LTP. The list is
studied at STUDY_GAIN, then its own learned network recalls the 64 whole cues of studied drawings,
dentate input on and off, at several recall gains: mean cells in the recall state, and the share of the
cue's own stored pattern among them.

    python scripts/diagnostics_20261123/learned_recall_probe.py LTP P STUDY_GAIN
"""
import importlib.util
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
LTP, P, STUDY_GAIN = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
spec = importlib.util.spec_from_file_location("de", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(spec)
spec.loader.exec_module(de)
s2, fd, ci, pl, sw, bh, rc = de.s2, de.fd, de.ci, de.pl, de.sw, de.bh, de.rc
from trisynapsnet.eval import ca1space  # noqa: E402

torch.set_num_threads(2)
s2.fit_rate_rule()
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
s = dict(ci.settings("built", pl.BASE_F), rec_ltp=LTP)
out = {"rec_ltp": LTP, "plateau": P, "study_gain": STUDY_GAIN, "rows": []}
t0 = time.time()
with pl.plateau_rule(P), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), s2.spiking2(**de.CELL), \
        de.dentate_events(0.01):
    X = sw.study_codes(codes, 0, de.SHARE)
    pick = torch.arange(0, X.shape[0], 2)[:sw.ITEMS]
    gains = json.loads(json.dumps(base))
    gains["ca3"][ci.NAME] = {"gain": STUDY_GAIN}
    gains.setdefault("ca3_recall", {})[ci.NAME] = {"gain": 1.0}
    shared = fd.Shared(X, X[pick], 0, cfg, baseline)
    st = fd.Study(shared, ci.NAME, cfg, gains)
    out["stored_cells"] = st.stored.sum(1).mean().item()
    pp = rc.Perforant(X.shape[1], cfg["ca3_units"], st.k, "willshaw", seed=0,
                      presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                      emax=cfg["pp_emax"], connections=shared.C)
    W = torch.zeros(cfg["ca3_units"], X.shape[1])
    W.scatter_(1, st.potentiated["idx"], st.potentiated["pp"])
    pp.W = W * shared.C.float()
    w = fd.recurrent_weights((st.potentiated["rec"] * st.S).clone(), st.S, s["naive"], s["rec_ltp"])
    Pm = st.stored[pick]
    for g in (0.5, 2.0, 8.0, 32.0, 128.0, 1024.0, 16384.0):
        gains["ca3_recall"][ci.NAME]["gain"] = g
        row = {"gain": g}
        for arm in ("intact", "no_dg"):
            with s2.context(phase="recall", ls=0, row=0):
                _, final, _, _ = fd.recall(SimpleNamespace(pp=pp), X[pick], ci.NAME, st, arm, w)
            row[arm] = final.sum(1).mean().item()
            row[arm + "_own_share_of_pattern"] = ((final * Pm).sum(1) / Pm.sum(1).clamp_min(1)).mean().item()
        out["rows"].append(row)
        print(json.dumps(row), flush=True)
out["seconds"] = time.time() - t0
print(json.dumps(out))
