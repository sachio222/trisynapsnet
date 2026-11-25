"""E31 tables from results/e31_scores.json: every rule side by side.

    python scripts/e31_tables.py            # results/e31_tables.md and results/e31_tables.json
"""

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RESULTS = REPO / "results"
ENDS = (("low", "a", "Low, 200 ms"), ("low", "b", "Low, 2 s"), ("high", "a", "High, 200 ms"), ("high", "b", "High, 2 s"))
READOUTS = ("p1", "p2", "p3")
RULES = (("a1", "a1 summed strength"), ("a2", "a2 summed strength, hippocampus for similar"),
         ("b fam", "b recall-to-reject veto, fam anchor"), ("b comb", "b, combined anchor"),
         ("B fam", "B recall first, fam anchor"), ("B comb", "B, combined anchor"),
         ("A fam", "A = c, fam anchor"), ("A comb", "A = c, combined anchor"))
MEASURES = ("rec", "ldi", "lure old", "foil old", "repeat old", "slope", "slope within level")


def keys_of(cells, n, w):
    return [k for k in cells if k.startswith(n + "_") and "_w{}_".format(w) in k]


def rng(cells, ks, r, rc, m):
    v = [cells[k][r][rc][m]["mean"] for k in ks]
    return min(v), max(v)


def fmt(lo, hi, d=3):
    f = "{:." + str(d) + "f}"
    return f.format(lo) if abs(hi - lo) < 0.5 * 10 ** -d else "{} to {}".format(f.format(lo), f.format(hi))


def verdict(q):
    """Quintile verdict (protocol addition of 2026-11-24): q = p(old) for Q1 (most similar) to Q5."""
    d = [q[i + 1] - q[i] for i in range(4)]
    if max(d) <= 0.005 and q[0] - q[4] > 0.02:
        return "falls"
    if min(d[1:]) >= -0.005 and q[4] - q[1] > 0.02:
        return "falls at Q1, then rises" if q[0] - q[1] > 0.02 else "rises"
    return "flat"


def direction(cells, ks, r, rc):
    v = [verdict([cells[k][r][rc]["lure old Q{}".format(j)]["mean"] for j in range(1, 6)]) for k in ks]
    out = []
    for name in ("falls", "rises", "falls at Q1, then rises", "flat"):
        if v.count(name):
            out.append("{} {}/{}".format(name, v.count(name), len(v)))
    return ", ".join(out)


def main():
    sc = json.loads((RESULTS / "e31_scores.json").read_text())
    cells = sc["cells"]
    out, L = {}, ["# E31 tables: combination rules side by side", "",
                  "Built by `scripts/e31_tables.py` from `results/e31_scores.json`. Means over evaluation seeds "
                  "300 to 309; each cell gives the range over response share, lure transfer and decrementing share "
                  "(8 settings). Criteria from background foils, seeds 0 to 9. Slope: least-squares slope of each "
                  "lure's p(old) on its cosine similarity to its studied source in the vision code (positive = "
                  "fewer old answers to less similar lures, people's direction). Quintiles Q1 (most similar) to Q5 "
                  "use edges {} from the lures' own similarities.".format(
                      ", ".join("{:.3f}".format(x) for x in sc["quintile_edges"])), "",
                  "Rule B at the familiarity anchor and the hippocampus-removed arm reproduce E30's ten-seed scores "
                  "to {:.1g}; rules A and c agree to {:.1g}.".format(sc["reproduction_e30_largest_difference"],
                                                                      sc["a_c_largest_difference"]), ""]
    L += ["## Intact model against people", "",
          "| Noise end, window | Readout | Rule | REC | LDI | p(old \\| lure) | p(old \\| foil) | slope | direction |",
          "|---|---|---|---|---|---|---|---|---|",
          "| People (Stark 2013) | | | 0.786 | 0.360 | 0.403 | 0.026 | | falls |"]
    first = next(iter(cells.values()))["p1"]["hippocampus alone"]
    L.append("| Perirhinal stage removed | | | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {} |".format(
        first["rec"]["mean"], first["ldi"]["mean"], first["lure old"]["mean"], first["foil old"]["mean"],
        first["slope"]["mean"], verdict([first["lure old Q{}".format(j)]["mean"] for j in range(1, 6)])))
    for n, w, name in ENDS:
        ks = keys_of(cells, n, w)
        for r in READOUTS:
            for rc, label in RULES:
                row = {m: rng(cells, ks, r, rc, m) for m in MEASURES}
                for q in range(1, 6):
                    row["Q{}".format(q)] = rng(cells, ks, r, rc, "lure old Q{}".format(q))
                for c in range(1, 6):
                    row["C{}".format(c)] = rng(cells, ks, r, rc, "lure old C{}".format(c))
                out.setdefault(name, {}).setdefault(r, {})[rc] = row
                L.append("| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
                    name, r.upper(), label, fmt(*row["rec"]), fmt(*row["ldi"]), fmt(*row["lure old"]),
                    fmt(*row["foil old"]), fmt(*row["slope"], d=2), direction(cells, ks, r, rc)))
    L += ["", "## p(old | lure) by similarity quintile, intact", "",
          "| Noise end, window | Readout | Rule | Q1 (most similar) | Q2 | Q3 | Q4 | Q5 (least) | slope within lure level |",
          "|---|---|---|---|---|---|---|---|---|"]
    q0 = [first["lure old Q{}".format(q)]["mean"] for q in range(1, 6)]
    L.append("| Perirhinal stage removed | | | " + " | ".join("{:.3f}".format(x) for x in q0) +
             " | {:.2f} |".format(first["slope within level"]["mean"]))
    for n, w, name in ENDS:
        for r in READOUTS:
            for rc, label in RULES:
                row = out[name][r][rc]
                L.append("| {} | {} | {} | {} | {} |".format(name, r.upper(), label, " | ".join(
                    fmt(*row["Q{}".format(q)]) for q in range(1, 6)), fmt(*row["slope within level"], d=2)))
    L += ["", "## Hippocampus removed against the patients (identical under every rule)", "",
          "| Noise end, window | Readout | Criterion | p(old \\| repeat) | p(old \\| lure) | p(old \\| foil) |",
          "|---|---|---|---|---|---|", "| Patients (Kirwan 2012) | | | 0.80 | 0.54 | 0.28 |"]
    for n, w, name in ENDS:
        ks = keys_of(cells, n, w)
        for r in READOUTS:
            for rc, crit in (("removed 0.026", "0.026"), ("removed 0.28", "0.28")):
                row = {m: rng(cells, ks, r, rc, m) for m in ("repeat old", "lure old", "foil old")}
                out[name][r][rc] = row
                L.append("| {} | {} | {} | {} | {} | {} |".format(name, r.upper(), crit, fmt(*row["repeat old"]),
                                                                fmt(*row["lure old"]), fmt(*row["foil old"])))
    L += ["", "## Lesion contrast: intact minus hippocampus removed, p(old | lure), familiarity anchor 0.026", "",
          "Kirwan 2012 (objects): controls 0.46, patients 0.54, so removing the hippocampus raises p(old | lure) "
          "(intact minus removed negative); on both stimulus types 0.37 and 0.38, no difference. Consistent: within 0.08.", "",
          "| Noise end, window | Readout | a1 | a2 | b | B | A = c |", "|---|---|---|---|---|---|---|"]
    for n, w, name in ENDS:
        ks = keys_of(cells, n, w)
        for r in READOUTS:
            vals = []
            for rc in ("a1", "a2", "b fam", "B fam", "A fam"):
                d = [cells[k][r][rc]["lure old"]["mean"] - cells[k][r]["removed 0.026"]["lure old"]["mean"] for k in ks]
                out[name][r]["contrast " + rc] = (min(d), max(d))
                txt = "{:+.3f} to {:+.3f}".format(min(d), max(d)) if max(d) - min(d) >= 0.0005 else "{:+.3f}".format(min(d))
                band = sum(abs(x) <= 0.08 for x in d)
                vals.append("{} ({}/{} within 0.08)".format(txt, band, len(d)))
            L.append("| {} | {} | {} |".format(name, r.upper(), " | ".join(vals)))
    (RESULTS / "e31_tables.md").write_text("\n".join(L) + "\n")
    (RESULTS / "e31_tables.json").write_text(json.dumps(out, indent=1))
    print("wrote results/e31_tables.md")


if __name__ == "__main__":
    main()
