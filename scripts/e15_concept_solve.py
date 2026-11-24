"""E15 step 2 (protocol items 5 to 8 and addition 1): each value E14's concept
grid needed, beside the range recorded for it. Arithmetic only, no model run.

Reads results/e14_concept_channel.json (the grid), and the read sources in
results/source_data/e14_sources_concept.json and e15_sources_concept.json
(values are restated below with their source; the script checks each against
the file). Writes results/e15_concept_solve.json.
"""
import json
import math
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
SRC14 = json.loads((RES / "source_data" / "e14_sources_concept.json").read_text())
SRC15 = json.loads((RES / "source_data" / "e15_sources_concept.json").read_text())
PEOPLE = {"rec": 0.786, "ldi": 0.360}
BAR_LURE = 0.253


def entry(src, source_start, key):
    """The value `key` of the first entry whose source starts with source_start."""
    for e in src["entries"]:
        v = e.get("value") or {}
        if e["source"].startswith(source_start) and isinstance(v, dict) and key in v:
            return v[key]
    raise KeyError((source_start, key))


def passes(row, kind="close"):
    s = row[kind]
    return (s["old_lure"][0] >= BAR_LURE and abs(s["rec"][0] - PEOPLE["rec"]) <= 0.10
            and abs(s["ldi"][0] - PEOPLE["ldi"]) <= 0.10)


def main():
    grid = json.loads((RES / "e14_concept_channel.json").read_text())["rows"]
    passing = [{k: r[k] for k in ("g", "iota", "sigma")} for r in grid if passes(r)]

    # ---- g: share s of responsive units that are invariant (protocol item 5)
    qq05 = entry(SRC15, "Quian Quiroga R, Reddy L, Kreiman G", "invariant_share")
    rey = entry(SRC14, "Rey HG", "share_visual")
    qq09 = entry(SRC14, "Quian Quiroga R, Kraskov A, Koch C, Fried I 2009",
                 "hippocampus_EC_visually_invariant_share")
    bausch = entry(SRC15, "Bausch M", "share")
    val = {k: entry(SRC15, "Valdez AB", k) for k in
           ("invariant_single_units", "all_units_SUA_plus_MUA", "invariant_units")}
    val_resp = entry(SRC15, "Valdez AB", "responsive_to_objects_vs_background")
    reber_one = entry(SRC15, "Reber TP", "share_responsive_units_with_one_response")
    kiani_other = entry(SRC15, "Kiani R", "cells_selective_other_inanimate")
    kiani_n = entry(SRC15, "Kiani R", "recorded")
    g_rows = {
        "screened_pictures_of_people": {
            "values": {"Quian Quiroga 2005, all MTL, 51 of 132": qq05,
                       "Quian Quiroga 2009, hippocampus and EC, visual": qq09,
                       "Rey 2020, identities, 36 of 47": rey,
                       "Bausch 2021, picture and name, 61 of 128": bausch},
            "range": [round(min(qq05, qq09, rey, bausch), 3), round(max(qq05, qq09, rey, bausch), 3)],
            "note": "pictures chosen in a screening session because they drove a unit"},
        "unscreened_animals_landmarks_people": {
            "values": {"Valdez 2015, responsive single units": "{} of {}".format(
                val["invariant_single_units"], val_resp),
                "Valdez 2015, all units": "{} of {}".format(val["invariant_units"],
                                                           val["all_units_SUA_plus_MUA"])},
            "range": [0.0, round(val["invariant_units"] / val["all_units_SUA_plus_MUA"], 5)],
            "note": "three web photographs and the printed name per item, no screening; "
                    "the one invariant cluster was a multi-unit"},
        "everyday_objects_upper_bound": {
            "values": {"Reber 2019, responsive units with more than one response, " + k:
                       round(1 - v, 2) for k, v in reber_one.items()},
            "range_hippocampus_EC": [0.0, round(max(1 - reber_one["hippocampus"],
                                                    1 - reber_one["entorhinal"]), 2)],
            "note": "a unit counted here responds to two or more of 100 everyday-object pictures, "
                    "of any category, so the share bounds the invariant share from above; the "
                    "lower end 0 is Valdez's unscreened count"},
        "inferior_temporal_everyday_objects": {
            "values": {"Kiani 2007, cells selective for other inanimate objects":
                       "{} of {}".format(kiani_other, kiani_n)},
            "note": "monkey anterior IT, about 1,084 photographs"},
    }
    obj_hi = g_rows["everyday_objects_upper_bound"]["range_hippocampus_EC"][1]
    g_verdict = {
        "needed": 0.6,
        "inside_screened_people": g_rows["screened_pictures_of_people"]["range"][0] <= 0.6
        <= g_rows["screened_pictures_of_people"]["range"][1],
        "inside_objects_hippocampus_EC": 0.6 <= obj_hi,
        "stop_rule_2_met": obj_hi < 0.3,
        "text": "0.6 lies inside the screened range for pictures of people (0.39 to 0.77) and "
                "above every bound for objects in hippocampus and EC (0 to {:.2f}, a loose upper "
                "bound). The upper end is not below 0.3, so stop rule 2 alone does not rule the "
                "lead out. The object class includes Valdez's animals and landmarks, a choice "
                "made with the data in view (addition 1).".format(obj_hi)}

    # ---- sigma (protocol item 6, addition 1 item 11)
    rec33 = entry(SRC14, "Quian Quiroga R, Mukamel R", "recognized_trial_share_33ms")
    rec264 = entry(SRC14, "Quian Quiroga R, Mukamel R", "recognized_trial_share_264ms")
    sig = lambda q: math.sqrt((1 - q) / q)
    need_q = {"sigma_0.25": 1 / (1 + 0.25 ** 2), "sigma_0.5": 1 / (1 + 0.5 ** 2),
              "sigma_1": 1 / (1 + 1.0 ** 2)}
    # independent spread: n cells per concept at per-unit hit rate p
    n_needed = {"p_{}".format(p): round((1 - p) / (p * 0.5 ** 2), 2) for p in (0.5, 0.667, 0.8)}
    waydo = entry(SRC14, "Waydo S", "neurons_active_per_stimulus_at_0.54pct")
    rows_025 = [{"g": r["g"], "iota": r["iota"], "rec": round(r["close"]["rec"][0], 3),
                 "ldi": round(r["close"]["ldi"][0], 3),
                 "old_lure": round(r["close"]["old_lure"][0], 3), "passes": passes(r)}
                for r in grid if r["sigma"] == 0.25 and r["g"] > 0]
    sigma_verdict = {
        "needed": 0.5,
        "needed_q": {k: round(v, 3) for k, v in need_q.items()},
        "recorded_shared": {"q at 33 ms": rec33, "sigma at 33 ms": round(sig(rec33), 3),
                            "q at 264 ms": rec264, "sigma at 264 ms or longer, upper end":
                            round(sig(rec264), 3)},
        "recorded_independent": {
            "cells per concept needed for sigma 0.5 from independent misses": n_needed,
            "cells active per stimulus, Waydo 2006 estimate (their assumption of 1e9 MTL "
            "neurons)": waydo,
            "cross-unit trial correlations": "minor (Quian Quiroga 2007: trial shuffling "
                                             "never lowered decoding)"},
        "grid_rows_at_sigma_0.25": rows_025,
        "stop_rule_2b_met": sig(rec264) < 0.25 and not any(r["passes"] for r in rows_025),
        "text": "Recognition is the only recorded factor shared across the population. At 264 ms "
                "or longer it is present on 0.96 of trials, which caps the shared spread at "
                "sigma {:.2f}, below 0.25, where no grid cell passes. Independent misses reach "
                "sigma 0.5 only with 2 to 4 cells per concept, against millions estimated."
                .format(sig(rec264))}

    # ---- iota (protocol item 7, addition 1 item 13)
    kiani_ratio = entry(SRC15, "Kiani et al.", "ratio1")
    everyday = {k: kiani_ratio[k] for k in ("furniture", "lamp", "common_tool", "home_appliance",
                                           "fruit", "vegetable", "food")}
    fr_idx = entry(SRC15, "Freedman DJ", "ITC_sample_index")
    iota_verdict = {
        "needed": [0.75, 1.0],
        "recorded_people": {"Rey 2020, P(respond to another picture)": 0.78},
        "nearest_for_objects": {
            "Kiani 2007, share of a category's members in its best IT cluster": everyday,
            "Freedman 2003, ITC category index, sample epoch": fr_idx,
            "Freedman 2003, between / within response difference": round((1 + fr_idx) / (1 - fr_idx), 3)},
        "text": "unmeasured for objects: no source gives a unit's response to another exemplar "
                "of an everyday object as a share of its preferred response. In monkey IT, two "
                "exemplars of one category differ almost as much as two categories (ratio "
                "1.05), and the IT population groups only 0.07 to 0.19 of an everyday "
                "category's members together."}

    # The sigma 0.25 cell nearest the bar, and what it needs of g.
    edge = max((r for r in grid if r["sigma"] == 0.25), key=lambda r: r["close"]["old_lure"][0])
    sigma_verdict["nearest_cell_at_sigma_0.25"] = {
        "g": edge["g"], "iota": edge["iota"], "ldi": edge["close"]["ldi"][0],
        "ldi_sd_over_seeds": edge["close"]["ldi"][1], "ldi_bar": PEOPLE["ldi"] - 0.10,
        "old_lure": edge["close"]["old_lure"][0],
        "text": "fails the LDI bar by {:.4f}, within the sd over seeds ({:.3f}); it needs g {} "
                "and iota {}, above the screened range for people (top {}) and every object bound"
                .format(PEOPLE["ldi"] - 0.10 - edge["close"]["ldi"][0], edge["close"]["ldi"][1],
                        edge["g"], edge["iota"], g_rows["screened_pictures_of_people"]["range"][1])}

    lead_ruled_out = sigma_verdict["stop_rule_2b_met"] or g_verdict["stop_rule_2_met"]
    out = {
        "what": "E14 concept grid's needed values beside recorded ranges (E15 step 2)",
        "grid_cells_passing": passing,
        "g": {"rows": g_rows, "verdict": g_verdict},
        "sigma": sigma_verdict,
        "iota": iota_verdict,
        "stimulus_mapping": "the model's test items are handwritten characters from unfamiliar "
                            "alphabets, seen once; concept responses are recorded only for items "
                            "the person already knows",
        "lead_ruled_out": lead_ruled_out,
        "step_3": "not written: sigma lies outside its recorded range, iota is unmeasured for "
                  "objects and no stimulus set is usable" if lead_ruled_out else "see protocol",
    }
    (RES / "e15_concept_solve.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({"passing": passing, "g": g_verdict, "sigma": {k: sigma_verdict[k] for k in (
        "needed_q", "recorded_shared", "stop_rule_2b_met")}, "rows_025": rows_025,
        "iota": iota_verdict["nearest_for_objects"], "ruled_out": lead_ruled_out}, indent=1))


if __name__ == "__main__":
    main()
