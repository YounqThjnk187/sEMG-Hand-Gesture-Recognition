# PROMPT 08 — RESEARCH PROJECT MANAGEMENT & TASK PLANNING

> **Hand Gesture Recognition using Surface Electromyography (sEMG)**  
> Graduation Thesis · Embedded Systems · Biomedical Signal Processing · Machine Learning · Edge AI  
> **Phiên bản:** v1.1 — Proposed project management baseline  
> **Ngày soạn tài liệu:** 01/12/2026 (không phải ngày bắt đầu dự án)  
> **Nhân sự:** Member A và Member B (chưa gán tên)  
> **Timeline:** Week 1–Week 12 (tuần tương đối)  
> **Trạng thái:** Draft / Pending approval — chưa xác nhận kết quả thực nghiệm.

## Hướng dẫn sử dụng

Tài liệu này là bản hướng dẫn thực thi độc lập của PROMPT 08, đồng bộ với `TASK_TRACKER_v1.1_12_WEEK.xlsx`. Mỗi thành viên có thể đọc phần kế hoạch tuần, mở hồ sơ task tương ứng, thực hiện subtasks, đính kèm bằng chứng và yêu cầu review chéo. Không dùng bản Markdown này để thay thế hồ sơ phê duyệt đo người hoặc nhật ký kết quả.

- Đầu tuần: chọn task Ready, kiểm tra dependency và capacity; chốt mục tiêu sprint.
- Trong tuần: cập nhật Excel/GitHub Issue, lưu evidence ngay khi thực hiện, báo blocker sớm.
- Cuối tuần: review deliverables, quality gates, actual effort, rủi ro và deadline kế tiếp.
- Mọi giá trị kỹ thuật chưa xác định phải ghi TBD; mọi thay đổi protocol hoặc phạm vi phải có decision ID, lý do và người duyệt.

## Mục lục

1. [A. Project Charter](#a-project-charter)
2. [B. Work Breakdown Structure](#b-work-breakdown-structure)
3. [C. Detailed Task Assignment](#c-detailed-task-assignment)
4. [D. 12-Week Roadmap](#d-12-week-roadmap)
5. [E. Milestone Schedule](#e-milestone-schedule)
6. [F. Dependency Matrix](#f-dependency-matrix)
7. [G. Critical Path Analysis](#g-critical-path-analysis)
8. [H. Risk Register](#h-risk-register)
9. [I. Weekly Sprint Planning](#i-weekly-sprint-planning)
10. [J. Acceptance Criteria & Status Workflow](#j-acceptance-criteria--status-workflow)
11. [K. Research Quality Gates](#k-research-quality-gates)
12. [L. Weekly Progress Report](#l-weekly-progress-report)
13. [M. Project Dashboard & Excel Tracker](#m-project-dashboard--excel-tracker)
14. [N. Collaboration & Change Control](#n-collaboration--change-control)
15. [O. Week 1 Immediate Action Plan](#o-week-1-immediate-action-plan)
16. [P. Research Integrity & Contingencies](#p-research-integrity--contingencies)
17. [Q. Decisions, Blockers & Baseline Approval](#q-decisions-blockers--baseline-approval)

---

# A. Project Charter

## A.1. Bối cảnh và phạm vi

Đây là dự án nghiên cứu kỹ thuật cho nhóm hai sinh viên, kết hợp Agile nhẹ, Stage-Gate, quản lý dependency/critical path và reproducible research. Mục tiêu chính là prototype nhận dạng cử chỉ tay có kiểm chứng, luận văn và demo tốt nghiệp; mục tiêu mở rộng là bản thảo khoa học chất lượng hướng tới công bố quốc tế, không cam kết được chấp nhận đăng bài trong 12 tuần.

### Inventory khai báo (chưa nghiệm thu)

| Thiết bị | Số lượng | Kiểm tra/điều kiện |
| --- | --- | --- |
| MyoWare 2.0 Muscle Sensor | 3 | Revision, nguồn, output mode, trạng thái |
| MyoWare Arduino Shield | 1 | Đúng revision, pin mapping, tương thích UNO |
| MyoWare Link Shield | 3 | Revision, chân nối, mode |
| TRS cable | 3 | Continuity, mapping đúng tài liệu hãng |
| Arduino UNO R3 | 1 | Board, ADC, firmware, nguồn |
| Raspberry Pi 4 Model B 8GB | 1 | OS, nguồn, storage, runtime |
| Điện cực | 30 | 3 packs × 10; hạn dùng, tiêu hao, dự phòng; không mặc định đủ dataset |

### Kiến trúc ứng viên

```text
3 MyoWare 2.0 sensors → Link Shields / TRS / Arduino Shield
                         → Arduino UNO R3 (ADC / sampling / frame)
                         → serial → Raspberry Pi 4 (logger / raw storage)
                         → preprocessing / features → classifier
                         → streaming inference / gesture display / metrics
```

Đây là sơ đồ chức năng, không phải hướng dẫn đấu nối an toàn hoặc sơ đồ wiring đã xác minh. Phải kiểm tra đúng revision, nguồn, USB, ground, cách ly, ADC và mode; bench không gắn người trước. Không mặc định nguồn pin hoặc USB là đủ an toàn. G0 và G2 phải đạt trước khi gắn người.

## A.2. Mục tiêu và tiêu chí thành công

| Mục tiêu | Priority | Đầu ra có thể nghiệm thu |
| --- | --- | --- |
| Đồ án tốt nghiệp | Critical | Luận văn, defense package, demo, G8 |
| Hệ thu tín hiệu 3 kênh | Critical | Bench logs, firmware, logger, G2 |
| Dataset có kiểm soát | Critical | G0/G3; raw immutable, manifest, QC, grouped split |
| ML tái lập | Critical | G4/G5; baseline, run registry, evaluation audit |
| Pi real-time | Critical | G6; live inference, replay parity, benchmark |
| Đóng góp khoa học | High | Literature gap và thí nghiệm 1/2/3 kênh công bằng |
| Bài báo | High | Manuscript, review log, kế hoạch submission có đồng thuận |
| DL nâng cao, GUI nâng cao | Medium / Low | Chỉ thêm khi không ảnh hưởng baseline |

## A.3. Scientific scope và giới hạn

- RQ1 (chính, Proposed): Các tập con 1–3 kênh khác nhau thế nào về Macro-F1 trên cùng protocol? H1: thêm kênh có thể cải thiện phân biệt, không giả định tăng đơn điệu.
- RQ2 (hỗ trợ, Proposed): SVM/RF và mô hình nhẹ khác nhau thế nào về hiệu năng, latency, tài nguyên? H2: mô hình đơn giản có thể đạt trade-off tốt.
- RQ3 (có điều kiện): thay đổi phiên đặt điện cực có thể làm giảm performance ở phiên chưa thấy; chỉ thực hiện nếu đủ session.
- Gesture ứng viên: rest, fist, open hand, wrist flexion, wrist extension. Pilot và GVHD quyết định; không coi đây là danh sách đã khóa.
- Primary metric ứng viên: Macro-F1; secondary: balanced accuracy, per-class metrics, confusion matrix, latency, dropped frames, CPU/RAM. Chốt protocol trước khi dùng test.
- Cross-subject chỉ phù hợp khi thiết kế và số người tham gia đáp ứng; không suy rộng kết quả từ hai thành viên ra quần thể. Không tuyên bố novelty dựa riêng vào số kênh hoặc thiết bị giá thấp.
- Ngoài phạm vi baseline: điều khiển tay robot, phát triển thiết bị y tế/chẩn đoán, GUI phức tạp, deep learning quy mô lớn, bắt buộc xuất bản trước bảo vệ.

## A.4. Ràng buộc và assumptions

Deadline trường, lịch GVHD, kinh nghiệm A/B, ngân sách, số subject/session/trial, mode/fs/baud, ngưỡng QC/latency, thời gian duyệt ethics chưa biết. Tuần 1 cần xác nhận capacity, ngân sách, lịch bảo vệ; khởi động hỏi quy trình phê duyệt ngay, không đợi W3. Số điện cực dự kiến = tổng tiêu hao theo từng session được duyệt + phần hỏng/đổi + dự phòng; tính theo hướng dẫn hãng và cấu hình thật, không suy ra số session từ 30 miếng khi thiếu dữ kiện.

**Nguồn quản lý:** `PROJECT_CONTEXT.md`, `RESEARCH_DECISIONS.md`, `EXPERIMENT_PROTOCOL.md`, `RESULTS_LOG.md` (v1.0, Draft) và Excel v1.1. Chưa có evidence để xác nhận accuracy, F1, latency, kết quả đo, novelty hay trạng thái Done.

## A.5. Governance và authority

A/B cùng xác nhận charter, owner chịu trách nhiệm đầu ra, support review chéo; GVHD quyết định phạm vi học thuật, phê duyệt research direction/protocol và thesis theo yêu cầu trường. Safety reviewer và cơ quan có thẩm quyền của trường quyết định điều kiện đo người áp dụng; sinh viên không tự phê duyệt thay. Mọi gate có thể Pending, Passed/Approved hoặc Blocked/Fail theo kết luận có bằng chứng. Không chuyển Done chỉ vì hết tuần.

# B. Work Breakdown Structure

## B.1. Workstream ownership

### WS1 — Research Direction

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T01 — Kickoff và charter** (Member B, W1): Chốt mục tiêu bắt buộc/mở rộng, lịch bảo vệ dự kiến, năng lực, capacity, ngân sách; gửi GVHD.
- **T08 — Research direction approval** (Member B, W2): Chốt RQ chính 1/2/3 kênh, metric ứng viên, fallback; gửi GVHD duyệt; kiểm tra ethics route.

### WS2 — Literature Review

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T02 — Search protocol** (Member B, W1): Viết query, inclusion/exclusion, database, log ngày tìm; chạy thử screening.
- **T07 — Screening và gap map** (Member B, W2): Deduplicate, title/abstract/fulltext theo tiêu chí; trích kênh, dataset, split, latency và limitations; lưu DOI.

### WS3 — Hardware Design

Workstream lead: Member A; reviewer: Member B. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T03 — Inventory và compatibility** (Member A, W1): Kiểm kê revision, đối chiếu datasheet/pinout, nguồn, mode; lập BOM điện cực và thiết bị thiếu.
- **T05 — Thiết kế an toàn & bench setup** (Member A, W2): Vẽ sơ đồ nguồn/ground/USB/cách ly; xin chuyên gia kiểm tra; chỉ bench không gắn người; theo dõi ethics với B.
- **T06 — Bench 1 kênh và 3 kênh** (Member A, W2): Kiểm tra tín hiệu thử, pin mapping, rail, ADC reference, mode RAW/RECT/ENV theo tài liệu và đo bench.

### WS4 — Data Acquisition

Workstream lead: Member A; reviewer: Member B. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T04 — Repo và acquisition scaffold** (Member A, W1): Tạo repo riêng, README, môi trường, schema sample/manifest, parser mock, test CI hoặc local.
- **T09 — Firmware 3 kênh** (Member A, W3): Viết timer/scheduler, sample sequence, frame, timestamp nếu khả dụng, reset/wrap; ghi mode và skew.
- **T10 — Python logger và fault tests** (Member B, W3): Parse frame, log timestamp host, invalid frame, sequence gaps, disconnect; lưu raw immutable.
- **T11 — Acquisition validation** (Member A, W3): Đo fs từng kênh, jitter, throughput, loss, saturation, skew; ngưỡng bench chốt trước test.
- **T18 — QC tooling và backup** (Member A, W5): Viết checker frame/manifest/hash, phát hiện loss, saturation; tạo backup có kiểm tra restore.

### WS5 — Dataset Collection

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T12 — Pilot protocol & Gate 0** (Member B, W3): Chốt gesture ứng viên, placement, cue/rest, QC; tính điện cực; xin safety reviewer và ethics/consent phù hợp.
- **T13 — First valid recording và pilot** (Member A, W4): Sau G0/G2: chuẩn bị setup, ghi thử và pilot theo protocol, ghi lỗi/trial, cùng B thực hiện.
- **T15 — Pilot QC và separability** (Member B, W4): Kiểm tra saturation, missing, drift, label, cue; phân tích gesture/placement ứng viên; không dùng làm kết quả cuối.
- **T16 — Freeze main protocol** (Member B, W4): Chốt sample size khả thi, trial/session, split design, QC thresholds, acceptance, inventory; xin duyệt sửa đổi nếu cần.
- **T17 — Main collection batch 1** (Member A, W5): Chuẩn bị, vận hành đo, log trial, backup; B điều phối/QC; chỉ dữ liệu hợp lệ.
- **T19 — Điều phối participant/trial batch 1** (Member B, W5): Lập lịch, mã subject, consent, cue, rest, operator log; kiểm QC theo từng session.
- **T21 — Main collection batch 2** (Member A, W6): Hoàn tất target đã duyệt hoặc ghi thiếu; verify backup, handoff QC.
- **T23 — Dataset QC, freeze & grouped split** (Member B, W6): QC toàn bộ; tạo manifest accepted/excluded, hash dataset, train/val/test theo nhóm trước windowing.

### WS6 — Signal Processing

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T20 — Thiết kế preprocessing** (Member B, W5): Chọn filtering/normalization/window dựa mode và fs thực; viết test plan, không áp spectral RAW cho ENV.
- **T22 — Implement preprocessing core** (Member A, W6): Viết hàm filter/window theo spec; test với synthetic/pilot; tách offline/causal, không fit toàn dataset.
- **T25 — Feature extraction & tests** (Member A, W7): Tính MAV/RMS/WL và feature phù hợp mode; kiểm pipeline train/val; test golden vector.

### WS7 — Machine Learning

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T26 — Baseline SVM/RF** (Member B, W7): Tạo sklearn pipeline, group-aware CV, fit scaler trong folds, lưu seed/config/log.
- **T28 — Baseline reproducibility audit** (Member B, W7): A rerun độc lập; B kiểm fold isolation, run registry, metric definition; sửa và log.
- **T31 — Model tuning trên train/val** (Member B, W8): So sánh SVM/RF và baseline đơn giản nếu phù hợp; chọn window/model bằng group-aware CV.

### WS8 — Experimental Evaluation

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T29 — Channel ablation train/val** (Member A, W8): Chạy 1/2/3 kênh theo subsets định trước, cùng trials/split; lưu config và compute.
- **T32 — Lock analysis & model** (Member B, W8): Khóa config, model/subset selection, held-out reporting plan, uncertainty theo nhóm; predefine latency criteria.
- **T34 — Held-out evaluation** (Member B, W9): Chạy test khóa một lần theo plan; macro-F1, balanced acc, per-class, confusion; uncertainty đúng đơn vị.
- **T36 — Independent evaluation audit** (Member B, W9): A kiểm split và tái lập bảng; B log hash, review, sai khác; khóa results.

### WS9 — Real-Time Deployment

Workstream lead: Member A; reviewer: Member B. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T14 — Raspberry Pi scaffold** (Member A, W4): Khóa môi trường, cài dependencies, mock replay, đo tài nguyên nền; chưa claim real-time.
- **T27 — Model interface & export test** (Member A, W7): Thiết kế feature contract, artifact version, unit test load/inference với dummy model.
- **T30 — Streaming inference replay** (Member A, W8): Ring buffer, stride, feature parity, model export/load, recovery; replay dữ liệu cho phép.
- **T33 — Pi live integration** (Member A, W9): Tích hợp logger, causal processing, model khóa, UI đơn giản, rest/reject policy nếu đã duyệt.
- **T35 — Benchmark end-to-end** (Member A, W9): Đo latency theo onset/reference, processing, smoothing, display; CPU/RAM, dropped frames, sustained run.
- **T37 — Reliability & Gate 6** (Member A, W10): Test kịch bản live, recovery, throughput, safe stop; chỉ tối ưu runtime không đổi model khoa học.

### WS10 — Scientific Paper

Workstream lead: Member B; reviewer: Member A. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T24 — Paper outline và Methods skeleton** (Member B, W6): Lập claim-evidence map, journal shortlist theo scope; mô tả methods đã duyệt, TBD results.
- **T39 — Paper draft đầy đủ** (Member B, W10): Viết Intro, Related Work, Methods, Results, Discussion, Limitations; bảng/figures có run ID.
- **T43 — Internal peer review paper** (Member B, W11): A review Methods/hardware; B xử lý citation, claims, scope, journal format; xin GVHD.
- **T47 — Manuscript revision & submission plan** (Member B, W12): Sửa review, kiểm authorship, ethics/data statement, journal scope, phí, quyền dữ liệu.

### WS11 — Graduation Thesis

Workstream lead: Member A; reviewer: Member B. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T38 — Thesis hardware & implementation** (Member A, W10): Viết kiến trúc, schematic, firmware, data schema, runtime, validation log; trích nguồn.
- **T40 — Thesis ML & Results** (Member B, W10): Viết dataset, split, ML, ablation, metrics, limitations; cross-reference verified figures.
- **T41 — Assemble thesis và formatting** (Member A, W11): Ghép chương, kiểm hình/bảng, citation, appendix, hướng dẫn chạy; gửi GVHD.
- **T44 — Thesis scientific audit** (Member B, W11): Review mọi bảng/số/claim, kiểm consistency, trích dẫn và reproducibility; log lỗi.
- **T45 — Finalize thesis & Gate 8** (Member A, W12): Xử lý feedback, đóng gói thesis/code/data được phép, kiểm deadline trường.

### WS12 — Final Demonstration

Workstream lead: Member A; reviewer: Member B. Các owner cấp task bên dưới được phân bổ xen kẽ để cân bằng.

- **T42 — Demo rehearsal & fallback** (Member A, W11): Kịch bản demo, checklist kết nối, backup model/log/video nếu được phép; dry-run.
- **T46 — Final demonstration** (Member A, W12): Chạy rehearsal cuối và demo theo lịch; lưu evidence và issue log; chuẩn bị offline fallback.
- **T48 — Defense Q&A và handover** (Member B, W12): Soạn slide kết quả, giới hạn, Q&A; rerun từ clean env; cùng A rehearsal.

## B.2. Phân vai và cross-review

Member A: embedded lead, acquisition firmware, hardware validation, preprocessing/feature implementation, Pi deployment, thesis kỹ thuật và demo. Member B: research lead, literature, protocol, Python logger, dataset QC, ML, evaluation, paper và thesis nghiên cứu. Cả hai cùng thu dữ liệu theo quy trình, kiểm tra split, review code, kiểm thử demo và luyện trả lời bảo vệ. Mỗi module phải có hướng dẫn chạy sạch; reviewer tái lập được phần quan trọng.

# C. Detailed Task Assignment

## C.1. Effort và capacity

Tổng 48 task; 428 giờ owner + 96 giờ support (2 giờ/task) = 524 person-hours; 262 giờ mỗi thành viên. W1–W11 dự kiến 22 giờ/người/tuần; W12 20 giờ/người. Giả định capacity 25 giờ/người/tuần (600 person-hours/12 tuần), dự phòng tổng 76 giờ (38 giờ/người), khoảng 12,7% capacity. Ở mức 20 giờ/người/tuần chỉ có 480 giờ, thiếu 44 giờ trước khi tính phát sinh; 22 giờ/tuần chỉ dư 4 giờ tổng. Cần rebaseline nếu capacity thấp hoặc effort pilot/collection/review tăng. Giờ chờ thiết bị/approval/recruitment không phải giờ công, nhưng vẫn làm tăng elapsed duration. Thời gian chuẩn bị, vận hành, giám sát và QC là active effort; nếu hai người cùng tham gia toàn phiên phải tính cả hai, không giới hạn giả tạo ở 2h support.

## C.2. Master task index

Start/Due dùng Week tương đối, không phải ngày lịch. Owner và support effort là riêng biệt. Mọi task dưới đây chưa có evidence thực nghiệm; T01/T03 Ready theo baseline đề xuất, 46 task còn lại Backlog. Ready không có nghĩa đã phê duyệt toàn dự án.

| ID | WS | Task | Owner | Support | Priority | Owner h | Support h | Start | Due | Dependencies | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | WS1 | Kickoff và charter | B | A | Critical | 6 | 2 | W1 | W1 | None | Ready |
| T02 | WS2 | Search protocol | B | A | High | 12 | 2 | W1 | W1 | T01 | Backlog |
| T03 | WS3 | Inventory và compatibility | A | B | Critical | 10 | 2 | W1 | W1 | None | Ready |
| T04 | WS4 | Repo và acquisition scaffold | A | B | High | 8 | 2 | W1 | W1 | T03 | Backlog |
| T05 | WS3 | Thiết kế an toàn & bench setup | A | B | Critical | 10 | 2 | W2 | W2 | T03 | Backlog |
| T06 | WS3 | Bench 1 kênh và 3 kênh | A | B | Critical | 8 | 2 | W2 | W2 | T05 | Backlog |
| T07 | WS2 | Screening và gap map | B | A | High | 12 | 2 | W2 | W2 | T02 | Backlog |
| T08 | WS1 | Research direction approval | B | A | Critical | 6 | 2 | W2 | W2 | T07,T01,T06 | Backlog |
| T09 | WS4 | Firmware 3 kênh | A | B | Critical | 10 | 2 | W3 | W3 | T06,T04 | Backlog |
| T10 | WS4 | Python logger và fault tests | B | A | Critical | 8 | 2 | W3 | W3 | T04 | Backlog |
| T11 | WS4 | Acquisition validation | A | B | Critical | 8 | 2 | W3 | W3 | T09,T10 | Backlog |
| T12 | WS5 | Pilot protocol & Gate 0 | B | A | Critical | 10 | 2 | W3 | W3 | T08,T05 | Backlog |
| T13 | WS5 | First valid recording và pilot | A | B | Critical | 10 | 2 | W4 | W4 | T11,T12 | Backlog |
| T14 | WS9 | Raspberry Pi scaffold | A | B | High | 8 | 2 | W4 | W4 | T04 | Backlog |
| T15 | WS5 | Pilot QC và separability | B | A | Critical | 10 | 2 | W4 | W4 | T13 | Backlog |
| T16 | WS5 | Freeze main protocol | B | A | Critical | 8 | 2 | W4 | W4 | T15 | Backlog |
| T17 | WS5 | Main collection batch 1 | A | B | Critical | 12 | 2 | W5 | W5 | T16 | Backlog |
| T18 | WS4 | QC tooling và backup | A | B | High | 6 | 2 | W5 | W5 | T11,T04 | Backlog |
| T19 | WS5 | Điều phối participant/trial batch 1 | B | A | Critical | 10 | 2 | W5 | W5 | T16 | Backlog |
| T20 | WS6 | Thiết kế preprocessing | B | A | High | 8 | 2 | W5 | W5 | T16 | Backlog |
| T21 | WS5 | Main collection batch 2 | A | B | Critical | 12 | 2 | W6 | W6 | T17,T19 | Backlog |
| T22 | WS6 | Implement preprocessing core | A | B | High | 6 | 2 | W6 | W6 | T20 | Backlog |
| T23 | WS5 | Dataset QC, freeze & grouped split | B | A | Critical | 12 | 2 | W6 | W6 | T21,T18 | Backlog |
| T24 | WS10 | Paper outline và Methods skeleton | B | A | High | 6 | 2 | W6 | W6 | T16,T08 | Backlog |
| T25 | WS6 | Feature extraction & tests | A | B | Critical | 10 | 2 | W7 | W7 | T22,T23 | Backlog |
| T26 | WS7 | Baseline SVM/RF | B | A | Critical | 12 | 2 | W7 | W7 | T25,T23 | Backlog |
| T27 | WS9 | Model interface & export test | A | B | High | 8 | 2 | W7 | W7 | T14,T25 | Backlog |
| T28 | WS7 | Baseline reproducibility audit | B | A | Critical | 6 | 2 | W7 | W7 | T26 | Backlog |
| T29 | WS8 | Channel ablation train/val | A | B | Critical | 10 | 2 | W8 | W8 | T28 | Backlog |
| T30 | WS9 | Streaming inference replay | A | B | High | 8 | 2 | W8 | W8 | T27,T28 | Backlog |
| T31 | WS7 | Model tuning trên train/val | B | A | Critical | 12 | 2 | W8 | W8 | T28 | Backlog |
| T32 | WS8 | Lock analysis & model | B | A | Critical | 6 | 2 | W8 | W8 | T29,T31 | Backlog |
| T33 | WS9 | Pi live integration | A | B | Critical | 10 | 2 | W9 | W9 | T30,T32 | Backlog |
| T34 | WS8 | Held-out evaluation | B | A | Critical | 12 | 2 | W9 | W9 | T32 | Backlog |
| T35 | WS9 | Benchmark end-to-end | A | B | Critical | 8 | 2 | W9 | W9 | T33 | Backlog |
| T36 | WS8 | Independent evaluation audit | B | A | Critical | 6 | 2 | W9 | W9 | T34 | Backlog |
| T37 | WS9 | Reliability & Gate 6 | A | B | Critical | 10 | 2 | W10 | W10 | T35 | Backlog |
| T38 | WS11 | Thesis hardware & implementation | A | B | Critical | 8 | 2 | W10 | W10 | T35,T36 | Backlog |
| T39 | WS10 | Paper draft đầy đủ | B | A | High | 12 | 2 | W10 | W10 | T36,T35,T24 | Backlog |
| T40 | WS11 | Thesis ML & Results | B | A | Critical | 6 | 2 | W10 | W10 | T36 | Backlog |
| T41 | WS11 | Assemble thesis và formatting | A | B | Critical | 10 | 2 | W11 | W11 | T38,T40 | Backlog |
| T42 | WS12 | Demo rehearsal & fallback | A | B | Critical | 8 | 2 | W11 | W11 | T37 | Backlog |
| T43 | WS10 | Internal peer review paper | B | A | High | 10 | 2 | W11 | W11 | T39 | Backlog |
| T44 | WS11 | Thesis scientific audit | B | A | Critical | 8 | 2 | W11 | W11 | T41 | Backlog |
| T45 | WS11 | Finalize thesis & Gate 8 | A | B | Critical | 8 | 2 | W12 | W12 | T44,T42 | Backlog |
| T46 | WS12 | Final demonstration | A | B | Critical | 8 | 2 | W12 | W12 | T45,T37 | Backlog |
| T47 | WS10 | Manuscript revision & submission plan | B | A | High | 8 | 2 | W12 | W12 | T43 | Backlog |
| T48 | WS12 | Defense Q&A và handover | B | A | Critical | 8 | 2 | W12 | W12 | T44,T42 | Backlog |

## C.3. Task execution cards (48 task)

Mỗi hồ sơ bên dưới giữ đủ trường quản lý trong tracker; subtasks là checklist triển khai bổ sung, chưa được đánh dấu hoàn thành. Evidence path, actual hours, actual finish week và sign-off để trống đến khi có thông tin thật. Các đường dẫn đề xuất không phải file đã tồn tại.

### T01 — Kickoff và charter

| Trường | Giá trị |
| --- | --- |
| Workstream | WS1 — Research Direction |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W1 / W1 |
| Dependencies | None |
| Required inputs | PROJECT_CONTEXT |
| Expected deliverables | Charter + capacity |
| Current status | Ready |
| Risks | R11,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Chốt mục tiêu bắt buộc/mở rộng, lịch bảo vệ dự kiến, năng lực, capacity, ngân sách; gửi GVHD.

**Subtasks:**

- [ ] Đọc PROJECT_CONTEXT và thống nhất scope bắt buộc/mở rộng.
- [ ] Chốt capacity từng người, lịch nộp/bảo vệ và ngân sách hoặc ghi TBD.
- [ ] Thống nhất owner, review, cơ chế báo blocker, liên hệ GVHD về ethics.
- [ ] Lưu charter và biên bản kickoff.

**Acceptance criteria:** Hai thành viên xác nhận; TBD có owner và ngày review.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T02 — Search protocol

| Trường | Giá trị |
| --- | --- |
| Workstream | WS2 — Literature Review |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W1 / W1 |
| Dependencies | T01 |
| Required inputs | RQ ứng viên, nguồn thư viện |
| Expected deliverables | Search log + criteria |
| Current status | Backlog |
| Risks | R08 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết query, inclusion/exclusion, database, log ngày tìm; chạy thử screening.

**Subtasks:**

- [ ] Định nghĩa câu hỏi và keywords.
- [ ] Ghi query theo từng database, ngày, tiêu chí inclusion/exclusion.
- [ ] Thiết lập bảng DOI, duplicate, lý do loại.
- [ ] Screening thử và review sự nhất quán.

**Acceptance criteria:** Query tái lập; không gọi review systematic nếu chưa đủ quy trình.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T03 — Inventory và compatibility

| Trường | Giá trị |
| --- | --- |
| Workstream | WS3 — Hardware Design |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W1 / W1 |
| Dependencies | None |
| Required inputs | Thiết bị, tài liệu hãng |
| Expected deliverables | Compatibility matrix + BOM |
| Current status | Ready |
| Risks | R01,R03 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Kiểm kê revision, đối chiếu datasheet/pinout, nguồn, mode; lập BOM điện cực và thiết bị thiếu.

**Subtasks:**

- [ ] Kiểm kê từng thiết bị và revision.
- [ ] Đối chiếu tài liệu hãng đúng phiên bản, pinout, mode và nguồn.
- [ ] Lập BOM điện cực và thiết bị thiếu.
- [ ] Đánh dấu điểm chưa xác minh, review chéo, không nối người.

**Acceptance criteria:** Ảnh/mã revision, nguồn tài liệu, điểm chưa xác minh; chưa nối người.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T04 — Repo và acquisition scaffold

| Trường | Giá trị |
| --- | --- |
| Workstream | WS4 — Data Acquisition |
| Responsible / Supporting | Member A / Member B |
| Priority | High |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W1 / W1 |
| Dependencies | T03 |
| Required inputs | EXPERIMENT_PROTOCOL |
| Expected deliverables | Repo + schema + mock |
| Current status | Backlog |
| Risks | R01,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Tạo repo riêng, README, môi trường, schema sample/manifest, parser mock, test CI hoặc local.

**Subtasks:**

- [ ] Tạo private repo, quyền truy cập, README và gitignore.
- [ ] Tạo Python environment lock và folder.
- [ ] Định nghĩa sample schema, manifest, lỗi và reset.
- [ ] Viết synthetic fixtures/parser test.
- [ ] Cả hai clone và chạy test.

**Acceptance criteria:** Cả hai clone chạy test; mock được đánh dấu synthetic.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T05 — Thiết kế an toàn & bench setup

| Trường | Giá trị |
| --- | --- |
| Workstream | WS3 — Hardware Design |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W2 / W2 |
| Dependencies | T03 |
| Required inputs | Compatibility matrix, yêu cầu trường |
| Expected deliverables | Safety checklist + bench plan |
| Current status | Backlog |
| Risks | R01,R02 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Vẽ sơ đồ nguồn/ground/USB/cách ly; xin chuyên gia kiểm tra; chỉ bench không gắn người; theo dõi ethics với B.

**Subtasks:**

- [ ] Vẽ sơ đồ toàn hệ thống gồm USB, nguồn, ground và cách ly.
- [ ] Lập checklist an toàn và nhờ reviewer có chuyên môn.
- [ ] Thống nhất bench plan không người và ngưỡng cần đo.
- [ ] Ghi route ethics và điều kiện dừng.

**Acceptance criteria:** Có kết luận bench và đường phê duyệt người; chưa đo nếu thiếu duyệt.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T06 — Bench 1 kênh và 3 kênh

| Trường | Giá trị |
| --- | --- |
| Workstream | WS3 — Hardware Design |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W2 / W2 |
| Dependencies | T05 |
| Required inputs | Bench plan |
| Expected deliverables | Bench log + D02 proposal |
| Current status | Backlog |
| Risks | R01,R02 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Kiểm tra tín hiệu thử, pin mapping, rail, ADC reference, mode RAW/RECT/ENV theo tài liệu và đo bench.

**Subtasks:**

- [ ] Kiểm tra từng kênh bằng bench theo kế hoạch an toàn.
- [ ] Kiểm tra cả ba kênh, rail, ADC reference và mode.
- [ ] Ghi raw log, điều kiện, lỗi, hình/sơ đồ không PII.
- [ ] Đề xuất D02 và review trước firmware.

**Acceptance criteria:** Log điều kiện, lỗi, mode phù hợp; không diễn giải synthetic như sEMG.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T07 — Screening và gap map

| Trường | Giá trị |
| --- | --- |
| Workstream | WS2 — Literature Review |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W2 / W2 |
| Dependencies | T02 |
| Required inputs | Search log |
| Expected deliverables | Literature matrix |
| Current status | Backlog |
| Risks | R08 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Deduplicate, title/abstract/fulltext theo tiêu chí; trích kênh, dataset, split, latency và limitations; lưu DOI.

**Subtasks:**

- [ ] Deduplicate theo DOI/title.
- [ ] Screen title/abstract/full text theo criteria.
- [ ] Trích thông tin channel, gesture, dataset, split, metric, latency, limitations.
- [ ] Tổng hợp gap map có nguồn và số lượng.

**Acceptance criteria:** Quy trình lọc có số lượng, lý do loại; claims có nguồn.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T08 — Research direction approval

| Trường | Giá trị |
| --- | --- |
| Workstream | WS1 — Research Direction |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W2 / W2 |
| Dependencies | T07,T01,T06 |
| Required inputs | Gap map, bench log |
| Expected deliverables | D01 + Gate 1 |
| Current status | Backlog |
| Risks | R08,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Chốt RQ chính 1/2/3 kênh, metric ứng viên, fallback; gửi GVHD duyệt; kiểm tra ethics route.

**Subtasks:**

- [ ] Đối chiếu gap map và bench feasibility.
- [ ] Soạn RQ/hypotheses, primary metric, scope, fallback.
- [ ] Gửi GVHD, ghi feedback và decision.
- [ ] Chỉ pass G1 khi có xác nhận.

**Acceptance criteria:** GVHD duyệt hoặc ghi blocker, không tuyên bố novelty khi chưa đủ bằng chứng.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T09 — Firmware 3 kênh

| Trường | Giá trị |
| --- | --- |
| Workstream | WS4 — Data Acquisition |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W3 / W3 |
| Dependencies | T06,T04 |
| Required inputs | Bench log, schema |
| Expected deliverables | Firmware + tests |
| Current status | Backlog |
| Risks | R01,R02 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết timer/scheduler, sample sequence, frame, timestamp nếu khả dụng, reset/wrap; ghi mode và skew.

**Subtasks:**

- [ ] Viết scheduler và ADC mapping theo thiết kế bench.
- [ ] Định nghĩa frame, seq, device timestamp/reset/wrap.
- [ ] Test compile và frame bằng synthetic input.
- [ ] Đo fs thực, ghi skew, commit firmware.

**Acceptance criteria:** Compile, frame đúng, sequence tăng; đo actual fs chứ không giả định.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T10 — Python logger và fault tests

| Trường | Giá trị |
| --- | --- |
| Workstream | WS4 — Data Acquisition |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W3 / W3 |
| Dependencies | T04 |
| Required inputs | Schema, mock data |
| Expected deliverables | Logger + automated tests |
| Current status | Backlog |
| Risks | R02,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Parse frame, log timestamp host, invalid frame, sequence gaps, disconnect; lưu raw immutable.

**Subtasks:**

- [ ] Định nghĩa parser và validation frame.
- [ ] Ghi host clock, gap, corrupt, disconnect, reset.
- [ ] Lưu raw immutable và log lỗi.
- [ ] Unit test normal/corrupt/gap/reset và review schema.

**Acceptance criteria:** Test normal/corrupt/gap/reset; log lỗi, không silently drop.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T11 — Acquisition validation

| Trường | Giá trị |
| --- | --- |
| Workstream | WS4 — Data Acquisition |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W3 / W3 |
| Dependencies | T09,T10 |
| Required inputs | Firmware, logger, test spec |
| Expected deliverables | Gate 2 evidence |
| Current status | Backlog |
| Risks | R01,R02 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Đo fs từng kênh, jitter, throughput, loss, saturation, skew; ngưỡng bench chốt trước test.

**Subtasks:**

- [ ] Chốt test spec/ngưỡng trước bench.
- [ ] Đo fs từng kênh, throughput, jitter, loss, skew, saturation.
- [ ] Lưu log mode/baud/ADC và kết quả pass/fail.
- [ ] Review G2, không thay G0.

**Acceptance criteria:** Log bench pass ngưỡng đã duyệt hoặc Blocked; G2 không thay G0.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T12 — Pilot protocol & Gate 0

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W3 / W3 |
| Dependencies | T08,T05 |
| Required inputs | D01, EXPERIMENT_PROTOCOL |
| Expected deliverables | Pilot protocol + approval refs |
| Current status | Backlog |
| Risks | R03,R04,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. G0 bắt buộc; effort đo phụ thuộc protocol/capacity. |

**Detailed description:** Chốt gesture ứng viên, placement, cue/rest, QC; tính điện cực; xin safety reviewer và ethics/consent phù hợp.

**Subtasks:**

- [ ] Soạn protocol pilot, consent và privacy.
- [ ] Tính điện cực, placement, gesture, rest, cue, QC.
- [ ] Xin safety reviewer và xác minh ethics route.
- [ ] Lưu approval refs.
- [ ] Nếu thiếu phê duyệt, Blocked, không đo người.

**Acceptance criteria:** Chỉ đo người khi G0 được phê duyệt và G2 pass; chưa duyệt thì Blocked.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T13 — First valid recording và pilot

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W4 / W4 |
| Dependencies | T11,T12 |
| Required inputs | Approval refs, logger |
| Expected deliverables | Pilot raw + manifest |
| Current status | Backlog |
| Risks | R02,R03,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. G0 bắt buộc; effort đo phụ thuộc protocol/capacity. |

**Detailed description:** Sau G0/G2: chuẩn bị setup, ghi thử và pilot theo protocol, ghi lỗi/trial, cùng B thực hiện.

**Subtasks:**

- [ ] Xác nhận G0/G2, consent và thiết bị.
- [ ] Gán mã subject/session/trial, log placement và mode.
- [ ] Thu pilot và kiểm QC mẫu ngay.
- [ ] Lưu raw/hash/manifest, deviations và stopping criteria.

**Acceptance criteria:** QC mẫu hợp lệ theo ngưỡng; không tái sử dụng điện cực trái hướng dẫn.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T14 — Raspberry Pi scaffold

| Trường | Giá trị |
| --- | --- |
| Workstream | WS9 — Real-Time Deployment |
| Responsible / Supporting | Member A / Member B |
| Priority | High |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W4 / W4 |
| Dependencies | T04 |
| Required inputs | Repo, synthetic stream |
| Expected deliverables | Pi env + replay skeleton |
| Current status | Backlog |
| Risks | R07 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Khóa môi trường, cài dependencies, mock replay, đo tài nguyên nền; chưa claim real-time.

**Subtasks:**

- [ ] Khóa OS/runtime/dependency versions.
- [ ] Tạo mock replay và startup script.
- [ ] Đo CPU/RAM nền, ghi versions.
- [ ] Test clean install, chưa claim live.

**Acceptance criteria:** Setup reproducible; replay mock chạy, ghi version.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T15 — Pilot QC và separability

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W4 / W4 |
| Dependencies | T13 |
| Required inputs | Pilot data |
| Expected deliverables | Pilot QC report |
| Current status | Backlog |
| Risks | R02,R05 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Kiểm tra saturation, missing, drift, label, cue; phân tích gesture/placement ứng viên; không dùng làm kết quả cuối.

**Subtasks:**

- [ ] Kiểm tra saturation, missing, drift và label/cue.
- [ ] Tổng hợp QC theo trial và lý do loại.
- [ ] Phân tích separability ở pilot.
- [ ] Đề xuất sửa placement/gesture/protocol và limitations.

**Acceptance criteria:** Có lý do loại, phân tích giới hạn; đề xuất sửa protocol.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T16 — Freeze main protocol

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W4 / W4 |
| Dependencies | T15 |
| Required inputs | Pilot QC, ethics, RQ |
| Expected deliverables | Gate 3 + protocol version |
| Current status | Backlog |
| Risks | R03,R04,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. G0 bắt buộc; effort đo phụ thuộc protocol/capacity. |

**Detailed description:** Chốt sample size khả thi, trial/session, split design, QC thresholds, acceptance, inventory; xin duyệt sửa đổi nếu cần.

**Subtasks:**

- [ ] Chốt target thực tế, session/trial, cue/rest, inventory.
- [ ] Khóa exclusion/QC, split design và acceptance.
- [ ] Đánh giá amendment ethics nếu thay đổi.
- [ ] Xin duyệt G3 và version protocol.

**Acceptance criteria:** GVHD duyệt; tiêu chí/split design khóa trước main; đủ điện cực và lịch.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T17 — Main collection batch 1

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W5 / W5 |
| Dependencies | T16 |
| Required inputs | Approved protocol |
| Expected deliverables | Raw batch 1 |
| Current status | Backlog |
| Risks | R02,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. G0 bắt buộc; effort đo phụ thuộc protocol/capacity. |

**Detailed description:** Chuẩn bị, vận hành đo, log trial, backup; B điều phối/QC; chỉ dữ liệu hợp lệ.

**Subtasks:**

- [ ] Kiểm G3 và G0 còn hiệu lực.
- [ ] Chuẩn bị setup/điện cực và manifest.
- [ ] Thu batch 1, log trial/deviation.
- [ ] QC tại chỗ và backup/hash.

**Acceptance criteria:** Manifest đủ, hash, consent refs, lỗi được ghi.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T18 — QC tooling và backup

| Trường | Giá trị |
| --- | --- |
| Workstream | WS4 — Data Acquisition |
| Responsible / Supporting | Member A / Member B |
| Priority | High |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W5 / W5 |
| Dependencies | T11,T04 |
| Required inputs | Schema, QC thresholds |
| Expected deliverables | QC CLI + restore test |
| Current status | Backlog |
| Risks | R06,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết checker frame/manifest/hash, phát hiện loss, saturation; tạo backup có kiểm tra restore.

**Subtasks:**

- [ ] Viết checker seq/gap/saturation/manifest/hash.
- [ ] Tạo fixture lỗi để kiểm phát hiện.
- [ ] Backup có verify và thử restore.
- [ ] Không sửa raw hoặc xóa lỗi âm thầm.

**Acceptance criteria:** Checker phát hiện lỗi test; dữ liệu gốc không sửa.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T19 — Điều phối participant/trial batch 1

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W5 / W5 |
| Dependencies | T16 |
| Required inputs | Protocol, inventory |
| Expected deliverables | Session log + QC batch 1 |
| Current status | Backlog |
| Risks | R03,R04,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. G0 bắt buộc; effort đo phụ thuộc protocol/capacity. |

**Detailed description:** Lập lịch, mã subject, consent, cue, rest, operator log; kiểm QC theo từng session.

**Subtasks:**

- [ ] Lập lịch và participant code.
- [ ] Kiểm consent, cue, rest, fatigue.
- [ ] Log QC từng session và deviations.
- [ ] Không lưu PII trong repo, đối chiếu target.

**Acceptance criteria:** Không PII trong repo; log deviation và lý do loại.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T20 — Thiết kế preprocessing

| Trường | Giá trị |
| --- | --- |
| Workstream | WS6 — Signal Processing |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W5 / W5 |
| Dependencies | T16 |
| Required inputs | Protocol, pilot QC |
| Expected deliverables | Pipeline spec |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Chọn filtering/normalization/window dựa mode và fs thực; viết test plan, không áp spectral RAW cho ENV.

**Subtasks:**

- [ ] Xác minh mode/fs từ bench.
- [ ] Chọn preprocessing, normalization, window/stride phù hợp.
- [ ] Định nghĩa causal vs offline và leakage rules.
- [ ] Viết spec, test cases và tiêu chí nghiệm thu.

**Acceptance criteria:** Thông số có căn cứ; scaler fit train; split trước window.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T21 — Main collection batch 2

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W6 / W6 |
| Dependencies | T17,T19 |
| Required inputs | Batch 1, protocol |
| Expected deliverables | Raw batch 2 + manifest |
| Current status | Backlog |
| Risks | R03,R04,R09 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. G0 bắt buộc; effort đo phụ thuộc protocol/capacity. |

**Detailed description:** Hoàn tất target đã duyệt hoặc ghi thiếu; verify backup, handoff QC.

**Subtasks:**

- [ ] Đối chiếu target và lịch còn lại.
- [ ] Thu batch 2 theo protocol đã duyệt.
- [ ] Ghi thiếu và deviation.
- [ ] Verify backup, bàn giao QC.

**Acceptance criteria:** Số trial hợp lệ đối chiếu target; mọi deviation có log.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T22 — Implement preprocessing core

| Trường | Giá trị |
| --- | --- |
| Workstream | WS6 — Signal Processing |
| Responsible / Supporting | Member A / Member B |
| Priority | High |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W6 / W6 |
| Dependencies | T20 |
| Required inputs | Pipeline spec |
| Expected deliverables | Preprocessing module |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết hàm filter/window theo spec; test với synthetic/pilot; tách offline/causal, không fit toàn dataset.

**Subtasks:**

- [ ] Implement hàm preprocessing theo spec.
- [ ] Test edge cases với synthetic/pilot.
- [ ] Đảm bảo không fit global và khai báo causal policy.
- [ ] Ghi config/version, review code.

**Acceptance criteria:** Unit tests, shape và edge cases đúng; replay policy rõ.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T23 — Dataset QC, freeze & grouped split

| Trường | Giá trị |
| --- | --- |
| Workstream | WS5 — Dataset Collection |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W6 / W6 |
| Dependencies | T21,T18 |
| Required inputs | Raw batches, QC tool |
| Expected deliverables | Dataset v1 + split manifest |
| Current status | Backlog |
| Risks | R04,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** QC toàn bộ; tạo manifest accepted/excluded, hash dataset, train/val/test theo nhóm trước windowing.

**Subtasks:**

- [ ] Kiểm toàn bộ raw và manifest.
- [ ] Tạo accepted/excluded manifest, hash.
- [ ] Chia group trước windowing theo mục tiêu đánh giá.
- [ ] Kiểm giao nhóm rỗng, khóa test.
- [ ] Báo số subject/session/trial thật.

**Acceptance criteria:** Không overlap nhóm; test khóa; số subject/session/trial báo cáo thật.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T24 — Paper outline và Methods skeleton

| Trường | Giá trị |
| --- | --- |
| Workstream | WS10 — Scientific Paper |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W6 / W6 |
| Dependencies | T16,T08 |
| Required inputs | Literature matrix, protocol |
| Expected deliverables | Outline + Methods draft |
| Current status | Backlog |
| Risks | R08,R10 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Lập claim-evidence map, journal shortlist theo scope; mô tả methods đã duyệt, TBD results.

**Subtasks:**

- [ ] Lập outline Intro/Methods/Results/Discussion.
- [ ] Mapping claims → evidence hoặc TBD.
- [ ] Shortlist venue theo scope.
- [ ] Review Methods theo protocol đã duyệt, không điền số giả.

**Acceptance criteria:** Mỗi claim có evidence hoặc TBD, không bịa số.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T25 — Feature extraction & tests

| Trường | Giá trị |
| --- | --- |
| Workstream | WS6 — Signal Processing |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W7 / W7 |
| Dependencies | T22,T23 |
| Required inputs | Dataset train/val, preprocessing |
| Expected deliverables | Feature module + test fixtures |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Tính MAV/RMS/WL và feature phù hợp mode; kiểm pipeline train/val; test golden vector.

**Subtasks:**

- [ ] Chọn feature phù hợp mode và spec.
- [ ] Implement MAV/RMS/WL và feature được duyệt.
- [ ] Golden vectors, shape, unit, order.
- [ ] Chỉ sử dụng train/val, kiểm parity.

**Acceptance criteria:** Golden vectors pass; no test access; units và window rõ.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T26 — Baseline SVM/RF

| Trường | Giá trị |
| --- | --- |
| Workstream | WS7 — Machine Learning |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W7 / W7 |
| Dependencies | T25,T23 |
| Required inputs | Train/val manifest, features |
| Expected deliverables | Baseline runs |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Tạo sklearn pipeline, group-aware CV, fit scaler trong folds, lưu seed/config/log.

**Subtasks:**

- [ ] Tạo sklearn pipeline và grouped CV.
- [ ] Fit scaler/selection trong fold.
- [ ] Train SVM/RF với seed/config.
- [ ] Lưu run IDs, metric và split hash.
- [ ] Review no test access.

**Acceptance criteria:** Rerun độc lập cho kết quả trong tolerance duyệt; cùng split.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T27 — Model interface & export test

| Trường | Giá trị |
| --- | --- |
| Workstream | WS9 — Real-Time Deployment |
| Responsible / Supporting | Member A / Member B |
| Priority | High |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W7 / W7 |
| Dependencies | T14,T25 |
| Required inputs | Feature module, Pi scaffold |
| Expected deliverables | Export/load harness |
| Current status | Backlog |
| Risks | R07 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Thiết kế feature contract, artifact version, unit test load/inference với dummy model.

**Subtasks:**

- [ ] Định nghĩa input contract, feature order và model metadata.
- [ ] Tạo export/load harness bằng dummy model.
- [ ] Test mismatch version/shape.
- [ ] Ghi dependency và checksum.

**Acceptance criteria:** Feature order/version kiểm tra; reject incompatible model.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T28 — Baseline reproducibility audit

| Trường | Giá trị |
| --- | --- |
| Workstream | WS7 — Machine Learning |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W7 / W7 |
| Dependencies | T26 |
| Required inputs | Baseline runs |
| Expected deliverables | Gate 4 evidence |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** A rerun độc lập; B kiểm fold isolation, run registry, metric definition; sửa và log.

**Subtasks:**

- [ ] A chạy lại từ clean environment.
- [ ] Kiểm fold isolation, fit boundaries, seed, config.
- [ ] So sánh theo tolerance định trước.
- [ ] Lưu evidence và gate decision.

**Acceptance criteria:** Baseline tái lập; không sử dụng held-out test.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T29 — Channel ablation train/val

| Trường | Giá trị |
| --- | --- |
| Workstream | WS8 — Experimental Evaluation |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W8 / W8 |
| Dependencies | T28 |
| Required inputs | Baseline pipeline, train/val |
| Expected deliverables | Ablation validation runs |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Chạy 1/2/3 kênh theo subsets định trước, cùng trials/split; lưu config và compute.

**Subtasks:**

- [ ] Định trước subsets 1/2/3 kênh.
- [ ] Dùng cùng trial/split, pipeline và budget.
- [ ] Chạy train/val ablation và log compute.
- [ ] Không chọn subset bằng test.

**Acceptance criteria:** So sánh công bằng; không dùng test để chọn subset/model.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T30 — Streaming inference replay

| Trường | Giá trị |
| --- | --- |
| Workstream | WS9 — Real-Time Deployment |
| Responsible / Supporting | Member A / Member B |
| Priority | High |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W8 / W8 |
| Dependencies | T27,T28 |
| Required inputs | Harness, baseline candidate |
| Expected deliverables | Replay inference |
| Current status | Backlog |
| Risks | R07 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Ring buffer, stride, feature parity, model export/load, recovery; replay dữ liệu cho phép.

**Subtasks:**

- [ ] Implement ring buffer, stride, causal features.
- [ ] Replay stream được phép và kiểm parity.
- [ ] Test gap/disconnect/recovery.
- [ ] Ghi tolerance và queue behavior.

**Acceptance criteria:** Output parity với offline causal pipeline trong tolerance.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T31 — Model tuning trên train/val

| Trường | Giá trị |
| --- | --- |
| Workstream | WS7 — Machine Learning |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W8 / W8 |
| Dependencies | T28 |
| Required inputs | Train/val, baseline |
| Expected deliverables | Tuning registry |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** So sánh SVM/RF và baseline đơn giản nếu phù hợp; chọn window/model bằng group-aware CV.

**Subtasks:**

- [ ] Định nghĩa search budget và scoring.
- [ ] Tuning group-aware chỉ train/val.
- [ ] So sánh SVM/RF và model nhẹ nếu phù hợp.
- [ ] Ghi mọi config, seed và selection reason.

**Acceptance criteria:** Tất cả fit/selection trong training folds; test nguyên khóa.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T32 — Lock analysis & model

| Trường | Giá trị |
| --- | --- |
| Workstream | WS8 — Experimental Evaluation |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W8 / W8 |
| Dependencies | T29,T31 |
| Required inputs | Ablation, tuning logs |
| Expected deliverables | Frozen evaluation plan + model |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Khóa config, model/subset selection, held-out reporting plan, uncertainty theo nhóm; predefine latency criteria.

**Subtasks:**

- [ ] Chốt model/subsets/window và test reporting plan.
- [ ] Định nghĩa uncertainty theo unit độc lập.
- [ ] Khóa latency reference và pass thresholds.
- [ ] Hash config/model/split và phân quyền test.

**Acceptance criteria:** Hash model/config/split; không chỉnh sau test để tối ưu số.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T33 — Pi live integration

| Trường | Giá trị |
| --- | --- |
| Workstream | WS9 — Real-Time Deployment |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W9 / W9 |
| Dependencies | T30,T32 |
| Required inputs | Frozen model, replay |
| Expected deliverables | Live prototype |
| Current status | Backlog |
| Risks | R07 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Tích hợp logger, causal processing, model khóa, UI đơn giản, rest/reject policy nếu đã duyệt.

**Subtasks:**

- [ ] Tích hợp logger, streaming preprocessing và artifact khóa.
- [ ] Kiểm feature/order parity và UI đơn giản.
- [ ] Test disconnect/recovery.
- [ ] Nếu đo người, kiểm G0/protocol trước.

**Acceptance criteria:** Replay parity, xử lý disconnect; đo người chỉ G0 và protocol hợp lệ.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T34 — Held-out evaluation

| Trường | Giá trị |
| --- | --- |
| Workstream | WS8 — Experimental Evaluation |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W9 / W9 |
| Dependencies | T32 |
| Required inputs | Locked test, config |
| Expected deliverables | Evaluation runs + figures |
| Current status | Backlog |
| Risks | R05,R06 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Chạy test khóa một lần theo plan; macro-F1, balanced acc, per-class, confusion; uncertainty đúng đơn vị.

**Subtasks:**

- [ ] Kiểm lock và test plan.
- [ ] Chạy held-out theo plan, không tuning.
- [ ] Tính Macro-F1/balanced accuracy/per-class/confusion.
- [ ] Ghi group counts, uncertainty, failed runs và limitations.

**Acceptance criteria:** Không tuning từ test; ghi limitations, failed runs và group counts.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T35 — Benchmark end-to-end

| Trường | Giá trị |
| --- | --- |
| Workstream | WS9 — Real-Time Deployment |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W9 / W9 |
| Dependencies | T33 |
| Required inputs | Live prototype, benchmark spec |
| Expected deliverables | Benchmark log |
| Current status | Backlog |
| Risks | R07 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Đo latency theo onset/reference, processing, smoothing, display; CPU/RAM, dropped frames, sustained run.

**Subtasks:**

- [ ] Định nghĩa onset/reference, acquisition window, processing/display.
- [ ] Benchmark latency p50/p95, CPU/RAM, loss.
- [ ] Test sustained run, lưu điều kiện.
- [ ] Không cộng trùng latency hoặc nhầm cue với onset.

**Acceptance criteria:** p50/p95 và điều kiện đo; tách cue/onset, không cộng trùng.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T36 — Independent evaluation audit

| Trường | Giá trị |
| --- | --- |
| Workstream | WS8 — Experimental Evaluation |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W9 / W9 |
| Dependencies | T34 |
| Required inputs | Evaluation runs |
| Expected deliverables | Gate 5 evidence |
| Current status | Backlog |
| Risks | R06,R08 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** A kiểm split và tái lập bảng; B log hash, review, sai khác; khóa results.

**Subtasks:**

- [ ] A kiểm split và tái lập bảng/figure.
- [ ] B đối chiếu registry, hashes, config.
- [ ] Review uncertainty và claims.
- [ ] Khóa results hoặc invalidate run có lỗi.

**Acceptance criteria:** Kết quả traceable, phạm vi suy rộng đúng; lỗi nghiêm trọng Blocked.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T37 — Reliability & Gate 6

| Trường | Giá trị |
| --- | --- |
| Workstream | WS9 — Real-Time Deployment |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W10 / W10 |
| Dependencies | T35 |
| Required inputs | Benchmark log |
| Expected deliverables | Gate 6 report + demo build |
| Current status | Backlog |
| Risks | R07,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Test kịch bản live, recovery, throughput, safe stop; chỉ tối ưu runtime không đổi model khoa học.

**Subtasks:**

- [ ] Kiểm live kịch bản, safe stop, reconnect, throughput.
- [ ] Đối chiếu ngưỡng đã duyệt và lưu log.
- [ ] Chỉ tối ưu runtime không đổi model nếu giữ claim.
- [ ] Ghi rõ replay fallback, quyết định G6.

**Acceptance criteria:** Đạt ngưỡng đã duyệt; nếu fail báo rõ, replay fallback riêng.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T38 — Thesis hardware & implementation

| Trường | Giá trị |
| --- | --- |
| Workstream | WS11 — Graduation Thesis |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W10 / W10 |
| Dependencies | T35,T36 |
| Required inputs | Verified logs, repo |
| Expected deliverables | Thesis technical chapters |
| Current status | Backlog |
| Risks | R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết kiến trúc, schematic, firmware, data schema, runtime, validation log; trích nguồn.

**Subtasks:**

- [ ] Viết sơ đồ kiến trúc, schematic, firmware, schema.
- [ ] Mô tả validation và runtime.
- [ ] Liên kết log/build versions.
- [ ] Review phân biệt synthetic/replay/live.

**Acceptance criteria:** Sơ đồ khớp build; số liệu truy được log, phân biệt mock/live.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T39 — Paper draft đầy đủ

| Trường | Giá trị |
| --- | --- |
| Workstream | WS10 — Scientific Paper |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 12h owner + 2h support = 14 person-hours |
| Start / Due | W10 / W10 |
| Dependencies | T36,T35,T24 |
| Required inputs | Outline, verified results |
| Expected deliverables | Manuscript v0.1 |
| Current status | Backlog |
| Risks | R08,R10 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết Intro, Related Work, Methods, Results, Discussion, Limitations; bảng/figures có run ID.

**Subtasks:**

- [ ] Viết full manuscript theo outline.
- [ ] Tạo figures/tables từ run registry.
- [ ] Kiểm references và limitations.
- [ ] Trace mọi claim, review ethics/data availability.

**Acceptance criteria:** Không overclaim; số liệu traceable; không cam kết acceptance.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T40 — Thesis ML & Results

| Trường | Giá trị |
| --- | --- |
| Workstream | WS11 — Graduation Thesis |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 6h owner + 2h support = 8 person-hours |
| Start / Due | W10 / W10 |
| Dependencies | T36 |
| Required inputs | Evaluation audit |
| Expected deliverables | Thesis research chapters |
| Current status | Backlog |
| Risks | R06,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Viết dataset, split, ML, ablation, metrics, limitations; cross-reference verified figures.

**Subtasks:**

- [ ] Viết dataset, protocol, preprocessing, split và ML.
- [ ] Trình bày ablation/metrics từ verified runs.
- [ ] Nêu giới hạn và uncertainty.
- [ ] Review nhất quán với paper.

**Acceptance criteria:** Không leakage claims sai; trích dẫn đầy đủ.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T41 — Assemble thesis và formatting

| Trường | Giá trị |
| --- | --- |
| Workstream | WS11 — Graduation Thesis |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W11 / W11 |
| Dependencies | T38,T40 |
| Required inputs | Thesis chapters |
| Expected deliverables | Thesis draft + feedback log |
| Current status | Backlog |
| Risks | R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Ghép chương, kiểm hình/bảng, citation, appendix, hướng dẫn chạy; gửi GVHD.

**Subtasks:**

- [ ] Ghép các chương và format theo trường.
- [ ] Kiểm hình/bảng/citation/appendix.
- [ ] Thêm hướng dẫn tái lập.
- [ ] Gửi GVHD, ghi feedback và vấn đề chưa xử lý.

**Acceptance criteria:** Đủ cấu trúc trường, reproducibility appendix, TBD có owner.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T42 — Demo rehearsal & fallback

| Trường | Giá trị |
| --- | --- |
| Workstream | WS12 — Final Demonstration |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W11 / W11 |
| Dependencies | T37 |
| Required inputs | Demo build |
| Expected deliverables | Rehearsal log |
| Current status | Backlog |
| Risks | R07,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Kịch bản demo, checklist kết nối, backup model/log/video nếu được phép; dry-run.

**Subtasks:**

- [ ] Soạn demo scenario và checklist thiết bị.
- [ ] Dry-run live an toàn.
- [ ] Chuẩn bị fallback replay/video được phép.
- [ ] Ghi issue và rehearsal log.

**Acceptance criteria:** Chạy hết kịch bản; fallback ghi rõ replay, không giả live.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T43 — Internal peer review paper

| Trường | Giá trị |
| --- | --- |
| Workstream | WS10 — Scientific Paper |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 10h owner + 2h support = 12 person-hours |
| Start / Due | W11 / W11 |
| Dependencies | T39 |
| Required inputs | Manuscript draft |
| Expected deliverables | Gate 7 review log |
| Current status | Backlog |
| Risks | R08,R10 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** A review Methods/hardware; B xử lý citation, claims, scope, journal format; xin GVHD.

**Subtasks:**

- [ ] Review chéo Methods/hardware/ML/claims.
- [ ] Kiểm citations, figures, ethics và scope.
- [ ] Lập issue/disposition log.
- [ ] Xin feedback GVHD, gate 7 khi đủ.

**Acceptance criteria:** Major issues có disposition; GVHD feedback ghi trạng thái.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T44 — Thesis scientific audit

| Trường | Giá trị |
| --- | --- |
| Workstream | WS11 — Graduation Thesis |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W11 / W11 |
| Dependencies | T41 |
| Required inputs | Thesis draft, results registry |
| Expected deliverables | Thesis audit checklist |
| Current status | Backlog |
| Risks | R06,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Review mọi bảng/số/claim, kiểm consistency, trích dẫn và reproducibility; log lỗi.

**Subtasks:**

- [ ] Đối chiếu mọi bảng/số/claim với evidence.
- [ ] Kiểm nhất quán manuscript/thesis và citations.
- [ ] Audit reproducibility/limitations.
- [ ] Log và xử lý major issues.

**Acceptance criteria:** Không số liệu không nguồn; major issues sửa hoặc ghi rõ.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T45 — Finalize thesis & Gate 8

| Trường | Giá trị |
| --- | --- |
| Workstream | WS11 — Graduation Thesis |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W12 / W12 |
| Dependencies | T44,T42 |
| Required inputs | Thesis audit, rehearsal |
| Expected deliverables | Defense-ready package |
| Current status | Backlog |
| Risks | R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Xử lý feedback, đóng gói thesis/code/data được phép, kiểm deadline trường.

**Subtasks:**

- [ ] Sửa feedback thesis và hoàn thiện appendix.
- [ ] Đóng gói code/data được phép và hướng dẫn.
- [ ] Đối chiếu deadline/format trường.
- [ ] Xin sign-off G8.

**Acceptance criteria:** GVHD/nhà trường xác nhận theo yêu cầu; chưa duyệt không Done.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T46 — Final demonstration

| Trường | Giá trị |
| --- | --- |
| Workstream | WS12 — Final Demonstration |
| Responsible / Supporting | Member A / Member B |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W12 / W12 |
| Dependencies | T45,T37 |
| Required inputs | Defense package, demo build |
| Expected deliverables | Final demo evidence |
| Current status | Backlog |
| Risks | R07,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Chạy rehearsal cuối và demo theo lịch; lưu evidence và issue log; chuẩn bị offline fallback.

**Subtasks:**

- [ ] Chạy kiểm tra cuối và demo theo lịch.
- [ ] Ghi điều kiện, evidence và issue.
- [ ] Dùng fallback nếu cần và công bố rõ.
- [ ] Bàn giao demo package.

**Acceptance criteria:** Pass checklist demo thực tế; fallback không giả là live.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T47 — Manuscript revision & submission plan

| Trường | Giá trị |
| --- | --- |
| Workstream | WS10 — Scientific Paper |
| Responsible / Supporting | Member B / Member A |
| Priority | High |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W12 / W12 |
| Dependencies | T43 |
| Required inputs | Review log |
| Expected deliverables | Manuscript v1 + next steps |
| Current status | Backlog |
| Risks | R10 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Sửa review, kiểm authorship, ethics/data statement, journal scope, phí, quyền dữ liệu.

**Subtasks:**

- [ ] Sửa manuscript theo review.
- [ ] Kiểm authorship, ethics, data statement, quyền/phí/scope.
- [ ] Lập kế hoạch submission.
- [ ] Chỉ submit khi có đồng thuận.

**Acceptance criteria:** Chỉ submit khi GVHD/đồng tác giả đồng ý; không bắt buộc trong 12 tuần.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

### T48 — Defense Q&A và handover

| Trường | Giá trị |
| --- | --- |
| Workstream | WS12 — Final Demonstration |
| Responsible / Supporting | Member B / Member A |
| Priority | Critical |
| Estimated effort | 8h owner + 2h support = 10 person-hours |
| Start / Due | W12 / W12 |
| Dependencies | T44,T42 |
| Required inputs | Thesis audit, demo log |
| Expected deliverables | Slide + Q&A + handoff |
| Current status | Backlog |
| Risks | R11,R12 |
| Notes | Kế hoạch đề xuất; effort chủ động, không tính thời gian chờ. |

**Detailed description:** Soạn slide kết quả, giới hạn, Q&A; rerun từ clean env; cùng A rehearsal.

**Subtasks:**

- [ ] Soạn slides với verified figures, Q&A và limitations.
- [ ] Cả hai giải thích split, safety, pipeline.
- [ ] Rerun clean env, rehearsal và handoff.
- [ ] Lưu evidence.

**Acceptance criteria:** Cả hai giải thích pipeline, split, safety, limitations; evidence path.

**Evidence/actual:** TBD · actual owner/support hours: TBD · actual finish: TBD · reviewer/sign-off: TBD.

# D. 12-Week Roadmap

Kế hoạch theo tuần tương đối, mỗi sprint có 4 task. Có thể triển khai bản nháp thesis/methods và software scaffold sớm nhưng không thay thứ tự nghiệm thu. Timeline chỉ khả thi nếu G0/G2/G3 đúng hạn và target dataset phù hợp nguồn lực.

| Week | Objective | Member A tasks | Member B tasks | Plan A/B |
| --- | --- | --- | --- | --- |
| W1 | Kickoff, inventory, repo và search protocol | T03 Inventory và compatibility; T04 Repo và acquisition scaffold | T01 Kickoff và charter; T02 Search protocol | 22/22h |
| W2 | Compatibility, bench và research direction | T05 Thiết kế an toàn & bench setup; T06 Bench 1 kênh và 3 kênh | T07 Screening và gap map; T08 Research direction approval | 22/22h |
| W3 | Firmware/logger, G2, G0 | T09 Firmware 3 kênh; T11 Acquisition validation | T10 Python logger và fault tests; T12 Pilot protocol & Gate 0 | 22/22h |
| W4 | First recording, pilot và freeze protocol | T13 First valid recording và pilot; T14 Raspberry Pi scaffold | T15 Pilot QC và separability; T16 Freeze main protocol | 22/22h |
| W5 | Main collection 1 + preprocessing spec | T17 Main collection batch 1; T18 QC tooling và backup | T19 Điều phối participant/trial batch 1; T20 Thiết kế preprocessing | 22/22h |
| W6 | Main collection 2, QC/split freeze | T21 Main collection batch 2; T22 Implement preprocessing core | T23 Dataset QC, freeze & grouped split; T24 Paper outline và Methods skeleton | 22/22h |
| W7 | Features, baseline tái lập | T25 Feature extraction & tests; T27 Model interface & export test | T26 Baseline SVM/RF; T28 Baseline reproducibility audit | 22/22h |
| W8 | Ablation/tuning, lock model, replay | T29 Channel ablation train/val; T30 Streaming inference replay | T31 Model tuning trên train/val; T32 Lock analysis & model | 22/22h |
| W9 | Held-out evaluation và Pi benchmark | T33 Pi live integration; T35 Benchmark end-to-end | T34 Held-out evaluation; T36 Independent evaluation audit | 22/22h |
| W10 | Live reliability, paper và thesis chapters | T37 Reliability & Gate 6; T38 Thesis hardware & implementation | T39 Paper draft đầy đủ; T40 Thesis ML & Results | 22/22h |
| W11 | Internal review, thesis audit, rehearsal | T41 Assemble thesis và formatting; T42 Demo rehearsal & fallback | T43 Internal peer review paper; T44 Thesis scientific audit | 22/22h |
| W12 | Thesis, demo, handover và manuscript revision | T45 Finalize thesis & Gate 8; T46 Final demonstration | T47 Manuscript revision & submission plan; T48 Defense Q&A và handover | 20/20h |

## D.1. Gantt (theo tuần có task, không hàm ý làm liên tục)

| WS | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WS1 Research Direction | ● | ● | · | · | · | · | · | · | · | · | · | · |
| WS2 Literature Review | ● | ● | · | · | · | · | · | · | · | · | · | · |
| WS3 Hardware Design | ● | ● | · | · | · | · | · | · | · | · | · | · |
| WS4 Data Acquisition | ● | · | ● | · | ● | · | · | · | · | · | · | · |
| WS5 Dataset Collection | · | · | ● | ● | ● | ● | · | · | · | · | · | · |
| WS6 Signal Processing | · | · | · | · | ● | ● | ● | · | · | · | · | · |
| WS7 Machine Learning | · | · | · | · | · | · | ● | ● | · | · | · | · |
| WS8 Experimental Evaluation | · | · | · | · | · | · | · | ● | ● | · | · | · |
| WS9 Real-Time Deployment | · | · | · | ● | · | · | ● | ● | ● | ● | · | · |
| WS10 Scientific Paper | · | · | · | · | · | ● | · | · | · | ● | ● | ● |
| WS11 Graduation Thesis | · | · | · | · | · | · | · | · | · | ● | ● | ● |
| WS12 Final Demonstration | · | · | · | · | · | · | · | · | · | · | ● | ● |

## D.2. Parallel work và handoff

W1–2: hardware và literature chạy song song; T08 cần T06 và T07. W3: firmware và logger độc lập theo schema T04, sau đó T11 tích hợp; hồ sơ safety/ethics T12 song song. W4: Pi scaffold T14 không cần pilot, nhưng T15/T16 phải sau pilot T13. W5–6: A vận hành collection/QC tooling; B điều phối và thiết kế preprocessing, sau đó dataset freeze. W7: feature T25 bàn giao sớm cho baseline T26; export harness T27 song song khi feature contract ổn định. W8: ablation T29 và tuning T31 song song, replay T30 độc lập với chọn model; T32 khóa cả hai. W9: live integration/benchmark và held-out evaluation/audit song song. W10–12: viết paper và thesis song song với reliability/rehearsal, sau đó review chéo và đóng gói.

# E. Milestone Schedule

Tất cả 15 milestone Pending. Evidence, actual week và approver để trống đến khi review thật. Milestone cùng tuần có thể song song khi độc lập, không được coi kết thúc cùng ngày.

| ID | Week | Milestone | Dependency | Owner | Acceptance | Status |
| --- | --- | --- | --- | --- | --- | --- |
| M01 | W1 | Kickoff | T01,T03,T04 | A+B | Charter, inventory, repo; capacity được xác nhận | Pending |
| M02 | W2 | Research direction / G1 | T08 | B | GVHD duyệt RQ, scope, gap map; không claim novelty chưa chứng minh | Pending |
| M03 | W3 | Hardware/acquisition / G2 | T11 | A | Bench log đạt ngưỡng đã duyệt; mode, fs, loss, skew rõ | Pending |
| M04 | W3 | Safety & ethics / G0 | T12 | B | Safety reviewer và phê duyệt/consent theo yêu cầu; cấm đo người nếu thiếu | Pending |
| M05 | W4 | First valid sEMG recording | T13 | A | Raw recording hợp lệ QC, manifest, G0 và G2 pass | Pending |
| M06 | W4 | Pilot complete / G3 | T15,T16 | B | Protocol chính được duyệt, QC và split design khóa trước main | Pending |
| M07 | W6 | Main dataset frozen | T21,T23 | B | Raw hash, manifest, group split và exclusions; target thực báo cáo | Pending |
| M08 | W7 | Baseline / G4 | T28 | B | Independent rerun và leakage audit pass | Pending |
| M09 | W8 | Analysis/model lock | T32 | B | Model/config hash, test plan và threshold khóa | Pending |
| M10 | W9 | Experimental evaluation / G5 | T36 | B | Metrics traceable, audit pass, limits rõ | Pending |
| M11 | W10 | Real-time Pi / G6 | T37 | A | Live demo và benchmark theo ngưỡng đã duyệt | Pending |
| M12 | W10 | Paper draft | T39 | B | Full draft có claims-evidence mapping | Pending |
| M13 | W11 | Paper internal review / G7 | T43 | B | Review chéo có disposition; feedback GVHD | Pending |
| M14 | W12 | Thesis ready / G8 | T45 | A | Thesis và defense package được duyệt theo yêu cầu | Pending |
| M15 | W12 | Final demonstration | T46,T48 | A | Demo thực, rehearsal, Q&A, fallback được phân biệt | Pending |

# F. Dependency Matrix

## F.1. Dependency cấp workstream

```mermaid
flowchart TD
  W2[WS2 Literature] --> W1[WS1 Direction]
  W3[WS3 Hardware] --> W4[WS4 Acquisition]
  W1 --> G0[G0 Safety and ethics]
  W4 --> G2[G2 Bench acquisition]
  G0 --> W5[WS5 Pilot and dataset]
  G2 --> W5
  W5 --> W6[WS6 Processing]
  W6 --> W7[WS7 ML]
  W7 --> W8[WS8 Evaluation]
  W7 --> W9[WS9 Deployment]
  W8 --> W10[WS10 Paper]
  W8 --> W11[WS11 Thesis]
  W9 --> W11
  W9 --> W12[WS12 Demonstration]
  W11 --> W12
```

## F.2. Dependency edge list (69 quan hệ, từ Excel)

Mỗi quan hệ là finish-to-start. Bảng edge list là biểu diễn thưa của ma trận phụ thuộc: một hàng cho mỗi cặp predecessor/successor, dễ lọc hơn ma trận 48 × 48. Same-week nghĩa là phải sắp thứ tự handoff trong sprint, không phải chạy đồng thời nếu chưa đủ đầu vào.

| Pred | Predecessor task | Succ | Successor task | Pred week | Succ week | Relation | Scheduling note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | Kickoff và charter | T02 | Search protocol | 1 | 1 | Finish-to-start | Same week: sequence inside sprint |
| T03 | Inventory và compatibility | T04 | Repo và acquisition scaffold | 1 | 1 | Finish-to-start | Same week: sequence inside sprint |
| T03 | Inventory và compatibility | T05 | Thiết kế an toàn & bench setup | 1 | 2 | Finish-to-start | Cross-week handoff |
| T05 | Thiết kế an toàn & bench setup | T06 | Bench 1 kênh và 3 kênh | 2 | 2 | Finish-to-start | Same week: sequence inside sprint |
| T02 | Search protocol | T07 | Screening và gap map | 1 | 2 | Finish-to-start | Cross-week handoff |
| T07 | Screening và gap map | T08 | Research direction approval | 2 | 2 | Finish-to-start | Same week: sequence inside sprint |
| T01 | Kickoff và charter | T08 | Research direction approval | 1 | 2 | Finish-to-start | Cross-week handoff |
| T06 | Bench 1 kênh và 3 kênh | T08 | Research direction approval | 2 | 2 | Finish-to-start | Same week: sequence inside sprint |
| T06 | Bench 1 kênh và 3 kênh | T09 | Firmware 3 kênh | 2 | 3 | Finish-to-start | Cross-week handoff |
| T04 | Repo và acquisition scaffold | T09 | Firmware 3 kênh | 1 | 3 | Finish-to-start | Cross-week handoff |
| T04 | Repo và acquisition scaffold | T10 | Python logger và fault tests | 1 | 3 | Finish-to-start | Cross-week handoff |
| T09 | Firmware 3 kênh | T11 | Acquisition validation | 3 | 3 | Finish-to-start | Same week: sequence inside sprint |
| T10 | Python logger và fault tests | T11 | Acquisition validation | 3 | 3 | Finish-to-start | Same week: sequence inside sprint |
| T08 | Research direction approval | T12 | Pilot protocol & Gate 0 | 2 | 3 | Finish-to-start | Cross-week handoff |
| T05 | Thiết kế an toàn & bench setup | T12 | Pilot protocol & Gate 0 | 2 | 3 | Finish-to-start | Cross-week handoff |
| T11 | Acquisition validation | T13 | First valid recording và pilot | 3 | 4 | Finish-to-start | Cross-week handoff |
| T12 | Pilot protocol & Gate 0 | T13 | First valid recording và pilot | 3 | 4 | Finish-to-start | Cross-week handoff |
| T04 | Repo và acquisition scaffold | T14 | Raspberry Pi scaffold | 1 | 4 | Finish-to-start | Cross-week handoff |
| T13 | First valid recording và pilot | T15 | Pilot QC và separability | 4 | 4 | Finish-to-start | Same week: sequence inside sprint |
| T15 | Pilot QC và separability | T16 | Freeze main protocol | 4 | 4 | Finish-to-start | Same week: sequence inside sprint |
| T16 | Freeze main protocol | T17 | Main collection batch 1 | 4 | 5 | Finish-to-start | Cross-week handoff |
| T11 | Acquisition validation | T18 | QC tooling và backup | 3 | 5 | Finish-to-start | Cross-week handoff |
| T04 | Repo và acquisition scaffold | T18 | QC tooling và backup | 1 | 5 | Finish-to-start | Cross-week handoff |
| T16 | Freeze main protocol | T19 | Điều phối participant/trial batch 1 | 4 | 5 | Finish-to-start | Cross-week handoff |
| T16 | Freeze main protocol | T20 | Thiết kế preprocessing | 4 | 5 | Finish-to-start | Cross-week handoff |
| T17 | Main collection batch 1 | T21 | Main collection batch 2 | 5 | 6 | Finish-to-start | Cross-week handoff |
| T19 | Điều phối participant/trial batch 1 | T21 | Main collection batch 2 | 5 | 6 | Finish-to-start | Cross-week handoff |
| T20 | Thiết kế preprocessing | T22 | Implement preprocessing core | 5 | 6 | Finish-to-start | Cross-week handoff |
| T21 | Main collection batch 2 | T23 | Dataset QC, freeze & grouped split | 6 | 6 | Finish-to-start | Same week: sequence inside sprint |
| T18 | QC tooling và backup | T23 | Dataset QC, freeze & grouped split | 5 | 6 | Finish-to-start | Cross-week handoff |
| T16 | Freeze main protocol | T24 | Paper outline và Methods skeleton | 4 | 6 | Finish-to-start | Cross-week handoff |
| T08 | Research direction approval | T24 | Paper outline và Methods skeleton | 2 | 6 | Finish-to-start | Cross-week handoff |
| T22 | Implement preprocessing core | T25 | Feature extraction & tests | 6 | 7 | Finish-to-start | Cross-week handoff |
| T23 | Dataset QC, freeze & grouped split | T25 | Feature extraction & tests | 6 | 7 | Finish-to-start | Cross-week handoff |
| T25 | Feature extraction & tests | T26 | Baseline SVM/RF | 7 | 7 | Finish-to-start | Same week: sequence inside sprint |
| T23 | Dataset QC, freeze & grouped split | T26 | Baseline SVM/RF | 6 | 7 | Finish-to-start | Cross-week handoff |
| T14 | Raspberry Pi scaffold | T27 | Model interface & export test | 4 | 7 | Finish-to-start | Cross-week handoff |
| T25 | Feature extraction & tests | T27 | Model interface & export test | 7 | 7 | Finish-to-start | Same week: sequence inside sprint |
| T26 | Baseline SVM/RF | T28 | Baseline reproducibility audit | 7 | 7 | Finish-to-start | Same week: sequence inside sprint |
| T28 | Baseline reproducibility audit | T29 | Channel ablation train/val | 7 | 8 | Finish-to-start | Cross-week handoff |
| T27 | Model interface & export test | T30 | Streaming inference replay | 7 | 8 | Finish-to-start | Cross-week handoff |
| T28 | Baseline reproducibility audit | T30 | Streaming inference replay | 7 | 8 | Finish-to-start | Cross-week handoff |
| T28 | Baseline reproducibility audit | T31 | Model tuning trên train/val | 7 | 8 | Finish-to-start | Cross-week handoff |
| T29 | Channel ablation train/val | T32 | Lock analysis & model | 8 | 8 | Finish-to-start | Same week: sequence inside sprint |
| T31 | Model tuning trên train/val | T32 | Lock analysis & model | 8 | 8 | Finish-to-start | Same week: sequence inside sprint |
| T30 | Streaming inference replay | T33 | Pi live integration | 8 | 9 | Finish-to-start | Cross-week handoff |
| T32 | Lock analysis & model | T33 | Pi live integration | 8 | 9 | Finish-to-start | Cross-week handoff |
| T32 | Lock analysis & model | T34 | Held-out evaluation | 8 | 9 | Finish-to-start | Cross-week handoff |
| T33 | Pi live integration | T35 | Benchmark end-to-end | 9 | 9 | Finish-to-start | Same week: sequence inside sprint |
| T34 | Held-out evaluation | T36 | Independent evaluation audit | 9 | 9 | Finish-to-start | Same week: sequence inside sprint |
| T35 | Benchmark end-to-end | T37 | Reliability & Gate 6 | 9 | 10 | Finish-to-start | Cross-week handoff |
| T35 | Benchmark end-to-end | T38 | Thesis hardware & implementation | 9 | 10 | Finish-to-start | Cross-week handoff |
| T36 | Independent evaluation audit | T38 | Thesis hardware & implementation | 9 | 10 | Finish-to-start | Cross-week handoff |
| T36 | Independent evaluation audit | T39 | Paper draft đầy đủ | 9 | 10 | Finish-to-start | Cross-week handoff |
| T35 | Benchmark end-to-end | T39 | Paper draft đầy đủ | 9 | 10 | Finish-to-start | Cross-week handoff |
| T24 | Paper outline và Methods skeleton | T39 | Paper draft đầy đủ | 6 | 10 | Finish-to-start | Cross-week handoff |
| T36 | Independent evaluation audit | T40 | Thesis ML & Results | 9 | 10 | Finish-to-start | Cross-week handoff |
| T38 | Thesis hardware & implementation | T41 | Assemble thesis và formatting | 10 | 11 | Finish-to-start | Cross-week handoff |
| T40 | Thesis ML & Results | T41 | Assemble thesis và formatting | 10 | 11 | Finish-to-start | Cross-week handoff |
| T37 | Reliability & Gate 6 | T42 | Demo rehearsal & fallback | 10 | 11 | Finish-to-start | Cross-week handoff |
| T39 | Paper draft đầy đủ | T43 | Internal peer review paper | 10 | 11 | Finish-to-start | Cross-week handoff |
| T41 | Assemble thesis và formatting | T44 | Thesis scientific audit | 11 | 11 | Finish-to-start | Same week: sequence inside sprint |
| T44 | Thesis scientific audit | T45 | Finalize thesis & Gate 8 | 11 | 12 | Finish-to-start | Cross-week handoff |
| T42 | Demo rehearsal & fallback | T45 | Finalize thesis & Gate 8 | 11 | 12 | Finish-to-start | Cross-week handoff |
| T45 | Finalize thesis & Gate 8 | T46 | Final demonstration | 12 | 12 | Finish-to-start | Same week: sequence inside sprint |
| T37 | Reliability & Gate 6 | T46 | Final demonstration | 10 | 12 | Finish-to-start | Cross-week handoff |
| T43 | Internal peer review paper | T47 | Manuscript revision & submission plan | 11 | 12 | Finish-to-start | Cross-week handoff |
| T44 | Thesis scientific audit | T48 | Defense Q&A và handover | 11 | 12 | Finish-to-start | Cross-week handoff |
| T42 | Demo rehearsal & fallback | T48 | Defense Q&A và handover | 11 | 12 | Finish-to-start | Cross-week handoff |

# G. Critical Path Analysis

## G.1. Chuỗi chi phối tiến độ (gate-based)

1. W1–2: inventory/compatibility → bench → research direction approved (G1).
2. W3: firmware/logger → G2; safety/ethics G0 chạy song song. Cả hai pass mới thu người.
3. W4: T13 → T15 → T16 (G3). Pilot fail làm trễ toàn bộ main study.
4. W5–6: T17/T19 → T21 → T23; T18 QC cũng phải xong. Dataset freeze trước windowing/training.
5. W7: T25 → T26 → T28 (G4).
6. W8: T29/T31 → T32 (model/analysis lock).
7. W9–10: T34 → T36 (G5) và T33 → T35 → T37 (G6), hai nhánh hội tụ ở thesis/demo.
8. W11–12: T41 → T44, T42 → T45 (G8) → T46; T48 hoàn thiện Q&A và handover.

Critical path trên là dự kiến theo milestone, không phải CPM đã resource-level theo ngày. Giờ effort không phải elapsed duration; chưa có lịch approval/recruitment, capacity thật hoặc calendar defense, vì vậy không công bố float/ES/EF/LS/LF như kết quả chính xác. Sau khi có dữ kiện, quy đổi mỗi task thành thời lượng theo lịch làm thật, cộng thời gian chờ riêng, bổ sung dependency bên ngoài; chạy forward/backward pass, tính total float = LS − ES, kiểm tra xung đột owner/support rồi resource-level lại. Khi task trễ, kiểm successor trực tiếp và toàn bộ nhánh downstream, không chỉ nhìn priority Critical.

## G.2. Handoff cần điều phối đặc biệt

- W3: T09 và T10 phải có output đủ sớm để T11 đo bench; T12 phải theo tiến độ approval thực tế.
- W4: T13 → T15 → T16 có ba bước cùng tuần; A/B phải chốt lịch pilot sớm và thời gian review thật.
- W6: T21 → T23, W7: T25 → T26 → T28, W8: T29/T31 → T32, W11: T41 → T44 đều là các chuỗi cùng tuần dễ gây bottleneck.
- W12: T45 → T46; T48 không được khai báo là predecessor trực tiếp của T46 trong Excel v1.1. Đề xuất xếp T48 (slides/Q&A) đủ sớm trước demo bảo vệ, và xác nhận bổ sung dependency nếu lịch yêu cầu. Đây là đề xuất điều phối, chưa sửa workbook.
- T11/G2 và T12/G0 là hai hard prerequisites của T13; nếu điều kiện đo người thay đổi phải kiểm lại phê duyệt, kể cả live demo.

## G.3. Buffer và scope reduction

Reserve dự kiến 3h/người ở W1–11, 5h/người W12; đây là giờ dự phòng, không tự động bù được nhiều tuần chờ approval. Cắt GUI, DL nâng cao, search hyperparameter quá lớn, cross-subject/cross-session mở rộng không khả thi, submission trước bảo vệ; không cắt safety, QC, leakage audit, kết quả trung thực hoặc gate bắt buộc. Nếu G0 trễ: dùng thời gian cho synthetic replay, unit test, literature/thesis methods; không gắn người. Nếu cần dùng public dataset hợp lệ, xin duyệt phương án mới, tách rõ dữ liệu công khai với dữ liệu thu bằng MyoWare và không coi thay thế tự động cho demo live.

# H. Risk Register

## H.1. Phương pháp

Probability và Impact định tính, không phải xác suất thống kê. Top 10 ưu tiên ban đầu: R01–R09 và R12; R10 (paper rejection) và R11 (member unavailability) vẫn theo dõi. Review ngay khi early warning xuất hiện; mỗi risk có owner, mitigation, contingency, status. Nếu risk liên quan an toàn/đạo đức phát sinh, dừng hoạt động bị ảnh hưởng, báo GVHD/safety reviewer, không chờ sprint review.

| ID | Risk | Probability | Impact | Owner | Status |
| --- | --- | --- | --- | --- | --- |
| R01 | Hardware incompatibility | Medium | Critical | A | Open |
| R02 | Sensor signal quality | High | Critical | A | Open |
| R03 | Limited electrodes | High | High | A | Open |
| R04 | Insufficient participants | High | High | B | Open |
| R05 | Low model accuracy | Medium | High | B | Open |
| R06 | Data leakage | Medium | Critical | B | Open |
| R07 | Pi performance | Medium | High | A | Open |
| R08 | Weak novelty | High | High | B | Open |
| R09 | Delayed collection / approvals | High | Critical | B | Open |
| R10 | Paper rejection | Medium | Medium | B | Open |
| R11 | Member unavailability | Medium | High | A | Open |
| R12 | Insufficient time before defense | High | Critical | A | Open |

### R01 — Hardware incompatibility

- Probability: Medium | Impact: Critical | Owner: Member A | Status: Open.
- Early warning: Sai revision/pinout; rail hoặc mode không như dự kiến.
- Prevention: Đối chiếu datasheet, bench từng kênh, review nguồn/cách ly.
- Contingency: Dừng nối người; thay cấu hình hoặc linh kiện đã kiểm chứng; rebaseline.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R02 — Sensor signal quality

- Probability: High | Impact: Critical | Owner: Member A | Status: Open.
- Early warning: Saturation, drift, missing, nhiễu; pilot QC fail.
- Prevention: Chốt placement, test rail/skew/fs, QC và nghỉ phù hợp.
- Contingency: Điều chỉnh setup sau review; pilot lại; loại trial theo tiêu chí.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R03 — Limited electrodes

- Probability: High | Impact: High | Owner: Member A | Status: Open.
- Early warning: BOM dự kiến vượt 30; tồn kho không đủ session.
- Prevention: Tính tiêu hao theo hướng dẫn; reserve, đặt bổ sung sớm.
- Contingency: Giảm session/gesture có phê duyệt trước main hoặc mua thêm; không tái sử dụng sai.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R04 — Insufficient participants

- Probability: High | Impact: High | Owner: Member B | Status: Open.
- Early warning: Lịch tuyển không đạt target đã duyệt.
- Prevention: Kế hoạch recruitment/consent hợp lệ; target khả thi.
- Contingency: Thu hẹp claim within-subject/session; không suy rộng quần thể; sửa protocol.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R05 — Low model accuracy

- Probability: Medium | Impact: High | Owner: Member B | Status: Open.
- Early warning: Train/val macro-F1 thấp, class confusion.
- Prevention: Pilot separability; grouped CV, baseline đơn giản.
- Contingency: Phân tích lỗi; giảm gesture nếu trước freeze và duyệt; báo kết quả âm trung thực.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R06 — Data leakage

- Probability: Medium | Impact: Critical | Owner: Member B | Status: Open.
- Early warning: Window overlap giữa split; scaler fit toàn bộ; test bị truy cập.
- Prevention: Split nhóm trước window; pipeline fit trong folds; audit độc lập.
- Contingency: Invalidate run, rebuild split; nếu test đã dùng thì cần test độc lập mới hoặc ghi exploratory.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R07 — Pi performance

- Probability: Medium | Impact: High | Owner: Member A | Status: Open.
- Early warning: Queue tăng, drop frame, p95 vượt ngưỡng.
- Prevention: Replay parity, benchmark sớm, causal pipeline nhẹ.
- Contingency: Giảm chi phí runtime/stride theo tiêu chí; nếu đổi model cần evaluation mới; replay fallback.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R08 — Weak novelty

- Probability: High | Impact: High | Owner: Member B | Status: Open.
- Early warning: Gap map có nghiên cứu gần giống, claims thiếu nguồn.
- Prevention: Search protocol, so sánh literature, GVHD review.
- Contingency: Chuyển sang đóng góp thực nghiệm/replication minh bạch; không claim first.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R09 — Delayed collection / approvals

- Probability: High | Impact: Critical | Owner: Member B | Status: Open.
- Early warning: G0 chưa duyệt W3; pilot fail W4; lịch đo trễ.
- Prevention: Nộp hồ sơ sớm, inventory, pilot và QC từng batch.
- Contingency: Không đo người khi chưa duyệt; lùi deadline, thu hẹp scope có duyệt; public dataset nếu license/protocol hợp lệ.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R10 — Paper rejection

- Probability: Medium | Impact: Medium | Owner: Member B | Status: Open.
- Early warning: Journal scope lệch, reviewer nội bộ major issues.
- Prevention: Scope check, checklist reporting, claims traceable.
- Contingency: Sửa manuscript hoặc chọn venue phù hợp; không ảnh hưởng điều kiện tốt nghiệp.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R11 — Member unavailability

- Probability: Medium | Impact: High | Owner: Member A | Status: Open.
- Early warning: Capacity dưới kế hoạch; task không có reviewer.
- Prevention: Cross-training, README, 2h support/task, weekly capacity check.
- Contingency: Đổi owner, giảm scope tùy chọn, xin GVHD rebaseline; không bỏ gate.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### R12 — Insufficient time before defense

- Probability: High | Impact: Critical | Owner: Member A | Status: Open.
- Early warning: Critical task trễ, gate không pass; deadline trường sớm hơn.
- Prevention: Review hằng tuần, reserve 3h/người/tuần nếu capacity 25h.
- Contingency: Ưu tiên luận văn/demo có kiểm chứng; hoãn submission/DL/GUI; báo GVHD.
- Review/decision: TBD (ghi ngày/tuần, evidence, action ID, người duyệt).

### Rủi ro an toàn/đạo đức (hard stop xuyên suốt R01/R09)

Không thêm mã risk vào Excel v1.1 trong tài liệu này. Nếu phát hiện nguồn/cách ly chưa xác minh, thiếu approval/consent hoặc người tham gia khó chịu: dừng đo, xử lý theo yêu cầu của reviewer/trường, log sự cố và review lại G0. Không dùng thiết bị để chẩn đoán. Đây là điều kiện bắt buộc, không đánh đổi theo điểm probability × impact.

# I. Weekly Sprint Planning

## I.1. Sprint operating cadence

Đầu tuần 30 phút: capacity, task Ready, dependencies, deliverables. Daily check-in 5–10 phút: hôm qua, hôm nay, blocker. Giữa tuần 20 phút: review Critical task và handoff. Cuối tuần 30 phút review evidence + 15 phút retrospective; GVHD theo lịch. Review kỹ thuật lấy từ support effort khi phù hợp; họp và quản lý phát sinh dùng reserve, ghi actual nếu thực sự làm việc. Mỗi người nên tối đa một task chính In Progress; khi blocked, ghi rõ owner xử lý và chuyển sang task độc lập Ready, không bỏ gate.

## I.2. Chi tiết sprint 1–12

### Week 1 — Kickoff, inventory, repo và search protocol

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T03 — Inventory và compatibility (10h owner); review B.
- T04 — Repo và acquisition scaffold (8h owner); review B.

**Member B:**

- T01 — Kickoff và charter (6h owner); review A.
- T02 — Search protocol (12h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T01 | Charter + capacity | Hai thành viên xác nhận; TBD có owner và ngày review |
| T02 | Search log + criteria | Query tái lập; không gọi review systematic nếu chưa đủ quy trình |
| T03 | Compatibility matrix + BOM | Ảnh/mã revision, nguồn tài liệu, điểm chưa xác minh; chưa nối người |
| T04 | Repo + schema + mock | Cả hai clone chạy test; mock được đánh dấu synthetic |

**Technical review:** Review pinout, schema, clone/test.

**Research progress review:** Review RQ, search criteria, capacity.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Compatibility, bench và research direction.

### Week 2 — Compatibility, bench và research direction

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T05 — Thiết kế an toàn & bench setup (10h owner); review B.
- T06 — Bench 1 kênh và 3 kênh (8h owner); review B.

**Member B:**

- T07 — Screening và gap map (12h owner); review A.
- T08 — Research direction approval (6h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T05 | Safety checklist + bench plan | Có kết luận bench và đường phê duyệt người; chưa đo nếu thiếu duyệt |
| T06 | Bench log + D02 proposal | Log điều kiện, lỗi, mode phù hợp; không diễn giải synthetic như sEMG |
| T07 | Literature matrix | Quy trình lọc có số lượng, lý do loại; claims có nguồn |
| T08 | D01 + Gate 1 | GVHD duyệt hoặc ghi blocker, không tuyên bố novelty khi chưa đủ bằng chứng |

**Technical review:** Review bench log và safety gaps.

**Research progress review:** Review gap map/GVHD scope.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Firmware/logger, G2, G0.

### Week 3 — Firmware/logger, G2, G0

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T09 — Firmware 3 kênh (10h owner); review B.
- T11 — Acquisition validation (8h owner); review B.

**Member B:**

- T10 — Python logger và fault tests (8h owner); review A.
- T12 — Pilot protocol & Gate 0 (10h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T09 | Firmware + tests | Compile, frame đúng, sequence tăng; đo actual fs chứ không giả định |
| T10 | Logger + automated tests | Test normal/corrupt/gap/reset; log lỗi, không silently drop |
| T11 | Gate 2 evidence | Log bench pass ngưỡng đã duyệt hoặc Blocked; G2 không thay G0 |
| T12 | Pilot protocol + approval refs | Chỉ đo người khi G0 được phê duyệt và G2 pass; chưa duyệt thì Blocked |

**Technical review:** Review fs/loss/skew, fault tests.

**Research progress review:** Review ethics/consent & pilot protocol.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** First recording, pilot và freeze protocol.

### Week 4 — First recording, pilot và freeze protocol

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T13 — First valid recording và pilot (10h owner); review B.
- T14 — Raspberry Pi scaffold (8h owner); review B.

**Member B:**

- T15 — Pilot QC và separability (10h owner); review A.
- T16 — Freeze main protocol (8h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T13 | Pilot raw + manifest | QC mẫu hợp lệ theo ngưỡng; không tái sử dụng điện cực trái hướng dẫn |
| T14 | Pi env + replay skeleton | Setup reproducible; replay mock chạy, ghi version |
| T15 | Pilot QC report | Có lý do loại, phân tích giới hạn; đề xuất sửa protocol |
| T16 | Gate 3 + protocol version | GVHD duyệt; tiêu chí/split design khóa trước main; đủ điện cực và lịch |

**Technical review:** Review pilot QC + Pi env.

**Research progress review:** Review separability and protocol freeze.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Main collection 1 + preprocessing spec.

### Week 5 — Main collection 1 + preprocessing spec

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T17 — Main collection batch 1 (12h owner); review B.
- T18 — QC tooling và backup (6h owner); review B.

**Member B:**

- T19 — Điều phối participant/trial batch 1 (10h owner); review A.
- T20 — Thiết kế preprocessing (8h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T17 | Raw batch 1 | Manifest đủ, hash, consent refs, lỗi được ghi |
| T18 | QC CLI + restore test | Checker phát hiện lỗi test; dữ liệu gốc không sửa |
| T19 | Session log + QC batch 1 | Không PII trong repo; log deviation và lý do loại |
| T20 | Pipeline spec | Thông số có căn cứ; scaler fit train; split trước window |

**Technical review:** Review session QC + checker.

**Research progress review:** Review target/recruitment deviations.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Main collection 2, QC/split freeze.

### Week 6 — Main collection 2, QC/split freeze

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T21 — Main collection batch 2 (12h owner); review B.
- T22 — Implement preprocessing core (6h owner); review B.

**Member B:**

- T23 — Dataset QC, freeze & grouped split (12h owner); review A.
- T24 — Paper outline và Methods skeleton (6h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T21 | Raw batch 2 + manifest | Số trial hợp lệ đối chiếu target; mọi deviation có log |
| T22 | Preprocessing module | Unit tests, shape và edge cases đúng; replay policy rõ |
| T23 | Dataset v1 + split manifest | Không overlap nhóm; test khóa; số subject/session/trial báo cáo thật |
| T24 | Outline + Methods draft | Mỗi claim có evidence hoặc TBD, không bịa số |

**Technical review:** Review dataset hash, split, unit tests.

**Research progress review:** Review group split & Methods outline.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Features, baseline tái lập.

### Week 7 — Features, baseline tái lập

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T25 — Feature extraction & tests (10h owner); review B.
- T27 — Model interface & export test (8h owner); review B.

**Member B:**

- T26 — Baseline SVM/RF (12h owner); review A.
- T28 — Baseline reproducibility audit (6h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T25 | Feature module + test fixtures | Golden vectors pass; no test access; units và window rõ |
| T26 | Baseline runs | Rerun độc lập cho kết quả trong tolerance duyệt; cùng split |
| T27 | Export/load harness | Feature order/version kiểm tra; reject incompatible model |
| T28 | Gate 4 evidence | Baseline tái lập; không sử dụng held-out test |

**Technical review:** Review feature golden vectors, rerun.

**Research progress review:** Review CV/fold isolation.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Ablation/tuning, lock model, replay.

### Week 8 — Ablation/tuning, lock model, replay

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T29 — Channel ablation train/val (10h owner); review B.
- T30 — Streaming inference replay (8h owner); review B.

**Member B:**

- T31 — Model tuning trên train/val (12h owner); review A.
- T32 — Lock analysis & model (6h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T29 | Ablation validation runs | So sánh công bằng; không dùng test để chọn subset/model |
| T30 | Replay inference | Output parity với offline causal pipeline trong tolerance |
| T31 | Tuning registry | Tất cả fit/selection trong training folds; test nguyên khóa |
| T32 | Frozen evaluation plan + model | Hash model/config/split; không chỉnh sau test để tối ưu số |

**Technical review:** Review replay parity, config hash.

**Research progress review:** Review selection policy & frozen test plan.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Held-out evaluation và Pi benchmark.

### Week 9 — Held-out evaluation và Pi benchmark

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T33 — Pi live integration (10h owner); review B.
- T35 — Benchmark end-to-end (8h owner); review B.

**Member B:**

- T34 — Held-out evaluation (12h owner); review A.
- T36 — Independent evaluation audit (6h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T33 | Live prototype | Replay parity, xử lý disconnect; đo người chỉ G0 và protocol hợp lệ |
| T34 | Evaluation runs + figures | Không tuning từ test; ghi limitations, failed runs và group counts |
| T35 | Benchmark log | p50/p95 và điều kiện đo; tách cue/onset, không cộng trùng |
| T36 | Gate 5 evidence | Kết quả traceable, phạm vi suy rộng đúng; lỗi nghiêm trọng Blocked |

**Technical review:** Review benchmark, independent audit.

**Research progress review:** Review test results and limits.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Live reliability, paper và thesis chapters.

### Week 10 — Live reliability, paper và thesis chapters

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T37 — Reliability & Gate 6 (10h owner); review B.
- T38 — Thesis hardware & implementation (8h owner); review B.

**Member B:**

- T39 — Paper draft đầy đủ (12h owner); review A.
- T40 — Thesis ML & Results (6h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T37 | Gate 6 report + demo build | Đạt ngưỡng đã duyệt; nếu fail báo rõ, replay fallback riêng |
| T38 | Thesis technical chapters | Sơ đồ khớp build; số liệu truy được log, phân biệt mock/live |
| T39 | Manuscript v0.1 | Không overclaim; số liệu traceable; không cam kết acceptance |
| T40 | Thesis research chapters | Không leakage claims sai; trích dẫn đầy đủ |

**Technical review:** Review reliability + recovery.

**Research progress review:** Review claims-evidence & manuscript.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Internal review, thesis audit, rehearsal.

### Week 11 — Internal review, thesis audit, rehearsal

**Capacity baseline:** 22h A + 22h B (gồm support); dự phòng 3h mỗi người nếu capacity 25h.

**Member A:**
- T41 — Assemble thesis và formatting (10h owner); review B.
- T42 — Demo rehearsal & fallback (8h owner); review B.

**Member B:**

- T43 — Internal peer review paper (10h owner); review A.
- T44 — Thesis scientific audit (8h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T41 | Thesis draft + feedback log | Đủ cấu trúc trường, reproducibility appendix, TBD có owner |
| T42 | Rehearsal log | Chạy hết kịch bản; fallback ghi rõ replay, không giả live |
| T43 | Gate 7 review log | Major issues có disposition; GVHD feedback ghi trạng thái |
| T44 | Thesis audit checklist | Không số liệu không nguồn; major issues sửa hoặc ghi rõ |

**Technical review:** Review demo dry-run, thesis implementation.

**Research progress review:** Review citations, thesis/peer review.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Thesis, demo, handover và manuscript revision.

### Week 12 — Thesis, demo, handover và manuscript revision

**Capacity baseline:** 20h A + 20h B (gồm support); dự phòng 5h mỗi người nếu capacity 25h.

**Member A:**
- T45 — Finalize thesis & Gate 8 (8h owner); review B.
- T46 — Final demonstration (8h owner); review B.

**Member B:**

- T47 — Manuscript revision & submission plan (8h owner); review A.
- T48 — Defense Q&A và handover (8h owner); review A.

**Expected deliverables / acceptance:**

| Task | Deliverable | Acceptance |
| --- | --- | --- |
| T45 | Defense-ready package | GVHD/nhà trường xác nhận theo yêu cầu; chưa duyệt không Done |
| T46 | Final demo evidence | Pass checklist demo thực tế; fallback không giả là live |
| T47 | Manuscript v1 + next steps | Chỉ submit khi GVHD/đồng tác giả đồng ý; không bắt buộc trong 12 tuần |
| T48 | Slide + Q&A + handoff | Cả hai giải thích pipeline, split, safety, limitations; evidence path |

**Technical review:** Review final build, backup and defense package.

**Research progress review:** Review authorship, readiness and unresolved claims.

**Sprint acceptance:** Tất cả task Done có evidence + reviewer; gate của tuần pass hoặc ghi blocker. Kiểm actual effort, late tasks, blocker và risk register. Nếu fail, ghi action/owner/revised due, không tự đánh dấu Done.

**Next-week planning:** Closeout, journal decision, handover.

# J. Acceptance Criteria & Status Workflow

## J.1. Definition of Ready (DoR)

- [ ] Mô tả task rõ, có owner/support và priority.
- [ ] Dependency đã được nghiệm thu hoặc điều kiện cụ thể đã đáp ứng.
- [ ] Required inputs, môi trường, quyền truy cập, phê duyệt có đủ.
- [ ] Effort, deadline và capacity thống nhất.
- [ ] Deliverable, acceptance test và evidence path dự kiến rõ.
- [ ] Rủi ro, stopping conditions và reviewer được xác định.

## J.2. Definition of Done (DoD)

- [ ] Deliverable đủ và đúng phiên bản; acceptance criteria đã kiểm.
- [ ] Có link/path, commit/run ID, actual hours, finish week.
- [ ] Reviewer khác owner kiểm bằng chứng và ghi sign-off.
- [ ] Lỗi nghiêm trọng được xử lý; deviation/limitations có log.
- [ ] Tracker, Results Log, decision/protocol liên quan cập nhật.
- [ ] Gate/approval bắt buộc đã có (nếu task liên quan).

## J.3. Status workflow

```mermaid
flowchart LR
 B[Backlog] --> R[Ready] --> I[In Progress] --> V[In Review] --> D[Done]
 I --> X[Blocked]
 R --> X
 X --> R
 V --> I
```

| Status | Điều kiện / action |
| --- | --- |
| Backlog | Chưa đủ DoR; ghi dependency/inputs còn thiếu |
| Ready | Đủ DoR, được ưu tiên và có capacity |
| In Progress | Owner đang thực hiện, ghi effort và evidence |
| Blocked | Không thể tiếp tục; ghi root cause, người xử lý, tác động, ngày review |
| In Review | Đầu ra đã nộp; reviewer kiểm acceptance |
| Done | Đủ DoD, evidence + sign-off; không tự đánh dấu |

Nếu task Done nhưng phát hiện lỗi ảnh hưởng kết quả, mở issue/follow-up, ghi Invalidated cho run liên quan, đưa task về trạng thái phù hợp theo change log. Không xóa evidence cũ. Priority Critical là mức ưu tiên, không đồng nghĩa tất cả các task Critical nằm trên critical path CPM.

# K. Research Quality Gates

## K.1. Gate register

G0 bổ sung theo EXPERIMENT_PROTOCOL; G1–G8 theo yêu cầu dự án. Trạng thái tất cả Pending. Nếu criteria chưa đủ, kết luận Blocked hoặc Fail kèm lý do; xử lý và review lại. Người có thẩm quyền thực tế phải được xác nhận theo quy định nhà trường.

| Gate | Target week | Task | Owner | Approver/reviewer | Pass criteria | Status |
| --- | --- | --- | --- | --- | --- | --- |
| G0 | W3 | T12 | B | A + safety reviewer / trường | Safety hệ thống đầy đủ, ethics/consent áp dụng, pilot protocol; không đo người nếu thiếu | Pending |
| G1 | W2 | T08 | B | A + GVHD | RQ/scope, gap map, hypothesis, metric và fallback được duyệt | Pending |
| G2 | W3 | T11 | A | B | Bench pass ngưỡng đã duyệt, mode/fs/baud/skew/loss/ADC log; không cấp phép đo người | Pending |
| G3 | W4 | T16 | B | A + GVHD | Pilot QC, main protocol, target, inventory, split design, thresholds và ethics amendment nếu cần | Pending |
| G4 | W7 | T28 | B | A | Group split, train-only fit, seed/config, independent rerun và tolerance được duyệt | Pending |
| G5 | W9 | T36 | B | A | Test plan khóa, metric/figures traceable, uncertainty và limitations, independent audit | Pending |
| G6 | W10 | T37 | A | B | Live trên Pi, replay parity, benchmark p50/p95, loss/CPU/RAM, recovery, safe operation; pass ngưỡng đã duyệt | Pending |
| G7 | W11 | T43 | B | A + GVHD | Paper review nội bộ, claims/figures/citation/ethics, xử lý major issues | Pending |
| G8 | W12 | T45 | A | B + GVHD | Thesis theo yêu cầu trường, code/approved evidence, rehearsal, feedback xử lý | Pending |

### G0 — Checklist

- [ ] Sơ đồ đầy đủ nguồn/ground/USB/cách ly được reviewer kiểm
- [ ] Ethics/consent, quyền rút lui, privacy, retention theo yêu cầu
- [ ] Pilot protocol và dừng đo khi khó chịu; G2 độc lập

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G1 — Checklist

- [ ] Gap map có nguồn, scope và hypotheses
- [ ] RQ, metric, fallback được GVHD duyệt

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G2 — Checklist

- [ ] Mode, fs thực, baud, ADC, skew, loss/jitter được log
- [ ] Bench pass ngưỡng đã chốt; không đo người để thay bench

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G3 — Checklist

- [ ] Pilot QC và lý do loại; gesture/placement/target
- [ ] Inventory, lịch, group split design, thresholds và protocol version duyệt
- [ ] Amendment nếu cần

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G4 — Checklist

- [ ] Split theo nhóm trước windowing; fold isolation
- [ ] Seed/config/run ID và rerun độc lập theo tolerance

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G5 — Checklist

- [ ] Frozen test plan, model/config/hash
- [ ] Metrics/figures tái lập; uncertainty đúng unit, limitations, audit

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G6 — Checklist

- [ ] Live Pi/replay parity, safe operation, recovery
- [ ] Latency p50/p95, CPU/RAM, loss, sustained run theo ngưỡng

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G7 — Checklist

- [ ] Claims-evidence, citations, figures, ethics
- [ ] Internal review disposition, feedback GVHD

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

### G8 — Checklist

- [ ] Format trường, luận văn, verified results, source code
- [ ] Rehearsal, feedback xử lý, defense package và sign-off

Evidence: TBD · Actual week/date: TBD · Decision: Pending · Approver: TBD.

## K.2. Gate review record (mẫu)

```text
Gate ID / linked tasks:
Protocol / build / dataset version:
Acceptance criteria (đã chốt trước test):
Evidence paths / run IDs:
Actual observations:
Criteria pass/fail từng mục:
Deviations / unresolved issues:
Decision: Pending / Passed / Blocked / Fail
Reviewer / approver / date:
Corrective actions / owner / due / re-review:
```

# L. Weekly Progress Report

## L.1. Quy trình đánh giá khi nhận tiến độ

1. Chụp baseline planned tuần, actual hours và status/evidence từng task; ghi missing là TBD, không biến thành 0.
2. So sánh planned vs actual: số task được nghiệm thu đúng hạn, số task trễ, effort variance theo người; tách completion count và effort-weighted progress.
3. Với từng blocker: mô tả symptom, root cause đã kiểm hoặc hypothesis, dependency bị ảnh hưởng, giải pháp và người chịu trách nhiệm.
4. Xem lại gate/critical chain, các mốc downstream, external waiting và capacity tuần sau; nếu không đủ, đề xuất reassign hoặc rebaseline có duyệt.
5. Tạo report, đề xuất next actions ưu tiên Critical/Ready; cập nhật decision log nếu đổi scope/protocol.
6. Hai thành viên review; GVHD duyệt thay đổi ảnh hưởng nghiên cứu/deadline khi cần. Không tự chuyển Done.

## L.2. Template (copy cho mỗi tuần)

```markdown
# WEEKLY PROGRESS REPORT — WXX
Project: sEMG Hand Gesture Recognition
Reporting period: TBD
Prepared by: A/B | Reviewers: A/B | Date: TBD

## 1. Executive Summary
Overall: On Track / At Risk / Delayed
Current milestone / gate:
Accomplishments with evidence:
Major concerns:

## 2. Planned vs Actual
| Metric | Planned | Actual | Variance / note |
|---|---|---|---|
| Member A active hours | | | |
| Member B active hours | | | |
| Tasks due / accepted | | | |
| Milestones / gates | | | |

## 3. Task review
| Task ID | Original due | Status | Actual hours | Evidence | Reviewer | Acceptance |
|---|---|---|---|---|---|---|

## 4. Delay and blocker log
| Task | Root cause / hypothesis | Dependency impact | Action / owner | Revised due (proposed) |
|---|---|---|---|---|
Critical path impact:
External wait (calendar time, not person-hours):

## 5. Technical progress
Hardware / acquisition / dataset / processing / ML / deployment:

## 6. Scientific research progress
Decisions / protocol deviations / verified run IDs / limitations:

## 7. Risks and change requests
| Risk / change ID | New warning / reason | Impact | Mitigation | Owner / due |
|---|---|---|---|---|

## 8. Next sprint
Capacity A/B:
| Task ID | Owner | Dependency | Planned hours | Deliverable | Acceptance |
|---|---|---|---|---|---|

## 9. Decisions and approval
Decision ID / alternatives / evidence / approver:

## 10. Sign-off
A review:
B review:
GVHD feedback (if applicable):
```

# M. Project Dashboard & Excel Tracker

## M.1. Workbook structure

File đồng bộ: `TASK_TRACKER_v1.1_12_WEEK.xlsx`. File gốc `TASK_TRACKER.xlsx` v1.0 được giữ lại; task ID mới T01–T48 không tương ứng trực tiếp với T01–T26 cũ. Không gộp trạng thái giữa hai phiên bản theo ID nếu chưa lập mapping.

| Sheet | Purpose |
| --- | --- |
| Dashboard | KPI, status, capacity, current week, workload |
| Master Task List | 48 task, 25 trường gồm actual/evidence/schedule flags |
| Weekly Sprint | 12 sprint, workload, review |
| Milestones | 15 milestone và approval |
| Risks | 12 risks và contingency |
| Deliverables | 48 đầu ra, owner/reviewer/evidence |
| Research Progress | D01–D09, RQ và run registry |
| Dependencies | 69 finish-to-start edges |
| Quality Gates | G0–G8 |
| Weekly Report | 12 dòng báo cáo planned vs actual |

## M.2. KPI specification

| KPI | Calculation / meaning | Initial |
| --- | --- | --- |
| Accepted task count | Done + evidence + reviewer + finish week (sau review thật) | 0/48 |
| Completion by count | Accepted count / total tasks | 0% |
| Effort-weighted progress (đề xuất thêm) | Tổng planned effort của task đã nghiệm thu / tổng planned effort; không phải actual hours spent | 0% |
| Milestones achieved | Đếm milestone đã pass/approved có evidence | 0/15 |
| Gates approved | Đếm gate pass/approved có evidence | 0/9 |
| Overdue | Due week < current week và chưa Done; tuần hiện tại không tự coi trễ | 0 tại W1 |
| Blocked | Status = Blocked | 0 |
| Open risks | Risk status Open | 12 |
| Planned workload | SUM owner + support theo người và planned week | 262h/người |
| Actual effort | Actual owner + support do nhóm nhập | TBD |
| Evidence missing | Done nhưng thiếu evidence/reviewer/finish week | 0 tại baseline |

### Dashboard workflow

1. Mở Dashboard, đặt current week và capacity thực tế.
2. Trong Master Task List, lọc theo owner, week, status. Cập nhật status, evidence/link, actual owner/support hours, actual finish week, reviewer/sign-off.
3. Đọc schedule flag và done evidence check; flag OK chỉ xác nhận trường bắt buộc có dữ liệu, không xác minh nội dung evidence.
4. Cập nhật Milestones/Risks/Quality Gates/Research Progress và Deliverables theo review thật.
5. Cuối tuần điền Weekly Report, giữ snapshot baseline trước khi sửa deadline hoặc phân công.

**Giới hạn workbook:** công thức hiện dựa trên 48 task/12 tuần, phải mở rộng range khi thêm task; actual hours tổng hợp theo planned sprint chứ không phải timesheet theo ngày. Nếu task kéo nhiều tuần, dùng time log bổ sung. Không dùng tổng giờ đã làm như tỷ lệ hoàn thành. Các KPI đề xuất thêm chưa chắc đã là công thức trong workbook. Không có thay đổi workbook trong lần tạo Markdown này.

## M.3. Deliverable register (đồng bộ từ Master)

| Task | WS | Deliverable | Owner | Reviewer | Due | Acceptance |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | WS1 | Charter + capacity | B | A | W1 | Hai thành viên xác nhận; TBD có owner và ngày review |
| T02 | WS2 | Search log + criteria | B | A | W1 | Query tái lập; không gọi review systematic nếu chưa đủ quy trình |
| T03 | WS3 | Compatibility matrix + BOM | A | B | W1 | Ảnh/mã revision, nguồn tài liệu, điểm chưa xác minh; chưa nối người |
| T04 | WS4 | Repo + schema + mock | A | B | W1 | Cả hai clone chạy test; mock được đánh dấu synthetic |
| T05 | WS3 | Safety checklist + bench plan | A | B | W2 | Có kết luận bench và đường phê duyệt người; chưa đo nếu thiếu duyệt |
| T06 | WS3 | Bench log + D02 proposal | A | B | W2 | Log điều kiện, lỗi, mode phù hợp; không diễn giải synthetic như sEMG |
| T07 | WS2 | Literature matrix | B | A | W2 | Quy trình lọc có số lượng, lý do loại; claims có nguồn |
| T08 | WS1 | D01 + Gate 1 | B | A | W2 | GVHD duyệt hoặc ghi blocker, không tuyên bố novelty khi chưa đủ bằng chứng |
| T09 | WS4 | Firmware + tests | A | B | W3 | Compile, frame đúng, sequence tăng; đo actual fs chứ không giả định |
| T10 | WS4 | Logger + automated tests | B | A | W3 | Test normal/corrupt/gap/reset; log lỗi, không silently drop |
| T11 | WS4 | Gate 2 evidence | A | B | W3 | Log bench pass ngưỡng đã duyệt hoặc Blocked; G2 không thay G0 |
| T12 | WS5 | Pilot protocol + approval refs | B | A | W3 | Chỉ đo người khi G0 được phê duyệt và G2 pass; chưa duyệt thì Blocked |
| T13 | WS5 | Pilot raw + manifest | A | B | W4 | QC mẫu hợp lệ theo ngưỡng; không tái sử dụng điện cực trái hướng dẫn |
| T14 | WS9 | Pi env + replay skeleton | A | B | W4 | Setup reproducible; replay mock chạy, ghi version |
| T15 | WS5 | Pilot QC report | B | A | W4 | Có lý do loại, phân tích giới hạn; đề xuất sửa protocol |
| T16 | WS5 | Gate 3 + protocol version | B | A | W4 | GVHD duyệt; tiêu chí/split design khóa trước main; đủ điện cực và lịch |
| T17 | WS5 | Raw batch 1 | A | B | W5 | Manifest đủ, hash, consent refs, lỗi được ghi |
| T18 | WS4 | QC CLI + restore test | A | B | W5 | Checker phát hiện lỗi test; dữ liệu gốc không sửa |
| T19 | WS5 | Session log + QC batch 1 | B | A | W5 | Không PII trong repo; log deviation và lý do loại |
| T20 | WS6 | Pipeline spec | B | A | W5 | Thông số có căn cứ; scaler fit train; split trước window |
| T21 | WS5 | Raw batch 2 + manifest | A | B | W6 | Số trial hợp lệ đối chiếu target; mọi deviation có log |
| T22 | WS6 | Preprocessing module | A | B | W6 | Unit tests, shape và edge cases đúng; replay policy rõ |
| T23 | WS5 | Dataset v1 + split manifest | B | A | W6 | Không overlap nhóm; test khóa; số subject/session/trial báo cáo thật |
| T24 | WS10 | Outline + Methods draft | B | A | W6 | Mỗi claim có evidence hoặc TBD, không bịa số |
| T25 | WS6 | Feature module + test fixtures | A | B | W7 | Golden vectors pass; no test access; units và window rõ |
| T26 | WS7 | Baseline runs | B | A | W7 | Rerun độc lập cho kết quả trong tolerance duyệt; cùng split |
| T27 | WS9 | Export/load harness | A | B | W7 | Feature order/version kiểm tra; reject incompatible model |
| T28 | WS7 | Gate 4 evidence | B | A | W7 | Baseline tái lập; không sử dụng held-out test |
| T29 | WS8 | Ablation validation runs | A | B | W8 | So sánh công bằng; không dùng test để chọn subset/model |
| T30 | WS9 | Replay inference | A | B | W8 | Output parity với offline causal pipeline trong tolerance |
| T31 | WS7 | Tuning registry | B | A | W8 | Tất cả fit/selection trong training folds; test nguyên khóa |
| T32 | WS8 | Frozen evaluation plan + model | B | A | W8 | Hash model/config/split; không chỉnh sau test để tối ưu số |
| T33 | WS9 | Live prototype | A | B | W9 | Replay parity, xử lý disconnect; đo người chỉ G0 và protocol hợp lệ |
| T34 | WS8 | Evaluation runs + figures | B | A | W9 | Không tuning từ test; ghi limitations, failed runs và group counts |
| T35 | WS9 | Benchmark log | A | B | W9 | p50/p95 và điều kiện đo; tách cue/onset, không cộng trùng |
| T36 | WS8 | Gate 5 evidence | B | A | W9 | Kết quả traceable, phạm vi suy rộng đúng; lỗi nghiêm trọng Blocked |
| T37 | WS9 | Gate 6 report + demo build | A | B | W10 | Đạt ngưỡng đã duyệt; nếu fail báo rõ, replay fallback riêng |
| T38 | WS11 | Thesis technical chapters | A | B | W10 | Sơ đồ khớp build; số liệu truy được log, phân biệt mock/live |
| T39 | WS10 | Manuscript v0.1 | B | A | W10 | Không overclaim; số liệu traceable; không cam kết acceptance |
| T40 | WS11 | Thesis research chapters | B | A | W10 | Không leakage claims sai; trích dẫn đầy đủ |
| T41 | WS11 | Thesis draft + feedback log | A | B | W11 | Đủ cấu trúc trường, reproducibility appendix, TBD có owner |
| T42 | WS12 | Rehearsal log | A | B | W11 | Chạy hết kịch bản; fallback ghi rõ replay, không giả live |
| T43 | WS10 | Gate 7 review log | B | A | W11 | Major issues có disposition; GVHD feedback ghi trạng thái |
| T44 | WS11 | Thesis audit checklist | B | A | W11 | Không số liệu không nguồn; major issues sửa hoặc ghi rõ |
| T45 | WS11 | Defense-ready package | A | B | W12 | GVHD/nhà trường xác nhận theo yêu cầu; chưa duyệt không Done |
| T46 | WS12 | Final demo evidence | A | B | W12 | Pass checklist demo thực tế; fallback không giả là live |
| T47 | WS10 | Manuscript v1 + next steps | B | A | W12 | Chỉ submit khi GVHD/đồng tác giả đồng ý; không bắt buộc trong 12 tuần |
| T48 | WS12 | Slide + Q&A + handoff | B | A | W12 | Cả hai giải thích pipeline, split, safety, limitations; evidence path |

# N. Collaboration & Change Control

## N.1. GitHub + shared documentation + ChatGPT

Private repository đề xuất, chưa tạo từ tài liệu này:

```text
sEMG-Hand-Gesture-Recognition/
  README.md
  .gitignore
  requirements.txt
  firmware/arduino/
  hardware/schematics/
  hardware/validation/
  acquisition/
  signal_processing/
  machine_learning/
  deployment/raspberry_pi/
  tests/
  configs/
  experiments/
  data/raw/          # protected storage reference; no default Git commit
  data/processed/    # protected storage reference
  data/manifests/
  results/
  literature/
  paper/
  thesis/
  demo/
  docs/
    PROJECT_CONTEXT.md
    RESEARCH_DECISIONS.md
    EXPERIMENT_PROTOCOL.md
    RESULTS_LOG.md
    RESEARCH_PROJECT_MANAGEMENT_AND_TASK_PLANNING.md
    TASK_TRACKER_v1.1_12_WEEK.xlsx
    weekly_reports/
```

Dữ liệu người tham gia, PII, consent form, nhận diện và ảnh không commit mặc định, kể cả repo private; chỉ dùng cơ chế lưu trữ/quyền truy cập được phê duyệt, pseudonymous IDs và consent refs tách riêng. Không upload dữ liệu nhạy cảm vào ChatGPT hoặc công cụ bên ngoài khi chưa được phép.

Branch strategy: `main` chứa bản đã review, `develop` nếu nhóm cần integration branch, `feature/T09-arduino-firmware`, `feature/T10-python-logger`, `feature/T26-baseline-ml`; `fix/T35-latency` cho sửa lỗi. Mỗi Issue có Task ID; PR liên kết issue, test, reviewer và evidence. Nhóm hai người có thể dùng main + feature branch nếu muốn giảm overhead, nhưng vẫn review chéo.

### Issue template

```markdown
Task ID / Workstream:
Owner / Reviewer:
Priority / planned effort / due week:
Dependencies / inputs:
Description / checklist:
Deliverables:
Acceptance criteria:
Risks / blockers:
Evidence / commit / run ID:
Actual effort / finish week:
Review outcome / sign-off:
```

### PR checklist

- [ ] Issue ID và thay đổi có mô tả; scope đúng task.
- [ ] Test command, output thật, environment/config versions.
- [ ] Không commit PII/raw restricted data/secrets.
- [ ] Không thay protocol, split, metric mà không có decision ID.
- [ ] Reviewer kiểm acceptance, yêu cầu sửa hoặc approve.

## N.2. Single source of truth

| Source | Authority |
| --- | --- |
| PROJECT_CONTEXT.md | Scope, inventory, constraints |
| RESEARCH_DECISIONS.md | RQ, hypotheses, decision history |
| EXPERIMENT_PROTOCOL.md | Protocol version, safety/ethics, acquisition/QC/split |
| RESULTS_LOG.md | Run registry, verified results, invalidation |
| TASK_TRACKER_v1.1_12_WEEK.xlsx | Task assignment, progress, risks, gate tracking |
| GitHub | Code, issues, PR, commit and version history |
| Weekly reports | Snapshot, planned vs actual, blockers, next actions |
| ChatGPT Project | Hỗ trợ phân tích trong các chat chuyên biệt; không thay approval |

## N.3. Change control

```text
Change ID / date / requester:
Original baseline / proposed change:
Reason and evidence:
Alternatives:
Impact on scope / effort / timeline / dependencies / quality gates:
Impact on ethics / protocol / dataset / test validity:
Decision: Proposed / Approved / Rejected / Pending
Approver / review date:
Affected documents / task IDs / new versions:
```

Giữ original due và revised due trong change log hoặc Weekly Report. Không sửa mất lịch sử, không đổi protocol sau khi xem test chỉ để nâng số. Nếu model hoặc preprocessing thay đổi sau test, đánh dấu run cũ đúng trạng thái, xác định test độc lập mới hoặc ghi exploratory. Quyết định học thuật quan trọng do GVHD và nhóm thống nhất.

# O. Week 1 Immediate Action Plan

## O.1. Bốn nhiệm vụ khởi động

T01 B 6h + A 2h, T02 B 12h + A 2h, T03 A 10h + B 2h, T04 A 8h + B 2h. Tổng 22h mỗi người. T01/T03 Ready; T02 sau T01; T04 sau T03. Hai nhánh chạy song song, không thực hiện đo trên người trong tuần 1.

| Day (relative) | Member A | Member B | Output / review |
| --- | --- | --- | --- |
| 1 | Kickoff, inventory | Kickoff, charter | Scope, capacity/TBD, owner |
| 2 | Revision, datasheets, compatibility | RQ và search strings | Source log và search protocol draft |
| 3 | Pin mapping, BOM, safety gaps | Criteria và screening thử | Compatibility draft, screening log |
| 4 | Repo, environment, schema | Literature matrix | Schema + matrix template |
| 5 | Mock parser, unit tests | Screening thử, review research plan | Tests, reproducible queries |
| 6 | Review literature plan | Review hardware/repo | Cross-review comments |
| 7 | Sprint review/retro | Sprint review/retro | Weekly report, sprint 2 Ready list |

Day 1–7 biểu thị thứ tự tương đối, không bắt buộc làm việc liên tục cả bảy ngày. Cần xác nhận lịch học và thời gian rảnh.

## O.2. Week 1 handoff checklist

- [ ] T01: charter, skill/capacity table, lịch bảo vệ hoặc TBD, ngân sách, ethics contact, quyết định/biên bản kickoff.
- [ ] T02: database/query log, criteria, literature matrix, screening thử có lý do.
- [ ] T03: inventory/revision, compatibility matrix, BOM điện cực, tài liệu hãng, unknowns/safety gaps.
- [ ] T04: repo quyền truy cập, README, environment, data schema, synthetic fixtures, test output từ cả hai máy.
- [ ] M01: A/B review đủ T01/T03/T04, xác nhận capacity; kiểm evidence thật.
- [ ] Weekly Progress Report 01: actual hours, status, blockers, rủi ro, next actions.

## O.3. Mẫu xác nhận nguồn lực

| Thông tin | Member A | Member B |
|---|---|---|
| Tên / vai trò chính | TBD | TBD |
| Hardware / Arduino | TBD | TBD |
| Python / ML | TBD | TBD |
| Signal processing / statistics | TBD | TBD |
| Academic writing / literature | TBD | TBD |
| Git / Linux / Pi | TBD | TBD |
| Capacity giờ/tuần | TBD | TBD |
| Lịch bận / ngày có thể đo | TBD | TBD |

Ngày bắt đầu chính thức: TBD; deadline nộp/defense: TBD; ngân sách: TBD; GVHD/safety reviewer: TBD; ethics route: TBD. Chốt lại ownership theo strengths và availability, không gán vai trò cố định khi chưa biết chuyên môn.

# P. Research Integrity & Contingencies

## P.1. Research progress register (kế thừa nguồn dự án)

| Decision / RQ | Topic | Initial status | Tasks | Source | Evidence required |
| --- | --- | --- | --- | --- | --- |
| D01 / RQ1 | Direction/channel ablation | Proposed | T07,T08,T29,T32,T34 | RESEARCH_DECISIONS.md | Gap map + GVHD + actual run IDs |
| D02 | Signal mode / acquisition | Pending | T03,T06,T11 | EXPERIMENT_PROTOCOL.md | Datasheet revision, measured bench logs |
| D03 / D04 | Gesture set & placement | Proposed/Pending | T12,T15,T16 | EXPERIMENT_PROTOCOL.md | Pilot QC + approved protocol |
| D05 / RQ2 | SVM/RF vs lightweight alternative | Proposed | T26,T31,T34 | RESEARCH_DECISIONS.md | Group CV, run registry, held-out audit |
| D06 | Evaluation / leakage prevention | Proposed | T23,T28,T32,T36 | RESEARCH_DECISIONS.md | Split hash, independent audit |
| D07 | 1/2/3-channel comparison | Proposed | T29,T32,T34 | RESEARCH_DECISIONS.md | Same trial/split, frozen subsets |
| D08 | Safety / ethics | Pending | T05,T12 | EXPERIMENT_PROTOCOL.md | Approval refs and reviewer |
| D09 | Pi real-time benchmark | Proposed | T33,T35,T37 | RESEARCH_DECISIONS.md | Actual benchmark logs |
| RQ3 | Cross-session robustness (conditional) | Proposed | T16,T23,T32,T34 | RESEARCH_DECISIONS.md | Only if sessions sufficient; otherwise descriptive scope |
| RESULTS | Run registry and verified metrics | No verified results | T26,T29,T34,T35,T36 | RESULTS_LOG.md | Run ID, hash, config, reviewer; no invented values |

## P.2. Data and run quality

Schema ứng viên: `sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc`. Sequence tăng, reset/wrap có log; host clock được mô tả; ba kênh có thể đọc tuần tự (skew, không gọi đồng thời tuyệt đối). ADC raw integer, không đổi volt nếu thiếu calibration/reference. Manifest gắn subject/session/trial, label, file, mode, fs thực, placement, firmware commit, protocol version, quality flags, cue và approval ref (không PII).

- Giữ raw immutable, hash, backup/restore, QC exclusions và reviewer. Cue time không mặc định là onset thật.
- Group split theo mục tiêu nghiên cứu trước windowing. Không overlap trial giữa các tập; cross-session/subject giữ đúng nhóm; fit scaler/feature selection/tuning trong training folds. Test khóa, mọi model dùng cùng split theo comparison plan.
- RAW/RECT/ENV cần pipeline phù hợp, không mặc định dùng spectral features RAW cho ENV. Threshold kỹ thuật chốt trước test, không chỉnh sau khi nhìn kết quả để tuyên bố pass.
- Run registry: run ID, protocol, dataset/split hash, git commit/config, seed, command, environment, metrics/units/sample size/uncertainty, artifact path, deviation, limitation, reviewer. Run invalidated giữ lịch sử.
- Report Macro-F1, balanced accuracy, per-class, confusion, latency theo protocol; phân biệt model inference latency và end-to-end latency, tránh cộng trùng acquisition/smoothing/display. Báo uncertainty theo đơn vị subject/session/trial thích hợp, không coi mọi window overlap là độc lập.
- Paper/thesis claims phải truy về verified evidence. Synthetic data, pilot, replay, live, held-out evaluation là các loại evidence khác nhau, không hoán đổi.

## P.3. Contingency decision tree

| Tình huống | Quyết định đề xuất | Điều không được làm |
|---|---|---|
| G0/G2 chưa pass | Blocked; làm bench không người/synthetic/literature | Đo người trái điều kiện |
| Pilot không tách gesture hoặc QC fail | Sửa setup/protocol sau review; pilot lại; thu hẹp scope trước freeze | Giữ trial lỗi để tăng mẫu |
| Điện cực/participant thiếu | Tính lại target, mua bổ sung nếu được, giảm claim, xin duyệt | Tái sử dụng sai hướng dẫn hoặc giả số người |
| Accuracy validation thấp | Error analysis, baseline đơn giản, tuning train/val hợp lệ | Tuning trên held-out test |
| Test bị leakage | Invalidate, rebuild split/test mới nếu có; nếu không ghi exploratory | Xóa dấu vết run hoặc gọi là independent test |
| Pi fail performance | Tối ưu runtime theo contract; nếu đổi model đánh giá lại; fallback replay ghi rõ | Giả replay là live |
| Novelty yếu | Chuyển hướng thực nghiệm/replication minh bạch, xin GVHD | Claim first không có chứng cứ |
| Defense gần | Ưu tiên thesis/demo có kiểm chứng, hoãn submission và scope optional | Bỏ gate hoặc bịa kết quả |

# Q. Decisions, Blockers & Baseline Approval

## Q.1. Decisions đề xuất (chưa duyệt)

Sử dụng plan 12 tuần và tracker v1.1 làm baseline sau khi A/B/GVHD thống nhất; A lead embedded/deployment, B lead research/ML; dùng 48 task/69 edges; channel ablation là hướng chính cần literature/pilot xác minh; baseline SVM/RF và Pi benchmark; Gate 0 bắt buộc. Giữ file gốc và lịch sử. Không tự ghi Approved/Done cho đề xuất này.

## Q.2. Blockers / unknowns cần xử lý

- Chưa có ngày bắt đầu, deadline trường, skill/capacity, ngân sách.
- Chưa có safety/ethics approval, hardware validation, mode/fs/baud/ADC, placement, số gesture/subject/session/trial hay QC thresholds đã chốt.
- 30 điện cực chưa đủ căn cứ để tính số phiên; cần BOM và pilot.
- Chưa có dataset/source code thực nghiệm/verified results trong các nguồn đang sử dụng.
- CPM chưa thể tính float ngày chính xác; các task cùng tuần cần handoff cụ thể. Đặc biệt T48 nên hoàn thành Q&A/slides trước demo nếu lịch bảo vệ yêu cầu.
- Giờ review 2h/task là ước lượng, không đủ căn cứ đảm bảo đủ cho mọi audit hay phiên thu; cập nhật sau pilot/weekly review.

## Q.3. Source alignment và phạm vi cập nhật

Tài liệu được tạo dựa trên nội dung PROMPT 08 đã phân tích, bốn Markdown v1.0 và dữ liệu thực đọc từ `TASK_TRACKER_v1.1_12_WEEK.xlsx` (Master Task List, Weekly Sprint, Milestones, Risks, Deliverables, Research Progress, Dependencies, Quality Gates, Weekly Report, Dashboard). Các hồ sơ task giữ nguyên ID, owner, support, priority, effort, week, dependency, required inputs, deliverable, acceptance, status, risk và notes từ tracker. Các checklist subtasks, Gantt sinh từ task weeks, hướng dẫn điều phối, change/PR templates và contingency chi tiết là đề xuất bổ sung để thực thi, không phải kết quả đã xác nhận. Không thực hiện nghiên cứu web mới, không kiểm chứng phần cứng vật lý, không tạo repo, không sửa Excel hoặc bốn file nguồn. Không coi ngày soạn là ngày kickoff.

## Q.4. Approval record

| Vai trò | Người | Decision | Date / evidence |
|---|---|---|---|
| Member A | TBD | Pending | TBD |
| Member B | TBD | Pending | TBD |
| GVHD | TBD | Pending | TBD |
| Safety reviewer / ethics authority (theo yêu cầu) | TBD | Pending | TBD |

**Next actions:** T01–T04 tuần 1; hỏi yêu cầu safety/ethics ngay từ kickoff; review M01; cập nhật capacity và deadline trước Sprint 2. Không thu người cho đến khi G0/G2 pass. Ưu tiên an toàn, chất lượng dữ liệu, phương pháp, tính tái lập và demo hoạt động; công bố khoa học là mục tiêu mở rộng, không đánh đổi tính trung thực.

---

*End of document — PROMPT 08 · Proposed baseline v1.1.*
