"""E10 twenty-third amendment: the evaluation candidate."""

import importlib.util
import json
from pathlib import Path

import pytest

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_candidate", REPO / "scripts" / "e10_candidate.py")
cd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cd)


def test_the_candidate_is_the_record_s_parts():
    assert cd.CANDIDATES == [("cand_p0.09", 0.09), ("cand_p0.30", 0.30)] and cd.SHARE == 1.0
    with cd.candidate(0.30) as s:
        assert s["mossy"] == pytest.approx(9.6 / fd.RECURRENT_EPSP_MV)
        assert tuple(s["facilitation"]) == fd.FACILITATION
        assert s["event_f"] == pytest.approx(0.0785) and s["theta"] == fd.THETA_IN_VIVO
        assert cd.ci.STATE["rho"] == pytest.approx(cd.ci.RHO_AT_REST)
        assert cd.ci.STATE["recall_factor"] == pytest.approx(0.68)
        assert cd.pl.PLATEAU["p"] == pytest.approx(0.30)
        assert fd.SETTINGS[cd.ci.NAME] is s
        assert fd.feedforward_inhibition is cd.sw.group_inhibition
    assert cd.pl.PLATEAU["p"] == 0.0 and cd.ci.STATE["rho"] == 0.0 and cd.ci.NAME not in fd.SETTINGS


def test_lists_are_the_amendment_s_and_restored():
    keep = {k: getattr(cd.pl, k) for k in cd.SEEDS}
    with pytest.raises(RuntimeError):
        with cd.lists():
            assert list(cd.pl.TEST_SEEDS) == list(range(130, 140))
            assert list(cd.pl.RECALL_SEEDS) == list(range(130, 135))
            assert list(cd.pl.RESET_SEEDS) == [130, 131]
            raise RuntimeError("stop")
    assert {k: getattr(cd.pl, k) for k in cd.SEEDS} == keep


def test_the_rate_fit_is_made_outside_every_patch():
    fd._ADAPTED_RULES.clear()
    fit = cd.ci.adapted_rule_unpatched(fd.ADAPT, fd.REARM_MS)
    with cd.candidate(0.09):
        again = fd.adapted_rule(fd.ADAPT, fd.REARM_MS)
    assert fit["thorny"]["K"] == pytest.approx(12.0, abs=0.05) and again == fit


def test_merge(tmp_path):
    keys = ["learned|intact|1.0", "learned|intact|0.75", "learned|intact|0.5", "none|intact|1.0",
            "none|intact|0.5", "learned|no_dg|1.0", "learned|no_dg_reset|1.0", "learned|no_dg_reset|0.75",
            "none|no_dg_reset|1.0"]
    r = {"p": 0.09, "study": {"gain": 2.0, "cells": 68.1, "reached": True},
         "recall": {"gain": 3.0, "cells": 68.0, "reached": True},
         "distinct": {"ratio": 2.0, "first": 2.0, "last": 2.1, "verdict": {"pass": True}},
         "rows": {k: {"best": 0.5, "own": 0.4, "others": 0.05, "active": 0.1, "cells": 60.0} for k in keys},
         "seconds": 700.0}
    a = tmp_path / "a.json"
    a.write_text(json.dumps({"points": {"cand_p0.09": r}, "peak_rss_gb": 5.0}))
    t = tmp_path / "t.json"
    t.write_text(json.dumps({"candidate": "cand_p0.09", "list": "x", "seconds": 120.0, "peak_rss_gb": 4.0}))
    cd.main(["--merge", str(a), "--times", str(t), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md")])
    text = (tmp_path / "o.md").read_text()
    assert "| cand_p0.09 | 0.09 |" in text and "timed" in text
