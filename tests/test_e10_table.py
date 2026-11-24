"""E10's table script: the reproduction check, signal detection measures and
the scoring of every prediction, on small synthetic runs."""

import copy
import importlib.util
from pathlib import Path
from statistics import NormalDist

import pytest
import torch

from trisynapsnet.eval import behaviour as bh
from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc

from test_foundations import small_gains, small_list


def load_table_script():
    path = Path(__file__).resolve().parents[1] / "scripts" / "make_e10_table.py"
    spec = importlib.util.spec_from_file_location("make_e10_table", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


EDGES = [0.46, 0.54, 0.6, 0.66]


@pytest.fixture(scope="module")
def split():
    """Every condition's record over two seeds of one small list each, as
    the runner writes them."""
    cfg = rc.scaled_model(8000)
    per_seed = {c: {} for c in fd.CONDITIONS}
    for seed in (0, 1):
        codes, lst, close, study = small_list(seed=4 + seed)
        gains = small_gains(cfg, study, seed)
        res = fd.run_list(codes, lst, seed, torch.zeros(600), list(fd.ARMS), cfg, gains,
                          close=close)
        items = {c: fd.empty_items(fd.condition_arms(c, fd.ARMS)) for c in fd.CONDITIONS}
        fd.add_list(items, res, lst, fd.CONDITIONS, fd.ARMS)
        for c in fd.CONDITIONS:
            per_seed[c][str(seed)] = items[c]
    records = {}
    for c in fd.CONDITIONS:
        arms = fd.condition_arms(c, fd.ARMS)
        records[c] = {"args": {"arms": arms, "load": 10}, "arms": arms, "per_seed": per_seed[c],
                      "complete": True, "seeds_done": [0, 1]}
    return records


def e9_references(tb, records):
    """E9's records and calibration as the reproduction conditions give them."""
    e9 = {e9c: copy.deepcopy(records[c]) for c, e9c in tb.REPRO.items()}
    cal = tb.calibrate(records, e9, None, EDGES)
    e9_cal = {"conditions": {e9c: cal["conditions"][c] for c, e9c in tb.REPRO.items()}}
    return e9, e9_cal


def test_reproduction_check_passes_only_on_exact_equality(split):
    tb = load_table_script()
    e9, e9_cal = e9_references(tb, split)
    cal = tb.calibrate(split, e9, e9_cal, EDGES)
    assert cal["checks"]["passed"]
    assert all(v == 0 for v in cal["checks"]["thresholds"].values())
    # a changed signal fails it
    bad = copy.deepcopy(split)
    bad["e9_ec"]["per_seed"]["1"]["signal"]["r2"]["intact"][3] += 0.01
    cal = tb.calibrate(bad, e9, e9_cal, EDGES)
    assert not cal["checks"]["passed"]
    assert cal["checks"]["signals"]["e9_ec"]["r2"] == pytest.approx(0.01)
    # missing references fail it
    assert not tb.calibrate(split, None, None, EDGES)["checks"]["passed"]


def test_check_command_refuses_a_failed_calibration(tmp_path, monkeypatch):
    tb = load_table_script()
    f = tmp_path / "cal.json"
    monkeypatch.setattr(tb, "CALIBRATION", f)
    f.write_text('{"checks": {"passed": false}}')
    with pytest.raises(SystemExit):
        tb.main(["--check"])
    f.write_text('{"checks": {"passed": true}}')
    tb.main(["--check"])


def test_signal_detection_formulas():
    tb = load_table_script()
    assert tb.loglinear(0, 10) == pytest.approx(0.5 / 11)
    assert tb.loglinear(10, 10) == pytest.approx(10.5 / 11)
    z = NormalDist().inv_cdf
    d, c = tb.dprime_c(0.8, 0.2)
    assert d == pytest.approx(2 * z(0.8)) and c == pytest.approx(0.0)
    d, c = tb.dprime_c(0.9, 0.5)
    assert c == pytest.approx(-z(0.9) / 2)
    assert tb.auc([2, 3], [0, 1]) == 1.0
    assert tb.auc([1, 1], [1, 1]) == 0.5
    assert tb.auc([0, 2], [1]) == 0.5
    hum = tb.human_sdt(tb.E8B.YOUNG)
    assert hum["old repeat-foil dprime"] == pytest.approx(z(0.812) - z(0.026))
    assert hum["old lure-foil c"] == pytest.approx(-(z(0.403) + z(0.026)) / 2)
    assert hum["old_or_similar repeat-foil dprime"] == pytest.approx(
        z(0.812 + 0.117) - z(0.026 + 0.116))


def test_signal_detection_counts_match_the_rates(split):
    tb = load_table_script()
    e9, e9_cal = e9_references(tb, split)
    cal = tb.calibrate(split, e9, e9_cal, EDGES)
    cc = tb.condition_cal(cal, "full")
    items = split["full"]["per_seed"]["0"]
    thr = tb.E8C.thresholds_for(cc, "r1", "intact", "fixed")
    out = tb.seed_sdt(items, "r1", "intact", thr, EDGES, "close")
    types, bins, keep = tb.E8B.lure_set(items, "close", EDGES)
    s = tb.E8B.floats(items["signal"]["r1"]["intact"])[keep]
    types = types[keep]
    p = bh.respond(s, thr)
    h = (p[types == 0, 0].sum().item() + 0.5) / ((types == 0).sum().item() + 1)
    f = (p[types == 2, 0].sum().item() + 0.5) / ((types == 2).sum().item() + 1)
    d, c = tb.dprime_c(h, f)
    assert out["old repeat-foil dprime"] == pytest.approx(d)
    assert out["old repeat-foil c"] == pytest.approx(c)


def test_the_table_script_knows_every_condition():
    tb = load_table_script()
    assert tb.CONDITIONS == fd.CONDITIONS and tb.KNOCKOUTS == fd.KNOCKOUTS
    assert tb.MAIN == fd.MAIN and tb.RANGES == fd.RANGES
    assert set(tb.CELL_TYPES) == {c for c, s in fd.SETTINGS.items() if s["athorny"]}
    assert set(tb.INHIBITION) == set(fd.INHIBITION_CONDITIONS)


def test_every_prediction_is_scored_and_the_tables_build(split):
    tb = load_table_script()
    e9, e9_cal = e9_references(tb, split)
    cal = tb.calibrate(split, e9, e9_cal, EDGES)
    scores = tb.score_all(split, cal)
    preds = tb.predictions(split, cal, scores)
    keys = [k for k, _, _ in preds]
    assert keys[:5] == ["H1", "H2", "H3", "H4", "H5"]
    assert {"6", "7", "8", "9", "10", "11", "12", "13", "14"} <= set(keys)
    out = dict((k, v) for k, v, _ in preds)
    assert out["6"] == "held"          # no record: every repeat's DG response is its study one
    # each knockout's effect is reported, with no predicted direction
    for c in fd.KNOCKOUTS:
        assert out["effect of {} (reported)".format(c)] == "reported"
    text6 = dict((k, x) for k, _, x in preds)
    assert "ko_record" not in text6["6"]
    assert "R1: ldi" in text6["effect of ko_mossy (reported)"]
    # athorny cells: in the small model the perforant input is too weak for
    # them to store, so 14 is scored and fails here
    assert out["14"] in ("held", "failed")
    assert "of stored cells athorny" in dict((k, x) for k, _, x in preds)["14"]
    assert out["10"] == "held"         # by construction
    assert out["11"] == "held"         # by construction
    assert all(v in ("supported", "falsified", "weakened", "not defined", "not run")
               for k, v in out.items() if k.startswith("H"))
    assert out["H2 (ko_inhibition, reported)"] == "not defined"
    ca3 = {c: tb.ca3_summary(split[c]) for c in tb.NEW}
    dg = {c: tb.dg_summary(split[c]) for c in tb.NEW}
    assert dg["full"]["smallest repeat overlap"] == 1.0
    assert dg["ko_record"]["smallest repeat overlap"] < 1.0
    text = tb.tables(cal, scores, ca3, dg, preds)
    assert text.startswith("## Tables") and "Signal detection" in text
    assert "CA1, 57% of cells removed" in text and "No CA1" in text


def _no_recurrent_record(sustained, signal=0.0):
    """One seed of three items (a repeat, a closer lure, a foil) with only
    the no-recurrent logs prediction 10 reads."""
    return {"per_seed": {"0": {
        "types": [0, 3, 2], "level": [0, 1, 0], "paired": [0, 1, -1],
        "ca3": {"no_recurrent": {"sustained_share": list(sustained)}},
        "signal": {r: {"no_recurrent": [signal, 0.0, 0.0]} for r in ("r2", "r3", "r3s")}}}}


def test_prediction_10_reports_the_measured_finding_when_it_fails():
    tb = load_table_script()
    c = tb.INHIBITION[0]
    key, v, text = tb.prediction_10({c: _no_recurrent_record([0.0004, 0.0003, 0.0005])}, (c,))
    assert key == "10" and v == "failed"
    # the row states what was measured, not the prediction
    assert "no activity is sustained" not in text
    assert "0.0004" in text and "0.0003" in text and "0.0005" in text
    key, v, text = tb.prediction_10({c: _no_recurrent_record([0.0, 0.0, 0.0], signal=0.2)}, (c,))
    assert v == "failed" and "not 0 for every item" in text
    key, v, text = tb.prediction_10({c: _no_recurrent_record([0.0, 0.0, 0.0])}, (c,))
    assert v == "held" and "are 0 for every item" in text and "no activity is sustained" in text
