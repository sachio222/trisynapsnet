"""E10: no DG record, feedback inhibition in DG (saturating) and CA3, mossy
input at its in-vivo strength with feedforward inhibition, the CA1
comparator, direct entorhinal input to CA1, unpotentiated synapses at their
measured strength, two CA3 pyramidal cell types, CA3's self-sustained
activity and a partial CA1 lesion."""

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
    # granule cells in their firing field: average peak 6.44 Hz (GoodSmith
    # and colleagues 2017); the pair between Zucca's 3 Hz and 10 Hz values
    assert fd.GRANULE_FIELD_HZ == 6.44
    w = (6.44 - 3) / 7
    assert s["full"]["mossy"] == pytest.approx((0.89 + w * 0.80) / 0.56)
    assert s["full"]["ffi"] == pytest.approx((3.87 - w * 1.68) / 0.56)
    assert fd.zucca_at(3) == (0.89, -3.87) and fd.zucca_at(10) == (1.69, -2.19)
    assert s["mossy1.59"]["mossy"] == pytest.approx(0.89 / 0.56)
    assert s["mossy1.59"]["ffi"] == pytest.approx(3.87 / 0.56)
    assert s["mossy3.02"]["mossy"] == pytest.approx(1.69 / 0.56)
    assert s["mossy3.02"]["ffi"] == pytest.approx(2.19 / 0.56)
    assert s["mossy0.86"]["mossy"] == pytest.approx(0.48 / 0.56)
    assert s["mossy0.86"]["ffi"] == pytest.approx(3.32 / 0.56)
    assert [round(s[c]["mossy"], 2) for c in ("mossy0.86", "mossy1.59", "full", "mossy3.02")] \
        == [0.86, 1.59, 2.29, 3.02]
    assert round(s["full"]["ffi"], 2) == 5.44


def test_fix_5_and_fix_7_values_are_the_measured_ones():
    # Bittner and colleagues 2015: plateaus raise in-field peak firing ~30%
    assert fd.PLATEAU_GAIN == 1.30
    # Zheng and colleagues 2026: 24% sparsely thorny; range 12% to 34%
    assert fd.ATHORNY_SHARE == 0.24 and fd.ATHORNY_RANGE == (0.12, 0.34)
    # Sammons and colleagues 2024: A->A 15%, T->A 11%, T->T 8%, A->T 4%;
    # Watson, Vargas-Barroso and Jonas 2025: 9/400, 17/561, 58/1592, 1/561
    assert fd.SAMMONS_RATES == (0.15, 0.11, 0.08, 0.04)
    assert fd.WATSON_RATES == pytest.approx((9 / 400, 17 / 561, 58 / 1592, 1 / 561))
    S = fd.type_scales(fd.SAMMONS_RATES)
    # [presynaptic, postsynaptic], 0 athorny, 1 thorny; over T->T
    assert torch.allclose(S, torch.tensor([[1.875, 0.5], [1.375, 1.0]]))
    # recorded rheobase, medians, 100 against 250 pA (Linaro, Levy and Hunt
    # 2022, S1 Table); range: equal, 77.2 / 127.7 (Watson, Vargas-Barroso
    # and Jonas 2025), 69 / 200 (their models)
    assert fd.ATHORNY_THETA == pytest.approx(0.4)
    assert fd.ATHORNY_THETA_RANGE == pytest.approx(
        {"athorny_theta1": 1.0, "athorny_theta0.60": 77.2 / 127.7, "athorny_theta0.345": 0.345})
    # mossy facilitation in a burst (Vyleta, Borges-Merjane and Jonas 2016);
    # upper bound 501% after a 20 Hz train in vivo (Zucca and colleagues 2017)
    assert fd.FACILITATION == (1.0, 2.57, 3.12) and fd.FACILITATION_HIGH == (1.0, 2.57, 5.01)
    assert [fd.facilitated(torch.tensor(2.0), fd.FACILITATION, t).item()
            for t in (1, 2, 3, 9)] == pytest.approx([2.0, 5.14, 6.24, 6.24])
    W = fd.type_scales(fd.WATSON_RATES)
    assert W[1, 1] == 1.0 and W[0, 1] == pytest.approx((1 / 561) / (58 / 1592))


def test_fix_6_values_are_the_measured_ones():
    # Unpotentiated synapses at their recorded strength: a recurrent
    # synapse 0.56 mV (Guzman and colleagues 2016), the unit; a perforant
    # synapse 0.34 mV (Baker and colleagues 2011)
    assert fd.REC_BASE == 1.0
    assert fd.PP_BASE == pytest.approx(0.34 / 0.56)
    # potentiated over unpotentiated: CA3-CA3 pairing 178% (Mishra and
    # colleagues 2016), range 155% and 319% (unitary pairs, Debanne and
    # colleagues 1998); perforant path to CA3, associative 156.7% (McMahon
    # and Barrionuevo 2002), range 132.1% (same paper) to 156.7%
    assert fd.REC_LTP == 1.78 and fd.REC_LTP_RANGE == (1.55, 3.19)
    assert fd.PP_LTP == pytest.approx(1.567) and fd.PP_LTP_RANGE == (1.321, 1.567)


def test_each_knockout_removes_one_fix_from_the_full_model():
    s = fd.SETTINGS
    full = s["full"]
    assert fd.CONDITIONS[:3] == ("e9_ec", "e9_dg1.9", "full") and fd.MAIN == "full"
    assert full["inhibition"] and not full["record"] and full["naive"]
    assert full["mossy"] == fd._mossy(6.44)["mossy"] and full["spread"] == "even"
    assert full["plateau_gain"] == fd.PLATEAU_GAIN and full["athorny"] == fd.ATHORNY_SHARE
    assert full["rates"] == fd.SAMMONS_RATES and full["athorny_theta"] == fd.ATHORNY_THETA
    removed = {"ko_record": {"record"}, "ko_inhibition": {"inhibition"},
               "ko_mossy": {"mossy", "ffi", "spread", "facilitation"},
               "ko_ec_ca1": {"plateau_gain"}, "ko_naive": {"naive", "rec_ltp", "pp_ltp"},
               "ko_celltypes": {"athorny", "rates", "athorny_theta"}}
    assert tuple(removed) == fd.KNOCKOUTS
    for c, keys in removed.items():
        d = {k for k in s[c] if s[c][k] != full[k]}
        assert d == keys - ({"facilitation"} if full["facilitation"] is None else set())
    assert s["ko_mossy"]["mossy"] == dr.MOSSY_UNITS_MAIN and s["ko_mossy"]["ffi"] is None
    assert s["ko_record"]["record"] and not s["ko_inhibition"]["inhibition"]
    for c, changed in (("target5", {"target"}), ("target14", {"target"}),
                       ("theta7.3", {"theta"}), ("localffi", {"spread"}),
                       ("mossy0.86", {"mossy", "ffi"}), ("mossy1.59", {"mossy", "ffi"}),
                       ("mossy3.02", {"mossy", "ffi"}),
                       ("athorny12", {"athorny"}), ("athorny34", {"athorny"}),
                       ("ltp_low", {"rec_ltp", "pp_ltp"}), ("ltp_high", {"rec_ltp"}),
                       ("rates_watson", {"rates"}), ("athorny_theta1", {"athorny_theta"}),
                       ("athorny_theta0.60", {"athorny_theta"}),
                       ("athorny_theta0.345", {"athorny_theta"}),
                       ("facil_high", {"facilitation"})):
        d = {k for k in s[c] if s[c][k] != full[k]}
        assert d == changed
    assert (s["ltp_low"]["rec_ltp"], s["ltp_low"]["pp_ltp"]) == (1.55, 1.321)
    assert (s["ltp_high"]["rec_ltp"], s["ltp_high"]["pp_ltp"]) == (3.19, 1.567)
    assert s["athorny_theta1"]["athorny_theta"] == 1.0
    assert set(fd.CONDITIONS) == set(fd.REPRO) | {"full", "localffi"} | set(fd.KNOCKOUTS) | \
        set(fd.RANGES)


def test_only_the_ca1_plateau_gain_leaves_the_study_unchanged():
    # every other setting acts at study (feedforward inhibition and earlier
    # drawings' potentiated synapses are present as each pattern forms)
    assert fd.study_key("ko_ec_ca1") == fd.study_key("full")
    assert fd.gain_name("ko_ec_ca1") == "full"
    for c in ("ltp_low", "ltp_high", "localffi"):
        assert fd.study_key(c) != fd.study_key("full")
    assert len(fd.study_names()) == len(fd.SETTINGS) - 1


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


def brute_force_cap(E, gain, theta, cap):
    """The largest top-n set in which every cell passes E - gain min(n, cap) >= theta."""
    order = E.argsort(descending=True)
    best = 0
    for n in range(1, len(E) + 1):
        if E[order[n - 1]] - gain * min(n, cap) >= theta:
            best = n
    out = torch.zeros_like(E)
    out[order[:best]] = 1
    return out


def test_saturating_inhibition_stops_growing_at_its_cap():
    # Braganza and colleagues 2020: DG feedback inhibition rises with the
    # share of active granule cells and levels off near 4%. Beyond the cap
    # the inhibition is fixed, so every cell above theta + gain x cap fires.
    g = torch.Generator().manual_seed(5)
    E = torch.randn(40, 200, generator=g) * 3 + 2
    for gain, theta, cap in ((0.2, 1.0, 8), (0.05, 0.0, 30), (1.0, 0.0, 1), (0.3, 2.0, 500)):
        out = fd.feedback_inhibition(E, gain, theta, cap=cap)
        for i in range(40):
            assert torch.equal(out[i], brute_force_cap(E[i], gain, theta, cap))
    # a cap at or above the cell count is the linear rule
    assert torch.equal(fd.feedback_inhibition(E, 0.2, 1.0, cap=200),
                       fd.feedback_inhibition(E, 0.2, 1.0))
    # with a cap, a strongly driven input escapes the inhibition: more cells fire
    E = torch.linspace(20, 0, 1000)[None, :]
    linear = fd.feedback_inhibition(E, 0.05, 0.0).sum().item()
    capped = fd.feedback_inhibition(E, 0.05, 0.0, cap=40).sum().item()
    assert capped > linear
    assert capped == (E >= 0.05 * 40).sum().item()
    # gain calibration with a cap still reaches the target
    vals = (torch.rand(200, 300, generator=g) * 10).sort(dim=1, descending=True).values
    gain, act, ok = fd.calibrate_gain(vals, 12, 1.0, cap=24)
    assert ok and abs(act - 12) < 0.5
    assert fd.active_counts(vals, gain, 1.0, cap=24).float().mean().item() == pytest.approx(act)


def test_dg_inhibition_saturates_at_4_percent_of_granule_cells():
    # Braganza and colleagues 2020, Figure 2H: inhibition rises to its
    # plateau at about 4% of granule cells active.
    assert fd.DG_SATURATION == 0.04
    assert fd.dg_cap(30000) == 1200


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
    after, rounds, fixed = fd.withdraw(ca3.W, states, None, fd.Fire(gain, theta))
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
    final, rounds, fixed, cycle = fd.fi_dynamics(W, start, ext, ffi, fd.Fire(0.0, 3.3))
    # round 1: cell 0 fires on 5 units; from round 2: 5 - 4 < 3.3, silent
    assert final.sum() == 0 and fixed.all() and rounds.item() == 2


def test_alternating_states_are_logged_and_the_last_one_kept():
    W = torch.zeros(4, 4)
    W[0, 2] = W[0, 3] = W[1, 2] = W[1, 3] = 5.0    # cells 0, 1 drive 2, 3
    W[2, 0] = W[2, 1] = W[3, 0] = W[3, 1] = 5.0    # and 2, 3 drive 0, 1
    start = torch.tensor([[1.0, 1, 0, 0]])
    final, rounds, fixed, cycle = fd.fi_dynamics(W, start, torch.zeros(1, 4), None,
                                                 fd.Fire(0.0, 3.3))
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
    g_dg, _, _ = fd.calibrate_gain(drive.sort(dim=1, descending=True).values, k, 0.0,
                                   cap=fd.dg_cap(cfg["dg_units"]))
    g_r, _ = fd.calibrate_dg_record([drive], k, cfg["dg_gamma"])
    gains = {"dg": {"gain": g_dg}, "dg_record": {"gain": g_r}, "ca3": {}}
    lists = [{"seed": seed, "drive": drive, "act": study > 0,
              "idx": fd.perforant_inputs_of(rc.wire_perforant(cfg["ca3_units"],
                                                              study.shape[1], seed))}]
    for name in fd.study_names():
        gains["ca3"][name] = {"gain": fd.ca3_gain(name, cfg, lists, gains)["gain"]}
    return gains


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
            if not fd.SETTINGS[c]["record"]:
                assert all(v == pytest.approx(1.0) for v, t in
                           zip(out["conditions"][c]["dg_paired_overlap"], out["types"])
                           if t == 0)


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
    base = out["conditions"]["full"]["signal"]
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


# ------------------------------------------------------------ fix 5: direct entorhinal input to CA1

def test_coincident_ec3_input_raises_a_ca1_cells_drive_and_alone_fires_nothing():
    ca1 = fd.CA1Quiet(6, 30, 8, plateau_share=0.25, connect=1.0, gate=1.0, seed=1)
    m = ca1.m
    assert m == 2
    # learned CA3 synapses: cells 0 and 1 get 5 units, cell 2 gets 4, cell 3
    # gets 4, the rest none
    ca1.W = torch.zeros(8, 6)
    ca1.W[0, :5] = ca1.W[1, :5] = 1
    ca1.W[2, :4] = ca1.W[3, :4] = 1
    X = torch.zeros(1, 6)
    X[0, :5] = 1
    plain = ca1.respond(X)
    assert plain[0, :2].tolist() == [1, 1] and plain.sum() == 2
    # EC3 input reaches the plateau rule for cells 2 and 3, which also get
    # CA3 input: 4 x 1.3 = 5.2 > 5, so they now fire instead of 0 and 1
    ca1.coincident = torch.zeros(1, 8)
    ca1.coincident[0, 2:4] = 1
    ca1.plateau_gain = 1.3
    boosted = ca1.respond(X)
    assert boosted[0, 2:4].tolist() == [1, 1] and boosted.sum() == 2
    # EC3 input alone (cells 4 to 7 have no CA3 input) fires nothing
    ca1.coincident = torch.zeros(1, 8)
    ca1.coincident[0, 4:] = 1
    alone = ca1.respond(X)
    assert alone[0, 4:].sum() == 0
    # with no CA3 input at all, nothing fires whatever the EC3 input
    assert ca1.respond(torch.zeros(1, 6)).sum() == 0


def test_without_the_gain_ca1_is_unchanged():
    ca1 = fd.CA1Quiet(80, 30, 500, 0.02, 0.6, 1.0, seed=7)
    X = (torch.rand(5, 80, generator=torch.Generator().manual_seed(8)) < 0.1).float()
    ca1.store(X, sparse_codes(5, 30, 8, seed=9))
    state = ca1.generator.get_state()
    a = ca1.respond(X)
    ca1.generator.set_state(state)
    ca1.coincident, ca1.plateau_gain = torch.ones(5, 500), None
    b = ca1.respond(X)
    assert torch.equal(a, b)


def test_the_gain_only_reorders_cells_and_ties_stay_ties():
    # with gain 1.3 the smallest gap between distinct drives is 0.1, larger
    # than the jitter, so the jitter only orders exact ties
    h = torch.arange(0, 40).float()
    for a in range(1, 40):
        for b in range(1, 40):
            d = abs(round(1.3 * a * 1000) / 1000 - b)
            assert d == 0 or d >= 0.1 - 1e-9


# ------------------------------------------------------------ fix 6: two CA3 cell types

def test_athorny_cells_are_the_measured_share_fixed_by_the_seed():
    t = fd.thorny_cells(3400, 0.24, seed=5)
    assert (~t).sum().item() == rc.half_up(0.24 * 3400) == 816
    assert torch.equal(t, fd.thorny_cells(3400, 0.24, seed=5))
    assert not torch.equal(t, fd.thorny_cells(3400, 0.24, seed=6))
    assert fd.thorny_cells(3400, None, seed=5).all()


def test_feedforward_inhibition_reaches_thorny_cells_only():
    counts = torch.tensor([[0.0, 2, 4, 2]])
    thorny = torch.tensor([True, True, True, False])
    counts = counts * thorny.float()
    even = fd.feedforward_inhibition(counts, 5.9, "even", thorny)
    # the active mossy synapses (0 + 2 + 4) spread over the three thorny cells
    assert torch.allclose(even, torch.tensor([[5.9 * 2, 5.9 * 2, 5.9 * 2, 0.0]]))
    local = fd.feedforward_inhibition(counts, 5.9, "local", thorny)
    assert local[0, 3] == 0 and torch.allclose(local, 5.9 * counts)


def test_athorny_cells_are_logged_and_fix_5_changes_only_ca1(small_run):
    codes, lst, close, cfg, gains, out = small_run
    for c in fd.SETTINGS:
        st = out["conditions"][c]["study"]
        log = out["conditions"][c]["ca3"]
        if fd.SETTINGS[c]["athorny"]:
            assert st["athorny_cells"] == rc.half_up(fd.SETTINGS[c]["athorny"] * cfg["ca3_units"])
            # logged for prediction 14
            assert 0 <= st["stored_athorny_cells"] <= st["stored_cells_total"]
            assert len(log["intact"]["athorny_final"]) == len(out["types"])
        else:
            assert st["athorny_cells"] == 0 and "athorny_final" not in log["intact"]
    # the knockout without direct EC input to CA1 shares the full model's
    # study and CA3; only what CA1 returns can differ
    a, b = out["conditions"]["full"], out["conditions"]["ko_ec_ca1"]
    assert a["ca3"] == b["ca3"] and a["study"] == b["study"]
    for r in ("r2", "r3", "r3s"):
        assert a["signal"][r] == b["signal"][r]
    assert a["signal"]["r1"]["no_ca3"] == b["signal"]["r1"]["no_ca3"]


def test_the_k_winners_knockout_has_no_sustained_activity_and_the_record_knockout_its_own_dg(
        small_run):
    codes, lst, close, cfg, gains, out = small_run
    ko = out["conditions"]["ko_inhibition"]
    assert "sustained_share" not in ko["ca3"]["intact"]
    k = fd.target_count(fd.CA3_TARGET, cfg["ca3_units"])
    assert ko["study"]["stored_cells_min"] == ko["study"]["stored_cells_max"] == k
    assert all(x == k for x in ko["ca3"]["intact"]["final_cells"])
    rec, full = out["conditions"]["ko_record"], out["conditions"]["full"]
    # with the record, a repeat's DG response at test is no longer its study pattern
    reps = [v for v, t in zip(rec["dg_paired_overlap"], out["types"]) if t == 0]
    assert min(reps) < 1.0
    assert all(v == pytest.approx(1.0) for v, t in
               zip(full["dg_paired_overlap"], out["types"]) if t == 0)


def test_fix_5_changes_what_ca1_returns_for_a_state_with_ca3_input():
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    st = fd.Study(shared, "full", cfg, gains)
    mem = fd.Memory(study_codes, st.stored, shared.C, 3, torch.zeros(600), cfg, shared, st.k,
                    scale=st.S)
    # each studied drawing's own stored pattern as the CA3 state, with the
    # studied drawing's EC3 plateau cells as the coincident input
    plain = mem.returned(st.stored)
    again = mem.returned(st.stored)
    assert torch.equal(plain, again)
    boosted = mem.returned(st.stored, shared.plateaus, 1.3)
    assert not torch.equal(plain, boosted)
    # the gain favours the drawing's own trace: the returned code moves
    # toward the studied drawing for at least as many drawings as away
    cp = bh.cosine_rows(study_codes, plain)
    cb = bh.cosine_rows(study_codes, boosted)
    assert (cb > cp).sum() >= (cb < cp).sum()


# ------------------------------------------------------------ fixes 6 and 7: CA3's synapses

def test_recurrent_pairs_carry_their_type_pairs_measured_rate():
    n = 40
    assert fd.recurrent_scale(n, None, fd.SAMMONS_RATES) is None
    thorny = fd.thorny_cells(n, 0.25, seed=1)
    assert fd.recurrent_scale(n, thorny, None) is None
    S = fd.recurrent_scale(n, thorny, fd.SAMMONS_RATES)
    A, T = ~thorny, thorny
    def near(x, v):
        return torch.allclose(x, torch.full_like(x, v))
    assert near(S[A][:, A], 1.875) and near(S[T][:, A], 1.375)
    assert near(S[T][:, T], 1.0) and near(S[A][:, T], 0.5)
    # each cell's own activity counts once at its own type pair's scale
    assert torch.allclose(S.diagonal(), torch.where(thorny, 1.0, 1.875))


def test_unpotentiated_synapses_carry_their_measured_strength():
    # recurrent: unpotentiated one unit times the pair's scale, potentiated
    # 1.78 times that; a cell's own activity counts once (the diagonal)
    P = torch.tensor([[0.0, 1, 0], [1, 0, 0], [0, 0, 0]])
    S = torch.tensor([[1.875, 0.5, 0.5], [1.375, 1.0, 1.0], [1.375, 1.0, 1.0]])
    W = fd.recurrent_weights(P * S, S, True, 1.78)
    assert torch.allclose(W, torch.tensor([[1.875, 0.89, 0.5], [2.4475, 1, 1],
                                           [1.375, 1.0, 1]]))
    # every pair at one unit without cell types
    assert torch.allclose(fd.recurrent_weights(P, None, True, 1.78),
                          torch.tensor([[1.0, 1.78, 1], [1.78, 1, 1], [1, 1, 1]]))
    # silent unpotentiated synapses (ko_naive): the potentiated ones only
    assert torch.equal(fd.recurrent_weights(P * S, S, False, None), P * S)
    # perforant: each active EC unit on a connected synapse gives 0.61
    # units, on a potentiated one 0.61 x 1.567
    pp = rc.Perforant(4, 2, 1, "willshaw", seed=0, connections=torch.tensor(
        [[True, True, False, False], [False, True, True, True]]))
    pp.store(torch.tensor([[1.0, 1, 0, 0]]), torch.tensor([[1.0, 0]]))
    codes = torch.tensor([[1.0, 1, 1, 0]])
    naive = fd.perforant_input(pp, codes, True, 1.567)
    b = fd.PP_BASE
    assert torch.allclose(naive, torch.tensor([[2 * b * 1.567, 2 * b]]))
    assert torch.allclose(fd.perforant_input(pp, codes, False, None),
                          dr.perforant_units(pp, codes))


def test_athorny_cells_fire_at_a_lower_threshold():
    thorny = torch.tensor([True, False, True])
    th = fd.cell_thresholds(3.3, thorny, 0.345)
    assert torch.allclose(th, torch.tensor([3.3, 3.3 * 0.345, 3.3]))
    assert fd.cell_thresholds(3.3, None, None) == 3.3
    # a per-cell threshold is the same rule on E - theta_i
    g = torch.Generator().manual_seed(4)
    E = torch.randn(10, 3, generator=g) * 3 + 3
    assert torch.equal(fd.feedback_inhibition(E, 0.3, th),
                       fd.feedback_inhibition(E - th, 0.3, 0.0))


def slow_study(mossy, ffi, codes, C, thorny, fire, s):
    """study_sequence written out with full weight matrices, one list."""
    d, n = mossy.shape
    S = fd.recurrent_scale(n, thorny if s["athorny"] else None, s["rates"])
    S = torch.ones(n, n) if S is None else S
    P = torch.zeros(n, n)
    pp = rc.Perforant(codes.shape[1], n, 1, "willshaw", seed=0, connections=C)
    out = torch.zeros(d, n)
    for i in range(d):
        x = codes[i:i + 1]
        W = fd.recurrent_weights(P * S, S, s["naive"], s["rec_ltp"])
        p_in = fd.perforant_input(pp, x, s["naive"], s["pp_ltp"])
        f = None if ffi is None else ffi[i:i + 1]
        state, _, _, _ = fd.fi_dynamics(W, torch.zeros(1, n), p_in, f, fire,
                                        mossy=mossy[i:i + 1], facilitation=s["facilitation"])
        out[i] = state[0]
        if hasattr(pp, "_counts"):
            del pp._counts
        on = state[0] > 0
        P[on[:, None] & on[None, :]] = 1.0
        P.fill_diagonal_(0)
        pp.store(x, state)
    return out


@pytest.mark.parametrize("name", ["full", "ko_naive", "ko_celltypes", "localffi"])
def test_study_sequence_is_the_study_written_out(name):
    # each drawing's pattern forms under feedforward inhibition and on the
    # synapses every earlier drawing potentiated
    g = torch.Generator().manual_seed(11)
    n, ec, d = 120, 300, 12
    s = dict(fd.SETTINGS[name], athorny=None if name == "ko_celltypes" else 0.25)
    thorny = fd.thorny_cells(n, s["athorny"], seed=3)
    counts = torch.poisson(torch.full((d, n), 3.0), generator=g) * thorny.float()
    mossy = counts * s["mossy"]
    # inhibition weaker than measured, so that thorny cells also store here
    ffi = (None if s["ffi"] is None else
           fd.feedforward_inhibition(counts, 0.5, s["spread"], thorny if s["athorny"] else None))
    codes = (torch.rand(d, ec, generator=g) < 0.08).float()
    codes[6:] = codes[:6]                    # repeats meet potentiated synapses
    C = rc.wire_perforant(n, ec, 5)
    theta = fd.cell_thresholds(3.3, thorny if s["athorny"] else None, s["athorny_theta"])
    fire = fd.Fire(1.2, theta)
    ref = slow_study(mossy, ffi, codes, C, thorny, fire, s)
    idx = fd.perforant_inputs_of(C).long()
    got, rounds, fixed, cycle = fd.study_sequence(
        mossy[None], None if ffi is None else ffi[None], (codes > 0)[None], idx[None],
        thorny[None], fd.batch_fire(s, 1.2, None, [theta]), s)
    assert torch.equal(got[0], ref)
    assert ref.sum() > 0 and ref[:, thorny].sum() > 0


def test_feedforward_inhibition_acts_at_study():
    # one thorny cell with strong mossy input and inhibition that silences
    # it from round 2: without other input it stores nothing
    s = dict(fd.SETTINGS["full"], athorny=None, rates=None, athorny_theta=None,
             facilitation=None)
    n = 5
    mossy = torch.tensor([[[5.0, 0, 0, 0, 0]]])
    ffi = torch.tensor([[[4.0, 4, 4, 4, 4]]])
    act = torch.zeros(1, 1, 10, dtype=torch.bool)
    idx = torch.zeros(1, n, 2, dtype=torch.long)
    thorny = torch.ones(1, n, dtype=torch.bool)
    out, rounds, fixed, _ = fd.study_sequence(mossy, ffi, act, idx, thorny, fd.Fire(0.0, 3.3),
                                              s)
    assert out.sum() == 0 and fixed.all()
    out, _, _, _ = fd.study_sequence(mossy, None, act, idx, thorny, fd.Fire(0.0, 3.3), s)
    assert out[0, 0, 0] == 1
    # facilitated over a burst, the same excitation outlasts the inhibition
    s2 = dict(s, facilitation=fd.FACILITATION)
    out, _, _, _ = fd.study_sequence(mossy, ffi, act, idx, thorny, fd.Fire(0.0, 3.3), s2)
    assert out[0, 0, 0] == 1


def test_the_study_gain_reaches_the_target():
    g = torch.Generator().manual_seed(7)
    n, ec, d = 150, 300, 10
    s = dict(fd.SETTINGS["full"], athorny=0.25)
    parts = []
    for seed in (1, 2):
        thorny = fd.thorny_cells(n, 0.25, seed)
        counts = torch.poisson(torch.full((d, n), 5.0), generator=g) * thorny.float()
        parts.append({"exc": counts * s["mossy"],
                      "ffi": fd.feedforward_inhibition(counts, s["ffi"], "even", thorny),
                      "act": torch.rand(d, ec, generator=g) < 0.1,
                      "idx": fd.perforant_inputs_of(rc.wire_perforant(n, ec, seed)),
                      "thorny": thorny, "theta": fd.cell_thresholds(3.3, thorny, 0.345)})
    batches = fd.batches_of(parts, 2)
    gain, act, ok, res = fd.calibrate_study_gain(batches, s, 6)
    assert ok and abs(act - 6) < 1.5
    assert res[0][0].sum(dim=2).float().mean().item() == pytest.approx(act)
    log = fd.study_log(res, batches)
    assert log["mean_cells"] == pytest.approx(act) and 0 <= log["stored_athorny_share"] <= 1
    # the k-winners knockout stores exactly k cells per drawing
    kres = fd.run_batches(batches, dict(s, inhibition=False), None, 6)
    assert torch.all(kres[0][0].sum(dim=2) == 6)


def test_the_restored_record_is_aha4s():
    g = torch.Generator().manual_seed(12)
    drive = torch.randn(9, 400, generator=g)
    pats, mask = fd.dg_record(drive, 0.01, 0.95)
    assert torch.allclose(mask[None, :], dr.end_of_study_record(pats, 0.95))
    # a cell that fired is silenced for the next drawing
    assert not (pats[1:] * pats[:-1]).any()
    # the batched form gives the same
    p2, m2 = fd.dg_record(torch.stack([drive, drive]), 0.01, 0.95)
    assert torch.equal(p2[1], pats) and torch.equal(m2[0], mask)


def test_ca1_in_blocks_of_rows_gives_the_same_cells():
    ca1 = fd.CA1Quiet(50, 30, 400, 0.02, 0.6, 1.0, seed=1)
    g = torch.Generator().manual_seed(8)
    X = (torch.rand(10, 50, generator=g) < 0.2).float()
    E = sparse_codes(10, 30, 8, seed=2)
    ca1.store(X, E)
    state = ca1.generator.get_state()
    coincident = (torch.rand(10, 400, generator=g) < 0.05).float()
    for c, gain in ((None, None), (coincident, 1.3)):
        ca1.coincident, ca1.plateau_gain = c, gain
        ca1.generator.set_state(state)
        ca1.block_rows = 128
        whole = ca1.respond(X)
        ca1.generator.set_state(state)
        ca1.block_rows = 3
        parts = ca1.respond(X)
        assert torch.equal(whole, parts)
    ca1.block_rows = 128
