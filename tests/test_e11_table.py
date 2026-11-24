"""scripts/make_e11_table.py: lure sets, rates, lesion arms and verdicts."""

import importlib.util
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e11t", REPO / "scripts" / "make_e11_table.py")
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)


def items():
    # 2 repeats, 1 other-drawer lure, 2 foils, 2 closer lures (levels 1, 2)
    return {"types": [0, 0, 1, 2, 2, 3, 3], "level": [0, 0, 0, 0, 0, 1, 2],
            "similarity": [1.0, 1.0, 0.5, None, None, 0.9, 0.8],
            "signal": {"r1": {"intact": [0.99, 0.99, 0.7, 0.1, 0.1, 0.7, 0.1],
                              "ca1_partial": [0.1] * 7}}}


THR = {"old": 0.9, "q_old": 0.0, "new": 0.5, "q_new": 0.0}


def test_closer_set_and_rates():
    it = items()
    types, bins, keep = T.lure_set(it["types"], it["level"], it["similarity"], "close", None)
    P = T.hippocampal_answers(it, "intact", THR)
    r = T.rates_from(P, types, bins, keep)
    assert r["repeat"]["old"] == 1.0 and r["foil"]["new"] == 1.0
    assert r["lure"]["similar"] == 0.5 and r["lure"]["new"] == 0.5
    assert r["by_level"]["similar"] == [1.0, 0.0]
    assert r["rec"] == 1.0 and r["ldi"] == 0.5


def test_arms():
    it = items()
    f = torch.tensor([1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 1.0], dtype=torch.float64)
    fthr = {"theta": 0.5, "q": 0.0}
    none = T.answers(it, f, "no_hippocampus", THR, fthr, "A")
    assert torch.allclose(none[:, 0], f)
    assert torch.allclose(T.answers(it, f, "no_perirhinal", THR, fthr, "A"),
                          T.hippocampal_answers(it, "intact", THR))
    b = T.answers(it, f, "intact", THR, fthr, "B")
    assert b[5, 1] == 1.0 and b[6, 0] == 1.0      # similar stays similar; new turns old


def sc(old_lure, rec=0.78, ldi=0.35, foil_old=0.03, alone_old=0.015, lesion_old=None, sim_fall=0.2):
    def s(v):
        return {"mean": v, "std": 0.0, "values": [v] * 10}
    base = {"lure old": s(old_lure), "rec": s(rec), "ldi": s(ldi), "foil old": s(foil_old),
            "repeat old": s(0.9), "lure similar": s(0.4), "lure new": s(0.2)}
    for j, v in enumerate([0.6, 0.5, 0.4, 0.3, 0.2]):
        base["lure old L{}".format(j + 1)] = s(v)
    alone = dict(base, **{"lure old": s(alone_old), "repeat old": s(0.75), "rec": s(0.75), "ldi": s(0.34)})
    les = dict(base, **{"lure old": s(old_lure if lesion_old is None else lesion_old),
                        "lure similar": s(0.4 - sim_fall)})
    return {"intact": base, "no_perirhinal": alone, "no_hippocampus": les, "ca1_partial": les}


def test_verdicts():
    p = T.predictions(sc(0.40), True)
    assert p["H1"][0] == "supported" and p["H2"][0] == "supported" and p["H3"][0] == "supported"
    assert p["H4"][0] == "supported" and p["H5 (hippocampus removed)"][0] == "supported"
    assert p["7"][0] == "held"
    p = T.predictions(sc(0.02, lesion_old=0.0, sim_fall=0.0), False)
    assert p["H1"][0] == "falsified" and p["H4"][0] == "weakened"   # repeats still fall by 0.15
    assert p["H5 (57% of CA1 removed)"][0] == "weakened"
    assert p["7"][0] == "failed"
    p = T.predictions(sc(0.60), True)
    assert p["H1"][0] == "weakened"


def test_sign_test():
    assert T.sign_test(10, 10) < 0.002
    assert T.sign_test(5, 10) == 1.0
