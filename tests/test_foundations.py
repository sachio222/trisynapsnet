"""E10: no DG record, feedback inhibition in DG and CA3, mossy input at its
in-vivo strength with feedforward inhibition, the CA1 comparator, CA3's
self-sustained activity and a partial CA1 lesion."""

import argparse

import pytest
import torch

from trisynapsnet.eval import behaviour as bh
from trisynapsnet.eval import dgrecall as dr
from trisynapsnet.eval import foundations as fd
from trisynapsnet.eval import recognition as rc
from trisynapsnet.model import modules

from test_behaviour import fake_codes, sparse_codes


# ------------------------------------------------------------ settings

def test_strengths_are_zuccas_values_over_a_recurrent_synapse():
    s = fd.SETTINGS
    assert s["invivo"]["mossy"] == pytest.approx(0.48 / 0.56)
    assert s["invivo"]["ffi"] == pytest.approx(3.32 / 0.56)
    assert s["invivo0.32"]["mossy"] == pytest.approx(0.18 / 0.56)
    assert s["invivo0.32"]["ffi"] == pytest.approx(2.98 / 0.56)
    assert s["invivo3.02"]["mossy"] == pytest.approx(1.69 / 0.56)
    assert s["invivo3.02"]["ffi"] == pytest.approx(2.19 / 0.56)
    assert [round(s[c]["mossy"], 2) for c in ("invivo0.32", "invivo", "invivo3.02")] == \
        [0.32, 0.86, 3.02]
    assert round(s["invivo"]["ffi"], 1) == 5.9


def test_each_condition_adds_one_thing():
    s = fd.SETTINGS
    assert fd.CONDITIONS[:2] == ("e9_ec", "e9_dg1.9")
    assert s["norecord"] == fd.setting(False, dr.MOSSY_UNITS_LOW)
    # fix 2 adds feedback inhibition and its threshold, nothing else
    assert s["inhibition"] == dict(s["norecord"], inhibition=True, theta=3.3)
    # fix 3 changes the mossy input and adds its feedforward inhibition
    diff = {k for k in s["invivo"] if s["invivo"][k] != s["inhibition"][k]}
    assert diff == {"mossy", "ffi", "spread"}
    for c, changed in (("target5", "target"), ("target14", "target"), ("theta7.3", "theta"),
                       ("localffi", "spread"), ("invivo0.32", "mossy"),
                       ("invivo3.02", "mossy")):
        d = {k for k in s[c] if s[c][k] != s["invivo"][k]}
        assert changed in d and d <= {changed, "ffi"}
    assert fd.MAIN == "invivo"


def test_conditions_that_differ_only_at_recall_share_a_study():
    assert fd.study_key("localffi") == fd.study_key("invivo")
    assert fd.gain_name("localffi") == "invivo"
    keys = {fd.study_key(c) for c in fd.SETTINGS}
    assert len(keys) == len(fd.SETTINGS) - 1


# ------------------------------------------------------------ fix 1: no DG record

def test_a_recently_studied_repeat_now_gets_its_study_pattern_back():
    codes = sparse_codes(12, 300, 40, seed=1)
    dg = rc.StreamDG(300, 400, 8, gamma=0.95, knockout=0.25, seed=3)
    # E9: the record shapes each study pattern and, frozen at the end of
    # study, the response at test; the last drawing studied comes back
    # with a different DG response.
    with_record = dg(codes)
    test_e9 = dr.dg_response(dg, codes[-1:], dr.end_of_study_record(with_record, 0.95))
    assert not torch.equal(test_e9[0], with_record[-1])
    # E10: no record; study and test responses come from the same weights.
    study = fd.dg_kwta(dg.drive(codes), 8)
    test = fd.dg_kwta(dg.drive(codes[-1:]), 8)
    assert torch.equal(test[0], study[-1])
    alone = torch.cat([fd.dg_kwta(dg.drive(codes[i:i + 1]), 8) for i in range(12)])
    assert torch.equal(alone, study)
    # and under feedback inhibition
    g, _, _ = fd.calibrate_gain(dg.drive(codes).sort(dim=1, descending=True).values, 8, 0.0)
    s = fd.dg_inhibition(dg.drive(codes), g)
    assert torch.equal(fd.dg_inhibition(dg.drive(codes[-1:]), g)[0], s[-1])


# ------------------------------------------------------------ fix 2: feedback inhibition

def brute_force(E, gain, theta):
    """The largest top-n set in which every cell passes E - gain n >= theta."""
    order = E.argsort(descending=True)
    best = 0
    for n in range(1, len(E) + 1):
        if E[order[n - 1]] - gain * n >= theta:
            best = n
    out = torch.zeros_like(E)
    out[order[:best]] = 1
    return out


def test_feedback_inhibition_keeps_the_cells_that_pass_against_their_own_activity():
    g = torch.Generator().manual_seed(0)
    E = torch.randn(30, 50, generator=g) * 3 + 2
    for gain, theta in ((0.0, 2.0), (0.2, 1.0), (1.0, 0.0), (0.05, 3.3)):
        out = fd.feedback_inhibition(E, gain, theta)
        for i in range(30):
            assert torch.equal(out[i], brute_force(E[i], gain, theta))
            n = out[i].sum()
            if n:
                assert (E[i][out[i] > 0] - gain * n >= theta).all()


def test_tied_cells_fire_together_or_not_at_all():
    E = torch.tensor([[5.0, 5, 5, 1]])
    assert fd.feedback_inhibition(E, 1.0, 1.0)[0].tolist() == [1, 1, 1, 0]
    # all four could fire only if 5 - 1.5 x 4 >= 0; three of four would
    # split the tie, so none fires
    assert fd.feedback_inhibition(torch.full((1, 4), 5.0), 1.5, 0.0).sum() == 0
    E = torch.tensor([[9.0, 5, 5, 5, 1]])
    assert fd.feedback_inhibition(E, 1.5, 0.0)[0].tolist() == [1, 0, 0, 0, 0]
    vals = E.sort(dim=1, descending=True).values
    assert fd.active_counts(vals, 1.5, 0.0).tolist() == [1]


def test_activity_falls_as_the_gain_rises_and_a_weak_input_fires_nothing():
    E = torch.linspace(10, 0, 100)[None, :]
    counts = [fd.feedback_inhibition(E, g, 1.0).sum().item() for g in (0.0, 0.1, 0.5, 2.0)]
    assert counts == sorted(counts, reverse=True) and counts[0] > counts[-1]
    assert fd.feedback_inhibition(torch.full((1, 20), 3.0), 0.0, 3.3).sum() == 0
    assert fd.feedback_inhibition(torch.full((1, 20), 3.4), 0.2, 3.3).sum() == 0


def test_inhibition_one_round_late_alternates_where_the_same_round_holds_still():
    # A DG-like input: 2,000 cells, drive spread like a normal variable, a
    # gain that puts the self-consistent activity near 2%. Counted one
    # round late (the proposal's literal rule), activity alternates between
    # many and few cells and never settles; counted within the round it has
    # one value.
    g = torch.Generator().manual_seed(1)
    E = torch.randn(1, 2000, generator=g)
    sorted_vals = E.sort(dim=1, descending=True).values
    gain, act, _ = fd.calibrate_gain(sorted_vals, 40, 0.0)
    late = fd.one_round_late(E, gain, 0.0, 40)[0]
    assert late[-1] != late[-2]
    assert (late[-10:] - act).abs().min() > 5
    within = fd.feedback_inhibition(E, gain, 0.0).sum().item()
    assert abs(within - 40) <= 2


def test_gain_calibration_reaches_the_target_or_says_it_cannot():
    g = torch.Generator().manual_seed(2)
    vals = (torch.rand(200, 300, generator=g) * 10).sort(dim=1, descending=True).values
    gain, act, ok = fd.calibrate_gain(vals, 12, 1.0)
    assert ok and abs(act - 12) < 0.5 and gain > 0
    assert fd.active_counts(vals, gain, 1.0).float().mean().item() == pytest.approx(act)
    gain, act, ok = fd.calibrate_gain(vals * 0.05, 12, 1.0)
    assert gain == 0.0 and not ok and act < 12


# ------------------------------------------------------------ attractor dynamics under inhibition

def stored_ca3(n=200, k=10, n_pat=8, seed=0):
    g = torch.Generator().manual_seed(seed)
    pats = torch.zeros(n_pat, n)
    for p in range(n_pat):
        pats[p, torch.randperm(n, generator=g)[:k]] = 1
    ca3 = modules.CA3(n, n_iter=70, k=k, start="cue")
    ca3.train(pats, "willshaw")
    return ca3, pats


def test_a_stored_pattern_holds_itself_and_a_random_state_dies_out():
    ca3, pats = stored_ca3()
    g = torch.Generator().manual_seed(3)
    rand = torch.zeros(1, 200)
    rand[0, torch.randperm(200, generator=g)[:10]] = 1
    states = torch.cat([pats[:1], rand])
    gain, theta = 0.2, 3.3
    after, rounds, fixed = fd.withdraw(ca3.W, states, None, gain, theta)
    # pattern 0: each cell gets 9 units from the rest, 9 - 0.2 x 10 >= 3.3;
    # the best cell outside it gets 5, and 5 - 0.2 x 11 < 3.3
    assert torch.equal(after[0], pats[0])
    # a random state has few potentiated pairs: nothing passes
    assert after[1].sum() == 0
    assert fixed.all()


def test_feedforward_inhibition_arrives_one_round_after_the_excitation():
    W = torch.zeros(4, 4)
    start = torch.zeros(1, 4)
    ext = torch.tensor([[5.0, 0, 0, 0]])
    ffi = torch.tensor([[4.0, 4, 4, 4]])
    final, rounds, fixed, cycle = fd.fi_dynamics(W, start, ext, ffi, 0.0, 3.3)
    # round 1: cell 0 fires on 5 units; from round 2: 5 - 4 < 3.3, silent
    assert final.sum() == 0 and fixed.all() and rounds.item() == 2


def test_alternating_states_are_logged_and_the_last_one_kept():
    W = torch.zeros(4, 4)
    W[0, 2] = W[0, 3] = W[1, 2] = W[1, 3] = 5.0    # cells 0, 1 drive 2, 3
    W[2, 0] = W[2, 1] = W[3, 0] = W[3, 1] = 5.0    # and 2, 3 drive 0, 1
    start = torch.tensor([[1.0, 1, 0, 0]])
    final, rounds, fixed, cycle = fd.fi_dynamics(W, start, torch.zeros(1, 4), None, 0.0, 3.3)
    assert cycle.all() and not fixed.any()
    assert final.sum() == 2


def test_feedforward_inhibition_even_or_local():
    counts = torch.tensor([[0.0, 2, 4, 2]])
    even = fd.feedforward_inhibition(counts, 5.9, "even")
    local = fd.feedforward_inhibition(counts, 5.9, "local")
    assert torch.allclose(even, torch.full((1, 4), 5.9 * 2))
    assert torch.allclose(local, 5.9 * counts)
    assert even.sum().item() == pytest.approx(local.sum().item())


def test_mossy_counts_count_active_inputs():
    mossy = rc.MossyFibres(300, 20, in_degree=10, seed=2)
    D = torch.zeros(2, 300)
    D[0, mossy.idx[3, :4]] = 1
    counts = fd.mossy_counts(mossy, D)
    assert counts[0, 3].item() == 4
    assert counts[1].sum() == 0
    w1 = rc.MossyFibres(300, 20, in_degree=10, seed=2)
    w1.w = torch.ones_like(w1.w)
    assert torch.allclose(w1.drive(D), counts)


def test_symmetric_overlap():
    a = torch.tensor([[1.0, 1, 1, 1, 0, 0]])
    b = torch.tensor([[1.0, 1, 0, 0, 0, 0]])
    assert fd.symmetric_overlap(a, b).item() == pytest.approx(0.5)
    assert fd.symmetric_overlap(torch.zeros(1, 6), torch.zeros(1, 6)).item() == 0
    stored = torch.cat([b, a])
    assert fd.best_overlap(a, stored).item() == 1.0


# ------------------------------------------------------------ CA1

def test_ca1_with_no_ca3_input_returns_nothing():
    ca1 = fd.CA1Quiet(50, 30, 400, 0.02, 0.6, 1.0, seed=1)
    X = torch.zeros(3, 50)
    X[0, :10] = 1
    E = sparse_codes(3, 30, 8, seed=2)
    ca1.store(X[:1], E[:1])
    out = ca1.respond(X)
    assert out[0].sum() > 0
    assert out[1].sum() == 0
    assert ca1.reinstate(out[1:2]).abs().sum() == 0


def test_partial_ca1_keeps_its_survivors_and_their_share_of_activity():
    alive = fd.ca1_survivors(1000, 0.57, seed=4)
    assert alive.sum().item() == 1000 - rc.half_up(570)
    assert torch.equal(alive, fd.ca1_survivors(1000, 0.57, seed=4))
    full = fd.CA1Quiet(60, 30, 1000, 0.01, 0.6, 0.5, seed=5)
    part = fd.CA1Partial(full, alive)
    assert part.units == int(alive.sum()) and part.m == round(0.01 * part.units)
    assert torch.equal(part.C, full.C[alive])
    E = sparse_codes(4, 30, 8, seed=6)
    with pytest.raises(ValueError):
        part.plateaus(E)
    part.given_plateaus = full.plateaus(E)[:, alive]
    X = torch.zeros(4, 60)
    X[:, :6] = 1
    part.store(X, E)
    assert part.T.shape == (4, part.units)
    assert part.respond(X[:1]).sum().item() <= part.m


def test_one_state_and_a_batch_give_ca1_the_same_input():
    ca1 = fd.CA1Quiet(80, 30, 500, 0.02, 0.6, 1.0, seed=7)
    X = (torch.rand(5, 80, generator=torch.Generator().manual_seed(8)) < 0.1).float()
    ca1.store(X, sparse_codes(5, 30, 8, seed=9))
    state = ca1.generator.get_state()
    batch = torch.cat([ca1.respond(X[i:i + 1]) for i in range(5)])
    ca1.generator.set_state(state)
    h = X @ ca1.W.T
    for i in range(5):
        jitter = 0.5 * torch.rand(1, 500, generator=ca1.generator)
        ref = modules.kwta(h[i:i + 1] + jitter, ca1.m) * (h[i:i + 1] > 0).float()
        assert torch.equal(batch[i:i + 1], ref)


def test_plateaus_come_from_ca1s_own_rule():
    cfg = rc.scaled_model(8000)
    E = sparse_codes(6, 40, 8, seed=10)
    base = E.mean(dim=0)
    ref = rc.CA1Sparse(cfg["ca3_units"], 40, cfg["ca1_units"], cfg["ca1_plateau_share"],
                       cfg["ca1_connect"], cfg["ca1_gate"], seed=11, ec3_baseline=base)
    assert torch.equal(fd.plateau_source(cfg, 40, 11, base).plateaus(E), ref.plateaus(E))


def test_feedback_inhibition_widens_its_search_when_many_cells_pass():
    E = torch.linspace(100, 50, 3000)[None, :]
    out = fd.feedback_inhibition(E, 0.0, 10.0)
    assert out.sum() == 3000
    out = fd.feedback_inhibition(E, 0.05, 10.0)
    assert torch.equal(out[0], brute_force(E[0], 0.05, 10.0))


# ------------------------------------------------------------ the runner

def small_list(n_characters=40, dim=600, load=10, seed=4):
    codes, _ = fake_codes(n_characters=n_characters, dim=dim)
    lst = bh.build_list(codes.n_characters, load, 1, torch.Generator().manual_seed(seed))
    study = codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()])
    src = lst["paired"][lst["types"] == 1]
    close = (torch.cat([study[src]] * 5), torch.arange(1, 6).repeat_interleave(len(src)),
             torch.cat([src] * 5))
    return codes, lst, close, study


def small_gains(cfg, study, seed):
    """Gains set as cmd_gains sets them, on one small list's study."""
    dg = rc.StreamDG(study.shape[1], cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                     cfg["dg_knockout"], seed=seed)
    drive = dg.drive(study)
    k = fd.target_count(fd.DG_TARGET, cfg["dg_units"])
    g_dg, _, _ = fd.calibrate_gain(drive.sort(dim=1, descending=True).values, k, 0.0)
    mossy = rc.MossyFibres(cfg["dg_units"], cfg["ca3_units"], cfg["mossy_in_degree"], seed)
    norm = mossy.drive(fd.dg_inhibition(drive, g_dg)) / mossy.w.mean().item()
    norm = norm.sort(dim=1, descending=True).values
    out = {"dg": {"gain": g_dg}, "ca3": {}}
    for c in fd.INHIBITION_CONDITIONS:
        s = fd.SETTINGS[c]
        g, _, _ = fd.calibrate_gain(norm * s["mossy"],
                                    fd.target_count(s["target"], cfg["ca3_units"]), s["theta"])
        out["ca3"][fd.gain_name(c)] = {"gain": g}
    return out


@pytest.fixture(scope="module")
def small_run():
    codes, lst, close, study = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study, 3)
    out = fd.run_list(codes, lst, 3, torch.zeros(600), list(fd.ARMS), cfg, gains, close=close)
    return codes, lst, close, cfg, gains, out


def test_reproduction_conditions_are_e9s_runner_exactly(small_run):
    codes, lst, close, cfg, gains, out = small_run
    ref = dr.run_list(codes, lst, 3, torch.zeros(600), list(rc.ARMS), cfg, close=close,
                      conditions=("ec", "dg1.9"))
    for c, e9c in fd.REPRO.items():
        assert out["conditions"][c]["signal"] == ref["conditions"][e9c]["signal"]
        assert out["conditions"][c]["ca3"] == ref["conditions"][e9c]["ca3"]


def test_every_condition_has_every_arm_and_readout(small_run):
    codes, lst, close, cfg, gains, out = small_run
    n = len(out["types"])
    for c in fd.CONDITIONS:
        sig = out["conditions"][c]["signal"]
        arms = rc.ARMS if c in fd.REPRO else fd.ARMS
        for r in fd.READOUTS:
            assert set(sig[r]) == set(arms)
            assert all(len(v) == n for v in sig[r].values())
        if c in fd.SETTINGS:
            for r in ("r2", "r3", "r3s"):
                assert all(v == 0 for v in sig[r]["no_recurrent"])
                assert sig[r]["ca1_partial"] == sig[r]["intact"]
            assert out["conditions"][c]["ca3"]["no_dg"]["dg_follow"] == [-1.0] * n
            assert all(v == pytest.approx(1.0) for v, t in
                       zip(out["conditions"][c]["dg_paired_overlap"], out["types"]) if t == 0)


def test_feedback_inhibition_conditions_log_sustained_activity(small_run):
    codes, lst, close, cfg, gains, out = small_run
    for c in fd.SETTINGS:
        log = out["conditions"][c]["ca3"]["intact"]
        has = "sustained_share" in log
        assert has == fd.SETTINGS[c]["inhibition"]
        assert {"paired_overlap", "best_overlap", "final_cells", "rounds", "fixed",
                "cycle"} <= set(log)
        if has:
            k = fd.target_count(fd.SETTINGS[c]["target"], cfg["ca3_units"])
            assert log["sustained_share"] == pytest.approx([x / k for x in log["sustained_cells"]])
            # no recurrent synapses: nothing can hold itself
            assert all(x == 0 for x in out["conditions"][c]["ca3"]["no_recurrent"]
                       ["sustained_cells"])


def test_no_ca3_and_the_vision_code_need_no_condition(small_run):
    codes, lst, close, cfg, gains, out = small_run
    base = out["conditions"]["norecord"]["signal"]
    for c in fd.SETTINGS:
        assert out["conditions"][c]["signal"]["r1"]["vc_baseline"] == base["r1"]["vc_baseline"]


def test_probe_reports_no_outcome_measure():
    import inspect
    src = inspect.getsource(fd.cmd_probe)
    for word in ("rates", "ldi", "rec(", "threshold", "sustained", "overlap"):
        assert word not in src


# ------------------------------------------------------------ block-wise draws

def test_block_draws_give_the_same_wiring():
    ref = rc.CA1Sparse(70, 30, 2100, 0.01, 0.6, 0.5, seed=12)
    mine = fd.CA1Quiet(70, 30, 2100, 0.01, 0.6, 0.5, seed=12, block=500)
    assert torch.equal(mine.C, ref.C) and mine.m == ref.m
    assert torch.equal(mine.generator.get_state(), ref.generator.get_state())
    C = rc.wire_perforant(300, 500, 13)
    for keep in (0.75, 0.5, 0.25):
        assert torch.equal(fd.thin(C, keep, 14, block=64), bh.thin(C, keep, 14))
    codes = sparse_codes(6, 500, 40, seed=15)
    a, b = fd.pp_patterns(C, codes, 7, block=64), bh.pp_patterns(C, codes, 7)
    assert (a * b).sum(dim=1).min() >= 6
