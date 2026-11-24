"""E12: an entorhinal layer II code feeds DG and CA3's perforant input, while
CA1 keeps the vision code (its EC3 input and the code R1 compares with).
With no layer installed, E10's runner is unchanged."""

import torch

from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc

from test_foundations import small_gains, small_list

ARMS = ["intact", "no_dg", "no_ca3", "vc_baseline"]


def layer(X, seed):
    """A stand-in layer: 300 units, each the positive part of a fixed random
    sum of 20 input units, seeded by the list."""
    g = torch.Generator().manual_seed(int(seed) + 11)
    idx = torch.randint(X.shape[1], (300, 20), generator=g)
    Y = X.float()[:, idx].sum(dim=2)
    return (Y - Y.mean(dim=1, keepdim=True)).clamp_min(0)


def run(lst, codes, close, cfg, gains):
    return fd.run_list(codes, lst, 3, torch.zeros(600), ARMS, cfg, gains, close=close,
                       conditions=("full",))


def test_no_layer_and_an_identity_layer_give_e10_exactly(monkeypatch):
    codes, lst, close, study = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study, 3)
    a = run(lst, codes, close, cfg, gains)
    monkeypatch.setattr(fd, "LAYER2", lambda X, seed: X)
    b = run(lst, codes, close, cfg, gains)
    assert a["conditions"]["full"]["signal"] == b["conditions"]["full"]["signal"]
    assert a["conditions"]["full"]["ca3"] == b["conditions"]["full"]["ca3"]


def test_layer2_feeds_dg_and_ca3_and_ca1_keeps_the_vision_code(monkeypatch):
    codes, lst, close, study = small_list()
    cfg = rc.scaled_model(8000)
    monkeypatch.setattr(fd, "LAYER2", layer)
    gains = small_gains(cfg, layer(study, 3), 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study, test, 3, cfg, torch.zeros(600))
    assert shared.l2_study.shape == (study.shape[0], 300)
    assert shared.C.shape[1] == 300 and shared.drive_study.shape[1] == cfg["dg_units"]
    assert torch.equal(shared.study_codes, study)
    st = fd.Study(shared, "full", cfg, gains)
    mem = fd.Memory(study, st.stored, shared.C, 3, torch.zeros(600), cfg, shared, st.k,
                    scale=st.S, potentiated=st.potentiated)
    assert mem.pp.W.shape[1] == 300
    assert mem.ca1.ec_dim == study.shape[1]
    out = run(lst, codes, close, cfg, gains)
    sig = out["conditions"]["full"]["signal"]["r1"]
    for arm in ("intact", "no_dg"):
        assert all(x == x for x in sig[arm])
