## Chương 8. Raspberry Pi và hệ MyoWare dự kiến

Nhóm đã phát lại dữ liệu có sẵn và đo thời gian tính toán của một số thành phần trên Raspberry Pi [10–12]. Hai phép thử này chưa kiểm chứng được toàn bộ đường thu trực tiếp từ MyoWare qua Arduino đến Pi. Theo khai báo nội bộ, nhóm đã tiếp nhận các thiết bị dự kiến. Hồ sơ quản lý ghi nhận số lượng nhưng chưa có nhật ký thử bàn xác minh hoạt động của hệ thu tích hợp [19].

### 8.1. Kiến trúc hệ thống mục tiêu

Kiến trúc đề xuất gồm ba cảm biến MyoWare 2.0, Arduino UNO R3 và shield tương ứng, đường truyền nối tiếp đến Raspberry Pi 4 Model B 8 GB, sau đó là các khối ghi dữ liệu, kiểm tra chất lượng, tiền xử lý, suy luận và hiển thị quyết định [18–20]. Đây chưa phải sơ đồ đấu nối đã được phê duyệt.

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

### 8.2. Bằng chứng triển khai hiện có

**Bảng 16. Ba tầng bằng chứng triển khai và phạm vi kết luận**

| Tầng kiểm tra | Bằng chứng hiện có | Có thể kết luận | Không thể kết luận |
|---|---|---|---|
| Phát lại ngoại tuyến trên Pi | Ozdemir W01 và lần lặp W02: mỗi lần phát lại đầy đủ có 31.996 quyết định; nhãn thô và nhãn sau làm mượt đều khớp bản tham chiếu [12] | Tái tạo được đầu ra tham chiếu với đầu vào đã tiền xử lý | Không phải accuracy nhận dạng hoặc kiểm chứng thu trực tiếp |
| Đo thời gian tính toán | Ozdemir, p95 trích đặc trưng và phân loại: W01 lần lượt 0,3463 và 0,0767 ms; W02 lần lượt 0,3571 và 0,0796 ms [12]. DS1: SVM huấn luyện trên toàn bộ dữ liệu, khoảng 10,25 MB; `predict()` trung bình 7,542 ms, p99 7,881 ms trên vector đặc trưng ngẫu nhiên [10] | Có số đo từng thành phần trên Pi theo từng cấu hình | Không cộng các p95 riêng lẻ để suy ra độ trễ đầu cuối |
| Thu trực tiếp MyoWare → Arduino → Pi | Chưa có log bench hoặc log thu trực tiếp được xác minh trong hồ sơ hiện tại | Chỉ có thể mô tả đây là kiến trúc và kế hoạch kiểm chứng | Chưa xác nhận sampling rate, độ lệch kênh, jitter, mất mẫu, clipping, latency, độ ổn định hoặc hiệu năng nhận dạng trên tín hiệu của nhóm |

Kết quả replay 100% ở Ozdemir là độ khớp giữa đầu ra tái tạo và bản tham chiếu trên dữ liệu đã tiền xử lý. Nó không có nghĩa mô hình phân loại đúng 100% cử chỉ. Tương tự, benchmark `predict()` của DS1 đo thời gian xử lý vector đặc trưng; nó không bao gồm thời gian chờ đủ cửa sổ, lấy mẫu, truyền serial, lọc, trích xuất đặc trưng, hậu xử lý và cập nhật giao diện.

Với **bản SVM đánh giá** của DS1, `predict()` trên PC và Pi cho accuracy 89,8388%. Trên cùng 32.319 cửa sổ, chọn lớp có xác suất lớn nhất từ `predict_proba` trên PC cho accuracy 89,9409%. Hai quy tắc cho nhãn khác nhau ở 149 cửa sổ [7, 10, 14]. Không quy chênh lệch này cho phần cứng Pi. Bản SVM huấn luyện lại trên toàn bộ dữ liệu để đo kích thước và thời gian tính toán không còn tập kiểm thử độc lập.

### 8.3. Các bước kiểm chứng phần cứng và phần mềm thu nhận

H0–H4 dưới đây là các bước kiểm tra kỹ thuật **đề xuất** cho hệ thu tích hợp, không thay thế sáu mốc nghiệm thu G1–G6 của dự án (mục 9.4). Trước khi thử bàn cần kiểm kê thiết bị, đối chiếu tài liệu và rà soát cấu hình. Chưa được thu tín hiệu trên người [9, 18–20].

#### H0 — Kiểm kê và xác minh tài liệu

- Ghi model, revision, số lượng, tình trạng vật lý và mã nhận dạng của từng thiết bị.
- Đối chiếu datasheet và hướng dẫn chính thức đúng phiên bản cho MyoWare 2.0, shield, Link Shield, Arduino UNO R3 và Raspberry Pi 4.
- Xác định rõ đường cấp nguồn, ground, mức điện áp, đầu ra tín hiệu, chế độ RAW/RECT/ENV, giới hạn đầu vào ADC và mọi yêu cầu cách ly.
- Lập sơ đồ kết nối được người có chuyên môn kiểm tra. Không suy ra pinout hoặc cách đấu từ hình minh họa không đúng revision.

#### H1 — Thử bàn không gắn người

Chỉ tiến hành sau khi hoàn tất kiểm tra tài liệu và đánh giá cấu hình bench. Bắt đầu với một kênh và một đường tín hiệu đã xác minh; sau đó mới mở rộng sang nhiều kênh. Ghi lại nguồn cấp, thiết bị đo, điều kiện thử, firmware, mã nguồn và kết quả.

Các phép đo tối thiểu gồm:
- Tốc độ mẫu thực tế từng kênh và độ ổn định theo thời gian.
- Thứ tự kênh, độ lệch thời gian giữa kênh và cách đóng gói frame.
- Throughput serial, baud rate thực tế, jitter, sequence gap, frame lỗi và dropped samples.
- Dải ADC, clipping/saturation, nhiễu nền, drift và hành vi khi đầu vào thay đổi.
- Khả năng phục hồi sau khi ngắt/kết nối lại, lỗi parser và buffer overflow.
- Tính toàn vẹn file ghi, timestamp, manifest và checksum.

Không giả định ba kênh được lấy mẫu đồng thời chỉ vì chúng được đọc trong cùng một vòng lặp. Nếu lấy tuần tự, cần đo và báo cáo skew.

#### H2 — Phần mềm thu nhận và kiểm thử dữ liệu

Logger cần lưu dữ liệu gốc trước mọi bước lọc hoặc chuẩn hóa. Schema ứng viên được mô tả trong `EXPERIMENT_PROTOCOL.md` gồm `sample_seq`, timestamp thiết bị/host và giá trị ADC từng kênh. Khi timestamp thiết bị không khả dụng, phải ghi rõ loại clock và giới hạn của timestamp host. Parser phải phát hiện frame thiếu, sai checksum nếu có, sequence reset/wrap, dữ liệu ngoài dải và khoảng mất mẫu.

Mỗi phiên ghi cần có manifest chứa mã người/phiên/trial giả danh, nhãn, sensor mode, sampling rate đo được, vị trí cảm biến, firmware commit, protocol version và quality flags. Thông tin nhận diện trực tiếp, nếu cần lưu theo quy định, phải tách khỏi dữ liệu nghiên cứu.

#### H3 — Rà soát an toàn, đạo đức và đo thử

`EXPERIMENT_PROTOCOL.md` hiện là bản dự thảo, chưa phải protocol đo người đã phê duyệt. Trước pilot cần xác định yêu cầu của nhà trường/hội đồng có thẩm quyền, đồng thuận tự nguyện, quyền rút lui, quy trình bảo mật và người review an toàn. Cần kiểm tra toàn bộ cấu hình gồm sensor, shield, Arduino, USB, máy tính, nguồn và đường nối đất; không mặc định nguồn USB hoặc pin tự động bảo đảm an toàn.

Chỉ sau khi các điều kiện áp dụng được đáp ứng mới xem xét pilot. Pilot dùng để đánh giá khả năng phân biệt cử chỉ, vị trí điện cực, fatigue, chất lượng tín hiệu và tiêu chí QC; không dùng làm tập kiểm thử cuối. Sau pilot phải review sai lệch và khóa gesture set, thời lượng, số phiên/lần lặp, tiêu chí loại và split trước main study.

#### H4 — Thu dữ liệu chính và kiểm chứng suy luận

Sau khi protocol được duyệt và khóa, nhóm mới thu dữ liệu chính. Chia train/validation/test theo trial, session hoặc subject trước khi windowing tùy câu hỏi nghiên cứu; không để các cửa sổ chồng lấp từ cùng trial đi qua nhiều split. Scaler, feature selection và tuning chỉ fit trong training folds.

Đánh giá trên Pi cần đo riêng:
- Acquisition throughput và dropped samples.
- Processing latency theo từng khâu.
- End-to-end latency từ mốc tham chiếu được định nghĩa trước đến quyết định đầu ra.
- p50, p95, p99, CPU, RAM, buffer backlog và thời gian phục hồi.
- Macro-F1, balanced accuracy, recall từng lớp, confusion matrix, FWR, FER và phân bố thời lượng đợt sai trên tập đánh giá khóa.

Không cộng các percentile của từng khâu để suy ra percentile end-to-end; cần đo trực tiếp toàn chuỗi bằng timestamp nhất quán.

### 8.4. Trạng thái hiện tại và điều kiện chuyển giai đoạn

Danh mục `HARDWARE_BOM` ghi nhận số lượng do nhóm khai báo; mục W07-HW-01 vẫn chờ bằng chứng kiểm kê và xác minh [19]. Vì vậy, **chưa xác minh hoạt động, khả năng tương thích và an toàn của hệ thu tích hợp**. Việc thiếu nhật ký không đủ để kết luận từng thiết bị chưa từng được cấp nguồn. Chưa có cơ sở đánh dấu H0–H4 đã đạt.

Việc chuyển sang thu người chỉ được xem xét khi có đủ: tài liệu đúng revision, sơ đồ và review an toàn, bench log đạt tiêu chí đã chốt, logger/parser được kiểm thử, protocol và yêu cầu đạo đức được đáp ứng, cùng người chịu trách nhiệm review. Nếu một điều kiện chưa đạt, nhóm phải dừng ở bench hoặc sửa thiết kế; không bỏ qua gate để kịp lịch.

### 8.5. Kết luận chương

Các kết quả replay và benchmark cho thấy Raspberry Pi 4 có thể thực hiện một số tác vụ xử lý và suy luận ngoại tuyến trong những cấu hình đã đo. Tuy nhiên, bằng chứng này chưa xác nhận hệ thống MyoWare–Arduino–Pi hoạt động thời gian thực. Bước tiếp theo có giá trị cao nhất không phải tiếp tục tối ưu mô hình trên dữ liệu công khai, mà là xác minh an toàn, đo đặc tính acquisition và tạo được một luồng dữ liệu có timestamp/manifest đáng tin cậy. Chỉ sau đó mới có thể đánh giá công bằng mô hình trên tín hiệu thực tế của nhóm.


---

## Chương 9. Tiến độ thực hiện và tổ chức công việc nhóm

Chương này mô tả tiến độ dựa trên bằng chứng có thể truy nguyên, phân biệt công việc đã thực hiện với kế hoạch chưa hoàn thành. Nhóm gồm hai thành viên. Các tài liệu quản lý hiện có xác định vai trò A/B ở mức phân công đề xuất, nhưng chưa đủ bằng chứng để quy đổi toàn bộ công việc thành giờ thực tế hoặc tỷ lệ đóng góp cá nhân. Vì vậy, chương không tự gán tên thành viên vào từng hạng mục khi chưa có nhật ký xác nhận.

### 9.1. Tiến độ theo nhóm công việc

**Bảng 17. Tổng hợp tiến độ và mức độ bằng chứng**

| Nhóm công việc | Công việc đã có bằng chứng | Trạng thái / phần còn thiếu |
|---|---|---|
| Định hướng và quản lý | Đã lập kế hoạch 16 tuần, hồ sơ quyết định và dự thảo giao thức [9, 19, 20] | Cần nhóm và GVHD thống nhất câu hỏi chính, tiêu chí nghiệm thu và giao thức |
| Tổng quan tài liệu | Bảng gốc LR v2.2 có 47 hồ sơ ứng viên, 49 dòng luận điểm và 564 dòng đánh giá chất lượng; bàn giao Pass14 ngày 16/12/2026 [3] | Chưa hoàn tất xuất dữ liệu, loại trùng, truy vết, sàng lọc độc lập và đồng thuận; chưa chốt danh sách bài cuối |
| Ozdemir | Đã thực hiện W01–W06 trên dữ liệu công khai; có baseline, phân tích lỗi theo thời gian, khảo sát lượng dữ liệu, hậu xử lý, phân tầng và hiệu chuẩn | Kết quả là nghiên cứu ngoại tuyến; chưa xác nhận cấu hình production-ready và không đại diện tín hiệu MyoWare |
| DS1 | Đã có pipeline nghiên cứu, trial split, LOSO và phân tích chẩn đoán hiệu chuẩn bước 0b | Bước 0b cần tái lập từ commit sạch; oracle chỉ có ý nghĩa chẩn đoán; không có mô hình thích nghi đã được xác nhận |
| DS2 | Hoàn thành khảo sát kỹ thuật v1.0–v1.5; giữ A00 làm mốc sau khi đánh giá lựa chọn lồng nhau và tập con kênh [8, 17] | Đề xuất tạm dừng tinh chỉnh trên cùng dữ liệu đang chờ GVHD xem xét (D19 [20]); chưa xác nhận độc lập |
| Raspberry Pi | Đã có replay ngoại tuyến và một số benchmark tính toán trên Pi | Chưa có benchmark end-to-end từ MyoWare; chưa đo acquisition trực tiếp |
| Phần cứng | Đã có danh mục thiết bị theo khai báo của nhóm [19] | Chưa có nhật ký xác minh hệ thu MyoWare tích hợp |
| Dataset tự thu | Đã có bản dự thảo protocol và schema/manifest đề xuất | Chưa có dữ liệu MyoWare của nhóm; protocol đo người chưa được phê duyệt; chưa có pilot hoặc main collection |
| Báo cáo | Đã có bản thảo Chương 1–10 | Còn ghép bản nộp, dàn trang và kiểm tra chéo |

Các kết quả Ozdemir, DS1 và DS2 là ba nhánh nghiên cứu trên dữ liệu công khai. Chúng không được tính là dữ liệu tự thu và không làm cho quality gate thu nhận phần cứng hoặc dataset tự thu tự động chuyển sang Passed.

### 9.2. Dòng thời gian theo bằng chứng

**Bảng 18. Các mốc có thể xác định từ hồ sơ dự án**

| Mốc | Công việc / bằng chứng | Cách diễn giải |
|---|---|---|
| 25/11/2026 | PROJECT_CONTEXT v1.0 được khởi tạo | Mốc tạo bộ tài liệu quản lý; không phải ngày bắt đầu mọi công việc nghiên cứu |
| W01–W06, theo nhật ký nghiên cứu | Ozdemir: baseline và replay, phân tích lỗi, scaling, hậu xử lý, phân tầng, calibration | Chuỗi khảo sát được lưu theo weekly reports; không suy ra tất cả hoàn thành trong đúng tuần lịch |
| 03/12/2026 | DS2 v1.5 run được ghi nhận | Mốc kết quả DS2 hiện dùng trong Chương 6 |
| W07 | Bàn giao kết quả DS2 và lập kế hoạch kiểm tra hệ thu [19] | Mốc quản lý, không đồng nghĩa toàn bộ công việc đã được nghiệm thu |
| 16/12/2026 | LR Pass14 và PR #19 được ghi nhận đã merge | LR v2.2 vẫn OPEN, không phải systematic review hoàn tất |
| 20/12/2026 | DS1 calibration diagnostic bước 0b được ghi nhận | Kết quả sơ bộ; cần tái lập từ commit sạch trước khi dùng làm bằng chứng cuối |
| 21/12/2026 | Mốc tổng hợp báo cáo | Đã có bản thảo 10 chương; chưa có nhật ký kiểm chứng toàn bộ hệ thu |

Không dùng tuần kế hoạch để thay thế ngày hoàn thành thực tế. Những hạng mục chỉ có trạng thái Planned/Backlog/Pending phải được ghi là kế hoạch hoặc chưa xác minh, kể cả khi có công việc liên quan đã diễn ra ở một nhánh khác.

### 9.3. Phân công và cơ chế kiểm tra chéo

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

### 9.4. Tiến độ theo kế hoạch 16 tuần và điều kiện nghiệm thu

Nhóm sử dụng sổ quản lý 16 tuần gồm 23 trang tính và 72 đầu việc [19]. Sau đối soát ngày 21/12/2026, tại mốc kế hoạch W07 có 8 việc hoàn thành có bằng chứng, 5 việc chờ rà soát, 2 việc đang thực hiện và 57 việc chưa bắt đầu. Có 25 việc quá hạn theo tuần ghi nhận. Quá hạn là chỉ báo lịch trình, không phải nhóm trạng thái để cộng vào tổng số việc. **8/72 = 11,11% là tỷ lệ đầu việc được đánh dấu hoàn thành, không phải tỷ lệ hoàn thành đồ án.**

Chiến lược tìm kiếm tài liệu (WP01-02) đã chuyển sang chờ rà soát; kiểm tra DOI (WP01-03) đang thực hiện. Nhật ký đã bổ sung kết quả Ozdemir W06, DS1 và bản thảo báo cáo tiến độ. Các sản phẩm này không thay thế yêu cầu nghiệm thu dữ liệu tự thu, luận văn hay bài báo. Trở ngại khi xuất dữ liệu PubMed được ghi riêng trong nhật ký W07, không phải một đầu việc bị chặn trong bảng nhiệm vụ chính.

Tổng thời gian dự kiến là 143,5 giờ cho vai trò A và 157 giờ cho vai trò B. Đây không phải giờ thực tế. Bản kế hoạch 12 tuần đã được lưu trữ và không dùng để báo cáo trạng thái hiện hành.

Theo `MILESTONES_GATES` [19], cả sáu mốc đều ở trạng thái **NO-GO** tại W07:

- **G1 — Phần cứng:** xác minh cấu hình, an toàn và khả năng thu ba kênh; đo tốc độ và độ dao động thời gian lấy mẫu.
- **G2 — Giao thức:** đáp ứng yêu cầu đạo đức, đồng thuận, vật tư và đánh giá thử trước khi khóa giao thức chính.
- **G3 — Mô hình cơ sở:** kiểm tra chất lượng dữ liệu tự thu, cách chia nhóm và khả năng tái lập. Kết quả trên dữ liệu công khai không thay thế mốc này.
- **G4 — Bằng chứng khoa học:** đánh giá khác phiên, hiệu chuẩn, tập con kênh và độ bất định.
- **G5 — Trình diễn:** kiểm chứng luồng trực tiếp từ bộ chuyển đổi tín hiệu đến giao diện, độ trễ đầu cuối và xử lý lỗi.
- **G6 — Sẵn sàng nộp bản thảo:** hoàn tất hồ sơ nghiên cứu và rà soát của hai tác giả cùng GVHD. Đây không phải xác nhận bài đã được nộp hoặc chấp nhận.

Chỉ nên đánh dấu hoàn thành khi có sản phẩm truy xuất được, bằng chứng đạt tiêu chí nghiệm thu, mã phiên bản hoặc lần chạy, người kiểm tra và ngày kiểm tra. Ghi lại các sai lệch hoặc trở ngại nếu có.

### 9.5. Rủi ro và nguồn lực

Các rủi ro ưu tiên trong giai đoạn tiếp theo gồm: cấu hình nguồn/cách ly chưa được review; khác revision hoặc không tương thích giữa sensor và shield; tín hiệu nhiễu hoặc saturation; thiếu điện cực; chưa hoàn tất yêu cầu đạo đức; data leakage do chia window sai; gesture khó phân biệt; latency hoặc buffer backlog trên Pi; literature gap chưa đủ mạnh; và trễ deadline.

Theo `HARDWARE_BOM` [19], tồn kho khai báo là 30 điện cực dùng một lần. Kịch bản 12 người × 2 phiên × 3 cảm biến × 3 điện cực × 1,10 dự phòng cho kết quả 237,6, làm tròn lên 238 điện cực, chênh 208 so với tồn kho. Đây là dự toán, không phải cỡ mẫu hay ngân sách đã duyệt. Cần xác minh số điện cực mỗi lần đặt và chi phí thực tế trước khi chốt giao thức.

Nhóm nên ưu tiên hoàn tất H0/H1 và thống nhất phạm vi nghiên cứu trước khi khảo sát thêm mô hình. Nếu nguồn lực hoặc thời gian không đủ, có thể đề xuất giảm số lớp cử chỉ hoặc số câu hỏi nghiên cứu; không cắt bỏ bước an toàn hoặc dùng tập kiểm thử để chọn cấu hình.

### 9.6. Kết luận chương

Tiến độ hiện tại thể hiện sự chuyển dịch từ nền tảng lý thuyết sang các khảo sát ngoại tuyến có cấu trúc, đồng thời hình thành hồ sơ quản lý, Literature Review, protocol dự thảo và báo cáo khoa học. Tuy nhiên, dự án vẫn còn một khoảng cách rõ ràng giữa bằng chứng trên dữ liệu công khai và kiểm chứng hệ thống phần cứng. Ưu tiên quản lý tiếp theo là cập nhật tracker theo evidence thật, xác minh phần cứng không gắn người, hoàn thiện phê duyệt/protocol và tổ chức review chéo. Không sử dụng tỷ lệ task, giờ kế hoạch hoặc phân công A/B như bằng chứng về tỷ lệ đóng góp cá nhân khi chưa có xác nhận.


---

## Chương 10. Kết luận và định hướng tiếp theo

### 10.1. Kết luận chung

Đồ án đã phát triển từ nền tảng nghiên cứu về nhận dạng cử chỉ bàn tay bằng tín hiệu điện cơ bề mặt (sEMG) sang các khảo sát ngoại tuyến có giao thức, chỉ số và hồ sơ kết quả riêng. Ba nhánh dữ liệu công khai — Ozdemir, DS1 và DS2 — được sử dụng để xem xét những khía cạnh khác nhau của bài toán: nhận dạng cử chỉ, tổng quát hóa giữa người dùng, hành vi trở về trạng thái nghỉ và đánh đổi giữa hiệu năng phân loại với độ tin cậy phát lệnh.

Accuracy và BA không phản ánh đầy đủ khả năng sử dụng của hệ thống. Trên Ozdemir, hậu xử lý giảm số đợt sai nhưng vẫn để lại lỗi kéo dài [11, 12]. Trên DS1, accuracy theo cửa sổ ở người đã biết cao hơn giá trị trung bình LOSO theo người. Hai giao thức khác cả cách chia lẫn cách tổng hợp, nên chênh lệch này chỉ có ý nghĩa mô tả [14]. Trên DS2, quy trình chọn lồng nhau giảm số đợt sai nhưng làm tăng tỷ lệ cửa sổ nghỉ bị nhận nhầm và tổng thời lượng sai quy đổi [17]. Khi đánh giá hệ thống phát lệnh, cần báo cáo cả kết quả theo người, theo lớp, hành vi khi nghỉ và độ trễ.

Đóng góp hiện tại của nhóm là xây dựng và phân tích các giao thức đánh giá riêng cho ba nguồn dữ liệu, nhận diện những đánh đổi có thể bị che khuất khi chỉ xem accuracy, duy trì ranh giới giữa kết quả phát triển và đánh giá độc lập, và tạo cơ sở để chuyển sang kiểm chứng acquisition trên phần cứng. Các kết quả này là bằng chứng nghiên cứu ngoại tuyến; chúng không phải kết quả thu nhận từ MyoWare của nhóm.

### 10.2. Những nội dung đã hoàn thành và những nội dung chưa được xác nhận

**Bảng 20. Kết luận theo trạng thái bằng chứng**

| Hạng mục | Kết luận hiện tại |
|---|---|
| Nghiên cứu trên Ozdemir | Đã hoàn thành chuỗi khảo sát W01–W06 theo hồ sơ hiện có; N00_pp được giữ làm mốc nghiên cứu; chưa có cấu hình được xác nhận là production-ready |
| Nghiên cứu DS1 | Đã có trial-split, LOSO và chẩn đoán calibration; kết quả bước 0b chưa phải bằng chứng xác nhận hiệu chuẩn theo người; cần tái lập từ commit sạch |
| Nghiên cứu DS2 | Đã tổng kết v1.0–v1.5 và giữ A00 làm mốc. Đề xuất dừng tinh chỉnh trên cùng dữ liệu đang chờ GVHD xem xét [20]. Chưa xác nhận ưu thế của ba kênh so với hai kênh |
| Literature Review | LR v2.2 đã có hệ thống candidate, claim và QA; vẫn OPEN, chưa có final inclusion, reviewer consensus hoặc PRISMA counts |
| Raspberry Pi | Đã có replay ngoại tuyến và benchmark một số thành phần tính toán; chưa có phép đo end-to-end trên luồng MyoWare trực tiếp |
| Phần cứng MyoWare | Đã ghi nhận danh mục thiết bị theo khai báo [19]; chưa có nhật ký kiểm chứng toàn bộ hệ thu hoặc dữ liệu tự thu theo giao thức được phê duyệt |
| Protocol đo người | Có bản dự thảo; chưa phải protocol đã phê duyệt; chưa xác nhận ethics/safety gate |
| Hệ thống hoàn chỉnh | Chưa đủ bằng chứng để tuyên bố hệ thống MyoWare–Arduino–Pi hoạt động thời gian thực hoặc đạt hiệu năng nhận dạng trên người tham gia |

Nhóm giữ N00_pp và A00 làm các mốc tham chiếu trong những nhánh tương ứng, không thay thế chỉ vì một cấu hình khác tăng một chỉ số đơn lẻ. Đây là quyết định quản lý bằng chứng trong phạm vi các khảo sát đã thực hiện, không phải tuyên bố hai cấu hình này tối ưu hoặc sẵn sàng triển khai.

### 10.3. Định hướng nghiên cứu và triển khai tiếp theo

**Hướng chính đề xuất là nhận dạng sEMG ba kênh khác phiên với hiệu chuẩn nhẹ.** Sau khi tháo và đặt lại điện cực trên cùng người, một đoạn hiệu chuẩn ngắn ở đầu phiên mới có cải thiện khả năng nhận dạng mà vẫn kiểm soát được kích hoạt sai hay không? Đây là câu hỏi cần nhóm và GVHD thống nhất, chưa phải kết quả đã xác nhận [19, 20].

Phép thử đề xuất giữ riêng phiên đánh giá, dùng cùng tập lần lặp để so sánh mô hình chung với phương án có hiệu chuẩn. Cần chốt trước thời lượng, loại thông tin được phép dùng và tiêu chí chấp nhận. Đoạn hiệu chuẩn không được tính vào vùng chấm điểm. Không dùng nhãn của phần kiểm thử để chọn cấu hình.

- **Mục tiêu phụ:** đánh giá FWR, FER, thời lượng lỗi và độ trễ khi bắt đầu và kết thúc cử chỉ.
- **Phân tích hỗ trợ:** so sánh mô hình chung với mô hình cá nhân hóa và các tập con một, hai, ba kênh trên cùng người, phiên và lần lặp.
- **Điều kiện kỹ thuật:** xác minh luồng thu, dấu thời gian, mất mẫu và độ lệch kênh; đo độ trễ đầu cuối và tài nguyên trên Pi.

Nếu đủ điều kiện thu nhưng không đủ nguồn lực cho nhiều phiên, phương án dự phòng là đánh giá nhận dạng ba kênh trong phạm vi phiên đã đo, tập trung vào kích hoạt sai và độ trễ. Không suy rộng kết quả sang phiên mới. Nếu chưa đủ điều kiện an toàn hoặc phê duyệt, nhóm chỉ thử bàn không gắn người và phát lại dữ liệu được phép [9].

### 10.4. Kế hoạch công việc theo thứ tự phụ thuộc

**Bảng 21. Kế hoạch chuyển tiếp và điều kiện nghiệm thu**

| Giai đoạn | Công việc chính | Sản phẩm/bằng chứng đầu ra | Điều kiện chuyển tiếp |
|---|---|---|---|
| P1 — Xác minh phần cứng | Đối chiếu phiên bản, tài liệu, nguồn, nối đất, cách ly và sơ đồ | Danh mục thiết bị, sơ đồ đã rà soát, danh sách kiểm tra an toàn | Chỉ chuyển sang thử bàn không gắn người khi cấu hình thử đã được xác minh |
| P2 — Thử bàn | Kiểm tra từng kênh rồi nhiều kênh; đo tốc độ, độ lệch, mất mẫu và bão hòa | Nhật ký, dữ liệu thử, phiên bản phần mềm và cấu hình | Đạt ngưỡng đã thống nhất; nếu chưa đạt, ghi nguyên nhân, khắc phục và thử lại trước khi nghiệm thu |
| P3 — Hoàn thiện acquisition | Firmware frame, logger/parser, timestamp, manifest, QC tests | Firmware, parser tests, data schema, test report | Replay/bench stream không mất hoặc phát hiện lỗi theo tiêu chí đã định |
| P4 — Chốt nghiên cứu và protocol | Chốt RQ, gesture set, placement, sessions/trials, QC, split, metrics và thresholds | Protocol version được nhóm/GVHD review; hồ sơ phê duyệt phù hợp | Chỉ chuyển pilot khi các yêu cầu áp dụng về an toàn/đạo đức đã hoàn tất |
| P5 — Pilot có kiểm soát | Đánh giá chất lượng tín hiệu, khả năng phân biệt, fatigue và placement | Pilot report, deviation log, protocol revision | Review pilot và khóa protocol trước main collection |
| P6 — Thu và phân tích chính | Thu dữ liệu theo protocol; audit manifest; chia theo trial/session/subject; train và đánh giá | Dataset manifest, run registry, model/config, evaluation report | Test set độc lập; không leakage; kết quả tái lập và được review |
| P7 — Edge deployment | Export model, đồng nhất preprocessing, replay, benchmark end-to-end và recovery | Pi deployment package, latency/CPU/RAM logs, demo log | Có bằng chứng chạy trên thiết bị thật và xử lý được tình huống lỗi |
| P8 — Hoàn thiện luận văn | Review chéo, claim-evidence audit, sửa báo cáo, chuẩn bị bảo vệ | Bản luận văn, phụ lục, slide, demo và backup | Các claim chính có nguồn hoặc run ID; giới hạn được nêu rõ |

Các giai đoạn trên mô tả thứ tự phụ thuộc, không phải cam kết ngày hoàn thành. Nhóm sẽ cập nhật khối lượng công việc và thời hạn sau khi thống nhất với GVHD về lịch học, nguồn lực, điều kiện phòng thí nghiệm và các phê duyệt cần thiết.

### 10.5. Các nội dung cần xin ý kiến GVHD

Trước khi khóa protocol và mở các giai đoạn tiếp theo, nhóm cần xin ý kiến GVHD về các quyết định sau:

1. **Phạm vi đóng góp chính:** có chọn nhận dạng khác phiên với hiệu chuẩn nhẹ làm trọng tâm và giới hạn phân tích số kênh ở mức hỗ trợ như mục 10.3 không?
2. **Gesture set và vị trí cảm biến:** giữ tập cử chỉ ứng viên nào, cách xác định landmark và cách đánh giá tính lặp lại của placement?
3. **Thiết kế participant/session/trial:** số lượng dự kiến, số phiên, số lần lặp, thời lượng nghỉ và cách kiểm soát fatigue; các con số chỉ được khóa sau khi cân đối nguồn lực và yêu cầu phê duyệt.
4. **An toàn và đạo đức:** quy trình review cấu hình điện, nguồn, cách ly, USB/PC; yêu cầu của nhà trường/hội đồng; người có thẩm quyền ký duyệt và điều kiện dừng đo.
5. **Ngân sách điện cực và vật tư:** cách tính điện cực tiêu hao theo hướng dẫn nhà sản xuất, số phiên khả thi và phương án bổ sung nếu tồn kho không đủ.
6. **Tiêu chí đánh giá:** chọn primary metric; ngưỡng chấp nhận cho Macro-F1/BA, FWR, FER, thời lượng đợt sai, latency và tỷ lệ mất mẫu; chốt trước khi xem test set mới.
7. **Phạm vi Literature Review:** cách xử lý các bước còn mở của LR v2.2, yêu cầu reviewer độc lập và mức độ hoàn thiện cần có trước khi viết paper.
8. **Phạm vi demo và paper:** demo replay/bench hay demo thu trực tiếp; điều kiện nào cần đạt trước khi đưa claim triển khai hoặc chọn venue bài báo?
9. **Tiêu chí DS1 bước 0b:** xử lý thế nào khi mức tăng quan sát 3,05 pp nằm giữa ngưỡng G0 là 3,0 pp và ngưỡng cải tiến 3,5 pp cho 16 người [15]? Cần thống nhất quy tắc cho lần đánh giá tiếp theo, không hồi tố kết quả hiện tại thành đạt.

Các câu hỏi trên cần được ghi thành decision log có ID, phương án thay thế, bằng chứng, người duyệt và ngày quyết định. Không điều chỉnh ngưỡng sau khi đã xem kết quả test chỉ để một cấu hình được xem là đạt.

### 10.6. Giới hạn của kết luận

Kết luận của báo cáo bị giới hạn bởi khác biệt giữa ba bộ dữ liệu công khai, nhãn theo giao thức không đồng nhất với trạng thái sinh lý trực tiếp, số phiên độc lập còn hạn chế, một số phân tích mang tính khám phá và một số kết quả cần tái lập. Ngoài ra, nhóm chưa có dữ liệu MyoWare tự thu, chưa có bench validation và chưa có benchmark end-to-end từ cảm biến đến quyết định. Vì vậy, báo cáo không kết luận rằng mô hình đã tổng quát hóa tốt cho quần thể người dùng, không xác nhận một cấu hình tối ưu cho mọi điều kiện và không tuyên bố hệ thống đã sẵn sàng triển khai thực tế.

### 10.7. Kết luận cuối cùng

Giá trị chính của giai đoạn hiện tại là làm rõ sự khác biệt giữa một bộ phân loại đạt kết quả tốt trên dữ liệu đã có và một hệ thống có thể phát lệnh đáng tin cậy trong điều kiện sử dụng thực tế. Các khảo sát ngoại tuyến đã chỉ ra rằng khả năng nhận dạng, tổng quát hóa giữa người dùng và hành vi khi nghỉ có thể thay đổi theo những hướng khác nhau. Do đó, bước tiếp theo phải kiểm chứng đồng thời chất lượng tín hiệu, độ tin cậy của quyết định và chi phí triển khai.

Nhóm sẽ chỉ đưa ra kết luận về hệ thống MyoWare sau khi hoàn tất các bước xác minh phần cứng, protocol, thu nhận và đánh giá có kiểm soát. Mọi kết luận về paper hoặc triển khai sẽ được xây dựng từ kết quả có thể truy nguyên và tái lập, không từ thông số dự kiến hoặc kết quả ngoại tuyến được diễn giải vượt quá phạm vi.

## Tài liệu tham khảo

### Nghiên cứu và tài liệu kỹ thuật

- [4] Shinde và cộng sự (2026). [Confidence-gated temporal voting for EMG-based prosthetic arm control: a low-cost end-to-end pipeline with quantified rejection behaviour](https://doi.org/10.3389/fresc.2026.1864998). *Frontiers in Rehabilitation Sciences*, Bảng 9, trang 13.
- [18] MyoWare. [Advanced Guide, phiên bản 2.0](MyoWare_v2_AdvancedGuide-Updated.pdf), phần nguyên lý và các dạng tín hiệu đầu ra. Cần đối chiếu phiên bản thiết bị trước khi áp dụng.
- [21] Hồ sơ LR007. [Độ chính xác có điều kiện và độ bao phủ](https://doi.org/10.1007/s11517-026-03704-y).
- [22] Hồ sơ LR033. [Đánh giá lỗi khi nghỉ và chuyển động](https://doi.org/10.3389/fnbot.2017.00051).
- [23] Hồ sơ LR037. [So sánh đánh giá ngoại tuyến và trực tuyến](https://doi.org/10.3390/s21165677).
- [24] Hồ sơ LR032. [Nhận dạng cử chỉ rời rạc trên người mới](https://doi.org/10.3389/fbioe.2024.1463377).
- [25] Hồ sơ LR047. [Đánh giá chuyển trạng thái và độ ổn định](https://arxiv.org/abs/2409.14169v1), bản thảo tác giả, chưa đối chiếu đầy đủ phiên bản xuất bản.

### Nguồn dữ liệu và hồ sơ thực nghiệm

- [6] [Dữ liệu Ozdemir v2](https://doi.org/10.17632/ckwc76xr2z.2); nhóm đồ án, [nhật ký W01–W06](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md).
- [7] Nhóm đồ án. [Giao thức DS1 và kết quả LOSO](../research/DS1/emg_pipeline/reports/STATUS_AND_ROADMAP.md), [chẩn đoán bước 0b](../research/DS1/emg_pipeline/reports/diag_low_subjects.md).
- [8] [Bài mô tả dữ liệu DS1 và DS2](https://doi.org/10.3390/data10120194); nhóm đồ án, [kết quả DS2 v1.0–v1.5](../research/DS2/DS2_RESEARCH_RESULTS.md).
- [10] Nhóm đồ án. [Nhật ký đo DS1 trên Raspberry Pi](../research/DS1/artifacts/emg_pipeline/Pi_deployment_result.txt).
- [11] Nhóm đồ án. [Ozdemir, nhật ký tích lũy W01–W06, v1.5](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md), 30/11/2026; [báo cáo tổng kết](../research/Ozdemir/weekly_report_06/Ozdemir_Research_Summary_W01-W06.docx).
- [12] Nhóm đồ án. [Ozdemir W02, nhật ký W02-E01 đến W02-E05](../research/Ozdemir/weekly_report_02/RESULTS_LOG.md), 25/11/2026; [báo cáo phân tích lỗi](../research/Ozdemir/weekly_report_02/Weekly_Report_02_Ozdemir_4CH_Failure_Analysis.pdf), trang 11–19.
- [13] Nhóm đồ án. [Notebook W04](../research/Ozdemir/weekly_report_04/ozdermir-2022-week-4.ipynb), [W05](../research/Ozdemir/weekly_report_05/ozdemir-2022-week-5-hierarchical-classification.ipynb) và [W06](../research/Ozdemir/weekly_report_06/ozdemir-2022-week-6-calibration-robustness.ipynb).
- [14] Nhóm đồ án. DS1 bước 0: [báo cáo chia theo lần lặp](../research/DS1/artifacts/emg_pipeline/train_report.json), [tổng hợp LOSO](../research/DS1/artifacts/emg_pipeline/loso/loso_summary.csv), [kiểm định ghép cặp](../research/DS1/artifacts/emg_pipeline/loso/loso_paired_tests.csv), [bảng đối chiếu luận điểm và nguồn](../research/DS1/emg_pipeline/reports/CLAIMS_TO_SOURCES.csv).
- [15] Nhóm đồ án. DS1 bước 0b: [danh sách khóa](../research/DS1/emg_pipeline/reports/lockbox.json), [nhật ký E0b](../research/DS1/emg_pipeline/reports/experiments.csv), [bảng so sánh hiệu chuẩn](../research/DS1/artifacts/emg_pipeline/step0b/compare/oracle_vs_global_summary.csv) và [phân tích chẩn đoán](../research/DS1/emg_pipeline/reports/diag_low_subjects.md), 20/12/2026.
- [16] Nhóm đồ án. DS2: hồ sơ đối chiếu nguồn [v1.1](../research/DS2/v1.1/) và [v1.2](../research/DS2/v1.2/); khảo sát chuẩn hóa [v1.3](../research/DS2/v1.3/) và xác suất tiên nghiệm [v1.4](../research/DS2/v1.4/).
- [17] Nhóm đồ án. DS2, lần chạy `DS2_3CH_v1_5_20261203T061755651917Z`, 03/12/2026: [notebook v1.5](../research/DS2/v1.5/ds2-2025-3ch%20%284%29.ipynb) và [ZIP SUMMARY](../research/DS2/v1.5/DS2_3CH_v1_5_20261203T061755651917Z_SUMMARY.zip). Các bảng sử dụng `metrics/inner_candidates.csv`, `outer_summary.csv`, `outer_guardrails.csv`, `per_subject.csv`, `per_trial.csv`, `rest_context.csv`, `channel_ablation.csv` và `paired_descriptive.csv` trong thư mục `metrics` của lần chạy.

### Hồ sơ đồ án, tổng quan và quản lý

- [1] Dương Quốc Thịnh và Trương Quốc Thịnh. [Thuyết minh Đồ án 1](23521498_DuongQuocThinh_23521516_TruongQuocThinh_Baocao.pdf), mục B1–B3.
- [2] Dương Quốc Thịnh và Trương Quốc Thịnh. [Slide Đồ án 1](23521498_DuongQuocThinh_23521516_TruongQuocThinh.pdf), 26/05/2026, trang 8–18.
- [3] Nhóm đồ án. [LR v2.2 — bảng gốc](../paper/literature/LR_v2.2/README.md), [Pass14](../paper/literature/LR_v2.2/PASS14_HANDOFF.md) và [trạng thái rà soát](../paper/literature/LR_v2.2/EXIT_REGISTER_14.md), 16/12/2026.
- [5] Nhóm đồ án. [Ma trận tổng hợp bằng chứng](../paper/literature/LR_v2.2/EVIDENCE_SYNTHESIS.md).
- [9] Nhóm đồ án. [Dự thảo giao thức thu và đánh giá](EXPERIMENT_PROTOCOL.md), chưa phê duyệt thu trên người.
- [19] Nhóm đồ án. [Sổ quản lý 16 tuần cho hai thành viên](../project_management/sEMG_Project_Management_16Week_2Members.xlsx), mốc W07: `START_HERE`, `MASTER_BACKLOG`, `MILESTONES_GATES`, `HARDWARE_BOM`, `W07_EVIDENCE` và `W07_ACTION_PLAN`.
- [20] Nhóm đồ án. [Bối cảnh và danh mục thiết bị](PROJECT_CONTEXT.md); [nhật ký quyết định nghiên cứu](RESEARCH_DECISIONS.md), đặc biệt D15–D21. Trạng thái đề xuất không thay thế phê duyệt của GVHD.
