# E28 protocol: perirhinal familiarity signals against IT's, and the separations they would give

Written after the sources were read and before any separation was computed. Not edited after computing.

## Background

Recognition memory can rest on familiarity, a sense of having seen an item with no details attached. Three patients with hippocampal damage, from familiarity alone, separate repeated objects from new foils by 1.42 and similar lures from foils by 0.68 foil standard deviations (sd) (Kirwan and colleagues 2012). The model's familiarity module takes its input from area TE of inferior temporal cortex (IT). E26 and E27 measured, in IT units recorded by Jannuzi and colleagues 2026, that one viewing lowers the response by 6% to 15%, that this repetition suppression is absent for the first 150 to 200 ms after image onset, peaks at 450 to 650 ms and is gone by 700 ms in monkey 2, and that the equal-weight sum of all recorded units separates repeats from novel images by at most 1.19 to 1.30 novel sd on single trials (0.42 within a session) and lures by at most 0.32. IT read this way gives less than the patients.

Perirhinal cortex receives TE's output and is intact in those patients. E28 asks whether perirhinal (and entorhinal) recordings show a larger or longer-lasting single-exposure decrement than IT, and what separation such values would give in E23/E26's calculation.

## Sources read in full text before this protocol

Fahy, Riches and Brown 1993 (monkey; Table 1 by area); Li, Miller and Desimone 1993 (monkey anterior-ventral IT spanning TE and area 36); Hölscher, Rolls and Xiang 2003 (monkey perirhinal, long-term familiarity); Thome and colleagues 2012 (monkey perirhinal, CA3, TF; passive viewing); von Linstow Roloff, Muller and Brown 2016 (rat perirhinal); Baruchin and colleagues 2018 (mouse perirhinal, passive viewing); Rutishauser, Mamelak and Schuman 2006 (human hippocampus and amygdala; read as the published chapter text); Rutishauser and colleagues 2015 (human hippocampus and amygdala). Xiang and Brown 1998, Zhu, Brown and Aggleton 1995 and Riches, Wilson and Brown 1991 could not be opened in full text; their abstracts are listed in the sources file and none of their numbers is used.

Values that the arithmetic uses (all denominators visually responsive neurons unless stated):

- Share with a significant decrement on the first repeat (paired t test, p < 0.05, spikes counted over 1 s in the task and 2 s for objects): perirhinal 51 of 552 (9%), lateral entorhinal 8 of 58 (14%), TE1 23 of 161 (14%), TE2 9 of 54 (17%) (Fahy 1993, Table 1). Anterior-ventral IT: 13 of 72 (18%) after 3 intervening trials (Li 1993). Passive viewing: perirhinal 2 of 67 (3%) (Thome 2012).
- Size of the decrement in significantly decremental neurons: "typically 50%" for the first repetition (Fahy 1993, Discussion). Li 1993: in the 25 decrementing cells, first and second presentations have similar magnitudes until late in the response; the plateau after 6 to 8 repetitions is about 40% of the peak.
- Persistence: in lateral entorhinal plus perirhinal cortex plus TG, 14% of tested decremental neurons had spans under 5 intervening stimuli and 21% under 20, against 41% for TE plus the superior temporal sulcus fundus; familiarity differences lasted over 5 min in all tested, over 20 min in at least 12, and over 24 h in all 6 tested (Fahy 1993). Anterior-ventral IT decrements bridged more than 150 intervening stimuli, about 5 min (Li 1993).
- Time course: the perirhinal example neuron's response latency and differential latency were both 140 ms; a lateral entorhinal example had a response latency of about 150 ms and a differential latency of about 260 ms (Fahy 1993, Figs. 2 and 3). In Li 1993 the response began about 70 ms after onset and the first-against-second difference appeared more than 100 ms after response onset.

## Arithmetic (no model runs)

Script `scripts/e28_perirhinal_arithmetic.py`, output `results/e28_perirhinal_arithmetic.json`.

1. **Perirhinal population decrement.** d_PRh = (share with significant decrement) × (their typical decrement), treating non-significant neurons as unchanged, so a lower bound on the population mean if those neurons have small decrements, and an upper bound on what the significant ones contribute. Values: 0.09 × 0.5 = 0.046 (Fahy, perirhinal), 0.18 × 0.5 = 0.090 (Li's share with Fahy's size), 0.03 × 0.5 = 0.015 (Thome's passive share). Beside it, IT d_vivo 0.059, 0.086 and 0.116 (E26).
2. **Equal-weight sum.** Holding IT's unit counts, rates, trial noise and shared variance (E26), single-trial separation is linear in the population mean drop: z = z_IT × d / d_IT, from E26's 300 to 500 ms values (pooled 1.07, 0.59, 1.13; within session 0.36, 0.16, 0.25). Needed d for 1.42: d_IT × 1.42 / z_IT.
3. **Persistence of the decrement through the viewing.** If the fractional decrement is held over a counting window T at constant rate and Poisson-like noise, z grows as √(T / 200 ms). Needed T for 1.42 at each d. Set beside the windows over which perirhinal decrements were significant (1,000 and 2,000 ms, Fahy 1993) and beside IT's measured window (suppression between about 200 and 650 ms, E27). ρ, trial-noise variance over image-signal variance, scales as 200 ms / T under the same assumption; E27 measured a slower fall in IT (5.1 to 2.3 for a fivefold longer window), which is reported beside it.
4. **E26's module separation** (Triple-N recorded IT code, half-peak threshold, L = 30 and 128, E26's lists and seeds) at d ∈ {0.015, 0.046, 0.090} and the IT values, with recorded noise ρ = 4.4 (200 ms) and ρ scaled to 1,000 and 2,000 ms windows (0.88, 0.44), plus ρ = 2.0, 1.0 and 0.25 to locate the needed ρ. Lures as T × repeats, T = 0.29 to 0.41 (E25).

## Predictions

1. **Share.** The perirhinal share of visually responsive neurons with a significant single-repeat decrement (9%) is not larger than TE1 and TE2 in the same study (14% to 17%).
2. **Population decrement.** d_PRh from step 1 lies between 0.015 and 0.090, not above IT's 0.059 to 0.116.
3. **Equal-weight sum.** At d_PRh from step 1, pooled z stays below 1.42 for every candidate. The needed d is 0.10 to 0.16 pooled and above 0.45 within a session.
4. **Persistence.** At IT-sized d, the needed window is under 1,200 ms in each population, inside the 1,000 to 2,000 ms perirhinal counting windows and beyond IT's measured suppression window.
5. **Module separation.** With ρ = 4.4, every d candidate gives repeats below 0.70 at L = 30. With ρ = 0.88, repeats stay below 1.42 at d ≤ 0.090; reaching 1.42 needs ρ at or below about 0.44 at d of 0.09 or more. Lures stay below 0.68 unless repeats exceed 1.66.
6. **Verdict.** Recorded perirhinal cortex does not show a larger single-exposure decrement than IT; it shows longer persistence across intervening items and time. Whether a decrement holds at full size over 1 to 2 s of viewing, which the arithmetic needs, is not measured in any source read.

## Stop rules

- No model or module runs; E26's separation arithmetic only.
- No value enters the model from this experiment. Needed values are reported as needed values.
- If E26's tabulated L = 30 values at ρ = 4.4 and d = 0.0856 (0.64) do not reproduce within 0.03, stop and find the difference before reporting anything else.
