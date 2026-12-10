# Evidence update — LR v2.1

## Local PDF verification
Exact source files from Thinh x 2.7z match the 8 Git blob SHAs recorded in LR v2.0. Local PDF page numbers below are one-based.
- LR021: PDF pp4–11 article embedded in similarity report; use publisher copy and avoid redistributing wrapper. No held-out accuracy verified.
- LR022: review; cutoff not sampling rate. LR024: 88 papers, not participants. Keep separate from primary data.
- LR023: PDF p13 Fig17 shows CM 66,12,6,72; 138/156 = 88.46%, different from 89.10% in p14 conclusion. Fig18 accuracy rounded 0.88, Fig19 AUC 0.92. Keep both separately; p12 manual static ESP validation not measured end-to-end online accuracy.
- LR004: PDF pp4–6, UOW 11 participants, seven gestures, repetition split 5/4; DB2 4/2. 200/40 ms, 76.36% sEMG-only vs 88.2% fused; nesting pending.
- LR025: PDF pp5–7, 19 subjects, 17 train/val + 2 test; 492/246 sample segments, 985Hz, filtfilt; augmentation train only, random sample split raises overlapping-window risk (not proven leakage). 96.4% vs 74% descriptive.
- LR026: PDF pp4,6–8, ENV; 50Hz UDP not confirmed ADC; Fig10 seven-person experiment validation 93.4% personalized vs 89.6% shared; 107s mean training not inference; version family overlap pending.
- LR027: Research Square v1 23 Feb 2026, DOI 10.21203/rs.3.rs-8927524/v1; CC BY 4.0. PDF p13 Fig13 **All Confusion Matrix** 7563/7744 = 97.66%, not held-out test only. PDF p12 sample split 70/15/15, group unit unclear; 9 amputees online reported without exact numeric accuracy in inspected text. Analog bandwidth 15–720Hz vs 1kHz ADC requires anti-alias scrutiny. No peer-reviewed final version confirmed.

## Direct prior art and next actions
1. LR034 Shinde et al. (2026) is a direct competing low-cost RF + confidence gating + majority voting method. Indexed abstract/excerpt indicates four-arm ablation; full text access failed. Retrieve and audit before novelty claim.
2. LR033 explicitly studies rest/motion errors and online switching with onset/offset locking. LR028–031 address rejection thresholds, operator/system error and wake gestures. LR032 reports 93% discrete six-gesture zero-shot recognition across 306 unseen users (not continuous windows).
3. LR037–040: evaluate offline/online distinctions, calibration budgets and session shift. LR041/042 original dataset papers; link Mendeley v2 10.17632/ckwc76xr2z.2, not an extra independent study.
4. G02 remains a candidate combined research scope: matched sparse sensors, context-specific Rest error rates and durations, active recall, Unknown coverage and session variability. Rejection or majority voting alone is not novel. No formal gap established.
5. LR v2.2: full text and domain QA, exact metric support/split and fit scope, independent A/B screening, formal database search/export and citation tracing. PRISMA-S https://doi.org/10.1186/s13643-020-01542-z. Keep 27 prior IDs and new LR028–046. No new experimental results or human-study authorization; D20/D21 unchanged.
