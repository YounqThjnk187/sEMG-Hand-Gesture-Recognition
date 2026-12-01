# INTERNATIONAL SCIENTIFIC PAPER WRITING

> PROMPT 07 — sEMG Hand Gesture Recognition – Graduation Thesis
>
> **Version:** 1.0 | **Date:** 2026-12-01 | **Status:** DRAFT / PROPOSED — NOT READY FOR SUBMISSION  
> **Owner đề xuất:** Member A + Member B | **Reviewer:** GVHD (TBD)  
> **Primary objective:** Đồ án tốt nghiệp có kiểm chứng. **Secondary objective:** Nghiên cứu có thể tái lập, đủ cơ sở cân nhắc công bố quốc tế.

## 0. Document control & hướng dẫn sử dụng

Tài liệu này chuyển toàn bộ phân tích PROMPT 07 thành sổ tay nghiên cứu và viết bài báo, không phải manuscript đã hoàn thành. Phần hướng dẫn viết bằng tiếng Việt; các research questions, title, abstract, contribution statements và mẫu văn bản khoa học bằng academic English. Không coi mẫu câu, sơ đồ, thông số ứng viên hoặc bảng trống là kết quả thực nghiệm.

| Source of truth | Nội dung sử dụng | Trạng thái hiện hành |
|---|---|---|
| `PROJECT_CONTEXT.md` v1.0 | Inventory, mục tiêu, giới hạn, workflow | Draft |
| `RESEARCH_DECISIONS.md` v1.0 | D01–D09, RQ1–RQ3, metrics | Proposed/Pending |
| `EXPERIMENT_PROTOCOL.md` v1.0 | Gate 0, QC, data schema, split | Draft, chưa duyệt đo người |
| `RESULTS_LOG.md` v1.0 | Registry và quy tắc xác minh | Chưa có kết quả |
| `TASK_TRACKER.xlsx` | Theo dõi tiến độ | Chưa audit chi tiết trong tài liệu này |
| PROMPT 07 | Phân tích trước đó, các đề xuất, templates | Được tổng hợp và làm rõ tại đây |

Các file giai đoạn 01–06 chi tiết và literature matrix hoàn chỉnh chưa được cung cấp trong bộ hồ sơ hiện hành mà tài liệu này có thể đối chiếu. Không suy diễn các quyết định đã duyệt từ các bản đề xuất. Metadata tạp chí được kiểm tra lại một phần ngày 01/12/2026; URL nguồn đặt ngay trong mục liên quan và Appendix C. Một số trang ScienceDirect trả 403, không xác minh đầy đủ BSPC; các nguồn học thuật nền tảng chưa được audit toàn văn. Không thay đổi bất kỳ file quản trị Project nào khi tạo tài liệu này.

### 0.1. Quy ước trạng thái

- **Confirmed:** thông tin nhóm khai báo hoặc có bằng chứng, ghi rõ loại bằng chứng.
- **Proposed:** đề xuất, chưa duyệt; **Pending/TBD:** chưa xác nhận/chưa có dữ liệu.
- **Approved:** có người duyệt, ngày, phiên bản và bằng chứng.
- **Verified:** kết quả thực nghiệm đã được đối chiếu run ID, dữ liệu và protocol; **Invalidated:** run bị vô hiệu, vẫn giữ lịch sử.
- **N/A:** không áp dụng, phải ghi lý do; không tự chuyển mục bắt buộc thành N/A.
- **[TBD — ...]:** placeholder cần thay bằng dữ liệu thật, tuyệt đối không điền số giả.

### 0.2. Mục lục / Deliverables map

| Deliverable | Section |
|---|---|
| A. Publication Feasibility Assessment | 1–2 |
| B. Journal Shortlist | 3 |
| C. Publication Readiness Checklist | 4 |
| D. Detailed Paper Outline | 5–8 |
| E. Claim–Evidence Matrix | 9 |
| F. Required Figures and Tables | 11 |
| G. Experimental Evidence Checklist | 8 |
| H. Academic Writing Plan | 12–13 |
| I. Simulated Peer Review Report | 14 |
| J. Submission Preparation Checklist | 16 |
| K. Revision Strategy | 17 |
| L. Responsibilities for Two Co-authors | 18 |
| Supporting documents | 10, 15, 19–20, Appendices A–D |

---

## 1. Publication Feasibility Assessment

### 1.1. Phân biệt prototype, research và publication

| Level | Mục tiêu | Tiêu chí |
|---|---|---|
| 1 — Engineering prototype | Thu và phân loại sEMG, demo real-time | Tính năng hoạt động, hệ thống an toàn, log kỹ thuật |
| 2 — Reproducible research | Trả lời RQ rõ ràng | Protocol khóa, dữ liệu có QC, baseline, controlled comparison, uncertainty, reproducibility |
| 3 — International publication | Đóng góp khoa học có ý nghĩa | Gap có bằng chứng, nghiên cứu hợp lệ, claim khớp evidence, scope và ethics phù hợp |

Việc tích hợp cảm biến thương mại, Arduino UNO R3 và Raspberry Pi không tự tạo novelty. Một nghiên cứu thực nghiệm có thể có giá trị mà không phát minh thuật toán mới, nếu câu hỏi và phương pháp tạo ra hiểu biết hữu ích, có thể kiểm tra và bổ sung cho literature. Không cam kết đăng bài hoặc dùng accuracy cao làm tiêu chí đủ.

### 1.2. Bối cảnh hệ thống

| Equipment (nhóm khai báo) | Quantity | Verification |
|---|---:|---|
| MyoWare 2.0 Muscle Sensor | 3 | Inventory check pending |
| MyoWare 2.0 Arduino Shield | 1 | Pending |
| MyoWare 2.0 Link Shield | 3 | Pending |
| TRS cable | 3 | Pending |
| Arduino UNO R3 | 1 | Pending |
| Raspberry Pi 4 Model B 8GB RAM | 1 | Pending |
| Disposable electrodes | 30 | Pending; không suy ra số phiên đo |

Kiến trúc ứng viên: 3 MyoWare → Arduino + shield → serial → Raspberry Pi → lưu dữ liệu / xử lý / inference. Wiring, điện áp, cách ly, signal mode, baud rate, sampling rate, placement chưa được phê duyệt. Hai thành viên nhóm không đồng nghĩa hai participants; deadline, ngân sách, thời gian và năng lực A/B chưa xác định.

### 1.3. Publication readiness audit

| Dimension | Current evidence | Assessment | Required next evidence |
|---|---|---|---|
| Research questions | RQ1–3 trong decisions | Proposed | RQ, estimand, contrast được duyệt |
| Scientific novelty | Hướng low-channel + edge | Unverified | Full-text comparison các công trình gần nhất |
| Hardware contribution | Kiến trúc ứng viên | Chưa xác minh | Bench test + safety review |
| Ethics | Gate 0 draft | Critical blocker | Quyết định của cơ quan có thẩm quyền, consent |
| Experimental protocol | Draft | Chưa khóa | Pilot, approval, exclusion rules |
| Dataset | Chưa cung cấp | Không đánh giá được | Version, manifest, QC, counts, access |
| ML evaluation | Group split đề xuất | Chưa audit | Split manifest, test isolation, run logs |
| Statistics | Chưa có sample size | Chưa chốt | Estimand, participant-level variability, analysis plan |
| Real-time performance | Pi 4 dự kiến | Chưa đo | Timing, resource, reliability logs |
| Reproducibility | Run template | Chưa chứng minh | Code/config/commit, rerun |
| Manuscript | Có thể lập outline | Chưa viết bài kết quả | Verified evidence, author review |

**Editorial assessment nội bộ:** NOT READY FOR SUBMISSION. Có thể chuẩn bị background, related work và methods draft; không viết Abstract/Results/Conclusion như nghiên cứu đã hoàn thành. Đây không phải dự đoán quyết định biên tập.

## 2. Scientific direction, novelty & research questions

### 2.1. Proposed focus

**Low-Channel sEMG Recognition: Performance, Robustness and Edge Efficiency.** Primary focus: channel configuration trong ba vị trí đã lựa chọn. Supporting focus: lightweight models, performance–latency trade-off, cross-session nếu đủ dữ liệu. Ưu tiên một đóng góp chính hơn nhiều mô hình phụ.

| RQ | Research question (proposed) | Hypothesis (proposed) | Required experiment |
|---|---|---|---|
| RQ1 | How does the number and configuration of sEMG channels affect hand gesture recognition performance under a common evaluation protocol? | H1: Channel subsets may differ in discriminative performance; no monotonic improvement is assumed. | E03–04 |
| RQ2 | What are the performance–complexity trade-offs among lightweight classifiers? | H2: Classical ML may offer a competitive trade-off. | E05–06 |
| RQ3 | How does electrode reapplication across sessions affect recognition performance? | H3: Performance may decrease on unseen sessions. | E09–10 |
| RQ4 (new proposal) | Can the system satisfy predefined real-time operational requirements on a Raspberry Pi 4? | H4: A lightweight pipeline may meet the specified operational constraints. | E06, E11 |

RQ4 là đề xuất bổ sung của PROMPT 07, chưa thay thế RQ1–RQ3. H1–H4 không phải kết quả. RQ3 chỉ giữ khi thực sự có repeated sessions. Định nghĩa rõ primary estimand trước main study, ví dụ chênh lệch Macro-F1 giữa hai cấu hình xác định trước, trên cùng held-out units và kịch bản evaluation. Nếu muốn tuyên bố hai kênh không kém ba kênh, cần thiết kế non-inferiority với margin có ý nghĩa và đủ độ chính xác; không dùng p > 0.05 để kết luận tương đương.

### 2.2. Novelty audit

| Candidate contribution | Current assessment | Evidence required / boundary |
|---|---|---|
| 3 MyoWare + UNO + Pi | Engineering integration | Không đủ novelty độc lập |
| Single/few-channel sEMG | Prior work tồn tại | Không tuyên bố first ever |
| SVM/RF/CNN | Established techniques | Baseline, không phải algorithmic novelty |
| Seven channel subsets | Candidate empirical contribution | Same trials/splits; gap audit; giới hạn ba vị trí |
| Session variability | Candidate robustness contribution | Reapplication protocol, held-out sessions |
| Performance–latency trade-off | Candidate system contribution | Fair comparisons, actual Pi logs |
| Reproducible dataset/code | Supporting contribution | Permissions, version, independent rerun |
| Kết hợp configuration + robustness + deployment | Candidate study contribution | So với closest prior studies và chứng minh ý nghĩa |

Gap validation procedure:
1. Hoàn tất search log của PROMPT 02; lưu database, query, search date, inclusion/exclusion criteria, deduplication.
2. Đọc toàn văn các nghiên cứu gần nhất, trích xuất channel placement, mode, task, dataset, split, session variation, embedded benchmark.
3. Xác định câu hỏi chưa giải quyết đầy đủ, không suy từ việc một abstract không nhắc một nội dung.
4. Viết bảng đối chiếu closest papers × proposed study; ghi page/table/section evidence và reviewer A/B.
5. Nếu tìm thấy công trình giải quyết đúng RQ, thu hẹp sang replication/extension hữu ích, thay đổi RQ có lưu version, hoặc không đưa novelty claim.
6. Cập nhật search trước submit và kiểm tra corrections/retractions.

**Gap wording (candidate, not verified):** “The present study examines the extent to which alternative channel configurations affect recognition performance and computational efficiency under a common acquisition and evaluation protocol.” Không dùng “first-ever”, “state-of-the-art”, “unprecedented” nếu thiếu bằng chứng trực tiếp.

---

## 3. Journal Selection — Shortlist (Deliverable B)

### 3.1. Verification policy

Snapshot 01/12/2026. Phí và chính sách có thể đổi; APC có thể tính theo ngày acceptance, thuế, tỷ giá, loại bài, waiver và institutional agreements. Không tự giả định được miễn phí. Indexing dưới đây là thông tin publisher công bố; kiểm tra lại Clarivate Master Journal List, Scopus Sources và yêu cầu của trường trước submit. JCR quartile, CiteScore quartile, SJR quartile khác hệ thống và category; không gộp hoặc chuyển đổi. Không báo acceptance rate vì chưa có bằng chứng. Không suy ra quality của bài từ impact factor.

### 3.2. Shortlist comparison

| Journal | Publisher | Scope fit | Indexing (publisher-reported) | Quartile | Publishing model / APC snapshot |
|---|---|---|---|---|---|
| Medical & Biological Engineering & Computing (MBEC) | Springer Nature | Biomedical engineering, measurement, methods | SCIE, Scopus, MEDLINE, EI Compendex | TBD | Hybrid; subscription no APC; OA USD 4,090 / EUR 3,190 / GBP 2,790 |
| Biomedical Signal Processing and Control (BSPC) | Elsevier | Biomedical signal/data processing | TBD, chưa xác minh trực tiếp | TBD | OA option; subscription terms và APC TBD |
| Sensors | MDPI | Sensor science, acquisition, sensing systems | SCIE, Scopus, PubMed, MEDLINE, PMC, Ei Compendex | Publisher hiển thị JCR Q2 (Instruments & Instrumentation), CiteScore Q1 (Instrumentation); năm cụ thể của rank cần đối chiếu | Gold OA; CHF 2,600 |
| IEEE Access | IEEE | Multidisciplinary engineering, embedded ML | SCIE, Scopus, DOAJ, Ei Compendex | TBD | Gold OA; USD 2,160 + applicable local taxes |

### 3.3. MBEC — reference journal đề xuất có điều kiện

- Scope: kỹ thuật y sinh, phương pháp và ứng dụng có ý nghĩa; cần chứng minh contribution vượt tích hợp phần cứng. Guidelines nhấn mạnh methodological innovation và clinical impact; không tự tuyên bố ứng dụng lâm sàng.
- Article types: Original Research, Review, Perspective, Brief report, Correspondence; editorial/letter theo hướng dẫn cụ thể. Original Research tối đa 18 trang, Brief report tối đa 12 trang theo trang hiện hành. Brief report vẫn cần nghiên cứu hợp lệ; không phải lối tắt khi thiếu dữ liệu.
- Structure: Introduction, Methods, Results, Discussion, Conclusion. Introduction đi thẳng vào objective/hypothesis, thường không quá 700 từ, guidelines không khuyến khích liệt kê organization của bài.
- Subscription không APC; có thể vẫn phát sinh chi phí khác. OA tùy chọn, phí ở bảng trên, kiểm tra VAT/tax và funder mandate.
- Related paper: Aydoğan & Cantürk, *Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation* (2026-10-28), DOI [10.1007/s11517-026-03704-y](https://doi.org/10.1007/s11517-026-03704-y). Bài này trực tiếp thách thức claim novelty về single-channel và subject-independent classification. Không lấy các metric của bài làm metric nhóm.
- Official: [Journal](https://link.springer.com/journal/11517), [Guidelines](https://link.springer.com/journal/11517/submission-guidelines), [APC/options](https://link.springer.com/journal/11517/how-to-publish-with-us), [Editorial Manager](https://www.editorialmanager.com/mbec/default.aspx). Cổng Editorial Manager được liên kết từ publisher nhưng lúc kiểm tra hiển thị thông báo site under development; xác nhận cổng live qua nút Submit your manuscript trên trang chính thức trước sử dụng.

### 3.4. BSPC — ưu tiên nếu signal processing contribution mạnh

- Scope: đo lường, phân tích tín hiệu/dữ liệu y sinh, phát triển phương pháp xử lý có giá trị. Original Research là article type ứng viên; chưa audit đầy đủ danh mục article types, page limits, manuscript format.
- Cấu trúc đề xuất IMRaD, có thể tách signal processing và experimental setup trong Methods. Không coi đây là quy định đã xác minh của journal.
- Related papers: [Robust hand gesture recognition with a double channel surface EMG wearable armband and SVM classifier](https://doi.org/10.1016/j.bspc.2018.07.010) (2018); [Deep end-to-end transfer learning for robust inter-subject and inter-day hand gesture recognition using surface EMG](https://www.sciencedirect.com/science/article/pii/S1746809424009509) (ứng viên từ phân tích trước, cần audit toàn văn); [Impact of sampling frequency and signal quantization on myoelectric-based hand gesture recognition](https://www.sciencedirect.com/science/article/pii/S1746809425015460) (ứng viên, cần kiểm tra metadata); [sEMG-based gesture recognition using multi-domain feature fusion with a lightweight Vanilla network](https://doi.org/10.1016/j.bspc.2025.109430) (volume 2026; DOI có năm 2025 không nhất thiết là năm volume).
- Official: [Journal](https://www.sciencedirect.com/journal/biomedical-signal-processing-and-control), [Guide for Authors](https://www.sciencedirect.com/journal/biomedical-signal-processing-and-control/publish/guide-for-authors), [Elsevier journal listing](https://shop.elsevier.com/journals/biomedical-signal-processing-and-control/1746-8094). Cổng submit: vào trang nhà xuất bản và chọn Submit your article. URL live trực tiếp chưa xác minh; không dùng domain lookalike.
- Blocker: trang ScienceDirect chính trả 403; không điền APC, indexing, quartile, acceptance rate hay publishing terms bằng nguồn không rõ.

### 3.5. Sensors — khi sensing/measurement là trọng tâm

- Scope: sensor science, acquisition, wearable sensing, sensor data processing, edge systems. Article hoặc Review; article nghiên cứu thực nghiệm là ứng viên. Gold OA, APC CHF 2,600, kiểm tra funding/discount.
- Typical research structure: Introduction, Materials and Methods, Results, Discussion, Conclusions (điều chỉnh theo template), declarations, references.
- Related papers: [sEMG-Based Hand Gesture Recognition Using Binarized Neural Network](https://www.mdpi.com/1424-8220/23/3/1436) (2023) — lightweight neural network và embedded deployment; [A Novel Surface Electromyographic Signal-Based Hand Gesture Prediction Using a Recurrent Neural Network](https://www.mdpi.com/1424-8220/20/14/3994) (2020, ứng viên từ phân tích trước); [Enhanced Hand Gesture Recognition with Surface Electromyogram and Machine Learning](https://www.mdpi.com/1424-8220/24/16/5231) (2024).
- Official: [Journal](https://www.mdpi.com/journal/sensors), [Indexing](https://www.mdpi.com/journal/sensors/indexing), [Author instructions](https://www.mdpi.com/journal/sensors/instructions), [APC](https://www.mdpi.com/journal/sensors/apc), [SuSy submission](https://susy.mdpi.com/).

### 3.6. IEEE Access — khi embedded engineering contribution đủ mạnh

- Scope: broad engineering and applied research. Research article ứng viên, các loại bài khác kiểm tra guideline. Gold OA USD 2,160 + local taxes. Template Word/LaTeX hai cột; khuyến nghị dưới 20 trang, kiểm tra ngoại lệ và pre-submission inquiry nếu vượt.
- Typical structure: Introduction, Related Work, System Design, Methods, Results, Discussion, Conclusion. Đây là outline đề xuất, không phải heading bắt buộc.
- Publisher báo cáo JIF 4.2 dựa trên citations 2025 và 2025 CiteScore 9.3 trên trang bibliometrics; không gọi là chỉ số dữ liệu 2026. Quartile chưa xác minh.
- Related paper: [Study on Finger Gesture Interface Using One-Channel EMG](https://ieeexplore.ieee.org/abstract/document/10835803) (2025). Đối chiếu scope, gesture, protocol, model trước so sánh.
- Official: [Journal](https://ieeeaccess.ieee.org/), [APC](https://ieeeaccess.ieee.org/about/article-processing-charges/), [Bibliometrics](https://ieeeaccess.ieee.org/about/bibliometrics/), [Preparing your article](https://ieeeaccess.ieee.org/authors/preparing-your-article/), [Submission guidelines](https://ieeeaccess.ieee.org/authors/submission-guidelines/), [Submission portal](https://ieee.atyponrex.com/).

### 3.7. Journal decision matrix (not acceptance prediction)

| Condition | Candidate | Decision rule |
|---|---|---|
| Ngân sách hạn chế, không bắt buộc Gold OA | MBEC subscription | Scope, methodology, evidence và funder policy phù hợp |
| Signal processing và methodological experiments mạnh | BSPC | Xác minh scope/fees/format; contribution đủ sâu |
| Sensor acquisition, measurement, wearable/edge | Sensors | Có funding hoặc phương án APC được duyệt |
| Embedded AI/system evaluation toàn diện | IEEE Access | Evidence đủ mạnh, funding được duyệt |
| Pilot rất nhỏ | Tiếp tục nghiên cứu / brief report nếu phù hợp | Scope hẹp, descriptive evidence, không overclaim |

MBEC chỉ là journal tham chiếu ban đầu (D15 Proposed), không phải target đã khóa. Khi có verified results, hai tác giả cùng GVHD chấm từng tạp chí theo scope fit, methodological expectations, recent related papers, cost/access mandate, article type, data policy và format. Không chọn theo quartile đơn thuần, không trả phí cho bên hứa guaranteed acceptance. Mẫu journal audit tại Appendix A.

---

## 4. Publication Readiness Checklist (Deliverable C)

Tất cả checkbox là điều kiện nghiệm thu, chưa đánh dấu hoàn thành. Gate 0 và integrity là điều kiện cứng, không dùng phần trăm checklist để bù thiếu. Có thể chuyển mục không áp dụng thành N/A chỉ khi có lý do và phê duyệt; không xem số mục đạt là xác suất acceptance.

### Gate 0 — Ethics and safety (before human recordings)
- [ ] Xác minh đúng revision, wiring, nguồn, ground, isolation, toàn bộ hệ thống gồm USB/máy tính/nguồn; người có chuyên môn review.
- [ ] Bench test không kết nối người; chỉ đo người sau khi safety review đạt.
- [ ] Xác nhận yêu cầu nhà trường/hội đồng đạo đức, approval hoặc exemption hợp lệ nếu áp dụng.
- [ ] Informed consent, voluntary participation, withdrawal, stop criteria, privacy, retention và data access plan.
- [ ] Ghi hồ sơ phê duyệt thực tế, không hồi tố hoặc giả mã approval.

### Gate 1 — Scientific foundation
- [ ] Search log, literature matrix, closest-paper audit.
- [ ] RQ, hypotheses, scope, primary estimand/metric, planned contrast được duyệt.
- [ ] Novelty justification và contribution boundaries.
- [ ] Sample-size rationale, statistical analysis plan, budget/deadline và electrode consumption.

### Gate 2 — Hardware validation
- [ ] Sensor mode, channel mapping, reference/units, revision được xác minh.
- [ ] Actual sampling frequency per channel, jitter, skew, missing packets, saturation.
- [ ] Serial throughput, sequence/timestamp integrity, sustained acquisition.
- [ ] Placement protocol, bench evidence, predefined QC thresholds.

### Gate 3 — Dataset and evaluation design
- [ ] Pilot phù hợp ethics/safety; freeze main protocol, gesture set, durations, sessions/repetitions.
- [ ] Recruitment, consent, manifest, data dictionary, version/hash; raw files preserved.
- [ ] Exclusion criteria, exclusion log, actual participant/session/trial counts.
- [ ] Group-aware split trước overlapping windows, test locked, fit transforms train only.
- [ ] Class coverage, independence, no leakage audit.

### Gate 4 — Experimental evidence
- [ ] Dummy/simple baseline + selected classifiers.
- [ ] 7 channel subsets trên cùng matched trials/splits, tuning budget tương đương.
- [ ] Macro-F1, balanced accuracy, per-class metrics, confusion matrix, uncertainty.
- [ ] Cross-session khi claim robustness; cross-subject khi claim generalization.
- [ ] Latency, throughput, CPU/RAM, queue/drop/thermal, real-time event metrics.
- [ ] Cost analysis nếu sử dụng low-cost claim.
- [ ] Statistical checks, effect size, limitations, negative/null findings.

### Gate 5 — Reproducibility
- [ ] Git commit/tag, environment versions, config, seeds, commands, model files.
- [ ] Data/split hashes, test predictions, figure scripts, run registry và evidence paths.
- [ ] Independent rerun bởi đồng tác giả; sai lệch được giải thích.
- [ ] Data/code availability, licensing và access restrictions rõ ràng.

### Gate 6 — Manuscript and submission
- [ ] Claim–Evidence Matrix đã verified; no unsupported claim/placeholder.
- [ ] Figure/table data khớp logs; citations được audit.
- [ ] Manuscript phù hợp journal guidelines; target, fees, indexing, policy refreshed.
- [ ] Declarations, CRediT, conflicts, funding, AI disclosure, consent.
- [ ] Reviewer simulation resolved; all authors approve; no simultaneous submission.

**Gate review record:** `Gate ID | Status | Evidence IDs/paths | Reviewer | Date | Open issues | Approval`. Nếu critical blocker unresolved: HOLD. Nếu thiếu scope-related evidence: revise scope hoặc thu thêm dữ liệu hợp lệ, không tự sửa claim thành kết luận mạnh.

---

## 5. Detailed Paper Outline (Deliverable D)

### 5.1. Working titles

| ID | Proposed title | When to use |
|---|---|---|
| T01 | Performance Evaluation of Low-Channel Surface Electromyography for Hand Gesture Recognition on Resource-Constrained Edge Devices | General empirical evaluation |
| T02 | A Systematic Evaluation of Channel Configurations and Lightweight Classifiers for sEMG-Based Hand Gesture Recognition | Channel focus |
| T03 | Cross-Session Robustness and Real-Time Performance of a Three-Channel sEMG Hand Gesture Recognition System | Only with repeated-session evidence |
| T04 | Performance–Latency Trade-offs in Low-Channel sEMG Hand Gesture Recognition Using Lightweight Machine Learning | Deployment focus |
| T05 | A Reproducible Low-Cost sEMG Acquisition and Edge Inference Framework for Hand Gesture Recognition | Only with verified BOM, cost comparison, reproducibility |

**Working title:** *Performance Evaluation of Low-Channel sEMG Hand Gesture Recognition Using Lightweight Machine Learning on Edge Devices*. Change after determining actual contribution. Avoid “low-cost” without BOM and comparator, “real-time” without predefined deadline and measured evidence, “robust” without defined perturbations, “optimal” without scope of search.

### 5.2. Master manuscript outline

```text
Title
Abstract
Keywords
1. Introduction
   1.1 Research background and motivation
   1.2 Problem definition and research gap
   1.3 Objectives, hypotheses and contributions
2. Related Work
   2.1 sEMG-based gesture recognition
   2.2 Sparse/low-channel systems and placement
   2.3 Signal acquisition, preprocessing and features
   2.4 Classical ML and lightweight DL
   2.5 Cross-session and cross-subject generalization
   2.6 Real-time and edge deployment
   2.7 Critical synthesis and gap justification
3. Materials and Methods
   3.1 System architecture and hardware configuration
   3.2 Sensor placement
   3.3 Participants, ethics and safety
   3.4 Gesture set and recording protocol
   3.5 Data acquisition and integrity checks
   3.6 Dataset construction and QC
   3.7 Signal processing and windowing
   3.8 Feature extraction
   3.9 Classification models
   3.10 Training and hyperparameter selection
   3.11 Real-time implementation
4. Experimental Setup
   4.1 Hypotheses and estimands
   4.2 Data partitioning and evaluation scenarios
   4.3 Baselines and common comparison protocol
   4.4 Channel ablation
   4.5 Model/feature/window experiments
   4.6 Cross-session/subject evaluation if applicable
   4.7 Deployment benchmark
   4.8 Metrics and statistical analysis
5. Results
   5.1 Hardware validation and signal quality
   5.2 Dataset characteristics and exclusions
   5.3 Baseline classification
   5.4 Channel configuration evaluation
   5.5 Model comparison and ablation
   5.6 Confusion matrix and error analysis
   5.7 Cross-session/subject results if applicable
   5.8 Real-time performance and resource usage
   5.9 Performance–complexity trade-offs
6. Discussion
   6.1 Principal findings by RQ
   6.2 Channel effects and alternative explanations
   6.3 Model selection implications
   6.4 Session variability
   6.5 Comparison with prior work
   6.6 Practical implications
7. Limitations / Threats to Validity
8. Conclusion and Future Work
Declarations
References
Supplementary Materials
```

| Section | Input | Completion test |
|---|---|---|
| Title/Abstract/Keywords | Final results, target journal | Accurately states scope and evidence |
| Introduction/Related Work | Full literature matrix | All key scientific claims supported, gap justified |
| Methods/Experimental Setup | Locked protocol + as-built implementation | Reproducible, deviations disclosed |
| Results | Verified registry, predictions, QC | All results traceable; denominators and uncertainty stated |
| Discussion/Limitations | Results + literature | Answers RQ without overgeneralizing |
| Conclusion | Claim–Evidence Matrix | Only supported conclusions |
| Declarations/References | Approval, author roles, source audit | Complete, accurate, policy compliant |
| Supplementary | Data/code/configs/logs | Accessible within ethics and licenses |

### 5.3. Adaptation by journal

| Master section | MBEC | BSPC (proposed, verify) | Sensors (proposed) | IEEE Access (proposed) |
|---|---|---|---|---|
| Related Work | Integrate into Introduction | Intro or separate | Intro or separate | Separate or integrated |
| Experimental Setup | Methods | Methods | Materials and Methods | Methods / Experimental Setup |
| Limitations | Discussion | Discussion | Discussion | Discussion / separate |
| Conclusion | Separate | Separate | Conclusions | Conclusion |
| Style | Springer guidelines | Elsevier Guide for Authors | MDPI template | IEEE two-column template |

Master outline là inventory nội dung; tránh 30+ subsection trong manuscript nếu quá dài. MBEC yêu cầu main-text headings riêng, không liệt kê paper organization cuối Introduction theo guideline hiện hành. Không áp dụng page/word limits của journal khác.

### 5.4. Abstract scaffold — write last

> Surface electromyography (sEMG) provides a non-invasive means of capturing muscle activity for gesture recognition. This study investigates the relationship between channel configuration, classification performance, and computational efficiency in a low-channel sEMG recognition system.
>
> [ACTUAL HARDWARE AND SIGNAL MODE] was evaluated using recordings from [NUMBER OF PARTICIPANTS] participants under [PROTOCOL]. Selected classifiers were compared using [EVALUATION SCENARIO AND SPLIT], with [APPROVED PRIMARY METRIC] as the primary classification endpoint.
>
> [VERIFIED MAIN RESULT WITH EFFECT SIZE AND UNCERTAINTY]. [VERIFIED SECONDARY AND DEPLOYMENT RESULTS].
>
> [CONCLUSION LIMITED TO THE TESTED GESTURES, CHANNELS, POPULATION AND CONDITIONS].

Chỉ dùng past tense sau khi đã thực hiện. Abstract phải chứa objective, methods, principal numeric results (when available), conclusion. Không dùng placeholder trong submitted version; không dẫn nguồn trong abstract nếu journal không cho phép. Keywords ứng viên: Surface electromyography; hand gesture recognition; low-channel sEMG; machine learning; edge computing; embedded systems; real-time classification. Chọn số lượng và chính tả theo guideline.

## 6. Introduction & Related Work

### 6.1. Introduction paragraph plan

| Paragraph | Function | Required evidence / writing action |
|---|---|---|
| P1 | Background | sEMG, myoelectric interfaces, pattern recognition; cite foundational sources |
| P2 | Motivation | Hardware complexity, channel count, window/delay trade-off; do not assume fewer always better |
| P3 | Existing approaches | Classical features/ML, lightweight DL, few-channel studies |
| P4 | Limitations | Specific comparable studies, evaluation protocol and deployment conditions |
| P5 | Gap | Full-text closest-paper audit; justify question, no universal negative claim |
| P6 | Approach | Actual design and approved RQs |
| P7 | Contributions | Evidence-linked statements after results |
| P8 | Organization | Only if permitted/useful; omit for MBEC |

Sample background (verify citations before final manuscript): “Surface electromyography has been investigated as an input modality for myoelectric control. Pattern recognition approaches can identify movement-related muscle activation patterns.” Candidate references L01/L04. Sample motivation: “For resource-constrained implementations, sensing configurations and temporal processing may introduce trade-offs between recognition performance and system complexity.” Candidate reference L03; hardware/cost claims need additional evidence.

Sample proposed approach: “The present study is designed to compare alternative sEMG channel subsets and lightweight classifiers under a common evaluation framework, with additional assessment of inference performance on a Raspberry Pi 4.” This is proposal language, not a completed study claim.

Candidate contributions (retain only if supported):
- A controlled evaluation of alternative channel configurations on a common dataset and evaluation protocol.
- An empirical comparison of lightweight classifiers in terms of recognition performance and computational requirements.
- An evaluation of session-related variability after electrode reapplication (if supported).
- A reproducible acquisition and edge inference framework with documented limitations.

### 6.2. Literature synthesis — thematic, not paper-by-paper

| Theme | Critical questions | Link to current design |
|---|---|---|
| sEMG recognition | What gestures, populations, tasks, validation? | Define task and endpoints |
| Few-channel systems | Which channels, placement, simultaneous vs reduced acquisition? | RQ1, E04 |
| Signal acquisition | RAW/RECT/ENV, bandwidth, sampling, ADC, artifacts? | E01, E02 |
| Features and models | What preprocessing, tuning, baseline, complexity? | RQ2, E03/E05 |
| Generalization | Trial/session/subject splits? Adaptation? Calibration? | RQ3, E09/E13 |
| Real-time systems | Is latency inference-only or onset-to-output? Actual hardware? | RQ4, E06/E11 |
| Reproducibility | Open dataset/code, manifests, versioning, uncertainty? | Gate 5 |

### 6.3. Preliminary literature matrix — not completed systematic review

These source leads are for full-text extraction; verified title/metadata or linked source is not equivalent to verified scientific claims. L01–L04 and L08–L09 were inherited from the earlier analysis and require full-text bibliographic/content audit. L05, L06, L07, L10–L12 were located again in this turn; no external accuracy is copied as project evidence.

| ID | Reference / link | Relevance | Verification scope |
|---|---|---|---|
| L01 | Hudgins et al. (1993), [PubMed 8468080](https://pubmed.ncbi.nlm.nih.gov/8468080/) | Myoelectric pattern recognition | Prior lead; audit |
| L02 | Hermens et al. (2000), [PubMed 11018445](https://pubmed.ncbi.nlm.nih.gov/11018445/) | Sensor placement | Prior lead; audit |
| L03 | Smith et al. (2011), [PubMed 21193383](https://pubmed.ncbi.nlm.nih.gov/21193383/) | Window length and controller delay | Abstract located, full methods audit pending |
| L04 | Atzori et al. (2014), [Scientific Data](https://www.nature.com/articles/sdata201453) | NinaPro benchmark | Prior lead; audit |
| L05 | Tavakoli et al. (2018), [DOI](https://doi.org/10.1016/j.bspc.2018.07.010) | Two-channel + SVM | Title/source located |
| L06 | *sEMG-Based Hand Gesture Recognition Using Binarized Neural Network* (2023), [Sensors](https://www.mdpi.com/1424-8220/23/3/1436) | Lightweight deployment | Article page located |
| L07 | *Study on Finger Gesture Interface Using One-Channel EMG* (2025), [IEEE](https://ieeexplore.ieee.org/abstract/document/10835803) | One-channel interface | Title/source located |
| L08 | *Deep end-to-end transfer learning for robust inter-subject and inter-day hand gesture recognition using surface EMG*, [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1746809424009509) | Robustness | Prior lead; audit |
| L09 | *Impact of sampling frequency and signal quantization on myoelectric-based hand gesture recognition*, [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1746809425015460) | Acquisition constraints | Prior lead; audit |
| L10 | Aydoğan & Cantürk (2026), [DOI](https://doi.org/10.1007/s11517-026-03704-y) | Single-channel, subject-independent, uncertainty | Publisher and PubMed located |
| L11 | *Enhanced Hand Gesture Recognition with Surface Electromyogram and Machine Learning* (2024), [Sensors](https://www.mdpi.com/1424-8220/24/16/5231) | Classical ML comparison | Article page located |
| L12 | *sEMG-based gesture recognition using multi-domain feature fusion with a lightweight Vanilla network* (2026 volume), [DOI](https://doi.org/10.1016/j.bspc.2025.109430) | Lightweight DL | Metadata located |

### 6.4. Full extraction schema

```text
paper_id,doi,authors,year,publication_status,database,search_date,
full_text_status,participant_count,population,gesture_set,channel_count,
placement,sensor_mode,hardware,sampling_rate,adc,session_count,trials,
window_length,stride,preprocessing,features,models,tuning_protocol,
split_unit,adaptation_protocol,metric_definition,aggregation_unit,
reported_results,uncertainty,device,latency_definition,resource_metrics,
code_availability,data_availability,limitations,evidence_location,
reviewer,verification_status,notes
```

Critical comparison rules: do not rank accuracies across different datasets, gesture sets, cohorts, split units, calibration regimes or window definitions. Cross-study comparison should explain differences in design. A quantitative external baseline requires implementing a comparable method on the same dataset/splits (or using a shared benchmark under identical rules). Do not pool non-comparable results. An absence of reported evidence is not proof that a method fails.

---

## 7. Materials and Methods — reproducible reporting

### 7.1. System architecture (conceptual only)

```mermaid
flowchart TD
    A[Muscle activity] --> B[3 MyoWare 2.0 sensors]
    B --> C[Arduino UNO R3 ADC acquisition]
    C --> D[Serial communication and integrity checks]
    D --> E[Raspberry Pi 4 buffering and raw storage]
    E --> F[Mode-appropriate preprocessing and windowing]
    F --> G[Features or lightweight neural input]
    G --> H[Trained classifier]
    H --> I[Decision logic and display]
    I --> J[Prediction and timing logs]
```

Not wiring guidance, not electrical safety approval. Report as-built design with revisions and verified settings; include actual photos only with appropriate permissions.

| Hardware / acquisition field | Value or evidence |
|---|---|
| Sensors and shields | Inventory in Section 1.2; revisions TBD |
| Signal mode | TBD RAW/RECT/ENV |
| Analog reference, ADC resolution, range, units | TBD, datasheet + measured evidence |
| Sampling frequency per channel | TBD, measured with device sequence/time |
| Channel skew and jitter | TBD; sequential reads not simultaneous |
| Anti-alias / analog bandwidth | TBD according to mode/hardware |
| Serial format/baud rate | TBD; throughput and loss tests |
| Grounding, power, electrical isolation | TBD; specialist review of complete chain |
| Host OS, runtime, dependencies | TBD |
| Firmware and software revisions | TBD commit/tag/config |

Document how measured sampling rate was computed; report distribution/clock basis. Preserve raw ADC counts if conversion is not calibrated. Report missing frames, resets, timestamp wrap, clipping and QC rejection rather than silently interpolating failures. Refer to hardware phase, manufacturer documentation [H01–H04], and Gate 0 before human use.

### 7.2. Sensor placement

Report anatomical landmark, intended muscle region, side/dominance, orientation, inter-electrode spacing where fixed by sensor, skin preparation, posture, movement constraints, operator, placement ID and reapplication procedure. Include reproducible diagram and approved non-identifying photographs; avoid claiming selective activation of one muscle without evidence. SENIAM/Hermens source lead L02 should be checked for applicability to MyoWare fixed electrode geometry. Three tested placements cannot establish global optimal placement.

### 7.3. Participants and ethics

| Required field | Record |
|---|---|
| Actual number recruited/retained | TBD |
| Eligibility and demographics | Approved aggregate fields only |
| Hand dominance and relevant recording conditions | TBD |
| Recruitment rationale / sample-size justification | TBD |
| Approval/exemption decision and reference | TBD — institution must decide |
| Consent, withdrawal, privacy | TBD |
| Adverse events / stopping procedure | Document actual events or none observed if verified |

Do not begin pilot human measurements before all applicable safety/ethics requirements. Participant consent is not a substitute for ethics approval where required. If only two people are measured, report participant-specific feasibility/descriptive findings rather than population generalization. Thousands of overlapping windows do not create thousands of independent participants. Sample size depends on RQ, estimand, variance, target precision, practical constraints; use pilot or literature rationale, not a fabricated power calculation.

### 7.4. Experimental protocol and dataset

Candidate gestures from D03: Rest, Fist, Open Hand, Wrist Flexion, Wrist Extension; not approved. Define gesture labels, movement instructions, static/dynamic periods, durations, order/counterbalancing, rest, trial repetitions, sessions, electrode reapplication, cue mechanism, onset reference, transitions, fatigue, deviations and exclusions. Lock before main study. Pilot should guide feasibility and design, not be silently mixed into held-out evaluation. Changes after locking require version, reason, and impact assessment.

Sample CSV inherited from `EXPERIMENT_PROTOCOL.md`:

```csv
sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc
```

Session manifest fields: subject_id, session_id, trial_id, gesture_label, file_path, sensor_mode, fs_measured_hz, placement_id, firmware_commit, protocol_version, quality_flags, cue timing, consent/approval reference (no PII). Device and host clocks may differ; record synchronization or limitations. Cue time is not actual gesture onset. Map trials to explicit files or sequence intervals; preserve raw hashes, QC flags, exclusion reasons and reviewer. Report sample/trial/participant counts before and after exclusion by class and split.

### 7.5. Signal processing and windowing

```text
Verified signal mode
  RAW  -> bandwidth-appropriate, anti-alias-aware processing
  RECT -> rectified signal processing with justified bandwidth
  ENV  -> envelope-based amplitude/temporal processing
       -> group-safe windowing -> train-fitted transforms -> features/model
```

| Parameter | Reporting requirement |
|---|---|
| Filter | Type/order/cutoffs/implementation, causal vs noncausal, edge handling |
| Scaling | Formula, fitted on training folds only; calibration allowed only under declared scenario |
| Window | Length samples and ms; stride and overlap; measured fs |
| Labels | Stable vs transition handling, event vs window metrics |
| Quality | Predeclared rejection/repair, missing samples, no bridging trial boundaries |
| Offline vs online | Same deployable processing where real-time claim; report discrepancies |

For RAW, do not choose cutoff above Nyquist or assume digital filtering reverses aliasing. ENV/RECT features are not equivalent to RAW spectral/motor-unit information. Zero-phase offline filtering can use future samples; do not present it as causal streaming. Filter state and window boundaries must avoid cross-partition leakage.

### 7.6. Feature definitions (candidates)

For a window x of N samples per channel, record units, scaling, numerical stability and N requirements. Example time-domain features:

| Feature | Formula | Notes |
|---|---|---|
| MAV | sum(abs(x_i))/N | Amplitude statistic |
| RMS | sqrt(sum(x_i^2)/N) | Amplitude statistic |
| WL | sum(abs(x_(i+1)-x_i)) | Depends on fs/window/scale |
| VAR | sum((x_i-mean(x))^2)/(N-1) | N > 1; explicitly center |
| ZC/SSC | TBD thresholds and definitions | Only suitable mode and noise regime |
| MDF/MNF | TBD PSD estimation and band | Only justified mode/fs; not RAW physiology on ENV |

Report selected feature IDs, per-channel ordering, total dimensions, feature selection training only, numerical dtype and export configuration. For neural networks, report input shape, scaling, architecture, parameter count, optimizer, loss, training epochs, early stopping, seed and checkpoint selection.

### 7.7. Models and training

| Model | Role | Configuration to report |
|---|---|---|
| Dummy classifier | Naive baseline | Strategy, fit on train |
| LDA or logistic regression | Lightweight baseline | Regularization/solver, scaling |
| SVM | Nonlinear/classical baseline | Kernel, C, gamma, class weight, scaling |
| Random Forest | Ensemble baseline | Trees, depth, feature sampling, seed |
| KNN | Optional | k, metric, weighting, scaling |
| Lightweight MLP/1D-CNN | Optional | Architecture, params, training and inference engine |

Use common data, class labels, metrics, split manifest, comparable tuning budget; choose final models without test outcomes. Model selection and feature/window/channel choices must be confined to development data when reporting performance of the selected system. Report test results for all prespecified configurations transparently without retroactively choosing a winner as unbiased deployment estimate. If tuning protocol changes after test exposure, treat further test-driven analyses as exploratory or obtain independent evaluation. Log seeds, software/hardware, search space, objective, folds, commands, training time and artifact checksums.

### 7.8. Group-aware evaluation protocol

```mermaid
flowchart TD
    A[Raw dataset: subject / session / trial] --> B[Partition grouped raw trials before windowing]
    B --> C[Development groups]
    B --> D[Held-out test groups]
    C --> E[Grouped inner validation and preprocessing fit]
    E --> F[Select models and parameters]
    F --> G[Freeze trained pipeline]
    D --> H[Apply frozen pipeline only]
    G --> H
    H --> I[Final test predictions and metrics]
```

| Scenario | Unit held out | Permitted claim |
|---|---|---|
| Within-session | Trial | New trials under same session conditions |
| Cross-session | Session | New session of known participants (define adaptation) |
| Cross-subject | Participant | Unseen participant under tested protocol |
| Cross-session and cross-subject | Participant and relevant session grouping | Only matching target scenario |

Use nested grouped CV when feasible or disjoint development and final test. Verify no trial ID overlap, no duplicate/reused signal fragments, no fit across boundary, consistent group labels across folds. If group count too small for reliable CV, simplify model and restrict claims; do not fall back to random overlapping windows. Report class presence, missing classes, fold failures, aggregation unit and whether personalized or pooled models are used.

### 7.9. Real-time implementation

Describe Pi OS and CPU policy, buffering, serial parser, timestamp clock, model artifact/version, causal preprocessing, window/stride, smoothing/rejection, queue handling, output UI, startup/warm-up, thermal/power configuration and load. Use identical input streams for comparable compute benchmark, and actual live trials where human onset/decision performance is claimed. Measure inference-only, pipeline processing, and end-to-end separately. Event latency from a defined onset/reference to output, not automatically sum of overlapping stages. Record clock synchronization and measurement resolution; if only cue-to-output is available, label it exactly. Offline replay benchmark is not live human real-time validation.

---

## 8. Experimental Evidence Checklist (Deliverable G)

Priority: P0 = required for proposed minimum scope; P1 = valuable/conditional, mandatory if relevant claim retained; P2 = extension. No experiment marked complete. Acceptance thresholds are TBD until approved before main study. Each experiment produces a run registry entry and an independent review.

| ID | Experiment | Design / control | Output and acceptance criteria | Priority |
|---|---|---|---|---|
| E01 | Hardware validation | Bench test, known input, expected frame rate, sustained acquisition | Measured fs/jitter/skew/loss/clipping; meet approved thresholds; raw log | P0 |
| E02 | Pilot and QC | Approved pilot, gestures and rest, placement | Feasibility and quality summary; protocol freeze; not final evidence | P0 |
| E03 | Baseline classification | Dummy + simple baseline + grouped split | Verified predictions, metric definitions, baseline table | P0 |
| E04 | Channel ablation | Seven subsets, same trials/splits, matched tuning | Per-subset scores, paired effects and uncertainty, selection rule | P0 |
| E05 | Model comparison | Common split/metric/tuning budget | Model scores, complexity, hyperparameters, size | P0 |
| E06 | Pi benchmark | Frozen models, fixed workload, warm-up, sustained run | Timing/resource logs, predefined deadlines, no uncontrolled backlog | P0 |
| E07 | Window/stride | Candidate values selected on development | Performance vs latency, explicit selection rule | P1 |
| E08 | Feature ablation | Retrain after removing feature groups | Matched effects; mode-appropriate interpretation | P1 |
| E09 | Cross-session | Held-out session, no undeclared adaptation | Per-person/session differences, uncertainty | P1 |
| E10 | Electrode reapplication | Document removal/replacement, operator, placement | Reapplication effects with confounders documented | P1 |
| E11 | Continuous recognition | Rest, transitions, actual events where approved | False activation, missed gesture, stability and onset-to-output | P1 (required for live real-time claim) |
| E12 | Cost analysis | BOM and like-for-like scope | Costs, currency/date, consumables, exclusions | P1 |
| E13 | Cross-subject | Hold out entire participants | Individual and aggregate estimates; scope limited | P2 |
| E14 | Lightweight DL | Matched split and tuning | Verified comparison, training/inference details | P2 |
| E15 | Quantization | Compare same frozen model/task before/after | Accuracy change, memory, size, Pi latency | P2 |

### 8.1. Seven channel configurations

For three channels there are 2^3 − 1 = 7 non-empty subsets:

| ID | CH1 | CH2 | CH3 | Number of channels |
|---|:---:|:---:|:---:|---:|
| S1 | X | – | – | 1 |
| S2 | – | X | – | 1 |
| S3 | – | – | X | 1 |
| S12 | X | X | – | 2 |
| S13 | X | – | X | 2 |
| S23 | – | X | X | 2 |
| S123 | X | X | X | 3 |

Procedure:
1. Lock eligible trials, split IDs, gesture labels, evaluation scenario and primary metric. To ensure matched comparisons, predefine treatment of bad channels and report the effect of using a common complete-case trial set.
2. Extract only chosen channels and retrain the model, fit transforms and tune on development groups for each subset.
3. Freeze all choices; compute held-out metrics and paired differences at prespecified analysis unit.
4. Report all seven subsets, not only highest test result. For a chosen deployment subset, choose via development validation; independent test evaluates that choice.
5. Distinguish effect of channel count from specific placement; a comparison between two subsets may reflect placement, not count alone. A factorial/contrast plan can separate these only under suitable design.
6. Offline omission is feature/channel ablation, not a direct physical low-sensor-system cost, power, safety or acquisition validation. Test a physical reduced system if claiming those effects.
7. Sensor dropout at inference without retraining is a different robustness experiment. Label it separately.

### 8.2. Minimal and expanded study

Minimum candidate paper: E01–E06 plus actual event evidence E11 if asserting live real-time recognition, ethics, novelty audit, QC, group-safe evaluation, reproducibility. Prioritize E09/E10 over adding multiple neural architectures when RQ3 is meaningful and repeated sessions are feasible. Additional experiments must resolve a question rather than inflate experiment count. If resources only support within-session participant-specific results, revise title, RQs and target article type accordingly.

### 8.3. Experiment registration template

```text
experiment_id:
RQ / hypothesis / estimand:
priority and protocol version:
planned comparison / controlled variables:
independent analysis unit:
dataset version / eligible trial IDs / split hash:
model / config / commit / environment / seed:
primary and secondary outcomes:
planned uncertainty / multiplicity / exclusions:
predefined acceptance criterion (approved, not chosen from results):
actual run IDs / prediction and raw log paths:
observations / failures / deviations:
interpretation / limitations:
reviewer / reviewed date / status:
```

## 9. Claim–Evidence Matrix (Deliverable E)

| Claim ID | Candidate claim | Evidence required | Boundary / action if missing | Status |
|---|---|---|---|---|
| C01 | Reliable three-channel acquisition | E01, QC logs, measured settings | Limit to tested conditions; no validated acquisition claim if missing | Pending |
| C02 | Gesture classes can be distinguished | E02–03, held-out predictions | Tested class set and evaluation scenario only | Pending |
| C03 | Channel configuration affects performance | E04 matched effects and uncertainty | No causal global placement claim | Pending |
| C04 | Three channels outperform fewer | E04 prespecified contrasts | No monotonic assumption; report opposite/null results | Pending |
| C05 | Classical ML offers competitive trade-off | E05–06, common workload | Among evaluated models; define criterion | Pending |
| C06 | Meets real-time requirement | E06 + E11 for live claim | Define deadline/onset; inference-only insufficient | Pending |
| C07 | Robust across sessions | E09–10, repeated sessions | Same participants and tested reapplication only | Pending |
| C08 | Generalizes to unseen participants | E13, held-out subjects | No extrapolation from within-subject trials | Pending |
| C09 | Low-cost system | E12 BOM and comparable system scope | No unverified cost claim | Pending |
| C10 | Reproducible results | Code, data access, run IDs, independent rerun | Specify what reproduced and conditions | Pending |
| C11 | Scientific contribution beyond prior work | Full-text closest-paper audit + empirical evidence | No first-ever/SOTA claim without verification | Pending |
| C12 | Clinical usefulness | Application-specific clinical validation | Outside current scope; remove claim | N/A for proposed scope |

Internal evidence levels (not IEEE/Elsevier official standards): L0 idea; L1 literature/datasheet; L2 bench/pilot; L3 verified main experiments; L4 independent reproduction/external validation. Evidence relevance matters more than level alone. Literature can establish background but cannot prove this device's performance.

Claim audit fields: `claim_id,exact_manuscript_sentence,RQ,section,source_or_run_ids,artifact_path,metric_definition,unit,denominator,scope,uncertainty,reviewer,status,revision`. Every number must trace back to verified run and script. External literature claims trace to full-text page/section and reference. If a claim cannot be supported, weaken it or remove it. Do not use confidence in wording to conceal uncertainty.

---

## 10. Results and Discussion Framework

### 10.1. Data consistency audit before writing

- [ ] Data and split IDs, protocol version, commit, labels, and model configs consistent across compared runs.
- [ ] Verify expected vs actual participant/session/trial counts, exclusions, missing data, classes and duplicates.
- [ ] Recompute metrics from held-out predictions and confirm figure/table script values, label order, unit, denominator and rounding.
- [ ] Check same evaluation scenario and eligible trials across comparisons; note differences and sensitivity checks.
- [ ] Distinguish window-level, trial-level and event-level metrics; report aggregation method and group uncertainty.
- [ ] Confirm no test-driven tuning; document deviations and exploratory analyses.
- [ ] Verify real-time clock, latency reference, workload and hardware logs; distinguish actual from simulated/replayed.
- [ ] Second author reviews evidence and marks Verified in `RESULTS_LOG.md`.

### 10.2. Table R1 — Dataset summary (no results yet)

| Parameter | Verified value |
|---|---|
| Participants recruited / retained | TBD |
| Sessions per participant and total | TBD |
| Gesture classes / definitions | TBD |
| Trials recorded / excluded / retained | TBD |
| Recording duration | TBD |
| Actual fs per channel and signal mode | TBD |
| Valid windows by class and split | TBD |
| Split scenario / grouped unit / split ID | TBD |
| Dataset version and hash | TBD |

### 10.3. Table R2 — Classifier performance (scenario: TBD)

| Model | Accuracy | Macro-F1 (primary proposed) | Balanced accuracy | Uncertainty / unit | Model size |
|---|---:|---:|---:|---|---:|
| Dummy | TBD | TBD | TBD | TBD | TBD |
| LDA / Logistic Regression | TBD | TBD | TBD | TBD | TBD |
| SVM | TBD | TBD | TBD | TBD | TBD |
| Random Forest | TBD | TBD | TBD | TBD | TBD |
| Lightweight DL (optional) | TBD | TBD | TBD | TBD | TBD |

### 10.4. Table R3 — Channel ablation (matched protocol)

| Subset | Macro-F1 | Balanced accuracy | Paired difference / interval vs reference | Inference time |
|---|---:|---:|---|---:|
| CH1 | TBD | TBD | TBD | TBD |
| CH2 | TBD | TBD | TBD | TBD |
| CH3 | TBD | TBD | TBD | TBD |
| CH1+CH2 | TBD | TBD | TBD | TBD |
| CH1+CH3 | TBD | TBD | TBD | TBD |
| CH2+CH3 | TBD | TBD | TBD | TBD |
| CH1+CH2+CH3 | TBD | TBD | TBD | TBD |

Reference contrast to be approved in SAP. No fabricated trend. Negative result or lower performance with additional channels is a valid observation; investigate alternative explanations without post-hoc exclusion.

### 10.5. Table R4 — Cross-session and cross-subject (if applicable)

| Scenario | Participants/sessions | Macro-F1 | Uncertainty | Adaptation/calibration protocol |
|---|---|---:|---|---|
| Within-session trial-grouped | TBD | TBD | TBD | TBD |
| Held-out session | TBD | TBD | TBD | TBD |
| Held-out participant | TBD | TBD | TBD | TBD |

Not performed must be written N/A / not evaluated, not zero. Differences across scenarios may involve different test populations or trials; use matched comparison when interpreting degradation.

### 10.6. Confusion matrix and error analysis

Candidate labels only; final class set TBD. Rows true classes, columns predicted classes. All cells deliberately empty pending data.

| True / Predicted | Rest | Fist | Open | Flexion | Extension |
|---|---|---|---|---|---|
| Rest | TBD | TBD | TBD | TBD | TBD |
| Fist | TBD | TBD | TBD | TBD | TBD |
| Open | TBD | TBD | TBD | TBD | TBD |
| Flexion | TBD | TBD | TBD | TBD | TBD |
| Extension | TBD | TBD | TBD | TBD | TBD |

Report counts and row-normalized matrix with class order/support. Identify frequent confusions, rest false activations, low recall, session variation and transition errors. Consider alternative explanations: signal overlap, placement, cue/label errors, fatigue, class imbalance, model bias. Do not infer physiology directly from a confusion matrix without supporting evidence.

### 10.7. Evaluation metrics and definitions

For K classes with declared label set:

- Accuracy = correct predictions / total predictions.
- Precision_k = TP_k / (TP_k + FP_k).
- Recall_k = TP_k / (TP_k + FN_k).
- F1_k = 2 × Precision_k × Recall_k / (Precision_k + Recall_k).
- Macro-F1 = (1/K) × sum(F1_k).
- Balanced accuracy (standard multiclass) = (1/K) × sum(Recall_k).

Predefine zero-division and absent-class rules. Report whether calculating one pooled macro-F1 or averaging per-participant/session/trial macro-F1; these estimate different quantities. Avoid averaging CV folds as if statistically independent. For event metrics define matching tolerance, event boundaries, false activation per unit rest time, missed-event denominator, stable-prediction criterion, abstentions/coverage. If using rejection, report performance with coverage, not only accepted predictions.

### 10.8. Table R5 — Pi deployment benchmark

| Metric | Unit | Actual value |
|---|---|---|
| Inference median / p95 | ms | TBD |
| Pipeline processing median / p95 | ms | TBD |
| End-to-end median / p95 | ms | TBD |
| p99 (if enough observations) | ms | TBD |
| Prediction throughput | predictions/s | TBD |
| CPU utilization (definition) | % | TBD |
| Peak / steady RAM (RSS definition) | MiB or MB | TBD |
| Model artifact size | KiB/MiB or KB/MB | TBD |
| Dropped samples / frames | count and % | TBD |
| Queue backlog | frames or ms | TBD |
| Sustained operation duration | min | TBD |
| Thermal status / throttling | observed status | TBD |
| False activations / missed gestures (live only) | defined denominator | TBD |
| Deadline misses | count and % | TBD |

Conceptual timing: onset/reference → samples/window ready → transport/processing → inference → smoothing/decision → visible output. End-to-end = output timestamp − defined reference timestamp (same/synchronized clock). Stages may overlap in streaming; do not sum them blindly. Document window fill/stride, warm-up, input rate, measurement method, repeated run count, thermal/load conditions and instrumentation overhead. A Raspberry Pi with fast inference does not establish hard real-time guarantees. Report measured deadline compliance under tested conditions.

### 10.9. Statistical analysis plan (SAP — proposed, pre-main-study)

| Objective | Candidate analysis | Conditions / limitations |
|---|---|---|
| Two matched channel/model configurations | Paired effect with interval; paired test if justified | Matched independent analysis units, suitable estimand |
| Multiple subsets | Repeated-measures method or Friedman when appropriate | Enough independent blocks, assumptions, prespecified contrasts |
| Cross-session degradation | Within-person matched differences | Account for sessions nested within person |
| Cross-subject | Individual held-out estimates, uncertainty | No overlap of subject groups; enough participants |
| Multiple comparisons | Holm or prespecified multiplicity control | Define hypothesis family beforehand |
| Latency | Median, IQR, p95/p99, deadline miss rate | Representative load; dependence and sample count |
| Small participant count | Individual descriptive results | Avoid unsupported population inference |
| Sample-size planning | Pilot/literature variance, target precision or power | Primary endpoint and meaningful difference must be defined |

Plan fields: target population, study design, unit of analysis, primary contrast, effect size, confidence interval method, alpha if confirmatory testing, missing data, multiplicity, assumption checks, sample-size rationale, sensitivity analyses, software/version, exploratory label and stopping rule. All TBD until approved. Report estimates and uncertainty even when p-value available; statistical significance is not practical significance. No fabricated p-values, confidence intervals, sample sizes or power. Do not treat overlapping windows as independent for inference. Cluster/bootstrap units must align with estimand (participant/session/trial); few independent participants limit bootstrap reliability. Lack of significance is not proof of equivalence; use a prespecified margin and valid equivalence/non-inferiority design if needed.

### 10.10. Discussion structure

1. Principal findings: answer each retained RQ using claim IDs and evidence. State unsupported hypotheses.
2. Channel effects: interpret specific configuration differences and placement-dependent constraints; alternative explanations.
3. Model selection: discrimination, complexity, latency, training burden and resource trade-offs; use a Pareto plot if helpful, not a single composite score chosen after results.
4. Session variability: reapplication, fatigue, posture, time and unmeasured confounding; no causal claims from uncontrolled factors.
5. Prior studies: compare study conditions, metrics, split and task, not headline rankings.
6. Practical implications: describe actual application constraints and observed compliance, not clinical effectiveness.
7. Limitations and future work: concrete limitations, how they affect validity and next experiments.

Observation example (placeholder): “Under the predefined evaluation protocol, the two-channel configuration achieved [VERIFIED MACRO-F1], compared with [VERIFIED MACRO-F1] for the three-channel configuration.”

Interpretation example: “This difference may reflect the discriminative contribution of the tested placements under the recorded gesture conditions. However, [ALTERNATIVE EXPLANATION AND LIMITATION].”

Conclusion scaffold: “This study evaluated [ACTUAL SCOPE]. Under [PROTOCOL], [PRIMARY VERIFIED FINDING]. On [ACTUAL DEVICE], [VERIFIED BENCHMARK FINDING]. These observations are limited to [POPULATION, PLACEMENT, SESSION, GESTURE AND TASK]. Future work should address [UNRESOLVED QUESTION].” No new results in conclusion.

---

## 11. Required Figures and Tables (Deliverable F)

### 11.1. Figure inventory

| ID | Figure | Data source / script | Priority |
|---|---|---|---|
| F01 | System architecture | As-built design and firmware docs | P0 |
| F02 | Hardware setup photo | Actual approved photo | P0 |
| F03 | Placement diagram | Protocol, approved photos or original schematic | P0 |
| F04 | Experimental timeline | Locked protocol, cue/rest/trial | P0 |
| F05 | Representative signals | Verified recordings; declared selection rule | P0 |
| F06 | Processing pipeline | Actual code/config | P0 |
| F07 | Group split diagram | Split manifest | P0 |
| F08 | Channel subsets vs Macro-F1 | E04 matched effects, intervals or paired points | P0 |
| F09 | Model comparison | E05 held-out data | P0 |
| F10 | Confusion matrix | Verified test predictions | P0 |
| F11 | Performance–latency scatter/Pareto | E05/E06 same model/config | P0 |
| F12 | Latency ECDF/distribution | Timestamp logs E06 | P0 |
| F13 | Cross-session paired plot | E09/E10 | P1 |
| F14 | Feature distributions | Mode-appropriate feature data | P1 |
| F15 | Sustained operation monitoring | E06/E11 CPU/RAM/queue/drop | P1 |

This is a production inventory, not 15 mandatory main-text figures. Combine panels or move supporting figures to supplement within journal constraints. No invented curves, bar heights or heatmaps. Use empty templates until verified data exist. Figure caption should explain dataset/split, units, aggregation, error bar definition, independent N, relevant abbreviations and any preprocessing. Do not cherry-pick representative traces; record selection rationale. Use Matplotlib and vector formats when supported, accessible colors, clear typography and journal-required raster resolution. Preserve source data and scripts; no deceptive image manipulation or generated experiment photos.

### 11.2. Table inventory

| ID | Table | Required evidence |
|---|---|---|
| T-I | Related studies comparison | Full-text matrix |
| T-II | Hardware configuration | Revisions, measurements |
| T-III | Participant/dataset characteristics | Aggregate manifest and QC |
| T-IV | Experimental protocol | Approved protocol |
| T-V | Feature definitions | Implementation and units |
| T-VI | Hyperparameters and training | Configs/search log |
| T-VII | Classification results | Verified predictions |
| T-VIII | Channel ablation | E04 |
| T-IX | Cross-session | E09/E10 if applicable |
| T-X | Deployment benchmark | E06/E11 |
| T-XI | BOM/cost | E12 if claimed |
| T-XII | Statistical contrasts | SAP and verified analysis |

### 11.3. Figure/table provenance template

`artifact_id | manuscript label | run IDs | source CSV/hash | script/commit | parameters | units/denominator | caption | reviewer | status`. Export plots from scripted source, avoid manual value editing in presentation software. Check table sums and consistency across abstract/results/supplement.

---

## 12. Academic Writing Plan (Deliverable H)

### 12.1. Recommended sequence

| Step | Task | Exit criteria |
|---|---|---|
| W01 | Literature and gap audit | Source matrix reviewed |
| W02 | Draft Methods and protocol | Planned vs actual distinguished |
| W03 | Freeze experimental setup/SAP | Approved split/metric/contrast |
| W04 | Results from verified runs | Traceable tables/figures |
| W05 | Discussion by RQ | Supported interpretation and alternatives |
| W06 | Introduction and related work revision | Gap and actual contribution aligned |
| W07 | Limitations and conclusion | Scope bounded |
| W08 | Title/abstract/keywords | Match final results |
| W09 | Internal review and rerun | Reviewer concerns resolved |
| W10 | Journal formatting/submission | Gate 6 passed |

Methods can be drafted before data collection as a protocol, not stated as completed. Lock method changes via version history. Maintain a single manuscript source and reference library; review changes by commit. Use Zotero + BibTeX/BibLaTeX if compatible with target style.

### 12.2. Academic English style guide

| Avoid | Prefer (only with supporting evidence) |
|---|---|
| Our revolutionary system | The proposed system |
| The best model | The highest-performing model among those evaluated |
| Extremely high accuracy | The model achieved [verified value and protocol] |
| First-ever / state-of-the-art | This study investigates... |
| Completely robust | Performance was evaluated under [conditions] |
| Works for everyone | Results apply to the evaluated participants |
| Perfect real-time performance | The system met the predefined deadline under [load] |
| Proves that | Provides evidence that |
| Significantly better | Difference [effect size]; statistical result only if valid |
| Cheap and effective | Estimated cost [BOM scope/date]; measured performance |
| No previous work | The reviewed studies did not establish [specific issue], within [search scope] |

Tense: present for established knowledge and figure references; past for actual methods/results; modal language for hypotheses, explanations and future work. Avoid unsupported certainty; report units and exact definitions. Prefer direct subject–verb sentences and explicit comparators. Every key scientific claim needs an appropriate citation or own evidence. Paraphrase based on understanding; do not copy text or patchwrite.

Terminology glossary: sEMG (surface electromyography), participant, session, trial, channel, window, stride, inference latency, end-to-end latency, Macro-F1, cross-session, cross-subject. Define at first use. Distinguish channel from muscle, trial from window, cue time from onset, classification from control, within-session from subject-independent performance.

### 12.3. References and source audit

- Verify author names, exact title, DOI, year, journal, volume/article ID, correction/retraction status.
- Identify page/table/section supporting each claim. Abstract-only verification is not enough for detailed method/metric claims.
- Use original studies for primary claims, reviews for synthesis, datasheets for hardware specifications, own logs for actual measured settings.
- Preserve licenses and permission for reused figures. Cite adapted figures as required.
- Use target journal style; export bibliography, cross-check in-text citations against references, remove uncited or unsupported entries.
- Maintain search date and access date for dynamic sources. Do not cite nonexistent papers, invented DOIs or unverified AI references.

## 13. Publication ethics, AI and author accountability

- No fabricated/falsified observations, participants, metrics, p-values, consent, approval, images or citations. Report negative/null findings and protocol deviations.
- Avoid plagiarism, duplicate publication, salami slicing, selective outcome reporting and simultaneous submission. Disclose prior thesis/preprint/conference overlap according to journal and copyright rules.
- Authors retain accountability for all analysis, text, figures, code and source verification. AI cannot be an author. Do not share identifiable data or confidential manuscripts/reviews with unauthorized AI tools.
- IEEE policy [P01/P02]: disclose generated article content (including text, figures, code) in acknowledgments, identify tool/sections/extent. Ordinary grammar editing is treated differently; disclosure recommended in the cited IEEE guidance. Verify current policy.
- Elsevier policy [P03]: human verification and responsibility; declare applicable generative AI use in manuscript preparation in the specified statement; check current image/data and basic editing exceptions. Do not assume AI-generated research images are allowed.
- Sensors [J07] and MBEC [J02]: follow current journal and publisher policies, not an imported generic disclosure. Disclose actual use, including substantive rewriting or analysis assistance where required.
- Maintain AI-use log: tool/version (if known), date, task, manuscript section/code, verification action, human reviewer. Do not record private participant data in log.

Sample declaration (adapt to actual use and journal requirements; not a factual statement yet):

> During the preparation of this manuscript, the authors used [TOOL] to assist with [ACTUAL PURPOSE AND SECTIONS]. The authors reviewed and verified the resulting content and take full responsibility for the accuracy and integrity of the work.

Required declarations: Ethics approval or exemption (actual reference if applicable), consent, funding, conflicts, CRediT author contributions, data availability, code availability, acknowledgments, AI disclosure, permissions. Never paste false default statements such as “no conflicts” or “ethical approval was not required” without confirmation.

---

## 14. Simulated Peer Review Report (Deliverable I)

This is a simulated internal review of proposed methodology, not actual journal feedback. No manuscript or results yet. Internal recommendation: hold submission until essential evidence is available.

### 14.1. Reviewer 1 — Signal Processing and Hardware

**General assessment:** “The proposed acquisition platform is relevant to low-channel sEMG research. However, the current documentation does not establish signal validity or acquisition reliability.”

| ID | Severity | Concern | Required revision / acceptance evidence |
|---|---|---|---|
| R1-01 | Major | Signal mode and analog bandwidth unknown | Verify revision and output mode; report actual bandwidth and justified processing |
| R1-02 | Major | Actual sampling rate/jitter/skew unknown | E01 timestamp/sequence logs, measured values and QC criteria |
| R1-03 | Major | ADC/serial integrity insufficient | Document reference, range, units, clipping/loss and sustained acquisition |
| R1-04 | Major | Electrical safety/ethics pending | Gate 0 approval before human acquisition |
| R1-05 | Major | Placement and reapplication not standardized | Landmarks, orientation, procedure and placement IDs; E10 if claim |
| R1-06 | Major | Artifact/saturation QC missing | E02 and main-study QC/exclusions |
| R1-07 | Major | Offline preprocessing may not deploy causally | Mode-specific pipeline, anti-alias rationale, actual online tests |
| R1-08 | Major | Real-time latency definition incomplete | E06/E11 timing reference, tails, backlog and resource logs |
| R1-09 | Minor | Hardware revision, units and diagrams unclear | Correct captions, BOM and terminology |
| R1-10 | Minor | Software/firmware versions absent | Commit, OS/runtime and config references |

Missing experiments: E01, E02, E06; E10/E11 if claims require. Reproducibility concerns: complete as-built configuration and acquisition log not available. Required revisions: implement and verify before reporting, not just edit text.

### 14.2. Reviewer 2 — Machine Learning Methodology

**General assessment:** “The candidate classifiers are appropriate, but independence between training and test data, model selection and statistical validity have not yet been demonstrated.”

| ID | Severity | Concern | Required revision / acceptance evidence |
|---|---|---|---|
| R2-01 | Major | Overlapping-window leakage | Group-aware split before windowing; automated split audit |
| R2-02 | Major | Transform and tuning leakage | Train-fold fit; nested group CV or disjoint validation/test |
| R2-03 | Major | Model/channel selection on test | Freeze selection rule on development; independent test |
| R2-04 | Major | Participant/session/trial counts unknown | Dataset manifest, grouped counts, sample-size rationale |
| R2-05 | Major | Baselines and class imbalance | Dummy/simple models, class support, macro and per-class metrics |
| R2-06 | Major | Fairness of comparison | Same eligible trials, split, tuning budgets and metrics |
| R2-07 | Major | Missing ablation | E04 seven configurations, E08 if feature claim |
| R2-08 | Major | Pseudoreplication and uncertainty | SAP, matched analysis units and appropriate intervals |
| R2-09 | Major | Generalization unsupported | E09/E13 where claimed; otherwise narrow scope |
| R2-10 | Minor | Hyperparameter/seed/env missing | Run registry, exact config and command |
| R2-11 | Minor | Prediction and confusion labels inconsistent risk | Recompute from saved predictions, fixed class order |

Missing experiments: E03–05, E08/E09 as applicable. Required revisions include independent rerun and leakage audit, not reliance on a high accuracy value.

### 14.3. Reviewer 3 — Novelty and Scientific Contribution

**General assessment:** “The integration of commercial sensors and edge hardware does not independently establish novelty. A specific unresolved research question and an evidence-supported contribution are required.”

| ID | Severity | Concern | Required revision / acceptance evidence |
|---|---|---|---|
| R3-01 | Major | Hardware integration presented as novelty | Closest-paper audit and revised contribution statement |
| R3-02 | Major | Low-channel prior work exists | Full-text thematic review; identify a defensible extension |
| R3-03 | Major | Sensor optimization claim too broad | Limit to tested placements/subsets and matched ablation |
| R3-04 | Major | Missing trade-off evidence | E04/E05/E06 performance and latency analysis |
| R3-05 | Major | Robustness not established | E09/E10 if claim retained |
| R3-06 | Major | Low-cost claim unsupported | E12 BOM and comparison scope or remove wording |
| R3-07 | Major | Clinical relevance overclaimed | Remove unsupported clinical claims; discuss intended scope |
| R3-08 | Major | External validity unknown | Participant-level reporting, limitations and appropriate study design |
| R3-09 | Major | Reproducibility missing | Versioned code/config/data access; rerun |
| R3-10 | Minor | Title/intro may overstate contributions | Align with RQ and actual evidence |
| R3-11 | Minor | Related Work lacks synthesis | Organize by themes; compare validation and tasks |

Missing experiments: E04, E06, E09/E12 conditional. Required revisions: complete gap audit, ensure results address question and revise claims even if results contradict hypotheses.

### 14.4. Concern resolution plan

| Action ID | Reviewer concern | Owner proposed | Deliverable / verification |
|---|---|---|---|
| A01 | R1-04 | A + B + GVHD/specialist | Gate 0 documentation |
| A02 | R1-01–03, R1-06 | A | E01/E02 acquisition/QC report |
| A03 | R1-05 | A + B | Approved placement protocol |
| A04 | R3-01–02, R3-11 | B, A reviews | Closest-paper matrix and gap |
| A05 | R2-04 | A + B | Dataset manifest and counts |
| A06 | R2-01–03 | B, A verifies | Split audit and frozen evaluation |
| A07 | R2-05–06 | B | Baseline/model report |
| A08 | R2-07, R3-03–04 | B | Channel ablation verified |
| A09 | R1-07–08, R3-04 | A | Pi pipeline and benchmark report |
| A10 | R2-08–09, R3-08 | B + GVHD | SAP, robustness if supported, limitations |
| A11 | R1-10, R2-10–11, R3-09 | A + B | Cross-rerun and evidence audit |
| A12 | R3-06–07, R3-10 | A + B | BOM if needed, claim matrix and draft |
| A13 | All unresolved | A + B + GVHD | Internal review sign-off; hold if critical |

---

## 15. Limitations, validity and reproducibility package

### 15.1. Threats to validity register

| Threat (candidate, not necessarily observed) | Impact | Mitigation / reporting |
|---|---|---|
| Three placements only | Limited coverage | No global placement optimization claim |
| Small participant sample | External validity, imprecise estimates | Participant-level results, limit scope |
| Few sessions | Session robustness unknown | Repeated sessions or remove claim |
| Electrode displacement/reapplication | Distribution shift | Document procedure and variation |
| Fatigue/posture/gesture effort | Confounding | Rest, counterbalancing, record deviations |
| ADC/fs constraints and aliasing | Signal fidelity | E01 measurement, report bandwidth limits |
| ENV/RECT signal | Different information from RAW | Mode-specific claims/features |
| Group leakage or test selection | Optimistic performance | Group split, train-only fitting, locked test |
| Cue/onset ambiguity | Biased latency | Defined onset or cue-to-output label |
| Pi thermal/load variations | Tail latency | Repeated sustained benchmark |
| Single hardware platform | Limited portability | Report exact device and OS |
| No clinical validation | No clinical effectiveness claims | Limit to evaluated experimental setting |
| Consent/licensing restrictions | Data sharing limits | Controlled access and documented procedure |

Final limitation section must state actual observed or design-based limitations, not claim every listed risk occurred. Distinguish internal validity (measurement/confounding), construct validity (metric and task definition), external validity (population/device/context) and statistical conclusion validity (sample size, dependence, uncertainty).

### 15.2. Suggested repository layout

Integrate into existing repository; do not duplicate canonical documents unnecessarily. Proposed layout, not an assertion that files exist:

```text
sEMG-Hand-Gesture-Recognition/
├── docs/
│   ├── PROJECT_CONTEXT.md
│   ├── RESEARCH_DECISIONS.md
│   ├── EXPERIMENT_PROTOCOL.md
│   ├── RESULTS_LOG.md
│   └── TASK_TRACKER.xlsx
├── literature/
│   ├── literature_matrix.csv
│   ├── search_strategy.md
│   └── references.bib
├── hardware/
│   ├── bill_of_materials.csv
│   ├── system_architecture/
│   ├── sensor_placement/
│   └── validation/
├── firmware/arduino/
├── data/
│   ├── README.md
│   ├── manifests/
│   ├── splits/
│   └── data_dictionary.md
├── src/
│   ├── acquisition/
│   ├── preprocessing/
│   ├── features/
│   ├── training/
│   ├── evaluation/
│   └── deployment/
├── configs/
├── tests/
├── experiments/
│   ├── channel_ablation/
│   ├── model_comparison/
│   ├── cross_session/
│   └── realtime_benchmark/
├── results/
│   ├── metrics/
│   ├── predictions/
│   ├── figures/
│   ├── tables/
│   └── benchmark_logs/
├── paper/
│   ├── INTERNATIONAL_SCIENTIFIC_PAPER_WRITING.md
│   ├── README.md
│   ├── manuscript/
│   ├── supplementary/
│   ├── CLAIM_EVIDENCE_MATRIX.md
│   ├── JOURNAL_SHORTLIST.md
│   ├── REVIEWER_REPORT.md
│   ├── SUBMISSION_CHECKLIST.md
│   └── revisions/
├── requirements.txt
├── CITATION.cff
├── LICENSE
└── README.md
```

Do not commit consent documents, identity keys or private recordings to public repositories. Use separate restricted storage and explicit permissions. Code license does not automatically license data. Data sharing must comply with consent, institution and journal; controlled access may be appropriate. State what is available, how and under which conditions rather than promising unrestricted release. Archive versions and persistent identifiers only when authorized.

### 15.3. Independent reproduction checklist

- [ ] A freezes firmware/benchmark config; B checks acquisition logs and repeats a defined benchmark.
- [ ] B freezes training/evaluation config; A reruns a defined baseline from documented commands and split hash.
- [ ] Verify predictions/metrics within predeclared numerical tolerance, explain stochastic/hardware timing variation.
- [ ] Rebuild manuscript figure/table from source CSV with matching version and IDs.
- [ ] Record environment, seed, device, command, result differences, reviewer and status.
- [ ] Preserve old runs; mark invalidations with reason. No overwrite of evidence.

## 16. Submission Preparation Checklist (Deliverable J)

### Scientific integrity
- [ ] Verified runs and claim matrix align with Abstract, Results and Conclusion.
- [ ] All source references and reused figures checked.
- [ ] Protocol deviations, exclusions, null results and uncertainty reported.
- [ ] No unresolved leakage, fabricated results or inappropriate population/clinical claims.
- [ ] Simulated major concerns resolved or scope revised.

### Manuscript files
- [ ] Correct article type, template, word/page limits, anonymization if required.
- [ ] Final title, structured/unstructured abstract as required, keywords, affiliations and ORCID.
- [ ] High-quality figures, captions, tables, supplementary materials, reporting checklist if required.
- [ ] References and cross-references correct; no unresolved TBD/placeholders.
- [ ] Data/code availability and permitted access instructions included.

### Ethics and authorship
- [ ] Ethics approval/exemption details and consent wording reflect actual record.
- [ ] CRediT, funding, conflicts, acknowledgments, AI disclosure and permissions confirmed.
- [ ] Author order, corresponding author and affiliation agreed; all authors approve final draft.
- [ ] Prior dissemination (thesis, preprint, conference) checked and disclosed as required.

### Journal and submission workflow
- [ ] Official scope, indexing, quartile/year/category (if institution requires), APC and funding refreshed.
- [ ] Verify live submission portal via publisher website, not unsolicited links.
- [ ] Cover letter, suggested/excluded reviewers if requested (no conflicts or fake identities).
- [ ] Confirm no concurrent submission elsewhere; all authors approve submission.
- [ ] Save exact submitted manuscript, supplementary files, cover letter, version/hash, receipt and manuscript ID.
- [ ] Proof stage: verify author names, affiliations, equations, values, figures, license and legitimate invoice.

### 16.1. Cover letter template (English; fill only verified facts)

> Dear Editor,
>
> We wish to submit our manuscript entitled “[FINAL TITLE]” for consideration as a [ARTICLE TYPE] in [JOURNAL].
>
> This study investigates [VERIFIED RESEARCH QUESTION] in the context of low-channel surface electromyography-based hand gesture recognition. Using [ACTUAL EXPERIMENTAL APPROACH], we evaluate [ACTUAL OBJECTIVES].
>
> The principal contributions are [EVIDENCE-SUPPORTED CONTRIBUTIONS, WITH SPECIFIC FINDINGS IF APPROPRIATE]. We believe the manuscript is relevant to the journal's readership because [CONNECTION TO SCOPE AND RECENT WORK].
>
> [REQUIRED ORIGINALITY, AUTHOR APPROVAL, ETHICS, CONFLICT AND PRIOR DISSEMINATION DECLARATIONS — VERIFY BEFORE USE.]
>
> Thank you for considering our manuscript.
>
> Sincerely,  
> [CORRESPONDING AUTHOR]  
> [AFFILIATION]  
> [CONTACT DETAILS]

Never send until all placeholders replaced and approvals obtained.

## 17. Revision Strategy (Deliverable K)

### 17.1. Decision handling

```mermaid
flowchart TD
    A[Editorial decision] --> B[Revision invited]
    A --> C[Rejection]
    B --> D[Create reviewer comment matrix]
    C --> E[Evaluate reasons and scope]
    E --> D
    D --> F[Prioritize scientific validity and experiments]
    F --> G[Perform allowed revisions and re-verify]
    G --> H[Update manuscript and response letter]
    H --> I[All authors review]
    I --> J[Resubmit if invited or select new journal]
```

Do not submit elsewhere while active review remains. If rejected, revise before submitting to another journal; check transfer terms. If a revision request cannot be met, provide scientific reason, narrow claim and explain remaining limitation. Seek an extension through editor if necessary; no promise of completion without a feasible plan.

### 17.2. Reviewer response matrix

| Comment ID (simulated) | Concern | Action | Evidence | Location | Status |
|---|---|---|---|---|---|
| R1-02 | Sampling rate unclear | E01 benchmark | TBD | Methods | Pending |
| R1-05 | Placement insufficient | Document procedure | TBD | Methods | Pending |
| R2-01 | Leakage | Group split audit | TBD | Evaluation | Pending |
| R2-08 | Missing uncertainty | SAP and analysis | TBD | Results | Pending |
| R3-01 | Novelty unclear | Literature audit | TBD | Introduction | Pending |
| R3-03 | Channel claims | Matched ablation | TBD | Results/Discussion | Pending |

For real reviews use verbatim comment (private authorized storage), classify validity/new experiment/clarification/formatting, assign owner and due date, add response, manuscript location and evidence ID. Mark new analyses post-hoc if not prespecified. Never claim unperformed experiments.

Response example:

> We thank the reviewer for identifying this concern. We have revised [ACTUAL PROCEDURE] to [SPECIFIC CHANGE]. We repeated [EXPERIMENT ID] under [UPDATED PROTOCOL], and the corresponding results are reported in [FIGURE/TABLE]. The revised methodology appears in [SECTION AND LINE NUMBERS].

If unable to comply:

> We agree that [ISSUE] is important. The available data do not permit [REQUESTED ANALYSIS] because [VERIFIED LIMITATION]. We have therefore restricted our claim to [SUPPORTED SCOPE] and added this limitation in [SECTION/LINES].

Keep professional and evidence-focused. Do not argue with tone; distinguish actual change from explanation. Supply clean and tracked manuscripts if journal requests; maintain versioned response files and reviewer-comment mapping.

---

## 18. Responsibilities for Two Co-authors (Deliverable L)

A/B are proposed roles because skills and schedules unknown. They do not determine author order.

| Work package | Member A — Hardware/Embedded lead | Member B — ML/Research lead |
|---|---|---|
| Research direction | Co-develop, technical feasibility | Co-develop, literature synthesis |
| Ethics/safety | Coordinate hardware review | Coordinate study records, both comply |
| Acquisition/placement | Lead | Verify/QC review |
| Dataset/protocol | Co-design and record | Co-design, manifest and QC |
| Signal processing | Review online equivalence | Lead pipeline and feature extraction |
| ML and splits | Independently audit | Lead model/tuning/evaluation |
| Ablation/statistics | Verify matched evidence | Lead analysis with GVHD |
| Pi benchmark | Lead deployment and timing | Verify metrics and workload |
| Writing | Hardware/real-time methods and results | Related work/ML methods and results |
| Discussion/limitations | Co-write | Co-write |
| Reproducibility | Rerun B's experiments | Rerun A's tests |
| Submission/revision | Co-approve | Coordinate draft, co-approve |

### 18.1. CRediT planning (actual statement TBD)

| CRediT role | A planned | B planned |
|---|---|---|
| Conceptualization | Shared | Shared |
| Methodology | Shared | Shared |
| Software | Shared | Shared |
| Investigation | Shared | Shared |
| Data curation | Shared | Shared |
| Formal analysis | Support | Lead |
| Validation | Shared | Shared |
| Visualization | Support | Lead |
| Resources | Lead | Support |
| Writing – original draft | Shared | Shared |
| Writing – review & editing | Shared | Shared |
| Project administration | Shared | Shared |
| Funding acquisition / Supervision | TBD if applicable | TBD if applicable |

Agree authorship according to actual contributions and journal criteria; GVHD authorship only if qualifying. No gift/ghost authorship or AI authorship. Discuss order and corresponding author early, revisit after contributions known and document all approvals.

### 18.2. Internal collaboration routine (proposed)

At each milestone: owner produces artifact, other member verifies, both log decisions/blockers, GVHD approves scientific scope or required gates. Do not mark own results Verified without review. Track dependencies and due dates in canonical `TASK_TRACKER.xlsx` after skills/deadline clarified. Use run IDs and commits in task completion criteria rather than “done” without evidence.

## 19. Publication roadmap and handoff to PROMPT 08

Milestone-based rather than invented dates. Actual timeline depends on deadline, recruitment, ethics, hardware validation, budget and availability.

| Phase | Dependency | Exit evidence |
|---|---|---|
| P01 Research direction | Context, GVHD | Approved RQ/scope |
| P02 Literature review | Search and full text | Gap and closest-paper audit |
| P03 Hardware & safety | Equipment, specialist | Bench evidence, safety/ethics gate |
| P04 Pilot | Gate 0 + suitable bench results | Pilot QC, frozen protocol/SAP |
| P05 Main data collection | Approved locked protocol | Dataset manifest, QC, split |
| P06 Baselines/ML | Valid data/split | E03/E05 verified |
| P07 Ablation/robustness | Data and models | E04, conditional E09/E10 |
| P08 Edge benchmark | Frozen pipeline | E06/E11 if claimed |
| P09 Statistical analysis | Verified runs | Effect/uncertainty, SAP review |
| P10 Manuscript | Claims and results | Complete evidence-linked draft |
| P11 Internal review | Draft, reproducibility package | Major concerns resolved |
| P12 Submission | Gates 0–6 as applicable | All authors approve; submission ID |
| P13 Revision | Actual reviewer feedback | Response matrix, evidence and new version |

P02/P03 may run in parallel; no human measurements before Gate 0. A new study can be planned without manufacturing a paper-ready narrative. Prioritize graduation deliverables over costly or unfeasible journal expansion.

### 19.1. Minimum viable scientific scope (proposal)

Validated 3-channel acquisition; controlled dataset with ethics/QC; leakage-safe baseline; seven matched channel subsets; lightweight model comparison; actual Pi computational benchmark; live event evidence if claiming live real-time recognition; reproducible code/config/results; limitations. Cross-session extension preferred over large DL expansion if sufficient repeated sessions. All of these are necessary for the stated proposed scope, not sufficient guarantees of publication. If novelty or evidence remains weak, complete a rigorous thesis and reconsider paper target.

### 19.2. AI model recommendation (if available in user's plan)

| Task | Suggested effort |
|---|---|
| Literature/gap audit, study validity, statistical plan, reviewer simulation | GPT-6.2 High / Extra High |
| Results interpretation, discussion, methodology audit | GPT-6.2 High / Extra High |
| Academic English editing, outline, format | GPT-6.2 Medium / High |

AI effort does not replace human verification, statistical expertise, safety review or actual experiments. Availability may vary by plan.

## 20. Proposed decisions, blockers and next actions

### 20.1. Proposed decision register (not applied to project files)

IDs D10–D18 continue the current D01–D09 list; check conflicts with other phase documents before adoption. All Proposed; need GVHD and team review.

| ID | Decision | Evidence / dependency | Alternatives |
|---|---|---|---|
| D10 | Channel configuration primary focus | Literature matrix + pilot | Robustness or deployment primary focus |
| D11 | Lightweight ML and edge efficiency supporting | E05/E06 | Narrow to classification only |
| D12 | Macro-F1 primary metric | Approved estimand/SAP | Another justified primary endpoint |
| D13 | All seven channel subsets | Matched trials/splits | Reduced prespecified contrast if resources limited |
| D14 | Prefer cross-session extension before extra DL | Repeated-session feasibility | Narrow within-session scope |
| D15 | MBEC preliminary reference journal | Scope/evidence/budget | BSPC/Sensors/IEEE Access |
| D16 | Claim–Evidence Matrix mandatory | Run/source IDs | Equivalent auditable evidence mapping |
| D17 | Independent reproduction by co-author | Code/data access and review | External reviewer if feasible |
| D18 | No submission before readiness gates | Approval and verified evidence | Hold or narrow scope; never waive integrity |

### 20.2. Blocker register

| ID | Blocker | Priority | Next task / owner proposed |
|---|---|---|---|
| B01 | Safety/ethics unconfirmed | Critical | A+B+GVHD/specialist: Gate 0 |
| B02 | Signal mode/acquisition unverified | Critical | A: E01 bench validation |
| B03 | Literature matrix unavailable, novelty unverified | Critical | B: full-text audit |
| B04 | Dataset not provided, protocol not locked | Critical | A+B: pilot after approval, freeze protocol |
| B05 | No verified experimental results | Critical | A+B: registry and experiments after data |
| B06 | Participant count/SAP unknown | High | B+GVHD: estimand/sample rationale |
| B07 | Budget, electrodes, deadline unknown | High | A+B: resource plan PROMPT 08 |
| B08 | Skills/author responsibilities unconfirmed | Medium | A+B: actual role agreement |
| B09 | BSPC metadata and several quartiles unverified | Medium | B: official sources before target lock |
| B10 | MBEC submission portal status warning | Medium | Corresponding author: confirm live publisher portal before submit |
| B11 | Other phase outputs not available for detailed audit | High | A+B: reconcile canonical decisions and versions |

**Next actions in order:** (1) Review proposed RQ and gap with GVHD; (2) complete safety/ethics and bench checks; (3) finalize pilot/protocol/SAP; (4) collect and validate data; (5) run and independently review experiments; (6) prepare evidence-based manuscript. PROMPT 08 should convert these to WBS, task dependencies, budget, risks, milestone acceptance criteria, and deadlines agreed by the two members.

### 20.3. Deliverables status

| ID | Deliverable | Status |
|---|---|---|
| A | Feasibility assessment | Preliminary, not submission ready |
| B | Journal shortlist | Four candidates; verification limits documented |
| C | Readiness checklist | Designed; unchecked |
| D | Paper outline | Draft |
| E | Claim–Evidence Matrix | Proposed claims; evidence pending |
| F | Figures and Tables | Inventory/templates; no fabricated plots |
| G | Experimental evidence | Planned, not performed |
| H | Academic writing plan | Proposed |
| I | Simulated peer review | Three internal reviewer perspectives |
| J | Submission checklist | Designed, not passed |
| K | Revision strategy | Template, no actual reviews |
| L | Two co-authors' responsibilities | Proposed, not approved |

---

## Appendix A — Journal verification record template

```text
journal_name / ISSN:
publisher / official website:
accessed_date / source links:
aims_and_scope / closest papers:
article_type / format / page and abstract limits:
indexing source and date:
quartile system / category / metric year / release date:
publishing model / fee / currency / tax / fee effective date:
waiver or institutional agreement verified:
funding approval:
ethics / AI / data and code / preprint policies:
submission portal verified from publisher:
fit rationale / blockers:
reviewer / date / decision:
```

## Appendix B — Manuscript evidence and version record

```text
manuscript_version:
protocol_version / approval:
dataset_version / checksum / split manifest:
run IDs / verified status:
source matrix version / final search date:
claim matrix version:
figure and table registry:
Git commit / environment / model hashes:
AI use log / author declarations:
open major concerns:
A review / date:
B review / date:
GVHD review / date:
submission status: HOLD / APPROVED TO SUBMIT (only after actual approval)
```

## Appendix C — Source register and verification notes

### C.1. Project sources (read directly on 01/12/2026)

- `PROJECT_CONTEXT.md` v1.0, `RESEARCH_DECISIONS.md` v1.0, `EXPERIMENT_PROTOCOL.md` v1.0, `RESULTS_LOG.md` v1.0. These define current status and design proposals. `TASK_TRACKER.xlsx` present but not audited. No results or approvals inferred.
- Prior PROMPT 07 analysis in this conversation: basis for deliverable structure, proposals, English examples, experiment and reviewer inventories. This file refines wording, adds operational acceptance criteria and clarifies incomplete external verification rather than copying UI widgets.

### C.2. Journal sources (publisher pages checked or verification limits noted 01/12/2026)

| ID | Source | Verification |
|---|---|---|
| J01 | [MBEC home](https://link.springer.com/journal/11517) | Hybrid, publisher indexing |
| J02 | [MBEC author guidelines](https://link.springer.com/journal/11517/submission-guidelines) | Article types, 18/12-page limits, main-text structure, introduction guidance |
| J03 | [MBEC publishing options and APC](https://link.springer.com/journal/11517/how-to-publish-with-us) | Subscription no APC, OA fees |
| J04 | [MBEC linked submission portal](https://www.editorialmanager.com/mbec/default.aspx) | Linked from publisher; site under development warning observed |
| J05 | [BSPC publisher shop listing](https://shop.elsevier.com/journals/biomedical-signal-processing-and-control/1746-8094) | Scope; main ScienceDirect page blocked 403 |
| J06 | [Sensors home](https://www.mdpi.com/journal/sensors) | Scope, indexing, publisher-displayed quartiles; year of category ranking not independently verified |
| J07 | [Sensors instructions](https://www.mdpi.com/journal/sensors/instructions) | Author requirements, AI authorship policy |
| J08 | [Sensors APC](https://www.mdpi.com/journal/sensors/apc) | CHF 2,600 |
| J09 | [IEEE Access APC](https://ieeeaccess.ieee.org/about/article-processing-charges/) | USD 2,160 plus applicable taxes |
| J10 | [IEEE Access bibliometrics](https://ieeeaccess.ieee.org/about/bibliometrics/) | Publisher indexing, 2025 citation data |
| J11 | [IEEE Access submission guidelines](https://ieeeaccess.ieee.org/authors/submission-guidelines/) | Template and author responsibilities |
| J12 | [IEEE Access preparing your article](https://ieeeaccess.ieee.org/authors/preparing-your-article/) | Preparation, AI guidance |

Do not treat direct portal access or publisher indexing as independent certification. Fees and policies should be rechecked on submission and acceptance dates. Relevant published studies are linked in Sections 3 and 6; not all full texts have been extracted. Source leads marked audit pending must be checked before inclusion in bibliography. No invented impact factor, acceptance rate, quartile, author names or experimental metrics.

### C.3. Hardware and policy resources

| ID | Resource | Use / verification |
|---|---|---|
| H01 | [MyoWare](https://myoware.com/) | Manufacturer starting point; verify sensor revision |
| H02 | [SparkFun learning resources](https://learn.sparkfun.com/) | Shield and hookup documentation; verify exact part |
| H03 | [Arduino UNO R3](https://docs.arduino.cc/hardware/uno-rev3/) | Device specifications; actual measured acquisition still required |
| H04 | [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/) | Deployment configuration; benchmark actual Pi |
| P01 | [IEEE journal submission and peer review policies](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/) | AI disclosure, originality |
| P02 | [IEEE AI-generated text guidelines](https://open.ieee.org/author-guidelines-for-artificial-intelligence-ai-generated-text/) | Disclosure and editing distinction |
| P03 | [Elsevier generative AI policies for journals](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) | AI responsibility and declaration |

Hardware resources are inherited starting points, not verified wiring/safety instructions in this writing document. Policy links checked for relevant guidance, must refresh at submission.

## Appendix D — Change log

| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0 | 2026-12-01 | Convert PROMPT 07 into standalone Markdown; source links, evidence templates, verification limits, conditional experimental scope, decision and blocker registers | Draft; team/GVHD review pending |

**FINAL NOTE:** Scientific novelty remains unverified. No participant numbers, accuracy, Macro-F1, latency, p-values or approvals are invented. The proposed paper direction is conditional on scientific evidence and feasibility. This document is a planning and writing guide, not an original research manuscript or a guarantee of publication. The immediate goal is rigorous completion of the graduation thesis, with a transparent pathway to publication if the results justify it.
