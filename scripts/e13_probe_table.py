"""E13 step 3 table (docs/e13_protocol.md, items 13 to 15): every probe in
results/logs/e13_probe_*.json beside the baseline probe and the stop rules.

Writes results/e13_probes.json (the probe files merged) and prints the rows;
the reader-facing table is written into results/e13_probes.md by hand from
this output.
"""

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LOGS = REPO / "results" / "logs"
OUT = REPO / "results" / "e13_probes.json"
NEED = {"M2": 1.69, "M3": 2.83, "M4": 1.13}
BAND = 0.30


def verdict(r, base):
    ok = (r["M2"] >= NEED["M2"] - BAND and r["M4"] >= NEED["M4"] - BAND and r["M3"] >= 0.8 * base["M3"])
    moved = abs(r["M2"] - base["M2"]) >= 0.10
    return {"passes_item_14": ok, "moves_M2_by_0.10": moved}


def main():
    probes = {}
    for f in sorted(LOGS.glob("e13_probe_*.json")):
        d = json.loads(f.read_text())
        probes[d["variant"]] = d
    base = probes.get("base")
    rows = []
    for name, r in probes.items():
        v = verdict(r, base) if base else {}
        r["verdict"] = v
        c = r["completion"]
        rows.append("| {} | {:.3g} | {} | {:.1f} | {:.3f} | {:.3f} | {:.2f} | {:.2f} | {:.2f} | {:.2f} | {} |".format(
            name, r["study_gain"]["gain"], "{:.3g}".format(r["recall_gain"]["gain"]) if r["recall_gain"] else "-",
            r["cells"]["repeat"], c["repeat_median"], c["by_level"][0], c["C1_norm"], r["M2"], r["M3"], r["M4"],
            "pass" if v.get("passes_item_14") else ("moves" if v.get("moves_M2_by_0.10") else "no")))
    OUT.write_text(json.dumps({"need": NEED, "band": BAND, "probes": probes}, indent=1, default=str))
    print("| probe | study gain | recall gain | cells at recall (repeats) | completion, median repeat | C1 | "
          "C1 normalised | M2 | M3 | M4 | item 14 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
