# LR v2.2 — Exit Register Pass 10

Date: 2026-12-16  
Status: Preliminary QA assigned for all 564 domains; 75 Unclear, 37 Not applicable. No final inclusion, independent reviewer consensus or GVHD sign-off.

| Gate | Status | Remaining acceptance criterion |
|---|---|---|
| N01 LR034 direct competitor | Partial / blocked | Publisher PDF, exact figures, data availability and threshold-fit partition remain unverified. |
| N02 LR047 publication/tuning | Partial | Publisher-version equivalence and DSQI tuning partition not established. |
| N03 datasets/full text | Partial / blocked | LR041 raw arrays/labels remain open. LR020 IEEE full text, LR030 conference paper and LR044 full methods/end matter not retrieved. LR009 average-accuracy discrepancy requires verification. LR011 fold grouping and LR001 selection procedure remain uncertain. |
| N04 formal search/citation tracing | Pending | No live PubMed export, IEEE Xplore/Scopus/WoS exports, deduplication, citation tracing or PRISMA counts; offline exporter fixtures only. |
| N05 preliminary QA | Assigned / preliminary | All 564 domains assigned; 75 Unclear and 37 Not applicable. Independent review and consensus remain required. |
| N06 independent review | Pending | Reviewer A/B decisions and consensus not recorded. |
| N07 GVHD / safety / ethics | Pending | No supervisor approval, safety review or human-acquisition authorization. |
| N08 publication family/license | Partial | LR026 family overlap documented; LR027 journal/license unresolved. |

## Paper-specific residuals

- LR001: evaluation data appear to inform classifier/feature and electrode configuration selection; majority vote uses future samples and is non-causal.
- LR009: trial-based within-subject split; validation/model-selection partition unclear; 88.34% vs 88.98% average accuracy discrepancy; no online controller.
- LR011: five-fold CV grouping and fold-local feature selection not specified.
- LR013: distinguish unlabeled target-session adaptation from zero-shot evaluation.
- LR018: dynamic transition modeling and inter-session evaluation are future work in the paper.
- LR019: hardware signal-validation pilot only; raw data/code not publicly identified.
- LR020/LR030/LR044: abstract-only; unresolved domains remain Unclear pending full text.

## Next work

1. Retrieve LR020, LR030 and LR044 full texts; revise Unclear judgments only when source evidence supports it.
2. Reconcile LR009's average-accuracy discrepancy and confirm model-selection protocol.
3. Audit LR001 selection procedure against its session split and document non-causal majority voting.
4. Verify LR011 fold grouping and fold-local feature selection.
5. Execute formal database searches, export/deduplicate records, citation tracing and PRISMA counts.
6. Arrange independent Reviewer A/B assessment and consensus.
7. Obtain GVHD, safety and ethics approvals before any human acquisition.

No transition to LR v2.3.
