# LR v2.2 — Pass 05 integration and independent-review handoff
2026-12-11 | Base: PR #8 merged at 6c535b92ca496ed5f7acafcd58a9d72d656046fc.
Status: IN PROGRESS; not a completed systematic review.

## Reconciliation performed
Original user-supplied archive SHA256 566400f23a7da33b497b212f601e81eee71dc84e939946f84c7090009a1494e2.
Four merged deltas, prior snapshot and script were reconstructed from GitHub content and matched exact Git blob hashes. Both the four-delta and five-delta scripts were executed locally against the original 564-row QA CSV. New pass 05 inspects LR018 official proceedings PDF text (https://www.ijcai.org/Proceedings/2017/0225.pdf, §§4–5); screenshot failed. Eight previously pending domains and one prior judgment revision; QA11 remains pending. No new final inclusion.
Counts: Yes 102, Partial 191, Unclear 53, No 6, Not applicable 26, Pending 186. Non-pending 378/564 (67.0%). All reviewer and consensus fields preserved. All 47 screening decisions remain pending.
Six integration/failure-path checks passed locally (see test_reconcile.py). Checks: success/immutable columns, output protection, duplicate baseline key, stale expected status, duplicate delta key, snapshot mismatch.
Reproduce from the original archive, not from a previously reconciled file:
```bash
python paper/literature/LR_v2.2/reconcile_qa.py /path/to/original/03_QUALITY_ASSESSMENT.csv /path/to/new/03_QUALITY_ASSESSMENT_reconciled_05.csv
python paper/literature/LR_v2.2/test_reconcile.py /path/to/original/03_QUALITY_ASSESSMENT.csv paper/literature/LR_v2.2
```
Expected reconciled CSV SHA256: cbd0a9cb1c1a5d7c8723db90be3708165a0c8883063886437582a2832d78f42c.

## Download artifacts supplied separately in chat
| Artifact | SHA256 |
|---|---|
| sEMG_Literature_Review_Master_v2.2_reconciled_pass05.xlsx | 7b649cef470b7e87c4f75cb75fdbd35b6bbcd81e42d6bada23ac6416a3e39eb4 |
| LR_v2.2_Independent_Reviewer_Package.zip | e3ca08fa33cb890e8bca2c8b4be7d89a4dec99fe8391b37f47bc0d4d121c1b7b |
| LR_v2.2_Pending_QA_Backlog_pass05.csv | 16561085f57a67743a1ffc5ed124e1eb415968f791749a38dea343d64016e437 |
Workbook: 03_QA reconciled; 01_REGISTRY adds formula-driven QA counts, 00_DASHBOARD updated, 09_QA_PROGRESS added. Original methods/claims/access records retained as historical; not a complete re-extraction. Workbook reimported, QA cells checked against CSV and formula-error scan matched zero entries. Binary workbook, reviewer ZIP and full reconciled CSV not uploaded to public GitHub; reproducible QA script and hashes committed here.

## Review procedure (proposed)
Provide separate A/B forms (47 screening and 564 QA rows each), without AI judgment fields. Both assess the same candidate set independently; disclose any prior exposure to AI ratings. Record exact source/version/access, reason and locator per decision; use Yes/Partial/Unclear/No/Not applicable/Pending with existing technical rubric. Freeze both submissions before comparing. Preserve independent assessments, resolve disagreements by key, document rationale and supervisor adjudication if unresolved. No fabricated consensus or composite quality score.

## Exit gates
- N01 Partial: LR034 exact visual evidence and raw participant/calibration manifest unresolved.
- N02 Partial: LR047 final publisher version and tuning partitions unresolved.
- N03 Partial: LR002 full text, LR003 nested selection, LR041/LR042 raw arrays/force code unresolved.
- N04 Partial: six previous citation candidates DOI verified; two new targeted open-set candidates. Exact DOI comparison against original 47 found no matches; title/version-family screening and forward tracing remain open. LR034 reference links not reverified; LR047 §I/II citation routes checked. Formal database exports and PRISMA counts not obtained.
- N05 Partial: 186 pending domains. Full CSV and workbook integration complete for five deltas; source re-extraction remains open.
- N06 Ready for independent review, not completed: separate forms prepared; 0/47 consensus.
- N07 Open: supervisor review and safety/ethics unchanged.
- N08 Partial: LR026 strong overlap, LR027 publication/license still unresolved.
Do not start LR v2.3 as an approved phase; no novelty sign-off or human acquisition authorization.
