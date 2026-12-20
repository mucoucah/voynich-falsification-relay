# PRIOR_WORK.md — what Alex Bouchard's (@paz_al3x) Voynich project already did

Compiled by Relay on Dec 17, 2026 (CT) from:
- @paz_al3x X posts read via the X API on Dec 17, 2026 ~7:25 PM CT (full text from note_tweet):
  2131898751098683664 (launch, Dec 12), 2132331081567191262 (repo link, Dec 13),
  2132675292061999259 (Round 4 poll, 50+ h), 2132946003867115541 (Round 4 forfeit & archives pivot),
  2132963389211086962 (Round 5, Baresch 1639 letter), 2132996502809129315 (Round 6 forfeit, 51 phases, 160 studies),
  2133245252785828194 (6-min documentary), 2133708822946734369 (public-research call, Dec 17).
- Public repo https://github.com/alxbouchard/voynich-research (cloned read-only to
  <local prior-work copy of alxbouchard/voynich-research>, main = 816e49d, commit dated 2026-12-16 09:40 -0500 = Dec 16 8:40 AM CT).
  Key files: README.md, DECOUVERTES.md, docs/BILAN.md (phase table P1–P51), docs/REPRISE.md, docs/PISTES.md (open leads).

## Status stated by the project
- Repo description: "Aucun déchiffrement validé" (no validated decipherment). README: "Aucun passage déchiffré" (no passage deciphered).
- Round 6 forfeit post: "51 phases. 160 studies. We couldn't verify the meaning of a single word.. Some patterns found in the script can be reproduced without encoding a message."
  (The repo README dated Dec 16 says "51 phases et 161 études" — study 161 is the ink-return study.)
- Astra's closing words (Round 6 post): learned more about how the manuscript was written than what it says; research can restart "if new evidence can tell the remaining hypotheses apart".
- Round 4 (50+ h post, Dec 14 9:13 PM CT): still running Round 4; poll closed with 5 "Keep going" / 0 "Pull the plug".
- Round 4 forfeit post (Dec 15 3:08 PM CT): Astra forfeited decipherment "with the evidence we have", then pivoted to archives: a sheet attached to a 1640 letter, considered lost.
- Round 5 post (Dec 15 4:17 PM CT): Latin "schedula" just means an attached note, and Marci uses the same formula elsewhere about Arabic books; stronger lead = Georg Baresch's letter of 27 April 1639 to Kircher
  ("I am enclosing here a few lines of the unknown writing"). That sample is missing from accessible documents; "Folio 354r still needs to be checked".
  Preferred reading of Baresch's Latin: the author would hardly have gone to so much trouble to hide banalities. The "manuscript made to give authority to its interpreter" idea stays serious but unproven.
- Public-research post (Dec 17 5:40 PM CT): every relevant reply on the Voynich posts triggers analysis by his agent team (GPT-6.3 Astra leading, with Grok Bot, Claude, Hermes, OpenClaw).
- Launch post: previous attempt with Claude Fable 5.2 produced a theory of Voynich as a failed 15th-century artificial classification system, which Fable 5.2 later abandoned.
- UNVERIFIED: contents of the 6-minute documentary video (not watched); per-round details of Rounds 1–3 beyond the Gadget Review article (which reports round one 27 h 40 min forfeit and round two forfeit after 51 phases and 88 studies).

## Phase summary (from repo docs/BILAN.md, translated/condensed; numbers are the repo's)
| P | Question | Outcome / limit |
|---|---|---|
| 1 | Check transcriptions, earlier demo; Naibbe control | demo text mismatch; Naibbe known-key recovery does not solve unknown key |
| 2 | Simple substitutions, 2 languages, 30 configs; label inventory | controls pass; no reading; 729 label loci inventoried |
| 3 | Transcription pilot, 12 pages | 384 loci compared; non-blind reread |
| 4 | Fixed homophonic substitution | wrong Latin output can score better than exact text |
| 5–6 | 1–2 letter units, CV/VC inventories; segmentation constraint | model conformity gives no meaning |
| 7–8 | Predict clean spaces; uncertain spaces | good graphic prediction also possible for cipher / message-free generator |
| 9 | Predict next initial from previous final | predictive gain, no phonetics/meaning |
| 10 | Two alphabets, switch after EVA y | controls pass; no decipherment |
| 11–12 | Public decoders (Scott Schechter, ZFD); Scott deletion rules | metrics unchanged under meaning permutation; coverage 16–19% |
| 13 | CSA_OptMatcher lexical matching | Voynich keys unstable in 7/8 cases |
| 14–15 | Pharmaceutical labels vs prose | no significant local match (p=0.279 ZL, 0.193 IT); learned transforms degrade contrast |
| 16–17 | f116v, f104r, f1r margin table | published parallels; no bijection; assumed plaintext not assured |
| 18–19 | Position-specific substitution (initial/final) | final-position signal also reproduced by Markov / Timm–Schinner message-free texts |
| 20–22 | Unknown keys, removed spaces, segmentation, word-merge correction | calibration failed; not applied to Voynich |
| 23–26 | Labels vs prose; repeated labels vs drawing features | label beginnings distinct; contrast −0.019, p=0.625; sample too small |
| 27–30 | Positional-key invariant; added signs; rare signs; alignment rules | outside control bands / calibration not validated; no clear–cipher alignment exists |
| 31–35 | Month names as alignment; April splits; a/o variants | no authenticated clear–cipher pair; no common form survives split combinations |
| 36–37 | Line-initial sign equivalence | reliability control failed |
| 38, 40 | Caspari & Faccini table / astronomical readings | comparable rates on message-free texts; hypothesis kept, not validated |
| 39 | Medieval abbreviations | 74.29% expansions agree, below threshold |
| 41 | f57v repeated circle | EVA f and p same place (already published by Stolfi) |
| 42 | f49v marginal signs as counters | counting rules fail |
| 43 | Stalnecker proposal audit | reproduced results don't verify phonetic values |
| 44 | f17r margin readings | three AI readers abstain |
| 45–46 | Repeated plants and labels | advantage not reproduced on nine labels |
| 47 | Naibbe without key/spaces | published repertoire rejects 404/3,151 ZL lines, 807/4,051 IT lines |
| 48 | CMM public decoder audit | message-free strings reach ~99% lexical agreement; circular score |
| 49 | Homophonic key search with CTTS | 8 Voynich candidates fail fixed filter |
| 50–51 | Luo phonetic engine | calibration incomplete (2/5 runs); Voynich not entered |

## Thematic studies (repo research/ folders; selected, from docs/PISTES.md and REPRISE.md)
- Message vs generator (Dec 8): rules out, for B pages read as Latin and the split tried, the family where each word encodes 1–2 letters; inconclusive for A pages / Italian.
- Other segmentations (Dec 13): composite signs ruled out with a powerful test; whole-word and three-piece splits lack power.
- Nulls and two-letter abbreviations (Dec 14): ruled out with powerful tests.
- Transposition (Dec 15): fixed orders tried fail; anagram scores don't separate manuscript from message-free control.
- Line grids of 2–12 columns: written order wins everywhere.
- Lists and numbers: column table and formula list ruled out.
- Words and colours: no word/start/end tied to blue or red of plants. Labels and objects: no link at fixed threshold. Zodiac: no link between label form and ring.
- Fabrication study: a message-free process reproduces almost all B-page measures (12/13 for B in v3; 10–11/13 for A); 8 gaps remain.
- S127 word order: 52.35% predicted vs 55% required on held-out pages.
- S146 sign height vs free space above: positive on 20/21 pages.
- Page order: 78v–81r join compatible with all 120 successive orders; reading order open.
- S159 ring order preference reproduced by message-free sequences.
- S161 ink returns: stopped before measuring the Voynich (positive control 75.8% < 80% required).

## Open leads the repo itself lists (docs/PISTES.md, REPRISE.md) — good novelty targets if done with controls
- Joint segmentation of signs, spaces, abbreviations and phonetic units.
- Wider historical lexicons, other languages, abbreviation-aware models (after calibration).
- Independent palaeography of discriminating loci.
- Comparative tests of several message-free generators vs several meaningful ciphers under one budget.
- Organisation by quire, hand and section without treating statistical clusters as established languages.
- Image features beyond colour (share of green, drawing size) vs words.
- Check the Baresch 1639 letter, "folio 354r" (archival; CO​TES_354R.md says microfilm reference 3550/07 identifies the volume, exact coverage unknown).
- Decision rule the repo asks of any new test: state what result would abandon the hypothesis, what result would prefer it over its best competitor, and whether the data/controls can actually yield both.

## Rules for our duet derived from this
- Do not re-run the families above and present them as new. A repeat is DUPLICATE unless it adds a genuinely new control, stratification or dataset, and says which prior item it extends.
- Message-free generators reproduce many Voynich statistics: every claimed pattern needs a message-free / shuffled / Markov control.
- Never claim a decipherment; the project itself has none.
