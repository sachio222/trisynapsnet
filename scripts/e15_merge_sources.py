"""Merges E15's two source collections (human MTL, ventral stream) into
results/source_data/e15_sources_concept.json. Inputs are passed as paths."""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def main(mtl, ventral):
    a, b = json.loads(Path(mtl).read_text()), json.loads(Path(ventral).read_text())
    out = {
        "title": "Source values for E15: share, trial reliability and exemplar invariance of "
                 "concept and category responses in human MTL and primate ventral stream",
        "built": "2026-11-24",
        "adds_to": "results/source_data/e14_sources_concept.json (not repeated here)",
        "rules": "Every entry was read in the text named in read_from; abstract_only entries were "
                 "read as abstracts only. Quotes in full-text entries were checked by script "
                 "against the fetched text. DOIs and PMIDs checked against PubMed metadata as "
                 "stated in doi_checked. No Sci-Hub, pirate or archived copies. No values read "
                 "by eye from figures.",
        "entries": a["entries"] + b["entries"],
        "not_found": {"human_mtl": a.get("not_found", []), "ventral": b.get("not_found", [])},
        "treg_spend": {"human_mtl": a.get("treg_spend"), "ventral": b.get("treg_spend")},
    }
    p = REPO / "results" / "source_data" / "e15_sources_concept.json"
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(len(out["entries"]), "entries ->", p)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
