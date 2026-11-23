"""E10 twenty-fifth amendment: the scored run of the candidates and the no-CA3-learning control, and
the table script's prediction-13 guard."""

import importlib.util
from pathlib import Path

import pytest

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_scored", REPO / "scripts" / "e10_scored.py")
es = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es)


def test_three_arms_and_the_control_learns_nothing_in_ca3():
    assert es.NAMES == ("cand_p0.09", "cand_p0.30", "cand_ctl")
    with es.registered(2) as (name, s):
        assert name == "cand_ctl" and fd.SETTINGS["cand_ctl"] is s
        assert s["event_f"] == 0.0 and es.pl.PLATEAU["p"] == 0.0
        assert es.ci.STATE["rho"] == pytest.approx(es.ci.RHO_AT_REST)
    with es.registered(1) as (name, s):
        assert s["event_f"] == pytest.approx(0.0785) and es.pl.PLATEAU["p"] == pytest.approx(0.30)
    assert "cand_ctl" not in fd.SETTINGS and "cand_p0.30" not in fd.SETTINGS


def test_each_arm_gets_its_own_recorded_gains():
    base = fd.load_gains(str(REPO / "results" / "e10_gains.json"))
    for i, (name, _, _) in enumerate(es.ARMS3):
        gs, gr = es.arm_gains(name)
        with es.registered(i):
            g = es.gains_for(name, base)
            assert g["ca3"][fd.gain_name(name)]["gain"] == gs
            assert g["ca3_recall"][fd.recall_name(name)]["gain"] == gr
    assert es.arm_gains("cand_ctl") != es.arm_gains("cand_p0.09")


def test_the_lure_difference_rule():
    def arm(ldi, old):
        return {(r, w): {"intact": {"ldi": {"values": ldi}, "rates lure old": {"values": old}}}
                for r in ("r1",) for w in ("close", "drawer")}
    fixed = {"cand_p0.09": arm([0.30, 0.32, 0.31], [0.10, 0.11, 0.10]),
             "cand_p0.30": arm([0.20, 0.25, 0.15], [0.10, 0.11, 0.10]),
             "cand_ctl": arm([0.20, 0.21, 0.20], [0.10, 0.11, 0.10])}
    d = es.lure_difference(fixed)
    assert d["cand_p0.09"]["close ldi"]["matters"] and d["cand_p0.09"]["matters_on_closer_lures"]
    assert d["cand_p0.09"]["close ldi"]["mean"] == pytest.approx(0.107, abs=1e-3)
    assert not d["cand_p0.30"]["close ldi"]["matters"]          # mean 0.0, spread 0.05
    assert not d["cand_p0.30"]["matters_on_closer_lures"]


def test_the_table_module_scores_these_arms_into_its_own_files():
    tab = es.table_module()
    assert tab.CONDITIONS == ("e9_ec", "e9_dg1.9") + es.NAMES and tab.MAIN == "cand_p0.09"
    assert tab.SCORES.name == "e10_candidates_scores.json" and tab.KNOCKOUTS == ()
    assert tab.load_split.__defaults__ == (tab.CONDITIONS,)


def test_prediction_13_without_its_knockout_is_not_run():
    tab = es.table_module()
    assert tab.prediction_13({"cand_p0.09": None})[1] == "not run"
    row = {"auc repeat-foil": {"mean": 0.8}, "auc repeat-lure": {"mean": 0.6}}
    better = {"auc repeat-foil": {"mean": 0.9}, "auc repeat-lure": {"mean": 0.7}}
    scores = {"ko_ec_ca1": (None, None, None, {("r1", "close"): {"intact": row}}),
              "full": (None, None, None, {("r1", "close"): {"intact": better}})}
    assert tab.prediction_13(scores, main="full")[1] == "held"
