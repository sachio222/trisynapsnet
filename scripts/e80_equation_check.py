"""E80 (docs/e80_protocol.md): does the binding equation predict when a memory holds itself?

The E79 network with no plateau split: every memory cell has each connected
input from its memory strengthened with probability f.

    python -I scripts/e80_equation_check.py
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e79_binding_scale as e79  # noqa: E402

NS, FS, A, DSTAR = (3400, 10000, 21500), (0.38, 0.5, 0.7, 0.94), 0.02, 4.61
OUT = e79.REPO / "results" / "e80_equation_check.json"


def t_for(h, d):
    lo, hi = -10.0, 40.0
    for _ in range(200):
        t = 0.5 * (lo + hi)
        lo, hi = (t, hi) if (1 - A) * e79.Q(t) + A * e79.Q(t - d * h) > A else (lo, t)
    return t


def held(d, h0, rounds=60):
    h = h0
    for _ in range(rounds):
        h = e79.Q(t_for(h, d) - d * h)
    return h


def main():
    e79.PS, e79.FS = (0.0,), FS
    rows = []
    for N in NS:
        for r in e79.run(N):
            d_eq = 5.8 * r["f"] * math.sqrt(N / 3400)
            r["d_equation"] = round(d_eq, 2)
            r["held_predicted"] = round(held(d_eq, 1.0), 3)
            r["held_predicted_at_measured_d"] = round(held(r["dn"], 1.0), 3)
            r["edge"] = abs(r["dn"] - DSTAR) <= 0.5
            r.pop("predicted", None)
            rows.append(r)
    OUT.write_text(json.dumps({"rows": rows}, indent=1))
    for r in rows:
        print(r["N"], r["f"], "d' measured", r["dn"], "equation", r["d_equation"], "held", r["full_held"], r["half_held"],
              "predicted", r["held_predicted"], "edge" if r["edge"] else "")


if __name__ == "__main__":
    main()
