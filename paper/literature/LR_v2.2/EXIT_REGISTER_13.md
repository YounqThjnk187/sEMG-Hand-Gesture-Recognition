# LR v2.2 — Exit Register Pass 13

Date: 2026-12-16  
Status: targeted evidence recovery completed; formal search scope approved but live execution pending. **LR v2.2 remains open and is not ready for phase-completion sign-off or LR v2.3.**

| Gate | Status | Remaining acceptance criterion |
|---|---|---|
| N01 LR034 direct competitor | Full publisher PDF recovered; evidence gate improved, overall partial | Raw data/code remain author-mediated; no participant-ID/fold manifest or independent reproduction. Carry forward only the revised publisher-PDF results and corrected denominators. |
| N02 LR047 publication/tuning | Partial | Final journal-version equivalence and independent DSQI tuning partition remain unverified. |
| N03 datasets/full text | Partial | LR003 full article-in-press PDF recovered; final typeset version not checked. LR041 NEMAR BIDS derivative and CC-BY-4.0 metadata confirmed; raw BDF download/checksums and full event audit remain. LR020 full text unavailable; LR030 original EMBC proceedings PDF unavailable (UNB thesis is a companion source); LR044 additional ScienceDirect-indexed abstract/Introduction and selected section snippets were recovered, but full methods/end matter remain unavailable; LR002 and LR042 source/data/label issues remain. LR009 discrepancy and LR011/LR001 protocol questions remain open. |
| N04 formal search/citation tracing | Scope approved; execution pending | User confirmed approval of the two PR #17 blocks and no year/language/document-type filters. PubMed exporter still needs a project contact email; IEEE Xplore, Scopus and WoS institutional access/settings remain unconfirmed. No live exports, counts, checksums, deduplication, citation tracing or PRISMA counts. |
| N05 preliminary QA | Assigned / preliminary; unchanged | Pass11 distribution remains 150 Yes, 278 Partial, 70 Unclear, 29 No, 37 Not applicable across 564 domains. Pass13 made no QA status changes. This is not an independent review or final inclusion decision. |
| N06 independent review | Pending | Reviewer A, Reviewer B and Consensus remain Pending; independent screening and adjudication are not recorded. |
| N07 GVHD / safety / ethics | Pending | Search-scope approval does not approve the metric specification, protocol changes, human data collection or safety/ethics gate. Human acquisition remains NO-GO. |
| N08 publication family/license | Partial | LR026 family overlap is documented; LR027 final publication/version and license remain unresolved. |

## Pass13 disposition

- Recovered and inspected the full publisher PDF for LR034; corrected prior inherited summary interpretations.
- Recovered and inspected the publisher-hosted article-in-press PDF for LR003; its version caveat and unresolved nested subset-selection question are explicit.
- Verified the NEMAR BIDS-EMG derivative for LR041, including declared source-family relationship, version, license and event metadata. Raw BDF bytes were not downloaded.
- Recorded the user's confirmation of approval for the exact two-block search scope and no year/language/document-type filters.
- No QA status, Reviewer A, Reviewer B or Consensus field changed.
- No live database search/export, deduplication, citation tracing or PRISMA count was performed.
- No human data collected; no LR v2.3 transition.

## Status-source precedence note

The 2026-12-10 CLOSURE_AUDIT.md contains a historical pre-Pass11 count of 248 pending QA domains. Do not treat that count as current. The Pass11 QA snapshot and Pass12 exit register supersede it: all 564 preliminary domains have a non-pending assistant status, with the distribution recorded above. Reviewer decisions and final inclusion remain pending.

## Next acceptance sequence

1. Obtain a project/research contact email for the merged PubMed exporter.
2. Confirm institutional access and live search settings for IEEE Xplore, Scopus and Web of Science Core Collection.
3. Execute the exact approved queries with no publication-year, language or document-type filters; capture platform counts, exact translations/warnings, raw exports and SHA-256 checksums.
4. Validate exports, preserve per-query membership, deduplicate and audit records.
5. Complete backward/forward citation tracing for LR034, LR047, LR028, LR029, LR031 and LR033.
6. Resolve remaining source/version/dataset issues and complete full-text evidence extraction.
7. Conduct independent Reviewer A/B screening and QA, adjudicate disagreements, obtain GVHD sign-off and freeze metric/protocol decisions.
8. Only after all closure criteria pass, consider LR v2.3 Critical Analysis & Research Gap.

No original protocol, project context, research decisions, results log or task tracker is changed by this pass.
