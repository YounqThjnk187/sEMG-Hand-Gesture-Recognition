# LR v2.2 — Pass 14 handoff

Date: 2026-12-16  
Base: PR #18 merge commit on main.  
Branch: docs/lr-v2.2-citation-tracing-pubmed-handoff-pass14.

## Scope

Pass14 is a continuation after the PR #18 merge. It covers citation-candidate recovery from verified PubMed/PMC reference lists and an offline validation/local handoff for the approved PubMed exporter. It is not a full search execution or another 564-domain QA pass.

## Completed

1. **PR18 verification:** merged state and main ancestry were checked before creating this branch.
2. **PubMed exporter offline tests:** all five test groups passed against the retrieved merged source.
3. **Live export attempt:** current research workspace could not reach NCBI E-utilities. No result counts, PMID exports, XML files or checksums are claimed. The supplied email is not written to repository files or the manifest.
4. **Citation candidate recovery:** six new candidates CT09–CT14 were recorded after direct PMID-reference matching. Existing CT02, LR032 and LR034 were cross-checked without duplication.
5. **Project integrity:** no QA status, reviewer field, inclusion decision, protocol, project context, research decision, results log or task tracker changed.

## Immediate next blocker

Run the approved PubMed exporter from the local Git Bash checkout as described in PUBMED_EXECUTION_GUIDE_14.md, then attach the resulting ZIP. If a search block exceeds 9,999 hits, stop and request an ESearch paging update; do not add a publication-date filter.

## Closure

LR v2.2 remains open. Formal database exports, deduplication, full citation tracing, unresolved source recovery, independent reviewer work and GVHD sign-off remain outstanding. LR v2.3 has not started and human data collection remains NO-GO.