# LR v2.2 — Pass 12 formal-search preflight and access recheck

Date: 2026-12-16  
Base: PR #16 merge commit `365da959ebdbb3f80c7601cc682f6f0c4785ba0c`; `main` was verified identical to this commit before work began.  
Status: query-matrix preparation and targeted access recheck only. No live database search, export, deduplication, citation tracing, PRISMA count, final inclusion or LR v2.3 transition.

## Scope

Pass12 follows the merged Pass11 handoff. It does not repeat the 564-domain QA assessment and does not alter any QA status.

## LR020 / LR030 / LR044 access recheck

- LR020: IEEE Xplore metadata and official SJTU publication listing confirm the paper; ResearchGate still presents a request-full-text state. No public full text located. No QA change.
- LR030: PubMed, the official EMBC 2018 final program and the proceedings table of contents confirm title/authors/DOI and page range. The UNB thesis remains a companion source, not the original proceedings PDF. No QA change.
- LR044: ScienceDirect publisher-indexed text confirms metadata and exposes selected sections. Full methods/end matter and PDF remain inaccessible. No QA change.

See `ACCESS_RECHECK_12.md`.

## Formal search query matrix

Created `SEARCH_QUERY_MATRIX_12.md` with two platform-specific translations of the two blocks in `LR_v2.3_PENDING_CLOSURE.md` §6 for PubMed, IEEE Xplore, Scopus and Web of Science Core Collection. The matrix deliberately excludes unapproved standalone edge/TinyML or calibration search families and adds no unapproved synonyms.

The query matrix remains **draft for team/GVHD review**. Platform subscriptions, actual interface syntax and metadata-vs-full-text settings must be confirmed before execution. No search result counts are available or claimed.

## PubMed exporter correction

The existing exporter was not aligned with §6. Pass12 updates it to the two PubMed Title/Abstract blocks and removes the implicit default publication-date range. Optional explicit `--date-from` and `--date-to` parameters must be supplied together and are written into the manifest. The exporter preserves per-query membership, unique PMID list, raw ESearch/EFetch files and SHA-256 hashes.

Offline tests cover exact query definitions, no implicit date filter, explicit date-filter recording, invalid date-range rejection, incomplete ESearch and EFetch mismatch. They do not validate the live database query translation or execute a search.

## Pass11 erratum

Pass11 incorrectly stated that the exporter default cutoff was 2026-12-11. At the PR #16 base it was 2026-12-16. See `PASS11_ERRATUM_12.md`. The query-family mismatch remains valid.

## QA and project integrity

- Pass11 QA distribution unchanged: 150 Yes, 278 Partial, 70 Unclear, 29 No, 37 Not applicable, 0 Pending.
- Reviewer A, Reviewer B and Consensus remain Pending.
- No changes to the original 564-row QA baseline, EXPERIMENT_PROTOCOL, PROJECT_CONTEXT, RESEARCH_DECISIONS, RESULTS_LOG or TASK_TRACKER.
- No human data collection or approval is implied. LR v2.3 remains not started.

## Next acceptance gates

1. Team and supervisor review/approve the two-block scope and exact database queries.
2. Confirm platform access and metadata/full-text settings.
3. Confirm whether no publication-date/language/document-type filters is acceptable.
4. Only after approval, execute live exports and capture counts, raw exports, checksums and query translations.
5. Deduplicate with preserved source/query membership, then execute citation tracing and screening.
6. Retrieve LR020 and LR044 full texts; retrieve LR030 original proceedings PDF or formally accept the thesis companion as the best accessible source with explicit limitation.
