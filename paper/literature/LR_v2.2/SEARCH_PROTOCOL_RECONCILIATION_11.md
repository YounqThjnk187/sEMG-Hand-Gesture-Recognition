# Formal systematic-search preflight — Pass 11

Date: 2026-12-16
Status: preparation audit only — no live database search/export executed.

## Governing search protocol

LR_v2.3_PENDING_CLOSURE.md, §6, labels the formal search protocol prepared, NOT executed. It proposes two conceptual search blocks:

1. (electromyograph* OR sEMG OR myoelectric) AND (gesture* OR prosthe* OR hand motion) AND (reject* OR abstain* OR "false activation" OR "no motion" OR "out of distribution" OR transition* OR "temporal voting")
2. (electromyograph* OR sEMG OR myoelectric) AND (gesture* OR hand motion) AND ("channel selection" OR "low channel" OR "few channels" OR MyoWare OR "low cost" OR "cross session" OR "cross subject")

Databases named: PubMed, IEEE Xplore, Scopus and Web of Science, subject to access. The protocol requires recording actual date, platform, exact query, restrictions, hit count, export checksum and duplicates. PRISMA counts remain unset until exports and screening decisions exist.

## Exporter drift found

The existing pubmed_export.py is not a faithful implementation of the §6 proposed blocks:

- It defines a narrower base requiring electromyography[Title/Abstract] OR sEMG[Title/Abstract] OR myoelectric[Title/Abstract] AND gesture[Title/Abstract] OR prosthe*[Title/Abstract]; it omits the proposed gesture* plural expansion and hand motion term.
- Its rejection block adds confidence but omits abstain*, out of distribution and temporal voting.
- Its sparse block uses sensor placement, electrode placement, sparse and low-cost, but omits the protocol's low channel, few channels, MyoWare and low cost spellings.
- Its session and edge blocks add themes not present in the two §6 blocks and divide the scope into four different query families.
- Its default cutoff is 2026-12-11, which is stale relative to this preparation audit date (2026-12-16).

Therefore the exporter must not be used for a formal export as-is. Existing offline fixture tests establish failure-path behavior only; they do not validate query completeness or execute PubMed.

## Required freeze before execution

1. Approve the review scope and whether edge deployment is a separate search block or a supplementary targeted search.
2. Freeze the two core Boolean blocks and field tags for each database; document exact platform syntax rather than assuming one query ports unchanged.
3. Agree search date and any publication-date, language, document-type or human-study restrictions. Do not silently add restrictions.
4. Confirm institutional access to IEEE Xplore, Scopus and Web of Science; record unavailable platforms rather than substituting web search results.
5. Align the PubMed exporter to the approved PubMed-specific query strings, current date range and exact query manifest; add query-version and cutoff tests.
6. Execute exports, verify ESearch counts and EFetch PMID integrity, checksum raw exports, preserve query memberships, deduplicate with an auditable log, then conduct backward/forward citation tracing.
7. Only then populate PRISMA counts. Independent Reviewer A/B screening and consensus remain separate gates.

## Proposed search-family organization (not approved)

| Family | Purpose | Source block |
|---|---|---|
| S1 | Confidence rejection, abstention, false activation, no-motion and transition-aware recognition | §6 block 1 |
| S2 | Channel/electrode reduction, low-channel and low-cost acquisition | §6 block 2 |
| S3 | Cross-session/cross-subject and calibration robustness | targeted supplementary tracing; confirm scope before adding |
| S4 | Embedded/edge/TinyML deployment | targeted supplementary tracing; confirm scope before adding |

S3/S4 are not silently inserted into the formal search; approve or keep them as supplementary searches with their own records.