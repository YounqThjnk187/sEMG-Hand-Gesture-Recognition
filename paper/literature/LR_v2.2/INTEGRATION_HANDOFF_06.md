# LR v2.2 — Evidence pass 06 and integration handoff
2026-12-11 | Base: PR #9 merged at c4c545821df7675f68b6452cf9c595309dd05ad2.
Status: IN PROGRESS. No final inclusion, independent consensus, or novelty claim.

## Evidence reviewed
Five existing records, not five new studies. Selected sections inspected; PDF screenshots failed, so no claim of independent visual extraction.
- LR012: publisher HTML Movement classification and Usage Notes (https://www.nature.com/articles/sdata201453). Repetition-level holdout; 200 ms windows; mean and SD. Seven newly assessed domains.
- LR014: publisher PDF text pp.9–14 (https://www.mdpi.com/1424-8220/19/16/3548/pdf?version=1566291981). Three-fold participant-day trial holdout, trimmed transitions, and reported empirical tuning using train/test accuracy differences. QA06 No refers to independent model selection for this benchmark, not the quality or usability of the dataset. Seven newly assessed domains.
- LR015: institutional accepted manuscript §§II and IV (https://cris.unibo.it/bitstream/11585/712563/7/Robust%20Real-Time.pdf). Chronological held-out sessions, ten DB6 participants and three custom-dataset participants, separate steady/full results and GAP8 benchmark. Seven newly assessed domains.
- LR036: NIH author manuscript mirror, §§II–V (https://scispace.com/pdf/determining-the-optimal-window-length-for-pattern-3qc0521sqq.pdf), PubMed PMID 21193383. Per-subject/session split, randomized closed-loop TAC conditions, and subject-level mixed effects. Eight newly assessed domains.
- LR041: article DOI 10.1016/j.dib.2022.107921, PDF text and Mendeley v2 https://data.mendeley.com/datasets/ckwc76xr2z/2. CC BY 4.0 stated by dataset repository. Neutral is a class, but two four-second gaps retain preceding poses, so gaps cannot automatically be treated as rest. Six classifier-specific domains not applicable to this data descriptor; QA07 partial. Seven newly assessed domains and two evidence revisions. No raw arrays or exact label files downloaded.

## QA reconciliation and tests
38 updates total: 36 Pending to a supported judgment and two revisions. 414/564 non-pending (73.4%), 150 pending. Counts: Yes 114, Partial 206, Unclear 53, No 9, Not applicable 32, Pending 150. Non-pending includes unresolved judgments and N/A, not proof of quality. QA03 has no Pending status but some ratings remain partial. Original 47 candidate IDs and all human reviewer fields unchanged.
Local six-delta reconciliation was executed from the original 564-row CSV; output byte-for-byte matches the reconciled pass 06 CSV. All six failure-path/integration checks passed. Git blob hashes of both new CSVs and both scripts match local tested copies.
```bash
python paper/literature/LR_v2.2/reconcile_qa.py /path/to/original/03_QUALITY_ASSESSMENT.csv /path/to/new/03_QUALITY_ASSESSMENT_reconciled_06.csv
python paper/literature/LR_v2.2/test_reconcile.py /path/to/original/03_QUALITY_ASSESSMENT.csv paper/literature/LR_v2.2
```
Original archive SHA256 recorded in pass 05: 566400f23a7da33b497b212f601e81eee71dc84e939946f84c7090009a1494e2.

## Download artifacts (provided separately in chat)
| Artifact | SHA256 |
|---|---|
| sEMG_Literature_Review_Master_v2.2_reconciled_pass06.xlsx | 48cdddb5aa7f872e0bc7369f3354bf2c250573d9768d69f72136b98c92bcb8d0 |
| 03_QUALITY_ASSESSMENT_reconciled_06.csv | 4486a653b63781fa10623e70aaf9d75609128d4d32b0d3f47c38a3ece40984f8 |
| LR_v2.2_Pending_QA_Backlog_pass06.csv | 54f3d3d79c0859e54e89a6c08bd61dd6836aaa86250e5eb31195602ecdac3fe2 |
Workbook QA, status headers and formula-driven dashboards updated and reimported; all 564 rows matched CSV, totals matched. Baseline methods/claims/access and screening sheets remain historical. Workbook and full CSV not uploaded to GitHub. Existing independent A/B forms from pass 05 remain valid for the unchanged 47 candidate set; do not share AI scores before independent review.

## Search / access retry log (2026-12-11)
- Europe PMC REST search query TITLE_ABS:myoelectric AND TITLE_ABS:rejection with format=json and pageSize=10: inaccessible. Not an exported search.
- PubMed search query (myoelectric[Title/Abstract] OR electromyography[Title/Abstract]) AND (gesture[Title/Abstract] OR prosthesis[Title/Abstract]) AND rejection[Title/Abstract]: inaccessible. No result count inferred.
- LR027 proposed preprint DOI 10.21203/rs.3.rs-8927524/v1: DOI endpoint inaccessible; exact license and final publication not verified. Ranked title search returned ResearchGate preprint metadata only.
- LR047 institutional repository title search restricted to unbscholar.lib.unb.ca returned no results; this is not evidence that no published version exists.
- LR041 forward-citation lead: Improving Fast EMG Classification for Hand Gesture Recognition: A Comprehensive Analysis of Temporal, Spatial, and Algorithm Configurations for Healthy and Post-Stroke Subjects, PMC12656458. Indexed excerpt identifies use of Ozdemir data; full text access challenged. Lead not added to official candidate ledger pending identity and deduplication.
- MDPI LR042 publisher HTML and PMC LR014/LR041 HTML unavailable on direct open; alternate PDF text obtained for LR014/LR041. PDF screenshot attempts for LR014/LR015/LR036/LR041 failed.
No PRISMA counts, exhaustive search, or forward-tracing completion asserted.

## Exit gates
- N01 Partial — LR034 exact visual evidence and split/calibration support unresolved.
- N02 Partial — LR047 final publisher version and tuning partition unresolved.
- N03 Partial — LR041 descriptor and license verified; raw event arrays not checked. LR002 full text, LR003 nested selection and LR042 force code remain open.
- N04 Partial — eight DOI-verified provisional candidates from pass 05 remain unchanged. Formal database export, deduplication and independent screening open.
- N05 Partial — 150 pending QA domains; workbook integration and reconciliation checks complete through pass 06.
- N06 Ready for independent review, not completed; preserve A/B and consensus.
- N07 Open — supervisor review and safety/ethics unchanged.
- N08 Partial — LR026 family overlap recorded; LR027 exact publication/license unresolved.
No LR v2.3 phase transition, protocol change, or permission for human acquisition.
