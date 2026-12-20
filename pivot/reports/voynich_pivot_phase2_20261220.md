# Voynich pivot, Phase 2 (Dec 20, 2026)

Two parts: **Part A**, a 10-constraint stress test of purely message-free generators (exp9b), and **Part B**, Experiment #3, which asks whether ambiguous glyphs have descendants (exp3). All runs were on the author's Windows PC (WSL Ubuntu). Nothing claims a decipherment. <local duet workdir>/ was only read, never modified.

## Part A: 10-constraint message-free stress test

**Setup.**
- The battery, grading, seed (42), 10 replicates per model and 30 leaf-block bootstrap resamples are imported unchanged from exp9_tournament.py.
- Grading: z <= 2 is PASS, 2 < z <= 5 is PARTIAL, z > 5 is FAIL. The z denominator combines the real bootstrap SD and the replicate SD, with the same floors as exp9.
- Currier B and Currier A are scored separately.
- Every generator is fit on the same real text it is scored against, as in exp9.

**Generators (all message-free: no semantic lexicon, no hidden plaintext):**
- M8_LineResetBigramEdge: a within-line word-bigram Markov chain.
  - Each line starts with a fresh draw from the empirical line-initial word pool, so the chain resets at every line break.
  - The line-final word (lines of 3+ words) is drawn from the bigram transitions that actually end lines, falling back to the line-final pool.
- M9_LineResetBigramEdgePool: M8 plus a paragraph copy-pool. Each candidate word's probability is multiplied by (1 + boost x times it already appeared earlier in the same paragraph).
- M10_FullMessageFreeHybrid: M9 plus two changes:
  - A local echo step: with probability echo_p, an interior word is a copy or 1-edit mutation of one of the previous 3 words in the line.
  - An adjacency cap: ordinary draws may not be within edit distance 1 of any of the previous 3 words in the line.

- Hyperparameters were tuned by grid search on the TRAIN half of leaves only (split_by_leaf, seed 42).
  - M9 boost grid: 0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0.
  - M10: the same boost grid x echo_p in {0, 0.02, 0.04, 0.06, 0.08}, 4 replicates per grid point.
  - Objective: fewest FAILs, then fewest PARTIALs, then lowest RMSE z.
  - Chosen values: Currier B, M9 boost 1.5, M10 boost 2.0 with echo_p 0.08. Currier A, M9 boost 0.1, M10 boost 0.75 with echo_p 0.08.
- Each corpus is scored three ways: **full** (the same protocol as exp9), **held-out leaves** (the half not used for tuning) and **train leaves**.
- M7_LineResetHybrid from exp9 is rerun as a reference.
- Runtime note: the first exp9b run was slow because M10 checked the adjacency cap with a Python edit-distance loop over every candidate. It was stopped after about 22 minutes and the generator was rewritten.
  - The rewrite uses cached numpy tables and a precomputed neighbour table. That table was checked against levenshtein_le1 on every word pair: 0 mismatches out of 1,401,600 pairs (B) and 0 out of 952,500 (A).
  - The fast generator draws from the same distributions but consumes the random stream differently, so its replicates are not identical to the slow version's. Metric means agreed within replicate noise in a 3-replicate comparison.
  - The optimized run took 526.81 s.

### Currier B, full (476 paragraphs, 22558 words)

| Model | PASS | PARTIAL | FAIL | RMSE z | FAILs | PARTIALs |
|---|---|---|---|---|---|---|
| M7_LineResetHybrid(ref) | 6 | 1 | 3 | 6.32 | C1, C9, C10 | C8 |
| M8_LineResetBigramEdge | 7 | 2 | 1 | 2.88 | C10 | C6, C9 |
| M9_LineResetBigramEdgePool | 7 | 3 | 0 | 2.35 | - | C6, C8, C10 |
| M10_FullMessageFreeHybrid | 5 | 4 | 1 | 2.96 | C1 | C6, C8, C9, C10 |

| Constraint | Real (bootstrap SD) | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|
| C1_R47_inline_MI | 344.6999 (14.0408) | 80.3233 / z 18.11 / FAIL | 316.2248 / z 1.74 / PASS | 324.8344 / z 1.28 / PASS | 247.4653 / z 6.1 / FAIL |
| C2_R47_beta_break | 0.0411 (0.0308) | -0.0194 / z 0.73 / PASS | -0.0065 / z 0.95 / PASS | -0.0018 / z 0.86 / PASS | 0.0183 / z 0.46 / PASS |
| C3_char_h2 | 1.9941 (0.0263) | 2.0978 / z 1.04 / PASS | 2.0284 / z 0.34 / PASS | 1.9328 / z 0.61 / PASS | 2.0348 / z 0.41 / PASS |
| C4_word_len_cv | 0.3514 (0.0049) | 0.362 / z 0.61 / PASS | 0.3579 / z 0.37 / PASS | 0.356 / z 0.26 / PASS | 0.3571 / z 0.32 / PASS |
| C5_zipf_slope | 0.9908 (0.0253) | 0.9682 / z 0.46 / PASS | 0.9495 / z 0.83 / PASS | 1.0269 / z 0.73 / PASS | 0.9888 / z 0.04 / PASS |
| C6_ttr | 0.2071 (0.0131) | 0.1835 / z 1.8 / PASS | 0.1516 / z 4.22 / PARTIAL | 0.1414 / z 4.98 / PARTIAL | 0.1665 / z 3.09 / PARTIAL |
| C7_slot_rigidity | 0.6143 (0.0078) | 0.584 / z 0.99 / PASS | 0.6011 / z 0.43 / PASS | 0.6215 / z 0.24 / PASS | 0.6001 / z 0.46 / PASS |
| C8_line_edge_JSD | 0.3076 (0.0192) | 0.2571 / z 2.47 / PARTIAL | 0.2691 / z 1.76 / PASS | 0.2537 / z 2.59 / PARTIAL | 0.2487 / z 2.83 / PARTIAL |
| C9_local_echo | 0.024 (0.0035) | 0.0518 / z 5.57 / FAIL | 0.0085 / z 3.1 / PARTIAL | 0.0234 / z 0.11 / PASS | 0.0035 / z 3.81 / PARTIAL |
| C10_para_burst | 1.551 (0.0449) | 1.136 / z 5.35 / FAIL | 1.0188 / z 6.86 / FAIL | 2.079 / z 4.5 / PARTIAL | 1.8742 / z 4.17 / PARTIAL |

### Currier A, full (234 paragraphs, 11061 words)

| Model | PASS | PARTIAL | FAIL | RMSE z | FAILs | PARTIALs |
|---|---|---|---|---|---|---|
| M7_LineResetHybrid(ref) | 5 | 3 | 2 | 3.88 | C1, C9 | C6, C8, C10 |
| M8_LineResetBigramEdge | 7 | 2 | 1 | 2.53 | C6 | C8, C10 |
| M9_LineResetBigramEdgePool | 8 | 1 | 1 | 2.42 | C6 | C10 |
| M10_FullMessageFreeHybrid | 6 | 4 | 0 | 2.05 | - | C1, C6, C8, C9 |

| Constraint | Real (bootstrap SD) | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|
| C1_R47_inline_MI | 173.2356 (13.3496) | 45.3695 / z 8.79 / FAIL | 163.6912 / z 0.51 / PASS | 164.9252 / z 0.53 / PASS | 137.7415 / z 2.38 / PARTIAL |
| C2_R47_beta_break | 0.0959 (0.0609) | -0.059 / z 1.24 / PASS | 0.0296 / z 0.78 / PASS | -0.0109 / z 1.35 / PASS | 0.0036 / z 0.92 / PASS |
| C3_char_h2 | 2.1444 (0.0179) | 2.2075 / z 0.59 / PASS | 2.1633 / z 0.18 / PASS | 2.1523 / z 0.07 / PASS | 2.1879 / z 0.41 / PASS |
| C4_word_len_cv | 0.3818 (0.0039) | 0.3891 / z 0.38 / PASS | 0.3848 / z 0.15 / PASS | 0.3847 / z 0.15 / PASS | 0.3821 / z 0.01 / PASS |
| C5_zipf_slope | 0.9407 (0.0139) | 0.8673 / z 1.56 / PASS | 0.8628 / z 1.66 / PASS | 0.8695 / z 1.52 / PASS | 0.8561 / z 1.8 / PASS |
| C6_ttr | 0.287 (0.0144) | 0.233 / z 3.69 / PARTIAL | 0.2075 / z 5.47 / FAIL | 0.2048 / z 5.64 / FAIL | 0.2239 / z 4.35 / PARTIAL |
| C7_slot_rigidity | 0.5766 (0.0049) | 0.5592 / z 0.61 / PASS | 0.5721 / z 0.16 / PASS | 0.5738 / z 0.1 / PASS | 0.5676 / z 0.31 / PASS |
| C8_line_edge_JSD | 0.2073 (0.0102) | 0.1799 / z 2.05 / PARTIAL | 0.1798 / z 2.28 / PARTIAL | 0.1842 / z 1.72 / PASS | 0.1729 / z 2.35 / PARTIAL |
| C9_local_echo | 0.0197 (0.0034) | 0.0522 / z 6.49 / FAIL | 0.0108 / z 1.78 / PASS | 0.0117 / z 1.6 / PASS | 0.0069 / z 2.34 / PARTIAL |
| C10_para_burst | 1.3194 (0.0332) | 1.1237 / z 2.97 / PARTIAL | 1.0098 / z 4.69 / PARTIAL | 1.0482 / z 4.11 / PARTIAL | 1.2205 / z 1.5 / PASS |

### Currier B, heldout_leaves (213 paragraphs, 11209 words)

| Model | PASS | PARTIAL | FAIL | RMSE z | FAILs | PARTIALs |
|---|---|---|---|---|---|---|
| M7_LineResetHybrid(ref) | 7 | 1 | 2 | 4.15 | C1, C10 | C9 |
| M8_LineResetBigramEdge | 7 | 2 | 1 | 2.65 | C10 | C6, C9 |
| M9_LineResetBigramEdgePool | 8 | 1 | 1 | 2.28 | C10 | C6 |
| M10_FullMessageFreeHybrid | 5 | 3 | 2 | 3.16 | C9, C10 | C1, C6, C8 |

| Constraint | Real (bootstrap SD) | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|
| C1_R47_inline_MI | 348.2621 (24.2095) | 81.1993 / z 10.89 / FAIL | 308.8489 / z 1.29 / PASS | 331.6501 / z 0.62 / PASS | 252.5331 / z 3.57 / PARTIAL |
| C2_R47_beta_break | -0.0191 (0.0534) | 0.0357 / z 0.4 / PASS | 0.0071 / z 0.37 / PASS | 0.0254 / z 0.54 / PASS | -0.0314 / z 0.14 / PASS |
| C3_char_h2 | 1.9468 (0.0297) | 2.0409 / z 0.97 / PASS | 1.9826 / z 0.37 / PASS | 1.8393 / z 1.1 / PASS | 1.9623 / z 0.16 / PASS |
| C4_word_len_cv | 0.3462 (0.0046) | 0.3568 / z 0.61 / PASS | 0.3519 / z 0.33 / PASS | 0.3467 / z 0.03 / PASS | 0.354 / z 0.45 / PASS |
| C5_zipf_slope | 1.0117 (0.0329) | 0.9362 / z 1.49 / PASS | 0.9248 / z 1.72 / PASS | 1.022 / z 0.2 / PASS | 0.9766 / z 0.69 / PASS |
| C6_ttr | 0.2394 (0.0222) | 0.2051 / z 1.54 / PASS | 0.1749 / z 2.89 / PARTIAL | 0.1572 / z 3.69 / PARTIAL | 0.1836 / z 2.5 / PARTIAL |
| C7_slot_rigidity | 0.625 (0.0077) | 0.5977 / z 0.87 / PASS | 0.611 / z 0.45 / PASS | 0.6424 / z 0.55 / PASS | 0.614 / z 0.35 / PASS |
| C8_line_edge_JSD | 0.3072 (0.0319) | 0.2616 / z 1.38 / PASS | 0.2727 / z 1.06 / PASS | 0.2536 / z 1.61 / PASS | 0.2397 / z 2.05 / PARTIAL |
| C9_local_echo | 0.0268 (0.0032) | 0.0514 / z 4.44 / PARTIAL | 0.009 / z 3.54 / PARTIAL | 0.0343 / z 1.49 / PASS | -0.0038 / z 6.02 / FAIL |
| C10_para_burst | 1.5171 (0.053) | 1.1343 / z 5.05 / FAIL | 1.0203 / z 6.55 / FAIL | 2.341 / z 5.6 / FAIL | 1.9955 / z 6.31 / FAIL |

### Currier A, heldout_leaves (120 paragraphs, 5662 words)

| Model | PASS | PARTIAL | FAIL | RMSE z | FAILs | PARTIALs |
|---|---|---|---|---|---|---|
| M7_LineResetHybrid(ref) | 5 | 3 | 2 | 3.28 | C1, C9 | C5, C6, C10 |
| M8_LineResetBigramEdge | 7 | 2 | 1 | 2.48 | C6 | C5, C10 |
| M9_LineResetBigramEdgePool | 6 | 3 | 1 | 2.38 | C6 | C5, C9, C10 |
| M10_FullMessageFreeHybrid | 5 | 5 | 0 | 2.21 | - | C1, C5, C6, C9, C10 |

| Constraint | Real (bootstrap SD) | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|
| C1_R47_inline_MI | 190.4518 (18.5565) | 52.3252 / z 6.94 / FAIL | 181.2408 / z 0.46 / PASS | 176.5127 / z 0.57 / PASS | 143.6305 / z 2.22 / PARTIAL |
| C2_R47_beta_break | 0.1119 (0.0787) | -0.0123 / z 0.46 / PASS | 0.0032 / z 0.78 / PASS | -0.0277 / z 0.77 / PASS | 0.0538 / z 0.48 / PASS |
| C3_char_h2 | 2.1249 (0.0242) | 2.1777 / z 0.5 / PASS | 2.1361 / z 0.11 / PASS | 2.1345 / z 0.09 / PASS | 2.1726 / z 0.45 / PASS |
| C4_word_len_cv | 0.3859 (0.0086) | 0.394 / z 0.42 / PASS | 0.3913 / z 0.28 / PASS | 0.3904 / z 0.24 / PASS | 0.3858 / z 0.0 / PASS |
| C5_zipf_slope | 0.9057 (0.0295) | 0.7916 / z 2.52 / PARTIAL | 0.7881 / z 2.6 / PARTIAL | 0.7949 / z 2.45 / PARTIAL | 0.7641 / z 3.13 / PARTIAL |
| C6_ttr | 0.3409 (0.0185) | 0.2684 / z 3.8 / PARTIAL | 0.2437 / z 5.2 / FAIL | 0.2442 / z 5.17 / FAIL | 0.2595 / z 4.34 / PARTIAL |
| C7_slot_rigidity | 0.5789 (0.0062) | 0.5607 / z 0.63 / PASS | 0.5758 / z 0.11 / PASS | 0.5743 / z 0.16 / PASS | 0.5676 / z 0.39 / PASS |
| C8_line_edge_JSD | 0.2044 (0.0147) | 0.1854 / z 1.04 / PASS | 0.1853 / z 1.08 / PASS | 0.1872 / z 0.82 / PASS | 0.1753 / z 1.46 / PASS |
| C9_local_echo | 0.0241 (0.0039) | 0.0502 / z 5.2 / FAIL | 0.0141 / z 2.0 / PASS | 0.0137 / z 2.07 / PARTIAL | 0.0096 / z 2.9 / PARTIAL |
| C10_para_burst | 1.3371 (0.0352) | 1.1333 / z 3.05 / PARTIAL | 1.0249 / z 4.67 / PARTIAL | 1.054 / z 4.23 / PARTIAL | 1.2013 / z 2.03 / PARTIAL |

### Currier B, train_leaves (263 paragraphs, 11349 words)

| Model | PASS | PARTIAL | FAIL | RMSE z | FAILs | PARTIALs |
|---|---|---|---|---|---|---|
| M7_LineResetHybrid(ref) | 7 | 1 | 2 | 4.16 | C1, C9 | C10 |
| M8_LineResetBigramEdge | 8 | 2 | 0 | 2.01 | - | C6, C10 |
| M9_LineResetBigramEdgePool | 8 | 2 | 0 | 1.5 | - | C6, C8 |
| M10_FullMessageFreeHybrid | 7 | 3 | 0 | 1.7 | - | C1, C6, C8 |

| Constraint | Real (bootstrap SD) | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|
| C1_R47_inline_MI | 343.1526 (24.2696) | 84.8644 / z 10.24 / FAIL | 308.2488 / z 1.26 / PASS | 321.1948 / z 0.87 / PASS | 257.808 / z 3.3 / PARTIAL |
| C2_R47_beta_break | 0.0713 (0.0638) | 0.0534 / z 0.13 / PASS | 0.0025 / z 1.0 / PASS | 0.0321 / z 0.51 / PASS | 0.0078 / z 0.76 / PASS |
| C3_char_h2 | 2.0261 (0.0219) | 2.129 / z 1.02 / PASS | 2.054 / z 0.28 / PASS | 2.0004 / z 0.25 / PASS | 2.0748 / z 0.48 / PASS |
| C4_word_len_cv | 0.3563 (0.0056) | 0.3673 / z 0.62 / PASS | 0.3613 / z 0.28 / PASS | 0.3634 / z 0.4 / PASS | 0.3603 / z 0.22 / PASS |
| C5_zipf_slope | 0.958 (0.0289) | 0.8939 / z 1.34 / PASS | 0.8818 / z 1.59 / PASS | 0.9345 / z 0.49 / PASS | 0.8965 / z 1.28 / PASS |
| C6_ttr | 0.2719 (0.023) | 0.2281 / z 1.89 / PASS | 0.1981 / z 3.21 / PARTIAL | 0.1874 / z 3.65 / PARTIAL | 0.2112 / z 2.64 / PARTIAL |
| C7_slot_rigidity | 0.6051 (0.0085) | 0.5756 / z 0.98 / PASS | 0.5951 / z 0.33 / PASS | 0.6056 / z 0.02 / PASS | 0.59 / z 0.5 / PASS |
| C8_line_edge_JSD | 0.3168 (0.0242) | 0.2643 / z 1.95 / PASS | 0.2801 / z 1.29 / PASS | 0.261 / z 2.21 / PARTIAL | 0.2521 / z 2.32 / PARTIAL |
| C9_local_echo | 0.0166 (0.0034) | 0.0505 / z 6.78 / FAIL | 0.0086 / z 1.6 / PASS | 0.0199 / z 0.66 / PASS | 0.0088 / z 1.56 / PASS |
| C10_para_burst | 1.45 (0.0925) | 1.1413 / z 3.3 / PARTIAL | 1.0202 / z 4.52 / PARTIAL | 1.6146 / z 1.58 / PASS | 1.5216 / z 0.7 / PASS |

### Currier A, train_leaves (114 paragraphs, 5399 words)

| Model | PASS | PARTIAL | FAIL | RMSE z | FAILs | PARTIALs |
|---|---|---|---|---|---|---|
| M7_LineResetHybrid(ref) | 6 | 2 | 2 | 3.03 | C1, C9 | C5, C6 |
| M8_LineResetBigramEdge | 7 | 3 | 0 | 2.04 | - | C5, C6, C10 |
| M9_LineResetBigramEdgePool | 7 | 3 | 0 | 2.01 | - | C5, C6, C10 |
| M10_FullMessageFreeHybrid | 8 | 2 | 0 | 1.7 | - | C5, C6 |

| Constraint | Real (bootstrap SD) | M7 | M8 | M9 | M10 |
|---|---|---|---|---|---|
| C1_R47_inline_MI | 156.658 (16.5906) | 48.7377 / z 5.78 / FAIL | 157.5393 / z 0.04 / PASS | 157.8248 / z 0.05 / PASS | 125.2122 / z 1.56 / PASS |
| C2_R47_beta_break | 0.1482 (0.087) | -0.044 / z 0.51 / PASS | 0.0147 / z 0.98 / PASS | -0.0245 / z 1.03 / PASS | 0.0721 / z 0.52 / PASS |
| C3_char_h2 | 2.1491 (0.0299) | 2.2132 / z 0.6 / PASS | 2.1545 / z 0.05 / PASS | 2.1514 / z 0.02 / PASS | 2.179 / z 0.28 / PASS |
| C4_word_len_cv | 0.3775 (0.0054) | 0.3773 / z 0.01 / PASS | 0.3795 / z 0.1 / PASS | 0.3782 / z 0.03 / PASS | 0.3754 / z 0.11 / PASS |
| C5_zipf_slope | 0.8882 (0.0276) | 0.7725 / z 2.61 / PARTIAL | 0.779 / z 2.46 / PARTIAL | 0.7815 / z 2.4 / PARTIAL | 0.7757 / z 2.53 / PARTIAL |
| C6_ttr | 0.3632 (0.0241) | 0.2825 / z 3.32 / PARTIAL | 0.2562 / z 4.36 / PARTIAL | 0.2542 / z 4.5 / PARTIAL | 0.2719 / z 3.76 / PARTIAL |
| C7_slot_rigidity | 0.5759 (0.0083) | 0.558 / z 0.62 / PASS | 0.5746 / z 0.05 / PASS | 0.5758 / z 0.0 / PASS | 0.5728 / z 0.11 / PASS |
| C8_line_edge_JSD | 0.2201 (0.0109) | 0.2003 / z 0.89 / PASS | 0.1992 / z 1.25 / PASS | 0.2006 / z 1.48 / PASS | 0.1849 / z 1.53 / PASS |
| C9_local_echo | 0.0179 (0.0041) | 0.0509 / z 5.95 / FAIL | 0.0108 / z 1.35 / PASS | 0.0112 / z 1.18 / PASS | 0.0088 / z 1.81 / PASS |
| C10_para_burst | 1.2477 (0.0484) | 1.1338 / z 1.83 / PASS | 1.0285 / z 3.51 / PARTIAL | 1.0523 / z 3.13 / PARTIAL | 1.2382 / z 0.14 / PASS |

### Part A verdict

**No. None of the purely message-free generators reaches 10/10 PASS on both Currier B and Currier A, or even on one of them.**

- **Currier B, full corpus:**
  - Best is M9: 7 PASS, 3 PARTIAL, 0 FAIL. The PARTIALs are C6 TTR (0.1414 vs 0.2071, z 4.98), C8 line-edge JSD (0.2537 vs 0.3076, z 2.59) and C10 paragraph burstiness (2.079 vs 1.551, z 4.50, an overshoot).
  - M8: 7/2/1, with C10 FAIL (1.0188, z 6.86).
  - M10: 5/4/1, with C1 FAIL (247.47 vs 344.70, z 6.10). Its echo step and adjacency cap break the within-line final-to-initial dependency.
- **Currier B, held-out leaves:** every new model has at least one FAIL.
  - M9 overshoots C10 (2.341 vs 1.5171, z 5.60, FAIL).
  - M10 fails C9 (z 6.02) and C10 (z 6.31).
  - M8 fails C10 (z 6.55).
- **Currier A, full corpus:**
  - Best is M10: 6 PASS, 4 PARTIAL, 0 FAIL. The PARTIALs are C1 (z 2.38), C6 (0.2239 vs 0.287, z 4.35), C8 (z 2.35) and C9 (z 2.34).
  - M8 and M9 both FAIL C6 TTR (z 5.47 and 5.64).
- **Currier A, held-out leaves:**
  - M10: 5 PASS, 5 PARTIAL, 0 FAIL.
  - M8 and M9 FAIL C6 (z 5.20 and 5.17).
- **Constraints that still resist, in order:**
  1. **C6 type-token ratio.** It is PARTIAL or FAIL for every new model on every split. The bigram generators under-produce vocabulary on B and on A.
  2. **C10 paragraph burstiness on Currier B.** Without the pool it is missing (about 1.02 vs 1.55). With the pool tuned on train leaves it overshoots on held-out leaves.
  3. **C1 within-line MI for M10 on Currier B.**
  4. **C8 line-edge JSD and C9 local echo.** These stay PARTIAL in several cells.
- The new models clearly beat M7, whose C1 stayed near 80 (B) and 45 (A) against real values of 345 and 173. Using real within-line word bigrams recovers C1 (about 316-332 on B, 158-181 on A).
- Summary: a message-free line-reset bigram with edges and a paragraph pool gets close, but no setting clears all 10 constraints at PASS level.

## Part B: Experiment #3, ambiguous glyphs have descendants

**Transcription sources.**
- ZL3b-n.txt: <local duet workdir>/data/ZL3b-n.txt, read-only. Its md5 1b9c653b4194b6841cb2f010558de1c8 matches the copy downloaded from voynich.nu.
- IT2a-n.txt was already on the PC under <local prior-work copy of alxbouchard/voynich-research>/*/data/. It was copied to <local pivot workdir>/data/IT2a-n.txt, md5 0e7b3a6a3053c7d35a52feed8ff103de.
- Public IVTFF files downloaded from https://www.voynich.nu/data/ into <local pivot workdir>/data/:
  - vnu_CD2a-n.txt: md5 5420126a9ce19ae67d097f431c71f60f, header #=IVTFF Curr 2.0 M 1 (Currier alphabet, not used)
  - vnu_FG2a-n.txt: md5 1fd966ae1cdd7400de2ac1621b63b87e, header #=IVTFF FSG- 2.0 M 2 (FSG alphabet, not used)
  - vnu_GC2a-n.txt: md5 0f61fb8a03a370a22618186448ba28e9, header #=IVTFF v101 2.0 M 6 (v101 alphabet, not used)
  - vnu_IT2a-n.txt: md5 0e7b3a6a3053c7d35a52feed8ff103de, header #=IVTFF EvaT 2.0 M 3, Takahashi
  - vnu_RF1b-e.txt: md5 69f2b658886726dfa546b23a7d15fc70, header #=IVTFF Eva- 2.0 D 9
  - vnu_RF1b-er.txt: md5 be0ed93341869c814d82195b6b4d1773, header #=IVTFF Eva- 2.0 D 9, used
  - vnu_VT0e-n.txt: md5 a828973e7d87f8bb838c8bd50699af08, header #=IVTFF EvaT 2.0 D 4, Takahashi (voynichese.com), used
  - vnu_ZL3b-n.txt: md5 1b9c653b4194b6841cb2f010558de1c8, header #=IVTFF Eva- 2.0 M 5
- Comparisons used: ZL3b vs IT2a (primary), ZL3b vs VT0e and ZL3b vs RF1b-er.
  - VT0e is also Takahashi, so it is not independent of IT2a.
  - RF1b is a reference transcription built from GC and ZL, so it is not independent of ZL.

**Method.**
- alignment: P-loci matched on (folio, locus number); kept only lines with identical raw word counts in both files and no <-> intrusion or unreadable '-'/'=' tokens; tokens with '[', '?' or '@' in either file excluded from both consensus and disagreement
- disagreement: ZL resolved word != other resolved word, Levenshtein 1..2
- consensus: ZL resolved word == other resolved word, both tokens certain
- word_level: per locus: (share of window consensus words == alternative reading) - (share == ZL reading)
- glyph_level: edit-distance-1 single substitution x(ZL)->y(other): (share of window consensus words containing y) - (share containing x)
- statistic: mean over loci of (forward score - backward score); windows restricted to same paragraph; null = 1000 paired sign flips
- Windows stay inside the same paragraph. Paragraphs are delimited by the ZL3b paragraph markers.
- A locus is counted only if both its forward and backward windows contain at least one consensus word.
- Null: 1,000 paired sign flips of each locus's (forward - backward) difference. p-values are two-sided, with +1 smoothing.
- The within-folio permutation alternative was not run separately.

**Alignment counts.**

| Pair | Common P-lines | Aligned lines | Excluded: word-count mismatch | Excluded: gap/unreadable | Consensus tokens | Uncertain tokens excluded | Disagreements, edit 1-2 | Disagreements, edit > 2 |
|---|---|---|---|---|---|---|---|---|
| ZL3b vs IT2a | 4118 | 2487 | 979 | 652 | 18235 | 430 | 955 | 272 |
| ZL3b vs VT0e | 4118 | 2506 | 996 | 616 | 18441 | 432 | 994 | 282 |
| ZL3b vs RF1b_er | 4130 | 2576 | 938 | 616 | 19215 | 442 | 936 | 241 |

Within ZL3b: 412 tokens carry exactly one [x:y] alternate with both sides readable, 29174 tokens are unambiguous, and 237 other uncertain tokens were excluded.

Most common disagreements:
- ZL3b vs IT2a, glyph substitutions (ZL to other): a->o (158), o->a (76), r->s (41), s->r (38), k->t (30), t->k (26)
- ZL3b vs VT0e, glyph substitutions (ZL to other): a->o (161), o->a (79), r->s (43), s->r (39), k->t (30), t->k (26)
- ZL3b vs RF1b_er, glyph substitutions (ZL to other): o->a (291), k->t (84), a->o (82), s->r (42), i->c (37), r->s (35)
- ZL3b inline alternates: [o:a] (70), [s:r] (42), [a:o] (41), [r:s] (33), [y:o] (17), [o:y] (14)

**Main results: forward minus backward, all loci and by Currier L.**

| Test | Window/level | Stratum | n loci | Mean forward | Mean backward | Mean diff | z | p (sign flip, two-sided) | Alt-reading rate fwd / bwd | Ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| ZL3b_vs_IT2a | W15 word | all | 843 | 0.000464 | 0.000886 | -0.000421 | -0.32 | 0.7572 | 0.004404 / 0.004666 | 0.9438 |
| ZL3b_vs_IT2a | W15 word | A | 231 | 0.000412 | 0.000838 | -0.000426 | -0.168 | 0.8691 | 0.004415 / 0.004026 | 1.0966 |
| ZL3b_vs_IT2a | W15 word | B | 590 | 0.000389 | 0.000383 | 6e-06 | 0.004 | 0.995 | 0.004451 / 0.004537 | 0.981 |
| ZL3b_vs_IT2a | W15 glyph | all | 532 | 0.048895 | 0.065849 | -0.016955 | -0.984 | 0.3177 | 0.376808 / 0.399111 | 0.9441 |
| ZL3b_vs_IT2a | W15 glyph | A | 159 | 0.056907 | 0.086538 | -0.029632 | -0.971 | 0.3467 | 0.364746 / 0.400195 | 0.9114 |
| ZL3b_vs_IT2a | W15 glyph | B | 360 | 0.046853 | 0.05653 | -0.009677 | -0.456 | 0.6543 | 0.38755 / 0.397476 | 0.975 |
| ZL3b_vs_IT2a | W40 word | all | 843 | -0.000105 | 0.000811 | -0.000917 | -0.813 | 0.4256 | 0.003481 / 0.004195 | 0.8298 |
| ZL3b_vs_IT2a | W40 word | A | 231 | -0.000284 | 0.002376 | -0.002659 | -1.092 | 0.2937 | 0.003836 / 0.005306 | 0.723 |
| ZL3b_vs_IT2a | W40 word | B | 590 | -0.000116 | -0.000262 | 0.000146 | 0.12 | 0.9171 | 0.003394 / 0.0033 | 1.0285 |
| ZL3b_vs_IT2a | W40 glyph | all | 532 | 0.046804 | 0.062239 | -0.015435 | -0.929 | 0.3257 | 0.377244 / 0.398537 | 0.9466 |
| ZL3b_vs_IT2a | W40 glyph | A | 159 | 0.05383 | 0.07351 | -0.01968 | -0.696 | 0.4865 | 0.364657 / 0.393858 | 0.9259 |
| ZL3b_vs_IT2a | W40 glyph | B | 360 | 0.044799 | 0.056993 | -0.012194 | -0.588 | 0.5544 | 0.387869 / 0.399471 | 0.971 |
| ZL3b_vs_VT0e | W15 word | all | 877 | 9.4e-05 | 0.001057 | -0.000963 | -0.741 | 0.4625 | 0.004233 / 0.004861 | 0.8708 |
| ZL3b_vs_VT0e | W15 word | A | 258 | -0.000827 | 0.001098 | -0.001925 | -0.787 | 0.4535 | 0.003953 / 0.004251 | 0.9299 |
| ZL3b_vs_VT0e | W15 word | B | 597 | 0.000384 | 0.000531 | -0.000147 | -0.096 | 0.9241 | 0.004399 / 0.004756 | 0.9249 |
| ZL3b_vs_VT0e | W15 glyph | all | 548 | 0.047615 | 0.069794 | -0.022179 | -1.306 | 0.1898 | 0.374889 / 0.39897 | 0.9396 |
| ZL3b_vs_VT0e | W15 glyph | A | 170 | 0.057819 | 0.095454 | -0.037635 | -1.273 | 0.2078 | 0.3617 / 0.401843 | 0.9001 |
| ZL3b_vs_VT0e | W15 glyph | B | 365 | 0.044293 | 0.057804 | -0.013511 | -0.641 | 0.5265 | 0.386305 / 0.396486 | 0.9743 |
| ZL3b_vs_VT0e | W40 word | all | 877 | -0.000465 | 0.00085 | -0.001315 | -1.193 | 0.2507 | 0.003334 / 0.00426 | 0.7826 |
| ZL3b_vs_VT0e | W40 word | A | 258 | -0.001334 | 0.002198 | -0.003532 | -1.539 | 0.1329 | 0.003435 / 0.005152 | 0.6667 |
| ZL3b_vs_VT0e | W40 word | B | 597 | -0.000183 | -0.000186 | 3e-06 | 0.003 | 0.997 | 0.003337 / 0.003422 | 0.9752 |
| ZL3b_vs_VT0e | W40 glyph | all | 548 | 0.045744 | 0.064699 | -0.018955 | -1.159 | 0.2488 | 0.375161 / 0.398536 | 0.9413 |
| ZL3b_vs_VT0e | W40 glyph | A | 170 | 0.054294 | 0.080727 | -0.026433 | -0.959 | 0.3127 | 0.361307 / 0.396181 | 0.912 |
| ZL3b_vs_VT0e | W40 glyph | B | 365 | 0.042807 | 0.057057 | -0.01425 | -0.694 | 0.4965 | 0.386537 / 0.398516 | 0.9699 |
| ZL3b_vs_RF1b_er | W15 word | all | 837 | -0.002219 | -0.001869 | -0.00035 | -0.242 | 0.8232 | 0.002758 / 0.002779 | 0.9924 |
| ZL3b_vs_RF1b_er | W15 word | A | 211 | -0.00332 | -0.000784 | -0.002536 | -1.119 | 0.3027 | 0.002358 / 0.002706 | 0.8714 |
| ZL3b_vs_RF1b_er | W15 word | B | 609 | -0.002009 | -0.002298 | 0.000288 | 0.159 | 0.8751 | 0.002864 / 0.002882 | 0.9938 |
| ZL3b_vs_RF1b_er | W15 glyph | all | 658 | -0.086448 | -0.069579 | -0.016869 | -1.013 | 0.2997 | 0.319182 / 0.331863 | 0.9618 |
| ZL3b_vs_RF1b_er | W15 glyph | A | 164 | -0.057929 | -0.083015 | 0.025086 | 0.747 | 0.4755 | 0.324321 / 0.310502 | 1.0445 |
| ZL3b_vs_RF1b_er | W15 glyph | B | 479 | -0.094121 | -0.063237 | -0.030884 | -1.585 | 0.1109 | 0.322407 / 0.341901 | 0.943 |
| ZL3b_vs_RF1b_er | W40 word | all | 837 | -0.001895 | -0.001734 | -0.000161 | -0.125 | 0.9021 | 0.00265 / 0.003087 | 0.8584 |
| ZL3b_vs_RF1b_er | W40 word | A | 211 | -0.003022 | 0.000406 | -0.003428 | -1.574 | 0.1319 | 0.00186 / 0.003545 | 0.5247 |
| ZL3b_vs_RF1b_er | W40 word | B | 609 | -0.001636 | -0.002524 | 0.000888 | 0.557 | 0.5874 | 0.002919 / 0.003014 | 0.9685 |
| ZL3b_vs_RF1b_er | W40 glyph | all | 658 | -0.088406 | -0.072561 | -0.015845 | -1.001 | 0.3017 | 0.320002 / 0.331409 | 0.9656 |
| ZL3b_vs_RF1b_er | W40 glyph | A | 164 | -0.0642 | -0.082366 | 0.018166 | 0.578 | 0.5465 | 0.323257 / 0.313396 | 1.0315 |
| ZL3b_vs_RF1b_er | W40 glyph | B | 479 | -0.09531 | -0.068717 | -0.026593 | -1.428 | 0.1538 | 0.323558 / 0.33984 | 0.9521 |
| ZL3b_inline_alternates | W15 word | all | 376 | -0.000342 | -0.000125 | -0.000217 | -0.158 | 0.8911 | 0.002432 / 0.001661 | 1.4642 |
| ZL3b_inline_alternates | W15 word | A | 129 | 0.001292 | 0.00115 | 0.000142 | 0.088 | 0.971 | 0.001846 / 0.002184 | 0.8452 |
| ZL3b_inline_alternates | W15 word | B | 238 | -0.00124 | -0.00082 | -0.00042 | -0.21 | 0.8492 | 0.002841 / 0.001441 | 1.9715 |
| ZL3b_inline_alternates | W15 glyph | all | 376 | -0.015653 | 0.001091 | -0.016744 | -0.973 | 0.3277 | 0.269266 / 0.275917 | 0.9759 |
| ZL3b_inline_alternates | W15 glyph | A | 129 | -0.014368 | -0.013258 | -0.001111 | -0.038 | 0.981 | 0.28235 / 0.277462 | 1.0176 |
| ZL3b_inline_alternates | W15 glyph | B | 238 | -0.011109 | 0.014159 | -0.025268 | -1.175 | 0.2288 | 0.264538 / 0.279653 | 0.946 |
| ZL3b_inline_alternates | W40 word | all | 376 | -0.00058 | -0.000305 | -0.000276 | -0.256 | 0.8012 | 0.002275 / 0.001455 | 1.5636 |
| ZL3b_inline_alternates | W40 word | A | 129 | 0.001502 | 0.0013 | 0.000202 | 0.148 | 0.8921 | 0.002055 / 0.002142 | 0.9594 |
| ZL3b_inline_alternates | W40 word | B | 238 | -0.001731 | -0.001186 | -0.000545 | -0.355 | 0.7343 | 0.00248 / 0.001137 | 2.1812 |
| ZL3b_inline_alternates | W40 glyph | all | 376 | -0.018219 | 0.002737 | -0.020956 | -1.314 | 0.1978 | 0.266256 / 0.279775 | 0.9517 |
| ZL3b_inline_alternates | W40 glyph | A | 129 | -0.017785 | -0.010907 | -0.006878 | -0.242 | 0.7982 | 0.280978 / 0.277655 | 1.012 |
| ZL3b_inline_alternates | W40 glyph | B | 238 | -0.015112 | 0.015351 | -0.030463 | -1.569 | 0.1209 | 0.259545 / 0.286467 | 0.906 |

**Stratification by Davis hand (H) and section (I):** across all 272 tests (4 transcription comparisons x 2 windows x 2 levels x all/L/H/I strata with n >= 3), 86 differences are positive (forward higher) and 173 are negative.

- 5 tests have p < 0.05, and **all of them are negative**, meaning the backward window leans more toward the alternative reading. That is the opposite of the descendant prediction:
  - ZL3b_vs_IT2a, W15_glyph, by_I=B: n 87, diff -0.076348, z -2.178, p 0.021
  - ZL3b_vs_IT2a, W40_glyph, by_I=B: n 87, diff -0.064899, z -2.101, p 0.034
  - ZL3b_vs_VT0e, W15_glyph, by_I=B: n 87, diff -0.076348, z -2.178, p 0.039
  - ZL3b_vs_VT0e, W15_glyph, by_I=P: n 59, diff -0.098806, z -2.258, p 0.037
  - ZL3b_vs_VT0e, W40_glyph, by_I=B: n 87, diff -0.064899, z -2.101, p 0.035
- With 272 correlated tests, about 13.6 results at p < 0.05 would be expected by chance. None survives a Bonferroni correction (threshold 0.00018).
- No stratum shows a significant forward excess.

### Part B verdict

**REFUTED (no directional copying-descendant signal).**
- In every main comparison, the forward-minus-backward difference is statistically indistinguishable from zero. It is usually slightly negative.
- ZL3b vs IT2a:
  - W15 word: diff -0.000421, z -0.32, p 0.757.
  - W40 word: diff -0.000917, z -0.813, p 0.426.
  - W15 glyph: diff -0.016955, z -0.984, p 0.318.
  - W40 glyph: diff -0.015435, z -0.929, p 0.326.
- The within-ZL3b [a:b] control agrees:
  - W15 word: p 0.891.
  - W40 word: p 0.801.
  - W15 glyph: p 0.328.
  - W40 glyph: p 0.198.
- The time-reversal kill switch triggers: forward is approximately equal to backward.
- Caveats:
  - Word-level alternative matches are rare (about 0.2-0.5% of window words), so the word-level test has low power.
  - The glyph-level test is better powered, and it is also null.
  - Strict alignment drops about 40% of lines because of word-count mismatches or gaps.

## Files

- <local pivot workdir>/exp9b_stress_test.py, <local pivot workdir>/exp9b_results.json
- <local pivot workdir>/exp3_ambiguous_descendants.py, <local pivot workdir>/exp3_results.json
- <local pivot workdir>/data/ (transcriptions)
- The slow first version of the generator is kept as exp9b_stress_test.py.slow-v1.
