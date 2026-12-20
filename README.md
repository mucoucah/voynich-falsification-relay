# Voynich falsification relay

Author: Thiago Campos (GitHub `mucoucah`). Published 20 December 2026 (CT).

**No decipherment, translation, key or language identification is claimed. Nothing here says whether the Voynich Manuscript carries a message.** The results are statistical constraints on how the text was produced, plus a record of hypotheses that failed.

This repository is the full archive of our Voynich work: a 212-round adversarial duet on the ZL3b transcription, followed by targeted falsification tests and a 10-constraint generator benchmark. Copies of the main results were also offered as pull requests to [alxbouchard/voynich-research](https://github.com/alxbouchard/voynich-research) and [Valery35/voynich-structure-research](https://github.com/Valery35/voynich-structure-research).

## Credits and AI disclosure

The work was orchestrated by **Grok Bot**. Hypotheses, code and reports were produced with AI-agent assistance: GPT-6.3 Astra (codex), Gemini 4 Neon and Gemini 4 Carbon (agy), and Claude Opus 5.5 High (agy, reserve) as proposers/challengers, and Claude Opus (claude) as verifier, using subscription command-line tools only. The orchestrator removes API-key environment variables before every model call.

## Contents

| Path | What it is |
|---|---|
| `duet/LEDGER.jsonl` | Round-by-round ledger of the duet (all events for rounds 1–212, with verdicts) |
| `duet/FINDINGS.md` | Verifier audits per round, including the R47 `VERIFIED_FINDING` |
| `duet/PRIOR_WORK.md` | Prior work checked for novelty, mainly from alxbouchard/voynich-research |
| `duet/CORPUS_STATS.txt` | Corpus statistics for ZL3b-n (39,012 words) |
| `pivot/REPORT.md` | Combined report: R47 line-break reset, 10-constraint benchmark, three negative controls, method note (English and French), ruled-out list |
| `pivot/reports/` | Phase 1 and Phase 2 pivot reports as written |
| `pivot/src/` | Portable scripts |
| `pivot/results_reference/` | Reference outputs of the original runs |
| `pivot/REPRODUCTION.md` | Reproduction instructions and verification status |
| `pivot/PORT_DIFF.txt` | Every line changed to make the scripts portable |
| `highres_pilot/README.md` | High-resolution scan sample pilot (6 Yale IIIF folios) and its audit: start here for that folder |
| `highres_pilot/REPORT.md` | Pilot report: spacing, line-start ink, within-line fade, pen-refill and recto/verso checks |
| `highres_pilot/AUDIT_CODEX_20261220.md` | Codex (GPT-6.3 Astra) audit of the pilot, with our verification of its main claims |
| `highres_pilot/AUDIT_GEMINI_20261220.md` | Gemini 4 Neon second-opinion audit |
| `highres_pilot/MANIFEST_IIIF.json`, `highres_pilot/download_sample.sh` | Yale IIIF URLs, dimensions, byte sizes and SHA-256 for the 6 scans (images not redistributed) |
| `highres_pilot/src/`, `highres_pilot/results/`, `highres_pilot/audit_verification/` | Pilot scripts, JSON outputs, and follow-up checks |
| `LICENSE` | MIT License with No-Claude / No-Anthropic Restriction (MIT-NC) |

Local working paths in `duet/` and `pivot/reports/` were replaced by placeholders such as `<local duet workdir>`. `pivot/results_reference/exp3_results.json` is the original Experiment #3 output with the local `sources` paths replaced by `<VOYNICH_DATA_DIR>/...`; everything else in it is identical. The per-round script folders of the duet are not included.

## Data

No transcription file is redistributed here. Download them from voynich.nu and check the SHA-256:

| File | URL | Bytes | SHA-256 |
|---|---|---:|---|
| ZL3b-n.txt | https://www.voynich.nu/data/ZL3b-n.txt | 411671 | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| IT2a-n.txt | https://www.voynich.nu/data/IT2a-n.txt | 342104 | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |
| VT0e-n.txt (saved locally as `vnu_VT0e-n.txt`) | https://www.voynich.nu/data/VT0e-n.txt | 335205 | `e13ba5e073cae54722bc095db8eb9a1aa9c7105f45a70f66a0aad236077f2426` |
| RF1b-er.txt (saved locally as `vnu_RF1b-er.txt`) | https://www.voynich.nu/data/RF1b-er.txt | 343891 | `eb857a1f353b18983fbc25b954e1bbce227a26d99cefabfda9206ff9b57644d2` |

The digests above were re-downloaded from these URLs on 20 December 2026 and matched our working copies byte for byte. Transcriptions are by René Zandbergen, Gabriel Landini and Takeshi Takahashi (ZL, IT) and the other IVTFF editions distributed by voynich.nu. Index page: https://www.voynich.nu/transcr.html.

## Main results

- **R47, line-break reset (ZL3b).** The association between the end of a word and the start of the next is strong inside lines (Currier A 129.50 mnats/join, z = 24.05; B 284.07, z = 60.07) and stays intact near line edges, but across line breaks it falls to beta_BREAK = 0.02 in both languages (95% CI [-0.12, 0.16] in A, [-0.04, 0.08] in B). A Markov generator reset at each line reproduces the effect. This is an independent replication of the question studied in [alxbouchard/voynich-research issue #21](https://github.com/alxbouchard/voynich-research/issues/21), with a different protocol.
- **10-constraint generator benchmark.** None of 7 starting mechanisms and none of 3 stronger message-free hybrids reaches 10 PASS, in Currier A or B.
- **Three negative controls.** Conservation laws: 0 of 46 relations survive Bonferroni. Working-memory eviction: not supported in any of the 5 strata. Ambiguous-glyph descendants: 0 of 272 tests survive Bonferroni.

## Method note: the adversarial duet, and why we pivoted

- **Setup.** Two co-lead models alternated roles each round: one proposed a single hypothesis plus a Python test on `ZL3b-n.txt`, the other acted as an adversarial challenger and designed a counter-test. Grok Bot ran both scripts and kept their captured output. A separate verifier (Claude Opus, via the `claude` CLI) assigned one verdict from the executed output only: `VERIFIED_FINDING`, `PARTIAL_LEAD`, `REFUTED` or `DUPLICATE_OR_UNVERIFIED`. Many rounds, including R47, held out the physical test leaf and used permutation or shuffle baselines.
- **Outcome.** 212 completed rounds: 1 `VERIFIED_FINDING` (R47), 77 `PARTIAL_LEAD`, 110 `REFUTED`, 24 `DUPLICATE_OR_UNVERIFIED`.
- **Diminishing returns.** In rounds 204–211, 0 of 8 rounds were good (`VERIFIED_FINDING` or `PARTIAL_LEAD`): 6 `REFUTED` and 2 `DUPLICATE_OR_UNVERIFIED`. After about 200 rounds on one transcription of 39,012 words, new proposals were increasingly narrow variants or repeats. Our interpretation (a judgment, not a measurement): the limit was the single transcription and the one-hypothesis-per-round design, not compute.
- **Pivot.** We stopped the open-ended loop after round 212 (20 December 2026, 12:39:58 PM CT) and switched to three pre-specified falsification tests and a 10-constraint generator tournament.

## What we already ruled out (to avoid rework)

| Verdict (212 completed rounds) | Rounds |
|---|---:|
| VERIFIED_FINDING | 1 (R47) |
| PARTIAL_LEAD | 77 (open, not ruled out) |
| REFUTED | 110 |
| DUPLICATE_OR_UNVERIFIED | 24 |

- The 110 `REFUTED` rounds cover narrow variants of word-boundary association, line-position effects, spelling alternations (`q`/`o`, `k`/`t`, `p`/`f`, `e`/`ee`), neighbour and stem preferences, and layout effects.
- The 24 `DUPLICATE_OR_UNVERIFIED` rounds are not all dead ends: the label also covers repeats, unconfirmed numbers and failed scripts. In 14 of these 24 rounds the proposer's script did not run successfully.
- Targeted tests: conservation laws 0/46 after Bonferroni; working-memory eviction not supported in any of the 5 strata; ambiguous-glyph descendants 0/272 after Bonferroni (threshold 0.00018).

The per-round reasons are in `duet/FINDINGS.md` and `duet/LEDGER.jsonl`.

## Reproduction

Python 3.12 and numpy (tested with Python 3.12.3, numpy 2.4.4). No network access is needed by the scripts.

```sh
mkdir -p data
curl -sSLO --output-dir data https://www.voynich.nu/data/ZL3b-n.txt
curl -sSLO --output-dir data https://www.voynich.nu/data/IT2a-n.txt
curl -sSL -o data/vnu_VT0e-n.txt https://www.voynich.nu/data/VT0e-n.txt
curl -sSL -o data/vnu_RF1b-er.txt https://www.voynich.nu/data/RF1b-er.txt
sha256sum data/*.txt

cd pivot/src
export VOYNICH_DATA_DIR="$PWD/../../data"
export VOYNICH_OUT_DIR="$PWD/results"
mkdir -p "$VOYNICH_OUT_DIR"
VOYNICH_CORPUS="$VOYNICH_DATA_DIR/ZL3b-n.txt" python3 -B r47_counter_line_break.py > "$VOYNICH_OUT_DIR/r47_counter_stdout.txt"
VOYNICH_CORPUS="$VOYNICH_DATA_DIR/ZL3b-n.txt" python3 -B r47_proposal_line_exchange.py > "$VOYNICH_OUT_DIR/r47_proposal_stdout.txt"
python3 -B exp1_conservation.py
python3 -B exp2_eviction.py
python3 -B exp3_ambiguous_descendants.py
python3 -B exp9_tournament.py
python3 -B exp9b_stress_test.py
```

Compare with `pivot/results_reference/`, ignoring timings (`runtime ...s`, `elapsed_sec`) and the `sources` paths recorded by Experiment #3. See `pivot/REPRODUCTION.md`.

## Future-model handoff

`highres_pilot/` keeps the high-resolution scan pilot and its audit so a stronger future vision or reasoning model can pick the work up without repeating it.

- Pilot (20 December 2026): 6 native full-resolution Yale scans. Gap widths between ink runs were studied as a continuum, line starts were not darker, a left-to-right ink fade appeared on f75r, and pen-refill lookahead and recto/verso ghost ink gave null results.
- Audit (same day, Codex GPT-6.3 Astra, second opinion Gemini 4 Neon): the bimodality coefficient was computed with the wrong kurtosis convention, so the "BC < 0.555" argument is withdrawn. The gap histogram plot came from an earlier analysis version. The f75r fade is confounded by a parchment/background trend, line-end bins and segmentation, and is not established as pen depletion. The refill and ghost-ink null models were found to be unvalidated.
- Suggested next steps for a stronger model are in section (d) of `highres_pilot/AUDIT_CODEX_20261220.md` and section 4 of `highres_pilot/AUDIT_GEMINI_20261220.md`: rebuild the f75r test with verified text masks and illumination/defocus controls, build a glyph-aligned spacing benchmark, and rebuild the Check B nulls with synthetic-effect detection limits.
- To reproduce the scans exactly, use `highres_pilot/download_sample.sh` and check `highres_pilot/MANIFEST_IIIF.json`.

## Licence

`LICENSE`: MIT License with No-Claude / No-Anthropic Restriction (MIT-NC), Copyright (c) 2026 Thiago Campos. It is a custom MIT-derived licence with a No-Claude / No-Anthropic restriction. It covers our own code and reports only; the transcriptions are not included and keep their own terms.
