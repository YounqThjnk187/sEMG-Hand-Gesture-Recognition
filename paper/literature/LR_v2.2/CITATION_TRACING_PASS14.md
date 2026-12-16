# LR v2.2 — Targeted citation tracing, Pass 14

Date: 2026-12-16  
Scope: additive candidate discovery for the six closure-register seeds LR034, LR047, LR028, LR029, LR031 and LR033. This is not a completed exhaustive backward/forward citation search and does not create final inclusion decisions.

## Method and limits

- Checked PubMed reference lists and open PMC full-text reference lists for direct PMID matches to the seed records.
- Used publisher/PMC full text where available to distinguish a direct cited-reference link from a topical search hit.
- Recorded new candidate works in CITATION_CANDIDATES_13.csv. Existing candidates already recorded in CT01–CT08 were not duplicated.
- PubMed states that its “Cited by” links may be incomplete and that references are available only when PMC full text or publisher-supplied citation references are available: https://pubmed.ncbi.nlm.nih.gov/help/
- OpenAlex states that citation links depend on reference matching and that not every printed reference is necessarily matched: https://help.openalex.org/data/works/citations/
- No complete citing-work export, database-wide backward/forward trace, deduplication, PRISMA count or screening decision was produced. Search-engine discovery is supplementary and is not a substitute for the approved four-platform formal search.

## Newly verified forward-citation candidates

| Candidate | Seed relationship verified | Why retain for screening |
|---|---|---|
| CT09 — Xu et al. (2026), TCNet | Its PubMed reference list directly includes LR028 (PMID 23322756) and LR029 (PMID 30387754). | Directly studies irrelevant-gesture rejection with temporal CNN/center loss and a Softmax threshold; 17 gesture classes and 11 subjects. |
| CT10 — Donnelly et al. (2025), retraining sEMG classifiers | Its PubMed reference list directly includes LR028 and LR029. | Tests confidence-based window selection, nearest-neighbour assessment and SNR-based retraining across 10 sessions/5 days on NinaPro DB6. |
| CT11 — Campbell et al. (2024), context-informed incremental learning | Its PubMed reference list directly includes LR028. | Relevant to adaptation and resilience of myoelectric control; assess whether it informs the defined review scope. |
| CT12 — Betthauser et al. (2020), temporal convolutional EMG sequence prediction | Its PMC reference list directly includes LR028 and LR029. | Relevant temporal modelling and adaptive reinforcement; distinguish sequence prediction from explicit gesture rejection. |
| CT13 — Pelaez Murciego et al. (2025/2026), NeuraLoop | Its PMC reference list directly includes LR031 (PMID 39746322). | Wearable high-density EMG, transient thumb micro-gestures, online classification and closed-loop feedback; strong adjacent HMI evidence. |
| CT14 — Buczak et al. (2025), residual neck EMG intent decoding | Its PMC reference list directly includes LR031. | Adjacent intent-decoding citation, but neck EMG and head/neck movement rather than hand gestures; retain for scope assessment, not assumed eligible. |

## Existing-candidate cross-checks

- CT02, “Rejecting Novel Motions in High-Density Myoelectric Pattern Recognition Using Hybrid Neural Networks” (PMID 35418847), remains an existing candidate. Its PubMed references directly include LR028 and LR029; do not create a duplicate CT row.
- LR034's PubMed reference list directly includes LR028 and LR029, and also CT02 (PMID 35418847). LR034 remains an existing registry record, not a new candidate.
- LR032, “Big data in myoelectric control: large multi-user models enable robust zero-shot EMG-based discrete gesture recognition” (PMID 39380895), is already in the project registry. Its PubMed reference list includes LR028 and LR029; do not duplicate it.
- LR047 is itself one of the seeds. Its existing backward reference analysis remains separate; this pass does not claim its complete forward-citation set.
- LR033's complete forward-citation set remains unresolved in this pass.

## Disposition

Six new citation candidates are recorded (CT09–CT14). Their identity/family deduplication against the 47-record baseline, full-text review, independent screening and inclusion decisions remain pending. No QA domain status, Reviewer A/B field, Consensus field or LR registry decision was changed by this pass.