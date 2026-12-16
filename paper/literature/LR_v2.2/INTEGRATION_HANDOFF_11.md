# LR v2.2 — Targeted evidence recovery Pass 11

Date: 2026-12-16. Base: PR #15 merged to main at 14d1fef60aceec44d5d1550230db801c95d36d30; main compares identical to that merge commit.
Status: targeted evidence update only. No final inclusion, independent reviewer consensus, formal database export, PRISMA count or LR v2.3 transition.

## Scope

Pass11 did not repeat the completed 564-domain QA exercise. It revisited LR020, LR030 and LR044 and reconciled the formal-search preparation artefacts.

## LR030 — companion dissertation chapter retrieved

A public University of New Brunswick PhD dissertation by Jason William Robertson (August 2019) was retrieved. Chapter 3 has the exact target paper title, “Rejection of Systemic and Operator Errors in a Real-Time Myoelectric Control Task”. The dissertation Vita lists the corresponding Robertson, Englehart and Scheme EMBC 2018 paper, pp.5640–5643. This is a strong companion/expanded source, but the original proceedings PDF was not retrieved; do not call it the exact proceedings PDF.

Evidence now available from Chapter 3:
- 24 intact-limbed participants; age 25.8±3.2 years; 50% female; 92% right-hand dominant; eight had prior PR-control experience.
- Eight UNB electrodes around the dominant forearm; 1 kHz; 60/180/300 Hz third-order Butterworth notch filters.
- Hudgins MAV, slope sign changes, waveform length and zero crossings; 160-ms windows with 16-ms overlap.
- SVM trained using eight contraction sets per class; four active motions plus no motion; separate participant-specific calibration before the real-time virtual cursor task.
- 48 target trials/block, eight blocks; seven thresholds 0.50–0.80 in 0.05 increments. No-rejection baseline was always first; rejection thresholds were randomized.
- Baseline counterproductive sample incidence 18.2%; 33.4% of errors systemic (5.9% of all samples); overshoot 6.0% of errors (1.1% of all samples). Controller-output total errors fell by nearly two-thirds at thresholds above 0.70, while false rejection exceeded 50% at thresholds 0.65 and above.
- Repeated-measures ANOVA, Mauchly sphericity test, Greenhouse–Geisser correction, Bonferroni post-hoc tests, α=0.05.
- The dissertation explicitly warns that presenting no-rejection first could bias comparisons through learning effects. Chapter 3 has no usability metrics; no subject-independent test or public raw-data/code repository was identified.

QA changes for LR030: QA02 Unclear→Partial; QA04 Unclear→Yes (within-user calibration-to-online-task only); QA05 Unclear→Partial; QA07 Partial→Yes; QA08 Unclear→No; QA09 Partial→Yes; QA10 Unclear→Partial. Reviewer A/B/Consensus remain Pending. QA04 Yes must not be read as unseen-user generalization; QA08 is No. QA05 remains Partial because no independent validation/tuning partition is reported and baseline-first order is a possible confound.

## LR020 — full text remains unavailable

Targeted checks reached the IEEE Xplore abstract/author page, ResearchGate and an official SJTU author profile. ResearchGate indicates that the full-text PDF must be requested from the authors; the author/institution profile confirms the publication but no open manuscript was found. No LR020 QA status changed. The abstract-level figures remain MEC 92.61±5.18% and SFS 90.25±3.49%; no split, leakage or online claim is added.

## LR044 — publisher-indexed snippets, not full text

The ScienceDirect search index exposes selected Introduction, Dataset construction, Evaluation and Conclusions snippets, although direct full-page/PDF retrieval failed. New source-supported details: the dataset contains steady state:RBT:IGT samples in an approximate 7:2:1 ratio; transition duration was instructed as 1.5 s and averaged about 1.25 s after extraction; UMAP describes transition states as distinct topological regions/bridges; classification improvements are 48.5% R2G and 28.0% IGT (relative improvement ratios); regression NRMSE falls 22.4% (relative reduction).

The article itself cites prior work on rest-to-gesture transition classification and prior analysis of inter-gesture transition effects. Therefore transition modeling is not wholly unexplored. The authors' narrower statement about prior inter-gesture transition learning in regression must be attributed to them, not elevated to a verified universal novelty claim. No LR044 QA status changed; 10 domains remain Unclear and QA03/QA07 remain Partial.

## QA reconciliation

Pass11 contains 14 evidence updates (12 LR030 rows and 2 LR044 rows). Five previously Unclear LR030 domains are now evidence-supported preliminary judgments; two already Partial domains were upgraded to Yes.

| Preliminary status | Pass10 | Pass11 |
|---|---:|---:|
| Yes | 147 | 150 |
| Partial | 277 | 278 |
| Unclear | 75 | 70 |
| No | 28 | 29 |
| Not applicable | 37 | 37 |
| Pending | 0 | 0 |
| Total | 564 | 564 |

This is preliminary domain coverage, not a quality score, inclusion rate or reviewer consensus. All Reviewer A, Reviewer B and Consensus fields remain Pending.

## Formal search preflight

LR_v2.3_PENDING_CLOSURE.md §6 still marks the formal search protocol prepared, not executed. Pass11 found that the existing PubMed exporter query families do not faithfully match the two proposed search blocks, and its default cutoff (2026-12-11) is stale for a new run. SEARCH_PROTOCOL_RECONCILIATION_11.md documents the mismatch and the freeze gates. No live PubMed export or IEEE Xplore/Scopus/Web of Science export was run. No deduplication, citation tracing or PRISMA count is claimed.

## Integrity and constraints

- Original 564-row QA baseline is unchanged; Pass11 is an additive delta.
- Reviewer A/B/Consensus and final inclusion decisions remain Pending.
- EXPERIMENT_PROTOCOL.md, PROJECT_CONTEXT.md, RESEARCH_DECISIONS.md, RESULTS_LOG.md and TASK_TRACKER.xlsx are unchanged.
- No human data collection or protocol approval is implied. No LR v2.3 transition is authorized.

## Next actions

1. Retrieve the original LR020 IEEE full text and LR030 EMBC proceedings PDF; verify the dissertation chapter-to-paper equivalence.
2. Retrieve LR044 full methods/end matter; inspect cohort, acquisition, model, split, uncertainty and data availability.
3. Freeze and approve formal search scope/query/date restrictions; align exporter before any live export.
4. Continue LR009 discrepancy, LR011 fold grouping and LR001 selection-procedure audits.
5. Obtain independent Reviewer A/B decisions and consensus.
