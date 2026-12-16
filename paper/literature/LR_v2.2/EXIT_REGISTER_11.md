# LR v2.2 — Exit Register Pass 11

Date: 2026-12-16
Status: targeted evidence recovery completed for this pass; preliminary QA only. No final inclusion, reviewer consensus, formal search execution or LR v2.3 transition.

| Gate | Status | Remaining acceptance criterion |
|---|---|---|
| N01 LR034 direct competitor | Partial / blocked | Publisher PDF, exact figures, data availability and threshold-fit partition remain unverified. |
| N02 LR047 publication/tuning | Partial | Publisher-version equivalence and DSQI tuning partition not established. |
| N03 datasets/full text | Partial / blocked | LR020 IEEE full text still unavailable. LR030 companion thesis Ch.3 retrieved, but original EMBC PDF/equivalence pending. LR044 publisher-indexed snippets only; full methods/end matter pending. LR041 raw arrays/labels remain open. LR009 average-accuracy discrepancy and LR011/LR001 protocol questions remain open. |
| N04 formal search/citation tracing | Pending | Search protocol is prepared but not approved/frozen for execution. Existing PubMed exporter query families drift from §6 and cutoff is stale. No live PubMed, IEEE Xplore, Scopus or WoS exports; no deduplication, citation tracing or PRISMA counts. |
| N05 preliminary QA | Assigned / preliminary | 564 domains assigned; Pass11 distribution: 150 Yes, 278 Partial, 70 Unclear, 29 No, 37 Not applicable. This is not a quality score or final inclusion. |
| N06 independent review | Pending | Reviewer A/B decisions and consensus not recorded. |
| N07 GVHD / safety / ethics | Pending | No supervisor approval, safety review or human-acquisition authorization. |
| N08 publication family/license | Partial | LR026 family overlap documented; LR027 journal/license unresolved. |

## Paper-specific residuals

- LR020: only abstract and author metadata; no split, leakage or online claims can be made.
- LR030: companion thesis Ch.3 supports cohort/acquisition/features/SVM/online-task evidence; no unseen-user generalization, no public raw-data/code repository, no-rejection baseline first may bias comparison; proceedings PDF still needed.
- LR044: transition-inclusive training is direct prior art; indexed snippets report relative improvements and state proportions, but cohort/acquisition/split/model/uncertainty/data access remain unresolved.
- LR001: test-session results appear to inform classifier/feature and electrode configuration selection; majority vote uses future samples and is non-causal.
- LR009: within-subject trial split; validation/model-selection partition unclear; 88.34% vs 88.98% discrepancy; no online controller.
- LR011: five-fold CV grouping and fold-local feature selection not specified.

## Next work

1. Retrieve LR020 and LR030 original publisher/proceedings PDFs; confirm companion chapter mapping.
2. Retrieve LR044 full text.
3. Approve/freeze formal search scope, exact platform queries, date range and restrictions; align PubMed exporter and then execute exports.
4. Continue LR009, LR011 and LR001 evidence resolution.
5. Conduct independent Reviewer A/B screening and consensus.
6. Obtain GVHD, safety and ethics approvals before any human acquisition.

No change to the original protocol, project context, research decisions, results log or task tracker. No human data collected. No LR v2.3 transition.