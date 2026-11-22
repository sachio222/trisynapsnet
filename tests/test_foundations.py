"""E10: no DG record, feedback inhibition in DG (saturating) and CA3, mossy
input at its in-vivo strength with feedforward inhibition, the CA1
comparator, direct entorhinal input to CA1, unpotentiated synapses at their
measured strength, two CA3 pyramidal cell types, CA3's self-sustained
activity and a partial CA1 lesion."""

import argparse
import math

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
    # by time: the granule cell's second spike 4.06 ms and its third 8.12 ms
    # after the first (steps of 2 ms: 6 ms and 10 ms fall after them)
    steps = [0, 3, 5, 50]
    assert [fd.facilitated(torch.tensor(2.0), fd.FACILITATION, k).item()
            for k in steps] == pytest.approx([2.0, 5.14, 6.24, 6.24])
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
               "ko_celltypes": {"athorny", "rates", "athorny_theta", "athorny_inhibition"},
               "ko_ach": {"ach"}, "ko_adapt": {"adapt"}, "ko_graded": {"event_f"},
               "ko_rearm": {"rearm"}}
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
                       ("facil_high", {"facilitation"}),
                       ("apool_half", {"athorny_inhibition"}),
                       ("apool_double", {"athorny_inhibition"}),
                       ("ach_rec0.524", {"ach"}), ("ach_rec0.52", {"ach"}),
                       ("ach_rec0.94", {"ach"}), ("ach_mossy1", {"ach"}),
                       ("ach_ffi0.293", {"ach"}), ("ach_pp1", {"ach"}), ("ach_pp1.12", {"ach"}),
                       ("ach_fbi0.86", {"ach"}), ("ach_burst0", {"ach"}), ("ach_burst1", {"ach"}),
                       ("ach_recall", {"ach_recall"}), ("adapt_tau50", {"adapt"}),
                       ("adapt_athorny0.63", {"adapt"}), ("adapt_study", {"adapt_study"}),
                       ("n2", {"event_f"}), ("n14", {"event_f"}), ("n27", {"event_f"}),
                       ("eta0.82", {"event_f"}), ("eta2.13", {"event_f"}),
                       ("express_ca1", {"express"}), ("ach_mossy1.7", {"ach"}),
                       ("rearm130", {"rearm"}), ("rearm260", {"rearm"}),
                       ("inh0.86", {"recall_ratio"}), ("pp0", {"pp_f"}), ("pp_f1", {"pp_f"})):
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
    # acetylcholine at recall as well acts at recall only
    assert fd.study_key("ach_recall") == fd.study_key("full")
    for c in ("ltp_low", "ltp_high", "localffi"):
        assert fd.study_key(c) != fd.study_key("full")
    # ach_recall and ko_ec_ca1 differ only at recall; ko_adapt, adapt_tau50 and
    # adapt_athorny0.63 only where adaptation is on, which at study under the
    # encoding state it is not
    for c in ("ko_adapt", "adapt_tau50", "adapt_athorny0.63"):
        assert fd.study_key(c) == fd.study_key("full")
    for c in ("ko_ach", "adapt_study"):
        assert fd.study_key(c) != fd.study_key("full")
    # inh0.86 differs only in how its recall gain is set
    assert fd.study_key("inh0.86") == fd.study_key("full")
    assert len(fd.study_names()) == len(fd.SETTINGS) - 6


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
    # the gains of the same circuits without the encoding state, for recall
    # (ninth amendment, change 19)
    gains["ca3_recall"] = {}
    for name in dict.fromkeys(fd.recall_name(c) for c in fd.SETTINGS):
        if name is not None:
            gains["ca3_recall"][name] = {"gain": fd.ca3_gain(
                name, cfg, lists, gains, settings=fd.recall_settings(name))["gain"]}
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
    # in every step the k most excited cells fire at their f-I rate; the
    # pattern is every cell that fired within the window
    # (in this small model the encoding state can leave the k most excited
    # cells below one spike in the window, so the pattern may be empty)
    k = fd.target_count(fd.SETTINGS["ko_inhibition"]["target"], cfg["ca3_units"])
    assert 0 <= ko["study"]["stored_cells_mean"] <= k * fd.steps_of(fd.STUDY_WINDOW_MS)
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
    # CA3 states with many active cells (the small model's stored patterns
    # hold only a few), with each studied drawing's EC3 plateau cells as the
    # coincident input
    g = torch.Generator().manual_seed(1)
    X = (torch.rand(st.stored.shape, generator=g) < 0.3).float()
    plain = mem.returned(X)
    again = mem.returned(X)
    assert torch.equal(plain, again)
    boosted = mem.returned(X, shared.plateaus, 1.3)
    assert not torch.equal(plain, boosted)


# ------------------------------------------------------------ fixes 6 and 7: CA3's synapses

def test_recurrent_pairs_carry_their_type_pairs_measured_rate():
    # each pair's expected input per active presynaptic cell is its measured
    # rate over the thorny-to-thorny rate (Sammons and colleagues 2024),
    # carried by sparse connections at p = e / (e + 1) and weight e + 1
    n = 3000
    thorny = fd.thorny_cells(n, 0.24, seed=1)
    S = fd.recurrent_scale(n, thorny, fd.SAMMONS_RATES, seed=2)
    A, T = ~thorny, thorny
    for pre, post, e in ((A, A, 1.875), (T, A, 1.375), (T, T, 1.0), (A, T, 0.5)):
        block = S[pre][:, post]
        if pre is post:
            off = ~torch.eye(block.shape[0], dtype=torch.bool)
            block = block[off]
        assert block.mean().item() == pytest.approx(e, rel=0.02)
        assert set(block.unique().tolist()) == {0.0, e + 1.0}
    # no cell connects to itself
    assert torch.all(S.diagonal() == 0)


def test_unpotentiated_synapses_carry_their_measured_strength():
    # recurrent: unpotentiated one unit times the pair's scale, potentiated
    # 1.78 times that; a cell's own activity counts once (the diagonal)
    P = torch.tensor([[0.0, 1, 0], [1, 0, 0], [0, 0, 0]])
    S = torch.tensor([[1.875, 0.5, 0.5], [1.375, 1.0, 1.0], [1.375, 1.0, 1.0]])
    W = fd.recurrent_weights(P * S, S, True, 1.78)
    assert torch.allclose(W, torch.tensor([[0.0, 0.89, 0.5], [2.4475, 0, 1],
                                           [1.375, 1.0, 0]]))
    # every pair at one unit without cell types; no input onto itself
    assert torch.allclose(fd.recurrent_weights(P, None, True, 1.78),
                          torch.tensor([[0.0, 1.78, 1], [1.78, 0, 1], [1, 1, 0]]))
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


# ------------------------------------------------------------ fourth amendment: time steps

def toy_cells(n=60, seed=0, theta=3.3, types=True):
    thorny = fd.thorny_cells(n, 0.25, seed)
    th = fd.cell_thresholds(theta, thorny, 0.4, fd.THETA_SPREAD, seed)
    return fd.Cells(th, thorny, types=types), thorny, th


def test_fourth_amendment_values_are_the_measured_ones():
    assert fd.DT_MS == 2.0 and fd.FFI_DELAY_MS == 2.2 and fd.IPSC_DECAY_MS == 6.9
    assert fd.TAU_MS == (50.0, 50.0)
    assert fd.THETA_HALF_CYCLE_MS == 56.0
    assert 1000 / (2 * (8.56 + 2.14 * 0.175)) == pytest.approx(56.0, abs=0.1)
    assert fd.FFI_DURATION_MS == pytest.approx(78.4, abs=0.1)
    assert fd.GRANULE_BURST_ISI_MS == 4.06 and fd.FI_GAIN_HZ == 10.0
    # the in-vivo fit: 10 x ln(200 / 18) Hz at +200 pA, against 26.2 measured
    assert 10 * math.log(200 / 18) == pytest.approx(24.1, abs=0.05)
    assert fd.BURST_HZ == (0.0, 143.0) and fd.FI_MAX_HZ == (59.2, 200.0)
    assert fd.BURST_MS == pytest.approx(3.18 * 7.8)
    assert fd.OUTPUT_WINDOW_MS == 54.4
    assert fd.THETA_SPREAD == pytest.approx((math.log(400 / 150) / 1.349,
                                             math.log(150 / 50) / 1.349))


def test_thresholds_vary_by_cell_with_the_measured_spread():
    thorny = fd.thorny_cells(20000, 0.24, seed=5)
    th = fd.cell_thresholds(3.3, thorny, 0.4, fd.THETA_SPREAD, seed=5)
    assert torch.equal(th, fd.cell_thresholds(3.3, thorny, 0.4, fd.THETA_SPREAD, seed=5))
    t, a = th[thorny], th[~thorny]
    # medians at the type's threshold, quartiles in the measured ratio
    assert t.median().item() == pytest.approx(3.3, rel=0.03)
    assert a.median().item() == pytest.approx(1.32, rel=0.05)
    q = torch.tensor([0.25, 0.75])
    qt, qa = t.quantile(q), a.quantile(q)
    assert (qt[1] / qt[0]).item() == pytest.approx(400 / 150, rel=0.06)
    assert (qa[1] / qa[0]).item() == pytest.approx(150 / 50, rel=0.08)
    # without spread every cell of a type has its threshold
    flat = fd.cell_thresholds(3.3, thorny, 0.4)
    assert torch.allclose(flat[thorny], torch.tensor(3.3)) and torch.allclose(
        flat[~thorny], torch.tensor(1.32))
    assert fd.cell_thresholds(3.3, None, None) == 3.3


def test_firing_follows_the_measured_f_i_curve_and_athorny_cells_burst():
    thorny = torch.tensor([True, False])
    c = fd.Cells(torch.tensor([3.3, 1.32]), thorny)
    r = c.rate(torch.tensor([[3.2, 1.3], [3.3, 1.32], [3.3 * math.e, 1.32 * math.e],
                             [1e9, 1e9]]))
    assert torch.equal(r[0], torch.zeros(2)) and torch.equal(r[1], torch.zeros(2))
    assert torch.allclose(r[2], torch.tensor([10.0, 10.0]))
    assert torch.allclose(r[3], torch.tensor([59.2, 200.0]))
    # a starting athorny cell fires at its initial frequency for the burst
    rates = torch.tensor([[10.0, 10.0]])
    young = c.output(rates, torch.zeros(1, 2, dtype=torch.long))
    old = c.output(rates, torch.full((1, 2), c.burst_steps, dtype=torch.long))
    assert torch.allclose(young, torch.tensor([[10.0, 143.0]]) * 0.0544)
    assert torch.allclose(old, torch.tensor([[10.0, 10.0]]) * 0.0544)
    assert torch.allclose(c.decay, torch.exp(torch.tensor([-2 / 50, -2 / 50])))


def slow_steps(state, ext, W, fire, n_steps, mossy=None, facilitation=None, ffi=None,
               ffi_from=1, mossy_single=None):
    """step_dynamics with the recurrent input recomputed in full each step
    from the exact outputs, written out: athorny cells receive their own
    share of the pooled inhibition, only bursting granule cells' input
    facilitates, and a cell is counted when its rate integrated over the
    window gives at least one spike."""
    c = fire.cells
    V, age, inh, syn = state.V.clone(), state.age.clone(), state.inh.clone(), state.exc.clone()
    keep = math.exp(-fd.DT_MS / fd.IPSC_DECAY_MS)
    keep_e = math.exp(-fd.DT_MS / fd.EPSC_DECAY_MS)
    w = state.w.clone()
    r = fire.rates(V, w)
    out = c.output(r, age)
    spikes = torch.zeros_like(V)
    for k in range(n_steps):
        E = out @ W + ext
        if mossy is not None:
            E = E + fd.facilitated(mossy, facilitation, k)
        if mossy_single is not None:
            E = E + mossy_single
        if ffi is not None and ffi_from <= k:
            E = E - ffi
        syn = keep_e * syn + (1 - keep_e) * E
        inh = keep * inh + (1 - keep) * fire.gain * out.sum(dim=1, keepdim=True)
        V = c.decay * V + (1 - c.decay) * (syn - inh * c.inh_scale)
        new = fire.rates(V, w)
        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        out = c.output(new, age)
        spikes = spikes + c.firing(new, age) * (fd.DT_MS / 1000.0)
        if c.beta is not None:
            w = w * c.adapt_keep + c.beta * c.firing(new, age) * (fd.DT_MS / 1000.0)
        r = new
    return V, age, inh, spikes >= 1.0, w


def test_time_steps_update_the_input_from_what_changed():
    n = 60
    c, thorny, th = toy_cells(n)
    c = fd.Cells(th, thorny, athorny_inhibition=fd.ATHORNY_INHIBITION, adapt=fd.ADAPT)
    g = torch.Generator().manual_seed(2)
    W = (torch.rand(n, n, generator=g) < 0.2).float() * 1.5
    W.fill_diagonal_(0)
    ext = torch.rand(5, n, generator=g) * 6
    mossy = torch.rand(5, n, generator=g) * 2 * thorny.float()
    single = torch.rand(5, n, generator=g) * thorny.float()
    ffi = torch.full((5, n), 1.0) * thorny.float()
    fire = fd.Fire(0.05, c)
    st0 = fire.start(ext)
    st, last, fixed, fired = fd.step_dynamics(st0, ext, fd.DenseRecurrent(W, chunk=7), fire, 40,
                                              mossy=mossy, facilitation=fd.FACILITATION,
                                              ffi=ffi, ffi_from=2, mossy_single=single)
    V2, age2, inh2, fired2, w2 = slow_steps(st0, ext, W, fire, 40, mossy=mossy,
                                        facilitation=fd.FACILITATION, ffi=ffi, ffi_from=2,
                                        mossy_single=single)
    # outputs below OUT_TOL wait to be passed on, so each partner's input
    # (weight 1.5, about 12 partners) lags by at most that much, and the
    # difference stays within twice that while it passes through the filters
    assert torch.allclose(st.V, V2, atol=2 * 1.5 * 12 * fd.OUT_TOL)
    assert (fire.rates(st.V) > 0).any()
    # with every change passed on the two agree exactly
    old = fd.OUT_TOL
    fd.OUT_TOL = 0.0
    try:
        st, _, _, fired = fd.step_dynamics(st0, ext, fd.DenseRecurrent(W), fire, 40, mossy=mossy,
                                           facilitation=fd.FACILITATION, ffi=ffi, ffi_from=2,
                                           mossy_single=single)
    finally:
        fd.OUT_TOL = old
    assert torch.allclose(st.V, V2, atol=1e-4) and torch.equal(st.age, age2)
    assert torch.allclose(st.inh, inh2, atol=1e-4)
    assert torch.equal(fired, fired2) and fired.any() and not fired.all()
    assert torch.allclose(st.w, w2, atol=1e-5) and st.w.max() > 0


def test_the_starting_state_is_the_fixed_point_of_pooled_inhibition():
    n = 60
    c, thorny, th = toy_cells(n, seed=3)
    g = torch.Generator().manual_seed(4)
    E = torch.rand(6, n, generator=g) * 8
    fire = fd.Fire(0.05, c)
    st = fire.start(E)
    r = fire.rates(st.V)
    total = (r * c.out).sum(dim=1, keepdim=True)
    # the inhibition is gain x the output it leaves (within one cell's step,
    # where the f-I curve starts)
    assert torch.all(st.inh >= 0.05 * total - 1e-5)
    assert torch.allclose(st.V, E - st.inh)
    # the k-winners knockout: the k cells with the most input
    kf = fd.Fire(cells=c, k=5)
    assert torch.all((kf.rates(kf.start(E).V) > 0).sum(dim=1) <= 5)


def test_a_fixed_point_is_where_no_cell_would_move():
    n = 4
    c = fd.Cells(torch.full((n,), 3.3), torch.ones(n, dtype=torch.bool))
    fire = fd.Fire(0.0, c)
    E = torch.tensor([[10.0, 0, 0, 0]])
    zero = fd.DenseRecurrent(torch.zeros(n, n))
    _, _, fixed, _ = fd.step_dynamics(fd.State(E.clone(), exc=E.clone()), E, zero, fire, 3)
    assert fixed.all()
    _, _, moved, _ = fd.step_dynamics(fd.State(torch.zeros(1, n)), E, zero, fire, 3)
    assert not moved.any()


def test_membranes_charge_with_their_time_constant():
    n = 2
    c = fd.Cells(torch.full((n,), 3.3), torch.ones(n, dtype=torch.bool))
    fire = fd.Fire(0.0, c)
    E = torch.tensor([[4.0, 80.0]])
    zero = fd.DenseRecurrent(torch.zeros(n, n))
    # with the synaptic current already on, the membrane charges with tau_m
    st, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(1, n), exc=E.clone()), E, zero, fire, 25)
    expect = E * (1 - math.exp(-50.0 / 50.0))
    assert torch.allclose(st.V, expect, rtol=1e-4)
    # the strongly driven cell crosses threshold first
    early, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(1, n), exc=E.clone()), E, zero, fire, 2)
    assert fire.rates(early.V)[0, 1] > 0 and fire.rates(early.V)[0, 0] == 0


def test_a_stored_pattern_holds_itself_and_a_random_state_dies_out():
    ca3, pats = stored_ca3()
    n = 200
    c = fd.Cells(torch.full((n,), 3.3), torch.ones(n, dtype=torch.bool), types=False)
    # strong potentiated synapses, so that a 10-cell pattern can hold itself
    W = fd.recurrent_weights(ca3.W, None, False, None) * 3.0
    g = torch.Generator().manual_seed(3)
    rand_state = torch.zeros(1, n)
    rand_state[0, torch.randperm(n, generator=g)[:10]] = 1
    start = torch.cat([pats[:1], rand_state]) * 20.0
    fire = fd.Fire(1.0, c)
    st, _, _, _ = fd.step_dynamics(fd.State(start), torch.zeros(2, n), fd.DenseRecurrent(W), fire,
                                400)
    on = fire.rates(st.V) > 0
    assert (on[0] & (pats[0] > 0)).sum() >= 8 and on[0].sum() <= 12
    assert on[1].sum() == 0


def test_feedforward_inhibition_arrives_after_its_delay():
    n = 4
    c = fd.Cells(torch.full((n,), 3.3), torch.ones(n, dtype=torch.bool))
    c.decay = torch.zeros(n)              # membranes follow their input at once
    fire = fd.Fire(0.0, c)
    ext = torch.tensor([[5.0, 0, 0, 0]])
    ffi = torch.tensor([[4.0, 4, 4, 4]])
    zero = fd.DenseRecurrent(torch.zeros(n, n))
    st1, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(1, n), exc=ext.clone()), ext, zero, fire,
                                 1, ffi=ffi, ffi_from=1)
    assert fire.rates(st1.V)[0, 0] > 0    # step 0: before the inhibition
    st2, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(1, n), exc=ext.clone()), ext, zero, fire,
                                 12, ffi=ffi, ffi_from=1)
    assert fire.rates(st2.V).sum() == 0   # from step 1 on the current falls toward 5 - 4 < 3.3
    assert fd.steps_of(fd.FFI_DELAY_MS) == 1


def slow_study(mossy, ffi, codes, C, thorny, fire, s, S, mossy_single=None, seed=3):
    """study_sequence written out with full weight matrices, one list. S is
    the sparse recurrent wiring (weight of each connected pair, 0 where
    unconnected); potentiation acts only on connected pairs."""
    d, n = mossy.shape
    P = torch.zeros(n, n)
    f_event = s["event_f"]
    f_pp = s["event_f"] if s["pp_f"] is None else s["pp_f"]
    cidx = fd.perforant_inputs_of(C).long()
    pp = rc.Perforant(codes.shape[1], n, 1, "willshaw", seed=0, connections=C)
    out = torch.zeros(d, n)
    fa = fd.ach_at(s, "study")
    for i in range(d):
        x = codes[i:i + 1]
        W = fd.recurrent_weights(P * S, S, s["naive"], s["rec_ltp"]).clone() * fa["rec"]
        W.fill_diagonal_(0.0)
        if hasattr(pp, "_counts"):
            del pp._counts
        p_in = fd.perforant_input(pp, x, s["naive"], s["pp_ltp"]) * fa["pp"]
        f = None if ffi is None else ffi[i:i + 1]
        single = None if mossy_single is None else mossy_single[i:i + 1]
        _, _, _, fired = fd.step_dynamics(fd.State(torch.zeros(1, n)), p_in,
                                          fd.DenseRecurrent(W), fire,
                                          fd.steps_of(fd.STUDY_WINDOW_MS),
                                          mossy=mossy[i:i + 1], facilitation=s["facilitation"],
                                          ffi=f, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
                                          mossy_single=single)
        on = fired[0]
        out[i] = on.float()
        cells_on = on.nonzero().flatten()
        k = len(cells_on)
        if k:
            # change 21: each connected synapse switches with probability f
            sw = fd.event_draws(seed, i, "recurrent", (k, k)) < f_event
            for a in range(k):
                for b in range(k):
                    if a != b and sw[a, b] and S[cells_on[a], cells_on[b]] > 0:
                        P[cells_on[a], cells_on[b]] = 1.0
            swp = fd.event_draws(seed, i, "perforant", (k, cidx.shape[1])) < f_pp
            for a in range(k):
                for j in range(cidx.shape[1]):
                    ec_unit = cidx[cells_on[a], j]
                    if swp[a, j] and x[0, ec_unit] > 0:
                        pp.W[cells_on[a], ec_unit] = 1.0
    return out


@pytest.mark.parametrize("name", ["full", "ko_naive", "ko_celltypes", "localffi", "ko_ach",
                                  "ko_graded", "n27", "pp0", "pp_f1"])
def test_study_sequence_is_the_study_written_out(name):
    # each drawing's pattern forms under feedforward inhibition and on the
    # synapses every earlier drawing potentiated
    g = torch.Generator().manual_seed(11)
    n, ec, d = 120, 300, 12
    s = dict(fd.SETTINGS[name], athorny=None if name == "ko_celltypes" else 0.25)
    thorny = fd.thorny_cells(n, s["athorny"], seed=3)
    counts = torch.poisson(torch.full((d, n), 3.0), generator=g) * thorny.float()
    # 65% of the active inputs come from bursting granule cells
    mossy = counts * s["mossy"] * 0.65
    single = counts * s["mossy"] * 0.35
    # inhibition weaker than measured, so that thorny cells also store here
    ffi = (None if s["ffi"] is None else
           fd.feedforward_inhibition(counts, 0.5, s["spread"], thorny if s["athorny"] else None))
    codes = (torch.rand(d, ec, generator=g) < 0.08).float()
    codes[6:] = codes[:6]                    # repeats meet potentiated synapses
    C = rc.wire_perforant(n, ec, 5)
    theta = fd.cell_thresholds(3.3, thorny, 0.4 if s["athorny"] else None, s["theta_spread"], 3)
    cells = fd.make_cells(s, theta, thorny)
    fire = fd.make_fire(s, 0.05, 6, cells)
    S = fd.recurrent_scale(n, thorny if s["athorny"] else None, s["rates"], seed=3)
    ref = slow_study(mossy, ffi, codes, C, thorny, fire, s, S, mossy_single=single)
    idx = fd.perforant_inputs_of(C).long()
    bcells = fd.make_cells(s, theta[None], thorny[None])
    got, last, fixed, _ = fd.study_sequence(
        mossy[None], None if ffi is None else ffi[None], (codes > 0)[None], idx[None],
        thorny[None], fd.make_fire(s, 0.05, 6, bcells), s, (S > 0)[None],
        mossy_single=single[None], seeds=[3])
    assert torch.equal((got[0] > 0).float(), ref)
    assert ref.sum() > 0


def test_feedforward_inhibition_acts_at_study():
    # one thorny cell with strong mossy input and inhibition that silences
    # it after the delay: it fires for a few steps, less than one spike, and
    # stores nothing
    s = dict(fd.SETTINGS["full"], athorny=None, rates=None, athorny_theta=None,
             facilitation=None, theta_spread=None, athorny_inhibition=None, ach=None,
             event_f=1.0)
    n = 5
    mossy = torch.tensor([[[40.0, 0, 0, 0, 0]]])
    ffi = torch.tensor([[[38.0, 38, 38, 38, 38]]])
    act = torch.zeros(1, 1, 10, dtype=torch.bool)
    idx = torch.zeros(1, n, 2, dtype=torch.long)
    thorny = torch.ones(1, n, dtype=torch.bool)
    cells = fd.make_cells(s, torch.full((1, n), 3.3), thorny)
    cells.decay = torch.zeros(1, n)       # membranes follow their input at once
    unconnected = torch.zeros(1, n, n, dtype=torch.bool)

    def study(ss, f):
        return fd.study_sequence(mossy, f, act, idx, thorny, fd.Fire(0.0, cells), ss, unconnected)

    out, _, fixed, _ = study(s, ffi)
    assert out.sum() == 0 and fixed.all()
    out, _, _, _ = study(s, None)
    assert out[0, 0, 0] > 0
    # facilitated over a burst, the same excitation outlasts the inhibition
    out, _, _, _ = study(dict(s, facilitation=fd.FACILITATION), ffi)
    assert out[0, 0, 0] > 0


def test_the_study_gain_reaches_the_target():
    g = torch.Generator().manual_seed(7)
    n, ec, d = 150, 300, 10
    s = dict(fd.SETTINGS["full"], athorny=0.25)
    parts = []
    for seed in (1, 2):
        thorny = fd.thorny_cells(n, 0.25, seed)
        counts = torch.poisson(torch.full((d, n), 5.0), generator=g) * thorny.float()
        parts.append({"exc": counts * s["mossy"] * 0.65, "exc_single": counts * s["mossy"] * 0.35,
                      "ffi": fd.feedforward_inhibition(counts, s["ffi"], "even", thorny),
                      "act": torch.rand(d, ec, generator=g) < 0.1,
                      "idx": fd.perforant_inputs_of(rc.wire_perforant(n, ec, seed)),
                      "thorny": thorny, "seed": seed,
                      "theta": fd.cell_thresholds(3.3, thorny, 0.4, fd.THETA_SPREAD, seed)})
    batches = fd.batches_of(parts, 2)
    gain, act, ok, res = fd.calibrate_study_gain(batches, s, 6, "full")
    assert abs(act - 6) < 2.5
    assert res[0][0].sum(dim=2).float().mean().item() == pytest.approx(act)
    log = fd.study_log(res, batches)
    assert log["mean_cells"] == pytest.approx(act) and 0 <= log["stored_athorny_share"] <= 1
    # the k-winners knockout: at most k cells fire in a step, so a pattern
    # holds at most k cells per step of the window
    kres = fd.run_batches(batches, dict(s, inhibition=False), None, 6, "ko_inhibition")
    assert torch.all(kres[0][0].sum(dim=2) <= 6 * fd.steps_of(fd.STUDY_WINDOW_MS))


def test_recall_in_blocks_of_rows_gives_the_same_states():
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    st = fd.Study(shared, "full", cfg, gains)
    mem = fd.Memory(study_codes, st.stored, shared.C, 3, torch.zeros(600), cfg, shared, st.k,
                    scale=st.S, potentiated=st.potentiated)
    W = fd.recurrent_weights(mem.ca3.W, mem.S, True, fd.REC_LTP)
    whole = fd.recall(mem, test, "full", st, "intact", W, block=10000)
    parts = fd.recall(mem, test, "full", st, "intact", W, block=3)
    for a, b in zip(whole[:3], parts[:3]):
        assert torch.equal(a, b)
    for k in whole[3]:
        assert torch.equal(whole[3][k], parts[3][k])


# ------------------------------------------------------------ fifth amendment

def test_fifth_amendment_values_are_the_measured_ones():
    # change 17: perisomatic inhibitory synapses read off Zheng and
    # colleagues 2026, Figure 6a (37 perisomatic axons), onto thorny and
    # sparsely thorny cells, per cell with 24% of cells sparsely thorny
    assert fd.ZHENG_PERISOMATIC_SYNAPSES == (13616, 7862)
    assert fd.ATHORNY_INHIBITION == pytest.approx((7862 / 0.24) / (13616 / 0.76))
    assert round(fd.ATHORNY_INHIBITION, 2) == 1.83
    assert fd.ATHORNY_INHIBITION_RANGE == pytest.approx(
        {"apool_half": fd.ATHORNY_INHIBITION / 2, "apool_double": fd.ATHORNY_INHIBITION * 2})
    assert [round(v, 2) for v in fd.ATHORNY_INHIBITION_RANGE.values()] == [0.91, 3.66]
    s = fd.SETTINGS
    assert s["full"]["athorny_inhibition"] == fd.ATHORNY_INHIBITION
    assert s["ko_celltypes"]["athorny_inhibition"] is None
    # change 16: 65% of granule cells' firing events are bursts
    # (Pernia-Andrade and Jonas 2014)
    assert fd.GRANULE_BURST_SHARE == 0.65
    # change 14: a cell joins a pattern with one spike in the window
    assert fd.SPIKES_TO_JOIN == 1.0
    # change 15: p = e / (e + 1) at weight e + 1
    p, w = fd.sparse_pairs(fd.type_scales(fd.SAMMONS_RATES))
    assert torch.allclose(p, torch.tensor([[1.875 / 2.875, 0.5 / 1.5], [1.375 / 2.375, 0.5]]))
    assert torch.allclose(w, torch.tensor([[2.875, 1.5], [2.375, 2.0]]))
    assert [round(x, 3) for x in p.flatten().tolist()] == [0.652, 0.333, 0.579, 0.5]
    # sixty conditions since the twelfth amendment
    assert len(fd.CONDITIONS) == 60
    assert fd.RANGES[18:20] == ("apool_half", "apool_double")


def test_sparse_wiring_keeps_the_mean_and_gives_the_binomial_spread():
    n = 3000
    thorny = fd.thorny_cells(n, 0.24, seed=4)
    S = fd.recurrent_scale(n, thorny, fd.SAMMONS_RATES, seed=5)
    assert torch.equal(S, fd.recurrent_scale(n, thorny, fd.SAMMONS_RATES, seed=5))
    assert not torch.equal(S, fd.recurrent_scale(n, thorny, fd.SAMMONS_RATES, seed=6))
    # connected share of each type pair at p = e / (e + 1)
    A, T = ~thorny, thorny
    for pre, post, e in ((A, A, 1.875), (T, A, 1.375), (T, T, 1.0), (A, T, 0.5)):
        block = S[pre][:, post]
        off = ~torch.eye(block.shape[0], dtype=torch.bool) if pre is post else \
            torch.ones_like(block, dtype=torch.bool)
        assert (block[off] > 0).float().mean().item() == pytest.approx(e / (e + 1), abs=0.01)
    # 60 active thorny cells: the input onto thorny cells keeps its mean (60
    # units) and has the binomial variance, about the mean
    g = torch.Generator().manual_seed(7)
    pre = T.nonzero().flatten()
    on = torch.zeros(n)
    on[pre[torch.randperm(len(pre), generator=g)[:60]]] = 1
    x = (on @ S)[T & (on == 0)]
    assert x.mean().item() == pytest.approx(60, rel=0.03)
    assert x.var().item() == pytest.approx(60, rel=0.15)
    # with one cell type every pair is connected with p 0.5 at weight 2
    one = fd.recurrent_scale(n, None, None, seed=5)
    off = ~torch.eye(n, dtype=torch.bool)
    assert set(one[off].unique().tolist()) == {0.0, 2.0}
    assert (one[off] > 0).float().mean().item() == pytest.approx(0.5, abs=0.005)
    assert torch.all(one.diagonal() == 0)


def test_potentiation_acts_only_on_connected_pairs():
    # cells 0 and 1 thorny, cell 2 athorny: T->T weight 2, T->A 2.375, A->T
    # 1.5; pairs 0->2, 1->0 and the diagonal unconnected
    S = torch.tensor([[0.0, 2.0, 0.0], [0.0, 0.0, 2.375], [1.5, 1.5, 0.0]])
    P = torch.ones(3, 3) - torch.eye(3)
    # every pair potentiated: connected pairs carry w x 1.78, others nothing
    assert torch.allclose(fd.recurrent_weights(P * S, S, True, 1.78), S * 1.78)
    # synapses silent before learning (ko_naive): a potentiated connected
    # pair carries its weight, whose expected input is the pair's scale
    assert torch.equal(fd.recurrent_weights(P * S, S, False, None), S)
    # at study: the clipped binary rule raises connected pairs only
    thorny = torch.tensor([[True, True, False]])
    s = dict(fd.SETTINGS["ko_ach"])        # without the encoding state (eighth amendment)
    rec = fd.StudyRecurrent(thorny, s, (S > 0)[None])
    assert torch.equal(rec.W[0], S * fd.REC_BASE)
    rec.potentiate(0, torch.tensor([0, 1, 2]))
    assert torch.allclose(rec.W[0], S * fd.REC_LTP)


def test_a_cell_joins_a_pattern_after_one_spike_in_the_window():
    # a thorny cell at a steady rate r fires r x 56 ms spikes in the window:
    # 17 Hz gives 0.95 spikes (not counted), 18.5 Hz 1.04 (counted)
    n = 2
    thorny = torch.ones(n, dtype=torch.bool)
    c = fd.Cells(torch.full((n,), 3.3), thorny)
    c.decay = torch.zeros(n)
    fire = fd.Fire(0.0, c)
    E = 3.3 * torch.exp(torch.tensor([[1.7, 1.85]]))
    zero = fd.DenseRecurrent(torch.zeros(n, n))
    steps = fd.steps_of(fd.RECALL_WINDOW_MS)
    st, _, _, fired = fd.step_dynamics(fd.State(E.clone(), exc=E.clone()), E, zero, fire, steps)
    assert torch.allclose(fire.rates(st.V), torch.tensor([[17.0, 18.5]]))
    assert fired.tolist() == [[False, True]]
    # counted from count_from on only
    _, _, _, late = fd.step_dynamics(fd.State(E.clone(), exc=E.clone()), E, zero, fire, steps,
                                     count_from=1)
    assert late.tolist() == [[False, False]]
    # an athorny cell that starts to fire bursts at 143 Hz: about 3.4 spikes
    # in its first 24.8 ms, so it joins even at a low sustained rate
    types = torch.tensor([True, False])
    c2 = fd.Cells(torch.full((n,), 3.3), types)
    c2.decay = torch.zeros(n)
    low = torch.full((1, n), 3.3 * math.exp(0.1))      # 1 Hz sustained
    _, _, _, fired = fd.step_dynamics(fd.State(torch.zeros(1, n), exc=low.clone()), low, zero,
                                      fd.Fire(0.0, c2), steps)
    assert fired.tolist() == [[False, True]]


def test_granule_cells_burst_in_65_percent_of_events():
    b = fd.granule_bursts(400, 3000, seed=8, phase="study")
    assert b.dtype == torch.bool and b.shape == (400, 3000)
    assert b.float().mean().item() == pytest.approx(0.65, abs=0.005)
    assert torch.equal(b, fd.granule_bursts(400, 3000, seed=8, phase="study"))
    assert not torch.equal(b, fd.granule_bursts(400, 3000, seed=8, phase="test"))
    assert not torch.equal(b, fd.granule_bursts(400, 3000, seed=9, phase="study"))
    # the first events' draws do not depend on how many events follow
    assert torch.equal(fd.granule_bursts(10, 3000, seed=8, phase="study"), b[:10])
    # bursting and single-spike inputs add up to the whole mossy input
    mossy = rc.MossyFibres(3000, 50, in_degree=40, seed=2)
    D = (torch.rand(6, 3000, generator=torch.Generator().manual_seed(3)) < 0.05).float()
    mask = torch.ones(1, 50)
    mask[0, :10] = 0
    burst, single = fd.mossy_excitation(mossy, D, b[:6], 2.29, mask)
    whole = dr.mossy_units(mossy, mossy.drive(D) * mask, 2.29)
    assert torch.allclose(burst + single, whole, atol=1e-4)
    assert torch.equal(burst[:, :10], torch.zeros(6, 10))
    assert burst.sum() > single.sum() > 0
    # in time steps only the bursting part facilitates: with no recurrent
    # input and membranes that follow their input at once, a cell's input
    # is burst x facilitation + single
    n = 50
    c = fd.Cells(torch.full((n,), 1e6), torch.ones(n, dtype=torch.bool))
    c.decay = torch.zeros(n)
    zero = fd.DenseRecurrent(torch.zeros(n, n))
    for steps, f in ((1, 1.0), (4, 2.57), (6, 3.12)):
        st, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(6, n)), torch.zeros(6, n), zero,
                                       fd.Fire(0.0, c), steps, mossy=burst,
                                       facilitation=fd.FACILITATION, mossy_single=single)
        # the synaptic current's last move was toward burst x f + single
        keep = math.exp(-fd.DT_MS / fd.EPSC_DECAY_MS)
        st0, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(6, n)), torch.zeros(6, n), zero,
                                        fd.Fire(0.0, c), steps - 1, mossy=burst,
                                        facilitation=fd.FACILITATION, mossy_single=single)
        assert torch.allclose(st.exc, keep * st0.exc + (1 - keep) * (burst * f + single),
                              atol=1e-4)


def test_study_parts_split_the_mossy_input_and_count_every_input_for_the_inhibition():
    s = fd.SETTINGS["ko_ach"]
    n_ca3 = 200
    mossy = rc.MossyFibres(3000, n_ca3, in_degree=40, seed=2)
    D = (torch.rand(6, 3000, generator=torch.Generator().manual_seed(3)) < 0.05).float()
    b = fd.granule_bursts(6, 3000, seed=11, phase="study")
    exc, single, ffi, thorny, theta = fd.study_parts(s, n_ca3, mossy, D, 11, b)
    mask = thorny.float()[None, :]
    whole = dr.mossy_units(mossy, mossy.drive(D) * mask, s["mossy"])
    assert torch.allclose(exc + single, whole, atol=1e-4)
    assert torch.allclose(ffi, fd.feedforward_inhibition(fd.mossy_counts(mossy, D) * mask,
                                                         s["ffi"], "even", thorny))


def test_athorny_cells_receive_their_own_share_of_feedback_inhibition():
    # cells 0 and 1 have the same threshold and input; cell 1 is athorny and
    # receives 1.83 times the pooled inhibition; cell 2 drives the inhibition
    thorny = torch.tensor([True, False, True])
    c = fd.Cells(torch.full((3,), 3.3), thorny, athorny_inhibition=fd.ATHORNY_INHIBITION)
    assert torch.allclose(c.inh_scale, torch.tensor([1.0, fd.ATHORNY_INHIBITION, 1.0]))
    c.decay = torch.zeros(3)
    fire = fd.Fire(0.5, c)
    E = torch.tensor([[20.0, 20.0, 200.0]])
    zero = fd.DenseRecurrent(torch.zeros(3, 3))
    st, _, _, _ = fd.step_dynamics(fd.State(torch.zeros(1, 3), exc=E.clone()), E, zero, fire, 10)
    assert st.inh.item() > 0
    assert st.V[0, 0].item() == pytest.approx((st.exc[0, 0] - st.inh[0, 0]).item(), rel=1e-5)
    assert st.V[0, 1].item() == pytest.approx(
        (st.exc[0, 1] - fd.ATHORNY_INHIBITION * st.inh[0, 0]).item(), rel=1e-5)
    # the starting state's fixed point uses the same shares
    st0 = fire.start(E)
    assert torch.allclose(st0.V, E - st0.inh * c.inh_scale)
    # one cell type, or no factor: every cell receives the pooled inhibition
    assert torch.equal(fd.Cells(torch.full((3,), 3.3), thorny, types=False,
                                athorny_inhibition=2.0).inh_scale, torch.ones(3))
    assert torch.equal(fd.Cells(torch.full((3,), 3.3), thorny).inh_scale, torch.ones(3))
    # the settings reach the cells
    for name, f in (("full", fd.ATHORNY_INHIBITION),
                    ("apool_half", fd.ATHORNY_INHIBITION / 2),
                    ("apool_double", fd.ATHORNY_INHIBITION * 2)):
        cells = fd.make_cells(fd.SETTINGS[name], torch.full((3,), 3.3), thorny)
        assert cells.inh_scale[1].item() == pytest.approx(f)


def run_script_groups(prefix):
    import re
    text = (REPO / "scripts" / "run_e10.sh").read_text().replace("\\\n", " ")
    return {int(m.group(1)): m.group(2).split()
            for m in re.finditer(r'^{}(\d)="([^"]*)"'.format(prefix), text, re.M)}


REPO = __import__("pathlib").Path(__file__).resolve().parents[1]


def test_the_run_script_runs_six_groups_of_conditions_and_six_gain_parts():
    groups = run_script_groups("GROUP")
    assert sorted(groups) == [1, 2, 3, 4, 5, 6]
    names = [c for g in groups.values() for c in g]
    assert sorted(names) == sorted(fd.CONDITIONS) and len(names) == len(set(names))
    sizes = [len(g) for g in groups.values()]
    assert max(sizes) - min(sizes) <= 2
    # conditions that share a study run in the same process
    for g in groups.values():
        for c in g:
            if c in fd.SETTINGS:
                partners = [x for x in fd.SETTINGS if fd.study_key(x) == fd.study_key(c)]
                assert set(partners) <= set(g)
    gains = run_script_groups("GAINS")
    assert sorted(gains) == [1, 2, 3, 4, 5, 6]
    studies = [c for g in gains.values() for c in g]
    assert sorted(studies) == sorted(fd.study_names()) and len(studies) == len(set(studies))
    text = (REPO / "scripts" / "run_e10.sh").read_text()
    assert "--max-gb 6" in text


def test_a_study_target_no_gain_can_reach_leaves_the_gain_at_0():
    # item 2: if even no inhibition leaves fewer active cells than the
    # target, the gain is 0 and the target is reported as not reached
    n, ec, d = 40, 100, 4
    s = dict(fd.SETTINGS["full"], athorny=0.25)
    thorny = fd.thorny_cells(n, 0.25, 1)
    parts = [{"exc": torch.zeros(d, n), "exc_single": torch.zeros(d, n),
              "ffi": torch.zeros(d, n), "act": torch.zeros(d, ec, dtype=torch.bool),
              "idx": fd.perforant_inputs_of(rc.wire_perforant(n, ec, 1)), "thorny": thorny,
              "seed": 1, "theta": fd.cell_thresholds(3.3, thorny, 0.4, fd.THETA_SPREAD, 1)}]
    batches = fd.batches_of(parts, 1)
    calls = []
    real = fd.run_batches

    def counted(*a, **k):
        calls.append(1)
        return real(*a, **k)

    fd.run_batches = counted
    try:
        gain, act, ok, res = fd.calibrate_study_gain(batches, s, 6, "full")
    finally:
        fd.run_batches = real
    assert gain == 0.0 and act == 0.0 and not ok
    # the bisection comes down to 1/4096 of its first gain, then checks no
    # inhibition once
    assert len(calls) <= 16


def test_recurrent_updates_are_the_product_row_by_row():
    # the recurrent input update is change @ W, each row computed on its
    # own, so recall in blocks of rows gives the same numbers
    n = 400
    thorny = fd.thorny_cells(n, 0.24, 1)
    W = fd.recurrent_scale(n, thorny, fd.SAMMONS_RATES, 3) * 1.3
    g = torch.Generator().manual_seed(0)
    change = (torch.rand(20, n, generator=g) < 0.05).float() * \
        (torch.rand(20, n, generator=g) * 3 - 1)
    rec = fd.DenseRecurrent(W)
    d = rec.delta(change)
    assert torch.allclose(d, change @ W, atol=1e-4)
    assert torch.equal(rec.delta(change[3:7]), d[3:7])
    assert torch.equal(rec.delta(torch.zeros(2, n)), torch.zeros(2, n))
    # the sparse product, not a row copy per changed cell
    import inspect
    assert "sparse" in inspect.getsource(fd.DenseRecurrent.delta)


# ------------------------------------------------------------ eighth amendment: acetylcholine

def test_eighth_amendment_values_are_the_measured_ones():
    # Prince and colleagues 2021, 5 uM carbachol: recurrent EPSC to 42.4%,
    # mossy EPSC to 75.6%, first feedforward IPSC unchanged; perforant field
    # EPSP suppressed 35.5% at 5 uM (Kremin and Hasselmo 2007); revision:
    # athorny burst x 0.5, thorny onset burst 17.5 x 5.7 Hz (Hunt and
    # colleagues 2018, figures; Linaro, Levy and Hunt 2022)
    assert fd.THORNY_ACH_BURST_HZ == pytest.approx(5.7 * 175 / 10)
    assert fd.ACH == (0.424, 0.756, 0.645, 1.0, 1.0, 0.5, fd.THORNY_ACH_BURST_HZ)
    assert fd.ACH_PARTS == ("rec", "mossy", "pp", "ffi", "fbi", "athorny_burst", "thorny_burst")
    s = fd.SETTINGS
    assert s["full"]["ach"] == fd.ACH and not s["full"]["ach_recall"]
    assert "ach_burst" not in s["full"]
    assert s["ko_ach"]["ach"] is None
    with_ = {name: dict(zip(fd.ACH_PARTS, s[name]["ach"])) for name in s if s[name]["ach"]}
    changes = {"ach_rec0.524": {"rec": 0.524}, "ach_rec0.52": {"rec": 0.52},
               "ach_rec0.94": {"rec": 1 - 0.0627}, "ach_mossy1": {"mossy": 1.0},
               "ach_ffi0.293": {"ffi": 0.293}, "ach_pp1": {"pp": 1.0},
               "ach_pp1.12": {"pp": 1 + 0.1219}, "ach_fbi0.86": {"fbi": 1 - 0.1398},
               "ach_burst0": {"athorny_burst": 0.0}, "ach_burst1": {"athorny_burst": 1.0}}
    main = dict(zip(fd.ACH_PARTS, fd.ACH))
    for name, ch in changes.items():
        assert with_[name] == pytest.approx({**main, **ch})
    assert s["ach_recall"]["ach_recall"] and s["ach_recall"]["ach"] == fd.ACH
    assert s["ko_celltypes"]["ach"] == fd.ACH
    # the factors by phase
    assert fd.ach_at(s["full"], "study") == main
    off = {"rec": 1.0, "mossy": 1.0, "pp": 1.0, "ffi": 1.0, "fbi": 1.0, "athorny_burst": 1.0,
           "thorny_burst": 0.0}
    assert fd.ach_at(s["full"], "recall") == off and fd.ach_at(s["ko_ach"], "study") == off
    assert fd.ach_at(s["ach_recall"], "recall") == main


def test_the_encoding_state_changes_the_onset_burst_by_cell_type():
    thorny = torch.tensor([True, False])
    th = torch.tensor([3.3, 1.32])
    s = fd.SETTINGS
    study = fd.make_cells(s["full"], th, thorny, phase="study").burst_hz
    recall = fd.make_cells(s["full"], th, thorny, phase="recall").burst_hz
    assert torch.allclose(study, torch.tensor([fd.THORNY_ACH_BURST_HZ, 0.5 * 143.0]))
    assert torch.allclose(recall, torch.tensor([0.0, 143.0]))
    assert torch.allclose(fd.make_cells(s["ach_burst0"], th, thorny, phase="study").burst_hz,
                          torch.tensor([fd.THORNY_ACH_BURST_HZ, 0.0]))
    assert torch.allclose(fd.make_cells(s["ach_burst1"], th, thorny, phase="study").burst_hz,
                          torch.tensor([fd.THORNY_ACH_BURST_HZ, 143.0]))
    # athorny cells without their burst (noburst) keep none; thorny cells
    # still gain theirs at study
    assert torch.allclose(fd.make_cells(s["noburst"], th, thorny, phase="study").burst_hz,
                          torch.tensor([fd.THORNY_ACH_BURST_HZ, 0.0]))
    assert torch.equal(fd.make_cells(s["ko_ach"], th, thorny, phase="study").burst_hz,
                       torch.tensor([0.0, 143.0]))
    # one cell type: every cell is thorny and bursts at study
    one = fd.make_cells(s["ko_celltypes"], th, thorny, phase="study").burst_hz
    assert torch.allclose(one, torch.full((2,), fd.THORNY_ACH_BURST_HZ))
    # thresholds do not change
    assert fd.make_cells(s["full"], th, thorny, phase="study").theta is th


def test_feedback_inhibition_in_the_encoding_state_scales_the_gain_by_phase():
    s = fd.SETTINGS
    assert fd.phase_gain(s["full"], 2.0, "study") == 2.0
    assert fd.phase_gain(s["ach_fbi0.86"], 2.0, "study") == pytest.approx(2.0 * (1 - 0.1398))
    assert fd.phase_gain(s["ach_fbi0.86"], 2.0, "recall") == 2.0
    assert fd.phase_gain(s["ko_inhibition"], None, "study") is None


def test_the_encoding_state_scales_mossy_input_and_feedforward_inhibition_at_study():
    n_ca3 = 200
    mossy = rc.MossyFibres(3000, n_ca3, in_degree=40, seed=2)
    D = (torch.rand(6, 3000, generator=torch.Generator().manual_seed(3)) < 0.05).float()
    b = fd.granule_bursts(6, 3000, seed=11, phase="study")
    a = fd.study_parts(fd.SETTINGS["full"], n_ca3, mossy, D, 11, b)
    z = fd.study_parts(fd.SETTINGS["ko_ach"], n_ca3, mossy, D, 11, b)
    assert torch.allclose(a[0], z[0] * 0.756) and torch.allclose(a[1], z[1] * 0.756)
    assert torch.allclose(a[2], z[2])
    f = fd.study_parts(fd.SETTINGS["ach_ffi0.293"], n_ca3, mossy, D, 11, b)
    assert torch.allclose(f[2], z[2] * 0.293)


def test_the_encoding_state_scales_every_recurrent_synapse_at_study():
    S = torch.tensor([[0.0, 2.0, 0.0], [0.0, 0.0, 2.375], [1.5, 1.5, 0.0]])
    thorny = torch.tensor([[True, True, False]])
    rec = fd.StudyRecurrent(thorny, fd.SETTINGS["full"], (S > 0)[None])
    assert torch.allclose(rec.W[0], S * 0.424)
    rec.potentiate(0, torch.tensor([0, 1, 2]))
    assert torch.allclose(rec.W[0], S * fd.REC_LTP * 0.424)
    plain = fd.StudyRecurrent(thorny, fd.SETTINGS["ko_ach"], (S > 0)[None])
    assert torch.allclose(plain.W[0], S)


def test_acetylcholine_at_recall_scales_the_recall_inputs(small_run):
    codes, lst, close, cfg, gains, out = small_run
    a, b = out["conditions"]["full"], out["conditions"]["ach_recall"]
    # the same study; only recall differs
    assert a["study"] == b["study"]
    assert a["ca3"]["intact"] != b["ca3"]["intact"]


# ------------------------------------------------------------ ninth amendment: inhibition in each state

def test_recall_uses_the_gain_of_the_circuit_without_the_encoding_state():
    # change 19: at recall the encoding state is off, so recall uses the gain
    # set for the same circuit without it; conditions that differ from full
    # only by the encoding state use full's
    for c in ("full", "ko_ec_ca1", "ko_ach", "ach_rec0.94", "ach_fbi0.86", "ach_burst1"):
        assert fd.recall_name(c) == "full"
    for c in ("mossy0.86", "ko_celltypes", "ko_record", "target14", "localffi", "noburst"):
        assert fd.recall_name(c) == c
    # the encoding state is on at recall here: its study gain serves both
    assert fd.recall_name("ach_recall") is None
    assert fd.recall_settings("full")["ach"] is None
    gains = {"ca3": {n: {"gain": 0.5 + i / 100} for i, n in enumerate(fd.study_names())},
             "ca3_recall": {"full": {"gain": 1.242}, "mossy0.86": {"gain": 1.238}}}
    gains["ca3"]["ko_inhibition"]["gain"] = None
    assert fd.recall_gain("full", gains) == 1.242
    assert fd.recall_gain("ach_rec0.94", gains) == 1.242
    assert fd.recall_gain("mossy0.86", gains) == 1.238
    assert fd.recall_gain("ach_recall", gains) == gains["ca3"]["full"]["gain"]
    assert fd.recall_gain("ko_inhibition", gains) is None
    with pytest.raises(SystemExit, match="recall gains"):
        fd.recall_gain("full", {"ca3": gains["ca3"]})


def test_study_uses_the_study_gain_and_recall_the_recall_gain():
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    st = fd.Study(shared, "full", cfg, gains)
    assert st.g_ca3 == gains["ca3"]["full"]["gain"]
    assert gains["ca3_recall"]["full"]["gain"] != gains["ca3"]["full"]["gain"]
    for c, g in (("full", gains["ca3_recall"]["full"]["gain"]),
                 ("ko_ec_ca1", gains["ca3_recall"]["full"]["gain"]),
                 ("ach_recall", gains["ca3"]["full"]["gain"])):
        assert fd.recall_fire(c, st).gain == pytest.approx(g)
    # the study runs at the study gain, whatever the recall gain
    other = dict(gains, ca3_recall={k: {"gain": 99.0} for k in gains["ca3_recall"]})
    assert torch.equal(st.stored, fd.Study(shared, "full", cfg, other).stored)


# ------------------------------------------------------------ tenth amendment: adaptation

def test_tenth_amendment_values_are_the_measured_ones():
    # Ecker and colleagues 2022, Table 2: CA3 pyramidal AdEx fit
    assert fd.ADAPT_TAU_MS == 84.93
    rh = fd.adex_rheobase(4.31, -0.27, -24.42, -75.19, 4.23)
    assert rh == pytest.approx(4.04 * (-24.42 + 75.19 - 4.23 + 4.23 * math.log(4.04 / 4.31)))
    assert round(rh, 1) == 186.9
    assert fd.ADAPT_BETA_THORNY == pytest.approx(206.84 / rh)
    assert round(fd.ADAPT_BETA_THORNY, 3) == 1.107
    # AHP medians -6.2 and -1.2 mV (Linaro, Levy and Hunt 2022, S1 Table)
    assert fd.ADAPT_BETA_ATHORNY == pytest.approx(fd.ADAPT_BETA_THORNY * 1.2 / 6.2)
    assert fd.ADAPT == (84.93, fd.ADAPT_BETA_THORNY, fd.ADAPT_BETA_ATHORNY)
    s = fd.SETTINGS
    assert s["full"]["adapt"] == fd.ADAPT and not s["full"]["adapt_study"]
    assert s["ko_adapt"]["adapt"] is None
    assert s["adapt_tau50"]["adapt"] == (50.0, fd.ADAPT_BETA_THORNY, fd.ADAPT_BETA_ATHORNY)
    assert s["adapt_athorny0.63"]["adapt"] == pytest.approx(
        (84.93, fd.ADAPT_BETA_THORNY, fd.ADAPT_BETA_THORNY * 85 / 150))
    assert s["adapt_study"]["adapt_study"] and s["adapt_study"]["adapt"] == fd.ADAPT


def test_adaptation_is_off_wherever_the_encoding_state_is_on():
    s = fd.SETTINGS
    assert fd.adapt_at(s["full"], "study") is None
    assert fd.adapt_at(s["full"], "recall") == fd.ADAPT
    assert fd.adapt_at(s["ko_ach"], "study") == fd.ADAPT
    assert fd.adapt_at(s["adapt_study"], "study") == fd.ADAPT
    assert fd.adapt_at(s["ach_recall"], "recall") is None
    assert fd.adapt_at(s["ko_adapt"], "study") is None and fd.adapt_at(s["ko_adapt"], "recall") is None
    th = torch.tensor([3.3, 1.32])
    thorny = torch.tensor([True, False])
    assert fd.make_cells(s["full"], th, thorny, phase="study").beta is None
    c = fd.make_cells(s["full"], th, thorny, phase="recall")
    assert torch.allclose(c.beta, torch.tensor([fd.ADAPT_BETA_THORNY, fd.ADAPT_BETA_ATHORNY]))
    assert c.adapt_keep == pytest.approx(math.exp(-2.0 / 84.93))
    # one cell type: every cell has the thorny increment
    one = fd.make_cells(s["ko_celltypes"], th, thorny, phase="recall")
    assert torch.allclose(one.beta, torch.full((2,), fd.ADAPT_BETA_THORNY))


def test_adaptation_rises_with_spikes_decays_and_lowers_the_rate():
    thorny = torch.tensor([True])
    c = fd.Cells(torch.tensor([3.3]), thorny, adapt=fd.ADAPT)
    c.decay = torch.zeros(1)                 # membranes follow their input at once
    fire = fd.Fire(0.0, c)
    E = torch.tensor([[3.3 * 3.0]])
    zero = fd.DenseRecurrent(torch.zeros(1, 1))
    st, _, _, _ = fd.step_dynamics(fd.State(E.clone(), exc=E.clone()), E, zero, fire, 30)
    # written out: rate from the input less w, then w decays and gains beta x spikes
    w, keep, dt = 0.0, math.exp(-2.0 / 84.93), 0.002
    for _ in range(30):
        r = 10.0 * math.log(max(3.0 - w, 1.0))
        w = w * keep + fd.ADAPT_BETA_THORNY * r * dt
    assert st.w.item() == pytest.approx(w, rel=1e-4)
    assert fd.Cells(torch.tensor([3.3]), thorny).rate(E, st.w).item() < c.rate(E).item()
    # with no input and no current left, the cell is silent and w decays with tau_w
    quiet = fd.State(torch.zeros(1, 1), w=st.w.clone())
    st2, _, _, _ = fd.step_dynamics(quiet, torch.zeros(1, 1), zero, fire, 10)
    assert st2.w.item() == pytest.approx(st.w.item() * keep ** 10, rel=1e-4)
    # no adaptation: w stays 0
    plain = fd.Cells(torch.tensor([3.3]), thorny)
    st3, _, _, _ = fd.step_dynamics(fd.State(E.clone(), exc=E.clone()), E, zero,
                                    fd.Fire(0.0, plain), 30)
    assert st3.w.item() == 0.0


def test_recall_names_follow_the_circuit_with_adaptation():
    assert fd.recall_name("ko_adapt") == "ko_adapt"
    assert fd.recall_name("adapt_tau50") == "adapt_tau50"
    assert fd.recall_name("adapt_athorny0.63") == "adapt_athorny0.63"
    for c in ("full", "ko_ach", "ach_rec0.94", "adapt_study"):
        assert fd.recall_name(c) == "full"
    assert fd.recall_name("ach_recall") is None
    names = fd.recall_names()
    assert "ko_inhibition" not in names and "ko_adapt" in names and "full" in names
    assert fd.recall_settings("full")["ach"] is None
    assert fd.adapt_at(fd.recall_settings("full"), "study") == fd.ADAPT


def test_the_single_cell_check_compares_a_1_s_step_with_the_f_i_curve():
    out = fd.single_cell_check((1.5, 3.0, 10.0))
    for row in out:
        assert row["curve_hz"] == pytest.approx(10 * math.log(row["multiple"]))
        assert row["with_adaptation_hz"] < row["without_adaptation_hz"] <= row["curve_hz"] + 1e-6
    assert out[-1]["without_adaptation_hz"] > 0.9 * out[-1]["curve_hz"]


def test_gains_merge_can_update_an_existing_file(tmp_path):
    import json
    base = {"dg": {"gain": 1.0}, "ca3": {"full": {"gain": 0.8}, "ko_ach": {"gain": 1.2}},
            "ca3_recall": {"full": {"gain": 1.2}}, "seconds": 1.0, "peak_rss_gb": 1.0}
    part = {"dg": {"gain": 1.0}, "ca3": {"ko_ach": {"gain": 0.9}},
            "ca3_recall": {"full": {"gain": 1.5}, "mossy0.86": {"gain": 1.4}},
            "seconds": 2.0, "peak_rss_gb": 2.0}
    f, q = tmp_path / "g.json", tmp_path / "p.json"
    f.write_text(json.dumps(base))
    q.write_text(json.dumps(part))
    fd.main(["gains", "--merge", str(q), "--update", "--out", str(f)])
    g = json.loads(f.read_text())
    assert g["ca3"] == {"full": {"gain": 0.8}, "ko_ach": {"gain": 0.9}}
    assert g["ca3_recall"] == {"full": {"gain": 1.5}, "mossy0.86": {"gain": 1.4}}


# ------------------------------------------------------------ revision of change 20: refit rate rule

def test_the_rate_rule_holds_c_at_1_and_fits_k_alone():
    # change 22: a cell starts firing at its own rheobase; K over 1 to 60 at
    # step 0.05, the ten steps the in-vivo curve was built from (1 s pulses,
    # 20 pA steps above an 18 pA current threshold; Kowalski and colleagues 2016)
    assert fd.FI_FIT_MULTIPLES == pytest.approx(tuple(i / 18 for i in range(20, 201, 20)))
    fit = fd.adapted_rule(fd.ADAPT)
    curve = torch.tensor([10 * math.log(x) for x in fd.FI_FIT_MULTIPLES])
    for kind in ("thorny", "athorny"):
        assert fit[kind]["c"] == 1.0
        K = fit[kind]["K"]
        assert 1.0 <= K <= 60.0 and abs(K / 0.05 - round(K / 0.05)) < 1e-6
        Ks = torch.linspace(1.0, 60.0, 1181)
        m = fd.one_second_means(fd.FI_FIT_MULTIPLES, Ks, torch.ones_like(Ks), fd.ADAPT,
                                thorny=(kind == "thorny"))
        loss = ((m - curve[None]) ** 2).sum(dim=1)
        # K is the minimum of the whole grid, and the grid has one minimum
        assert K == pytest.approx(float(Ks[int(loss.argmin())]))
        inner = (loss[1:-1] < loss[:-2]) & (loss[1:-1] <= loss[2:])
        edges = int(loss[0] < loss[1]) + int(loss[-1] < loss[-2])
        assert int(inner.sum()) + edges == 1
        res = fd.one_second_means(fd.FI_FIT_MULTIPLES, K, 1.0, fd.ADAPT, thorny=(kind == "thorny"))
        assert [r - c for r, c in zip(res, curve.tolist())] == pytest.approx(
            fit[kind]["residuals_hz"], abs=1e-4)
    # the athorny rule with change 23 in force (as computed separately):
    # a whole burst of 3.43 spikes at every step
    assert fit["athorny"]["K"] == pytest.approx(8.85)
    assert fit["athorny"]["loss"] == pytest.approx(11.52, abs=0.01)
    m = fd.one_second_means(fd.FI_FIT_MULTIPLES, 8.85, 1.0, fd.ADAPT, thorny=False)
    assert m == pytest.approx([3.95, 9.28, 12.81, 15.35, 17.35, 18.96, 20.34, 21.54, 22.58, 23.51],
                              abs=0.01)
    # a thorny cell does not fire below its rheobase
    below = fd.one_second_means([0.8, 0.9], fit["thorny"]["K"], 1.0, fd.ADAPT, thorny=True)
    assert below == [0.0, 0.0]
    # an athorny cell is fitted with its own re-arm interval in force (change 23)
    short = fd.adapted_rule(fd.ADAPT, rearm=fd.REARM_KNOCKOUT_MS)
    assert short["thorny"]["K"] == fit["thorny"]["K"]


def test_the_rule_is_refit_only_where_adaptation_is_on():
    th = torch.tensor([3.3, 1.32])
    thorny = torch.tensor([True, False])
    s = fd.SETTINGS
    study = fd.make_cells(s["full"], th, thorny, phase="study")
    assert study.fi_gain == 10.0 and study.fi_c == 1.0
    fit = fd.adapted_rule(fd.ADAPT)
    rec = fd.make_cells(s["full"], th, thorny, phase="recall")
    assert torch.allclose(rec.fi_gain, torch.tensor([fit["thorny"]["K"], fit["athorny"]["K"]]))
    assert torch.allclose(rec.fi_c, torch.ones(2))
    # ko_ach: adaptation on at study, so the refit rule at study too
    ach = fd.make_cells(s["ko_ach"], th, thorny, phase="study")
    assert torch.allclose(ach.fi_gain, rec.fi_gain)
    # ranges refit with their own values
    for name in ("adapt_tau50", "adapt_athorny0.63"):
        f = fd.adapted_rule(s[name]["adapt"], s[name]["rearm"])
        c = fd.make_cells(s[name], th, thorny, phase="recall")
        assert torch.allclose(c.fi_gain, torch.tensor([f["thorny"]["K"], f["athorny"]["K"]]))
    assert fd.adapted_rule(s["adapt_tau50"]["adapt"])["thorny"] != fit["thorny"]
    st = fd.make_cells(s["adapt_study"], th, thorny, phase="study")
    assert torch.allclose(st.fi_gain, rec.fi_gain)
    # ko_adapt: the unrefit rule everywhere
    for phase in ("study", "recall"):
        c = fd.make_cells(s["ko_adapt"], th, thorny, phase=phase)
        assert c.fi_gain == 10.0 and c.fi_c == 1.0
    # the rule itself: K ln((I / rheobase - w) / c)
    c1 = fd.Cells(torch.tensor([2.0]), torch.tensor([True]))
    c1.fi_gain, c1.fi_c = 12.0, 0.8
    r = c1.rate(torch.tensor([[6.0]]), torch.tensor([[0.5]]))
    assert r.item() == pytest.approx(12.0 * math.log((3.0 - 0.5) / 0.8))


def test_the_single_cell_table_has_the_refit_rule():
    out = fd.single_cell_check((1.5, 3.0))
    for row in out:
        assert {"curve_hz", "without_adaptation_hz", "with_adaptation_hz",
                "with_adaptation_refit_hz"} <= set(row)
        assert abs(row["with_adaptation_refit_hz"] - row["curve_hz"]) < \
            abs(row["with_adaptation_hz"] - row["curve_hz"])


def test_each_condition_recalls_with_its_own_cells_even_when_studies_are_shared():
    # ach_recall, ko_adapt and the adaptation ranges share full's study but
    # not its recall cells: the onset bursts, the adaptation and the rate rule
    # at recall are each condition's own
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    st = fd.Study(shared, "full", cfg, gains)
    for c in ("full", "ach_recall", "ko_adapt", "adapt_tau50", "adapt_athorny0.63"):
        own = fd.make_cells(fd.SETTINGS[c], st.theta, st.thorny, phase="recall")
        cells = fd.recall_fire(c, st).cells
        assert torch.equal(cells.burst_hz, own.burst_hz)
        assert (cells.beta is None) == (own.beta is None)
        if own.beta is not None:
            assert torch.equal(cells.beta, own.beta) and cells.adapt_keep == own.adapt_keep
        assert torch.equal(torch.as_tensor(cells.fi_gain), torch.as_tensor(own.fi_gain))
    # adaptation is off at recall under ach_recall and in ko_adapt
    assert fd.recall_fire("ach_recall", st).cells.beta is None
    assert fd.recall_fire("ko_adapt", st).cells.beta is None
    assert fd.recall_fire("full", st).cells.beta is not None


# ------------------------------------------------------------ eleventh amendment

def test_the_event_fraction_is_the_measured_slope_times_spikes_over_the_full_gain():
    # Kobayashi and Poo 2004: 1.02% per postsynaptic spike (0.82, 2.13 low and
    # high); n = 6 spikes per picture (Ison and colleagues 2011); 78% full gain
    assert fd.event_fraction(6) == pytest.approx(1.02 * 6 / 78)
    assert fd.event_fraction(1000) == 1.0
    s = fd.SETTINGS
    assert s["full"]["event_f"] == pytest.approx(0.07846, abs=1e-5)
    expect = {"n2": 1.02 * 2 / 78, "n14": 1.02 * 14 / 78, "n27": 1.02 * 27 / 78,
              "eta0.82": 0.82 * 6 / 78, "eta2.13": 2.13 * 6 / 78, "ko_graded": 1.0}
    for c, v in expect.items():
        assert s[c]["event_f"] == pytest.approx(v)
    assert [round(expect[c], 3) for c in ("n2", "n14", "n27", "eta0.82", "eta2.13")] == \
        [0.026, 0.183, 0.353, 0.063, 0.164]
    # the full sizes are unchanged
    assert s["full"]["rec_ltp"] == 1.78 and s["full"]["pp_ltp"] == pytest.approx(1.567)


def test_event_draws_are_seeded_by_list_drawing_and_population():
    a = fd.event_draws(7, 3, "recurrent", (40, 40))
    assert torch.equal(a, fd.event_draws(7, 3, "recurrent", (40, 40)))
    for other in ((8, 3, "recurrent"), (7, 4, "recurrent"), (7, 3, "perforant")):
        assert not torch.equal(a, fd.event_draws(*other, (40, 40)))


def small_study_inputs(n=120, ec=300, d=12, seed=3, f=None, rearm=None):
    g = torch.Generator().manual_seed(11)
    s = dict(fd.SETTINGS["full"], athorny=0.25)
    if f is not None:
        s["event_f"] = f
    if rearm is not None:
        s["rearm"] = rearm
    thorny = fd.thorny_cells(n, 0.25, seed=3)
    counts = torch.poisson(torch.full((d, n), 3.0), generator=g) * thorny.float()
    ffi = fd.feedforward_inhibition(counts, 0.5, s["spread"], thorny)
    codes = (torch.rand(d, ec, generator=g) < 0.08).float()
    codes[6:] = codes[:6]
    C = rc.wire_perforant(n, ec, 5)
    theta = fd.cell_thresholds(3.3, thorny, 0.4, s["theta_spread"], 3)
    S = fd.recurrent_scale(n, thorny, s["rates"], seed=3)
    idx = fd.perforant_inputs_of(C).long()

    def run(seeds=(3,)):
        cells = fd.make_cells(s, theta[None], thorny[None])
        return fd.study_sequence(counts[None] * s["mossy"] * 0.65, ffi[None], (codes > 0)[None],
                                 idx[None], thorny[None], fd.make_fire(s, 0.05, 6, cells), s,
                                 (S > 0)[None], mossy_single=counts[None] * s["mossy"] * 0.35,
                                 seeds=list(seeds))

    return s, run, S, idx, codes


def test_switching_is_reproducible_and_seeded_by_the_list():
    s, run, S, idx, codes = small_study_inputs()
    a, b, c = run()[0], run()[0], run((9,))[0]
    assert torch.equal(a, b)
    # another list's seed draws other synapses (the patterns may still agree)
    stored = (a[0] > 0)
    p3 = fd.potentiated_set(stored, codes > 0, S > 0, idx, s, 3)
    p9 = fd.potentiated_set(stored, codes > 0, S > 0, idx, s, 9)
    assert not torch.equal(p3["rec"], p9["rec"]) and not torch.equal(p3["pp"], p9["pp"])


def test_the_realised_fraction_matches_f_within_sampling_error():
    n, d, k, ec = 400, 40, 60, 500
    g = torch.Generator().manual_seed(1)
    stored = fd.ca3space.random_patterns(d, n, k, g)
    act = torch.rand(d, ec, generator=g) < 0.2
    idx = fd.perforant_inputs_of(rc.wire_perforant(n, ec, 2)).long()
    conn = torch.rand(n, n, generator=g) < 0.5
    conn.fill_diagonal_(False)
    for f in (0.0785, 0.3):
        s = dict(fd.SETTINGS["full"], event_f=f)
        one = fd.potentiated_set(stored[:1], act[:1], conn, idx, s, 5)
        on = stored[0] > 0
        eligible_r = int((conn & on[:, None] & on[None, :]).sum())
        eligible_p = int(torch.gather(act[0].expand(n, ec), 1, idx)[on].sum())
        for key, eligible in (("rec", eligible_r), ("pp", eligible_p)):
            hits = int((one[key] > 0).sum())
            sd = math.sqrt(eligible * f * (1 - f))
            assert abs(hits - eligible * f) < 4 * sd
    # over the whole list, a synapse potentiates at the first successful draw
    s = dict(fd.SETTINGS["full"], event_f=0.3)
    whole = fd.potentiated_set(stored, act, conn, idx, s, 5)
    assert whole["rec_set"].sum() >= one["rec_set"].sum()


def test_a_synapse_stays_potentiated():
    s, run, S, idx, codes = small_study_inputs(d=12)
    stored = (run()[0][0] > 0)
    before = None
    for d in range(1, stored.shape[0] + 1):
        now = fd.potentiated_set(stored[:d], codes[:d] > 0, S > 0, idx, s, 3)
        if before is not None:
            assert torch.all(now["rec_set"] >= before["rec_set"])
            assert torch.all(now["pp_set"] >= before["pp_set"])
        before = now
    assert before["rec_set"].sum() > 0 and before["pp_set"].sum() > 0
    # potentiation acts only on connected synapses
    assert not (before["rec_set"] & ~(S > 0)).any()


def test_f_1_is_the_earlier_rule_bit_for_bit():
    # every connected synapse among the pattern's cells, and from its active EC
    # units, potentiates: the clipped binary rule of the earlier amendments
    s, run, S, idx, codes = small_study_inputs(f=1.0)
    stored = (run()[0][0] > 0)
    got = fd.potentiated_set(stored, codes > 0, S > 0, idx, s, 3)
    old = torch.zeros_like(S)
    for i in range(stored.shape[0]):
        old[stored[i][:, None] & stored[i][None, :]] = 1.0
    old.fill_diagonal_(0)
    assert torch.equal(got["rec"], old * (S > 0).float())
    pp = rc.Perforant(codes.shape[1], stored.shape[1], 6, "willshaw", seed=0,
                      connections=rc.wire_perforant(120, 300, 5))
    pp.store(codes, stored.float())
    W = torch.zeros_like(pp.W)
    W.scatter_(1, idx, got["pp"])
    assert torch.equal(W, pp.W)
    # and the same from an unconnected-pair reference: the study's patterns do
    # not depend on the seed when f = 1
    assert torch.equal(run((3,))[0], run((77,))[0])


def test_recall_uses_the_potentiated_set_the_study_left():
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    for name in ("full", "ko_graded", "n27", "ko_celltypes"):
        st = fd.Study(shared, name, cfg, gains)
        s = fd.SETTINGS[name]
        mem = fd.Memory(study_codes, st.stored, shared.C, 3, torch.zeros(600), cfg, shared, st.k,
                        scale=st.S, potentiated=st.potentiated)
        again = fd.potentiated_set(st.stored > 0, study_codes > 0, st.S > 0, shared.pp_idx.long(),
                                   s, 3)
        assert torch.equal(mem.ca3.W, again["rec"] * st.S)
        W = torch.zeros_like(mem.pp.W)
        W.scatter_(1, shared.pp_idx.long(), again["pp"])
        assert torch.equal(mem.pp.W, W)
        # the study's own final weights hold the same synapses
        last = fd.Study(shared, name, cfg, gains, keep_weights=True).final_weights
        rec_pot = last["rec"]
        assert torch.equal(rec_pot, again["rec_set"])
        assert torch.equal(last["pp"] > 0, again["pp_set"])
        # a thinned perforant path keeps only its connections' potentiation
        C = fd.thin(shared.C, 0.5, 3)
        thin = fd.Memory(study_codes, st.stored, C, 3, torch.zeros(600), cfg, shared, st.k,
                         scale=st.S, potentiated=st.potentiated)
        assert torch.equal(thin.pp.W, W * C.float())
    # the k-winners knockout and f = 1 store as the earlier rule did
    ref = fd.Study(shared, "ko_graded", cfg, gains)
    old = fd.Memory(study_codes, ref.stored, shared.C, 3, torch.zeros(600), cfg, shared, ref.k,
                    scale=ref.S)
    new = fd.Memory(study_codes, ref.stored, shared.C, 3, torch.zeros(600), cfg, shared, ref.k,
                    scale=ref.S, potentiated=ref.potentiated)
    assert torch.equal(old.ca3.W, new.ca3.W) and torch.equal(old.pp.W, new.pp.W)


def test_no_dg_arm_stores_with_the_same_rule():
    # the patterns differ (the perforant path's own), the rule and seed do not
    n, d, ec = 150, 6, 300
    g = torch.Generator().manual_seed(2)
    stored = fd.ca3space.random_patterns(d, n, 12, g)
    act = torch.rand(d, ec, generator=g) < 0.1
    idx = fd.perforant_inputs_of(rc.wire_perforant(n, ec, 2)).long()
    conn = torch.rand(n, n, generator=g) < 0.5
    s = fd.SETTINGS["full"]
    a = fd.potentiated_set(stored, act, conn, idx, s, 4)
    b = fd.potentiated_set(stored, act, conn, idx, s, 4)
    assert torch.equal(a["rec"], b["rec"]) and 0 < a["rec"].sum() < (conn.sum())


def test_expression_follows_ca1s_time_course():
    # absent until 3 s, linear to full at 22.5 s; drawings 2.5 s apart
    assert fd.expression(1) == 0.0                       # 2.5 s
    assert fd.expression(2) == pytest.approx((5.0 - 3.0) / 19.5)
    assert fd.expression(8) == pytest.approx((20.0 - 3.0) / 19.5)
    assert fd.expression(9) == 1.0 and fd.expression(200) == 1.0
    n, d, ec = 100, 12, 200
    g = torch.Generator().manual_seed(6)
    stored = torch.zeros(d, n)
    stored[0, :10] = 1                                   # only the first drawing stores
    act = torch.zeros(d, ec, dtype=torch.bool)
    act[0, :40] = True
    conn = torch.ones(n, n, dtype=torch.bool)
    conn.fill_diagonal_(False)
    idx = fd.perforant_inputs_of(rc.wire_perforant(n, ec, 2)).long()
    s = dict(fd.SETTINGS["express_ca1"], event_f=1.0)
    for length, gap in ((1, 1), (2, 2), (5, 5), (10, 9), (12, 9)):
        p = fd.potentiated_set(stored[:length], act[:length], conn, idx, s, 4)
        inside = p["rec"][:10, :10][~torch.eye(10, dtype=torch.bool)]
        assert torch.allclose(inside, torch.full_like(inside, fd.expression(min(gap, 9))))
    # expression is the only difference from full
    assert fd.SETTINGS["express_ca1"]["express"] and not fd.SETTINGS["full"]["express"]


def test_expression_at_study_rises_with_the_drawings_since():
    # the synapses of the drawing before are still silent when the next
    # drawing comes; a run with immediate expression differs
    s, run, S, idx, codes = small_study_inputs(d=12)
    a = run()[0]
    late = dict(s, express=True, event_f=1.0)
    now = dict(s, express=False, event_f=1.0)
    _, run_late, _, _, _ = small_study_inputs()
    rec = fd.StudyRecurrent(torch.ones(1, 10, dtype=torch.bool), dict(late, athorny=None),
                            torch.ones(1, 10, 10, dtype=torch.bool))
    on = torch.arange(5)
    base = rec.W[0].clone()
    rec.potentiate(0, on, event=0, f=1.0, seed=1)
    rec.advance(0, 1)                                     # next drawing, 2.5 s later
    assert torch.equal(rec.W[0], base)
    rec.advance(0, 2)                                     # 5 s later
    assert torch.allclose(rec.W[0, 0, 1],
                          base[0, 1] + fd.expression(2) * (fd.REC_LTP - 1) * base[0, 1])
    rec.advance(0, 9)
    assert torch.allclose(rec.W[0, 0, 1], base[0, 1] * fd.REC_LTP)
    assert not a.isnan().any() and now["express"] is False


def one_cell(rearm=500.0, burst_hz=143.0, adapt=None, theta=1.0):
    """A single athorny cell whose membrane follows its input at once."""
    c = fd.Cells(torch.tensor([theta]), torch.tensor([False]), rearm=rearm, adapt=adapt)
    c.decay, c.burst_hz = torch.zeros(1), torch.tensor([float(burst_hz)])
    return c, fd.Fire(0.0, c), fd.DenseRecurrent(torch.zeros(1, 1))


def drive(st, x, n, fire, zero):
    e = torch.tensor([[float(x)]])
    st.exc = e.clone()                                     # the current follows at once
    return fd.step_dynamics(st, e, zero, fire, n, count_from=0)[0]


def fresh():
    return fd.State(torch.zeros(1, 1))


def test_a_burst_restarts_500_ms_after_the_last_whole_spike():
    assert fd.REARM_MS == 500.0 and fd.SETTINGS["full"]["rearm"] == 500.0
    assert fd.SETTINGS["rearm130"]["rearm"] == 130.0 and fd.SETTINGS["rearm260"]["rearm"] == 260.0
    assert fd.SETTINGS["ko_rearm"]["rearm"] == 2.0 == fd.REARM_KNOCKOUT_MS

    def second_burst_spikes(gap_steps, rearm=500.0):
        # a first whole burst, then silence, then one window of input
        c, fire, zero = one_cell(rearm)
        st = drive(fresh(), 1.5, 14, fire, zero)          # 14 steps: the burst ends by itself
        st = drive(st, 0.0, gap_steps, fire, zero)
        return drive(st, 1.5, 12, fire, zero).spikes.item()

    sustained = 12 * 0.002 * 10 * math.log(1.5)            # no burst
    whole = 12 * 0.002 * 143
    # the last whole spike falls in the burst's steps 10 to 11; with 258 silent
    # steps more than 500 ms have passed
    assert second_burst_spikes(258) == pytest.approx(whole, rel=1e-3)
    assert second_burst_spikes(200) == pytest.approx(sustained, rel=1e-2)
    # the knockout bursts at every onset of firing
    assert second_burst_spikes(2, rearm=2.0) == pytest.approx(whole, rel=1e-3)


def test_the_clock_counts_steps_since_a_whole_spike_exactly():
    # a spike is the accumulated rate crossing an integer: 4 burst steps give
    # 1.144 spikes, so the whole spike falls in the 4th
    c, fire, zero = one_cell()
    st = drive(fresh(), 1.5, 3, fire, zero)
    assert st.acc.item() == pytest.approx(3 * 0.286, rel=1e-4) and st.since.item() > 1000
    st = drive(fresh(), 1.5, 4, fire, zero)
    assert st.since.item() == 0 and st.acc.item() == pytest.approx(4 * 0.286 - 1, rel=1e-3)
    # silence of one step short of 500 ms blocks a new burst; 500 ms allows it
    st0 = drive(fresh(), 1.5, 4, fire, zero)
    for gap, burst in ((249, False), (250, True)):
        # step `gap` after the whole spike, with the window over
        st = drive(st0, 0.0, gap - 1, fire, zero)
        st = drive(st, 1.5, 1, fire, zero)
        assert bool(st.left.item() > 0) == burst, gap


def test_adaptation_does_not_end_a_burst_but_loss_of_input_does():
    # with adaptation strong enough to silence the cell after one burst step,
    # the burst still runs its 12 steps while the input is above rheobase
    adapt = (84.93, fd.ADAPT_BETA_THORNY, 5.0)
    c, fire, zero = one_cell(adapt=adapt)
    st = drive(fresh(), 1.2, 12, fire, zero)
    assert st.spikes.item() == pytest.approx(12 * 0.286, rel=1e-3)
    # after the window the cell is silent: the sustained rate carries the w
    st2 = drive(st, 1.2, 20, fire, zero)
    assert st2.spikes.item() == 0.0
    # losing the input ends the spikes; the window's time is not paused and
    # firing resumes in what is left of it
    c, fire, zero = one_cell()
    st = drive(fresh(), 1.5, 3, fire, zero)
    st = drive(st, 0.0, 4, fire, zero)
    assert st.spikes.item() == 0.0 and st.left.item() == 12 - 7
    st = drive(st, 1.5, 5, fire, zero)
    assert st.spikes.item() == pytest.approx(5 * 0.286, rel=1e-3)
    st = drive(st, 1.5, 5, fire, zero)
    # the window is over: the sustained rate, and no new burst (a whole spike
    # was fired less than 500 ms ago)
    assert st.spikes.item() == pytest.approx(5 * 0.002 * 10 * math.log(1.5), rel=1e-2)


def test_a_burst_interrupted_before_a_whole_spike_leaves_the_clock_alone():
    c, fire, zero = one_cell()
    st = drive(fresh(), 1.5, 2, fire, zero)                # 0.57 of a spike
    st = drive(st, 0.0, 30, fire, zero)                    # the window runs out, no whole spike
    assert st.since.item() > 1000 and st.left.item() == 0
    st = drive(st, 1.5, 12, fire, zero)                    # a new burst may start
    assert st.spikes.item() == pytest.approx(12 * 0.286, rel=1e-3)


def test_inhibition_can_end_a_burst_and_the_k_winners_rule_holds_it_too():
    # a net input at or below rheobase gives no burst, whatever the window
    c, fire, zero = one_cell()
    st = drive(fresh(), 1.5, 2, fire, zero)
    st = drive(st, 0.9, 2, fire, zero)
    assert st.spikes.item() == 0.0
    # among k winners, a loser in its window fires nothing
    theta = torch.ones(3)
    cells = fd.Cells(theta, torch.zeros(3, dtype=torch.bool), rearm=500.0)
    kw = fd.Fire(cells=cells, k=1)
    assert kw.above(torch.tensor([[2.0, 3.0, 1.5]])).tolist() == [[False, True, False]]
    assert fd.Fire(0.0, cells).above(torch.tensor([[2.0, 1.0, 0.5]])).tolist() == \
        [[True, False, False]]


def test_thorny_cells_and_the_knockout_keep_the_earlier_burst():
    s = fd.SETTINGS
    th = torch.tensor([3.3, 1.32])
    thorny = torch.tensor([True, False])
    full = fd.make_cells(s["full"], th, thorny, phase="recall")
    assert full.rule_d.tolist() == [False, True] and full.has_rule_d
    assert full.rearm_steps == fd.steps_of(500.0)
    ko = fd.make_cells(s["ko_rearm"], th, thorny, phase="recall")
    assert not ko.rule_d.any() and not ko.has_rule_d
    one = fd.make_cells(s["ko_celltypes"], th, thorny, phase="study")
    assert not one.has_rule_d                             # no athorny cell
    # the earlier rule: burst steps counted by age, at every onset, and a
    # cell's own burst ends when its rate does
    rate = torch.tensor([[5.0, 5.0]])
    assert torch.equal(ko.firing(rate, torch.tensor([[0, 11]])),
                       ko.firing(rate, torch.tensor([[0, 11]]), None))


def test_the_earlier_rule_has_no_burst_state_and_rule_d_carries_its_own():
    c, fire, zero = one_cell(rearm=2.0)
    st = drive(fresh(), 1.5, 20, fire, zero)
    st = drive(st, 0.0, 1, fire, zero)
    st = drive(st, 1.5, 12, fire, zero)
    assert st.spikes.item() == pytest.approx(12 * 0.286, rel=1e-3)
    c, fire, zero = one_cell()
    st = drive(fresh(), 1.5, 5, fire, zero)
    assert st.left.item() == 12 - 5 and not st.fresh
    assert fd.State(torch.zeros(1, 2)).fresh


def test_cells_firing_at_the_start_of_recall_are_at_an_onset():
    # a fresh state whose cell is already firing bursts from the first step, as
    # since change 12
    c, fire, zero = one_cell()
    e = torch.tensor([[1.5]])
    st, _, _, _ = fd.step_dynamics(fd.State(e.clone(), exc=e.clone()), e, zero, fire, 20,
                                   count_from=0)
    assert st.spikes.item() == pytest.approx(11 * 0.286 + 9 * 0.002 * 10 * math.log(1.5), rel=1e-2)


def test_re_arm_intervals_above_one_event_give_one_study():
    # within one event of 56 ms no time is long enough for a second burst, so
    # 130, 260 and 500 ms store the same patterns
    s, run, S, idx, codes = small_study_inputs(f=1.0)
    ref = run()[0]
    assert ref.sum() > 0
    for ms in (130.0, 260.0):
        s2, run2, _, _, _ = small_study_inputs(f=1.0, rearm=ms)
        assert torch.equal(run2()[0], ref)


def test_inh086_takes_its_recall_gain_from_the_study_gain():
    gains = {"ca3": {n: {"gain": 0.5 + i / 100} for i, n in enumerate(fd.study_names())},
             "ca3_recall": {n: {"gain": 1.0} for n in fd.recall_names()}}
    g = gains["ca3"]["full"]["gain"]
    assert fd.recall_gain("inh0.86", gains) == pytest.approx(g / 0.86)
    assert fd.recall_gain("full", gains) == 1.0
    # needs no calibration: not among the recall circuits, nor the studies
    assert "inh0.86" not in fd.recall_names() and "inh0.86" not in fd.study_names()
    assert fd.SETTINGS["inh0.86"]["recall_ratio"] == 0.86


def test_the_overlap_ratio_is_shared_cells_over_equal_propensity():
    n = 500
    g = torch.Generator().manual_seed(3)
    P = fd.ca3space.random_patterns(20, n, 25, g) > 0
    # random patterns of one size: near 1
    assert 0.6 < fd.overlap_ratio(P) < 1.4
    # identical patterns: k / (k^2 / n) = n / k
    same = P[:1].repeat(4, 1)
    assert fd.overlap_ratio(same) == pytest.approx(n / 25, rel=1e-5)
    # written out over pairs, with unequal sizes
    Q = torch.zeros(3, 10, dtype=torch.bool)
    Q[0, :4], Q[1, 2:8], Q[2, 5:6] = True, True, True
    shared, expected = [], []
    for a in range(3):
        for b in range(a + 1, 3):
            shared.append(int((Q[a] & Q[b]).sum()))
            expected.append(int(Q[a].sum()) * int(Q[b].sum()) / 10)
    assert fd.overlap_ratio(Q) == pytest.approx(sum(shared) / sum(expected))
    assert math.isnan(fd.overlap_ratio(Q[:1]))


def test_the_top_6_percent_share_counts_memberships():
    P = torch.zeros(10, 100, dtype=torch.bool)
    P[:, :6] = True                                       # 60 of 60 memberships in 6 cells
    assert fd.top_share(P) == pytest.approx(1.0)
    P = torch.zeros(10, 100, dtype=torch.bool)
    P[0, :100] = True                                     # each cell once
    assert fd.top_share(P) == pytest.approx(0.06)


def test_the_study_log_reports_overlap_and_potentiation():
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    log = fd.Study(shared, "full", cfg, gains).log()
    assert {"overlap_ratio", "overlap_ratio_first", "overlap_ratio_last", "top6_share",
            "stored_cells_sd", "potentiated_recurrent_share",
            "potentiated_perforant_share"} <= set(log)
    assert 0 <= log["potentiated_recurrent_share"] <= 1
    one = fd.Study(shared, "ko_graded", cfg, gains).log()
    assert one["potentiated_recurrent_share"] >= log["potentiated_recurrent_share"]


# ------------------------------------------------------------ twelfth amendment: the perforant rate

def test_the_perforant_fraction_defaults_to_the_event_fraction():
    s = fd.SETTINGS
    for c in s:
        if c not in ("pp0", "pp_f1"):
            assert s[c]["pp_f"] is None
            assert fd.perforant_fraction(s[c]) == s[c]["event_f"]
    assert s["pp0"]["pp_f"] == 0.0 and fd.perforant_fraction(s["pp0"]) == 0.0
    assert s["pp_f1"]["pp_f"] == 1.0 and fd.perforant_fraction(s["pp_f1"]) == 1.0
    # the recurrent rate is full's in both
    for c in ("pp0", "pp_f1"):
        assert s[c]["event_f"] == s["full"]["event_f"]
        assert s[c]["rec_ltp"] == 1.78 and s[c]["pp_ltp"] == pytest.approx(1.567)
    # each has a study and a recall circuit of its own
    for c in ("pp0", "pp_f1"):
        assert fd.gain_name(c) == c and fd.recall_name(c) == c


def test_an_equal_perforant_fraction_changes_nothing():
    # the switch written explicitly equals the default, study and set alike
    s, run, S, idx, codes = small_study_inputs()
    stored = run()[0]
    explicit = dict(s, pp_f=s["event_f"])
    _, run2, _, _, _ = small_study_inputs()
    a = fd.potentiated_set(stored[0] > 0, codes > 0, S > 0, idx, s, 3)
    b = fd.potentiated_set(stored[0] > 0, codes > 0, S > 0, idx, explicit, 3)
    for k in ("rec", "pp", "rec_set", "pp_set"):
        assert torch.equal(a[k], b[k])


def run_small(pp_f, seeds=(3,), keep=False):
    g = torch.Generator().manual_seed(11)
    n, ec, d = 120, 300, 12
    s = dict(fd.SETTINGS["full"], athorny=0.25, pp_f=pp_f)
    thorny = fd.thorny_cells(n, 0.25, seed=3)
    counts = torch.poisson(torch.full((d, n), 3.0), generator=g) * thorny.float()
    ffi = fd.feedforward_inhibition(counts, 0.5, s["spread"], thorny)
    codes = (torch.rand(d, ec, generator=g) < 0.08).float()
    codes[6:] = codes[:6]
    C = rc.wire_perforant(n, ec, 5)
    theta = fd.cell_thresholds(3.3, thorny, 0.4, s["theta_spread"], 3)
    S = fd.recurrent_scale(n, thorny, s["rates"], seed=3)
    idx = fd.perforant_inputs_of(C).long()
    cells = fd.make_cells(s, theta[None], thorny[None])
    out = fd.study_sequence(counts[None] * s["mossy"] * 0.65, ffi[None], (codes > 0)[None],
                            idx[None], thorny[None], fd.make_fire(s, 0.05, 6, cells), s,
                            (S > 0)[None], mossy_single=counts[None] * s["mossy"] * 0.35,
                            seeds=list(seeds), keep=keep)
    return s, out, S, idx, codes


def test_pp0_switches_no_perforant_synapse_at_study_or_in_the_set():
    s, out, S, idx, codes = run_small(0.0, keep=True)
    stored = out[0][0] > 0
    assert stored.any()
    # study: no perforant synapse switched, recurrent ones did
    assert out[4]["pp"].sum() == 0 and out[4]["rec"].sum() > 0
    got = fd.potentiated_set(stored, codes > 0, S > 0, idx, s, 3)
    assert not got["pp_set"].any() and got["pp"].sum() == 0
    assert torch.equal(got["rec_set"], out[4]["rec"][0])
    # the recurrent draws are the ones full makes
    full = fd.potentiated_set(stored, codes > 0, S > 0, idx, dict(s, pp_f=None), 3)
    assert torch.equal(got["rec"], full["rec"]) and full["pp_set"].any()


def test_pp_f1_switches_every_eligible_perforant_synapse_and_no_extra_recurrent_one():
    s, out, S, idx, codes = run_small(1.0, keep=True)
    stored = out[0][0] > 0
    got = fd.potentiated_set(stored, codes > 0, S > 0, idx, s, 3)
    eligible = torch.zeros_like(got["pp_set"])
    for i in range(stored.shape[0]):
        on = stored[i].nonzero().flatten()
        eligible[on] |= (codes[i] > 0)[idx[on]]
    assert torch.equal(got["pp_set"], eligible) and torch.equal(out[4]["pp"][0] > 0, eligible)
    full = fd.potentiated_set(stored, codes > 0, S > 0, idx, dict(s, pp_f=None), 3)
    assert torch.equal(got["rec_set"], full["rec_set"])
    assert got["pp_set"].sum() > full["pp_set"].sum()


def test_each_perforant_end_is_a_study_of_its_own_and_needs_no_seeds_for_pp():
    # a study with f = 1 on both populations needs no seeds; with pp0 the
    # recurrent draws still do
    s = dict(fd.SETTINGS["full"], event_f=1.0, pp_f=0.0)
    assert fd.needs_seeds(s) is False
    assert fd.needs_seeds(dict(fd.SETTINGS["pp0"])) is True
    assert fd.needs_seeds(dict(fd.SETTINGS["pp_f1"])) is True
    with pytest.raises(ValueError, match="seeds"):
        run_small_without_seeds()


def run_small_without_seeds():
    g = torch.Generator().manual_seed(11)
    n, ec, d = 40, 60, 2
    s = dict(fd.SETTINGS["pp0"], athorny=0.25)
    thorny = fd.thorny_cells(n, 0.25, seed=3)
    counts = torch.poisson(torch.full((d, n), 3.0), generator=g)
    C = rc.wire_perforant(n, ec, 5)
    theta = fd.cell_thresholds(3.3, thorny, 0.4, s["theta_spread"], 3)
    S = fd.recurrent_scale(n, thorny, s["rates"], seed=3)
    cells = fd.make_cells(s, theta[None], thorny[None])
    return fd.study_sequence(counts[None], None, torch.rand(1, d, ec, generator=g) < 0.1,
                             fd.perforant_inputs_of(C).long()[None], thorny[None],
                             fd.make_fire(s, 0.05, 6, cells), s, (S > 0)[None])


def test_recall_under_pp0_reads_no_potentiated_perforant_synapse_and_stays_finite():
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    shared = fd.Shared(study_codes, test, 3, cfg, torch.zeros(600))
    for name in ("pp0", "pp_f1", "full"):
        st = fd.Study(shared, name, cfg, gains)
        mem = fd.Memory(study_codes, st.stored, shared.C, 3, torch.zeros(600), cfg, shared, st.k,
                        scale=st.S, potentiated=st.potentiated)
        s = fd.SETTINGS[name]
        # recall reads only what the study left
        base = fd.PP_BASE * fd.perforant_counts(shared.C, test)
        got = fd.perforant_input(mem.pp, test, s["naive"], s["pp_ltp"])
        if name == "pp0":
            assert mem.pp.W.sum() == 0
            assert torch.allclose(got, base)
        else:
            assert mem.pp.W.sum() > 0 and not torch.allclose(got, base)
        sig, log = fd.recall_arms(mem, test, name, st, shared, ["intact", "no_recurrent"],
                                  lst["paired"])
        for r in sig:
            for arm in sig[r]:
                assert torch.isfinite(sig[r][arm]).all()
        for v in log["intact"].values():
            assert all(x == x for x in v)
        # the log's shares are numbers, not a division by zero
        sl = st.log()
        assert sl["potentiated_perforant_share"] == (0.0 if name == "pp0" else pytest.approx(
            sl["potentiated_perforant_share"]))
        assert sl["overlap_ratio"] == sl["overlap_ratio"]


def test_conditions_that_differ_only_in_the_perforant_rate_get_their_own_no_dg_memory(
        monkeypatch):
    codes, lst, close, study_codes = small_list()
    cfg = rc.scaled_model(8000)
    gains = small_gains(cfg, study_codes, 3)
    seen = []
    real = fd.Memory

    def spy(*a, **k):
        seen.append(None if k.get("potentiated") is None else float(k["potentiated"]["pp"].sum()))
        return real(*a, **k)

    monkeypatch.setattr(fd, "Memory", spy)
    out = fd.run_list(codes, lst, 3, torch.zeros(600), ["no_dg"], cfg, gains,
                      conditions=("full", "pp0", "pp_f1"))
    assert len(seen) == 3 and seen.count(0.0) == 1 and len(set(seen)) == 3
    for c in ("full", "pp0", "pp_f1"):
        assert all(x == x for x in out["conditions"][c]["signal"]["r1"]["no_dg"])


def test_the_probe_list_of_full_is_not_affected_by_the_new_setting():
    # every existing condition's study key and circuit are the ones it had:
    # the setting is None there
    keys = {c: fd.study_key(c) for c in fd.SETTINGS if c not in ("pp0", "pp_f1")}
    assert fd.study_key("ko_ec_ca1") == keys["full"] and fd.study_key("inh0.86") == keys["full"]
    assert fd.study_key("pp0") not in keys.values() and fd.study_key("pp_f1") not in keys.values()
    assert fd.recall_name("ko_ach") == "full"
    assert len(fd.study_names()) == len(fd.SETTINGS) - 6
