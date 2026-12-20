# Voynich Manuscript `ZL3b` Pivot Report — Experiments #1, #2, and #9

- **Date:** Sunday, December 20, 2026 (America/Chicago)
- **Corpus:** `<local duet workdir>/data/ZL3b-n.txt` (read-only), parsed via `<local duet workdir>/ivtff.py` with strict uncertain-token exclusion (`[a:b]` and `?` dropped; `<->` treated as word break) and complete-paragraph filtering (`<%>`…`<$>`).
- **Code & Raw JSON:** `<local pivot workdir>/` (`common.py`, `exp1_conservation.py`, `exp2_eviction.py`, `exp9_tournament.py`, `exp1_results.json`, `exp2_results.json`, `exp9_results.json`).
- **Prior Duet Final Status:** `PID 92953` exited cleanly via `STOP` at **12:39:58 PM CT** after completing **Round 212** (`DUPLICATE_OR_UNVERIFIED`, `agy-carbon`). Final duet totals: **212 rounds** (`1 VERIFIED_FINDING`, `77 PARTIAL_LEAD`, `110 REFUTED`, `24 DUPLICATE_OR_UNVERIFIED`).
- **Disclaimer:** Nothing in this report claims the Voynich Manuscript is decoded or solved. All results are statistical constraints on `ZL3b` text production.

---

## Executive Summary

| Experiment | Question | Verdict | Key Quantitative Result |
|---|---|---|---|
| **#1 Conservation Laws** | Do frequent word counts satisfy exact small-integer balances (`a*N(w1)+b*N(w2)+c*N(w3)=0`) across held-out paragraphs? | **REFUTED** | **0 / 46** top frozen relations survive Bonferroni on held-out Test leaves across 5 strata; mean top-5 test z vs fixed-margin shuffle = -1.32 to +0.35. |
| **#2 Working-Memory Eviction** | At fixed token lag d, does word return probability drop with distinct intervening types K (a ~7-item tray) beyond distance decay? | **REFUTED** | **0 / 5** strata beat pure distance-decay (p = 0.129-0.980) or Timm-Schinner (p = 0.525-1.000). No K~7 cliff. Strong paragraph burstiness (~4-5x repeat boost) with no FIFO age penalty. |
| **#9 Inverse Generative-Model Tournament** | Can any single forward generator pass a 10-constraint battery (including mandatory R47 line-break reset) on Currier B & A simultaneously? | **0 / 7 SURVIVE ALL 10** | Continuous Markov/cipher models fail C2 (beta_BREAK ~ 0.98-1.02 vs real 0.041 B / 0.096 A) and C8 (line-edge JSD). Copy-mutate & slot tables fail C1 (R47 in-line MI 344.7 B / 173.2 A). Best overall: M7_LineResetHybrid (RMSE_z = 6.16 B / 3.81 A), still missing full C1 strength and C10 burstiness. |

---

## Experiment #1 — Conservation Laws (`exp1_conservation.py`)

### Design
- Complete paragraphs (`<%>`…`<$>`) split **50/50 by physical leaf (`fNNN`)** (`seed=42`) so recto/verso never leak between Train and Test.
- On Train only, searched all canonical 2-word and 3-word integer relations among the top 25 stratum words with coefficients in `{-2, -1, 1, 2}`, requiring >= 15 active paragraphs (sum of counts >= 2, excluding trivial 0=0 matches).
- Froze the top 10 relations by Train excess exact-balance z-score and evaluated on **Held-out Test** against 1,000 fixed-margin word-bag shuffles, 200 word-bigram Markov surrogates, and 200 Timm-Schinner copy-mutate surrogates.

### Held-Out Test Results

| Stratum | Train / Test Paras | Mean Top-5 Test z (Shuf) | Bonf-Sig (Top 10) | #1 Frozen Relation | Train Exact (z) | Test Exact vs Shuf (z, p) | Markov p | Timm-Schinner p |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| B/3/S (Stars-Recipes) | 140 / 132 | `+0.350` | `0/8` | `2*N(chey) -N(lkaiin) = 0` | `0.200` (`+3.71`) | `0.000` vs `0.001` (`-0.13`, p=`1.000`) | `1.000` | `1.000` |
| A/1/H (Herbal-A) | 85 / 94 | `-1.316` | `0/10` | `N(s) -N(qokchy) +N(qotchy) = 0` | `0.462` (`+3.77`) | `0.121` vs `0.129` (`-0.15`, p=`0.562`) | `0.920` | `0.492` |
| B/2/B (Balneo) | 46 / 38 | `+0.142` | `0/8` | `2*N(qokal) -N(or) +N(qotedy) = 0` | `0.348` (`+5.08`) | `0.083` vs `0.093` (`-0.18`, p=`0.568`) | `0.438` | `0.418` |
| ALL_B (Currier B) | 263 / 213 | `-1.206` | `0/10` | `N(ar) -2*N(qokain) -N(otar) = 0` | `0.325` (`+3.11`) | `0.062` vs `0.092` (`-0.92`, p=`0.844`) | `0.995` | `0.950` |
| ALL_A (Currier A) | 114 / 120 | `-1.050` | `0/10` | `N(daiin) -N(y) -N(chey) = 0` | `0.322` (`+3.79`) | `0.180` vs `0.163` (`+0.46`, p=`0.327`) | `0.463` | `0.274` |

### Interpretation
- Every high-z Train relation (z = 3.11 to 5.08) collapses completely on held-out leaves (p = 0.28-1.00).
- In A/1/H, ALL_B, and ALL_A, held-out exact-balance rates are actually *below* a uniform word-bag shuffle (mean top-5 z = -1.05 to -1.32). This is explained by **paragraph-level lexical burstiness / overdispersion** (confirmed independently in Exp #2 and Exp #9 C10), which pushes word counts *away* from exact algebraic cancellation.
- **Verdict:** **REFUTED.** Abandon bookkeeping conservation laws on ZL3b.

---

## Experiment #2 — Working-Memory Eviction (`exp2_eviction.py`)

### Design
- Within complete paragraphs (same 50/50 physical-leaf split, seed=42), measured unconfounded first-return probability (w has no intermediate occurrence in (t, t+d)) across exact token lags d in 5..24 as a function of distinct intervening word types K.
- Computed exact within-(d, freq_quartile) partial OLS slope beta_K (negative beta_K = more distinct intervening items reduces return probability at identical lag d).
- Tested against 100 replicates each of: (a) fixed-margin shuffle, (b) **pure token-distance recency generator** fitted to Train's empirical lag-return curve p(d) (zero K-dependence), and (c) Timm-Schinner copy-mutate (W=25).
- Tested **LRU vs FIFO refresh** at fixed d_last in 4..10 comparing fresh (no occurrence in prior 15 words), ref_recent (prior occurrence 1-5 words earlier), and ref_older (6-15 words earlier).

### Held-Out Test Results

| Stratum | Test Obs | Train beta_K | Test beta_K | vs Shuffle (z, p_less) | vs Dist-Decay (z, p_less) | vs Timm-Schinner (z, p_less) | LRU fresh -> ref_recent / ref_older |
|---|---:|---:|---:|---:|---:|---:|---|
| B/3/S (Stars-Recipes) | 60,459 | `-0.000386` | `+0.000837` | `+1.78` (`0.9505`) | `+2.36` (`0.9802`) | `+3.34` (`1.0000`) | `0.0057` -> `0.0202` / `0.0187` |
| A/1/H (Herbal-A) | 50,959 | `-0.000180` | `-0.000393` | `-1.79` (`0.0495`) | `-1.32` (`0.1287`) | `+0.03` (`0.5347`) | `0.0063` -> `0.0360` / `0.0304` |
| B/2/B (Balneo) | 42,663 | `-0.000170` | `-0.000206` | `-0.92` (`0.1980`) | `-0.70` (`0.2574`) | `+0.08` (`0.5248`) | `0.0092` -> `0.0367` / `0.0369` |
| ALL_B (Currier B) | 145,911 | `-0.000454` | `-0.000200` | `-1.10` (`0.1089`) | `-0.73` (`0.2673`) | `+0.54` (`0.7426`) | `0.0073` -> `0.0266` / `0.0274` |
| ALL_A (Currier A) | 71,224 | `-0.000822` | `-0.000196` | `-1.91` (`0.0594`) | `-0.87` (`0.2178`) | `+0.37` (`0.6832`) | `0.0064` -> `0.0370` / `0.0316` |

### Mid-Lag (d = 10..18) Binned Return Rates

| Stratum | K <= 6 (n) | K = 7..9 (n) | K = 10..12 (n) | K >= 13 (n) |
|---|---:|---:|---:|---:|
| B/3/S (Stars-Recipes) | `0.0000` (11) | `0.0080` (4743) | `0.0062` (10603) | `0.0050` (12036) |
| A/1/H (Herbal-A) | `0.0909` (11) | `0.0078` (4372) | `0.0062` (8985) | `0.0049` (9772) |
| B/2/B (Balneo) | `0.0000` (63) | `0.0109` (3940) | `0.0083` (7614) | `0.0102` (7639) |
| ALL_B (Currier B) | `0.0000` (90) | `0.0095` (12466) | `0.0065` (25721) | `0.0073` (27747) |
| ALL_A (Currier A) | `0.0333` (30) | `0.0073` (6020) | `0.0072` (12478) | `0.0051` (13804) |

### Interpretation
- **No distinct-item working-memory eviction:** B/3/S has the wrong sign (+0.000837); A/1/H (-0.000393) barely touches p=0.0495 against naive word-shuffle, but **fails completely against pure distance-decay (p=0.129)** and is **virtually identical to Timm-Schinner (null = -0.000407, z = +0.03, p = 0.535)**.
- **No K~7 threshold cliff** in any stratum.
- **Real secondary signal (burstiness / no FIFO penalty):** Once a word has already appeared in a paragraph, its return probability at d_last = 4..10 jumps **3.5x to 5.8x** (0.0073 -> 0.027 in ALL_B; 0.0064 -> 0.032-0.037 in ALL_A), with no FIFO drop between ref_recent and ref_older. This reflects paragraph-level lexical burstiness / copy-pool persistence rather than a fixed-slot eviction tray.
- **Verdict:** **REFUTED** as a ~7-item working-memory eviction mechanism.

---

## Experiment #9 — Inverse Generative-Model Tournament (`exp9_tournament.py`)

### The 10-Constraint Battery
1. **C1_R47_inline_MI (Mandatory R47):** 5-fold leaf-CV marginal-corrected final->initial predictive gain inside lines (mnats/join).
2. **C2_R47_beta_break (Mandatory R47):** Cross-line-break retention ratio beta_BREAK = T_BREAK / T_MID (near 0 = line-break reset; near 1 = continuous stream).
3. **C3_char_h2:** Within-word character conditional entropy H(c_t | c_{t-1}) (bits/char).
4. **C4_word_len_cv:** Word-length coefficient of variation std(len)/mean(len).
5. **C5_zipf_slope:** Log-log Zipf rank-frequency slope (ranks 1..500).
6. **C6_ttr:** Type-token ratio V / N at exact matched corpus size.
7. **C7_slot_rigidity:** Non-circular character positional locking 1 - H(start/mid/end | char) / log2(3).
8. **C8_line_edge_JSD:** Line-initial + line-final character Jensen-Shannon divergence vs line-interior (bits).
9. **C9_local_echo:** Excess within-line lag 1-3 near-copy rate (Levenshtein <= 1) over random pairs.
10. **C10_para_burst:** Paragraph-level top-50 word Fano factor ratio vs fixed-margin shuffle.

Every generator was run for **10 replicates** at the exact real paragraph and line-length structure, graded against real ZL3b + 30 leaf-block bootstrap replicates (PASS: z <= 2, PARTIAL: 2 < z <= 5, FAIL: z > 5).

### Currier_B (476 paragraphs, 22,558 words)

#### Scorecard & Elimination Summary
| Generator | PASS | PARTIAL | FAIL | R47 (C1+C2) | RMSE z | Eliminating Constraints (FAIL) |
|---|---:|---:|---:|:---:|---:|---|
| `M3_TimmSchinner` | 4 | 4 | 2 | **NO** | `9.44` | C1_R47_inline_MI, C8_line_edge_JSD |
| `M7_LineResetHybrid` | 6 | 1 | 3 | **NO** | `6.16` | C1_R47_inline_MI, C9_local_echo, C10_para_burst |
| `M2_WordMarkov2` | 5 | 2 | 3 | **NO** | `7.80` | C2_R47_beta_break, C8_line_edge_JSD, C10_para_burst |
| `M1_CharMarkov3` | 5 | 2 | 3 | **NO** | `8.38` | C2_R47_beta_break, C8_line_edge_JSD, C10_para_burst |
| `M6_ShorthandAbbrev` | 5 | 2 | 3 | **NO** | `9.63` | C1_R47_inline_MI, C8_line_edge_JSD, C10_para_burst |
| `M5_HomophonicZipf` | 4 | 2 | 4 | **NO** | `9.91` | C1_R47_inline_MI, C6_ttr, C8_line_edge_JSD, C10_para_burst |
| `M4_RigidSlot` | 1 | 3 | 6 | **NO** | `12.20` | C1_R47_inline_MI, C3_char_h2, C5_zipf_slope, C6_ttr, C8_line_edge_JSD, C10_para_burst |

#### Exact Metric Matrix (P=PASS, ~=PARTIAL, F=FAIL)
| Constraint | Real ZL3b (+/-boot SD) | `M3_TimmSchinner` | `M7_LineResetHybrid` | `M2_WordMarkov2` | `M1_CharMarkov3` | `M6_ShorthandAbbrev` | `M5_HomophonicZipf` | `M4_RigidSlot` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 R47 In-Line MI | `344.700 +/- 14.041` | `-0.517` (F) | `83.081` (F) | `326.292` (P) | `314.578` (P) | `-0.084` (F) | `5.120` (F) | `-0.121` (F) |
| C2 R47 beta_BREAK | `0.041 +/- 0.031` | `0.000` (P) | `0.009` (P) | `0.975` (F) | `0.992` (F) | `0.000` (P) | `0.478` (P) | `0.000` (P) |
| C3 Char h2 | `1.994 +/- 0.026` | `2.289` (~) | `2.093` (P) | `1.972` (P) | `1.987` (P) | `2.478` (~) | `1.835` (P) | `2.684` (F) |
| C4 Len CV | `0.351 +/- 0.005` | `0.357` (P) | `0.360` (P) | `0.351` (P) | `0.435` (~) | `0.332` (P) | `0.330` (P) | `0.298` (~) |
| C5 Zipf alpha | `0.991 +/- 0.025` | `0.920` (P) | `0.967` (P) | `0.987` (P) | `1.043` (P) | `0.955` (P) | `1.206` (~) | `0.475` (F) |
| C6 TTR | `0.207 +/- 0.013` | `0.253` (~) | `0.183` (P) | `0.142` (~) | `0.226` (P) | `0.203` (P) | `0.090` (F) | `0.469` (F) |
| C7 Slot Lock | `0.614 +/- 0.008` | `0.546` (~) | `0.586` (P) | `0.618` (P) | `0.615` (P) | `0.516` (P) | `0.651` (P) | `0.530` (~) |
| C8 Edge JSD | `0.308 +/- 0.019` | `0.004` (F) | `0.257` (~) | `0.003` (F) | `0.004` (F) | `0.003` (F) | `0.003` (F) | `0.004` (F) |
| C9 Local Echo | `0.024 +/- 0.004` | `0.045` (~) | `0.052` (F) | `0.009` (~) | `0.001` (~) | `0.002` (~) | `0.002` (~) | `0.000` (~) |
| C10 Para Burst | `1.551 +/- 0.045` | `1.517` (P) | `1.143` (F) | `1.017` (F) | `0.997` (F) | `1.111` (F) | `1.076` (F) | `1.006` (F) |

### Currier_A (234 paragraphs, 11,061 words)

#### Scorecard & Elimination Summary
| Generator | PASS | PARTIAL | FAIL | R47 (C1+C2) | RMSE z | Eliminating Constraints (FAIL) |
|---|---:|---:|---:|:---:|---:|---|
| `M7_LineResetHybrid` | 5 | 3 | 2 | **NO** | `3.81` | C1_R47_inline_MI, C9_local_echo |
| `M1_CharMarkov3` | 5 | 3 | 2 | **NO** | `7.38` | C2_R47_beta_break, C8_line_edge_JSD |
| `M2_WordMarkov2` | 6 | 1 | 3 | **NO** | `6.99` | C2_R47_beta_break, C6_ttr, C8_line_edge_JSD |
| `M3_TimmSchinner` | 3 | 4 | 3 | **NO** | `7.47` | C1_R47_inline_MI, C8_line_edge_JSD, C9_local_echo |
| `M6_ShorthandAbbrev` | 5 | 2 | 3 | **NO** | `7.48` | C1_R47_inline_MI, C4_word_len_cv, C8_line_edge_JSD |
| `M5_HomophonicZipf` | 4 | 2 | 4 | **NO** | `8.10` | C1_R47_inline_MI, C5_zipf_slope, C6_ttr, C8_line_edge_JSD |
| `M4_RigidSlot` | 1 | 4 | 5 | **NO** | `10.31` | C1_R47_inline_MI, C3_char_h2, C5_zipf_slope, C6_ttr, C8_line_edge_JSD |

#### Exact Metric Matrix (P=PASS, ~=PARTIAL, F=FAIL)
| Constraint | Real ZL3b (+/-boot SD) | `M7_LineResetHybrid` | `M1_CharMarkov3` | `M2_WordMarkov2` | `M3_TimmSchinner` | `M6_ShorthandAbbrev` | `M5_HomophonicZipf` | `M4_RigidSlot` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 R47 In-Line MI | `173.236 +/- 15.490` | `41.069` (F) | `170.436` (P) | `173.941` (P) | `-0.965` (F) | `-0.905` (F) | `4.917` (F) | `0.581` (F) |
| C2 R47 beta_BREAK | `0.096 +/- 0.066` | `0.065` (P) | `1.016` (F) | `0.987` (F) | `0.300` (P) | `0.300` (P) | `0.625` (P) | `0.600` (P) |
| C3 Char h2 | `2.144 +/- 0.018` | `2.203` (P) | `2.132` (P) | `2.118` (P) | `2.415` (~) | `2.397` (~) | `1.988` (P) | `2.854` (F) |
| C4 Len CV | `0.382 +/- 0.004` | `0.389` (P) | `0.473` (~) | `0.379` (P) | `0.387` (P) | `0.262` (F) | `0.364` (P) | `0.317` (~) |
| C5 Zipf alpha | `0.941 +/- 0.019` | `0.870` (P) | `0.980` (P) | `0.890` (P) | `0.820` (~) | `0.936` (P) | `1.199` (F) | `0.381` (F) |
| C6 TTR | `0.287 +/- 0.017` | `0.234` (~) | `0.295` (P) | `0.197` (F) | `0.301` (P) | `0.252` (P) | `0.109` (F) | `0.606` (F) |
| C7 Slot Lock | `0.577 +/- 0.005` | `0.561` (P) | `0.581` (P) | `0.581` (P) | `0.508` (~) | `0.574` (P) | `0.592` (P) | `0.485` (~) |
| C8 Edge JSD | `0.207 +/- 0.009` | `0.177` (~) | `0.006` (F) | `0.006` (F) | `0.007` (F) | `0.004` (F) | `0.006` (F) | `0.006` (F) |
| C9 Local Echo | `0.017 +/- 0.002` | `0.051` (F) | `0.000` (~) | `0.011` (P) | `0.046` (F) | `0.007` (P) | `0.000` (~) | `0.001` (~) |
| C10 Para Burst | `1.324 +/- 0.034` | `1.117` (~) | `0.995` (~) | `1.016` (~) | `1.611` (~) | `1.105` (~) | `1.068` (~) | `1.010` (~) |

### Key Takeaways from the Tournament
- **0 of 7 mechanisms pass all 10 constraints — and 0 of 7 survive mandatory R47 (C1 + C2) jointly.**
- **Continuous stream models (M1_CharMarkov3, M2_WordMarkov2)** pass C1 (314.6 / 326.3 vs real 344.7 mnats in B; 170.4 / 173.9 vs 173.2 in A), h2, Zipf, and slot locking, **but are cleanly eliminated by C2 (beta_BREAK = 0.98-1.02 vs real 0.041 B / 0.096 A), C8 (line-edge JSD 0.003-0.006 vs 0.308 B / 0.207 A), and C10 (burstiness 1.00-1.02 vs 1.55 B)**.
- **Natural-language cipher / shorthand models (M5_HomophonicZipf, M6_ShorthandAbbrev)** fail C1 (-0.1 to 5.1 vs 344.7 mnats), C8 (0.003 vs 0.308), and C10 (1.08-1.11 vs 1.55).
- **Timm-Schinner (M3)** uniquely matches paragraph burstiness (C10: 1.517 vs 1.551 in B), **but fails C1 (-0.5 vs 344.7) and C8 (0.004 vs 0.308)**.
- **Independent slot-table / Cardan (M4_RigidSlot)** is the worst model in both corpora (6 FAIL in B, 5 FAIL in A; RMSE_z = 12.20 B / 10.31 A), failing h2, Zipf, TTR, C1, C8, and C10.
- **Engineered M7_LineResetHybrid** achieves the lowest overall distance (RMSE_z = 6.16 B, 3.81 A) and passes C2 (0.009 B / 0.065 A), h2, length CV, Zipf, and slot locking — **yet still fails C1 (83.1 vs 344.7 B), C9 (over-echoes 0.052 vs 0.024), and C10 (1.143 vs 1.551 B)**.
- **What survives as the joint Voynich target:** Any viable production mechanism must simultaneously combine **(1) physical line-as-a-unit reset + edge specialization (C2 + C8)**, **(2) strong within-line cross-word orthographic coupling (C1 = 345 mnats B / 173 A)**, **(3) strong paragraph-level lexical burstiness (C10 = 1.55 B / 1.32 A)**, and **(4) restrained local 1-edit echoes (C9 = 0.024 B / 0.017 A)**.

---

## Recommended Next Steps
1. **Test a stronger line-resetting message-free baseline:** Upgrade M7 to a line-resetting word-bigram + edge-conditioned + paragraph-Dirichlet/copy-pool generator to see whether a purely message-free hybrid can pass all 10/10 constraints (defining the exact bar any linguistic or cipher theory must beat).
2. **Break out of the single-transcription ZL3b ceiling:** Move to Codex's lateral ideas **#3 (multi-transcription disagreement descendants using IT2a / RF / GC)** or **#5-#7 (Yale high-res scan ink/nib/ghost-ink physical tests)**.

---

- **Verified:** All numbers read directly from <local pivot workdir>/exp1_results.json, exp2_results.json, exp9_results.json, and read-only <local duet workdir>/LEDGER.jsonl + STATUS.md on the author's Windows PC (Dec 20, 2026).
- **Assumptions:** PASS/PARTIAL/FAIL thresholds in Exp #9 use standardized distance z <= 2, 2 < z <= 5, z > 5 against combined leaf-bootstrap + replicate SD with a 5% relative floor; M5/M6 are stylized synthetic cipher/shorthand models rather than real 15th-century Latin/Italian source corpora.
- **Unverified:** Sensitivity of Exp #1/#2/#9 on secondary transcriptions (IT2a, GC) or with uncertain [a:b] tokens retained.
