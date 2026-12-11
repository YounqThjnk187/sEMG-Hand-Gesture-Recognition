# LR v2.2 — Consolidated exit register, 2026-12-11
Status: IN PROGRESS. PR #6 and the third QA reconciliation branch are merged.
Original archive SHA256: 566400f23a7da33b497b212f601e81eee71dc84e939946f84c7090009a1494e2.
The original 564 statuses and three merged deltas were checked against QA_STATUS_SNAPSHOT.csv; all keys and expected statuses matched. Fourth delta contains nine updates, eight previously pending and one revision. New snapshot: 98 Yes, 188 Partial, 53 Unclear, 5 No, 26 Not applicable, 194 Pending. 370/564 preliminary domains, 65.6%. No final inclusion or human reviewer judgments.
## Exit gates
| ID | Status | Next acceptance evidence |
|---|---|---|
| N01 | Partial | LR034 participant/calibration manifest, exact visual verification, raw data or documented author response. |
| N02 | Partial | LR047 final publisher version and independent tuning partitions. |
| N03 | Partial | LR002 full text; LR003 nested subset selection; LR041 raw arrays; LR042 TDMS and DS2 force-code mapping. |
| N04 | Partial | Six provisional citation lookup candidates restored; exact bibliographic verification, forward tracing, database exports and deduplication pending. No PRISMA counts. |
| N05 | Partial | 194 domains pending; 370 preliminary judgments, not independent QA. |
| N06 | Open | Independent A/B assessments and consensus. |
| N07 | Open | Supervisor approval and safety/ethics gate; no authorization for human acquisition. |
| N08 | Partial | LR026 preprint/journal DOI 10.3390/bioengineering12111167 overlapping evidence; one family proposed. LR027 final publication and license still unresolved. |
## Reproduction
Use the original 03_QUALITY_ASSESSMENT.csv and reconcile_qa.py with all four deltas. The fourth snapshot is QA_STATUS_SNAPSHOT_04.csv. Preserve older snapshots and original archive. No full workbook uploaded. No LR v2.3 or novelty conclusion.
