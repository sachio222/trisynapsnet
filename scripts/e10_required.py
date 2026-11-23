"""E10 eighteenth amendment: the smallest plateau share that gives recall without dentate input at
the entorhinal overlaps recorded in human units (similarity about 0.05 and 0.07). The fifteenth
amendment's script (scripts/e10_plateau.py) with these points and lists: plateau share 0.05, 0.09,
0.15, 0.2, 0.3 by entorhinal share kept 0.36 and 0.43; gains on background seeds 0 to 3, stored
patterns on list 0 of seeds 70 to 79, recall on 70 to 74 (gain set again on 70 and 71).

    python scripts/e10_required.py --part 0 --of 3 --out results/logs/e10_required_1.json
    python scripts/e10_required.py --merge results/logs/e10_required_*.json
"""

import importlib.util
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("e10_plateau", REPO / "scripts" / "e10_plateau.py")
pl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pl)

POINTS = [(p, share) for p in (0.05, 0.09, 0.15, 0.2, 0.3) for share in (0.36, 0.43)]


def configure():
    pl.POINTS = POINTS
    pl.TEST_SEEDS, pl.RECALL_SEEDS, pl.RESET_SEEDS = range(70, 80), range(70, 75), range(70, 72)
    pl.OUT_JSON = REPO / "results" / "e10_required.json"
    pl.OUT_MD = REPO / "results" / "e10_required.md"


def main(argv=None):
    configure()
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--out-json" not in argv:
        argv += ["--out-json", str(pl.OUT_JSON), "--out-md", str(pl.OUT_MD)]
    result = pl.main(argv)
    if "--merge" in argv:
        md = Path(argv[argv.index("--out-md") + 1])
        text = md.read_text().replace("# E10 fifteenth amendment: one-shot plateau rule",
                                      "# E10 eighteenth amendment: the plateau share recall needs")
        text = text.replace("stored patterns on list 0 of seeds 40 to 49; recall on seeds 40 to 44",
                            "stored patterns on list 0 of seeds 70 to 79; recall on seeds 70 to 74")
        text = text.replace("on seeds 40 and 41", "on seeds 70 and 71")
        md.write_text(text)
    return result


if __name__ == "__main__":
    main()
