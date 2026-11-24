"""E13 step 1 (docs/e13_protocol.md, items 4 to 8): recorded CA3 completion
beside the model's at the same input change. Arithmetic only.

Recorded values: results/source_data/e12_sources.json (group ca3_completion)
and results/source_data/e13_sources_inputs.json. Model curve:
results/e13_model_curve.json (normalised CA3 completion against normalised
vision-code overlap, closer and other-drawer lures of E10's evaluation lists,
with repeats at 1, 1). The model's value at an input is read by linear
interpolation between bin means.

Normalised value = (changed - unrelated) / (same - unrelated), in each
study's own measure. Writes results/e13_matched_input.json.
"""

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CURVE = json.loads((REPO / "results" / "e13_model_curve.json").read_text())
OUT = REPO / "results" / "e13_matched_input.json"


def norm(changed, unrelated, same):
    return (changed - unrelated) / (same - unrelated)


def model_at(x):
    pts = [(c["input_norm"], c["ca3_norm"]) for c in CURVE["curve"]] + [(1.0, 1.0)]
    pts.sort()
    if x <= pts[0][0]:
        return pts[0][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def input_for(y):
    """The normalised input at which the model's curve reaches y."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if model_at(mid) < y else (lo, mid)
    return (lo + hi) / 2


def main():
    rows = []
    # 1. Vazdarjanova and Guzowski 2004, Arc. CA3 A/A 0.81, A/B 0.02 (text); A/A' about 0.60 (Fig. 4a by
    #    eye, mean of read points 0.60, +-0.03). CA1 A/A 0.76, A/B 0.18 (text); A/A' 0.48 (read points).
    ca3 = norm(0.60, 0.02, 0.81)
    ca3_lo, ca3_hi = norm(0.57, 0.02, 0.81), norm(0.63, 0.02, 0.81)
    ca1 = norm(0.48, 0.18, 0.76)
    rows.append({"source": "Vazdarjanova and Guzowski 2004", "change": "altered box (A/A')", "measure": "Arc overlap",
                 "ca3_norm": ca3, "ca3_norm_range": [ca3_lo, ca3_hi],
                 "input_norm": None, "input_bounds": [0.0, 1.0], "input_note": "not recorded",
                 "proxy": "CA1 in the same rats", "proxy_input_norm": ca1, "model_at_proxy": model_at(ca1),
                 "model_input_needed": input_for(ca3),
                 "verdict": "model below record at the proxy input"})
    # 2. Cooper and colleagues 2022, Arc in the same rats: LEC layer II 'around 0.4' for object pairs at
    #    70% against 90% overlap; CA3 not different from LEC (text). Unrelated LEC layer II: 0.31 to 0.36
    #    (two environments, Maurer 2017 and Cooper 2022 bars; E10 protocol). LEC A/A not recorded (<= 1).
    #    CA3 same and unrelated taken from Vazdarjanova and Guzowski 2004 (0.81, 0.02): another study.
    ca3c = norm(0.40, 0.02, 0.81)
    inp_hi = norm(0.40, 0.31, 1.0)        # largest input change allowed with LEC A/A at most 1
    inp_lo = norm(0.40, 0.36, 1.0)
    # the LEC A/A at which the model's curve would match: input_for(ca3c) = (0.4 - u) / (A - u)
    need = input_for(ca3c)
    rows.append({"source": "Cooper and colleagues 2022", "change": "objects 70% against 90% alike, same track",
                 "measure": "Arc overlap (LEC layer II, all cells); CA3 'not different' from LEC",
                 "ca3_norm": ca3c, "input_norm": None, "input_bounds": [0.0, inp_hi],
                 "input_note": "LEC A/A not recorded; with A/A at most 1 the normalised input is {:.2f} to {:.2f}"
                 .format(inp_lo, inp_hi),
                 "model_at_input_upper_bound": model_at(inp_hi), "model_input_needed": need,
                 "lec_same_needed_for_match": [0.31 + 0.09 / need, 0.36 + 0.04 / need],
                 "verdict": "model below record unless LEC's own A/A overlap is below the value in "
                            "lec_same_needed_for_match"})
    # 3. Lee and colleagues 2004, Neunuebel and Knierim 2014, Neunuebel and colleagues 2013: double rotation.
    #    Share of cells whose fields follow the local cues: CA3 221/429 (Lee) and 101/329 (Neunuebel 2014);
    #    DG 36/186; LEC 8/87 and MEC 14/148 (Neunuebel 2013). Counts, not overlaps.
    rows.append({"source": "Lee and colleagues 2004; Neunuebel and Knierim 2014; Neunuebel and colleagues 2013",
                 "change": "local and global cues rotated apart by 45 to 180 degrees",
                 "measure": "share of cells whose field follows the local cues",
                 "ca3": [221 / 429, 101 / 329], "dg": 36 / 186, "lec": 8 / 87, "mec": 14 / 148,
                 "verdict": "CA3 follows the local frame in 3 to 5 times the share of its entorhinal inputs and "
                            "1.6 to 2.7 times DG's; a share of cells, not an overlap, so no model value"})
    # 4. Leutgeb and colleagues 2005 (Science, Table 1): median population-vector r. MEC grid maps unchanged
    #    under these box changes (Leutgeb and Moser 2007; Fyhn 2007 abstract; secondary).
    for name, c3, c1 in (("black against white box", 0.58, 0.73), ("circle against square box", 0.24, 0.57)):
        a, b = norm(c3, -0.03, 0.91), norm(c1, 0.25, 0.83)
        rows.append({"source": "Leutgeb and colleagues 2005, Science", "change": name,
                     "measure": "population-vector r (rates of all cells)", "ca3_norm": a,
                     "input_norm": None, "input_note": "MEC grid maps reported unchanged (secondary)",
                     "proxy": "CA1 in the same rats", "proxy_input_norm": b, "model_at_proxy": model_at(b),
                     "verdict": "recorded CA3 changes more than CA1; the model at the proxy input is above the "
                                "record; the change is in rates, which the model's 0/1 states do not carry"})
    # 5. Leutgeb and colleagues 2005, Neuron: morph square to circle. CA3 PV r 0.91 (shape 1 vs 2) to 0.50
    #    (1 vs 7) 'in approximately equal steps'; CA1 'approximately linear'.
    rows.append({"source": "Leutgeb and colleagues 2005, Neuron", "change": "box morphed square to circle in steps",
                 "measure": "population-vector r", "ca3_shape1_vs_7": 0.50,
                 "verdict": "CA3 changes in about equal steps with the morph, without a jump, like the model's "
                            "near-linear curve"})
    out = {"model_curve": CURVE["curve"], "rows": rows}
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
