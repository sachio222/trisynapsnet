"""Unscored cost probe for the twentieth amendment: the study of list 0 of background seed 0 at four
feedback inhibition gains, at both ends of E (active mossy inputs per thorny cell per event), plateau
share 0.09: cells stored per drawing, seconds per pass, and the realised inputs per event.

    python scripts/diagnostics_20261123/dentate_probe.py > results/diagnostics_20261123/dentate_probe.txt
"""
import importlib.util
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("de", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(spec)
spec.loader.exec_module(de)
s2, fd, ci, pl, sw = de.s2, de.fd, de.ci, de.pl, de.sw
bh, rc = de.bh, de.rc

torch.set_num_threads(2)
s2.fit_rate_rule()
cfg = rc.scaled_model(rc.DENOMINATOR)
base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
codes = bh.Codes(bh.encode_split("background"))
s = ci.settings("built", pl.BASE_F)
for E in de.E_ENDS:
    for v in de.STATS.values():
        v.clear()
    with pl.plateau_rule(0.09), ci.rules(s, ci.RHO_AT_REST, ci.RECALL_REDUCTION), \
            s2.spiking2(**de.CELL), de.dentate_events(E):
        gin = sw.list_inputs([(sd, sw.study_codes(codes, sd, de.SHARE)) for sd in de.GAIN_SEEDS[:1]], cfg)
        with sw.sweep_rules(s):
            parts = sw.dt.sc.study_parts_of(sw.NAME, cfg, gin, base)
            print("E {}: realised {}".format(E, de.summary()), flush=True)
            batches = fd.batches_of(parts, len(gin))
            for g in (2.0, 64.0, 2048.0, 16384.0):
                t0 = time.time()
                res = fd.run_batches(batches, s, g, None, sw.NAME)
                cells = res[0][0].sum(dim=2).float()
                print("E {} gain {:g}: mean {:.1f} cells (first 8 drawings {}), {:.0f} s".format(
                    E, g, cells.mean().item(), cells[0, :8].int().tolist(), time.time() - t0), flush=True)
