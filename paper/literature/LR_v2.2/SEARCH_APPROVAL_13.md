# LR v2.2 — Formal search scope approval record, Pass 13

Date recorded: 2026-12-16  
Governing query source: LR_v2.3_PENDING_CLOSURE.md §6, translated in SEARCH_QUERY_MATRIX_12.md.

## Approval evidence

In the project conversation on 2026-12-16, the user confirmed “Đã duyệt” in direct response to the question asking whether the team/GVHD had formally approved:
1. the exact two conceptual search blocks in PR #17; and
2. proceeding without publication-year, language or document-type restrictions.

This is a user-reported confirmation of the team/GVHD decision, not a separately attached signed approval memo. The project log records the confirmation without inventing a supervisor name, signature or institutional record.

## Approved scope

- Use only Block 1 (rejection, abstention and transitions) and Block 2 (low-channel and robustness) as written in SEARCH_QUERY_MATRIX_12.md.
- Use the documented platform translations for PubMed [tiab], IEEE Xplore metadata search, Scopus TITLE-ABS-KEY and Web of Science Core Collection TS.
- Apply no publication-year, language or document-type filter.
- Do not silently add synonyms, spelling variants, standalone edge/TinyML searches, standalone calibration/cross-session searches or human-only filters.
- Preserve exact executed query strings, interface/search mode, platform warnings/translations, timestamps/time zone, counts, restrictions, export files, checksums and per-block membership.

## Execution blockers still open

- The merged PubMed exporter requires --email; a project/research contact email has not yet been supplied. The script does not save the email in its manifest.
- Institutional access to IEEE Xplore, Scopus and Web of Science Core Collection has not been confirmed in this workspace.
- IEEE metadata-only mode must be checked in the live interface; do not assume the account's saved search preference.
- The query matrix's platform syntax still needs to be tested in each live interface and actual warnings/translations captured.

## Status

**Scope approved; formal searches not yet executed.** No result count, export, checksum, deduplication, citation-tracing result or PRISMA count is claimed by this record. Search approval does not constitute approval for human data collection, final inclusion decisions, independent reviewer consensus, metric-specification freeze or LR v2.3 transition.
