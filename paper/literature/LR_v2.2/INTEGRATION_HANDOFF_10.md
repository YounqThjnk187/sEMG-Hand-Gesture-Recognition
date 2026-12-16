# LR v2.2 — Evidence Pass 10 and integration handoff

Date: 2026-12-16. Base: PR #14 merged to main at c20b0f559c1e7708b2d41b90cc120dfc2c067953.
Status: IN PROGRESS. Pass10 adds 40 preliminary domain judgments and corrects the Pass09 snapshot integration defect. This is not final inclusion, independent review, or LR v2.3 transition.

## Reconciliation integrity correction

The Pass09 snapshot committed in PR #14 did not reflect the 36 changes in QA_DOMAIN_DELTA_09.csv. Pass10 regenerates QA_STATUS_SNAPSHOT_09.csv directly from the Pass08 snapshot plus delta09, verifies all 36 expected Pending states, then applies delta10. The reconciliation script and test now consume ten ordered deltas and compare against QA_STATUS_SNAPSHOT_10.csv. The original 564-row baseline is unchanged.

## Pass10 scope and status

Forty previously Pending domains were assessed across LR001, LR009, LR011, LR013, LR018, LR019, LR020, LR030 and LR044. Reviewer A, Reviewer B and Consensus remain unchanged.

| Preliminary status | Count |
|---|---:|
| Yes | 147 |
| Partial | 277 |
| Unclear | 75 |
| No | 28 |
| Not applicable | 37 |
| Pending | 0 |
| Total | 564 |

All 564 domains now have a preliminary status assigned (100% assigned-status coverage). This is not a quality pass rate or final inclusion rate. Seventy-five domains are Unclear; abstract-only evidence for LR020, LR030 and LR044 remains Unclear. Not applicable is distinct from evidence-based Yes/No.

## Main evidence findings

- LR001: six healthy participants, three MyoWare sensors, Arduino M0, two sessions, disjoint 200-ms windows, TDAR/TD-PSD and LDA/k-NN. Session 1 trains and session 2 tests the same participants. Feature/classifier and electrode positions are selected after comparing evaluation performance, so test-set reuse is a concern. Majority voting uses three future states as well as previous states and is non-causal.
- LR009: PCS-EMGNet evaluated on five public datasets with trial-level splits within the same participants. The paper reports 88.34% average accuracy in abstract/conclusion but 88.98% in §4.3; both values are preserved. No explicit held-out-subject or online controller evaluation is reported.
- LR011: 30 healthy subjects, eight channels, seven classes, five-fold CV, MTSR+mRMR and RBF-SVM. Fold grouping is not specified; feature/channel selection and λ choice are not shown to be nested within each training fold.
- LR013: full article shows standard-deviation error bars across subjects in Figure 5. The method uses unlabeled target-session calibration, including an experiment using all unlabeled test data for adaptation; this is transductive adaptation, not zero-shot generalization.
- LR018: full IJCAI paper shows trial-based within-subject evaluation on NinaPro, CapgMyo and CSL-HDEMG. The authors list dynamic transition modeling and inter-session recognition as future work. No SD/CI reporting was located in the inspected results.
- LR019: five-volunteer hardware signal-comparison pilot (MyoWare/Arduino versus Delsys Trigno on rectus femoris), not a gesture-classifier study. QA05 is Not applicable.
- LR020: IEEE abstract only; five pending domains Unclear because split, leakage, generalization, online evaluation and data access are not exposed.
- LR030: PubMed abstract only; five pending domains Unclear because acquisition, split, leakage, generalization and data access are not exposed.
- LR044: ScienceDirect abstract only; ten pending domains Unclear because cohort, acquisition, split, selection, generalization, online evaluation, access, uncertainty and conclusion limits require full text.

## Open gates

No live NCBI export was run. Formal PubMed/IEEE Xplore/Scopus/WoS exports, deduplication, citation tracing and PRISMA counts remain outstanding. Independent A/B review and consensus remain pending. LR041 raw arrays/labels, LR020/LR030/LR044 full texts, and other source-access blockers remain open. GVHD/supervisor, safety/ethics and human-acquisition approvals remain pending.

No changes to EXPERIMENT_PROTOCOL.md, PROJECT_CONTEXT.md, RESEARCH_DECISIONS.md, RESULTS_LOG.md or TASK_TRACKER.xlsx. No human data collection or LR v2.3 transition is authorized by this pass.
