"""E12: the recorded similarity preservation set beside the lure overlap the
module needs (results/e12_lure_overlap_solve.md, section 6). Reads the values
from results/source_data/e12_sources.json (group similarity_preservation) and
results/e12_lure_overlap_solve.json; no model run.
"""

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RESULTS = REPO / "results"
MARK0, MARK1 = "<!-- similarity rows: begin -->", "<!-- similarity rows: end -->"


def main():
    src = json.loads((RESULTS / "source_data" / "e12_sources.json").read_text())
    sol = json.loads((RESULTS / "e12_lure_overlap_solve.json").read_text())
    ent = [e for e in src["entries"] if e.get("group") == "similarity_preservation"]
    by = {e["source"].split(" (")[0].split(",")[0]: e for e in ent}
    ross = next(e for e in ent if e["source"].startswith("Ross"))
    keene = next(e for e in ent if e["source"].startswith("Keene"))
    need = sol["module_need"]["p3"]["needed_mean"]
    have = sol["inputs"]["layer2_picture_lo_lure"]["1"]
    unrel = sol["inputs"]["layer2_picture_lo_unrelated"]
    L = [MARK0, "", "## 6. Recorded similarity preservation against the need", "",
         "Values from `results/source_data/e12_sources.json`, group similarity_preservation. No paper read prints, "
         "for the same monkey perirhinal or TE cells, a population similarity for similar pairs beside one for "
         "different pairs.", "",
         "| Recording | Measure and window | Similar pair | Different pair |", "|---|---|---|---|",
         "| Rat perirhinal cortex, Arc catFISH; two distinct images in one 5-min epoch, morphs 75% the same in the "
         "other (Ross and colleagues 2026) | similarity score (Vazdarjanova and Guzowski), cells active in each "
         "epoch | \"mean < 0.4\" in every group; by eye 0.20 to 0.29 (young), 0.14 to 0.32 (aged) | no same-image or "
         "unrelated control in this experiment |",
         "| Rat perirhinal and LEC units (Keene and colleagues 2016) | z-scored population-vector r, by eye | same "
         "object, odd against even trials: PRC 0.59, LEC 0.48 | different object, same position: PRC −0.03, LEC "
         "−0.05 |",
         "| Rat perirhinal units, object morphs (Ahn and Lee 2015) | r between population rastergrams with timing, "
         "by eye | 0.49 to 0.67 across ambiguity levels | not given |",
         "| Mouse LEC (Huang and colleagues 2023) | population-vector r, context-selective cells only | within "
         "context 0.60 to 0.73 | across contexts 0.23 to 0.38 |", "",
         "The model's layer II code at picture_lo gives a C1 lure (the most similar) an overlap of {:.2f} with its "
         "source and unrelated drawings {:.2f}. The one recorded ensemble overlap in the model's units is Ross and "
         "colleagues' perirhinal Arc score for images 75% alike: 0.14 to 0.32. That range contains the model's lure "
         "overlap and lies far below the {:.2f} the module would need with its shared depression.".format(
             have, unrel, need), "",
         "Two limits:",
         "- A 75% morph and a distorted Omniglot drawing are not matched in similarity.",
         "- The correlation measures (Keene, Ahn and Lee, Huang) are on another scale: they subtract each cell's mean "
         "and include timing, so they cannot be compared with the overlap score directly.", "",
         "**Reading.** On the one recording in the same units, perirhinal cortex keeps similar images about as "
         "similar as the model's layer II does. So raising the lure overlap toward 0.64 has no recorded basis, and "
         "neither the vision code's lure overlap nor the wiring of the relay stages is the cause to change. The "
         "candidate left is the module's shared depression (section 5). Its most favourable version gives p(old | "
         "lure) 0.23 at the current overlap, just below E11's H1 band, and nothing recorded yet gives two ends for it.",
         "", MARK1]
    p = RESULTS / "e12_lure_overlap_solve.md"
    t = p.read_text()
    block = "\n".join(L) + "\n"
    if MARK0 in t:
        t = t[:t.index(MARK0)] + block + t[t.index(MARK1) + len(MARK1) + 1:]
    else:
        t = t.rstrip("\n") + "\n\n" + block
    p.write_text(t)
    print("wrote section 6", ross["doi"], keene["doi"])


if __name__ == "__main__":
    main()
