# E93 protocol: Unseen MST evaluation and graded half-DG lesion (patient BL) under Dale-compliant DG, columnar EC, drive-determined bursting and lamellar mossy topography

Written 2026-12-07, before any E93 run. Tests the combined E91 + E92 model on unseen Mnemonic Similarity Task (MST) evaluation lists with variable repeats (`R = 0.80` and `R = 0.67`), at both unrelated overlap ends (`u = 0.07` and `u = 0.19`), and tests whether replacing global DG inhibition and all-to-all mossy wiring with local DG inhibition (Espinoza et al. 2018) and lamellar mossy topography (Amaral, Ishizuka & Claiborne 1990) reproduces patient BL's graded half-DG lesion without any free parameter.

## 1. Model changes tested together (zero behaviour tuning)

1. **Co-tuned EC feature columns + independent per-neuron trial noise** (E92 `ColumnarInputs`, $D = 512$ columns, marginal EC overlaps matched identically to E71/E88 at `u ∈ {0.07, 0.19}`, `R ∈ {0.80, 0.67}`, `T = 0.681`).
2. **Dale-compliant sparse positive log-normal DG** (E92 `DaleConvergentDG`, `dg_4x10_s1.0`: 4 EC columns × 10 positive synapses, $\sigma_{\ln w} = 1.0$, Song et al. 2005 / Bartol et al. 2015; zero negative weights, zero learning; gain calibrated on background study items to 600 active cells).
3. **Drive-determined granule-cell bursting** (E91: top 65% most driven active granule cells burst, bottom 35% fire singly; exact Pernía-Andrade & Jonas 2014 share).
4. **Lamellar DG inhibition and mossy topography** (for the half-DG lesion test):
   - DG (30,000 cells) and CA3 (3,400 cells) are divided into 10 septotemporal lamellae (3,000 DG and 340 CA3 cells per lamella, matching the ~2,000–3,000 cell lamellar scale of Amaral et al. 1990 / Sabolek et al. 2009 / Espinoza et al. 2018).
   - Each DG lamella has its own local feedback inhibition (2% target = 60 cells per lamella, 4% saturation = 120 cells), and each CA3 cell receives its 280 mossy inputs from its own lamella (topographic mossy projection).
   - **Half-DG lesion (`half_dg`):** 5 of 10 DG lamellae are silenced (0 active granule cells). Surviving lamellae stay at 2% active (300 active cells total, not 530 as in E54's global-inhibition takeover). CA3 cells in lesioned lamellae receive no mossy input and respond to perforant input alone; CA3 cells in intact lamellae keep normal mossy + perforant drive.
5. **Decision rule and criteria:** E52/E71 two-question rule (`B > n` recalled; recalled item is old if `sup > s` or familiarity `> c`, else similar), with `n` and `s` set strictly on 16 unseen background lists (seeds 0–1) to young adults' foil and repeat totals, and applied unchanged to 40 unseen evaluation lists (seeds 600–604, 8 lists/seed) and to all lesion arms.

## 2. Predictions (written before any run)

1. **P1 (Intact MST at `u = 0.07`, `R = 0.80`):** Matches young adults (`repeat 0.81/0.12/0.04`, `lure 0.40/0.48/0.08`, `foil 0.03/0.12/0.82`): lures old in `0.33–0.50`, lures similar in `0.40–0.60`, lures new `≤ 0.12`, foils new `≥ 0.80`.
2. **P2 (Fixes E71's `u = 0.19` collapse):** In E71 with `StreamDG`, `u = 0.19` called `32%` (`R = 0.80`) and `51%` (`R = 0.67`) of lures "new" (against people's `8%`). Under E92's Dale-compliant DG + E91 drive bursting, `u = 0.19` cuts lures called "new" by more than half (to `≤ 0.15` at `R = 0.80`).
3. **P3 (Patient BL graded half-DG lesion):** Unlike E54 (where removing half the DG left lures unchanged at `0.41 / 0.58 / 0.01`), `half_dg` with local lamellar inhibition and mossy topography shifts lures cleanly from `intact` toward `no_dg`: lures called "old" rise by **at least +0.15** above intact (into `0.55–0.85`, bracketing patient BL's `0.75`), lures called "similar" drop by **at least −0.15** (into `0.10–0.35`, bracketing BL's `0.125`), while repeats remain mostly "old" (`≥ 0.75`) and foils remain mostly "new" (`≥ 0.80`).
4. **P4 (Whole-DG lesion preserved):** `no_dg` keeps E52/E71's direction: lures mostly "old" (`≥ 0.65`) and almost never "similar" (`≤ 0.05`).

## 3. First-run failure and v2 amendment (2026-12-07)

The initial `D = 512` run (`results/e93_mst_u0.07_T0.68_R0.8.json`) failed P1–P3 (`intact`: repeat `0.534/0.057/0.409`, lure `0.206/0.105/0.688`, foil `0.032/0.022/0.945`; `half_dg`: lure `0.143/0.131/0.726`). Two bugs caused the failure:
1. `D = 512` produced birthday-paradox foil collisions (`B_foil = 0.199`, pushing criterion `n` up to `0.276` above 69% of lures and 41% of repeats).
2. The runner left E47's old `mossy_recall = 0.2` and uncalibrated recall gain in place, and silenced DG at study with global CA3 feedforward inhibition still active—suppressing the 5 lesioned lamellae to zero study potentiation.

We preserve `results/e93_mst_u0.07_T0.68_R0.8.json` and run E93 v2 (`results/e93_v2_mst_<cond>_R<r>.json`) with four clean, zero-behaviour-fit fixes:
1. **`dg_4x10_s1.0_D2048`** (`D = 2,048` co-tuned EC assemblies, 4 columns × 10 positive log-normal synapses, $\sigma_{\ln w} = 1.0$, per-cell homeostatic weight normalization; Turrigiano 2008).
2. **`WATSON_RATES` + `mossy_recall = 1.0` + drive-determined 65% granule bursting** (matching E91/E92), with CA3 recall gain multiplier calibrated on 1 background list so `intact` fires ~68 cells (2% of 3,400).
3. **Graded lamellar DG silencing at recall on the same stored memory** (exact parallel to E52/E71's `no_dg` arm, zero free parameters): `0` (`intact`), `2` (`lesion_20`), `3` (`lesion_30`), `5` (`half_dg`, patient BL), `7` (`lesion_70`), and `10` (`no_dg`) of 10 lamellae silenced at recall.
4. **Full unseen evaluation:** 16 background lists (seeds 0–3, 4 lists/seed) to lock criteria `n` and `s`, evaluated unchanged on 40 unseen evaluation lists (seeds 600–609, 4 lists/seed) across all four `(u, R)` conditions (`u ∈ {0.07, 0.19}`, `R ∈ {0.80, 0.67}`).
