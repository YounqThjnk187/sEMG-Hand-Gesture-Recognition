# LR v2.2 — Exit Register Pass 09

Date: 2026-12-16  
Status: IN PROGRESS — 524/564 preliminary QA domains non-pending (92.9%); 40 pending. No final inclusion, reviewer consensus or GVHD sign-off.

| Gate | Status | Evidence / remaining acceptance criterion |
|---|---|---|
| N01 LR034 direct competitor | Partial / blocked | Publisher PDF, exact figures, data availability and threshold-fit partition remain unverified. |
| N02 LR047 publication/tuning | Partial | Journal metadata and thesis chapter inspected; publisher-version equivalence and DSQI tuning partition not established. |
| N03 datasets/full text | Partial | LR002 and LR042 publisher full text inspected; LR041 raw arrays/labels remain open. LR017 exact split and data-availability end matter not verified. LR016 official code audited but exact paper-run correspondence and complete preprocessing remain open. LR044 full methods/PDF not retrieved. |
| N04 formal search/citation tracing | Pending | PubMed exporter and offline fixtures exist, but no live PubMed export, IEEE Xplore/Scopus/WoS exports, deduplication, forward/backward citation tracing or PRISMA counts. |
| N05 quality assessment | Partial | 40 pending after 36 Pass09 updates; all AI judgments preliminary; no independent consensus. |
| N06 independent review | Pending | Reviewer A/B forms exist; no final independent decisions or consensus recorded. |
| N07 GVHD / safety / ethics | Pending | No supervisor approval, safety review or human-acquisition authorization. |
| N08 publication family/license | Partial | LR047 family updated in prior pass; LR026 family overlap documented; LR027 journal/license unresolved. |

## Pass09 paper-specific residuals

- LR002: exact grouping of windows/repetitions remains unclear; data only on request; no online/prosthesis evaluation.
- LR016: default train_ce.py uses test data for epoch-level checkpoint selection; separate validation/test design and exact paper-run correspondence need author/source verification. Public preprocessing path incomplete.
- LR017: exact target adaptation/test partition, nested selection and data availability need full publisher PDF/supplementary review.
- LR020: indexed abstract only; acquisition, split, denominator and uncertainty need full paper.
- LR030: PubMed abstract only; detailed acquisition/split/denominator need full conference paper.
- LR042: force levels are self-rated; DS1/DS2 are independent cohorts with different sample rates and gesture order; downstream model evaluation requires subject/repetition grouping.
- LR044: only publisher abstract inspected; full cohort, acquisition, split, absolute metrics and uncertainty remain pending.

## Next-pass priority

1. Retrieve LR044 full text and inspect all ten remaining domains.
2. Retrieve LR020 and LR030 full texts to resolve acquisition, split, threshold-selection and uncertainty details.
3. Revisit LR001, LR009 and LR011 with full text and exact trial/session grouping.
4. Continue LR019, LR013 and LR018, then close remaining QA05/QA10/QA04/QA08/QA11 gaps.
5. Keep formal search, independent A/B review, GVHD/safety/ethics and final screening as separate gates.

No transition to LR v2.3.
