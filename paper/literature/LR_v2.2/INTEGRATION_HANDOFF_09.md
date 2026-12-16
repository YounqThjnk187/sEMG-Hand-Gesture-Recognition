# LR v2.2 — Evidence Pass 09 and integration handoff

Date: 2026-12-16. Base: PR #13 merged to main at d579e0df470a7cbd7b0b91e00119b82077253089.
Status: IN PROGRESS. This is a scoped evidence/code audit and additive QA update, not final inclusion, independent review, or LR v2.3 transition.

## Scope and reconciliation

Pass 09 adds 36 evidence-linked preliminary QA judgments for LR002, LR016, LR017, LR020, LR030, LR042 and LR044. All 36 targeted domains were Pending in the Pass08 snapshot. Reviewer A, Reviewer B and Consensus fields remain unchanged and Pending.

| Status | Count |
|---|---:|
| Yes | 146 |
| Partial | 266 |
| Unclear | 54 |
| No | 22 |
| Not applicable | 36 |
| Pending | 40 |
| Total | 564 |

Non-pending coverage is 524/564 (92.9%). This is preliminary domain coverage, not a quality score or final inclusion rate.

The original 564-row QA CSV remains the baseline. Nine ordered deltas now reconcile. The Pass09 reconciliation SHA256 is 1ee605711ad2cf9f2520ecf499a5f965737b65ab3e4a20721e862b0bbb2a7458.

## Main evidence findings

- LR002: Eight healthy participants; five gestures; 20 repetitions/gesture; bipolar MyoWare 2.0; Arduino UNO at 780 Hz; 20–498 Hz analogue band-pass and 3.6-Hz envelope detector. The 80/20 split follows segmentation/feature extraction, with 10-fold grid-search CV. Repetition grouping is not specified. The C5 two-sensor SVM reports 90% for five gestures. Data are available on request; real-time prosthesis validation is future work.
- LR042: Forty healthy participants in two independent groups of 20. Three bipolar forearm channels; DS1 at 1,000 Hz and constant moderate force; DS2 at 1,500 Hz and three self-rated force levels. DS1 has 2,000 valid repetitions; DS2 retains 2,863/3,000 and has 332,108 overlapping windows. The cohorts, sample rates and some gesture definitions/order differ; no external force measurement. This is a dataset paper, not a classifier evaluation.
- LR017: Thirty-six healthy participants, ten gestures, two days, 256-channel HD-sEMG; 91.38% inter-day and 91.39% inter-subject accuracy are reported. Online validation is stated, but exact target adaptation/test separation, complete nested selection and data/code availability remain unresolved in the accessible publisher sections.
- LR016 (STCNet): NinaPro DB1/DB2/DB4 and the official GitHub implementation were inspected. The default train_ce.py evaluates test_loader every epoch and selects the best checkpoint using that accuracy; test.py then evaluates the same pre-defined test pickle. This is test-set reuse for checkpoint selection in the default public workflow. The repository also has an incomplete end-to-end preprocessing path and no live deployment.
- LR020: Indexed abstract only; 11 participants, 11 gestures; six-channel MEC 92.61±5.18% versus SFS 90.25±3.49%, with one versus nine optimization trials. Exact device, sampling rate and independent test partition remain unverified.
- LR030: PubMed abstract only; 24 participants in a real-time control task; seven confidence thresholds plus no-rejection condition. High thresholds reduce permitted errors by about half but also reject more correct decisions.
- LR044: Publisher abstract only; transition-inclusive training reports relative improvements of 48.5% for rest-to-gesture accuracy and 28.0% for inter-gesture accuracy, plus a 22.4% NRMSE reduction. These are relative improvements, not absolute accuracy values.

## Interpretation

1. LR044 is prior art for transition-aware training; novelty must not be framed as gesture transitions having never been modeled.
2. LR016's default public training path reuses the nominal test set for checkpoint selection; do not quote its default test score as an unbiased independent final estimate without reconstructing validation/test separation.
3. LR042's DS1 and DS2 are not matched within-subject cohorts. Do not attribute all DS1–DS2 differences to force or call the three levels calibrated force measurements.
4. LR002's 90% is an offline result from a small healthy cohort, not evidence of unseen-subject or real-time performance.
5. LR017's online-validation wording is not equivalent to a closed-loop prosthesis or embedded Raspberry Pi benchmark.
6. LR020 and LR030 remain abstract-level evidence.

## Tests and open gates

The six reconciliation/failure-path tests passed: exact 564-key reconciliation, immutable question/reviewer fields, expected distribution, original baseline hash, output protection, duplicate/missing baseline rejection, stale-status rejection, duplicate-delta rejection and snapshot mismatch rejection. Three PubMed exporter offline fixtures passed. No live NCBI export was run.

Formal PubMed/IEEE Xplore/Scopus/WoS exports, deduplication, citation tracing and PRISMA counts remain outstanding. Independent A/B review and consensus remain pending. LR041 raw arrays/labels, LR017 full data-availability statement and exact split, LR016 paper-run/code correspondence, and LR044 full methods remain open. GVHD/supervisor, safety/ethics and human-acquisition approvals remain pending. No changes were made to the original protocol, research decisions, task tracker or results log. No human data collection or LR v2.3 transition was authorized.

See the chat-delivered Pass09 workbook, reconciled CSV, pending backlog and delta files for exact row-level evidence and SHA256 manifests.
