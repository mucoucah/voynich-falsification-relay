# Voynich (Beinecke MS 408) high-resolution scan sample pilot — 2026-12-20

> **Audit note (added 20 December 2026, after the Codex/Gemini audit in `AUDIT_CODEX_20261220.md`):** the bimodality coefficients in section 2 were computed with the wrong kurtosis convention and are too low (corrected: 0.687-0.736). `results/gap_histograms.png` was plotted from the earlier v2 gap analysis. The f75r fade is confounded by a parchment/background trend and line-end bins. The refill and ghost-ink null models were found to be unvalidated. Read the audit before reusing the conclusions below. The text below is the original pilot report, unchanged apart from local paths.


Run on DESKTOP-SMEVJ4K (WSL Ubuntu). All scripts, scans, crops and JSON were kept in the local pilot working folder (`highres_pilot/` in this repository, without the scans).
Nothing in the local duet or pivot working folders was modified (latest mtimes there: 12:39 and 13:28 CT, both before this run started at 14:06 CT). No files were deleted. No paid APIs were used.
**This is not a decipherment claim.** It is a measurement pilot on 6 folio images.

## 1. Source images

- IIIF manifest: `https://collections.library.yale.edu/manifests/2002046` (HTTP 200, IIIF Presentation 3, 213 canvases, label "Cipher manuscript"). Saved as `manifest/yale_2002046.json`.
- Downloaded at native full resolution (`full/full/0/default.jpg`). The info.json files list this as the largest size.

| Folio | Currier / hand / section | IIIF image URL | Pixels (W×H) | Bytes | SHA-256 (first 16) |
|---|---|---|---|---|---|
| f1r | A / hand 1 / Herbal | https://collections.library.yale.edu/iiif/2/1006076/full/full/0/default.jpg | 2972×3766 | 2,309,265 | d02e73e9d81daa46 |
| f1v | A / hand 1 / Herbal (verso of f1r) | https://collections.library.yale.edu/iiif/2/1006077/full/full/0/default.jpg | 2804×3797 | 2,343,486 | 43065eacad8a7438 |
| f56v | A / hand 1 / Herbal | https://collections.library.yale.edu/iiif/2/1006185/full/full/0/default.jpg | 2979×3769 | 2,431,108 | d92ba733bf53dc49 |
| f75r | B / hand 2 / Balneological | https://collections.library.yale.edu/iiif/2/1006208/full/full/0/default.jpg | 2852×3759 | 2,481,871 | 6fd33917722a97ef |
| f75v | B / hand 2 / Balneological (verso of f75r) | https://collections.library.yale.edu/iiif/2/1006209/full/full/0/default.jpg | 2868×3735 | 2,379,752 | 654edf15a65d1a2b |
| f103r | B / hand 3 / Recipes | https://collections.library.yale.edu/iiif/2/1006254/full/full/0/default.jpg | 2688×3805 | 2,339,024 | 28a65644ebf9a16d |

The JPEGs carry no DPI metadata (JFIF density 1×1, no EXIF), so resolution is given in pixels only.
At this resolution the median stroke width is about 2 px on the Currier A folios (f1r, f56v) and about 4 px on the Currier B folios (f75r, f75v, f103r).

## 2. Check A — high-res image vs ZL3b / IT2a

**Premise.** ZL3b and IT2a are hand transcriptions by human scholars, not OCR output. So the question is not "did weak OCR miss letters". It is whether the high-res images show detail below EVA's resolution: faint or retouched strokes, corrections, broken vs continuous joins, ink-shade differences, or places where the two transcriptions disagree.

**Line detection.** Method: local parchment background (90th-percentile filter, computed on a 4× downsampled image and upsampled), then ink = darkness above a per-folio threshold (f1r/f1v 32, f56v 40, f75r/v and f103r 45). Green/blue paint pixels were excluded. Lines were found from peaks in the horizontal ink projection inside hand-drawn text regions.
- Detected vs transcribed line counts: f1r 22/28, f1v 8/10, f56v 13/16, f75r 62 detected (53 transcribed loci, including labels and column splits), f75v 45/70, f103r 51/54.
- Curated text lines used: f1r 19, f56v 9, f75r 53, f75v 32, f103r 49. f1v was not used for text statistics because the plant splits its lines into two columns.
- Line strips were set to the midpoints between neighbouring line centres (`line_strips.json`).

**Visual inspection (native-resolution crops in `crops/`).**
- f1r ink is visibly faint and low-contrast. In the binary mask, thin strokes break up.
- f56v lines 15–16 (`otchol.chol.chol.daiin.chotaiin` / `s,o,kchol.chol.chol.daiin`) are clearly legible. The repeated `chol chol daiin` stacks are visible.
- On line 16, ZL writes `s,o,kchol` (uncertain spaces) and IT writes `sokchol` (no spaces). In the crop, `s`, `o` and `kchol` are separated by visible gaps. The measured gaps at the start of that strip are 26, 25 and 35 px. For comparison, the median gap on f56v is 8 px and the 90th percentile is 35 px. So the image leans toward ZL's reading of separate units, but these gaps are not larger than ordinary gaps elsewhere on the page. This is one example, not a test.
- f103r has a brown stain at the top right and red paragraph stars in the left margin. Both were kept out of the text regions where possible.

**Transcription disagreement, for context (text only).**
- ZL3b marks uncertain spaces with a comma: 124 comma sites across the 6 folios.
- At those sites, IT2a has a definite space (`.`) in 72 cases and no space in 25. 27 could not be matched automatically because the glyphs also differ.
- Glyph-level edit rate between ZL3b and IT2a (separators removed): f1r 6.2%, f1v 3.5%, f56v 2.9%, f75r 2.1%, f75v 1.2%, f103r 3.4%.

**Spacing: gaps between ink runs along each line** (`checkA_final.json`). A gap is a run of columns with no ink. Margin specks and gutter marks were trimmed.

| Folio | Lines | Gaps | Median gap (px) | 90th pct | 99th pct | Bimodality coefficient (gaps ≤60 px) | Lognormal mixture BIC K=1 / K=2 / K=3 |
|---|---|---|---|---|---|---|---|
| f1r | 19 | 944 | 6 | 29 | 53 | 0.496 | 2867 / 1378 / 1337 |
| f56v | 9 | 217 | 8 | 35 | 63 | 0.426 | 686 / 373 / 379 |
| f75r | 53 | 1136 | 6 | 29 | 167 | 0.448 | 3648 / 1968 / 1882 |
| f75v | 32 | 698 | 6 | 30 | 48 | 0.455 | 2103 / 2049 / 1144 |
| f103r | 49 | 1951 | 6 | 33 | 131 | 0.462 | 6209 / 6152 / 3597 |

- Every histogram falls steadily from 1 px, with a long tail and at most a weak shoulder around 20–35 px (`results/gap_histograms.png`).
- The bimodality coefficient is below 0.555 on every folio. That is the usual cutoff above which bimodality is suggested.
- Mixtures with 2 or 3 components fit better than 1 by BIC. But a skewed, unimodal distribution also favours extra components, so this does not show two separate gap classes.
- **Reading:** in this sample, pixel gap widths form a continuum. There is no clean split between "within-word" and "between-word" gaps. That fits the known word-space ambiguity, which shows up as the 124 ZL comma sites. It does not show that word spaces are unreal.
- Gaps above about 60 px include column gaps on f75r and gaps before line-end or margin marks.

**Ink darkness and stroke width, line-initial cluster vs the rest of the line.** A cluster is a group of ink runs separated by gaps under 6 px. The test is a paired Wilcoxon of (first cluster − median of the other clusters in the same line).

| Folio | Darkness: first vs rest (median) | Paired diff | p | Stroke width paired diff | p |
|---|---|---|---|---|---|
| f1r | 43.9 vs 45.9 | −1.74 | 0.95 | 0.0 | 0.063 |
| f56v | 51.0 vs 52.2 | +0.69 | 0.91 | 0.0 | 0.375 |
| f75r | 82.7 vs 86.9 | −2.91 | 0.033 | 0.0 | 0.17 |
| f75v | 87.9 vs 90.8 | −1.18 | 0.43 | −0.8 | 0.00016 |
| f103r | 69.5 vs 74.9 | −5.75 | 0.00017 | −0.47 | 0.00012 |

- Line-initial clusters are **not darker or heavier** on any folio. On f103r, and weakly on f75r, they are slightly *lighter*.
- On f103r and f75v the first cluster is also slightly thinner in stroke.
- Caveat: clusters are not glyphs. Merging by gaps under 6 px sometimes joins several glyphs. f75v had gutter marks at the left margin, which were trimmed, but a few lines still start with small fragments.

## 3. Check B — pen-refill lookahead and recto/verso ghost ink

**Within-line ink fade** (`checkB_fade_refill.json`). Each line was cut into 50-px bins, and the median ink darkness was measured per bin.

| Folio | Lines | Median Spearman rho (darkness vs position) | Fraction of lines fading | Wilcoxon p | First third − last third (median darkness) | p |
|---|---|---|---|---|---|---|
| f1r | 19 | −0.079 | 0.58 | 0.77 | +1.08 | 0.98 |
| f75r | 53 | −0.277 | 0.76 | 3.5e-5 | +10.22 | 1.7e-5 |
| f75v | 32 | −0.162 | 0.69 | 0.017 | +3.43 | 0.045 |
| f103r | 49 | +0.047 | 0.43 | 0.29 | −0.55 | 0.72 |

- **f75r shows a clear left-to-right fade.** f75v shows a weaker one. f1r and f103r show none.
- On f75r the decile profile (darkness minus the line mean) rises to about +6 in the middle, then drops to −8.6 and −13.5 in the last two deciles. So the fade is strongest toward line ends.
- This is consistent with left-to-right writing and pen depletion on f75r. It is not consistent across the sample.

**Pen-refill lookahead.** A candidate refill is a bin-to-bin darkness jump above max(8, the 90th percentile of positive jumps). The statistic is the ink mass in the next 1–8 bins divided by the mean of the surrounding before/after bins, minus 1. The null is 2,000 within-line circular shifts.

| Folio | Jump threshold | Candidates | Observed | Null mean ± sd | z | Permutation p (observed greater) |
|---|---|---|---|---|---|---|
| f1r | 13.17 | 28 | −0.011 | 0.062 ± 0.023 | −3.26 | 0.999 |
| f75r | 18.90 | 41 | −0.002 | 0.104 ± 0.021 | −5.01 | 1.000 |
| f75v | 20.58 | 25 | −0.009 | −0.008 ± 0.022 | −0.04 | 0.53 |
| f103r | 17.43 | 78 | −0.061 | −0.016 ± 0.013 | −3.51 | 1.000 |

- **No lookahead signal.** After candidate refills, the following ink mass is not higher. On f1r, f75r and f103r it is lower than the shifted null.
- Caveat: bin darkness correlates with bin ink mass (Spearman 0.26–0.46). So a darkness jump partly reflects denser glyphs in that bin, not necessarily a refill. Treat "refill candidates" as darkness jumps only.

**Recto/verso ghost ink** (`checkB_ghost_ink.json`). The verso was flipped horizontally. It was aligned to the recto by maximising leaf-mask overlap (IoU) near the leaf bounding boxes. Correlation was measured between recto ink and aligned verso ink, and between the darkness maps. The null is 48 shifted alignments (±20 to ±120 px in 8 directions).

| Pair | Leaf IoU | Offset (dx, dy) | Ink corr. aligned | Null mean ± sd | z | p (avoidance) | Darkness corr. aligned | z | Bleed: recto darkness at verso-ink spots − elsewhere | z | p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| f1r/f1v | 0.931 | (0, −15) | 0.0068 | 0.0091 ± 0.0055 | −0.41 | 0.39 | 0.0157 | −0.88 | +0.31 | −1.15 | 0.88 |
| f75r/f75v | 0.974 | (−40, +9) | 0.0340 | 0.0283 ± 0.0093 | +0.61 | 0.69 | 0.0349 | +0.37 | −0.07 | −0.44 | 0.65 |

- **No avoidance** (no negative correlation beyond the null) and **no detectable bleed-through darkening** on either leaf.
- Caveats: the leaf masks touch the image edge on the left (x=0), where neighbouring leaves show, so the alignment rests on the outline overlap. The overlays are in `crops/ghost_overlay_*.png`.
- The reflected-light scans may simply not capture faint bleed-through. Multispectral images would be the better test.

## 4. Bottom line

- The high-res images make strokes, joins and gaps easy to see. f1r is notably faint.
- They do **not** reveal a hidden layer that the hand transcriptions missed. Spacing stays a continuum, and the transcription disagreements are mostly about where to split.
- Physical tests: a left-to-right ink fade appears on f75r (and weakly on f75v) but not on f1r or f103r. There is no refill-lookahead effect and no recto/verso avoidance or bleed signal.
- **Is scaling up worth it?** Only in a narrow way (my judgment). The f75r fade could be checked across more hand-2 / Currier B folios to see whether it is a consistent pen-depletion signature. The spacing and ghost-ink questions are unlikely to change with more reflected-light scans. Multispectral imaging would be needed for bleed-through and erased or retouched strokes.

## Files
- Scripts: `scancommon.py`, `detect_lines.py`, `make_line_strips.py`, `checkA_final.py`, `checkB_fade_refill.py`, `checkB_ghost_ink.py`, `transcription_comma_compare.py`, `save_line_crops.py`
- Results: `detected_lines.json`, `line_strips.json`, `checkA_final.json`, `checkA_final_lines.json`, `checkB_fade_refill.json`, `checkB_line_bins.json`, `checkB_ghost_ink.json`, `transcription_comma_compare.json`
- Crops: `crops/*.png` (line crops, overlays, gap histograms, ghost overlays)
- Python environment: a local virtual environment (Pillow 13.0.0, numpy 2.5.5, scipy 1.18.1), created because system Python had no Pillow.
- Transfer copies of preview images were kept locally and are not included here.
