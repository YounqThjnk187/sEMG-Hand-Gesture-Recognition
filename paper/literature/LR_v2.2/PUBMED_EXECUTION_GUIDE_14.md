# LR v2.2 — PubMed execution handoff, Pass 14

Date: 2026-12-16  
Approval: the user confirmed the two PR #17 search blocks and no publication-year, language or document-type filters. See SEARCH_APPROVAL_13.md.

## Current status

- PR #18 is merged; the main branch includes the Pass13 handoff and source-access updates.
- The merged pubmed_export.py was re-read and its offline fixture tests were rerun against the retrieved source. All five test groups passed:
  1. the exact two approved PubMed query blocks;
  2. preservation of per-query membership and unique-PMID deduplication, with no implicit date filter;
  3. explicit date range recorded only when both optional date flags are supplied;
  4. invalid, incomplete or reversed date ranges rejected;
  5. incomplete ESearch results and EFetch PMID mismatches leave the export incomplete and fail closed.
- Live ESearch/EFetch could not be executed from the current research workspace because outbound access to NCBI E-utilities is unavailable. No live count, PMID list, raw XML/JSON export or checksum is claimed.
- The contact email supplied by the user is intentionally not copied into this repository or the manifest. The script uses it only as the required request parameter and does not save it in the manifest.

## Run from the local Git Bash repository checkout

First update the local checkout to merged main:

    cd ~/Downloads/sEMG-Hand-Gesture-Recognition
    git pull origin main
    python --version

Then run the exact approved two-block export with no date flags:

    read -r -p "NCBI contact email: " NCBI_EMAIL
    python paper/literature/LR_v2.2/pubmed_export.py ../LR_v2.2_PubMed_20261216_01 --email "$NCBI_EMAIL"
    unset NCBI_EMAIL

The output directory is created beside the repository checkout, not inside the public Git repository. It must not already exist; if it does, use a new suffix such as _02.

## Expected output and acceptance checks

A successful run prints status: complete, the total query-membership count and the number of unique PMIDs. The export folder should contain:
- one raw ESearch JSON file for each approved block;
- one or more raw EFetch XML batches;
- query_memberships.csv preserving which block retrieved each PMID;
- unique_pmids.txt;
- manifest.json with exact terms, query translations, UTC timestamps, counts, optional filter declaration and SHA-256 checksums.

Before sharing the export, check:
1. manifest status is complete;
2. exactly two approved query records are present;
3. publication_date_filter is null;
4. no unexpected query translation or filter was introduced;
5. every ESearch count equals the number of exported PMIDs for that block;
6. every EFetch batch PMID set matches its requested batch;
7. the file hashes in the manifest are present.

Zip the export directory and attach it to the project conversation for validation. Do not push raw exports to the public repository until the team has decided where auditable search exports should be stored.

## Fail-closed case

The current exporter stops if either query returns more than 9,999 PMIDs. Do not work around this by adding a publication-date filter, because the approved search scope has no year restriction. If this happens, provide the incomplete manifest and error; the exporter should be extended to page through ESearch results without adding a search restriction, then re-tested before a rerun.

## What is still not executed

No PubMed live search, IEEE Xplore, Scopus or Web of Science search, export, deduplication, citation tracing completion or PRISMA count is claimed in this guide.