"""E16: vision-code lure overlap that gives layer II 0.352 (E12's need with
picture-specific depression at delta 0.44, results/e12_lure_overlap_solve.md
section 5), by E12's threshold map at the picture_lo shares. Prints only."""
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
spec = importlib.util.spec_from_file_location("e12lo", REPO / "scripts" / "e12_lure_overlap_solve.py")
lo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lo)
n = json.loads((REPO / "results" / "e16_needed_input_overlap.json").read_text())
s1, s2 = n["shares"]
for t in (0.344, 0.352, 0.360):
    print(t, round(lo.inverse(lo.inverse(t, s2), s1), 4))
