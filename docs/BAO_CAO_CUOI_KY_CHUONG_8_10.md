# Chương 8. Raspberry Pi và hệ MyoWare dự kiến

Chương này đánh giá mức độ sẵn sàng chuyển từ các khảo sát ngoại tuyến trên dữ liệu công khai sang hệ thống thu nhận và suy luận sử dụng phần cứng của nhóm. Cần phân biệt ba tầng bằng chứng: phát lại dữ liệu đã có trên Raspberry Pi, đo thời gian tính toán của một số thành phần, và thu trực tiếp từ cảm biến MyoWare qua Arduino đến Raspberry Pi. Hai tầng đầu đã có kết quả được lưu trong các nhánh nghiên cứu; tầng thứ ba chưa được kiểm chứng. Tại thời điểm lập báo cáo, nhóm đã nhận đủ thiết bị nhưng chưa cấp nguồn hoặc thực hiện bench test lần đầu.

## 8.1. Kiến trúc hệ thống mục tiêu

Kiến trúc đang được xem xét gồm ba cảm biến MyoWare 2.0, phần kết nối Arduino UNO R3 và shield tương ứng, đường truyền serial đến Raspberry Pi 4 Model B 8GB, sau đó là các khối ghi dữ liệu, kiểm tra chất lượng, tiền xử lý, suy luận và hiển thị quyết định. Đây là kiến trúc ứng viên, chưa phải sơ đồ đấu nối đã được phê duyệt.

```mermaid
flowchart LR
    A["Cơ cẳng tay"] --> B["3 × MyoWare 2.0"]
    B --> C["Arduino UNO R3 + shield"]
    C --> D["Serial stream"]
    D --> E["Raspberry Pi 4"]
    E --> F["Logger + QC"]
    F --> G["Signal processing"]
    G --> H["Feature extraction"]
    H --> I["Classifier + temporal logic"]
    I --> J["Gesture output / UI"]
    F --> K["Raw data + manifest"]
```

**Hình 9. Kiến trúc thu nhận và suy luận dự kiến.** Sơ đồ thể hiện luồng chức năng, không xác nhận pinout, nguồn cấp, cách ly, chế độ tín hiệu, tốc độ lấy mẫu, baud rate hoặc việc ba kênh được lấy mẫu đồng thời. Các thông số này phải được xác minh bằng tài liệu đúng revision và bench test trước khi kết nối cảm biến với người.

Ba loại dữ liệu cần được giữ tách biệt trong phần mềm:

1. **Dữ liệu phát lại:** tín hiệu hoặc đặc trưng đã lưu từ bộ dữ liệu công khai, dùng để kiểm tra tính nhất quán của pipeline.
2. **Dữ liệu bench:** tín hiệu điện hoặc dữ liệu giả lập/đầu vào kiểm thử không lấy từ cơ thể người, dùng để kiểm tra giao tiếp, parser, timestamp, mất mẫu và độ ổn định.
3. **Dữ liệu sinh học thu trực tiếp:** chỉ được ghi khi hệ thống đã qua kiểm tra an toàn và các phê duyệt cần thiết. Dữ liệu này phải có manifest, mã phiên và quy trình đồng thuận phù hợp.

Không trộn ba loại dữ liệu trên trong cùng một bảng kết quả mà không ghi rõ nguồn và điều kiện thu.

## 8.2. Bằng chứng triển khai hiện có

**Bảng 16. Ba tầng bằng chứng triển khai và phạm vi kết luận**

| Tầng kiểm tra | Bằng chứng hiện có | Có thể kết luận | Không thể kết luận |
|---|---|---|---|
| Phát lại ngoại tuyến trên Pi | Ozdemir W01/W02: 31.996 quyết định; nhãn thô và nhãn sau làm mượt khớp bản tham chiếu trong phép replay đã lưu | Pipeline replay tái tạo được đầu ra tham chiếu trong điều kiện đầu vào và cấu hình của lần chạy | Không phải accuracy nhận dạng; không chứng minh acquisition trực tiếp hoặc toàn chuỗi thời gian thực |
| Benchmark tính toán | Ozdemir: p95 thời gian trích xuất đặc trưng 0,3463 ms và phân loại 0,0767 ms trong benchmark tương ứng. DS1: mô hình SVM fit trên toàn bộ dữ liệu có kích thước khoảng 10,25 MB; `predict()` trung bình 7,542 ms, p99 7,881 ms trên vector đặc trưng ngẫu nhiên | Một số thành phần tính toán đã được đo trên Pi và có số liệu tham chiếu ban đầu | Không phải latency end-to-end; không cộng các p95 riêng lẻ; benchmark DS1 dùng vector đặc trưng ngẫu nhiên, không phải stream MyoWare |
| Thu trực tiếp MyoWare → Arduino → Pi | Chưa có log bench hoặc log thu trực tiếp được xác minh trong hồ sơ hiện tại | Chỉ có thể mô tả đây là kiến trúc và kế hoạch kiểm chứng | Chưa xác nhận sampling rate, độ lệch kênh, jitter, mất mẫu, clipping, latency, độ ổn định hoặc hiệu năng nhận dạng trên tín hiệu của nhóm |

Kết quả replay 100% ở Ozdemir là độ khớp giữa đầu ra tái tạo và bản tham chiếu trên dữ liệu đã tiền xử lý. Nó không có nghĩa mô hình phân loại đúng 100% cử chỉ. Tương tự, benchmark `predict()` của DS1 đo thời gian xử lý vector đặc trưng; nó không bao gồm thời gian chờ đủ cửa sổ, lấy mẫu, truyền serial, lọc, trích xuất đặc trưng, hậu xử lý và cập nhật giao diện.

Hồ sơ DS1 còn phân biệt hai cách ra quyết định: `predict()` của SVM trên PC/Pi có accuracy 89,8388% trên tập đánh giá tương ứng; lựa chọn lớp có xác suất lớn nhất từ `predict_proba` trên PC đạt 89,9409%, khác 149/32.319 cửa sổ. Đây là khác biệt về quy tắc quyết định, không được diễn giải thành sai khác do phần cứng Pi. Mô hình fit toàn bộ dữ liệu dùng cho benchmark kích thước không có test độc lập, nên không dùng kết quả đó để báo cáo accuracy kiểm thử.

## 8.3. Kế hoạch kiểm chứng phần cứng theo quality gates

Do thiết bị mới chỉ được nhận và chưa cấp nguồn, thứ tự công việc phải bắt đầu bằng kiểm kê và xác minh, không bắt đầu bằng thu tín hiệu trên người.

### Gate H0 — Kiểm kê và xác minh tài liệu

- Ghi model, revision, số lượng, tình trạng vật lý và mã nhận dạng của từng thiết bị.
- Đối chiếu datasheet và hướng dẫn chính thức đúng phiên bản cho MyoWare 2.0, shield, Link Shield, Arduino UNO R3 và Raspberry Pi 4.
- Xác định rõ đường cấp nguồn, ground, mức điện áp, đầu ra tín hiệu, chế độ RAW/RECT/ENV, giới hạn đầu vào ADC và mọi yêu cầu cách ly.
- Lập sơ đồ kết nối được người có chuyên môn kiểm tra. Không suy ra pinout hoặc cách đấu từ hình minh họa không đúng revision.

### Gate H1 — Bench test không gắn người

Chỉ tiến hành sau khi hoàn tất kiểm tra tài liệu và đánh giá cấu hình bench. Bắt đầu với một kênh và một đường tín hiệu đã xác minh; sau đó mới mở rộng sang nhiều kênh. Ghi lại nguồn cấp, thiết bị đo, điều kiện thử, firmware, mã nguồn và kết quả.

Các phép đo tối thiểu gồm:
- Tốc độ mẫu thực tế từng kênh và độ ổn định theo thời gian.
- Thứ tự kênh, độ lệch thời gian giữa kênh và cách đóng gói frame.
- Throughput serial, baud rate thực tế, jitter, sequence gap, frame lỗi và dropped samples.
- Dải ADC, clipping/saturation, nhiễu nền, drift và hành vi khi đầu vào thay đổi.
- Khả năng phục hồi sau khi ngắt/kết nối lại, lỗi parser và buffer overflow.
- Tính toàn vẹn file ghi, timestamp, manifest và checksum.

Không giả định ba kênh được lấy mẫu đồng thời chỉ vì chúng được đọc trong cùng một vòng lặp. Nếu lấy tuần tự, cần đo và báo cáo skew.

### Gate H2 — Acquisition software và kiểm thử dữ liệu

Logger cần lưu dữ liệu gốc trước mọi bước lọc hoặc chuẩn hóa. Schema ứng viên được mô tả trong `EXPERIMENT_PROTOCOL.md` gồm `sample_seq`, timestamp thiết bị/host và giá trị ADC từng kênh. Khi timestamp thiết bị không khả dụng, phải ghi rõ loại clock và giới hạn của timestamp host. Parser phải phát hiện frame thiếu, sai checksum nếu có, sequence reset/wrap, dữ liệu ngoài dải và khoảng mất mẫu.

Mỗi phiên ghi cần có manifest chứa mã người/phiên/trial giả danh, nhãn, sensor mode, sampling rate đo được, vị trí cảm biến, firmware commit, protocol version và quality flags. Thông tin nhận diện trực tiếp, nếu cần lưu theo quy định, phải tách khỏi dữ liệu nghiên cứu.

### Gate H3 — Review an toàn, đạo đức và pilot

`EXPERIMENT_PROTOCOL.md` hiện là bản dự thảo, chưa phải protocol đo người đã phê duyệt. Trước pilot cần xác định yêu cầu của nhà trường/hội đồng có thẩm quyền, đồng thuận tự nguyện, quyền rút lui, quy trình bảo mật và người review an toàn. Cần kiểm tra toàn bộ cấu hình gồm sensor, shield, Arduino, USB, máy tính, nguồn và đường nối đất; không mặc định nguồn USB hoặc pin tự động bảo đảm an toàn.

Chỉ sau khi các điều kiện áp dụng được đáp ứng mới xem xét pilot. Pilot dùng để đánh giá khả năng phân biệt cử chỉ, vị trí điện cực, fatigue, chất lượng tín hiệu và tiêu chí QC; không dùng làm tập kiểm thử cuối. Sau pilot phải review sai lệch và khóa gesture set, thời lượng, số phiên/lần lặp, tiêu chí loại và split trước main study.

### Gate H4 — Thu chính và kiểm chứng inference

Sau khi protocol được duyệt và khóa, nhóm mới thu dữ liệu chính. Chia train/validation/test theo trial, session hoặc subject trước khi windowing tùy câu hỏi nghiên cứu; không để các cửa sổ chồng lấp từ cùng trial đi qua nhiều split. Scaler, feature selection và tuning chỉ fit trong training folds.

Đánh giá trên Pi cần đo riêng:
- Acquisition throughput và dropped samples.
- Processing latency theo từng khâu.
- End-to-end latency từ mốc tham chiếu được định nghĩa trước đến quyết định đầu ra.
- p50, p95, p99, CPU, RAM, buffer backlog và thời gian phục hồi.
- Macro-F1, balanced accuracy, recall từng lớp, confusion matrix, FWR, FER và phân bố thời lượng đợt sai trên tập đánh giá khóa.

Không cộng các percentile của từng khâu để suy ra percentile end-to-end; cần đo trực tiếp toàn chuỗi bằng timestamp nhất quán.

## 8.4. Trạng thái hiện tại và điều kiện chuyển giai đoạn

Tại thời điểm báo cáo, inventory đã được nhóm xác nhận là nhận đủ, nhưng tình trạng hoạt động, tương thích và an toàn vẫn chưa được kiểm tra bằng bench log. Vì vậy, trạng thái phù hợp là **đã nhận thiết bị — chưa xác minh hoạt động**. Không có cơ sở ghi nhận H0–H4 là Passed.

Việc chuyển sang thu người chỉ được xem xét khi có đủ: tài liệu đúng revision, sơ đồ và review an toàn, bench log đạt tiêu chí đã chốt, logger/parser được kiểm thử, protocol và yêu cầu đạo đức được đáp ứng, cùng người chịu trách nhiệm review. Nếu một điều kiện chưa đạt, nhóm phải dừng ở bench hoặc sửa thiết kế; không bỏ qua gate để kịp lịch.

## 8.5. Kết luận chương

Các kết quả replay và benchmark cho thấy Raspberry Pi 4 có thể thực hiện một số tác vụ xử lý và suy luận ngoại tuyến trong những cấu hình đã đo. Tuy nhiên, bằng chứng này chưa xác nhận hệ thống MyoWare–Arduino–Pi hoạt động thời gian thực. Bước tiếp theo có giá trị cao nhất không phải tiếp tục tối ưu mô hình trên dữ liệu công khai, mà là xác minh an toàn, đo đặc tính acquisition và tạo được một luồng dữ liệu có timestamp/manifest đáng tin cậy. Chỉ sau đó mới có thể đánh giá công bằng mô hình trên tín hiệu thực tế của nhóm.


---

# Chương 9. Tiến độ thực hiện và tổ chức công việc nhóm

Chương này mô tả tiến độ dựa trên bằng chứng có thể truy nguyên, phân biệt công việc đã thực hiện với kế hoạch chưa hoàn thành. Nhóm gồm hai thành viên. Các tài liệu quản lý hiện có xác định vai trò A/B ở mức phân công đề xuất, nhưng chưa đủ bằng chứng để quy đổi toàn bộ công việc thành giờ thực tế hoặc tỷ lệ đóng góp cá nhân. Vì vậy, chương không tự gán tên thành viên vào từng hạng mục khi chưa có nhật ký xác nhận.

## 9.1. Tiến độ theo các workstream

**Bảng 17. Tổng hợp tiến độ và mức độ bằng chứng**

| Workstream | Công việc đã có bằng chứng | Trạng thái / phần còn thiếu |
|---|---|---|
| Research direction và quản lý | Đã xây dựng PROJECT_CONTEXT, RESEARCH_DECISIONS, EXPERIMENT_PROTOCOL, RESULTS_LOG và TASK_TRACKER; đã hình thành hướng nghiên cứu về nhận dạng sEMG, robustness và edge deployment | Research questions và quyết định chính thức vẫn cần nhóm/GVHD xác nhận; các tệp context và protocol còn trạng thái draft |
| Literature Review | LR v2.2 đã có 47 candidate records, 49 claim rows và 564 QA domain rows; PR #15–#19 đã merge; Pass14 handoff ngày 16/12/2026 | LR v2.2 vẫn OPEN: chưa hoàn tất live database exports, deduplication, citation tracing toàn diện, reviewer A/B và consensus; chưa có final inclusion hoặc PRISMA counts |
| Ozdemir | Đã thực hiện W01–W06 trên dữ liệu công khai; có baseline, phân tích lỗi theo thời gian, khảo sát lượng dữ liệu, hậu xử lý, phân tầng và hiệu chuẩn | Kết quả là nghiên cứu ngoại tuyến; chưa xác nhận cấu hình production-ready và không đại diện tín hiệu MyoWare |
| DS1 | Đã có pipeline nghiên cứu, trial split, LOSO và phân tích chẩn đoán hiệu chuẩn bước 0b | Bước 0b cần tái lập từ commit sạch; oracle chỉ có ý nghĩa chẩn đoán; không có mô hình thích nghi đã được xác nhận |
| DS2 | Đã hoàn thành chuỗi khảo sát v1.0–v1.5; giữ A00 làm research reference; đã phân tích nested selection và channel ablation | Nhánh đóng tại v1.5 theo quyết định nghiên cứu; không tiếp tục tuning v1.6 trên cùng exploratory dataset; chưa có xác nhận độc lập trên dữ liệu mới |
| Raspberry Pi | Đã có replay ngoại tuyến và một số benchmark tính toán trên Pi | Chưa có benchmark end-to-end từ MyoWare; chưa đo acquisition trực tiếp |
| Hardware | Nhóm xác nhận đã nhận đủ thiết bị tại mốc cập nhật tháng 12/2026 | Chưa cấp nguồn hoặc bench test lần đầu; chưa có hardware validation log |
| Dataset tự thu | Đã có bản dự thảo protocol và schema/manifest đề xuất | Chưa có dữ liệu MyoWare của nhóm; protocol đo người chưa được phê duyệt; chưa có pilot hoặc main collection |
| Báo cáo | Đã có bản thảo Chương 1–3, Chương 4–6 và Chương 7 | Chương 8–10 đang được hoàn thiện; cần ghép tài liệu, rà soát tham chiếu, cập nhật tiến độ và review chéo |

Các kết quả Ozdemir, DS1 và DS2 là ba nhánh nghiên cứu trên dữ liệu công khai. Chúng không được tính là dữ liệu tự thu và không làm cho quality gate thu nhận phần cứng hoặc dataset tự thu tự động chuyển sang Passed.

## 9.2. Dòng thời gian theo bằng chứng

**Bảng 18. Các mốc có thể xác định từ hồ sơ dự án**

| Mốc | Công việc / bằng chứng | Cách diễn giải |
|---|---|---|
| 25/11/2026 | PROJECT_CONTEXT v1.0 được khởi tạo | Mốc tạo bộ tài liệu quản lý; không phải ngày bắt đầu mọi công việc nghiên cứu |
| W01–W06, theo nhật ký nghiên cứu | Ozdemir: baseline và replay, phân tích lỗi, scaling, hậu xử lý, phân tầng, calibration | Chuỗi khảo sát được lưu theo weekly reports; không suy ra tất cả hoàn thành trong đúng tuần lịch |
| 03/12/2026 | DS2 v1.5 run được ghi nhận | Mốc kết quả DS2 hiện dùng trong Chương 6 |
| 05/12/2026 | Repository ghi nhận W07 handoff | Mốc bàn giao hồ sơ; không đồng nghĩa toàn bộ task quản lý đã được nghiệm thu |
| 16/12/2026 | LR Pass14 và PR #19 được ghi nhận đã merge | LR v2.2 vẫn OPEN, không phải systematic review hoàn tất |
| 16/12/2026 | Nhóm xác nhận đã nhận đủ inventory phần cứng | Thiết bị chưa được cấp nguồn hoặc kiểm tra hoạt động |
| 20/12/2026 | DS1 calibration diagnostic bước 0b được ghi nhận | Kết quả sơ bộ; cần tái lập từ commit sạch trước khi dùng làm bằng chứng cuối |
| 21/12/2026 | Mốc lập báo cáo hiện tại | Chương 1–7 đã có bản thảo; phần cứng vẫn ở trạng thái chưa bench test theo hồ sơ hiện có |

Không dùng tuần kế hoạch để thay thế ngày hoàn thành thực tế. Những hạng mục chỉ có trạng thái Planned/Backlog/Pending phải được ghi là kế hoạch hoặc chưa xác minh, kể cả khi có công việc liên quan đã diễn ra ở một nhánh khác.

## 9.3. Phân công và cơ chế kiểm tra chéo

Các tài liệu khởi tạo dùng ký hiệu A/B để mô tả hai nhóm trách nhiệm chức năng: A thiên về embedded, hardware và integration; B thiên về research, dataset và ML. Đây là cấu trúc phân công đề xuất trong hồ sơ quản lý, không tự động chứng minh ai đã thực hiện từng đầu việc hoặc số giờ thực tế. Khi hoàn thiện bản nộp, nhóm cần đối chiếu lịch sử commit, PR, notebook/run logs, biên bản họp và xác nhận của cả hai thành viên trước khi ghi tên cụ thể.

**Bảng 19. Ma trận trách nhiệm đề xuất cho giai đoạn tiếp theo**

| Workstream | Người phụ trách chính (vai trò) | Người hỗ trợ/reviewer | Sản phẩm cần lưu |
|---|---|---|---|
| Kiểm kê, datasheet, sơ đồ và bench | A — Embedded/Integration | B — kiểm tra manifest và yêu cầu nghiên cứu | Hardware matrix, sơ đồ revision, bench log |
| Firmware, serial framing và logger | A — Embedded/Integration | B — test parser, sequence và data schema | Firmware commit, parser tests, raw bench data |
| Protocol, QC và split | B — Research/ML | A — xác nhận khả năng acquisition | Protocol version, QC rules, split manifest |
| Pipeline và baseline | B — Research/ML | A — kiểm tra khả năng chạy trên Pi | Config, model artifact, run registry, metrics |
| Deployment và end-to-end benchmark | A — Embedded/Integration | B — kiểm tra tính tương đương preprocessing/model | Replay log, latency log, CPU/RAM, failure tests |
| Báo cáo và kiểm tra claim-evidence | Cả hai | Review chéo bắt buộc | Claim-evidence matrix, review log, commit |
| An toàn và phê duyệt | Cả hai phối hợp; người có chuyên môn/GVHD review theo thẩm quyền | Người được nhà trường chỉ định | Safety checklist, approval/ethics record |

Mỗi kết quả quan trọng cần có người thực hiện và người kiểm tra độc lập. Người viết phần kết quả không nên là người duy nhất xác nhận số liệu hoặc cách diễn giải. Khi có bất đồng, lưu issue và quyết định thay vì sửa trực tiếp để làm mất dấu lịch sử.

## 9.4. Quản lý task, milestone và chất lượng

`TASK_TRACKER.xlsx` hiện có cấu trúc 12 tuần, 26 task và các sheet Dashboard, Master Task List, Weekly Sprint, Milestones, Risks, Deliverables và Research Progress. Snapshot trong workbook là bản khởi tạo: Dashboard ghi 26 task ở Backlog, 0 Done và các milestone Pending. Vì workbook tự ghi rõ đây là tracker khởi tạo, không dùng snapshot này để kết luận toàn dự án chưa làm gì; ngược lại, cũng không tự cập nhật task thành Done chỉ vì có một tài liệu liên quan. Nhóm cần reconcile từng task với evidence, acceptance criteria, reviewer và trạng thái mới trước khi dùng tracker làm báo cáo tiến độ chính thức.

Các quality gates trong workbook gồm phạm vi nghiên cứu, hardware validation, protocol/dataset, baseline tái lập, experimental validation, real-time demo, paper review và defense readiness. Tại thời điểm lập chương này, chưa có bằng chứng trong tracker để đánh dấu các gate đó Passed. Việc đã hoàn thành một số phân tích trên dữ liệu công khai không thay thế gate hardware validation, dataset protocol hoặc real-time demo.

Một task chỉ nên chuyển sang Done khi có đủ:
1. Deliverable cụ thể và đường dẫn truy xuất được.
2. Acceptance criteria được kiểm tra bằng bằng chứng.
3. Commit/run ID hoặc phiên bản tài liệu tương ứng.
4. Người review và ngày review.
5. Ghi chú blocker/deviation nếu có.

## 9.5. Rủi ro và nguồn lực

Các rủi ro ưu tiên trong giai đoạn tiếp theo gồm: cấu hình nguồn/cách ly chưa được review; khác revision hoặc không tương thích giữa sensor và shield; tín hiệu nhiễu hoặc saturation; thiếu điện cực; chưa hoàn tất yêu cầu đạo đức; data leakage do chia window sai; gesture khó phân biệt; latency hoặc buffer backlog trên Pi; literature gap chưa đủ mạnh; và trễ deadline.

Inventory khai báo có 30 điện cực. Một kịch bản dự toán trong đề cương cũ dùng giả định 12 người × 2 phiên × 3 cảm biến × 3 điện cực × hệ số dự phòng 1,10, tương đương khoảng 238 điện cực sau làm tròn. Đây chỉ là kịch bản tính nguồn lực, không phải cỡ mẫu đã duyệt, số người đã tuyển hoặc kế hoạch tiêu hao đã được nhà sản xuất xác nhận. Trước khi chốt protocol, cần xác minh cách dùng điện cực, số điện cực mỗi lần đặt, khả năng tái sử dụng theo hướng dẫn và ngân sách thực tế.

Nhóm nên ưu tiên hoàn tất H0/H1 và chốt research scope trước khi mở rộng thêm mô hình. Nếu nguồn lực hoặc thời gian không đủ, giảm số lớp cử chỉ hoặc số câu hỏi nghiên cứu theo quyết định được ghi nhận; không cắt bỏ bước an toàn, không dùng test set để chọn cấu hình và không tuyên bố kết quả chưa đo.

## 9.6. Kết luận chương

Tiến độ hiện tại thể hiện sự chuyển dịch từ nền tảng lý thuyết sang các khảo sát ngoại tuyến có cấu trúc, đồng thời hình thành hồ sơ quản lý, Literature Review, protocol dự thảo và báo cáo khoa học. Tuy nhiên, dự án vẫn còn một khoảng cách rõ ràng giữa bằng chứng trên dữ liệu công khai và kiểm chứng hệ thống phần cứng. Ưu tiên quản lý tiếp theo là cập nhật tracker theo evidence thật, xác minh phần cứng không gắn người, hoàn thiện phê duyệt/protocol và tổ chức review chéo. Không sử dụng tỷ lệ task, giờ kế hoạch hoặc phân công A/B như bằng chứng về tỷ lệ đóng góp cá nhân khi chưa có xác nhận.


---

# Chương 10. Kết luận và định hướng tiếp theo

## 10.1. Kết luận chung

Đồ án đã phát triển từ nền tảng nghiên cứu về nhận dạng cử chỉ bàn tay bằng tín hiệu điện cơ bề mặt (sEMG) sang các khảo sát ngoại tuyến có giao thức, chỉ số và hồ sơ kết quả riêng. Ba nhánh dữ liệu công khai — Ozdemir, DS1 và DS2 — được sử dụng để xem xét những khía cạnh khác nhau của bài toán: nhận dạng cử chỉ, tổng quát hóa giữa người dùng, hành vi trở về trạng thái nghỉ và đánh đổi giữa hiệu năng phân loại với độ tin cậy phát lệnh.

Các kết quả cho thấy accuracy hoặc balanced accuracy riêng lẻ chưa đủ mô tả khả năng sử dụng của hệ thống. Trên Ozdemir, hậu xử lý có thể giảm số cửa sổ và số đợt kích hoạt sai nhưng không loại bỏ được các đợt sai kéo dài. Trên DS1, kết quả trial-split của người đã xuất hiện trong huấn luyện cao hơn đáng kể so với đánh giá LOSO, cho thấy kết quả phụ thuộc mạnh vào phạm vi tổng quát hóa. Trên DS2, một số phương án cải thiện BA hoặc giảm số đợt sai nhưng đồng thời làm tăng FWR, số cửa sổ sai hoặc thời lượng lỗi. Vì vậy, đánh giá cần đồng thời xét chỉ số nhận dạng, chỉ số theo từng người/lớp, FWR, FER, thời lượng đợt sai và độ trễ.

Đóng góp hiện tại của nhóm là xây dựng và phân tích các giao thức đánh giá riêng cho ba nguồn dữ liệu, nhận diện những đánh đổi có thể bị che khuất khi chỉ xem accuracy, duy trì ranh giới giữa kết quả phát triển và đánh giá độc lập, và tạo cơ sở để chuyển sang kiểm chứng acquisition trên phần cứng. Các kết quả này là bằng chứng nghiên cứu ngoại tuyến; chúng không phải kết quả thu nhận từ MyoWare của nhóm.

## 10.2. Những nội dung đã hoàn thành và những nội dung chưa được xác nhận

**Bảng 20. Kết luận theo trạng thái bằng chứng**

| Hạng mục | Kết luận hiện tại |
|---|---|
| Nghiên cứu trên Ozdemir | Đã hoàn thành chuỗi khảo sát W01–W06 theo hồ sơ hiện có; N00_pp được giữ làm mốc nghiên cứu; chưa có cấu hình được xác nhận là production-ready |
| Nghiên cứu DS1 | Đã có trial-split, LOSO và chẩn đoán calibration; kết quả bước 0b chưa phải bằng chứng xác nhận hiệu chuẩn theo người; cần tái lập từ commit sạch |
| Nghiên cứu DS2 | Chuỗi v1.0–v1.5 đã được tổng kết; A00 được giữ làm research reference; không tiếp tục tuning trên cùng exploratory dataset; chưa chứng minh ưu thế thống kê của ba kênh |
| Literature Review | LR v2.2 đã có hệ thống candidate, claim và QA; vẫn OPEN, chưa có final inclusion, reviewer consensus hoặc PRISMA counts |
| Raspberry Pi | Đã có replay ngoại tuyến và benchmark một số thành phần tính toán; chưa có phép đo end-to-end trên luồng MyoWare trực tiếp |
| Phần cứng MyoWare | Đã nhận đủ inventory theo xác nhận của nhóm; chưa cấp nguồn hoặc bench test lần đầu; chưa có dữ liệu sinh học tự thu |
| Protocol đo người | Có bản dự thảo; chưa phải protocol đã phê duyệt; chưa xác nhận ethics/safety gate |
| Hệ thống hoàn chỉnh | Chưa đủ bằng chứng để tuyên bố hệ thống MyoWare–Arduino–Pi hoạt động thời gian thực hoặc đạt hiệu năng nhận dạng trên người tham gia |

Nhóm giữ N00_pp và A00 làm các mốc tham chiếu trong những nhánh tương ứng, không thay thế chỉ vì một cấu hình khác tăng một chỉ số đơn lẻ. Đây là quyết định quản lý bằng chứng trong phạm vi các khảo sát đã thực hiện, không phải tuyên bố hai cấu hình này tối ưu hoặc sẵn sàng triển khai.

## 10.3. Định hướng nghiên cứu và triển khai tiếp theo

Định hướng kỹ thuật được đề xuất là tiếp tục khảo sát hệ thống ba kênh chi phí thấp, hướng tới suy luận trên Raspberry Pi và đánh giá độ bền vững qua thay đổi phiên đặt cảm biến. Tuy nhiên, đây vẫn là hướng đề xuất cần được nhóm và GVHD chốt; không phải giả thuyết đã được xác nhận. Ba câu hỏi ưu tiên là:

1. **Acquisition và chất lượng tín hiệu:** cấu hình MyoWare–Arduino có tạo được stream ba kênh ổn định, có timestamp/sequence, kiểm soát được mất mẫu, jitter, clipping và độ lệch giữa kênh hay không?
2. **Tổng quát hóa và số kênh:** với cùng người, trial và split, tập con một, hai và ba kênh khác nhau thế nào về Macro-F1, balanced accuracy và độ tin cậy khi nghỉ? Kết quả có thay đổi khi chuyển sang phiên đặt điện cực mới hay không?
3. **Triển khai edge:** pipeline trên Raspberry Pi có đáp ứng yêu cầu latency end-to-end, CPU/RAM, throughput và recovery khi stream lỗi hay không?

Nếu nguồn lực không đủ để nghiên cứu cross-session, nhóm cần thu hẹp phạm vi và ghi rõ kết quả chỉ áp dụng cho giao thức/phiên đã đánh giá. Nếu chưa đáp ứng điều kiện an toàn hoặc phê duyệt, nhóm chỉ thực hiện kiểm tra bàn không gắn người và phát lại dữ liệu được phép; không thay thế bằng một tuyên bố về hiệu năng sinh học.

## 10.4. Kế hoạch công việc theo thứ tự phụ thuộc

**Bảng 21. Kế hoạch chuyển tiếp và điều kiện nghiệm thu**

| Giai đoạn | Công việc chính | Sản phẩm/bằng chứng đầu ra | Điều kiện chuyển tiếp |
|---|---|---|---|
| P1 — Xác minh phần cứng | Kiểm kê revision, datasheet, pinout, nguồn, ground, isolation; review sơ đồ | Hardware matrix, sơ đồ được review, checklist an toàn | Không cấp nguồn/kết nối người trước khi cấu hình bench được xác minh |
| P2 — Bench test | Thử một kênh rồi mở rộng; đo sampling, skew, serial throughput, jitter, loss, clipping | Bench log, raw test files, firmware/config commit | Đạt ngưỡng đã thống nhất hoặc có blocker và phương án xử lý |
| P3 — Hoàn thiện acquisition | Firmware frame, logger/parser, timestamp, manifest, QC tests | Firmware, parser tests, data schema, test report | Replay/bench stream không mất hoặc phát hiện lỗi theo tiêu chí đã định |
| P4 — Chốt nghiên cứu và protocol | Chốt RQ, gesture set, placement, sessions/trials, QC, split, metrics và thresholds | Protocol version được nhóm/GVHD review; hồ sơ phê duyệt phù hợp | Chỉ chuyển pilot khi các yêu cầu áp dụng về an toàn/đạo đức đã hoàn tất |
| P5 — Pilot có kiểm soát | Đánh giá chất lượng tín hiệu, khả năng phân biệt, fatigue và placement | Pilot report, deviation log, protocol revision | Review pilot và khóa protocol trước main collection |
| P6 — Thu và phân tích chính | Thu dữ liệu theo protocol; audit manifest; chia theo trial/session/subject; train và đánh giá | Dataset manifest, run registry, model/config, evaluation report | Test set độc lập; không leakage; kết quả tái lập và được review |
| P7 — Edge deployment | Export model, đồng nhất preprocessing, replay, benchmark end-to-end và recovery | Pi deployment package, latency/CPU/RAM logs, demo log | Có bằng chứng chạy trên thiết bị thật và xử lý được tình huống lỗi |
| P8 — Hoàn thiện luận văn | Review chéo, claim-evidence audit, sửa báo cáo, chuẩn bị bảo vệ | Bản luận văn, phụ lục, slide, demo và backup | Các claim chính có nguồn hoặc run ID; giới hạn được nêu rõ |

Các giai đoạn trên là thứ tự phụ thuộc, không phải cam kết ngày hoàn thành. Effort và deadline cần được cập nhật sau khi nhóm/GVHD xác nhận lịch học, nguồn lực, điều kiện phòng lab và phê duyệt.

## 10.5. Các nội dung cần xin ý kiến GVHD

Trước khi khóa protocol và mở các giai đoạn tiếp theo, nhóm cần xin ý kiến GVHD về các quyết định sau:

1. **Phạm vi đóng góp chính:** ưu tiên nghiên cứu tổng quát hóa qua phiên, channel ablation, độ tin cậy khi nghỉ hay benchmark edge; nội dung nào là mục tiêu chính và nội dung nào chỉ là mở rộng?
2. **Gesture set và vị trí cảm biến:** giữ tập cử chỉ ứng viên nào, cách xác định landmark và cách đánh giá tính lặp lại của placement?
3. **Thiết kế participant/session/trial:** số lượng dự kiến, số phiên, số lần lặp, thời lượng nghỉ và cách kiểm soát fatigue; các con số chỉ được khóa sau khi cân đối nguồn lực và yêu cầu phê duyệt.
4. **An toàn và đạo đức:** quy trình review cấu hình điện, nguồn, cách ly, USB/PC; yêu cầu của nhà trường/hội đồng; người có thẩm quyền ký duyệt và điều kiện dừng đo.
5. **Ngân sách điện cực và vật tư:** cách tính điện cực tiêu hao theo hướng dẫn nhà sản xuất, số phiên khả thi và phương án bổ sung nếu tồn kho không đủ.
6. **Tiêu chí đánh giá:** chọn primary metric; ngưỡng chấp nhận cho Macro-F1/BA, FWR, FER, thời lượng đợt sai, latency và tỷ lệ mất mẫu; chốt trước khi xem test set mới.
7. **Phạm vi Literature Review:** cách xử lý các bước còn mở của LR v2.2, yêu cầu reviewer độc lập và mức độ hoàn thiện cần có trước khi viết paper.
8. **Phạm vi demo và paper:** demo replay/bench hay demo thu trực tiếp; điều kiện nào cần đạt trước khi đưa claim triển khai hoặc chọn venue bài báo?

Các câu hỏi trên cần được ghi thành decision log có ID, phương án thay thế, bằng chứng, người duyệt và ngày quyết định. Không điều chỉnh ngưỡng sau khi đã xem kết quả test chỉ để một cấu hình được xem là đạt.

## 10.6. Giới hạn của kết luận

Kết luận của báo cáo bị giới hạn bởi khác biệt giữa ba bộ dữ liệu công khai, nhãn theo giao thức không đồng nhất với trạng thái sinh lý trực tiếp, số phiên độc lập còn hạn chế, một số phân tích mang tính khám phá và một số kết quả cần tái lập. Ngoài ra, nhóm chưa có dữ liệu MyoWare tự thu, chưa có bench validation và chưa có benchmark end-to-end từ cảm biến đến quyết định. Vì vậy, báo cáo không kết luận rằng mô hình đã tổng quát hóa tốt cho quần thể người dùng, không xác nhận một cấu hình tối ưu cho mọi điều kiện và không tuyên bố hệ thống đã sẵn sàng triển khai thực tế.

## 10.7. Kết luận cuối cùng

Giá trị chính của giai đoạn hiện tại là làm rõ sự khác biệt giữa một bộ phân loại đạt kết quả tốt trên dữ liệu đã có và một hệ thống có thể phát lệnh đáng tin cậy trong điều kiện sử dụng thực tế. Các khảo sát ngoại tuyến đã chỉ ra rằng khả năng nhận dạng, tổng quát hóa giữa người dùng và hành vi khi nghỉ có thể thay đổi theo những hướng khác nhau. Do đó, bước tiếp theo phải kiểm chứng đồng thời chất lượng tín hiệu, độ tin cậy của quyết định và chi phí triển khai.

Nhóm sẽ chỉ đưa ra kết luận về hệ thống MyoWare sau khi hoàn tất các bước xác minh phần cứng, protocol, thu nhận và đánh giá có kiểm soát. Mọi kết luận về paper hoặc triển khai sẽ được xây dựng từ kết quả có thể truy nguyên và tái lập, không từ thông số dự kiến hoặc kết quả ngoại tuyến được diễn giải vượt quá phạm vi.
