# E12 tables

Built by `scripts/make_e12_table.py`. Evaluation seeds 300 to 309; means over seeds ± one standard deviation. People (Stark and colleagues 2013, ages 20 to 39): REC 0.786, LDI 0.360, p(old | lure) 0.403. E10's hippocampus alone with the vision code: REC 0.753, LDI 0.336, p(old | lure) 0.014.

## Check K1: overlap on evaluation lists (list 0 of each seed)

For event_lo and event_hi (run as cycle_lo and cycle_hi) the check is the union of the paired picture end; the per-event code's own overlap is the second column.

| end | layer II overlap, per-event code | perirhinal overlap | K1 overlap | all inside 0.07 to 0.19 | share of drawings per cell, sd | cells no drawing drives |
|---|---|---|---|---|---|---|
| picture_lo | 0.164 ± 0.003 | 0.262 ± 0.005 | 0.164 ± 0.003 | yes | 0.198 | 0.001 |

## picture_lo: closer lures

η 0.00159641 (drop 0.4400). Share of perforant synapses potentiated per list: 0.172.

| cell | arm | REC | LDI | p(old \| lure) | p(similar \| lure) | p(old \| foil) | p(old \| lure) C1 to C5 |
|---|---|---|---|---|---|---|---|
| rule A, repeat anchor, P1 | intact | 0.444 ± 0.035 | 0.084 ± 0.018 | 0.447 ± 0.024 | 0.207 | 0.515 | 0.456, 0.453, 0.449, 0.445, 0.430 |
| rule A, repeat anchor, P1 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule A, repeat anchor, P1 | hippocampus removed | 0.301 ± 0.029 | 0.000 ± 0.000 | 0.444 ± 0.024 | 0.000 | 0.515 | 0.452, 0.450, 0.447, 0.443, 0.429 |
| rule A, repeat anchor, P1 | 57% of CA1 removed | 0.427 ± 0.035 | 0.081 ± 0.016 | 0.446 ± 0.024 | 0.203 | 0.515 | 0.456, 0.452, 0.448, 0.445, 0.430 |
| rule A, repeat anchor, P2 | intact | 0.945 ± 0.013 | 0.108 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.003 | 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule A, repeat anchor, P2 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule A, repeat anchor, P2 | hippocampus removed | 0.818 ± 0.009 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 | 0.002 | 0.000, 0.000, 0.000, 0.000, 0.000 |
| rule A, repeat anchor, P2 | 57% of CA1 removed | 0.927 ± 0.007 | 0.104 ± 0.024 | 0.003 ± 0.002 | 0.386 | 0.003 | 0.006, 0.004, 0.003, 0.003, 0.001 |
| rule A, repeat anchor, P3 | intact | 0.948 ± 0.013 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.002 | 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule A, repeat anchor, P3 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule A, repeat anchor, P3 | hippocampus removed | 0.829 ± 0.011 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 | 0.001 | 0.000, 0.000, 0.000, 0.000, 0.000 |
| rule A, repeat anchor, P3 | 57% of CA1 removed | 0.929 ± 0.006 | 0.102 ± 0.023 | 0.003 ± 0.002 | 0.386 | 0.001 | 0.006, 0.004, 0.003, 0.003, 0.001 |
| rule A, foil anchor, P1 | intact | 0.780 ± 0.028 | 0.112 ± 0.026 | 0.023 ± 0.003 | 0.385 | 0.034 | 0.028, 0.024, 0.026, 0.021, 0.016 |
| rule A, foil anchor, P1 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule A, foil anchor, P1 | hippocampus removed | 0.087 ± 0.024 | 0.000 ± 0.000 | 0.019 ± 0.004 | 0.000 | 0.033 | 0.021, 0.020, 0.022, 0.018, 0.015 |
| rule A, foil anchor, P1 | 57% of CA1 removed | 0.702 ± 0.023 | 0.107 ± 0.024 | 0.022 ± 0.004 | 0.377 | 0.033 | 0.027, 0.024, 0.024, 0.020, 0.016 |
| rule A, foil anchor, P2 | intact | 0.948 ± 0.009 | 0.131 ± 0.026 | 0.006 ± 0.002 | 0.393 | 0.034 | 0.009, 0.006, 0.006, 0.004, 0.003 |
| rule A, foil anchor, P2 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule A, foil anchor, P2 | hippocampus removed | 0.924 ± 0.008 | 0.000 ± 0.000 | 0.002 ± 0.001 | 0.000 | 0.034 | 0.003, 0.002, 0.001, 0.001, 0.001 |
| rule A, foil anchor, P2 | 57% of CA1 removed | 0.944 ± 0.008 | 0.127 ± 0.024 | 0.005 ± 0.002 | 0.385 | 0.034 | 0.008, 0.006, 0.004, 0.004, 0.002 |
| rule A, foil anchor, P3 | intact | 0.955 ± 0.006 | 0.136 ± 0.026 | 0.005 ± 0.002 | 0.393 | 0.037 | 0.008, 0.006, 0.005, 0.003, 0.002 |
| rule A, foil anchor, P3 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule A, foil anchor, P3 | hippocampus removed | 0.947 ± 0.005 | 0.000 ± 0.000 | 0.001 ± 0.001 | 0.000 | 0.036 | 0.001, 0.001, 0.001, 0.000, 0.001 |
| rule A, foil anchor, P3 | 57% of CA1 removed | 0.954 ± 0.006 | 0.131 ± 0.024 | 0.004 ± 0.002 | 0.385 | 0.036 | 0.007, 0.006, 0.003, 0.003, 0.002 |
| rule B, repeat anchor, P1 | intact | 0.443 ± 0.044 | 0.106 ± 0.027 | 0.260 ± 0.016 | 0.394 | 0.351 | 0.253, 0.258, 0.255, 0.258, 0.276 |
| rule B, repeat anchor, P1 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P1 | hippocampus removed | 0.301 ± 0.029 | 0.000 ± 0.000 | 0.444 ± 0.024 | 0.000 | 0.515 | 0.452, 0.450, 0.447, 0.443, 0.429 |
| rule B, repeat anchor, P1 | 57% of CA1 removed | 0.359 ± 0.032 | 0.102 ± 0.024 | 0.263 ± 0.016 | 0.386 | 0.353 | 0.257, 0.263, 0.253, 0.264, 0.278 |
| rule B, repeat anchor, P2 | intact | 0.789 ± 0.035 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.002 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P2 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P2 | hippocampus removed | 0.818 ± 0.009 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 | 0.002 | 0.000, 0.000, 0.000, 0.000, 0.000 |
| rule B, repeat anchor, P2 | 57% of CA1 removed | 0.708 ± 0.024 | 0.102 ± 0.024 | 0.003 ± 0.002 | 0.386 | 0.001 | 0.006, 0.004, 0.003, 0.003, 0.001 |
| rule B, repeat anchor, P3 | intact | 0.790 ± 0.035 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P3 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P3 | hippocampus removed | 0.829 ± 0.011 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 | 0.001 | 0.000, 0.000, 0.000, 0.000, 0.000 |
| rule B, repeat anchor, P3 | 57% of CA1 removed | 0.709 ± 0.025 | 0.102 ± 0.024 | 0.003 ± 0.002 | 0.386 | 0.001 | 0.006, 0.004, 0.003, 0.003, 0.001 |
| rule B, foil anchor, P1 | intact | 0.767 ± 0.033 | 0.106 ± 0.027 | 0.014 ± 0.002 | 0.394 | 0.019 | 0.017, 0.014, 0.016, 0.012, 0.011 |
| rule B, foil anchor, P1 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, foil anchor, P1 | hippocampus removed | 0.087 ± 0.024 | 0.000 ± 0.000 | 0.019 ± 0.004 | 0.000 | 0.033 | 0.021, 0.020, 0.022, 0.018, 0.015 |
| rule B, foil anchor, P1 | 57% of CA1 removed | 0.682 ± 0.026 | 0.102 ± 0.024 | 0.013 ± 0.002 | 0.386 | 0.020 | 0.017, 0.014, 0.014, 0.011, 0.011 |
| rule B, foil anchor, P2 | intact | 0.784 ± 0.035 | 0.106 ± 0.027 | 0.005 ± 0.002 | 0.394 | 0.009 | 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule B, foil anchor, P2 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, foil anchor, P2 | hippocampus removed | 0.924 ± 0.008 | 0.000 ± 0.000 | 0.002 ± 0.001 | 0.000 | 0.034 | 0.003, 0.002, 0.001, 0.001, 0.001 |
| rule B, foil anchor, P2 | 57% of CA1 removed | 0.704 ± 0.024 | 0.102 ± 0.024 | 0.004 ± 0.002 | 0.386 | 0.009 | 0.006, 0.005, 0.003, 0.003, 0.002 |
| rule B, foil anchor, P3 | intact | 0.787 ± 0.035 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.007 | 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule B, foil anchor, P3 | perirhinal module removed | 0.785 ± 0.036 | 0.106 ± 0.027 | 0.004 ± 0.002 | 0.394 | 0.001 | 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, foil anchor, P3 | hippocampus removed | 0.947 ± 0.005 | 0.000 ± 0.000 | 0.001 ± 0.001 | 0.000 | 0.036 | 0.001, 0.001, 0.001, 0.000, 0.001 |
| rule B, foil anchor, P3 | 57% of CA1 removed | 0.707 ± 0.025 | 0.102 ± 0.024 | 0.004 ± 0.002 | 0.386 | 0.006 | 0.006, 0.005, 0.003, 0.003, 0.002 |

### picture_lo: predictions per cell (E11's H1 to H5 on closer lures)

| cell | prediction | outcome | numbers |
|---|---|---|---|
| rule A, repeat anchor, P1 | H1 | supported | p(old | lure) 0.447 (people 0.403; hippocampus alone 0.004) |
| rule A, repeat anchor, P1 | H2 | falsified | REC 0.444 (0.786; alone 0.785), LDI 0.084 (0.360; alone 0.106), p(old | foil) 0.515 |
| rule A, repeat anchor, P1 | H3 | supported | p(old | lure) C1 to C5 0.456, 0.453, 0.449, 0.445, 0.430 |
| rule A, repeat anchor, P1 | H4 | supported | removing the module lowers p(old | lure) by 0.443 (10/10 seeds, p = 0.00195) and p(old | repeat) by 0.174 (10/10, p = 0.00195) |
| rule A, repeat anchor, P1 | H5 (hippocampus removed) | supported | p(old | lure) 0.444 against 0.447 intact (fall +0.002); p(similar | lure) falls by 0.207 (10/10 seeds); p(new | lure) 0.556 |
| rule A, repeat anchor, P1 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.446 against 0.447 intact (fall +0.001); p(similar | lure) falls by 0.004 (9/10 seeds); p(new | lure) 0.351 |
| rule A, repeat anchor, P1 | 7 | held | physiology checks C1 and C2 |
| rule A, repeat anchor, P2 | H1 | falsified | p(old | lure) 0.004 (people 0.403; hippocampus alone 0.004) |
| rule A, repeat anchor, P2 | H2 | weakened | REC 0.945 (0.786; alone 0.785), LDI 0.108 (0.360; alone 0.106), p(old | foil) 0.003 |
| rule A, repeat anchor, P2 | H3 | supported | p(old | lure) C1 to C5 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule A, repeat anchor, P2 | H4 | weakened | removing the module lowers p(old | lure) by 0.000 (2/10 seeds, p = 0.109) and p(old | repeat) by 0.162 (10/10, p = 0.00195) |
| rule A, repeat anchor, P2 | H5 (hippocampus removed) | supported | p(old | lure) 0.000 against 0.004 intact (fall +0.004); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 1.000 |
| rule A, repeat anchor, P2 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.003 against 0.004 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.611 |
| rule A, repeat anchor, P2 | 7 | held | physiology checks C1 and C2 |
| rule A, repeat anchor, P3 | H1 | falsified | p(old | lure) 0.004 (people 0.403; hippocampus alone 0.004) |
| rule A, repeat anchor, P3 | H2 | weakened | REC 0.948 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.002 |
| rule A, repeat anchor, P3 | H3 | supported | p(old | lure) C1 to C5 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule A, repeat anchor, P3 | H4 | weakened | removing the module lowers p(old | lure) by 0.000 (1/10 seeds, p = 0.0215) and p(old | repeat) by 0.164 (10/10, p = 0.00195) |
| rule A, repeat anchor, P3 | H5 (hippocampus removed) | supported | p(old | lure) 0.000 against 0.004 intact (fall +0.004); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 1.000 |
| rule A, repeat anchor, P3 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.003 against 0.004 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.611 |
| rule A, repeat anchor, P3 | 7 | held | physiology checks C1 and C2 |
| rule A, foil anchor, P1 | H1 | falsified | p(old | lure) 0.023 (people 0.403; hippocampus alone 0.004) |
| rule A, foil anchor, P1 | H2 | weakened | REC 0.780 (0.786; alone 0.785), LDI 0.112 (0.360; alone 0.106), p(old | foil) 0.034 |
| rule A, foil anchor, P1 | H3 | supported | p(old | lure) C1 to C5 0.028, 0.024, 0.026, 0.021, 0.016 |
| rule A, foil anchor, P1 | H4 | falsified | removing the module lowers p(old | lure) by 0.019 (10/10 seeds, p = 0.00195) and p(old | repeat) by 0.028 (10/10, p = 0.00195) |
| rule A, foil anchor, P1 | H5 (hippocampus removed) | supported | p(old | lure) 0.019 against 0.023 intact (fall +0.004); p(similar | lure) falls by 0.385 (10/10 seeds); p(new | lure) 0.981 |
| rule A, foil anchor, P1 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.022 against 0.023 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.601 |
| rule A, foil anchor, P1 | 7 | held | physiology checks C1 and C2 |
| rule A, foil anchor, P2 | H1 | falsified | p(old | lure) 0.006 (people 0.403; hippocampus alone 0.004) |
| rule A, foil anchor, P2 | H2 | weakened | REC 0.948 (0.786; alone 0.785), LDI 0.131 (0.360; alone 0.106), p(old | foil) 0.034 |
| rule A, foil anchor, P2 | H3 | supported | p(old | lure) C1 to C5 0.009, 0.006, 0.006, 0.004, 0.003 |
| rule A, foil anchor, P2 | H4 | weakened | removing the module lowers p(old | lure) by 0.001 (10/10 seeds, p = 0.00195) and p(old | repeat) by 0.196 (10/10, p = 0.00195) |
| rule A, foil anchor, P2 | H5 (hippocampus removed) | supported | p(old | lure) 0.002 against 0.006 intact (fall +0.004); p(similar | lure) falls by 0.393 (10/10 seeds); p(new | lure) 0.998 |
| rule A, foil anchor, P2 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.005 against 0.006 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.610 |
| rule A, foil anchor, P2 | 7 | held | physiology checks C1 and C2 |
| rule A, foil anchor, P3 | H1 | falsified | p(old | lure) 0.005 (people 0.403; hippocampus alone 0.004) |
| rule A, foil anchor, P3 | H2 | weakened | REC 0.955 (0.786; alone 0.785), LDI 0.136 (0.360; alone 0.106), p(old | foil) 0.037 |
| rule A, foil anchor, P3 | H3 | supported | p(old | lure) C1 to C5 0.008, 0.006, 0.005, 0.003, 0.002 |
| rule A, foil anchor, P3 | H4 | weakened | removing the module lowers p(old | lure) by 0.001 (8/10 seeds, p = 0.109) and p(old | repeat) by 0.206 (10/10, p = 0.00195) |
| rule A, foil anchor, P3 | H5 (hippocampus removed) | supported | p(old | lure) 0.001 against 0.005 intact (fall +0.004); p(similar | lure) falls by 0.393 (10/10 seeds); p(new | lure) 0.999 |
| rule A, foil anchor, P3 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.004 against 0.005 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.611 |
| rule A, foil anchor, P3 | 7 | held | physiology checks C1 and C2 |
| rule B, repeat anchor, P1 | H1 | supported | p(old | lure) 0.260 (people 0.403; hippocampus alone 0.004) |
| rule B, repeat anchor, P1 | H2 | falsified | REC 0.443 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.351 |
| rule B, repeat anchor, P1 | H3 | falsified | p(old | lure) C1 to C5 0.253, 0.258, 0.255, 0.258, 0.276 |
| rule B, repeat anchor, P1 | H4 | weakened | removing the module lowers p(old | lure) by 0.256 (10/10 seeds, p = 0.00195) and p(old | repeat) by 0.008 (10/10, p = 0.00195) |
| rule B, repeat anchor, P1 | H5 (hippocampus removed) | supported | p(old | lure) 0.444 against 0.260 intact (fall -0.184); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 0.556 |
| rule B, repeat anchor, P1 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.263 against 0.260 intact (fall -0.003); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.351 |
| rule B, repeat anchor, P1 | 7 | held | physiology checks C1 and C2 |
| rule B, repeat anchor, P2 | H1 | falsified | p(old | lure) 0.004 (people 0.403; hippocampus alone 0.004) |
| rule B, repeat anchor, P2 | H2 | weakened | REC 0.789 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.002 |
| rule B, repeat anchor, P2 | H3 | supported | p(old | lure) C1 to C5 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P2 | H4 | falsified | removing the module lowers p(old | lure) by 0.000 (0/10 seeds, p = 0.00195) and p(old | repeat) by 0.005 (10/10, p = 0.00195) |
| rule B, repeat anchor, P2 | H5 (hippocampus removed) | supported | p(old | lure) 0.000 against 0.004 intact (fall +0.004); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 1.000 |
| rule B, repeat anchor, P2 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.003 against 0.004 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.611 |
| rule B, repeat anchor, P2 | 7 | held | physiology checks C1 and C2 |
| rule B, repeat anchor, P3 | H1 | falsified | p(old | lure) 0.004 (people 0.403; hippocampus alone 0.004) |
| rule B, repeat anchor, P3 | H2 | weakened | REC 0.790 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.001 |
| rule B, repeat anchor, P3 | H3 | supported | p(old | lure) C1 to C5 0.007, 0.005, 0.004, 0.003, 0.002 |
| rule B, repeat anchor, P3 | H4 | falsified | removing the module lowers p(old | lure) by 0.000 (0/10 seeds, p = 0.00195) and p(old | repeat) by 0.005 (10/10, p = 0.00195) |
| rule B, repeat anchor, P3 | H5 (hippocampus removed) | supported | p(old | lure) 0.000 against 0.004 intact (fall +0.004); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 1.000 |
| rule B, repeat anchor, P3 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.003 against 0.004 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.611 |
| rule B, repeat anchor, P3 | 7 | held | physiology checks C1 and C2 |
| rule B, foil anchor, P1 | H1 | falsified | p(old | lure) 0.014 (people 0.403; hippocampus alone 0.004) |
| rule B, foil anchor, P1 | H2 | weakened | REC 0.767 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.019 |
| rule B, foil anchor, P1 | H3 | supported | p(old | lure) C1 to C5 0.017, 0.014, 0.016, 0.012, 0.011 |
| rule B, foil anchor, P1 | H4 | falsified | removing the module lowers p(old | lure) by 0.010 (10/10 seeds, p = 0.00195) and p(old | repeat) by 0.001 (2/10, p = 0.109) |
| rule B, foil anchor, P1 | H5 (hippocampus removed) | supported | p(old | lure) 0.019 against 0.014 intact (fall -0.005); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 0.981 |
| rule B, foil anchor, P1 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.013 against 0.014 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.601 |
| rule B, foil anchor, P1 | 7 | held | physiology checks C1 and C2 |
| rule B, foil anchor, P2 | H1 | falsified | p(old | lure) 0.005 (people 0.403; hippocampus alone 0.004) |
| rule B, foil anchor, P2 | H2 | weakened | REC 0.784 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.009 |
| rule B, foil anchor, P2 | H3 | supported | p(old | lure) C1 to C5 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule B, foil anchor, P2 | H4 | falsified | removing the module lowers p(old | lure) by 0.000 (6/10 seeds, p = 0.754) and p(old | repeat) by 0.007 (10/10, p = 0.00195) |
| rule B, foil anchor, P2 | H5 (hippocampus removed) | supported | p(old | lure) 0.002 against 0.005 intact (fall +0.003); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 0.998 |
| rule B, foil anchor, P2 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.004 against 0.005 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.610 |
| rule B, foil anchor, P2 | 7 | held | physiology checks C1 and C2 |
| rule B, foil anchor, P3 | H1 | falsified | p(old | lure) 0.004 (people 0.403; hippocampus alone 0.004) |
| rule B, foil anchor, P3 | H2 | weakened | REC 0.787 (0.786; alone 0.785), LDI 0.106 (0.360; alone 0.106), p(old | foil) 0.007 |
| rule B, foil anchor, P3 | H3 | supported | p(old | lure) C1 to C5 0.007, 0.005, 0.005, 0.003, 0.002 |
| rule B, foil anchor, P3 | H4 | falsified | removing the module lowers p(old | lure) by 0.000 (4/10 seeds, p = 0.754) and p(old | repeat) by 0.008 (10/10, p = 0.00195) |
| rule B, foil anchor, P3 | H5 (hippocampus removed) | supported | p(old | lure) 0.001 against 0.004 intact (fall +0.004); p(similar | lure) falls by 0.394 (10/10 seeds); p(new | lure) 0.999 |
| rule B, foil anchor, P3 | H5 (57% of CA1 removed) | weakened | p(old | lure) 0.004 against 0.004 intact (fall +0.001); p(similar | lure) falls by 0.008 (9/10 seeds); p(new | lure) 0.611 |
| rule B, foil anchor, P3 | 7 | held | physiology checks C1 and C2 |

### picture_lo: other-drawer lures, intact

| cell | REC | LDI | p(old \| lure) |
|---|---|---|---|
| rule A, repeat anchor, P1 | 0.444 | 0.007 | 0.500 |
| rule A, repeat anchor, P2 | 0.945 | 0.009 | 0.005 |
| rule A, repeat anchor, P3 | 0.948 | 0.011 | 0.001 |
| rule A, foil anchor, P1 | 0.780 | 0.012 | 0.026 |
| rule A, foil anchor, P2 | 0.948 | 0.011 | 0.035 |
| rule A, foil anchor, P3 | 0.955 | 0.013 | 0.035 |
| rule B, repeat anchor, P1 | 0.443 | 0.011 | 0.332 |
| rule B, repeat anchor, P2 | 0.789 | 0.011 | 0.001 |
| rule B, repeat anchor, P3 | 0.790 | 0.011 | 0.001 |
| rule B, foil anchor, P1 | 0.767 | 0.011 | 0.012 |
| rule B, foil anchor, P2 | 0.784 | 0.011 | 0.009 |
| rule B, foil anchor, P3 | 0.787 | 0.011 | 0.007 |

