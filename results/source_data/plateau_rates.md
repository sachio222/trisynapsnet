# Plateau potentials reach 7.6% of all CA3 cells in a session, and 23% to 30% of CA3 place cells

When a mouse runs laps along a track, some hippocampal pyramidal cells fire at one spot on each lap; that spot is the cell's place field, and a cell with one is a place cell. A place field can appear in a single lap. Bittner and colleagues showed in region CA1 that this happens when a cell fires a dendritic plateau potential, a depolarisation of about 40 mV that lasts hundreds of milliseconds. The plateau strengthens every input that was active within a few seconds of it, so the cell starts firing where the plateau happened. This one-shot rule is behavioural-timescale synaptic plasticity (BTSP). Li and colleagues 2024 found the same kind of plasticity in region CA3, with a time window symmetric around the plateau.

The model that uses these values stores a pattern by giving each CA3 cell that joins the pattern a plateau with probability p. Its recorded p of 5% to 9% combines three numbers with three different units, and none of them is the share of participating cells that had a plateau:

- 14 of 185 CA3 cells had natural plateaus over a whole recording session on a familiar belt (Li 2024). The denominator counts every recorded cell, silent ones included.
- 3 of 63 CA3 plateaus formed a new place field (Balind 2026). This is a share of plateau events, not of cells.
- 9% of CA3 place fields in a novel environment started on the first lap (Dong 2021). This is a share of fields, and the paper detects no plateaus.

Measured against cells that take part in the map, the recorded shares are higher than 15% to 19%. In Li 2024, 46 of the same 185 cells were place cells. The preprint of that paper says the 14 plateaus arose "in neurons lacking a PF or outside of an existing PF in PCs", so the group mixes cells without a field and place cells, and neither version reports the split. If all 14 are among the 46, 30% of CA3 place cells had a plateau in one session; if none are, 14 of 60 cells that hold a field by the end, or 23% (both computed here). Balind 2026 counts per event (43% of plateaus were in tuned cells) and gives no per-cell share. In CA1, about 55% of place cells showed BTSP signatures on a new belt (Vaidya 2025), and about 60% of new fields were BTSP-like on the first exposure to a novel environment, against below 40% later (Priestley 2022). Measured against all cells, 15% to 19% matches one CA1 value: 30.5% of imaged neurons were place cells each day and about 55% of those showed BTSP signatures, so about 17% of imaged CA1 neurons per day (computed here). No CA3 study gives a plateau share in a novel environment; Balind 2026 recorded only two CA3 plateaus in novel corridors, in one cell.

Per lap, plateaus are rare in every condition: 0.06 to 0.08 per lap per active CA1 place cell (Vaidya 2025), and 5.3% of laps in novel against 4.8% in familiar mazes (Cohen 2017, computed from their counts). In a novel environment the share of fields formed by BTSP rises more than the per-lap plateau rate does.

## CA3

| Value | Unit | Condition | Source and location |
|---|---|---|---|
| 14 of 185 cells (7.6%) had natural plateaus that formed or moved a field | share of recorded cells, one session | familiar belt, natural | Li 2024, Results, Fig. 2A, B |
| 46 of 185 cells (25%) were place cells | share of recorded cells | familiar | Li 2024, Results, Fig. 1B, C |
| Plateau cells include cells "lacking a PF" and existing place cells; no split given | cells | familiar, natural | Li preprint 2023, Results, Fig. 1G, H |
| Computed: 14/60 = 23% to 14/46 = 30% of place cells | share of place cells, one session | familiar | from Li 2024 |
| 43% of plateaus were in tuned cells; 86% of those inside the field | share of plateau events | mostly familiar | Balind 2026, Results |
| 60 of 70 cells changed after induced plateaus | per induced cell, 5.8 laps | familiar, induced | Li 2024, Results, Fig. 2F to M |
| 3 of 63 plateaus (5%) formed a new field; 68 plateaus in 17 cells | per plateau event | familiar, natural | Balind 2026, Results, Fig. 4 |
| 2 plateaus in 1 cell, none formed a field | events | novel corridor | Balind 2026, Results |
| Computed: 28.3% active × 34.6% tuned = 9.8% of imaged cells tuned | share of imaged cells | familiar | from Balind 2026, Fig. 1K |
| 9% of fields started on lap 1 (CA1: 30%) | share of place fields | novel, first lap | Dong 2021, Results, Fig. 2d, e |
| Fitted 0.17% (novel) and 0.15% (familiar) BTSP events per spike | per spike, model fit | novel and familiar | Madar preprint 2023, Fig. 4 legend |

## CA1, for comparison

| Value | Unit | Condition | Source and location |
|---|---|---|---|
| 0.06 ± 0.001 (imaging) and 0.08 ± 0.02 (whole-cell) plateaus per lap | per active place cell per lap | new belt, 7 days, natural | Vaidya 2025, Results, Extended Data Fig. 5 |
| 30.5% of imaged neurons were place cells each day | share of imaged cells | new belt, 7 days | Vaidya 2025, Results, Fig. 1 |
| About 55% of place cells showed BTSP signatures | share of place cells | new belt, 7 days | Vaidya 2025, Discussion |
| Computed: 0.305 × 0.55 = 17% of imaged neurons per day | share of imaged cells | new belt | from Vaidya 2025 |
| Nearly 60% of new fields BTSP-like on first novel exposure; below 40% otherwise | share of place fields | novel against familiar | Priestley 2022, Results, Fig. 5E |
| 10 of 190 laps (novel) and 11 of 228 laps (familiar) had a plateau | per active cell-lap | novel and familiar, natural | Cohen 2017, Results |
| 3.8 ± 0.8 plateaus per 100 spikes; 1.7 with entorhinal input silenced | per spike | familiar | Bittner 2015, Results, Fig. 3g |
| 116 of 279 fields (42%) started on lap 1; 35 on lap 2 | share of place fields | novel, first exposure | Sheffield 2017, Results, Fig. 1F1 |
| 311 BTSP-like against 58 other new fields (84% of classified) | share of new fields | familiar, after 17 silent laps | Sumegi 2025, Results, Fig. 2 |

Bittner 2017, Milstein 2021 and Grienberger and Magee 2022 were read in full; their texts give no share of cells per experience (natural plateaus appear only as counts without a denominator, or in figures). The journal version of the Madar paper (Nature Neuroscience 2025) was not read; its preprint was.

Every entry, with DOI, exact quote, species, preparation and the full text it was read from, is in `plateau_rates.json`. All values are from mice.
