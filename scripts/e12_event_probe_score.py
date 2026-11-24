"""Scores the E12 event probe (scripts/run_e12_probe.sh) for one end: R1
thresholds from the two background lists, the hippocampus alone on the two
evaluation lists (closer lures), and the stop rule of the protocol addition:
LDI below 0.25 stops the condition; 0.25 or above lets the full seeds run.

    python scripts/e12_event_probe_score.py cycle_lo
"""

import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

spec = importlib.util.spec_from_file_location("t12", REPO / "scripts" / "make_e12_table.py")
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
LOGS = REPO / "results" / "logs"
STOP_LDI = 0.25


def main(end):
    c = T.RUN.condition(end)
    hb = json.loads((LOGS / "e12_eventprobe_background_{}.json".format(c)).read_text())
    he = json.loads((LOGS / "e12_eventprobe_evaluation_{}.json".format(c)).read_text())
    edges = json.loads(T.T10.E8B.E8_CALIBRATION.read_text())["bin_edges"]
    cal = T.hippo_cal(hb, c, edges)
    thr = cal["conditions"][c]["thresholds"]["r1"]["intact"]
    out = {"end": end, "thresholds": thr, "lists": "background seed 0 lists 0-1; evaluation seed 300 lists 0-1"}
    for which in ("close", "drawer"):
        hi = he["per_seed"]["300"]
        types, bins, keep = T.T11.lure_set(hi["types"], hi["level"], hi["similarity"], which, edges)
        P = T.T11.answers(hi, None, "no_perirhinal", thr, None, "A")
        r = T.T11.flat(T.T11.rates_from(P, types, bins, keep))
        out[which] = {k: r[k] for k in ("rec", "ldi", "lure old", "lure similar", "foil similar", "foil old",
                                        "repeat old")}
    out["perforant_potentiated_share"] = T.perforant_share(hb)
    out["stop"] = out["close"]["ldi"] < STOP_LDI
    (REPO / "results" / "e12_event_probe_{}.json".format(end)).write_text(json.dumps(out, indent=1))
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
