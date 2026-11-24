"""E10: the hippocampal model's foundations rebuilt from measured physiology.

E9's model with seven fixes, each for a reason in the biology
(docs/e10_protocol.md). The full model has every fix on and is the main
condition; each knockout removes one fix from it, so each fix's effect is
measured in the most complete model.

1. No record of recently active granule cells. DG's response to a drawing,
   at study and at test, comes from its fixed input weights and its
   inhibition alone. AHA's record has no measured counterpart.
2. Feedback inhibition in DG and CA3 in place of a fixed number of active
   cells: a cell fires when its excitation minus the inhibition the active
   cells recruit in the same round reaches its threshold (de Almeida,
   Idiart and Lisman 2009). DG's inhibition levels off at 4% of granule
   cells active (Braganza and colleagues 2020); CA3's grows with activity.
   Gains are set once on background study drawings to 2% activity. CA3
   threshold 3.3 units in vivo, 7.3 in slices (Guzman and colleagues 2016).
3. Mossy input at its in-vivo strength with its feedforward inhibition
   (Zucca and colleagues 2017), at the rate granule cells fire in their
   firing field (6.44 Hz; GoodSmith and colleagues 2017): 2.29 units of
   excitation per active input and, one round later, 5.44 units of
   inhibition per active input a thorny cell receives on average; the
   excitation facilitates over a burst (x 2.57 and x 3.12 on the second
   and third spike; Vyleta, Borges-Merjane and Jonas 2016).
4. "Similar" answers judged through the CA1 comparator (R1).
5. Direct entorhinal input to CA1 at recall: a CA1 cell with coincident
   CA3 and EC3 input has its CA3 drive multiplied by 1.30 (Bittner and
   colleagues 2015).
6. Unpotentiated synapses at their measured strength: 1 unit per recurrent
   and 0.61 per perforant synapse, potentiated x 1.78 and x 1.567.
7. Two CA3 pyramidal cell types: 24% athorny cells with no mossy input and
   no mossy feedforward inhibition (Zheng and colleagues 2026), recurrent
   pairs weighted by their measured connection rates (Sammons and
   colleagues 2024), and an athorny threshold x 0.40 from recorded
   rheobase (Linaro, Levy and Hunt 2022, S1 Table).

At study each drawing's CA3 pattern forms in study order, as at recall,
on the synapses earlier drawings potentiated, with the mossy feedforward
inhibition after its delay.

Dynamics (fourth amendment): time steps of 2 ms (the delay of feedback
inhibition); excitatory and inhibitory synaptic currents with their
measured decays; leaky membranes with the measured time constant of CA3
pyramidal cells in vivo; graded firing on the measured f-I curve, with an
onset burst in athorny cells; thresholds that vary from cell to cell with
the measured spread. Study and recall each last a theta half-cycle.

Fifth amendment: a cell joins a pattern if its rate (with its burst)
integrated over the half-cycle gives at least one spike; recurrent pairs
are wired at random, each type pair connected with probability e / (e + 1)
at weight e + 1 (e its expected input per active presynaptic cell), which
keeps the mean and gives the binomial spread of a sparse network;
granule cells burst in 65% of events and fire singly in the rest, and only
the bursting cells' mossy input facilitates; athorny cells receive 1.83
times a thorny cell's feedback inhibition (Zheng and colleagues 2026,
Figure 6a).

Eighth amendment: at study, the cholinergic encoding state (Prince and
colleagues 2021, 5 uM carbachol): recurrent synapses x 0.424, mossy
excitation x 0.756, perforant synapses x 0.645 (Kremin and Hasselmo 2007),
mossy feedforward inhibition unchanged; athorny burst x 0.5 and a thorny
onset burst at 99.75 Hz (revision; Hunt and colleagues 2018); recall as
before.

Conditions:
    e9_ec, e9_dg1.9   E9's runner, unchanged (reproduction)
    full              every fix on (the main condition)
    ko_record         DG record restored (fix 1 removed)
    ko_inhibition     E9's k-winners rule in DG and CA3 (fix 2 removed)
    ko_mossy          mossy input at slice strength, 17.1 units, without
                      feedforward inhibition or facilitation (fix 3 removed)
    ko_ec_ca1         no direct EC input to CA1 (fix 5 removed)
    ko_naive          synapses silent before learning (fix 6 removed)
    ko_celltypes      one CA3 cell type (fix 7 removed)
    mossy0.86, mossy1.59, mossy3.02
                      the 1 Hz, 3 Hz and 10 Hz mossy pairs
    target5, target14 CA3 targets of 5% and 14%
    theta7.3          the slice threshold
    athorny12, athorny34
                      12% and 34% athorny cells
    ltp_low, ltp_high the lowest and highest measured potentiation
    rates_watson      connection rates by depth (Watson, Vargas-Barroso and
                      Jonas 2025)
    athorny_theta1, athorny_theta0.60, athorny_theta0.345
                      other athorny thresholds (equal; deep against
                      superficial rheobase; rheobase in models)
    facil_high        mossy facilitation up to 501% (in vivo, 20 Hz train)
    spread_watson, spread0
                      the other measured threshold spread, and none
    noburst           athorny cells without their onset burst
    ko_ach            no cholinergic encoding state at study (eighth amendment)
    ach_rec0.524, ach_rec0.52, ach_rec0.94, ach_mossy1, ach_ffi0.293, ach_pp1,
    ach_pp1.12, ach_fbi0.86
                      other measured cholinergic factors at study
    ach_burst0, ach_burst1
                      no athorny onset burst at study, or the burst unchanged
    ach_recall        the encoding state at study and at recall
    apool_half, apool_double
                      half and twice the feedback inhibition onto athorny cells
    localffi          feedforward inhibition to contacted cells only (check)

Self-sustained activity (H2): after the recall window the item's inputs
are withdrawn; the cells that fire at least one spike in the theta
half-cycle after the feedforward inhibition has ended, as a share of the
activity target, are logged.

Nothing reads a list of stored patterns to answer. Overlaps with stored
patterns (H1) are logged as checks.

Commands:
    python -m trisynapsnet.eval.foundations gains [--names ...] [--merge ...]
    python -m trisynapsnet.eval.foundations probe
    python -m trisynapsnet.eval.foundations run --split background
    python -m trisynapsnet.eval.foundations run --split evaluation --first-seed 300

Results go to results/e10_<split>_n<load>_d<per_char>_<condition>.json;
scripts/make_e10_table.py scores them.
"""

import argparse
import json
import math
import platform
import time
import warnings
from pathlib import Path

import torch
import torch.nn.functional as F

from trisynapsnet.data import omniglot
from trisynapsnet.eval import behaviour as bh
from trisynapsnet.eval import ca1space, ca3space
from trisynapsnet.eval import dgrecall as dr
from trisynapsnet.eval import recognition as rc
from trisynapsnet.eval import starting as st
from trisynapsnet.model import modules

RESULTS = rc.RESULTS
GAINS = RESULTS / "e10_gains.json"
READOUTS = st.READOUTS

# ---------------------------------------------------------------- measured values

RECURRENT_EPSP_MV = 0.56     # Guzman and colleagues 2016, CA3 recurrent unitary EPSP (rat)
# Zucca and colleagues 2017, Results: light activation of one or a few
# granule cells in anaesthetised mice; EPSP then IPSP in CA3 pyramidal
# cells, by stimulation frequency (Hz).
ZUCCA_EPSP_MV = {0.05: 0.18, 1: 0.48, 3: 0.89, 10: 1.69}
ZUCCA_IPSP_MV = {0.05: -2.98, 1: -3.32, 3: -3.87, 10: -2.19}
# Third amendment, correction 1: the rate at which granule cells active in
# an event fire. Identified granule cells in rats running in an
# environment: average peak rate in their single firing field 6.44 Hz
# (GoodSmith and colleagues 2017, juxtacellular, 8 cells). The mossy pair
# at that rate is interpolated between Zucca's 3 Hz and 10 Hz pairs; the
# two measured pairs are its range.
GRANULE_FIELD_HZ = 6.44
THETA_IN_VIVO = 3.3          # Guzman and colleagues 2016: inputs to fire a CA3 cell in vivo
THETA_SLICE = 7.3            # same paper, slices at 50 Hz
DG_THETA = 0.0               # no DG threshold is measured in input units
DG_TARGET = 0.02             # Ramirez-Amaya and colleagues 2013: ~2% of granule cells
# Braganza and colleagues 2020, Figure 2H and Results: net feedback
# inhibition in DG rises with the share of active granule cells and levels
# off at about 4% active (half-maximal at 1.99% for local inhibition).
DG_SATURATION = 0.04
CA3_TARGET = 0.02            # the stored-pattern size E8b to E9 use
CA1_LOSS = 0.57              # Case BR, ~57% CA1 volume loss (Mitchnick 2023)
N_ROUNDS = 70                # E8c's limit on rounds of attractor dynamics
# Fix 5. Bittner and colleagues 2015 (awake mice): plateau potentials, which
# need coincident CA3 and EC3 input, raise a CA1 cell's in-field peak firing
# rate by about 30%. EC3 input alone does not fire CA1 pyramidal cells
# (Takahashi and Magee 2009: 0.1 action potentials against 2.2 for CA3 input).
PLATEAU_GAIN = 1.30
# Fix 7. Zheng and colleagues 2026 (mouse CA3, electron microscopy): 24% of
# 636 pyramidal cells receive no or minimal mossy input (sparsely thorny);
# range 12% (St18+ cells, dorsal CA3; Watson and colleagues 2026, preprint)
# to 34% (119 of 348 recorded cells; Sammons and colleagues 2024).
ATHORNY_SHARE = 0.24
ATHORNY_RANGE = (0.12, 0.34)
# Fix 7, third amendment: recurrent connection probability by type pair,
# presynaptic type first (A athorny or deep, T thorny or superficial).
# Sammons and colleagues 2024 (mouse slices, multipatch): A->A 15%, T->A
# 11%, T->T 8%, A->T 4%. Watson, Vargas-Barroso and Jonas 2025 (mouse
# slices, cells sorted by depth, preprint): deep->deep 9 of 400,
# superficial->deep 17 of 561, superficial->superficial 58 of 1,592,
# deep->superficial 1 of 561; run as a range. The dense stand-in represents
# a connection probability as expected input: every pair carries the weight
# scale rate / rate(T->T), so a thorny-thorny pair keeps one unit, and
# connection strength is equal across types (as measured).
SAMMONS_RATES = (0.15, 0.11, 0.08, 0.04)          # AA, TA, TT, AT
WATSON_RATES = (9 / 400, 17 / 561, 58 / 1592, 1 / 561)
# Third amendment, change 2: the athorny threshold from recordings.
# Linaro, Levy and Hunt 2022, S1 Table (mouse slices, 32 C): rheobase,
# median, 100 pA in athorny against 250 pA in thorny cells. A synaptic
# input is a current, so the coincident inputs an athorny cell needs to
# fire scale by the same ratio. Range: equal thresholds; deep against
# superficial cells, 77.2 against 127.7 pA (Watson, Vargas-Barroso and
# Jonas 2025, Figure 4H, room temperature); 69 against 200 pA in the
# models of Linaro, Levy and Hunt 2022 (the second amendment's value).
ATHORNY_THETA = 100 / 250
ATHORNY_THETA_RANGE = {"athorny_theta1": 1.0, "athorny_theta0.60": 77.2 / 127.7,
                       "athorny_theta0.345": 69 / 200}
# Third amendment, change 3: mossy facilitation over the rounds of an
# event, as the factor on the first spike's excitation in round 1, 2, 3
# and after. In awake rats 65% of granule cells' firing events are bursts,
# of 3.3 action potentials on average, and 35% single spikes (Pernia-Andrade
# and Jonas 2014; since the fifth amendment only bursting cells facilitate);
# single mossy boutons stimulated at 50 Hz give EPSC2 / EPSC1 2.57 and
# EPSC3 / EPSC1 3.12 (Vyleta, Borges-Merjane and Jonas 2016, rat slices at
# 31 to 34 C); later rounds keep the third spike's value. The feedforward
# IPSP does not change with frequency in vivo (Zucca and colleagues 2017;
# on average no change over 20 Hz trains in young adult mice, Torborg and
# colleagues 2010), so the inhibition is not facilitated. Upper bound, run:
# the in-vivo field EPSP after ten pulses at 20 Hz, 501% of the first
# (Zucca and colleagues 2017), from the third round on.
FACILITATION = (1.0, 2.57, 3.12)
FACILITATION_HIGH = (1.0, 2.57, 5.01)

# Fourth amendment: time-stepped dynamics with graded firing. Values and
# sources in docs/e10_protocol.md, "Fourth amendment before any scored run".
DT_MS = 2.0                  # one step: the delay of feedback inhibition, 2.0 +- 0.6 ms
                             # (Bazelot and colleagues 2010)
FFI_DELAY_MS = 2.2           # EPSC to feedforward IPSC (Torborg and colleagues 2010)
EPSC_DECAY_MS = 8.7          # unitary CA3-CA3 EPSC decay at 34 C (Guzman and colleagues
                             # 2016, Table S1); every excitatory current decays so
IPSC_DECAY_MS = 6.9          # inhibitory current: field IPSP decay, which follows the
                             # transmembrane current (Bazelot and colleagues 2010)
TAU_MS = (50.0, 50.0)        # CA3 membrane time constant in vivo (Kowalski and colleagues
                             # 2016), thorny and athorny (no value by type found)
# A theta half-cycle: theta at 8.56 + 2.14 Hz per m/s of running (Wells and
# colleagues 2013), 8.93 Hz at 17.5 cm/s, the middle of their speeds.
THETA_HALF_CYCLE_MS = 56.0
STUDY_WINDOW_MS = THETA_HALF_CYCLE_MS
RECALL_WINDOW_MS = THETA_HALF_CYCLE_MS
# Feedforward inhibition after the granule cells stop: 98.2 ms at 1 Hz and
# 65.4 ms at 10 Hz (Zucca and colleagues 2017), at 6.44 Hz by interpolation.
FFI_DURATION_MS = 98.2 + (65.4 - 98.2) * (6.44 - 1) / (10 - 1)
WITHDRAWAL_WINDOW_MS = FFI_DURATION_MS + THETA_HALF_CYCLE_MS
GRANULE_BURST_ISI_MS = 4.06  # granule cells in vivo (Kowalski and colleagues 2016)
# f-I curve of CA3 pyramidal cells in vivo (Kowalski and colleagues 2016):
# a semi-logarithmic fit with gain factor 10 Hz, threshold 18 pA and 26.2 Hz
# at +200 pA (10 x ln(200 / 18) = 24.1 Hz).
FI_GAIN_HZ = 10.0
FI_MAX_HZ = (59.2, 200.0)    # highest initial frequency recorded by type (Linaro,
                             # Levy and Hunt 2022, S1 Table)
BURST_HZ = (0.0, 143.0)      # initial frequency, athorny median (same table)
BURST_MS = 3.18 * 7.8        # a CA3 burst in vivo: 4.18 spikes at 7.8 ms (Kowalski 2016)
OUTPUT_WINDOW_MS = 54.4      # unitary CA3-CA3 EPSP decay at 34 C (Guzman and colleagues
                             # 2016, Table S1)
RATE_TOL_HZ = 1.0
# Output changes smaller than a 1 Hz change in rate (the tolerance of the
# fixed-point check) wait to be passed on to other cells.
OUT_TOL = RATE_TOL_HZ * OUTPUT_WINDOW_MS / 1000.0
# Fourth amendment, change 11: each cell's rheobase factor, log-normal with
# median 1. Main: the interquartile ranges of Linaro, Levy and Hunt 2022
# (S1 Table), thorny 150 to 400 pA, athorny 50 to 150 pA, log-sd = ln(Q3 /
# Q1) / 1.349. Range: Watson, Vargas-Barroso and Jonas 2025 (Figure 4H),
# sd = SEM x sqrt(n), log-sd = sqrt(ln(1 + CV^2)).
THETA_SPREAD = (math.log(400 / 150) / 1.349, math.log(150 / 50) / 1.349)
THETA_SPREAD_WATSON = (math.sqrt(math.log(1 + (4.1 * math.sqrt(354) / 127.7) ** 2)),
                       math.sqrt(math.log(1 + (2.6 * math.sqrt(171) / 77.2) ** 2)))
# Fix 6, unpotentiated synapses at their measured strength, in units of
# one unpotentiated recurrent synapse (0.56 mV; Guzman and colleagues 2016,
# recorded in naive slices). A perforant synapse: 0.34 mV (Baker and
# colleagues 2011, a model of naive unitary responses in adult rat slices).
REC_BASE = RECURRENT_EPSP_MV / RECURRENT_EPSP_MV
PP_BASE = dr.PERFORANT_UNITS
# Potentiated over unpotentiated. CA3-CA3: compound EPSPs to 178.0% after
# pre-post pairing (Mishra, Kim, Guzman and Jonas 2016, rat acute slices);
# range: unitary EPSPs to 155% after single-spike pairing and to 319% after
# burst pairing (Debanne, Gahwiler and Thompson 1998, slice cultures).
REC_LTP = 1.78
REC_LTP_RANGE = (1.55, 3.19)
# Perforant path to CA3: fEPSP +56.7% after associative MF + PP stimulation
# (McMahon and Barrionuevo 2002, rat slices); +32.1% after RC + PP (same).
PP_LTP = 1.567
PP_LTP_RANGE = (1.321, 1.567)

# Fifth amendment. Values and sources in docs/e10_protocol.md, "Fifth
# amendment before any scored run".
# Change 14: a cell belongs to a stored pattern, to the final state at
# recall and to the sustained activity after withdrawal if its firing rate
# (with its burst) integrated over the window gives at least one spike.
SPIKES_TO_JOIN = 1.0
# Change 16: in awake rats 65% of the firing events of granule cells that
# fired were bursts and 35% single spikes (Pernia-Andrade and Jonas 2014).
# Each active granule cell bursts or fires singly in each event, at random
# from the list's seed; only bursting cells' mossy input facilitates.
GRANULE_BURST_SHARE = 0.65
# Change 17: perisomatic inhibitory synapses onto thorny and onto sparsely
# thorny cells from the 37 perisomatic axons with 200 or more output
# synapses onto typed pyramidal cells, read off Zheng and colleagues 2026,
# Figure 6a. Per cell, with 24% of cells sparsely thorny (same paper):
# (7,862 / 0.24) / (13,616 / 0.76) = 1.83 times a thorny cell's. Half and
# twice, run.
ZHENG_PERISOMATIC_SYNAPSES = (13616, 7862)       # onto thorny, onto sparsely thorny
ATHORNY_INHIBITION = ((ZHENG_PERISOMATIC_SYNAPSES[1] / ATHORNY_SHARE)
                      / (ZHENG_PERISOMATIC_SYNAPSES[0] / (1 - ATHORNY_SHARE)))
ATHORNY_INHIBITION_RANGE = {"apool_half": ATHORNY_INHIBITION / 2,
                            "apool_double": ATHORNY_INHIBITION * 2}

# Eighth amendment, change 18: the cholinergic encoding state at study, as
# factors on (recurrent synapses, mossy excitation, perforant synapses,
# mossy feedforward inhibition). Prince and colleagues 2021 (5 uM carbachol,
# matched to light-released acetylcholine; mouse slices, 33 to 35 C):
# recurrent EPSC to 42.4% of baseline, mossy EPSC to 75.6% (paired-pulse
# ratio unchanged), first feedforward IPSC unchanged. Perforant field EPSP in
# CA3 stratum lacunosum-moleculare suppressed by 35.5% at 5 uM (Kremin and
# Hasselmo 2007). Ranges: recurrent x 0.524 (Kremin and Hasselmo 2007) and
# x 0.52 (Vogt and Regehr 2001); mossy and perforant unchanged; feedforward
# inhibition x 0.293 (Prince and colleagues 2021, fourth IPSC of a train).
# Revision of change 18: firing by cell type (Hunt and colleagues 2018,
# figures, values read off plots): athorny bursting at about 0.4 to 0.6 of
# baseline, so the athorny burst frequency x 0.5 (ranges x 0 and x 1);
# thorny initial frequency about 10 to about 175 Hz with light-released
# acetylcholine, 17.5-fold, applied to the recorded thorny median 5.7 Hz
# (Linaro, Levy and Hunt 2022) as an onset burst; rheobase unchanged.
# Ranges from light-released acetylcholine in CA3 (Humphries 2023):
# recurrent EPSC 6.27% smaller, perforant EPSC 12.19% larger, perisomatic
# IPSC 13.98% smaller (feedback inhibition).
THORNY_ACH_BURST_HZ = 5.7 * 175 / 10


def adex_rheobase(gL, a, vt, vrest, dT):
    """Rheobase (pA) of an adaptive exponential integrate-and-fire cell: the
    constant current at which its two fixed points merge, (gL + a)(vt - vrest
    - dT + dT ln((gL + a) / gL)); nS and mV."""
    return (gL + a) * (vt - vrest - dT + dT * math.log((gL + a) / gL))


# Tenth amendment, change 20: spike-frequency adaptation. AdEx fit to mouse
# CA3 pyramidal cells (Ecker and colleagues 2022, Table 2): tau_w 84.93 ms,
# b 206.84 pA, a -0.27 nS, gL 4.31 nS, threshold -24.42 mV, rest -75.19 mV,
# Delta_T 4.23 mV. w is kept in units of the cell's rheobase, so a spike adds
# b / rheobase. Athorny cells: scaled by the AHP medians, -1.2 against -6.2
# mV (Linaro, Levy and Hunt 2022, S1 Table). Range: tau_w 50 ms (CA1 medium
# AHP, Storm 1989); athorny x 85 / 150 (Sammons and colleagues 2025, model).
ADAPT_TAU_MS = 84.93
ADAPT_BETA_THORNY = 206.84 / adex_rheobase(4.31, -0.27, -24.42, -75.19, 4.23)
ADAPT_BETA_ATHORNY = ADAPT_BETA_THORNY * 1.2 / 6.2
ADAPT = (ADAPT_TAU_MS, ADAPT_BETA_THORNY, ADAPT_BETA_ATHORNY)
# Revision of change 20: the steps the in-vivo f-I curve was built from, 1 s
# pulses in 20 pA steps above the 18 pA current threshold (Kowalski and
# colleagues 2016), as multiples of rheobase.
FI_THRESHOLD_PA = 18.0
FI_FIT_MULTIPLES = tuple(i / FI_THRESHOLD_PA for i in range(20, 201, 20))
# Potentiation per event (eleventh amendment, change 21): a synapse switches
# to its full potentiated strength with probability min(1, eta n / full gain),
# eta percent per postsynaptic spike (Kobayashi and Poo 2004; 0.82 and 2.13 at
# its ends), n spikes per 2 s picture (Ison and colleagues 2011), full gain
# 78% (the recurrent full size 1.78)
POT_ETA, POT_SPIKES, POT_FULL = 1.02, 6, 78.0
# Expression of potentiation in CA1 (Gustafsson and colleagues 1989, abstract;
# 30 C), used by express_ca1: none until 3 s, linear to full at 22.5 s;
# drawings are 2.5 s apart
EXPRESS_ONSET_S, EXPRESS_FULL_S, DRAWING_SPACING_S = 3.0, 22.5, 2.5
# Time an athorny cell needs since its last whole spike before it can burst
# again (change 23, revised): no burst repeated within 500 ms in the traces
# read (Linaro, Levy and Hunt 2022; Hunt and colleagues 2018). The knockout is
# the earlier rule (a burst at every onset of firing).
REARM_MS, REARM_KNOCKOUT_MS = 500.0, 2.0


def event_fraction(n, eta=POT_ETA):
    """Probability that one event potentiates a synapse: eta percent per
    postsynaptic spike x n spikes over the full 78% gain, at most 1."""
    return min(1.0, eta * n / POT_FULL)


def perforant_fraction(s):
    """The probability that one event potentiates a perforant synapse under
    setting s: the recurrent event fraction, or its own where set (change 25;
    0 for pp0, 1 for pp_f1)."""
    return s["event_f"] if s["pp_f"] is None else s["pp_f"]


def needs_seeds(s):
    """Whether a study under s draws which synapses switch, so needs a seed per
    list: some population switches with a probability strictly between 0 and
    1 (a probability of 0 or 1 draws nothing)."""
    return 0.0 < s["event_f"] < 1.0 or 0.0 < perforant_fraction(s) < 1.0


def expression(drawings_since):
    """The expressed share of potentiation drawings_since drawings after its
    event (2.5 s each): 0 until 3 s, linear to 1 at 22.5 s (express_ca1)."""
    s = drawings_since * DRAWING_SPACING_S
    return min(1.0, max(0.0, (s - EXPRESS_ONSET_S) / (EXPRESS_FULL_S - EXPRESS_ONSET_S)))


ACH_PARTS = ("rec", "mossy", "pp", "ffi", "fbi", "athorny_burst", "thorny_burst")
ACH = (0.424, 0.756, 0.645, 1.0, 1.0, 0.5, THORNY_ACH_BURST_HZ)
ACH_OFF = (1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0)


def _ach(**changes):
    f = dict(zip(ACH_PARTS, ACH))
    f.update(changes)
    return tuple(f[k] for k in ACH_PARTS)


ACH_RANGE = {"ach_rec0.524": _ach(rec=0.524), "ach_rec0.52": _ach(rec=0.52),
             "ach_rec0.94": _ach(rec=1 - 0.0627), "ach_mossy1": _ach(mossy=1.0),
             "ach_ffi0.293": _ach(ffi=0.293), "ach_pp1": _ach(pp=1.0),
             "ach_pp1.12": _ach(pp=1 + 0.1219), "ach_fbi0.86": _ach(fbi=1 - 0.1398),
             "ach_burst0": _ach(athorny_burst=0.0), "ach_burst1": _ach(athorny_burst=1.0)}


def units(mv):
    """A potential in units of one potentiated recurrent synapse (0.56 mV)."""
    return mv / RECURRENT_EPSP_MV


def zucca_at(hz):
    """Zucca and colleagues' mossy EPSP and feedforward IPSP in millivolts
    at a stimulation rate, interpolated linearly between measured rates."""
    if hz in ZUCCA_EPSP_MV:
        return ZUCCA_EPSP_MV[hz], ZUCCA_IPSP_MV[hz]
    rates = sorted(ZUCCA_EPSP_MV)
    lo = max(r for r in rates if r < hz)
    hi = min(r for r in rates if r > hz)
    w = (hz - lo) / (hi - lo)
    return (ZUCCA_EPSP_MV[lo] + w * (ZUCCA_EPSP_MV[hi] - ZUCCA_EPSP_MV[lo]),
            ZUCCA_IPSP_MV[lo] + w * (ZUCCA_IPSP_MV[hi] - ZUCCA_IPSP_MV[lo]))


def setting(inhibition, mossy, ffi=None, spread=None, theta=None, target=CA3_TARGET,
            plateau_gain=None, athorny=None, naive=False, rec_ltp=None, pp_ltp=None,
            rates=None, athorny_theta=None, record=False, facilitation=None,
            theta_spread=None, burst=True, athorny_inhibition=None, ach=None, ach_recall=False,
            adapt=None, adapt_study=False, event_f=None, express=False, rearm=REARM_MS,
            recall_ratio=None, pp_f=None):
    return {"inhibition": inhibition, "mossy": mossy, "ffi": ffi, "spread": spread,
            "theta": theta, "target": target, "plateau_gain": plateau_gain,
            "athorny": athorny, "naive": naive, "rec_ltp": rec_ltp, "pp_ltp": pp_ltp,
            "rates": rates, "athorny_theta": athorny_theta, "record": record,
            "facilitation": facilitation, "theta_spread": theta_spread, "burst": burst,
            "athorny_inhibition": athorny_inhibition, "ach": ach, "ach_recall": ach_recall,
            "adapt": adapt, "adapt_study": adapt_study,
            "event_f": event_fraction(POT_SPIKES) if event_f is None else event_f,
            "express": express, "rearm": rearm, "recall_ratio": recall_ratio, "pp_f": pp_f}


def _main(**changes):
    """The full model (fixes 1 to 7 with the amendments' changes) with some
    settings changed."""
    m = _mossy(GRANULE_FIELD_HZ)
    base = setting(True, m["mossy"], m["ffi"], "even",
                   THETA_IN_VIVO, plateau_gain=PLATEAU_GAIN, athorny=ATHORNY_SHARE,
                   naive=True, rec_ltp=REC_LTP, pp_ltp=PP_LTP, rates=SAMMONS_RATES,
                   athorny_theta=ATHORNY_THETA, facilitation=FACILITATION,
                   theta_spread=THETA_SPREAD, athorny_inhibition=ATHORNY_INHIBITION, ach=ACH,
                   adapt=ADAPT)
    base.update(changes)
    return base


def _mossy(hz):
    epsp, ipsp = zucca_at(hz)
    return {"mossy": units(epsp), "ffi": units(-ipsp)}


SETTINGS = {
    # the full model, every fix on: the main condition
    "full": _main(),
    # knockouts: the full model with one fix removed, named for what it removes
    "ko_record": _main(record=True),
    "ko_inhibition": _main(inhibition=False),
    "ko_mossy": _main(mossy=dr.MOSSY_UNITS_MAIN, ffi=None, spread=None, facilitation=None),
    "ko_ec_ca1": _main(plateau_gain=None),
    "ko_naive": _main(naive=False, rec_ltp=None, pp_ltp=None),
    "ko_celltypes": _main(athorny=None, rates=None, athorny_theta=None,
                          athorny_inhibition=None),
    "ko_ach": _main(ach=None),
    "ko_adapt": _main(adapt=None),
    "ko_graded": _main(event_f=1.0),
    "ko_rearm": _main(rearm=REARM_KNOCKOUT_MS),
    # ranges, each on the full model
    "mossy0.86": _main(**_mossy(1)),
    "mossy1.59": _main(**_mossy(3)),
    "mossy3.02": _main(**_mossy(10)),
    "target5": _main(target=0.05),
    "target14": _main(target=0.14),
    "theta7.3": _main(theta=THETA_SLICE),
    "athorny12": _main(athorny=ATHORNY_RANGE[0]),
    "athorny34": _main(athorny=ATHORNY_RANGE[1]),
    "ltp_low": _main(rec_ltp=REC_LTP_RANGE[0], pp_ltp=PP_LTP_RANGE[0]),
    "ltp_high": _main(rec_ltp=REC_LTP_RANGE[1], pp_ltp=PP_LTP_RANGE[1]),
    "rates_watson": _main(rates=WATSON_RATES),
    **{name: _main(athorny_theta=ratio) for name, ratio in ATHORNY_THETA_RANGE.items()},
    "facil_high": _main(facilitation=FACILITATION_HIGH),
    "spread_watson": _main(theta_spread=THETA_SPREAD_WATSON),
    "spread0": _main(theta_spread=None),
    "noburst": _main(burst=False),
    **{name: _main(athorny_inhibition=f) for name, f in ATHORNY_INHIBITION_RANGE.items()},
    **{name: _main(ach=a) for name, a in ACH_RANGE.items()},
    "ach_recall": _main(ach_recall=True),
    "adapt_tau50": _main(adapt=(50.0, ADAPT_BETA_THORNY, ADAPT_BETA_ATHORNY)),
    "adapt_athorny0.63": _main(adapt=(ADAPT_TAU_MS, ADAPT_BETA_THORNY,
                                      ADAPT_BETA_THORNY * 85 / 150)),
    "adapt_study": _main(adapt_study=True),
    # eleventh amendment: spikes per picture, slope per spike, expression
    # time course, endogenous mossy tone, re-arm interval, recall gain
    "n2": _main(event_f=event_fraction(2)),
    "n14": _main(event_f=event_fraction(14)),
    "n27": _main(event_f=event_fraction(27)),
    "eta0.82": _main(event_f=event_fraction(POT_SPIKES, 0.82)),
    "eta2.13": _main(event_f=event_fraction(POT_SPIKES, 2.13)),
    "express_ca1": _main(express=True),
    "ach_mossy1.7": _main(ach=_ach(mossy=1.7)),
    "rearm130": _main(rearm=130.0),
    "rearm260": _main(rearm=260.0),
    "inh0.86": _main(recall_ratio=0.86),
    # twelfth amendment: the two ends of the perforant rate (change 25)
    "pp0": _main(pp_f=0.0),
    "pp_f1": _main(pp_f=1.0),
    # the spread check
    "localffi": _main(spread="local"),
}
REPRO = {"e9_ec": "ec", "e9_dg1.9": "dg1.9"}
# E12 (docs/e12_protocol.md): an entorhinal layer II stage. None keeps E10:
# the vision code feeds DG, CA3's perforant path and CA1 alike. A callable
# f(codes, list_seed) returns the layer II code of each drawing; it then
# feeds DG and CA3's perforant input, while CA1 keeps the vision code (its
# EC3 input and the code R1 compares with).
LAYER2 = None
CONDITIONS = tuple(REPRO) + tuple(SETTINGS)
MAIN = "full"
KNOCKOUTS = ("ko_record", "ko_inhibition", "ko_mossy", "ko_ec_ca1", "ko_naive", "ko_celltypes",
             "ko_ach", "ko_adapt", "ko_graded", "ko_rearm")
RANGES = tuple(c for c in SETTINGS if c != MAIN and c not in KNOCKOUTS and c != "localffi")
INHIBITION_CONDITIONS = tuple(c for c, s in SETTINGS.items() if s["inhibition"])

CA1_ARMS = ("ca1_partial",)
ARMS = rc.ARMS + CA1_ARMS
SHARED_ARMS = rc.SHARED_ARMS + CA1_ARMS
STUDY_ARMS = rc.STUDY_ARMS
DYNAMIC_ARMS = dr.DYNAMIC_ARMS
RECURRENT_ARMS = st.RECURRENT_ARMS
RESUME_KEYS = rc.RESUME_KEYS + ("conditions",)


def study_key(condition):
    """Conditions with the same key share one study: the same DG patterns
    and stored CA3 patterns. Since the third amendment every setting but
    the CA1 plateau gain acts at study (feedforward inhibition and the
    synapses earlier drawings potentiated are present while each drawing's
    pattern forms)."""
    s = SETTINGS[condition]
    drop = {"plateau_gain", "ach_recall", "recall_ratio"}
    if adapt_at(s, "study") is None:
        # adaptation does not act at study here: conditions that differ only
        # in it share the study (tenth amendment)
        drop |= {"adapt", "adapt_study"}
    return tuple(v for k, v in sorted(s.items()) if k not in drop)


def adapt_at(s, phase):
    """Spike-frequency adaptation (tau_w, thorny beta, athorny beta) in force
    in a phase, or None (change 20): off wherever the encoding state is on
    (at study, and at recall under ach_recall), unless adapt_study keeps it
    at study."""
    if s["adapt"] is None:
        return None
    encoding = s["ach"] is not None and (phase == "study" or s["ach_recall"])
    if encoding and not (phase == "study" and s["adapt_study"]):
        return None
    return s["adapt"]


def ach_at(s, phase):
    """The cholinergic factors in force in a phase ("study" or "recall") under
    setting s (eighth amendment, change 18, revised): at study whenever the
    encoding state is on, at recall only under ach_recall; otherwise every
    factor 1 and no thorny onset burst. thorny_burst is a frequency (Hz)."""
    on = s["ach"] is not None and (phase == "study" or s["ach_recall"])
    return dict(zip(ACH_PARTS, s["ach"] if on else ACH_OFF))


def _circuit_key(s):
    return tuple(v for k, v in sorted(s.items())
                 if k not in ("plateau_gain", "ach_recall", "ach", "adapt_study",
                              "recall_ratio"))


def recall_settings(condition):
    """Condition's settings without the cholinergic encoding state: the
    circuit recall runs in (ninth amendment, change 19)."""
    return dict(SETTINGS[condition], ach=None, ach_recall=False)


def recall_name(condition):
    """The study whose gain, set without the encoding state, serves this
    condition at recall: the first condition whose circuit is the same once
    the encoding state is removed (full for ko_ach and every ach_* range).
    None where the encoding state is on at recall (ach_recall), which keeps
    its study gain."""
    s = SETTINGS[condition]
    if s["ach"] is not None and s["ach_recall"]:
        return None
    key = _circuit_key(s)
    return next(c for c in SETTINGS if _circuit_key(SETTINGS[c]) == key)


def recall_names():
    """The recall circuits that need a gain of their own: one name per
    distinct circuit without the encoding state, under feedback inhibition."""
    return list(dict.fromkeys(recall_name(c) for c in SETTINGS
                              if SETTINGS[c]["inhibition"] and recall_name(c) is not None))


def recall_gain(condition, gains):
    """CA3's gain at recall (change 19): the gain set for the condition's
    circuit without the encoding state (gains["ca3_recall"], the sixth
    amendment's phase G), or the study gain where the encoding state is on at
    recall; under recall_ratio, the study gain over the measured ratio
    (inh0.86); None under the k-winners rule."""
    if not SETTINGS[condition]["inhibition"]:
        return None
    if SETTINGS[condition]["recall_ratio"]:
        return gains["ca3"][gain_name(condition)]["gain"] / SETTINGS[condition]["recall_ratio"]
    name = recall_name(condition)
    if name is None:
        return gains["ca3"][gain_name(condition)]["gain"]
    if "ca3_recall" not in gains or name not in gains["ca3_recall"]:
        raise SystemExit("recall gains for {} are missing from the gains file (ca3_recall; "
                         "ninth amendment)".format(name))
    return gains["ca3_recall"][name]["gain"]


def recall_fire(condition, study):
    """The firing rule at recall for one condition of a study: the recall
    gain (change 19) and the condition's own recall cells (conditions that
    share a study can differ at recall: the onset burst under ach_recall,
    the adaptation and the rate rule under the tenth amendment)."""
    s = SETTINGS[condition]
    cells = make_cells(s, study.theta, study.thorny, phase="recall")
    return make_fire(s, phase_gain(s, recall_gain(condition, study.gains), "recall"), study.k,
                     cells)


def phase_gain(s, gain, phase):
    """The CA3 feedback-inhibition gain in force in a phase: the gain phase G
    sets times the encoding state's factor on feedback inhibition."""
    return None if gain is None else gain * ach_at(s, phase)["fbi"]


def gain_name(condition):
    """The first condition with this condition's study: its CA3 gain's name."""
    key = study_key(condition)
    return next(c for c in SETTINGS if study_key(c) == key)


def target_count(target, n):
    return rc.half_up(target * n)


# ---------------------------------------------------------------- feedback inhibition

def dg_cap(n_dg):
    """The number of active granule cells at which DG's feedback inhibition
    stops growing (4%; Braganza and colleagues 2020)."""
    return rc.half_up(DG_SATURATION * n_dg)


def inhibition_of(n, gain, cap=None):
    """Pooled feedback inhibition from n active cells: gain * n, levelling
    off at gain * cap when the region's inhibition saturates."""
    return gain * (n if cap is None else n.clamp(max=cap))


def feedback_inhibition(E, gain, theta, cap=None):
    """Cells that fire under pooled feedback inhibition, (items, cells) 0/1.

    Cell i fires if E_i - I(A) >= theta, with A the number of cells firing
    in the same round and I(A) = gain * A, or gain * min(A, cap) where the
    inhibition saturates. With the cells ordered by excitation, the active
    set is the n most excited cells for the largest n whose n-th cell still
    passes, E_(n) - I(n) >= theta (E_(n) - I(n) falls with n, since I never
    falls). Cells with equal excitation are treated alike: n never splits
    a group of tied cells, so if not every tied cell can fire, none of them
    does. If even the most excited cell fails, nothing fires. theta may be
    one value or one per cell (athorny cells fire at a lower threshold,
    fix 7); a cell's own threshold is the same rule on E_i - theta_i.
    """
    E = torch.as_tensor(E, dtype=torch.float32)
    if torch.is_tensor(theta):
        E = E - theta.float()
        theta = 0.0
    if E.dim() == 1:
        E = E[None, :]
    N = E.shape[1]
    out = torch.zeros_like(E)
    rows = torch.arange(E.shape[0])
    k = N if N <= 4096 else 2048
    while len(rows):
        # Only the k most excited cells can fire unless the k-th passes;
        # those rows are done again with twice as many.
        take = min(N, k + 1)
        if take < N:
            vals, idx = E[rows].topk(take, dim=1)
        else:
            vals, idx = E[rows].sort(dim=1, descending=True)
        count = active_counts(vals, gain, theta, total=N, cap=cap)
        full = (count >= k) & (k < N)
        ok = ~full
        on = (torch.arange(take)[None, :] < count[ok, None]).float()
        out[rows[ok]] = torch.zeros(int(ok.sum()), N).scatter(1, idx[ok], on)
        rows = rows[full]
        k = min(N, 2 * k)
    return out


def active_counts(sorted_vals, gain, theta, total=None, cap=None):
    """For rows of excitation sorted in descending order (all cells, or the
    top ones of `total`): how many cells fire under feedback_inhibition."""
    m = sorted_vals.shape[1]
    total = m if total is None else total
    n = torch.arange(1, m + 1, dtype=sorted_vals.dtype)
    passes = sorted_vals - inhibition_of(n, gain, cap) >= theta
    # n is allowed only where the n-th and (n + 1)-th cells differ (or n is
    # every cell).
    boundary = torch.ones_like(passes)
    boundary[:, :-1] = sorted_vals[:, :-1] > sorted_vals[:, 1:]
    if m < total:
        boundary[:, -1] = False
    ok = passes & boundary
    last = m - ok.flip(dims=[1]).int().argmax(dim=1)
    return torch.where(ok.any(dim=1), last, torch.zeros_like(last))


def calibrate_gain(sorted_vals, target, theta, iters=100, cap=None):
    """The gain at which the mean number of active cells over the rows
    (drawings) comes closest to target.

    Activity falls as the gain rises, so the gain is found by bisection. If
    even no inhibition leaves fewer active cells than the target, the gain
    is 0 and the target is reported as not reached. Returns (gain, mean
    activity at that gain, reached).
    """
    sorted_vals = sorted_vals.float()   # the dtype feedback_inhibition uses

    def mean_at(g):
        return active_counts(sorted_vals, g, theta, cap=cap).double().mean().item()

    if mean_at(0.0) <= target:
        return 0.0, mean_at(0.0), mean_at(0.0) >= target
    lo, hi = 0.0, 1.0
    while mean_at(hi) > target:
        hi *= 2.0
        if hi > 1e12:
            raise ValueError("no gain brings activity down to the target")
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        if mean_at(mid) > target:
            lo = mid
        else:
            hi = mid
    best = min((lo, hi), key=lambda g: abs(mean_at(g) - target))
    return best, mean_at(best), True


def one_round_late(E, gain, theta, rounds):
    """The proposal's literal rule for a constant input E: a cell fires in
    round t + 1 if E_i - gain * A(t) >= theta, A(t) the activity of round
    t, starting from silence. Returns the activity of each round. Used only
    to show, in the tests and the protocol, why E10 counts the inhibition
    within the round."""
    A = torch.zeros(E.shape[0])
    out = []
    for _ in range(rounds):
        on = (E - gain * A[:, None] >= theta).float()
        A = on.sum(dim=1)
        out.append(A.clone())
    return torch.stack(out, dim=1)


# ---------------------------------------------------------------- fixes 6 and 7: CA3's synapses

def type_scales(rates):
    """Each recurrent type pair's expected input per active presynaptic
    cell, (2, 2), indexed [presynaptic, postsynaptic] with 0 athorny and 1
    thorny: the pair's measured connection probability over the
    thorny-to-thorny one (third amendment, change 6). rates: (A->A, T->A,
    T->T, A->T)."""
    aa, ta, tt, at = rates
    return torch.tensor([[aa, at], [ta, tt]], dtype=torch.float32) / tt


def pair_scales(thorny, rates):
    """type_scales, or one unit for every pair with one cell type (thorny
    or rates None)."""
    if thorny is None or rates is None:
        return torch.ones(2, 2)
    return type_scales(rates)


def sparse_pairs(scales):
    """Fifth amendment, change 15: the connection probability p and weight
    w of each type pair, for expected inputs e per active presynaptic cell
    (scales). The input from A active presynaptic cells keeps its mean,
    A p w = A e, and has the variance of a binomial count at a small real
    connection probability, A p (1 - p) w^2 = A e: w = e + 1, p = e / (e +
    1)."""
    return scales / (scales + 1.0), scales + 1.0


def _types(n, thorny):
    return torch.ones(n, dtype=torch.long) if thorny is None else thorny.long()


def recurrent_wiring(n, thorny, rates, seed):
    """Which recurrent pairs are connected, (n, n) bool, C[i, j] from cell i
    onto cell j, drawn at random from the list's seed (fifth amendment,
    change 15): each pair with its type pair's probability e / (e + 1). No
    cell connects to itself. thorny None: one cell type, every pair at
    e = 1 (p 0.5)."""
    p, _ = sparse_pairs(pair_scales(thorny, rates))
    t = _types(n, thorny)
    g = ca3space.generator("e10 recurrent wiring", seed)
    C = torch.rand(n, n, generator=g) < p[t[:, None], t[None, :]]
    C.fill_diagonal_(False)
    return C


def recurrent_scale(n, thorny, rates, seed):
    """Every recurrent pair's weight in units of one unpotentiated
    recurrent synapse, (n, n), W[i, j] from cell i onto cell j: e + 1 for a
    connected pair (recurrent_wiring), 0 for an unconnected one.

    In a rat CA3 each cell connects to about 1% of the others (0.92%,
    Guzman and colleagues 2016), so the number of active cells a cell
    receives input from varies from cell to cell, binomially. A sparse
    pair at p = e / (e + 1) with weight e + 1 gives each cell the expected
    input of its type pair (third amendment, change 6) and that spread
    (fifth amendment, change 15)."""
    _, w = sparse_pairs(pair_scales(thorny, rates))
    t = _types(n, thorny)
    return recurrent_wiring(n, thorny, rates, seed).float() * w[t[:, None], t[None, :]]


def recurrent_weights(P, S, naive, ltp):
    """CA3's recurrent weights in units. P is the record of potentiated
    pairs, already multiplied by the wiring S where S is given (Memory does
    this), with a zero diagonal. Silent unpotentiated synapses (the
    knockout ko_naive): a potentiated connected pair carries its weight in
    S (e + 1, whose expected input is the pair's scale). Fix 6: every
    connected pair carries its weight in S (unpotentiated recurrent
    synapses, 0.56 mV each; Guzman and colleagues 2016), a potentiated one
    ltp times that; unconnected pairs carry nothing, potentiated or not.
    S None means every pair at one unit. No cell's output reaches itself."""
    if not naive:
        return P
    W = P * ((ltp - 1.0) * REC_BASE)
    if S is None:
        W.add_(REC_BASE)
    else:
        W.add_(S, alpha=REC_BASE)
    # a cell's own output does not feed back onto it (fourth amendment)
    return W.fill_diagonal_(0.0)


def perforant_counts(C, codes, block=256):
    """Active EC units on each CA3 cell's connected perforant synapses,
    (drawings, n_ca3): EC units with a positive code are active, as in the
    clipped binary rule."""
    act = (codes.detach().float().cpu() > 0).float()
    out = torch.empty(act.shape[0], C.shape[0])
    for a in range(0, C.shape[0], block):
        out[:, a:a + block] = act @ C[a:a + block].float().T
    return out


def perforant_inputs_of(C):
    """Each CA3 cell's connected EC units, (n_ca3, in-degree) int16: every
    cell has the same number of perforant synapses (wire_perforant)."""
    n = C.shape[0]
    nz = C.nonzero()
    return nz[:, 1].view(n, -1).to(torch.int16)


def perforant_input(pp, codes, naive, ltp):
    """Perforant input to every CA3 cell during attractor dynamics, in
    units. Fixes 1 to 5 and ko_naive: 0.61 units per active EC unit on a
    potentiated synapse, unpotentiated synapses silent (E9). Fix 6: 0.61
    units per active EC unit on every connected synapse (0.34 mV, an
    unpotentiated perforant synapse; Baker and colleagues 2011) and 0.61 x
    ltp on a potentiated one."""
    if not naive:
        return dr.perforant_units(pp, codes)
    # The connected-synapse counts depend only on the wiring and the codes;
    # every condition that shares this memory reuses them.
    cached = getattr(pp, "_counts", None)
    if cached is None or cached[0] is not codes:
        pp._counts = (codes, perforant_counts(pp.C, codes))
    act = pp.active(codes)
    return PP_BASE * (pp._counts[1] + (ltp - 1.0) * (act @ pp.W.T))


def cell_thresholds(theta, thorny, ratio, spread=None, seed=None):
    """Each CA3 cell's rheobase in units: theta for thorny cells and theta x
    ratio for athorny cells (fix 7), each times its own factor where spread
    is set (fourth amendment, change 11): a log-normal factor with median 1
    and log-sd spread[0] for thorny and spread[1] for athorny cells, drawn
    from the list's seed. With one cell type (thorny None) every cell has
    theta and the thorny spread."""
    if thorny is None and spread is None:
        return theta
    n = thorny.numel()
    if ratio is None:
        base = torch.full((n,), float(theta))
    else:
        base = torch.where(thorny, torch.tensor(float(theta)), torch.tensor(float(theta * ratio)))
    if spread is None:
        return base
    g = ca3space.generator("e10 thresholds", seed)
    z = torch.randn(n, generator=g)
    sd = torch.where(thorny, torch.tensor(float(spread[0])), torch.tensor(float(spread[1])))
    return base * torch.exp(sd * z)


class Cells():
    """What the time-stepped dynamics need to know about each CA3 cell
    (fourth amendment, changes 10 to 13), for (rows, n) states.

    theta: rheobase in units (one value, (n,) or (B, n)); thorny: (n,) or
    (B, n) bool; types: whether the condition has two cell types (otherwise
    every cell has the thorny properties). A cell's membrane integrates its
    net input with the measured time constant tau_m. Its sustained firing
    rate follows the measured
    f-I curve of CA3 pyramidal cells in vivo, FI_GAIN_HZ x ln(I / rheobase)
    above rheobase (zero below), up to its type's maximal rate; the input
    current enters only as its ratio to the cell's own rheobase, so the
    mapping of units onto picoamperes cancels. An athorny cell that starts
    to fire bursts at its measured initial frequency for BURST_MS. Its
    output onto other cells is its rate times OUTPUT_WINDOW_MS, the decay of
    a unitary CA3-CA3 potential: the summed potential its spikes keep up,
    in unitary peaks. Each athorny cell receives athorny_inhibition times
    the pooled feedback inhibition a thorny cell receives (fifth amendment,
    change 17); inh_scale holds each cell's factor."""

    def __init__(self, theta, thorny, types=True, athorny_inhibition=None, adapt=None,
                 rearm=None):
        self.thorny = thorny if types else torch.ones_like(thorny)
        self.theta = theta
        t = self.thorny
        f = athorny_inhibition if (types and athorny_inhibition) else 1.0
        self.inh_scale = torch.where(t, torch.tensor(1.0), torch.tensor(float(f)))
        # the rate rule's scale and threshold factor, K ln((I / rheobase - w)
        # / c); refit where adaptation is on (revision of change 20)
        self.fi_gain, self.fi_c = FI_GAIN_HZ, 1.0
        # spike-frequency adaptation (change 20): w in units of the cell's
        # rheobase decays by adapt_keep per step and gains beta per spike
        self.beta, self.adapt_keep = None, 1.0
        if adapt is not None:
            tau, b_t, b_a = adapt
            self.adapt_keep = math.exp(-DT_MS / tau)
            self.beta = torch.where(t, torch.tensor(float(b_t)), torch.tensor(float(b_a)))

        def by_type(pair):
            return torch.where(t, torch.tensor(float(pair[0])), torch.tensor(float(pair[1])))

        self.decay = torch.exp(-DT_MS / by_type(TAU_MS))
        self.rmax = by_type(FI_MAX_HZ)
        self.burst_hz = by_type(BURST_HZ)
        self.out = OUTPUT_WINDOW_MS / 1000.0
        self.burst_steps = steps_of(BURST_MS)
        # athorny cells burst by the rule of change 23 (revised); thorny cells,
        # and every cell where rearm is None or the knockout's, by the earlier
        # rule (a burst whenever the cell starts to fire)
        ruled = rearm is not None and rearm > REARM_KNOCKOUT_MS
        self.rule_d = (~t) if ruled else torch.zeros_like(t)
        self.has_rule_d = bool(ruled) and not bool(t.all())
        self.rearm_steps = steps_of(rearm) if ruled else 1

    def rate(self, net, w=None):
        """Sustained firing rate (Hz) for the net input in units, less the
        cell's adaptation w (in units of its rheobase)."""
        theta = self.theta.float() if torch.is_tensor(self.theta) else float(self.theta)
        ratio = net / theta
        if w is not None:
            ratio = ratio - w
        ratio = (ratio / self.fi_c).clamp(min=1.0)
        return (self.fi_gain * torch.log(ratio)).clamp(max=self.rmax)

    def firing(self, rates, age, window=None):
        """The rate (Hz) a cell fires at: its sustained rate, or the burst
        frequency for a bursting cell. A thorny cell (and any cell under the
        earlier rule) bursts in the first BURST_MS of firing, age counting the
        steps since it started; an athorny cell under change 23 bursts where
        window is true (in its burst window, with its net input above its
        rheobase, adaptation left out)."""
        bursting = (rates > 0) & (age < self.burst_steps)
        if window is not None:
            bursting = torch.where(self.rule_d, window, bursting)
        return torch.where(bursting, torch.maximum(rates, self.burst_hz), rates)

    def output(self, rates, age, window=None):
        """Output onto other cells, in units: the firing rate times the
        output window."""
        return self.firing(rates, age, window) * self.out


class Fire():
    """The rule that turns each cell's membrane input into firing (fourth
    amendment): feedback inhibition, a pooled current that follows the
    output of every CA3 cell after its measured delay (one step) and decays
    with the measured decay of the inhibitory current, with a gain set on
    background study drawings (fix 2); or E9's k-winners rule, the k cells
    with the most membrane input firing at their f-I rate, without feedback
    inhibition (the knockout ko_inhibition)."""

    def __init__(self, gain=None, cells=None, k=None):
        self.gain, self.cells, self.k = gain, cells, k

    def rates(self, V, w=None):
        """Sustained rates for membrane input V (units), less adaptation w."""
        c = self.cells
        if self.k is not None:
            on = (modules.kwta(V, self.k) > 0).float()
            return c.rate(V, w) * on
        return c.rate(V, w)

    def above(self, V):
        """Which cells' net input is above their rheobase with adaptation left
        out (and, under the k-winners rule, among the winners)."""
        on = V > self.cells.theta
        if self.k is not None:
            on = on & (modules.kwta(V, self.k) > 0)
        return on

    def start(self, E, iters=60):
        """The starting state: the rates the perforant input alone gives at
        steady state under feedback inhibition, at the fixed point of the
        pooled inhibition (found by bisection on the total output, which the
        inhibition can only lower); under the k-winners rule, the k cells
        with the most input. Returns a State."""
        c = self.cells
        if self.k is not None:
            return State(E.clone(), inh=torch.zeros(E.shape[0], 1), exc=E.clone())
        lo = torch.zeros(E.shape[0], 1)
        hi = (c.rate(E) * c.out).sum(dim=1, keepdim=True)
        for _ in range(iters):
            mid = 0.5 * (lo + hi)
            tot = (c.rate(E - self.gain * mid * c.inh_scale) * c.out).sum(dim=1, keepdim=True)
            go_up = tot > mid
            lo = torch.where(go_up, mid, lo)
            hi = torch.where(go_up, hi, mid)
        inh = self.gain * hi
        return State(E - inh * c.inh_scale, inh=inh, exc=E.clone())


class State():
    """The dynamic state of CA3 for (rows, n): each cell's membrane input V
    (units, the net input filtered by the membrane), the steps since it
    started firing, the pooled feedback inhibition (rows, 1; a thorny
    cell's share, Cells.inh_scale times it for each cell) and the
    excitatory synaptic current (rows, n)."""

    # a cell that has not fired a whole spike counts as this many steps past one
    LONG = 1_000_000

    def __init__(self, V, age=None, inh=None, exc=None, w=None, since=None, left=None,
                 acc=None):
        self.V = V
        # change 23: steps since the last whole spike, steps left in the burst
        # window and the part of a spike accumulated so far; a state made here
        # is a fresh event (its clock satisfied)
        self.fresh = since is None
        self.since = (torch.full_like(V, State.LONG, dtype=torch.long) if since is None
                      else since)
        self.left = torch.zeros_like(V, dtype=torch.long) if left is None else left
        self.acc = torch.zeros_like(V) if acc is None else acc
        # spike-frequency adaptation, in units of each cell's rheobase
        self.w = torch.zeros_like(V) if w is None else w
        self.age = torch.zeros_like(V, dtype=torch.long) if age is None else age
        self.inh = torch.zeros(V.shape[0], 1) if inh is None else inh
        # the excitatory synaptic current (units); at rest none
        self.exc = torch.zeros_like(V) if exc is None else exc


def facilitated(mossy, facilitation, step):
    """Mossy excitation in a step of an event, with the measured
    facilitation of the granule cells' burst (third amendment, change 8b):
    the k-th spike arrives (k - 1) burst intervals after the first."""
    if facilitation is None or mossy is None:
        return mossy
    k = int((step * DT_MS) // GRANULE_BURST_ISI_MS)
    return mossy * facilitation[min(k, len(facilitation) - 1)]


class DenseRecurrent():
    """Recurrent input through a full weight matrix W[i, j] (from i onto j),
    updated from the cells whose output changed rather than recomputed."""

    def __init__(self, W, chunk=8192):
        self.W, self.chunk = W, chunk

    def full(self, out):
        return out @ self.W

    def delta(self, change):
        """change @ W for a sparse change, as a sparse (CSR) times dense
        product: each row is summed over its own nonzero entries, so a row's
        result does not depend on the other rows of its block."""
        if not change.any():
            return torch.zeros(change.shape[0], self.W.shape[1])
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)   # CSR support is marked beta
            return torch.sparse.mm(change.to_sparse_csr(), self.W)


def step_dynamics(state, ext, rec, fire, n_steps, mossy=None, facilitation=None,
                  ffi=None, ffi_from=1, ffi_until=None, step0=0, count_from=0,
                  mossy_single=None):
    """Time-stepped attractor dynamics with leaky membranes and graded
    firing (fourth amendment, changes 10 to 13).

    In step k (time (step0 + k) dt) each cell's excitatory input is ext +
    the recurrent input from every cell's output + the mossy excitation
    from bursting granule cells (mossy, facilitated over the burst) + the
    mossy excitation from granule cells that fire singly (mossy_single, not
    facilitated; fifth amendment, change 16) - ffi while ffi_from <= step <
    ffi_until. The pooled feedback inhibition moves toward gain x the total
    output of the step before (its delay) with the decay of the inhibitory
    current, and reaches each cell times its Cells.inh_scale (athorny cells
    their own share; change 17); each cell's membrane input relaxes toward
    excitation - inhibition with its membrane time constant, and its rate
    follows its f-I curve. A cell's age (steps since it started firing) sets
    its burst. The recurrent input is updated from outputs that moved by
    more than OUT_TOL units (or started or stopped). Runs a fixed number of
    steps.

    Returns (state, step at which the set of firing cells last changed, at a
    fixed point at the end: with the input of the last step held, no cell's
    sustained rate would move by more than RATE_TOL_HZ, and the cells whose
    firing rate, with its burst, integrated over the steps from count_from
    on gives at least SPIKES_TO_JOIN spikes, (rows, n) bool; change 14). A
    theta half-cycle holds several cycles of the loop between excitation and
    inhibition, so the cells that spike within it, not those firing at its
    last step, form a pattern.
    """
    c = fire.cells
    V, age, inh, syn = state.V.clone(), state.age.clone(), state.inh.clone(), state.exc.clone()
    w = state.w.clone()
    ruled = c.has_rule_d
    since, left, acc = state.since.clone(), state.left.clone(), state.acc.clone()
    r = fire.rates(V, w)
    window = None
    if ruled:
        if state.fresh:
            # cells already firing in a fresh state are at an onset (change 23)
            left = torch.where(c.rule_d & (r > 0), torch.full_like(left, c.burst_steps - 1), left)
        window = c.rule_d & (r > 0) & (left > 0)
    out = c.output(r, age, window)
    used = out.clone()
    R = rec.full(used)
    last = torch.zeros(V.shape[0], dtype=torch.long)
    spikes = torch.zeros(V.shape)
    keep = math.exp(-DT_MS / IPSC_DECAY_MS)
    keep_e = math.exp(-DT_MS / EPSC_DECAY_MS)
    per_step = DT_MS / 1000.0

    def excitation(step):
        E = R + ext
        if mossy is not None:
            E = E + facilitated(mossy, facilitation, step)
        if mossy_single is not None:
            E = E + mossy_single
        if ffi is not None and ffi_from <= step and (ffi_until is None or step < ffi_until):
            E = E - ffi
        return E

    for k in range(n_steps):
        syn = keep_e * syn + (1.0 - keep_e) * excitation(step0 + k)
        if fire.k is None:
            inh = keep * inh + (1.0 - keep) * fire.gain * out.sum(dim=1, keepdim=True)
        V = c.decay * V + (1.0 - c.decay) * (syn - inh * c.inh_scale)
        new = fire.rates(V, w)
        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        if ruled:
            # change 23, revised: at an onset of firing an athorny cell may
            # start a burst if enough time has passed since its last whole
            # spike; in its window it bursts while its net input is above its
            # rheobase with adaptation left out
            since = since + 1
            start = c.rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= c.rearm_steps)
            left = torch.where(start, torch.full_like(left, c.burst_steps), left)
            window = c.rule_d & (left > 0) & fire.above(V)
        rate_now = c.firing(new, age, window)
        if ruled:
            acc = acc + rate_now * per_step
            whole = torch.floor(acc + 1e-6)
            acc = acc - whole
            since = torch.where(whole >= 1, torch.zeros_like(since), since)
            left = (left - 1).clamp_min(0)
        out = rate_now * c.out
        if c.beta is not None:
            # adaptation: decays with tau_w, gains beta per spike (change 20)
            w = w * c.adapt_keep + c.beta * rate_now * per_step
        diff = out - used
        move = (diff.abs() > OUT_TOL) | ((out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + rec.delta(change)
            used = used + change
        flipped = ((new > 0) != (r > 0)).any(dim=1)
        last[flipped] = k + 1
        if k >= count_from:
            spikes += rate_now * per_step
        r = new
    E = excitation(step0 + n_steps)
    if fire.k is None:
        target = c.rate(E - fire.gain * out.sum(dim=1, keepdim=True) * c.inh_scale, w)
    else:
        target = fire.rates(E, w)
    fixed = ((target - r).abs() <= RATE_TOL_HZ).all(dim=1)
    final = State(V, age, inh, syn, w, since, left, acc)
    final.spikes = spikes
    return final, last, fixed, spikes >= SPIKES_TO_JOIN


def one_second_means(multiples, K, c, adapt, thorny=True, seconds=1.0, rearm=REARM_MS):
    """Mean rate (Hz) of one model cell over a current step of each multiple
    of its rheobase, with the rule K ln((I / rheobase - w) / c) and
    adaptation adapt (None for none), its onset burst as at recall (re-armed
    after rearm ms of silence). K and c
    may be tensors of candidates; returns a list (one value per multiple) or
    a (candidates, multiples) tensor."""
    Kt = torch.as_tensor(K, dtype=torch.float32).flatten()
    ct = torch.as_tensor(c, dtype=torch.float32).flatten()
    m, k = len(Kt), len(multiples)
    rows = m * k
    cells = Cells(torch.ones(rows, 1), torch.full((rows, 1), bool(thorny)), adapt=adapt,
                  rearm=rearm)
    cells.fi_gain = Kt.repeat_interleave(k)[:, None]
    cells.fi_c = ct.repeat_interleave(k)[:, None]
    E = torch.tensor(multiples, dtype=torch.float32).repeat(m)[:, None]
    st, _, _, _ = step_dynamics(State(torch.zeros(rows, 1), exc=E.clone()), E,
                                DenseRecurrent(torch.zeros(1, 1)), Fire(0.0, cells),
                                steps_of(seconds * 1000.0))
    out = (st.spikes[:, 0] / seconds).view(m, k)
    return out[0].tolist() if not torch.is_tensor(K) and m == 1 else out


_ADAPTED_RULES = {}
# the scales tried: 1 to 60 at step 0.05 (change 22)
FI_K_GRID = (1.0, 60.0, 1181)


def adapted_rule(adapt, rearm=REARM_MS):
    """The rate rule where adaptation is on (change 22): for thorny and athorny
    cells, the scale K whose 1 s mean rates, with the threshold factor c held
    at 1 (a cell starts firing at its own rheobase by definition), w at that
    adaptation and the onset burst as at recall, re-armed after rearm ms of
    silence, come closest in least squares to the in-vivo curve
    10 Hz x ln(x) at FI_FIT_MULTIPLES; K over FI_K_GRID. Fit to the
    single-cell f-I measurement only. Returns {"thorny": {"K", "c",
    "residuals_hz", "loss"}, "athorny": {...}}."""
    key = tuple(float(v) for v in adapt) + (float(rearm),)
    if key in _ADAPTED_RULES:
        return _ADAPTED_RULES[key]
    xs = FI_FIT_MULTIPLES
    curve = torch.tensor([FI_GAIN_HZ * math.log(x) for x in xs])
    out = {}
    for kind in ("thorny", "athorny"):
        Ks = torch.linspace(*FI_K_GRID)
        means = one_second_means(xs, Ks, torch.ones_like(Ks), adapt,
                                 thorny=(kind == "thorny"), rearm=rearm)
        loss = ((means - curve[None]) ** 2).sum(dim=1)
        Kb = round(float(Ks[int(loss.argmin())]), 2)
        res = one_second_means(xs, Kb, 1.0, adapt, thorny=(kind == "thorny"), rearm=rearm)
        residuals = [r - k for r, k in zip(res, curve.tolist())]
        out[kind] = {"K": Kb, "c": 1.0, "residuals_hz": residuals,
                     "loss": sum(r * r for r in residuals)}
    _ADAPTED_RULES[key] = out
    return out


def single_cell_check(multiples=(1.5, 2.0, 3.0, 5.0, 10.0), seconds=1.0, adapt=ADAPT):
    """The tenth amendment's double-counting check, reported only: one thorny
    model cell under a current step of each multiple of its rheobase, for the
    given seconds (the 1 s pulses of Kowalski and colleagues 2016), its mean
    rate with and without adaptation, beside the in-vivo curve
    10 Hz x ln(multiple) the rate rule comes from."""
    steps = steps_of(seconds * 1000.0)
    theta = torch.tensor([THETA_IN_VIVO])
    thorny = torch.tensor([True])
    zero = DenseRecurrent(torch.zeros(1, 1))
    out = []
    for x in multiples:
        E = torch.tensor([[x * THETA_IN_VIVO]])
        row = {"multiple": x, "curve_hz": FI_GAIN_HZ * math.log(x)}
        fit = adapted_rule(adapt)["thorny"]
        for label, a, refit in (("with_adaptation_hz", adapt, False),
                                ("without_adaptation_hz", None, False),
                                ("with_adaptation_refit_hz", adapt, True)):
            cells = Cells(theta, thorny, adapt=a)
            if refit:
                cells.fi_gain, cells.fi_c = fit["K"], fit["c"]
            st, _, _, _ = step_dynamics(State(torch.zeros(1, 1), exc=E.clone()), E, zero,
                                        Fire(0.0, cells), steps)
            row[label] = st.spikes.item() / seconds
        out.append(row)
    return out


def steps_of(ms):
    return int(round(ms / DT_MS))


def event_draws(seed, drawing, population, shape):
    """The uniform draws that decide which synapses one drawing potentiates,
    seeded by the list, the drawing and the synapse population ("recurrent"
    or "perforant") so that a study repeats (change 21)."""
    g = ca3space.generator("e10 potentiation", seed, drawing, population)
    return torch.rand(*shape, generator=g)


class StudyRecurrent():
    """Recurrent weights during study for B lists, (B, n, n), W[b, i, j] from
    i onto j: on each connected pair (C, fifth amendment, change 15) its
    weight e + 1 times the unpotentiated strength (fix 6; none in
    ko_naive), raised to the potentiated strength for pairs earlier
    drawings potentiated (change 21, at the expressed share under
    express_ca1); unconnected pairs and a cell onto itself carry
    nothing. Input is updated from the cells whose output changed."""

    def __init__(self, thorny, s, C):
        _, w2 = sparse_pairs(pair_scales(thorny if s["athorny"] else None, s["rates"]))
        self.w2, self.t, self.C = w2, thorny.long(), C
        f = ach_at(s, "study")["rec"]
        self.base = (REC_BASE if s["naive"] else 0.0) * f
        self.potentiated = (s["rec_ltp"] * REC_BASE if s["naive"] else 1.0) * f
        self.express = s.get("express", False)
        B, n = thorny.shape
        self.W = torch.empty(B, n, n)
        for b in range(B):
            tb = self.t[b]
            self.W[b] = C[b].float() * w2[tb[:, None], tb[None, :]] * self.base
        # which synapses have switched (kept only where expression is delayed
        # or the study's weights are asked for), and the events still rising
        self.switched = torch.zeros(B, n, n, dtype=torch.bool) if self.express else None
        self.rising = [[] for _ in range(B)]

    def keep_switched(self):
        if self.switched is None:
            self.switched = torch.zeros_like(self.W, dtype=torch.bool)

    def potentiate(self, b, on, event=0, f=1.0, seed=None):
        """The all-or-none rule among the cells `on` of list b: each connected
        pair that is not yet potentiated switches with probability f."""
        rows, cols = on[:, None], on[None, :]
        t = self.t[b, on]
        conn = self.C[b][rows, cols]
        if f < 1.0:
            conn = conn & (event_draws(seed, event, "recurrent", (len(on), len(on))) < f)
        full = self.w2[t[:, None], t[None, :]] * self.potentiated
        if self.switched is not None:
            new = conn & ~self.switched[b][rows, cols]
            self.switched[b][rows, cols] |= conn
        if self.express:
            ij = new.nonzero()
            if len(ij):
                self.rising[b].append((event, on[ij[:, 0]], on[ij[:, 1]]))
            return
        self.W[b, rows, cols] = torch.where(conn, full, self.W[b, rows, cols])

    def advance(self, b, now):
        """Raises list b's delayed potentiation to what it is when drawing
        `now` is shown (express_ca1)."""
        keep = []
        for event, i, j in self.rising[b]:
            share = expression(now - event)
            scale = self.w2[self.t[b, i], self.t[b, j]]
            self.W[b, i, j] = scale * (self.base + share * (self.potentiated - self.base))
            if share < 1.0:
                keep.append((event, i, j))
        self.rising[b] = keep

    def full(self, out):
        if not out.any():
            return torch.zeros_like(out)
        return torch.bmm(out[:, None, :], self.W)[:, 0]

    def delta(self, change):
        result = torch.zeros_like(change)
        nz = change.nonzero()
        if len(nz):
            rows = self.W[nz[:, 0], nz[:, 1]]
            result.index_add_(0, nz[:, 0], change[nz[:, 0], nz[:, 1]][:, None] * rows)
        return result


def potentiated_set(stored, act, conn, idx, s, seed):
    """The synapses one list's stored patterns potentiate (change 21), one
    drawing after another: stored (d, n) patterns, act (d, ec) bool active EC
    units, conn (n, n) bool the connected recurrent pairs, idx (n, deg) each
    cell's perforant inputs, s the condition's settings, seed the list's.
    Study (study_sequence) makes the same draws. Returns a dict: "rec" (n, n)
    and "pp" (n, deg) floats, the expressed share of each synapse's full
    potentiation at the end of the list (under express_ca1 for a test item
    one spacing after the last drawing, else 0 or 1), and "rec_set" and
    "pp_set" bool, the synapses that have switched."""
    f, pf, d = s["event_f"], perforant_fraction(s), stored.shape[0]
    n, deg = idx.shape
    rec, pp = torch.zeros(n, n), torch.zeros(n, deg)
    rec_set = torch.zeros(n, n, dtype=torch.bool)
    pp_set = torch.zeros(n, deg, dtype=torch.bool)
    conn = conn & ~torch.eye(n, dtype=torch.bool)
    for i in range(d):
        on = (stored[i] > 0).nonzero().flatten()
        k = len(on)
        if k == 0:
            continue
        share = expression(d - i) if s["express"] else 1.0
        sub = conn[on[:, None], on[None, :]]
        active = act[i][idx[on]]
        if f < 1.0:
            sub = sub & (event_draws(seed, i, "recurrent", (k, k)) < f)
        active = perforant_hits(active, pf, seed, i)
        new = sub & ~rec_set[on[:, None], on[None, :]]
        rec[on[:, None], on[None, :]] = torch.where(new, torch.tensor(share),
                                                    rec[on[:, None], on[None, :]])
        rec_set[on[:, None], on[None, :]] |= sub
        newp = active & ~pp_set[on]
        pp[on] = torch.where(newp, torch.tensor(share), pp[on])
        pp_set[on] |= active
    return {"rec": rec, "pp": pp, "rec_set": rec_set, "pp_set": pp_set}


def perforant_hits(eligible, pf, seed, drawing):
    """Which of one drawing's eligible perforant synapses (cells, deg) bool
    switch: none at pf 0, every one at pf 1, else each with probability pf,
    drawn from the list, drawing and population."""
    if pf <= 0.0:
        return torch.zeros_like(eligible)
    if pf >= 1.0:
        return eligible
    return eligible & (event_draws(seed, drawing, "perforant", eligible.shape) < pf)


def study_sequence(mossy, ffi, act, idx, thorny, fire, s, C, mossy_single=None, seeds=None,
                   keep=False):
    """CA3's stored patterns for B lists at once, drawing after drawing in
    study order (third amendment, change 8; time steps since the fourth).

    Each drawing's pattern is the set of cells that fire within the study
    window: from silence, time-stepped dynamics (step_dynamics) with
    the mossy excitation (thorny cells only; from bursting granule cells
    facilitated over the burst, from the others not), the perforant input
    and the recurrent input on the connected pairs C, minus the mossy
    feedforward inhibition from its measured delay on, on synapses as every
    earlier drawing of the list left them: unpotentiated synapses at their
    measured strength (fix 6; silent in ko_naive) and synapses potentiated
    by earlier drawings at the potentiated strength. Then each recurrent
    synapse among its firing cells, and each perforant synapse from its
    active EC units onto them, that is not yet potentiated switches with
    probability s["event_f"] (change 21; the perforant ones with
    perforant_fraction(s), change 25), seeded by the list (seeds[b]), the
    drawing and the population. Adaptation starts at rest for each drawing.

    mossy (B, d, n) units from bursting granule cells and mossy_single (B,
    d, n) or None from the others; ffi (B, d, n) units or None; act (B, d,
    ec) bool, the active EC units; idx (B, n, deg) long, each CA3 cell's
    perforant inputs; thorny (B, n) bool; fire a Fire for (B, n) rows; s
    the condition's settings; C (B, n, n) bool, the connected recurrent
    pairs; seeds one per list (needed where f < 1). Returns (stored rates
    (B, d, n), step of the last change, at a fixed point at the end of the
    window, zeros for alternation, each (B, d)), and with keep the final
    weights {"rec": switched recurrent pairs, "pp": expressed share per
    perforant synapse} as a fifth.
    """
    B, d, n = mossy.shape
    naive, pp_ltp, f = s["naive"], s["pp_ltp"], s["event_f"]
    pf = perforant_fraction(s)
    if needs_seeds(s) and seeds is None:
        raise ValueError("a study that draws which synapses switch needs the lists' seeds")
    Wpp = torch.zeros(B, n, idx.shape[2])
    rec = StudyRecurrent(thorny, s, C)
    if keep:
        rec.keep_switched()
    # perforant synapses whose potentiation is still rising (express_ca1)
    rising = [[] for _ in range(B)]
    f_pp = ach_at(s, "study")["pp"]
    n_steps = steps_of(STUDY_WINDOW_MS)
    out = torch.zeros(B, d, n)
    last = torch.zeros(B, d, dtype=torch.long)
    fixed = torch.zeros(B, d, dtype=torch.bool)
    switched_pp = torch.zeros(B, n, idx.shape[2], dtype=torch.bool)

    def express(now):
        for b in range(B):
            rec.advance(b, now)
            later = []
            for event, cell, j in rising[b]:
                share = expression(now - event)
                Wpp[b, cell, j] = share
                if share < 1.0:
                    later.append((event, cell, j))
            rising[b] = later

    for i in range(d):
        if s["express"]:
            express(i)
        a = act[:, i].float()
        conn = torch.gather(a[:, None, :].expand(B, n, a.shape[1]), 2, idx)
        n_pot = (conn * Wpp).sum(dim=2)
        if naive:
            pp = PP_BASE * (conn.sum(dim=2) + (pp_ltp - 1.0) * n_pot)
        else:
            pp = PP_BASE * n_pot
        pp = pp * f_pp
        st, lk, fx, fired = step_dynamics(
            State(torch.zeros(B, n)), pp, rec, fire, n_steps, mossy=mossy[:, i],
            facilitation=s["facilitation"], ffi=None if ffi is None else ffi[:, i],
            ffi_from=steps_of(FFI_DELAY_MS),
            mossy_single=None if mossy_single is None else mossy_single[:, i])
        r = fired.float()
        out[:, i], last[:, i], fixed[:, i] = r, lk, fx
        for b in range(B):
            on = (r[b] > 0).nonzero().flatten()
            if len(on) == 0:
                continue
            seed = None if seeds is None else seeds[b]
            rec.potentiate(b, on, event=i, f=f, seed=seed)
            hit = perforant_hits(conn[b, on] > 0, pf, seed, i)
            if s["express"]:
                new = hit & ~switched_pp[b, on]
                cj = new.nonzero()
                if len(cj):
                    rising[b].append((i, on[cj[:, 0]], cj[:, 1]))
                switched_pp[b, on] |= hit
            else:
                Wpp[b, on] = torch.maximum(Wpp[b, on], hit.float())
    if keep:
        if s["express"]:
            express(d)
        pp_share = Wpp if not s["express"] else torch.where(switched_pp, Wpp.clamp_min(1e-9), Wpp)
        return (out, last, fixed, torch.zeros_like(fixed),
                {"rec": rec.switched.clone(), "pp": pp_share})
    return out, last, fixed, torch.zeros_like(fixed)


def study_parts(s, n_ca3, mossy, D, seed, bursts):
    """One list's study input under setting s from DG's study patterns D
    and which granule cells burst in each drawing's event (bursts, the
    shape of D): (mossy excitation from bursting granule cells, from the
    others, feedforward inhibition or None, thorny, rheobase in units).
    Mossy excitation and feedforward inhibition reach thorny cells only;
    the feedforward inhibition counts every active input."""
    has_types = bool(s["athorny"])
    thorny = thorny_cells(n_ca3, s["athorny"], seed)
    mask = thorny.float()[None, :]
    f = ach_at(s, "study")
    exc, single = mossy_excitation(mossy, D, bursts, s["mossy"] * f["mossy"], mask)
    ffi = None
    if s["ffi"] is not None:
        ffi = feedforward_inhibition(mossy_counts(mossy, D) * mask, s["ffi"] * f["ffi"],
                                     s["spread"], thorny if has_types else None)
    theta = cell_thresholds(s["theta"], thorny, s["athorny_theta"] if has_types else None,
                            s["theta_spread"], seed)
    return exc, single, ffi, thorny, theta


def make_cells(s, theta, thorny, phase="recall"):
    """The Cells of one list or a batch of lists under setting s, at study or
    at recall. In the encoding state the athorny burst frequency is scaled
    and thorny cells gain an onset burst (revision of change 18); noburst
    removes the athorny burst. Thresholds are not changed."""
    adapt = adapt_at(s, phase)
    cells = Cells(theta, thorny, types=bool(s["athorny"]),
                  athorny_inhibition=s["athorny_inhibition"], adapt=adapt, rearm=s["rearm"])
    if adapt is not None:
        # the rate rule wherever adaptation is on (change 22)
        fit = adapted_rule(adapt, s["rearm"])
        t_ = cells.thorny
        cells.fi_gain = torch.where(t_, torch.tensor(fit["thorny"]["K"]),
                                    torch.tensor(fit["athorny"]["K"]))
        cells.fi_c = torch.where(t_, torch.tensor(fit["thorny"]["c"]),
                                 torch.tensor(fit["athorny"]["c"]))
    f = ach_at(s, phase)
    athorny_hz = BURST_HZ[1] * f["athorny_burst"] * (1.0 if s["burst"] else 0.0)
    cells.burst_hz = torch.where(cells.thorny, torch.tensor(float(f["thorny_burst"])),
                                 torch.tensor(float(athorny_hz)))
    return cells


def make_fire(s, gain, k, cells):
    return Fire(gain, cells) if s["inhibition"] else Fire(cells=cells, k=k)


def batches_of(parts, size):
    """Groups per-list study inputs into batches of `size` lists, as the
    tensors study_sequence takes: dicts of exc, exc_single, ffi, act, idx,
    thorny, theta and seeds."""
    out = []
    for a in range(0, len(parts), size):
        grp = parts[a:a + size]
        ffi = None if grp[0]["ffi"] is None else torch.stack([p["ffi"] for p in grp])
        out.append({"exc": torch.stack([p["exc"] for p in grp]),
                    "exc_single": torch.stack([p["exc_single"] for p in grp]), "ffi": ffi,
                    "act": torch.stack([p["act"] for p in grp]),
                    "idx": [p["idx"] for p in grp],
                    "thorny": torch.stack([p["thorny"] for p in grp]),
                    "theta": torch.stack([p["theta"] for p in grp]),
                    "seeds": [p["seed"] for p in grp]})
    return out


def run_batches(batches, s, gain, k, name):
    """study_sequence over every batch, each list on its own recurrent
    wiring (drawn from its seed); returns per-batch outputs, the stored
    patterns as bool."""
    res = []
    for bt in batches:
        idx_l = torch.stack([i.long() for i in bt["idx"]])
        thorny = bt["thorny"]
        n = thorny.shape[1]
        C = torch.stack([recurrent_wiring(n, thorny[b] if s["athorny"] else None, s["rates"], seed)
                         for b, seed in enumerate(bt["seeds"])])
        fire = make_fire(s, phase_gain(s, gain, "study"), k,
                         make_cells(s, bt["theta"], thorny, phase="study"))
        out, last, fixed, cycle = study_sequence(bt["exc"], bt["ffi"], bt["act"], idx_l, thorny,
                                                 fire, s, C, mossy_single=bt["exc_single"],
                                                 seeds=bt["seeds"])
        res.append((out > 0, last, fixed, cycle))
        del idx_l, C
    return res


def calibrate_study_gain(batches, s, target, name, rel_tol=5e-3, start=2.0):
    """The CA3 gain at which the mean size of the stored patterns over every
    drawing comes closest to target, by bisection (activity falls as the
    gain rises). Returns (gain, mean activity, reached, outputs at that
    gain)."""
    memo = {}

    def at(g):
        # keeps the outputs of the last two gains (the bracket's ends)
        if g not in memo:
            while len(memo) >= 2:
                memo.pop(next(iter(memo)))
            memo[g] = run_batches(batches, s, g, None, name)
        return memo[g]

    def mean_at(g):
        return torch.cat([r[0].sum(dim=2).flatten() for r in at(g)]).double().mean().item()

    vals = {}

    def mean(g):
        if g not in vals:
            t0 = time.time()
            vals[g] = mean_at(g)
            print("  gain {:.6g}: {:.2f} cells ({:.0f} s)".format(g, vals[g], time.time() - t0),
                  flush=True)
        return vals[g]

    # Activity at low gains is the largest there is (every cell can run
    # away), and evaluating it is slow, so the bracket starts at `start`
    # and widens upwards; a target no gain reaches shows as an activity far
    # from it.
    lo, hi = 0.0, start
    while mean(hi) > target:
        lo, hi = hi, hi * 2.0
        if hi > 1e4:
            # Cells that fire before the inhibition arrives and do not
            # update again in the window keep firing whatever the gain: the
            # target cannot be reached, which is reported.
            return hi, mean(hi), False, at(hi)
    while hi - lo > rel_tol * hi:
        if lo == 0.0 and hi < start / 4096 and mean(0.0) <= target:
            # Even without inhibition activity stays at or below the target:
            # no gain reaches it, so the gain is 0 (item 2), reported as
            # reached only if activity is within one cell of the target.
            # (Activity without inhibition is slow to compute, so it is
            # checked only once the bisection has come down near 0.)
            return 0.0, mean(0.0), abs(mean(0.0) - target) <= 1.0, at(0.0)
        mid = 0.5 * (lo + hi)
        if mean(mid) > target:
            lo = mid
        else:
            hi = mid
    best = min((lo, hi), key=lambda g: abs(mean(g) - target))
    return best, mean(best), abs(mean(best) - target) <= 1.0, at(best)


def study_log(res, batches):
    """Stored-pattern statistics over study_sequence outputs: sizes, the
    share of stored cells that are athorny, rounds, fixed points."""
    cells = torch.cat([r[0].sum(dim=2).flatten() for r in res]).float()
    athorny = sum(int((r[0] * (~b["thorny"]).float()[:, None, :]).sum().item())
                  for r, b in zip(res, batches))
    total = sum(int(r[0].sum().item()) for r in res)
    rounds = torch.cat([r[1].flatten() for r in res]).float()
    return {"mean_cells": cells.mean().item(), "cells_sd": cells.std().item(),
            "cells_min": cells.min().item(), "cells_max": cells.max().item(),
            "empty": int((cells == 0).sum().item()),
            "stored_athorny_share": athorny / max(total, 1),
            "study_last_change_mean": rounds.mean().item(),
            "study_without_fixed_point": int(sum((~r[2]).sum().item() for r in res)),
            "study_alternating": int(sum(r[3].sum().item() for r in res))}

# ---------------------------------------------------------------- DG and the mossy fibres

def dg_kwta(drive, k):
    """DG without the record: the k most driven granule cells, from the
    fixed weights alone. Each drawing's response depends on nothing else."""
    return modules.kwta(drive, k)


def dg_inhibition(drive, gain):
    """DG under feedback inhibition, threshold 0, the inhibition levelling
    off at 4% of granule cells active (Braganza and colleagues 2020)."""
    return feedback_inhibition(drive, gain, DG_THETA, cap=dg_cap(drive.shape[1]))


def dg_record(drive, gain, gamma):
    """DG under feedback inhibition with AHA's record restored (the
    knockout ko_record): drawing after drawing, each granule cell's drive is
    multiplied by 1 - its inhibition, a cell that fires is fully inhibited,
    and the inhibition decays by gamma with every later drawing (as
    StreamDG and dgrecall.end_of_study_record do it). drive (d, n) or (B,
    d, n). Returns (patterns, the record's mask at the end of study, (n,) or
    (B, n)); at test the mask stays frozen, as in E9."""
    one = drive.dim() == 2
    D = drive[None] if one else drive
    B, d, n = D.shape
    cap = dg_cap(n)
    inh = torch.zeros(B, n)
    out = torch.zeros(B, d, n)
    for i in range(d):
        s_i = feedback_inhibition(D[:, i].float() * (1.0 - inh), gain, DG_THETA, cap=cap)
        out[:, i] = s_i
        inh = gamma * torch.maximum(inh, s_i)
    mask = 1.0 - inh
    return (out[0], mask[0]) if one else (out, mask)


def dg_responses(s, drive_study, drive_test, gains, cfg):
    """DG's patterns at study and test under setting s: feedback inhibition
    saturating at 4% (fix 2) without the record (fix 1), with the record
    (ko_record; frozen at test), or E9's k-winners rule (ko_inhibition)."""
    if not s["inhibition"]:
        return dg_kwta(drive_study, cfg["dg_k"]), dg_kwta(drive_test, cfg["dg_k"])
    if s["record"]:
        g = gains["dg_record"]["gain"]
        study, mask = dg_record(drive_study, g, cfg["dg_gamma"])
        return study, dg_inhibition(drive_test * mask[None, :], g)
    g = gains["dg"]["gain"]
    return dg_inhibition(drive_study, g), dg_inhibition(drive_test, g)


def granule_bursts(n_events, n_dg, seed, phase):
    """Which granule cells burst in each event, (n_events, n_dg) bool, at
    random from the list's seed with probability 0.65 (fifth amendment,
    change 16; Pernia-Andrade and Jonas 2014): drawn for every cell, so a
    cell's draw does not depend on which cells a condition makes active.
    phase is "study" or "test" (separate events)."""
    g = ca3space.generator("e10 granule bursts", phase, seed)
    return torch.rand(n_events, n_dg, generator=g) < GRANULE_BURST_SHARE


def mossy_excitation(mossy, D, bursts, strength, mask):
    """Mossy excitation in units from the active granule cells of D that
    burst and from those that fire singly, each (items, n_ca3), times mask
    (thorny cells only)."""
    on = D.detach().cpu() > 0
    burst = dr.mossy_units(mossy, mossy.drive((on & bursts).float()) * mask, strength)
    single = dr.mossy_units(mossy, mossy.drive((on & ~bursts).float()) * mask, strength)
    return burst, single


def mossy_counts(mossy, D, block=256):
    """How many active granule cells contact each CA3 cell, (items, n_ca3)."""
    D = (D.detach().cpu() > 0).float()
    out = torch.empty(D.shape[0], mossy.n_ca3)
    for start in range(0, mossy.n_ca3, block):
        stop = min(start + block, mossy.n_ca3)
        out[:, start:stop] = D[:, mossy.idx[start:stop]].sum(dim=2)
    return out


def thorny_cells(n_ca3, athorny_share, seed):
    """Which CA3 pyramidal cells are thorny (True) and which athorny, fixed
    by the list's seed: half_up(athorny_share x n_ca3) cells, chosen at
    random, are athorny. Thorny cells receive mossy input on their thorny
    excrescences; athorny cells receive none (Hunt and colleagues 2018;
    Zheng and colleagues 2026 count 24% with no or minimal mossy input)."""
    thorny = torch.ones(n_ca3, dtype=torch.bool)
    if athorny_share:
        g = ca3space.generator("e10 athorny", seed)
        n_a = rc.half_up(athorny_share * n_ca3)
        thorny[torch.randperm(n_ca3, generator=g)[:n_a]] = False
    return thorny


def feedforward_inhibition(counts, ffi_units, spread, thorny=None):
    """Mossy feedforward inhibition onto each CA3 cell, in units (positive
    numbers, subtracted from the excitation).

    even: every cell the inhibition reaches receives ffi_units for each
    active mossy input such a cell receives on average for this item
    (total active mossy synapses over those cells). local: each cell
    receives ffi_units for each of its own active mossy inputs. With
    thorny given (fix 7), the inhibition reaches thorny cells only
    (Zheng and colleagues 2026) and athorny cells receive none.
    """
    if thorny is None:
        thorny = torch.ones(counts.shape[1], dtype=torch.bool)
    mask = thorny.float()[None, :]
    if spread == "even":
        per_cell = (counts * mask).sum(dim=1, keepdim=True) / mask.sum().clamp_min(1)
        return ffi_units * per_cell * mask
    if spread == "local":
        return ffi_units * counts * mask
    raise ValueError("spread must be even or local")


# ---------------------------------------------------------------- attractor dynamics

def overlap_ratio(P, keep=None):
    """Change 24: the mean number of cells two patterns share, over every pair
    of patterns, over the mean of k_i k_j / N, the number expected if every
    cell were equally likely to join. P (d, n) bool. NaN with fewer than two
    patterns or no expected overlap."""
    P = (P > 0).float()
    d, n = P.shape
    if d < 2:
        return float("nan")
    k = P.sum(dim=1)
    S = P @ P.T
    up = torch.triu(torch.ones(d, d, dtype=torch.bool), diagonal=1)
    expected = (k[:, None] * k[None, :])[up].double().mean().item() / n
    return S[up].double().mean().item() / expected if expected > 0 else float("nan")


def top_share(P, share=0.06):
    """Change 24: the share of all memberships held by the `share` of cells
    with the most memberships."""
    m = (P > 0).float().sum(dim=0)
    total = m.sum().item()
    k = int(round(share * P.shape[1]))
    return m.sort(descending=True).values[:k].sum().item() / total if total else float("nan")


def symmetric_overlap(A, B):
    """|A and B| / max(|A|, |B|) for paired rows of 0/1 states; 0 when both
    are empty. At least one half only if at least half of each is shared."""
    A, B = (A > 0).float(), (B > 0).float()
    inter = (A * B).sum(dim=1)
    size = torch.maximum(A.sum(dim=1), B.sum(dim=1))
    return torch.where(size > 0, inter / size.clamp_min(1), torch.zeros_like(inter))


def best_overlap(states, stored):
    """Logged check: the largest symmetric overlap of each state with any
    stored pattern (a list lookup, never used to answer)."""
    A, S = (states > 0).float(), (stored > 0).float()
    inter = A @ S.T
    size = torch.maximum(A.sum(dim=1, keepdim=True), S.sum(dim=1)[None, :])
    ov = torch.where(size > 0, inter / size.clamp_min(1), torch.zeros_like(inter))
    return ov.max(dim=1).values if ov.shape[1] else torch.zeros(A.shape[0])


# ---------------------------------------------------------------- CA1

class CA1Quiet(rc.CA1Sparse):
    """CA1Sparse, except that a CA1 cell with no input from CA3 does not
    fire: CA3 can now fall silent, and k-winners-take-all would otherwise
    pick CA1 cells by their random tie-breaking alone.

    Fix 5, direct entorhinal input at recall. With `coincident` set (rows of
    0/1, one per CA3 state, marking the CA1 cells whose EC3 input from the
    test drawing reaches the plateau rule CA1 uses at study) and
    `plateau_gain` g, a cell with both CA3 input and that EC3 input has its
    CA3 drive multiplied by g: plateaus need coincident CA3 and EC3 input
    and raise a cell's firing by about 30% (Bittner and colleagues 2015;
    Takahashi and Magee 2009). EC3 input alone does not fire a CA1
    pyramidal cell (Takahashi and Magee 2009), so a cell with no CA3 input
    stays silent whatever its EC3 input. The drive is rounded to 1e-3 and
    ties are ordered by a jitter below 0.01, under the smallest gap between
    distinct drives (0.1 at g = 1.3), so the jitter only orders ties.

    The same connections and plasticity draws as CA1Sparse; the connection
    mask is drawn in blocks of rows from the same generator, which gives
    the same numbers without a full-size array of uniforms."""

    def __init__(self, n_in, ec_dim, units, plateau_share=0.005, connect=0.6, gate=0.5,
                 seed=0, plateau_source="ec3", ec3_baseline=None, block=1024):
        self.plateau_source = plateau_source
        self.ec3_baseline = (None if ec3_baseline is None
                             else ec3_baseline.detach().float().cpu().flatten())
        self.n_in, self.ec_dim, self.units = n_in, ec_dim, units
        self.plateau_share, self.connect, self.gate, self.seed = plateau_share, connect, gate, seed
        self.m = max(1, int(round(plateau_share * units)))
        g = torch.Generator().manual_seed(self._derive("connect"))
        self.C = torch.cat([torch.rand(min(block, units - a), n_in, generator=g) < connect
                            for a in range(0, units, block)])
        self.W = torch.zeros(units, n_in)
        self.generator = torch.Generator().manual_seed(self._derive("plasticity"))
        self.T = torch.zeros(0, units)
        self.E = torch.zeros(0, ec_dim)

    coincident = None
    plateau_gain = None
    block_rows = 128

    def respond(self, X):
        """CA1's active cells for each CA3 state, computed in blocks of rows
        (the jitter is drawn row block after row block from the same
        generator, which gives the same numbers as one draw)."""
        X = (X.detach().cpu() > 0).float()
        if self.coincident is not None and self.plateau_gain:
            if self.coincident.shape != (X.shape[0], self.units):
                raise ValueError("coincident EC3 input needs one row per CA3 state")
        out = torch.empty(X.shape[0], self.units)
        for a in range(0, X.shape[0], self.block_rows):
            b = min(a + self.block_rows, X.shape[0])
            out[a:b] = self._respond_rows(X[a:b], a, b)
        return out

    def _respond_rows(self, X, a, b):
        if X.shape[0] == 1:
            # One state: sum the weight columns of its active cells (the
            # weights are 0 or 1, so the sums equal X @ W.T exactly).
            h = self.W[:, X[0].nonzero().flatten()].sum(dim=1, keepdim=True).T
        else:
            h = X @ self.W.T
        if self.coincident is None or not self.plateau_gain:
            jitter = 0.5 * torch.rand(h.shape, generator=self.generator)
            return modules.kwta(h + jitter, self.m) * (h > 0).float()
        boost = 1.0 + (self.plateau_gain - 1.0) * (self.coincident[a:b] > 0).float()
        drive = torch.round(h.double() * boost.double() * 1000.0) / 1000.0
        jitter = 0.01 * torch.rand(h.shape, generator=self.generator)
        return modules.kwta((drive + jitter.double()).float(), self.m) * (h > 0).float()


class CA1Partial(CA1Quiet):
    """CA1 with a share of its cells removed before study (Case BR's CA1
    lesion), built from the intact CA1 of the same list. The surviving
    cells keep their connections from CA3, their plateaus (the intact
    CA1's, handed in) and the intact share of active cells, so that 0.5% of
    the survivors fire."""

    def __init__(self, intact, alive):
        self.plateau_source, self.ec3_baseline = intact.plateau_source, intact.ec3_baseline
        self.n_in, self.ec_dim = intact.n_in, intact.ec_dim
        self.plateau_share, self.connect = intact.plateau_share, intact.connect
        self.gate, self.seed = intact.gate, intact.seed
        self.alive = alive.clone()
        self.units = int(alive.sum().item())
        self.m = max(1, int(round(self.plateau_share * self.units)))
        self.C = intact.C[alive]
        self.W = torch.zeros(self.units, self.n_in)
        self.generator = torch.Generator().manual_seed(self._derive("plasticity", "partial"))
        self.T = torch.zeros(0, self.units)
        self.E = torch.zeros(0, self.ec_dim)
        self.given_plateaus = None
        self.coincident, self.plateau_gain = None, None

    def plateaus(self, E):
        if self.given_plateaus is not None and self.given_plateaus.shape[0] == E.shape[0]:
            return self.given_plateaus
        raise ValueError("CA1Partial takes the intact CA1's plateaus, restricted to survivors")


def thin(connections, keep, seed, block=256):
    """bh.thin, with the random ranks drawn in blocks of rows from the same
    generator (the same numbers, without a full-size array of uniforms)."""
    C = connections.bool()
    g = ca3space.generator("e8 thin", seed)
    out = torch.zeros_like(C)
    for a in range(0, C.shape[0], block):
        rank = torch.rand(min(block, C.shape[0] - a), C.shape[1], generator=g)
        rows = C[a:a + rank.shape[0]]
        rank[~rows] = 2.0
        for i in range(rank.shape[0]):
            n_keep = int(math.floor(keep * rows[i].sum().item() + 0.5))
            out[a + i, rank[i].argsort()[:n_keep]] = True
    return out


def pp_patterns(connections, codes, k, block=256):
    """bh.pp_patterns (CA3 patterns without DG: k-WTA of the perforant
    drive through every connected synapse at equal weight), with the
    drive computed for blocks of CA3 cells."""
    drive = torch.empty(codes.shape[0], connections.shape[0])
    for a in range(0, connections.shape[0], block):
        drive[:, a:a + block] = codes @ connections[a:a + block].float().T
    return modules.kwta(drive, k)


def release_memory():
    """Hands freed memory back to the system (macOS keeps freed pages in
    its allocator otherwise, and resident memory only grows)."""
    import gc
    import sys
    gc.collect()
    if sys.platform == "darwin":
        import ctypes
        try:
            ctypes.CDLL("libc.dylib").malloc_zone_pressure_relief(None, 0)
        except (OSError, AttributeError):
            pass


def ca1_survivors(units, loss, seed):
    """Which CA1 cells survive a lesion of `loss` of them, fixed by the seed."""
    g = ca3space.generator("e10 ca1 loss", seed)
    n_lost = rc.half_up(loss * units)
    alive = torch.ones(units, dtype=torch.bool)
    alive[torch.randperm(units, generator=g)[:n_lost]] = False
    return alive


# ---------------------------------------------------------------- one list's shared parts

def plateau_source(cfg, in_dim, seed, baseline):
    """CA1's EC3 plateau rule for one list (the same projection and plateau
    cells as CA1Sparse), without CA1's CA3 synapses, which plateaus do not
    use."""
    p = rc.CA1Sparse.__new__(rc.CA1Sparse)
    p.plateau_source = "ec3"
    p.ec3_baseline = None if baseline is None else baseline.detach().float().cpu().flatten()
    p.n_in, p.ec_dim, p.units = cfg["ca3_units"], in_dim, cfg["ca1_units"]
    p.plateau_share, p.connect, p.gate, p.seed = (cfg["ca1_plateau_share"], cfg["ca1_connect"],
                                                  cfg["ca1_gate"], seed)
    p.m = max(1, int(round(p.plateau_share * p.units)))
    return p


class Shared():
    """What every E10 condition of one list shares: DG's drive (the fixed
    EC-to-DG weights, as in E8b to E9), the mossy fibres, the perforant
    wiring, CA1's plateaus, which CA1 cells a partial lesion spares and
    which granule cells burst in each event."""

    def __init__(self, study_codes, test_codes, seed, cfg, baseline):
        in_dim = study_codes.shape[1]
        self.study_codes, self.test_codes = study_codes, test_codes
        if LAYER2 is None:
            self.l2_study, self.l2_test = study_codes, test_codes
        else:
            self.l2_study, self.l2_test = LAYER2(study_codes, seed), LAYER2(test_codes, seed)
        l2_dim = self.l2_study.shape[1]
        dg = rc.StreamDG(l2_dim, cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                         cfg["dg_knockout"], seed=seed)
        self.drive_study = dg.drive(self.l2_study)
        self.drive_test = dg.drive(self.l2_test)
        self.mossy = rc.MossyFibres(cfg["dg_units"], cfg["ca3_units"], cfg["mossy_in_degree"],
                                    seed)
        self.C = rc.wire_perforant(cfg["ca3_units"], l2_dim, seed)
        self.pp_idx = perforant_inputs_of(self.C)
        if cfg["pp_presynaptic"] != "positive":
            raise ValueError("study_sequence counts EC units with a positive code as active")
        both = plateau_source(cfg, in_dim, seed, baseline).plateaus(
            torch.cat([study_codes, test_codes.float()]))
        n = study_codes.shape[0]
        self.plateaus, self.test_plateaus = both[:n], both[n:]
        self.alive = ca1_survivors(cfg["ca1_units"], CA1_LOSS, seed)
        self.seed, self.n_ca3 = seed, cfg["ca3_units"]
        # which granule cells burst in each study and test event (change 16)
        self.bursts_study = granule_bursts(study_codes.shape[0], cfg["dg_units"], seed, "study")
        self.bursts_test = granule_bursts(test_codes.shape[0], cfg["dg_units"], seed, "test")
        self.vc = (F.normalize(test_codes, dim=1) @ F.normalize(study_codes, dim=1).T).max(
            dim=1).values


class Study():
    """One study of a list under one study key: DG's patterns at study and
    test, the recurrent wiring, the stored CA3 patterns (drawing after
    drawing, study_sequence), and the mossy drive at test."""

    def __init__(self, shared, condition, cfg, gains, keep_weights=False):
        s = SETTINGS[condition]
        n_ca3 = cfg["ca3_units"]
        self.mossy_fibres = shared.mossy
        self.k = target_count(s["target"], n_ca3)
        self.inhibition = s["inhibition"]
        self.has_types = bool(s["athorny"])
        self.naive = s["naive"]
        self.facilitation = s["facilitation"]
        self.dg_study, self.dg_test = dg_responses(s, shared.drive_study, shared.drive_test,
                                                   gains, cfg)
        exc, single, ffi, self.thorny, self.theta = study_parts(
            s, n_ca3, shared.mossy, self.dg_study, shared.seed, shared.bursts_study)
        # sparse wiring at each type pair's measured rate (fix 7; change 15)
        self.S = recurrent_scale(n_ca3, self.thorny if self.has_types else None, s["rates"],
                                 shared.seed)
        self.g_ca3 = gains["ca3"][gain_name(condition)]["gain"] if self.inhibition else None
        self.cells = make_cells(s, self.theta, self.thorny)
        self.gains = gains
        act = (shared.l2_study.detach().float().cpu() > 0)
        batch_cells = make_cells(s, self.theta[None], self.thorny[None], phase="study")
        res = study_sequence(exc[None], None if ffi is None else ffi[None], act[None],
                             shared.pp_idx.long()[None], self.thorny[None],
                             make_fire(s, phase_gain(s, self.g_ca3, "study"), self.k,
                                       batch_cells), s,
                             (self.S > 0)[None], mossy_single=single[None],
                             seeds=[shared.seed], keep=keep_weights)
        if keep_weights:
            self.final_weights = {"rec": res[4]["rec"][0], "pp": res[4]["pp"][0]}
        self.stored = (res[0][0] > 0).float()
        # the synapses the study left potentiated (change 21); recall reads them
        self.potentiated = potentiated_set(self.stored > 0, act, self.S > 0,
                                           shared.pp_idx.long(), s, shared.seed)
        self.potentiated["idx"] = shared.pp_idx.long()
        self.study_log = {"study_last_change_mean": res[1].float().mean().item(),
                          "study_without_fixed_point": int((~res[2]).sum().item()),
                          "study_alternating": int(res[3].sum().item())}
        mask = self.thorny.float()[None, :]
        self.mossy_raw = shared.mossy.drive(self.dg_test) * mask
        # the test events' mossy excitation from bursting and single-spike
        # granule cells (change 16)
        self.mossy_burst, self.mossy_single = mossy_excitation(
            shared.mossy, self.dg_test, shared.bursts_test, s["mossy"], mask)
        self.mossy_count = mossy_counts(shared.mossy, self.dg_test) * mask
        self.dg_pattern = modules.kwta(self.mossy_raw, self.k)

    def dg_paired_overlap(self, paired):
        """Logged only: the share of each test item's DG cells that its
        paired studied drawing's DG pattern also has (-1 for foils)."""
        out = torch.full((len(paired),), -1.0)
        has = paired >= 0
        D, S = (self.dg_test > 0).float(), (self.dg_study > 0).float()
        out[has] = (D[has] * S[paired[has]]).sum(dim=1) / D[has].sum(dim=1).clamp_min(1)
        return out

    def lite(self):
        """What recall without DG needs: the activity target and the firing
        rule (nothing arrives through the mossy fibres)."""
        return argparse.Namespace(k=self.k, g_ca3=self.g_ca3, theta=self.theta,
                                  inhibition=self.inhibition, mossy_fibres=None,
                                  mossy_raw=None, mossy_burst=None, mossy_single=None,
                                  mossy_count=None, dg_pattern=None,
                                  thorny=self.thorny, has_types=self.has_types,
                                  naive=self.naive, S=self.S,
                                  facilitation=None, cells=self.cells, gains=self.gains)

    def log(self):
        size = (self.stored > 0).sum(dim=1).float()
        P = self.stored > 0
        d = P.shape[0]
        first, final = P[:min(32, d)], P[-min(32, d):]
        conn_rec, conn_pp = (self.S > 0), self.potentiated["pp_set"]
        dg = (self.dg_study > 0).sum(dim=1).float()
        athorny = ((self.stored > 0) & ~self.thorny[None, :]).sum().item()
        return {"stored_cells_sd": size.std().item(),
                "overlap_ratio": overlap_ratio(P), "overlap_ratio_first": overlap_ratio(first),
                "overlap_ratio_last": overlap_ratio(final), "top6_share": top_share(P),
                "potentiated_recurrent_share": (self.potentiated["rec_set"].sum().item()
                                                / conn_rec.sum().item()),
                "potentiated_perforant_share": (self.potentiated["pp_set"].sum().item()
                                                / conn_pp.numel()),
                "stored_cells_mean": size.mean().item(), "stored_cells_min": size.min().item(),
                "stored_cells_max": size.max().item(), "stored_empty": int((size == 0).sum()),
                "dg_cells_mean": dg.mean().item(), "dg_cells_min": dg.min().item(),
                "dg_cells_max": dg.max().item(),
                "dg_above_saturation": int((dg > dg_cap(self.dg_study.shape[1])).sum()),
                "athorny_cells": int((~self.thorny).sum()),
                "stored_athorny_cells": int(athorny),
                "stored_cells_total": int((self.stored > 0).sum().item()),
                "ca3_cells": int(self.thorny.numel()), **self.study_log}


class Memory():
    """One study list stored in the scaled hippocampus: CA3's clipped binary
    recurrent synapses on the connected pairs of its wiring (scale), the
    one-shot perforant path (with the given connections) and CA1 by BTSP
    (CA1Quiet), with an optional partial CA1. potentiated (potentiated_set's
    output with "idx") gives the synapses that switched at study (change 21),
    as the share each is expressed; without it every eligible synapse is
    potentiated (E9)."""

    def __init__(self, study_codes, stored, C, seed, baseline, cfg, shared, k, partial=False,
                 scale=None, potentiated=None):
        n, in_dim = cfg["ca3_units"], study_codes.shape[1]
        l2_study = shared.l2_study if shared is not None else study_codes
        l2_dim = l2_study.shape[1]
        self.cfg, self.stored, self.S = cfg, stored, scale
        self.pp = rc.Perforant(l2_dim, n, k, "willshaw", seed=seed,
                               presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                               emax=cfg["pp_emax"], connections=C)
        self.ca3 = modules.CA3(n, n_iter=cfg["ca3_iters"], k=k, start="cue")
        self.ca3.train(stored, "willshaw")
        if scale is not None:
            # a potentiated pair carries its connected weight; unconnected
            # pairs cannot potentiate (change 15; the diagonal stays zero)
            self.ca3.W = self.ca3.W * scale
        self.pp.store(l2_study, stored)
        if potentiated is not None:
            rec = potentiated["rec"]
            self.ca3.W = rec if scale is None else rec * scale
            W = torch.zeros(n, l2_dim)
            W.scatter_(1, potentiated["idx"], potentiated["pp"])
            self.pp.W = W * self.pp.C.float()
        args = (n, in_dim, cfg["ca1_units"], cfg["ca1_plateau_share"], cfg["ca1_connect"],
                cfg["ca1_gate"])
        self.ca1 = CA1Quiet(*args, seed=seed, ec3_baseline=baseline)
        self.ca1.given_plateaus = shared.plateaus
        self.ca1.store(stored > 0, study_codes)
        self.ca1.given_plateaus = None
        self.ca1_state = self.ca1.generator.get_state()
        self.ca1p = None
        if partial:
            self.ca1p = CA1Partial(self.ca1, shared.alive)
            self.ca1p.given_plateaus = shared.plateaus[:, shared.alive]
            self.ca1p.store(stored > 0, study_codes)
            self.ca1p_state = self.ca1p.generator.get_state()

    def returned(self, state, coincident=None, gain=None):
        """The EC code CA1 returns for CA3 states; with fix 5, the test
        drawings' EC3 plateau cells (one row per state) and the gain."""
        self.ca1.generator.set_state(self.ca1_state)
        self.ca1.coincident, self.ca1.plateau_gain = coincident, gain
        try:
            return self.ca1(state)
        finally:
            self.ca1.coincident, self.ca1.plateau_gain = None, None

    def returned_partial(self, state, coincident=None, gain=None):
        self.ca1p.generator.set_state(self.ca1p_state)
        self.ca1p.coincident, self.ca1p.plateau_gain = coincident, gain
        try:
            return self.ca1p(state)
        finally:
            self.ca1p.coincident, self.ca1p.plateau_gain = None, None

    def no_ca3(self, shared, codes):
        return bh.cosine_rows(codes, self.ca1.reinstate(shared.test_plateaus))


# ---------------------------------------------------------------- recall

def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
    """CA3's starting state, final state under input, and (under feedback
    inhibition) the state left after the inputs are withdrawn, for one arm
    under one condition, each as 0/1 (firing or not). Time-stepped dynamics
    over the recall window, then over the withdrawal window (fourth
    amendment). Items are run in blocks of rows, which gives the same
    numbers with less memory. Returns (start, final, after or None,
    dynamics)."""
    s = SETTINGS[condition]
    # the encoding state at recall, under ach_recall only (change 18); the
    # study's mossy excitation is stored at recall strength
    f = ach_at(s, "recall")
    # E12: the perforant input comes from layer II's code when one is given
    pp_all = perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"],
                             s["pp_ltp"]) * f["pp"]
    with_dg = arm != "no_dg"
    exc_all = study.mossy_burst * f["mossy"] if with_dg else None
    single_all = study.mossy_single * f["mossy"] if with_dg else None
    ffi_all = None
    if with_dg and s["ffi"] is not None:
        ffi_all = feedforward_inhibition(study.mossy_count, s["ffi"] * f["ffi"], s["spread"],
                                         study.thorny if study.has_types else None)
    fire = recall_fire(condition, study)
    rec = DenseRecurrent(W * f["rec"] if f["rec"] != 1.0 else W, chunk=2048)
    parts = []
    for a in range(0, pp_all.shape[0], block):
        rows = slice(a, a + block)
        pp_in = pp_all[rows]
        exc = None if exc_all is None else exc_all[rows]
        single = None if single_all is None else single_all[rows]
        ffi = None if ffi_all is None else ffi_all[rows]
        st0 = fire.start(pp_in)
        start = (fire.rates(st0.V) > 0).float()
        st, last, fixed, fired = step_dynamics(
            st0, pp_in, rec, fire, steps_of(RECALL_WINDOW_MS), mossy=exc,
            facilitation=study.facilitation, ffi=ffi, ffi_from=steps_of(FFI_DELAY_MS),
            mossy_single=single)
        # the final state: the cells that spike within the recall window
        part = {"start": start, "final": fired.float(), "rounds": last, "fixed": fixed,
                "w_end": (st.w * fired).sum(dim=1) / fired.sum(dim=1).clamp_min(1)}
        if s["inhibition"]:
            # Withdrawal: the item's inputs stop; the feedforward inhibition
            # the granule cells recruited lasts its measured duration.
            # Sustained: the cells that spike in the theta half-cycle after
            # it has ended.
            until = steps_of(FFI_DURATION_MS)
            _, a_last, a_fixed, held = step_dynamics(
                st, torch.zeros_like(pp_in), rec, fire, steps_of(WITHDRAWAL_WINDOW_MS), ffi=ffi,
                ffi_from=0, ffi_until=until, count_from=until)
            part.update({"after": held.float(), "after_rounds": a_last, "after_fixed": a_fixed})
        parts.append(part)
        del st0, st
    cat = {k: torch.cat([p[k] for p in parts]) for k in parts[0]}
    dyn = {"rounds": cat["rounds"], "fixed": cat["fixed"],
           "cycle": torch.zeros_like(cat["fixed"]), "w_end": cat["w_end"]}
    if not s["inhibition"]:
        # under the k-winners rule at most k cells fire in a step, so
        # self-sustained activity is not defined
        return cat["start"], cat["final"], None, dyn
    dyn.update({"after_rounds": cat["after_rounds"], "after_fixed": cat["after_fixed"]})
    return cat["start"], cat["final"], cat["after"], dyn


def describe(start, final, after, dyn, mem, study, paired, arm):
    """Per item, logged only (never used to answer): starting, final and
    sustained activity; rounds; fixed points and alternations; E8b's exact
    landing on stored patterns; the symmetric overlap with the paired
    studied drawing's pattern (H1) and the largest with any stored pattern;
    the final state's share in DG's own pattern."""
    A = (final > 0).float()
    d = rc.ca3_description(start, final, mem.stored, paired)
    d["final_cells"] = A.sum(dim=1).int().tolist()
    d["nearest_overlap"] = rc.nearest_overlap(final, mem.stored).tolist()
    d["cue_support"] = rc.self_support(mem.ca3.W, start).tolist()
    own = torch.full((len(paired),), -1.0)
    has = paired >= 0
    if has.any():
        own[has] = symmetric_overlap(final[has], mem.stored[paired[has]])
    d["paired_overlap"] = own.tolist()
    d["best_overlap"] = best_overlap(final, mem.stored).tolist()
    if getattr(study, "has_types", False):
        d["athorny_final"] = (A * (~study.thorny).float()[None, :]).sum(dim=1).int().tolist()
    d["rounds"] = dyn["rounds"].tolist()
    d["fixed"] = dyn["fixed"].int().tolist()
    d["cycle"] = dyn["cycle"].int().tolist()
    # logged only: mean adaptation of the final state's cells at the end of
    # the recall window (tenth amendment)
    d["w_final_mean"] = dyn["w_end"].tolist()
    if after is not None:
        cells = (after > 0).sum(dim=1).float()
        d["sustained_cells"] = cells.int().tolist()
        d["sustained_share"] = (cells / study.k).tolist()
        d["after_rounds"] = dyn["after_rounds"].tolist()
        d["after_fixed"] = dyn["after_fixed"].int().tolist()
    if arm == "no_dg":
        d["dg_follow"] = [-1.0] * final.shape[0]
    else:
        d["dg_follow"] = ((A * study.dg_pattern).sum(dim=1) / A.sum(dim=1).clamp_min(1)).tolist()
    return d


def signals_for(mem, codes, start, final, arm, coincident=None, gain=None):
    zeros = torch.zeros(codes.shape[0])
    sig = {"r1": bh.cosine_rows(codes, mem.returned(final, coincident, gain))}
    if arm in RECURRENT_ARMS:
        sig["r2"] = rc.self_support(mem.ca3.W, final)
        sig["r3"] = st.start_support(mem.ca3.W, start)
        sig["r3s"] = rc.self_support(mem.ca3.W, start)
    else:
        for r in ("r2", "r3", "r3s"):
            sig[r] = zeros.clone()
    return sig


def recall_arms(mem, codes, condition, study, shared, arms, paired):
    """{arm: signals}, {arm: CA3 log} for the arms one memory serves."""
    sig, log = {r: {} for r in READOUTS}, {}
    gain = SETTINGS[condition]["plateau_gain"]
    # Fix 5: the CA1 cells whose EC3 input from each test drawing reaches
    # the plateau rule (the same projection and rule as at study).
    coincident = shared.test_plateaus if gain else None
    for arm in arms:
        if arm == "no_ca3":
            r1 = mem.no_ca3(shared, codes)
            sig["r1"][arm] = r1
            for r in ("r2", "r3", "r3s"):
                sig[r][arm] = torch.zeros(codes.shape[0])
            continue
        if arm == "vc_baseline":
            for r in READOUTS:
                sig[r][arm] = shared.vc.clone()
            continue
        if arm == "ca1_partial":
            continue
        s_c = SETTINGS[condition]
        if arm == "no_recurrent":
            W = torch.zeros_like(mem.ca3.W)
        else:
            W = recurrent_weights(mem.ca3.W, mem.S, s_c["naive"], s_c["rec_ltp"])
        start, final, after, dyn = recall(mem, codes, condition, study, arm, W,
                                          pp_codes=shared.l2_test)
        s = signals_for(mem, codes, start, final, arm, coincident, gain)
        for r in READOUTS:
            sig[r][arm] = s[r]
        log[arm] = describe(start, final, after, dyn, mem, study, paired, arm)
        if arm == "intact" and "ca1_partial" in arms and mem.ca1p is not None:
            part = coincident[:, shared.alive] if gain else None
            sig["r1"]["ca1_partial"] = bh.cosine_rows(
                codes, mem.returned_partial(final, part, gain))
            for r in ("r2", "r3", "r3s"):
                sig[r]["ca1_partial"] = s[r].clone()
    return sig, log


# ---------------------------------------------------------------- one list

def run_list(codes, lst, seed, baseline, arms, cfg, gains, close=None, conditions=CONDITIONS):
    """Every readout for every arm and condition on one list.

    The reproduction conditions come from E9's runner unchanged. Returns
    {"types", "paired", "level", "similarity", "conditions": {condition:
    {"signal", "ca3", "dg_paired_overlap", "dg_cells", "study"}}}.
    """
    study_codes = codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()])
    test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
    types, paired = lst["types"].clone(), lst["paired"].clone()
    level = torch.zeros(len(types), dtype=torch.long)
    if close is not None:
        ccodes, clevel, cpaired = close
        test = torch.cat([test, ccodes.float()])
        types = torch.cat([types, torch.full((len(clevel),), 3, dtype=types.dtype)])
        paired = torch.cat([paired, cpaired])
        level = torch.cat([level, clevel])
    out = {"types": types.tolist(), "paired": paired.tolist(), "level": level.tolist(),
           "similarity": bh.lure_similarity(test, study_codes, paired).tolist(),
           "conditions": {}}
    repro = [c for c in conditions if c in REPRO]
    if repro:
        t0 = time.time()
        e9_arms = [a for a in arms if a in rc.ARMS]
        res = dr.run_list(codes, lst, seed, baseline, e9_arms, cfg, close=close,
                          conditions=tuple(REPRO[c] for c in repro))
        for c in repro:
            cres = res["conditions"][REPRO[c]]
            out["conditions"][c] = {"signal": cres["signal"], "ca3": cres["ca3"],
                                    "dg_paired_overlap": res["dg_paired_overlap"]}
        del res
        release_memory()
        print("  {}: {:.0f} s".format(" ".join(repro), time.time() - t0), flush=True)
    new = [c for c in conditions if c in SETTINGS]
    if not new:
        return out
    shared = Shared(study_codes, test, seed, cfg, baseline)
    vc_arms = [a for a in arms if a in SHARED_ARMS]
    for c in new:
        out["conditions"][c] = {"signal": {r: {} for r in READOUTS}, "ca3": {}}
    # Conditions that share a study key share the study and its memories.
    keys, lite = {}, {}
    for c in new:
        keys.setdefault(study_key(c), []).append(c)
    for key, group in keys.items():
        t0 = time.time()
        study = Study(shared, group[0], cfg, gains)
        lite[key] = study.lite()
        for c in group:
            slot = out["conditions"][c]
            slot["dg_paired_overlap"] = bh.round_list(study.dg_paired_overlap(paired).tolist())
            slot["dg_cells"] = (study.dg_test > 0).sum(dim=1).int().tolist()
            slot["study"] = study.log()
        if vc_arms:
            mem = Memory(study_codes, study.stored, shared.C, seed, baseline, cfg, shared,
                         study.k, partial="ca1_partial" in vc_arms, scale=study.S,
                         potentiated=study.potentiated)
            for c in group:
                sig, log = recall_arms(mem, test, c, study, shared, vc_arms, paired)
                _merge(out["conditions"][c], sig, log)
            del mem
            release_memory()
        for arm in [a for a in arms if a.startswith("pp_keep")]:
            C = thin(shared.C, float(arm[len("pp_keep"):]), seed)
            mem = Memory(study_codes, study.stored, C, seed, baseline, cfg, shared, study.k,
                         scale=study.S, potentiated=study.potentiated)
            for c in group:
                sig, log = recall_arms(mem, test, c, study, shared, [arm], paired)
                _merge(out["conditions"][c], sig, log)
            del mem
            release_memory()
        del study
        release_memory()
        print("  {}: {:.0f} s".format(" ".join(group), time.time() - t0), flush=True)
    # Without DG: CA3 stores the perforant path's own patterns (E8b), the
    # top cells of the perforant drive at the condition's target count; the
    # memory depends only on that count and the recurrent connections, so
    # it is built once per pair.
    if "no_dg" in arms:
        by_k = {}
        for c in new:
            s = SETTINGS[c]
            key = (target_count(s["target"], cfg["ca3_units"]), s["athorny"], s["rates"],
                   s["event_f"], s["express"], s["pp_f"])
            by_k.setdefault(key, []).append(c)
        for (k, *_), group in by_k.items():
            stored = pp_patterns(shared.C, shared.l2_study, k)
            S0 = lite[study_key(group[0])].S
            # its patterns potentiate by the same rule (change 21)
            pot = potentiated_set(stored, shared.l2_study.detach().float().cpu() > 0, S0 > 0,
                                  shared.pp_idx.long(), SETTINGS[group[0]], seed)
            pot["idx"] = shared.pp_idx.long()
            mem = Memory(study_codes, stored, shared.C, seed, baseline, cfg, shared, k,
                         scale=S0, potentiated=pot)
            for c in group:
                sig, log = recall_arms(mem, test, c, lite[study_key(c)], shared, ["no_dg"],
                                       paired)
                _merge(out["conditions"][c], sig, log)
            del mem
            release_memory()
    return out


def _merge(slot, sig, log):
    for r in READOUTS:
        for arm, v in sig[r].items():
            slot["signal"][r][arm] = v.tolist()
    for arm, d in log.items():
        slot["ca3"][arm] = d


# ---------------------------------------------------------------- gains

def gain_drawings(split="background", seeds=range(10), load=rc.HUMAN_LOAD, per_char=1):
    """(seed, list, study codes) for the lists the gains are set on: the
    background lists of seeds 0 to 9, built as E8b to E9 build them."""
    codes = bh.Codes(bh.encode_split(split))
    lists = bh.lists_per_seed(load)
    for seed in seeds:
        for i in range(lists):
            lst = bh.build_list(codes.n_characters, load, per_char,
                                ca3space.generator("e8 list", split, load, per_char, seed, i))
            yield seed, i, codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()])


def study_names():
    """One name per study key with a firing rule to calibrate or log: the
    first condition with that study."""
    return list(dict.fromkeys(gain_name(c) for c in SETTINGS))


def calibrate_dg_record(drives, target, gamma, batch=10, rel_tol=1e-4):
    """DG's gain with the record restored (ko_record), set like DG's own:
    by bisection so that mean activity over every study drawing equals the
    target. drives: one (d, n_dg) drive per list."""

    def mean(g):
        total, count = 0.0, 0
        for a in range(0, len(drives), batch):
            D = torch.stack(drives[a:a + batch]).float()
            pats, _ = dg_record(D, g, gamma)
            total += pats.sum().item()
            count += pats.shape[0] * pats.shape[1]
            del D, pats
        return total / count

    vals = {}

    def m(g):
        if g not in vals:
            vals[g] = mean(g)
        return vals[g]

    lo, hi = 0.0, 1e-5
    while m(hi) > target:
        lo, hi = hi, hi * 2.0
    while hi - lo > rel_tol * hi:
        mid = 0.5 * (lo + hi)
        if m(mid) > target:
            lo = mid
        else:
            hi = mid
    best = min((lo, hi), key=lambda g: abs(m(g) - target))
    return best, m(best)


def ca3_gain(name, cfg, lists, gains, batch=10, settings=None):
    """CA3's feedback-inhibition gain for one study, set on the study
    drawings so that the mean stored pattern equals the target, with the
    stored-pattern statistics at that gain (for the k-winners knockout, the
    statistics only). lists: per list {"seed", "drive" (DG drive at study),
    "act" (active EC units), "idx" (perforant inputs)}. settings: in place of
    SETTINGS[name] (the circuit without the encoding state, for recall
    gains; ninth amendment)."""
    t0 = time.time()
    s = SETTINGS[name] if settings is None else settings
    n_ca3, n_dg = cfg["ca3_units"], cfg["dg_units"]
    k = target_count(s["target"], n_ca3)
    parts = []
    for l in lists:
        mossy = rc.MossyFibres(n_dg, n_ca3, cfg["mossy_in_degree"], l["seed"])
        drive = l["drive"].float()
        D, _ = dg_responses(s, drive, drive[:1], gains, cfg)
        bursts = granule_bursts(D.shape[0], n_dg, l["seed"], "study")
        exc, single, ffi, th, theta = study_parts(s, n_ca3, mossy, D, l["seed"], bursts)
        parts.append({"exc": exc, "exc_single": single, "ffi": ffi, "act": l["act"],
                      "idx": l["idx"], "thorny": th, "theta": theta, "seed": l["seed"]})
        del bursts
        del D, mossy, drive
    batches = batches_of(parts, batch)
    del parts
    print("{}: inputs ready ({:.0f} s)".format(name, time.time() - t0), flush=True)
    entry = {"target_cells": k, "theta": s["theta"], "mossy": s["mossy"],
             "athorny": s["athorny"], "naive": s["naive"], "rates": s["rates"],
             "athorny_theta": s["athorny_theta"], "record": s["record"],
             "inhibition": s["inhibition"]}
    if s["inhibition"]:
        g, act, ok, res = calibrate_study_gain(batches, s, k, name)
        entry.update({"gain": g, "reached": ok})
    else:
        res = run_batches(batches, s, None, k, name)
        entry.update({"gain": None, "reached": True})
    entry.update(study_log(res, batches))
    entry["used_by"] = [c for c in SETTINGS if gain_name(c) == name]
    entry["seconds"] = time.time() - t0
    return entry


def cmd_gains(args):
    """Sets every gain once, on the study drawings of the background lists
    (seeds 0 to 9), so that mean activity at study equals the target: DG
    first (2%, threshold 0, inhibition levelling off at 4% active; with the
    record restored for ko_record), then CA3 for each study key, with every
    drawing's pattern formed in study order by study_sequence (mossy input
    with its feedforward inhibition to each list's thorny cells, perforant
    and recurrent input on synapses as earlier drawings left them). The
    k-winners knockout has no gain; its stored patterns are logged. With
    --names only those studies are set (and written to --out), so the work
    can be split between processes and merged with --merge."""
    torch.set_num_threads(args.threads)
    if args.merge and args.update:
        # update an existing gains file with the entries of the parts
        path = Path(args.out) if args.out else GAINS
        out = json.loads(path.read_text())
        for part in args.merge:
            d = json.loads(Path(part).read_text())
            if d["dg"]["gain"] != out["dg"]["gain"]:
                raise SystemExit("the parts disagree on DG's gain")
            for key in ("ca3", "ca3_recall"):
                out.setdefault(key, {}).update(d.get(key, {}))
            out["seconds"] = max(out.get("seconds", 0.0), d["seconds"])
            out["peak_rss_gb"] = max(out.get("peak_rss_gb", 0.0), d["peak_rss_gb"])
        path.write_text(json.dumps(out, indent=1))
        print("Updated {}".format(omniglot.portable(path)))
        return out
    if args.merge:
        out = None
        for part in args.merge:
            d = json.loads(Path(part).read_text())
            if out is None:
                out = d
            else:
                if d["dg"]["gain"] != out["dg"]["gain"]:
                    raise SystemExit("the parts disagree on DG's gain")
                out["ca3"].update(d["ca3"])
                out.setdefault("ca3_recall", {}).update(d.get("ca3_recall", {}))
                out["seconds"] = max(out["seconds"], d["seconds"])
                out["peak_rss_gb"] = max(out["peak_rss_gb"], d["peak_rss_gb"])
                for k in ("dg_record",):
                    if k in d:
                        out[k] = d[k]
        missing = [n for n in study_names() if n not in out["ca3"]]
        missing += ["recall " + n for n in recall_names() if n not in out.get("ca3_recall", {})]
        if missing:
            raise SystemExit("studies not set: {}".format(" ".join(missing)))
        out["ca3"] = {n: out["ca3"][n] for n in study_names()}
        out["ca3_recall"] = {n: out["ca3_recall"][n] for n in recall_names()}
        path = Path(args.out) if args.out else GAINS
        path.write_text(json.dumps(out, indent=1))
        print("Wrote {}".format(omniglot.portable(path)))
        return out
    cfg = rc.scaled_model(args.denominator)
    start = time.time()
    n_ca3, n_dg = cfg["ca3_units"], cfg["dg_units"]
    dg_k = target_count(DG_TARGET, n_dg)
    cap = dg_cap(n_dg)
    keep = min(n_dg, 10 * dg_k)
    names = args.names or study_names()
    lists = []
    for seed, i, study in gain_drawings(seeds=range(args.seeds)):
        ls = seed * 1000 + i
        dg = rc.StreamDG(study.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"],
                         seed=ls)
        drive = dg.drive(study)
        lists.append({"seed": ls, "drive": drive,
                      "act": study.detach().float().cpu() > 0,
                      "idx": perforant_inputs_of(rc.wire_perforant(n_ca3, study.shape[1], ls))})
        print("DG drive and perforant wiring, seed {} list {} ({:.0f} s)".format(
            seed, i, time.time() - start), flush=True)
    # DG's gain from each drawing's most driven cells, as before
    tops = torch.cat([l["drive"].float().topk(keep, dim=1).values for l in lists])
    g_dg, act_dg, ok_dg = calibrate_gain(tops, dg_k, DG_THETA, cap=cap)
    counts = active_counts(tops, g_dg, DG_THETA, cap=cap).float()
    if (counts >= keep).any():
        raise SystemExit("a drawing's DG activity reached the {} cells kept".format(keep))
    del tops
    out = {"dg": {"gain": g_dg, "target_cells": dg_k, "mean_cells": act_dg, "reached": ok_dg,
                  "theta": DG_THETA, "saturation_cells": cap, "cells_sd": counts.std().item(),
                  "cells_min": counts.min().item(), "cells_max": counts.max().item(),
                  "drawings_above_saturation": int((counts > cap).sum().item())},
           "ca3": {}, "drawings": sum(l["act"].shape[0] for l in lists),
           "lists": [[l["seed"] // 1000, l["seed"] % 1000] for l in lists],
           "denominator": args.denominator}
    gains = {"dg": {"gain": g_dg}}
    if any(SETTINGS[n]["record"] for n in names):
        t0 = time.time()
        g_r, act_r = calibrate_dg_record([l["drive"] for l in lists], dg_k, cfg["dg_gamma"])
        out["dg_record"] = {"gain": g_r, "target_cells": dg_k, "mean_cells": act_r,
                            "gamma": cfg["dg_gamma"], "seconds": time.time() - t0}
        gains["dg_record"] = {"gain": g_r}
        print("dg_record", json.dumps(out["dg_record"]), flush=True)
    if args.recall:
        # recall circuits: the condition without the encoding state, with
        # adaptation (ninth and tenth amendments), set on the same drawings
        out["ca3_recall"] = {}
        for name in (args.names or recall_names()):
            out["ca3_recall"][name] = ca3_gain(name, cfg, lists, gains, args.batch,
                                               settings=recall_settings(name))
            print("recall", name, json.dumps(out["ca3_recall"][name]), flush=True)
            release_memory()
        names = []
    for name in names:
        out["ca3"][name] = ca3_gain(name, cfg, lists, gains, args.batch)
        print(name, json.dumps(out["ca3"][name]), flush=True)
        release_memory()
    out["seconds"] = time.time() - start
    out["peak_rss_gb"] = rc.peak_rss_gb()
    path = Path(args.out) if args.out else GAINS
    path.write_text(json.dumps(out, indent=1))
    print("dg", json.dumps(out["dg"]))
    print("Wrote {}".format(omniglot.portable(path)))
    return out


def load_gains(path=GAINS):
    if not Path(path).is_file():
        raise SystemExit("set the gains first: python -m trisynapsnet.eval.foundations gains")
    return json.loads(Path(path).read_text())


# ---------------------------------------------------------------- the runner

def out_paths(prefix, conditions):
    return {c: Path("{}_{}.json".format(prefix, c)) for c in conditions}


def default_prefix(args):
    return RESULTS / "e10_{}_n{}_d{}".format(args.split, args.load, args.per_char)


def empty_items(arms):
    return {"types": [], "paired": [], "level": [], "test": [], "similarity": [],
            "dg_paired_overlap": [], "dg_cells": [], "study": [],
            "signal": {r: {a: [] for a in arms} for r in READOUTS}, "ca3": {}}


def condition_arms(c, arms):
    return [a for a in arms if a in rc.ARMS] if c in REPRO else list(arms)


def add_list(items, res, lst, conditions, arms):
    """Appends one list's results (run_list's output) to each condition's
    items, as the result files keep them."""
    n_main = len(lst["types"])
    for c in conditions:
        it = items[c]
        for key in ("types", "paired", "level"):
            it[key] += res[key]
        it["test"] += lst["test"].tolist() + [[-1, -1]] * (len(res["types"]) - n_main)
        it["similarity"] += bh.round_list(res["similarity"])
        cres = res["conditions"][c]
        it["dg_paired_overlap"] += bh.round_list(cres["dg_paired_overlap"])
        it["dg_cells"] += cres.get("dg_cells", [])
        if "study" in cres:
            it["study"].append(cres["study"])
        for r in READOUTS:
            for arm in condition_arms(c, arms):
                it["signal"][r][arm] += bh.round_list(cres["signal"][r][arm])
        for arm, d in cres["ca3"].items():
            slot = it["ca3"].setdefault(arm, {k: [] for k in d})
            for k, v in d.items():
                slot[k] += bh.round_list(v) if v and isinstance(v[0], float) else v
    return items


def cmd_run(args):
    torch.set_num_threads(args.threads)
    if args.lists is None:
        args.lists = bh.lists_per_seed(args.load)
    cfg = rc.scaled_model(args.denominator)
    gains = load_gains(args.gains) if any(c in SETTINGS for c in args.conditions) else None
    prefix = Path(args.out) if args.out else default_prefix(args)
    paths = out_paths(prefix, args.conditions)
    seeds = list(range(args.first_seed, args.first_seed + args.seeds))
    recorded = bh.recorded_args(args)
    recorded.pop("func", None)
    records = {}
    for c, path in paths.items():
        if path.is_file():
            rec = json.loads(path.read_text())
            mismatch = [k for k in RESUME_KEYS if rec["args"].get(k) != recorded.get(k)]
            if mismatch:
                raise SystemExit("{} was made with other settings ({})".format(
                    omniglot.portable(path), ", ".join(mismatch)))
            records[c] = rec
    done_sets = [set(records[c]["seeds_done"]) if c in records else set() for c in paths]
    done = set.intersection(*done_sets) if done_sets else set()
    if set(seeds) <= done:
        print("Every seed is done already: {}_*.json".format(omniglot.portable(prefix)))
        return records
    per_seed = {c: (records[c]["per_seed"] if c in records else {}) for c in paths}
    codes = bh.Codes(bh.encode_split(args.split))
    baseline = ca1space.background_reference(str(bh.CACHE))[0]
    magnitudes, encoder = None, None
    if args.close:
        lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
        magnitudes = [x["magnitude"] for x in lv["levels"]]
        encoder = rc.Encoder(args.split, args.checkpoint)
    print("E10 {} load {}, {} lists per seed, seeds {}, arms {}, conditions {}, model 1/{}; "
          "done {}".format(args.split, args.load, args.lists, seeds, " ".join(args.arms),
                           " ".join(args.conditions), args.denominator, sorted(done)), flush=True)
    start = time.time()
    for seed in seeds:
        if seed in done:
            continue
        items = {c: empty_items(condition_arms(c, args.arms)) for c in args.conditions}
        for i in range(args.lists):
            t0 = time.time()
            lst = bh.build_list(codes.n_characters, args.load, args.per_char,
                                ca3space.generator("e8 list", args.split, args.load,
                                                   args.per_char, seed, i))
            close = None
            if args.close:
                close = rc.closer_lures(encoder, codes, lst, magnitudes,
                                        ca3space.generator("e8b distort", args.split, args.load,
                                                           args.per_char, seed, i))
            res = run_list(codes, lst, seed * 1000 + i, baseline, args.arms, cfg, gains,
                           close=close, conditions=args.conditions)
            add_list(items, res, lst, args.conditions, args.arms)
            print("seed {} list {} ({:.0f} s, peak {:.2f} GB)".format(
                seed, i, time.time() - t0, rc.peak_rss_gb()), flush=True)
            if rc.peak_rss_gb() > args.max_gb:
                raise SystemExit("peak resident memory {:.2f} GB passed {} GB".format(
                    rc.peak_rss_gb(), args.max_gb))
        elapsed = time.time() - start
        for c in args.conditions:
            per_seed[c][str(seed)] = items[c]
        done.add(seed)
        print("seed {} done ({:.0f} s, peak {:.2f} GB)".format(seed, elapsed, rc.peak_rss_gb()),
              flush=True)
        for c, path in paths.items():
            old = records.get(c) or {}
            rec = {"experiment": "e10", "condition": c,
                   "settings": SETTINGS.get(c, {"e9_condition": REPRO.get(c)}),
                   "gains": None if c in REPRO or gains is None else {
                       "dg": (gains["dg_record"]["gain"] if SETTINGS[c]["record"]
                              else gains["dg"]["gain"]) if SETTINGS[c]["inhibition"] else None,
                       "ca3": gains["ca3"][gain_name(c)]["gain"]},
                   "units": {"perforant": dr.PERFORANT_UNITS, "recurrent_mv": RECURRENT_EPSP_MV,
                             "recurrent_unpotentiated": REC_BASE,
                             "perforant_unpotentiated": PP_BASE},
                   "args": recorded, "model": cfg, "types": list(rc.TYPES),
                   "readouts": list(READOUTS), "arms": condition_arms(c, args.arms),
                   "lure_magnitudes": magnitudes,
                   "seeds_done": sorted(done), "per_seed": per_seed[c],
                   "complete": done >= set(seeds), "machine": platform.platform(),
                   "torch": torch.__version__,
                   "seconds": old.get("seconds", 0.0) + elapsed,
                   "peak_rss_gb": max(old.get("peak_rss_gb", 0.0), rc.peak_rss_gb())}
            records[c] = rec
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(rec))
            tmp.replace(path)
        start = time.time()
    print("Wrote {}_*.json".format(omniglot.portable(prefix)), flush=True)
    return records


def cmd_probe(args):
    """One background list (seed 0, list 0), every arm and condition, written
    under results/logs/ and scored by nothing. Reports time and memory, and
    the largest difference between the reproduction conditions' signals
    and E9's background signals for the same items. No outcome measure is
    computed."""
    args.split, args.seeds, args.first_seed, args.lists = "background", 1, 0, 1
    args.load, args.per_char, args.close = rc.HUMAN_LOAD, 1, True
    args.out = args.out or str(RESULTS / "logs" / "e10_probe")
    t0 = time.time()
    records = cmd_run(args)
    report = {"seconds": time.time() - t0, "peak_rss_gb": rc.peak_rss_gb(), "repro": {}}
    for c, e9c in REPRO.items():
        if c not in records:
            continue
        ref_path = RESULTS / "e9_background_n128_d1_{}.json".format(e9c)
        if not ref_path.is_file():
            report["repro"][c] = "E9's file is missing"
            continue
        ref = json.loads(ref_path.read_text())["per_seed"]["0"]
        mine = records[c]["per_seed"]["0"]
        worst = {}
        for r in READOUTS:
            w = 0.0
            for arm, vals in mine["signal"][r].items():
                a = torch.tensor(vals)
                b = torch.tensor(ref["signal"][r][arm][:len(vals)])
                w = max(w, (a - b).abs().max().item())
            worst[r] = w
        report["repro"][c] = worst
    for c in records:
        st_logs = records[c]["per_seed"]["0"].get("study")
        if st_logs:
            report.setdefault("study", {})[c] = st_logs[0]
    print("probe:", json.dumps(report), flush=True)
    return report


def build_parser():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)

    def common(q):
        q.add_argument("--arms", nargs="+", default=list(ARMS), choices=list(ARMS))
        q.add_argument("--conditions", nargs="+", default=list(CONDITIONS),
                       choices=list(CONDITIONS))
        q.add_argument("--threads", type=int, default=2)
        q.add_argument("--denominator", type=int, default=rc.DENOMINATOR)
        q.add_argument("--checkpoint", default=str(omniglot.DEFAULT_CHECKPOINT))
        q.add_argument("--cache-dir", default=str(bh.CACHE))
        q.add_argument("--gains", default=str(GAINS))
        q.add_argument("--max-gb", type=float, default=6.0,
                       help="stop if peak resident memory passes this")
        q.add_argument("--out", default=None, help="path prefix; one file per condition")

    r = sub.add_parser("run", help="every condition, every seed")
    r.add_argument("--split", default="background", choices=list(bh.SPLITS))
    r.add_argument("--load", type=int, default=rc.HUMAN_LOAD)
    r.add_argument("--per-char", type=int, default=1)
    r.add_argument("--lists", type=int, default=None)
    r.add_argument("--seeds", type=int, default=10)
    r.add_argument("--first-seed", type=int, default=0)
    r.add_argument("--no-close", dest="close", action="store_false",
                   help="skip the closer-lure set")
    common(r)
    r.set_defaults(func=cmd_run)
    pr = sub.add_parser("probe", help="one background list, scored by nothing")
    common(pr)
    pr.set_defaults(func=cmd_probe)
    g = sub.add_parser("gains", help="set each region's inhibition gain on background study")
    g.add_argument("--seeds", type=int, default=10)
    g.add_argument("--threads", type=int, default=2)
    g.add_argument("--denominator", type=int, default=rc.DENOMINATOR)
    g.add_argument("--out", default=None)
    g.add_argument("--names", nargs="+", default=None, choices=list(SETTINGS),
                   help="set only these studies (one name per study key)")
    g.add_argument("--batch", type=int, default=10, help="lists studied at once")
    g.add_argument("--merge", nargs="+", default=None,
                   help="merge part files written with --names into --out")
    g.add_argument("--update", action="store_true",
                   help="with --merge: update the entries of the existing --out file")
    g.add_argument("--recall", action="store_true",
                   help="set recall-circuit gains (ca3_recall) for --names or every one")
    g.set_defaults(func=cmd_gains)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
