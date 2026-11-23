"""E10 twenty-fifth amendment: predictions for each arm in the main condition's place."""

import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_scored_predictions",
                                              REPO / "scripts" / "e10_scored_predictions.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)


def test_by_arm_puts_each_arm_in_the_main_place(monkeypatch):
    tab = sp.es.table_module()
    seen = []
    monkeypatch.setattr(tab, "load_split", lambda split: {"split": split})
    monkeypatch.setattr(tab, "score_all", lambda records, cal: {})
    monkeypatch.setattr(sp.es.OUT["calibration"].__class__, "read_text", lambda self: "{}")

    def preds(records, cal, scores):
        seen.append(tab.MAIN)
        return [("H1", "supported", "x"), ("H1 (other, reported)", "weakened", "y"), ("13", "not run", "z")]

    monkeypatch.setattr(tab, "predictions", preds)
    out = sp.by_arm(tab)
    assert seen == list(sp.es.NAMES) and tab.MAIN == sp.es.NAMES[0]
    assert out["cand_ctl"] == {"H1": {"outcome": "supported", "numbers": "x"},
                               "13": {"outcome": "not run", "numbers": "z"}}
    text = sp.table(out)
    assert "| H1 | supported | supported | supported |" in text and "| 6 | n/a" in text
