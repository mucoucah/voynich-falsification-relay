# Voynich duet FINDINGS

Nothing here claims the Voynich Manuscript is decoded or solved. Verdicts are Claude Opus audits of scripts executed by the orchestrator.

## Round 3 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-17 20:31:10 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends P9 and P18–19. P18–19 showed that a final-position signal is reproduced by Markov and Timm–Schinner message-free texts. This round adds a within-word test where the whole suffix is held fixed, plus an order-1 versus order-2 Markov contrast, so it partly reaches the PISTES lead "several message-free generators under one budget". It is not a duplicate of any PRIOR_WORK item. It is low i
- Controls: Adequate as run, but they cut against the stated framing.
- **What was controlled:** the proposal ran an exact sign-flip test across physical leaves, with Currier A and B, hand and section kept separate. The challenge added a within-folio word shuffle, order-1 and order-2 character Markov surrogates (20 runs each), removal of the quires and suffixes that carry the effect, and an A replication using token-level cleaning.
- **What they show:** the order-1 surrogate (which treats q as an independent optional prefix) does not reproduce the effect. The order-2 surrogate, which contains no message, 
- Caveats: 1. **The pattern is a trigram statistic.** An order-2 character model with no message reproduces the direction, the plus-rate (0.760 vs 0.775 real) and most of the odds ratio (3.27 vs 4.09 real). Only 20 surrogate runs were made and no spread is reported, so we cannot say whether the real 4.09 lies outside the surrogate range.
2. **The q-specific mechanism is unresolved.** The q-versus-other-letter comparison (`qo vs Xo`) is 1/3 and the Xo class has only 12 tokens in B. Other contexts favour k even more strongly than qo does (`l`/`ol` reach P(k)=0.939), so the effect may be about where the gallows letter sits and what comes before it, not about q itself. Astra noted this positional limit too.
3. **The "length" comparison was weak.** It mixed q=0 and q=1 tokens, and q makes up a different s
- Reply-ready summary: We tested whether word-initial EVA `q` goes with `k` rather than `t` when the rest of the word is held fixed, comparing matched pairs like qokR/otR against qotR/okR. In Currier B it does: 69 vs 20 discordant pairs, exact leaf-level p≈3×10⁻⁵. It holds without quires M and T, and it replicates in Currier A under token-level cleaning (25 vs 6, p≈0.012). A message-free order-1 character Markov text does not reproduce the effect (0 of 20 runs). An order-2 character Markov text does: it passes the same decision rule in 19 of 20 runs, with an odds ratio of about 3.3 against 4.1 in the real text. So this only rules out q as an independent optional prefix; it is a local three-character constraint that a message-free generator can produce, and says nothing about meaning.
- Next step: Run 200 or more order-2 and order-3 Markov surrogates, plus a Timm–Schinner-style generator, under one fixed budget. Report the full distribution of the stratified odds ratio and the leaf-test excess, so we can tell whether the real Currier B value (OR 4.09) exceeds the message-free range. In the same run, test position against identity with a larger matched set: qo versus the `ch/sh`+o forms, and o versus l/y, keeping the suffix and folio fixed.
- Full audit: rounds/R3/verify/response_claude-opus.md

## Round 5 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-17 21:18:14 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior work. This is not a duplicate. It builds on the repo's "Fabrication study" (a message-free process reproduces 12/13 B-page measures) and on P18–19, where a positional signal was also reproduced by Markov and Timm–Schinner texts. What is new is the statistic: a lag-two near-copy ("echo") count, tested with an exact conditional permutation. That permutation keeps every observed adjacen
- Controls: Adequate for the narrow claim, weak for any claim of meaning or message.
- **What is adequate:**
  - Currier A and B are tested separately.
  - Strata cover hand × section (L/H/I).
  - Reverse-column (RIGHT) and full-line (BOTH) anchors are included.
  - The exact null comes with a power calculation and a top-leaf/top-pivot influence check.
  - Six surrogates were run through the identical test: folio word shuffle, folio column shuffle, within-paragraph shuffle, 5-line-band shuffle, within-line shuffle, and a W=25 copy-mutate generator.
- **What is weak:**
  - Only 30 surrogate replicates.
  -
- Caveats: 1. **Truncated stdout.** The counter-test stdout I received starts partway through Section 3. Sections 0, 1, 2 and 2B are not visible: the paragraph audit, leave-one-out p-values, the split into exact repeats versus one-edit near-copies, the edit-subtype table, the paragraph and line-role controls, and the start of the Section 3 LEFT-B block. Nothing from those sections can be cited.
2. **Currier B and left-anchor only.** The effect shows only in Currier B with the left anchor. It is not lag-two-specific under the reverse anchor. Currier A goes the opposite way.
3. **Multiple comparisons.** About 6 primary aggregates plus about 30 lag/stratum cells were inspected. Only the pre-designated LEFT B result passes 0.025 cleanly; it would also survive a two-way Bonferroni correction (0.0125). The
- Reply-ready summary: We tested whether words two positions apart in a line are near-copies of each other (one EVA edit apart) more often than chance. The baseline was an exact conditional null that keeps every observed adjacent word pair fixed. In Currier B, counting columns from the left, we found a modest excess: 78 observed vs 64.9 expected, exact p ≈ 0.009. It came mainly from hand 2 balneological and hand 3 star/recipe pages, and it is absent or reversed in Currier A. The signal weakens when columns are counted from the right (p ≈ 0.19) or only complete lines are used (p ≈ 0.11), and it is not specific to lag two in those views. A simple message-free copy-and-mutate generator produces a comparable excess on the same test. So this is a production constraint (something like local copying with memory), not evidence of meaning, and nothing here deciphers any text.
- Next step: Calibrate a copy-mutate generator to match the observed number of variable cells and adjacent-word echo rates for each L/H/I stratum (fit the window and copy probability on held-out folios), then run 1,000 replicates through the exact LEFT/RIGHT lag profile. Pre-register the rule: if the real B lag-two excess and the even-lag shape (lag2, lag4 > lag3) fall inside the calibrated generator's 95% band, abandon the lag-two hypothesis. Also re-run with the counter-test stdout captured in full, so the
- Full audit: rounds/R5/verify/response_claude-opus.md

## Round 4 - PARTIAL_LEAD (parser-fix backfill from the existing Claude audit; proposer Gemini 4 Neon (agy); backfilled 2026-12-17 22:05:02 CT)

- Note: logged at the time as DUPLICATE_OR_UNVERIFIED because parse_verdict() did not recognise Claude's line "**Overall verdict: PARTIALLY CONFIRMED.**". Mapped to PARTIAL_LEAD (Thiago approved checking this, t201u, Dec 17 2026 10:00 PM CT).
- Gate: exit=0 ran_ok=True
- Claude's conclusion: In Currier A (almost entirely hand 1 Herbal), word endings before a drawing intrusion (<->) and word beginnings after it look like line edges, and this holds up under the controls. The claim that word-to-word glyph linkage "resets" across a gap is not established (column-layout confound; shifted edge inventories). In Currier B every dimension is inconclusive. Nothing in the round decodes or reads any text.
- Key executed numbers cited by Claude: A before-gap rho = +0.61 (99% CI [+0.37, +0.91]); A after-gap rho = +0.56 (CI [+0.37, +0.75]); line-final -m does not carry over to gaps (A 2.81% before-gap vs 10.08% line-final).
- Caveats: novelty partly overlapping (S92 autour-des-tiges; Steckley & Steckley 2024 cited by the repo, not fetched); unchecked anomaly of zero p/f/t/k word starts right after a gap (no null computed).
- Full audit: rounds/R4/verify/response_claude-opus.md

## Round 8 - PARTIAL_LEAD (proposer Gemini 4 Neon (agy), 2026-12-17 22:19:35 CT) - OVERCLAIM FLAG

- Gate: exit=0 ran_ok=True
- Novelty: New measurement, not a repeat. It builds on two items in PRIOR_WORK. The first is the open lead "organisation by quire, hand and section". The second is the page-order study ("78v–81r join compatible with all 120 successive orders"). PRIOR_WORK has no test of text similarity against bifolium conjugacy or leaf identity.
- Controls: Adequate for the main bifolium contrast (T1), weak for interpreting it.
- **Done properly:**
  - The run is stratified by quire × Currier language × Davis hand × section ($Q×$L×$H×$I), with Currier A and B reported separately.
  - Pairs are matched by distance between folios (exact-df matching).
  - The p-values come from permutations: whole leaves for T1, sign flips for T2 and T3, intact bifolia for T4.
  - A leave-one-quire-out check, uncertain-reading checks (STRICT_CLEAN, JOIN_COMMA), ALL_LOCI, a same-$C check and an equal-length subsample are all reported.
  - Five message-free surrogates
- Caveats: - **Bifolium vs leaf is unresolved.** The same-leaf effect (T2) cannot be told apart from a bifolium-level effect. SURR_BIFOLIO_COPY produces negative T2p with no leaf-level mechanism. The leaf-as-writing-unit reading is therefore not supported. The bifolium reading (T1) is the defensible part.
- **The counter-test neither confirms nor refutes.** Its stricter filtering left almost no power: 3/400 planted recovery for A T1, 0/400 for T2 in both languages. For Currier B, T1 has the same sign but does not reach α. "Weakened", not "refuted", is the right reading of it.
- **The WORD metric is not robust for Currier A.** CHAR3 (word-internal character trigrams) carries most of the A result. This fits shared spelling habits within a bifolium more than shared vocabulary.
- **Possible confounds:**

- Reply-ready summary: Within strata of quire, Currier language, Davis hand and section, we compared pages at the same folio distance. Pages on the two leaves of one bifolium had more similar character-trigram profiles than pages from different bifolia. The differences were −0.00275 (perm. p=0.004) for Currier A and −0.00157 (p=0.001) for Currier B. They stayed negative when any one quire was dropped and when uncertain readings were stripped. Facing pages from different bifolia showed no extra similarity in the current binding order (A p=0.75, B p=0.37), although the test had full power against serial copying. A message-free generator that writes each bifolium as a unit reproduces the pattern. So this is a codicological constraint (the bifolium may have been a production unit, or the current order may not be the writing order), not evidence about meaning, and a stricter independent re-test was too underpowered to confirm it.
- Next step: Re-run T1 (CHAR3, A and B separately) with two changes:
- A null that keeps serial dependence: circularly shift leaves within each quire stratum, or report T1's false-positive rate under SURR_SEQ_COPY.
- A nesting-depth covariate (rank of bifolium from the quire centre) added to the distance-matched contrast, with the leaf-level question (T2) tested only *conditional on* bifolium.

The bifolium-unit reading stands only if T1 stays below α = 0.00625 under both.
- Full audit: rounds/R8/verify/response_claude-opus.md

## Round 10 - PARTIAL_LEAD (proposer Gemini 4 Neon (agy), 2026-12-17 23:00:33 CT)

- Gate: exit=-9 ran_ok=False
- Novelty: This extends prior work rather than duplicating it. It builds on PRIOR_WORK P9 (predicting the next word's initial from the previous word's final), P18–19 (a final-position signal that Markov and Timm–Schinner message-free texts also reproduce) and the fabrication study (a message-free process reproduces 12/13 B-page measures). What is new is the question: do the endings of two adjacent words in a
- Controls: Weak.
- **Proposal script failed.** It timed out (exit_code=-9, timed_out=True, 129.78 s). Only Section [1], the primary block-permutation results, was printed. None of its own message-free surrogates (S0 shuffle, Markov orders 2–4, copy-mutate) or positive controls (P1–P3) produced output. The decision summary in [6] never ran, so its pre-registered SUPPORTED/REFUTED rule was never applied.
- **Counter-test ran cleanly** (exit 0, 1.54 s). It separates Currier A and B and Davis hand × section (L/H/I) cells, and audits uncertain readings ([a:b], ?, @, comma, <->), which are masked.
- **"M2" is 
- Caveats: 1. **Not a broad morphological concord.** Across A/B × SUF1/SUF2/PREF1, only B/SUF2 is significant at the pre-registered α=0.004. That cell is concentrated in the ending pair ey→ey.
2. **It mostly fails conditional controls.** The B excess drops to p=0.38 without -ey words and p=0.59 when the next word's initial is fixed (M3). On clean lines only it is p=0.04, which misses α=0.004.
3. **A message-free mechanism partly reproduces it.** The ending-copy competitor reaches the observed count in about 11% of runs (copyTail=0.1139), so the signal is not specific against that mechanism.
4. **Sensitivity is low, so this is not a refutation.** Under the counter-test's own decision table, this case is "inconclusive". The live (movable) sample shrinks from 478 to about 150–180 under the stricter mode
- Reply-ready summary: We tested whether adjacent Voynich words from different word families tend to share endings, which is one signature of grammatical agreement. Currier A and B and Davis hands/sections were kept separate, and uncertain readings were masked. In five of six cells there was no excess. One cell, Currier B two-glyph endings, showed one (338 observed vs 288.0 expected, p≈0.001), mostly from "-ey" followed by "-ey". Under a stricter randomisation the B excess holds (p=0.002), but it vanishes once "-ey" words are excluded (p=0.38) or the next word's first glyph is held fixed (p=0.59). A simple ending-copying process with no message also reaches it about 11% of the time. We read this as a local writing or copying pattern concentrated in "-ey" endings, worth one more targeted test. It is not evidence of grammar, and nothing here is decoded.
- Next step: Pre-register a single confirmatory test of the B/2/B (hand 2, herbal, Currier B) "-ey"-excluded ending excess. Use the counter-test's conditional null, add a held-out split by quire, and add a stronger message-free benchmark: a copy-mutate generator tuned to match the observed adjacent echo rate. Cap it at R≤1000 so it finishes well under 60 s. Separately, rerun the proposal's surrogate section (S0–S4, P1–P3) with N_SURR≤20 so its power and surrogate p-values are actually reported.
- Full audit: rounds/R10/verify/response_claude-opus.md

## Round 17 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 01:12:18 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior items P18–19 (position-specific initial/final signal, which message-free texts reproduced) and P9 (next initial predicted from previous final). It moves the line-end question to internal `<->` interruptions, where the text is broken by a drawing. That interruption-versus-margin comparison does not appear in PRIOR_WORK. The left-margin result on words after a gap is also new. Nei
- Controls: Adequate for a lead, but not yet for a verified finding.
- **What was done well:**
  - Currier A and B are tested separately.
  - Scores are learned with each leaf held out.
  - Comparisons are matched on leaf × exact word length.
  - Two placebo positions (the word before the gap word, g−1, and the word after it, g+1) are tested.
  - A conditional-Markov comparison uses the second-to-last character.
  - A message-free second-order character-Markov surrogate places gaps by width collision. In the no-effect mode it detects nothing (detect=0.00), and in the full-effect mode it detects the effect
- Caveats: 1. **Hand and section concentration.** The Currier A signal is almost entirely hand 1, herbal section (A/1/H: 359 of 377 local-clean pre-gap words). EVA `n` (the `-aiin` family) supplies 68% of Astra's G excess. A/1/P is small (n=18), and Currier B is borderline: p≈0.005 against a cutoff of 0.00625, and significant only under the local-clean parser.
2. **Strict tests miss the cutoff.** Exact-length matching (G4) and the fully cleaned ablation with `m` excluded (G7) both fail 0.00625. The strong z-values come from the leaf × exact-length direct-marginal test and the wider local-clean parse, both chosen after the fact.
3. **Partial transfer only.** Full-strength transfer, meaning the word before a gap looks like a true line-end word, is refuted in A (strict and local-clean p≤0.001) and in B 
- Reply-ready summary: In the ZL3b-n transcription, we looked at clean words that sit just before an internal `<->` break (text interrupted by a drawing). In Currier A, mainly hand 1 in the herbal section, their final characters lean partway toward line-end endings: about 0.55–0.72 of the true line-end shift, z≈4.3 (strict) to 8.8 (wider parse), with placebo positions null and the effect holding when words ending in `m` are excluded. Currier B shows only a borderline version (p≈0.005). Words just after a break show the mirror pattern: they start more like line-initial words, in both A and B. A message-free Markov surrogate confirmed the test is calibrated, but this is a layout/writing-process pattern that says nothing about meaning, and the pre-registered decision rule was inconclusive.
- Next step: Pre-register one confirmatory test using the leaf × exact-length direct-marginal design, the local-clean parser and fixed A/B cutoffs. Run it against two message-free generators that do track line position (a Timm–Schinner-style self-citation generator and a line-position Markov model in which gaps are treated as line ends versus ignored), and check whether either reproduces both the partial right-margin shift (ratio ≈0.5) and the left-margin initial shift. Before that, audit a sample of A/1/H `
- Full audit: rounds/R17/verify/response_claude-opus.md

## Round 19 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 01:48:42 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior items. Prior P9 already showed that a word's last sign helps predict the next word's first sign. P18–19 showed that end-of-word signals are also reproduced by Markov and Timm–Schinner texts generated without any message. The new question here is whether that dependence carries across the `<->` interruptions as it does across ordinary spaces. The run does not answer it. The test 
- Controls: Weak. The design has the right controls on paper: exact permutation tests within blocks, a leave-one-leaf-out scorer, separate Currier A and B, L/H/I cells, a sensitivity run on clean lines only, and models with no carryover, half carryover and full Markov carryover. In practice they have almost no power, between 0.000 and 0.023. In Currier A the calibration check on ordinary spaces fails at the script's own alpha. Gemini's counter-test, which had the copy-mutate surrogates, crashed with an IndexError and printed nothing. So no copy-mutate control was actually computed.

EVIDENCE (lines from t
- Caveats: 1. **Too much data dropped.** The strata lines add up to 606 raw `<->` lines, of which 110 were matched: about 82% discarded. That figure comes from the proposal's own stdout, so it is verified even though Gemini's script crashed. Currier B rests on 6 folio sides and 5 leaves, and 34 of its 41 pairs come from B/2/B (3 leaves). B/5/H contributes nothing. Hands 3 and 5 and most sections are effectively missing from the test.
2. **The pipeline has not been shown to work in Currier A.** The baseline on ordinary spaces is not significant there (p=0.0505 against alpha 0.0125).
3. **The one strong signal is already known.** In B, ordinary spaces show dependence between a word's last sign and the next word's first sign (p=1.4e-06). That is essentially P9 and not new.
4. **Odd estimates suggest fra
- Reply-ready summary: We tested whether the link between a word's last sign and the next word's first sign carries across `<->` interruptions in the ZL3b-n transcription, with Currier A and B and Davis hand/section cells kept separate. We used exact constrained permutation tests against three models: no carryover, half carryover and full Markov carryover. Strict matching kept only 66 seams in A and 41 in B (B mostly from three leaves of hand 2 in the Biological section). The test's power was at most 0.023. A failed its own calibration check (p=0.050 on ordinary spaces) and B was inconclusive (p=0.19 against the no-carryover model). So this run says nothing either way about whether `<->` acts like an ordinary space or like a reset. The message-free copy-mutate comparison did not run because the script crashed, so it remains open.
- Next step: Fix the counter-test crash. The leave-one-leaf-out matrices are built on a smaller per-cell alphabet than the index map: `extra_seams` differs between the SMOOTH=10 and SMOOTH=24 builds (the second leaves out the line-break seams), so the shared `c2i_map` can point past the end. Build both scorers with the same seam set, or index with each build's own `c2i`. Then rerun the full-sample test, which uses every secure `<->` seam and no greedy side-matching. Run it with the copy-mutate RESET and CARR
- Full audit: rounds/R19/verify/response_claude-opus.md

## Round 25 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 03:46:03 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior work. It takes PRIOR_WORK S146 (sign height vs free space above, positive on 20/21 pages) and P36–37 (line-initial sign equivalence, reliability control failed) and adds something those items do not contain: a frame-matched first-p/f hazard test of paragraph-opener lines against body lines, using a line-shuffle null and an exact conditional Markov null. That p/f gallows cluster 
- Controls: Mostly adequate, with weak spots.
- **What was done well:** Currier A and B are separated, and so are L/H/I cells. Uncertain readings are handled by keeping only the secure prefix of each line. Each side contains both line types (balanced sides). The design uses a line-label shuffle, a conditional Markov surrogate, a planted-effect calibration and leave-one-leaf-out.
- **Weak spots:**
  - Calibration power is low in A: P(detect planted) is 0.221.
  - The Markov p-value for A sits at the alpha edge: 0.0100 against alpha 0.0125, with R=199.
  - The counter-test stdout as captured starts in the m
- Caveats: 1. **Currier A:** the effect sits entirely in the first eligible slot. The first-slot-plus-copy generator fully reproduces the later slots (p=1.0). A frame-blind surrogate also accounts for A. A does not survive the strict-clean filter. So in A this is not evidence of an extra hazard inside word frames.
2. **Currier B:**
   - About 97% of the pooled U comes from comparisons across different sides. The same-side comparison gives +0.42 pp, and the two significant cells give 0 and +0.64 pp under it.
   - Most opener p/f falls in frames that do not occur on body lines (36% matched vs 58.5% expected under the frame-blind surrogate). That points to vocabulary composition.
   - Opener slots that sit past the end of the previous line are much richer in p/f (30.7%) than slots under ink (6.1%), cons
- Reply-ready summary: We tested whether p/f gallows replace k/t more often on paragraph-opening lines than on body lines within the same word frame (word shape with the gallows masked). We compared against line-label shuffles and a conditional Markov surrogate, separately for Currier A and B. The pooled frame-matched excess passed both controls (A +21.6 pp, B +4.7 pp). Stricter checks shrink it: in A the excess sits only in the first eligible gallows of a line, and a simple generator that preserves that first gallows reproduces the rest. In B it mostly disappears when comparisons are restricted to the same page side, and it concentrates in opener-line positions that extend past the end of the line above. This fits your S146 free-space finding better than anything linguistic. It is a layout and gallows-choice constraint, not evidence about meaning, and nothing here deciphers any text.
- Next step: Run a single preregistered test in Currier B only, within opener lines only, matched on side and frame. Score p/f against horizontal clearance measured in the image (free space above each gallows) rather than the character-count overhang proxy. Report the same-side Markov null and per-hand (Davis $H) results, and state in advance that an effect below +2 pp, or failing to reach alpha at the same-side level, abandons the internal-frame interpretation.
- Full audit: rounds/R25/verify/response_claude-opus.md

## Round 27 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 04:23:19 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK P18–19, the position-specific substitution study. P18–19 found a final-position signal, but Markov and Timm–Schinner message-free texts also reproduced it. The new elements here are a comparison of the same stem's endings inside one folio, a leaf-level sign test, and leave-one-leaf-out. Line-final `-m` enrichment in itself is not new. The new hypothesis is that `r` and `l` 
- Controls: weak.
- **What was done:** both scripts ran (exit 0, 0.46 s and 1.86 s, corpus unchanged). Currier A and B were analysed separately, with hand/section cells and an a/o vowel split. Lines with `[..]`, `?` or `<->` were excluded, and the counter-test checked that the result holds when `<->` lines are put back in.
- **First weakness:** the only message-free surrogate is a copy/redraw chain fitted to internal-slot endings. By construction it has no positional effect, so `null0` accepting 0/128 is close to automatic. No Timm–Schinner or Markov whole-text generator was run.
- **Second weakness:** th
- Caveats: - **Mechanism not identified:** the specific claim that `r` and `l` both turn into `m` is unsupported. Dilution and the `-iin`→`m` alternative pass B just as well.
- **Currier A:** fails at leaf level for every letter.
- **Driven by a few cells:** the effect is mostly Currier B a-stems, largely hand 3 / section S. B o-stems collapse once their top stems are removed.
- **Excluded lines:** dropping uncertain lines removes a large share of loci in some cells (e.g. A/1/H: 517 of 1198 P0 lines flagged uncertain). Only the `<->` exclusion was checked for sensitivity; lines with `[..]` or `?` were not.
- **Truncated output:** the start of the counter-test stdout (sections 0–2C) was cut off. I did not rely on any number from there.
- **No message-free whole-text generator:** none was tested, and P
- Reply-ready summary: We tested whether line-final Voynich words with stems ending in a/o swap `-r`/`-l` endings for `-m`, comparing the same stem within each folio. In Currier B, line-final `m` gain is strong and survives leaf-level and leave-one-leaf-out tests (m +36.56 pp, p_leaf ≈ 1e-6). In Currier A the overall decision rule fails. A calibration audit showed that the test cannot tell an r+l→m process apart from uniform dilution or from an `-iin`→`m` process (B acceptance 0.93 / 0.93 / 0.98). So this only describes how word endings change at line ends in B. It says nothing about meaning and does not support any spelling-rule mechanism.
- Next step: Run one multinomial test on B a-stems that covers the full ending set (`m`, `r`, `l`, `-iin/-in`, other) at once. It should compare the dilution, `-iin`→`m`, r-only and r+l→m models by likelihood, with a held-out set of folios. Also run the same pipeline on Timm–Schinner and Markov message-free texts, to check whether they produce the B line-wrap `m` shift and the `-aiin` depletion.
- Full audit: rounds/R27/verify/response_claude-opus.md

## Round 31 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 05:32:15 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior item P9 ("predict next initial from previous final", which found a predictive gain). This run splits that end-of-word to start-of-next-word dependence by where the join falls: inside a line or across a line break ("wrap"). It also adds a held-out per-folio model, left and right comparison joins, A/B, hand and section strata, and a layout-matched counter-test. PRIOR_WORK.md does not c
- Controls: weak. The controls that were run are well designed:
- an exact conditional swap null, with flat (reset), half-strength and full-strength alternatives;
- the joins just before and just after the line break, scored the same way;
- the test folio left out of training;
- one-edit copy exclusion;
- a training-support filter;
- in the counter-test: tested joins withheld from training, a separately trained model for each join position, and orientation drawn per folio.

The weaknesses:
- **Clustering.** The proposal's p-values treat 143 groups of four lines from only 36 folios as independent. Once the
- Caveats: 1. **The point estimate is stable; the significance is not.** In B, the line-interior model predicts the joins just before and after a line break well (D about +0.75 to +0.97 in every view). Across the break, D stays near zero in every view (−0.32 to +0.04). But once orientation is drawn per folio and the tested joins are withheld, neither B arm passes its own pre-registered rule:
   - layout-matched: the before/after comparison joins failed (`?-?`);
   - all clean groups: wrap `lo` was 0.01207, just above the 0.01 threshold.
2. **The counter-test also had low power** (0.25 and 0.54 against the flat alternative). So "inconclusive" here means under-powered, not contradicted.
3. **A cell-specific wrap model also fails across the break.** A model trained only on cross-break joins, from other 
- Reply-ready summary: In Currier B text we compared how well a model trained on line-internal transitions predicts the order of word joins across a line break versus just before and just after it. The model predicts the before and after joins strongly (mean contrast about +0.75 and +0.84 nats over 143 four-line groups from 36 folios). Across the break the contrast is about zero (−0.11), and this pattern shows up in both hand 2 (biological section) and hand 3 (stars section). A stricter counter-test drew orientation per folio, withheld the tested joins from training and matched line lengths. It kept the near-zero break-crossing estimate, but the result no longer met our pre-set significance rule, so we treat it as a lead rather than a finding. Currier A had too little data to test, and nothing here says anything about meaning.
- Next step: Run the identical pipeline, with orientation drawn per folio and tested joins withheld, on three kinds of text with matched line lengths:
- Latin and Italian prose with arbitrary line breaks, plus the same texts broken into verse or list lines;
- a Markov surrogate written continuously and then wrapped into lines;
- a Timm–Schinner-style copy-mutate surrogate, generated once continuously and once line by line.

Pool more B folios to raise power for a fresh line-start ("reset") pattern above 0.8.
- Full audit: rounds/R31/verify/response_claude-opus.md

## Round 32 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 05:44:54 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior item P18–19 (position-specific final-sign signal, which Markov and Timm–Schinner message-free texts also reproduce). The new question is whether a word-final EVA `m` follows the physical interruption of a line (the `<->` drawing gap) or the true line end. PRIOR_WORK.md has no study comparing interruptions with line ends. Line-final `m` enrichment itself is an old observation in Voyni
- Controls: weak. Strengths: the run keeps Currier, Davis hand and section cells (L/H/I) separate, permutes by physical leaf (exact sign test), and uses two same-cell word-Markov message-free generators (continuous and restart). It excludes lines with `[a:b]` or `?` readings and lines with more than one gap, and it reports sensitivity checks and attrition. Weaknesses:
- **Only one cell has power.** The B-herbal replications have 2–5 leaves each. With k leaves the smallest possible exact sign p is 2/2^k, which is 0.0625 for 5 leaves, above the Bonferroni alpha of 0.0167. So "INCONCLUSIVE" was guaranteed be
- Caveats: - **Effect size.** The effect rests on 22 versus 6 `m` endings, over 16 informative leaves, in a single cell: Currier A, hand 1, herbal.
- **Reading the two arms.** The data fit the continuous generator, where the gap is ignored (observed 8.995 falls inside [0, 10.05]), and reject restart, where the gap is treated like a line end. So at drawing interruptions the scribe behaves as if mid-line. That is a constraint on where line-end `m` happens. It says nothing about grammar or meaning.
- **Geometry is unmeasured.** A right-margin space-saving convention could produce the same pattern as a linguistic boundary.
- **Exclusions.** 189 of the 1,198 P0 lines in A/1/H were excluded for uncertain readings. The `left_shorter` subset (n=28) shows no gap effect but has no power.
- **Multiple compariso
- Reply-ready summary: In Currier A, hand-1 herbal lines (189 lines on 37 leaves, uncertain readings excluded), EVA words ending in `m` occur at 11.6% at true line ends but 3.2% just before a drawing interruption (`<->`). The leaf-level exact test gives p≈0.003. A message-free word-Markov generator that treats each stretch as its own line produces a gap-versus-end difference this large in only 1% of runs (rank p=0.01). A continuous generator that ignores the gap reproduces it. That suggests the line-end `m` effect is tied to the actual end of the line, not to any break in writing. The Currier B herbal cells have too few leaves to test this, and margin geometry hasn't been measured, so this is a constraint worth checking, not evidence of meaning.
- Next step: Pool B-language interrupted lines across hands and sections into a leaf-stratified test with at least 8 leaves, so the exact sign test can actually reach the threshold. Rerun the counter-test with its stdout captured in full. Replace the penultimate-sign conditioning with word length plus the preceding word's final sign, and add a per-line measure of the right-margin space that remains, taken from page images.
- Full audit: rounds/R32/verify/response_claude-opus.md

## Round 33 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 05:58:04 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior item P9 ("predict next initial from previous final": predictive gain, no phonetics or meaning). The new question is whether the final-to-initial dependency carries across the `<->` interruptions (single gaps in a line) in the transcription. The new controls are held-out-leaf training, an exact conditional null, same-line ordinary joins and edit-distance conditioning. I found no prior
- Controls: weak.
- **Both runs, ran cleanly:** exit_code=0, not timed out, corpus unchanged.
- **Proposal positive control was empty:** the primary ordinary control had only 4 pairs, with power_C=0.000 and power_R=0.000, so it could never pass.
- **Counter-test control fails too:** the counter-test replaced it with same-line ordinary joins, and the fitted Markov model (T1, "full fitted transition effect") is rejected on those ordinary joins in all three primary variants. The test's own calibration therefore fails.
- **Message-free benchmark missing:** neither script ran a Markov or copy-mutate generator.
- Caveats: - **The gap result is not specific to gaps.** The fitted model is rejected at the gaps (p_continue=0.00105; p_T1=0.0013 in WIDE_SHUFFLE). It is rejected just as much on ordinary same-line joins (p_T1=0.0059). In WIDE_SHUFFLE the ordinary joins do not even beat the no-transition null at alpha 0.05 (p_T0=0.060).
- **No difference between gaps and ordinary joins is shown.** The test had the power to find one in WIDE_SHUFFLE (best_possible_bound 3.0e-05) and did not (p_bound=0.48). The proposal's "RESTART" label is therefore unsupported.
- **The more likely explanation is a modelling problem.** Pooling D per leaf, smoothing toward initial frequencies, and leaf-level held-out training probably mis-specify the transition strength. That is more likely than a real fact about the writing.
- **Resul
- Reply-ready summary: We tested whether the known dependency between one word's final glyph and the next word's initial glyph carries across the `<->` line interruptions in ZL3b-n. The main test used Currier A, hand 1, herbal pages, with held-out-leaf training and exact conditional nulls. The fitted transition model was rejected at the interruptions (p≈0.001), but it was rejected just as strongly on ordinary same-line joins (p≈0.006). A direct gap-versus-ordinary comparison found no weakening at the interruptions (p_bound≈0.48). So the result is inconclusive: it says more about how well the transition model is calibrated than about the writing process. Currier B strata had too few interruptions to test.
- Next step: Fix the calibration before testing interruptions again. Score individual joins instead of per-leaf sums, so there are more units than the 26 leaves in WIDE_SHUFFLE, and drop or tune the smoothing toward initial frequencies. Rerun until the ordinary-join control passes (T1 accepted and T0 rejected on held-out pages). Then run the same pipeline on a Markov surrogate and a copy-mutate surrogate with the same `<->` positions inserted. Only after that, retest gap attenuation in A/1/H, and pool B herb
- Full audit: rounds/R33/verify/response_claude-opus.md

## Round 34 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 06:11:18 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior work without duplicating it. The closest prior items are P9 (predicting the next word's initial from the previous word's final; that test spans one word boundary, not two) and the fabrication study (message-free generators reproduce most B-page measures). Testing whether two-letter word endings recur at distance two, X ending = Z ending in an X-Y-Z triple, against exact enumerated wo
- Controls: Adequate in design, weak in power.
- **Design (good):**
  - The null is an exact enumeration of reconnections. Each one keeps every word-to-word transition, the line lengths and the exact X=Z repeats. The generated texts reproduce the enumerated expectations: M1_mean=291.675 against E1=291.917.
  - The counter-test conditions on a line-clustering statistic that ignores distance (C), adds copy and edit-distance controls, and recomputes the leave-one-leaf-out deltas under that conditioning.
  - Reversed direction and same-length matching are run as sensitivity checks.
  - Strata are kept separat
- Caveats: - The proposal printed `positive_direction_robust=True`. The counter-test overturned that: once C is fixed, the leave-one-leaf-out range crosses zero.
- The strict-control p of 0.063 is near the 0.05 threshold, but that distribution has only 5 support points and zero non-randomised power. It must not be cited as a near-significant result.
- The null is rejected nowhere, and the 2^T "doubling" alternative is refuted nowhere. The B-side deltas (about +1.3 to +2.3 returns) are positive, but the B strata are not independent replications and the design cannot separate that sign from chance.
- The exploratory strata have no multiplicity correction. This does not matter here, because nothing is significant.
- Only about 0.031 of the null mass sits at the observed C, so the conditioned test uses a
- Reply-ready summary: We tested whether Voynich word endings come back two words later more often than a word-level Markov reconnection allows. The null kept each page's word-to-word transitions, line positions and exact repeats, and was enumerated exactly. In Currier B, hand 3, the stars section (B/3/S, 417 clean lines), we observed T=294 against a null expectation of 291.9 (p=0.27). After also controlling for distance-blind ending clustering, the excess was +1.4 (p=0.35), and dropping single leaves moved it between −0.17 and +2.66. Power was only about 0.3–0.5 and Currier A gave essentially no information, so the test cannot tell this from a message-free Markov process. It is a constraint with low power, not evidence of linguistic structure.
- Next step: Raise power before rerunning, and calibrate it in advance.
1. Recover more blocks: matching on line position j is the bottleneck, so match on page plus distance from the line edge (or position quantile), and run a sensitivity analysis that keeps lines with uncertain spaces (`,`).
2. Calibrate first: run the same pipeline on a copy-mutate (Timm–Schinner-style) generator with planted lag-two ending reuse and on a plain Markov surrogate, and require power_detect ≥0.8 before applying the test to B/3
- Full audit: rounds/R34/verify/response_claude-opus.md

## Round 35 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 06:24:16 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New as a specific measurement. No PRIOR_WORK item tests whether line-prefix and line-tail widths compensate. It builds on the layout and fabrication strand in PRIOR_WORK (the S146 sign-height-vs-free-space study, the 2–12 column line-grid study, and the fabrication study's message-free reproduction of B-page measures). It adds a matched tail-exchange design and a width-constrained message-free gen
- Controls: Weak. The two "nulls" measure different things, and the stronger one partly undercuts the claim.
- **The proposal's "fair_Markov_copy" surrogate is not a message-free text model.** It only checks the size and power of the binomial test by re-assigning the orientation of the already-matched pairs (fair_rejection_rate 0.040; planted 0.940). That shows the test is calibrated, not that the effect is meaningful against a realistic generator.
- **The real message-free control is the counter-test's greedy-wrap writer, and it reproduces the effect.** That writer is a held-out-leaf Markov/copy generato
- Caveats: 1. **The fair 0.5 baseline is a strawman.** Lines with the same word count written in a fixed-width column should compensate anyway, and a message-free greedy-wrap writer exceeds the observed rate.
2. **The manuscript's line widths vary more than greedy wrap's (3.87 vs 1.95) and less than fixed count's (7.62).** A mixed or loose-wrap writer could probably match 0.75 exactly; this was not tested.
3. **The signal depends on the words adjacent to the cut** (the buffered version is not significant).
4. **Heavy exclusion of uncertain readings.** Only 280 of 1035 B/3/S P-loci survive: 499 have uncertain spaces (`,`), 142 brackets, 63 `?`, and 268 paragraph ends. If that filter correlates with line width, it could bias the result.
5. **Small sample:** 12 physical leaves; the n=15 word-identity ve
- Reply-ready summary: We tested whether two Voynich lines of equal word count on the same page compensate: when one line's opening part is wider, is its remainder narrower? In Currier B, hand 3, stars section, 57 of 76 informative matched pairs compensated (0.75, exact p≈7.4e-6 against a fair 0.5). A similar but weaker effect appears in B/2/B (0.66) and A/1/H (13 of 16). However, a message-free Markov/copy writer that simply fills lines to a fixed width produces an even higher rate (median 0.82). The effect also loses significance once the words next to the cut are removed, so it is best read as a layout constraint that any comparative-language or morphology test should control for, not as evidence of linguistic structure.
- Next step: Fit a message-free writer with a soft width limit, tuned on held-out leaves so its line-width spread matches the observed 3.87. Then test whether the observed compensation rate (0.75) and the buffered rate (0.597) fall outside its 90% intervals, stratified by Currier language, hand and section, and with the comma-uncertain lines run as a separate sensitivity.
- Full audit: rounds/R35/verify/response_claude-opus.md

## Round 36 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 06:36:40 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New. No item in PRIOR_WORK.md tests whether the length of one line predicts the width of the first word on the next line (line-break overflow). The nearest prior items are S146 (sign height vs free space), S161 (ink returns, stopped before measuring the Voynich) and the fabrication study (message-free process reproduces 12/13 B-page measures). This test is closest to extending the fabrication stud
- Controls: Adequate in design, inconclusive in outcome.
- **Scripts ran:** both exited with code 0, did not time out, and left the corpus unchanged (14.44 s and 1.08 s).
- **Controls computed:**
  - The proposal compares against whole-line permutation within folio and paragraph role, plus two held-out-leaf Markov writers ("carry" and "redraw") with calibration and power checks.
  - The counter-test conditions on the actual lines and adds four models: shuffle, Markov redraw, reset carry and Markov carry.
  - Both scripts compute T identically, so it reproduces exactly: split −0.0354 / −0.03536, join 0.010
- Caveats: 1. **The consistent pattern did not pass the formal decision rules.** In B/3/S the observed T sits below both carry bands in every primary variant. But two-way power is under 0.80 and the proposal's split-vs-join rule failed.
2. **The real data show no positive cross-line overflow effect at all.** T ranges from −0.035 to +0.011, and p_perm is between 0.37 and 0.79. The result is a miss by one specific greedy carry writer, not evidence for line-specific composition or revision. The "within-line compensation" mentioned in the prose was never computed.
3. **The inference is based on line-width proxies.** Width is approximated by glyph count plus one per word. The compact variant (ch/sh/c?h counted as one unit) moves T but does not change the direction of the result. Physical line widths were 
- Reply-ready summary: In Currier B, hand 3 stellar-section paragraphs (526 consecutive line pairs, 12 leaves), we found no sign that a shorter line is followed by a wider first word on the next line: T ranged from −0.035 to +0.011 with permutation p between 0.37 and 0.79. Across four segmentation and width variants, the observed value sat below the range expected from simple message-free "carry the overflowing word" writers and inside the shuffle baseline. However, the pre-registered power and robustness criteria were not met, so this is a lead about how lines were laid out, not a decision. It says nothing about meaning or language, and nothing here is a decipherment.
- Next step: Raise power in B/3/S while keeping the decision rule fixed. Use larger enumerable blocks (MAX_BLOCK 6–7) and at least 999 reference and validation draws. Add a third, non-greedy message-free writer (for example a copy-mutate generator with line-final truncation) so the carry models are not the only alternative. Then run the same pre-registered rule on B/2/B as an independent replication stratum before treating "carry rejected" as a constraint.
- Full audit: rounds/R36/verify/response_claude-opus.md

## Round 37 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 06:49:40 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior item S146 ("sign height vs free space above: positive on 20/21 pages"). It adds three things S146 did not have. First, the gallows class is tied to where the preceding paragraph's last line ends. Second, it uses message-free Markov controls that leave out the target leaf, an exact conditional version of that control, and a matched endpoint exchange. Third, it reports Currier/hand/sec
- Controls: Adequate in design, mixed in outcome.
- **Proposal script:** it computed a permutation null and two Markov references, M0 (Markov with no layout effect) and M4 (Markov tilted towards the endpoint by a factor of 4). Its own validation showed it could not reliably pick M0 when M0 was true (`Validation correct M0=0.201`), so its benchmark said "INCONCLUSIVE".
- **Counter-test:** it replaced the simulation with exact distributions and has enough power (`Exact correct M0/M4=0.9200/0.9449`; conditioned 0.8439/0.8281).
- **Matched exchange:** the stricter design-based control (swapping endpoints betw
- Caveats: 1. **Geometry is a proxy.** Positions come from transcription glyph counts (ch/sh/c?h counted as one glyph), not from measurements on the page images. Where a line "ends" is a character-count estimate, not ink position.
2. **The evidence is one stratum only.** All of it comes from B/3/S: 11 leaves, 102 usable lines, one hand and one section. It could be a habit of that scribe or quire rather than a property of the script, and Currier A cannot be tested here.
3. **The p-values are marginal and near the threshold.**
   - The conditional Markov p of 0.019 sits just under alpha.
   - It treats the fitted probabilities as fixed and does not adjust for the several analysis variants that were run.
   - The matched exchange, which is the least model-dependent control, misses alpha under the split,
- Reply-ready summary: We looked at Currier B, hand 3, stars-section pages (B/3/S): 102 paragraph-opening lines on 11 leaves. In these lines, p/f gallows tend to sit to the right of where the previous paragraph's last line ended, more than k/t gallows do (T=0.122, permutation p=0.005). This beats a leaf-out Markov baseline both unconditioned (p=0.003) and with page-level rightward preferences built in (p=0.019, exact test with adequate power). A matched swap of endpoints between lines on the same page does not reach significance (p=0.086). The effect also weakens when uncertain spaces are read differently, and no other hand/section stratum is large enough to test. We treat this as a possible link between layout and gallows choice, an extension of your S146, and not evidence about meaning. All positions are estimated from the transcription.
- Next step: Measure real x-coordinates of the preceding line's end and of each gallows from the folio images for the 11 B/3/S leaves. Then rerun the matched endpoint exchange on that image-based geometry, with a pre-registered one-sided alpha. In parallel, apply the same test to a copy-mutate message-free generator laid out with the same line widths, to check whether a writer with no layout awareness can produce T ≈ 0.12.
- Full audit: rounds/R37/verify/response_claude-opus.md

## Round 41 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 07:42:31 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New as a question. PRIOR_WORK has no exact conditional test of a q-prefix × ending-family (ain/aiin vs edy/eedy) × length interaction under a copy-switch null. It is closest to P5–6 (unit inventories), P18–19 (position-specific signals reproduced by Markov and Timm–Schinner texts) and the fabrication study (message-free process reproduces 12/13 B-page measures). It adds a combinatorial copy-mutate
- Controls: Adequate in design, weak in power.
- **Design:** both nulls are exact, so there is no Monte Carlo error.
  - The proposal had a margin-conditional (Markov/length) null and a pooled-switch copying null.
  - The counter-test added nested FAMILY, REDRAW and POSITION copying nulls.
- **Strata:** Currier, Davis hand and section are never pooled.
- **Uncertain readings:** loci containing brackets, `?` or `<->` are excluded whole, and the counts are reported.
- **Reproducibility:** the counter-test's ORIGINAL model reproduces the proposal's COPY-CONDITIONAL p exactly (0.242743 vs 0.24274), so the two
- Caveats: 1. **No supported effect.** No model in either stratum reaches the predicted direction. A large effect (θ=4) is not excluded in the primary stratum (p_ALT_lower=0.0267 > 0.025). The test is inconclusive; it is not a refutation, because the power to reject θ=4 was also below 0.80.
2. **The data cannot answer it.** The stronger the nuisance control, the less conditional information is left: support falls from 22 to 6 in the primary and from 14 to 4 in the replication. Pooling more pages within a stratum might not fix this.
3. **Confounded strata.** PRIMARY (hand 3, stars section) and REPLICATION (hand 2, biological section) differ in both hand and section, so a "replication" cannot separate hand effects from section effects.
4. **Currier A is untested.** It cannot be tested here: A/1/H yield
- Reply-ready summary: We tested whether q-prefixed words in two Currier B strata (hand 3 stars, hand 2 biological) prefer the longer forms -aiin/-eedy over -ain/-edy more often than message-free nulls predict. We used exact conditional tests that hold the page, the k/t gallows and the margins fixed. The test used 782 and 636 words, and loci with uncertain readings were excluded. The estimated odds ratios were 1.5 (95% CI 0.57–4.05, p=0.24) and 2.58 (CI 0.55–12.8, p=0.14). The direction stayed unresolved under every null, including family-specific copy-switch and line-position nulls, and no test reached adequate power. This leaves the pattern open: it neither supports nor rules out a q × ending-length interaction. Currier A had too few usable words to test.
- Next step: Before any further run, do a pre-registered power calculation: count how many informative (page, gallows) blocks the POSITION null needs to reach 0.80 power at θ=4. If Currier B cannot supply them, drop the test. If it can, use more data within each stratum: include tokens bounded by commas and at line edges, with a sensitivity check, and pool all hand-2 B sections and all hand-3 B sections separately (hand × section reported, never merged across hands). Then rerun the FAMILY, REDRAW and POSITIO
- Full audit: rounds/R41/verify/response_claude-opus.md

## Round 42 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 07:58:28 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK P9 ("predict next initial from previous final") and S127 (word order). It asks a new question: does the final-letter → initial-letter link between words carry across a short (≤2-glyph) intervening word? The test uses conditional exact permutations that keep whole-word bigrams fixed, with a copy-mutate control and a short-vs-long comparison. The family is not a duplicate, bu
- Controls: Adequate in design, weak in power.
- **What the controls do:** the whole-word Markov control keeps every adjacent word pair fixed. The copy controls are (C) the five copy features from the proposal and (D) fixed total edit distance per page. Training always leaves out the target physical leaf. The script also runs a position-sensitivity check and a long-word comparison, and computes discrimination power both ways.
- **Stratification:** strata are separated by L/H/I and never pooled. Loci with `[`, `?` or `<->` are dropped entirely, and comma chunks are treated as breaks.
- **Power:** condition
- Caveats: 1. **Primary stratum (B/3/S):** the only nominal signals miss alpha=0.025.
   - Under the plain Markov null the short-word excess has p+=0.048.
   - The short-vs-long difference has p+=0.030.
   - Both disappear once the copy controls are added (SC p+=0.42, SCD p+=0.78).
   - So there is no surviving evidence of short-word transmission.
2. **Long words:** they show a strong negative excess under the edit-distance control (LD p-=0.0054). FULL is decisively rejected there (pF=5e-21), but that becomes non-significant under CD (p-=0.29). The "short-specific" difference is driven partly by this long-word deficit, not by a short-word surplus.
3. **B/2/T:** the rejection of FULL comes from only two folios (85, 86) and does not survive the edit-distance control (SCD pF=0.081).
4. **Too little vari
- Reply-ready summary: We tested whether the final-letter → initial-letter link between Voynich words carries across a short (≤2-glyph) intervening word. This extends your P9 next-initial study. The tests were exact conditional permutations that keep word bigrams fixed and leave out the target leaf, with copy/edit-distance controls, and each Currier/hand/section stratum was run separately. In B/3/S (Currier B, hand 3, the stars section) a nominal effect under the plain Markov null (p=0.048) and a short-vs-long difference (p=0.030) both vanished once copy-mutate controls were added (p=0.42–0.78). Discrimination power under the strictest control was only about 0.08, so the result is inconclusive, not a finding. A negative association in B/2/T rests on two folios and also fails the edit-distance control.
- Next step: Fix the stdout truncation so the proposal's own primary block is captured. Then rerun with looser matching to regain power, for example by grouping intervening short words into classes (by final glyph or by frequency rank) instead of exact word identity, or by raising MAX_BLOCK with Monte Carlo sampling of at most 200 permutations. Report power before any p-values. Benchmark the same statistic on a page-wise copy-mutate generator in the style of Timm–Schinner, so the size of the observed effect 
- Full audit: rounds/R42/verify/response_claude-opus.md

## Round 43 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 08:11:41 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK P9 ("predict next initial from previous final": predictive gain, no meaning) and P18–19 (Markov and message-free texts reproduce final-position signals). What is new is the design, not the phenomenon:
- matched-anchor spans whose interior is reversed;
- a boundary model trained with the target leaf held out;
- reversal symmetry required in span selection;
- a leaf-level ran
- Controls: weak.
- **What is adequate:** both scripts ran (exit 0, not timed out, corpus unchanged). Currier A/B, Davis hands and sections are kept as separate L/H/I strata and never pooled. Loci with uncertain readings (`[ ] ? <->`) are excluded and counted.
- **No generated control text:** no shuffled-word, Timm–Schinner or copy-mutate generator was actually run. The only message-free comparator is the analytic FULL boundary Markov model, and the data fit it (B/3/S pFULL-=0.659; expected weighted wins under FULL 0.913 vs observed 0.924). So the result cannot separate a meaningful text from a message-fr
- Caveats: - In plain terms, the effect is that the written order scores better than the reversed order under a held-out model of which word-final glyph tends to precede which word-initial glyph. That is a statistic of how the writing is put together. It says nothing about meaning, and it matches what a message-free boundary Markov process would produce.
- "Leaf" is the folio number, so recto and verso are pooled.
- The REV rejection holds under the dependence BOUND in B/3/S, B/2/B and A/1/H, but with low power (0.211, 0.161 and 0.104).
- The HALF/FULL distinction is not robust.
- Only B/3/S and B/2/B have enough trials. A/1/H is underpowered, and the other strata are tiny and descriptive only.
- Selection keeps about 10% of usable loci (100 of 880 in B/3/S), which may favour particular line structur
- Reply-ready summary: We tested whether Voynich word order is directional at word boundaries. In each line we took a span starting and ending with words of the same first/last glyph pair, reversed its interior, and scored both orders with a boundary-glyph model trained without that folio. In Currier B, hand 3, stars section (B/3/S), the written order scored higher in 86/98 spans across 12 folios. The folio-level randomization gave p=0.000244, and B/2/B (hand 2, biological section) showed the same pattern at 72/83. Currier A (A/1/H) went the same way but the test was underpowered. However, the result matches what a message-free final-to-initial Markov model predicts (expected 0.913 vs observed 0.924 weighted wins), so it sharpens your P9 boundary finding with a reversal control. It says nothing about meaning or decipherment.
- Next step: Run the same span selection and held-out scoring on generated texts matched per stratum: a Timm–Schinner-style self-citation generator, a copy-mutate surrogate, and a within-line word-shuffle surrogate (≤200 replicates). Add one or two natural-language corpora transliterated to similar boundary inventories. Pre-register the rule: abandon the "beyond message-free" reading if the generators reach weighted wins of about 0.92 under the same selection.
- Full audit: rounds/R43/verify/response_claude-opus.md

## Round 45 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 08:39:00 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK phases 18–19, which tested a position-specific (initial/final) signal and found that Markov and Timm–Schinner message-free texts also reproduce the final-position signal. What is new here:
- Groups are matched exactly on page and word base (the same base before the a+r/l/m ending, on the same page).
- The null reverses ending order within each physical leaf, so the exact p-
- Controls: Weak to adequate.
- Adequate: there is an exact within-group shuffle, a latent copy-chain surrogate, a leaf-orientation reversal, paired generated positive and neutral controls, a penultimate placebo, edge and layout sensitivity checks, and Bonferroni correction for the two replication strata. Each Currier language / Davis hand / section (L/H/I) combination is analysed separately, and uncertain readings are excluded and counted in an audit.
- Weak:
  - No message-free generator that is aware of line position was run. A copy-chain inside each spelling family cannot reproduce a line-end effect, 
- Caveats: - The selective r→m mechanism cannot be judged: calibrated power is 0.067 (generated) and at most 0.30 (analytic), against a goal of 0.8. Absence of `r` depletion therefore means nothing.
- The `m` enrichment reaches leaf-level significance in only one stratum (Currier B, hand 3, section S). It is weaker in B/2/B and absent in A/1/H. The samples are tiny: 44, 28 and 14 line-final slots.
- The placebo reports only the joint p-value, not M+ on its own. The edge comparison is the better evidence that the effect is specific to the line end.
- The copy probability (0.5) and conversion rate (0.5) were set before the run, not fitted to the data.
- The captured counter stdout starts with "COUNTER-TEST:" while the script prints "R45 COUNTER-TEST:". This looks like a cosmetic capture difference, but
- Reply-ready summary: We tested Currier B paragraph lines with uncertain readings and uncertain spaces removed. Within the same page and the same word base, line-final words of the form …a+r/l/m end in `m` more often than expected: 21 of 44 final slots against about 9.4 expected in hand 3 / section S (leaf-reversal exact p = 0.0039; copy-chain surrogate p ≈ 5e-8). The effect holds directly against the penultimate position (13/20, leaf p ≈ 0.002), is weaker in hand 2 / section B, and is absent in Currier A hand 1. Whether `m` selectively replaces `r` could not be decided, because calibrated power was only 0.07–0.30. This is a layout or positional constraint on spelling variants, not evidence of meaning.
- Next step: Run the same exact-base, edge (final-vs-penultimate) M_upper test on texts from message-free generators that know about line position (for example a line-aware Timm–Schinner-style self-citation generator, and a Markov model conditioned on line position), using the same filtering. Pool hands 2 and 3 of Currier B with a pre-registered leaf-level test to raise the number of active leaves above 8.
- Full audit: rounds/R45/verify/response_claude-opus.md

## Round 46 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 08:53:54 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK P18–19 (the final-position signal that Markov and Timm–Schinner message-free texts also reproduce), the fabrication study, and the open lead "organisation by quire, hand and section". The new part is a comparison of how much section information word heads carry versus word tails, with the scribe held fixed. It uses a spelling-permutation null that keeps word length, and the
- Controls: weak. The scripts did compute several controls: spelling permutation within length class (TP), page-label permutation (PL), planted positive controls, a strict filter on uncertain lines, k=1 and k=3 sensitivity, a copy-mutate surrogate, and in the counter-test a leaf holdout, layout matching, fixed outer-glyph TP and a Markov-copy reference. Currier A/B, hands and sections were kept separate. Uncertain readings ([..], ?, *, comma, and <-> in the counter-test) were either excluded or tested in strict mode. The decisive controls, however, do not support the claim:
- **Message-free surrogate:** t
- Caveats: - **SEC_A1 does not hold up.** Its head advantage reverses once lines are layout-matched and whole leaves are held out (D2 is −0.0526). The original page-level result probably reflected leaf, layout or position effects.
- **SEC_B2 is the only survivor, and it is fragile:**
  - It is a single contrast (B, hand 2, herbal vs biological).
  - Section is confounded with quire.
  - Its length-TP rank is only marginal (0.0597).
  - It disappears at k=3.
  - It probably reflects the long-known section-dependent distribution of the qo-/ch-/sh- word beginnings in the biological pages, not a new layer.
- **SEC_B3 is underpowered:** only 6 herbal pages and 387 tokens, and the planted control failed.
- **Small samples in the counter-test:** N is 234 to 468 tokens per contrast. The within-quire A1 test 
- Reply-ready summary: We asked whether, with the scribe held fixed, the first two glyphs of a word say more about its manuscript section than the last two. At page level the answer looked like yes in Currier A hand 1 and Currier B hand 2 (spelling-permutation p≈0.02 and 0.005). But a message-free copy-mutate generator produced comparable asymmetries (it matched or beat the observed value in 12–40% of runs). A stricter test, holding out whole leaves and matching for line layout, kept the effect only for B-hand-2 herbal vs biological pages, where section cannot be separated from quire. We therefore record a narrow positional constraint, not evidence of a language-like inflection layer, and make no claim about meaning or decipherment.
- Next step: Rerun the leaf-held-out SEC_B2 test with two changes. First, use only edges outside the qo-/ch-/sh- families, or condition on them, to see whether anything remains beyond the known prefix distribution. Second, add the same pipeline on a meaningful reference corpus (a Latin or Italian herbal versus a balneological or medical text, encoded at similar glyph granularity) and on a recalibrated message-free generator whose information levels match the observed ones. That would show whether the head-ov
- Full audit: rounds/R46/verify/response_claude-opus.md

## Round 47 - VERIFIED_FINDING (proposer GPT-6.3 Astra (codex), 2026-12-18 09:07:40 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior item P9 ("Predict next initial from previous final"), which found a predictive gain but, as far as PRIOR_WORK.md records, never split that gain by join type. The new parts are the line-break and drawing-gap (`<->`) contrasts, the exact within-page permutation baseline, training that holds out the whole physical leaf, and Markov surrogates calibrated to behave either continuously
- Controls: adequate for the Currier A and B results; weak at the hand × section level.
- **Calibration:** the continuous Markov surrogate gives β_BREAK = 1.16 [0.94, 1.45] for A and 0.89 [0.80, 0.99] for B. The line-reset surrogate gives 0.15 [−0.04, 0.34] for A and −0.01 [−0.09, 0.07] for B. The two generators separate cleanly.
- **Null:** the word-shuffled surrogate gives T close to 0 for MID (2.3 and 0.3 mnats/join).
- **Other checks:** the test leaf is held out of training, the bootstrap resamples leaves, uncertain readings are excluded per join, and two sensitivity runs agree (STRICT: whole-line exc
- Caveats: 1. **Stratum labels are an artefact.** The bootstrap uses 300 replicates, so the smallest P it can return is 0.0033. The corrected threshold is 0.025/9 = 0.00278. No stratum could ever be labelled RESET-LIKE, so labels such as "edge effect, not break-specific" do not mean what they say. The same floor sets MID `p=0.089` (100 permutations × K=9). Read by direction only:
   - β_BREAK's upper CI is below 0.5 in A/1/H, A/1/P, B/2/B, B/2/T, B/3/S and B/5/H.
   - B/2/H is only partly attenuated: 0.23 [0.06, 0.54].
   - A/3/S returns T=0.0 exactly, which looks degenerate, possibly because too few leaves remain once the test leaf is held out.
2. **The surrogates don't model line-position effects.** Neither Markov surrogate reproduces the special glyphs at line ends and line starts. Within-page per
- Reply-ready summary: We measured whether the last letter of one word predicts the first letter of the next (final→initial association) in the ZL transcription, training only on joins inside lines and holding out each test leaf. Inside lines the association is strong (Currier A: 129.5 mnats/join, z = 24; B: 284.1, z = 60) and stays at full strength next to line edges. Across line breaks it drops to about 2% of the in-line value in both A and B (β = 0.02). That matches a message-free Markov generator that resets at every line, and is far from one that runs continuously (β ≈ 0.9–1.2). This is a statistical constraint on how lines were produced, extending study P9. It says nothing about meaning and is no step toward decipherment.
- Next step: Rerun with ≥1000 bootstrap replicates and permutations so the corrected stratum tests can actually reach significance. Add a third message-free surrogate that copies the observed line-final and line-initial glyph distributions, choosing the first and last word of each line from position-specific pools. Use several seeds. Test GAP vs BREAK again, split by section (H vs B/S).
- Full audit: rounds/R47/verify/response_claude-opus.md

## Round 54 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 10:49:00 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New. No item in PRIOR_WORK.md tests whether similar words line up vertically across adjacent lines. The closest prior items look at a different property:
- the line-grid study (2–12 columns; written order wins);
- S127 (word order) and S146 (sign height vs free space);
- the fabrication study and P18–19 (message-free Timm–Schinner texts reproduce many measures).

This round adds layout-aware posit
- Controls: Adequate in design, mixed in result.
- **What was run:** within-line interior shuffles (R=200), a width-preserving shuffle (WIDTH), planted 3% and 6% vertical copying, stream and vertical copy-mutate generators, conditional SLOT/STREAM/VERTICAL orderings, a page bootstrap, and a stricter matched contrast.
- **Stratification:** Currier A/B kept separate, plus L×H, L×I and L×H×I strata with Bonferroni correction. Uncertain tokens are excluded from the word pairs, and lines with `<->` drawing gaps are excluded.
- **Weak spots:**
  - The proposal's stream generator is not neutral for Currier A (ex
- Caveats: 1. **The B effect barely survives the width null and is concentrated in one stratum.** Against the width-preserving null it gives p=0.0249, right at the 0.025 threshold. With Hand 3 / stars pages (B/H3/S) removed it disappears (p=0.2488). That matches the "remain inconclusive" branch of the challenger's own decision rule.
2. **A slot-parallel process explains it as well as layout does.** A slot-matching ordering that never looks at horizontal position reproduces D for B (mean +0.183 ≥ +0.151). It overshoots same-slot similarity, though, so slot parallelism is not established either. The XO (+0.226) vs IO (+0.128) contrast leans towards physical alignment, but that comparison was not tested formally.
3. **The stricter matched contrast is not positive for B** (−0.72 pp, p=0.10), and its supp
- Reply-ready summary: We tested whether similar words (Levenshtein ≤1) sit at the same horizontal position in adjacent paragraph lines more often than in lines 3+ apart on the same page, using ZL3b-n with Currier A and B kept separate. Currier B showed a small excess (log-DiD +0.151, shuffle p=0.010, page-bootstrap 95% CI +0.046 to +0.260) and Currier A showed none (−0.121, p=0.79). A width-preserving null cut B to borderline (p=0.025), the excess vanished once Hand 3 stars pages were removed (p=0.25), and a slot-parallel process that ignores horizontal position reproduced its size. So this is at most a weak, hand/section-specific layout lead that a no-meaning copying process could also explain. It is not evidence about meaning or a decipherment.
- Next step: Run a pre-registered replication on B/H3/S only. Measure x from real glyph widths (or bounding boxes from page images) instead of EVA glyph counts. Use a slot generator calibrated so its same-slot similarity matches the observed 0.0516. Hold out half of the f103–f116 pages. Then check whether XO > IO holds against the calibrated slot null and the width-preserving null.
- Full audit: rounds/R54/verify/response_claude-opus.md

## Round 57 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 11:32:11 CT)

- Gate: exit=0 ran_ok=True
- Novelty: new. PRIOR_WORK.md has no item on whether a tail prefers k or t under plain gallows (k/t) and keeps that preference under bench gallows (ckh/cth). The closest prior items are P41 (EVA f/p in the same place on f57v, already published by Stolfi) and the Fabrication study (message-free reproduction of Voynich statistics). Neither tests this. The counter-test partly addresses the repo's open lead on c
- Controls: weak.
- **Proposal:** it has a conditional Markov null, local and cross-leaf copy nulls, and a power benchmark. But its parser left only 3 informative pairs, so its own stdout reports `joint_test_power=0.0000`. Its test could not have given a positive or a negative result.
- **Counter-test:** this is the substantive analysis. It has a within-group permutation null, 20 order-2 and 20 order-3 Markov surrogates per order, positive and negative relabelling controls, and stratification by Currier language, Davis hand and section.
- **Calibration failed:** the strong positive control was detected 0/
- Caveats: 1. **Neither pre-registered decision is positive.** The Currier A effect (p=0.034) does not meet the counter-test's own alpha of 0.025. The proposal's run was uninformative.
2. **"A hand 1" is not independent evidence.** It is the same data as Currier A overall (same 39 units, same r=0.4023). Its p=0.01993 comes from 300 permutations, against 0.03397 from 1,000 for the main test. That gap is Monte Carlo noise. It shows p-values near the threshold are unstable.
3. **The positive control is miscalibrated.** The real Currier A correlation (0.40) is higher than the mean correlation of the "strong" positive control (0.137). The relabelling scheme does not represent a realistic strong transfer, so the "power" figure is not a meaningful benchmark.
4. **The effect is fragile.** It reverses sign un
- Reply-ready summary: We tested whether a word ending (tail) that prefers EVA k over t after plain gallows keeps that preference when the gallows sits inside the bench (ckh/cth), training on even leaves and testing on odd leaves within each Currier language, hand and section. In Currier A the correlation was r=0.40 across 39 tail types (permutation p=0.034, not significant at our pre-registered 0.025), and none of 20 order-3 Markov surrogates reached it. Currier B showed nothing beyond Markov (r=0.22, p=0.18). The positive control was almost never detected, and the A effect reverses when whole lines with uncertain readings are excluded, so we record both outcomes as inconclusive. This is a weak lead about how the script is written, not evidence of meaning.
- Next step: Rerun the within-tail-initial test in Currier A with three changes, keeping word-wise and whole-locus uncertainty exclusion side by side:
- a recalibrated positive control that injects a transfer of known size, matched to the observed r of about 0.4;
- at least 200 surrogates each from Markov-3 and from a copy-mutate generator that copies from earlier lines, trained per Davis hand and section;
- leaf-block permutation, so repeated tails across leaves are handled.

Pre-register that the lead is d
- Full audit: rounds/R57/verify/response_claude-opus.md

## Round 58 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 11:46:01 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK's message-free generator comparisons (P18–19 and the fabrication study) to one new feature: whether gallows are reused inside a word, tested with an exact conditional likelihood ratio. The test is new to this project. The underlying fact is not: Voynich words rarely contain more than one gallows, and published word-grammar work (e.g. Stolfi) already describes this (I have n
- Controls: Adequate in design, weak in power.
- **What was done well:**
  - Currier A/B × Davis hand × section strata were kept separate throughout.
  - Loci with uncertain readings were excluded, and the flags are reported.
  - Both generators were simulated to check whether the test can tell them apart.
  - The proposal results were reproduced exactly by independent code (`PROPOSAL_REPRODUCTION True` for A and B).
  - Robustness checks were run with longer context, folio-local counts, each spelling counted once, and singleton words.
- **Weaknesses:**
  - Power is too low wherever it matters. For A, the
- Caveats: 1. **The precommitted rule gives INCONCLUSIVE.** A does not reach the cutoff, and the robustness condition fails: long_M3 for A is exactly 0, with 0 informative states.
2. **The B preference is local.** Of B's +22.20 log-likelihood ratio, +20.62 is explained by a gallows somewhere in the previous three characters. Only +1.58 needs any longer memory. Once three characters of context are kept (long_M3, remote, exact3), the evidence goes away. "Gallows-reuse avoidance" in B therefore looks like ordinary local spelling constraints rather than a separate word-level rule.
3. **There is a gap with the simple generator but not with the local one.** Observed B excess is 22, against a uniform-generator mean of 44.8 (sd 3.7). Under the remote model, the uniform mean is 24.3 (sd 1.26, lower tail 0.085
- Reply-ready summary: We tested whether Voynich words avoid reusing gallows (k/t/p/f) more than a message-free generator would. The generator keeps each stratum's word lengths and letter transitions, and we stratified by Currier A/B, Davis hand and section. In clean Currier B paragraph text, a reuse-penalty model beat the uniform model (log-likelihood ratio +22.2). In Currier A the result was inconclusive (+1.3). Once the generator also remembers whether a gallows appeared in the previous three characters, the B effect almost disappears (+1.6 beyond that local window; remote test +1.7, inconclusive, with low power). So the one-gallows tendency is mostly reproduced by local letter-transition structure. It is a constraint on how the script is written, not evidence about meaning, and nothing is deciphered.
- Next step: Run a power-calibrated test on longer-range memory only. Keep the 3-character gallows state fixed, pool strata within each Currier language using a hand×section fixed effect, and include the excluded uncertain loci as a separate sensitivity sample. Before running it, set a minimum detectable penalty for which simulated correct-decision power is at least 0.8. If power cannot reach 0.8 with this corpus, record the long-range question as untestable with current data rather than continuing.
- Full audit: rounds/R58/verify/response_claude-opus.md

## Round 62 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 12:32:16 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This is partly new. PRIOR_WORK has no test of p/f gallows on paragraph-opening lines matched against continuation lines. The closest prior item is S146 (sign height vs free space above, positive on 20/21 pages), and this extends it to which gallows are chosen at paragraph openings. The new question was whether the *opposite* gallows type follows the opener. The executed controls do not show that. 
- Controls: weak.
- **What was done well.** Hand, section and folio-side strata are separated, loci with uncertain readings are excluded, a placebo (lines 2 vs 3) was run, and the counter-test computed exact within-side opener permutation nulls. Currier A and B are tested separately.
- **No message-free generator was run.** The round's rules require a Markov or copy-mutate surrogate, and neither script has one. All nulls are relabelings of the observed data.
- **The independent-opener baseline already explains the primary "SUPPORT".** The observed effect equals or nearly equals the expected effect.
- **Mo
- Caveats: 1. **"SUPPORT" really reflects line position.** `next` is 0 in every primary stratum, so the "opposite gallows" outcome mostly says p/f appear on first lines at all. The within-side opener permutation reproduces it (B: 33 observed vs 31.3 expected, conditional p = 0.625).
2. **Very little power.** Only 4 B leaves can vary in the conditional null, and A is effectively fixed. Inconclusive here does not mean independence has been shown.
3. **The B adversarial bound depends on loose matching.** It passes before conditioning (p_plus 0.0096). Under the counter-test's quire clustering, position matching and triple matching it does not pass the 0.0125 threshold, and exact-frame matching leaves almost no data.
4. **Few clean paragraphs.** Excluding loci with comma spaces cuts the data sharply (A no
- Reply-ready summary: On clean paragraph text from ZL3b-n, we tested whether the gallows p/f that opens a paragraph predicts the *other* p/f type in later matched words. Paragraph-opening lines carry this in 7/0 (A) and 33/0 (B) matched comparisons against the following line. But randomly reassigning opener identities within each folio side reproduces almost all of it (B: 33 observed vs 31.3 expected, conditional p = 0.625). So the signal is a first-line concentration of p/f, not an association with which gallows opens the paragraph. No message-free generator was run yet, and none of this implies meaning or decipherment.
- Next step: Run a copy-mutate or line-position-aware Markov generator that reproduces the marginal rate of p/f on first lines vs continuation lines, stratified by Currier, hand and section. Then test whether the observed "both p and f on the first line" vs "either on the next line" excess in B (and its quire-clustered version) exceeds what that generator produces. Print the BODY_BOUND lines first so they cannot be cut off.
- Full audit: rounds/R62/verify/response_claude-opus.md

## Round 65 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 13:10:50 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior item P9 ("Predict next initial from previous final", which found a predictive gain but no phonetics or meaning) and the "Line grids … written order wins" study. The new part is a held-out-leaf test of whether the word-to-word transition preference measured inside lines carries across written line breaks. It is checked against fresh "reset" and "carry" generators (neither encodes
- Controls: Adequate in Currier B, weak overall.
- **What is there:** Message-free generators are computed. In the proposal, the reset model re-draws each line's first word with no link to the previous line; the carry model links it through the previous line's final word. The counter-test adds conditional reset/carry orientation surrogates. There is a within-line positive control, the evaluated leaf is held out of training, leaves are deleted one at a time, and a strict-transcription rebuild is run as a sensitivity check. Strata are fully separated by $L/$H/$I. Lines containing `<->` are excluded, and lin
- Caveats: 1. **The finding is narrow.** The interior transition tilt (final letter class to next initial letter class) does not carry across line breaks in Currier B, mainly in B/2/B. It does not show that lines are independent records. Line-start and line-end effects in the writing, layout or a message-free process could all produce it.
2. **Strict rebuild:**
   - **B/3/S:** the effect disappears (LLR −0.270, pCarryLow 0.18, leaf-deletion range spans zero).
   - **B/2/B:** still rejects full carry (pCarryLow 0.005), but with only 21 line-break comparisons.
3. **Possible anti-alignment.** Proposal B shows written_wins 46/107, below half, and the observed LLR (−29.994) sits in the lower tail of the reset band. That hints the line breaks run against the interior tilt. This is untested; it could be pos
- Reply-ready summary: In Currier B paragraph text, we fitted a held-out-leaf model of which word-final letter class tends to precede which word-initial letter class inside lines. Across written line breaks that preference did not carry over: line-shuffle LLR was −29.994 over 133 comparisons. A message-free generator that carries the preference across breaks gave a 95% band of [6.251, 24.697], and the within-line positive control gave +102.137. The effect is concentrated in Hand 2 Biological pages (B/2/B). It mostly vanishes under a strict transcription filter in Hand 3 Stars pages (B/3/S), Currier A is inconclusive, and a matched within-line comparison was too small to decide anything. This is a narrow statistical constraint on line-to-line dependency, consistent with message-free reset processes, and says nothing about meaning.
- Next step: Test the line-break effect against a third generator. It would keep observed line-initial and line-final class distributions but carry no dependency across lines (a position-aware reset). Pool B/2/B line-break pairs across hand-2 sections to get enough matched within-line comparisons for the attenuation test, and print the EDGE_VERIFIED primary block first so truncation cannot hide it.
- Full audit: rounds/R65/verify/response_claude-opus.md

## Round 68 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 13:45:48 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends a prior item. PRIOR_WORK's open lead "Organisation by quire, hand and section without treating statistical clusters as established languages" asks this kind of question, and the logographic angle (a) asks whether sub-components cluster by section across Currier A and B within a hand. No prior phase tested whether Herbal-vs-other contrasts point the same way in Currier A and Currier B. The 
- Controls: Weak. Most controls were computed, but the decision-critical ones failed or were broken.
- **Computed:** label permutation within each (Currier language, hand) stratum, circular shifts, a copy-mutate surrogate, strict filtering of uncertain readings, and page and quire jackknives.
- **Proposal's planted (power) control is broken.**
  - At a 1% planting rate the statistic is NaN, because zero-count planted columns make the weight infinite (see the stderr divide-by-zero).
  - `pup(NaN, …)` then returns 1/201 = 0.0050, so "detected=True" is an artefact.
  - At 3% the planted signal was not detect
- Caveats: - **No positive cross-Currier alignment** was found in the primary contrast (hand 2, Herbal vs Biological).
- **Hand-3 signal is weak.** The Herbal-vs-Stars result is p≈0.03 on permutation only. It fails the circular-shift test, disappears under the strict filter, rests on just 6 Herbal pages, and is not pre-registered as primary.
- **The negative CORE alignment in hand 2 is post hoc.** It holds under jackknife, but it may reflect differences between quires or between Biological and other content, not anything about sections.
- **Hand-1 (Currier A) arm is largely confounded too.** Its "P" pages sit only in quires O and S, so it is also mostly quire-confounded.
- **Labels and grammar are untested assumptions.** Section labels ($I) come from the transcription, and the prefix/core/suffix pars
- Reply-ready summary: We tested whether Herbal-vs-other word and "core" frequency contrasts within one Davis hand point the same way in Currier A (hand 1) and Currier B (hands 2 and 3). We compared against page-label permutations, circular shifts and a message-free copy-mutate surrogate. The primary hand-2 contrast showed no alignment (PERP=+0.0006, p_perm=0.49), and a hand-3 hint (p≈0.03) did not survive strict removal of uncertain readings. More importantly, an audit found that in this transcription the B-hand section contrasts fall entirely along quire lines (hand-2 Herbal pages in quires D–G vs Biological pages in M; hand-3 Herbal in Q vs Stars in T). Planted-signal controls also showed almost no power. So this design cannot tell a section effect from a quire effect, and this round neither supports nor refutes shared section markers.
- Next step: Restrict the test to a contrast that can be identified within one quire: for example, Herbal vs Pharma within hand 1, quire O (the only mixed quire found). Alternatively, use a within-quire Herbal-vs-non-Herbal split where both kinds of page exist. Fix the planting bug first: guard against zero-weight columns and reject NaN statistics. Then demonstrate power of at least 80% at a fixed planted rate before reading any null result.
- Full audit: rounds/R68/verify/response_claude-opus.md

## Round 70 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 16:13:41 CT)

- Gate: exit=0 ran_ok=True
- Novelty: extends prior work. The proposal says it extends duet round R8 (bifolium vs other-bifolium similarity). R8 is not in PRIOR_WORK.md, so I could not check that claim. Measured against PRIOR_WORK.md, a within-bifolium test of sheet face (outer face vs inner face vs diagonals) is new. The nearest prior items are the page-order study (the 78v–81r join fits all 120 orders) and S159 (ring order reproduce
- Controls: adequate for the main question, weak for the secondary finding.
- **What is adequate:** every analysis is separated by Currier A/B and limited to bifolia that share one Davis hand and one section. The null permutes page labels within the leaf-preserving group, bifolium by bifolium. Three message-free copy-mutate generators measure the false-positive rate and the power. Uncertain readings get a strict-filter variant, and there are length-matched, all-loci and leave-one-quire-out variants.
- **What is weak:**
  - Power is below the pre-registered 80% (A 0.63, B 0.27).
  - The serial (SEQ) genera
- Caveats: - **Main hypothesis unresolved.** Both languages fail the pre-registered face rule, and power is too low to call the hypothesis refuted.
- **The Currier B effect follows page distance.** In bound order the outer-face pair (Xr,Yv) is the farthest apart and the inner-face pair the closest. So B's strongly negative S_outer and positive I-O fit a gradient of page distance in bound order, a thematic drift, or serial copying; they do not point to sheet-face structure. The SEQ generator does not reproduce I>O in B (rate 0.00), but its 150-token copy window means its copying stays mostly within a page, and its leaf effect is too large. It is therefore a poor match and does not rule out serial production.
- **The I-O result is fragile.** It weakens at character-trigram level (p=0.103) and is uncorr
- Reply-ready summary: Round 70 tested whether, within one bifolium, pages lying on the same face of the flat sheet share more vocabulary than diagonal pairs, using ZL3b-n paragraph text with Currier A/B, Davis hand and section held constant. The pre-registered result was inconclusive for both languages: Currier A S_face=+0.0030 (p=0.38) and Currier B S_face=−0.0113 (p=0.84), with power against a weak face-wise generator of only 0.63 and 0.27. One secondary pattern survived the robustness variants: in Currier B the inner face is more similar than the outer face (I−O=+0.0737, p=0.0068, n=15 bifolia; outer-face contrast negative in all 7 leave-one-quire-out runs). That pattern fits bound-order distance or thematic drift, and a counter-test of sheet nesting order was underpowered and not significant (p=0.39). This is a codicological pattern only and says nothing about meaning.
- Next step: Run a Currier B test that fits page-distance decay directly. Regress pairwise word-cosine on bound-order page distance, with quire, hand and section fixed effects, across all B pages, not just complete bifolia. Then ask whether the I−O asymmetry within a bifolium remains after removing the distance effect. Calibrate with a serial copy-mutate generator whose window spans pages and whose leaf effect is tuned to the observed ≈+0.02, and pre-register that test before running it.
- Full audit: rounds/R70/verify/response_claude-opus.md

## Round 71 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 16:24:49 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends the PRIOR_WORK "Page order" item (the 78v–81r join is compatible with all 120 orders; reading order still open). It adds a new question: does the vocabulary on facing pages show which way each leaf is turned? The test uses an exact recto/verso flip null and a calibrated serial-copy generator. I found no leaf-orientation or facing-opening vocabulary test among P1–P51 or the thematic st
- Controls: Adequate for the challenge script, weak for the proposal.
- **Challenge script:** it uses an exact per-leaf recto/verso randomisation null. Its message-free generator draws words at random from a pool for the same quire and Currier language, with serial copying set to 0, 0.10 and 0.25. It also runs equal-length subsampling, a version that drops words next to uncertain spaces, line-interior words only, and a binary presence check. Results are split by Currier A, B and A×B, by Davis hand, by section and by quire.
- **Proposal:** its filter threw out whole lines with any uncertain reading (2124 o
- Caveats: 1. **B is null.** Currier B shows no orientation signal in either script. With a 10% copy rate, the generator would detect the effect about 92% of the time, so B gives no support for any appreciable lag-1 serial copying under this design.
2. **The A signal is weak.** A (in practice Hand 1, Herbal) shows a small facing-page excess: p about 0.03, roughly 2 SD. It has not been corrected for the many strata tested. It also disappears under the strict whole-line filter, where n=8.
3. **The size of the A effect is bracketed.** It is above the no-copy null but well below the 10%-copy generator. Any message-free copying explanation would need a rate under about 10%, and the experiment did not test rates in that range.
4. **Some checks can't be confirmed.** Because the stdout is truncated, I cannot
- Reply-ready summary: We tested whether the vocabulary on facing pages (leaf i verso vs leaf i+1 recto) is more similar than on the non-facing pages of the same two leaves. The null randomly swapped recto and verso on each leaf, and results were split by Currier language, Davis hand, section and quire. Currier B showed nothing: observed meanD +0.013, inside the message-free null band, tail 0.173. Currier A, Hand 1 (mostly Herbal), showed a small excess: 18/31 pairs, p_up=0.032. That excess is below what a generator copying 10% of words from the previous page produces (median +0.067), and it does not survive a strict whole-line uncertainty filter (n=8). This is a weak, unreplicated lead about physical page sequence, not evidence about meaning.
- Next step: Re-run the Currier A / Hand 1 test with three changes:
- Replace the nominal quire-centre proxy with the R70 bifolium mapping (or a published collation).
- Add generator copy rates of 0.02, 0.04 and 0.06 to locate the A effect.
- Apply a Holm correction across all reported strata.

Capture the full stdout so the MAIN table and Controls 1–3 can be audited.
- Full audit: rounds/R71/verify/response_claude-opus.md

## Round 72 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 16:38:09 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New relative to PRIOR_WORK.md. No prior item tests whether a page break interrupts vocabulary more than a within-page paragraph break does. It extends two prior items: "Page order (78v–81r join)" and the open lead "Organisation by quire, hand and section". It also touches the "Fabrication study", because it asks whether a message-free process with no page memory can reproduce the effect.
- Controls: weak. Both scripts ran cleanly: the proposal exited 0 in 5.39 s and the counter-test exited 0 in 16.97 s, with no timeouts and the corpus unchanged. Currier A and B are kept apart. Results are broken down by hand and section, and by leaving out one quire at a time. Uncertain readings get both a strict-token variant and a variant that excludes uncertain lines. The weaknesses:
1. **The generators are poorly calibrated.** In the proposal, G1 picked c=0.60, the top of its grid. In the counter-test, B/2/B picked c=0.75, also the top, and still under-shot the observed W (0.1549 simulated vs 0.1869 o
- Caveats: - **Currier A is not established.** It only just clears the G1 threshold, fails k=1, k=3 and the skip-first-line variant, and does not survive the counter-test's page-inventory null. The skip-first-line failure suggests decorated page-opening lines, such as Herbal gallows lines, drive the A result.
- **The Currier B result depends on the window size.** It fails at k=1, and it drops below the strict threshold in the counter-test's clean subset (n=16, residual_phase_upper=0.080).
- **Most of Currier B comes from a few strata.** Within strata, B/2/H n=11 has page_p 0.005, B/2/B n=17 has 0.085, and B/3/S n=19 has 0.045. That is uneven, and every stratum is small.
- **Topic confound.** Page-specific topic, such as one plant per Herbal page, is only partly removed by the within-page role shuffle
- Reply-ready summary: In ZL3b-n paragraph text we compared word-cosine overlap across page breaks with overlap across paragraph breaks on the same pages. In Currier B, page breaks show a larger vocabulary discontinuity: paired D1 = +0.0563 (n=50, sign-flip p=0.0002). That exceeds both a continuous copy-mutate message-free null and a within-page role-shuffle null (both upper-tail p=0.005 at 199 replicates). The effect weakens at a one-line window and in the clean subset with no uncertain readings. The Currier A signal (+0.0299) is marginal and not robust. Neither language shows any recto→verso versus verso→recto difference. This is a statistical constraint on page-level text production, not evidence about meaning: a message-free generator that resets its memory at page breaks would likely produce the same pattern.
- Next step: Fit a message-free copy-mutate generator with a tunable page-reset probability r between 0 and 1, plus a wider copy-rate grid (up to about 0.9), calibrated separately for each Currier language and hand on W and P only. Then report the range of r compatible with the observed Currier B D1 at k=1, 2 and 3, with 200 or more replicates. If the compatible r is clearly above 0, the page is a production unit that a message-free process can also have. If r=0 stays compatible, the lead is dropped.
- Full audit: rounds/R72/verify/response_claude-opus.md

## Round 73 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 16:52:49 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior work but is not new in kind. It extends PRIOR_WORK's "Fabrication study" (message-free processes reproduce most measures), P9 (lag-1 boundary prediction) and P18–19 (Markov and Timm–Schinner generators reproduce positional signals). What it adds is a lag-2 spelling-similarity statistic tested against a pivot-conditional word-Markov null that keeps adjacent word pairs fixed, with
- Controls: Weak.
- **What is adequate:**
  - Both scripts ran (exit 0; 0.42 s and 8.86 s; corpus unchanged).
  - Currier A and B are randomized and reported separately.
  - Hand × section strata are reported.
  - Uncertain readings are excluded under STRICT, and LEN_SPLIT and LEN_MERGE test them for robustness.
  - Markov (M1) and copy-mutate (M2) surrogates were run.
- **Proposal's own run:** it had no usable power (A 24 windows, B 282; planted joint detection 0.010).
- **Counter-test weaknesses:**
  - Its calibration rests on only 6 surrogate replicates per generator. M1 false-positive U for A came out
- Caveats: 1. Both pre-registered decisions are INCONCLUSIVE. The curvature component (K), which is what would make this a specifically lag-2 effect, fails in A and is borderline in B (p=0.0498, not corrected).
2. The U excess under P1 may partly reflect pooling across folios. With page pools it survives in B but not in A at α=0.05.
3. A and B may differ in shape. In B, lag-2 similarity exceeds lag-1 against the within-line shuffle. In A, the excess is mainly at lag 1. This is a descriptive contrast, not a tested one.
4. The copy-mutate message-free generator reproduces the U and K signatures, strongly in B. So even a clean survival would only rule out first-order word Markov production, not message-free production.
5. The stratum results are descriptive. The large-N cells driving the signal are B 2/
- Reply-ready summary: We tested whether words two positions apart in Voynich lines share more EVA letter-pair spelling than a pivot-conditional word-Markov null predicts. The null keeps every adjacent word pair fixed and scores identical words as 0. With adequate pooling, near-miss lag-2 similarity is elevated in both Currier A (z≈+4.0) and Currier B (z≈+7.8). The B effect persists, weaker, within single pages (z≈+2.8); the A effect does not reach p≤0.05 there. The pre-registered test also required a lag-2-specific curvature, and that failed, so the formal result is inconclusive. A message-free copy-and-mutate generator reproduces the same signature, so this constrains production mechanisms only and says nothing about meaning; nothing is deciphered.
- Next step: Re-run the page-pool (P2) test in Currier B with two changes. First, score identical lag-2 words with their true similarity, or drop exact-repeat pairs from both the observed and null samples, to remove the identical=0 deflation. Second, raise the surrogate replicates to at least 50 each for M1 and for M2 at a sweep of q values. Then estimate the copy-mutate rate q that matches the observed B lag-2 excess and the lag-1 < lag-2 profile, separately for hands 2 and 3, and check whether one q fits b
- Full audit: rounds/R73/verify/response_claude-opus.md

## Round 74 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 17:11:52 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This is new as a question. It extends the PRIOR_WORK open lead "Organisation by quire, hand and section without treating statistical clusters as established languages", and the "Fabrication study" (message-free process vs measures). No prior item asks whether between-section word information adds up over prefix, core and suffix components inside one Currier language and one Davis hand. No PRIOR_WO
- Controls: weak.
- **What is in place:** a message-free copy-drift surrogate with exactly additive log-odds, a page-label permutation, planted whole-word effects for power, blocked page folds, Holm correction within each Currier language, separate runs with and without uncertain readings, and an optimiser convergence check. That is a solid design.
- **Problem 1: every p-value sits at the floor.** All three main p_null values equal 1/(60+1) = 0.016, and the robustness p-values equal 1/31 = 0.032. The size of the excess is therefore not resolved beyond "larger than every surrogate".
- **Problem 2: the surr
- Caveats: - **The effect is small.** Whole-word identity adds about 2–7 mbit/token, compared with 14–136 mbit/token carried by the additive components. "REFUTED additivity" is the script's label, not a demonstrated property of the writing system.
- **The result depends on a hand-chosen parse (D1).** The positional parse D2 does not replicate it for B/3.
- **B/3 rests on very little data.** The H side has 6 pages and 530 tokens.
- **Both Currier B effects may reflect quire or production batch rather than section.** The quire controls do not have the power to rule this out.
- **The excess could come from how words spread across pages,** which the surrogate gets wrong, rather than from any word-level unit.
- **Minor reporting bug.** The "additive share" ratio breaks when G_C<0 (e.g. -16918199438.64). T
- Reply-ready summary: Within single Currier-language × Davis-hand strata, we tested whether section information in Voynich words is fully explained by an additive prefix+core+suffix model. In three section contrasts (A/hand 1 H vs P; B/hand 2 B vs H; B/hand 3 H vs S), whole-word identity added a small held-out gain of +2.3 to +7.0 mbit/token. That gain exceeded all 60 additive copy-drift message-free surrogates, while 87–97% of the section information remained additive. The result held with uncertain readings included and with stronger regularisation (lambda=8). It did not hold for one contrast (B/hand 3 H vs S) under an alternative positional parse. Both Currier B contrasts coincide exactly with quire boundaries, and an independent matched-pair counter-test had too little power to confirm or refute. We treat this as a weak structural lead only. It implies nothing about meaning.
- Next step: Re-run the additivity test with three changes:
1. Use a surrogate that also matches cross-page type sharing, for example copying from any earlier page in the same section with distance-decayed weights, fitted to both repeat rates.
2. Raise R_NULL to at least 200 so p-values are not stuck at the floor.
3. Add a powered within-quire contrast. For example, Currier A hand 1 Herbal vs Pharma inside quire O alone, or across all quires where both sections occur. Report power@0.5 there before reading an
- Full audit: rounds/R74/verify/response_claude-opus.md

## Round 76 - PARTIAL_LEAD (proposer Claude Opus 5.5 High (agy reserve), 2026-12-18 17:40:30 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New question. PRIOR_WORK.md has no test of whether word classes alternate every other word, counted back from the end of the line. It is related to, but not a repeat of, P7–9 (spaces and boundary prediction), P18–19 (initial and final position signals, reproduced by Markov and Timm–Schinner generators) and S127 (word order). The result is a null with only partial power. It narrows what remains pos
- Controls: Adequate in the counter-test, weak in the proposal.
- **Proposal:** it has three left-to-right generators (fwd1, fwd2, and copy-mutate, which reproduces the observed lag-2 and vertical repeat rates), a line-break shuffle (relin), a leak control, Holm correction and A/B/hand/section strata. But its own planted-signal check shows the test is nearly blind: `pow_end_06=0.09` in both A and B, close to the 5% nominal rate. So its non-significant results carry almost no information, and its pre-registered REFUTED branch could not be reached.
- **Counter-test:** it uses a signed test on the most commo
- Caveats: - In B, a test with about 0.91–0.94 power against a 6% overwrite toward the most common class found no positive contrast. Informally, that argues against an effect that large. Formally, neither pre-registered rule reached a decision, so this is not a refutation.
- In A, all three tests (the proposal's, the counter's signed test, and its exclusion test) lack power. Nothing can be concluded.
- Individual strata disagree: B/3/H D=-0.1556 versus B/5/H D=+0.1027, both on about 50 lines. The proposal's B/5/H END p=0.02–0.10 and the A `-l beta z=+2.04` were picked out after seeing the data and are uncorrected across 10 strata × 8 classes. Neither is a finding.
- Uncertain readings: 1125 of 4035 lines have [..], ? or <->, and 1683 have uncertain spaces (','). Dropping those lines cuts B to 4 strat
- Reply-ready summary: We tested whether word-ending classes alternate every other word, counted back from the end of each line (ZL3b-n paragraph lines of ≥8 words, Currier A and B kept separate, stratified by Davis hand and section). The comparison was against left-to-right Markov, copy-mutate, lag-2 bridge and line-break-shuffle generators. Nothing exceeded those generators: pooled Currier B contrast D=-0.0026 (support p 0.56–0.65), even though a calibrated planted 6% effect was detected 91–94% of the time; Currier A was underpowered (19–21% detection). This is a negative constraint only, and the formal exclusion test was itself underpowered. Nothing is decoded.
- Next step: Replace the exclusion branch with a properly calibrated equivalence test. Use a two-sided interval for the size of the most-common-class effect, built from the lag-2 bridge, and check its coverage by planting effects at 0, 0.03 and 0.06. Then report, for Currier B alone, the largest end-anchored alternation still compatible with the data. Do not repeat this in Currier A unless longer A lines become available or the strata can be justifiably merged.
- Full audit: rounds/R76/verify/response_claude-opus.md

## Round 77 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 17:54:08 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends the duet's own round-76 lead on EVA -y line-parity, which is not in PRIOR_WORK.md. It is close to PRIOR_WORK P18–19, which found that a final-position signal is also produced by Markov and Timm–Schinner message-free texts. The new parts are:
- a parity-of-right-distance contrast, stratified by Currier/hand/section;
- an equivalence-margin design with planted-effect validation;
- the c
- Controls: weak. Each part did something, but none was decisive:
- **Proposal: no power.** It computed a Markov2 null and a LeafRotate+Left null (199 replicates each) and checked them with planted effects. The null bands were calibrated (minimum grid coverage 0.950 / 0.955). But the design had no power:
  - In STRICT, the "exclusion" (refute) branch never fired: minimum exclusion power at zero was 0.000.
  - A planted strong effect (±0.12) was detected only 0.196–0.256 of the time.
- **Proposal: the left-edge control misses the challenge's point.** Its left-edge contaminant is the same for even and odd l
- Caveats: 1. **No significant overall effect.** Neither script found an end-anchored effect that beats the message-free nulls. The STRICT 95% CI includes 0, and the counter-test's pooled R has p of about 0.1 against all three nulls.
2. **The signal comes almost entirely from B/2/B (hand 2, biological section).** B/2/B has descriptive theta +0.140 and R=+0.067. Even there the conservative p (max of three nulls) is 0.050, which does not meet the <0.05 rule. B/3/S has theta +0.017 and R=+0.008. Hand and section are fully confounded here, and the heterogeneity test never ran.
3. **Some sign of a left-anchored part.** In the pooled data, the even/odd asymmetry (D_evenL +0.061 vs D_oddL −0.005) gives L=−0.033. Against Markov2 alone that has pL 0.020, but the conservative max is 0.055. This pattern is what
- Reply-ready summary: Round 77 tested whether EVA words ending in -y occur more often at even distances from the line end in Currier B paragraph lines. The test was split by hand and section and compared against Markov-2, leaf-rotation and within-line permutation nulls. In the strict sample (551 lines), the pooled estimate was θ=+0.060 with a 95% CI of [−0.008, +0.131], so the result is inconclusive. Almost all of the weak signal comes from the hand-2 biological stratum (B/2/B). Neither the pooled data nor any single stratum beat all the message-free nulls at α=0.05. This is consistent with your P18–19 finding that end-position signals are reproduced by message-free generators. The design also lacked the power to rule the effect out, so it remains an open, B/2/B-specific question. It is not a finding.
- Next step: Fix the counter-test's `heterogeneity()` crash: `f(S_obs)` returns a 1-element array, and the scalar `pval(...)[0]` then fails on the null branch. Re-run it unchanged so these execute:
- the B/2/B vs B/3/S heterogeneity test;
- the LEFT_PARITY and EDGE_SPIKE planted controls;
- the trim2 run and its len≥10 control.

Also report the Markov2-only and the max-of-three-nulls p-values side by side for L. Within B/2/B, split the data by quire if quires within that stratum allow it, to start separating
- Full audit: rounds/R77/verify/response_claude-opus.md

## Round 81 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 18:51:06 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends our earlier line-final `m` rounds R27, R32 and R45 (all PARTIAL_LEAD), and does not conflict with the dead ends R29 and R64. The new design question is whether the line-end signal also appears on short paragraph-final lines, where the line stops before the right margin. The broader claim, that general line-final character preferences carry over, is not supported once terminal `m` is c
- Controls: weak. The scripts did run: both exit_code 0, about 0.6 s, corpus unchanged.
- **What they include:** uncertain readings (`[a:b]`, `?`, `<->`) are excluded; Currier language, Davis hand and section are kept separate; the model is trained on other leaves; there are leaf-level sign-flip tests, planted-effect calibration and a version with terminal-`m` status held fixed.
- **The "Markov" null is limited.** It only reorders words inside each window using fitted word-to-word boundary affinities. It is not a message-free text generator of the copy-mutate or Timm–Schinner kind.
- **The pre-registered 
- Caveats: - **The whole short-minus-pseudo gain comes from terminal-`m` status:** +0.170 bits, while the residual is −0.038. Without `m`, the short tails are no better than the matched pseudo-endpoints.
- **Full lines show no reliable endpoint preference beyond `m` either** (FULL residual 0.0098, pFULL 0.10). So a "general endpoint preference" that could carry over was never established.
- **Short tails end in `m` about a third as often as full lines** (7/77 versus 21/77). This fits an `m` effect that is weaker away from the physical right margin, but no test of that contrast was run.
- **"Width" is EVA character count, not measured space on the page.**
- **The result rests on 7 (strict) or 13 (comma-allowed) terminal-`m` cases in one hand/section stratum.** It is not replicated in Currier A or in B
- Reply-ready summary: In Currier B, Davis hand 3, stars/recipe section (B/3/S), we tested whether the characters that tend to end full lines also end short paragraph-final lines. We trained on other leaves and compared against matched windows from the start of full lines, reordered by a fitted word-boundary model. The pre-registered strict test was inconclusive (leaf-swap p=0.093). An executed decomposition showed that the whole signal comes from word-final EVA `m`: 7 of 77 short tails, 0 of 77 matched windows and 21 of 77 full-line endings end in `m`, and with `m` status fixed the residual is −0.04 bits. So the evidence supports only a weaker carry-over of the known line-final `m` effect to short paragraph endings. It does not support a general endpoint preference, and it is a statistical constraint, not a reading.
- Next step: Pre-register a single direct test on `m`. Within each Currier language, Davis hand and section, compare the terminal-`m` rate across four groups: full lines, short paragraph-final lines, words just before an internal `<->` interruption, and matched pseudo-endpoints. Use leaf-block permutation, word-form-matched families (the `-r`/`-l`/`-m` variants of the same word, as in R45), and a copy-mutate message-free surrogate. If image measurements are available, add how much margin space remains after 
- Full audit: rounds/R81/verify/response_claude-opus.md

## Round 83 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 19:15:09 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R25, R37 and R62 (partial leads that paragraph openings favour EVA p/f over k/t). The new control matches gallows by their order in the paragraph. Ordinary k/t/p/f each count as one step; gallows embedded in ckh/cth/cph/cfh are excluded. The test then asks whether p/f placement follows the physical line or just that gallows order. I compared against R25, R37, R51, R60 an
- Controls: weak. Three controls were run and reported: whole-path permutation, a Markov surrogate that keeps the gallows-class transitions at each rank, and a fixed-count permutation. Uncertain readings ([ ], ?, *, <->) are excluded, comma readings that would change the gallows sequence are rejected, and Currier language, Davis hand and section are kept apart throughout. The weaknesses:
(1) The proposer's own decision rule gave INSUFFICIENT_INFORMATIVE_LEAVES. The fixed-count control has only 4 leaves where a permutation can change the result, below the minimum of 6.
(2) Calibration shows low power: a pl
- Caveats: - The effect is significant only under the less restrictive nulls. Under the pre-registered leaf rule and under distance conditioning within each leaf it does not pass. The "common within stratum" p-values of about 0.04–0.05 rely on a single distance coefficient and would not survive any correction for running several tests.
- `second=0.0000` means p/f essentially never appear on the second line at the matched ranks. That fits the known first-line p/f excess from R25 and does not by itself show a line-break mechanism.
- The excess depends on a handful of leaves. The two scripts also filter slightly differently ("unsupported_markup" is split out separately), so their samples are not identical.
- B/2/B is similar, but it is descriptive and was not pre-registered.
- This is a pattern in how s
- Reply-ready summary: We matched ordinary gallows by their order in the paragraph. In Currier B, Davis hand 3, Stars section, p/f appear more often at a given rank when that rank falls on the paragraph's first line rather than its second. The rank-matched difference was +0.30, with p=0.005 against both a whole-path permutation and a rank-wise Markov surrogate. Hand 2's Biological section shows a similar contrast, though that stratum was descriptive only. However, the pre-registered decision was "insufficient informative leaves": the fixed-count control rests on only 4 leaves whose result can change. Once we condition on elapsed character distance within each leaf, significance disappears (p=0.25 and p=0.08). So we cannot yet say whether the physical line or simply distance from the paragraph start drives the p/f placement. This is a provisional pattern in how the writing is laid out, not a reading of the text.
- Next step: Pool B/3/S and B/2/B in one pre-registered test (a permutation stratified by hand and section) to get at least 6 leaves where the result can change. Within each paragraph, compare gallows at the same character distance from the paragraph start that sit just before versus just after the first line break, for example opening lines whose length falls between the 40th and 60th percentile. Run the same design on a copy-mutate surrogate as the message-free benchmark.
- Full audit: rounds/R83/verify/response_claude-opus.md

## Round 84 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 19:26:54 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New in its exact design: an exact conditional test of whether word-final `a+i-run+n` (ain/aiin/aiiin) is concentrated in the doublet more than `e-run+y` (ey/eey/eeey), matched on word length. It sits near our own rounds R29 (contraction of -ain/-aiin), R41 (initial `q` versus repeated-character length) and R61 (`e`/`ee` interacting with `d` before `y`). It is not a repeat of any of them, because n
- Controls: weak. The null is exact. It conditions on frame counts, repeat totals within each frame, and matched length histograms, and an algebra self-check passed. The script also had a same-leaf thinning copy control, a within-quire run, removal of the `da` frame and removal of q-initial words, and a separate counter-test with a spelling shuffle and a copy-stress generator. Uncertain loci, `<->` interruptions and comma chunks were excluded. Currier language, Davis hand and section were kept separate. Three things weaken the controls:
- The primary stratum (A/1/H) has almost no power (power_R4=0.054).
-
- Caveats: - The pre-registered hypothesis (an i-doublet concentration effect) is **not supported** under the proposer's own decision rules. The primary stratum is inconclusive and the replication is significant only in the full sample.
- The direction was not refuted (p_minus ≈ 0.99), and R=4 is not excluded in B/3/S. In practice the test could not settle the question.
- The full-sample excess in B/3/S (+11.4 on 690, about 1.7%) is explained by run-length variants clustering within leaves. Only 12 leaves contribute.
- The clustering itself (p=0.005, 199 permutations, one stratum) exceeds both the shuffle and the median of the aggressive same-leaf copy stress. That makes it the surviving lead, but it fits known leaf/page-level spelling drift (R72, R74) and transcription habits.
- A/1/H loses 407 of i
- Reply-ready summary: We tested whether Voynich `-aiin`-type endings sit in the doublet (`ii`) form more often than matched `-eey`-type endings, using an exact conditional null. Currier A, hand 1, Herbal showed no effect (p≈0.17, very low power). Currier B, hand 3, Stars showed a small full-sample excess (+11 doublets on 690, p≈0.02), but it did not survive a same-leaf copy control (adjusted p≈0.59). A follow-up test found that run-length variants cluster within individual leaves more than a shuffle predicts (4295 same-variant pairs against a shuffle median of 3877, p=0.005), and that clustering accounts for the full-sample signal. The result is a local spelling-habit constraint, not evidence about language or meaning.
- Next step: Fit a character-level order-2 Markov generator and a copy-mutate generator separately for each leaf within B/3/S and B/2/B. Check whether they reproduce the within-leaf i/e run-length clustering (4295 pairs against 3877 under the shuffle). Then test whether the clustering repeats across the 12 B/3/S leaves in held-out leaf pairs, rather than pooling them.
- Full audit: rounds/R84/verify/response_claude-opus.md

## Round 86 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 19:49:09 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends the user-supplied @BTTP1605 lead (post-`<->` Word 1 starts with a gallows 2/683) and our earlier `<->` rounds. I compared it against R4, R17, R19, R32 and R33, which tested line-final spellings before `<->` and final-to-initial dependence across `<->`, and against R25, R37, R51, R62, R82 and R83, which tested gallows choice at paragraph openings. None of those rounds asked where the f
- Controls: Adequate for location, weak for specificity.
- **Null model:** the text, word order and spelling stay fixed. Gaps are randomised exactly, with the number of gaps fixed per line. Two alternative matchings were also run: (side × previous final × line half), and same exact tail with prefix empty, `o` or `qo`.
- **Stratification:** results are conditioned within Currier language, Davis hand and section, and reported for A and B separately.
- **Uncertain readings:** lines containing `[ ]`, `?` or `*` are excluded (119 gaps lost). Paragraph openings and line endpoints are excluded.
- **Composite cod
- Caveats: 1. **What is new and what isn't.** The d0=0 count is the same phenomenon as the supplied 2/683 lead. What this round adds is the exact within-line conditioning and the offset profile.
2. **Concentration in one stratum.** The evidence comes mostly from A/1/H (Herbal): 52 of the 101 offset-1 gaps. Individually, B strata are weak or null: B/2/B pLo01=0.6, B/2/H pLo1=0.25, B/3/H pLo1=0.15. Only B/5/H reaches p≈0.015, and only on its smooth test. Sections other than Herbal and Biological have almost no gaps.
3. **The "C ≤ 0.5" criterion is model-bound.** The counter-proposer notes that an initial-position penalty is mathematically equivalent to enrichment at offset 1 (`oK…`) under the geometric baseline. "Strong discontinuity" is therefore a statement about that baseline, not about physical beh
- Reply-ready summary: We used an exact null that keeps the ZL3b-n text fixed and moves only the internal `<->` gaps (fixed gaps per line, conditioned within Currier language, Davis hand and section). Among 631 eligible gap-adjacent positions where the word starts with a gallows (k/t/p/f), none follows a gap; about 9 are expected (p≈1e-8). Words with the gallows one glyph in (e.g. `ok…`, `ot…`) are not depleted in the same way. The direction is the same in Currier A (p≈8e-4) and B (p≈2e-5) and survives treating `cKh`/`cTh` as single units, but the signal comes mostly from Herbal-A hand 1. We could not yet show that the effect is specific to gallows rather than general prefix selection: `qo-` words are also absent after gaps. Image checks are needed before attributing it to layout avoidance.
- Next step: Run a non-degenerate specificity test. Fit one model for the gap-adjacent word's first glyph, with classes {gallows, `qo`, `o`, `ch`/`sh`, `d`, `s`, other}, conditioned per line and restricted to the A/1/H and B/2 strata, so the gallows deficit can be compared directly with the `qo` and other prefix deficits. Pair it with an image check of about 30 f-Herbal `<->` sites, to see whether a gallows-initial word sits directly against the drawing edge or whether transcribers placed the boundary elsewh
- Full audit: rounds/R86/verify/response_claude-opus.md

## Round 87 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 20:00:06 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends our own R86 (post-`<->` gallows discontinuity) and the drawing-gap lead from Thiago and @BTTP1605. The new question is whether the word after `<->` takes on line-start traits through its non-gallows initials (ch, sh, d, s, o, y, a, l, r). Target words containing k, t, p, f or q anywhere are excluded. I compared it against the other `<->` rounds (R4, R17, R19, R32, R33, R86), the line-
- Controls: Weak. Both scripts ran cleanly (exit_code 0; 0.33 s and 0.5 s). Words are scored with each leaf held out of training, and that scorer does tell real line starts from interior words (held-out AUC 0.79 in A, 0.82 in B). The null is an exact conditional reshuffle of where the gaps fall. It keeps the line, the previous word's final letter, the L/H/I stratum and the early/short margins fixed, and the counter-test adds an exact-length match and an "o-" freeze. Currier A and B are kept apart, and the results are reported by hand and section. Lines with uncertain readings (122 gaps) and lines with oth
- Caveats: - The tests show no transfer. In the primary stratum (A/1/H) the measured excess is about 0 bits against a null SD of about 3.4. In B it is positive but not significant (p0_hi 0.18), and it disappears once word length is matched exactly (−0.75 bits).
- The tests cannot refute the transfer either. Even before the extra matching, the strict null has only 24–27% power against the half-strength benchmark. Once length is matched and "o-" words are frozen, only 5 movable gaps remain in A and 2 in B. Neither significance nor refutation is even reachable at that point.
- B is essentially B/2/B (Biological) plus a few gaps from B/2/H and B/5/H. Most strata (A/1/P, B/2/C, B/3/H) carry no variation.
- The "half-strength" benchmark is a chosen design parameter, not something estimated from data.
- The
- Reply-ready summary: We asked whether the word right after a mid-line drawing gap (`<->`) borrows the initial-letter profile of a line start when gallows and q words are excluded. To test it we shuffled gap positions exactly within each line, holding the line, the previous word's ending, Currier language, hand, section and word-position/length margins fixed. Our scorer reliably tells line starts from interior words (held-out AUC about 0.79 in A, 0.82 in B). Even so, the post-gap word shows no line-start excess: −0.19 bits, p≈0.55 in Currier A hand 1 Herbal, and +3.55 bits, p≈0.18 in Currier B, which vanishes once word length is matched. After exact length matching only 5 (A) and 2 (B) movable gaps remain, so the data can neither confirm nor rule out a weaker effect. This is an inconclusive structural test, not evidence about meaning.
- Next step: Pool every clean `<->` gap, including first- and second-position and non-paragraph-start lines that were excluded here. Then rerun the same NO_O analysis on message-free surrogate text, either an order-2 character Markov model or a copy-mutate text, generated per L/H/I stratum with the real gap positions. That would show whether any test this size can reach its significance and refutation thresholds before spending more rounds on this.
- Full audit: rounds/R87/verify/response_claude-opus.md

## Round 90 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 20:36:33 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This is new as a question, though thin as a result. Earlier duet rounds on `<->` gaps looked at spelling and dependence at the gap: R4, R17, R19, R32 and R33 (spelling and dependence across the gap) and R86–R89 (gallows and prefixes after the gap). The line-structure rounds R35, R36, R47 and R65 looked at word length and order across whole lines. None of them asked whether the text before the gap 
- Controls: weak. The design is good. It has a row permutation matched on folio side, word count and paragraph-open/close status; a surrogate that keeps repeated interior words at the same length; a word-length Markov surrogate; a same-paragraph sensitivity run; a version counting `ch`, `sh` and gallows clusters as single units; and a leaf bootstrap with leave-one-leaf-out. Uncertain readings, uncertain spaces and lines with more than one gap were excluded and counted. Currier language, Davis hand and section were kept separate. The weakness is size. Only A/1/H has enough data, with 10 leaves and 53 compa
- Caveats: - Both scripts ran cleanly (exit 0, 0.39 s and 0.31 s, corpus unchanged).
- The pre-set support rule failed: ACC is not ≥ 0.60 and the row and repeat-word p-values are not ≤ 0.05.
- The pre-set refutation rule also failed, because the upper bound of 0.782 is above 0.60. The test is underpowered, not negative.
- Leaf scores swing widely (f32 = 0.000, f6 = 0.000, f38 = 1.000, f7 = 1.000), so a few leaves drive the result.
- The two p-values that look significant don't hold up. The slot-shuffle p = 0.035 is one of several tests, uncorrected, inside a matching the script itself labelled degenerate. The B/2/B p = 0.030 comes from 3 leaves, one of many exploratory strata. Neither should be reported as a finding.
- In the counter-test, none of the donor blocks come from the same side or quire (`s
- Reply-ready summary: We tested whether lines interrupted by a drawing gap (`<->`) in Currier A, hand 1, herbal pages have neighbours whose text before the gap is closer in EVA length than other lines on the same page with the same word count. The match rate was 0.5995 across 10 leaves (53 comparisons), against null means of 0.494–0.536. That is not significant: p = 0.185 for the matched row shuffle, 0.270 for the repeated-word surrogate and 0.270 for the Markov surrogate. A comparison with fake gaps placed in ordinary prose was too sparse to decide. So the idea is neither supported nor ruled out by this data, and nothing here bears on meaning or decipherment.
- Next step: Measure the actual horizontal pixel position of each `<->` gap and of the drawing edge on high-resolution scans of the A/1/H gap leaves (f6–f8, f15, f28–f32, f38, f47, f87). Then rerun the same neighbour-matching test on those measured positions, which also gives it more power than counting EVA characters.
- Full audit: rounds/R90/verify/response_claude-opus.md

## Round 92 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 20:59:09 CT)

- Gate: exit=0 ran_ok=True
- Novelty: new. It weakly extends the open "joint segmentation of signs" lead in PRIOR_WORK.md. I compared it with every earlier round in the index and found no near repeat. The closest are R80 (word order of words starting with `sh` and `ch`; a different question), R61 (the `e`/`ee` choice interacting with `d` before final `y`; refuted, and it did not contrast `ch` with `sh`), and R27/R29/R45/R64 (substitut
- Controls: weak. Both scripts ran (exit_code 0, 0.26 s and 0.31 s). The proposal's Hoeffding bound with paragraph blocks gives SUPPORT in both B strata. That bound assumes paragraphs are independent of each other. The counter-test replaces this with a stricter test that treats each physical leaf as independent, and the pre-registered survival criterion then fails in both strata. That test is also low-powered: the smallest p-value it could ever reach is 0.0116 or 0.0173, and the HALF_MIN surrogate is rejected only 1.0–1.5% of the time. Two message-free generators, DIRECT (`ch` run copied unchanged) and SH
- Caveats: - The effect is large and stable direction-wise. Dropping any single leaf moves D only within +0.36 to +0.39, and donors taken from other leaves are well calibrated.
- Formal significance depends on the independence unit. It passes when paragraphs are the unit and fails when leaves are the unit (0.032 and 0.041 against a 0.025 cut). The criterion that would have rejected the model was pre-registered and not met.
- The `y`-tail subsets and the strict previous-final / line-position matching are inconclusive in B/3/S. Only 7–11 leaves per stratum carry the result, and other quire or shared-scribe effects are not controlled.
- What is being tested is a constraint against one particular derivation (`sh` as `ch`+`e` with the `e` absorbed). Separate repertoires reproduce the data equally well, so
- Reply-ready summary: In paragraph-interior lines with no uncertain readings in Currier B, two hand/section strata were tested: hand 3 in the Stars section and hand 2 in the Biological section. In both, `ch(e*)(d)y` words have exactly one `e` in about 81–86% of matched cases, but `sh(e*)(d)y` words in the same contexts have no `e` in only about 2–6% (D ≈ +0.37 and +0.38, stable when any one leaf is dropped). That is hard to square with `sh` being mostly a `che` form that absorbed its `e`. However, a stricter test that treats whole leaves as independent misses its pre-set cut (p-bounds 0.032 and 0.041 against 0.025). Message-free generators in which `sh` simply has its own `e`-run distribution reproduce the pattern, so this is a narrow constraint on one spelling model, not evidence about meaning.
- Next step: Add the excluded comma lines and the `?`-metadata B/@/S lines as a pre-registered sensitivity set, to gain power at the leaf level. Then rerun the leaf-level product test, pooling B strata by quire, against the SHIFTED_SOURCE and DIRECT generators. The question is whether any statistic separates "separate `ch`/`sh` repertoires" from the real data, rather than only rejecting the absorption model.
- Full audit: rounds/R92/verify/response_claude-opus.md

## Round 93 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 21:09:59 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R57 (`ckh`/`cth` continuations), R58 (gallows reuse) and R92 (`sh` absorbing `e`, also in B/3/S). It does not repeat any of them, and does not repeat the paragraph-opening `p/f` vs `k/t` rounds (R25, R37, R51, R60, R62, R82, R83) or the post-`<->` gallows rounds (R86–R91). Rounds R1–R92 were checked; none asked whether `ch` between a gallows and `e` changes `e` selection
- Controls: weak. The controls were computed, but three things limit them:
- **The proposal's gate can't separate mechanisms.** In 199 of 199 replays, the message-free "local erasure" process (gallows identity forgotten after `ch`) also passed the SUPPORT gate. So SUPPORT does not discriminate.
- **Robustness fails under sensitivities.** Support is lost when comma lines (uncertain spaces) are removed, under strict matching, and under one-opportunity-per-line thinning.
- **The strongest model-level result has little behind it.** Rejection of the shared common-odds model rests on only 3 informative cells.
P
- Caveats: - The robust result is descriptive: in B/3/S, `p/f` is directly followed by `e` 0 times out of 75. After `ch`, `p/f` and `k/t` take `e` at similar rates.
- A purely local, message-free rule reproduces the effect. That rule is "after `ch` the earlier gallows no longer matters" (local erasure p=0.74; replay 199/199). So the result constrains glyph-level spelling rules only. It says nothing about morphemes, logograms or meaning.
- Equivalence after `ch` was not established, so "complete removal" of the gallows dependence is unproven.
- The common-odds rejection depends on whether comma (uncertain-space) lines are included, and on 1–3 informative cells.
- Opportunities are treated as independent, although they cluster within leaves and quires.
- Only B/3/S (11 leaves, f103–f115) has enough dat
- Reply-ready summary: In the Currier B, hand 3, Stars section (B/3/S) paragraph text of ZL3b-n, words with a single gallows show EVA `p/f` followed directly by `e` 0 times out of 75 eligible cases, versus 229 out of 423 for `k/t`. With an intervening `ch`, the two groups are similar: 72/92 for `p/f` vs 38/47 for `k/t`. A message-free local rule that forgets the gallows after `ch` reproduces this (exact p=0.74; it passed the test's decision rule in all 199 of 199 simulations). The effect also loses significance when lines with uncertain spaces are dropped. So this is a local glyph-sequencing constraint confined to one stratum, with no evidence about language or meaning.
- Next step: Pool every hand and section that has enough single-gallows words. Run the local-erasure and common-odds tests per Currier language, with commas treated as uncertain (run both with and without comma lines). Add a test of `sh` and `ckh`/`cph`-type bridges to see whether any bench-glyph bridge removes the `p/f`→`e` restriction, or only `ch`.
- Full audit: rounds/R93/verify/response_claude-opus.md

## Round 97 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 21:58:37 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New question. No item in PRIOR_WORK.md asks about the word length of paragraph-final continuation lines; the nearest items are the line-grid tests and S146 (sign height vs free space), which are different. Within our duet I compared against R6 (wrap/overflow, dead end), R35 (compensatory word length within a line), R36 (word overflow across line breaks), R47 and R65 (line breaks and word order), R
- Controls: weak. Two problems:
- **Proposal null is not empirical.** The proposal's own "PREFER STRONG SHORTAGE" decision is measured against an analytic stopping law the authors chose themselves (q0 = 0.18363).
- **The strong control and the matched control disagree.** The counter-test's whole-paragraph rewrapping keeps the observed word totals and uses same-side donor line capacities. It rejects strongly, both by word count and by EVA width. But the more tightly matched exact-depth conditional shuffle is inconclusive and has essentially no power. Only 8 of 70 blocks are informative, P(prefer | penalty)
- Caveats: 1. **One stratum, and the opposite stratum shows nothing.** The deficit is confined to Currier B, Davis hand 3, Stars section (B/3/S: 12 leaves, short star-bulleted paragraphs). A/1/H sits at the null rate (30/167 = 0.18). So this may be a layout convention of one section, not a property of the script in general.
2. **The rewrapping control is a simplification.** It assumes greedy wrapping with independent capacities. A scribe who squeezes a few trailing words onto the previous line, or spreads words out to fill the last line, would produce the same deficit. That would be layout planning, not evidence about content, and this test cannot separate those mechanisms.
3. **The matched shuffle is underpowered.** It cannot confirm or refute the effect once the last-two-line totals are fixed.
4. *
- Reply-ready summary: In the Stars section, written by Davis hand 3 in Currier B (B/3/S), paragraphs that end on a continuation line almost never end with a 1–2-word line: 4 of 206 in the ZL3b-n transcription. Rewrapping the same paragraph word totals into line capacities taken from other paragraphs on the same page, with no text content involved, predicts about 24–29 such short lines, and the observed count is far below that (tail probability ≈1e-12 or smaller, by word count and by EVA width). A tighter shuffle that keeps the final-two-line totals fixed was inconclusive, the effect does not appear in Currier A Herbal (A/1/H, about 18%), and too few transcription-clean paragraphs remain to test it alone. So we read this as a candidate layout habit, such as avoiding a short last line or adjusting spacing, specific to one section and hand. It is not evidence about what the text says.
- Next step: Measure the physical ink extent (x-coordinates) of the last two lines of each B/3/S paragraph on the scans. Then compare B/3/S with the other Currier B hand-2 and hand-3 sections under the same rewrapping null. Together these separate whether short last lines are being absorbed into the line above or whether words are being spread out, and whether this is specific to the Stars layout.
- Full audit: rounds/R97/verify/response_claude-opus.md

## Round 98 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 22:11:09 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our own drawing-gap series (R4, R17, R19, R32, R33, R86–R91). It also touches PRIOR_WORK phases 7–8 on predicting spaces, which tested ordinary and uncertain spaces but not `<->` gaps.
- Earlier rounds compared: R1, R4, R6, R15, R17, R19, R21, R31, R32, R33, R47, R81, R86, R87, R88, R89, R90 and R91.
- R19 and R33 measured whether the dependence between one word's last character and the ne
- Controls: weak. The proposal's controls are sound:
- donor surrogates of random internal cuts and random ordinary spaces;
- the contact list learned leave-one-leaf-out;
- known-source replays that come out cleanly (random cuts: 0/199 wrongly reject division; random spaces: 199/199 reject division);
- an adversarial version with full correlation inside a leaf;
- a strict subset and a leave-one-leaf-out check.

The counter-test weakens it:
- When leaves in the same quire may be dependent, rejection drops to p_bound=0.018, just under α=0.025.
- When donors are matched on exact fragment lengths and position
- Caveats: - **Circularity risk.** The test depends on how the transcription places `<->` relative to word dots. If transcribers tended to code gaps as falling between words, this test cannot detect that independently. The proposer says so too.
- **Gaps lost to filtering.** Only 126 of 411 raw A/1/H gaps pass the filters. Removed: 84 uncertain, 54 other notation, and 101 on lines with comma (uncertain-space) marks, which the primary run still includes. The excluded gaps may not be a random subset.
- **Conditioning kills the result.** Once donors are matched on exact length and position, or blocked by quire, the bound is either marginal (0.018) or has no power at all.
- **Small strata.** The B strata are too small to replicate the effect in Currier B.
- **Narrow upper limit.** The upper limit of about
- Reply-ready summary: In ZL3b-n, Currier A, Davis hand 1, Herbal section, we looked at the characters that touch a drawing gap (`<->`) across 126 clean gaps on 34 leaves. Only 4 of them look like the inside of a word. That leaf-average rate (0.023) is close to what random ordinary word spaces give (0.022) and far below random cuts through words (0.900). A conservative bound rejects "most gaps split a word" at p≤3e-6 when leaves are treated as independent, but only at p≈0.018 when leaves in the same quire may be dependent. When the comparison is restricted to donor words of the same fragment lengths and positions, the test loses its power, so for now this is a descriptive constraint on where `<->` sits in this transcription, not a settled fact about how the scribe wrote. Nothing here bears on the manuscript's meaning.
- Next step: Check the 126 A/1/H gap sites against the IT (Takahashi) or another independent transcription, and against the folio images, to see whether the gap falls in a word space. That separates transcription convention from scribal behaviour. Then rerun the matched-length test with all A-language hands and herbal pages pooled, with quire blocks kept, to get enough coverage for `p_bound_if_zero_hits` to drop below α.
- Full audit: rounds/R98/verify/response_claude-opus.md

## Round 101 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 22:45:16 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R27, R32, R45 and R64, which were about line-final EVA `m` and its competition with `r`/`l`. The new question is whether `m` belongs to the physically last word or to the last eligible word. When the last word cannot take `m`, does the word before it take `m` instead? No earlier round asked this. I compared it against R17, R19, R27, R29, R31–R33, R45, R64, R77, R81 and R
- Controls: Adequate for the narrow claim, weak for anything stronger. In its favour:
- The proposal uses exact conditional (hypergeometric) allocation within matched cells: exact X within quire, and page plus ending shape.
- It includes a penultimate-vs-penultimate control (U vs C), which comes out flat.
- It runs a clean-line subset, a leave-one-leaf-out check and a full L/H/I stratification.

Against it:
- The counter-test's line-preserving conditioning came out FIXED, meaning it left no movable U count. It therefore neither confirms nor refutes the line-level propensity confound. It just has no power,
- Caveats: - Only B/3/S is supported. Other strata are underpowered; A/1/H points the same way but is not significant.
- When the counter-test strictly cleans the data and screens eligible words against other leaves, it drops to INCONCLUSIVE (p=0.044, with zero power at OR 0.1).
- The line-totals control is degenerate (FIXED), so a line-level `m` propensity is untested rather than ruled out.
- "Eligible" is defined as ending in r/l/m. Many nominal `Xr`/`Xl` forms may never have had an `m` variant. The other-leaf licensing screen reclassified 32 lines and kept the effect only in the non-strict set.
- Lines with gaps were excluded. Lines with uncertain readings or commas were kept in the main test (158 bracket/? lines in B/3/S); only the clean subset excludes them.
- The tests cannot separate "the writ
- Reply-ready summary: In Currier B, Davis hand 3, Stars section, we compared words ending in r/l/m at three places: the last word of a line, and the second-to-last word when the last word does not end in r/l/m. `-m` appears on 85/155 line-final words but only 3/74 such second-to-last words, after matching identical word stems within a quire (Mantel-Haenszel odds ratio about 0.04, exact conditional p≈2e-8). The result holds when any one of the 12 leaves is dropped and on clean lines only. Two kinds of second-to-last word do not differ from each other (3/61 vs 4/60). So the known line-final `m` stays on the physical last word rather than moving to the last word that could take it. This is a layout/spelling constraint, not evidence about meaning. It is not yet confirmed outside B/3/S, and a stricter line-level control lacked the power to test it.
- Next step: Test whether the same physical-endpoint rule holds at two other kinds of boundary: words just before a `<->` drawing gap, and paragraph-final lines that stop short of the margin (combining the R32/R81 settings). Use eligibility learned from other leaves, plus a line-level random-effects or Markov/copy-mutate surrogate that actually leaves movable counts. Pre-register A/1/H as the replication stratum.
- Full audit: rounds/R101/verify/response_claude-opus.md

## Round 103 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 23:11:47 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK P9 (predicting the next word's first letter from the previous word's last letter). It also extends our own rounds on the dependency across word boundaries: R1, R15, R19, R31, R33, R53, and especially R38 and R55, which looked at y→q and the choice between `oX` and `qoX`. I checked this round against every round in the index, including R3, R13, R41, R59 and R69 on `q`, and R
- Controls: adequate for the main analysis, weak for robustness.
- **Design.** Discovery used B/2/B and validation used B/3/S, with leaves shared between them excluded. The null shuffles whole words within page, half-line and the target word's last letter. Leave-one-leaf-out passed 12/12. Every Currier/hand/section stratum is reported.
- **Counter-test calibration.** The counter-test's local rank-two test is well calibrated:
  - Low-rank surrogates almost never pass it: shuffle 1/128, fixed y→q 3/128, page-alternating 0/128.
  - The higher-rank positive control passes 124/128.
- **The original test is not
- Caveats: - **Narrow support.** The effect replicates only from B/2/B to B/3/S. It is absent or untestable in every Currier A stratum and in the other B sections, so it may be specific to Currier B in the Biological and Stars sections.
- **The original test cannot carry the claim.** Its 0.00076 cannot exclude a message-free generator that is low-rank but changes from page to page, since the alternating surrogate reproduces it 117/128 times. Only the local test separates the two, and it was written after the validation results were seen. That makes it an adversarial sensitivity check, not fresh confirmation.
- **The local test may be underpowered or an artefact.** It loses significance whenever eligibility or matching is tightened, because eligible blocks fall from 100 to 49, 38, 9 or 0. Its block-in
- Reply-ready summary: We tested whether the link between a word's last EVA letter (y/n/l/r) and the next word's first letter (q/o/c) can be explained by a single shared two-state switch. A contradiction found in Currier B Biological text (B/2/B, hand 2) replicated in held-out B/3/S pages (Stars, hand 3): joint p=0.00076, and 12/12 runs with one leaf left out still passed. A per-block test also rejected the two-state model (p bound 0.0043), and it correctly ignored a page-alternating message-free surrogate (0/128). But the result disappears when we keep only clean lines, match exact word length, or match position in the line (p bounds 0.33–1.0), and it does not appear in Currier A. So this is a narrow structural lead about boundary spelling, not evidence of meaning or decipherment.
- Next step: Run a power calculation for the local rank-two test under the length-matched and clean-line settings, using the "simultaneous" surrogate with an effect size matched to what was observed. Then test the frozen contrasts on B/2/H, B/2/T and the other leaves of the Stars quire against a copy-mutate surrogate that preserves each page's word inventory. That would show whether the loss under strict matching comes from missing power or from length or position confounding.
- Full audit: rounds/R103/verify/response_claude-opus.md

## Round 104 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 23:22:59 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R55 (REFUTED: y→`q` treated as an `oX`/`qoX` redistribution) and R38 (REFUTED: `qo`/`o` choice depending on preceding `-dy` vs `-ey`). It also touches R96 (`sh` bench suppression, DUPLICATE) and R3, R13, R59 and R69 (`q`-onset rounds). The question here is new: within one stratum, does the preceding word's `-y` select `qoX` vs `oX` more strongly than `shX` vs `chX`, with
- Controls: weak. The scripts did compute exact conditional nulls (onsets reassigned within page × family × exact remainder), leave-one-leaf-out, position, adjacent-copy and stratum-by-stratum checks. The strata are Currier B only (B/3/S, B/2/B), and the uncertain markup `[ ]`, `?`, `<->` and comma spaces are excluded. Three things limit this:
1. **The differential fails the challenger's stronger null.** That null lets each page pick its own polarity and keeps the exact preceding-terminal margins. Under it, neither primary stratum clears 0.05 (B/3/S 0.1018, B/2/B 0.0548).
2. **The differential vs `-y` is 
- Caveats: - Almost all of the "differential" comes from the strong, already-known preceding-`-y` → `qo` association. The new part is the null `sh`/`ch` response.
- That null response is bounded only loosely: the upper confidence limits are about 1.44 (B/3/S) and 1.96 (B/2/B). Conditional power for a twofold effect is only 0.31–0.57.
- The worst-case polarity null is adversarial and conservative. Failing it does not refute the effect, but it means "no selection rule can treat both families alike" has not been established.
- The `-y` vs `-l` comparison is not significant, so the contrast may depend on which non-`y` endings make up the comparison group.
- The `oX` family includes common words (`ol`, `or`, `okedy`…). Longer-range copying is not controlled.
- Only Currier B, in two hand/section strata, c
- Reply-ready summary: In Currier B clean paragraph lines, we compared spellings with an identical remainder on the same page. A preceding word ending in EVA `-y` strongly favours `qoX` over `oX`: odds ratio 4.94 in hand 3 Stars, 9.48 in hand 2 Biological, both p < 1e-13 under an exact conditional null. The same exposure shows no detectable preference between `shX` and `chX` (OR 0.79 and 1.09). Under the original nulls the difference between the two onset families is significant in both strata and in every leave-one-leaf-out run. It is not significant under a stricter null that lets each page choose its own polarity (worst-case p = 0.10 and 0.055), or when the comparison group is only words ending in `-l`. We report it as a lead about how onset spelling depends on context, not as evidence of meaning.
- Next step: Pre-register a test of the `sh`/`ch` equivalence on its own. Use a two-one-sided (TOST) equivalence bound, e.g. |log OR| < log 1.5, for the `sh`/`ch` response to preceding `-y`, with exact preceding terminals as strata. Run it on the comma-containing lines held out from this round and on the B/2/T and B/5/T pages. Alongside it, run a copy-mutate surrogate tuned to reproduce the `qo` effect, to see whether a message-free generator also leaves `sh`/`ch` unresponsive.
- Full audit: rounds/R104/verify/response_claude-opus.md

## Round 107 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-18 23:56:27 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New design (exact prefix+suffix recombination capacity of long word types from forms visible in the same line, with a minimum-seed search). It is related to, but not a repeat of, PRIOR_WORK's "Fabrication study" (message-free process reproduces 12/13 B measures) and Timm–Schinner self-citation, and to our rounds R39 (short words combine into words attested elsewhere; REFUTED), R63 (interrupted nea
- Controls: weak. The test has a planted positive control, exact algorithm unit tests, a within-page conditional shuffle null (holding page, line role, length and first/last glyph fixed), leave-one-leaf-out, and $L/$H/$I strata. Those are good. But the shuffle null almost exactly reproduces the observed statistic in every stratum, so the "majority of seeds required" result is a property of the vocabulary and length inventory, not of which words share a line. The critical message-free baseline is missing: no actual copy-mutate (Timm–Schinner-type) generator or natural-language text was scored with the same
- Caveats: - Strict uncertainty filtering removed 2372 of 4130 paragraph loci (`excluded_flagged`), including every `<->` line, `[a:b]`, `?` and comma-space line. Only 782 lines remain, which may bias toward cleaner and shorter text.
- Only exact joins are tested. One-glyph mutation (the core of copy-mutate generators) is not allowed, so the result says nothing against Timm–Schinner-style self-citation.
- The one significant excess (B/3/S, p=0.04, 0.2200 vs q95 0.2174) is tiny and would not survive correction across 11 strata.
- Adding the preceding line roughly doubles capacity, to about 0.50 in B/3/S and 0.53 in B/2/B. That pushes the majority-seed bound to the threshold, and the full-cohort bounds straddle 0.5 in every stratum.
- The genuine preceding-line donors do no better than swapped same-pag
- Reply-ready summary: We asked whether long word types (4+ EVA glyphs) in clean Voynich paragraph lines can be assembled exactly as prefix+suffix joins of other forms visible on the same line. In Currier B / hand 3 / Stars, only 22.0% can be (2864 types), so at least 78% need an independent source. A within-page shuffle that keeps length, line role and first/last glyph gives nearly the same figure (21.2%, p=0.04; other strata p≥0.44), so this reflects the vocabulary rather than line-specific copying. Allowing the preceding line as a source raises capacity to about 50%, but genuine previous lines do no better than swapped same-page lines (leaf-clustered p≈0.68). This limits only exact within-line recombination. It does not rule out mutation-based copying generators, and it says nothing about meaning.
- Next step: Run the same `score()` metric, at matched line lengths, on (a) a Timm–Schinner-style copy-mutate generated text, (b) an order-2 glyph-Markov text and (c) a natural-language comparator (e.g. Latin or Italian prose in a comparable transliteration). Also add a one-edit-relaxed join variant. This shows whether a constructibility share of about 0.22, and the about 0.50 with the preceding line, separates any generator family from Voynich B/3/S and A/1/H.
- Full audit: rounds/R107/verify/response_claude-opus.md

## Round 109 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 00:22:43 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends PRIOR_WORK P9 (predicting the next word's first letter from the previous word's last letter) and P18–19 (initial/final-position signals that message-free texts also reproduce). It also extends our earlier rounds on the same word-boundary dependency: R15, R19, R31, R33, R55, R103 and R104. The question is new: does one word's tag depend on both its neighbours together, so that the boun
- Controls: weak. The proposal does compute the controls: page × line-half blocks, an independent model, a disjoint-pair model, two Markov models, a leaf sign-flip test, leave-one-leaf-out, a whole-line-clean sensitivity check, and separate strata for Currier language, Davis hand and section. Uncertain readings ([..], ?, <->, commas) act as barriers that no triple crosses. But four problems limit what the controls show:
1. Markov reproduces the effect. In B/3/S, the Markov model fitted to the data puts the observed D at its median (tail 0.55). So D adds no constraint beyond a first-order chain on the qo/y
- Caveats: - **It is a consequence of a known effect.** A positive D is what you would expect if the already-known "-y → qo-" dependency simply operates at every word boundary. A plain first-order Markov chain over the tags reproduces it, so it says nothing about meaning or grammar.
- **What is actually rejected is narrow.** Only a uniform disjoint-pair simulator is ruled out, and that simulator cannot even reach the observed covariance. A pair model whose pairing depends on the words themselves, or whose word stock differs by pair role, was not tested. The proposal itself admits this.
- **It is Currier B only.** A/1/H is underpowered, with only 167 of 1431 triples usable, and shows no signal. A/1/H in the counter-test has just 12 nonzero windows.
- **Some strata contradict it.** B/3/H gives −0.42, b
- Reply-ready summary: In Currier B, Davis hand 3, Stars section, we measured a three-word interaction. Whether a word's qo- start matches its -y ending depends jointly on whether the previous word ends in -y and whether the next word starts with qo-. The effect is D = +0.203, with p = 0.0002 by a sign-flip test across 12 leaves. B/2/B shows it too (D = +0.300), and A/1/H does not. A simulator in which each word links to only one neighbour cannot produce this. A plain first-order Markov chain over the same tags reproduces it fully, so it fits a message-free sequential process and is most simply explained as the known end-to-start dependency working at every word boundary. A stricter counter-test that swaps whole pairs gave p = 0.051 (above our 0.025 threshold), with limited power. This is a statistical constraint, not evidence of meaning.
- Next step: Build a disjoint-pair rival strong enough to reach the observed pair covariance, either with pairing that depends on the words themselves or with separate word stocks for the two pair roles. Then rerun D alongside a well-powered exchangeability test, using windows that span the whole line rather than one window per line, so the Markov surrogate's detection rate is at least 0.8. Report B/3/S and B/2/B separately.
- Full audit: rounds/R109/verify/response_claude-opus.md

## Round 110 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 00:36:38 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier round R109, which asked in B/3/S whether both neighbours influence the same word through EVA `-y` and `qo-`. It also builds on R55 (the `-y`→`q` association) and on R34, R42 and R43 (cross-word dependence once adjacent transitions are preserved). What is new is the design: it uses only two binary tags per word (ends in `y`, starts with `qo`) and compares continuous word-to-word
- Controls: Adequate for a narrow claim, weak for the headline claim. The good parts: paired, continuous, run-shuffle, intact-edge-shuffle and clean position-matched shuffle nulls were all computed. Leaf sign-flip, leave-one-leaf-out, clean-only and detrended sensitivities were reported. L/H/I were never pooled. Uncertain readings, `<->` gaps and edge words acted as barriers. The weak part: the primary statistic barely separates continuous linking from variable-phase disjoint pairing (`continuous_above_variable_cutoff=0.065` in B/3/S, 0.010 in B/2/B). The conservative leaf-level evidence also stays weak (
- Caveats: - Only the fixed-phase disjoint-pair model is rejected (p=0.005 in both B strata). A variable-phase disjoint matching model reproduces the primary score (p=0.575 and 0.73).
- The within-word D diagnostic rejects both disjoint generators in both B strata. That rejection depends on how those generators were built, so it may not hold for other disjoint models.
- In B/3/S the continuous-link generator also fails that diagnostic (observed D=+0.0129, continuous D_two_p=0.01). So no tested generator fits B/3/S jointly. Only B/2/B is consistent with continuous links on both the score and D.
- Evidence at line level is strong in B, but at leaf level it is weak (E_leaf of about 1.2–1.4), and B/3/S has only 12 leaves.
- Currier A (A/1/H) is underpowered and inconclusive. The small strata are descript
- Reply-ready summary: We used just two binary tags per word, whether it ends in `-y` and whether it starts with `qo-`. With those, the boundary dependence in Currier B paragraph text (B/3/S Stars and B/2/B Biological, each analysed separately) also holds across non-adjacent, opposite-parity word positions. That rules out a simple model where the text is built from fixed-phase, independent two-word pairs (p=0.005 in both strata, against fitted per-page simulations). However, a message-free continuous-link chain reproduces the score, and so does a variable-phase pairing model, and in B/3/S none of the tested generators also fits the observed within-word `y`/`qo` covariance. This is a constraint on how words could have been assembled, not evidence of meaning. Currier A (A/1/H) was underpowered.
- Next step: Build a joint test that scores the opposite-parity S statistic and the within-word D diagnostic together. Run it against a broader family of message-free generators, including a continuous chain with per-word Y–Q coupling, variable-length blocks and copy-mutate, in B/3/S and B/2/B, with the pre-stated requirement of at least 80% simulated power to separate continuous from variable-phase assembly.
- Full audit: rounds/R110/verify/response_claude-opus.md

## Round 111 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 00:52:15 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier round R110. I also compared it with R109, R55, R5, R23, R34, R42, R43, R63 and R73, and found no exact repeat. R110 had left one question open: a message-free model built from variable-phase disjoint word pairs reproduced its opposite-parity score (p=0.575 in B/3/S, 0.73 in B/2/B). R111 tests that family directly with a new statistic, V. V is a determinant counted only across d
- Controls: Adequate for the narrow claim, weak for the mechanistic reading.
- What works:
  - Both scripts ran cleanly (exit code 0, 1.8 s and 5.3 s).
  - The zero expectation under the pair model is checked analytically: `analytic_EV=-0.000000` is asserted in the script.
  - The fitted pair model matches the observed adjacent covariance C exactly (`page_abs_relative_C_error=0.000000`).
  - Power against the continuous chain was pre-stated and computed: 0.98 in B/3/S, 1.00 in B/2/B. The false-pass rate of the pair model against itself is about 0.005–0.010.
  - Other checks: run shuffle, leaf sign-flip, l
- Caveats: - What is rejected is narrow: stationary or drifting blocks of one or two words. That points to some dependence that spans three or more consecutive words. It does not identify the mechanism, and longer blocks and copy-mutate remain untested.
- The continuous Markov chain fits V in both B strata. In B/2/B, however, it misses the unfitted lag-2 diagnostic (observed lag2 = -0.014685, outside the chain's interval [-0.008365, 0.006369]). So no single tested generator fits B/2/B on everything.
- In the strict B/3/S subsample the rejection is marginal: p = 0.03 for PAIR, which is above the proposal's α of 0.025, and 0.025 for LAYOUT and LINE_STRESS.
- At leaf level the evidence is modest: 12 leaves in B/3/S and 10 in B/2/B. The sign-flip p-value assumes leaf contributions are symmetric.
- Currie
- Reply-ready summary: We tagged each word only by whether it starts with `qo-` and whether it ends in `-y`. With those tags, the boundary association in Currier B paragraph text gives a positive cross-line "rank" statistic: V = 16.3 in B/3/S (Stars) and 75.7 in B/2/B (Biological), each analysed separately. That statistic is zero in expectation if the text is assembled from independent single words and two-word blocks. Fitted block models that match the adjacent covariance exactly do not reproduce it (p ≈ 0.005 in both strata, including when block composition is allowed to drift with line position, with power ≥ 0.98), while a message-free word-to-word Markov chain does. This is a constraint on how words could have been assembled, not evidence of meaning: blocks of three or more words and copy-mutate generators remain untested, and Currier A was too small to test.
- Next step: Use the same V and lag-2 diagnostics, and the same B/3/S and B/2/B strata, to test two more message-free generators, each fitted to C:
- a renewal model with variable block lengths of 1 to 4 words;
- a copy-mutate generator.

Before running, pre-state that the continuous-link reading survives only if both generators fail V at α = 0.025 with power ≥ 0.80 against the chain, in both the primary and strict samples.
- Full audit: rounds/R111/verify/response_claude-opus.md

## Round 113 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 01:17:16 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R104, R109, R110 and R111, which all tested EVA `-y` → `qo-` boundary dependence in B/3/S. R112 (four-word blocks) was REFUTED. R113 asks a new question: can a small catalogue of at most 25 exceptional ordered word pairs explain the order preference? It answers with a worst-case catalogue bound. I also compared it with R43 and R47 (directional order and order reconstruct
- Controls: weak. Several real controls were computed: a fair-exchange binomial test, a worst-case catalogue bound at K=25, a position-matched exchange, a strict analysis on fully clean lines away from the margins, leave-one-leaf-out, and simulated sparse, leaf-rank, biased and distributed message-free generators. Strata are A/B by hand by section, and lines with uncertain readings (`[ ]`, `?`, `<->`, `,`) are excluded and counted. The result is not robust, though:
- **Shared lines.** The headline position-matched (GATE) analysis lets matched pairs reuse lines, so the pairs are not independent.
- **Line-d
- Caveats: - **Not a new effect.** The strong win rate restates the known `-y` → `qo-` adjacency (R104, R109–R111). What is new is only the exclusion of a small fixed-pair catalogue.
- **Arbitrary settings.** K=25 and Gamma=2 were chosen arbitrarily.
- **Lost robustness.** The catalogue exclusion holds only under fair exchange. It weakens or disappears once lines are kept disjoint or a modest orientation bias is allowed.
- **Heavy exclusions.** Lines with commas, alternative readings, `?` or `<->` are dropped, which leaves about 426 clean lines in B/3/S and 348 in B/2/B.
- **Strata outside the two primary ones are underpowered.** Currier A cannot be assessed.
- **Not evidence for or against a message.** A productive construction, a distributed graphical rule or a message-free process could produce th
- Reply-ready summary: In Currier B (hand 3 Stars and hand 2 Biological), we swapped the two middle words of 4-word windows. The recorded order produces more EVA `-y` → `qo-` boundaries than the swapped order: 353 of 422 informative exchanges in B/3/S and 287 of 307 in B/2/B. Under fair exchange, a worst-case bound rules out a catalogue of 25 exceptional word pairs as the full explanation, in every leaf and after position matching. That conclusion becomes inconclusive when each line may be used only once or a 2:1 orientation bias is allowed. Currier A has too few cases to test. This is a statistical constraint on word order, not evidence of meaning or decipherment.
- Next step: Fix the matching to use each line only once (the LINE mode) and pool B/3/S with B/2/B into one preregistered test. Report the largest orientation bias (Gamma) at which a K=25 catalogue is still rejected, and compare it with the same quantity computed on copy-mutate and order-2 word-Markov surrogates generated per stratum.
- Full audit: rounds/R113/verify/response_claude-opus.md

## Round 116 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 01:58:23 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends PRIOR_WORK P7–8 ("predict clean spaces / uncertain spaces") and the Dec 13 "other segmentations" study. Neither asked whether recorded spaces, given an exactly preserved local spaced-character context, sit where they make word lengths more uniform. I compared this round against R11, R35, R36, R49, R67, R79, R97, R99, R100, R105, R106 and R107, the earlier rounds on word length, line length
- Controls: adequate for the narrow claim, weak for interpretation.
- **What is controlled:**
  - Both scripts ran: exit 0, about 1.3 s each, no timeout.
  - The null exchanges spaces only among sites with identical 2- or 4-character context. It preserves word count, single-letter words, first and last words, and the spaced n-gram inventory, and the script asserts each of these.
  - The exact analytic mean agrees with the 199-draw Monte Carlo mean (MC_minus_exact ≈ 0).
  - Leaf-level leave-one-out is reported.
  - Strata are separated by Currier/hand/section, with two pre-declared B strata.
  - Lines cont
- Caveats: - **Small effect.** Word-length SD is 1.649 observed vs 1.698 under the null in B/3/S, and 1.586 vs 1.651 in B/2/B.
- **Little of the text is tested.** The effect rests on a small set of movable spaces.
- **A mechanical explanation is not ruled out.** Under the one-penalty model, the held-out test does not reject a common length penalty across physical leaves. That fits a message-free scribe or generator with a length preference as well as it fits a language, so the result says nothing about meaning.
- **Not fully tested in Currier A.** The A/1/H result is mixed: F4 passes, L2 and L4 are inconclusive, and only 10 of 45 leaves have movable spaces.
- **Uncertain readings are excluded, not tested.** Lines with uncertain spacing (commas) are dropped, so the result covers clean lines only.
- **
- Reply-ready summary: We tested whether the recorded word spaces in clean Currier B paragraph lines sit where they make word lengths more even than chance. The comparison null only moves spaces among positions that share the same local spaced-character context. In B/3/S (Stars) and B/2/B (Biological), observed word-length SD is lower than an exact null expects (1.649 vs 1.698 and 1.586 vs 1.651, exact p ≈ 2e-10 for the folio-level context model). The effect is spread across most leaves and survives a per-leaf control for words attested on other leaves. However, a single message-free "avoid long words" penalty transfers between leaves without rejection, so this is a constraint on spacing models, not evidence of language or meaning.
- Next step: Fit an explicit message-free generator that has a word-length penalty plus local glyph context (Markov or slot-table), calibrate it on half the leaves within each stratum, and test on the held-out leaves whether the observed spacing has more length regularity than that generator. Run it in parallel with `ch`/`sh`-as-one-glyph length counts, and on A/1/H with enough movable sites to have statistical power.
- Full audit: rounds/R116/verify/response_claude-opus.md

## Round 118 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 02:26:52 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior items P7–8 (predicting clean and uncertain spaces) and P20–22 (removed spaces, segmentation, word-merge correction). It also relates to our rounds R116 (spaces preventing very long words), R98 (`<->` splitting ordinary words) and R79/R99/R100/R106 (uncertain spaces). I compared it against all rounds R1–R117. None of them puts a statistical upper bound on how many separators were omit
- Controls: weak.
- **What was done properly:** an exact hypergeometric bound, with Bonferroni correction across 3 strata × 2 models. A per-folio first-order word-Markov surrogate, calibrated by planting known uniform deletions. A selective-deletion adversary. A message-free shuffle preserving folio, paragraph role, token length and line-edge position. Splits by Currier language, Davis hand and section (B/3/S, B/2/B, A/1/H, others descriptive only), cross-fitted on physical leaves.
- **Why it is still weak:**
  1. **The null is a strawman.** Uniform random omission is set up to fail. The marker junctions 
- Caveats: - Only the narrow claim holds: in clean B/3/S and B/2/B lines, a uniform-random loss of separators (even with marker retention odds doubled) can account for at most about 5% and 12% of the ≥7-character tokens. Any loss mechanism that spares familiar word-final junctions, or preferentially joins short neighbours, is not constrained. That covers protected markers, avoid_fresh, and A/1/H generally.
- The conclusion depends on how uncertain spaces are handled (the comma policy).
- The cross-fitted dictionary is small: 5–6 leaves per fold in the B strata, 15–28 "fresh" marker types.
- Only 64 replicates per scenario.
- Inserted separators and misreadings are not modelled.
- Nothing here bears on language, morphology or meaning.
- Reply-ready summary: We tested whether long EVA tokens (≥7 characters) could mostly be adjacent words whose separating space was lost at random. In clean Currier B paragraph lines (hand 3 Stars, hand 2 Biological), the junctions `in/dy/ey` + `c/d/o/s` are spaced 1111/1117 and 740/749 times. An exact hypergeometric bound then caps uniformly-random fusions at about 3–5% (B/3/S) and 7–12% (B/2/B) of the long tokens, and Markov-surrogate calibration showed no false exclusions. However, a deletion process that spares those familiar junctions defeats the bound completely (64/64 undercoverage in our simulations). A stricter cross-fitted counter-test also could not exclude a short-word-merger origin for half the long tokens in either B stratum. So this rules out only a simple random-loss mechanism, not merging in general, and says nothing about meaning.
- Next step: Fit an explicit message-free merger generator that joins short neighbours preferentially and leaves marker junctions untouched. Have it reproduce the observed long-token length distribution and the marker-spacing rate together, with comma lines included under both the "space" and "join" policies. Report the smallest selectivity that reaches W/2 merged tokens in B/3/S and in B/2/B separately.
- Full audit: rounds/R118/verify/response_claude-opus.md

## Round 119 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 02:41:29 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R113, R116 and R118, which looked at the word-boundary effect and at how much of it could come from segmentation and merger errors. The new element is a certified worst-case bound: how many deliberately chosen space edits it would take to remove the `y.q` boundary excess. I compared this round against the boundary-dependence rounds R1, R7, R15, R19, R21, R31, R33, R53, R
- Controls: Adequate for the narrow claim, weak for any wider inference.
- **What holds up:**
  - The exact within-line permutation null, with both end words fixed, matches brute-force enumeration in the self-check.
  - The claim that one space edit shifts the statistic by at most one was checked in both directions.
  - Uncertain spaces (commas) are left free, so the worst-case resolution is assumed.
  - The challenge recomputed everything with an independent cycle-count formula and matched the original numbers exactly.
  - Currier language, Davis hand and section are kept separate, with a leave-one-leaf-
- Caveats: - **The bound mostly restates the effect size.** Each edit moves the count by at most one, so L is roughly the excess (970 − 650 = 320) minus a significance margin. The 1% budget was chosen by the proposer.
- **It says nothing about message versus no message.** A first-order transition model with no message, fitted on other leaves, reproduces the totals. The quarter-line and conditional tests find no extra structure.
- **Edits are limited to spaces.** Character misreadings, missing glyphs and drawing gaps are not modelled.
- **Currier A is not covered.** The bound is not certified in A/1/H, and other strata were reported only descriptively, without multiplicity correction.
- **The feasible witness (U) is not optimal**, only a demonstrated upper bound.
- **Nothing here is a decipherment or 
- Reply-ready summary: We tested how robust the known pairing of word-final EVA `-y` with a following word-initial `q-` is against spacing errors. Under an exact within-line word-shuffle null, with every uncertain space allowed to go either way, at least 277 of 6,650 word spaces (4.2%) in Currier B / hand 3 / Stars and 234 of 3,900 (6.0%) in Currier B / hand 2 / Biological would have to be deliberately added or removed before the excess loses significance at a family-corrected α of 0.05/6. The result also holds on clean lines and when any single leaf is dropped. It is not certified in Currier A / hand 1 / Herbal, and it fails at the quarter-line scale. A simple message-free word-to-word transition model, fitted on alternating leaves, reproduces the held-out counts (|z| < 1), so this tells us the effect is not a segmentation artifact, but nothing about whether a message is encoded.
- Next step: Extend the error model to glyph confusions (for example `y`/`a`/`o` and `q`/`o`, from Takahashi/ZL transcriber disagreements) and to the dropped `<->` gap lines in A/1/H. Report the certified bound against both the shuffle null and the leaf-fitted transition model, so the bound is measured against a message-free competitor rather than only uniform shuffling.
- Full audit: rounds/R119/verify/response_claude-opus.md

## Round 122 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 03:30:52 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends prior work with a new design. PRIOR_WORK has the fabrication study ("a message-free process reproduces almost all B-page measures") and the Timm–Schinner message-free controls (P18–19). This round adds something they lack: a certified upper bound on how much of a line can be covered by long copied stretches (≥15 EVA characters, spaces removed, at most 1 edit per 10 characters across the wh
- Controls: weak. The positive parts are real. The fast algorithm matched a slow scalar Levenshtein check, a line cannot copy from itself, planted copies were fully recovered (880/880, 758/758, 3030/3030), the counter-script reproduced the proposal's scores exactly, and Currier A/B, Davis hand and section are kept as separate strata. The weaknesses:
(1) Umiss = 100.00% in every arm and stratum. If the excluded or uncertain donor lines are allowed to be perfect donors, the exclusion is not robust. It holds only for donors the parser could read.
(2) The word-shuffle control comes close to the observed cover
- Caveats: - The result rules out only one mechanism: continuous, lightly edited copying of stretches of 15 or more characters from readable lines on the same panel or leaf. It does not rule out word-level self-citation from anywhere earlier in the text (Timm–Schinner style), short-unit copying, or copying from other leaves or quires.
- The W values from the two scripts differ for the same arm: 8.45% vs 19.11% for B/3/S panel-character. They use different witness algorithms. W is only a feasible lower bound, so this does not affect the conclusion, but it should be stated.
- Donors include later lines as well as earlier ones. That is permissive, so it is fine for an upper bound.
- Lines with drawing gaps or uncertain readings serve only as donors, never as targets. In A/1/H that is a large share: 407 
- Reply-ready summary: We tested a narrow message-free mechanism: each line built by copying stretches of 15 or more EVA characters (spaces removed) from other readable lines on the same panel, with at most 1 edit per 10 characters overall. Under that rule, the certified maximum coverage was 20.6% (B/3/S), 31.3% (B/2/B) and 2.0% (A/1/H). Widening donors to the whole leaf and counting ch/sh/ee/ii/ckh/cth etc. as single editing units raised this only to 33.6%, 46.3% and 3.7%, still under half. This bound holds only for donor lines that could be read clearly. If uncertain or unparsed lines are allowed to be perfect donors, the bound disappears. A word shuffle within each line reaches nearly the same coverage, so this constrains long-stretch copying from the same page. It does not rule out message-free generation in general.
- Next step: Re-run the B/2/B leaf-multigraph arm with donors from the whole quire, and sweep the minimum stretch length (10, 12, 15, 20) and the edit budget (1/8, 1/10, 1/12). Pair it with a calibrated Timm–Schinner copy-mutate surrogate run through the same bound, to check whether a known message-free generator also stays under 50% (which would make the bound uninformative) or exceeds it.
- Full audit: rounds/R122/verify/response_claude-opus.md

## Round 124 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 03:57:39 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends our earlier line-final EVA `m` rounds R27, R29, R32, R45, R64 and R101 (R27, R32, R45 and R101 were PARTIAL_LEAD; R29 and R64 were REFUTED). It also extends PRIOR_WORK P18–19, where message-free texts reproduced the final-position signal. I also compared it with R47, R81, R116, R118, R122 and R123, which are about line breaks, spacing and copying.

The new part is the control. Within 
- Controls: Adequate for the stated question, but they weaken quickly once tightened.
- **Positives:**
  - The exact counting method matched brute-force enumeration on all synthetic test lines (32 in the proposal, 28 in the counter-test).
  - Two baselines were run: a plain word shuffle and the strong constrained reordering.
  - Lines with uncertain readings, uncertain spaces, `<->` drawing gaps or unrecognised markup were excluded, and the exclusions are counted per stratum.
  - Robustness checks were run: lines that do not open a paragraph, leaving out one leaf at a time, and the separately read lines t
- Caveats: 1. The effect rests on few lines: 29 movable lines out of 240 in B/3/S, from 10 active leaves. Every movable line ends in `m` (29/29), which is striking but a small base.
2. The tail probabilities assume lines are independent of each other.
3. Once word length after an `m`-word is held fixed, the test loses almost all power: power at an eightfold preference is 0.0000 for the comma lines. So "not explained by reordering that respects word lengths" is **not** shown. EVA word length is also only a stand-in for written width.
4. A writer who chooses `m` because they are at the line end is untouched by this null. P18–19 already reports that message-free generators reproduce final-position signals.
5. 457 of 1039 B/3/S paragraph lines were excluded as uncertain. The comma lines partly replicate 
- Reply-ready summary: In Currier B, hand 3, Stars section (240 clean lines across 12 leaves), we reshuffled the words on each line under exact constraints: the first word stays in place, and every word keeps the first letter of the word that follows it, including across the line break. Under that model, the line-final EVA `m` excess remains well above even a twofold allowance (29 of 29 movable lines end in `m`; exact upper-tail p≈2×10⁻⁷). It also holds when leaving out any single leaf and when paragraph-opening lines are excluded. When the length of the word after `m` is also held fixed, too few lines can move to give a clear answer (5/5, p≈0.11 against twofold odds). So this rules out one specific word-reordering ("passive wrapping") explanation. It does not test whether line-final `m` is chosen deliberately because of the line position, and it says nothing about meaning.
- Next step: Build a position-aware message-free baseline and test it against the same exact counting method. For example, a copy-mutate or Markov generator that writes `m` according to the space left on the line, measured in glyph widths rather than EVA letter counts. Set the strata in advance: B/3/S and B/2/B, with A/1/H separate. The question is whether a mechanical rule based only on remaining line space reproduces the 29/29 result. Also gain power by pooling the clean and comma lines under the length gu
- Full audit: rounds/R124/verify/response_claude-opus.md

## Round 125 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 04:11:08 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R124 (can passive line wrapping explain terminal EVA `m`?), R32 (`m` is enriched at full line ends more than before `<->`), and R27/R45/R64/R101 (line-final `m` enrichment and how it competes with `r`/`l`). The new element is a width-dominance pair design, scored against a monotone width-gradient null. The proposal's own primary test was inconclusive, so this round does 
- Controls: Weak. Both scripts ran (exit_code=0, not timed out), and the three strata B/3/S, B/2/B and A/1/H were kept separate. Uncertain readings were excluded and audited: bracket, `?`, comma, `<->` and `<$>` lines were dropped. However:
(1) The pre-registered primary test had essentially no data and returned INCONCLUSIVE: 1, 2 and 1 discordant pairs, with power 0.0000.
(2) The counter-test's significant "expanded" result does not require the interior site to be wider. Under the unrestricted monotone width null it gives `unlimited_bound=1` (pairs) and `leaf_unlimited_bound=0.5`. So a cumulative-width e
- Caveats: - The 14/1 endpoint-`m` excess in B/3/S largely restates the known line-final `m` enrichment (R27/R32), because those pairs are not width-controlled. Only 1 discordant pair in B/3/S is strictly width-dominated.
- The leaf-level p-values assume leaves are independent and depend on the discordance pattern actually observed.
- The design was changed after the primary test failed: the expanded rule `b.j >= e.j` came from the challenger. Treat it as exploratory.
- At the leaf level the fixed-scale generator also shows some tension in the B/3/S interior control (`leaf_fixed_p=0.028`), which makes the "scale 5" generator itself questionable.
- Strata are small, and lines with commas or uncertain readings, about half of all lines, were excluded, which may bias the sample.
- No decoding claim is ma
- Reply-ready summary: We tested whether word-final EVA `m` at line ends is explained by how much estimated writing width has built up on the line. We compared each line-final word with a matched word inside the line that sits at least as far along in proxy width, within Currier B hand 3 Stars, B hand 2 Biological and A hand 1 Herbal separately. The strictly width-matched test had too few informative pairs to decide either way (1–2 per stratum, no statistical power). A looser design found endpoint-only `m` 14 times against 1 interior-only in B/3/S (fair-coin p≈0.0005). That beats a width gradient of one assumed steepness (p≈0.028), but it does not rule out a general "more width means more `m`" explanation (bound p=1). So this remains an open lead, not a finding, and it says nothing about meaning.
- Next step: Measure where each word actually ends on the page (x-coordinates from manuscript images for f103r–f116r, B/3/S) and repeat the matched comparison using real distance to the right margin instead of proxy width. Pre-register strict width dominance as the only primary test, with the exact-stem match kept as a required check.
- Full audit: rounds/R125/verify/response_claude-opus.md

## Round 129 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 05:05:04 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New question, close to earlier work. No earlier round tested whether a paragraph's first word reappears as a literal fragment in its own paragraph body more than in other paragraphs on the same page. I compared it with every round in the index, especially the paragraph-opening gallows rounds (R25, R37, R51, R62, R82, R83), the paragraph-boundary rounds (R26, R72, R81, R97), the copying and phraseb
- Controls: Adequate within one stratum, weak as a general result.
- **What was computed:** an exact shuffle expectation that moves openings between paragraphs on the same page, including versions holding the last letter or the word length fixed. Also matched opening swaps with exact sign-flip p-values per leaf, plus positive controls built by copying a stretch of the body, and by copying it with one changed letter, of the same length as the opening.
- **Stratification:** only B/3/S, the Currier B, Davis hand 3, Stars section material, had panels large enough. B/2/B and A/1/H had 0 primary panels.
- **Sel
- Caveats: - This is a null result inside one stratum. There is no evidence that openings point to their own paragraph body: the observed 25 is close to the shuffle expectation of 23.69. The ceiling statement applies only to the 98 clean B/3/S paragraphs.
- When uncertain material gets worst-case credit, the bound is about 0.57–0.60 and does not exclude a majority.
- The positive controls (copy_V 0.712 against real_V 0.292) only show that the method can detect literal copying. They are not a corpus-level message-free generator.
- The possible confound with the known `p/f` opening effect (R25, R83) is untested.
- The test covers literal, contiguous fragments only. It cannot test category markers, non-contiguous components or other transformed repetitions.
- Currier A and B/2/B could not be evaluated.
- Reply-ready summary: We tested whether the first word of a Voynich paragraph reappears as a literal fragment of its own paragraph body more than in other paragraphs on the same page. We used 98 clean paragraphs in Currier B, hand 3, Stars section. Only 25/98 openings met even a permissive fragment criterion, close to the 23.69 expected by shuffling openings among paragraphs on the same page (p≈0.37). Matched swaps showed no enrichment either (10 observed vs 10.0 expected). So within that material we see no sign of literal, paragraph-specific "index" openings. Once uncertain transcriptions are included, the bound is inconclusive, and the other strata had too few clean paragraphs to test.
- Next step: Rerun the B/3/S shuffle and matched-swap tests with an extra control. Hold the opening's initial glyph class fixed (gallows `p/f/k/t` vs non-gallows), or score fragments only after the opening's first glyph. That separates any self-identification signal from the known paragraph-opening `p/f` effect (R25, R83).
- Full audit: rounds/R129/verify/response_claude-opus.md

## Round 131 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 05:37:06 CT)

- Gate: exit=0 ran_ok=True
- Novelty: New design that extends our earlier k/t and copying rounds without repeating them. I compared it against R40, R57, R59, R69, R108, R117, R122 and R127, and against the PRIOR_WORK message-vs-generator / fabrication study (a message-free process reproduces 12/13 B-page measures) and P18–19. R40 asked whether *different* templates on one leaf share a k/t preference (REFUTED). R108 and R122 asked how 
- Controls: adequate for the narrow claim, weak for anything broader. The proposal computes an exact conditional runs distribution (validated exhaustively for n=4..8) against two nulls: a uniform redraw (shuffle) and a half-copy model. It adds a leaf-level e-value bound and reports Currier/hand/section strata separately. A strict clean-line sensitivity run and a transcription audit are included. Uncertain readings act as barriers. Gaps:
- The A/1/H reference has no informative chains, so there is no A comparison.
- No actual message-free generator (Timm–Schinner self-citation, Markov) was run through the 
- Caveats: - The main result is a null. In both B strata, k/t switching within a repeated frame is indistinguishable from a conditional shuffle (P_shuffle 0.13 to 0.90). Only a homogeneous, immediate, ≥50% copy of the selected frame is excluded.
- The counter-test shows that letting copy strength vary and breaking episodes at omitted visits or paragraph starts removes the leaf-robust rejection. Its leaf bound has almost no power, so this is inconclusive, not a refutation.
- The "excluded copy floor" percentages (15%, 8%) depend on the model and are not estimates of how much copying happened.
- Part of the counter's stdout (the CLEAN B/3/S and B/2/B results) was truncated by the orchestrator and is not relied on here.
- Only the first eligible occurrence per frame per line is used, and edge words are 
- Reply-ready summary: The question was whether the same word frame (e.g. `o_eedy`) in Currier B pages keeps its k-vs-t choice from line to line, as a simple copy-from-previous-occurrence process would predict. In Stars text (hand 3) and Biological text (hand 2), the number of k/t switches matched an exact shuffle (317 vs 330.3 expected; 176 vs 168.4). A model where each occurrence copies the previous k/t choice with at least 50% persistence was strongly rejected (exact P ≈ 6e-27 and 1e-20), and this held on clean lines only. A tougher counter-test that allows copy strength to vary and allows arbitrary dependence within a leaf could not reject at leaf level. So this narrows the space of simple copying models but does not exclude message-free generation in general, and it says nothing about meaning.
- Next step: Run a calibrated message-free generator (Timm–Schinner self-citation and an order-2 glyph Markov text) through the identical frame/runs pipeline, matched to B/3/S and B/2/B token counts. That shows whether such generators produce k/t persistence the manuscript lacks, which would turn this null into a discriminating constraint. Report the leaf-bound power alongside it.
- Full audit: rounds/R131/verify/response_claude-opus.md

## Round 136 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 06:50:39 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds on paragraph openings: R25, R37, R62 and R83 (`p/f` favoured over `k/t` in paragraph-opening lines) and R51 (refuted). It also builds on our paragraph- and line-ending rounds R81, R97, R101 and R124–R126 (terminal `m`; R126 was a duplicate). None of those compared the opening cue head to head against an exhaustively optimised dictionary of endings from the preceding line
- Controls: weak. Both scripts ran (exit 0, 1.52 s and 0.52 s; corpus unchanged). Currier language, Davis hand and section were kept separate. There is a leave-one-leaf-out check, a check of how paragraph tags were transcribed, a shuffle that keeps panel and line length, an order-2 Markov chain run backwards from the word end, an exact within-line gallows shuffle and a held-out line-width competitor. But the controls do not separate the hypothesis from simpler explanations:
- **The message-free gallows shuffle already produces the asymmetry.** Its expected S is 87.98 against a fixed V20 of 46, with Pr_S_g
- Caveats: - **One stratum only.** The asymmetry holds only in B/3/S. In B/2/B it reverses: the gap is negative on all 10 leaf deletions. In A/1/H it is a tie that depends on which leaves are included.
- **The proposer's own robustness bar is not met.** They required the result to survive the stricter transcription analysis. It does not: the strict gap of 1–2 turns non-positive when any of 6–8 of the 12 leaves is dropped.
- **Uncertain readings decide the sample size.** Requiring clean junctions with no uncertain spaces leaves only 177 of 1011 in B/3/S.
- **The fitted dictionary has no held-out test.** Removing that in-sample bias would help the opening rule, but it has not been measured.
- **The proposer's shuffle has a bug.** It never recomputes S, so its "fraction_oracle_ties_or_beats_S 0.0" only 
- Reply-ready summary: In Currier B, hand 3, Stars section (725 clean line junctions, 184 tagged paragraph breaks), the simple rule "next line starts with EVA `p/f`" scored 101 (true breaks minus false alarms). That beats the best possible dictionary of up to 20 word endings from the preceding line, which scored 46, and the gap stayed positive when any one of the 12 leaves was removed. However, a message-free within-line gallows shuffle already gives an expected score of about 88, far above 46. A short-preceding-line threshold scores higher still (158). The result also disappears on the transcription-clean subset and reverses in Currier B, hand 2, Biological. So this is a stratum-specific pattern in how paragraphs are marked, not evidence about the content or meaning of the text.
- Next step: Run a held-out comparison: fit the ending dictionary on other leaves and score it on the left-out leaf. In the same run, add the preceding-line width as a covariate (opening rule versus width alone versus width plus endings) for B/3/S, B/2/B and A/1/H. Also restrict to junctions where paragraph tags can be justified independently of initial gallows (indentation or extra spacing in the scans), to test whether the tags are circular.
- Full audit: rounds/R136/verify/response_claude-opus.md

## Round 139 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 07:30:01 CT)

- Gate: exit=0 ran_ok=True
- Novelty: extends PRIOR_WORK's "Fabrication study" (a message-free process reproduces 12/13 B-page measures) and the repo's open lead "comparative tests of several message-free generators … under one budget". The new element is a certified upper bound on how many recurring types a fixed-size spelling dictionary can cover. I compared it against our earlier rounds R20 and R30 (prefix–suffix coupling), R48 (st
- Controls: adequate as controls, but they show the result does not separate the manuscript from message-free text.
- **Positive controls pass.** A known 3-column slot table is fully recovered (W=U=N). A planted 4-component table is recovered by C4 and R4 and certified excluded under C3 and R3.
- **Strata are kept separate.** B/3/S, B/2/B and A/1/H are run independently. Lines with `[ ]`, `?` or `<->` are dropped.
- **Sensitivity checks are run.** Strict lines only, line-interior words only, and delete-one-leaf.
- **But every message-free surrogate behaves like the manuscript.**
  - Bigram-preserving spli
- Caveats: - **The excluded generator is very narrow.** It is a 3-column table with a column-specific budget of 3·ceil(cuberoot(2N)), which is only 27–33 entries. That budget is an arbitrary choice, so excluding it is unsurprising.
- **A small alternative architecture works.** A pooled inventory of at most 4 fragments per word, with 22–33 entries, covers at least 95% of recurring types in every stratum. The exclusion therefore depends on the architecture, not on compactness itself.
- **The test is non-diagnostic.** Splice and Markov surrogates show the same pattern of exclusion and feasibility. Nothing here bears on whether the text carries a message, or on the logographic or semasiographic angles.
- **Coverage is limited by the filters.**
  - Only types recurring on at least 2 leaves are counted, an
- Reply-ready summary: For Currier B hand 3 Stars (B/3/S), B hand 2 Biological (B/2/B) and A hand 1 Herbal (A/1/H) paragraph text, we computed integer-certified bounds. They show that a fixed 3-column slot table with 27–33 entries cannot spell 95% of the types that recur on at least two leaves (for example, at most 426 of the required 500 in B/3/S). The exclusion holds under strict-line and delete-one-leaf checks. However, the bound depends on the table design: a pooled inventory of 22–33 reusable fragments, with at most 4 per word, does cover them (515 of 526 in B/3/S). Bigram-preserving and conditional-Markov message-free surrogates show the same exclusion and feasibility pattern, so this limits how simple spelling generators can be built and says nothing about meaning or decipherment.
- Next step: Find the smallest pooled-fragment (R4) budget that reaches 95% coverage for each stratum. Compare it with 200 or more conditional-Markov and copy-mutate surrogates that are matched on token count and recurrence, and get an empirical p-value for whether the manuscript needs fewer or more fragments than message-free text.
- Full audit: rounds/R139/verify/response_claude-opus.md

## Round 141 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 08:00:32 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends our earlier round R41 (initial `q` × repeated characters × endings) and sits next to R59 and R69. Those two rounds asked whether the `q` preference transfers between `k` and `t` word families, and both were REFUTED. This round asks something different: within an exact remainder `R`, does `qo` go with `k` and bare `o` with `t`? It also adds a test that drops whichever ending family hel
- Controls: weak.
- **What works:** the main null is exact. It shuffles `k`/`t` only within cells that share panel, locus code, the previous word's last letter and the exact remainder. A leaf-reversal null is included, and both synthetic calibrations pass. Uncertain readings (`[ ]`, `?`) and `<->` lines are excluded.
- **The comparator explains the breadth.** The proposal's own common-odds model (one shared k-preference after `qo`) reproduces the observed spread across ending families: P = 0.239 in B/3/S and 0.117 in B/2/B. In B/3/S the counter-test also shows the test must pass once the total `qok` count
- Caveats: - **Leaf-level support is fragile.** At leaf level the result fails once lines containing commas (uncertain spaces) are removed: p = 0.16 and 0.10.
- **The breadth criterion is uninformative.** It is redundant given the total `qok` count in B/3/S, and the common-odds model reproduces the breadth in both B strata. The finding therefore reduces to a strong `q`–`k` association (Mantel-Haenszel odds ratio about 3.8 in B/3/S and 4.3 in B/2/B) that holds within matched remainders. It is consistent with one uniform spelling preference.
- **The cause is open.** Whether this is specific to `q` or comes from gallows position or depth in the word cannot be decided, because the X arm has almost no tokens.
- **Scope.** Only Currier B was tested (B/3/S and B/2/B). Currier A gives no information. Neighbo
- Reply-ready summary: We compared otherwise identical words in Currier B paragraph text, matched on remainder, page and the previous word's last letter. In Stars (hand 3) and Biological (hand 2), words with initial `q` take `k` rather than `t` far more often than chance: the Mantel-Haenszel odds ratio is about 3.8 (exact p ≈ 8e-18) and about 4.3 (p ≈ 6e-11). Removing the most helpful ending family still leaves p ≤ 6e-8. However, a single uniform "prefer `k` after `qo`" rule already reproduces how widely the effect spreads across ending families (P = 0.24 and 0.12). The leaf-level test also weakens once uncertain-space lines are dropped (p = 0.16 and 0.10). So this is a spelling constraint compatible with a simple generator, not evidence of meaning. Currier A has too few comparable words to test.
- Next step: Separate a `q`-specific rule from a position rule with more data. Pool all Currier B (keeping hand and section as cells) and widen the X arm to every non-`q` prefix before `o[kt]` (`do-`, `so-`, `cho-`, `yo-`, …). Then run the QX and XO exact and leaf tests alongside a Markov surrogate that conditions on the previous letter, one per hand. Report the attainable/support bounds before any p-values.
- Full audit: rounds/R141/verify/response_claude-opus.md

## Round 142 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 08:15:17 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier boundary-dependence rounds R31, R33, R53, R103 and R104, and prior item P9 (predicting the next word's first sign from the previous word's last sign). The new design elements are the within-word versus across-space comparison under exact panel × prefix conditioning, and the U control, which keeps only spaced pairs whose `l/r`-masked joined form never occurs. The question that w
- Controls: weak. Several controls were computed: exact margin-preserving conditional tests within each panel × prefix cell, the U segmentation control, exclusion of line-edge words, leaf-deletion sensitivity, an exact power calculation, and strict exclusion of uncertain readings ([..], ?, *, commas, <->). Currier/hand/section strata were kept separate (B/3/S, B/2/B, A/1/H). But the stronger message-free competitor (common odds ratio for joined and spaced) gave NO_INFORMATION in all three strata, so the hypothesis's central question was never tested. Most sites fall in uninformative cells, for example 27 
- Caveats: - The proposal's own pre-registered conjunction failed: B/2/B S is at the boundary (p=0.05, which is also its minimum attainable p) and B/2/B U cannot reach significance.
- The within-word (J) association is close to a known slot-grammar fact: `lK` occurs 116 times against 1 `rK`, i.e. `r` is almost never followed by a gallows inside a word. On its own it is not new.
- The spaced (S/U) effect is a specific case of the already-documented dependence of a word's first sign on the previous word's last sign.
- Informative data are sparse (3–10 leaves per stratum), and the Mantel–Haenszel odds ratios are often infinite because of zero cells.
- Currier A (A/1/H) has no informative cells, so nothing can be said about A.
- The counter-test's recovery of data from flagged lines produced no informati
- Reply-ready summary: In Currier B, hand 3, Stars section (B/3/S), the choice of EVA `l` versus `r` after `a/o` goes with whether the next sign is `k/t` or `a/o`. This holds inside words (exact conditional p≈3.4e-07) and across a space (p≈5.6e-05). It also holds after removing pairs whose joined form occurs anywhere (p≈0.0006), after excluding line-edge words (p≈0.0004 and 0.0026), and after dropping any single leaf (8/0 leaves in the same direction). It replicates within words in B/2/B but not convincingly across spaces (p=0.05 and 0.15, underpowered), there was no usable data in Currier A, and the pre-registered conjunction failed. The decisive test, whether a single message-free rule of equal strength inside words and across spaces is enough, had no informative cells, so it remains open; this is a statistical constraint, not a reading.
- Next step: Make the common-odds-ratio test informative. Pool panels within each stratum and condition on prefix only, using P ∈ {a, o, longer} × quire as the cells. Then test joined versus spaced association strength in B/3/S and B/2/B, and compare against a copy-mutate surrogate and an order-2 character Markov surrogate that reset at spaces.
- Full audit: rounds/R142/verify/response_claude-opus.md

## Round 150 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 10:23:51 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends our earlier terminal-`m` rounds R27, R45, R101 and R125 (all PARTIAL), and steers clear of the dead ends R29, R64 and R126. What is new is the recto–verso layout of the effect within each leaf: it takes the weaker face of every leaf and then drops one whole leaf. I also compared it with R144 (recto–verso drawing breaks, REFUTED), R70 "FACES" and R72 "PAGE-BREAK" (layout within a leaf 
- Controls: adequate for the narrow claim, weak for anything beyond it.
- **What is adequate:** The baseline is an exact word-placement shuffle matched on word length and line type. Three tighter versions also pass: a twofold built-in odds for line endings, matching the second-to-last letter, and same-line exchanges. A test that allows any dependence between leaves is reported, and the power under the planted alternative is computed. Currier A/B, hand and section are kept separate. Lines with uncertain readings, drawing gaps, commas (uncertain spaces) or nonstandard characters are dropped entirely.
- **Wh
- Caveats: - **All one quire:** The primary result comes from 10 leaves (f103–f108, f111–f114) in a single quire. Two of those leaves (f103, f113) contribute zero.
- **Half the lines are dropped:** About half of the B/3/S paragraph lines are excluded because they contain commas (uncertain spaces). If comma-bearing lines behave differently at line end, the selection could matter.
- **The dependence-robust test is fragile:** It passes only at odds 1 (0.0095). With a twofold built-in line-end preference it rises to 0.068. Matched on second-to-last letter or restricted to the same line, it is 0.20–0.25.
- **The challenge explains everything:** A position rule applied uniformly to each face, with no message, reproduces the whole pattern. Recto–verso pairing adds no information. So the result constrains on
- Reply-ready summary: In Currier B, Davis hand 3, Stars section (10 leaves with clean text on both faces, all in one quire), the known excess of words ending in EVA `m` at line ends shows up on both the recto and the verso of several leaves. It is not confined to one face per leaf. Taking the weaker face of each leaf gives a sum of 30, against an upper-bound mean of 11.6 under a length-matched word shuffle; the worst-case leave-one-leaf-out p is about 2e-8, and a test allowing any dependence between leaves gives p≈0.0095. However, a message-free model in which each face (recto or verso) carries one shared line-end preference reproduces this completely (p≈0.93), and the actual recto–verso pairings add nothing (p≈0.21). So this shows the constraint is spread evenly across the leaves, not that it carries any message, and no reading is implied.
- Next step: Re-run the per-leaf bilateral test with the comma-bearing lines included, treating ',' both as a word break and as a non-break. Also run it on B/3/S leaves outside quire 20, if any have both faces in the same stratum. That tests whether excluding half the lines, and having only one quire, drive the result.
- Full audit: rounds/R150/verify/response_claude-opus.md

## Round 152 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 13:02:25 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends PRIOR_WORK P9 ("predict next initial from previous final": predictive gain, no meaning) and our rounds on final-to-initial dependence and word order: R15, R31, R33, R43, R65 and R73. It also touches R56, R110 and R143. I checked against every round in the index. The question itself is not new: word-boundary glyph transitions depend on neighbours and have a direction. What is new is the des
- Controls: Adequate for a narrow claim, weak for a strong one.
- Both scripts ran cleanly (exit 0, 0.49 s and 0.46 s), and the counter-test reproduced the reference counts exactly.
- Several nulls were actually computed: a reversible binomial null, a whole-leaf block-flip null, a within-key positional shuffle (199 permutations) and a conditional directional message-free generator.
- Uncertain readings were excluded: lines with [ ], ? or <-> were dropped, with commas tested both ways.
- Every Currier/hand/section cell is reported separately.
- The weaknesses:
  - The message-free directional generator bui
- Caveats: 1. **The effect fits a message-free process.** A directional final→initial transition rule with no message predicts most of the wins (34.35 expected against 40 observed). The excess over that generator is modest (two-sided p = 0.033) and was not corrected for multiple tests. This is a boundary-construction constraint, not evidence of syntax or meaning.
2. **The result depends on the transcription choice.** In the strict transcription (lines with commas excluded: 299 of 745 B/2/B lines), the joint position-plus-lexical null survives at some relative cuts (worst p_fair 0.36 on n = 8), partly because there is too little data. The comma-break versions do survive every cut.
3. **Only one cell carries it.** Only B/2/B (Biological, hand 2) shows significant transfer, from the B/3/S (Stars, hand 3
- Reply-ready summary: In Currier B, Davis hand 2, Biological section (B/2/B), we took lines where the same word repeats at least 3 positions apart and reversed the words between the repeats, keeping the endpoints fixed. A word-final→word-initial transition table trained only on hand 3 Stars lines (shared leaves excluded) preferred the recorded order in 40 lines and the reversed order in 4. That beats a fair-reversal null (p≈8.5e-9), whole-leaf sign flips (p≈0.002) and a positional shuffle (p=0.005). However, a message-free directional transition generator already predicts about 34 of the 44 wins, and a stricter cut-wise positional counter-test cannot exclude a positional explanation in the strict transcription. Currier A cells show no significant transfer. We read this as a directional boundary-construction regularity in one B cell, compatible with message-free production, and not as evidence about meaning.
- Next step: Pre-register a held-out test in a second Currier B cell with more data, for example B/3/S as the target with the table trained on B/2/B and shared leaves excluded. Compare the observed wins against a fitted message-free generator that combines a position gradient with the directional boundary table and has enough data to pass the attainability check at every relative cut. Treat any excess over that generator as the only reportable signal.
- Full audit: rounds/R152/verify/response_claude-opus.md

## Round 159 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 16:27:39 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends R124 (passive line wrapping, PARTIAL), R149 (character-width model, REFUTED) and PRIOR_WORK P9 (previous-final to next-initial transitions). What is new is a conditional exchange null that keeps word positions fixed and preserves each position's length-pair and boundary-glyph tables. I also compared it with R47 (VERIFIED, line breaks create a local effect), R83 (physical line vs gallows), 
- Controls: Adequate for the narrow claim, weak for the inference about what causes it.
- **What is adequate:** Lines are grouped by Currier/hand/section cell, then by folio, paragraph-opening status and word count. Lines with uncertain readings or `<->` gaps are excluded. Commas are tested three ways (as word breaks, joined, dropped). There are leaf-deletion checks and separate results for B/2/B and A/1/H.
- **Capacity null estimated honestly:** The counter-test estimates the line-capacity spread on held-out pilot leaves.
- **Circularity in the capacity null:** The page mean capacity `mu` is computed fro
- Caveats: 1. **Generic page width is enough.** The tighter-than-local-null spread in B/3/S and B/2/B is fully reproduced by a message-free line-capacity null that only knows how long lines are allowed to be ("blind", p=0.305), and also by the overflow version (p=0.375). The far-interior compensation signal (coupled pFar=0.03) disappears under both capacity nulls. So the "nonlocal compensation beyond layout" reading is not supported; ordinary page width is a sufficient explanation.
2. **The specific overflow mechanism fits worse.** The observed covariance with the next line's first-word width is higher than the overflow null predicts (pCov_high=0.015). So a generic capacity limit explains the data, but the "word didn't fit, so it wrapped" model is not confirmed.
3. **Small and sticky subsets.** With 
- Reply-ready summary: In Currier B, hand 3, Stars paragraphs (B/3/S), we compared paragraph lines on the same folio with the same word count. Their total EVA lengths vary less (D=9.00) than under an exchange null that keeps each word position's length and boundary-glyph tables fixed (D≈13.46, p=0.005 from 199 runs). The same holds with commas joined and in B/2/B, but not in A/1/H (p=0.095, low mobility). However, a message-free null that only adds a line-capacity limit, calibrated on held-out leaves, reproduces the observed spread (D_null 8.66 vs observed 8.47, p=0.31). So the simplest reading is that the writing area fixed how long lines could be, not that distant parts of a line compensate for each other. We make no claim about meaning.
- Next step: Swap EVA counts for widths measured from the page scans for B/3/S and B/2/B lines, and fit `mu` on held-out leaves only. Then rerun the blind and overflow capacity nulls with lines grouped by whether their right edge is at the margin or next to a drawing, and check whether any spread remains beyond what the capacity limit predicts.
- Full audit: rounds/R159/verify/response_claude-opus.md

## Round 169 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-19 20:58:02 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends R40 (REFUTED) and R57 (PARTIAL) on the EVA `k`/`t` distinction, and R107 and R139 on how much of the word inventory comes from combining components. Its new elements are an exact minimum-cost-flow lower bound on `XokY`/`XotY` twin spellings (words that differ only in `k` versus `t`) and a margin-preserving shuffle. I compared it against the full index R23–R168, especially R40, R57, R107, R
- Controls: Adequate for the shuffle comparison, weak for the stated decision rule.
- **Decision rule.** The pre-registered rule "2M ≥ O" cannot tell the hypotheses apart. In the counter-test, a 100% deliberate `k`/`t` paradigm built on the B/3/S stems also scores SUPPORT (PC1, M/O=0.661). An 80% deliberate paradigm lands right at the threshold (PC2, M/O=0.459).
- **Prefix bottleneck.** Most of M is forced by the near-two-row prefix inventory {∅, q}, which carries 92.9% of the pairs. The {∅, q} bound alone already gives 75–76 of the 82.
- **Shuffle tests.** These do discriminate. They flag a synthetic par
- Caveats: - The "SUPPORT" label from 2M ≥ O is not evidence of crowding over a deliberate paradigm, because both pass that threshold.
- The informative result is a negative one. Observed `k`/`t` twinning matches margin-preserving nulls in every tested cell, and paradigm-like excess is detectable in principle (PC3).
- That null is conditional on the chosen `XoGY` segmentation and on fixed prefix and suffix totals. It cannot rule out a paradigm whose structure lives in those totals.
- When the split is not anchored on `o`, M/O falls to 0.378, so the "unavoidable" fraction depends on how words are segmented.
- Secondary cells are small (O between 1 and 56).
- Type-level only; nothing here bears on meaning.
- Reply-ready summary: In clean Currier B, hand 3, Stars-section paragraph text, 98 spelling pairs differ only in `k` versus `t` after `o`, such as `qokeedy`/`qoteedy`. An exact optimisation shows at least 82 such pairs must appear given the observed prefix and suffix totals. Margin-preserving shuffles reproduce the observed count (mean 97.9, p≈0.54), and the token-level coupling between the two forms is about zero (r=0.03, p=0.46). So in this cell, `k`/`t` twin spellings are no more common than the component inventories alone produce. However, a counter-test showed that the "unavoidable fraction" by itself cannot separate this from a deliberate `k`/`t` paradigm, so the result is a constraint on such paradigms, not evidence of how the text was made.
- Next step: Drop the 2M ≥ O rule. Pre-register the margin-preserving shuffle as the test instead, calibrate it against the PC2/PC3 positive controls to estimate statistical power, and rerun it with alternative segmentations (including splits not anchored on `o`) and with the {∅, q} prefixes analysed separately, per Currier/hand/section cell.
- Full audit: rounds/R169/verify/response_claude-opus.md

## Round 182 - PARTIAL_LEAD (proposer Gemini 4 Neon (agy), 2026-12-20 01:07:37 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier drawing-gap rounds R86 and R87 (both PARTIAL) and the approved post-`<->` initial-gallows lead. The new question is narrower: among non-gallows words right after a gap, are `q`-initial words depleted? I compared it with:
- R86–R91 and R144 (drawing gaps; R88, R89, R91 and R144 were REFUTED);
- R38, R147, R169 and R171 (`q`/`qo` and prefix choice);
- R94 and R95 (line-initial ga
- Controls: weak. Both scripts ran cleanly (exit 0, no timeout, 5.73 s and 2.65 s). The proposal's controls are wide, but they all share one assumption: any non-gallows word slot in the line could equally have followed the gap. The counter-test's MASK and CTX nulls remove that assumption. They keep every word in place and move only the gap positions, between lines with the same word and gap counts and the same `$L/$H/$I` cell. Under these nulls the expected count falls from 21.6 to 10.6 (MASK) and 8.2 (CTX). So about half of the apparent deficit comes from where gaps fall in the line, not from the gap its
- Caveats: - The proposal's strong p-values depend on the within-line null, which ignores where gaps fall in a line.
- Its leaf sign test was miscalibrated. Recalibrated, it gives p≈1.1e-4, still under the same null.
- About 6.4 kB of the proposal's stdout was truncated, so the A/1/H mechanism results and part of the B surrogates cannot be checked.
- The result rests on 5 `q` words, all in one cell (A/1/H). Clean lines: 259 of 337; 65 were dropped for uncertain readings and 13 as malformed.
- The direction is not consistent across B sections: Biological (B/2/B) is depleted, Herbal (B/2/H) is enriched, and the difference is exploratory (p≈0.022).
- No glyph widths or drawing clearance were measured, so physical-layout explanations are untested.
- Nothing here bears on meaning.
- Reply-ready summary: In Currier A, Davis hand 1, Herbal pages, only 5 of 315 non-gallows words right after a `<->` drawing gap start with `q`. Shuffling words within each line predicts about 21.6. But a stricter null that keeps every word in place and only moves the gap positions between comparable lines predicts about 10.6 (p≈0.019). Also matching the preceding word's ending predicts about 8.2 (p≈0.07), and both of these tests have low power. In Currier B the pattern is not consistent: hand 2 Biological pages show a deficit, while hand 2 Herbal pages show an excess. So this is a position-dependent lead in one hand and section, not an established gap effect, and it says nothing about meaning.
- Next step: Pool all clean gap lines regardless of `$L/$H/$I`, while keeping the counter-test's gap reassignment inside each cell. Run the counter-test's MASK/CTX exact null on that pool, with a pre-registered one-sided test (multiplier < 0.5, α=0.005). Also add a position-matched control: lines with no gap, given pseudo-gaps at the same word columns. That shows whether the remaining `q` deficit is a column-position effect or specific to gaps.
- Full audit: rounds/R182/verify/response_claude-opus.md

## Round 185 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 02:07:00 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R86–R91, R144 and R182, and the segmentation rounds R118–R122. I also compared it against R89 (REFUTED, post-gap gallows deficit), R94 and R95 (REFUTED, gallows detachability and avoidance), R151, R154 and R155 (REFUTED, split and compound labels) and R184 (DUP). The gallows half of the statistic (G=0) repeats the known post-`<->` deficit, which is already in Thiago's ap
- Controls: weak. Both scripts ran (exit 0, 0.46 s and 6.78 s). The proposal's composite worst-case test mostly re-tests the gallows deficit:
- **The CUT arm is a strawman.** It expects 42.24 gallows-initial words where ordinary spaces expect 10.44, so the adaptive null almost never uses it.
- **J adds little on its own.** The J-only test gives p=0.1028.
- **The 116 gaps are not independent.** Taking one gap per leaf widens the gallows-free-cut mixture to a median p of 0.0535.
- **Attrition is high.** Matching kept 116 of 200 gaps (73 lost for cut support, 11 for space support).
- **The likely real altern
- Caveats: - **Part of J is built in.** The junction dictionary is made from word-internal seams, so "100% internal cut" models score a high J by construction. Rejecting them confirms that gaps are not *mostly* cuts. It does not rule out a small fraction of splits.
- **Uncertain commas distort the SPACE arm.** Spaces marked with an uncertain `,` have a much higher J (70.2% vs 39.2% for certain `.`), which inflates the proposal's SPACE arm.
- **J looks like a line break, but only in one cell.** Post-gap J matches the line-end × mid-line-word baseline (25.5% vs 25.6%), not ordinary spaces (32.6%). That is consistent with a gap acting like a line break, but it holds only in A/1/H.
- **The other cells are thin.** B/2/B, B/2/H, B/3/H and B/5/H all have G=0, but only 2–7 leaves each, so they are descriptiv
- Reply-ready summary: We looked at 200 clean mid-line drawing gaps (`<->`) in Currier A, hand 1, Herbal pages, spread over 39 leaves. None of the words after a gap starts with a gallows letter (k, t, p, f), where ordinary spaces would predict about 16. The four characters across a gap also look much less like the inside of a word than artificial word cuts do: 25.5% of gaps vs 81–95% for the cut models. Instead they match a "line-end word followed by a mid-line word" baseline (25.6%). So most gaps behave like word or line boundaries, not like words broken in two. But the combined test mostly re-detects the known gallows deficit. A small rate of word-splitting (~9%) cannot be ruled out, because the test catches it only about 34–36% of the time. Other sections, hands and the B language are too small to say anything.
- Next step: Pre-register a line-break-equivalence test across leaves. Compare post-gap junctions with real line-end → next-line-start junctions in the same cell, matched on line word count and on how the previous word ends. Use only certain `.` spaces. Size the sample for at least 80% power against a 10% split rate, and run it in A/1/H and also B/2/B, which pool across leaves best.
- Full audit: rounds/R185/verify/response_claude-opus.md

## Round 186 - PARTIAL_LEAD (proposer Gemini 4 Neon (agy), 2026-12-20 02:32:25 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends PRIOR_WORK S146 (sign height vs free space above) and our own opening-line and line-1 rounds: R51, R62 (PARTIAL), R82, R136 and R181. I also compared against R47, R92, R138, R182 and R185. No earlier round in the index ran a leave-one-leaf-out word-register score with paragraph-, page- and gallows-density-clustered permutations plus paired controls that remove `sh` and gallows. So this is 
- Controls: weak. The controls were broad, but the proposal's own pre-registered calibration gate failed. The S146 height surrogate (G1) gave a 26.7% false-positive rate at a 0.05 test level, above the 13.5% limit, so the proposal's own verdict was INCONCLUSIVE. In the counter-test's matched design, the word-level representations with gallows words dropped (M2, FOLD) have almost no power: power3 is 0.000 and 0.167. The representation that does survive (STRIP: gallows removed, `sh` folded to `ch`) collapses once the matched pairs must also share their first and last glyphs (EDGE matching). It also fails to
- Caveats: - **Calibration failed.** The proposal's p-values cannot be read at face value, because its height surrogate (G1) produces false positives at about twice the allowed rate.
- **What survives the matched design is narrow.** Only the STRIP representation survives, and only in Currier B (B/3/S and B/2/B). In B/2/B its power is just 0.133, so the "hit" there is not informative.
- **The effect appears to be about word edges.** Matching pairs on their first and last glyph removes it (STRIP EDGE D=+0.0050, p=0.41). So the residual looks like a shift in word-start/word-end composition on the opening line, not a distinct word register.
- **Height-independence is not established.** The matched designs that test it directly have essentially no power (M2 power3=0.000, FOLD power3=0.167).
- **Paragraph-
- Reply-ready summary: In Currier B, Davis hand 3, the Stars section (B/3/S), interior words of a paragraph's first line favour forms like `shedy` and `dar` over `chey` and `chol`. A leave-one-leaf-out score shows this (D=+0.216, permutation p≈0.002), but our own calibration check failed: the height surrogate had a 26.7% false-positive rate at a 0.05 test level. A paired counter-test (same paragraph, same half-line, same length) keeps a residual effect only after gallows are stripped and `sh` is folded to `ch` (B/3/S D=+0.120, p=0.005, power 0.90). That residual disappears when the pairs must also share their first and last glyphs, and it does not replicate in Currier A, hand 1, Herbal (A/1/H). So at most the opening line shows a word-start/word-end shift in Currier B; this is a statistical pattern, not evidence of meaning or a distinct vocabulary.
- Next step: Pre-register a test of first- and last-glyph distributions alone (STRIP representation, matched within paragraph, half-line and length) in B/3/S. Run it with a recalibrated height surrogate whose false-positive rate is at or below 0.05, and replicate it in B/2/B and in the paragraphs the counter-test marked as orphans.
- Full audit: rounds/R186/verify/response_claude-opus.md

## Round 187 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 02:55:59 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends prior item P9 (predicting the next word's first character from the previous word's last character) and S127, plus our earlier rounds R65, R167, R175 and R179. The new part is the design: a word sequence that starts and ends with the same word, compared with its exact reversal. That reversal keeps every unordered pair of neighbouring words, so it is a sharper test than shuffling words.
- Controls: Weak. The proposal's two nulls (random orientation and the position-aware weighting) both fail to predict a direction. They show the effect is real but not that it goes beyond known mechanisms. The counter-test added text generators that carry no message, and these reproduce most of the effect:
- A word-by-word generator that only copies P9's boundary preferences (M1).
- A character-level Markov generator that knows no words (M2).
- A copy-and-mutate generator guided by boundary preferences (M3b).

All three pass all three of the proposal's significance tests in 40 out of 40 runs. The calibrat
- Caveats: - A character-level Markov generator that knows no words gets 0.83 accuracy. So "the recorded orientation is recoverable" does not tell a meaningful text apart from text produced with no message.
- The only excess over P9 is borderline. It is p≈0.026 in one direction and p≈0.069 in the other, the generators were run only 40 times each, and nothing was corrected for multiple tests.
- In B/2/B the signal is mostly the `y`→`q` junction: one cell alone wins 33 of 34 decided sequences. In B/3/S it survives without `q` (24/26). That asymmetry between the two B cells is not explained.
- Currier A is weak in A/1/H and has few leaves in A/1/P (5).
- The generators produce different numbers of scored sequences from the real text (49.5 to 377 against 63), so their pass rates are not directly comparab
- Reply-ready summary: We took lines that start and end with the same word (X … X), which in clean Currier B text gives 63 to 64 scored cases per cell. Boundary-letter statistics learned from a different scribal hand and section chose the recorded order over its reversal about 89–91% of the time, against 50% for any model where word order is reversible. But generators that carry no message and only copy the known last-letter → first-letter preferences, including a character-level Markov chain, reach about 75–83% and pass the same tests. The excess over a calibrated version of that boundary effect is borderline (p≈0.03 and 0.07). So this mostly confirms that the junction between words has a direction (largely `y`→`q` in B/2/B), not a new structure, and it is weak in Currier A.
- Next step: Make the comparison with the P9 generator the main test. Fit the generator inside each cell, leaving out the leaf being tested, and run at least 200 replicates matched on the number of scored sequences. Pre-register one test for B/3/S with `q` removed and one for B/2/B, and check whether the excess of about 0.07–0.09 over P9 survives, with a Holm correction across cells.
- Full audit: rounds/R187/verify/response_claude-opus.md

## Round 191 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 04:21:23 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R187 (PARTIAL; `y→q` drove orientation recovery in Biological text), R65 (PARTIAL; transition preferences) and R104 (PARTIAL; preceding `-y`), and extends PRIOR_WORK item P9 (predicting a word's first glyph from the previous word's last glyph). I also compared it with R109, R133, R142, R171 (REFUTED; `q`→`k`/`t` selectivity) and R183 (REFUTED; section-specific spelling).
- Controls: weak.
- **What is adequate:** the exact conditional hypergeometric test cancels any shared boundary weights. Three shared-transition Markov surrogates (M1, M2, M3) show the test's false-positive rate is about right. The counter-test adds a leaf-level permutation, a no-`y` control, and separate results for every Currier/hand/section cell. Uncertain readings (`[..]`, `?`, `<->`, commas) are excluded.
- **What is weak:**
  - The pre-registered primary test does not reach its own support criterion.
  - Matching on the two-character endings of the preceding words (`-dy`/`-ey`/`-oy`) wipes out the c
- Caveats: - The primary test has only about 31% power to detect a doubling of the odds, so a null result cannot be read as "no difference."
- Local-clean significance (p2 = 0.014) comes from a filter not specified in advance, and a single test p of 0.014 would not survive correction for the roughly 30 tests run across both scripts.
- The Markov surrogates were run only against the clean primary, not the local-clean version.
- Adjacent word pairs carry most of the effect (`dist==1` gives exc = +3.93 against +0.78 for `dist>=2`). Matching on two-character endings removes the clean effect, so a difference in the mix of `-dy`/`-ey` endings could explain it.
- Hand 2 versus hand 3 cannot be separated from Biological versus Stars. Within hand 2, the Herbal comparison is extreme (OR = 13.6) but based on on
- Reply-ready summary: In paragraph lines of Currier B, we tested whether a `q`-initial word follows a `y`-final word more strongly in Biological text (hand 2) than in Stars text (hand 3). We swapped matched words within the same line, which keeps every word ending fixed. Biological won 76 of 84 informative pairs and Stars 82 of 100, giving a conditional odds ratio of 2.29 with a 95% CI of 0.89–6.40 (p = 0.09, two-sided). The pre-registered test therefore does not establish the difference. A broader line filter, chosen after the fact, gives an odds ratio of 2.4 (CI 1.17–5.19), but message-free Markov surrogates with one shared transition table match the clean result about 7–8% of the time. Matching on the two-letter endings `-dy`/`-ey` removes the clean effect. We report this as an unresolved lead, not a finding, and make no claim about meaning.
- Next step: Pre-register the local-clean filter with matching on two-character endings (`-dy`/`-ey`/`-oy`) as the primary design. Run the shared M2/M3 Markov surrogates and the leaf permutation on that same filter. Add a same-hand comparison, B/2/B against B/2/H plus B/2/T, as the co-primary test. Fix the stopping and multiplicity rules before running.
- Full audit: rounds/R191/verify/response_claude-opus.md

## Round 195 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 05:42:01 CT)

- Gate: exit=0 ran_ok=True
- Novelty: This extends R124 (passive line wrapping, PARTIAL) and the post-`<->` gallows series R86–R91 and R182, plus PRIOR_WORK P9. I also compared it against R94, R95, R144, R149, R169, R181 and R185. The new element is the layout-preserving permutation design: it reorders the words after the gap, keeps their total width fixed, and bounds what wrapping alone could produce. The deficit itself is not new: i
- Controls: weak. The proposal's own primary test produced no data. In the counter-test that rescued it, the result changes with the assumed glyph widths, the exact-P9 condition has n=2, and the sham machinery misfires in B/3/S. The proposal fixed its primary cell (A/1/H) in advance and kept Currier A/B, hand and section separate. It excluded uncertain readings, comma breaks, paragraph-opening lines and lines with other markup. Sham boundaries and a one-per-leaf sensitivity check were computed.
- **Primary test:** in A/1/H, 45 gap blocks survived the filters, but none gave an informative comparison. The p
- Caveats: - Most of the evidence comes from one cell: A/1/H has 222 clean-window gaps; every other cell has 32 or fewer, and B/3/S has none.
- Over 140 informative-comparison p-values, eight width/weight variants and two windows were tested, with no multiplicity correction.
- The W1>W2 width difference expected from overflow is only marginal (p≈0.054). The wrapping simulator's internals were cut from the logged stdout, so I can only partly audit it.
- New descriptive detail, not pre-registered: in A/1/H the first word after the gap is enriched in words with the gallows in the second unit (28% vs 14–16%). Words with an initial benched gallows are depleted there (3.2% vs 10.4% interior). This looks like a word-form shift rather than gallows simply being absent. It overlaps R182 and R169 and was not te
- Reply-ready summary: In Currier A, Davis hand 1 herbal pages, none of the 222 clean first words after a mid-line drawing gap starts with a bare k/t/p/f. For the second word after the gap it is 13/139, and for ordinary line-interior words it is 7.3%. A simple passive-wrapping simulation predicts about 7.5% for that first word, and gallows-initial words are not wider than other words. So "the word was too wide to fit" does not easily explain the deficit. Our planned layout-preserving permutation test, however, had too few usable blocks to reach a decision (UNRESOLVED), and the rescued versions depend on assumed glyph widths. We treat this as an open constraint, not an established mechanism.
- Next step: Pre-register one test for A/1/H. For each first word after a gap, use a per-line simulator that keeps the gap's position and reorders words while preserving bigram transitions, with real glyph widths measured from page scans of a few f-leaves. Compare the observed shift away from bare initial gallows (toward gallows in the second unit, and away from initial benched gallows) against the same simulator run at sham positions in B/3/S. Report one p-value per pre-specified class.
- Full audit: rounds/R195/verify/response_claude-opus.md

## Round 197 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 06:18:21 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R124 (passive wrapping, PARTIAL), R149 (character-width model, REFUTED) and R195 (gap reallocation, PARTIAL, whose permutation test had too few informative comparisons). It also extends PRIOR_WORK P9. I also compared it with R86, R87, R88, R89, R94, R95, R144, R181, R182 and R186, which are all earlier post-`<->` or drawing-gap rounds. The post-`<->` gallows deficit itse
- Controls: weak. Several controls were actually computed and reported:
- internal-gallows negative control;
- three width proxies;
- single-gap lines;
- same preceding final;
- comma splits;
- the challenger's tests: dropping line-boundary positions, a right tie-break, min-aggregation per leaf, empirical leave-one-leaf-out (LOLO) gap geometry, and five Monte Carlo message-free surrogates (passive wrap, leaf-clustered wrap, word shuffle and two P9 Markov chains);
- a full onset-class specificity battery;
- an audit of the excluded lines.

Uncertain readings are excluded, and Currier, hand and section cell
- Caveats: 1. The tipping Γ depends heavily on the design. It is about 3.1 in the primary analysis, about 1.9 once line-boundary targets are dropped, and only 1.125 when restricted to two-alternative interior sets, where the test has no power (floor 0.097). Placement varies strongly by position in the line (3.5% at the left edge, 30% at the right edge), and 10 of the 23 sets have only one alternative. So the headline Γ ≈ 3 is not a robust constant.
2. The leaf-level bound is not proven valid under the selection conditioning.
3. The data are re-tested in the same sample: the same 15 A/1/H leaves that motivated the hypothesis.
4. Γ = 1.0 shows mild depletion for other "heavy" onsets too: qo- (p = 0.017) and benched cKh (p = 0.033). The internal-gallows control is clean, so the effect is specific to ons
- Reply-ready summary: We re-tested the post-`<->` bare-gallows deficit in Currier A, hand 1, Herbal (ZL3b-n). This time the word order stayed fixed and only the gap position was reallocated among neighbouring words. In 141 clean lines with 172 gaps, 0 gaps were followed by a bare k/t/p/f-initial word. Passive-wrapping, word-shuffle and P9-Markov surrogates expected about 9 to 15 such words, and none of 200 replicates produced 0. Under a width-proportional placement model, explaining the deficit would require the neighbouring words to be favoured by a factor of about 1.9 to 4.4 (about 3.1 in the primary analysis), depending on how line edges and gap geometry are handled. Words with gallows only inside them are not depleted. This is a statistical constraint on passive-placement explanations in one well-sampled hand and section, not evidence about content.
- Next step: Replace the `max(old,p)` leaf bound with an exact randomization test that conditions on the full gap configuration of each line. Stratify gap positions by line zone (left edge, middle, right edge) in that test. Then pre-register and run it with A/1/H relaxed (non-opening, locally clean) lines as the discovery set and B/2/H and B/2/B as held-out replication strata, reporting achievable power before looking at the hit counts.
- Full audit: rounds/R197/verify/response_claude-opus.md

## Round 199 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 06:54:51 CT)

- Gate: exit=0 ran_ok=True
- Novelty: extends our earlier rounds R182, R195 and R197, plus PRIOR_WORK P9. The approved Thiago/@BTTP1605 lead already reports a post-`<->` gallows deficit of 2/683. I also compared this round with R86–R91 (R89 REFUTED: "Is the post-gap gallows deficit…") and R144 (REFUTED). It is not a duplicate. No earlier round controlled for the onset classes (`o`, `y`, `q`, `ch/sh`) and for the words carrying `k` or 
- Controls: weak. The proposal's own exact test is stratified (A/1/H, B/2/H and B/2/B, never pooled) and has a within-line shuffle baseline. But that test is uninformative, and it reports a power of 0 against its own alternative. Only the challenger's unblocked conditional logistic regression (CLR) found a penalty that survives the controls. That design came after the results were seen, its bootstrap has only 200 reps, and its p-value sits at the floor of what that bootstrap can show. Its plug-in and its bootstrap p-values also disagree in B/2/H.
- Caveats: - The decision rule stated in advance gives UNRESOLVED everywhere. Its 8 fixed margins per block of 10 gaps leave almost no possible placements, so the result is an artifact of the blocking, not evidence either way.
- The positive result rests on a post-hoc CLR. With B=200 the smallest possible bootstrap p is 1/201 ≈ 0.005, which is exactly what A/1/H gets. In B/2/H the bootstrap p passes but the plug-in p (0.133) and the count-based bootstrap p (0.139) do not. The asymptotic tests are also unreliable when T=0, because the estimate sits on the boundary.
- The design can only ever see zero observed hits, so it cannot separate "strictly forbidden" from "penalised".
- The best-supported cell is A/1/H, which is also the cell earlier rounds examined most, so it is not a fresh holdout.
- `q`-ini
- Reply-ready summary: In ZL3b-n.txt, none of the 401 / 82 / 47 drawing gaps (`<->`) in the A/1/Herbal, B/2/Herbal and B/2/Biological cells is followed by a word starting with `k` or `t`. Our pre-registered exact test had essentially no statistical power and came out unresolved. A post-hoc conditional-logistic check that also controls for which words contain `k`/`t`, for `o`/`y`/`q`/`ch`/`sh` starts, for a preceding `-y` and for word width still expected about 4.0 such words in A/1/Herbal (bootstrap p≈0.005, at the floor of 200 resamples). The B-language results were weaker or not significant. This is a placement constraint worth testing further, not a statement about what the text means.
- Next step: Pre-register the unblocked CLR before looking at the outcome, using ≥2000 bootstrap reps. Test it on cells not yet used (e.g. B/5/H, B/3/S). Add a joint `q`+`k`/`t` onset term to check whether the deficit is specific to gallows or part of a general avoidance of certain word starts after a gap.
- Full audit: rounds/R199/verify/response_claude-opus.md

## Round 201 - PARTIAL_LEAD (proposer GPT-6.3 Astra (codex), 2026-12-20 07:30:06 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier rounds R197 (gap placement randomised within lines) and R199 (competing onset preferences, underpowered). It also extends the drawing-gap / post-`<->` gallows family: R86, R87, R88, R89, R90, R91, R94, R95, R144, R182 and R195. I compared against all of these. The new part is a test of whether exposed gallows (`k t p f` at word start) carry an extra penalty, measured against `q
- Controls: weak. Both scripts ran (exit 0, no timeout). The proposal's exact joint null fixed too much. The counter-test audit shows that 62.1% of A/1/H gaps were frozen and 47 of 80 blocks allowed only one configuration. As a result the decision rule had zero power (`power=0.000` in every cell), so every cell came out UNRESOLVED. The counter-test adds better-powered controls: exact Mantel–Haenszel tests stratified by previous `-y` × position bin (× width bin, × quire), within-line exact conditional models under five weightings, an adjacent-line same-position control, and a first-order Markov message-fre
- Caveats: The registered decision rule gave UNRESOLVED, so nothing here is confirmed. The supporting p-values come from tests chosen after seeing the data, on A/1/H, a cell already used for discovery, with no correction for multiple testing. Only 13 of the gaps are preceded by a `q`/benched/exposed onset, so the estimates are fragile. Exposed gallows cannot be separated from `q` (`E|(E+Q)` is not significant under any weighting). The extra penalty appears mainly against benched gallows. The other Currier/hand/section cells have no power to show whether the effect carries over, and B/3/S has no usable continuation gaps at all. Positions come from the transcription, not measured from the page images. Uncertain readings were either frozen (local-clean) or the whole line was dropped (strict). The strict
- Reply-ready summary: In Currier A, hand 1, Herbal, continuation lines, none of the 13 drawing gaps (`<->`) preceded by a `q`, benched-gallows or exposed-gallows word fall before an exposed gallows. A stratified exact test (previous `-y` × position in line) gives expected ≈4.4 and lower-tail p≈0.002, and within-line exact models give p≈0.016–0.029. Our test registered in advance, which preserved full spatial margins, had zero power and came out unresolved. Exposed gallows cannot be told apart from `q` (p≈0.07–0.10), and no other scribe or section has enough gaps to check. We treat this as a small, cell-specific layout constraint to confirm, not as evidence about what any glyph means.
- Next step: Register a single held-out test in advance: E vs C within lines, conditioned on previous `-y` and position bin. Run it on every non-A/1/H continuation gap pooled across Currier B hands, with Currier/hand as strata. Report power before looking at the result, and use page images to measure real distances to the drawing edge for the 13 A/1/H gap words preceded by `q`, benched or exposed gallows.
- Full audit: rounds/R201/verify/response_claude-opus.md

## Round 202 - PARTIAL_LEAD (proposer Gemini 4 Neon (agy), 2026-12-20 07:52:43 CT)

- Gate: exit=0 ran_ok=True
- Novelty: Extends our earlier round R85 (REFUTED, "free versus attached EVA endings"), and also R133, R134 and R146. These are the closest matches among R57–R201; I could not inspect R1–R56 because the index omits them. This is not a duplicate. It adds new controls: blocks by leaf × line position in a Cochran–Mantel–Haenszel (CMH) test, three message-free surrogates (a Markov-2 model and two copy-mutate mod
- Controls: weak. Both scripts ran cleanly (exit code 0, no timeout). The basic association in B/3/S beats the shuffles within position blocks and within leaf × position blocks. It also beats all three message-free surrogates and holds under both readings of uncertain characters. But the counter-test shows the association does not survive once the following word's length is fixed. That control is badly underpowered, though: in calibration it detected a planted effect only 7.5% of the time. Gemini's own calibration also failed its pre-set bar (power 0.50 against a required 0.80, cal_ok=False). So neither a
- Caveats: - **Following-word length:** words after a bare `al/ar/ol/or` are about 0.5 characters shorter (dL=-0.525). Once that length is fixed, the onset association is no longer significant, but that control's power is only 7.5%.
- **Spacing:** dropping pairs whose joined form occurs as a word removes the length effect (dL=+0.094, p2=0.490). So spacing and word splitting are a live explanation.
- **Dependence on `ol`:** in B/2/B the effect does not survive without `ol` (p=0.115). In B/3/S it fails once both `ol` and the joined-word pairs are removed (p=0.085, leaves 5/12).
- **Replication:** partial in B/2/B. It fails across leaves in A/1/H (LP p=0.55) and is weak in B/2/H and A/1/P. Cross-cell transfer p-values are only 0.026–0.084.
- **Leave-one-leaf-out sign flip:** run under the counter-test's
- Reply-ready summary: In Currier B, hand 3, Stars-section paragraphs (ZL3b-n), the word after a bare two-letter `al/ar/ol/or` starts differently from the word after a longer word with the same ending. The difference holds against position-block and leaf-block shuffles (CMH p=0.005, 11/12 leaves in the same direction) and exceeds Markov and copy-mutate message-free surrogates (p=0.0125). However, words after the bare forms are also about 0.5 characters shorter. When the next word's length is held fixed, or when pairs that also occur as a joined word are removed, the association is no longer significant (p_refit 0.36 and 0.29). That length-matched test has very little power (7.5%), so the question stays open. It looks like a spacing or length pattern, not evidence of meaning, and it replicates only partly in B/2/B and not in Currier A.
- Next step: Pool B/3/S and B/2/B and use length bins (e.g. ≤4, 5–6, ≥7) instead of exact length, to raise the power of the length-conditioned test. Before running it on the Voynich text, calibrate on planted onset effects to at least 80% power. Report results with and without `ol` and with the joined-word pairs removed.
- Full audit: rounds/R202/verify/response_claude-opus.md
