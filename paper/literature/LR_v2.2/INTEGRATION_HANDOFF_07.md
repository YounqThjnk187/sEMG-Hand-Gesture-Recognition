# LR v2.2 — Evidence pass 07 and integration handoff
2026-12-11 | PR #10 merged at b234cc1138751b1418717ed287898d96a7f4395d.
Status: IN PROGRESS. No final inclusion, consensus, novelty assertion or phase transition.

## New evidence
- LR040 SRM: publisher PDF text (https://pmc.ncbi.nlm.nih.gov/articles/PMC13306682/pdf/), §§2.1–2.9, 4.3 and data statement. Four participants, 8 channels, 500 Hz; labeled source/unlabeled adaptation/holdout-day split. 12 subject-seed runs are not 12 participants. Data access requires institutional approval; linked code could not be opened. Ten new domain judgments.
- LR045 HAMSNet: publisher PDF text (https://www.mdpi.com/2073-8994/18/5/777/pdf?version=1777628245), §§2.1,3,4.2. Same Ozdemir dataset as LR041, not independent cohort. Window-level 80/20 holdout risks overlap across partitions (acknowledged by authors); separate LOSO result not interchangeable with that holdout. Subject-paired ablation uncertainty reported. Seven new judgments.
- LR013: publisher PDF §2, p.12 (https://www.mdpi.com/1424-8220/17/3/458/pdf?version=1487943825). GPU frame inference and display demo not full command latency. One new judgment.
- LR016: publisher-linked repository https://github.com/KNU-BrainAI/STCNet inspected; MIT license displayed, instructions and files available; no run or data validation. One new judgment.
- LR006: publisher PDF text (https://acnsci.org/journal/index.php/jec/article/download/1092/1029/6593), §§4.1–4.4, data statement. 60/20/20 window split can share overlapping samples; ANN chosen using reported test accuracy, GD and compatibility before LOSO. QA06 No applies to independent model selection, not to the validity of all reported results. Seven new judgments.
- LR010: institutional postprint (https://depot-e.uqtr.ca/id/eprint/11393/1/MASSICOTTE_D_57_POST.pdf), §§VI–VII. CapgMyo reused across sub-databases; labeled target trials for adaptation and other trials for evaluation, not strict zero-shot. GPU latency not deployment latency. Seven new judgments.
- LR047: institutional thesis chapter 4 states reprinted with IEEE permission; §§4.4.3.1–2 confirm classifier tuning and DCIR/VoCIR matching to CBR, without explicitly independent DSQI tuning partition. QA06 remains Partial. TechRxiv preprint DOI 10.36227/techrxiv.22492711.v1 explicitly links journal DOI. NEW_RECORD.csv corrected from manuscript year 2024 to publication year 2023. Original uploaded workbook registry still historical; version ledger records relationship, not another candidate. See VERSION_FAMILY_AUDIT_07.csv.
PDF screenshot attempts failed for the PDF sources; evidence from text, not independently verified images. No data reproduction or reclassification experiment.

## QA integration
34 updates: 33 previously pending and one evidence revision. 447/564 non-pending (79.3%), 117 pending. Yes 126, Partial 224, Unclear 53, No 12, Not applicable 32. Counts do not constitute an overall study-quality score. All reviewer fields and 47 candidate IDs preserved. Seven-delta reconciliation executed from original 564-row CSV; byte comparison and all six integration/failure-path tests passed. Git blob hashes match local tested copies for delta, snapshot, reconciliation and test scripts.
```bash
python paper/literature/LR_v2.2/reconcile_qa.py /path/to/original/03_QUALITY_ASSESSMENT.csv /path/to/new/03_QUALITY_ASSESSMENT_reconciled_07.csv
python paper/literature/LR_v2.2/test_reconcile.py /path/to/original/03_QUALITY_ASSESSMENT.csv paper/literature/LR_v2.2
```

## Artifacts supplied separately in chat
| Artifact | SHA256 |
|---|---|
| sEMG_Literature_Review_Master_v2.2_reconciled_pass07.xlsx | d2566196b28b5013a630bfe1f18a8361e0181d1f6b3eae430ffea192e74d3bec |
| 03_QUALITY_ASSESSMENT_reconciled_07.csv | 0ee37b65f87b1ce7ad27e5590246a2f46c7eee6da357951b9637017b28b78d56 |
| LR_v2.2_Pending_QA_Backlog_pass07.csv | c32f88d73dc307dba316d85a856663c88a71602547bf7532dc39225bb6f28fff |
Original archive SHA256 566400f23a7da33b497b212f601e81eee71dc84e939946f84c7090009a1494e2. Workbook QA cells and dashboard headers updated, exported and reimported; all 564 rows and counts matched. Original methods/claims/access and screening sheets remain historical. Workbook and full CSV not uploaded as binaries. Pass 05 independent reviewer forms remain valid; do not expose AI scores to reviewers.

## N04 formal search access and local exporter
Direct ESearch request (myoelectric[Title/Abstract] AND rejection[Title/Abstract]) and Europe PMC REST (TITLE_ABS:myoelectric AND TITLE_ABS:rejection) failed to return exports in this environment. No hits/counts inferred.
Added pubmed_export.py with four proposed PubMed blocks (rejection, sparse channels, session robustness, edge). Default proposed publication cutoff 2026-12-11, to be agreed before formal search. Preserves raw ESearch JSON, query translation/count/time, membership CSV, unique PMIDs, EFetch XML and per-file SHA256. Stops on incomplete/duplicate records or cap exceeded; incomplete manifest cannot support PRISMA. Offline fixture tests passed (dedup, missing XML PMID, incomplete search count). Live API execution not verified. On a network-enabled machine:
```bash
python paper/literature/LR_v2.2/pubmed_export.py pubmed_lr22_export --email YOUR_EMAIL --cutoff 2026-12-11
```
Use a new output directory. Review queries/cutoff first; send resulting complete manifest and files for screening. Do not include API keys or contact email in shared output. PMID deduplication is within PubMed only; cross-database title/DOI/family deduplication, other database exports and forward/backward tracing remain open. No PRISMA counts.

## Exit gates
N01 Partial: LR034 raw manifest and exact visual verification. N02 Partial: thesis reproduction and preprint/journal family found; exact independent DSQI tuning partition not established. N03 Partial: LR002 exact full text, LR003 nesting, LR041/LR042 raw arrays/force mapping. N04 Partial: local PubMed exporter prepared, live exports and screening pending. N05 Partial: 117 pending. N06 Ready for independent review, no human decisions or consensus recorded. N07 Open: supervisor and safety/ethics. N08 Partial: LR047 family updated; LR026 overlap previously documented; LR027 journal/license unverified. No LR v2.3 start.
