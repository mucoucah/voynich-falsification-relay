# highres_pilot - Beinecke MS 408 high-resolution scan sample pilot and audit

Author: Thiago Campos (GitHub `mucoucah`). Orchestrated by **Grok Bot**. Pilot measurements: scripted image analysis on DESKTOP-SMEVJ4K (WSL). Audit: **GPT-6.3 Astra** (codex) with a second opinion from **Gemini 4 Neon** (agy), subscription command-line tools only.

**No decipherment, translation or key is claimed.**

This folder archives a pilot on 6 native full-resolution scans from Yale's public IIIF service (f1r, f1v, f56v, f75r, f75v, f103r), plus an independent audit done afterwards for future, stronger models.

## Read this first

The audit found problems in the pilot. The main ones:

- The bimodality coefficients were computed with the wrong kurtosis convention. Corrected values are 0.687-0.736, and even those do not establish either one or two gap classes. **Withdraw** the pilot's "BC < 0.555, so not bimodal" argument.
- `results/gap_histograms.png` was plotted from the earlier v2 gap analysis, not the final one.
- The f75r left-to-right ink fade is reproducible but confounded by a parchment/background trend, line-end bins and segmentation. It is **not established as pen depletion**.
- The pen-refill and recto/verso ghost-ink null results came from methods the audit found unvalidated (circular-shift null, alignment stuck at the search boundary).

Details: `AUDIT_CODEX_20261220.md` (summary of checks we re-ran, then the Codex report) and `AUDIT_GEMINI_20261220.md`.

## Contents

| Path | What it is |
|---|---|
| `REPORT.md` | Original pilot report, with an audit note at the top and local paths replaced |
| `AUDIT_CODEX_20261220.md` | Audit summary with our verification table, followed by the verbatim Codex audit |
| `AUDIT_GEMINI_20261220.md` | Gemini 4 Neon second-opinion audit |
| `MANIFEST_IIIF.json` | Yale IIIF URLs, dimensions, byte sizes and SHA-256 for the 6 scans |
| `download_sample.sh` | Downloads the 6 scans and their info.json files and prints SHA-256 values |
| `iiif_info/` | IIIF info.json files saved during the pilot |
| `src/` | Pilot scripts, with local paths replaced by paths relative to this folder |
| `results/` | Pilot JSON outputs and `gap_histograms.png` |
| `audit_verification/` | Follow-up scripts and JSON from our checks of the audit claims |

Not included: the Yale scan JPEGs (not redistributed), the crop images derived from them, and the transcription files. Transcriptions ZL3b-n.txt and IT2a-n.txt are available from https://www.voynich.nu/transcr.html (SHA-256 values are in the root README).

## Reproduction

```sh
cd highres_pilot
./download_sample.sh            # writes images/, check against MANIFEST_IIIF.json
python3 -m venv .venv && . .venv/bin/activate
pip install pillow numpy scipy  # pilot used Pillow 13.0.0, numpy 2.5.5, scipy 1.18.1
mkdir -p results/crops
python3 -B src/detect_lines.py
python3 -B src/make_line_strips.py
python3 -B src/checkA_gaps.py
python3 -B src/checkA_gaps_v2.py
python3 -B src/checkA_ink_strokes.py
python3 -B src/checkA_initial_clusters.py
python3 -B src/checkA_final.py
python3 -B src/checkA_analysis.py
python3 -B src/checkB_fade_refill.py
python3 -B src/checkB_ghost_ink.py
python3 -B src/plot_gap_histograms.py
VOYNICH_DATA_DIR=/path/to/transcriptions python3 -B src/transcription_comma_compare.py
python3 -B audit_verification/audit_followup_f75r_lighting.py
python3 -B audit_verification/audit_followup_regions.py
python3 -B audit_verification/audit_verify_codex_claims.py
```

On 20 December 2026 we re-downloaded the 6 scans on a separate machine; their SHA-256 values matched the pilot. We then re-ran the scripts above from this folder layout, and every regenerated JSON file and `gap_histograms.png` was byte-identical to the archived copy.

Path changes relative to the original scripts: the pilot folder is located relative to the script file (override with `VOYNICH_SCANS_DIR`), JSON files are read from and written to `results/` (override with `VOYNICH_RESULTS_DIR`), crop images go to `results/crops/`, and transcription paths use `VOYNICH_DATA_DIR` (default `../data`). `list_manifest.py` expects the IIIF manifest at `iiif_info/yale_2002046.json`, which is not included; download it from the manifest URL above.

## Licence

Same as the repository: MIT License with No-Claude / No-Anthropic Restriction (MIT-NC), see `../LICENSE`. It covers our own code and reports only. The Yale scans keep Yale's terms.
