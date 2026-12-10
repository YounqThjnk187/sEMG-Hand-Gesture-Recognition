# LR v2.2 — closure audit (2026-12-10)
Status: **OPEN — draft PR for review; not a phase-completion sign-off.**
Input: user-supplied LR_v2.2_Full_Text_QA.zip SHA256 566400f23a7da33b497b212f601e81eee71dc84e939946f84c7090009a1494e2. Original 47 registry rows, 564 QA rows, 49 claims, 19 scoped QA papers, 336 pending assistant domains. All original reviewer judgments remain untouched.

## Deliverables
- QA_REVISIT_MATRIX.csv: all 28 previously pending candidates revisited, access scope and locators recorded. Indexed evidence is not full text. LR020 remains metadata-only.
- QA_DOMAIN_DELTA.csv: 88 formerly pending domains proposed for preliminary assessment plus four proposed revisions to existing QA domains; 248 domains still pending if accepted. 316/564 preliminary domains (56.0%); not an independent quality rating.
- Apply by unique (LR ID, Domain), checking expected original value before replacing only assistant preliminary/evidence/locator/source. Preserve baseline and reviewer A/B/consensus. This is a delta, not a replacement master workbook. No PDF or workbook binaries committed.

## Pending action register
| Action | State | Evidence / acceptance still required |
|---|---|---|
| N01 LR034 | Partial | Publisher PDF text describes participant-disjoint train/calibration/test and author-mediated data access. Screenshot requests failed. Verify exact figures, support, manifest and threshold fit; no claim of verified visual inconsistency. |
| N02 LR047 | Partial | DOI 10.1109/JBHI.2023.3316599, journal publication 2023, author manuscript arXiv:2409.14169 in 2024; one study family. Manuscript distinguishes classifier tuning on five ramp-training subjects from postprocessing steady-state rejection matching. Final version comparison and tuning independence pending. |
| N03 LR002/003/041/042 | Partial | Indexed evidence or early version/repository metadata; verify full methods, label/force arrays and subset nesting. DS2 force mapping remains quarantined. |
| N04 Formal search and citation tracing | Open | Ranked targeted web searches only; no database exports, exhaustive citation tracing or PRISMA counts. |
| N05 Remaining 28 | Partial | All 28 revisited; 88 domain proposals; 248 domains still unassessed. Exact full texts and further methods/results extraction needed. |
| N06 A/B independent review | Open | 0/47 consensus; no final inclusion. Do not simulate human reviewers. |
| N07 Supervisor / protocol gate | Open | G01/G02 review and metric freeze require supervisor; D20/D21 remain bench-only. No human acquisition authorization. |
| N08 Version / license | Open | LR026 family and LR027 final publication, Crossmark and license unresolved. |

## Metadata correction proposal
LR047 registry Year should be 2023 (journal); keep 2024 as manuscript posting date. Source https://doi.org/10.1109/JBHI.2023.3316599 and https://arxiv.org/abs/2409.14169. Do not create another LR ID.

## Exit criteria
All required full texts retrieved or documented with explicit exclusions/limitations; all applicable domains judged from source with locators; A/B independent screening and QA plus consensus; search exports and citation tracing auditable; evidence/version/rights issues resolved or explicitly accepted by team. Current status does not meet gate. LR v2.3 Critical Analysis & Research Gap not started. No novelty assertion or research-decision changes.
