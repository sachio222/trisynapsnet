# F5 binding chain: why a stored pattern's own connections do not hold it (2026-11-27)

Method: backward chain, arithmetic only, on the recurrent weights saved in E75's capture (overlap 0.07, seed 0, list 0, S47). No run.

## Outcome

A stored pattern keeps only 0.11 to 0.20 of itself under its learned weights (E66c), and lowering inhibition recruits mostly unstored cells (E78: 6 of about 32 extra cells are stored).

## What the last stage needs

To be pulled in by its pattern, a stored cell's recurrent input from that pattern must stand out from the spread of recurrent input across the other 3,330 cells. To pick about 68 of 3,400 cells with few false ones, it needs to be about 4 sd above the others (false-positive tail near 0.2%, hit rate near 90%). Feedforward input helps, so the recurrent part may need somewhat less.

## What the model supplies (measured from the saved weights)

| Quantity | Value |
|---|---|
| Recurrent input from a stored pattern to other cells: sd | 13.8 units |
| Extra input from one potentiated synapse (2.0 × 0.78) | 1.56 units |
| Potentiated own-pattern inputs needed for 4 sd | about 35 |
| Connected own-pattern inputs per stored cell | 34.2 (ledger 7.2: about 34; human count about 430) |
| Potentiated own-pattern inputs per stored cell: median, 10th and 90th percentile | 5, 2, 36 |
| Mean | 12.9 (0.30 × 34 plateau cells + 0.70 × 34 × 0.0785, about 12.1) |

So a stored cell is held only if every connection from its pattern is potentiated, which happens only for the 30% of stored cells with a plateau (ledger 5.6). The other 70% get about 2.7 potentiated inputs (f 0.0785, ledger 7.5), 4 units against a spread of 13.8: d' about 0.3. Memory holds its plateau cells and loses the rest, which agrees with a pattern keeping 0.11 to 0.20 of itself.

## One stage back: does scale fix it?

Signal grows with the number of pattern inputs, the spread with its square root. At the human count (about 430 pattern inputs), the spread is about 13.8 × √(430/34) = 49 units, and 4 sd needs f × 430 × 1.56 ≥ 196, so f ≥ 0.29 for cells without a plateau. Scale alone leaves f about four times short, which agrees with E42 (shrinking the spread to human size changed nothing).

## The part this points to

The share of a stored cell's synapses from its own pattern that one event potentiates: 1 for plateau cells (30% of stored cells, fitted), 0.0785 for the rest (ledger 7.5, "measured" from Kobayashi and Poo 2004 by reading a percent-per-spike change as a share of synapses that switch, an interpretation flagged as a mismatch). One-shot binding needs about 0.3 or more on most stored cells at human scale, and near 1 at the model's scale.

## Next link

A source search with the quantity named: the recorded share of CA3 cells, or of their recurrent synapses, potentiated by a single experience in vivo (plateau or one-trial potentiation in CA3), against the needed 0.3 or more. The model's scale (34 pattern inputs against about 430) is the second part: at model size even the recorded value would have to be near 1, so a fix may need the human count of pattern inputs as well.

## Addition, 2026-11-27: recorded values against the need

The recorded values are already collected in `docs/sources/ca3_one_exposure_binding.md` and the ledger:

- Share of a cell's eligible recurrent synapses strengthened in one event, without a plateau: 0.078 to 0.164 at 6 spikes per picture, reading Kobayashi and Poo 2004's 1.02% to 2.13% per postsynaptic spike as a share of a 78% full gain (the higher value with recurrent spikes after the mossy burst). An interpretation, grade B.
- Share of stored cells with a plateau: 0.05 to 0.09 per experience in the result files, up to 0.30 per session (ledger 7.7, contradicted); Arc in about 0.70 of the full CA3 ensemble after one lap (Miyashita and colleagues 2009, grade B, a gene marker, not synapses).

The separation the recurrent input gives a stored cell without a plateau is d' = f × 1.56 × √n / (13.8 / √34) = 0.66 f √n, with n the connected inputs from its pattern:

| n (pattern inputs) | f 0.078 | f 0.164 | f 1 (plateau) |
|---|---|---|---|
| 34 (model) | 0.30 | 0.63 | 3.8 |
| 430 (human count, ledger 7.2) | 1.07 | 2.24 | 13.7 |

Feedforward input separates stored from other cells by about 2 sd per input (E76: perforant 92 against 65, sd 14; mossy 86 against 38, sd 24). So recall needs a recurrent d' of roughly 2 to 4 on top of it. At the human count the upper recorded f gives 2.2, at the edge of the need; at the model's count no recorded f gets above 0.63. The part that blocks binding most clearly is the model's scale: 34 pattern inputs per cell against about 430. A 68-cell pattern can supply at most 68 inputs, so reaching 430 at 2% activity needs at least about 21,500 CA3 cells even if every pair is connected, and the recorded sparse wiring needs more. The reading of f is the second part, at the edge either way.

## Addition, 2026-11-28: does mossy-driven strengthening on every stored cell make sense, by arithmetic?

**Holding rule read from E79.** A core of active stored cells holds itself when each core cell's input from the active core stands about 4.3 sd or more above other cells. Core d' is the active share times the full-pattern d'. The cases:

| E79 case | Core d' | Result |
|---|---|---|
| 10,000 cells, P 0.30 | 0.3 × 9.9 = 3.0 | lost (0.07 to 0.11) |
| 3,400 cells, P 0.70 | 0.7 × 5.8 = 4.1 | partly held (0.28 to 0.31) |
| 21,500 cells, P 0.30 | 0.3 × 14.6 = 4.4 | held (0.31 to 0.35) |
| 10,000 cells, P 0.70 | 0.7 × 9.9 = 6.9 | held (0.71 to 0.73) |

**With a share f of pattern inputs strengthened on every stored cell** (no plateau split), the whole pattern is the core, and d' = 5.8 f √(N/3,400):

| CA3 cells | f 0.38 (Hunt 2013 read at 6 spikes) | f 0.7 (about 11 spikes) |
|---|---|---|
| 3,400 | 2.2: lost | 4.1: at the edge, partly held |
| 10,000 | 3.8: at the edge | 6.9: held |
| 21,500 | 5.5: held | 10.2: held |

**Consistency checks.**
- Interference stays small: at f 0.7, one list of 128 patterns strengthens 1 − exp(−128 × 0.02² × 0.7) = 3.5% of connected pairs.
- The share needed agrees with two other readings: more than 70% of CA3 must be plasticity-competent for new learning (Rajji 2006, grade C as a share), and Arc marks about 0.70 of the ensemble after one lap (grade B, a marker).
- The per-spike reading is the weak link. Hunt's 4.9% per spike comes from juvenile rat slices at 25 °C, and reading a compound EPSP rise per spike as a share of synapses switched is untested (grade C). Whether a CA3 cell fires about 11 spikes for one viewing is not yet read; the model's 6 spikes come from human medial temporal units (ledger 7.5).

So the route is consistent by arithmetic. At the model's 3,400 cells it holds only at the edge even at f 0.7. It needs about 10,000 cells or more, or f near 0.7, or both.

## Addition, 2026-11-28: the binding condition as one equation

Variables: N CA3 cells; a share of cells per memory (0.02), so k = aN; p connection probability and w weight of the wiring stand-in (0.5 and 2); L potentiated over unpotentiated (1.78); r strengthening per postsynaptic spike (fraction of baseline); s spikes per viewing; σ1 the spread of recurrent input per active cell (9.18 / √68 = 1.11, measured, E75 capture); D* the separation a memory needs to hold itself (about 4.3, read from E79).

- Share of pattern inputs strengthened: f = min(1, r s / (L − 1)).
- Extra input to a memory cell: k p w (L − 1) f. Spread across other cells: σ1 √k.
- Separation: d' = √(aN) · p w (L − 1) f / σ1, which below saturation is d' = √(aN) · p w · r s / σ1 (L cancels).
- Holds when d' ≥ D*, so r s ≥ D* σ1 / (p w √(aN)), or N ≥ (D* σ1 / (p w r s))² / a.

Worked values (p w = 1, σ1 1.11, D* 4.3): r s needed is 0.58 at 3,400 cells (f 0.74), 0.34 at 10,000 (f 0.43), 0.23 at 21,500 (f 0.30). Cells needed: about 305,000 at r 1.02% and s 6 (the model's values now), 13,200 at r 4.9% and s 6, and 3,900 at r 4.9% and s 11.

## Addition, 2026-11-28: constants, D* derived, and the solution

**Constants.**
- a = 0.02, the share of CA3 cells per memory (the model's target count, 68 of 3,400).
- p = 0.5 and w = 2: the wiring stand-in (ledger 7.2, a scaling choice that keeps the binomial spread of the recorded 0.92% connectivity).
- L = 1.78, measured (Mishra 2016); it cancels below the cap.
- σ1 = 1.11, measured from the model's weights.

**D* derived.** Under k-winners competition, the active share h of a memory evolves as h ← Q(t − d' h), with t set by (1 − a) Q(t) + a Q(t − d' h) = a. Iterated to its fixed point, a memory holds 0.9 or more of itself only for d' ≥ D* = 4.61 from the full pattern and 4.64 from a half cue. The change is sharp: d' 4.1 gives 0.03 and d' 4.4 gives 0.83. This agrees with E79 (4.1 partly held, 4.4 held) and replaces the 4.3 read from it.

**Solution.** d' = √(aN) · (p w / σ1) · r s ≥ D* reduces to

r · s · √N ≥ D* σ1 / (p w √a) = 36.1, with the cap r s ≤ L − 1 = 0.78.

| Solved for | Expression | Values |
|---|---|---|
| Minimum CA3 size | N ≥ (36.1 / (r s))² | 348,000 at r 1.02%, s 6 (model now); 15,100 at r 4.9%, s 6; 4,470 at r 4.9%, s 11; 2,140 at the cap |
| Minimum spikes per viewing | s ≥ 36.1 / (r √N) | 3,400 cells: 61, 29, 13 at r 1.02%, 2.13%, 4.9%; 10,000 cells: 35, 17, 7.4; 21,500 cells: 24, 12, 5.0 |
| Minimum strengthening per spike at s 6 | r ≥ 36.1 / (6 √N) | 10.3% at 3,400 cells (above every recorded value); 6.0% at 10,000; 4.1% at 21,500 |

## Addition, 2026-11-28: the condition in recorded units, solved at human values

Written per unitary synapse, the model's size drops out. Let n be the number of unitary recurrent synapses a CA3 cell receives from the other cells of its own memory (n = a N c, with c the connection probability). Then

d' = √n · r s / σu ≥ D*, so **r · s · √n ≥ D* σu = 4.6 × 1.11 = 5.1**, with r s ≤ L − 1 = 0.78, which also gives n ≥ 43.

σu = 1.11 is the spread per unitary input relative to a binomial count, measured from the model's weights with one list of interference. The model at 3,400 cells has n = 68 (34 connected cells at weight 2).

Recorded values:
- **n:** about 430 at human count with 2% of cells per memory (313 to 515; ledger 1.2 and 7.2). The 2% share is contradicted: per event, recordings give 0.54% (human medial temporal units per picture) to 1.0% (per ripple), so n is about 116 to 215.
- **r:** 1.02% and 2.13% per spike (Kobayashi and Poo 2004), 4.9% (Hunt 2013); grade B as LTP values, C as per-spike shares.
- **s:** a picture is viewed for about 2 s (ledger 9.3). In-field CA3 rates of 5.1 to 7.1 Hz (Mizuseki 2012, in `docs/sources/ca3_binding_share.md`) give about 10 to 14 spikes if the cell fires throughout; the model uses 6 (human medial temporal units).

Spikes needed, s ≥ 5.1 / (r √n):

| n (share per memory) | r 1.02% | r 2.13% | r 4.9% |
|---|---|---|---|
| 430 (2%) | 24 | 12 | 5.0 |
| 215 (1%) | 34 | 16 | 7.1 |
| 116 (0.54%) | 47 | 23 | 9.8 |

Against recorded s of 6 to 14: with r 4.9%, binding works at every recorded n. With r 2.13%, it works only at the 2% share, with about 12 spikes. With r 1.02%, it works nowhere in the recorded range. So binding at human values depends on one recorded quantity: strengthening per spike of CA3 recurrent synapses with mossy drive in the adult, in vivo.

## Addition, 2026-11-28: threshold measured (E80)

E80 confirmed the separation equation at every setting (within 9%). Holding switches over d' of about 4 to 5.7 rather than sharply at the derived 4.61. Holding 0.9 or more needs d' of about 5.4. With that working threshold the condition is **r · s · √n ≥ 6.0** (5.4 × 1.11), and the spikes needed per viewing rise by a factor of 1.18 (`results/e80.md`).

## Addition, 2026-11-28: the recordings give a step, not a rate per spike

`docs/sources/ca3_recurrent_ltp_per_spike.md` finds no adult, warm value per counted spike. The recordings show a threshold, then a ceiling reached within one brief burst protocol. Single spikes alone give nothing. One theta-burst epoch saturates adult LTP (Yang 2013). The same spike count gives 127% or 173% in Hunt 2013. About 29% of unitary connections could not be potentiated (Debanne 1999). So r · s is replaced by the total strengthening per viewing, T: 0 below the threshold, Tmax above it.

**Condition:** T · √n ≥ 6.0, so T ≥ 0.29 at n 430, 0.41 at n 215, 0.56 at n 116.

| Recorded Tmax | Value | Grade | Meets n 430 / 215 / 116 |
|---|---|---|---|
| Adult rat slices, 30 °C, theta burst (Yang 2013) | 0.23 to 0.29 | B | at the edge / no / no |
| Adult rat in vivo, two 1 s trains at 100 Hz (Ballesteros 2012) | 0.74 ± 0.54, n 4 | C | yes / yes / yes |
| Juvenile rat slices, 33 °C, 300 pairings (Mishra 2016) | 1.02 | B | yes, above the cap of 0.78 |

At recorded adult values, one viewing binds a memory only at the edge: at the human count with 2% of cells per memory, and with the slice ceiling. The sparser per-event shares recorded (0.5% to 1%) fall short unless the in vivo value holds. Still open: whether a natural viewing of 5 to 15 spikes crosses the threshold. In awake adult rats, a weak tetanus gives lasting LTP only during novelty (Hagena 2011), and the task's pictures are novel.

## Addition, 2026-11-28: what athorny cells need, relative to thorny cells, for a thorny memory to win at recall (F17)

E81 found that at 21,500 cells athorny cells take every place at recall under one pooled inhibition. This link solves the factor s by which an athorny cell's share of the pooled feedback inhibition must exceed a thorny cell's (the model's `ATHORNY_INHIBITION`, 1.83, from Zheng perisomatic synapse counts; declared ends 0.92 and 3.66) for the thorny memory cells to take the places instead.

**Terms.** Each cell's net input is E − s I, with E its excitation, I the pooled feedback inhibition (gain times all cells' output; the gain is fitted so 2% of cells join) and s = 1 for thorny cells. A cell joins if its net input stays above j θ long enough for one spike, θ its rheobase, j its type's multiple (an athorny cell bursts at onset, so j_A is near 1; a thorny cell needs a sustained rate, so j_T is larger). E = F + R: F feedforward (perforant for both types; mossy only onto thorny cells), R recurrent.

**Recurrent input by type, from the wiring.** Expected input per active presynaptic cell, as a share of the thorny-to-thorny rate (Sammons 2024; `type_scales`):

| Onto \ from | athorny | thorny |
|---|---|---|
| athorny | e_AA = 0.15 / 0.08 = 1.875 | e_TA = 0.11 / 0.08 = 1.375 |
| thorny | e_AT = 0.04 / 0.08 = 0.50 | e_TT = 1.00, times (1 + T) between cells of one memory |

Check against E81: connected weight per cell is 1.495 N onto an athorny cell and 0.88 N onto a thorny one, so 32,140 and 18,920 at 21,500 cells and a mean of 22,090. E81 measured 32,147 for the joined cells (all athorny) and 22,086 for all cells.

**Two states compete under one I.** Let R_M be the summed output of the thorny memory cells when they are the active set, and R_A that of an athorny set when it is.

- Memory state: a memory cell has F_m + (1 + T) R_M − I; an athorny cell F_a + 1.375 R_M − s I.
- Athorny state: a member has F_a + 1.875 R_A − s I; a thorny memory cell F_m + 0.50 R_A − I.

The memory state holds against athorny cells if

s ≥ s_M = (F_a + 1.375 R_M − j_A θ_a) / (F_m + (1 + T) R_M − j_T θ_m).

Recall from silence reaches the memory state only if the athorny state cannot hold, that is if, at the inhibition that keeps the athorny members at their join level, the thorny memory cells are above theirs:

s ≥ s_A = (F_a + 1.875 R_A − j_A θ_a) / (F_m + 0.50 R_A − j_T θ_m).

**Limits where recurrent input dominates.** E81's recurrent input per cell is 6.3 times larger at 21,500 cells than at 3,400. Where R ≫ F and j θ:

- s_A → e_AA / e_AT = 0.15 / 0.04 = **3.75**;
- s_M → 1.375 / (1 + T) = 1.38 at T 0, 1.07 at T 0.29, 0.79 at T 0.74.

The model's 1.83 lies between the two. So once in place, the memory state holds. But the athorny state also holds, and recall from silence reaches it first: athorny rheobase is 0.40 of thorny, and athorny cells burst at onset (143 Hz) while thorny cells do not. The network is bistable, and from silence athorny cells win. This matches E81: an athorny takeover at every T, with different athorny cells for each item.

**What the limit says.** The need is set by the recorded ratio of athorny-to-athorny over athorny-to-thorny connection rates, 3.75 (Sammons 2024; the depth-sorted rates of Watson 2025 give 9/400 against 1/561, which is 12.6). It does not depend on T, on outputs or on rheobase in the limit. The declared double, 3.66, sits just below 3.75. Feedforward input moves the need: mossy input onto thorny cells only (F_m > F_a) lowers s_A, and a larger join level for thorny cells (j_T θ_m > j_A θ_a) raises it. Neither F nor j by type at 21,500 cells is in a saved file, so the first step of E82 measures them at E81's fitted state.

**Two ways out, stated as quantities.**
1. Inhibition: athorny cells receive at least about 3.75 times the feedback inhibition of a thorny cell per unit of CA3 output. Recorded so far: 1.83 from perisomatic synapse counts only (Zheng 2026); dendritic inhibition, unitary IPSC size by type, and which interneurons athorny cells recruit are unread.
2. Recurrent drive: the athorny-to-athorny rate over the athorny-to-thorny rate is at most 1.83 (A→A at most 0.073 with A→T 0.04). Both recorded datasets lie far above (3.75 and 12.6), so this way out is outside the recordings.

So the next value to find is recorded inhibition onto athorny against thorny CA3 cells, per unit of CA3 output, and whether athorny cells recruit their own feedback inhibition.

## Addition, 2026-11-28: the need measured (E82)

In the dynamics the switch lies at s* = 2.26, between the two-state bounds s_M (1.07 to 1.38) and s_A (3.1, measured with feedforward input). Recall from silence is a race at onset: from 2.26 up, inhibition stops athorny cells before their own bursts build the recurrent input that holds an athorny state (0.98 of their excitation), and thorny memory cells, with three times the feedforward input, cross first. Recorded inhibition onto athorny over thorny cells is 0.52 and 0.91 in functional measurements (grade B) and 1.83 to 2.08 in synapse counts (grade C), so the need lies outside the functional recordings (`results/e82.md`, `docs/sources/ca3_inhibition_by_type.md`). The next quantity is athorny cells' excitation: recorded spontaneous excitation onto deep cells is 0.29 of that onto superficial cells (Watson 2025), while the model's connection rates give athorny cells 1.70 times the recurrent input of thorny cells.

## Addition, 2026-11-28: the need under the other recorded wiring (Watson 2025)

The model's recurrent rates by type come from Sammons 2024 (A→A 15%, T→A 11%, T→T 8%, A→T 4%). Watson 2025 measured, in local pairs, A→A 2.25%, T→A 3.0%, T→T 3.6%, A→T 0.18% (`foundations.WATSON_RATES`, already a declared range, `rates_watson`). As expected input per active presynaptic cell over T→T:

| | e_AA | e_TA | e_TT | e_AT | In-degree onto athorny / thorny (24% athorny) | Athorny share of an athorny cell's recurrent input |
|---|---|---|---|---|---|---|
| Sammons | 1.875 | 1.375 | 1 | 0.50 | 1.70 | 0.30 |
| Watson | 0.618 | 0.832 | 1 | 0.049 | 1.01 | 0.19 |

The race at onset (E82) is won by athorny cells when their own loop, e_AA per unit of athorny output, outgrows the inhibition that output brings onto them, s per unit. So the need scales with e_AA: s* ≈ 2.26 × 0.618 / 1.875 = **0.74** under Watson rates. The memory state holds if s ≥ e_TA / (1 + T) = 0.83 (T 0) or 0.64 (T 0.29) in the recurrent limit, with feedforward input lowering it further. The s_A limit, e_AA / e_AT = 12.6, is larger, but E82 showed s_A is not what recall from silence needs.

Against recorded inhibition (0.52 and 0.91 functional, 1.83 to 2.08 counts), 0.74 lies inside the range, and the model's 1.83 is above it. So under Watson's wiring thorny memory cells should win at the model's own inhibition. Assumption: the fitted recall gain changes little between wirings (E82: 0.47 to 0.54 across s). Checked in E83.

## Addition, 2026-11-28: what recall needs from the dynamics (after E84)

With n = 430 stored and k = 430 joined of N = 21,500, a stored share q of joined cells needs separation d'_rec = z(1 − (1 − q) k / (N − n)) − z(1 − q) between stored and other cells at the join: 2.03 at q 0.41, 2.19 at 0.46 (E84), 3.54 at 0.81 (recorded). A cell joins if ln(net input) − ln θ > ln j, so d'_rec = Δ ln(net input) / √(σ_θ² + σ_input²), σ_θ = 0.73 (rheobase log-sd, slices). Two ways to the factor 1.6: a gap in net input of e^(3.54 × 0.73) ≈ 13 times at σ_input 0, against about 5 now; or σ_θ ≤ 0.45 with the present gap (an upper bound, since σ_input > 0). Neither is set beside a recording yet (source read open). The dentate drive at recall (× 0.2 in use) is the one recall-only value under suspicion; E85 checks × 1.

## Addition, 2026-11-28: the threshold spread in vivo (after E85)

The one direct in vivo rheobase spread, anaesthetised rat CA3 (Kowalski and colleagues 2016, n 36), gives log-sd 0.83 (0.73 to 0.93 over rounding), wider than the slice 0.73 the model uses, not narrower (`docs/sources/ca3_excitability_in_vivo.md`, grade B). So a narrower threshold spread is not the way to the recorded recall; the signal is, and E85 found it in the dentate drive at recall. Recorded in-field over out-of-field depolarization in CA1 is 4.4 times across cells and 9 times within one cell (Epsztein 2011; Bittner 2015); no CA3 value. Acetylcholine high at study and low at recall is not measured; a conditioned cue at recall raises hippocampal acetylcholine as much as novelty (Acquas 1996), which argues against the encoding state switching off at recall.

## Addition, 2026-11-28: what the dentate gyrus would need to keep recorded lure similarity

The model's DG (`recognition.StreamDG`, `foundations.dg_inhibition`): every granule cell takes a fixed zero-mean random weight from 75% of entorhinal units, and about 2% of cells fire under saturating feedback inhibition (`DG_TARGET`, Ramirez-Amaya 2013). For binary entorhinal codes at share p = 0.0621, a lure keeping κ of its source shares q = κ(1 − p) + p of the source's active units, and a zero-mean random projection gives granule drives that correlate q across cells: 0.70 at κ 0.68, 0.62 at κ 0.59. Thresholding two Gaussian drives correlated q at share f (Monte Carlo, 4 million cells) gives DG keep and keep ratio:

| DG share f | 0.02 | 0.04 | 0.10 | 0.30 |
|---|---|---|---|---|
| keep ratio, κ 0.68 | 0.44 | 0.51 | 0.60 | 0.71 |
| keep ratio, κ 0.59 | 0.39 | 0.46 | 0.57 | 0.69 |

The model measures 0.61 and 0.50 (E47), at or above this, so its DG separates as a random sparse layer must. At 2% active, a DG keep ratio of 0.72 needs drive correlation 0.85, 0.9 needs 0.92 and 1.0 needs 0.94, against 0.70 from the entorhinal code. A DG that keeps what recorded hippocampal units keep therefore cannot be a random projection of the model's entorhinal code at 2%: either the code reaching DG keeps more of a lure than the model's (E25: the model's entorhinal layer II keeps less than recorded IT), or DG's active cells are set by more than the current input (cell excitability, input structure), or the recorded population is not the sparse granule code. Source read open (`docs/sources/dg_ca3_lure_similarity.md`).

## Addition, 2026-12-03: CA3 recall as a power of the entorhinal keep (E89)

The two-threshold Gaussian equation above does not describe the network at 21,500 cells (fitted mossy share at its bounds; E88 missed by up to 0.29). The saved runs follow a power law instead: φ(κ) − φ_foil = (φ_exact − φ_foil) κ^k, κ the share of the studied entorhinal code the test item keeps, k 3.0 to 3.4 with the recurrent loop. Set from exact copies, it predicts all eight E88 arms (repeats within 0.025, keep within 0.04). CA3 keep = T^k, so the keep ratio = T^(k − 1) and does not depend on repeat variability. Stages multiply and exponents add: the model's DG contributes 2.3 (from a lure, E47, and from a repeat, E62), CA3 0.7 to 1.05. The recorded lure keep ratio 0.72 to 1.23 needs total k 1.86 to 0.46; recorded granule cells against their MEC input give a DG exponent of 0.48 to 0.67 on repeats. Both recordings ask for one change, the DG's exponent from 2.3 to about 0.5 for repeats and lures alike. With it, keep ratio 0.76 to 0.94 and φ repeat at R 0.8 about 0.55 to 0.61. Open: whether the single-unit reliability gain holds for population shares (`results/e89.md`).
