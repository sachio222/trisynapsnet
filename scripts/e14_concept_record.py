"""E14, concept channel against the record (protocol additions 3 and 4, item
26). Arithmetic on read values in results/source_data/e14_sources_concept.json;
no model run. The grid in results/e14_concept_channel.json found these
needed values (found by the grid, not chosen): answer weight g 0.6, a lure's
concept response iota 0.75 to 1 of a repeat's, trial-to-trial sd sigma 0.5 of
the repeat-to-foil gap. Writes results/e14_concept_record.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"


def main():
    # g: share of recorded units that are concept-invariant, all units as denominator
    hip_resp, hip_all = 171, 1194          # Mormann and colleagues 2008
    ec_resp, ec_all = 79, 844
    inv_share = 0.75                       # Quian Quiroga and colleagues 2009, hippocampus and EC
    g_cells = {"hippocampus": inv_share * hip_resp / hip_all, "EC": inv_share * ec_resp / ec_all,
               "no_screening_lab": 1 / 1573}  # Valdez and colleagues 2015
    # iota: response to another picture of the same identity
    p_other = 0.78                         # Rey and colleagues 2020
    pairs_same_strength = (0.75, 0.80)     # 20 to 25% of pairs differ in strength
    iota = {"if non-responding pictures give 0": p_other, "if responding pictures are equal": 1.0}
    # sigma: one hippocampal unit's trial-to-trial sd on its own repeat-to-foil scale
    base, base_sd, resp, resp_sd = 3.65, 3.89, 14.19, 5.66   # Rey and colleagues 2020, unit A
    sigma_unit = resp_sd / (resp - base)
    out = {
        "needed_by_grid": {"g": 0.6, "iota": [0.75, 1.0], "sigma": 0.5},
        "g": {"recorded_cell_shares": g_cells,
              "verdict": "range unknown, find it: no source gives the share of hippocampal input "
                         "drive from concept cells, or their projection to DG, CA3 or CA1; the "
                         "recorded cell shares (0.0006 to 0.11 of all units) lie below 0.6 if a "
                         "cell share maps one to one onto an answer weight, which no source shows"},
        "iota": {"recorded_for_photographs_of_people": iota,
                 "pairs_same_strength": pairs_same_strength,
                 "verdict": "0.78 to 1 for photographs of known people, inside the needed 0.75 to "
                            "1; unmeasured for handwritten characters or letters (not found)"},
        "sigma": {"one_unit_trial_sd_over_gap": sigma_unit,
                  "verdict": "one unit gives 0.54 per trial, beside the needed 0.5; the needed "
                             "sigma is item-level (shared across the population), and responses "
                             "follow whether the person recognised the picture (Quian Quiroga "
                             "and colleagues 2008), but no source gives the population's "
                             "trial-to-trial sd: range unknown, find it"},
        "stimulus_mapping": "a stretch: the recordings use photographs of famous people, "
                            "landmarks and objects that the person already knows; the model's "
                            "drawings are characters from unfamiliar alphabets seen once, with no "
                            "concept to respond to before study",
        "decision": "no run: g and population sigma have no recorded ends, iota is unmeasured for "
                    "this stimulus type"}
    (RES / "e14_concept_record.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
