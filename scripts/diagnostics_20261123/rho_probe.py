"""Unscored probe for the twenty-first amendment: the twentieth amendment's setting (nineteenth
amendment's cell, plateau share 0.09, entorhinal share kept 0.36) with the cortical feedforward
inhibition at rho RHO (x 0.68 at recall), recall only, 64 whole cues of list 0 of background seed 0,
no potentiation, dentate input off and on, at six feedback inhibition gains; mean cells active.

    python scripts/diagnostics_20261123/rho_probe.py RHO E [GAIN ...]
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
RHO, E = float(sys.argv[1]), float(sys.argv[2])
GAINS = [float(x) for x in sys.argv[3:]] or [0.0, 0.25, 2.0, 16.0, 128.0, 16384.0]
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
s = ci.settings("built", pl.BASE_F)
out = {"rho": RHO, "recall_factor": ci.RECALL_REDUCTION, "E": E, "rows": []}
t0 = time.time()
with pl.plateau_rule(0.09), ci.rules(s, RHO, ci.RECALL_REDUCTION), s2.spiking2(**de.CELL), \
        de.dentate_events(E):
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
    for g in GAINS:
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
