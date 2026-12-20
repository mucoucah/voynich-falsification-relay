# Audit of the Beinecke high-resolution scan pilot — 20 December 2026 (CT)

Author: Thiago Campos (GitHub `mucoucah`). Orchestrated by **Grok Bot**. Audit model: **GPT-6.3 Astra** (`codex exec -m gpt-6.3-astra`, reasoning effort xhigh, read-only sandbox, subscription CLI, API-key environment variables removed). Second opinion: **Gemini 4 Neon** (agy print mode, model gemini-4-neon-xhigh, subscription CLI, API-key environment variables removed).
**No decipherment, translation or key is claimed.**

Audited material: the pilot report (`highres_pilot/REPORT.md`), the pilot scripts and JSON outputs, and three attached images (`gap_histograms.png`, the f56v line 16 crop, the f75r right-column crop). `codex exec --help` confirmed `--image`/`-i` support, so the crops were attached.

## Summary of what the audit changes

The Codex audit found real problems. We re-ran the key claims ourselves on DESKTOP-SMEVJ4K (WSL); the results are in `audit_verification/`. Where a claim is marked **confirmed**, our own script or a direct file read reproduced it.

| # | Codex finding | Our check | Status |
|---|---|---|---|
| 1 | The bimodality coefficient is computed wrong: the code passes Pearson kurtosis (`fisher=False`) into the formula that expects excess kurtosis, which inflates the denominator. | Recomputed from `checkA_final_lines.json`, gaps ≤ 60 px. Pilot values 0.496 / 0.426 / 0.448 / 0.455 / 0.462 (f1r / f56v / f75r / f75v / f103r). Corrected: **0.736 / 0.695 / 0.687 / 0.732 / 0.725**, all above the 0.555 cutoff. | **Confirmed bug** |
| 2 | Even the corrected coefficient does not show bimodality: monotone (strictly decreasing) rearrangements of the same histograms give corrected BC 0.673–0.738. | Reproduced: 0.725 / 0.673 / 0.697 / 0.738 / 0.734. | **Confirmed.** The pilot's "BC < 0.555, so not bimodal" argument should be **withdrawn**. The continuum reading is not proven by BC either way. |
| 3 | `gap_histograms.png` was plotted from `checkA_gaps_v2.json`, not from `checkA_final.json` used in the report table. | `plot_gap_histograms.py` line 4 reads `checkA_gaps_v2.json`. | **Confirmed.** The plot does not verify the final table. |
| 4 | The K=3 Gaussian mixtures on log gaps put one component on the 1-px atom. | K=3 first-component weight equals the fraction of 1-px gaps on every folio (e.g. f1r 0.138 = 0.138, mean 1.0 px). | **Confirmed** |
| 5 | Both recto/verso alignments stopped at the edge of the ±40 px search window. | f1r/f1v: start dy 25, best dy −15 = lower bound −15. f75r/f75v: start dx 0, best dx −40 = lower bound −40. | **Confirmed.** Ghost-ink alignment is not a demonstrated optimum. |
| 6 | The refill "before" window is shorter than the "after" window, and the circular-shift null keeps most neighbourhood structure while adding wrap-around joins. | `before=M[max(0,j-8):j-1]` spans at most 7 bins; `after` up to 8. The null-design criticism was not re-simulated by us. | Window asymmetry **confirmed**; null criticism **not independently re-run** |
| 7 | The report gives f75r line-initial darkness p = 0.033. | `checkA_final.json` gives 0.02426. | **Confirmed** reporting slip (does not change the conclusion that line starts are not darker) |
| 8 | The f75r fade is concentrated in two regions and depends on the bins at line ends. | By region, median rho: ROI 1 (upper right) −0.344 (10/10 lines negative), ROI 2 (middle left) −0.533 (12/12), ROI 3 (middle right) −0.110, ROI 4 −0.211, ROI 5 −0.028, ROI 6 +0.029. Dropping the last 3 bins: −0.111 (p = 0.056). Dropping the last 4: −0.096 (p = 0.21). | **Confirmed** |
| 9 | f75r strip 44 is "dominated by an illustration outline". | Strip 44 rho is −0.774, but removing it barely changes the page result (−0.277 → −0.271, p = 5.9e-5). Its retained pixels have median RGB (114, 108, 84). | Effect on the result is negligible; the illustration claim was **not visually confirmed** by us |

## Did the f75r fade survive a lighting / background check?

**Only partly. Treat the f75r fade as unresolved, not as evidence of pen depletion.**

Lighting / background follow-up (`audit_verification/audit_followup_f75r_lighting.json`), per-line Spearman rho against position within the line, median over lines:

| Folio | Ink darkness (pilot measure) | Parchment luminance beside the line | Background estimate at ink pixels | Relative contrast (parchment − ink) / parchment |
|---|---|---|---|---|
| f1r | −0.079 (p = 0.77) | −0.030 | −0.004 | +0.057 |
| f75r | −0.277 (p = 3.6e-5) | **−0.242 (p = 0.0024)** | **−0.266 (p = 0.00017)** | −0.198 (p = 0.00017) |
| f75v | −0.162 (p = 0.017) | +0.120 | +0.112 | −0.181 (p = 0.0099) |
| f103r | +0.047 (p = 0.29) | −0.235 | −0.185 | +0.053 |

- On **f75r**, the blank parchment next to the text also gets darker from left to right along the lines (rho −0.242). The pilot measured darkness as background minus luminance, but the local background estimate itself trends down (−0.266). So a page-tone / lighting / curvature component is present on f75r.
- A relative-contrast measure still declines on f75r (rho −0.198, p = 0.00017), so the background trend does not explain all of it.
- But the decline is concentrated at line ends and in two regions (finding 8), and Codex found non-text material (green illustration at the left, page-edge structure and black surround at the right) inside some f75r strips. Removing the last bins removes most of the trend.
- On **f75v**, parchment brightness does *not* fall (rho +0.12) while relative contrast does (−0.181), but the effect is weak and not significant within single regions.
- Coarse 200-px vertical bands of parchment luminance across f75r are fairly flat (about 178–186) until the right edge, so the within-line parchment trend is local to the text areas rather than a simple page-wide left-right gradient.

Net: the f75r left-to-right darkness trend is reproducible, but it is confounded by a parchment/background trend, line-end bins and segmentation contamination. It should not be described as a pen-depletion signature until the controls in section (d) of the Codex audit are run.

## Corrections to the pilot report

- Withdraw: "The bimodality coefficient is below 0.555 on every folio" as evidence against two gap classes (finding 1–2).
- Note: `crops/gap_histograms.png` shows the v2 gap analysis (finding 3).
- Correct: f75r line-initial darkness p is 0.024, not 0.033 (finding 7).
- Downgrade: "consistent with left-to-right writing and pen depletion on f75r" → "left-to-right darkness trend on f75r, confounded by background trend, line-end bins and segmentation; unresolved".
- Downgrade: refill-lookahead and recto/verso nulls → "no signal found with this method", with the null models and alignment not validated (findings 5–6).

## Second opinion (Gemini 4 Neon)

Gemini broadly agreed with the Codex audit on findings 1-6. Its main qualifications, which we accept:

- Pure multiplicative illumination or vignetting does not explain the whole f75r trend: relative contrast still falls (rho -0.198), and the raw luminance of the selected ink pixels rises left to right on f75r (rho +0.100), while on f103r ink luminance falls together with parchment luminance. f75v fades weakly even though its parchment brightens left to right.
- The trend is confined to 2 of 6 f75r regions (ROI 1 and ROI 2), which are also the regions with the steepest parchment darkening. A uniform pen-depletion mechanism does not explain that pattern. Page-curvature defocus or illustration/edge pixels entering the ink mask could mimic both brighter ink and lower contrast.
- Codex's decile-10 split (darkness -13.46 = background -13.08) is an algebraic decomposition, not a physical cause. Codex's strip 7 example (black surround at the right end, darkness 114.38) pushes against a fade, not toward it, and strip 44 barely affects the aggregate.
- Gemini flagged that the fade_left_column / fade_right_column split in audit_followup_f75r_lighting.json is not a real column split (its x centres exceed the image width). We do not use it; the region breakdown in audit_followup_regions.json is the one to use.

Shared conclusion: the f75r left-to-right darkness trend is reproducible, partly confounded by background, line-end and segmentation effects, and **not established as pen depletion**. The full Gemini text is in AUDIT_GEMINI_20261220.md.

---

# Appendix: Codex audit report (verbatim)

# Audit of the Voynich high-resolution measurement pilot

**Verdict — The pilot establishes useful image-measurement feasibility, but its statistical and physical conclusions need substantial qualification.** The most consequential findings are an incorrect bimodality coefficient, Gaussian mixtures that collapse onto single-pixel gaps, demonstrable contamination of f75r measurements by illustrations and page edges, and invalid null models for both Check B experiments.

The f75r darkness trend is reproducible. Its interpretation as pen depletion remains unestablished.

I performed this audit read-only, including in-memory numerical checks against the saved results and original JPEGs. I did not access either excluded workspace. All line references below are one-based. “Pilot” refers to `voynich_highres_sample_20261220.md`.

---

## (a) Implementation bugs and statistical blind spots

### A1. Line detection and segmentation

**The pitch estimator sometimes identifies every second line.**

`detect_lines.py:27–35` selects the strongest autocorrelation peak between approximately 30 and 200 pixels, then requires detected peaks to be at least 62% of that pitch apart. This can select a harmonic of the true line spacing.

I reproduced two examples directly from the scans.

| Region | Autocorrelation peaks | Selected pitch | Detected peaks | Peaks with halved minimum separation |
|---|---|---:|---:|---:|
| f75r upper left | 56 px at 0.3826, 112 px at 0.3921 | 112 | 5 | 10 |
| f56v upper block | 77 px at 0.0056, 158 px at 0.0770 | 158 | 3 | 5 |

The overlays corroborate the problem. Several f75r upper-left rectangles contain multiple text lines. The corresponding saved strip pitches are 112.5 and 154.5 pixels (`line_strips.json:490–522,345–378`).

The curated selection excludes these particular regions, which limits the direct damage. It also makes the retained sample systematically selective.

Additional problems include:

- **Fixed rectangular regions.** `detect_lines.py:7–17,47–53` cannot follow curved baselines or irregular text boundaries around illustrations. One distant retained component can determine the entire horizontal extent.
- **Inconsistent component filtering.** `scancommon.py:22–27` uses four-connected components by default. Detection uses a minimum area of 10 pixels, subsequent analysis uses 8 and then applies eight-connected filtering. Diagonal and faint strokes can disappear before the later filtering stage.
- **Incomplete paint exclusion.** `scancommon.py:20` only excludes pixels satisfying `G−R > 12` or `B−R > 12`. Olive-green paint, brown outlines, red pigments and shadows can survive.
- **Strip contamination.** `make_line_strips.py:10–21` replaces detected valleys with midpoint boundaries and extrapolates at region ends. It does not rectify curved writing or constrain the resulting strips to the original regions. The comment says 0.75 pitch while the implementation uses 0.8.

The retained f75r strip **44** is particularly suspect. It appears dominated by an illustration outline in `crops/stack_f75r.jpg`, yet it is included in both final analyses (`checkA_initial_clusters.py:9–15`, `checkB_fade_refill.py:9–14`). Its measured darkness correlation is **−0.774**.

### A2. Gap extraction and histogram provenance

The fundamental measured quantity is a **horizontal run of columns containing no surviving ink anywhere in the strip**.

That quantity conflates several phenomena:

- Genuine spacing between glyphs or groups.
- Broken or faint strokes within glyphs.
- Overlapping horizontal extents of physically separate strokes.
- Ascenders, descenders and material from adjacent lines.
- Illustration and margin contamination.

A single surviving pixel column can interrupt a gap. Conversely, removing a faint connecting stroke can create one.

Relevant implementations are `checkA_gaps.py:35–43`, `checkA_gaps_v2.py:12–43`, and `checkA_final.py:11–37,69–83`.

The cleanup rules also change between versions. The final script removes certain narrow terminal runs and leading prefixes using 30, 60 and 260-pixel criteria. These rules are asymmetric and unvalidated against labelled margins.

**A concrete counterexample** is the final f75r maximum gap of 523 pixels (`checkA_final.json:386–398`). I traced it to strip 61, between absolute x coordinates 2027 and 2550. This is a lower-page text row followed by distant marginal material, not a gap between the upper text columns.

#### The attached histogram is from the wrong analysis version

`plot_gap_histograms.py:4–18` reads `checkA_gaps_v2.json`, whereas the pilot's table at lines 46–52 reports `checkA_final.json`.

| Folio | Attached histogram N | Final N | Attached BC | Final reported BC |
|---|---:|---:|---:|---:|
| f1r | 805 | 944 | 0.505 | 0.496 |
| f56v | 202 | 217 | 0.448 | 0.426 |
| f75r | 866 | 1,136 | 0.534 | 0.448 |
| f75v | 544 | 698 | 0.497 | 0.455 |
| f103r | 1,566 | 1,951 | 0.507 | 0.462 |

The plotted bars show only widths 1–60, although the displayed N includes larger gaps. Each panel also scales independently to its tallest bar.

The figure therefore cannot serve as visual verification of the final table.

### A3. The bimodality coefficient is implemented incorrectly

**This is a definite mathematical bug.**

It occurs in all three implementations:

- `checkA_gaps_v2.py:73–79`
- `checkA_analysis.py:64–67`
- `checkA_final.py:62–65`

The finite-sample expression being used is

\[
BC=\frac{g^2+1}
{k+\frac{3(n-1)^2}{(n-2)(n-3)}},
\]

where \(k\) is **excess kurtosis**. The scripts obtain Pearson kurtosis using `fisher=False`, then add the correction containing approximately another 3.

This inflates the denominator and depresses every coefficient.

I recalculated the coefficients from `checkA_final_lines.json:1`, retaining gaps ≤60 pixels and using bias-corrected skewness and excess kurtosis.

| Folio | Gaps ≤60 | Pilot BC | Recomputed BC |
|---|---:|---:|---:|
| f1r | 939 | 0.496 | **0.736** |
| f56v | 214 | 0.426 | **0.695** |
| f75r | 1,100 | 0.448 | **0.687** |
| f75v | 698 | 0.455 | **0.732** |
| f103r | 1,893 | 0.462 | **0.725** |

Every corrected value exceeds the pilot's 0.555 heuristic. The statement at pilot line 55 is consequently unreliable.

**This does not establish bimodality either.** The coefficient is highly sensitive to skewness, truncation and tail shape.

As a negative control, I rearranged each final histogram's bin counts into monotonically decreasing order and recalculated the coefficient. These deliberately monotone histograms still produced coefficients between **0.673 and 0.738**.

The cutoff has little diagnostic value for these data.

### A4. Gaussian-mixture BIC is dominated by pixel quantization

The pilot correctly warns that multiple mixture components need not imply multiple modes. There is a more serious numerical problem.

`checkA_final.py:39–60,91–107` fits continuous Gaussian densities to logarithms of integer-valued gaps. The EM update adds `0.001` to the estimated standard deviation. Components can therefore concentrate extremely tightly around the repeated value \(\log(1)=0\).

I reproduced the fits using the saved final gaps.

| Folio | Fraction of gaps exactly 1 px | K=3 first-component weight | First-component log SD |
|---|---:|---:|---:|
| f1r | 0.138 | 0.138 | 0.001 |
| f56v | 0.124 | 0.124 | 0.001 |
| f75r | 0.133 | 0.133 | 0.001 |
| f75v | 0.113 | 0.113 | 0.001 |
| f103r | 0.112 | 0.112 | 0.001 |

Every three-component fit has effectively allocated a component to the **one-pixel atom**.

The saved component locations already expose this behaviour (`checkA_final.json:118–129,316–327,501–512,732–743,940–951`). The earlier version explicitly saves an example log SD of 0.001 at `checkA_gaps_v2.json:207–218`.

There is also an optimization problem. For f103r, I constructed a two-component candidate consisting of the one-pixel component and a Gaussian fitted to the remaining log gaps. Its BIC under the script's own scoring formula is **3832.1**, substantially better than the reported K=2 value of **6152.1**. The reported EM solution missed an attainable higher likelihood.

Other issues are:

- `checkA_gaps_v2.py:45–51,66–71` creates a seeded generator but never uses it for initialization. Its three supposedly different starts are identical.
- Full-distribution BIC includes extreme gaps, while linear BC excludes gaps above 60 pixels.
- The number of Gaussian components on the log scale does not determine the number of modes on the original scale.
- The likelihood treats gaps sharing lines, masks and page conditions as independent observations.
- The mode finder at `checkA_final.py:93–95` depends on arbitrary smoothing, prominence and search limits, and excludes the one-pixel mode.

**Recommendation:** use a discrete or interval-censored likelihood appropriate to pixel resolution, compare against flexible unimodal distributions, and evaluate predictive performance on held-out lines. Calibrate any modality statistic by simulation incorporating rounding, filtering and segmentation.

The scientifically stronger question is whether independently labelled spacing categories have different conditional distributions.

### A5. Wilcoxon tests and stroke-width estimates

The final Wilcoxon tests avoid the simplest form of pseudoreplication. They use one statistic per retained line.

- Check A uses the first cluster minus the median of interior clusters (`checkA_final.py:96–101`).
- Check B uses one Spearman correlation or one first-minus-last-third difference per line (`checkB_fade_refill.py:77–107`).

**The remaining independence assumption is questionable.** Adjacent lines share illumination, page curvature, writing conditions, illustration boundaries and segmentation errors. A common spatial gradient can produce consistently signed line statistics even in the absence of any pen-depletion mechanism.

Additional concerns:

- Signed-rank inference relies on an appropriate symmetry assumption for the differences. Bounded correlations of varying precision and heavily quantized stroke widths deserve particular scrutiny.
- The earlier pooled Mann–Whitney comparisons treat components from the same line as independent (`checkA_ink_strokes.py:58–76`, `checkA_analysis.py:123–129`).
- The first-versus-rest comparison excludes the last cluster, although pilot line 60 describes the comparison more broadly.
- The first and rest medians are calculated with different weighting. Longer lines contribute more interior clusters.
- Numerous outcomes and folios are tested without a stated multiplicity strategy.

A concrete example is f1r stroke width. **15 of 19 paired differences are zero.** The reported Wilcoxon p is 0.0633 (`checkA_final.json:141–147`). An exhaustive sign permutation of the four nonzero differences gives **0.125**.

Stroke width itself is a threshold-dependent distance-transform ridge measurement (`checkA_initial_clusters.py:51–55`). Tight crops, mask fragmentation, plateaus and pixel quantization limit its interpretation as physical pen width.

There is also a reporting discrepancy. Pilot line 66 gives f75r initial-darkness p = 0.033, while `checkA_final.json:515–522` gives **0.02426**.

### A6. Refill lookahead — the circular-shift null is invalid

**The implementation preserves most of the association it purports to randomize.**

At `checkB_fade_refill.py:117–139`, both darkness `D` and ink count `M` are circularly shifted by the same offset. For events away from boundaries, the darkness jump retains exactly the same neighbouring mass values.

The main changes are which events survive boundary restrictions and which events cross the artificial end-to-start join.

I replayed the f75r permutations using the original scan measurements and random seed.

| Diagnostic | Result |
|---|---:|
| Observed eligible events | 41 |
| Distinct lines contributing observed events | 27 |
| Mean eligible events per shifted sample | 55.73 |
| Mean events occurring at the artificial join | 15.62 |
| Mean fraction of event windows crossing the join | 67.8% |

These reproduce the reported shifted mean of approximately 0.1044 (`checkB_fade_refill.json:65–73`).

The null is substantially contaminated by artificial boundaries.

There are further implementation issues at lines 125–132:

- `before=M[max(0,j-8):j-1]` contains at most **seven** bins. The after window contains up to eight.
- The denominator includes the after window itself, inducing mathematical coupling.
- Missing darkness bins can still contribute low or zero mass.
- The final partial bin has no exposure normalization.
- Overlapping event windows and multiple events per line create dependence.
- `M` measures thresholded pixel count, which depends on glyph geometry, darkness and segmentation.

The reported negative z scores and large one-sided p values cannot support a calibrated conclusion about refill behaviour.

A stronger design would compare jumps with position-matched eligible control locations within the same line, match local glyph density and prior darkness, exclude overlapping events, and resample whole lines or spatial blocks. Synthetic injected jumps should establish whether the procedure can recover a known effect.

### A7. Ghost ink — alignment and null are both inadequate

**Both reported alignments stop at a search boundary.**

`checkB_ghost_ink.py:26–45` searches translations within ±40 pixels of the bounding-box-derived offset.

| Pair | Starting offset | Reported optimum | Boundary reached |
|---|---|---|---|
| f1r/f1v | (0, 25) | (0, −15) | Minimum y |
| f75r/f75v | (0, −9) | (−40, 9) | Minimum x |

The coordinates are recoverable from `checkB_ghost_ink.json:2–17,38–53`.

Extending the searches, I obtained a slightly higher implementation-defined IoU at **(0, −19)** for f1 and **(−48, 9)** for f75. Neither reported optimum is even a demonstrated optimum of its existing objective.

More importantly, `place()` clips material outside the recto canvas before calculating the union. At the reported f75 alignment, **143,941 verso-mask pixels** are discarded. Accounting for the complete mask union changes the IoU from approximately **0.9742 to 0.9603**.

An outline overlap of this kind provides no reliable estimate of registration accuracy at the scale of two-to-four-pixel strokes. Rotation, differing scale, page deformation, folds and neighbouring leaves remain unresolved.

The null has separate defects (`checkB_ghost_ink.py:53–93`):

- `np.roll` wraps image content from opposite edges.
- The valid leaf-overlap mask remains fixed across shifts.
- The maximum displacement exceeds the 25-pixel erosion.
- The 48 offsets are correlated and sample different parts of the page layout.
- Whole-leaf correlations include illustrations, margins and shadows. The saved ghost overlays visibly confirm this.
- Continuous darkness correlations include painted areas.
- Excluding detected recto ink from the bleed calculation can remove the strongest possible show-through locations.

For example, under the f75 horizontal +120-pixel shift, I counted **333,600 pixels** inside the original valid region that lie outside the shifted verso leaf mask.

The defensible conclusion is that this particular registration and statistic did not yield a compelling signal. The experiment has no demonstrated sensitivity to realistic weak ghost ink or avoidance.

### A8. Transcription comparison

`transcription_comma_compare.py` provides useful exploratory counts, with significant limitations.

| Lines | Problem |
|---|---|
| 5–7 | Numeric locus keys discard the remainder of the identifier and can overwrite repeated keys. |
| 9–13 | Normalization is incomplete for transcription markup and alternative readings. |
| 20–31 | Three-character substring matching ignores positional alignment, repeated contexts and nearby separator changes. |
| 29–35 | IT commas are grouped into `it_other` alongside failed matches. |
| 36 | `it[:0]` always saves an empty string, destroying the IT diagnostic context. |
| 47–54 | `SequenceMatcher` operates on characters and does not compute minimum edit distance. IT-only loci are omitted. |
| 54–55 | Edit rates are printed but absent from the saved JSON. |

The most revealing failure concerns the pilot's own highlighted example. Both line-16 contexts `s,o,k` and `s,o,kch` appear under unmatched examples at `transcription_comma_compare.json:74–83`.

Because each local context contains the other comma, an IT reading of `sokchol` would fail both searches.

I verified the saved totals of 124, 72, 25 and 27. The claim that all 27 unmatched cases result from glyph differences is unsupported. I did not independently verify the underlying transcription files, in accordance with the workspace restriction.

---

## (b) Is the f75r fade a real pen-depletion effect?

**A substantial measurement artifact is demonstrably present. A residual writing-related effect remains possible.**

I reproduced the original f75r mask, bin counts, darkness values and summary statistics directly from the JPEG.

### B1. The result varies substantially by page region

Using the original retained strips and region identifiers from `line_strips.json`, I obtained the following.

| f75r region | Lines | Negative correlations | Median ρ | Median first−last third |
|---|---:|---:|---:|---:|
| Upper right, ROI 1 | 10 | 10 | −0.344 | +12.93 |
| Middle left, ROI 2 | 12 | 12 | −0.533 | +19.51 |
| Middle right, ROI 3 | 14 | 8 | −0.110 | +7.48 |
| Lower regions, ROIs 4–6 | 17 | 10 | −0.034 | +1.89 |
| **All retained strips** | **53** | **40** | **−0.277** | **+10.22** |

The upper-left region is absent from the curated sample.

The strongest association occurs in the left-hand region where the right ends of many strips intersect the central illustration. The corresponding right-hand region is much weaker.

### B2. The attached right-column crop contains measurement contamination

The crop is strip 7 (`save_line_crops.py:7–16`, `line_strips.json:568–578`).

Reconstructing its actual Check B bins yielded the following:

| Absolute x range, upper bound excluded | Retained pixels | Median darkness | Interpretation |
|---|---:|---:|---|
| 1410–1460 | 1,513 | 55.76 | Green illustration at left |
| 2510–2560 | 0 | Missing | Blank margin |
| 2560–2610 | 282 | 53.19 | Page-edge structure |
| 2610–2660 | 17 | 54.91 | Page-edge structure |
| 2660–2708 | 1,495 | 114.38 | Predominantly black surround |

In that final bin, **1,391 of 1,495 retained pixels have luminance below 45**. The median retained RGB is approximately `(10, 8, 11)`.

This is direct evidence that the text-span algorithm admits non-text material. The same contamination can bias different strips in opposite directions.

### B3. The last-decile drop is largely associated with the background estimate

`scancommon.py:9–20` uses block averaging, a 15×15 percentile-filter window on the reduced image, and bilinear interpolation. The effective background window is approximately 60 original pixels.

This suppresses smooth additive brightness changes. It does not eliminate multiplicative illumination, variation in parchment reflectance, curvature-induced shading or edge effects. The percentile estimate also depends on nearby ink and paint coverage.

I decomposed the reported decile profile by taking the background and luminance of the actual pixels determining each bin's median darkness, then applying the original line-centering and decile averaging.

| Decile | Darkness deviation | Background contribution | Luminance deviation |
|---|---:|---:|---:|
| First | −1.85 | +0.17 | +2.02 |
| Sixth | +6.08 | +2.75 | −3.33 |
| Ninth | −8.58 | −2.21 | +6.37 |
| Tenth | **−13.46** | **−13.08** | **+0.38** |

Darkness equals background minus luminance, allowing for rounding.

The final-decile deficit is almost entirely accounted for algebraically by the lower estimated background at the selected pixels. The ninth decile exhibits a different pattern, including genuinely brighter selected pixels.

This decomposition is observational. It cannot establish the physical cause of either change.

A second diagnostic reinforces the spatial concern. Of 129 valid final-decile bins, 58 begin at absolute x ≥2500. Their mean centered darkness is **−22.96**, compared with **−5.69** for the remaining 71.

### B4. Sensitivity checks performed

I ran exploratory perturbations in memory, retaining the original line selection.

| Analysis | Lines | Median ρ | First−last third | Nominal Wilcoxon p |
|---|---:|---:|---:|---:|
| Original | 53 | −0.277 | 10.22 | 0.0000349 |
| Remove final three bin positions | 53 | −0.111 | 2.89 | 0.056 |
| Remove final four bin positions | 53 | −0.096 | 1.75 | 0.214 |
| Coarse interior text windows | 52 | −0.133 | 2.24 | 0.00378 |
| Threshold 35 | 53 | −0.301 | 12.63 | 0.000094 |
| Threshold 55 | 53 | −0.191 | 7.80 | 0.000031 |

The interior-window test retained complete bins within x ranges 1500–2500, 350–1000 and 1900–2400 for ROIs 1, 2 and 3 respectively, excluded strip 44 and left the lower regions unchanged. These are exploratory choices based on the page layout.

Changing the nominal background window from 31 to 121 pixels, holding the original ink mask fixed, changed the median correlation from −0.297 to −0.235.

The association survives some reasonable perturbations, but its magnitude depends heavily on terminal bins and region definition. Removing terminal bins would also remove genuine terminal depletion, so this sensitivity alone cannot distinguish causes.

### B5. Controls a future model should run

| Possible explanation | Concrete discriminating control |
|---|---|
| Illumination and vignetting | Estimate a smooth illumination field from manually verified blank parchment. Compare raw darkness, relative contrast `(B−L)/B`, and optical-density-like measures in an appropriate linearized intensity space. |
| Page curvature and focus | Map local edge sharpness, stroke-edge spread, background gradients and apparent stroke width against absolute page coordinates. |
| Column and illustration contamination | Trace actual baselines and text polygons. Exclude all illustration boundaries, coloured material, gutter, page edges and black surround before segmentation. |
| Threshold selection | Repeat using independent stroke-core masks, multiple thresholds, soft ink probabilities and colour-channel measurements. Record the retained pixel fraction in each bin. |
| Background estimation | Compare several window sizes and percentile choices with masked parchment interpolation. Test on synthetic constant-darkness strokes placed over real blank parchment regions. |
| JPEG effects | Examine residuals and apparent stroke sharpness by JPEG block phase and absolute position. Compare with independently sourced lossless or minimally processed scans if available. |
| Pen depletion | Compare matched glyph shapes and stroke interiors against distance since line start and estimated cumulative written stroke length. Test whether darkness resets at new line starts or identifiable re-inking events. |

The key statistical comparison should include **absolute page position and relative position within the writing line simultaneously**, separately by column and region. Variable line lengths and different starting positions provide leverage for distinguishing these effects.

Use spatial block resampling and independent folios for uncertainty. A single page cannot establish a general hand-specific phenomenon.

---

## (c) Visual audit of the crops

### f56v, line 16

The visible separation of the opening `s`-like and `o`-like forms is real. I see no obvious continuous ink bridge connecting either of them to the following form.

I reproduced the final thresholded run coordinates relative to the attached crop.

| Run | Crop x interval, upper bound excluded | Following gap |
|---|---|---:|
| First form | 60–83 | 26 px |
| Second form | 109–138 | 25 px |
| Tall third form | 163–201 | 35 px |
| Following retained run | 236–266 | 6 px |

These agree with the final gap list (`checkA_final_lines.json:1`, f56v index 12). The crop coordinates derive from `save_line_crops.py:7–16` and `line_strips.json:478–488`.

**The important qualification is that only the first two gaps correspond to the two disputed commas.** The third gap occurs inside the proposed `kchol` group.

This weakens any argument that those measured widths independently establish the intended segmentation.

Threshold sensitivity is also visible:

| Darkness threshold | Initial measured gaps |
|---|---|
| 35 | 23, 25, 4, 26 |
| 40 | 26, 25, 35, 6 |
| 45 | 27, 25, 35, 1 |

The first two separations are comparatively stable. The third changes substantially when faint material survives.

The final f56v distribution indeed has median 8 pixels and 90th percentile 35 pixels (`checkA_final.json:198–210`). Of its 217 gaps, 37 are at least 25 pixels wide, 36 are at least 26 and 23 are at least 35.

The two disputed gaps are relatively large, but the comparison population contains many intra-stroke and intra-glyph breaks. A comparison against independently identified glyph boundaries would be more informative.

### f56v, lines 15–16 and joins

The repeated visual forms support the pilot's observation of similar sequences. The lower-block crop also shows why segmentation needs additional care.

- The conspicuously dark tall form on line 16 extends upward into the preceding strip.
- Faint loop and connecting strokes largely disappear in the thresholded representation.
- The red material at the left of line 15 survives as a substantial component. I verified that the first retained run on strip 11 contains 1,860 pixels and has median RGB `(168, 98, 77)`.

Consequently, some nominal line-initial clusters are demonstrably unrelated to the first written glyph.

See `crops/f56v_lower_block.png`, `crops/native_strip_check.png` and `checkA_final.py:23–37`.

### f75r right column

The attached crop visibly contains green illustration material at the left, neighbouring-line fragments, a dark vertical page-edge structure and black surround at the right.

These are substantial confounds. The crop also shows several strongly inked forms toward the right. It provides no persuasive visual demonstration of uniform progressive depletion.

### Gap histograms

The general description of strongly right-skewed distributions with substantial overlap is reasonable.

The literal claim that *every* histogram falls steadily from one pixel is inaccurate. For example, the plotted f56v counts at widths 1, 2 and 5 are respectively **18, 19 and 20** (`checkA_gaps_v2.json:133–138`).

There is no visually compelling, universal valley separating two spacing classes. The images support caution about simple gap thresholds. They cannot establish that underlying spacing categories form a single continuum.

---

## (d) Top three next steps to preserve for a stronger model

### 1. Rebuild the f75r experiment with verified text masks and illumination controls

This has the highest immediate value.

Manually or model-assistively annotate every retained row, including actual text endpoints, paint boundaries, adjacent-line intrusions and marginal structures. Restore the missed upper-left lines where possible.

Produce per-bin overlays showing exactly which pixels contribute to each statistic. Fit competing absolute-position and writing-distance models, then replicate on additional independently selected folios.

Require recovery of synthetic constant-contrast and gradually fading strokes before interpreting any physical mechanism.

### 2. Create a glyph-aligned spacing and stroke benchmark

Align the two transcriptions using full locus identifiers and positional sequence alignment, preserving uncertainty and alternatives.

Independently annotate a representative sample of physical boundaries, including the f56v example, agreed joins, agreed spaces, uncertain separators, broken strokes and overlapping glyphs.

Measure baseline-relative separation and stroke continuity under multiple segmentation settings. Evaluate how well these measurements predict held-out boundary annotations. Replace the existing BC and unconstrained continuous-mixture analysis.

### 3. Rebuild both Check B null experiments and establish detection power

For refill analysis, use independently matched control events, symmetric usable windows, exposure-normalized mass and whole-line resampling.

For ghost ink, register recto and verso using stable physical parchment landmarks, assess held-out registration error, allow geometric deformation, exclude illustrations and recompute valid overlap separately for every displacement. Eliminate circular image wrapping.

Inject synthetic show-through and refill effects of known magnitude. Report recovery rates and detection limits before interpreting a null result.

---

**Bottom line:** Preserve the scans, the native crops, the visual spacing observations and the reproducible descriptive f75r trend. Withdraw the existing bimodality-cutoff argument and treat the refill and ghost-ink significance calculations as unvalidated. The strongest new finding from this audit is that the apparent terminal fade has a substantial measurable background and segmentation component. No decipherment inference follows from these measurements.