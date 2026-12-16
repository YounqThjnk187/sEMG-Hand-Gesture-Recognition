# LR v2.2 — Targeted source access recheck, Pass 13

Date: 2026-12-16  
Scope: targeted evidence recovery after PR #17; this is not a new 564-domain QA pass and not a phase-completion sign-off.

## 1. LR034 — full publisher PDF recovered

**Record:** Shinde et al., “Confidence-gated temporal voting for EMG-based prosthetic arm control: a low-cost end-to-end pipeline with quantified rejection behaviour,” DOI [10.3389/fresc.2026.1864998](https://doi.org/10.3389/fresc.2026.1864998).

**Access result:** The publisher-hosted PDF is now readable in full. This supersedes the Pass12 access statement that the publisher PDF and exact figures remained unavailable. It does not establish access to the authors' raw data or code.

Publisher PDF:  
https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2026.1864998/pdf

### Verified methods and cohort

- Live sEMG was newly collected from 13 healthy, limb-intact adults; each attended three sessions on separate days, with electrodes re-applied between sessions. The paper reports 117 recordings, 120 s per recording, 21,294 analysis windows and 4,212 rest windows. Three active gestures were used: hand open, hand close and wrist flexion. (§3.1–3.3.2, PDF pp. 3–4)
- Three MyoWare sensors were placed around the forearm flexor group. A single Arduino Uno digitised the channels round-robin at an aggregate 1,000 conversions/s, giving **333.3 Hz per channel**, not 1 kHz per channel. The corresponding Nyquist limit is 166.7 Hz; the authors acknowledge aliasing above this limit, especially for waveform length and zero crossings. (§3.3.1, PDF p. 4)
- Time-normalised windows are 0.6 s with 0.2 s overlap and approximately 0.4 s increment (2.5 predictions/s). No resampling is reported. Features are MAV, RMS, waveform length and zero crossings; the principal classifier is a 100-tree Random Forest. (§3.4–3.6, PDF pp. 5–6)
- The confidence gate uses the maximum Random-Forest class vote-frequency estimate with operating threshold τ = 0.65, followed by a five-prediction plurality buffer. The paper clarifies that this quantity is not a softmax probability and that τ = 0.65 must not be interpreted as a 65% posterior probability. Post-hoc Platt/isotonic calibration is fitted on a separate calibration partition. (§3.6–3.7 and §3.11, PDF pp. 6–8)
- The revised paper describes participant-disjoint training, calibration and test partitions, with no participant, session, repetition or window shared between them. It also compares pooled window-level, repetition-level, cross-session and leave-one-participant-out (LOPO) splits. Actual participant-ID allocation files are not supplied in the paper. (§3.10–3.11; Fig. 2; PDF pp. 7–8)

### Results that must not be conflated

| Evidence | Reported result | Correct interpretation |
|---|---:|---|
| Live pooled window-level split | 98.5% | Retained only to quantify leakage from overlapping windows; not a generalisation estimate |
| Live repetition-level split | 90.8% | Separates windows from the same contraction repetition |
| Live cross-session split | 84.7% | Tests re-donning/session variability |
| Live participant-level LOPO | 80.2% | Strongest reported unseen-participant result; individual range 63.1–91.8% |
| RF only → gate + vote | FAR 19.80% → 5.00% | FAR and accepted-command accuracy are calculated over issued commands |
| RF only → gate + vote | Rejection 0% → 18.40% | The lower FAR is purchased with rejected windows |
| RF only → gate + vote | Median latency 0.60 → 1.95 s | The robustness layer adds 1.35 s median algorithmic latency |
| Hardware trials | 12/15 successful | Small benchtop demonstration, not a reliability or clinical-safety estimate |

Sources within the PDF: Fig. 3 and Table 4 (§4.1–4.2, pp. 9–10); Tables 7–9 (§4.5–4.7, pp. 11–13); Table 10 and §4.8 (pp. 14–15); Table 11 (§4.9, p. 16).

Additional distinctions:
- The gate rejects 17.6% of genuine in-distribution gesture windows; accepted in-distribution windows have 92.6% accuracy. It rejects 80.9% of rest windows and 81.5% of held-out DB5 movement windows. Rest is a negative/no-command reference, not a fourth trained gesture. (§3.9; Table 8, PDF pp. 7 and 12)
- The high-confidence error rate is 7.4%; 18.5% of non-in-distribution inputs are accepted above threshold. For held-out DB5 movements, the maximum-probability score has FPR@95 of 62.8%. The authors explicitly caution that confidence gating does not guarantee safe actuation. (Table 7; §4.5.1, PDF pp. 11–12)
- The complete gate-plus-vote configuration reports 95.0% accepted-command accuracy, 5.0% issued-command FAR, 18.4% rejection, 0.02 switches/s and 1.95 s median latency. The RF-only baseline reports 80.2%, 19.8%, 0%, 0.16 switches/s and 0.60 s respectively. (Table 9, PDF p. 13)
- The measured gesture-to-visible-actuation latency is 2.3 ± 0.4 s. The 3D-printed arm completed 12 of 15 controlled benchtop trials. (§4.8–4.9, PDF pp. 14–16)

### Corrections to earlier versions/claims

The currently accessible publisher PDF explicitly withdraws or corrects several earlier claims. Do not carry forward the superseded figures:
1. The earlier “1 kHz per channel” description confused aggregate conversions with per-channel sampling; the corrected rate is 333.3 Hz/channel.
2. The original pooled 98.5% live result is a leakage demonstration, not evidence of generalisation. The paper quantifies a 7.7 percentage-point drop from pooled window-level to repetition-level evaluation, followed by further losses under cross-session and LOPO testing.
3. The original single “91% OOD recall” is withdrawn; it was derived from electrode displacement, which is covariate shift rather than semantic novelty. Rest, electrode displacement and held-out DB5 movements are now reported separately.
4. The original 14.2 and 2.1 switches/s values are withdrawn as recording-concatenation artefacts; the recomputed within-recording rates are 0.16 and 0.02 switches/s.
5. Synthetic, DB5 and live models are trained/tested within their own domains. The paper does not demonstrate transfer of a synthetic-trained model to real sEMG.
6. The paper's raw data statement says data will be made available by the authors; no public raw-data or code repository was verified in this recheck.

Limitations stated by the authors include a three-gesture vocabulary, 13 healthy limb-intact participants, no amputee cohort, no socket-mounted/ambulation testing, only 15 benchtop trials, and latency that is too large to support a claim of responsive clinical control. The authors explicitly state that the work is not evidence of clinical safety or deployment readiness. (§5.3 and Data Availability, PDF pp. 16–18)

**Pass13 disposition:** Full-text access gate resolved. No QA status or reviewer field changed in this pass. Raw data, code, participant-ID manifests and independent reproduction remain unavailable/unverified. The PDF's own revised results should replace earlier inherited summary numbers in any future evidence synthesis.

## 2. LR003 — publisher-hosted article-in-press PDF recovered

**Record:** Li, Liu, Shangguan et al., “How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition,” DOI [10.1186/s12984-026-02039-x](https://doi.org/10.1186/s12984-026-02039-x).

Springer article page:  
https://link.springer.com/article/10.1186/s12984-026-02039-x

Publisher PDF:  
https://link.springer.com/content/pdf/10.1186/s12984-026-02039-x_reference.pdf

**Version caveat:** The publisher PDF is labelled “Article in Press” and says it is an unedited early-access manuscript. It is full-text evidence, but final typeset/version-of-record equivalence has not been checked. Do not silently label this PDF the final typeset version.

### Verified methods and results

- Cohort: 24 healthy, right-handed participants. Eight gestures include elbow flexion/extension, wrist ulnar/radial deviation, wrist flexion/extension, fist clench and hand open. (§2.1; PDF pp. 4–5)
- Six bipolar Ag/AgCl electrode pairs (20 mm inter-electrode distance): two upper-arm sites (biceps brachii, triceps brachii) and four forearm sites (ECR, ECU, FCR, FCU). The custom acquisition system uses synchronous 1 kHz/channel sampling, an STM32F103C8T6, a multi-stage AFE, CMRR >112 dB and input-referred noise density <15 nV/√Hz. (§2.2–2.3; PDF pp. 5–8)
- Preprocessing: fourth-order Butterworth 20–450 Hz band-pass and adaptive 50 Hz notch. Segmentation uses Noise-Aware Double-Threshold Adaptive Energy Segmentation (DT-AES). Ten features are extracted from 200 ms windows with 50 ms increment, yielding 60 features for six channels. (§2.5; PDF pp. 8–9)
- The authors evaluate all 63 non-empty subsets of six channels and use 24-subject LOSO validation. The primary model is a Lightweight Ensemble Classifier, compared with SVM, KNN and ANN; hyperparameters are grid-searched on the training set. (§2.6–2.9; PDF pp. 9–11)
- The reported three-channel efficiency knee is 91.65% mean accuracy, with worst-class recall 84%, maximum subject-level regret 10.5%, and zero regret for 8/24 subjects. The four-channel configuration reports 94.44%, worst-class recall above 84%, maximum regret 3.0%, and zero regret for 16/24 subjects. The four-channel subset is ECR + ECU + FCR + FCU; ECR and FCR form the recurring two-channel anchor, while the preferred third channel varies between ECU and FCU. (§3.2–3.3; Figs. 4–7; PDF pp. 12–17)
- The authors report a hardware-fidelity dependency: low-SNR degradation disproportionately harms reduced-channel configurations. The abstract reports a 16% robustness gain in the sensitivity analysis; do not generalise this as a guarantee for other hardware. (§2.7 and §3.6; PDF pp. 9–10 and 18–19)

### Limits and interpretation

- The evaluation is offline. The paper says online closed-loop control, platform-specific latency/energy evaluation and session-spanning deployment validation remain future work. (§4 Discussion; PDF pp. 22–24)
- The cohort is healthy and young; clinical transfer to stroke, neuropathy or other impairment populations is unverified.
- The candidate pool is only six sites (four forearm, two upper arm), not a dense forearm-only array. The authors explicitly limit their channel-reduction claim to this placement strategy.
- Data and materials are available from the corresponding author on reasonable request; no public raw-data or code repository was identified in the inspected PDF. (Declarations, PDF p. 25)
- The manuscript describes exhaustive subset search with LOSO and hyperparameter search on training data, but the inspected text does not clearly document that global subset selection itself is nested inside each outer LOSO fold. Keep QA04–QA06 partial until this selection procedure is resolved.

**Research implication (not a novelty decision):** “three-channel sEMG recognition” or “few-channel recognition” alone is not a defensible novelty claim. This paper already reports a three-channel knee point and recommends four channels for robustness, but under a custom high-fidelity AFE, a different electrode topology, eight gestures and offline LOSO evaluation. A MyoWare/low-cost acquisition study must distinguish itself through evidence about its own signal fidelity, sensor-mode limitations, robustness, transition/rejection behaviour and real-time edge implementation rather than channel count alone.

## 3. LR041 — new NEMAR BIDS-EMG derivative verified

**Original dataset family:** Ozdemir et al., DOI [10.1016/j.dib.2022.107921](https://doi.org/10.1016/j.dib.2022.107921); Mendeley Data version 2, DOI [10.17632/ckwc76xr2z.2](https://doi.org/10.17632/ckwc76xr2z.2).

**BIDS derivative:** NEMAR dataset nm001228, version 1.0.1, DOI [10.82901/nemar.nm001228](https://doi.org/10.82901/nemar.nm001228).  
Repository: https://github.com/nemarDatasets/nm001228

Repository metadata verifies:
- BIDS 1.9.0, DatasetType raw, licence CC-BY-4.0, version 1.0.1.
- It is explicitly derived from Mendeley Data version 2 and described by the 2022 Data in Brief article; it is **not a new independent cohort**.
- 40 healthy adults, four dominant-forearm channels, BIOPAC MP36, 2,000 Hz, 640 s per continuous recording, five cycles of ten gestures and 50 six-second annotated events per participant (2,000 events total).
- participants.tsv, events.tsv, events.json, *_emg.json and *_channels.tsv are present in the BIDS repository.
- The NEMAR README states that the BIDS release contains raw BDF recordings and omits the upstream filtered MAT/CSV copies. BIDS metadata records SoftwareFilters n/a, HardwareFilters n/a and no low/high cutoff. The BDF prefiltering header string is documented by the repository as an export placeholder, not evidence that a filter was applied.

The repository's .nemar/availability-report.json reports 41/41 declared files present, no missing files and 99.9711% of declared bytes present. This is the repository's generated availability report, not an independent local validation. The GitHub *.bdf file is an annex pointer; raw BDF bytes were **not downloaded or SHA-256 verified** in this pass.

**Pass13 disposition:** Public BIDS access and CC-BY-4.0 metadata are now confirmed. A future dataset audit still needs to download the raw BDF objects, verify checksums, run BIDS/event validation across all 40 participants, compare event counts and gesture-code mapping against the source release, and retain the Mendeley/NEMAR version-family link. Do not treat the BIDS derivative as an independent second dataset.

## 4. LR044 — additional publisher-indexed recheck

The ScienceDirect search-indexed publisher page now exposes the full abstract and Introduction plus selected snippets for Dataset construction, Evaluation of the dataset and automatic transition detection, Conclusions, CRediT and competing-interest statements. Direct page/PDF opening remains blocked in this environment.

Newly confirmed from the publisher-indexed text:
- The paper distinguishes rest-based transitions (RBT) from inter-gesture transitions (IGT), and studies both classification and finger-joint-angle regression.
- The reported sample ratio is approximately 7:2:1 for steady state:RBT:IGT. Transitions were instructed to last 1.5 s; extracted durations averaged approximately 1.25 s.
- The abstract reports relative accuracy-improvement ratios of 48.5% for R2G and 28.0% for IGT, and a 22.4% relative NRMSE reduction for regression. These are not absolute accuracy values.
- The indexed Introduction describes transition states as structured regions between rest and gesture clusters and notes that direct inter-gesture transitions are distinct from rest-to-gesture transitions.

Still not established: cohort size/demographics, electrode topology, sensor and sampling specifications, full filtering/features/model, split/grouping, uncertainty/denominators, and data/code availability. This is publisher-indexed selected text, not a verified full-text extraction. No QA status changes.

Publisher sources:
- https://www.sciencedirect.com/science/article/pii/S1746809426012383
- https://www.sciencedirect.com/science/article/abs/pii/S1746809426012383

## 5. Items not changed

- LR020: no full text recovered in this pass.
- LR030: the UNB thesis remains a companion/expanded source; original EMBC proceedings PDF still not recovered.
- LR044: additional publisher-indexed sections were recovered, but full methods/end matter remain unavailable.
- LR002 and LR042: no new full-text/raw-data or label-mapping resolution in this pass.
- No citation tracing, live database search, deduplication or PRISMA counting was performed.
- No QA status, Reviewer A, Reviewer B or Consensus field was changed.
- No original protocol, project context, research decisions, results log or task tracker was changed.
- No human data collection or LR v2.3 transition was initiated.
