"""Measured state of every node of the model, from each saved run's per-item files.

For every family of saved evaluation lists, the mean of each measurement over
repeats, lures and foils, by node: entorhinal input, DG, CA3 at study, CA3 at
recall (intact and each lesion arm saved), the DG support signal, CA1's signal,
and the answers where a score file exists. Writes results/node_panels.json and
docs/node_panels.md. No model run.

    python -I scripts/node_panel.py
"""
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
FAMILIES = [  # panel id, model state, files, what the run was
    ("N10", "S10", "e10_evaluation_n128_d1_cand_p0.30", "E10 candidate cand_p0.30 on drawings (evaluation seeds)"),
    ("N12", "S11, measured entorhinal layer", "e12_evaluation_e12_lec_picture", "E12 measured entorhinal layer, two settings"),
    ("N34", "S34", "e34_evaluation", "E34 evaluation lists (80 per condition)"),
    ("N37", "S37", "e37_evaluation", "E37 evaluation lists"),
    ("N38", "S38", "e38_evaluation", "E38 evaluation lists"),
    ("N47", "S47", "e47_evaluation", "E47 evaluation lists"),
    ("N52", "S52", "e52_evaluation", "E52 and E53 evaluation lists (unseen, 80 per condition)"),
    ("N54", "S52, half of DG removed", "e54_evaluation", "E54 evaluation lists (8 per condition)"),
    ("N71", "S52, background input", "e71_evaluation", "E71 evaluation lists with background input (80 per condition)"),
]
T = {0: "repeat", 1: "lure", 2: "foil", 3: "close lure"}


def by_type(lists, get):
    out = {}
    for t, nm in T.items():
        v = [x for L in lists for x, ty in zip(get(L), L["types"]) if ty == t and x is not None and x == x and x != -1]
        out[nm] = round(mean(v), 3) if v else None
    return out


def scalar(lists, get):
    v = [get(L) for L in lists]
    v = [x for x in v if x is not None]
    return round(mean(v), 3) if v else None


def adapt(d):
    """Lists in the E34-on layout from an E8-to-E12 file (per_seed, signal, similarity)."""
    if "lists" in d:
        return d["lists"]
    out = []
    for seed, s in d["per_seed"].items():
        L = {"types": s["types"]}
        if "similarity" in s:
            L["input_phi"] = s["similarity"]
        if "dg_cells" in s:
            L["dg"] = {"cells": s["dg_cells"], "phi_paired": s.get("dg_paired_overlap", [None] * len(s["types"]))}
        if "ca3" in s:
            L["ca3"] = {a: {k: v for k, v in c.items() if k in ("final_cells", "paired_overlap", "best_overlap")} for a, c in s["ca3"].items()}
        if "signal" in s and "r1" in s["signal"]:
            L["r1"] = s["signal"]["r1"]
        out.append(L)
    return out


def panel(lists):
    L0 = lists[0]
    rows = []
    add = lambda node, what, val: rows.append({"node": node, "measurement": what, **(val if isinstance(val, dict) else {"value": val})})
    if "input_phi" in L0:
        add("Input", "Similarity to the studied picture (phi)", by_type(lists, lambda L: L["input_phi"]))
    if "input_unrelated" in L0:
        add("Input", "Overlap between unrelated pictures", scalar(lists, lambda L: L["input_unrelated"]))
    if "T" in L0:
        add("Input", "Lure keep (share of the source's code kept)", by_type(lists, lambda L: L["T"]))
    if "dg" in L0 and isinstance(L0["dg"], dict) and "cells" in L0["dg"]:
        add("DG", "Granule cells active", by_type(lists, lambda L: L["dg"]["cells"]))
        add("DG", "Similarity to the source's DG pattern (phi)", by_type(lists, lambda L: L["dg"]["phi_paired"]))
    if "dg" in L0 and "alive" in L0["dg"]:
        add("DG", "Granule cells left", scalar(lists, lambda L: L["dg"]["alive"]))
        add("DG", "Granule cells active per item", scalar(lists, lambda L: L["dg"]["active_test"]))
    if "study" in L0:
        for k, what in (("stored_cells_mean", "Cells per stored pattern"), ("potentiated_recurrent_share", "Share of recurrent pairs potentiated"),
                        ("potentiated_perforant_share", "Share of perforant synapses potentiated"), ("overlap_ratio", "Overlap ratio between stored patterns")):
            if k in L0["study"]:
                add("CA3 at study", what, scalar(lists, lambda L, k=k: L["study"][k]))
    arms = L0.get("ca3", {})
    for arm in arms:
        nm = "CA3 at recall, " + arm.replace("_", " ")
        a = arms[arm]
        if "final_cells" in a:
            add(nm, "Cells firing at the end of the window", by_type(lists, lambda L, arm=arm: L["ca3"][arm]["final_cells"]))
        if "paired_overlap" in a and a["paired_overlap"]:
            add(nm, "Overlap with the source's stored pattern", by_type(lists, lambda L, arm=arm: L["ca3"][arm]["paired_overlap"]))
        if "best_overlap" in a:
            add(nm, "Retrieval strength B (best overlap with any stored pattern)", by_type(lists, lambda L, arm=arm: L["ca3"][arm]["best_overlap"]))
        if "phi_paired" in a:
            add(nm, "Similarity to the source's CA3 response (phi)", by_type(lists, lambda L, arm=arm: L["ca3"][arm]["phi_paired"]))
    for arm in ("intact", "no_dg"):
        if arm in L0 and isinstance(L0[arm], dict):
            nm = "CA3 at recall, " + arm.replace("_", " ")
            add(nm, "Retrieval strength B (best overlap with any stored pattern)", by_type(lists, lambda L, arm=arm: L[arm]["best_overlap"]))
            add("DG support signal, " + arm.replace("_", " "), "Potentiated share of connected pairs among the selected cells", by_type(lists, lambda L, arm=arm: L[arm]["support"]))
            if "f" in L0[arm]:
                add("DG support signal, " + arm.replace("_", " "), "Share of selected cells in the source's pattern", by_type(lists, lambda L, arm=arm: L[arm]["f"]))
    for arm in L0.get("r1", {}):
        add("CA1 signal R1, " + arm.replace("_", " "), "Match between the test code and CA1's returned code", by_type(lists, lambda L, arm=arm: L["r1"][arm]))
    return rows


def answers(pid, cond):
    files = {"N52": ["e52_scores.json", "e53_scores.json"], "N54": ["e54_scores.json"], "N71": ["e71_scores.json"]}.get(pid, [])
    out = []
    for f in files:
        d = json.loads((RES / f).read_text())
        if cond not in d:
            continue
        c = d[cond]
        if pid == "N71":
            for arm in ("intact", "no_dg"):
                for nm in ("repeat", "lure", "foil"):
                    out.append({"node": "Answers, " + arm.replace("_", " "), "measurement": nm + " old / similar / new", "value": c[arm][nm]})
            continue
        if pid == "N54":
            for nm in ("repeat", "lure", "foil"):
                out.append({"node": "Answers, intact criteria", "measurement": nm + " old / similar / new", "value": c["intact_criteria"][nm]})
        else:
            for arm in ("intact", "no_dg"):
                for nm in ("repeat", "lure", "foil"):
                    out.append({"node": "Answers, " + arm.replace("_", " "), "measurement": nm + " old / similar / new", "value": c[arm]["proportional"][nm]})
    return out


def fmt(v):
    if v is None:
        return ""
    if isinstance(v, list):
        return " / ".join("{:.2f}".format(x) for x in v)
    return "{:.3g}".format(v) if isinstance(v, float) else str(v)


res, md = {}, ["# Node panels: the measured state of every node in each saved run", "",
               "Generated by `scripts/node_panel.py` from the per-item result files; do not edit by hand. Each panel is the model's measured state in one run: means over repeats, lures and foils, by node. The tracker (`docs/tracker.md`) points to these panels for what the model was like when an attempt was made, and for what an attempt produced where it saved per-item data. Settings of each state are in the tracker's Model states table.", ""]
for pid, state, stem, what in FAMILIES:
    files = sorted(RES.glob(stem + "_u*.json")) or sorted(RES.glob(stem + "*.json"))
    if not files:
        continue
    md += ["## {} · state {} · {}".format(pid, state, what), ""]
    res[pid] = {"state": state, "conditions": {}}
    for f in files:
        cond = f.stem[len(stem):].lstrip("_")
        d = json.loads(f.read_text())
        lists = adapt(d)
        rows = panel(lists) + answers(pid, cond)
        close = any(3 in L["types"] for L in lists)
        res[pid]["conditions"][cond] = {"file": str(f.relative_to(ROOT)), "lists": len(lists), "rows": rows}
        md += ["### {} ({} {}, `{}`)".format(cond or "all", len(lists), "seeds" if "per_seed" in d else "lists", f.relative_to(ROOT)), "",
               "| Node | Measurement | Repeat | Lure | Foil |" + (" Close lure |" if close else ""), "|---|---|---|---|---|" + ("---|" if close else "")]
        for r in rows:
            if "value" in r:
                md.append("| {} | {} | {} | | |".format(r["node"], r["measurement"], fmt(r["value"])))
            else:
                md.append("| {} | {} | {} | {} | {} |".format(r["node"], r["measurement"], fmt(r.get("repeat")), fmt(r.get("lure")), fmt(r.get("foil"))) + (" {} |".format(fmt(r.get("close lure"))) if close else ""))
        md.append("")
(RES / "node_panels.json").write_text(json.dumps(res, indent=1))
(ROOT / "docs" / "node_panels.md").write_text("\n".join(md) + "\n")
print({k: list(v["conditions"]) for k, v in res.items()})
