# SYSTEMATIC LITERATURE REVIEW — sEMG Hand Gesture Recognition

**Phiên bản:** v1.1 — bản hợp nhất Markdown  
**Ngày hợp nhất:** 01/12/2026  
**Ngày tìm kiếm sơ bộ được ghi nhận:** 29/11/2026  
**Trạng thái:** Draft / Structured Literature Review with a Proposed Systematic Search Protocol  
**Project:** sEMG Hand Gesture Recognition – Graduation Thesis  
**Phạm vi:** Low-cost, three-channel sEMG, channel ablation, robustness and real-time edge deployment  
**Reviewer:** Thành viên A / B (chưa nghiệm thu độc lập); GVHD (chưa duyệt)

> Tên file sử dụng SYSTEMATIC_LITERATURE_REVIEW để phù hợp tổ chức project, không đồng nghĩa với tuyên bố đã hoàn thành systematic review. Đây là tài liệu làm việc hợp nhất từ Chat 02, workbook và báo cáo v1.0. Các bản ghi P01–P20 và mức xác minh được kế thừa; không có lượt tìm kiếm học thuật hoặc kiểm tra DOI/full text mới trong lần hợp nhất này. Không sử dụng tài liệu này như bằng chứng về novelty đã được xác lập.

## 0. Executive summary

- Corpus sơ bộ gồm 20 bài ứng viên: 14 bài giai đoạn 2020–2026, 6 bài nền tảng trước 2020. Chưa có quyết định inclusion cuối cùng của hai reviewer.
- Tiền lệ trực tiếp: P01 sử dụng 3 MyoWare và Arduino; P02 sử dụng MyoWare 2.0 ENV và Arduino UNO; P03 khảo sát tối thiểu số kênh với LOSO. Không thể dùng riêng cấu hình 3 cảm biến, giảm kênh hoặc so sánh classifier làm lập luận tính mới.
- Đề xuất đóng góp chính có điều kiện: đánh giá độ bền qua phiên đo (cross-session) khi đặt lại điện cực, trên phần cứng giá rẻ thực tế; channel ablation và edge benchmarking là hai yếu tố hỗ trợ. Đây là giả thuyết định vị nghiên cứu, chưa phải research gap được chứng minh.
- Phương án tối thiểu nếu thiếu dữ liệu: engineering feasibility study có kiểm soát leakage, không suy rộng quần thể.
- Trước main study: hoàn thành search/screening/QA, chốt mode RAW/RECT/ENV sau bench test, kiểm tra điện an toàn và ethics, thống nhất protocol, nguồn lực và split.

### 0.1. Nguồn nội bộ và quy ước

| Tài liệu | Vai trò |
|---|---|
| PROJECT_CONTEXT.md v1.0 | Inventory, phạm vi, giới hạn, kiến trúc ứng viên |
| RESEARCH_DECISIONS.md v1.0 | D01–D09 và RQ1–RQ3 chưa duyệt |
| EXPERIMENT_PROTOCOL.md v1.0 | Safety, ethics, pilot, QC, split, latency |
| RESULTS_LOG.md v1.0 | Chưa có dữ liệu hay metric thực nghiệm xác nhận |
| sEMG_Literature_Matrix_v1.0.xlsx | Nguồn chính cho 20 bản ghi, 22 trường, screening, QA, gap và search log |
| sEMG_Structured_Literature_Review_v1.0.docx | Nguồn tường thuật, kết luận và handoff |
| Chat 02 – Systematic Literature Review | Protocol và giải thích tiếng Việt |

- **P01–P20:** mã ổn định cho tài liệu, không phải thứ hạng; [Pxx] dẫn đến hồ sơ và danh mục tham khảo bên dưới.
- **Full-text sections + metadata:** đã xem một số phần trên trang có full text theo ghi nhận trước; không có nghĩa đã audit toàn văn, phụ lục hay mọi trường.
- **Abstract + metadata / Indexed abstract/excerpt + metadata:** nguồn giới hạn; không suy diễn chi tiết phương pháp.
- **Not verified:** chưa xác minh từ tài liệu đã truy xuất. **Not reported:** chỉ dùng khi đã kiểm tra phần full text có liên quan và xác nhận không được báo cáo. Không tự đổi Not verified thành Not reported.
- Các thông số và kết quả trong hồ sơ Pxx là dữ liệu trích xuất kế thừa, không phải kết quả của nhóm. Phần nhận xét reviewer và đề xuất thực nghiệm được phân biệt rõ với kết luận tác giả.
- Giữ tiếng Anh cho các trường trích xuất để bảo toàn nội dung workbook; phân tích và hướng dẫn bằng tiếng Việt.

## Mục lục

- [A. Search Protocol](#a-search-protocol)
- [B. Paper Screening Table](#b-paper-screening-table)
- [C. Literature Review Matrix](#c-literature-review-matrix)
- [D. Methodology Comparison](#d-methodology-comparison)
- [E. Research Gap Matrix](#e-research-gap-matrix)
- [F. Top 10 Most Relevant Papers](#f-top-10-most-relevant-papers)
- [G. Critical Analysis](#g-critical-analysis)
- [H. Proposed Related Work Outline](#h-proposed-related-work-outline)
- [I. Reference List](#i-reference-list)
- [J. Missing Evidence](#j-missing-evidence)
- [K. Project Handoff](#k-project-handoff)
- [L. Appendices and Audit Templates](#l-appendices-and-audit-templates)

## A. Search Protocol

### A1. Project basis

Hệ thống ứng viên: 3 MyoWare 2.0 Muscle Sensor → 3 Link Shield/TRS → MyoWare Arduino Shield + Arduino UNO R3 → serial → Raspberry Pi 4 Model B 8 GB → lưu dữ liệu, xử lý, phân loại và hiển thị. Có 30 điện cực trong inventory khai báo, hai thành viên thực hiện; không đồng nhất hai thành viên với số đối tượng cần tuyển. Wiring, nguồn, cách ly điện, mode, sampling rate, baud rate, vị trí cơ, gesture set, số người/phiên/trial, deadline và ngân sách chưa khóa. Không nối người vào hệ thống chưa được đánh giá an toàn.

### A2. Literature questions

| ID | Research question |
|---|---|
| LQ1 | Với 1–4 kênh sEMG vật lý, khả năng và giới hạn của nhận dạng cử chỉ là gì? |
| LQ2 | Vị trí điện cực, channel selection và chất lượng tín hiệu ảnh hưởng thế nào? |
| LQ3 | Traditional ML và lightweight DL có trade-off gì trong điều kiện ít kênh? |
| LQ4 | Cross-subject và cross-session generalization được đánh giá và cải thiện thế nào? |
| LQ5 | Điều kiện nào cần thiết để triển khai real-time trên edge hardware giá rẻ? |
| LQ6 | Bằng chứng còn thiếu về performance, robustness, latency, chi phí và reproducibility là gì? |

### A3. Scope and search concepts

| Thành phần | Quy định đề xuất |
|---|---|
| Population | Người tham gia có tín hiệu sEMG chi trên; ghi rõ quần thể, không trộn nhóm bệnh và khỏe mạnh |
| Intervention | Thu nhận, xử lý và phân loại cử chỉ/movement từ sEMG |
| Comparison | Số kênh, placement, mode, features, classifiers, evaluation và deployment |
| Outcomes | Accuracy, macro-F1, balanced accuracy, latency, generalization, resource cost, QC |
| Study design | Thực nghiệm, dataset, benchmark, acquisition validation; review dùng làm bối cảnh/citation chasing |
| Thời gian | 01/01/2020–29/11/2026; nghiên cứu nền tảng trước 2020 có giải trình riêng |
| Ngôn ngữ | Ưu tiên tiếng Anh; ghi nhận hạn chế ngôn ngữ |
| Loại ấn phẩm | Ưu tiên journal/conference peer-reviewed; xác minh trạng thái, preprint không đánh đồng peer-reviewed |
| Low-channel | Quy ước 1–4 physical channels, không phải ngưỡng chuẩn của toàn lĩnh vực; cho phép HD dataset nếu liên quan selection/benchmark |

| Nhóm | Keywords |
|---|---|
| K1 | surface electromyography; sEMG; EMG; myoelectric |
| K2 | hand gesture recognition; hand movement classification; finger gesture; myoelectric control |
| K3 | low-channel; sparse-channel; few-channel; channel selection; channel reduction |
| K4 | low-cost; wearable; MyoWare; Arduino; Raspberry Pi |
| K5 | electrode placement; sensor placement; electrode shift; displacement |
| K6 | feature extraction; time-domain; frequency-domain; preprocessing |
| K7 | LDA; SVM; Random Forest; CNN; TCN; lightweight neural network |
| K8 | cross-subject; inter-subject; cross-session; inter-session; domain adaptation |
| K9 | real-time; embedded; edge AI; TinyML; latency; inference |
| K10 | NinaPro; CapgMyo; CSL-HDEMG; putEMG; benchmark; dataset |

Không AND cả mười nhóm. Chạy Q0 rộng và Q0 kết hợp từng Q1–Q6; ghi lại mọi biến thể, các truy vấn chuyên biệt bổ sung nếu cần và backward/forward citation chasing. Với bài nền tảng, bỏ bộ lọc năm và ghi lý do (dataset, phương pháp, prior art trực tiếp).

### A4. Exact proposed queries

Các chuỗi dưới đây lấy từ workbook, chưa chạy thử toàn bộ giao diện. Cần kiểm tra wildcard, field tag, giới hạn Boolean và bộ lọc ngày trên từng nền tảng trước khi dùng chính thức.

#### Q0

```text
("surface electromyography" OR sEMG OR EMG OR myoelectric) AND ("hand gesture*" OR "hand movement*" OR "finger gesture*" OR "myoelectric control") AND (recognition OR classification OR decoding OR "pattern recognition")
```

#### Q1

```text
AND ("channel selection" OR "channel reduction" OR "sparse-channel" OR "electrode placement" OR "single-channel")
```

#### Q2

```text
AND ("low-cost" OR MyoWare OR Arduino OR "Raspberry Pi")
```

#### Q3

```text
AND ("cross-subject" OR "inter-subject" OR "cross-session" OR "inter-session" OR "domain adaptation")
```

#### Q4

```text
AND (lightweight OR embedded OR "real-time" OR TinyML OR "edge computing")
```

#### Q5

```text
AND ("feature extraction" OR "time-domain" OR "frequency-domain" OR "machine learning")
```

#### Q6

```text
AND (dataset OR benchmark OR NinaPro OR CapgMyo OR putEMG)
```

#### IEEE Xplore

```text
("All Metadata":"electromyography" OR "All Metadata":"sEMG" OR "All Metadata":"myoelectric") AND ("All Metadata":"hand gesture" OR "All Metadata":"hand movement" OR "All Metadata":"myoelectric control") AND ("All Metadata":"recognition" OR "All Metadata":"classification")
```

#### Scopus

```text
TITLE-ABS-KEY(("surface electromyography" OR semg OR emg OR myoelectric) AND ("hand gesture*" OR "hand movement*" OR "myoelectric control") AND (recognition OR classification OR decoding)) AND PUBYEAR > 2019 AND PUBYEAR < 2027
```

#### Web of Science

```text
TS=(("surface electromyography" OR sEMG OR EMG OR myoelectric) AND ("hand gesture*" OR "hand movement*" OR "myoelectric control") AND (recognition OR classification OR decoding)) AND PY=(2020-2026)
```

#### PubMed

```text
("Electromyography"[MeSH Terms] OR electromyography[tiab] OR sEMG[tiab] OR myoelectric[tiab]) AND ("hand gesture"[tiab] OR "hand gestures"[tiab] OR "hand movement"[tiab] OR "myoelectric control"[tiab]) AND (recognition[tiab] OR classification[tiab] OR decoding[tiab]) AND ("2020/01/01"[dp] : "2026/11/29"[dp])
```

#### Google Scholar

```text
"sEMG" "hand gesture recognition" "channel selection"; repeat with MyoWare, cross-session, TinyML; log cap and ordering
```

#### ScienceDirect

```text
("surface electromyography" OR "sEMG") AND ("hand gesture recognition" OR "myoelectric control"); run short variations
```

#### SpringerLink

```text
("surface electromyography" OR "sEMG") AND ("hand gesture recognition" OR "myoelectric control"); run short variations
```

### A5. Database access status

| Database | Trạng thái ghi nhận 29/11/2026 | Next action |
|---|---|---|
| [IEEE Xplore](https://ieeexplore.ieee.org/) | Indexed excerpts; một số trang chặn truy cập | Chạy command search, xuất RIS/BibTeX |
| [Scopus](https://www.scopus.com/) | Chưa chạy trực tiếp | Dùng truy cập trường nếu có |
| [Web of Science](https://www.webofscience.com/) | Chưa chạy trực tiếp | Topic search, export |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Đã truy xuất bản ghi, chưa chạy systematic query | Chạy MeSH/tiab, lưu search details |
| [Google Scholar](https://scholar.google.com/) | Chưa chạy trực tiếp | Ghi sort order, số trang/bản ghi đã screen, giới hạn truy xuất |
| [ScienceDirect](https://www.sciencedirect.com/) | Indexed excerpts; một số full text hạn chế | Chạy search trực tiếp và retrieval |
| [SpringerLink](https://link.springer.com/) | Đã truy xuất bài và một số phần full text | Chạy truy vấn trực tiếp, ghi filters |

Không tuyên bố đã tìm kiếm toàn bộ 7 database. Nếu không có quyền truy cập Scopus/WoS, ghi rõ hạn chế và giải trình nguồn thay thế; không bịa hit count.

### A6. Eligibility criteria

| ID | Inclusion |
|---|---|
| IC01 | sEMG chi trên/bàn tay |
| IC02 | Gesture/movement classification hoặc đóng góp acquisition trực tiếp |
| IC03 | Phương pháp, dữ liệu hoặc đánh giá đủ để trả lời LQ tương ứng |
| IC04 | DOI hoặc URL học thuật xác định được |
| IC05 | Ưu tiên peer-reviewed, ghi loại ấn phẩm |
| IC06 | Trong khoảng năm hoặc ngoại lệ nền tảng có lý do |
| IC07 | Liên quan ít nhất một LQ |

| ID | Exclusion |
|---|---|
| EC01 | Chỉ dùng modality không liên quan sEMG |
| EC02 | Vùng cơ không liên quan chi trên |
| EC03 | Không xác định được bản ghi |
| EC04 | Duplicate record (không loại nghiên cứu khác chỉ vì dùng chung dataset) |
| EC05 | Quảng cáo/blog/tutorial không phải bằng chứng khoa học |
| EC06 | Retracted publication |
| EC07 | Full text không liên quan LQ |
| EC08 | Full text không đủ phương pháp để đưa vào tổng hợp thực nghiệm; có thể giữ làm bối cảnh nếu phù hợp |

Thiếu full text = reports not retrieved/awaiting assessment, không tự gán EC08. Ghi lý do loại chính theo cấp full text, quy định trước cách xử lý bản conference/journal trùng nghiên cứu.

### A7. Screening and deduplication

1. Khóa protocol, ghi version và mọi thay đổi có lý do trước khi xem kết quả chính.
2. Chạy từng truy vấn, lưu export gốc bất biến, tên file, nguồn, timestamp, bộ lọc, số hit và số export.
3. Chuẩn hóa DOI (bỏ https://doi.org/, khoảng trắng, chữ hoa/thường); đối chiếu title chuẩn hóa, author/year; review thủ công các fuzzy match. Giữ report ID, study ID và các nguồn truy xuất; liên kết companion reports thay vì đếm đôi.
4. A và B screen title/abstract độc lập (Include / Exclude / Unclear); giữ cả hai quyết định gốc, giải quyết bất đồng qua thảo luận/GVHD. Có thể dùng Cohen's kappa trước consensus như chỉ số phụ, không thay thế kiểm tra chất lượng.
5. Retrieve full text, check eligibility, ghi page/section và exclusion reason; kiểm tra correction/retraction, peer-review status.
6. Pilot extraction trên một nhóm bài chung, thống nhất codebook, trích xuất độc lập hoặc người thứ hai kiểm tra từng trường quan trọng; giữ nguồn từng thông số.
7. QA theo miền rủi ro; tổng hợp theo task, dataset, physical channels, mode và split. Không lấy mean accuracy xuyên dataset như meta-analysis.

```mermaid
flowchart TD
 A[Identification and citation chasing] --> B[Deduplicate records]
 B --> C[Independent title and abstract screening]
 C --> D[Retrieve full text]
 D --> E[Independent eligibility and reason logging]
 E --> F[Quality assessment and extraction]
 F --> G[Evidence synthesis and gap mapping]
```

### A8. Quality assessment

| ID | Domain | Câu hỏi kiểm tra |
|---|---|---|
| QA01 | Objective | Mục tiêu và quần thể rõ? |
| QA02 | Hardware/mode | Sensor, physical channels, output mode và acquisition rate rõ? |
| QA03 | Placement | Landmark, orientation, quy trình đặt lại điện cực rõ? |
| QA04 | Dataset | Subjects, sessions, trials, gestures, exclusions rõ? |
| QA05 | Processing | Filtering, windows, overlap, features và QC có thể tái lập? |
| QA06 | Split/leakage | Nhóm train/test độc lập đúng estimand; scaler/PCA/channel selection/tuning fit trên train? |
| QA07 | Baselines/tuning | Cùng split, dữ liệu, metric và ngân sách tuning hợp lý? |
| QA08 | Metrics | Có metric phù hợp, sample size, variability/uncertainty? |
| QA09 | Generalization | Claim khớp protocol; calibration target được mô tả? |
| QA10 | Deployment | Hardware, window, timing scope, resource metrics có nếu claim real-time? |
| QA11 | Reproducibility | Code/data/config hoặc chi tiết phương pháp và giới hạn rõ? |
| QA12 | Ethics | Ethics/consent phù hợp với dữ liệu người mới thu? |

2 = rõ/đáp ứng; 1 = một phần; 0 = không đáp ứng; U = chưa rõ; NA = không áp dụng. Không cộng điểm để che một lỗi critical như leakage. Rubric tự đề xuất cho project, chưa phải công cụ risk-of-bias chuẩn hóa. Toàn bộ P01–P20 chưa có QA scores chính thức; U không có nghĩa chất lượng thấp.

### A9. Systematic review vs structured review

Systematic review cần câu hỏi và protocol rõ, tìm kiếm có chiến lược và khả năng tái lập, eligibility nhất quán, screening/audit trail, đánh giá chất lượng phù hợp và tổng hợp minh bạch. PRISMA 2020 là hướng dẫn báo cáo, PRISMA-S là phần mở rộng về search reporting; không phải chứng nhận chất lượng, cũng không bắt buộc meta-analysis. Đăng ký protocol nếu phù hợp (ví dụ OSF) là đề xuất bổ sung, không phải điều kiện duy nhất định nghĩa systematic review. Số lượng 20–30 bài chỉ là mục tiêu làm việc, không được loại bài hợp lệ để ép đúng con số.

- PRISMA 2020 explanation and elaboration: <https://doi.org/10.1136/bmj.n160>.
- PRISMA-S: <https://doi.org/10.1186/s13643-020-01542-z>.

Hiện trạng: structured review sơ bộ + proposed systematic search protocol. Chưa có đủ log để lập PRISMA flow diagram có số lượng.

## B. Paper Screening Table

### B1. Corpus summary

| Evidence level | Số bài |
| --- | --- |
| Abstract + metadata | 7 |
| Full-text sections + metadata | 11 |
| Indexed abstract/excerpt + metadata | 2 |
| Total | 20 |

Tất cả 20 bài là ứng viên cho screening tiếp theo. Không có bài được nghiệm thu inclusion cuối cùng; không biết tổng số raw records, duplicates hoặc reports excluded. Các con số trên chỉ mô tả corpus chọn lọc, không phải kết quả tìm kiếm toàn ngành.

### B2. Screening registry

| ID | Year | Evidence | Preliminary decision | A decision | B decision | Final decision | Exclusion reason | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | 2018 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P02 | 2024 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P03 | 2026 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P04 | 2026 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P05 | 2022 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P06 | 2026 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P07 | 2026 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P08 | 2026 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P09 | 2024 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P10 | 2024 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P11 | 2021 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P12 | 2014 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P13 | 2017 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P14 | 2019 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P15 | 2020 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P16 | 2025 | Indexed abstract/excerpt + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P17 | 2025 | Indexed abstract/excerpt + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P18 | 2017 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P19 | 2019 | Full-text sections + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |
| P20 | 2023 | Abstract + metadata | Candidate - eligible for further screening | Pending | Pending | Pending | — | Audit full text and publication status |

### B3. Search log kế thừa

| Date | Source / method | Query family (summary) | Hits | Status |
| --- | --- | --- | --- | --- |
| 29/11/2026 | Web discovery | low channel three electrodes MyoWare Arduino; sparse channel placement; cross session/subject; lightweight real time Pi; NinaPro CapgMyo; PRISMA | Not recorded | Candidate discovery only |
| 29/11/2026 | Targeted source lookup | Exact titles and DOI for P01–P20; PubMed/MDPI/Springer/IEEE indexed/ScienceDirect indexed/repository | Not recorded | No comprehensive database search |
| Pending | IEEE Xplore / Scopus / WoS / PubMed / Scholar / ScienceDirect / SpringerLink | Run approved strings and variations; export RIS/BibTeX/CSV | Pending | Record exact date/time, filters, raw hits, exports |

## C. Literature Review Matrix

Để dễ đọc trên GitHub/Obsidian/ChatGPT Project, ma trận 25 cột được chuyển thành 20 hồ sơ dọc. Mỗi hồ sơ giữ đầy đủ 22 trường theo yêu cầu ban đầu, ID, evidence level và source locator. Các chuỗi trích xuất dưới đây giữ nội dung workbook (English), không bổ sung thông số suy đoán. Cột limitations có thể chứa reviewer notes, không mặc nhiên là limitation do tác giả tự báo cáo. Future work chỉ ghi nội dung đã trích xuất của tác giả.

### C0. Index

| ID | Year | Title | Evidence |
| --- | --- | --- | --- |
| [P01](#p01) | 2018 | Investigation of Pattern Recognition System Based On Electromyography Signals for Optimal Electrodes’ Number and Positions | Abstract + metadata |
| [P02](#p02) | 2024 | Optimizing Sensor Placement and Machine Learning Techniques for Accurate Hand Gesture Classification | Full-text sections + metadata |
| [P03](#p03) | 2026 | How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition | Full-text sections + metadata |
| [P04](#p04) | 2026 | Utilizing Data Quality Indices for Strategic Sensor Channel Selection to Enhance Performance of Hand Gesture Recognition Systems | Full-text sections + metadata |
| [P05](#p05) | 2022 | Reducing the number of EMG electrodes during online hand gesture classification with changing wrist positions | Full-text sections + metadata |
| [P06](#p06) | 2026 | Enabling gesture recognition on a resource-constrained device: a TinyML approach with envelope EMG data and real-time testing | Abstract + metadata |
| [P07](#p07) | 2026 | Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation | Full-text sections + metadata |
| [P08](#p08) | 2026 | TinyML Benchmarking for Embedded sEMG Gesture Classification: Quantized Model Design and an Accessible Robotic Hand Prosthesis Demonstration | Full-text sections + metadata |
| [P09](#p09) | 2024 | Optimizing sEMG Gesture Recognition: Leveraging Channel Selection and Feature Compression for Improved Accuracy and Computational Efficiency | Full-text sections + metadata |
| [P10](#p10) | 2024 | Surface EMG-Based Intersession/Intersubject Gesture Recognition by Leveraging Lightweight All-ConvNet and Transfer Learning | Abstract + metadata |
| [P11](#p11) | 2021 | Reduce Surface Electromyography Channels for Gesture Recognition by Multitask Sparse Representation and Minimum Redundancy Maximum Relevance | Abstract + metadata |
| [P12](#p12) | 2014 | Electromyography data for non-invasive naturally-controlled robotic hand prostheses | Full-text sections + metadata |
| [P13](#p13) | 2017 | Surface EMG-Based Inter-Session Gesture Recognition Enhanced by Deep Domain Adaptation | Full-text sections + metadata |
| [P14](#p14) | 2019 | putEMG—A Surface Electromyography Hand Gesture Recognition Dataset | Full-text sections + metadata |
| [P15](#p15) | 2020 | Robust Real-Time Embedded EMG Recognition Framework Using Temporal Convolutional Networks on a Multicore IoT Processor | Abstract + metadata |
| [P16](#p16) | 2025 | STCNet: Spatio-Temporal Cross Network with subject-aware contrastive learning for hand gesture recognition in surface EMG | Indexed abstract/excerpt + metadata |
| [P17](#p17) | 2025 | Deep end-to-end transfer learning for robust inter-subject and inter-day hand gesture recognition using surface EMG | Indexed abstract/excerpt + metadata |
| [P18](#p18) | 2017 | Semi-Supervised Learning for Surface EMG-based Gesture Recognition | Abstract + metadata |
| [P19](#p19) | 2019 | Validation of a Low-Cost Electromyography (EMG) System via a Commercial and Accurate EMG Device: Pilot Study | Full-text sections + metadata |
| [P20](#p20) | 2023 | An Electrode Configuration Framework for sEMG-Based Gesture Recognition With Muscle-Matched Layouts | Abstract + metadata |

### P01

**Investigation of Pattern Recognition System Based On Electromyography Signals for Optimal Electrodes’ Number and Positions**

- Evidence level: Abstract + metadata
- Source / locator: https://jaaru.org/index.php/auisseng/article/view/142 | abstract
- DOI/URL: <https://jaaru.org/index.php/auisseng/article/view/142>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Investigation of Pattern Recognition System Based On Electromyography Signals for Optimal Electrodes’ Number and Positions |
| 2 | Authors | Y. Hassan Jaffar; A. Hussein Ali Al-Timemy |
| 3 | Year | 2018 |
| 4 | Journal / Conference | Association of Arab Universities Journal of Engineering Sciences |
| 5 | Publisher | Association of Arab Universities |
| 6 | DOI / verified URL | https://jaaru.org/index.php/auisseng/article/view/142 |
| 7 | Research objective | Reduce sensors and compare features/classifiers |
| 8 | Dataset | Not verified |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | 3 selected |
| 11 | Sensor type / mode | MyoWare; Arduino |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | 6 movements + rest |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | TDAR; TD-PSD |
| 16 | Classifiers | KNN; LDA |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy |
| 19 | Reported results | 97% reported with 3 channels |
| 20 | Limitations / reviewer notes | Split, sample size and mode need full-text audit |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Direct prior art; three MyoWare alone is not novel |

### P02

**Optimizing Sensor Placement and Machine Learning Techniques for Accurate Hand Gesture Classification**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/2079-9292/13/15/3072 | §§2–3
- DOI/URL: <https://doi.org/10.3390/electronics13153072>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Optimizing Sensor Placement and Machine Learning Techniques for Accurate Hand Gesture Classification |
| 2 | Authors | Lakshya Chaplot; Sara Houshmand; Karla Beltran Martinez; John Andersen; Hossein Rouhani |
| 3 | Year | 2024 |
| 4 | Journal / Conference | Electronics |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/electronics13153072 |
| 7 | Research objective | Compare electrode layouts and classifiers |
| 8 | Dataset | Own data |
| 9 | Subjects | 8 |
| 10 | Physical sEMG channels | 1–2 sensors; 5 layouts |
| 11 | Sensor type / mode | MyoWare 2.0 ENV; Arduino UNO |
| 12 | Sampling Hz | 780 ± 5 reported SD |
| 13 | Gesture classes | 5: coarse/fine pinch, hook, point, power grasp |
| 14 | Preprocessing | Hardware envelope; Gaussian smoothing; segmentation |
| 15 | Feature extraction | 22 TD/TF features per channel; PCA |
| 16 | Classifiers | MKL-SVM; NB; KNN; DT |
| 17 | Data split | 80/20; 10-fold grid search; pooled participants |
| 18 | Metrics | Accuracy |
| 19 | Reported results | 90% five gestures with best dual sensor SVM |
| 20 | Limitations / reviewer notes | Reviewer: check group isolation, tuning and PCA fit; no unseen-subject claim from pooled split |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Closest hardware/mode precedent; ENV feature caution |

### P03

**How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition**

- Evidence level: Full-text sections + metadata
- Source / locator: https://link.springer.com/article/10.1186/s12984-026-02039-x | abstract; methods; results
- DOI/URL: <https://doi.org/10.1186/s12984-026-02039-x>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition |
| 2 | Authors | Xiangyang Li; Huayue Liu; Aoying Shangguan; Huanghe Zhang |
| 3 | Year | 2026 |
| 4 | Journal / Conference | Journal of NeuroEngineering and Rehabilitation |
| 5 | Publisher | Springer Nature |
| 6 | DOI / verified URL | 10.1186/s12984-026-02039-x |
| 7 | Research objective | Minimum viable topology under signal fidelity constraints |
| 8 | Dataset | Own data |
| 9 | Subjects | 24 |
| 10 | Physical sEMG channels | 6 acquired; 63 subsets |
| 11 | Sensor type / mode | Custom high-fidelity system |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | DT-AES; 200 ms window, 50 ms increment |
| 15 | Feature extraction | 10 TD/FD/TF features per channel |
| 16 | Classifiers | Not verified |
| 17 | Data split | LOSO; exhaustive subsets; selection nesting requires audit |
| 18 | Metrics | Accuracy; regret; recall; robustness |
| 19 | Reported results | 3 ch 91.65%; 4 ch 94.44% under authors’ protocol |
| 20 | Limitations / reviewer notes | Custom hardware and task; not MyoWare validation; global subset selection audit needed |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Direct competitor for channel ablation + generalization |

### P04

**Utilizing Data Quality Indices for Strategic Sensor Channel Selection to Enhance Performance of Hand Gesture Recognition Systems**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/1424-8220/26/4/1213 | abstract; results
- DOI/URL: <https://doi.org/10.3390/s26041213>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Utilizing Data Quality Indices for Strategic Sensor Channel Selection to Enhance Performance of Hand Gesture Recognition Systems |
| 2 | Authors | Shen Zhang; Hao Zhou; Rayane Tchantchane; Gursel Alici |
| 3 | Year | 2026 |
| 4 | Journal / Conference | Sensors |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/s26041213 |
| 7 | Research objective | Select channels using signal quality indices |
| 8 | Dataset | UOW; NinaPro DB2 |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | 3 selected from 8-channel/pair UOW; DB2 separate |
| 11 | Sensor type / mode | sEMG and pFMG (UOW); sEMG DB2 |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | 5 data quality indices; ML/correlation channel selection |
| 16 | Classifiers | Not verified |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy |
| 19 | Reported results | UOW sEMG-only 76.36% ML, 78.72% correlation; DB2 ML 70.28%; fused UOW 88.2% (not sEMG-only) |
| 20 | Limitations / reviewer notes | Reviewer: distinguish fusion from sEMG; check fold-wise selection |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Quality-aware selection competitor |

### P05

**Reducing the number of EMG electrodes during online hand gesture classification with changing wrist positions**

- Evidence level: Full-text sections + metadata
- Source / locator: https://link.springer.com/article/10.1186/s12984-022-01056-w | abstract; article
- DOI/URL: <https://doi.org/10.1186/s12984-022-01056-w>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Reducing the number of EMG electrodes during online hand gesture classification with changing wrist positions |
| 2 | Authors | Luis Pelaez Murciego; Mauricio C. Henrich; Erika G. Spaich; Strahinja Dosen |
| 3 | Year | 2022 |
| 4 | Journal / Conference | Journal of NeuroEngineering and Rehabilitation |
| 5 | Publisher | Springer Nature |
| 6 | DOI / verified URL | 10.1186/s12984-022-01056-w |
| 7 | Research objective | Reduce electrodes with varying wrist posture and force |
| 8 | Dataset | Own HD data |
| 9 | Subjects | 13 |
| 10 | Physical sEMG channels | 256 recorded; 8 online |
| 11 | Sensor type / mode | Matrix electrodes HD-sEMG |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | 8; 3 wrist positions, 2 force levels |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | SFS vs circumferential selection |
| 16 | Classifiers | LDA |
| 17 | Data split | Not verified |
| 18 | Metrics | Offline accuracy; online task completion |
| 19 | Reported results | Online median completion 71.4% SFS vs 57.1% CIRC |
| 20 | Limitations / reviewer notes | Subject-specific electrode choices; HD array differs from 3 modules |
| 21 | Future work (authors) | Configurable matrix electrodes with integrated selection |
| 22 | Project relevance | Online evaluation and posture robustness |

### P06

**Enabling gesture recognition on a resource-constrained device: a TinyML approach with envelope EMG data and real-time testing**

- Evidence level: Abstract + metadata
- Source / locator: https://acnsci.org/journal/index.php/jec/article/view/1092 | abstract
- DOI/URL: <https://doi.org/10.55056/jec.1092>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Enabling gesture recognition on a resource-constrained device: a TinyML approach with envelope EMG data and real-time testing |
| 2 | Authors | M. A. Shah; M. A. Arbab; S. A. Khan; A. Ullah |
| 3 | Year | 2026 |
| 4 | Journal / Conference | Journal of Edge Computing |
| 5 | Publisher | Not verified |
| 6 | DOI / verified URL | 10.55056/jec.1092 |
| 7 | Research objective | Envelope EMG TinyML on Pico |
| 8 | Dataset | Own data, 2 sessions |
| 9 | Subjects | 10 |
| 10 | Physical sEMG channels | 4 |
| 11 | Sensor type / mode | Six-lead myoelectric module; ENV; Arduino UNO |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | 6 |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | 4 time-domain features |
| 16 | Classifiers | ANN; SVM; KNN; DT; RF |
| 17 | Data split | 60/20/20 window-level; 5-fold CV; LOSO |
| 18 | Metrics | Accuracy; memory; inference and device cycle |
| 19 | Reported results | LOSO 97.22 ± 1.33%; Pico inference 23 ms; device cycle 254 ms |
| 20 | Limitations / reviewer notes | Window-level overlap/group isolation needs audit; PC relays data; venue peer-review policy pending |
| 21 | Future work (authors) | Larger and diverse cohorts |
| 22 | Project relevance | Strong adjacent ENV/edge prior art; not Pi 4 |

### P07

**Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation**

- Evidence level: Full-text sections + metadata
- Source / locator: https://link.springer.com/article/10.1007/s11517-026-03704-y | abstract; introduction
- DOI/URL: <https://doi.org/10.1007/s11517-026-03704-y>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation |
| 2 | Authors | Yiğit Aydoğan; İsmail Cantürk |
| 3 | Year | 2026 |
| 4 | Journal / Conference | Medical & Biological Engineering & Computing |
| 5 | Publisher | Springer Nature |
| 6 | DOI / verified URL | 10.1007/s11517-026-03704-y |
| 7 | Research objective | Single-channel cross-subject uncertainty |
| 8 | Dataset | 113 recordings screened; 83 retained |
| 9 | Subjects | 83 |
| 10 | Physical sEMG channels | 1 FCR channel |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | 5 |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Low-dimensional time-domain features |
| 16 | Classifiers | MLP; MC dropout; deep ensembles; evidential DL |
| 17 | Data split | LOSO |
| 18 | Metrics | Selective prediction / classification |
| 19 | Reported results | No significant full-coverage difference among UQ approaches and baseline; EDL degrades under selective prediction |
| 20 | Limitations / reviewer notes | QC exclusions affect scope; single-channel not directly three-channel |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Honest generalization and abstention |

### P08

**TinyML Benchmarking for Embedded sEMG Gesture Classification: Quantized Model Design and an Accessible Robotic Hand Prosthesis Demonstration**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/2227-7080/14/12/780 | abstract; acquisition
- DOI/URL: <https://doi.org/10.3390/technologies14120780>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | TinyML Benchmarking for Embedded sEMG Gesture Classification: Quantized Model Design and an Accessible Robotic Hand Prosthesis Demonstration |
| 2 | Authors | Cesar Hernando Valencia Nino; Ronald Yessid Alvarez Suarez; Yennzy Camila Barrera Ardila; Juan Jose Lopez Mier; Cristhiam Jesid Gutierrez Lozano |
| 3 | Year | 2026 |
| 4 | Journal / Conference | Technologies |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/technologies14120780 |
| 7 | Research objective | Quantized classifiers and accessible prosthesis demonstration |
| 8 | Dataset | Own 30 sessions |
| 9 | Subjects | 1 |
| 10 | Physical sEMG channels | 8 |
| 11 | Sensor type / mode | Myo Armband; Pi BLE acquisition |
| 12 | Sampling Hz | ~200/channel |
| 13 | Gesture classes | 5: rest, open, fist, pinch, grasp |
| 14 | Preprocessing | Visual QC; session-labeled data |
| 15 | Feature extraction | Not verified |
| 16 | Classifiers | Quantized TinyML classifiers |
| 17 | Data split | Not verified |
| 18 | Metrics | Not verified |
| 19 | Reported results | Not verified |
| 20 | Limitations / reviewer notes | One participant; benchmark independent of prosthesis; no formal BOM; qualitative QC |
| 21 | Future work (authors) | Quantitative QC and exclusion counts |
| 22 | Project relevance | Separate device inference vs integrated demonstration |

### P09

**Optimizing sEMG Gesture Recognition: Leveraging Channel Selection and Feature Compression for Improved Accuracy and Computational Efficiency**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/2076-3417/14/8/3389 | abstract
- DOI/URL: <https://doi.org/10.3390/app14083389>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Optimizing sEMG Gesture Recognition: Leveraging Channel Selection and Feature Compression for Improved Accuracy and Computational Efficiency |
| 2 | Authors | Yinxi Niu; Wensheng Chen; Hui Zeng; Zhenhua Gan; Baoping Xiong |
| 3 | Year | 2024 |
| 4 | Journal / Conference | Applied Sciences |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/app14083389 |
| 7 | Research objective | Compress learned channel features |
| 8 | Dataset | NinaPro DB4/5; BioPatRec DB1/2/3 |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Partial block; learned feature-channel compression |
| 16 | Classifiers | PCS-EMGNet |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy; parameter size |
| 19 | Reported results | 88.34% average across 5 databases; authors report ~80% parameter reduction vs previous models |
| 20 | Limitations / reviewer notes | Feature-map compression is not necessarily fewer physical electrodes |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Lightweight model baseline inspiration |

### P10

**Surface EMG-Based Intersession/Intersubject Gesture Recognition by Leveraging Lightweight All-ConvNet and Transfer Learning**

- Evidence level: Abstract + metadata
- Source / locator: https://depot-e.uqtr.ca/id/eprint/11393/ | repository abstract; postprint available but not audited
- DOI/URL: <https://doi.org/10.1109/TIM.2024.3381288>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Surface EMG-Based Intersession/Intersubject Gesture Recognition by Leveraging Lightweight All-ConvNet and Transfer Learning |
| 2 | Authors | M. R. Islam; D. Massicotte; P. Massicotte; W. P. Zhu |
| 3 | Year | 2024 |
| 4 | Journal / Conference | IEEE Transactions on Instrumentation and Measurement |
| 5 | Publisher | IEEE |
| 6 | DOI / verified URL | 10.1109/TIM.2024.3381288 |
| 7 | Research objective | Lightweight adaptation across users and sessions |
| 8 | Dataset | 4 datasets |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | HD-sEMG images |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Learned convolutional representations |
| 16 | Classifiers | All-ConvNet + TL |
| 17 | Data split | Intra/inter-session and inter-subject; adaptation with target trials |
| 18 | Metrics | Not verified |
| 19 | Reported results | Authors report competitive intra-session and improved inter-session/subject results |
| 20 | Limitations / reviewer notes | Target-domain adaptation differs from zero-shot; HD input |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Cross-session lightweight comparator |

### P11

**Reduce Surface Electromyography Channels for Gesture Recognition by Multitask Sparse Representation and Minimum Redundancy Maximum Relevance**

- Evidence level: Abstract + metadata
- Source / locator: https://pubmed.ncbi.nlm.nih.gov/34136113/ | abstract; figures; Wiley citation
- DOI/URL: <https://doi.org/10.1155/2021/9929684>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Reduce Surface Electromyography Channels for Gesture Recognition by Multitask Sparse Representation and Minimum Redundancy Maximum Relevance |
| 2 | Authors | Yali Qu; Haoyan Shang; Jing Li; Shenghua Teng |
| 3 | Year | 2021 |
| 4 | Journal / Conference | Journal of Healthcare Engineering |
| 5 | Publisher | Hindawi |
| 6 | DOI / verified URL | 10.1155/2021/9929684 |
| 7 | Research objective | Identify informative channels using sparse representations |
| 8 | Dataset | Not verified |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | 3/4 selected configurations shown |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | MTSR + mRMR selection |
| 16 | Classifiers | SVM |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy |
| 19 | Reported results | Not verified |
| 20 | Limitations / reviewer notes | Need full-text split and publication-status audit |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Prior art on channel reduction |

### P12

**Electromyography data for non-invasive naturally-controlled robotic hand prostheses**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.nature.com/articles/sdata201453 | article; dataset metadata
- DOI/URL: <https://doi.org/10.1038/sdata.2014.53>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Electromyography data for non-invasive naturally-controlled robotic hand prostheses |
| 2 | Authors | Manfredo Atzori; Arjan Gijsberts; Claudio Castellini; Barbara Caputo; Anne-Gabrielle Mittaz Hager; Simone Elsig; Giorgio Giatsidis; Franco Bassetto; Henning Müller |
| 3 | Year | 2014 |
| 4 | Journal / Conference | Scientific Data |
| 5 | Publisher | Nature Publishing Group |
| 6 | DOI / verified URL | 10.1038/sdata.2014.53 |
| 7 | Research objective | Public benchmark for myoelectric prosthetics |
| 8 | Dataset | NinaPro DB1–3 |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | DB-specific: 10/12 columns |
| 11 | Sensor type / mode | DB-specific |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | DB-specific |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Not verified |
| 16 | Classifiers | Not verified |
| 17 | Data split | Not verified |
| 18 | Metrics | Not verified |
| 19 | Reported results | Not verified |
| 20 | Limitations / reviewer notes | Different DBs have different acquisition and classes; no pooling as one protocol |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Public benchmark and metadata conventions |

### P13

**Surface EMG-Based Inter-Session Gesture Recognition Enhanced by Deep Domain Adaptation**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/1424-8220/17/3/458 | abstract
- DOI/URL: <https://doi.org/10.3390/s17030458>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Surface EMG-Based Inter-Session Gesture Recognition Enhanced by Deep Domain Adaptation |
| 2 | Authors | Yu Du; Wenguang Jin; Wentao Wei; Yu Hu; Weidong Geng |
| 3 | Year | 2017 |
| 4 | Journal / Conference | Sensors |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/s17030458 |
| 7 | Research objective | HD dataset and deep domain adaptation |
| 8 | Dataset | CapgMyo; NinaPro; CSL-HDEMG |
| 9 | Subjects | 23 CapgMyo |
| 10 | Physical sEMG channels | 128 CapgMyo |
| 11 | Sensor type / mode | 8×16 HD electrode array |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Not verified |
| 16 | Classifiers | ConvNet + domain adaptation |
| 17 | Data split | Intra/inter-session; inter-subject |
| 18 | Metrics | Not verified |
| 19 | Reported results | Authors report improved inter-session results |
| 20 | Limitations / reviewer notes | HD spatial structure differs from sparse sensors |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Foundational session shift |

### P14

**putEMG—A Surface Electromyography Hand Gesture Recognition Dataset**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/1424-8220/19/16/3548 | abstract
- DOI/URL: <https://doi.org/10.3390/s19163548>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | putEMG—A Surface Electromyography Hand Gesture Recognition Dataset |
| 2 | Authors | Piotr Kaczmarek; Tomasz Mańkowski; Jakub Tomczyński |
| 3 | Year | 2019 |
| 4 | Journal / Conference | Sensors |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/s19163548 |
| 7 | Research objective | Dataset and benchmark validation |
| 8 | Dataset | putEMG; CC BY-NC 4.0 |
| 9 | Subjects | 44 |
| 10 | Physical sEMG channels | 24 |
| 11 | Sensor type / mode | Forearm sEMG + RGB/depth tracking |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | 8 including idle |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | RMS; Hudgins; Du feature sets |
| 16 | Classifiers | SVM; LDA |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy |
| 19 | Reported results | 90% for SVM/RMS and LDA/Hudgins or Du |
| 20 | Limitations / reviewer notes | 24 channels and noncommercial license; split audit needed |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Dataset for matched subset experiment |

### P15

**Robust Real-Time Embedded EMG Recognition Framework Using Temporal Convolutional Networks on a Multicore IoT Processor**

- Evidence level: Abstract + metadata
- Source / locator: https://pubmed.ncbi.nlm.nih.gov/31831433/ | abstract; https://dblp.org/rec/journals/tbcas/ZanghieriBBKCB20 | metadata
- DOI/URL: <https://doi.org/10.1109/TBCAS.2019.2959160>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Robust Real-Time Embedded EMG Recognition Framework Using Temporal Convolutional Networks on a Multicore IoT Processor |
| 2 | Authors | Marcello Zanghieri; Simone Benatti; Alessio Burrello; Victor Javier Kartsch; Francesco Conti; Luca Benini |
| 3 | Year | 2020 |
| 4 | Journal / Conference | IEEE Transactions on Biomedical Circuits and Systems |
| 5 | Publisher | IEEE |
| 6 | DOI / verified URL | 10.1109/TBCAS.2019.2959160 |
| 7 | Research objective | Embedded wearable TCN framework |
| 8 | Dataset | Not verified |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Not verified |
| 16 | Classifiers | TCN; SVM |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy; inference; energy |
| 19 | Reported results | 93.7% TCN vs 91.1% SVM; 12.84 ms per classification on GAP8; 0.9 mJ |
| 20 | Limitations / reviewer notes | Different device; not end-to-end latency on Pi |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Edge benchmark methodology |

### P16

**STCNet: Spatio-Temporal Cross Network with subject-aware contrastive learning for hand gesture recognition in surface EMG**

- Evidence level: Indexed abstract/excerpt + metadata
- Source / locator: https://pubmed.ncbi.nlm.nih.gov/39674068/ | indexed abstract; ScienceDirect blocked
- DOI/URL: <https://doi.org/10.1016/j.compbiomed.2024.109525>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | STCNet: Spatio-Temporal Cross Network with subject-aware contrastive learning for hand gesture recognition in surface EMG |
| 2 | Authors | Jaemo Yang; Doheun Cha; Dong-Gyu Lee; Sangtae Ahn |
| 3 | Year | 2025 |
| 4 | Journal / Conference | Computers in Biology and Medicine |
| 5 | Publisher | Elsevier |
| 6 | DOI / verified URL | 10.1016/j.compbiomed.2024.109525 |
| 7 | Research objective | Robust inter-subject representation |
| 8 | Dataset | Not verified |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Spatiotemporal network + subject-aware contrastive loss |
| 16 | Classifiers | STCNet |
| 17 | Data split | Not verified |
| 18 | Metrics | Not verified |
| 19 | Reported results | Not verified |
| 20 | Limitations / reviewer notes | Full text not retrieved; metrics not extracted |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Advanced subject generalization comparator |

### P17

**Deep end-to-end transfer learning for robust inter-subject and inter-day hand gesture recognition using surface EMG**

- Evidence level: Indexed abstract/excerpt + metadata
- Source / locator: https://www.sciencedirect.com/science/article/pii/S1746809424009509 | indexed excerpts; direct access blocked
- DOI/URL: <https://doi.org/10.1016/j.bspc.2024.106892>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Deep end-to-end transfer learning for robust inter-subject and inter-day hand gesture recognition using surface EMG |
| 2 | Authors | Jianfeng Li; Xinyu Jiang; Jiahao Fan; Yanjuan Geng; Fumin Jia; Chenyun Dai |
| 3 | Year | 2025 |
| 4 | Journal / Conference | Biomedical Signal Processing and Control |
| 5 | Publisher | Elsevier |
| 6 | DOI / verified URL | 10.1016/j.bspc.2024.106892 |
| 7 | Research objective | Compare transfer learning and handcrafted features across day/user |
| 8 | Dataset | Not verified |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Not verified |
| 16 | Classifiers | Deep transfer learning; statistical ML |
| 17 | Data split | Inter-day/inter-subject; exact adaptation split unverified |
| 18 | Metrics | Not verified |
| 19 | Reported results | Authors report superiority of end-to-end TL over handcrafted baseline |
| 20 | Limitations / reviewer notes | Full text blocked; target data access and exact scores pending |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Cross-day protocol competitor |

### P18

**Semi-Supervised Learning for Surface EMG-based Gesture Recognition**

- Evidence level: Abstract + metadata
- Source / locator: https://ijcai.org/proceedings/2017/225 | abstract; citation
- DOI/URL: <https://doi.org/10.24963/ijcai.2017/225>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Semi-Supervised Learning for Surface EMG-based Gesture Recognition |
| 2 | Authors | Yu Du; Yongkang Wong; Wenguang Jin; Wentao Wei; Yu Hu; Mohan Kankanhalli; Weidong Geng |
| 3 | Year | 2017 |
| 4 | Journal / Conference | IJCAI-17 |
| 5 | Publisher | IJCAI Organization |
| 6 | DOI / verified URL | 10.24963/ijcai.2017/225 |
| 7 | Research objective | Learn with scarce labels |
| 8 | Dataset | NinaPro; CapgMyo; CSL-HDEMG |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Temporal ordering and optional pose auxiliary task |
| 16 | Classifiers | Siamese semi-supervised network |
| 17 | Data split | Not verified |
| 18 | Metrics | Not verified |
| 19 | Reported results | Authors report improvements with scarce labels |
| 20 | Limitations / reviewer notes | Not direct sparse-hardware evaluation |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Foundation for calibration/data efficiency |

### P19

**Validation of a Low-Cost Electromyography (EMG) System via a Commercial and Accurate EMG Device: Pilot Study**

- Evidence level: Full-text sections + metadata
- Source / locator: https://www.mdpi.com/1424-8220/19/23/5214 | abstract/metadata
- DOI/URL: <https://doi.org/10.3390/s19235214>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | Validation of a Low-Cost Electromyography (EMG) System via a Commercial and Accurate EMG Device: Pilot Study |
| 2 | Authors | Sergio Fuentes del Toro; Yuyang Wei; Ester Olmeda; Lei Ren; Wei Guowu; Vicente Díaz |
| 3 | Year | 2019 |
| 4 | Journal / Conference | Sensors |
| 5 | Publisher | MDPI |
| 6 | DOI / verified URL | 10.3390/s19235214 |
| 7 | Research objective | Validate low-cost EMG against commercial reference |
| 8 | Dataset | Not verified |
| 9 | Subjects | Not verified |
| 10 | Physical sEMG channels | Not verified |
| 11 | Sensor type / mode | Not verified |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | Not verified |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | Not verified |
| 16 | Classifiers | Not verified |
| 17 | Data split | Not verified |
| 18 | Metrics | Not verified |
| 19 | Reported results | Not verified |
| 20 | Limitations / reviewer notes | Acquisition validation, not a gesture classification benchmark |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Hardware validation background; cannot infer electrical safety |

### P20

**An Electrode Configuration Framework for sEMG-Based Gesture Recognition With Muscle-Matched Layouts**

- Evidence level: Abstract + metadata
- Source / locator: https://www.researchgate.net/publication/373625155_An_Electrode_Configuration_Framework_for_sEMG-Based_Gesture_Recognition_with_Muscle-matched_Layouts | abstract; IEEE indexed metadata
- DOI/URL: <https://doi.org/10.1109/TIM.2023.3311054>
- Screening: Candidate; A/B/Final Pending. QA: unscored.

| No. | Extraction field | Extracted information |
| --- | --- | --- |
| 1 | Paper title | An Electrode Configuration Framework for sEMG-Based Gesture Recognition With Muscle-Matched Layouts |
| 2 | Authors | Yun Fang; Weichao Guo; Xinjun Sheng |
| 3 | Year | 2023 |
| 4 | Journal / Conference | IEEE Transactions on Instrumentation and Measurement |
| 5 | Publisher | IEEE |
| 6 | DOI / verified URL | 10.1109/TIM.2023.3311054 |
| 7 | Research objective | Optimize muscle-matched layout and calibration effort |
| 8 | Dataset | Not verified |
| 9 | Subjects | 11 |
| 10 | Physical sEMG channels | 6-channel configuration evaluated |
| 11 | Sensor type / mode | HD-derived electrode configuration; bipolar vs monopolar |
| 12 | Sampling Hz | Not verified |
| 13 | Gesture classes | 11 |
| 14 | Preprocessing | Not verified |
| 15 | Feature extraction | MEC vs uniform vs SFS |
| 16 | Classifiers | Not verified |
| 17 | Data split | Not verified |
| 18 | Metrics | Accuracy; optimization/training effort |
| 19 | Reported results | 6 ch MEC 92.61 ± 5.18% vs SFS 90.25 ± 3.49%; authors report ~85% saving training time/memory |
| 20 | Limitations / reviewer notes | No full text retrieved; six-channel result not a three-channel benchmark |
| 21 | Future work (authors) | Not verified |
| 22 | Project relevance | Anatomical layout and calibration prior art |

## D. Methodology Comparison

### D1. Algorithm comparison

Các nhận định compute là định tính, không phải kết quả đã chạy trên Pi 4. Chi phí thực tế phụ thuộc input, kích thước model, runtime và phần cứng.

| Algorithm | Compute (qualitative) | Input | Strength | Risk | Source IDs | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| LDA | Low | TD feature vector | Simple linear baseline | Covariance assumptions | P01,P05,P14 | Mandatory simple candidate |
| SVM | Low–medium | Scaled TD features | Small-sample baseline | RBF complexity grows with support vectors | P02,P14,P15 | Primary baseline |
| Random Forest | Medium | TD features | Nonlinear interactions | Model size; inference depends on trees | P06 | Primary baseline |
| KNN | Medium–high at inference | Scaled TD features | Simple reference | Memory and latency grow with training samples | P01,P02,P06 | Optional |
| MLP / small 1D CNN | Variable | TD features / mode-specific windows | Learned nonlinear representation | Data needs; validate grouped split | P06,P07,P10 | One lightweight contender |
| TCN | Variable | Temporal windows | Causal temporal modeling | Complexity and receptive field; actual benchmark | P15 | Optional only after baseline |

CNN-LSTM/Transformer chưa ưu tiên vì tăng độ phức tạp trong điều kiện chưa có dataset. Chọn LDA, SVM, RF, thêm một MLP hoặc 1D-CNN nhẹ nếu nguồn lực cho phép. TCN chỉ sau baseline. [P01,P02,P05,P06,P07,P10,P14,P15]

### D2. Feature suitability by signal mode (reviewer guidance)

| Feature | RAW | RECT/ENV |
|---|---|---|
| MAV, RMS, mean, SD, VAR | Có thể dùng | Có thể dùng, phản ánh biên độ/biến thiên tín hiệu đã biến đổi |
| WL | Có thể dùng | Cần đánh giá ý nghĩa theo smoothing |
| ZC | Cần threshold và xử lý offset | Thường không thích hợp với ENV không âm |
| SSC | Có thể dùng với threshold | Cần kiểm chứng trên dạng tín hiệu thực |
| MNF/MDF | Chỉ khi Fs, bandwidth, anti-aliasing phù hợp | Không tương đương phổ RAW |
| FFT/PSD | Có điều kiện | Phổ RECT/ENV khác phổ điện cơ ban đầu |
| Wavelet/TF | Có điều kiện | Thiết kế theo mode, không diễn giải như RAW |

RAW/RECT/ENV là quyết định D02 Pending. P02 là tiền lệ ENV, không xác nhận spectral features của ENV mang cùng ý nghĩa sinh lý như RAW. Không thiết kế filter hoặc gán sampling frequency trước bench validation.

### D3. Public datasets

| Dataset | Dữ liệu trong corpus | Giá trị và giới hạn |
|---|---|---|
| NinaPro [P12] | DB1–3; cấu hình khác theo DB | Chọn cụ thể DB, kiểm tra Fs, channel map, gesture, license và split. Website: https://ninapro.hevs.ch/ |
| putEMG [P14] | 44 người, 24 kênh, 8 lớp gồm idle; CC BY-NC 4.0 theo extraction | Channel ablation và baseline; kiểm tra license mục đích sử dụng |
| CapgMyo [P13] | 23 người, 128 kênh | HD spatial structure, domain adaptation; không tương đương MyoWare |
| BioPatRec [P09] | DB1/2/3 dùng trong nghiên cứu | Kiểm tra từng DB và quyền sử dụng; không giả định một protocol chung |

Đề xuất một public dataset + self-collected dataset. Public data đánh giá thuật toán và subject-level generalization trong chính dataset đó; self-collected data đánh giá feasibility phần cứng thật. Không dùng public benchmark để khẳng định population generalization của MyoWare.

## E. Research Gap Matrix

### E1. Evidence-to-experiment mapping

Gap G1–G5 (tương ứng G01–G05 trong Chat 02) là giả thuyết khoảng trống, không phải kết luận chưa ai nghiên cứu. Evidence strength đánh giá bằng chứng về vấn đề, không phải độ chắc chắn của novelty.

| Gap | Sources | Existing research / known limitation | Proposed experiment | Expected evidence | Evidence strength | Duplication risk | Feasibility | Cost / difficulty | Scientific value | Project IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G1 | P01,P02,P03,P04,P11,P20 | Three-channel reduction and layout already studied; transfer to actual low-cost platform uncertain | Same 3 physical sensors, all 7 nonempty subsets; training-only choice; grouped trials | Paired macro-F1 and uncertainty by trial/session; channel count vs cost | Strong prior art; gap conditional | High | High after safety gate | Low–medium | Moderate | D07/RQ1 |
| G2 | P02,P03,P05,P07,P10,P17 | Session drift and placement variability; not solved for project-specific hardware | Repeated sessions with electrode reapplication; frozen model vs fixed calibration budget | Session-level F1 difference, calibration time; per-participant results | Strong phenomenon; project gap provisional | High | Medium; consumables/ethics | Medium–high | High if adequately replicated | D04,D06/RQ3 |
| G3 | P06,P08,P09,P10,P15 | Inference time not equivalent to end-to-end response; adjacent embedded work exists | Same splits; SVM/RF/LDA vs small CNN or MLP; Pi 4 full pipeline benchmark | F1, p50/p95 latency, CPU, RAM, drops; Pareto frontier | Moderate; Pi-specific gap unverified | High | High after bench | Low–medium | Moderate–high | D05,D09/RQ2 |
| G4 | P02,P06,P19 | ENV vs RAW signal representation and bandwidth differ | Bench validation first; optional paired modes only if hardware supports and safety approved | Measured Fs, QC, feature validity; mode-specific results | Moderate; comparative gap not established | Medium–high | Conditional | Medium | Moderate | D02 |
| G5 | P03,P07,P10,P16,P17 | Population-level transfer difficult with limited sample | Public dataset LOSO with matched subsets; small own dataset only feasibility | Subject-level distribution; no direct cross-device equivalence | Strong phenomenon; gap provisional | High | High public / low own population | Medium | Moderate | D06 |

### E2. Recommended prioritization

- G2 / RQ3: đóng góp chính có điều kiện nếu có nhiều phiên đo với tháo/đặt lại điện cực, đủ đối tượng/lặp và phê duyệt ethics/safety. So sánh frozen model với calibration budget cố định nếu thiết kế cho phép. Không tuyên bố tách riêng ảnh hưởng electrode shift nếu session còn nhiều confounders.
- G1 / RQ1: ablation là biến thực nghiệm hỗ trợ, rủi ro trùng lặp cao do P01–P05, P11, P20. Không chọn subset tốt nhất từ test.
- G3 / RQ2: benchmark trên Pi 4 thật, không chỉ suy ra từ GAP8/Pico; báo cáo performance/latency/resource trade-off. Pi-specific gap chưa xác minh.
- G4: chỉ triển khai nếu hardware hỗ trợ và bench/safety xác nhận; không tự đổi wiring khi gắn người.
- G5: dùng public dataset nếu phù hợp; pilot ít người không đủ để suy rộng dân số.

### E3. Proposed experiment design (not approved)

| RQ / hypothesis từ RESEARCH_DECISIONS | Biến/đối chứng | Evidence target |
|---|---|---|
| RQ1 / H1: thêm kênh có thể cải thiện nhưng không mặc định đơn điệu | Cùng recordings, 7 non-empty subsets | Macro-F1 theo subset, paired differences, uncertainty và số kênh |
| RQ2 / H2: model đơn giản có thể đạt trade-off tốt | LDA/SVM/RF vs một lightweight DL trên cùng split | F1, balanced accuracy, CPU/RAM, model size, p50/p95 latency, drops |
| RQ3 / H3: phiên chưa thấy có thể giảm performance | Within-session/cross-session trên người có nhiều phiên; nếu đủ dữ liệu, calibrated vs frozen | F1 degradation theo người/phiên, calibration data/time |

Bảy tập con: {CH1}, {CH2}, {CH3}, {CH1,CH2}, {CH1,CH3}, {CH2,CH3}, {CH1,CH2,CH3}. Thu ba kênh trong cùng trial/frame (ADC UNO đọc tuần tự, không mặc định đồng thời tuyệt đối). Giữ chung labels, windows, trial IDs và split manifest. Chọn subset trong training/validation; outer test dùng đánh giá cuối. Nếu báo cáo cả bảy cấu hình trên cùng test, không tái sử dụng để chọn winner rồi gọi kết quả đó là unbiased. Có thể báo cáo Pareto frontier; không gán trọng số tùy tiện.

Primary metric đề xuất Macro-F1; secondary balanced accuracy, per-class recall/precision, confusion matrix, latency, CPU/RAM, dropped samples. Đơn vị thống kê cần phản ánh chủ thể/phiên/trial, không xem hàng nghìn overlapping windows là hàng nghìn mẫu độc lập. Chốt sample size/uncertainty và tiêu chí nghiệm thu trước main study.

## F. Top 10 Most Relevant Papers

Thứ tự kế thừa từ workbook, dựa trên mức liên quan phần cứng, protocol và mục tiêu, không phải ranking chất lượng hoặc accuracy.

| Rank | ID | Title | Project relevance |
| --- | --- | --- | --- |
| 1 | [P01](#p01) | Investigation of Pattern Recognition System Based On Electromyography Signals for Optimal Electrodes’ Number and Positions | Direct prior art; three MyoWare alone is not novel |
| 2 | [P02](#p02) | Optimizing Sensor Placement and Machine Learning Techniques for Accurate Hand Gesture Classification | Closest hardware/mode precedent; ENV feature caution |
| 3 | [P03](#p03) | How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition | Direct competitor for channel ablation + generalization |
| 4 | [P05](#p05) | Reducing the number of EMG electrodes during online hand gesture classification with changing wrist positions | Online evaluation and posture robustness |
| 5 | [P04](#p04) | Utilizing Data Quality Indices for Strategic Sensor Channel Selection to Enhance Performance of Hand Gesture Recognition Systems | Quality-aware selection competitor |
| 6 | [P06](#p06) | Enabling gesture recognition on a resource-constrained device: a TinyML approach with envelope EMG data and real-time testing | Strong adjacent ENV/edge prior art; not Pi 4 |
| 7 | [P07](#p07) | Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation | Honest generalization and abstention |
| 8 | [P20](#p20) | An Electrode Configuration Framework for sEMG-Based Gesture Recognition With Muscle-Matched Layouts | Anatomical layout and calibration prior art |
| 9 | [P15](#p15) | Robust Real-Time Embedded EMG Recognition Framework Using Temporal Convolutional Networks on a Multicore IoT Processor | Edge benchmark methodology |
| 10 | [P10](#p10) | Surface EMG-Based Intersession/Intersubject Gesture Recognition by Leveraging Lightweight All-ConvNet and Transfer Learning | Cross-session lightweight comparator |

### F1. Reading and audit priorities

| ID | Nội dung kiểm tra trước khi trích dẫn trong luận văn |
|---|---|
| P01 | Full text, số người, acquisition mode, Fs, số trial, split; prior art 3 MyoWare/Arduino |
| P02 | ENV, layout, Fs, pooled split, PCA/scaling fit và tuning; closest hardware precedent |
| P03 | Hierarchical validation, LOSO, 63 subsets, nesting của channel selection; prior art trực tiếp RQ1 |
| P05 | Online task completion, wrist position và subject-specific selection; tách offline và online |
| P04 | UOW fusion vs sEMG-only, NinaPro DB2, chọn kênh trong fold |
| P06 | Abstract-only; window grouping/LOSO, peer-review status, Pico/PC timing boundaries |
| P07 | QC exclusions, LOSO, selective prediction, coverage; không đồng nhất abstention với accuracy |
| P20 | Full text, MEC vs SFS, calibration effort, split; 6 kênh không tương đương 3 |
| P15 | Full text, input dataset/model/window, inference vs response, device power/energy |
| P10 | Repository postprint, target adaptation trials, split và per-dataset metrics |

## G. Critical Analysis

### G1. Trends and strength of evidence

Corpus chọn lọc gợi ý các hướng: (i) benchmark và handcrafted features (P12–P14), (ii) channel selection và electrode layout (P01–P05,P11,P20), (iii) lightweight networks (P06,P08–P10,P15), (iv) domain adaptation/uncertainty (P07,P10,P13,P16–P18), (v) validation acquisition (P19). Không tính tỷ lệ phổ biến toàn ngành từ 20 ứng viên. Các xu hướng chồng lấn theo thời gian; domain adaptation và DL có trước 2020.

### G2. Sensor and channel count

| Physical channels | Nhận xét định tính |
|---|---|
| 1 | Rẻ, ít thông tin không gian; P07 minh họa đánh giá một kênh, không bảo đảm đạt mọi gesture |
| 2 | Có thể khai thác hai vùng cơ; P02 có tiền lệ trực tiếp |
| 3–4 | Trade-off tiềm năng; P01, P03, P04, P06; cần đánh giá placement và task |
| 8–12 | Thông tin nhiều vùng hơn, phức tạp hơn |
| 24–256 | HD/multi-channel benchmark và selection; P05,P13,P14 không tương đương phần cứng sparse |

Physical channel ≠ selected channel ≠ neural feature channel. P09 nén learned feature maps không tự chứng minh giảm điện cực vật lý. P04 kết quả multimodal không được xem là sEMG-only. P03 thu 6 kênh và chọn subset, không phải hệ thống 3 MyoWare. P02 dùng ENV chứ không phải RAW. Do khác hardware, gesture, sampling và split, accuracy của các bài không phải head-to-head results.

### G3. Evaluation and generalization

| Protocol | Group isolation | Estimand / giới hạn |
|---|---|---|
| Random window split | Có thể cùng trial ở cả hai tập | Nguy cơ leakage nếu overlap/temporal correlation; không dùng làm bằng chứng generalization |
| Subject-dependent cross-trial | Trial | Trial mới của người đã thấy, có thể cùng phiên |
| Cross-session | Session (theo subject) | Phiên mới của người đã thấy; tháo/đặt lại và thời gian có thể gây drift |
| Cross-subject / LOSO | Subject | Người chưa thấy, không dùng label của target nếu gọi zero-shot |
| Cross-subject + calibration | Subject + target calibration/evaluation tách biệt | Thích nghi có dữ liệu target; báo cáo số trial/thời gian, không đánh đồng zero-shot |

P03 và P07 có LOSO theo extraction. P10/P17 nghiên cứu transfer/adaptation. P05 cho thấy cần xem online task outcome chứ không chỉ offline accuracy. P02 pooled split và P06 window-level split cần audit, chưa đủ để kết luận mắc leakage. Với chỉ hai đối tượng, LOSO có hai held-out cases nếu thực sự có hai người tham gia: không đủ căn cứ mạnh để suy rộng quần thể.

### G4. Risk of bias and common experimental errors

| Risk | Control proposed |
|---|---|
| Overlap windows xuyên train/test | Split trial/session/subject trước windowing, kiểm tra manifest |
| Fit scaler/PCA/feature selection toàn dataset | Training-fold pipeline |
| Select channels/hyperparameters theo test | Inner validation/nested CV khi phù hợp |
| Dùng target test trong calibration | Tách target calibration và evaluation; ghi budget |
| Các model khác split/window/data | Fixed manifest và điều kiện so sánh; báo cáo ngoại lệ |
| Accuracy che class imbalance | Macro-F1, balanced accuracy, class metrics |
| Pseudoreplication | Đơn vị subject/session/trial và uncertainty tương ứng |
| Offline ≠ online | Protocol online riêng, task completion, error/smoothing |
| Chọn best run | Predefine seeds, run log và deviations |
| Unclear labels/onset | Log cue và onset riêng; không đồng nhất cue với onset cơ |
| Mất mẫu hoặc timing jitter | Seq, timestamps, measured Fs, QC flags |
| Mode mismatch | Mode-specific feature interpretation, không coi ENV như RAW |

### G5. Edge feasibility and real-time

| Paper | Reported within-study result | Boundary |
|---|---|---|
| P15 | 12.84 ms/classification trên GAP8; 0.9 mJ; TCN 93.7% vs SVM 91.1% | Abstract/metadata; không phải Pi 4 end-to-end |
| P06 | Pico inference 23 ms; device cycle 254 ms; LOSO 97.22 ± 1.33% | Abstract; cần audit split và timing scope |
| P08 | Quantized benchmarking và prototype; Pi BLE acquisition | Không có metric đã xác minh trong matrix; một người tham gia |

Không so sánh trực tiếp các con số này hoặc suy ra tốc độ Pi 4. Raspberry Pi 4 có thể là nền tảng ứng viên, chưa benchmark thật. Đo riêng acquisition window, ADC/serial transfer, feature/preprocessing, inference, smoothing và output. End-to-end là thời gian từ onset/reference đã định nghĩa đến output; tránh cộng trùng khoảng thời gian xử lý chồng lấp. Báo cáo p50/p95, số mẫu timing, model size, runtime/library version, CPU/RAM, dropped samples, window/hop, queue/backlog và điều kiện máy. Chốt target latency trước main test; không tự đặt mức đạt khi chưa được duyệt.

### G6. Limitations of this evidence synthesis

Không thể ước lượng pooled accuracy hoặc hiệu quả causal từ corpus này; chưa có systematic search, dual QA, per-field full-text citations, correction/retraction audit hay đánh giá publication bias. Chưa đủ bằng chứng để xác nhận mức phổ biến sensor, superiority của ML/DL, minimum channel tối ưu, hoặc novelty của tổ hợp G1/G2/G3. Các prior art trực tiếp làm giảm tính hợp lý của claim "first"; không chứng minh mọi câu hỏi đã giải quyết. Phân biệt "chưa tìm thấy" với "không tồn tại".

## H. Proposed Related Work Outline

| Section | Focus | Candidate references |
|---|---|---|
| II.A. sEMG-Based Hand Gesture Recognition | Signal and benchmarks | P12,P13,P14 |
| II.B. Low-Cost sEMG Acquisition Systems | MyoWare/Arduino and acquisition validation | P01,P02,P19 |
| II.C. Sparse-Channel and Electrode Placement Optimization | Physical channel selection and muscle-matched layouts | P03,P04,P05,P11,P20 |
| II.D. Feature-Based and Lightweight Learning | Features, compression, CNN/TCN | P09,P10,P15,P18 |
| II.E. Cross-Subject and Cross-Session Generalization | Domain shift, adaptation and uncertainty | P07,P10,P13,P16,P17 |
| II.F. Real-Time and Edge Deployment | TinyML, latency and resources | P06,P08,P15 |
| II.G. Research Positioning | Controlled evaluation, gap hypothesis | After screening and QA |

### H1. English positioning draft (not manuscript-ready)

Previous studies have demonstrated the feasibility of low-cost sEMG-based hand gesture recognition using a limited number of acquisition channels [P01, P02]. Reducing the number of physical sensors introduces trade-offs involving spatial information, electrode placement, signal quality, and robustness across acquisition sessions [P03–P05, P20]. Channel selection, lightweight classification, and domain adaptation have been investigated, but the interpretation of reported performance depends on acquisition hardware, datasets, and evaluation protocols [P06, P07, P10, P13, P15, P17].

This study proposes a controlled evaluation of a low-cost three-channel sEMG system using MyoWare 2.0 sensors, an Arduino UNO, and a Raspberry Pi 4. The proposed investigation focuses on channel-subset performance, session-level robustness, and the trade-off between recognition performance and computational requirements under a reproducible evaluation protocol. The novelty and final scope of this investigation remain subject to further literature assessment and experimental validation.

Không dùng câu “no previous work”, “first system”, “state-of-the-art” nếu chưa có bằng chứng tương ứng. Thay ID bằng citation style của venue sau khi xác minh nguồn và hoàn tất manuscript.

## I. Reference List

Danh mục giữ title, authors, issue year theo workbook. Các DOI/URL đã ghi nhận trong review trước; chưa xác minh mới trong lần hợp nhất. DOI có năm khác năm issue không mặc định là lỗi; kiểm tra metadata khi xuất bibliography.

- **[P01]** Y. Hassan Jaffar; A. Hussein Ali Al-Timemy (2018). Investigation of Pattern Recognition System Based On Electromyography Signals for Optimal Electrodes’ Number and Positions. *Association of Arab Universities Journal of Engineering Sciences*. <https://jaaru.org/index.php/auisseng/article/view/142>.

- **[P02]** Lakshya Chaplot; Sara Houshmand; Karla Beltran Martinez; John Andersen; Hossein Rouhani (2024). Optimizing Sensor Placement and Machine Learning Techniques for Accurate Hand Gesture Classification. *Electronics*. <https://doi.org/10.3390/electronics13153072>.

- **[P03]** Xiangyang Li; Huayue Liu; Aoying Shangguan; Huanghe Zhang (2026). How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition. *Journal of NeuroEngineering and Rehabilitation*. <https://doi.org/10.1186/s12984-026-02039-x>.

- **[P04]** Shen Zhang; Hao Zhou; Rayane Tchantchane; Gursel Alici (2026). Utilizing Data Quality Indices for Strategic Sensor Channel Selection to Enhance Performance of Hand Gesture Recognition Systems. *Sensors*. <https://doi.org/10.3390/s26041213>.

- **[P05]** Luis Pelaez Murciego; Mauricio C. Henrich; Erika G. Spaich; Strahinja Dosen (2022). Reducing the number of EMG electrodes during online hand gesture classification with changing wrist positions. *Journal of NeuroEngineering and Rehabilitation*. <https://doi.org/10.1186/s12984-022-01056-w>.

- **[P06]** M. A. Shah; M. A. Arbab; S. A. Khan; A. Ullah (2026). Enabling gesture recognition on a resource-constrained device: a TinyML approach with envelope EMG data and real-time testing. *Journal of Edge Computing*. <https://doi.org/10.55056/jec.1092>.

- **[P07]** Yiğit Aydoğan; İsmail Cantürk (2026). Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation. *Medical & Biological Engineering & Computing*. <https://doi.org/10.1007/s11517-026-03704-y>.

- **[P08]** Cesar Hernando Valencia Nino; Ronald Yessid Alvarez Suarez; Yennzy Camila Barrera Ardila; Juan Jose Lopez Mier; Cristhiam Jesid Gutierrez Lozano (2026). TinyML Benchmarking for Embedded sEMG Gesture Classification: Quantized Model Design and an Accessible Robotic Hand Prosthesis Demonstration. *Technologies*. <https://doi.org/10.3390/technologies14120780>.

- **[P09]** Yinxi Niu; Wensheng Chen; Hui Zeng; Zhenhua Gan; Baoping Xiong (2024). Optimizing sEMG Gesture Recognition: Leveraging Channel Selection and Feature Compression for Improved Accuracy and Computational Efficiency. *Applied Sciences*. <https://doi.org/10.3390/app14083389>.

- **[P10]** M. R. Islam; D. Massicotte; P. Massicotte; W. P. Zhu (2024). Surface EMG-Based Intersession/Intersubject Gesture Recognition by Leveraging Lightweight All-ConvNet and Transfer Learning. *IEEE Transactions on Instrumentation and Measurement*. <https://doi.org/10.1109/TIM.2024.3381288>.

- **[P11]** Yali Qu; Haoyan Shang; Jing Li; Shenghua Teng (2021). Reduce Surface Electromyography Channels for Gesture Recognition by Multitask Sparse Representation and Minimum Redundancy Maximum Relevance. *Journal of Healthcare Engineering*. <https://doi.org/10.1155/2021/9929684>.

- **[P12]** Manfredo Atzori; Arjan Gijsberts; Claudio Castellini; Barbara Caputo; Anne-Gabrielle Mittaz Hager; Simone Elsig; Giorgio Giatsidis; Franco Bassetto; Henning Müller (2014). Electromyography data for non-invasive naturally-controlled robotic hand prostheses. *Scientific Data*. <https://doi.org/10.1038/sdata.2014.53>.

- **[P13]** Yu Du; Wenguang Jin; Wentao Wei; Yu Hu; Weidong Geng (2017). Surface EMG-Based Inter-Session Gesture Recognition Enhanced by Deep Domain Adaptation. *Sensors*. <https://doi.org/10.3390/s17030458>.

- **[P14]** Piotr Kaczmarek; Tomasz Mańkowski; Jakub Tomczyński (2019). putEMG—A Surface Electromyography Hand Gesture Recognition Dataset. *Sensors*. <https://doi.org/10.3390/s19163548>.

- **[P15]** Marcello Zanghieri; Simone Benatti; Alessio Burrello; Victor Javier Kartsch; Francesco Conti; Luca Benini (2020). Robust Real-Time Embedded EMG Recognition Framework Using Temporal Convolutional Networks on a Multicore IoT Processor. *IEEE Transactions on Biomedical Circuits and Systems*. <https://doi.org/10.1109/TBCAS.2019.2959160>.

- **[P16]** Jaemo Yang; Doheun Cha; Dong-Gyu Lee; Sangtae Ahn (2025). STCNet: Spatio-Temporal Cross Network with subject-aware contrastive learning for hand gesture recognition in surface EMG. *Computers in Biology and Medicine*. <https://doi.org/10.1016/j.compbiomed.2024.109525>.

- **[P17]** Jianfeng Li; Xinyu Jiang; Jiahao Fan; Yanjuan Geng; Fumin Jia; Chenyun Dai (2025). Deep end-to-end transfer learning for robust inter-subject and inter-day hand gesture recognition using surface EMG. *Biomedical Signal Processing and Control*. <https://doi.org/10.1016/j.bspc.2024.106892>.

- **[P18]** Yu Du; Yongkang Wong; Wenguang Jin; Wentao Wei; Yu Hu; Mohan Kankanhalli; Weidong Geng (2017). Semi-Supervised Learning for Surface EMG-based Gesture Recognition. *IJCAI-17*. <https://doi.org/10.24963/ijcai.2017/225>.

- **[P19]** Sergio Fuentes del Toro; Yuyang Wei; Ester Olmeda; Lei Ren; Wei Guowu; Vicente Díaz (2019). Validation of a Low-Cost Electromyography (EMG) System via a Commercial and Accurate EMG Device: Pilot Study. *Sensors*. <https://doi.org/10.3390/s19235214>.

- **[P20]** Yun Fang; Weichao Guo; Xinjun Sheng (2023). An Electrode Configuration Framework for sEMG-Based Gesture Recognition With Muscle-Matched Layouts. *IEEE Transactions on Instrumentation and Measurement*. <https://doi.org/10.1109/TIM.2023.3311054>.

### I1. Methodological references (outside 20-paper corpus)

- [M01] Page et al. (2021). PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ. <https://doi.org/10.1136/bmj.n160>.
- [M02] Rethlefsen et al. (2021). PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. Systematic Reviews. <https://doi.org/10.1186/s13643-020-01542-z>.

## J. Missing Evidence

| Task | Evidence missing | Priority | Acceptance criterion | Status |
|---|---|---|---|---|
| L01 | Direct searches on 7 databases or justified alternatives | Critical | Exact queries, date, filters, results and access limitations | Pending |
| L02 | Exports and dedup log | Critical | Original RIS/BibTeX/CSV, stable IDs, raw counts and duplicate mappings | Pending |
| L03 | Full text and field-level locators | Critical | Retrieve P01,P06,P10,P11,P15,P16,P17,P18,P20; audit all accessible articles | Pending |
| L04 | Corrections/retractions and peer-review status | High | Check each candidate and document date/source | Pending |
| L05 | Independent screening and QA | Critical | A/B decisions, conflicts, eligibility, per-domain rationale | Pending |
| L06 | Leakage and evaluation audit | Critical | Exact train/test group, nesting, overlap and calibration checks, uncertainty | Pending |
| L07 | Actual Pi 4 deployment prior art | High | Verified device, timing boundary, model and acquisition protocol | Pending |
| L08 | RAW/RECT/ENV comparisons | High | Mode-specific evidence plus manufacturer/bench verification | Pending |
| L09 | Subjects/sessions/consumables | Critical | Approved feasible design, electrode budget, sampling and ethics | Pending |
| L10 | GVHD approves scope/claims | Critical | Written decision, novelty evidence and protocol gate | Pending |

### J1. Additional targeted searches proposed (not executed)

```text
("MyoWare" OR "MyoWare 2.0") AND ("hand gesture" OR "myoelectric control") AND (session OR calibration OR displacement)
("sEMG" OR "myoelectric") AND ("Raspberry Pi 4" OR "Raspberry Pi") AND (latency OR "real-time")
("surface electromyography" OR "sEMG") AND ("electrode shift" OR "electrode reapplication" OR "cross-day") AND ("channel selection" OR "sparse" OR "few channels")
("MyoWare" OR "low-cost EMG") AND (envelope OR rectified OR raw) AND (classification OR validation)
```

Đây là truy vấn bổ sung do bản hợp nhất đề xuất, chưa kiểm thử syntax từng database. Cập nhật search end date khi thực sự chạy lại; không sửa log ngày 29/11/2026 như thể đã thực hiện thêm lượt tìm kiếm.

## K. Project Handoff

### K1. Proposed decision updates (do not overwrite project originals)

| ID | Đề xuất | Status | Evidence / dependency |
|---|---|---|---|
| D01 | Ưu tiên robustness có điều kiện; channel ablation và edge hỗ trợ | Proposed | P01–P05,P07,P10,P17; L01–L10, GVHD |
| D02 | Chưa khóa RAW/RECT/ENV | Pending | P02,P06,P19; revision, bench, safety |
| D03 | Rest/fist/open/wrist flexion/extension chỉ là ứng viên; pilot chốt | Proposed | separability, gesture labels, fatigue |
| D04 | Anatomically informed placement và quy trình tái đặt | Proposed | P02,P05,P20; anatomy/safety/pilot |
| D05 | LDA/SVM/RF + một lightweight model | Proposed | P01,P02,P05–P07,P10,P14,P15 |
| D06 | Trial-group split; cross-session nếu đủ dữ liệu; subject-independent không suy rộng từ hai người | Proposed | split manifest, ethics, sample design |
| D07 | Toàn bộ 7 nonempty subsets, training-only selection | Proposed | P03,P04,P11,P20; common recordings |
| D08 | Safety/ethics gate trước đo người | Pending | EXPERIMENT_PROTOCOL, phê duyệt áp dụng |
| D09 | Benchmark end-to-end trên Pi 4 thật | Proposed | P06,P08,P15; bench log, latency protocol |

### K2. Scope options

- **Option 1 (preferred if feasible):** Cross-Session Robustness and Real-Time Edge Performance of Low-Cost Sparse-Channel sEMG Hand Gesture Recognition.
- **Option 2 (fallback):** Low-Cost Three-Channel sEMG-Based Hand Gesture Recognition: A Channel Ablation and Real-Time Edge Benchmarking Study. Nếu chưa có robustness evidence, không dùng từ Robust trong claim.

Hai tên đều Proposed, không cam kết publication. Quyết định chính thức cần đánh giá prior art và nguồn lực, phê duyệt GVHD.

### K3. Suggested two-member assignment

| Owner (proposed) | Work package | Output |
|---|---|---|
| A | IEEE/Scopus/WoS; retrieve P01,P15,P20 | Exports, logs, full texts, locators |
| B | PubMed/Scholar/ScienceDirect/SpringerLink; retrieve P06,P10,P11,P16,P17,P18 | Exports, logs, full texts, locators |
| A+B | Dedup, independent screening, per-field extraction review, QA | Consensus matrix, PRISMA counts, issue log |
| A+B + GVHD | Review G1–G5, select research scope | Approved/rejected decision with evidence |

Chưa gán người thật, deadline hoặc nguồn lực; cập nhật TASK_TRACKER.xlsx sau khi thống nhất. Các task này chưa được đánh dấu Done.

### K4. Interfaces with other chats

| Chat | Handoff from literature review |
|---|---|
| 03 Hardware & Signal Acquisition | P01/P02/P06/P19; verify revision, mode, measured Fs, quality, timing and safety |
| 04 Dataset & Experiment Design | P03/P05/P07/P12–P14/P20; pilot, session plan, placement, trial manifest, ethical approval |
| 05 Signal Processing & ML | D05–D07, mode-aware processing, grouped splits, selection/tuning, baseline and metrics |
| 06 Real-Time Deployment | P06/P08/P15, actual device latency, resource benchmark and drop logging |
| 07 Scientific Paper | H outline, verified references, limitations, no novelty claim without audit |
| 08 Project Management | L01–L10, owners, evidence paths, gates, acceptance criteria |

### K5. Gate to continue

Có thể tiến hành bench-only engineering validation và thiết kế ứng viên song song với literature review. Không nối người vào hệ thống chưa đánh giá an toàn; không thực hiện main study khi thiếu ethics/safety/protocol approval. Chưa có kết quả của nhóm, không cập nhật RESULTS_LOG.md bằng accuracy từ bài báo. Không sửa các shared project files trong lần tạo Markdown này.

## L. Appendices and Audit Templates

### L1. Search execution log (blank template)

| Search ID | Date/time + timezone | Database/platform | Exact query + filters | Hits | Exported | Export file / hash | Reviewer | Notes |
|---|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

### L2. PRISMA count worksheet (not a completed diagram)

| Stage | Count |
|---|---|
| Database records identified | Not recorded |
| Other records identified | Not recorded |
| Duplicates removed | Not recorded |
| Records screened | Not recorded |
| Title/abstract exclusions | Not recorded |
| Reports sought for retrieval | Not recorded |
| Reports not retrieved | Not recorded |
| Reports assessed for eligibility | Not recorded |
| Full-text exclusions by reason | Not recorded |
| Included studies/reports | Pending |
| Preliminary candidate corpus (separate count) | 20 |

### L3. Per-field extraction audit template

| Paper ID | Field | Extracted value | Exact locator (page/section/table/figure) | Evidence level | A | B | Resolution |
|---|---|---|---|---|---|---|---|
| Pxx | Sampling Hz (per channel) | TBD | TBD | TBD | Pending | Pending | Pending |

Ghi rõ acquisition vs downsampling; per-channel vs aggregate; channels recorded vs selected vs model dimensions; unique participants vs recordings vs trials; gesture classes gồm/không gồm rest; units và denominator của metric; split grouping và adaptation; offline vs online; device inference vs full response. Khi một paper có nhiều dataset/protocol, tạo sub-record Pxx-DBx để không ghép thông số của hai thí nghiệm.

### L4. Quality assessment registry (inherited, unscored)

| ID | QA01 Objective | QA02 Hardware/mode | QA03 Placement | QA04 Dataset/subjects/trials | QA05 Processing | QA06 Split/leakage | QA07 Baselines/tuning | QA08 Metrics/uncertainty | QA09 Generalization | QA10 Deployment | QA11 Reproducibility | QA12 Ethics | Reviewer A | Reviewer B | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P02 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P03 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P04 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P05 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P06 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P07 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P08 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P09 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P10 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P11 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P12 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P13 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P14 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P15 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P16 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P17 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P18 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P19 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |
| P20 | U | U | U | U | U | U | U | U | U | U | U | U | Pending | Pending | Unscored; evidence extraction not equivalent to quality assessment |

### L5. Decision/evidence update template

```yaml
decision_id: TBD
date: TBD
status: Proposed
proposal: TBD
alternatives: []
evidence_ids: []
evidence_locators: []
limitations: []
impact_on_protocol: TBD
owner: TBD
reviewer: TBD
approval_date: TBD
```

### L6. Version history

| Version | Date | Change | Limitation |
|---|---|---|---|
| v1.0 | 29/11/2026 | Preliminary literature discovery, Excel and Word report | No completed systematic search or independent QA |
| v1.1 | 01/12/2026 | Consolidated standalone Markdown, all 20 extraction records, protocol, decision mapping and audit templates | No fresh literature search, DOI or full-text verification; no project approval |

**Final status:** Structured literature review draft. Candidate research contribution remains conditional. Next step: execute searches, independently screen, retrieve and audit full texts, then review the research direction with GVHD while conducting only approved safe engineering activities.
