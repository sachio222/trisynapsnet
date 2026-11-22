"""E10 distinctness check (eleventh amendment, change 24): overlap of a list's stored
patterns, study only."""

import importlib.util
import json
import math
from pathlib import Path

import pytest
import torch

from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc

from test_e10_storage_check import small  # noqa: F401  (fixture)

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_distinctness",
                                              REPO / "scripts" / "e10_distinctness.py")
dt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dt)


def test_the_rule_needs_both_parts():
    assert dt.verdict(5.8, 3.0, 6.0)["pass"]
    assert not dt.verdict(5.81, 3.0, 4.0)["pass"]
    assert not dt.verdict(3.0, 3.0, 6.01)["pass"]
    v = dt.verdict(6.0, 1.0, 1.0)
    assert not v["ratio_ok"] and v["trend_ok"]


def test_a_list_is_split_into_its_first_and_last_32_drawings():
    g = torch.Generator().manual_seed(0)
    P = fd.ca3space.random_patterns(128, 300, 12, g) > 0
    s = dt.list_stats(P)
    assert s["first"] == pytest.approx(fd.overlap_ratio(P[:32]))
    assert s["last"] == pytest.approx(fd.overlap_ratio(P[96:]))
    assert s["ratio"] == pytest.approx(fd.overlap_ratio(P))
    assert s["cells_mean"] == 12.0 and s["cells_sd"] == 0.0 and s["empty"] == 0


def test_the_mean_leaves_out_undefined_values():
    assert dt.mean_of([{"a": 1.0}, {"a": 3.0}, {"a": float("nan")}], "a") == 2.0
    assert math.isnan(dt.mean_of([{"a": float("nan")}], "a"))


def test_only_the_first_list_of_each_seed_is_used():
    lists = [{"seed": s * 1000 + i} for s in range(3) for i in range(4)]
    assert [l["seed"] for l in dt.first_lists(lists)] == [0, 1000, 2000]


def test_the_check_reads_the_stored_patterns_of_the_study(small, tmp_path):  # noqa: F811
    cfg, lists, gains = small
    gains = {**gains, "ca3": {**gains["ca3"], "n27": gains["ca3"]["full"]}}
    lists = [dict(l, seed=0) for l in lists]
    rows = dt.check("full", cfg, lists, gains)
    s = fd.SETTINGS["full"]
    parts = dt.sc.study_parts_of("full", cfg, lists, gains)
    res = fd.run_batches(fd.batches_of(parts, 10), s, gains["ca3"]["full"]["gain"],
                         fd.target_count(s["target"], cfg["ca3_units"]), "full")
    P = res[0][0][0].bool()
    assert rows[0]["ratio"] == pytest.approx(fd.overlap_ratio(P), nan_ok=True)
    assert 0 <= rows[0]["potentiated_recurrent_share"] <= 1
    assert rows[0]["thorny_share"] <= 1
    # merged: the rule's result appears for full only
    part = tmp_path / "p.json"
    means = {k: dt.mean_of(rows, k) for k in ("ratio", "first", "last", "top6", "cells_mean",
                                              "cells_sd", "thorny_share",
                                              "potentiated_recurrent_share",
                                              "potentiated_perforant_share")}
    entry = {"lists": rows, "mean": means, "verdict": dt.verdict(3.0, 1.0, 1.0)}
    part.write_text(json.dumps({"conditions": {"full": entry, "n27": {"lists": rows,
                                                                       "mean": means}},
                                "peak_rss_gb": 1.0}))
    dt.main(["--merge", str(part), "--out-json", str(tmp_path / "j.json"),
             "--out-md", str(tmp_path / "m.md")])
    text = (tmp_path / "m.md").read_text()
    assert "Result: **pass**" in text and "`n27`" in text
    assert rc.peak_rss_gb() > 0


def test_the_list_index_and_first_seed_pick_the_lists():
    lists = [{"seed": s * 1000 + i} for s in range(10, 13) for i in range(8)]
    assert [l["seed"] for l in dt.first_lists(lists)] == [10000, 11000, 12000]
    assert [l["seed"] for l in dt.first_lists(lists, 1)] == [10001, 11001, 12001]


def test_held_out_seeds_are_drawn_from_the_first_seed():
    a = dt.parser().parse_args(["--first-seed", "10", "--seeds", "10"])
    assert list(dt.seed_range(a)) == list(range(10, 20))
    assert list(dt.seed_range(dt.parser().parse_args([]))) == list(range(10))


def test_the_rule_is_applied_to_every_condition_asked_for(small, tmp_path):  # noqa: F811
    cfg, lists, gains = small
    rows = dt.check("full", cfg, [dict(l, seed=0) for l in lists], gains)
    means = {k: dt.mean_of(rows, k) for k in dt.MEAN_KEYS}
    part = tmp_path / "p.json"
    part.write_text(json.dumps({"conditions": {
        "full": {"lists": rows, "mean": means, "verdict": dt.verdict(6.5, 3.0, 9.0)},
        "pp0": {"lists": rows, "mean": means, "verdict": dt.verdict(2.9, 2.8, 3.0)}},
        "peak_rss_gb": 1.0, "first_seed": 10, "seeds": 10, "list_index": 0}))
    dt.main(["--merge", str(part), "--out-json", str(tmp_path / "j.json"), "--out-md",
             str(tmp_path / "m.md"), "--title", "Held-out lists"])
    text = (tmp_path / "m.md").read_text()
    assert "Held-out lists" in text and "seeds 10 to 19" in text and "list 0" in text
    assert "`full`: fail" in text and "`pp0`: pass" in text
