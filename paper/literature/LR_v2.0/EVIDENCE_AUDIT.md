# Evidence audit — LR v2.0

## Scope and evidence boundaries
20 candidates were read from [v1.1 section C](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/blob/188410812372e2d210e6cf8eb048f2ef9b6cf104/docs/02_SYSTEMATIC_LITERATURE_REVIEW.md); eight team notes were read from [workbook](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/blob/188410812372e2d210e6cf8eb048f2ef9b6cf104/docs/Literature%20Review.xlsx) (sheet Thinh x 2, rows 4–11). Original repository PDFs were inventoried but not parsed in this session. Targeted DOI/title checks used publisher, PubMed, and indexed excerpts; preprint text was accessible but PDF screenshot rendering failed. No completed formal search, no final inclusion, no independent QA, no completed Crossmark/retraction audit. Full-text fields remain pending. Authors and detailed methods inherited from earlier extraction must be rechecked where not explicitly verified. NR = not verified/reported in inspected evidence; never infer absence. The workbook contains normalized excerpts, not verbatim reproduction of all cells.

## Checked claims (scope-specific)
| ID | Evidence | Locator / source | Limitation |
|---|---|---|---|
| LR002 | Best dual-sensor SVM 90% for five gestures | [Publisher](https://www.mdpi.com/2079-9292/13/15/3072) abstract | Group isolation, calibration and PCA fit pending |
| LR003 | 3CH 91.65%, 4CH 94.44%; authors recommend 4CH | [Publisher](https://link.springer.com/article/10.1186/s12984-026-02039-x) results | Custom system; subset selection nesting pending |
| LR004 | UOW sEMG-only 76.36%, fused 88.2%; DB2 70.28% | [Publisher](https://www.mdpi.com/1424-8220/26/4/1213) results | Fusion not three sEMG-only sensors |
| LR005 | Online median completion 71.4% SFS vs 57.1% CIRC | [PubMed](https://pubmed.ncbi.nlm.nih.gov/35864513/) abstract | Task completion not accuracy; HD electrode selection |
| LR006 | LOSO 97.22 ± 1.33%; 23 ms inference, 254 ms cycle | [Publisher](https://acnsci.org/journal/index.php/jec/article/view/1092) abstract | Pico not Pi4; check grouped validation and relay |
| LR007 | Selective prediction gains concentrated in Rest; plain confidence competitive with MC dropout | [PubMed](https://pubmed.ncbi.nlm.nih.gov/42946884/) abstract | Report coverage and active-only performance |
| LR009 | Mean accuracy 88.34% over five datasets | [Publisher](https://www.mdpi.com/2076-3417/14/8/3389) abstract | Feature compression not physical sensor count |
| LR021 | MyoWare RAW/ENV; moment invariants and min-max | [Publisher](https://ijhis.pubmedia.id/index.php/ijhis/article/view/9) abstract | No numeric accuracy verified; CC BY-SA 4.0 on article page |
| LR022 | Review of EMG processing, robustness and deployment | [Publisher](https://www.mdpi.com/2079-9292/15/3/590) review scope | Review ranges not primary experiments |
| LR023 | Binary test accuracy 89.10%; class F1 0.88/0.89; 156 samples | [Publisher](https://www.mdpi.com/2673-1592/8/1/9) Fig.18 discussion | Sample unit, split and latency pending |
| LR024 | 88 selected studies | [Publisher](https://www.mdpi.com/1424-8220/23/19/8343) conclusion | Not 88 participants or pooled accuracy |
| LR025 | 96.4% random+aug; 92.9% random no aug; 74% subject-wise | [PubMed](https://pubmed.ncbi.nlm.nih.gov/41978066/) abstract and [publisher](https://www.mdpi.com/1424-8220/26/7/2281) results | 22.4pp descriptive difference, no causal attribution; first author Yusuf Çelik |
| LR026 | 50 Hz UDP, 4.49% reported advantage at 36 users, 107s mean train time | [TechRxiv v1](https://doi.org/10.36227/techrxiv.174059996.69440232/v1) printed pp5,7; PDF pp6,8 | Packet rate not ADC, validation not zero-shot, training not inference; preprint |
| LR027 | Team note 97.7% binary ANN | Original workbook I11 | UNVERIFIED; only indirect preprint listing; DOI/final publication unresolved |

## Audit corrections and open blockers
- LR004 duplicate resolved. Retain both source notes. Modality corrected; check nesting of channel selection.
- LR022 team cell E5 lists filter cutoffs, not sampling frequency. Do not treat review as own experiment.
- LR025 first author Yusuf Çelik; do not infer leakage or causal attribution from protocol difference; audit augmentation before/after split and filtfilt in original methods.
- LR026 preprint DOI includes /v1; dated 2025-02-26; related journal (2025-10-27) and conference overlap unresolved; 50 Hz is packet transmission. 93.4%/89.6% team notes not independently verified. Cover CC BY-NC-SA 4.0; verify exact local copy rights.
- LR027 hold: 97.7%, cohort, split, 1000 Hz/15–720 Hz analog and anti-alias not verified. No confirmed peer-reviewed final article. Do not cite as verified evidence.
- LR023/027 binary task not comparable with five-class Rest-inclusive project. LR023 AUC and hyperparameters pending.
- LR011 title/DOI found, definitive correction/retraction check pending.
- All 27 QA and independent reviewer decisions pending. Verify exact PDF license before public distribution. No safety/ethics approval implied.

## Candidate gap hypotheses (not novelty claims)
G01: generalization/personalization with matched calibration budgets and cross-session splits (LR003/010/013/017/025/026); internal DS1/DS2 motivate, not prove gap.
G02: Rest reliability and rejection (LR007/026); investigate long Rest, post-Active Rest, false event duration, coverage and active misses; prioritize targeted search.
G03: physical 1/2/3CH matched ablation and placement repeatability (LR001/002/003/004/005/020); low channel count alone is not novel.
G04: distinguish task completion, inference and full cycle on Pi4 (LR005/006/008/015/023/026); compare matched scope, measure streaming deadline misses and acquisition separately.
G05: signal domain/DAQ feasibility (LR002/019/021/022/027); bench-only, safety/ethics pending (D20/D21).
