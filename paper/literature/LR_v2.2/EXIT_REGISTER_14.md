# LR v2.2 — Exit Register Pass 14

Date: 2026-12-16  
Status: targeted citation-candidate recovery and PubMed offline execution validation completed. LR v2.2 remains OPEN.

| Gate | Status | Remaining acceptance criterion |
|---|---|---|
| N01 LR034 direct competitor | Full publisher PDF recovered in Pass13 | Raw data/code, participant-ID/fold manifest and independent reproduction remain unavailable. |
| N02 LR047 publication/tuning | Partial | Final journal-version equivalence and independent DSQI tuning partition remain unverified. |
| N03 datasets/full text | Partial | LR003 article-in-press only; LR041 raw BDF not downloaded/hashed; LR020 full text unavailable; LR030 original proceedings PDF unavailable; LR044 full methods/end matter unavailable; LR002/LR042 source/data/label issues remain. |
| N04 formal search/citation tracing | Scope approved; PubMed exporter offline-tested; live execution blocked; citation tracing partial | User supplied the NCBI contact email, but the current workspace cannot reach E-utilities. Local export must be run and attached. IEEE Xplore, Scopus and WoS access/settings still unconfirmed. Six citation candidates CT09–CT14 were discovered; exhaustive tracing, deduplication and screening remain. |
| N05 preliminary QA | Preliminary; unchanged | Pass11 distribution remains 150 Yes, 278 Partial, 70 Unclear, 29 No and 37 Not applicable across 564 domains. |
| N06 independent review | Pending | Reviewer A, Reviewer B and Consensus remain Pending. |
| N07 GVHD / safety / ethics | Pending | Search approval is not metric/protocol approval or human-data authorization. Human acquisition remains NO-GO. |
| N08 publication family/license | Partial | LR026 family overlap documented; LR027 final publication/version and license unresolved. |

## Pass14 work

- Verified PR #18 is merged before starting this pass.
- Reran the five offline PubMed exporter fixture-test groups; all passed.
- Confirmed the supplied contact email is not written into GitHub files or the export manifest.
- Attempted live NCBI E-utilities access; the current workspace could not reach the endpoint. No live results or exports are claimed.
- Recovered six additive forward-citation candidates CT09–CT14 from direct PMID matches in PubMed/PMC reference lists.
- Cross-checked existing CT02, LR032 and LR034 links to avoid duplicate candidate rows.
- No QA status, Reviewer A/B, Consensus, final inclusion or LR registry decision changed.

## Next sequence

1. Run the approved PubMed export from the user's local Git Bash checkout using PUBMED_EXECUTION_GUIDE_14.md and attach the resulting ZIP.
2. Validate both query result sets, query translations, PMIDs, raw XML, checksums and manifest; if a query exceeds 9,999 hits, extend ESearch paging without adding date restrictions.
3. Confirm institutional access and live query settings for IEEE Xplore, Scopus and Web of Science Core Collection; then run exact approved platform translations.
4. Deduplicate across all database exports and citation candidates; preserve source/query membership.
5. Continue full backward/forward citation tracing for LR034, LR047, LR028, LR029, LR031 and LR033.
6. Complete full-text evidence recovery, independent Reviewer A/B screening and QA, adjudication, and GVHD closure/sign-off.
7. Only after all gates pass, consider LR v2.3.

No original protocol, project context, research decisions, results log or task tracker changed. No human data collected.