# LR v2.2 — Pass 13 targeted evidence recovery handoff

Date: 2026-12-16  
Base: PR #17 merge commit 8a47e4ed5cd36ebe846f25df324fded6dee32d10. Before starting, GitHub confirmed PR #17 is merged and main points to the same merge commit.  
Branch: docs/lr-v2.2-evidence-recovery-pass13  
Status: targeted source-access recovery and search-approval logging only.

## Scope

Pass13 does not repeat the 564-domain QA assessment. It addresses source-access blockers discovered in the Pass12 exit register and records the user's formal-search scope confirmation.

## Work completed

1. **LR034:** Full publisher PDF recovered and inspected. The current version corrects the earlier 1 kHz/channel statement to 333.3 Hz/channel, distinguishes pooled-window leakage from repetition/session/LOPO results, reports calibration and residual high-confidence errors, and quantifies the rejection/latency trade-off. See ACCESS_RECHECK_13.md.
2. **LR003:** Publisher-hosted article-in-press PDF recovered. Full acquisition, electrode, preprocessing, feature, subset-search and LOSO methods/results are now available. The PDF is explicitly unedited early access; nested global subset selection and final typeset-version equivalence remain unresolved.
3. **LR041:** NEMAR BIDS-EMG derivative nm001228 v1.0.1, CC-BY-4.0 and its declared relationship to Mendeley Data v2 were verified from repository metadata. The BIDS event/participant metadata is accessible; raw BDF bytes were not downloaded or hashed.
4. **LR044:** An additional ScienceDirect-indexed recheck exposed the abstract, Introduction and selected Dataset construction/Evaluation/Conclusions snippets. The 7:2:1 steady-state:RBT:IGT ratio and relative improvement ratios are recorded; full methods and end matter remain inaccessible.
5. **Formal search approval:** The user confirmed approval of the two PR #17 search blocks and proceeding without publication-year, language or document-type filters. The approval record distinguishes this confirmation from a signed institutional memo and from unrelated human-data/ethics approvals.

## QA and project integrity

- No QA delta was issued and no preliminary QA status changed.
- The latest preliminary distribution remains 150 Yes, 278 Partial, 70 Unclear, 29 No and 37 Not applicable across the 564-domain baseline.
- Reviewer A, Reviewer B and Consensus remain Pending.
- The uploaded nine-sheet master workbook and original 564-row QA baseline are not modified.
- EXPERIMENT_PROTOCOL, PROJECT_CONTEXT, RESEARCH_DECISIONS, RESULTS_LOG and TASK_TRACKER are not modified.
- No human data collection, protocol change, final inclusion, reviewer consensus or LR v2.3 transition is implied.

## Formal search status

The two-block scope is approved according to the user's confirmation, but searches are not executed. The PubMed exporter requires a project contact email that has not yet been supplied. Institutional access to IEEE Xplore, Scopus and Web of Science Core Collection and their live interface settings remain unconfirmed. No search count, raw export, checksum, deduplication result, citation-tracing result or PRISMA count is claimed.

## Next blocker

Supply a project/research contact email for the PubMed E-utilities exporter (a group address is preferable; a personal email is not required). Then confirm institutional platform access and execute the exact approved queries with no year/language/document-type filters.

## Closure

LR v2.2 remains open. Full-text access improved for LR034 and LR003, and LR041's public BIDS derivative is now documented, but formal searches, citation tracing, deduplication, remaining source recovery, independent screening/QA, metric freeze and supervisor sign-off remain outstanding. See EXIT_REGISTER_13.md.
