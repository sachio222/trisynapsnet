"""E10 controls: the edits of the entorhinal code and the restrictions on potentiation."""

import importlib.util
import json
from pathlib import Path

import torch

from trisynapsnet.eval import foundations as fd

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_controls", REPO / "scripts" / "e10_controls.py")
ct = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ct)


def part(d=30, n=1000, on=60):
    g = torch.Generator().manual_seed(0)
    act = torch.zeros(d, n, dtype=torch.bool)
    hub = torch.randperm(n, generator=g)[:20]
    for i in range(d):
        act[i, hub] = True
        act[i, torch.randperm(n, generator=g)[:on]] = True
    return {"act": act}


def test_code_edits_keep_the_number_of_active_units_and_lower_the_overlap():
    for edit in (ct.permute_code, ct.keep_share(0.5), ct.swap_hubs):
        p = part()
        before = p["act"].clone()
        edit(p, 5)
        assert torch.equal(p["act"].sum(1), before.sum(1))
        assert fd.overlap_ratio(p["act"]) < fd.overlap_ratio(before)


def test_dropping_hubs_only_removes_units():
    p = part()
    before = p["act"].clone()
    ct.drop_hubs(p, 5)
    assert not (p["act"] & ~before).any()
    assert p["act"].float().mean(0).max() <= 0.5


def test_one_inhibition_is_level_wherever_there_was_any():
    p = {"ffi": torch.tensor([[0.0, 3.0, 30.0]])}
    ct.one_inhibition(p, 0)
    level = fd._mossy(fd.GRANULE_FIELD_HZ)["ffi"]
    assert torch.allclose(p["ffi"], torch.tensor([[0.0, level, level]]))


def test_restrictions_limit_which_pairs_potentiate():
    thorny = torch.tensor([[True, True, False, False]])
    s = dict(fd.SETTINGS["full"], event_f=1.0)
    C = (~torch.eye(4, dtype=torch.bool))[None]
    on = torch.arange(4)
    wanted = {"onto_thorny": lambda i, j: j < 2, "thorny_pairs": lambda i, j: i < 2 and j < 2,
              "no_athorny_pairs": lambda i, j: i < 2 or j < 2}
    for mode, ok in wanted.items():
        r = fd.StudyRecurrent(thorny, s, C)
        before = r.W.clone()
        ct.restricted(mode)(r, 0, on, event=0, f=1.0, seed=1)
        changed = (r.W[0] != before[0])
        for i in range(4):
            for j in range(4):
                if i != j:
                    assert bool(changed[i, j]) == ok(i, j), (mode, i, j)


def test_every_control_has_settings_and_the_merge_keeps_the_declared_order(tmp_path):
    c = ct.controls()
    assert all(v[0]["inhibition"] for v in c.values()) and len(c) == 45
    names = list(c)
    m = {"ratio": 2.0, "first": 1.0, "last": 1.5, "top6": 0.3, "cells": 68.0, "thorny": 1.0,
         "ec_ratio": 6.6, "verdict": {"pass": True}}
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text(json.dumps({"controls": {names[3]: m}, "peak_rss_gb": 1.0}))
    b.write_text(json.dumps({"controls": {names[0]: m}, "peak_rss_gb": 2.0}))
    ct.main(["--merge", str(a), str(b), "--out-json", str(tmp_path / "o.json"),
             "--out-md", str(tmp_path / "o.md")])
    out = json.loads((tmp_path / "o.json").read_text())
    assert list(out["controls"]) == [names[0], names[3]]
