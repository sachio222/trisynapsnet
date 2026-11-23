"""E10 twenty-fourth amendment: the pass line."""

import importlib.util
import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_passline", REPO / "scripts" / "e10_passline.py")
pa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pa)


def test_separation_is_the_auc_of_repeats_against_foils():
    sig = [0.9, 0.8, 0.5, 0.1, 0.2, 0.3]
    types = [0, 0, 1, 2, 2, 2]
    assert pa.separation(sig, types) == pytest.approx(1.0)
    assert pa.separation([0.5, 0.5], [0, 2]) == pytest.approx(0.5)


def test_the_control_potentiates_nothing():
    with pa.model(0.3, control=True) as s:
        assert s["event_f"] == 0.0 and pa.pl.PLATEAU["p"] == 0.0
    with pa.model(0.3, control=False) as s:
        assert s["event_f"] == pytest.approx(0.0785) and pa.pl.PLATEAU["p"] == pytest.approx(0.3)


def test_pass_needs_every_list_on_both_readouts(tmp_path):
    cand = {"per_list": [{"r1": 0.7, "r3": 0.8}, {"r1": 0.62, "r3": 0.9}]}
    ctl = {"per_list": [{"r1": 0.65, "r3": 0.5}, {"r1": 0.61, "r3": 0.5}]}
    assert pa.verdict(cand, ctl)["pass"]
    ctl["per_list"][1]["r1"] = 0.62
    v = pa.verdict(cand, ctl)
    assert not v["pass"] and v["r1"]["wins"] == 1 and v["r3"]["pass"]
    f = tmp_path / "a.json"
    f.write_text(json.dumps({"runs": {"cand_p0.09 candidate": cand, "control": ctl}}))
    pa.main(["--merge", str(f), "--out-json", str(tmp_path / "o.json"), "--out-md", str(tmp_path / "o.md")])
    assert "**fail**" in (tmp_path / "o.md").read_text()
