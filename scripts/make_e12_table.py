"""E12 tables: checks K1 and K2 on evaluation lists, and the scored cells
(docs/e12_protocol.md) for each end that passed the probe.

    python scripts/make_e12_table.py            # results/e12_scores.json and results/e12_tables.md
    python scripts/make_e12_table.py --checks   # K1 and K2 only (results/e12_checks.json)

Inputs per end: results/e12_{background,evaluation}_e12_lec_<end>.json (the
hippocampus), results/e12_fam_{background,evaluation}_<end>.json (the
module), results/e12_eta_<end>.json. R1 thresholds are set on the
background file with E10's young-adult targets; the familiarity criterion
on the module's background file with E11's anchors. Scoring uses E11's
functions (scripts/make_e11_table.py) unchanged.
"""

import argparse
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RESULTS = REPO / "results"
RUN = _load("e12_run", "e12_run.py")
T10 = _load("make_e10_table", "make_e10_table.py")
T11 = _load("make_e11_table", "make_e11_table.py")
ENDS = ("picture_lo", "picture_hi", "cycle_lo", "cycle_hi")
# the protocol addition of 2026-11-24: event_lo and event_hi run as cycle_lo and
# cycle_hi; their overlap check K1 is the union of the paired picture end
NAMES = {"picture_lo": "picture_lo", "picture_hi": "picture_hi", "cycle_lo": "event_lo", "cycle_hi": "event_hi"}
UNION = {"cycle_lo": "picture_lo", "cycle_hi": "picture_hi"}
SETTING = RUN.SETTING


def files(end):
    c = RUN.condition(end)
    return {"hb": RESULTS / "e12_background_{}.json".format(c), "he": RESULTS / "e12_evaluation_{}.json".format(c),
            "fb": RESULTS / "e12_fam_background_{}.json".format(end),
            "fe": RESULTS / "e12_fam_evaluation_{}.json".format(end), "eta": RUN.eta_path(end)}


def complete(end):
    f = files(end)
    if not all(f[k].is_file() for k in f):
        return False
    return all(json.loads(f[k].read_text()).get("complete", True) for k in ("hb", "he"))


def hippo_cal(rec, name, edges):
    thr = {"r1": {}}
    for arm in ("intact", "ca1_partial"):
        thr["r1"][arm] = T10.E8C.thresholds(rec, "r1", arm, T10.YOUNG_TARGETS)
    return {"bin_edges": edges, "conditions": {name: {"thresholds": thr}}}


def aligned(fam, hip):
    for seed, v in fam["per_seed"].items():
        h = hip["per_seed"][seed]
        if v["types"] != h["types"] or v["paired"] != h["paired"] or v["level"] != h["level"]:
            raise SystemExit("seed {}: module items differ from the hippocampus's".format(seed))
    return True


def perforant_share(rec):
    vals = [s["potentiated_perforant_share"] for v in rec["per_seed"].values() for s in v["study"]]
    return sum(vals) / len(vals) if vals else float("nan")


def checks(end):
    """K1 and K2 on list 0 of every evaluation seed."""
    codes = bh.Codes(bh.encode_split("evaluation"))
    layers = RUN.Layers(end)
    rows = []
    for seed in range(300, 310):
        _, study, _ = fm.build("evaluation", seed, 0, codes)
        r = RUN.stage_report(layers, study, seed * 1000)
        L = layers.layer2(study, seed * 1000)
        per_cell = L.mean(dim=0)
        r["k2_share_of_drawings_per_cell"] = {"mean": per_cell.mean().item(), "sd": per_cell.std().item(),
                                              "cells_driven_by_none": (per_cell == 0).float().mean().item()}
        r["seed"] = seed
        rows.append(r)
        print(end, seed, json.dumps(r["layer2"]), flush=True)
    own = [r["layer2"]["score"] for r in rows]
    sc = own
    if end in UNION:
        # K1 for event_lo and event_hi: the picture-window union on the same lists
        sc = [r["layer2"]["score"] for r in checks(UNION[end])["rows"]]
    return {"rows": rows, "k1_scores": sc, "layer2_score": T11.summarise(own),
            "perirhinal_score": T11.summarise([r["perirhinal"]["score"] for r in rows]),
            "inside_all": all(0.07 <= s <= 0.19 for s in sc)}


def score_end(end):
    f = files(end)
    name = RUN.condition(end)
    hb, he = json.loads(f["hb"].read_text()), json.loads(f["he"].read_text())
    fb, fe = json.loads(f["fb"].read_text()), json.loads(f["fe"].read_text())
    # the module's background lists carry no closer lures (as in E11); only
    # the evaluation items must match the hippocampus's item for item
    aligned(fe, he)
    edges = json.loads(T10.E8B.E8_CALIBRATION.read_text())["bin_edges"]
    cal = hippo_cal(hb, name, edges)
    T11.HIPPO = name
    crit = T11.criteria(fb, [SETTING])
    eta = json.loads(f["eta"].read_text())
    phys_pass = abs(eta["drop"] - fm.SETTINGS[SETTING]["delta"]) < 0.01
    cells = {}
    for rule in fm.RULES:
        for anchor in fm.ANCHORS:
            for k in pr.READOUTS:
                key = "rule {}, {} anchor, {}".format(rule, anchor, k.upper())
                sc = {w: T11.score_cell(fe, he, cal, SETTING, k, anchor, rule, w, crit) for w in T11.SETS}
                cells[key] = {"scores": sc, "predictions": T11.predictions(sc["close"], phys_pass)}
    return {"calibration": cal, "criteria": crit, "eta": eta, "cells": cells,
            "perforant_potentiated_share_evaluation": perforant_share(he)}


def m(s, k):
    return s[k]["mean"], s[k]["std"]


def md(res):
    L = ["# E12 tables", "",
         "Built by `scripts/make_e12_table.py`. Evaluation seeds 300 to 309; means over seeds ± one standard "
         "deviation. People (Stark and colleagues 2013, ages 20 to 39): REC 0.786, LDI 0.360, p(old | lure) 0.403. "
         "E10's hippocampus alone with the vision code: REC 0.753, LDI 0.336, p(old | lure) 0.014.", ""]
    if "checks" in res:
        L += ["## Check K1: overlap on evaluation lists (list 0 of each seed)", "",
              "For event_lo and event_hi (run as cycle_lo and cycle_hi) the check is the union of the paired picture "
              "end; the per-event code's own overlap is the second column.", "",
              "| end | layer II overlap, per-event code | perirhinal overlap | K1 overlap | all inside 0.07 to 0.19 | "
              "share of drawings per cell, sd | cells no drawing drives |", "|---|---|---|---|---|---|---|"]
        for end, c in res["checks"].items():
            k2 = [r["k2_share_of_drawings_per_cell"] for r in c["rows"]]
            k1 = T11.summarise(c["k1_scores"])
            L.append("| {} | {:.3f} ± {:.3f} | {:.3f} ± {:.3f} | {:.3f} ± {:.3f} | {} | {:.3f} | {:.3f} |".format(
                NAMES[end], c["layer2_score"]["mean"], c["layer2_score"]["std"], c["perirhinal_score"]["mean"],
                c["perirhinal_score"]["std"], k1["mean"], k1["std"], "yes" if c["inside_all"] else "no",
                sum(x["sd"] for x in k2) / len(k2), sum(x["cells_driven_by_none"] for x in k2) / len(k2)))
        L.append("")
    for end, r in res.get("ends", {}).items():
        L += ["## {}: closer lures".format(end), "",
              "η {:.6g} (drop {:.4f}). Share of perforant synapses potentiated per list: {:.3f}.".format(
                  r["eta"]["eta"], r["eta"]["drop"], r["perforant_potentiated_share_evaluation"]), "",
              "| cell | arm | REC | LDI | p(old \\| lure) | p(similar \\| lure) | p(old \\| foil) | p(old \\| lure) C1 to C5 |",
              "|---|---|---|---|---|---|---|---|"]
        for key, cell in r["cells"].items():
            for arm in T11.ARMS:
                s = cell["scores"]["close"][arm]
                lv = ", ".join("{:.3f}".format(s["lure old L{}".format(j)]["mean"]) for j in range(1, 6))
                L.append("| {} | {} | {:.3f} ± {:.3f} | {:.3f} ± {:.3f} | {:.3f} ± {:.3f} | {:.3f} | {:.3f} | {} |".format(
                    key, T11.ARM_NAMES[arm], *m(s, "rec"), *m(s, "ldi"), *m(s, "lure old"), s["lure similar"]["mean"],
                    s["foil old"]["mean"], lv))
        L += ["", "### {}: predictions per cell (E11's H1 to H5 on closer lures)".format(end), "",
              "| cell | prediction | outcome | numbers |", "|---|---|---|---|"]
        for key, cell in r["cells"].items():
            for p, (v, t) in cell["predictions"].items():
                L.append("| {} | {} | {} | {} |".format(key, p, v, t))
        L += ["", "### {}: other-drawer lures, intact".format(end), "",
              "| cell | REC | LDI | p(old \\| lure) |", "|---|---|---|---|"]
        for key, cell in r["cells"].items():
            s = cell["scores"]["drawer"]["intact"]
            L.append("| {} | {:.3f} | {:.3f} | {:.3f} |".format(key, s["rec"]["mean"], s["ldi"]["mean"],
                                                               s["lure old"]["mean"]))
        L.append("")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--checks", action="store_true")
    args = ap.parse_args(argv)
    torch.set_num_threads(2)
    out_json = RESULTS / "e12_scores.json"
    res = json.loads(out_json.read_text()) if out_json.is_file() else {}
    if args.checks or "checks" not in res:
        res["checks"] = {end: checks(end) for end in ENDS if complete(end)}
        out_json.write_text(json.dumps(res))
    if not args.checks:
        res["ends"] = {NAMES[end]: score_end(end) for end in ENDS if complete(end)}
        out_json.write_text(json.dumps(res))
    (RESULTS / "e12_tables.md").write_text(md(res))
    print("Wrote results/e12_scores.json and results/e12_tables.md")


if __name__ == "__main__":
    main()
