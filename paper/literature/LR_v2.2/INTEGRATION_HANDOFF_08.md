# LR v2.2 — Evidence Pass 08 and integration handoff

Date: 2026-12-16. Base: PR #11 merged; main baseline is the Pass 07 snapshot.
Status: IN PROGRESS; this is a scoped evidence update, not final inclusion or independent review.

## Evidence inspected
- **LR003** — accepted manuscript PDF from Springer, §§2.1–2.9 and §4. Twenty-four healthy participants; six bipolar sites (two upper arm, four forearm), 1 kHz; eight gestures; four sessions; 20 repetitions/gesture; 200-ms windows, 50-ms increment; 63 channel subsets under LOSO. The 3-channel 91.65% result has maximum regret 10.5%; 4-channel 94.44% and max regret 3.0%. The acquisition platform is a custom high-fidelity AFE (CMRR >112 dB), not MyoWare. Offline; no closed-loop validation; data on reasonable request.
- **LR008** — publisher full text, §§2.1–2.4 and §4.1. One able-bodied participant; eight-channel Myo Armband ~200 Hz; 30 sessions split 20/5/5 before windowing; training-only z-score. Original 496-window test: 494 correct, 99.60% accuracy, 99.58% macro-F1. Authors explicitly note window-level CIs are pseudoreplicated; session-cluster CI for original run unavailable. Data and code linked on Zenodo.
- **LR035** — PMC full text, §II and §III. LDA, 150-ms windows/50-ms increment; 1 kHz in virtual experiment; electrode count/layout varies by experiment. 12 s/class train and 12 s/class test, but grouping by contraction is not fully described. Real-time virtual/physical prosthesis control with decision-based velocity ramp; no unseen-subject model evaluation. Mean ± SD accuracy and inferential tests reported.
- **LR039** — PMC full text, §§2.1–2.6. Twelve intact participants, six per group; four 8×8 arrays (256 channels), Quattrocento, 2048 Hz, ten gestures, two sessions about seven days apart. Inter-session train/test uses whole first/second sessions; within-session protocol randomly splits samples 80/20. Reported inter-session decline 2.86% vs 13.53%; data availability refers to the article and corresponding-author inquiry.
- **LR043** — PMC/publisher full text. Ten participants, eight-channel Mindrove ARB.210901, 500 Hz, three HRC gestures; 1,872 configurations under LOSO. Best five-feature subset: 69.86% vs 68.10%, 94.79% fewer features, training time −51.62%. Target-specific unlabeled normalization and aggregate-fold feature-count selection mean this is not strictly calibration-free LOSO; zero-phase filtering is offline; data on request.
- **LR046** — PMC full text, §§2.1–2.5 and §§3.1–3.10. Ten healthy male participants; 32-channel dry sleeve at 500 Hz; 24 static ASL gestures + Rest; 4,776 valid repetitions. Five-fold repetition-level split, training-only fold ICA, validation-selected checkpoints; separate unseen-user LOSO and external dataset. Per-user 86.71→90.77%, known-user multi-user 85.23→89.01%, unseen-user LOSO 28.94→33.80%. Offline zero-phase filters; CPU p95 49.23 ms excludes acquisition/preprocessing/transfers.

## QA integration
41 updates; all 41 were previously Pending. New distribution: Yes 144, Partial 242, Unclear 53, No 17, Not applicable 32, Pending 76. Non-pending 488/564 = 86.5%. This is preliminary domain coverage, not a study-quality pass rate. All Reviewer A, Reviewer B and Consensus cells were preserved.
Six-delta? No: the reconciliation chain now contains **eight** ordered deltas (base delta plus _02 through _08). Local reconciliation was run from the original 564-row CSV. Six integration/failure-path tests passed; original archive hash remained unchanged. The latest snapshot exactly matched the reconciled status map.

## Reproducibility
```bash
python paper/literature/LR_v2.2/reconcile_qa.py /path/to/original/03_QUALITY_ASSESSMENT.csv /path/to/new/03_QUALITY_ASSESSMENT_reconciled_08.csv
python paper/literature/LR_v2.2/test_reconcile.py /path/to/original/03_QUALITY_ASSESSMENT.csv paper/literature/LR_v2.2
python paper/literature/LR_v2.2/test_pubmed_export.py
```
Original archive SHA256 recorded in prior handoffs: `566400f23a7da33b497b212f601e81eee71dc84e939946f84c7090009a1494e2`.

## Chat-delivered artifacts and SHA256
| Artifact | SHA256 |
|---|---|
| sEMG_Literature_Review_Master_v2.2_reconciled_pass08.xlsx | 7167ebfeb1bbbe7ac3aa80a794cfdb6d24c2643c1170f66c1ee29974cc6e438e |
| 03_QUALITY_ASSESSMENT_reconciled_08.csv | 22c11633de985992b80cf0c7d31f1a0bc8a4923d874588183a9790cd9ef7eef9 |
| QA_DOMAIN_DELTA_08.csv | 508902845d90e1256fb2c23c6e713cd1189da4549df7e08d7cca04693ea0fb97 |
| QA_STATUS_SNAPSHOT_08.csv | e06b6b6af8bb8885aef9acf469903760ef389c243d1a0ca077e20974f319bd7a |
| LR_v2.2_Pending_QA_Backlog_pass08.csv | c7a935563b841780a8e59af9502f1610153b5d18ded827be89e6cffb9983c131 |
| METHODS_DELTA_08.csv | 62e17e70e0e95ce121614bcce6f201fbd56dc95b7bde3b3be6dffc3c7eea5cea |
| CLAIM_EVIDENCE_DELTA_08.csv | f8924fb6d6d10902962aad8ead679dbad7a9cfa3e54dff0845bfa3bb53228e97 |
| SOURCE_ACCESS_DELTA_08.csv | 771bc8b34618cf44ae0e9894d7872e76c4a78a4228def56a292a139fc04ab9dd |

Workbook was reopened after export; 564 QA rows and all six status counts matched the reconciled CSV. Reviewer A/B/Consensus remained Pending. The workbook and full reconciled CSV are delivered separately in chat; the PR carries text deltas, method/claim/access addenda and reproducible scripts, not a binary workbook.

## N04 formal search status
The PubMed exporter default cutoff is refreshed to 2026-12-16. Offline fixtures passed: query-membership preservation and cross-block PMID deduplication; incomplete ESearch counts correctly leave an incomplete manifest; EFetch PMID mismatch blocks completion. **No live NCBI request was completed**, no search hits are asserted, and no PRISMA counts are supplied. IEEE Xplore, Scopus and Web of Science exports, cross-database deduplication, screening and citation tracing remain open.

## Remaining gates
- N01 LR034: exact publisher PDF/figures and threshold-fit evidence remain blocked.
- N02 LR047: journal/preprint/thesis family found; publisher-version equivalence and DSQI tuning partition still need verification.
- N03 LR002/041/042: exact full-text/dataset/raw-label and force-code audits remain open; LR003 full text is now inspected but data access is request-only.
- N04 formal database exports and forward/backward citation tracing still not executed; PubMed exporter remains offline-tested only.
- N05: 76 QA domains remain pending; source re-extraction and independent review are distinct gates.
- N06: independent A/B review has not started; do not expose AI preliminary judgments to reviewers.
- N07: GVHD and safety/ethics approval pending. No human acquisition authorization.
- N08: LR027 publication/license and LR026 version-family audit still open.
No LR v2.3 phase transition or novelty sign-off.

## Remaining 76-domain backlog (prioritization)
By paper: LR044 11; LR016 9; LR020 9; LR017 8; LR030 8; LR002 6; LR011 5; LR009 5; LR001 5; LR042 5; LR019 3; LR013 1; LR018 1.
By QA domain: QA11 uncertainty 10; QA05 leakage 9; QA04 split suitability 8; QA12 bounded conclusions 8; QA10 reproducibility 8; QA09 online/real-time evidence 8; QA06 model selection 6; QA08 generalization 6; QA07 metrics 5; QA02 acquisition 4; QA01 cohort 4.
Next evidence pass should prioritize LR044 (gesture transitions), LR017 (inter-subject/inter-day transfer), LR002 (sensor placement), LR042 (force-conditioned dataset), then LR016 (STCNet code/data), LR020 (muscle-matched layout) and LR030 (systemic/operator errors). These are priorities for source extraction only; they do not change inclusion or novelty decisions.
