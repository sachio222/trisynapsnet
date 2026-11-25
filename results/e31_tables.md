# E31 tables: combination rules side by side

Built by `scripts/e31_tables.py` from `results/e31_scores.json`. Means over evaluation seeds 300 to 309; each cell gives the range over response share, lure transfer and decrementing share (8 settings). Criteria from background foils, seeds 0 to 9. Slope: least-squares slope of each lure's p(old) on its cosine similarity to its studied source in the vision code (positive = fewer old answers to less similar lures, people's direction). Quintiles Q1 (most similar) to Q5 use edges 0.705, 0.779, 0.850, 0.931 from the lures' own similarities.

Rule B at the familiarity anchor and the hippocampus-removed arm reproduce E30's ten-seed scores to 2e-16; rules A and c agree to 0.

## Intact model against people

| Noise end, window | Readout | Rule | REC | LDI | p(old \| lure) | p(old \| foil) | slope | direction |
|---|---|---|---|---|---|---|---|---|
| People (Stark 2013) | | | 0.786 | 0.360 | 0.403 | 0.026 | positive | falls |
| Perirhinal stage removed | | | 0.753 | 0.336 | 0.014 | 0.000 | 0.176 | falls as similarity falls (people's) |
| Low, 200 ms | P1 | a1 summed strength | 0.866 to 0.915 | 0.095 to 0.117 | 0.183 to 0.215 | 0.035 to 0.037 | 1.31 to 1.46 | falls as similarity falls (people's) |
| Low, 200 ms | P1 | a2 summed strength, hippocampus for similar | 0.866 to 0.915 | 0.173 to 0.201 | 0.183 to 0.215 | 0.035 to 0.037 | 1.31 to 1.46 | falls as similarity falls (people's) |
| Low, 200 ms | P1 | b recall-to-reject veto, fam anchor | 0.003 to 0.026 | 0.336 | 0.012 to 0.017 | 0.018 to 0.024 | -0.07 to -0.05 | rises as similarity falls |
| Low, 200 ms | P1 | b, combined anchor | 0.005 to 0.028 | 0.336 | 0.014 to 0.020 | 0.021 to 0.029 | -0.09 to -0.06 | rises as similarity falls |
| Low, 200 ms | P1 | B recall first, fam anchor | 0.728 to 0.735 | 0.336 | 0.026 to 0.030 | 0.018 to 0.024 | 0.09 to 0.12 | falls as similarity falls (people's) |
| Low, 200 ms | P1 | B, combined anchor | 0.724 to 0.732 | 0.336 | 0.028 to 0.033 | 0.021 to 0.029 | 0.08 to 0.11 | falls as similarity falls (people's) |
| Low, 200 ms | P1 | A = c, fam anchor | 0.732 to 0.743 | 0.321 to 0.327 | 0.042 to 0.053 | 0.023 to 0.033 | 0.17 to 0.18 | falls as similarity falls (people's) |
| Low, 200 ms | P1 | A = c, combined anchor | 0.732 to 0.743 | 0.321 to 0.327 | 0.042 to 0.053 | 0.023 to 0.033 | 0.17 to 0.18 | falls as similarity falls (people's) |
| Low, 200 ms | P2 | a1 summed strength | 0.963 to 0.967 | 0.095 to 0.167 | 0.415 to 0.574 | 0.033 to 0.037 | 1.73 to 1.83 | falls as similarity falls (people's) |
| Low, 200 ms | P2 | a2 summed strength, hippocampus for similar | 0.963 to 0.967 | -0.100 to 0.005 | 0.415 to 0.574 | 0.033 to 0.037 | 1.73 to 1.83 | falls as similarity falls (people's) |
| Low, 200 ms | P2 | b recall-to-reject veto, fam anchor | 0.730 to 0.734 | 0.336 | 0.088 to 0.177 | 0.018 to 0.022 | -0.82 to -0.39 | rises as similarity falls |
| Low, 200 ms | P2 | b, combined anchor | 0.722 to 0.730 | 0.336 | 0.099 to 0.197 | 0.023 to 0.030 | -0.89 to -0.45 | rises as similarity falls |
| Low, 200 ms | P2 | B recall first, fam anchor | 0.731 to 0.735 | 0.336 | 0.099 to 0.185 | 0.018 to 0.022 | -0.72 to -0.25 | rises as similarity falls |
| Low, 200 ms | P2 | B, combined anchor | 0.723 to 0.730 | 0.336 | 0.110 to 0.204 | 0.023 to 0.030 | -0.80 to -0.31 | rises as similarity falls |
| Low, 200 ms | P2 | A = c, fam anchor | 0.970 to 0.977 | 0.094 to 0.223 | 0.220 to 0.434 | 0.023 to 0.030 | 0.07 to 0.16 | falls as similarity falls (people's) |
| Low, 200 ms | P2 | A = c, combined anchor | 0.970 to 0.977 | 0.094 to 0.223 | 0.220 to 0.434 | 0.023 to 0.030 | 0.07 to 0.16 | falls as similarity falls (people's) |
| Low, 200 ms | P3 | a1 summed strength | 0.962 to 0.970 | -0.205 to -0.183 | 0.987 to 1.000 | 0.030 to 0.038 | -0.00 to 0.11 | flat or mixed |
| Low, 200 ms | P3 | a2 summed strength, hippocampus for similar | 0.962 to 0.970 | -0.222 to -0.215 | 0.987 to 1.000 | 0.030 to 0.038 | -0.00 to 0.11 | flat or mixed |
| Low, 200 ms | P3 | b recall-to-reject veto, fam anchor | 0.733 to 0.737 | 0.336 | 0.416 to 0.416 | 0.016 to 0.021 | -1.94 | rises as similarity falls |
| Low, 200 ms | P3 | b, combined anchor | 0.727 to 0.734 | 0.336 | 0.416 to 0.416 | 0.019 to 0.026 | -1.94 | rises as similarity falls |
| Low, 200 ms | P3 | B recall first, fam anchor | 0.733 to 0.737 | 0.336 | 0.416 to 0.416 | 0.016 to 0.021 | -1.94 | rises as similarity falls |
| Low, 200 ms | P3 | B, combined anchor | 0.727 to 0.734 | 0.336 | 0.416 to 0.416 | 0.019 to 0.026 | -1.94 | rises as similarity falls |
| Low, 200 ms | P3 | A = c, fam anchor | 0.973 to 0.977 | -0.241 to -0.240 | 0.999 to 1.000 | 0.023 to 0.027 | -0.00 | flat or mixed |
| Low, 200 ms | P3 | A = c, combined anchor | 0.973 to 0.977 | -0.241 to -0.240 | 0.999 to 1.000 | 0.023 to 0.027 | -0.00 | flat or mixed |
| Low, 2 s | P1 | a1 summed strength | 0.889 to 0.933 | 0.101 to 0.140 | 0.170 to 0.220 | 0.029 to 0.034 | 1.28 to 1.48 | falls as similarity falls (people's) |
| Low, 2 s | P1 | a2 summed strength, hippocampus for similar | 0.889 to 0.933 | 0.166 to 0.210 | 0.170 to 0.220 | 0.029 to 0.034 | 1.28 to 1.48 | falls as similarity falls (people's) |
| Low, 2 s | P1 | b recall-to-reject veto, fam anchor | 0.014 to 0.054 | 0.336 | 0.009 to 0.021 | 0.013 to 0.024 | -0.11 to -0.05 | flat or mixed |
| Low, 2 s | P1 | b, combined anchor | 0.014 to 0.061 | 0.336 | 0.010 to 0.024 | 0.016 to 0.028 | -0.13 to -0.05 | rises as similarity falls |
| Low, 2 s | P1 | B recall first, fam anchor | 0.729 to 0.739 | 0.336 | 0.023 to 0.034 | 0.013 to 0.024 | 0.06 to 0.12 | falls as similarity falls (people's) |
| Low, 2 s | P1 | B, combined anchor | 0.725 to 0.737 | 0.336 | 0.024 to 0.037 | 0.016 to 0.028 | 0.04 to 0.12 | flat or mixed |
| Low, 2 s | P1 | A = c, fam anchor | 0.737 to 0.749 | 0.311 to 0.328 | 0.037 to 0.065 | 0.019 to 0.029 | 0.16 to 0.18 | falls as similarity falls (people's) |
| Low, 2 s | P1 | A = c, combined anchor | 0.737 to 0.749 | 0.311 to 0.328 | 0.037 to 0.065 | 0.019 to 0.029 | 0.16 to 0.18 | falls as similarity falls (people's) |
| Low, 2 s | P2 | a1 summed strength | 0.966 to 0.970 | -0.062 to 0.092 | 0.624 to 0.844 | 0.030 to 0.034 | 0.92 to 1.67 | falls as similarity falls (people's) |
| Low, 2 s | P2 | a2 summed strength, hippocampus for similar | 0.966 to 0.970 | -0.206 to -0.132 | 0.624 to 0.844 | 0.030 to 0.034 | 0.92 to 1.67 | falls as similarity falls (people's) |
| Low, 2 s | P2 | b recall-to-reject veto, fam anchor | 0.728 to 0.739 | 0.336 | 0.197 to 0.365 | 0.014 to 0.025 | -1.70 to -0.93 | rises as similarity falls |
| Low, 2 s | P2 | b, combined anchor | 0.721 to 0.737 | 0.336 | 0.207 to 0.374 | 0.016 to 0.032 | -1.74 to -0.97 | rises as similarity falls |
| Low, 2 s | P2 | B recall first, fam anchor | 0.728 to 0.739 | 0.336 | 0.205 to 0.366 | 0.014 to 0.025 | -1.68 to -0.82 | rises as similarity falls |
| Low, 2 s | P2 | B, combined anchor | 0.721 to 0.737 | 0.336 | 0.215 to 0.375 | 0.016 to 0.032 | -1.73 to -0.87 | rises as similarity falls |
| Low, 2 s | P2 | A = c, fam anchor | 0.969 to 0.980 | -0.171 to 0.063 | 0.484 to 0.879 | 0.020 to 0.031 | -0.00 to 0.08 | flat or mixed |
| Low, 2 s | P2 | A = c, combined anchor | 0.969 to 0.980 | -0.171 to 0.063 | 0.484 to 0.879 | 0.020 to 0.031 | -0.00 to 0.08 | flat or mixed |
| Low, 2 s | P3 | a1 summed strength | 0.955 to 0.966 | -0.200 to -0.187 | 1.000 | 0.034 to 0.045 | 0.00 | flat or mixed |
| Low, 2 s | P3 | a2 summed strength, hippocampus for similar | 0.955 to 0.966 | -0.218 to -0.210 | 1.000 | 0.034 to 0.045 | 0.00 | flat or mixed |
| Low, 2 s | P3 | b recall-to-reject veto, fam anchor | 0.730 to 0.738 | 0.336 | 0.416 | 0.015 to 0.023 | -1.94 | rises as similarity falls |
| Low, 2 s | P3 | b, combined anchor | 0.727 to 0.733 | 0.336 | 0.416 | 0.020 to 0.027 | -1.94 | rises as similarity falls |
| Low, 2 s | P3 | B recall first, fam anchor | 0.730 to 0.738 | 0.336 | 0.416 | 0.015 to 0.023 | -1.94 | rises as similarity falls |
| Low, 2 s | P3 | B, combined anchor | 0.727 to 0.733 | 0.336 | 0.416 | 0.020 to 0.027 | -1.94 | rises as similarity falls |
| Low, 2 s | P3 | A = c, fam anchor | 0.968 to 0.979 | -0.241 to -0.237 | 1.000 | 0.021 to 0.032 | 0.00 | flat or mixed |
| Low, 2 s | P3 | A = c, combined anchor | 0.968 to 0.979 | -0.241 to -0.237 | 1.000 | 0.021 to 0.032 | 0.00 | flat or mixed |
| High, 200 ms | P1 | a1 summed strength | 0.851 to 0.892 | 0.095 to 0.122 | 0.174 to 0.197 | 0.033 to 0.039 | 1.28 to 1.38 | falls as similarity falls (people's) |
| High, 200 ms | P1 | a2 summed strength, hippocampus for similar | 0.851 to 0.892 | 0.188 to 0.209 | 0.174 to 0.197 | 0.033 to 0.039 | 1.28 to 1.38 | falls as similarity falls (people's) |
| High, 200 ms | P1 | b recall-to-reject veto, fam anchor | -0.002 to 0.006 | 0.336 | 0.011 to 0.013 | 0.020 to 0.024 | -0.06 to -0.04 | flat or mixed |
| High, 200 ms | P1 | b, combined anchor | -0.001 to 0.009 | 0.336 | 0.013 to 0.018 | 0.026 to 0.029 | -0.08 to -0.05 | rises as similarity falls |
| High, 200 ms | P1 | B recall first, fam anchor | 0.729 to 0.733 | 0.336 | 0.024 to 0.027 | 0.020 to 0.024 | 0.11 to 0.13 | falls as similarity falls (people's) |
| High, 200 ms | P1 | B, combined anchor | 0.723 to 0.727 | 0.336 | 0.026 to 0.031 | 0.026 to 0.029 | 0.09 to 0.12 | falls as similarity falls (people's) |
| High, 200 ms | P1 | A = c, fam anchor | 0.729 to 0.734 | 0.325 to 0.326 | 0.040 to 0.046 | 0.025 to 0.032 | 0.16 to 0.19 | falls as similarity falls (people's) |
| High, 200 ms | P1 | A = c, combined anchor | 0.729 to 0.734 | 0.325 to 0.326 | 0.040 to 0.046 | 0.025 to 0.032 | 0.16 to 0.19 | falls as similarity falls (people's) |
| High, 200 ms | P2 | a1 summed strength | 0.957 to 0.964 | 0.126 to 0.172 | 0.223 to 0.270 | 0.034 to 0.040 | 1.52 to 1.67 | falls as similarity falls (people's) |
| High, 200 ms | P2 | a2 summed strength, hippocampus for similar | 0.957 to 0.964 | 0.120 to 0.163 | 0.223 to 0.270 | 0.034 to 0.040 | 1.52 to 1.67 | falls as similarity falls (people's) |
| High, 200 ms | P2 | b recall-to-reject veto, fam anchor | 0.090 to 0.102 | 0.336 | 0.017 to 0.026 | 0.022 to 0.024 | -0.12 to -0.07 | rises as similarity falls |
| High, 200 ms | P2 | b, combined anchor | 0.105 to 0.125 | 0.336 | 0.019 to 0.032 | 0.023 to 0.029 | -0.15 to -0.08 | rises as similarity falls |
| High, 200 ms | P2 | B recall first, fam anchor | 0.729 to 0.731 | 0.336 | 0.030 to 0.039 | 0.022 to 0.024 | 0.05 to 0.09 | flat or mixed |
| High, 200 ms | P2 | B, combined anchor | 0.723 to 0.729 | 0.336 | 0.032 to 0.045 | 0.023 to 0.029 | 0.01 to 0.08 | flat or mixed |
| High, 200 ms | P2 | A = c, fam anchor | 0.760 to 0.768 | 0.309 to 0.318 | 0.054 to 0.075 | 0.027 to 0.032 | 0.15 to 0.18 | falls as similarity falls (people's) |
| High, 200 ms | P2 | A = c, combined anchor | 0.760 to 0.768 | 0.309 to 0.318 | 0.054 to 0.075 | 0.027 to 0.032 | 0.15 to 0.18 | falls as similarity falls (people's) |
| High, 200 ms | P3 | a1 summed strength | 0.964 to 0.971 | 0.193 to 0.228 | 0.280 to 0.356 | 0.028 to 0.035 | 1.86 to 2.10 | falls as similarity falls (people's) |
| High, 200 ms | P3 | a2 summed strength, hippocampus for similar | 0.964 to 0.971 | 0.038 to 0.105 | 0.280 to 0.356 | 0.028 to 0.035 | 1.86 to 2.10 | falls as similarity falls (people's) |
| High, 200 ms | P3 | b recall-to-reject veto, fam anchor | 0.232 to 0.279 | 0.336 | 0.021 to 0.035 | 0.021 to 0.023 | -0.16 to -0.09 | rises as similarity falls |
| High, 200 ms | P3 | b, combined anchor | 0.282 to 0.410 | 0.336 | 0.024 to 0.048 | 0.023 to 0.032 | -0.22 to -0.11 | rises as similarity falls |
| High, 200 ms | P3 | B recall first, fam anchor | 0.729 to 0.732 | 0.336 | 0.034 to 0.048 | 0.021 to 0.023 | 0.00 to 0.07 | flat or mixed |
| High, 200 ms | P3 | B, combined anchor | 0.721 to 0.730 | 0.336 | 0.037 to 0.060 | 0.023 to 0.032 | -0.07 to 0.06 | flat or mixed |
| High, 200 ms | P3 | A = c, fam anchor | 0.815 to 0.825 | 0.296 to 0.311 | 0.064 to 0.094 | 0.026 to 0.030 | 0.15 to 0.17 | falls as similarity falls (people's) |
| High, 200 ms | P3 | A = c, combined anchor | 0.815 to 0.825 | 0.296 to 0.311 | 0.064 to 0.094 | 0.026 to 0.030 | 0.15 to 0.17 | falls as similarity falls (people's) |
| High, 2 s | P1 | a1 summed strength | 0.881 to 0.916 | 0.100 to 0.123 | 0.176 to 0.214 | 0.030 to 0.040 | 1.32 to 1.45 | falls as similarity falls (people's) |
| High, 2 s | P1 | a2 summed strength, hippocampus for similar | 0.881 to 0.916 | 0.173 to 0.205 | 0.176 to 0.214 | 0.030 to 0.040 | 1.32 to 1.45 | falls as similarity falls (people's) |
| High, 2 s | P1 | b recall-to-reject veto, fam anchor | 0.005 to 0.024 | 0.336 | 0.009 to 0.016 | 0.016 to 0.025 | -0.07 to -0.04 | flat or mixed |
| High, 2 s | P1 | b, combined anchor | 0.007 to 0.026 | 0.336 | 0.012 to 0.018 | 0.020 to 0.028 | -0.09 to -0.06 | rises as similarity falls |
| High, 2 s | P1 | B recall first, fam anchor | 0.728 to 0.736 | 0.336 | 0.023 to 0.029 | 0.016 to 0.025 | 0.10 to 0.13 | falls as similarity falls (people's) |
| High, 2 s | P1 | B, combined anchor | 0.725 to 0.733 | 0.336 | 0.025 to 0.031 | 0.020 to 0.028 | 0.08 to 0.11 | falls as similarity falls (people's) |
| High, 2 s | P1 | A = c, fam anchor | 0.733 to 0.742 | 0.320 to 0.327 | 0.039 to 0.051 | 0.021 to 0.030 | 0.17 to 0.19 | falls as similarity falls (people's) |
| High, 2 s | P1 | A = c, combined anchor | 0.733 to 0.742 | 0.320 to 0.327 | 0.039 to 0.051 | 0.021 to 0.030 | 0.17 to 0.19 | falls as similarity falls (people's) |
| High, 2 s | P2 | a1 summed strength | 0.955 to 0.970 | 0.119 to 0.164 | 0.374 to 0.518 | 0.030 to 0.045 | 1.81 to 1.89 | falls as similarity falls (people's) |
| High, 2 s | P2 | a2 summed strength, hippocampus for similar | 0.955 to 0.970 | -0.062 to 0.030 | 0.374 to 0.518 | 0.030 to 0.045 | 1.81 to 1.89 | falls as similarity falls (people's) |
| High, 2 s | P2 | b recall-to-reject veto, fam anchor | 0.717 to 0.721 | 0.336 | 0.058 to 0.128 | 0.015 to 0.025 | -0.59 to -0.29 | rises as similarity falls |
| High, 2 s | P2 | b, combined anchor | 0.715 to 0.721 | 0.336 | 0.071 to 0.135 | 0.021 to 0.028 | -0.63 to -0.32 | rises as similarity falls |
| High, 2 s | P2 | B recall first, fam anchor | 0.729 to 0.738 | 0.336 | 0.070 to 0.138 | 0.015 to 0.025 | -0.47 to -0.15 | rises as similarity falls |
| High, 2 s | P2 | B, combined anchor | 0.725 to 0.732 | 0.336 | 0.082 to 0.144 | 0.021 to 0.028 | -0.51 to -0.18 | rises as similarity falls |
| High, 2 s | P2 | A = c, fam anchor | 0.965 to 0.975 | 0.162 to 0.263 | 0.148 to 0.319 | 0.020 to 0.030 | 0.07 to 0.16 | falls as similarity falls (people's) |
| High, 2 s | P2 | A = c, combined anchor | 0.965 to 0.975 | 0.162 to 0.263 | 0.148 to 0.319 | 0.020 to 0.030 | 0.07 to 0.16 | falls as similarity falls (people's) |
| High, 2 s | P3 | a1 summed strength | 0.954 to 0.972 | -0.195 to -0.088 | 0.879 to 0.989 | 0.028 to 0.046 | 0.09 to 0.73 | falls as similarity falls (people's) |
| High, 2 s | P3 | a2 summed strength, hippocampus for similar | 0.954 to 0.972 | -0.228 to -0.209 | 0.879 to 0.989 | 0.028 to 0.046 | 0.09 to 0.73 | falls as similarity falls (people's) |
| High, 2 s | P3 | b recall-to-reject veto, fam anchor | 0.729 to 0.737 | 0.336 | 0.358 to 0.416 | 0.016 to 0.024 | -1.94 to -1.68 | rises as similarity falls |
| High, 2 s | P3 | b, combined anchor | 0.725 to 0.734 | 0.336 | 0.368 to 0.416 | 0.019 to 0.028 | -1.94 to -1.71 | rises as similarity falls |
| High, 2 s | P3 | B recall first, fam anchor | 0.729 to 0.737 | 0.336 | 0.360 to 0.416 | 0.016 to 0.024 | -1.94 to -1.65 | rises as similarity falls |
| High, 2 s | P3 | B, combined anchor | 0.725 to 0.734 | 0.336 | 0.369 to 0.416 | 0.019 to 0.028 | -1.94 to -1.69 | rises as similarity falls |
| High, 2 s | P3 | A = c, fam anchor | 0.969 to 0.977 | -0.240 to -0.163 | 0.867 to 0.999 | 0.023 to 0.031 | -0.00 to 0.02 | flat or mixed |
| High, 2 s | P3 | A = c, combined anchor | 0.969 to 0.977 | -0.240 to -0.163 | 0.867 to 0.999 | 0.023 to 0.031 | -0.00 to 0.02 | flat or mixed |

## p(old | lure) by similarity quintile, intact

| Noise end, window | Readout | Rule | Q1 (most similar) | Q2 | Q3 | Q4 | Q5 (least) | slope within lure level |
|---|---|---|---|---|---|---|---|---|
| Perirhinal stage removed | | | 0.069 | 0.000 | 0.000 | 0.000 | 0.000 | 0.09 |
| Low, 200 ms | P1 | a1 summed strength | 0.542 to 0.603 | 0.186 to 0.226 | 0.087 to 0.125 | 0.056 to 0.075 | 0.037 to 0.049 | 0.83 to 0.98 |
| Low, 200 ms | P1 | a2 summed strength, hippocampus for similar | 0.542 to 0.603 | 0.186 to 0.226 | 0.087 to 0.125 | 0.056 to 0.075 | 0.037 to 0.049 | 0.83 to 0.98 |
| Low, 200 ms | P1 | b recall-to-reject veto, fam anchor | 0.002 to 0.004 | 0.005 to 0.009 | 0.013 to 0.020 | 0.018 to 0.023 | 0.020 to 0.029 | -0.07 to -0.04 |
| Low, 200 ms | P1 | b, combined anchor | 0.002 to 0.004 | 0.007 to 0.010 | 0.015 to 0.023 | 0.021 to 0.027 | 0.024 to 0.035 | -0.08 to -0.06 |
| Low, 200 ms | P1 | B recall first, fam anchor | 0.070 to 0.070 | 0.005 to 0.009 | 0.013 to 0.020 | 0.018 to 0.023 | 0.020 to 0.029 | 0.02 to 0.05 |
| Low, 200 ms | P1 | B, combined anchor | 0.070 to 0.071 | 0.007 to 0.010 | 0.015 to 0.023 | 0.021 to 0.027 | 0.024 to 0.035 | 0.01 to 0.03 |
| Low, 200 ms | P1 | A = c, fam anchor | 0.096 to 0.107 | 0.028 to 0.038 | 0.030 to 0.040 | 0.029 to 0.037 | 0.029 to 0.040 | 0.08 to 0.10 |
| Low, 200 ms | P1 | A = c, combined anchor | 0.096 to 0.107 | 0.028 to 0.038 | 0.030 to 0.040 | 0.029 to 0.037 | 0.029 to 0.040 | 0.08 to 0.10 |
| Low, 200 ms | P2 | a1 summed strength | 0.834 to 0.930 | 0.496 to 0.689 | 0.327 to 0.529 | 0.244 to 0.421 | 0.174 to 0.312 | 1.36 to 1.48 |
| Low, 200 ms | P2 | a2 summed strength, hippocampus for similar | 0.834 to 0.930 | 0.496 to 0.689 | 0.327 to 0.529 | 0.244 to 0.421 | 0.174 to 0.312 | 1.36 to 1.48 |
| Low, 200 ms | P2 | b recall-to-reject veto, fam anchor | 0.018 to 0.038 | 0.043 to 0.091 | 0.095 to 0.195 | 0.125 to 0.260 | 0.153 to 0.315 | -0.75 to -0.35 |
| Low, 200 ms | P2 | b, combined anchor | 0.020 to 0.042 | 0.051 to 0.101 | 0.105 to 0.217 | 0.142 to 0.291 | 0.174 to 0.347 | -0.83 to -0.40 |
| Low, 200 ms | P2 | B recall first, fam anchor | 0.073 to 0.078 | 0.043 to 0.091 | 0.095 to 0.195 | 0.125 to 0.260 | 0.153 to 0.315 | -0.70 to -0.27 |
| Low, 200 ms | P2 | B, combined anchor | 0.073 to 0.079 | 0.051 to 0.101 | 0.105 to 0.217 | 0.142 to 0.291 | 0.174 to 0.347 | -0.78 to -0.33 |
| Low, 200 ms | P2 | A = c, fam anchor | 0.256 to 0.467 | 0.210 to 0.421 | 0.209 to 0.443 | 0.212 to 0.429 | 0.206 to 0.418 | 0.02 to 0.12 |
| Low, 200 ms | P2 | A = c, combined anchor | 0.256 to 0.467 | 0.210 to 0.421 | 0.209 to 0.443 | 0.212 to 0.429 | 0.206 to 0.418 | 0.02 to 0.12 |
| Low, 200 ms | P3 | a1 summed strength | 1.000 | 0.997 to 1.000 | 0.991 to 1.000 | 0.983 to 1.000 | 0.965 to 1.000 | -0.00 to 0.13 |
| Low, 200 ms | P3 | a2 summed strength, hippocampus for similar | 1.000 | 0.997 to 1.000 | 0.991 to 1.000 | 0.983 to 1.000 | 0.965 to 1.000 | -0.00 to 0.13 |
| Low, 200 ms | P3 | b recall-to-reject veto, fam anchor | 0.088 | 0.216 | 0.441 to 0.442 | 0.593 to 0.595 | 0.741 to 0.742 | -1.77 |
| Low, 200 ms | P3 | b, combined anchor | 0.088 | 0.216 | 0.442 to 0.442 | 0.593 to 0.595 | 0.741 to 0.742 | -1.77 |
| Low, 200 ms | P3 | B recall first, fam anchor | 0.088 | 0.216 | 0.441 to 0.442 | 0.593 to 0.595 | 0.741 to 0.742 | -1.77 |
| Low, 200 ms | P3 | B, combined anchor | 0.088 | 0.216 | 0.442 to 0.442 | 0.593 to 0.595 | 0.741 to 0.742 | -1.77 |
| Low, 200 ms | P3 | A = c, fam anchor | 0.999 to 1.000 | 0.998 to 1.000 | 0.999 to 1.000 | 0.998 to 1.000 | 0.999 to 1.000 | -0.00 |
| Low, 200 ms | P3 | A = c, combined anchor | 0.999 to 1.000 | 0.998 to 1.000 | 0.999 to 1.000 | 0.998 to 1.000 | 0.999 to 1.000 | -0.00 |
| Low, 2 s | P1 | a1 summed strength | 0.523 to 0.620 | 0.168 to 0.234 | 0.080 to 0.127 | 0.047 to 0.075 | 0.032 to 0.054 | 0.82 to 0.99 |
| Low, 2 s | P1 | a2 summed strength, hippocampus for similar | 0.523 to 0.620 | 0.168 to 0.234 | 0.080 to 0.127 | 0.047 to 0.075 | 0.032 to 0.054 | 0.82 to 0.99 |
| Low, 2 s | P1 | b recall-to-reject veto, fam anchor | 0.002 to 0.005 | 0.005 to 0.014 | 0.009 to 0.023 | 0.011 to 0.027 | 0.019 to 0.039 | -0.11 to -0.05 |
| Low, 2 s | P1 | b, combined anchor | 0.002 to 0.006 | 0.006 to 0.015 | 0.010 to 0.025 | 0.013 to 0.032 | 0.021 to 0.049 | -0.13 to -0.05 |
| Low, 2 s | P1 | B recall first, fam anchor | 0.070 to 0.070 | 0.005 to 0.014 | 0.009 to 0.023 | 0.011 to 0.027 | 0.019 to 0.039 | -0.02 to 0.04 |
| Low, 2 s | P1 | B, combined anchor | 0.070 to 0.071 | 0.006 to 0.015 | 0.010 to 0.025 | 0.013 to 0.032 | 0.021 to 0.049 | -0.05 to 0.04 |
| Low, 2 s | P1 | A = c, fam anchor | 0.094 to 0.117 | 0.025 to 0.055 | 0.022 to 0.053 | 0.018 to 0.049 | 0.026 to 0.049 | 0.06 to 0.09 |
| Low, 2 s | P1 | A = c, combined anchor | 0.094 to 0.117 | 0.025 to 0.055 | 0.022 to 0.053 | 0.018 to 0.049 | 0.026 to 0.049 | 0.06 to 0.09 |
| Low, 2 s | P2 | a1 summed strength | 0.950 to 0.990 | 0.742 to 0.920 | 0.576 to 0.848 | 0.483 to 0.781 | 0.367 to 0.680 | 0.90 to 1.44 |
| Low, 2 s | P2 | a2 summed strength, hippocampus for similar | 0.950 to 0.990 | 0.742 to 0.920 | 0.576 to 0.848 | 0.483 to 0.781 | 0.367 to 0.680 | 0.90 to 1.44 |
| Low, 2 s | P2 | b recall-to-reject veto, fam anchor | 0.038 to 0.078 | 0.096 to 0.191 | 0.213 to 0.385 | 0.286 to 0.516 | 0.350 to 0.654 | -1.56 to -0.83 |
| Low, 2 s | P2 | b, combined anchor | 0.041 to 0.080 | 0.103 to 0.194 | 0.224 to 0.396 | 0.301 to 0.531 | 0.368 to 0.669 | -1.60 to -0.86 |
| Low, 2 s | P2 | B recall first, fam anchor | 0.078 to 0.085 | 0.096 to 0.191 | 0.213 to 0.385 | 0.286 to 0.516 | 0.350 to 0.654 | -1.55 to -0.78 |
| Low, 2 s | P2 | B, combined anchor | 0.078 to 0.086 | 0.103 to 0.194 | 0.224 to 0.396 | 0.301 to 0.531 | 0.368 to 0.669 | -1.59 to -0.81 |
| Low, 2 s | P2 | A = c, fam anchor | 0.508 to 0.887 | 0.479 to 0.879 | 0.472 to 0.878 | 0.478 to 0.872 | 0.482 to 0.880 | -0.03 to 0.05 |
| Low, 2 s | P2 | A = c, combined anchor | 0.508 to 0.887 | 0.479 to 0.879 | 0.472 to 0.878 | 0.478 to 0.872 | 0.482 to 0.880 | -0.03 to 0.05 |
| Low, 2 s | P3 | a1 summed strength | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.00 |
| Low, 2 s | P3 | a2 summed strength, hippocampus for similar | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.00 |
| Low, 2 s | P3 | b recall-to-reject veto, fam anchor | 0.088 | 0.216 | 0.442 | 0.595 | 0.742 | -1.77 |
| Low, 2 s | P3 | b, combined anchor | 0.088 | 0.216 | 0.442 | 0.595 | 0.742 | -1.77 |
| Low, 2 s | P3 | B recall first, fam anchor | 0.088 | 0.216 | 0.442 | 0.595 | 0.742 | -1.77 |
| Low, 2 s | P3 | B, combined anchor | 0.088 | 0.216 | 0.442 | 0.595 | 0.742 | -1.77 |
| Low, 2 s | P3 | A = c, fam anchor | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.00 |
| Low, 2 s | P3 | A = c, combined anchor | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.00 |
| High, 200 ms | P1 | a1 summed strength | 0.525 to 0.573 | 0.175 to 0.202 | 0.083 to 0.106 | 0.054 to 0.063 | 0.034 to 0.044 | 0.81 to 0.90 |
| High, 200 ms | P1 | a2 summed strength, hippocampus for similar | 0.525 to 0.573 | 0.175 to 0.202 | 0.083 to 0.106 | 0.054 to 0.063 | 0.034 to 0.044 | 0.81 to 0.90 |
| High, 200 ms | P1 | b recall-to-reject veto, fam anchor | 0.002 to 0.004 | 0.005 to 0.008 | 0.012 to 0.016 | 0.015 to 0.019 | 0.016 to 0.024 | -0.06 to -0.03 |
| High, 200 ms | P1 | b, combined anchor | 0.003 to 0.005 | 0.006 to 0.010 | 0.013 to 0.022 | 0.020 to 0.025 | 0.020 to 0.032 | -0.08 to -0.05 |
| High, 200 ms | P1 | B recall first, fam anchor | 0.070 to 0.071 | 0.005 to 0.008 | 0.012 to 0.016 | 0.015 to 0.019 | 0.016 to 0.024 | 0.03 to 0.05 |
| High, 200 ms | P1 | B, combined anchor | 0.070 to 0.071 | 0.006 to 0.010 | 0.013 to 0.022 | 0.020 to 0.025 | 0.020 to 0.032 | 0.01 to 0.04 |
| High, 200 ms | P1 | A = c, fam anchor | 0.095 to 0.100 | 0.027 to 0.035 | 0.027 to 0.035 | 0.026 to 0.032 | 0.022 to 0.032 | 0.08 to 0.11 |
| High, 200 ms | P1 | A = c, combined anchor | 0.095 to 0.100 | 0.027 to 0.035 | 0.027 to 0.035 | 0.026 to 0.032 | 0.022 to 0.032 | 0.08 to 0.11 |
| High, 200 ms | P2 | a1 summed strength | 0.627 to 0.707 | 0.240 to 0.293 | 0.122 to 0.171 | 0.080 to 0.110 | 0.047 to 0.076 | 1.00 to 1.14 |
| High, 200 ms | P2 | a2 summed strength, hippocampus for similar | 0.627 to 0.707 | 0.240 to 0.293 | 0.122 to 0.171 | 0.080 to 0.110 | 0.047 to 0.076 | 1.00 to 1.14 |
| High, 200 ms | P2 | b recall-to-reject veto, fam anchor | 0.004 to 0.006 | 0.007 to 0.014 | 0.016 to 0.031 | 0.026 to 0.038 | 0.028 to 0.046 | -0.11 to -0.07 |
| High, 200 ms | P2 | b, combined anchor | 0.005 to 0.007 | 0.008 to 0.017 | 0.019 to 0.036 | 0.031 to 0.047 | 0.032 to 0.055 | -0.14 to -0.07 |
| High, 200 ms | P2 | B recall first, fam anchor | 0.070 to 0.071 | 0.007 to 0.014 | 0.016 to 0.031 | 0.026 to 0.038 | 0.028 to 0.046 | -0.03 to 0.02 |
| High, 200 ms | P2 | B, combined anchor | 0.070 to 0.071 | 0.008 to 0.017 | 0.019 to 0.036 | 0.031 to 0.047 | 0.032 to 0.055 | -0.06 to 0.01 |
| High, 200 ms | P2 | A = c, fam anchor | 0.109 to 0.124 | 0.041 to 0.064 | 0.038 to 0.067 | 0.043 to 0.062 | 0.038 to 0.062 | 0.06 to 0.10 |
| High, 200 ms | P2 | A = c, combined anchor | 0.109 to 0.124 | 0.041 to 0.064 | 0.038 to 0.067 | 0.043 to 0.062 | 0.038 to 0.062 | 0.06 to 0.10 |
| High, 200 ms | P3 | a1 summed strength | 0.782 to 0.870 | 0.297 to 0.416 | 0.148 to 0.235 | 0.102 to 0.153 | 0.065 to 0.111 | 1.20 to 1.47 |
| High, 200 ms | P3 | a2 summed strength, hippocampus for similar | 0.782 to 0.870 | 0.297 to 0.416 | 0.148 to 0.235 | 0.102 to 0.153 | 0.065 to 0.111 | 1.20 to 1.47 |
| High, 200 ms | P3 | b recall-to-reject veto, fam anchor | 0.005 to 0.008 | 0.008 to 0.019 | 0.020 to 0.039 | 0.033 to 0.050 | 0.036 to 0.062 | -0.16 to -0.09 |
| High, 200 ms | P3 | b, combined anchor | 0.007 to 0.010 | 0.011 to 0.026 | 0.023 to 0.053 | 0.036 to 0.068 | 0.042 to 0.085 | -0.21 to -0.10 |
| High, 200 ms | P3 | B recall first, fam anchor | 0.070 to 0.071 | 0.008 to 0.019 | 0.020 to 0.039 | 0.033 to 0.050 | 0.036 to 0.062 | -0.07 to -0.00 |
| High, 200 ms | P3 | B, combined anchor | 0.071 to 0.072 | 0.011 to 0.026 | 0.023 to 0.053 | 0.036 to 0.068 | 0.042 to 0.085 | -0.13 to -0.01 |
| High, 200 ms | P3 | A = c, fam anchor | 0.116 to 0.146 | 0.051 to 0.083 | 0.049 to 0.085 | 0.055 to 0.082 | 0.050 to 0.085 | 0.06 to 0.09 |
| High, 200 ms | P3 | A = c, combined anchor | 0.116 to 0.146 | 0.051 to 0.083 | 0.049 to 0.085 | 0.055 to 0.082 | 0.050 to 0.085 | 0.06 to 0.09 |
| High, 2 s | P1 | a1 summed strength | 0.535 to 0.596 | 0.181 to 0.232 | 0.083 to 0.121 | 0.049 to 0.071 | 0.030 to 0.051 | 0.84 to 0.94 |
| High, 2 s | P1 | a2 summed strength, hippocampus for similar | 0.535 to 0.596 | 0.181 to 0.232 | 0.083 to 0.121 | 0.049 to 0.071 | 0.030 to 0.051 | 0.84 to 0.94 |
| High, 2 s | P1 | b recall-to-reject veto, fam anchor | 0.002 to 0.004 | 0.005 to 0.010 | 0.011 to 0.017 | 0.012 to 0.020 | 0.017 to 0.028 | -0.07 to -0.04 |
| High, 2 s | P1 | b, combined anchor | 0.002 to 0.005 | 0.007 to 0.011 | 0.012 to 0.020 | 0.015 to 0.024 | 0.023 to 0.032 | -0.09 to -0.05 |
| High, 2 s | P1 | B recall first, fam anchor | 0.070 | 0.005 to 0.010 | 0.011 to 0.017 | 0.012 to 0.020 | 0.017 to 0.028 | 0.01 to 0.05 |
| High, 2 s | P1 | B, combined anchor | 0.070 | 0.007 to 0.011 | 0.012 to 0.020 | 0.015 to 0.024 | 0.023 to 0.032 | -0.00 to 0.03 |
| High, 2 s | P1 | A = c, fam anchor | 0.097 to 0.104 | 0.026 to 0.039 | 0.027 to 0.040 | 0.020 to 0.034 | 0.023 to 0.038 | 0.08 to 0.10 |
| High, 2 s | P1 | A = c, combined anchor | 0.097 to 0.104 | 0.026 to 0.039 | 0.027 to 0.040 | 0.020 to 0.034 | 0.023 to 0.038 | 0.08 to 0.10 |
| High, 2 s | P2 | a1 summed strength | 0.815 to 0.905 | 0.451 to 0.624 | 0.265 to 0.448 | 0.197 to 0.352 | 0.136 to 0.260 | 1.35 to 1.49 |
| High, 2 s | P2 | a2 summed strength, hippocampus for similar | 0.815 to 0.905 | 0.451 to 0.624 | 0.265 to 0.448 | 0.197 to 0.352 | 0.136 to 0.260 | 1.35 to 1.49 |
| High, 2 s | P2 | b recall-to-reject veto, fam anchor | 0.011 to 0.027 | 0.026 to 0.067 | 0.057 to 0.132 | 0.083 to 0.188 | 0.113 to 0.227 | -0.52 to -0.26 |
| High, 2 s | P2 | b, combined anchor | 0.013 to 0.029 | 0.033 to 0.070 | 0.072 to 0.144 | 0.098 to 0.197 | 0.131 to 0.239 | -0.58 to -0.28 |
| High, 2 s | P2 | B recall first, fam anchor | 0.071 to 0.076 | 0.026 to 0.067 | 0.057 to 0.132 | 0.083 to 0.188 | 0.113 to 0.227 | -0.46 to -0.18 |
| High, 2 s | P2 | B, combined anchor | 0.072 to 0.076 | 0.033 to 0.070 | 0.072 to 0.144 | 0.098 to 0.197 | 0.131 to 0.239 | -0.51 to -0.20 |
| High, 2 s | P2 | A = c, fam anchor | 0.187 to 0.363 | 0.137 to 0.307 | 0.135 to 0.301 | 0.132 to 0.319 | 0.150 to 0.311 | 0.01 to 0.11 |
| High, 2 s | P2 | A = c, combined anchor | 0.187 to 0.363 | 0.137 to 0.307 | 0.135 to 0.301 | 0.132 to 0.319 | 0.150 to 0.311 | 0.01 to 0.11 |
| High, 2 s | P3 | a1 summed strength | 0.994 to 1.000 | 0.944 to 0.998 | 0.882 to 0.992 | 0.827 to 0.986 | 0.751 to 0.969 | 0.11 to 0.73 |
| High, 2 s | P3 | a2 summed strength, hippocampus for similar | 0.994 to 1.000 | 0.944 to 0.998 | 0.882 to 0.992 | 0.827 to 0.986 | 0.751 to 0.969 | 0.11 to 0.73 |
| High, 2 s | P3 | b recall-to-reject veto, fam anchor | 0.075 to 0.088 | 0.182 to 0.216 | 0.380 to 0.442 | 0.512 to 0.594 | 0.642 to 0.741 | -1.77 to -1.53 |
| High, 2 s | P3 | b, combined anchor | 0.078 to 0.088 | 0.190 to 0.216 | 0.389 to 0.442 | 0.527 to 0.595 | 0.657 to 0.742 | -1.77 to -1.56 |
| High, 2 s | P3 | B recall first, fam anchor | 0.085 to 0.088 | 0.182 to 0.216 | 0.380 to 0.442 | 0.512 to 0.594 | 0.642 to 0.741 | -1.77 to -1.51 |
| High, 2 s | P3 | B, combined anchor | 0.086 to 0.088 | 0.190 to 0.216 | 0.389 to 0.442 | 0.527 to 0.595 | 0.657 to 0.742 | -1.77 to -1.55 |
| High, 2 s | P3 | A = c, fam anchor | 0.875 to 0.999 | 0.862 to 1.000 | 0.862 to 1.000 | 0.868 to 0.999 | 0.867 to 0.999 | -0.02 to 0.03 |
| High, 2 s | P3 | A = c, combined anchor | 0.875 to 0.999 | 0.862 to 1.000 | 0.862 to 1.000 | 0.868 to 0.999 | 0.867 to 0.999 | -0.02 to 0.03 |

## Hippocampus removed against the patients (identical under every rule)

| Noise end, window | Readout | Criterion | p(old \| repeat) | p(old \| lure) | p(old \| foil) |
|---|---|---|---|---|---|
| Patients (Kirwan 2012) | | | 0.80 | 0.54 | 0.28 |
| Low, 200 ms | P1 | 0.026 | 0.031 to 0.066 | 0.029 to 0.039 | 0.023 to 0.033 |
| Low, 200 ms | P1 | 0.28 | 0.303 to 0.407 | 0.290 to 0.332 | 0.277 to 0.292 |
| Low, 200 ms | P2 | 0.026 | 0.997 to 0.999 | 0.210 to 0.426 | 0.023 to 0.030 |
| Low, 200 ms | P2 | 0.28 | 1.000 | 0.726 to 0.882 | 0.274 to 0.296 |
| Low, 200 ms | P3 | 0.026 | 1.000 | 0.999 to 1.000 | 0.023 to 0.027 |
| Low, 200 ms | P3 | 0.28 | 1.000 | 1.000 | 0.281 to 0.303 |
| Low, 2 s | P1 | 0.026 | 0.033 to 0.103 | 0.023 to 0.052 | 0.019 to 0.029 |
| Low, 2 s | P1 | 0.28 | 0.335 to 0.513 | 0.285 to 0.363 | 0.264 to 0.284 |
| Low, 2 s | P2 | 0.026 | 1.000 | 0.476 to 0.878 | 0.020 to 0.031 |
| Low, 2 s | P2 | 0.28 | 1.000 | 0.932 to 0.995 | 0.267 to 0.289 |
| Low, 2 s | P3 | 0.026 | 1.000 | 1.000 | 0.021 to 0.032 |
| Low, 2 s | P3 | 0.28 | 1.000 | 1.000 | 0.275 to 0.305 |
| High, 200 ms | P1 | 0.026 | 0.031 to 0.038 | 0.026 to 0.032 | 0.025 to 0.032 |
| High, 200 ms | P1 | 0.28 | 0.281 to 0.330 | 0.283 to 0.304 | 0.280 to 0.298 |
| High, 200 ms | P2 | 0.026 | 0.146 to 0.168 | 0.041 to 0.062 | 0.027 to 0.032 |
| High, 200 ms | P2 | 0.28 | 0.776 to 0.806 | 0.393 to 0.461 | 0.279 to 0.301 |
| High, 200 ms | P3 | 0.026 | 0.340 to 0.405 | 0.051 to 0.081 | 0.026 to 0.030 |
| High, 200 ms | P3 | 0.28 | 0.999 | 0.668 to 0.871 | 0.275 to 0.301 |
| High, 2 s | P1 | 0.026 | 0.030 to 0.060 | 0.025 to 0.038 | 0.021 to 0.030 |
| High, 2 s | P1 | 0.28 | 0.304 to 0.434 | 0.277 to 0.341 | 0.269 to 0.289 |
| High, 2 s | P2 | 0.026 | 0.977 to 0.984 | 0.136 to 0.309 | 0.020 to 0.030 |
| High, 2 s | P2 | 0.28 | 1.000 | 0.652 to 0.817 | 0.269 to 0.287 |
| High, 2 s | P3 | 0.026 | 1.000 | 0.865 to 0.999 | 0.023 to 0.031 |
| High, 2 s | P3 | 0.28 | 1.000 | 1.000 | 0.278 to 0.287 |

## Lesion contrast: intact minus hippocampus removed, p(old | lure), familiarity anchor 0.026

Kirwan 2012 (objects): controls 0.46, patients 0.54, so removing the hippocampus raises p(old | lure) (intact minus removed negative).

| Noise end, window | Readout | a1 | a2 | b | B | A = c |
|---|---|---|---|---|---|---|
| Low, 200 ms | P1 | +0.149 to +0.181 | +0.149 to +0.181 | -0.022 to -0.017 | -0.009 to -0.003 | +0.013 |
| Low, 200 ms | P2 | +0.133 to +0.230 | +0.133 to +0.230 | -0.249 to -0.121 | -0.241 to -0.111 | +0.008 to +0.011 |
| Low, 200 ms | P3 | -0.012 to +0.000 | -0.012 to +0.000 | -0.584 to -0.583 | -0.584 to -0.583 | +0.000 |
| Low, 2 s | P1 | +0.147 to +0.175 | +0.147 to +0.175 | -0.031 to -0.014 | -0.018 to -0.000 | +0.013 to +0.014 |
| Low, 2 s | P2 | -0.042 to +0.148 | -0.042 to +0.148 | -0.513 to -0.279 | -0.512 to -0.271 | +0.001 to +0.008 |
| Low, 2 s | P3 | +0.000 | +0.000 | -0.584 | -0.584 | +0.000 |
| High, 200 ms | P1 | +0.142 to +0.167 | +0.142 to +0.167 | -0.019 to -0.015 | -0.006 to -0.002 | +0.013 |
| High, 200 ms | P2 | +0.172 to +0.214 | +0.172 to +0.214 | -0.036 to -0.024 | -0.023 to -0.011 | +0.013 |
| High, 200 ms | P3 | +0.222 to +0.275 | +0.222 to +0.275 | -0.047 to -0.030 | -0.034 to -0.017 | +0.013 to +0.013 |
| High, 2 s | P1 | +0.151 to +0.176 | +0.151 to +0.176 | -0.022 to -0.016 | -0.009 to -0.002 | +0.013 |
| High, 2 s | P2 | +0.209 to +0.249 | +0.209 to +0.249 | -0.181 to -0.078 | -0.172 to -0.066 | +0.009 to +0.012 |
| High, 2 s | P3 | -0.015 to +0.015 | -0.015 to +0.015 | -0.583 to -0.507 | -0.583 to -0.505 | +0.000 to +0.002 |
