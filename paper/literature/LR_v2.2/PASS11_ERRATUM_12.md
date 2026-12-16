# Pass 11 erratum — PubMed exporter cutoff statement

Date: 2026-12-16

The Pass11 handoff and `SEARCH_PROTOCOL_RECONCILIATION_11.md` state that the existing PubMed exporter's default publication-date cutoff was `2026-12-11` and stale.

**Correction:** the `pubmed_export.py` file on `main` at the PR #16 base actually had `--cutoff default='2026-12-16'`. The Pass11 statement about a stale 2026-12-11 default was incorrect.

The substantive finding remains valid: the exporter's four query families (rejection, sparse, session and edge) did not faithfully implement the two formal blocks in `LR_v2.3_PENDING_CLOSURE.md` §6.

Pass12 removes the implicit publication-date cutoff. An explicit paired `--date-from` / `--date-to` is now optional and recorded in the manifest only when supplied. This avoids silently treating a moving date as a protocol decision. No live search or export was executed.
