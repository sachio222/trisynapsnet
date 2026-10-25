"""E10: the hippocampal model's foundations rebuilt from measured physiology.

E9's model, with four changes added one at a time, each for a reason in
the biology (docs/e10_protocol.md):

1. No record of recently active granule cells. DG's response to a drawing,
   at study and at test, comes from its fixed input weights and its
   inhibition alone. AHA's record (each cell that fired is inhibited, and
   the inhibition decays with every later drawing) has no measured
   counterpart.
2. Feedback inhibition in DG and CA3 in place of a fixed number of active
   cells. A cell fires when its excitatory input minus the inhibition the
   active cells recruit reaches its threshold: E_i - g A >= theta, where A
   is the number of cells active in its region. Feedback inhibition
   arrives 2 to 3 ms after a principal cell fires (de Almeida, Idiart and
   Lisman 2009, citing Miles 1990), inside one cycle of firing, so A is the
   activity of the same round: the active set is the largest set of the
   most excited cells in which every cell still passes. Each region's gain
   g is set once, on background drawings at study, so that mean activity
   matches a measured level (2% in DG and CA3). Thresholds: DG 0 (none is
   measured in input units); CA3 3.3 units, the coincident inputs estimated
   to fire a CA3 cell in vivo, with 7.3 (slices) as a second condition
   (Guzman and colleagues 2016). A state that cannot hold itself against
   the inhibition dies out.
3. Mossy input at the strength measured in living animals, with its
   feedforward inhibition. Each active mossy input brings the excitation
   one or a few granule cells gave CA3 pyramidal cells in anaesthetised
   mice, 0.48 mV at 1 Hz, and one round later the inhibition that followed
   it, -3.32 mV (Zucca and colleagues 2017), both over a recurrent
   synapse's 0.56 mV (Guzman and colleagues 2016): 0.86 and -5.93 units.
   The 0.05 Hz and 10 Hz values bound it. The inhibition is spread evenly
   over CA3, -5.93 units for each active mossy input a CA3 cell receives on
   average; a check delivers it only to the cells each input contacts.
4. "Similar" answers judged through the CA1 comparator (R1). Final-state
   support (R2) and the starting-state readouts (R3, R3s) are computed and
   reported as diagnostics.

Two reproduction conditions recall each list exactly as E9 did (E9's
runner, trisynapsnet.eval.dgrecall), the EC-on control and DG at 1.9 units,
so their background signals must equal E9's.

Conditions (each named for what it adds):
    e9_ec        E9's EC-on control (reproduction)
    e9_dg1.9     E9's model at 1.9 units (reproduction control)
    norecord     + no DG record (fix 1)
    inhibition   + feedback inhibition in DG and CA3 (fix 2)
    invivo       + in-vivo mossy input with feedforward inhibition (fix 3;
                 the main condition, scored with fix 4's readout)
    invivo0.32   fix 3 at the 0.05 Hz values (0.32 units, -5.32)
    invivo3.02   fix 3 at the 10 Hz values (3.02 units, -3.91)
    target5      the main condition with a CA3 activity target of 5%
    target14     the main condition with a CA3 activity target of 14%
    theta7.3     the main condition with the slice threshold, 7.3 units
    localffi     the main condition, feedforward inhibition only to the
                 cells each active mossy input contacts (check)

Self-sustained activity (H2): when CA3's state stops changing under input,
the item's inputs are withdrawn and attractor dynamics continue until the
state is stable, silent or alternating; the cells still active, as a share
of the activity target, are logged.

Nothing reads a list of stored patterns to answer. Overlaps with stored
patterns (H1) are logged as checks.

Commands:
    python -m trisynapsnet.eval.foundations gains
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
THETA_IN_VIVO = 3.3          # Guzman and colleagues 2016: inputs to fire a CA3 cell in vivo
THETA_SLICE = 7.3            # same paper, slices at 50 Hz
DG_THETA = 0.0               # no DG threshold is measured in input units
DG_TARGET = 0.02             # Ramirez-Amaya and colleagues 2013: ~2% of granule cells
CA3_TARGET = 0.02            # the stored-pattern size E8b to E9 use
CA1_LOSS = 0.57              # Case BR, ~57% CA1 volume loss (Mitchnick 2023)
N_ROUNDS = 70                # E8c's limit on rounds of attractor dynamics


def units(mv):
    """A potential in units of one potentiated recurrent synapse (0.56 mV)."""
    return mv / RECURRENT_EPSP_MV


def setting(inhibition, mossy, ffi=None, spread=None, theta=None, target=CA3_TARGET):
    return {"inhibition": inhibition, "mossy": mossy, "ffi": ffi, "spread": spread,
            "theta": theta, "target": target}


SETTINGS = {
    "norecord": setting(False, dr.MOSSY_UNITS_LOW),
    "inhibition": setting(True, dr.MOSSY_UNITS_LOW, theta=THETA_IN_VIVO),
    "invivo": setting(True, units(ZUCCA_EPSP_MV[1]), units(-ZUCCA_IPSP_MV[1]), "even",
                      THETA_IN_VIVO),
    "invivo0.32": setting(True, units(ZUCCA_EPSP_MV[0.05]), units(-ZUCCA_IPSP_MV[0.05]),
                          "even", THETA_IN_VIVO),
    "invivo3.02": setting(True, units(ZUCCA_EPSP_MV[10]), units(-ZUCCA_IPSP_MV[10]), "even",
                          THETA_IN_VIVO),
    "target5": setting(True, units(ZUCCA_EPSP_MV[1]), units(-ZUCCA_IPSP_MV[1]), "even",
                       THETA_IN_VIVO, 0.05),
    "target14": setting(True, units(ZUCCA_EPSP_MV[1]), units(-ZUCCA_IPSP_MV[1]), "even",
                        THETA_IN_VIVO, 0.14),
    "theta7.3": setting(True, units(ZUCCA_EPSP_MV[1]), units(-ZUCCA_IPSP_MV[1]), "even",
                        THETA_SLICE),
    "localffi": setting(True, units(ZUCCA_EPSP_MV[1]), units(-ZUCCA_IPSP_MV[1]), "local",
                        THETA_IN_VIVO),
}
REPRO = {"e9_ec": "ec", "e9_dg1.9": "dg1.9"}
CONDITIONS = tuple(REPRO) + tuple(SETTINGS)
MAIN = "invivo"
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
    and stored CA3 patterns (feedforward inhibition acts only at recall)."""
    s = SETTINGS[condition]
    return (s["inhibition"], s["mossy"], s["theta"], s["target"])


def gain_name(condition):
    """The first condition with this condition's study: its CA3 gain's name."""
    key = study_key(condition)
    return next(c for c in SETTINGS if study_key(c) == key)


def target_count(target, n):
    return rc.half_up(target * n)


# ---------------------------------------------------------------- feedback inhibition

def feedback_inhibition(E, gain, theta):
    """Cells that fire under pooled feedback inhibition, (items, cells) 0/1.

    Cell i fires if E_i - gain * A >= theta, with A the number of cells
    firing in the same round. With the cells ordered by excitation, the
    active set is the n most excited cells for the largest n whose n-th
    cell still passes, E_(n) - gain * n >= theta (E_(n) - gain * n falls
    with n). Cells with equal excitation are treated alike: n never splits
    a group of tied cells, so if not every tied cell can fire, none of them
    does. If even the most excited cell fails, nothing fires.
    """
    E = torch.as_tensor(E, dtype=torch.float32)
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
        count = active_counts(vals, gain, theta, total=N)
        full = (count >= k) & (k < N)
        ok = ~full
        on = (torch.arange(take)[None, :] < count[ok, None]).float()
        out[rows[ok]] = torch.zeros(int(ok.sum()), N).scatter(1, idx[ok], on)
        rows = rows[full]
        k = min(N, 2 * k)
    return out


def active_counts(sorted_vals, gain, theta, total=None):
    """For rows of excitation sorted in descending order (all cells, or the
    top ones of `total`): how many cells fire under feedback_inhibition."""
    m = sorted_vals.shape[1]
    total = m if total is None else total
    n = torch.arange(1, m + 1, dtype=sorted_vals.dtype)
    passes = sorted_vals - gain * n >= theta
    # n is allowed only where the n-th and (n + 1)-th cells differ (or n is
    # every cell).
    boundary = torch.ones_like(passes)
    boundary[:, :-1] = sorted_vals[:, :-1] > sorted_vals[:, 1:]
    if m < total:
        boundary[:, -1] = False
    ok = passes & boundary
    last = m - ok.flip(dims=[1]).int().argmax(dim=1)
    return torch.where(ok.any(dim=1), last, torch.zeros_like(last))


def calibrate_gain(sorted_vals, target, theta, iters=100):
    """The gain at which the mean number of active cells over the rows
    (drawings) comes closest to target.

    Activity falls as the gain rises, so the gain is found by bisection. If
    even no inhibition leaves fewer active cells than the target, the gain
    is 0 and the target is reported as not reached. Returns (gain, mean
    activity at that gain, reached).
    """
    sorted_vals = sorted_vals.float()   # the dtype feedback_inhibition uses

    def mean_at(g):
        return active_counts(sorted_vals, g, theta).double().mean().item()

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


# ---------------------------------------------------------------- DG and the mossy fibres

def dg_kwta(drive, k):
    """DG without the record: the k most driven granule cells, from the
    fixed weights alone. Each drawing's response depends on nothing else."""
    return modules.kwta(drive, k)


def dg_inhibition(drive, gain):
    """DG under feedback inhibition, threshold 0."""
    return feedback_inhibition(drive, gain, DG_THETA)


def mossy_counts(mossy, D, block=256):
    """How many active granule cells contact each CA3 cell, (items, n_ca3)."""
    D = (D.detach().cpu() > 0).float()
    out = torch.empty(D.shape[0], mossy.n_ca3)
    for start in range(0, mossy.n_ca3, block):
        stop = min(start + block, mossy.n_ca3)
        out[:, start:stop] = D[:, mossy.idx[start:stop]].sum(dim=2)
    return out


def feedforward_inhibition(counts, ffi_units, spread):
    """Mossy feedforward inhibition onto each CA3 cell, in units (positive
    numbers, subtracted from the excitation).

    even: every CA3 cell receives ffi_units for each active mossy input a
    CA3 cell receives on average for this item (total active mossy
    synapses over CA3 cells). local: each cell receives ffi_units for each
    of its own active mossy inputs.
    """
    if spread == "even":
        return ffi_units * counts.mean(dim=1, keepdim=True).expand_as(counts).clone()
    if spread == "local":
        return ffi_units * counts
    raise ValueError("spread must be even or local")


# ---------------------------------------------------------------- attractor dynamics under inhibition

def fi_dynamics(W, start, ext, ffi, gain, theta, n_iter=N_ROUNDS):
    """Synchronous rounds under feedback inhibition, with input on.

    Round t (t >= 1): excitation = state(t-1) @ W + ext, minus ffi from
    round 2 on (the feedforward inhibition arrives one round after the
    mossy excitation); the next state is feedback_inhibition of it. An item
    stops when its state repeats (a fixed point; not before round 2 when
    ffi is on, since the inhibition changes the input then) or alternates
    between two states (logged as no fixed point; its last state is kept),
    or after n_iter rounds.

    Returns (final, rounds that changed the state, fixed, alternating).
    """
    state = start.clone()
    prev = None
    n = start.shape[0]
    rounds = torch.zeros(n, dtype=torch.long)
    fixed = torch.zeros(n, dtype=torch.bool)
    cycle = torch.zeros(n, dtype=torch.bool)
    done = torch.zeros(n, dtype=torch.bool)
    has_ffi = ffi is not None
    for t in range(1, n_iter + 1):
        E = state @ W + ext
        if has_ffi and t >= 2:
            E = E - ffi
        new = feedback_inhibition(E, gain, theta)
        same = (new == state).all(dim=1)
        back = (new == prev).all(dim=1) & ~same if prev is not None else torch.zeros_like(same)
        if has_ffi and t == 1:
            same = torch.zeros_like(same)
        if has_ffi and t <= 2:
            back = torch.zeros_like(back)
        active = ~done
        rounds += (active & ~same).long()
        fixed |= active & same
        cycle |= active & back
        prev = state.clone()
        state = torch.where(active[:, None], new, state)
        done |= same | back
        if done.all():
            break
    return state, rounds, fixed, cycle


def withdraw(W, state, ffi_last, gain, theta, n_iter=N_ROUNDS):
    """Attractor dynamics after the item's inputs are withdrawn: recurrent
    input only, minus, in the first round, the feedforward inhibition the
    granule cells' last round recruited (it lags them by one round). Stops
    at a fixed point (silence is one) or an alternation. Returns (state,
    rounds that changed it, fixed)."""
    s = state.clone()
    E = s @ W
    if ffi_last is not None:
        E = E - ffi_last
    s1 = feedback_inhibition(E, gain, theta)
    rounds = (s1 != s).any(dim=1).long()
    final, more, fixed, _ = fi_dynamics(W, s1, torch.zeros_like(s1), None, gain, theta, n_iter)
    return final, rounds + more, fixed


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

    def respond(self, X):
        X = (X.detach().cpu() > 0).float()
        if X.shape[0] == 1:
            # One state: sum the weight columns of its active cells (the
            # weights are 0 or 1, so the sums equal X @ W.T exactly).
            h = self.W[:, X[0].nonzero().flatten()].sum(dim=1, keepdim=True).T
        else:
            h = X @ self.W.T
        jitter = 0.5 * torch.rand(h.shape, generator=self.generator)
        return modules.kwta(h + jitter, self.m) * (h > 0).float()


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
    wiring, CA1's plateaus and which CA1 cells a partial lesion spares."""

    def __init__(self, study_codes, test_codes, seed, cfg, baseline):
        in_dim = study_codes.shape[1]
        self.study_codes, self.test_codes = study_codes, test_codes
        dg = rc.StreamDG(in_dim, cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                         cfg["dg_knockout"], seed=seed)
        self.drive_study = dg.drive(study_codes)
        self.drive_test = dg.drive(test_codes)
        self.mossy = rc.MossyFibres(cfg["dg_units"], cfg["ca3_units"], cfg["mossy_in_degree"],
                                    seed)
        self.C = rc.wire_perforant(cfg["ca3_units"], in_dim, seed)
        both = plateau_source(cfg, in_dim, seed, baseline).plateaus(
            torch.cat([study_codes, test_codes.float()]))
        n = study_codes.shape[0]
        self.plateaus, self.test_plateaus = both[:n], both[n:]
        self.alive = ca1_survivors(cfg["ca1_units"], CA1_LOSS, seed)
        self.vc = (F.normalize(test_codes, dim=1) @ F.normalize(study_codes, dim=1).T).max(
            dim=1).values


class Study():
    """One study of a list under one study key: DG's patterns at study and
    test, the stored CA3 patterns, and the mossy drive at test."""

    def __init__(self, shared, condition, cfg, gains):
        s = SETTINGS[condition]
        n_ca3 = cfg["ca3_units"]
        self.mossy_fibres = shared.mossy
        self.k = target_count(s["target"], n_ca3)
        self.inhibition = s["inhibition"]
        if s["inhibition"]:
            g_dg = gains["dg"]["gain"]
            self.g_ca3 = gains["ca3"][gain_name(condition)]["gain"]
            self.theta = s["theta"]
            self.dg_study = dg_inhibition(shared.drive_study, g_dg)
            self.dg_test = dg_inhibition(shared.drive_test, g_dg)
            exc = dr.mossy_units(shared.mossy, shared.mossy.drive(self.dg_study), s["mossy"])
            self.stored = feedback_inhibition(exc, self.g_ca3, self.theta)
        else:
            self.g_ca3, self.theta = None, None
            self.dg_study = dg_kwta(shared.drive_study, cfg["dg_k"])
            self.dg_test = dg_kwta(shared.drive_test, cfg["dg_k"])
            self.stored = shared.mossy.patterns(self.dg_study, self.k)
        self.mossy_raw = shared.mossy.drive(self.dg_test)
        self.mossy_count = mossy_counts(shared.mossy, self.dg_test)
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
        """What recall without DG needs: the activity target, gain and
        threshold (nothing arrives through the mossy fibres)."""
        return argparse.Namespace(k=self.k, g_ca3=self.g_ca3, theta=self.theta,
                                  inhibition=self.inhibition, mossy_fibres=None,
                                  mossy_raw=None, mossy_count=None, dg_pattern=None)

    def log(self):
        size = (self.stored > 0).sum(dim=1).float()
        dg = (self.dg_study > 0).sum(dim=1).float()
        return {"stored_cells_mean": size.mean().item(), "stored_cells_min": size.min().item(),
                "stored_cells_max": size.max().item(), "stored_empty": int((size == 0).sum()),
                "dg_cells_mean": dg.mean().item(), "dg_cells_min": dg.min().item(),
                "dg_cells_max": dg.max().item()}


class Memory():
    """One study list stored in the scaled hippocampus: CA3's clipped binary
    recurrent synapses, the one-shot perforant path (with the given
    connections) and CA1 by BTSP (CA1Quiet), with an optional partial CA1."""

    def __init__(self, study_codes, stored, C, seed, baseline, cfg, shared, k, partial=False):
        n, in_dim = cfg["ca3_units"], study_codes.shape[1]
        self.cfg, self.stored = cfg, stored
        self.pp = rc.Perforant(in_dim, n, k, "willshaw", seed=seed,
                               presynaptic=cfg["pp_presynaptic"], normalise=cfg["pp_normalise"],
                               emax=cfg["pp_emax"], connections=C)
        self.ca3 = modules.CA3(n, n_iter=cfg["ca3_iters"], k=k, start="cue")
        self.ca3.train(stored, "willshaw")
        self.pp.store(study_codes, stored)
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

    def returned(self, state):
        self.ca1.generator.set_state(self.ca1_state)
        return self.ca1(state)

    def returned_partial(self, state):
        self.ca1p.generator.set_state(self.ca1p_state)
        return self.ca1p(state)

    def no_ca3(self, shared, codes):
        return bh.cosine_rows(codes, self.ca1.reinstate(shared.test_plateaus))


# ---------------------------------------------------------------- recall

def recall(mem, codes, condition, study, arm, W):
    """CA3's starting state, final state under input, and (under feedback
    inhibition) the state left after the inputs are withdrawn, for one arm
    under one condition. Returns (start, final, after or None, dynamics)."""
    s = SETTINGS[condition]
    pp_in = dr.perforant_units(mem.pp, codes)
    with_dg = arm != "no_dg"
    exc = dr.mossy_units(study.mossy_fibres, study.mossy_raw, s["mossy"]) if with_dg else 0.0
    if not s["inhibition"]:
        start = mem.pp.cue(codes)
        final, rounds, fixed = dr.attractor_dynamics(W, start, pp_in + exc, study.k,
                                                     mem.cfg["ca3_iters"])
        return start, final, None, {"rounds": rounds, "fixed": fixed,
                                    "cycle": torch.zeros_like(fixed)}
    ffi = None
    if with_dg and s["ffi"] is not None:
        ffi = feedforward_inhibition(study.mossy_count, s["ffi"], s["spread"])
    g, theta = study.g_ca3, study.theta
    start = feedback_inhibition(pp_in, g, theta)
    final, rounds, fixed, cycle = fi_dynamics(W, start, pp_in + exc, ffi, g, theta,
                                              mem.cfg["ca3_iters"])
    after, a_rounds, a_fixed = withdraw(W, final, ffi, g, theta, mem.cfg["ca3_iters"])
    return start, final, after, {"rounds": rounds, "fixed": fixed, "cycle": cycle,
                                 "after_rounds": a_rounds, "after_fixed": a_fixed}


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
    d["rounds"] = dyn["rounds"].tolist()
    d["fixed"] = dyn["fixed"].int().tolist()
    d["cycle"] = dyn["cycle"].int().tolist()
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


def signals_for(mem, codes, start, final, arm):
    zeros = torch.zeros(codes.shape[0])
    sig = {"r1": bh.cosine_rows(codes, mem.returned(final))}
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
        W = mem.ca3.W if arm != "no_recurrent" else torch.zeros_like(mem.ca3.W)
        start, final, after, dyn = recall(mem, codes, condition, study, arm, W)
        s = signals_for(mem, codes, start, final, arm)
        for r in READOUTS:
            sig[r][arm] = s[r]
        log[arm] = describe(start, final, after, dyn, mem, study, paired, arm)
        if arm == "intact" and "ca1_partial" in arms and mem.ca1p is not None:
            sig["r1"]["ca1_partial"] = bh.cosine_rows(codes, mem.returned_partial(final))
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
        e9_arms = [a for a in arms if a in rc.ARMS]
        res = dr.run_list(codes, lst, seed, baseline, e9_arms, cfg, close=close,
                          conditions=tuple(REPRO[c] for c in repro))
        for c in repro:
            cres = res["conditions"][REPRO[c]]
            out["conditions"][c] = {"signal": cres["signal"], "ca3": cres["ca3"],
                                    "dg_paired_overlap": res["dg_paired_overlap"]}
        del res
        release_memory()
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
        study = Study(shared, group[0], cfg, gains)
        lite[key] = study.lite()
        for c in group:
            slot = out["conditions"][c]
            slot["dg_paired_overlap"] = bh.round_list(study.dg_paired_overlap(paired).tolist())
            slot["dg_cells"] = (study.dg_test > 0).sum(dim=1).int().tolist()
            slot["study"] = study.log()
        if vc_arms:
            mem = Memory(study_codes, study.stored, shared.C, seed, baseline, cfg, shared,
                         study.k, partial="ca1_partial" in vc_arms)
            for c in group:
                sig, log = recall_arms(mem, test, c, study, shared, vc_arms, paired)
                _merge(out["conditions"][c], sig, log)
            del mem
            release_memory()
        for arm in [a for a in arms if a.startswith("pp_keep")]:
            C = thin(shared.C, float(arm[len("pp_keep"):]), seed)
            mem = Memory(study_codes, study.stored, C, seed, baseline, cfg, shared, study.k)
            for c in group:
                sig, log = recall_arms(mem, test, c, study, shared, [arm], paired)
                _merge(out["conditions"][c], sig, log)
            del mem
            release_memory()
        del study
        release_memory()
    # Without DG: CA3 stores the perforant path's own patterns (E8b), the
    # top cells of the perforant drive at the condition's target count; the
    # memory depends only on that count, so it is built once per count.
    if "no_dg" in arms:
        by_k = {}
        for c in new:
            by_k.setdefault(target_count(SETTINGS[c]["target"], cfg["ca3_units"]), []).append(c)
        for k, group in by_k.items():
            stored = pp_patterns(shared.C, study_codes, k)
            mem = Memory(study_codes, stored, shared.C, seed, baseline, cfg, shared, k)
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


def cmd_gains(args):
    """Sets every gain once, on the study drawings of the background lists
    (seeds 0 to 9), so that mean activity at study equals the target: DG
    first (2%, threshold 0), then CA3 for each study key from the DG
    patterns that gain gives."""
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(args.denominator)
    start = time.time()
    dg_k = target_count(DG_TARGET, cfg["dg_units"])
    keep = min(cfg["dg_units"], 5 * dg_k)
    tops, lists = [], []
    for seed, i, study in gain_drawings(seeds=range(args.seeds)):
        dg = rc.StreamDG(study.shape[1], cfg["dg_units"], cfg["dg_k"], cfg["dg_gamma"],
                         cfg["dg_knockout"], seed=seed * 1000 + i)
        top = dg.drive(study).topk(keep, dim=1)
        tops.append(top.values)
        lists.append((seed, i, top.indices.int()))
        print("DG drive, seed {} list {} ({:.0f} s)".format(seed, i, time.time() - start),
              flush=True)
    g_dg, act_dg, ok_dg = calibrate_gain(torch.cat(tops), dg_k, DG_THETA)
    out = {"dg": {"gain": g_dg, "target_cells": dg_k, "mean_cells": act_dg, "reached": ok_dg,
                  "theta": DG_THETA},
           "ca3": {}, "drawings": sum(t.shape[0] for t in tops),
           "lists": [[s, i] for s, i, _ in lists], "denominator": args.denominator}
    names = list(dict.fromkeys(gain_name(c) for c in INHIBITION_CONDITIONS))
    norm, dg_cells = [], []
    for (seed, i, idx), vals in zip(lists, tops):
        mossy = rc.MossyFibres(cfg["dg_units"], cfg["ca3_units"], cfg["mossy_in_degree"],
                               seed * 1000 + i)
        count = active_counts(vals, g_dg, DG_THETA)
        if (count >= keep).any():
            raise SystemExit("a drawing's DG activity reached the {} cells kept".format(keep))
        on = (torch.arange(keep)[None, :] < count[:, None]).float()
        D = torch.zeros(vals.shape[0], cfg["dg_units"]).scatter(1, idx.long(), on)
        dg_cells.append(count.float())
        norm.append((mossy.drive(D) / mossy.w.mean().item()).sort(dim=1, descending=True).values)
    norm = torch.cat(norm)
    dg_cells = torch.cat(dg_cells)
    out["dg"].update({"cells_sd": dg_cells.std().item(), "cells_min": dg_cells.min().item(),
                      "cells_max": dg_cells.max().item()})
    for name in names:
        s = SETTINGS[name]
        k = target_count(s["target"], cfg["ca3_units"])
        g, act, ok = calibrate_gain(norm * s["mossy"], k, s["theta"])
        cells = active_counts(norm * s["mossy"], g, s["theta"]).float()
        out["ca3"][name] = {"gain": g, "target_cells": k, "mean_cells": act, "reached": ok,
                            "theta": s["theta"], "mossy": s["mossy"],
                            "cells_sd": cells.std().item(), "cells_min": cells.min().item(),
                            "cells_max": cells.max().item(),
                            "empty": int((cells == 0).sum().item()),
                            "used_by": [c for c in INHIBITION_CONDITIONS if gain_name(c) == name]}
        print(name, json.dumps(out["ca3"][name]), flush=True)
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
                       "dg": gains["dg"]["gain"] if SETTINGS[c]["inhibition"] else None,
                       "ca3": gains["ca3"][gain_name(c)]["gain"]
                       if SETTINGS[c]["inhibition"] else None},
                   "units": {"perforant": dr.PERFORANT_UNITS, "recurrent_mv": RECURRENT_EPSP_MV},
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
        q.add_argument("--max-gb", type=float, default=4.0,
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
    g.set_defaults(func=cmd_gains)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
