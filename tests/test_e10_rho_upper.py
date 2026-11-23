"""E10 twenty-first amendment: the twentieth amendment's setting at rho 2.7."""

import importlib.util
import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_rho_upper", REPO / "scripts" / "e10_rho_upper.py")
ru = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ru)


def test_rho_and_lists_are_set_inside_and_restored_after():
    de, ci = ru.de, ru.ci
    keep = (ci.RHO_AT_REST, de.TEST_SEEDS, de.RECALL_SEEDS, de.RESET_SEEDS, de.GAIN_SEEDS)
    with pytest.raises(RuntimeError):
        with ru.upper():
            assert ci.RHO_AT_REST == 2.7
            assert list(de.TEST_SEEDS) == list(range(110, 120))
            assert list(de.RECALL_SEEDS) == list(range(110, 115))
            assert list(de.RESET_SEEDS) == [110, 111] and list(de.GAIN_SEEDS) == [0, 1, 2, 3]
            raise RuntimeError("stop")
    assert (ci.RHO_AT_REST, de.TEST_SEEDS, de.RECALL_SEEDS, de.RESET_SEEDS, de.GAIN_SEEDS) == keep


def test_the_stop_rule_refuses_the_point_not_run():
    with pytest.raises(SystemExit):
        ru.main(["--points", "1"])
    assert ru.POINTS[0] == (0.01, 0.09) and ru.RUNS == [0]


def test_merge(tmp_path):
    keys = ["learned|no_dg_reset|1.0", "learned|no_dg_reset|0.75", "learned|no_dg_reset|0.5",
            "none|no_dg_reset|1.0", "learned|no_dg|1.0", "learned|intact|0.5", "none|intact|0.5",
            "learned|intact|1.0"]
    r = {"E": 0.01, "p": 0.09, "share": 0.36, "ec_similarity": 0.05, "rho": 2.7,
         "study": {"reached": True, "cells": 68.2, "gain": 3.0}, "recall": {"reached": True, "gain": 2.0},
         "distinct": {"ratio": 1.5, "first": 1.4, "last": 1.6, "verdict": {"pass": True}},
         "dentate": {"study_inputs": 0.01, "test_inputs": 0.01, "study_silent": 0.3, "test_silent": 0.3},
         "rows": {k: {"best": 0.5, "own": 0.2, "others": 0.05, "active": 0.1, "cells": 60.0,
                      "same": 0.25, "first": 0.0} for k in keys}, "seconds": 900.0}
    part = tmp_path / "a.json"
    part.write_text(json.dumps({"points": {"x": r}, "peak_rss_gb": None}))
    ru.main(["--merge", str(part), "--out-json", str(tmp_path / "o.json"), "--out-md", str(tmp_path / "o.md")])
    text = (tmp_path / "o.md").read_text()
    assert text.startswith("# E10 twenty-first amendment") and "seeds 110 to 119" in text
    assert "Not run (stop rule)" in text and "ρ 2.7" in text
