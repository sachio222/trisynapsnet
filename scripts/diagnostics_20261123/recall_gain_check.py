"""Unscored end-to-end check of scripts/e10_recall_gain.py on one gain list (list 0 of background seed
0), the twenty-second amendment's setting at recurrent potentiation 1.78: the recall gain set on the
learned recall circuit (the recall phase is set by ci.rules' fd.recall), with the study at the study gain the twentieth amendment reached (16,384).

    python scripts/diagnostics_20261123/recall_gain_check.py
"""
import importlib.util
import json
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("de", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(spec)
spec.loader.exec_module(de)
spec2 = importlib.util.spec_from_file_location("rg", REPO / "scripts" / "e10_recall_gain.py")
rg = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(rg)
s2, fd, ci, pl, sw, bh, rc = de.s2, de.fd, de.ci, de.pl, de.sw, de.bh, de.rc
from trisynapsnet.eval import ca1space  # noqa: E402

torch.set_num_threads(2)
s2.fit_rate_rule()
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
s = dict(ci.settings("built", pl.BASE_F), rec_ltp=1.78)
t0 = time.time()
with pl.plateau_rule(0.09), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), s2.spiking2(**de.CELL), \
        de.dentate_events(0.01):
    gains = json.loads(json.dumps(base))
    gains["ca3"][ci.NAME] = {"gain": 16384.0}
    out = rg.set_recall_gain({0: sw.study_codes(codes, 0, de.SHARE)}, cfg, gains, ci.NAME, baseline, 68.0,
                             lambda ls: s2.context(phase="recall", ls=ls, row=0))
out["seconds"] = time.time() - t0
print(json.dumps(out))
