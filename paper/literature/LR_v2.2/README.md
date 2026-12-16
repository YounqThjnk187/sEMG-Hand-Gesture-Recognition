# LR v2.2 — Full-text extraction and quality assessment
2026-12-10. Scoped evidence audit; not completed systematic review or verified novelty.
- Preserve LR001–046; add LR047 (DCIR author manuscript, journal DOI 10.1109/JBHI.2023.3316599). 47 candidate records, 30 advance / 14 separate / 3 hold (provisional); 0 final inclusions.
- 8 local PDFs extracted directly from original 7z, all SHA-256 and Git blob hashes match v2.1. 11 web full-text sources with selected sections inspected; 4 indexed/abstract only; 24 not revisited.
- Downloadable master workbook: 9 sheets, 47 methodology records, 564 QA domain rows (19 scoped preliminary assessments; 28 pending), 49 claim rows. Full workbook and CSV archive delivered separately in ChatGPT; this PR is a compact handoff, not binary workbook upload.
- Five web PDF screenshot attempts failed; text extraction available. Local LR023/LR027 figures re-rendered. Reviewer A/B and consensus pending throughout.
- [Evidence and prior art](EVIDENCE_SYNTHESIS.md), [QA and handoff](QA_HANDOFF.md), [New record](NEW_RECORD.csv).
- No change to RESEARCH_DECISIONS, EXPERIMENT_PROTOCOL or human acquisition gate. No new PDF copies, no LFS change.

## Current follow-up (2026-12-11)
See [exit register](EXIT_REGISTER_03.md), [latest status snapshot](QA_STATUS_SNAPSHOT_04.csv), [fourth delta](QA_DOMAIN_DELTA_04.csv) and [citation candidates](CITATION_CANDIDATES_03.csv). Original counts above are historical. Current proposed preliminary QA coverage: 370/564; 194 pending. Reconciliation utility applies four deltas; independent review and final inclusion remain open.

## Pass 05 — tested integration
[Integration and review handoff](INTEGRATION_HANDOFF_05.md) · [Latest QA snapshot](QA_STATUS_SNAPSHOT_05.csv) · [DOI-verified candidates](CITATION_CANDIDATES_05.csv). Current 378/564 preliminary domains; 186 pending. Earlier counts are historical. Five-delta script and six local tests passed; see handoff for reproducibility and remaining gates.

## Pass 06 — deeper source extraction
[Evidence and integration handoff](INTEGRATION_HANDOFF_06.md) · [Latest QA snapshot](QA_STATUS_SNAPSHOT_06.csv) · [Sixth delta](QA_DOMAIN_DELTA_06.csv). 414/564 non-pending preliminary QA domains; 150 pending. Six-delta reconciliation and six local tests passed. Earlier counts are historical. Independent review, database exports, and final inclusion remain open.

## Pass 07 — deeper evidence and formal search preparation
[Current handoff](INTEGRATION_HANDOFF_07.md) · [QA snapshot](QA_STATUS_SNAPSHOT_07.csv) · [Version-family audit](VERSION_FAMILY_AUDIT_07.csv) · [PubMed exporter](pubmed_export.py). 447/564 non-pending preliminary domains; 117 pending. All seven deltas reconciled and six local QA tests passed. PubMed exporter tested with offline fixtures only; live database exports and independent review still pending.

## Pass 08 — full-text evidence and QA reconciliation
[Pass 08 integration handoff](INTEGRATION_HANDOFF_08.md) · [Exit register](EXIT_REGISTER_08.md) · [QA delta](QA_DOMAIN_DELTA_08.csv) · [QA snapshot](QA_STATUS_SNAPSHOT_08.csv) · [Methodology delta](METHODS_DELTA_08.csv) · [Claim evidence delta](CLAIM_EVIDENCE_DELTA_08.csv) · [Source access delta](SOURCE_ACCESS_DELTA_08.csv).
488/564 non-pending preliminary QA domains (86.5%); 76 pending. Eight ordered deltas now reconcile from the original 564-row baseline. Six QA integration tests and three PubMed exporter offline fixtures pass. No live PubMed export, independent reviewer decisions, final inclusion or LR v2.3 sign-off.


## Pass 09 — targeted full-text and code audit
[Pass 09 integration handoff](INTEGRATION_HANDOFF_09.md) · [Exit register](EXIT_REGISTER_09.md) · [QA delta](QA_DOMAIN_DELTA_09.csv) · [QA snapshot](QA_STATUS_SNAPSHOT_09.csv) · [Methodology delta](METHODS_DELTA_09.csv) · [Claim evidence delta](CLAIM_EVIDENCE_DELTA_09.csv) · [Source access delta](SOURCE_ACCESS_DELTA_09.csv).
524/564 non-pending preliminary QA domains (92.9%); 40 pending. Thirty-six new domain judgments were reconciled from the original 564-row baseline using nine ordered deltas. Six reconciliation/failure-path tests and three PubMed exporter offline fixtures pass. LR016's default public training path reuses its test loader for checkpoint selection; LR042's two force datasets are independent cohorts with different acquisition rates; LR044 transition results remain abstract-level. No live PubMed export, independent reviewer decisions, final inclusion or LR v2.3 sign-off.


## Pass 09 snapshot correction and Pass 10
[Pass 10 integration handoff](INTEGRATION_HANDOFF_10.md) · [Exit register](EXIT_REGISTER_10.md) · [QA delta](QA_DOMAIN_DELTA_10.csv) · [QA snapshot](QA_STATUS_SNAPSHOT_10.csv) · [Methodology delta](METHODS_DELTA_10.csv) · [Claim evidence delta](CLAIM_EVIDENCE_DELTA_10.csv) · [Source access delta](SOURCE_ACCESS_DELTA_10.csv).
Pass09 snapshot is regenerated from Pass08 + delta09 because the snapshot committed in PR #14 did not reflect its delta. Pass10 adds 40 preliminary judgments. Final distribution: 147 Yes, 277 Partial, 75 Unclear, 28 No, 37 Not applicable, 0 Pending. All 564 domains have a preliminary status; this is not a quality pass rate or final consensus. LR020/LR030/LR044 remain abstract-only and their affected domains are Unclear.


## Pass 11 — targeted evidence recovery and search preflight
[Pass 11 integration handoff](INTEGRATION_HANDOFF_11.md) · [Exit register](EXIT_REGISTER_11.md) · [QA delta](QA_DOMAIN_DELTA_11.csv) · [QA snapshot](QA_STATUS_SNAPSHOT_11.csv) · [Methodology delta](METHODS_DELTA_11.csv) · [Claim evidence delta](CLAIM_EVIDENCE_DELTA_11.csv) · [Source access delta](SOURCE_ACCESS_DELTA_11.csv) · [Search protocol reconciliation](SEARCH_PROTOCOL_RECONCILIATION_11.md).

Pass11 retrieves a public first-author dissertation chapter companion for LR030 and adds selected publisher-indexed evidence for LR044; LR020 full text remains unavailable. Preliminary QA distribution: 150 Yes, 278 Partial, 70 Unclear, 29 No, 37 Not applicable, 0 Pending. The original proceedings PDF for LR030 remains pending. The formal search protocol is not yet frozen; exporter drift was identified and no live database exports, deduplication, citation tracing or PRISMA counts were produced. Reviewer A/B and consensus remain pending.


## Pass 12 — formal-search preflight and access recheck
[Pass 12 handoff](PASS12_HANDOFF.md) · [Exit register](EXIT_REGISTER_12.md) · [Platform query matrix](SEARCH_QUERY_MATRIX_12.md) · [Targeted access recheck](ACCESS_RECHECK_12.md) · [Pass 11 erratum](PASS11_ERRATUM_12.md).

Pass12 translates the two §6 formal-search blocks to PubMed, IEEE Xplore, Scopus and Web of Science Core Collection and aligns the PubMed exporter. The query matrix is draft pending team/GVHD approval. No live export, deduplication, citation tracing or PRISMA counts were produced. LR020 and LR044 full texts and the original LR030 proceedings PDF remain unavailable; no QA status changed. Pass11's stale-cutoff statement is corrected: the main-branch exporter default at PR #16 was 2026-12-16, not 2026-12-11.


## Pass 13 — targeted evidence recovery and formal-search approval
[Pass 13 handoff](PASS13_HANDOFF.md) · [Exit register](EXIT_REGISTER_13.md) · [Source access recheck](ACCESS_RECHECK_13.md) · [Search approval record](SEARCH_APPROVAL_13.md) · [Source access delta](SOURCE_ACCESS_DELTA_13.csv).

Pass13 recovered the full publisher PDF for LR034, the publisher-hosted article-in-press PDF for LR003, verified the NEMAR BIDS-EMG derivative for LR041, and recovered additional publisher-indexed snippets for LR044 (not full methods or full text). LR034's revised sampling rate, split hierarchy, OOD interpretation and rejection/latency trade-offs are documented; LR003's high-fidelity 3–4 channel results and article-in-press version caveat are documented; LR041's BIDS version, CC-BY-4.0 license, raw-vs-filtered distinction and source-family relationship are documented. Raw datasets were not downloaded or independently hashed.

The user confirmed approval of the two Pass12 search blocks and no publication-year, language or document-type filters. This records scope approval only: no live database searches, exports, deduplication, citation tracing or PRISMA counts have yet been produced. The PubMed exporter still requires a project contact email; IEEE Xplore, Scopus and Web of Science access/settings remain to be confirmed.

No Pass13 QA status changes. The Pass11 preliminary distribution remains 150 Yes, 278 Partial, 70 Unclear, 29 No and 37 Not applicable across 564 domains. Reviewer A/B and Consensus remain Pending. No original protocol, project context, research decisions, results log or task tracker changed. Human data collection remains NO-GO; LR v2.3 has not started.


## Pass 14 — citation candidates and PubMed execution handoff
[Pass 14 handoff](PASS14_HANDOFF.md) · [Exit register](EXIT_REGISTER_14.md) · [Citation tracing](CITATION_TRACING_PASS14.md) · [Citation candidates](CITATION_CANDIDATES_13.csv) · [PubMed execution guide](PUBMED_EXECUTION_GUIDE_14.md).

Pass14 recovered six additive forward-citation candidates CT09–CT14 from direct PMID matches in PubMed/PMC reference lists. Existing CT02, LR032 and LR034 links were cross-checked without duplicate rows. This is targeted citation-candidate discovery, not exhaustive backward/forward citation tracing. The two-block search scope is approved; the PubMed exporter passed all five offline fixture-test groups, but live NCBI E-utilities could not be reached from the current workspace. No live search counts, exports, checksums, deduplication or PRISMA counts are claimed. The guide provides the exact local Git Bash command to run the approved export; the user-supplied email is not stored in GitHub or the manifest.

No QA status changed. The Pass11 distribution remains 150 Yes, 278 Partial, 70 Unclear, 29 No and 37 Not applicable across 564 domains. Reviewer A/B and Consensus remain Pending. No original protocol, project context, research decisions, results log or task tracker changed. Human data collection remains NO-GO; LR v2.3 has not started.
