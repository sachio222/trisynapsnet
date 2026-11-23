"""Unscored cost probe for the nineteenth amendment: the study of list 0 of background seed 0 at four
feedback inhibition gains, for one point of scripts/e10_spiking2.py (cells stored per drawing and
seconds per pass).

    python scripts/diagnostics_20261123/gain_probe.py 0
"""
import importlib.util
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
point = int(sys.argv[1])
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("s2", REPO / "scripts" / "e10_spiking2.py")
s2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s2)
fd, ci, pl, sw, bh, rc = s2.fd, s2.ci, s2.pl, s2.sw, s2.bh, s2.rc

torch.set_num_threads(2)
s2.fit_rate_rule()
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
ttp, p, share, draw, af = s2.POINTS[point]
s = ci.settings("built", pl.BASE_F)
with pl.plateau_rule(p), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), \
        s2.spiking2(ttp_ms=ttp, draw=draw, athorny=af):
    gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, share)) for sd in s2.GAIN_SEEDS[:1]], cfg)
    with sw.sweep_rules(s):
        parts = sw.dt.sc.study_parts_of(sw.NAME, cfg, gin, base)
        batches = fd.batches_of(parts, len(gin))
        for g in (2.0, 64.0, 2048.0, 16384.0):
            t0 = time.time()
            res = fd.run_batches(batches, s, g, None, sw.NAME)
            cells = res[0][0].sum(dim=2).float()
            print("gain {:g}: mean {:.1f} cells (first 8 drawings {}), {:.0f} s".format(
                g, cells.mean().item(), cells[0, :8].int().tolist(), time.time() - t0), flush=True)
