# LR v2.2 — Exit Register Pass 08
Date: 2026-12-16
Status: IN PROGRESS — 488/564 preliminary QA domains non-pending (86.5%); 76 pending. No final inclusion, reviewer consensus or GVHD sign-off.

| Gate | Status | Evidence / remaining acceptance criterion |
|---|---|---|
| N01 LR034 direct competitor | Partial / blocked | Publisher PDF, exact figures, data availability and threshold-fit partition remain unverified. |
| N02 LR047 publication/tuning | Partial | Journal metadata and thesis chapter inspected; final publisher method equivalence and DSQI tuning partition not established. |
| N03 datasets/full text | Partial | LR003 accepted manuscript inspected; data on request. LR041 raw arrays/labels and LR042 F0/F1/F2 mapping remain open; LR002 exact publisher PDF still not retrieved. |
| N04 formal search/citation tracing | Pending | PubMed export tool exists and offline fixtures pass, but live export not verified; IEEE Xplore/Scopus/WoS exports, deduplication, forward/backward tracing and PRISMA counts absent. |
| N05 quality assessment | Partial | 76 pending; 41 newly assessed domains in Pass08; no independent consensus. |
| N06 independent review | Pending | Reviewer A/B forms exist; 0 final independent decisions or consensus recorded. |
| N07 GVHD / safety / ethics | Pending | No supervisor approval, safety review or human-acquisition authorization. |
| N08 publication family/license | Partial | LR047 family updated in prior pass; LR026 family overlap documented; LR027 journal/license unresolved. |

## Pass08 paper-specific residuals
- LR003: full text now reviewed; data only on reasonable request; custom acquisition not directly comparable with MyoWare.
- LR008: data/code linked on Zenodo; one participant only; original test uncertainty is window-level pseudoreplication.
- LR035: real-time prosthesis task is valuable, but classifier split grouping and subject-generalization remain limited.
- LR039: inter-session split is useful; intra-session random sample split and small n limit leakage/generalization claims.
- LR043: target-specific unsupervised normalization and aggregate-fold feature-count choice constrain strict LOSO interpretation.
- LR046: repetition grouping and fold-specific ICA are strengths; unseen-user performance remains low; zero-phase filters and host-only timing are not end-to-end online evidence.

No transition to LR v2.3.
