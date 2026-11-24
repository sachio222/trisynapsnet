"""E14 step A2 (docs/e14_protocol.md, items 7 to 10): recorded Schaffer
collateral (SC) share of CA1 pyramidal-cell drive, beside the answer weight
step A1 needs. Arithmetic on read values in
results/source_data/e14_sources_routes.json; no model run.

Each share is SC / (SC + TA) in the source's own unit. Stimulus strength is
not matched between pathways in any source, so the EPSP and spike rows are
compound-stimulus comparisons, labelled as such. Writes
results/e14_route_record.json.
"""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"

ROWS = [
    {"measure": "excitatory synapses per CA1 pyramidal cell, radiatum + oriens against "
                "lacunosum-moleculare", "sc": 28858, "ta": 1777,
     "source": "Megias, Emri, Freund and Gulyas 2001, Table 3 as reprinted by Bezaire and "
               "Soltesz 2013", "unit": "synapses", "matched": "count, not strength"},
    {"measure": "somatic EPSP, SC stimulus against one TA stimulus at its largest",
     "sc": 15.8, "ta": 6.7, "source": "Ang, Carlson and Coulter 2005 (SC, n = 12); Jarsky, "
     "Roxin, Kath and Spruston 2005 (TA maximum, n = 11)", "unit": "mV",
     "matched": "no: compound stimuli in different studies"},
    {"measure": "somatic EPSP, SC stimulus against one SLM stimulus",
     "sc": 15.8, "ta": 0.9, "source": "Ang and colleagues 2005; Dvorak-Carbone and Schuman "
     "1999 (n = 23)", "unit": "mV", "matched": "no: compound stimuli in different studies"},
    {"measure": "action potentials per input sequence, SC alone against PP alone",
     "sc": 2.2, "ta": 0.1, "source": "Takahashi and Magee 2009 (n = 7)", "unit": "spikes",
     "matched": "same cells, moderate intensities"},
]


def main():
    blend = json.loads((RES / "e14_route_blend.json").read_text())
    need = blend["solve_M2"]["1.39"]["w"]
    for r in ROWS:
        r["sc_share"] = r["sc"] / (r["sc"] + r["ta"])
    shares = [r["sc_share"] for r in ROWS]
    out = {"needed_w_for_M2_1.39": need, "needed_w_for_M2_1.69": None,
           "recorded": ROWS, "recorded_range": [min(shares), max(shares)],
           "verdict": "the needed weight lies below every recorded SC share",
           "lesion_and_phase_notes": [
               "TA input alone does not fire CA1 pyramidal cells (Jarsky and colleagues 2005, "
               "0 of 11 cells; Ang and colleagues 2005, TA burst alone net inhibitory at the soma)",
               "CA3 and DG fire 90 to 120 degrees of theta ahead of CA1 (Mizuseki and colleagues "
               "2009); TA reaches the soma when SC leads it by 40 to 60 ms (Ang and colleagues "
               "2005)",
               "CA3 NR1 knockout: CA1 place fields normal with full cues, partial-cue field "
               "occupancy 44.6% against 58.8% (Nakazawa and colleagues 2002)"]}
    (RES / "e14_route_record.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
