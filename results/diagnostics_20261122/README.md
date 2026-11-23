# Diagnostic runs of 22 November 2026

Post hoc, unscored, on lists already used (background seeds 0 to 3, list 0, unless a file says otherwise). Scripts are in `scripts/diagnostics_20261122/`; run them from the repository root.

| result file | script |
|---|---|
| cause_*.json, cause2_*.json, cause3_*.json | cause.py, cause2.py, cause3.py (one-change controls; repeated in results/e10_controls.json by scripts/e10_controls.py) |
| sweep1_*.json | sweep1.py (dentate strength, study only) |
| sweep2_*.json to sweep5_*.json | sweep2.py, sweep3.py, sweep4.py (recall at the sweep's points; sweep4.py also wrote sweep5) |
| sweep6_*.json | sweep6.py (recall at the recording-based cell) |
| transmission.txt | transmission2.py |
| voltage_rule.txt | voltage_rule.py |
| ec_overlap_of_the_code.txt | ec_norm2.py |
| threshold_test_1.txt | theta_test.py |
| threshold_test_2a.txt, threshold_test_2b.txt | theta_test2.py with argument 0 and 1 |
| threshold_test_3a.txt, threshold_test_3b.txt | theta_test3.py with argument 0 and 1 |
| dg_off_gain_a.json, dg_off_gain_b.json | dg_off_gain.py |
| plateau_test_a.json, _b.json, _c.json | plateau_test.py with p 0.076, 0.3 and 1.0 (provisional plateau rule), code in use |
| plateau_test_d.json, _e.json, _f.json | plateau_test.py with 0.076:0.5, 0.3:0.5 and 1.0:0.5 (half of each entorhinal code kept in place, similarity about 0.09) |

transmission.py, ec_norm.py and recall_check.py are earlier versions kept for the record; their output is not saved here.
