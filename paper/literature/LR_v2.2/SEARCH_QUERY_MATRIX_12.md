# Formal search query matrix — Pass 12

Date prepared: 2026-12-16  
Governing source: `LR_v2.3_PENDING_CLOSURE.md`, §6 (prepared, NOT executed).  
Status: **Scope approved by user confirmation recorded in SEARCH_APPROVAL_13.md; live database execution still pending.**

## Approval status update — 2026-12-16

The user confirmed approval of the exact two conceptual blocks in this matrix and no publication-year, language or document-type restrictions. This is recorded in SEARCH_APPROVAL_13.md. The query strings below are unchanged. This approval does not mean that live platform syntax has been tested, database searches have run, or institutional access to IEEE Xplore, Scopus and Web of Science Core Collection has been confirmed. See PUBMED_EXECUTION_GUIDE_14.md for the local PubMed export handoff.

## 1. Scope preserved from §6

The matrix translates the two source blocks without silently adding the proposed S3/S4 supplementary themes (cross-session/calibration as a standalone family, embedded/edge/TinyML). Cross-session and cross-subject terms remain in source block 2 exactly as written. Citation tracing remains a separate planned activity for LR034, LR047, LR028, LR029, LR031 and LR033.

### Block 1 — rejection, abstention and transitions

```text
(electromyograph* OR sEMG OR myoelectric)
AND (gesture* OR prosthe* OR hand motion)
AND (reject* OR abstain* OR "false activation" OR "no motion"
     OR "out of distribution" OR transition* OR "temporal voting")
```

### Block 2 — low-channel and robustness

```text
(electromyograph* OR sEMG OR myoelectric)
AND (gesture* OR hand motion)
AND ("channel selection" OR "low channel" OR "few channels"
     OR MyoWare OR "low cost" OR "cross session" OR "cross subject")
```

## 2. Database-specific query strings

### PubMed

Field: Title/Abstract (`[tiab]`). Field tags are attached to each term because PubMed applies the field restriction to the term immediately before it; field tags disable Automatic Term Mapping. Straight quotation marks are used for phrases.

**PM1 — Block 1**
```text
((electromyograph*[tiab] OR sEMG[tiab] OR myoelectric[tiab])
 AND (gesture*[tiab] OR prosthe*[tiab] OR "hand motion"[tiab])
 AND (reject*[tiab] OR abstain*[tiab] OR "false activation"[tiab]
      OR "no motion"[tiab] OR "out of distribution"[tiab]
      OR transition*[tiab] OR "temporal voting"[tiab]))
```

**PM2 — Block 2**
```text
((electromyograph*[tiab] OR sEMG[tiab] OR myoelectric[tiab])
 AND (gesture*[tiab] OR "hand motion"[tiab])
 AND ("channel selection"[tiab] OR "low channel"[tiab]
      OR "few channels"[tiab] OR MyoWare[tiab] OR "low cost"[tiab]
      OR "cross session"[tiab] OR "cross subject"[tiab]))
```

### IEEE Xplore

Interface: Global Search / Command Search, default **metadata** scope (not Full Text Only). Use uppercase Boolean operators and parentheses. IEEE's Command Search supports nested expressions; the query is within the documented 25-term-per-clause limit.

**IEEE1 — Block 1**
```text
((electromyograph* OR sEMG OR myoelectric)
 AND (gesture* OR prosthe* OR "hand motion")
 AND (reject* OR abstain* OR "false activation" OR "no motion"
      OR "out of distribution" OR transition* OR "temporal voting"))
```

**IEEE2 — Block 2**
```text
((electromyograph* OR sEMG OR myoelectric)
 AND (gesture* OR "hand motion")
 AND ("channel selection" OR "low channel" OR "few channels"
      OR MyoWare OR "low cost" OR "cross session" OR "cross subject"))
```

Record whether the interface used All Metadata or Full Text & Metadata. The proposed reproducible setting is metadata-only. Do not use a global-search default if the account's saved preference silently changes the search scope; verify it before running and capture the setting.

### Scopus

Field: `TITLE-ABS-KEY` (title, abstract and author keywords). Double quotes are used for loose phrase matching; do not substitute curly quotation marks.

**SC1 — Block 1**
```text
TITLE-ABS-KEY((electromyograph* OR sEMG OR myoelectric)
 AND (gesture* OR prosthe* OR "hand motion")
 AND (reject* OR abstain* OR "false activation" OR "no motion"
      OR "out of distribution" OR transition* OR "temporal voting"))
```

**SC2 — Block 2**
```text
TITLE-ABS-KEY((electromyograph* OR sEMG OR myoelectric)
 AND (gesture* OR "hand motion")
 AND ("channel selection" OR "low channel" OR "few channels"
      OR MyoWare OR "low cost" OR "cross session" OR "cross subject"))
```

### Web of Science Core Collection

Field: `TS` (Topic: Title, Abstract, Author Keywords and Keywords Plus). Use parentheses around each concept group. Wildcard terms have at least three characters before `*`.

**WOS1 — Block 1**
```text
TS=((electromyograph* OR sEMG OR myoelectric)
 AND (gesture* OR prosthe* OR "hand motion")
 AND (reject* OR abstain* OR "false activation" OR "no motion"
      OR "out of distribution" OR transition* OR "temporal voting"))
```

**WOS2 — Block 2**
```text
TS=((electromyograph* OR sEMG OR myoelectric)
 AND (gesture* OR "hand motion")
 AND ("channel selection" OR "low channel" OR "few channels"
      OR MyoWare OR "low cost" OR "cross session" OR "cross subject"))
```

## 3. Restrictions and date handling

The source §6 does not specify publication-year, language, document-type, human-only or other limits. Therefore this draft adds **no such filters**. The actual search date/time is recorded in the export manifest. If the team approves a date range or other restriction, it must be applied consistently where supported and recorded verbatim per database.

Do not use an arbitrary `1900/01/01` lower bound as though it were a protocol decision. The PubMed exporter now applies no publication-date filter by default; an explicit paired `--date-from` and `--date-to` must be supplied if the team approves a publication-date range.

## 4. Search execution record required per platform and block

Record, without inventing or estimating:
- database and collection/subscription (e.g. Web of Science Core Collection);
- platform/interface and search mode (metadata vs full text);
- exact query string copied from the executed search;
- date/time and timezone;
- every applied filter/restriction and every disabled filter;
- result count shown by the platform;
- number of records exported and export format;
- filename, SHA-256 checksum and export timestamp;
- any platform query translation/warnings;
- deduplication keys and per-source/per-block membership retained.

## 5. Preflight checklist

- [ ] Team agrees the two-block scope is the intended formal review scope.
- [ ] Supervisor reviews the concepts and proposed field mappings.
- [ ] Confirm institutional access to IEEE Xplore, Scopus and Web of Science Core Collection.
- [ ] Confirm IEEE metadata-only search preference (not full text).
- [ ] Confirm no date/language/document-type restrictions, or specify approved restrictions.
- [ ] Test each exact query in the actual platform interface and record parser warnings.
- [ ] Approve query matrix and exporter version before live export.
- [ ] Only then run exports, validate completeness, checksum raw files, deduplicate, trace citations and populate PRISMA counts.

## 6. Explicitly out of scope unless separately approved

- Standalone edge/TinyML/embedded deployment query.
- Standalone calibration/cross-session query beyond block 2 terms.
- Additional synonyms, spelling variants and hyphenated forms not in §6.
- Restricting by language, year, document type or human participants.

These may be useful supplementary searches, but must have a separate rationale, query, date and search log rather than being silently folded into the two formal blocks.

## 7. Platform syntax references

- PubMed Help: https://pubmed.ncbi.nlm.nih.gov/help/
- IEEE Xplore Command Search: https://xplorestaging.ieee.org/Xplorehelp/searching-ieee-xplore/command-search
- IEEE Xplore Search Tips: https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-tips/
- Scopus Advanced Search: https://service.elsevier.com/app/answers/detail/a_id/11365/supporthub/scopus/
- Web of Science Core Collection field tags: https://webofscience.zendesk.com/hc/en-us/articles/26916347018257-Web-of-Science-Core-Collection-Advanced-Search-Field-Tags
- Web of Science Search Rules: https://webofscience.zendesk.com/hc/en-us/articles/25350084904721-Search-Rules
