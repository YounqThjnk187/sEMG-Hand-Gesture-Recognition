# 04 — DATASET DESIGN & EXPERIMENTAL PROTOCOL

> **sEMG Hand Gesture Recognition – Graduation Thesis**  
> Phiên bản: **v0.1.0 – Draft / Proposed** | Ngày: 01/12/2026  
> Phạm vi: 3-channel MyoWare 2.0, Arduino UNO R3, Raspberry Pi 4 Model B (8 GB)  
> Nhân lực: 2 thành viên (A/B) | Owner: A + B | Reviewer: GVHD / người phụ trách an toàn / đơn vị đạo đức có thẩm quyền  
> **Không phải protocol đo người đã được phê duyệt.** Không bắt đầu đo người trước khi hoàn thành Safety & Ethics Gate.

---

## 0. Document control & executive summary

### 0.1. Mục đích

Tài liệu chuyển thiết kế nghiên cứu giai đoạn 04 thành một đặc tả dataset, SOP (Standard Operating Procedure), kế hoạch kiểm soát chất lượng và phân tích khoa học có thể review, version hóa và tái lập. Đây là tài liệu thiết kế chi tiết đi kèm `EXPERIMENT_PROTOCOL.md`, không thay thế phê duyệt chính thức của nhà trường. Các con số là kế hoạch, không phải kết quả thu được.

Mục tiêu: kiểm tra tính khả thi của hệ thống sEMG 3 kênh; xây dựng dataset có nguồn gốc rõ ràng để đánh giá gesture recognition; so sánh 1/2/3 kênh trên cùng trial; khảo sát biến thiên giữa phiên và người; chuẩn bị cho Signal Processing & Machine Learning (giai đoạn 05) và edge deployment (giai đoạn 06). Không cam kết novelty, accuracy hay công bố quốc tế.

### 0.2. Tóm tắt cấu hình khuyến nghị

| Thành phần | Pilot ban đầu | Main study ứng viên |
|---|---|---|
| Participants | 2 thành viên tự nguyện, nếu được phép | 12 người mới, mục tiêu theo nguồn lực |
| Sessions/người | 1, bổ sung 1 nếu khả thi | 3, cách nhau 1–3 ngày |
| Gesture classes | G00 Rest, G01 Fist, G02 Open Hand, G03 Wrist Flexion, G04 Wrist Extension | 5 lớp đã freeze sau pilot |
| Repetitions/class/session | 6 | 10 |
| Trial count | 60 | 1.800 |
| Thời gian trial | 9 s | 9 s |
| Điện cực tối thiểu | 18 | 324, chưa tính pilot |
| Placement | P01: FDS region, FCR region, EDC region | Cấu hình được pilot xác nhận |
| Signal mode, fs/channel, baud | TBD sau bench | Freeze một cấu hình đã xác minh |
| Pilot outcome | Usable Trial Yield | Không dùng pilot làm test chính |
| Main primary outcome | — | Trial-level Macro-F1, 3CH so với single-channel được chọn trong development |
| Evaluation | Exploratory grouped by block/trial | Within-subject, cross-session, nested LOSO nếu đủ người |

**Khuyến nghị:** thực hiện pilot ban đầu 60 trial, giữ nguyên raw data và 12 điện cực chưa sử dụng (nếu không có thay thế); mua bổ sung để kiểm tra hai phiên độc lập cho cả hai người trước khi freeze main protocol. Không dùng 60 trial để suy rộng cho quần thể.

### 0.3. Tài liệu nền và nguồn gốc quyết định

- `PROJECT_CONTEXT.md` v1.0: inventory, kiến trúc ứng viên, ràng buộc, quy tắc trạng thái.
- `RESEARCH_DECISIONS.md` v1.0: D01–D09, RQ1–RQ3, primary metric ứng viên Macro-F1.
- `EXPERIMENT_PROTOCOL.md` v1.0: Safety/Ethics Gate, sample CSV, split theo trial, QC, đánh giá latency.
- `RESULTS_LOG.md` v1.0: chưa có kết quả thực nghiệm; chỉ ghi observation thật có evidence.
- `TASK_TRACKER.xlsx`: tài liệu quản lý công việc chung; không chỉnh sửa trong lần tạo tài liệu này.
- Phân tích PROMPT 04 trong chat: nguồn chính cho các phương án, ngưỡng và con số đề xuất. Các nguồn ngoài đã đối chiếu được liệt kê ở cuối.

| Status | Nghĩa |
|---|---|
| Confirmed | Thông tin nhóm khai báo hoặc có bằng chứng; inventory khai báo chưa phải kiểm kê vật lý |
| Proposed | Đề xuất để review/pilot |
| Pending / TBD | Chưa có bằng chứng hoặc chưa chốt |
| Approved | Có người duyệt, ngày, version và evidence |
| Verified | Đã kiểm tra kết quả trên dữ liệu thực |
| Rejected | Loại có lý do; giữ lịch sử |

### 0.4. Những điểm làm rõ so với bản phân tích chat

1. Chu kỳ 9 s: 1 s chuyển động + 3 s giữ + 1 s trở về + 4 s nghỉ. Cụm từ “gesture 4 s/rest 5 s” là hai khoảng bao gồm transition, không phải 4 s giữ và 5 s nghỉ hoàn toàn.
2. Main target 12 người, stronger target 24–30 chỉ là planning scenarios; không có power analysis từ dữ liệu thật. Main 12 người được tính độc lập với pilot.
3. 30 điện cực là tồn kho nhóm khai báo. Giả định 9 điện cực mới/subject-session phải được kiểm tra với cấu hình và loại pad thực tế; không nối chung REF để giảm chi phí khi chưa được đánh giá.
4. Chỉ số kỹ thuật QC và Macro-F1/recall pilot là ngưỡng đề xuất, không phải chuẩn chính thức hay kết quả. Các trường hợp ở sát ngưỡng cần được pilot làm rõ trước freeze.
5. Bổ sung key dữ liệu toàn cục, segment ID, quy tắc timestamp, retry, class support, split audit, mẫu biểu và sample-size sensitivity để tránh mơ hồ khi triển khai. Những bổ sung này cũng là Proposed.

### 0.5. Roadmap và gates

```mermaid
flowchart TD
 A[Gate 0: Safety + Ethics + Bench] --> B[Pilot 1: 60 trials]
 B --> C[QC + separability + review]
 C --> D{GO / REVISE / STOP}
 D -->|Revise| E[New protocol version + re-pilot]
 E --> B
 D -->|Stop| F[Resolve safety or integrity issue]
 D -->|Go| G[Pilot 2: independent re-placement]
 G --> H[Freeze protocol + QC + analysis plan]
 H --> I[Main collection]
 I --> J[QC + locked dataset + split manifest]
 J --> K[ML development + locked test]
 K --> L[Statistics + Pi benchmark + thesis]
```

Gate 0 không thể được bỏ qua vì nhóm tự làm đối tượng đo. Gate freeze phải có version, ngày, người review, nguồn evidence. Nếu main study bị thay đổi, ghi amendment, cân nhắc phê duyệt lại và phân tích ảnh hưởng; không sửa lặng lẽ.

---

## 1. Dataset Design Specification

### 1.1. System boundary

```text
Forearm muscle activity
    -> 3 MyoWare 2.0 sensors (mode TBD)
    -> verified Link Shields / TRS / Arduino Shield
    -> UNO R3 ADC (sequential channel reads)
    -> verified serial transport
    -> Raspberry Pi 4 acquisition + cue software
    -> immutable samples + event log + metadata
    -> QC + split + windows/features + ML
```

Kiến trúc chỉ là ứng viên; không phải sơ đồ đấu dây hoặc xác nhận an toàn. Giai đoạn 03 chịu trách nhiệm kiểm tra revision, pinout, gain, nguồn, isolation, analog bandwidth, ADC reference, serial và sampling. Không gọi ba giá trị trong frame là simultaneous nếu ADC đọc tuần tự.

### 1.2. Operational specification

| Parameter | Value / status | Verification |
|---|---|---|
| Dataset name | `sEMG-HGR-3CH` | Proposed |
| Modality | Multichannel time-series | Sensor mode recorded |
| Limb | Dominant arm, một bên | Subject report |
| Channels | CH1–CH3 | Mapping test |
| ADC nominal resolution | 10 bit UNO R3 | Board and firmware configuration |
| ADC units | Integer ADC count | Calibration before voltage conversion |
| ADC reference | TBD | Measure/record |
| Analog gain/config | TBD | Record per sensor |
| Output mode | RAW / RECT / ENV TBD | Datasheet + shield path + bench |
| Sampling rate | Target/measured per channel TBD | Device clock + sequence + bench timing |
| Channel read order/skew | TBD | Firmware + timing measurement |
| Anti-aliasing | TBD, mode-specific | Analog path review + bench |
| Baud/frame format | TBD | Sustained throughput + gap test |
| Host clock | Monotonic ns, separate UTC anchor | Record exact method |
| Session recording | Continuous stream with events | Integration test |
| Labels | Cued gesture + observed execution status | Operator review |
| Split unit | Trial/block, session, subject | Leakage audit |
| Data encoding | UTF-8 CSV, JSON, YAML | Schema validation |
| Versioning | Semantic versions, Git commit, SHA-256 | Release manifest |

RAW = raw-mode analog output from MyoWare, already subject to sensor front-end; RECT = rectified output; ENV = envelope output. Không gọi ENV là raw bipolar sEMG. Không giả định cả ba mode truyền được qua cùng shield path. Nếu thu nhiều mode ở nhiều lần đo, đó là điều kiện khác nhau, không mặc nhiên paired sample đồng thời. Chốt một mode cho main study, hoặc thiết kế so sánh mode riêng trước khi thu.

### 1.3. Scope of scientific claims

- Static gesture recognition trên khoảng hold được định nghĩa; không đánh đồng với continuous gesture recognition hay clinical assessment.
- Computational channel ablation: bỏ kênh trong phần mềm trên dữ liệu 3 kênh; không chứng minh một thiết bị vật lý chỉ có một cảm biến cho kết quả giống hệt.
- Generalization được xác định theo split. Within-subject không phải cross-subject. Zero-calibration khác adaptation.
- Không suy rộng sang tay không thuận, bệnh nhân, người cụt chi hoặc môi trường sinh hoạt nếu chưa thu và đánh giá tương ứng.

---

## 2. Gesture Class Table

### 2.1. Candidate gestures và tiêu chí lựa chọn

| ID | Gesture | Biomechanical relevance & expected activation | Placement cần chú ý | Distinguishability dự kiến | Confusion risk | Repeatability dự kiến |
|---|---|---|---|---|---|---|
| G00 | Rest | Hoạt động nền thấp nếu được đỡ | Cả 3 vùng | Cao | Open Hand nhẹ, tín hiệu mất kênh | Cao |
| G01 | Fist | FDS/FDP, đồng co cơ cổ tay | Finger flexor + wrist flexor | Cao–trung bình | G03, Pinch | Cao–TB |
| G02 | Open Hand | EDC, cơ duỗi ngón | Dorsal finger extensor | Trung bình | G04, G00 | Cao–TB |
| G03 | Wrist Flexion | FCR/FCU; có thể đồng co cơ ngón | Wrist flexor | Trung bình | G01 | Trung bình–cao |
| G04 | Wrist Extension | ECRL/B, ECU, có thể EDC | Dorsal extensor | Trung bình | G02 | Trung bình–cao |
| G05 | Pinch | Cơ gập ngón cái/ngón trỏ, cơ bàn tay | Vùng gập; cơ sâu khó thu chọn lọc | Thấp–TB | G01 | Trung bình |
| G06 | Thumbs Up | Cơ ngón cái, ổn định các ngón khác | Tín hiệu cẳng tay có thể không đủ | Thấp–TB | G01/G02 | Trung bình |
| G07 | Radial Deviation | FCR/ECRL/B, phối hợp cơ khác | Radial flexor/extensor | Thấp–TB | G03/G04 | Trung bình |
| G08 | Ulnar Deviation | FCU/ECU | Ulnar regions | Thấp–TB | G03/G04 | Trung bình |
| G09 | Peace Sign | Điều khiển chọn lọc ngón | Cơ nhỏ/sâu, crosstalk | Thấp | Open Hand | Thấp–TB |
| G10 | Individual Finger Flexion | Gập ngón riêng lẻ | Khó tách cơ gân sâu và vùng chung | Thấp | Ngón lân cận | Thấp–TB |

Crosstalk, co-activation, vị trí và kích thước sensor làm giới hạn khả năng phân biệt [R6]. Bảng là giả thuyết định tính, chưa được đo. Không tuyên bố tín hiệu thu từ một cơ thuần túy.

### 2.2. Gesture definition card — dùng thống nhất khi hướng dẫn

| ID | Câu lệnh tiếng Việt | Starting posture | Hold | Invalid execution examples |
|---|---|---|---|---|
| G00 | Thả lỏng tay | Cổ tay trung tính, tay có điểm đỡ | Ngón thả tự nhiên, không cố duỗi | Siết ngón, giữ tay cứng, xoay cẳng tay |
| G01 | Nắm bàn tay | Rest | Nắm nhẹ đến vừa, ngón cái ở ngoài, cổ tay trung tính | Siết tối đa, gập cổ tay rõ |
| G02 | Mở bàn tay | Rest | Chủ động duỗi ngón thoải mái, cổ tay trung tính; không yêu cầu xòe tối đa | Chỉ thả lỏng hoặc duỗi cổ tay |
| G03 | Gập cổ tay | Rest | Gập theo biên độ thoải mái đã chuẩn hóa (ứng viên khoảng 30°), ngón thư giãn | Nắm tay, xoay cẳng tay, đau |
| G04 | Duỗi cổ tay | Rest | Duỗi theo biên độ thoải mái đã chuẩn hóa (ứng viên khoảng 30°), ngón thư giãn | Chủ động xòe ngón, xoay cẳng tay |

Góc mục tiêu chưa được đo và không phải chuẩn bắt buộc. Nếu không có goniometer hoặc phương pháp quan sát chuẩn hóa, chỉ báo cáo hướng dẫn góc, không tuyên bố góc thực tế được kiểm soát chính xác. Hướng dẫn hình ảnh do nhóm tự tạo/chụp theo quy định consent; version hóa `gesture_cards_v1/` và hash file cue.

### 2.3. Expected activation matrix (P01; qualitative only)

| Gesture | CH1 FDS region | CH2 FCR region | CH3 EDC region |
|---|---|---|---|
| Rest | thấp | thấp | thấp |
| Fist | cao | nhẹ–vừa | nhẹ |
| Open Hand | thấp | thấp | cao |
| Wrist Flexion | nhẹ–vừa | cao | thấp–nhẹ |
| Wrist Extension | thấp–nhẹ | thấp | cao hoặc vừa |
| Pinch | vừa | nhẹ | nhẹ |
| Thumbs Up | thấp–nhẹ | thấp | nhẹ |

Không dùng bảng này làm nhãn thật hoặc dữ liệu synthetic để tuyên bố độ chính xác. G02/G04 và G01/G03 là các cặp cần ưu tiên failure analysis.

### 2.4. Minimal and extended sets

Pilot bắt đầu với 5 lớp G00–G04. Nếu một cặp khó phân biệt, trước hết review label, signal quality, placement, execution và mode. Nếu vẫn không khả thi, cân nhắc tập rút gọn (Rest, Fist, Open Hand hoặc một cử chỉ cổ tay đã chọn) như phương án feasibility; ghi amendment và pilot lại. Không loại lớp chỉ dựa trên test main. Tập mở rộng 6–8 lớp có thể thêm Pinch, Thumbs Up, Radial Deviation; không mở rộng trước khi 5 lớp ổn định. Mọi so sánh tập lớp khác nhau phải nêu rõ độ khó và class count.

---

## 3. Sensor / Electrode Placement Protocol

### 3.1. Candidate muscles and landmarks

| Region | Muscle | Function | Surface landmark / verification maneuver (nhẹ, không cưỡng ép) |
|---|---|---|---|
| Volar finger flexor | FDS; FDP sâu hơn | Gập các ngón | Vùng cơ gập mặt trước; gập ngón nhẹ giữ cổ tay ổn định |
| Volar radial | FCR | Gập và lệch quay cổ tay | Phía quay mặt trước; gập + lệch quay nhẹ |
| Volar ulnar | FCU | Gập và lệch trụ | Phía trụ mặt trước; gập + lệch trụ nhẹ |
| Dorsal central | EDC | Duỗi các ngón | Mặt sau cẳng tay; duỗi ngón với cổ tay ổn định |
| Dorsal radial | ECRL/ECRB | Duỗi và lệch quay | Phía quay mặt sau; duỗi + lệch quay nhẹ |
| Dorsal ulnar | ECU | Duỗi và lệch trụ | Phía trụ mặt sau; duỗi + lệch trụ nhẹ |
| Lateral | Brachioradialis | Chủ yếu gập khuỷu | Không ưu tiên cho gesture set này |

Cần người có chuyên môn xác định vùng cơ, landmark và kiểm tra độ vừa của board. Không áp tọa độ cố định cho tất cả người. Tham chiếu nguyên tắc electrode orientation và tài liệu hãng [R1,R2,R5]; không gọi P01 là SENIAM-validated placement hay vị trí đã được xác nhận.

### 3.2. Configurations to test

| Placement | CH1 | CH2 | CH3 | Why / when |
|---|---|---|---|---|
| P01 | FDS region | FCR region | EDC region | Ưu tiên pilot đầu |
| P02 | FDS region | FCU region | EDC region | Nếu P01 chồng board hoặc wrist flexion khó phân biệt |
| P03 | FDS region | EDC region | ECRL/B region | Nếu G02/G04 khó phân biệt; chấp nhận mất wrist-flexor-specific region |
| P04 | Volar region | Dorsal region | Lateral region | Exploratory distributed placement |

```text
Conceptual map (not anatomical scale; not a placement instruction)
Proximal landmark (elbow side)
         VOLAR / ANTERIOR        DORSAL / POSTERIOR
         +---------------+      +---------------+
         | FDS region    |      | EDC region    |
         | candidate CH1 |      | candidate CH3 |
         | FCR region    |      |               |
         | candidate CH2 |      |               |
         +---------------+      +---------------+
Distal landmark (wrist side)
```

Không đặt board chồng nhau, không ép sensor lên da để vừa. Bố trí REF theo hướng dẫn hãng/revision, không tự dùng common reference. Nếu nghiên cứu so sánh placement, mỗi cấu hình phải có block cân bằng; counterbalance thứ tự giữa người khi khả thi; ghi placement_instance, số pad mới, fatigue và không đánh đồng thứ tự thời gian với placement. Không cần thử mọi cấu hình trong pilot 1.

### 3.3. Electrode orientation and skin preparation SOP

Chỉ thực hiện trên người sau Gate 0. Tham khảo MyoWare guide [R1,R2].

1. Xác nhận board, điện cực, hạn sử dụng, tình trạng bao gói, vật liệu và điều kiện bảo quản theo hãng. Kiểm tra da, tránh vùng tổn thương/kích ứng; nếu có vấn đề chuyển người phụ trách đánh giá, không tự chẩn đoán.
2. Xác định bên tay, landmark và vùng cơ mục tiêu bằng hướng dẫn chuyên môn; quan sát co nhẹ, đánh dấu vị trí bằng phương pháp an toàn cho da nếu được phép.
3. Làm sạch da theo IFU (Instructions for Use) của pad; xử lý lông nếu cần và được đồng ý; để da khô hoàn toàn. Không chà xát mạnh hoặc dùng hóa chất tùy tiện.
4. Gắn pad vào sensor trước khi đặt lên da theo hướng dẫn hãng; không ấn snap vào pad đang dán trên người. MID ở bụng cơ mục tiêu, END theo chiều sợi cơ, REF ở vùng tham chiếu thích hợp theo revision.
5. Cố định sensor và dây để không kéo căng hoặc cản trở cử chỉ, không đè board lên mặt bàn. Kiểm tra tất cả pad dính tốt.
6. Ghi lại channel mapping, gain, landmark, orientation, REF site, pad lot và ảnh/sơ đồ được phép.
7. Sau khi cấu hình được phép đo, thu baseline và activation nhẹ. Nếu nghi lỗi, dừng recording, thực hiện quy trình an toàn đã duyệt; không sửa wiring trên người.
8. Sau session, tháo pad theo IFU, kiểm tra da, ghi vấn đề nếu có và xử lý pad dùng một lần đúng quy định cơ sở.

### 3.4. Placement documentation & reproducibility

Định nghĩa local coordinate system cho từng subject, ví dụ chiều dài tham chiếu từ landmark khuỷu tới landmark cổ tay theo tư thế đã khóa. Ghi rõ landmark thực tế, đơn vị, chiều đo. Định nghĩa `p = d_proximal / L_reference`; tọa độ quanh chu vi hoặc góc được đo theo một trục chuẩn nêu rõ (ví dụ radial reference = 0°, chiều dương được mô tả cho mỗi bên tay). Đây là cách định vị hình học, không bảo đảm muscle anatomy giống nhau.

| Field | Type / unit | Notes |
|---|---|---|
| placement_instance_id | string | Unique cho lần đặt/thay |
| subject_id, session_id | string | Foreign keys |
| placement_id | enum P01–P04 | Cấu hình ứng viên |
| channel_id | CH1/CH2/CH3 | Một dòng mỗi sensor |
| target_region | string | `FDS_region` thay vì tín hiệu FDS thuần |
| sensor_serial/revision | string | Mã inventory nội bộ |
| arm_side | left/right | Không giả định theo ID |
| proximal_landmark, distal_landmark | string | Mô tả chính xác |
| reference_length_mm, forearm_circumference_mm | number/null | Nếu đã đo và consent |
| distance_from_proximal_mm, longitudinal_ratio | number | Tâm MID; 0–1 trong đoạn tham chiếu |
| circumferential_angle_deg | number/null | Quy ước trục đi kèm |
| orientation_deg | number/null | Hướng MID→END với trục dọc |
| mid_end_spacing_mm | number | Tâm pad thực tế, không mặc định 20 mm cho board |
| reference_site | string | Mô tả REF |
| skin_preparation, fixation | string | Phương pháp |
| electrode_model, lot, expiry | string | Kiểm kê |
| gain_setting, operator_id | string | Nếu áp dụng |
| placement_photo_ref | string/null | Quyền hạn chế, không bắt buộc nếu không consent |
| effective_start_seq, effective_end_seq_exclusive | integer | Khoảng hiệu lực của placement |
| notes | string | Deviations |

Ảnh ứng viên: mặt trước, mặt sau, góc bên, thước tỷ lệ, label CH1–CH3, landmark, cùng ánh sáng/khoảng cách và tư thế. Tên `SUB001_SES01_P01_01_volar.jpg`. Không chụp mặt, thông tin cá nhân hoặc hình xăm nhận diện nếu không cần; xóa EXIF cho bản chia sẻ; bản gốc hạn chế truy cập. Nếu không consent ảnh, dùng sơ đồ vector/measurement. Ghi `photo_status=not_consented` thay vì ép buộc.

### 3.5. Across-session repeatability

Mỗi session độc lập: tháo và bỏ pad sau phiên, dùng pad mới lần sau, xác định lại landmark từ SOP và record; không chỉ cắt một stream thành nhiều session giả. Giữ tư thế, mode, sensor mapping, gain, thiết bị, khoảng giờ nếu khả thi; ghi operator, session gap, skin condition, fatigue, thay đổi thiết bị. Cross-session đo tổng hợp biến thiên sinh lý và re-placement; không khẳng định tách riêng tác động của dịch chuyển nếu không có thiết kế controlled displacement.

---

## 4. Participant Recruitment Plan

### 4.1. Evidence and scale

NinaPro DB2 gồm 40 người, 49 động tác + Rest, 6 repetitions và 5 s movement/3 s nghỉ [R3,R4]. putEMG gồm 44 người, 24 kênh, 8 lớp (gồm Idle), 2 phiên [R7]. Đây là tiền lệ tổ chức dataset, không phải bằng chứng rằng số người hoặc số kênh tương tự là cần thiết/đủ cho thiết kế này. Hướng dẫn feasibility studies ưu tiên mục tiêu khả thi, tiêu chí tiến triển và giới hạn effect-size estimation [R8,R9].

| Study | P | S | G | R | Planned trials | Ý nghĩa |
|---|---:|---:|---:|---:|---:|---|
| Pilot 1 | 2 | 1 | 5 | 6 | 60 | Kiểm tra SOP, data integrity |
| Pilot 2 (tích lũy) | 2 | 2 | 5 | 6 | 120 | Thử re-placement, chỉ thăm dò |
| Main | 12 | 3 | 5 | 10 | 1.800 | Within-subject, robustness, exploratory generalization |
| Stronger | 24–30 | 3 | 5–8 | 10 | 3.600–7.200 | Ước lượng giữa người tốt hơn, cần justification |

Nếu chỉ có N=2: phù hợp cho engineering feasibility, không đủ kết luận population-level. LOSO hai người có thể minh họa transfer với model đã định trước nhưng không có development pool đủ để tuning subject-level đáng tin cậy. Hàng nghìn window không tăng số người độc lập.

### 4.2. Eligibility & recruitment

- Inclusion ứng viên: người trưởng thành từ 18 tuổi; tự nguyện; hiểu cue; thực hiện cử chỉ thoải mái; consent hợp lệ; đáp ứng screening đã duyệt.
- Exclusion/deferral ứng viên: da tổn thương tại vị trí pad, dị ứng vật liệu, đau/chấn thương hoặc tình trạng làm nhiệm vụ không an toàn. Các điều kiện liên quan thiết bị cấy ghép/chống chỉ định phải do người có chuyên môn và quy trình được duyệt xác định. Không tự đánh giá an toàn chỉ bằng hỏi đáp.
- Recruitment: thông báo trung lập, không ảnh hưởng điểm số, không tạo áp lực bạn bè. Nếu tuyển sinh viên của người có quyền đánh giá, cần biện pháp bảo vệ tính tự nguyện. Không thu trẻ vị thành niên trong thiết kế ban đầu.
- Chỉ ghi demographics cần cho mục tiêu đã duyệt: tay thuận, tuổi dạng nhóm hoặc tuổi nếu thực sự cần, kích thước cẳng tay; thông tin giới tính chỉ nếu có lý do và consent. Không yêu cầu dữ liệu bệnh án ngoài screening được duyệt.
- Ghi số được mời, đủ điều kiện, consent, bắt đầu, hoàn thành, rút lui (không bắt buộc lý do), session thiếu; báo cáo flow diagram ở thesis. Không thay người bị kết quả thấp bằng người dễ nhận dạng.
- Pilot subjects không được đưa vào main unseen-subject test, vì họ đã ảnh hưởng lựa chọn gesture/placement. Dùng ID toàn cục không tái cấp.

### 4.3. Recruitment and visit schedule template (proposed)

| Item | Value |
|---|---|
| Visit 1 | Consent/screening, setup, recording, QC |
| Visit 2 | Sau 1–3 ngày, setup mới, recording |
| Visit 3 | Sau 1–3 ngày tiếp theo, setup mới |
| Appointment | Khoảng 30–40 phút/session (pilot kiểm tra lại) |
| Compensation | TBD, theo quy định đã duyệt, không ép hoàn thành |
| Contact / supervisor | TBD |
| Withdrawal procedure | Theo mục 11 và consent được phê duyệt |

---

## 5. Recording Session Procedure (SOP)

### 5.1. Initial settings

| Setting | Pilot | Main proposed |
|---|---|---|
| Number of blocks | 6 | 10 |
| Trials per block | 5 (mỗi lớp một lần) | 5 |
| Cycle | 9 s | 9 s |
| Baseline before/after | 20–30 s mỗi đoạn | Freeze sau pilot |
| Practice | 1–2 lần/class, không dùng main | Tương tự |
| Break | 60–90 s sau mỗi 2 blocks (trừ cuối phiên), thêm khi cần | Tương tự |
| Effort | Comfortable submaximal | Cùng cue; không tuyên bố force matched |
| Posture | Seated, shoulder relaxed, elbow ~90°, forearm supported | Freeze posture ID |
| Forearm rotation | Neutral candidate | Ghi đúng tư thế được chọn |
| Session interval | 1–3 ngày nếu có phiên 2 | 1–3 ngày |
| Repetition handling | Planned trial + attempt log | Freeze policy |

Tay/cổ tay phải có khoảng trống thực hiện gesture; không tì board lên mặt bàn. Không MVC ở protocol đầu, không force sensor nên lực thực tế là uncontrolled variation. Giữ các điều kiện càng nhất quán càng tốt, ghi thay đổi thay vì ép người tham gia.

### 5.2. Pre-session checklist

- [ ] Institutional ethics determination / approval và safety sign-off hợp lệ cho đúng version.
- [ ] Consent, eligibility, quyền dừng; operator đã được tập huấn.
- [ ] Firmware commit, acquisition commit, mode, ADC, gain, sampling config, channel mapping đã khóa.
- [ ] Bench pass, storage đủ, file test, clock mapping, cue test, camera chỉ nếu được duyệt.
- [ ] Kiểm kê pad đủ 9 mới + dự phòng; sensor/cable không hư hại; nguồn và isolation đúng cấu hình đã duyệt.
- [ ] Subject/session ID duy nhất; schedule đã sinh, seed và file hash lưu; kiểm tra đủ classes.
- [ ] Data directory chưa có file trùng tên; phương án sao lưu và incident log sẵn sàng.

### 5.3. Standard operating steps

| Step | Action | Evidence |
|---|---|---|
| 1 | Xác nhận readiness và giới thiệu quyền dừng | Gate record |
| 2 | Gán ID, review eligibility, consent theo SOP | Restricted consent reference |
| 3 | Chuẩn hóa tư thế, thực hiện placement SOP | Placement records |
| 4 | Start stream; ghi UTC anchor và monotonic clock, device epoch | Session metadata |
| 5 | Baseline 20–30 s, activation nhẹ cho từng vùng, kiểm tra mapping/quality | Baseline events, QC log |
| 6 | Practice 1–2/class; observer kiểm tra hiểu gesture | Practice trial IDs / flags |
| 7 | Start planned blocks; Pi hiển thị cue, ghi event thực tế | Trial schedule + event log |
| 8 | Observer xác nhận execution, đánh dấu sai/không rõ; không chỉnh nhãn theo model | Label observation log |
| 9 | Nghỉ, fatigue check; nếu sensor dịch/thay pad ghi placement mới và baseline | Deviation/placement events |
| 10 | Baseline cuối, end stream, tháo pad theo SOP, hỏi comfort | Session end + notes |
| 11 | QC nhanh, kiểm tra số trial, hash raw, backup có kiểm tra | QC summary + checksum |
| 12 | Thành viên khác review, chốt trạng thái hoặc yêu cầu điều tra | Review log |

### 5.4. Fatigue and stop rules

Ghi mức mỏi tự báo cáo 0–10 trước/giữa/sau session nếu đã duyệt, không coi đây là chẩn đoán. Nghỉ theo lịch hoặc theo yêu cầu, không bắt buộc hoàn thành. Dừng ngay khi đau, khó chịu, kích ứng, thiết bị bất thường, nghi an toàn hoặc người tham gia yêu cầu; thực hiện quy trình incident do cơ sở phê duyệt. Không dùng cue/score để gây áp lực. Các trial không thực hiện phải được log như missing/not attempted, không tạo dữ liệu giả.

### 5.5. Electrode replacement / retries

Pad mới mỗi người và mỗi session độc lập, thay khi mất bám, khô gel, bẩn hoặc lỗi tiếp xúc đã xác minh, theo IFU. Không tái dùng pad dùng một lần. Nếu cần thay, tạm dừng, thực hiện thao tác theo safety SOP, ghi thời điểm và placement_instance mới, kiểm tra baseline lại. Nếu một trial cắt qua ranh giới placement, không dùng cho primary analysis. Mọi retry giữ `planned_trial_id` và `repeat_of_trial_id` gốc; mỗi attempt có `trial_id` riêng. Đề xuất không quá một retry/trial nếu an toàn và người tham gia muốn tiếp tục, vào cuối block hoặc cuối session theo lịch đã duyệt. Không retry dựa trên classification accuracy. Primary usable yield tính theo first planned attempt; phân tích main chọn first valid attempt theo quy tắc freeze, không lựa theo score; toàn bộ attempt cùng nhóm split.

---

## 6. Trial Timing Diagram & Randomization

### 6.1. Timing diagram (9 s)

```text
Time (s)       0         1                         4       5                  9
               |---------|-------------------------|-------|------------------|
Cue            [ CUE ON: gesture                    ][ CUE OFF: relax          ]
Phase          [Move 1s ][      Hold 3s            ][Return][ Rest 4s          ]
                                                       1s
Acquisition    ================================================================
Primary static              [1.25 s .......... 3.75 s]
Label phase     TRANSITION         HOLD              TRANSITION      REST_INTERVAL
```

| Interval, half-open | Meaning | Primary usage |
|---|---|---|
| [0,1) | Cue + transition | Exclude from static primary |
| [1,4) | Planned hold | Candidate |
| [1.25,3.75) | Analysis region with margins | Proposed 2.5 s static region |
| [4,5) | Return transition | Store, exclude static |
| [5,9) | True planned rest | Store, not automatically G00 |

G00 dùng đúng lịch 9 s nhưng yêu cầu thả lỏng toàn chu kỳ; primary chọn cùng khoảng 2.5 s để tránh khác biệt về sample count. Inter-trial rest là phase khác, có thể chứa dư hoạt hóa và không tự động được gán G00. Nếu nghiên cứu continuous recognition, phải thiết kế ground truth và đánh giá riêng.

Cue timing ≠ muscle onset. `HOLD_START_PLANNED` chỉ là planned boundary. Observed movement onset nếu có phải ghi nguồn và độ không chắc chắn; không gọi latency cue-to-prediction là EMG-onset latency. Cue timestamp nên được ghi tại sự kiện hiển thị/dispatch thực, ghi rõ nếu chỉ là dispatch chứ không đo photon onset.

### 6.2. Randomized complete blocks

Mỗi block chứa đúng một trial/class. Sinh trước mỗi phiên bằng seed cố định, lưu schedule CSV và SHA-256. Tránh hai lớp giống nhau ở ranh giới block nếu khả thi; không áp điều kiện này tùy kết quả. Block design cân bằng số lần theo thời gian nhưng không đảm bảo mọi vị trí thứ tự/carryover đều cân bằng. Nếu cần, thiết kế counterbalancing riêng.

| Block example | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| BLK01 | G02 | G00 | G04 | G01 | G03 |
| BLK02 | G01 | G03 | G00 | G02 | G04 |
| BLK03 | G03 | G02 | G01 | G04 | G00 |
| BLK04 | G04 | G01 | G03 | G00 | G02 |
| BLK05 | G00 | G04 | G02 | G03 | G01 |
| BLK06 | G03 | G04 | G01 | G00 | G02 |

Ví dụ code tạo schedule độc lập (minh họa, chưa tích hợp acquisition):

```python
import csv
import random
from pathlib import Path

GESTURES = ["G00", "G01", "G02", "G03", "G04"]

def create_schedule(subject_id, session_id, blocks, seed, path):
    rng = random.Random(seed)
    rows, last = [], None
    for b in range(1, blocks + 1):
        order = GESTURES.copy()
        rng.shuffle(order)
        if order[0] == last:
            j = rng.randrange(1, len(order))
            order[0], order[j] = order[j], order[0]
        for g in order:
            n = len(rows) + 1
            rows.append(dict(subject_id=subject_id, session_id=session_id,
                block_id=f"BLK{b:02}",
                planned_trial_id=f"{subject_id}_{session_id}_TRL{n:04}",
                planned_order=n, gesture_label=g, repetition_id=b, seed=seed))
        last = order[-1]
    assert len(rows) == blocks * len(GESTURES)
    with Path(path).open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows
```

Không ghi đè schedule. Seed khác nhau theo subject-session được quản lý từ master seed hoặc seed registry, không dùng Python `hash()` ngẫu nhiên qua process. Ghi phiên bản Python và algorithm. Nếu có interruption, log actual order, không sửa planned order.

---

## 7. Resource estimation & dataset size

### 7.1. Formulas

- Planned trials = P × S × G × R.
- Trial recording duration = planned trials × 9 seconds (chưa baseline/practice/break/retry).
- Pad count = P × S × 3 sensors × 3 pads (giả định configuration đã xác minh).
- Pads including reserve = ceil(pad count × 1.2), quy hoạch 20% dự phòng.
- New pads needed = max(0, required pads − actual unused stock). Không trừ 30 lần nữa sau khi đã tiêu hao pilot.

### 7.2. Resource matrix

| Scenario | Sessions | Trials | Trial recording | Pads min | Pads +20% | Appointment time (30–40 min/session) |
|---|---:|---:|---|---:|---:|---|
| Pilot 1 | 2 | 60 | 9 min | 18 | 22 | 1–1,33 h |
| Pilot 2 total | 4 | 120 | 18 min | 36 | 44 | 2–2,67 h |
| Main 12, 5 classes | 36 | 1.800 | 4,5 h | 324 | 389 | 18–24 h |
| Stronger 24, 5 classes | 72 | 3.600 | 9 h | 648 | 778 | 36–48 h |
| Stronger 30, 5 classes | 90 | 4.500 | 11,25 h | 810 | 972 | 45–60 h |
| Stronger 30, 8 classes | 90 | 7.200 | 18 h | 810 | 972 | Re-estimate; more trials |

30 pads: Pilot 1 tiêu 18, còn 12 nếu không thay. Pilot 2 cần thêm ít nhất 6 so với stock ban đầu, hoặc thêm 14 để đạt 44 tổng gồm dự phòng. Main độc lập sau pilot: nếu thực tiêu 36 và mua tổng 44, còn 8; cần thêm 381 để có 389, nếu không có hao phí khác. Kế hoạch bảo thủ có thể mua 44 + 389 − 30 = 403 pads bổ sung để dành dự phòng riêng cả pilot và main. Số thực tế phụ thuộc pad còn dùng được, kích thước và số lần đổi placement. Kiểm kê trước mỗi buổi.

### 7.3. Session time budget

Pilot: setup/consent 10–15 phút; baseline/practice 3–5 phút; trial 4,5 phút; 2 breaks 2–3 phút; tháo/quick QC 5–10 phút. Main: 50 trials = 7,5 phút; 4 breaks = 4–6 phút, cộng setup/practice/QC. Mốc 30–40 phút là budget planning, có thể tăng nếu consent, placement, pause hoặc QC lâu. Hai thành viên cùng tham gia nghĩa là 18–24 giờ đo main có thể tiêu 36–48 person-hours, chưa tính phân tích/đạo đức/tuyển người.

### 7.4. Storage sizing and throughput

Nếu `fs` là frame rate (mỗi frame 3 samples, mỗi kênh một sample), số frame dự kiến ≈ fs × T. Dung lượng CSV ≈ frames × average bytes/row đo từ bench. Ví dụ minh họa với 1.000 frames/s và 60 bytes/row (không phải fs đã chọn): pilot 60 trial ~540.000 frames, 32,4 MB; main 1.800 trial ~16,2 triệu frames, 972 MB, chưa baseline/break/retry. Dự trữ chỗ cho raw, backup, processed, logs và workspace.

Với serial 8N1, theoretical payload ≤ baud/10 bytes/s, còn overhead và headroom. Không tự chọn fs chỉ từ tốc độ danh định; benchmark định dạng frame thực, sustained writes và jitter. CSV lưu trên Pi không nhất thiết là serial format. Dùng binary transport nếu đã verify và có schema/checksum, vẫn xuất CSV có traceability.

---
## 8. Dataset Folder Structure, Metadata Schema & Data Dictionary

### 8.1. Directory structure

```text
sEMG-Hand-Gesture-Recognition/
├── data/
│   ├── raw/                         # immutable, access controlled
│   │   ├── pilot/SUB001/SES01/
│   │   │   ├── samples.csv
│   │   │   ├── events.csv
│   │   │   ├── session.json
│   │   │   ├── placement.json
│   │   │   └── trial_schedule.csv
│   │   └── main/SUB003/SES01/...
│   ├── interim/
│   │   ├── synchronized/
│   │   └── segmented/
│   ├── processed/<pipeline_id>/<split_id>/
│   │   ├── windows/
│   │   ├── features/
│   │   └── labels/
│   ├── metadata/
│   │   ├── participants.csv
│   │   ├── sessions.csv
│   │   ├── trials.csv
│   │   ├── gestures.csv
│   │   ├── placements.csv
│   │   └── data_dictionary.md
│   ├── quality/
│   │   ├── qc_results.csv
│   │   ├── exclusion_log.csv
│   │   └── protocol_deviations.csv
│   ├── splits/<split_version>/
│   │   ├── within_subject.csv
│   │   ├── cross_session.csv
│   │   ├── cross_subject.csv
│   │   └── loso.csv
│   ├── checksums.sha256
│   ├── DATASET_CARD.md
│   ├── CHANGELOG.md
│   └── README.md
├── configs/
│   ├── acquisition.yaml
│   ├── protocol.yaml
│   ├── quality_control.yaml
│   └── gesture_definitions.yaml
├── firmware/
├── src/
├── experiments/
├── results/
└── docs/
```

**Restricted storage outside repository:** consent, screening details, identity linkage, private placement photographs, contact info, incident reports. Không đồng bộ vào public Git/Drive nếu chưa được phép. Các file raw có thể dùng kho riêng và versioned manifest thay vì commit lên Git. Metadata research chỉ giữ thông tin cần thiết, subject IDs giả danh hóa.

### 8.2. Naming and relational keys

| Entity | Convention | Example |
|---|---|---|
| Subject | SUBnnn, global | SUB001 |
| Session | SESnn, unique within subject | SUB001_SES02 |
| Block | BLKnn, within session | SUB001_SES02_BLK03 |
| Planned trial | TRLnnnn, unique within session | SUB001_SES02_TRL0015 |
| Attempt/trial_id | planned_trial_id + ATTnn | SUB001_SES02_TRL0015_ATT01 |
| Gesture | Gnn | G01 |
| Placement config | Pnn | P01 |
| Placement instance | session + config + instance | SUB001_SES02_P01_01 |
| Acquisition segment | session + SEGnn | SUB001_SES02_SEG01 |
| Operator/reviewer | OPnn | OP01 |
| Window | trial + window ordinal + pipeline | ..._W0001 |
| Dataset/protocol version | semver | 0.1.0 |
| Split/fold | version + regime + outer/inner fold | SP01_LOSO_OUT03 |

Mỗi session có thể gồm nhiều acquisition segments khi stream restart. Ưu tiên một `samples.csv` liên tục khi không reset; nếu reset, đóng file cũ và tạo `samples_SEG02.csv` v.v., segment manifest chỉ rõ epoch và frame range. Không gộp raw sequence reset vào cùng namespace nếu không giữ segment ID. `sample_seq` có thể bắt đầu ở giá trị khác 0; unique key `(segment_id,sample_seq)`. Các khoảng frame dùng half-open `[start_seq,end_seq_exclusive)`. Không trộn subject/session IDs giữa pilot/main. `sample_file` là đường dẫn tương đối, không có username máy.

### 8.3. Raw sample CSV (compatible with shared protocol)

```csv
sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc
0,0,1000000000,120,112,115
1,1000,1001000000,121,110,116
2,2000,1002000000,124,111,118
3,3000,1003000000,123,114,120
```

**Các dòng trên hoàn toàn synthetic; không đại diện fs, amplitude hay noise thực.**

| Column | Type | Unit | Constraints / semantics |
|---|---|---|---|
| sample_seq | uint64 | frame | Device-provided sequence, mở rộng wrap theo quy tắc đã ghi; không tái đánh số để che mất mẫu |
| t_device_us | uint64 / null | μs | Device time, epoch/clock/wrap documented; nullable nếu không khả dụng (cần phương án timing khác được duyệt) |
| t_host_ns | uint64 | ns | Host monotonic receipt timestamp; không mặc định là ADC acquisition time |
| ch1_adc | uint16 | count | 0–1023 nếu ADC 10-bit |
| ch2_adc | uint16 | count | Same |
| ch3_adc | uint16 | count | Same |

Raw transport log nếu dùng binary giữ riêng hoặc lưu checksum và decoder version; nếu mở rộng counter, giữ raw counter/epoch trong log hoặc mapping. Không tự điền NaN bằng zero; frame malformed bị log và phân tích gap. Timestamp nhận trên Pi có thể burst do buffering; không dùng host inter-arrival đơn thuần để suy ra jitter ADC. Frame timestamp tham chiếu kênh đầu hoặc điểm khác được định nghĩa rõ; skew giữa kênh đo riêng. Chuyển ADC counts sang volts chỉ khi reference/calibration được xác minh.

### 8.4. Event schema and synchronization

```csv
event_id,subject_id,session_id,trial_id,segment_id,event_type,t_host_ns,sample_seq_est,source,sync_uncertainty_us,notes
```

| event_type | Meaning |
|---|---|
| SESSION_START / SESSION_END | Ranh giới session |
| STREAM_START / STREAM_STOP | Ranh giới segment |
| BASELINE_START / BASELINE_END | Đo baseline |
| PRACTICE_START / PRACTICE_END | Thử cue |
| CUE_ON / CUE_OFF | Cue event thực tế (dispatch/display definition) |
| HOLD_START_PLANNED | Mốc hold dự kiến |
| REST_START_PLANNED | Mốc true rest dự kiến |
| OBSERVED_ONSET / OBSERVED_OFFSET | Chỉ ghi khi có quan sát/ground truth xác định |
| TRIAL_END | Kết thúc attempt |
| BREAK_START / BREAK_END | Nghỉ |
| ELECTRODE_REPLACED / PLACEMENT_CHANGED | Placement thay đổi |
| SIGNAL_INTERRUPTION | Stream lỗi |
| LABEL_OBSERVATION | Observer note |
| STOP_REQUESTED | Dừng theo yêu cầu, không ghi chi tiết nhạy cảm ở file công khai |

`sample_seq_est` nullable: mapping host event sang frame bằng clock alignment được mô tả; không coi estimate là đo chính xác. Nếu đồng bộ không đạt tolerance đã định, trial REVIEW/REJECT tùy mức ảnh hưởng. Cần ghi planned và actual cue time, host UTC anchor + monotonic anchor, clock domain, firmware timestamp definition, sync method, drift/error estimate (null nếu không đo được). Bench test giả lập cue và stream; đo residual alignment và freeze mức chấp nhận trước main. Device reset tạo epoch mới; không nối clock tùy tiện.

### 8.5. Session JSON example (template, not measured)

```json
{
  "schema_version": "0.1.0",
  "dataset_version": "0.1.0",
  "protocol_version": "0.1.0",
  "study_phase": "pilot",
  "subject_id": "SUB001",
  "session_id": "SES01",
  "session_uid": "SUB001_SES01",
  "operator_id": "OP01",
  "acquisition_start_utc": null,
  "host_monotonic_anchor_ns": null,
  "host_timezone": "Asia/Ho_Chi_Minh",
  "arm_side": "right",
  "handedness": "right",
  "posture_id": "POSTURE01",
  "forearm_rotation": "neutral_candidate",
  "placement_id": "P01",
  "initial_placement_instance_id": "SUB001_SES01_P01_01",
  "hardware": {
    "sensor_model": "MyoWare 2.0",
    "sensor_revision": null,
    "sensor_ids": [null, null, null],
    "shield_revision": null,
    "microcontroller": "Arduino UNO R3",
    "host": "Raspberry Pi 4 Model B",
    "number_of_channels": 3,
    "output_mode": null,
    "adc_resolution_bits": 10,
    "adc_reference_v_measured": null,
    "gain_settings": [null, null, null],
    "safety_configuration_ref": null
  },
  "sampling": {
    "fs_target_hz_per_channel": null,
    "fs_measured_hz_per_channel": null,
    "baud_rate": null,
    "serial_format": null,
    "channel_read_order": ["CH1", "CH2", "CH3"],
    "frame_timestamp_reference": null,
    "channel_skew_us": null,
    "host_clock_type": "monotonic",
    "device_clock_definition": null,
    "timestamp_sync_method": null,
    "sync_uncertainty_us": null,
    "anti_alias_config_ref": null
  },
  "channel_mapping": {
    "CH1": "FDS_region",
    "CH2": "FCR_region",
    "CH3": "EDC_region"
  },
  "segments": [],
  "conditions": {"room_temperature_c": null, "fatigue_pre_0_10": null, "fatigue_post_0_10": null, "notes": ""},
  "firmware_commit": null,
  "acquisition_software_commit": null,
  "randomization_seed": null,
  "schedule_sha256": null,
  "approval_reference": null,
  "consent_record_reference": null,
  "quality_status": "PENDING_REVIEW",
  "quality_flags": []
}
```

Template chỉ là ví dụ phải điền theo từng phiên, không mặc định tay phải, mode hoặc placement đã duyệt. Null = unknown/not collected, cần lý do với các trường bắt buộc. Không serialize NaN vào JSON. Các trường ảnh/nhân khẩu học tùy consent; approval/consent reference là mã nội bộ không chứa PII và có thể phải loại khỏi public release. UTC thực phải theo ISO 8601 có timezone, timestamp monotonic không thay thế UTC. Điều kiện phòng nếu không đo thì để null; không ghi giá trị đoán.

### 8.6. Trial and eligibility manifest

Một dòng cho mỗi attempt; trial chưa thực hiện vẫn có planned record (có thể để attempt/sample range trống). Phân biệt label cue và actual observation. Label sai không tự động gán class khác theo mô hình; correction chỉ khi có evidence, log original/corrected label, người duyệt và version.

```csv
trial_id,planned_trial_id,subject_id,session_id,block_id,gesture_label,observed_label,label_verified,repetition_id,planned_order,actual_order,attempt_no,repeat_of_trial_id,segment_id,sample_file,start_seq,end_seq_exclusive,cue_on_host_ns,cue_off_host_ns,analysis_start_seq,analysis_end_seq_exclusive,placement_instance_id,trial_status,quality_flags,primary_eligible,reviewer_id,notes
```

| Field/group | Type / constraints |
|---|---|
| trial_id | unique attempt ID; immutable |
| planned_trial_id | foreign key to schedule; all retries share this |
| subject_id/session_id/block_id | parent keys; no missing for executed trial |
| gesture_label | cue code from gesture dictionary |
| observed_label | Gnn/unknown/null; observer-confirmed only |
| label_verified | true/false/unknown |
| repetition_id, planned_order, actual_order, attempt_no | positive integer; actual_order nullable for not attempted |
| repeat_of_trial_id | original attempt ID or null |
| segment_id/sample_file | raw provenance |
| start_seq/end_seq_exclusive | integer range within same segment |
| cue_on_host_ns/cue_off_host_ns | monotonic timestamps |
| analysis_start_seq/analysis_end_seq_exclusive | static interval, subset of trial; mapping quality required |
| placement_instance_id | valid throughout analysis interval |
| trial_status | NOT_ATTEMPTED/PENDING/ACCEPT/REVIEW/REJECT |
| quality_flags | semicolon-separated enum codes (empty = none) |
| primary_eligible | boolean after QC; at most one attempt/planned trial |
| reviewer_id/notes | review evidence; no PII |

If trial crosses segment reset, retain raw/events; reject primary unless a validated reconstruction policy was frozen and applicable (default no). `NOT_ATTEMPTED` remains in planned denominator. Dataset QC reconciles planned vs attempted vs accepted first attempt vs eligible after retries.

### 8.7. Additional table schemas

| Table | Minimal fields | Key |
|---|---|---|
| participants.csv | subject_id,study_phase,handedness,age_band(optional),enrollment_status,withdrawal_status | subject_id |
| sessions.csv | subject_id,session_id,session_uid,protocol_version,session_json_path,session_status,fs_measured_hz,output_mode,raw_checksum | session_uid |
| segments.csv | segment_id,session_uid,sample_file,epoch_id,start_seq,end_seq_exclusive,clock_mapping_ref,sha256 | segment_id |
| gestures.csv | gesture_label,gesture_name_en,gesture_name_vi,definition_version,cue_asset_ref | gesture_label + version |
| placements.csv | fields §3.4 | placement_instance_id + channel_id |
| qc_results.csv | qc_run_id,trial_id,channel_id,check_name,value,unit,threshold_version,flag,status,reviewer_id | qc_run_id + trial_id + channel_id + check_name |
| exclusion_log.csv | trial_id,decision,flag,reason,evidence_ref,reviewer_id,decision_utc,protocol_version | versioned decision ID |
| protocol_deviations.csv | deviation_id,session_uid,trial_id,event_time,severity,description,action,approval_ref | deviation_id |
| splits/*.csv | dataset_version,split_id,outer_fold,inner_fold,subject_id,session_uid,block_uid,planned_trial_id,trial_id,partition | split/fold + trial_id |
| windows.csv | window_id,trial_id,segment_id,start_seq,end_seq_exclusive,feature_config_id,split_id,fold,partition,gesture_label | window_id + split/fold |

CSV UTF-8, comma separator, decimal point, ISO timestamps; proper quoting for notes; use empty field for null, not `0`. Data dictionary enum versions must be frozen. Every derived row references original trial/sample range and config/commit. Validate referential integrity, duplicate keys, enum membership, range, class support and consent restrictions before release.

### 8.8. Data integrity, versioning and dataset card

Raw data immutable after finalizing recording. Hash each file with SHA-256, save manifest and protect it. Corrections create versioned metadata/derived files; never overwrite raw. Hash does not prove valid consent or physiological quality. Keep encrypted backups as permitted, verify restore on test files, ensure disk-full/write failure is detected. Restrict access to identity linkage; define retention and deletion workflow including backups.

Dataset Card minimum:

```markdown
# Dataset Card — sEMG-HGR-3CH
- Dataset version / release date / owners:
- Intended use and out-of-scope use:
- Participants / recruitment / ethics decision (nonidentifying):
- Gesture definitions, recording protocol and deviations:
- Hardware revision, mode, fs measured, calibration:
- Electrode placement and documentation:
- Planned / attempted / accepted trials by class, subject, session:
- Missing samples, QC criteria and exclusion summaries:
- Split regimes and known limitations:
- Privacy / license / access constraints:
- Code commit, schema version, checksums:
- Contact / correction and withdrawal route:
```

Không chọn license công khai trước khi trường và consent cho phép. Không coi dữ liệu giả danh hóa là fully anonymous. Public export cần review khả năng liên kết lại qua metadata, timestamp, ảnh và biosignals.

---

## 9. Data Quality Control & Quality Checklist

### 9.1. QC hierarchy and ordering

1. Sample: parser validity, ADC range, sequence, gaps, duplicate rows, clock reset, timestamp consistency.
2. Trial: duration, analysis region, clipping, artifact, label validity, disconnect, placement continuity.
3. Session: baseline pre/post, fs/jitter, mapping, fatigue, missing blocks, hardware changes, event alignment.
4. Dataset: unique IDs, manifest reconciliation, checksum, class balance, subject/session coverage, consent, split integrity.

QC được định nghĩa độc lập với model performance. Khi main bắt đầu, freeze threshold, correction rules và eligibility trước test; người review không dùng predicted labels để quyết định loại trial. Nếu QC cần learned thresholds, fit trên development data hoặc calibration được phép; không lấy toàn dataset/test để học.

### 9.2. Missing samples / sampling timing

Với frame sequence tăng theo segment, sau kiểm tra duplicate/reset/wrap:

`N_missing = sum(max(0, seq[i] - seq[i-1] - 1))`

`missing_rate = N_missing / (N_received_unique + N_missing) * 100%`

Công thức dựa trên gaps quan sát được, không phát hiện frame mất trước mẫu đầu/sau mẫu cuối nếu không biết expected boundary; so sánh expected start/end và event duration khi có. Tính theo toàn session và analysis interval; báo cáo từng segment, không gộp reset thành gap lớn. Duplicates và malformed frames là lỗi riêng.

`fs_measured ≈ (seq_last - seq_first) / elapsed_device_seconds` nếu sequence bao gồm missing frames và timestamp hợp lệ; báo cáo thêm received rate để phân biệt lost data. Đo median/IQR/p95/max inter-frame interval và long gaps theo device clock/bench. Không nhầm host buffering với device sampling jitter. So sánh fs với tolerance đã duyệt ở giai đoạn 03 (TBD); nếu không đủ bằng chứng timing, không freeze.

### 9.3. Saturation / clipping

ADC 10-bit nominal 0–1023. Clipping có thể xuất hiện trong analog front-end trước khi chạm rail ADC. Kiểm tra upper rail, plateau dài, range bất thường, gain; ngưỡng near-rail ADC count TBD theo bench. ENV rest gần 0 có thể hợp lệ, không loại tự động. RAW bipolar output sau sensor có thể có DC offset; kiểm tra cả lower/upper rail nếu phù hợp mode.

Đề xuất REVIEW nếu >0,5% near-upper-rail samples hoặc plateau bất thường trong hold; REJECT nếu xác nhận clipping làm mất thông tin, ví dụ ≥1% trong analysis interval. Tỷ lệ chỉ là engineering trigger, cần freeze định nghĩa rail/plateau và sự khác biệt mode sau pilot. Tính per channel và tổng hợp worst relevant channel cho 3CH eligibility.

### 9.4. Baseline drift and activation check

Dùng baseline 20–30 s trước/sau và các đoạn nghỉ phù hợp, so sánh median, MAD, range. Với ENV/RECT có thể đề xuất:

`D = abs(B_post - B_pre) / max(A_reference, epsilon)`

A_reference là biên độ activation nhẹ đã định nghĩa, ví dụ median hold trừ baseline (cùng đơn vị); epsilon dựa trên noise/ADC resolution. REVIEW nếu D > 0,20 (proposed). Nếu A_reference gần 0, flag invalid reference thay vì tạo kết luận giả. Với RAW, đánh giá DC offset drift và RMS/MAV của AC component theo pipeline hợp lệ. Không sử dụng cùng công thức nếu mode không phù hợp.

Baseline drift có thể do mỏi, hoạt động cơ ngoài ý muốn, placement, tiếp xúc, môi trường. Đánh giá kèm cue và observation; không suy ra nguyên nhân duy nhất từ waveform.

### 9.5. Motion artifacts, flatline, disconnection and outliers

| Signal pattern | Investigation |
|---|---|
| Sharp spikes, large transient | Check cable motion, contact, cue phase, observer notes |
| Flatline / near constant | Compare rest vs activation, expected ENV behavior, bench disconnect signature |
| Step change | Check placement/gain/reset/offset |
| Repeated missing interval | Check serial, file IO, disconnect, buffer overflow |
| High noise across channels | Review approved hardware chain, external interference; stop if safety concern |
| Outlier feature / amplitude | Compare within subject/class/session; physiological difference may be valid |

Có thể dùng robust median/MAD hoặc IQR để flag review (không tự xóa). Không làm thao tác cố ý disconnect khi đang gắn người để lấy mẫu lỗi; kiểm tra failure injection ở bench không có người. Không loại trial vì classifier dự đoán sai. Artifact chỉ được reject khi có lý do kỹ thuật/execution theo criteria, lưu evidence và reviewer. Không mặc định cả 3 kênh phải hoạt hóa cao với mọi lớp.

### 9.6. Decision matrix (proposed thresholds)

| Check | ACCEPT | REVIEW | REJECT from primary |
|---|---|---|---|
| Missing frames | ≤0,1%, no material gap | >0,1%–1% hoặc gap >3 nominal periods | >1% hoặc mất vùng quan trọng không thể phục hồi theo policy |
| ADC range | Valid | Suspect parser/calibration | Invalid unrecoverable |
| Clipping | No significant clipping | Near-rail >0,5% hoặc plateau | Confirmed information loss (e.g. ≥1% clipping) |
| Baseline drift | Within approved limits | >20% reference candidate | Invalid analysis region after review |
| Motion artifact | None/minor | Suspected spike | Artifact materially corrupts hold |
| Flatline/disconnection | Valid mode response | Suspected flatline | Confirmed missing channel |
| Label | Cued and verified | Unclear execution | Wrong/unverifiable critical label |
| Time/sync | Valid, within approved tolerance | Jitter/drift suspected | Cannot reconstruct analysis boundaries |
| Placement | Consistent across analysis interval | Change near boundary | Crosses unapproved placement change |
| Valid duration | Full approved analysis region | Partial/gap, review | Insufficient for frozen window policy |
| Metadata | Critical fields complete | Recoverable fields missing | Critical provenance missing |
| Duplicate | Unique | Suspect duplicate | Confirmed duplicate (retain one original, document) |

REVIEW không phải ACCEPT; trước release, resolve bằng evidence hoặc để ngoài primary. Nếu áp dụng small-gap interpolation, phải định nghĩa trước method/max gap/mode, giữ mask và raw, áp dụng độc lập trong trial/partition, báo cáo sensitivity; mặc định pilot phân tích nguyên vẹn, không impute để che mất dữ liệu. Tất cả thresholds trên chưa phải standard hoặc validated performance. Ngưỡng fs, jitter, sync, valid duration, rail, artifact còn TBD và phải khóa.

### 9.7. Flag dictionary

| Code | Flag |
|---|---|
| Q01 | MISSING_SAMPLES |
| Q02 | TIMESTAMP_ERROR |
| Q03 | ADC_CLIPPING |
| Q04 | ANALOG_SATURATION_SUSPECTED |
| Q05 | BASELINE_DRIFT |
| Q06 | MOTION_ARTIFACT |
| Q07 | SENSOR_DISCONNECTED |
| Q08 | LABEL_MISMATCH |
| Q09 | ELECTRODE_REPLACED |
| Q10 | PROTOCOL_DEVIATION |
| Q11 | FATIGUE_REPORTED |
| Q12 | METADATA_INCOMPLETE |
| Q13 | UNEXPECTED_FLATLINE |
| Q14 | INSUFFICIENT_VALID_DURATION |
| Q15 | DUPLICATE_DATA |
| Q16 | SYNC_UNCERTAIN |
| Q17 | NOT_ATTEMPTED |
| Q18 | REFERENCE_INVALID |

Flags không đồng nghĩa reject: Q09/Q11 có thể chỉ là thông tin. Quality status quyết định theo matrix + evidence. Lưu tất cả flags, không chỉ flag nghiêm trọng nhất.

### 9.8. Data quality checklist (copy to session review)

- [ ] Raw files complete, hash verified, backup successful.
- [ ] All frame rows parse; channel ranges valid; no unlogged reset/wrap.
- [ ] Missing rate + longest gap per segment/trial computed.
- [ ] Device fs/jitter and host synchronization verified.
- [ ] All 3 channels show appropriate response to baseline/activation tests.
- [ ] Saturation/clipping/flatline checked according to mode.
- [ ] Baseline pre/post and motion artifacts reviewed.
- [ ] Cue schedule, actual timestamps, observed execution and trial labels reconciled.
- [ ] Placement changes and electrode replacements logged.
- [ ] Planned/attempted/accepted/retry counts reconciled.
- [ ] Metadata, IDs, eligibility and data dictionary validated.
- [ ] Every rejected/review trial has reason and reviewer.
- [ ] No exclusion based on model error.
- [ ] Independent cross-review by other member completed.

QC summary reports planned, attempted, first-pass accepted, accepted after retry, rejected, review, not attempted by class/subject/session and reasons. Show class imbalance and differential rejection; if main class absent in test, handle per §10–11, not silently change split.

---

## 10. Train / Validation / Test Splitting & Leakage Prevention

### 10.1. Core pipeline

```mermaid
flowchart TD
 R[Raw data + schedule + manifests] --> Q[QC by frozen rules]
 Q --> S[Assign group splits, lock manifest]
 S --> P[Preprocess within allowed partition boundaries]
 P --> W[Windowing + feature extraction]
 W --> F[Fit scaler and feature selection on train only]
 F --> M[Model fit + inner validation]
 M --> L[Lock choices and predictions]
 L --> T[Held-out test evaluation]
```

Split before windowing. Assign retries and near-duplicate derivatives to the same group. Use identical eligibility, split and scoring for channel ablation. If feature extraction has learned parameters, fit inside training folds as well. Never tune on outer test. All preprocessing parameters and software versions logged. scikit-learn Pipeline/grouped CV help but do not replace manifest audit [R10–R12].

### 10.2. A — Within-subject, held-out trials

Train individual model per subject. Main 10 complete blocks/session: propose 6 train, 2 validation, 2 test; seed and block assignments fixed before scoring. Each block contains 5 classes, keeps time-local trials together. Example one session: train blocks 01,02,04,06,07,09; validation 03,10; test 05,08 (illustrative only).

| Partition | Per session/subject | 3 sessions/subject | 12 subjects planned |
|---|---:|---:|---:|
| Train | 30 | 90 | 1.080 |
| Validation | 10 | 30 | 360 |
| Test | 10 | 30 | 360 |

Counts are before QC/exclusions. Actual split manifest records eligibility. Report test trial-level Macro-F1 per subject, then mean across subjects (equal weight). Within-subject across seen sessions cannot support unseen-session claims. If aim chronological within-session prediction, use last blocks as test under separate protocol.

### 10.3. B — Cross-session

```text
Same subject: SES01 -> train | SES02 -> validation | SES03 -> test
All trials of each session stay together.
```

Train on SES01, select on SES02, optionally refit on SES01+02 after freezing config, test SES03. Specify whether final refit used. Session 3 acquired after independent re-placement. 50 planned trials/session/subject. Target-session data excluded from scaler/feature selection/calibration except if explicitly defined adaptation experiment. Report `zero-calibration` and `calibrated` separately; if calibration allowed, allocate disjoint calibration trials and fixed budget. Two-session pilot only explores transfer with preselected model or inner block validation within SES01; cannot claim three-way session split.

Comparison with seen-session performance is influenced by training data size and distribution. To isolate robustness more fairly, predefine matched training budget and test class counts where feasible, report differences in train size; do not attribute every drop solely to electrode shift.

### 10.4. C — Cross-subject fixed holdout

Proposed alternative for N=12: 8 train, 2 validation, 2 test subjects (all sessions each). Counts planned 1.200/300/300. Seed and allocation frozen, no overlapping subject. Two test subjects yield unstable generalization estimates; this is why nested LOSO is preferred for N=12 exploratory cross-subject assessment. Choose primary cross-subject strategy before model evaluation; do not run alternatives and report whichever scores highest. A fixed holdout used for additional confirmation must be truly untouched by method development (including prior LOSO access).

### 10.5. D — Nested Leave-One-Subject-Out (LOSO)

For N=12, outer folds 1–12; one test subject each, other 11 development subjects. Inner GroupKFold (e.g. 3–5 folds, choose and freeze) or inner LOSO on development subjects only. All sessions and trials of outer test subject held out.

```text
Outer fold 1:   test SUB003 | development SUB004 ... SUB014
Inner fold(s):  train / validate by subject groups within development only
Outer fold 2:   test SUB004 | development all remaining main subjects
...
```

Identifiers assume 2 pilot IDs SUB001/SUB002; actual manifest may differ. In each outer fold: choose feature/window/config and single-channel comparator using inner validation; refit only on development; produce locked predictions on test. Aggregate outer test subject scores once, no iterative redesign from outer scores. Hyperparameter search budget comparable across subsets/models. If N=2, inner subject validation is not viable; any transfer demonstration is exploratory only. Outer training sets overlap; statistical uncertainty must acknowledge dependence.

### 10.6. Leakage prevention table

| Risk | Mechanism | Prevention and audit |
|---|---|---|
| Overlapping-window leakage | Adjacent windows share samples | Assign group before windowing; verify raw intervals do not overlap across partitions |
| Same-trial leakage | Non-overlapping windows still share trial context | Keep trial + planned trial/retries together |
| Session leakage | Test session appears in development | Group by session in cross-session |
| Subject leakage | Same participant appears in train and unseen-subject test | Group by subject; exclude pilot identities from main test |
| Normalization leakage | Fit mean/std/min/max using test | Fit on training fold; transform others only |
| Feature-selection leakage | Rank features using all labels | Fit selector on inner training only |
| Hyperparameter tuning on test | Choose model/window using held-out results | Validation/nested CV; lock test |
| Augmentation leakage | Original and derivatives span partitions | Augment train only after group split |
| Temporal filter leakage | Filtering across train/test boundary uses other samples | Trial/segment-local or partition-safe filtering; causal for real-time |
| Resampling/interpolation leakage | Uses future or another partition data | Respect boundaries and mode; fixed policy; causal where needed |
| Duplicate leakage | Copied or relabeled trial in two sets | Hash, source interval and manifest audits |
| Calibration leakage | Uses target test baseline silently | Separate zero-calibration vs explicitly allowed calibration |
| QC leakage | Removes test errors or selects subjects/classes by test performance | Blind/frozen QC and reporting of exclusions |
| Pretrained-model leakage | Same subject/dataset used during pretraining | Track provenance and disjointness |

A noncausal filter may be acceptable for offline static recognition if it stays within permitted data boundaries; cannot claim real-time latency from future-dependent processing. Filtering trial-wise may create edge effects; use protocol-defined margins and document treatment. No windows across trial/placement/segment boundaries.

### 10.7. Windowing example (not final signal-processing protocol)

For 2,5 s valid hold, candidate window 250 ms and stride 125 ms: 19 windows if exactly aligned and complete. Formula `floor((T-L)/H)+1` for T≥L. Choose actual samples `L_samples`/`H_samples` using measured fs and documented rounding; 250 ms/125 ms not mandatory. Evaluate candidates only in development. Retain raw start/end and parent IDs. Majority vote on valid window predictions for trial classification; tie-break by fixed class order or other predeclared rule, never truth label. Report count of valid windows and handling of empty trial. For real-time evaluation, compute causal streaming windows separately and account for smoothing/latency.

### 10.8. Split audit code (illustrative; adapt to real manifests)

```python
# one outer/inner fold at a time; df = eligible trial records with partition
assert df["trial_id"].is_unique
assert df.groupby("planned_trial_id")["partition"].nunique().max() == 1
assert df.groupby("block_uid")["partition"].nunique().max() == 1
if regime == "cross_session":
    assert df.groupby("session_uid")["partition"].nunique().max() == 1
if regime in {"cross_subject", "loso"}:
    assert df.groupby("subject_id")["partition"].nunique().max() == 1
assert set(df["partition"]) <= {"train", "validation", "test"}
# Additional audit: window->trial join, source sample interval overlaps,
# outer-test exclusion from every inner fold, class support, raw checksums,
# no forbidden IDs from pilot, fit-transform provenance.
```

Đây là đoạn minh họa, không phải validator hoàn chỉnh hoặc đã chạy trên dữ liệu thật. Build unit tests với synthetic data cố tình tạo duplicate, overlaps, same trial, same subject across folds, reset và missing class; assert thất bại đúng. Khi split rơi vào class thiếu do QC, không thay seed sau khi thấy test score. Ghi predeclared handling, có thể không đánh giá fold/subject primary nếu không đủ support, báo cáo missingness và sensitivity.

---
## 11. Statistical and Scientific Design / Experimental Design Matrix

### 11.1. Research questions and hypotheses

| ID | Research question | Proposed hypothesis / scope |
|---|---|---|
| RQ1 | Channel subset ảnh hưởng thế nào đến Macro-F1? | H1: 3CH có thể cải thiện so với single-channel được chọn trong development; không giả định tăng đơn điệu |
| RQ2 | Baseline và lightweight models khác nhau thế nào về performance và latency? | H2: model đơn giản có thể đạt trade-off tốt; không khẳng định DL hơn ML |
| RQ3 | Unseen-session re-placement ảnh hưởng thế nào? | H3: performance có thể giảm; biến thiên phiên không chỉ do dịch điện cực |
| RQ4 (new, proposed) | Generalization trên người chưa từng thấy? | H4: subject-independent có thể thấp hơn subject-specific; exploratory với N nhỏ |

Ưu tiên RQ1; RQ3 bổ sung robustness; RQ2 hỗ trợ triển khai; RQ4 theo nguồn lực. Các hypothesis là câu hỏi nghiên cứu, không phải kết luận có sẵn.

### 11.2. Primary / secondary outcomes

**Pilot primary:** usable trial yield trên first planned attempts.

`Yield_first = number of accepted first planned attempts / number of planned trials`

Số planned gồm cả trial không thực hiện. Báo cáo thêm attempted-only yield, retry count, final eligible coverage, failure reasons, session completion và pad consumption. Không để retry làm đẹp first-pass yield. N=2 nên chủ yếu báo cáo count, tỷ lệ từng người, quan sát và độ biến thiên; không kiểm định giả thuyết quần thể.

Pilot secondary: missing frames, clipping, baseline stability, comfort, session duration, reproducibility, label verification, usable trials/class/person. Exploratory: grouped held-out Macro-F1, per-class recall, confusion matrix, class separability. Không dùng pilot score như final test.

**Main primary:** trial-level Macro-F1 trong within-subject held-out trials; primary paired contrast 3CH so với single-channel được chọn bằng development data. Đề xuất giữ một model family (SVM candidate) và selection rule cố định cho contrast chính, để không trộn thay đổi channel count với model family. Model/hyperparameters và channel baseline selection đều chỉ dùng development. Điều này là bổ sung đề xuất, cần GVHD duyệt.

| Metric | Definition / reporting |
|---|---|
| Precision_k | TP_k/(TP_k+FP_k) |
| Recall_k | TP_k/(TP_k+FN_k) |
| F1_k | 2TP_k/(2TP_k+FP_k+FN_k) |
| Macro-F1 | Mean F1_k over predefined K classes |
| Balanced accuracy | Mean recall over predefined K classes with valid support |
| Accuracy | Correct trials / total eligible evaluated trials |
| Confusion matrix | Counts + row-normalized per-class proportions; show support |
| Acquisition quality | Missing frame rate, dropouts, latency components |
| Deployment | Pi inference time p50/p95, CPU, RAM, throughput, end-to-end latency if measurable |

If test has valid support for every class but a class is never predicted, set its precision/F1 to 0 under predeclared zero-division convention. If any intended class has zero true support, primary K-class score for that subject/fold is not comparable; mark not evaluable and show class counts, reasons, number of excluded subjects/folds; any alternative available-class metric is explicitly secondary. Do not remove hard class across test after seeing errors. Aggregate windows to trials by frozen majority rule. Report per-subject scores and equal-weight subject mean as primary, pooled-trial scores secondary. Window-level metric distinct, not independent N.

Latency: define timing reference (cue, observed motion onset, EMG onset or other), acquisition window, preprocessing, inference, decision smoothing, output/display separately; avoid double counting. If onset not measured, report cue-referenced latency or computation latency with correct names. Pi benchmark should include hardware/software versions, warm-up, thread count, repetitions and actual workload. Offline noncausal pipeline is not proof of online performance.

### 11.3. Variables and confounders

| Category | Variables | Control / measurement |
|---|---|---|
| Independent | Channel subset, model family, evaluation regime | Same trials/splits; development-only selection |
| Dependent | Macro-F1, recall, latency, CPU/RAM | Frozen scoring rules |
| Controlled | Gesture cue, timing, posture, mode, gain, fs, pad type | Protocol + configuration lock |
| Grouping | Participant, session, block, planned trial, attempt | Group splits and subject-level inference |
| Biological | Arm size, muscle anatomy, fatigue, contraction intensity, handedness | Record minimal relevant metadata; no claim of force matching |
| Technical | Electrode shift, crosstalk, impedance/contact, channel skew, serial loss | Placement SOP, QC, bench, logs |
| Procedural | Operator, cue latency, practice, time/day, carryover | Randomized blocks, consistency, counterbalance if testing placement |
| Selection | Convenience sample, withdrawals, differential rejection | Flow log, class/subject QC counts, limitations |

### 11.4. Channel ablation matrix

| ID | Channels | Count |
|---|---|---:|
| AB01 | CH1 | 1 |
| AB02 | CH2 | 1 |
| AB03 | CH3 | 1 |
| AB04 | CH1+CH2 | 2 |
| AB05 | CH1+CH3 | 2 |
| AB06 | CH2+CH3 | 2 |
| AB07 | CH1+CH2+CH3 | 3 |

All 2³−1 = 7 nonempty subsets. Use identical raw data, eligibility based on 3CH QC, partition assignment, window boundaries and trial aggregation. Each subset may fit its own scaler/model inside training; equivalent search budget. Report all subsets, not only winner. Primary single-channel selected inside development for each model/subject/fold using predeclared rule; tie-break fixed by ID. If claiming one global best placement, that needs separate validation across people; subject-specific chosen channel does not establish one universally best channel. A sensitivity analysis with subset-specific QC is allowed only when separately defined, because it changes eligible samples.

### 11.5. Experimental design matrix

| ID | Question | Factors | Evaluation | Priority |
|---|---|---|---|---|
| EXP01 | Baseline comparison | Logistic Regression, SVM, RF | Within-subject | High |
| EXP02 | Channel ablation | AB01–AB07, primary fixed family | Within-subject | Primary |
| EXP03 | Session robustness | Seen vs unseen sessions; matched budget if feasible | Cross-session | High |
| EXP04 | Unseen subject | Nested LOSO | Cross-subject | Secondary/exploratory |
| EXP05 | Window/feature sensitivity | Window length/stride, mode-appropriate features | Development only for selection | Before test |
| EXP06 | Edge benchmark | Model family/config, causal pipeline | Raspberry Pi 4 | Secondary |
| EXP07 (optional) | Placement or mode | P01/P02/P03 or RAW/RECT/ENV | Separate balanced protocol | Exploratory, not required |

Do not run EXP05 against locked test to choose optimal window. If EXP07 not collected independently, report only feasibility observations. Use same split IDs for comparable experiments, record compute budget and seed. Experimental run registry belongs in `RESULTS_LOG.md` after actual runs.

### 11.6. Statistical Analysis Plan (SAP)

For primary within-subject comparison define for participant i:

`delta_i = MacroF1_3CH_i - MacroF1_selected1CH_i`

Participant is unit of inference, not trial/window. Report paired score plot, individual deltas, mean/SD, median/IQR, effect in percentage points, and 95% interval when appropriate. Primary target is mean paired delta across evaluable subjects. State number of independent participants and missing/excluded data. With N small, show individual observations prominently, avoid overinterpreting p-value or CI. For confidence interval, a paired t interval may be appropriate if distribution of differences reasonable; subject-level paired bootstrap can be exploratory with enough subjects (report seed, number of resamples, method). Bootstrap resample subjects with both condition scores together, not individual overlapping windows. For LOSO, overlapping training sets induce dependence and naive resampling of fixed scores does not include all retraining variance; report conditional uncertainty and limitations, or use justified resampling with full pipeline where feasible.

| Analysis | Method / conditions |
|---|---|
| Primary contrast | Paired effect + interval; paired t-test if reasonable assumptions and predeclared |
| Nonparametric option | Wilcoxon signed-rank when paired differences and symmetry assumption appropriate; otherwise consider sign test for median-direction inference |
| Multiple configurations | Friedman for complete repeated measurements when appropriate; planned post-hoc paired comparisons |
| Multiple testing | Holm adjustment for secondary comparison family; define family before analysis |
| Class errors | Per-class recall/F1/confusion, support; exploratory |
| Missingness | Report per participant/class/session; sensitivity with predeclared eligibility alternatives |

N=2: descriptive only, no claim of statistical significance, population inference or stable effect size. N=12 remains an exploratory planning target; check assumptions and avoid presenting a nonsignificant result as equivalence. Define alpha (candidate 0.05, two-sided), primary contrast, estimator, test/CI, seed, missing handling, multiplicity before main. No post-hoc power as evidence of no effect. Do not use test to decide model or remove subjects.

### 11.7. Sample size justification and sensitivity

For planning a paired mean-difference contrast, normal approximation:

`n ≈ ((z_(1−alpha/2) + z_(1−beta)) * sigma_d / delta)^2`

`delta` = scientifically meaningful Macro-F1 difference; `sigma_d` = SD of subject-level differences. Illustrative scenarios (not observed or justified estimates), alpha=0.05, power=0.80, z sum ≈2.80:

| Meaningful difference | Assumed SD | Approximate n, rounded up |
|---:|---:|---:|
| 0.05 | 0.05 | 8 |
| 0.05 | 0.10 | 32 |
| 0.05 | 0.15 | 71 |
| 0.10 | 0.10 | 8 |
| 0.10 | 0.15 | 18 |

Normal approximation can underestimate n at small sample sizes; use appropriate t-based/simulation calculation, bounded-score assumptions, recruitment/attrition and design effects when design is fixed. If n evaluable required and expected attrition a, target recruitment ≈ ceil(n/(1−a)). Do not estimate reliable SD solely from 2 pilot subjects or assume the above scenario is actual. Choose meaningful delta from application/literature and obtain variance information from better evidence/pilot expansion. If resources insufficient for planned inference, frame as feasibility/exploratory study. [R8,R9]

---

## 12. Ethics, Safety and Privacy Checklist

### 12.1. Gate 0 — non-negotiable prerequisites

MyoWare connected to Arduino/Pi and external power/USB is a body-contact system. Manufacturer instructions are necessary but not a substitute for system-level electrical safety assessment. Battery or USB isolation alone does not certify safety. Obtain review of exact sensor/shield revision, power, grounding, isolation, fault paths and connected equipment by competent reviewer. Bench-test without attached participants. No changes to wiring while connected to a person. If setup changes, review again before use.

Research involving volunteers (including team members) requires institutional determination of applicable ethics review/approval/exemption and conditions. The Declaration of Helsinki 2024 [R13] provides relevant principles for medical research; local institutional requirements determine application to this engineering thesis. Vietnam Law 91/2025/QH15 on personal data protection has effect from 01/01/2026 [R14]. Confirm applicable requirements and implementing rules with institution; this document does not establish legal compliance or consent adequacy. No medical diagnosis or therapeutic claims.

### 12.2. Informed consent content (outline, not an approved form)

- Purpose, investigator/supervisor contacts, expected procedure and duration, number of visits.
- Noninvasive electrode contact and foreseeable risks/discomfort (skin irritation, fatigue, etc.); no guarantee of zero risk.
- Voluntary participation, refusal without penalty, pauses/withdrawal, no influence on grades.
- What data is collected, why, who has access, where stored, retention period, protection and deletion/withdrawal process; explain limits after valid irreversible anonymization/public release if applicable.
- Separate permission where required for photos, video, future use, public dataset, cross-institution sharing; refusal of optional photography should not exclude if alternate placement documentation is allowed.
- Incident/complaint/contact procedure, compensation if applicable, approval reference, version/date and copy for participant.

Actual form in Vietnamese/plain language, approved before use. Do not store signature/name in raw dataset folder. A subject ID with linkage table is pseudonymization, not irreversible anonymization. sEMG and placement images may still carry identifying information.

### 12.3. Access and data handling

| Data | Storage | Access / release |
|---|---|---|
| Name/contact, screening, signed consent | Separate restricted encrypted store | Authorized custodian only |
| Subject ID mapping | Separate from research data | Minimal access, documented |
| EMG samples, event and session metadata | Controlled research store | Team/reviewers as permitted |
| Placement original photos | Restricted store | No public sharing without specific permission and review |
| Derived features | Controlled store | Same restrictions until approved |
| Aggregate results | Thesis/paper | Review for re-identification, especially N=2 |
| Public dataset | Separate sanitized release | Only approved rights, license, consent and risk review |

Define retention duration and deletion policy with institution (TBD), including backup lifecycle. Use access control, encryption where appropriate, no unnecessary copies, secure transfer. Record data custodian, access authorization and incident response. Withdrawal: verify through authorized linkage custodian, stop new collection, process removal/retention according to approved consent and law; update manifest/checksum/splits and retrain if required, maintain nonidentifying audit where permitted. Do not promise withdrawal of already irreversibly anonymous public data unless feasible and approved.

### 12.4. Pre-human recording ethics checklist

- [ ] GVHD has reviewed protocol version.
- [ ] Institutional ethics determination / approval / exemption documented by authorized party.
- [ ] Safety reviewer checked entire body-contact chain with actual equipment; sign-off stored.
- [ ] Bench test without participants passed.
- [ ] Participant eligibility and consent valid for this version.
- [ ] Voluntariness, pause, withdrawal, no coercion explained.
- [ ] Stop criteria and incident contact/procedure available.
- [ ] Separate consent for optional images/sharing where applicable.
- [ ] Pseudonymized IDs; mapping/consent separate.
- [ ] Access, retention, backup, deletion and sharing rules approved.
- [ ] Operator training and supervision requirements met.
- [ ] No outstanding safety/ethics blockers.

Checklist does not replace formal approval. If any mandatory criterion unresolved, stop; no human data collection.

---

## 13. Minimum Pilot Study Protocol

### 13.1. Objective and design

Pilot 1: 2 participants × 1 session × 5 classes × 6 repetitions = 60 planned trials; 30/person; 6 blocks/person; P01 candidate; 9 s cycle; 18 pads minimum; 12 remaining from 30 if no replacement. Primary usable first-pass yield, not high classification accuracy. Pilot 2: add a second independent session for both participants after acquiring pads; 120 cumulative trials with same protocol if unchanged. If protocol revised, label versions separately, do not pool as identical conditions; re-pilot version intended for main.

### 13.2. Staged execution

| ID | Stage | Output / completion |
|---|---|---|
| PILOT-00 | Bench, no human | Verified acquisition chain, mode, fs, timestamp, throughput, parser, file storage, safety/ethics documentation |
| PILOT-01 | Subject 1 | 30 planned trials, logs, metadata, QC; only after gates |
| PILOT-02 | Subject 2 | 30 planned trials under same version or documented amendment |
| PILOT-03 | QC | Counts, timing, clipping, artifacts, drift, label and placement review |
| PILOT-04 | Separability | Feature plots, grouped validation, confusion matrix, individual results |
| PILOT-05 | Refinement | Decide P01/P02/P03, gesture set, timing, QC with reasons |
| PILOT-06 | Independent re-placement | Second visit for both, repeatability and resources assessment |
| PILOT-07 | Protocol freeze | Approved version 1.0.0, split/SAP lock, main feasibility decision |

### 13.3. Bench validation plan (no human)

| Test | Objective | Evidence / pass rule |
|---|---|---|
| BENCH01 | Inventory and exact revisions | Board photos/docs; mapping verified |
| BENCH02 | Frame generation and parser | Known synthetic/test input, correct CH order and range |
| BENCH03 | Sustained throughput | Measured fs/received rate/sequence, duration at least expected session; thresholds approved |
| BENCH04 | Reset/wrap, malformed frame | Failure injection off-body; segment handling, explicit flags |
| BENCH05 | Host/device synchronization | Cue events mapped with documented uncertainty |
| BENCH06 | Save/stop/restart, disk failure | No silent overwrite/data loss; recovery procedure |
| BENCH07 | QC and split unit tests | Synthetic gaps, clipping, leakage, label mismatch detected |
| BENCH08 | Safety and ethics review | Signed evidence from authorized reviewers; not inferred from software pass |

Bench conditions and injection methods must not compromise electrical safety. Quantitative fs/jitter/sync/transport thresholds TBD from stage 03 and actual measured output mode. Never treat synthetic tests as physiology.

### 13.4. Pilot baseline analysis

Use simple models (Logistic Regression, SVM, Random Forest). No need for CNN/LSTM/Transformer yet. Exploratory leave-one-block-out per person with fixed feature set and predefined model config, or inner validation if tuning. Compare grouped scores and confusion matrices per subject. Do not use all windows in randomly shuffled CV. If choose new placement/classes based on pilot, collect independent main dataset.

| Candidate feature | RAW-mode considerations | ENV/RECT considerations |
|---|---|---|
| MAV | AC amplitude after appropriate offset treatment | Amplitude of processed output, not raw MAV |
| RMS | AC RMS with appropriate processing | RMS of output envelope/rectified signal |
| STD/VAR | Dispersion | Output variability |
| WL | Depends strongly on fs, noise/filter | Slope/variation of output; compare same fs |
| Spectral features | Only with verified bandwidth/fs/anti-aliasing | Not raw EMG MDF/MNF by default |

Stage 05 must specify filtering, feature parameters and calibration for actual mode. Visualize time series by channel, distribution per class/trial/person, correlation (not proof of crosstalk), baseline pre/post, missingness heatmap and confusion matrix. Exploratory pilot scores are not validated research outcomes. If class confusion, review label, placement, signal quality, intensity and posture first.

### 13.5. Pilot report template

```markdown
# Pilot Review — [protocol version / run ID]
- Safety and ethics evidence references:
- Acquisition configuration / fs measured / mode / firmware:
- Participants and sessions (pseudonymous):
- Planned / attempted / first-pass accepted / final eligible / rejected / review:
- Per-class and per-subject counts:
- Missing rate, longest gap, jitter, clipping, baseline drift:
- Placement feasibility and changes:
- Fatigue/comfort and deviations (nonidentifying):
- Electrode stock before / used / replaced / remaining:
- Exploratory split ID, model, features, scores and limitations:
- Failure analysis and evidence paths:
- GO / REVISE / STOP, rationale, owner, review date:
- Protocol amendments / next validation:
```

---

## 14. Acceptance Criteria & Progression Decision

### 14.1. Proposed acceptance criteria (to review before main)

| Criterion | Target / rule | Priority |
|---|---|---|
| Electrical safety + ethics | Complete with authorized evidence | Mandatory |
| Critical metadata and traceability | 100% accepted trials | Mandatory |
| Label validity | All accepted trials verified | Mandatory |
| Unexpected disconnect / unrecoverable reset | None within accepted trial | Mandatory |
| Split leakage | 0 detected violations; audit required | Mandatory |
| Raw integrity and backup | Verified hashes, backup | Mandatory |
| First-pass usable yield | ≥90% (≥54/60 planned) | High |
| Valid first-pass trials/class/person | ≥5/6 (and report after retry separately) | High |
| Missing frames | ≤0,1% target; review gaps per §9 | High |
| Measured fs/jitter/sync | Approved tolerances from bench; currently TBD | High |
| Significant clipping/artifact | No confirmed information loss in accepted interval | High |
| Placement repeatability | Independent second sessions reviewed; no unsupported claim | High |
| Exploratory Macro-F1 | ≥0,70 engineering target | Exploratory only |
| Exploratory per-class recall | ≥0,60 engineering target | Exploratory only |

These thresholds are project proposals, not manufacturer/IEEE/SENIAM standards. The first-pass yield and class minimum are simultaneous checks: 54/60 alone does not ensure every subject/class has enough data. A low model score triggers investigation, not automatic data deletion or stop if safety/QC otherwise pass. Conversely, high score cannot override ethics, safety, or integrity failure. No claims of achieving any target until real evidence.

### 14.2. Go / Revise / Stop

| Decision | Criteria | Action |
|---|---|---|
| GO to next pilot phase | All mandatory gates met; QC/yield acceptable, no unexplained severe errors | Run independent re-placement pilot, review costs |
| GO to main | Re-placement and SOP feasibility reviewed; all required values frozen and signed; funding/participants/approvals available | Collect under v1.0.0 |
| REVISE | High class confusion, placement overlap, signal quality/timing not adequate, missing metadata, insufficient first-pass yield | Investigate; versioned amendment and re-pilot |
| STOP | Safety/ethics absent, participant requests stop, discomfort, device abnormality, data provenance irrecoverable | Stop relevant measurement, escalate under approved SOP, resolve before restart |

### 14.3. Failure analysis matrix

| Observation | Potential cause / next investigation |
|---|---|
| Rest vs Open Hand confused | Open Hand not active, baseline instability, support posture |
| Fist vs Wrist Flexion confused | Finger/wrist co-activation, CH1/CH2 placement, force variation |
| Open Hand vs Wrist Extension confused | Shared extensor activity; consider P03 after review |
| All channels noisy | Approved source/grounding/chain check off-body, environmental conditions |
| One channel inactive | Contact, mapping, gain, sensor fault, mode-specific baseline |
| High same-session score, low cross-session | Re-placement, distribution shift, calibration, different training sizes |
| Near-perfect unexpected accuracy | Check leakage, duplicate frames, cue/label contamination, subject IDs |
| Increasing drift/fatigue | Breaks, shorter sessions, contact and baseline checks |
| Missing frames | Revisit serial throughput, device timing, storage/parser |

Do not use hardware reconfiguration while participant attached. If data problem may also be safety problem, stop and consult reviewer.

---

## 15. Task Division for Two Members & Project Management

### 15.1. Roles

A (proposed Hardware & Acquisition Lead): board/firmware, serial, bench, safety evidence coordination, placement SOP, acquisition app, stream logs. B (proposed Dataset & Research Lead): gesture cards, experimental design, ethics paperwork coordination, randomization, metadata/QC/split, statistics, dataset releases. Both cross-review, neither self-certifies electrical safety/ethics. Roles can swap based on actual skills.

External participant sessions: one operator/observer supports posture, cue execution, consent process and placement; other monitors acquisition, events and QC. For two team members as pilot participants, the other member must act as operator/observer; follow approved supervision requirements and obtain additional staff if required. No independent observer is a limitation when only two people available.

### 15.2. Work breakdown structure (WBS)

| Task | Deliverable / acceptance | Owner | Reviewer | Dependency |
|---|---|---|---|---|
| DS01 | Gesture definition cards, version and labels | B | A/GVHD | Literature |
| DS02 | Placement SOP and record template | A | B/GVHD | Anatomy/manufacturer |
| DS03 | Exact system safety evidence | A | Qualified reviewer | Stage 03 |
| DS04 | Institutional ethics determination, approved consent | A+B | GVHD/authorized body | DS01–03 as applicable |
| DS05 | Acquisition app, cue/events, versioned logs | A | B | Hardware config |
| DS06 | Randomization generator + schedule test | B | A | DS01 |
| DS07 | Schema, IDs, manifest validator | B | A | DS05 |
| DS08 | Bench validation logs, failure tests | A | B/qualified reviewer | DS03/05/07 |
| DS09 | Pilot 1 raw, metadata and QC capture | A+B | GVHD | Safety + ethics + bench |
| DS10 | QC scripts, synthetic unit tests | B | A | DS07 |
| DS11 | Pilot report and separability analysis | B | A/GVHD | DS09/10 |
| DS12 | Amendment / placement refinement | A+B | GVHD / reviewers | DS11 |
| DS13 | Pilot 2 independent sessions | A+B | GVHD | DS12 + pads + gates |
| DS14 | Protocol, QC, split/SAP freeze | A+B | GVHD | DS13 |
| DS15 | Main collection & locked release | A+B | GVHD | DS14, budget, recruitment |

No calendar deadlines provided; sequence by dependencies instead of invented dates. Example work-package plan after gates: Week A software/bench and template preparation; Week B pilot 1 and QC; Week C amendment and second visit if allowed; main thereafter. Actual schedule depends on approval, acquisition readiness, recruitment and electrode supply. Ethics approval is not assumed to fit any estimated week.

### 15.3. Required deliverables mapping (15/15 design items)

| # | Deliverable | Location | Status |
|---:|---|---|---|
| 1 | Dataset Design Specification | §1 | Proposed |
| 2 | Gesture Class Table | §2 | Proposed |
| 3 | Sensor Placement Protocol | §3 | Proposed |
| 4 | Participant Recruitment Plan | §4 | Proposed |
| 5 | Recording Session Procedure | §5 | Proposed |
| 6 | Trial Timing Diagram | §6 | Designed |
| 7 | Dataset Folder Structure | §8.1 | Designed |
| 8 | Metadata Schema & Data Dictionary | §8.2–8.7 | Designed |
| 9 | Data Quality Checklist | §9 | Designed |
| 10 | Train/Validation/Test Splitting Plan | §10 | Designed |
| 11 | Experimental Design Matrix | §11 | Proposed |
| 12 | Ethical and Privacy Checklist | §12 | Designed, pending approvals |
| 13 | Pilot Study Protocol | §13 | Proposed |
| 14 | Acceptance Criteria | §14 | Proposed |
| 15 | Task Division for Two Members | §15 | Proposed |

These design deliverables are present in this file, not evidence of execution or approved forms.

---

## 16. Appendices — reusable templates

### A. Session record sheet

```markdown
# Session Record
- Subject ID / Session ID / Phase:
- Date-time UTC / local timezone / operator:
- Protocol version / schedule hash / software commits:
- Safety approval ref / ethics ref / consent ref (no PII):
- Arm side / handedness / posture / conditions:
- Mode / sensor IDs / gain / ADC ref / fs measured / baud:
- Placement instance IDs / photo or diagram refs:
- Baseline pre/post refs / fatigue score if approved:
- Planned / attempted / accepted first / retries / eligible:
- Pads before / used / replacements / remaining:
- Events / deviations / stop or interruption refs:
- Raw file checksums / backup verification:
- QC status / reviewer / date:
```

### B. Placement record sheet (repeat per channel)

```markdown
# Placement Record
- Placement instance / subject / session / channel:
- Configuration / target region / sensor revision and ID:
- Arm side / proximal and distal landmarks:
- Reference length (mm) / MID distance (mm) / normalized position:
- Circumference and angle convention / orientation (deg):
- MID–END spacing (mm) / REF site:
- Pad model/lot/expiry / skin prep / fixation / operator:
- Photo or diagram ref / permission status:
- Effective segment and frame range:
- Baseline/activation verification evidence:
- Deviations / reviewer:
```

### C. QC and exclusion decision record

```markdown
# Trial QC Record
- Trial ID / planned trial ID / attempt / subject / session:
- Raw segment / interval / analysis interval:
- Expected label / observed label / verification source:
- Received frames / missing frames / longest gap:
- Channel clipping/flatline/artifact metrics:
- Timing / synchronization / placement continuity:
- Threshold version / flags:
- ACCEPT / REVIEW / REJECT:
- Evidence and reason (not based on classifier correctness):
- Primary eligibility / retry relation:
- Reviewer / date / QC run ID:
```

### D. Draft protocol config (YAML, not approved)

```yaml
protocol_version: '0.1.0'
status: PROPOSED
human_recording_authorized: false
study_phase: pilot
pilot:
  participants: 2
  sessions_per_participant: 1
  gesture_classes: [G00, G01, G02, G03, G04]
  repetitions_per_class: 6
main_candidate:
  participants: 12
  sessions_per_participant: 3
  repetitions_per_class: 10
placement_candidate: P01
posture_candidate: POSTURE01
acquisition:
  output_mode: null
  fs_target_hz_per_channel: null
  fs_measured_hz_per_channel: null
  baud: null
  adc_reference_v: null
  channel_read_order: [CH1, CH2, CH3]
  sync_tolerance_us: null
trial_timing_seconds:
  move: 1
  hold: 3
  return: 1
  rest: 4
  analysis_start: 1.25
  analysis_end_exclusive: 3.75
randomization:
  method: complete_randomized_blocks
  master_seed: null
qc_candidate:
  missing_accept_max_percent: 0.1
  missing_reject_above_percent: 1.0
  gap_review_periods: 3
  near_rail_review_above_percent: 0.5
  rail_definition: null
  confirmed_clipping_reject_candidate_percent: 1.0
  baseline_drift_review_above_fraction: 0.20
  fs_tolerance: null
  jitter_tolerance: null
  minimum_valid_duration_policy: null
  retry_max_per_planned_trial_candidate: 1
acceptance_candidate:
  first_pass_yield_min: 0.90
  min_first_pass_per_class_per_pilot_subject: 5
  exploratory_macro_f1_target: 0.70
  exploratory_per_class_recall_target: 0.60
  split_leakage_violations_max: 0
```

Application must not treat `human_recording_authorized: false` or missing approvals as permission. This config is a template; software authorization flag is not proof of actual approval. Do not fill nulls by guessing. Schema, timing and units need consistency tests before use.

### E. Protocol freeze sign-off (blank)

| Item | Version / evidence | Reviewer | Date / decision |
|---|---|---|---|
| Electrical safety, approved configuration | TBD | Qualified reviewer | TBD |
| Institutional ethics determination and consent | TBD | Authorized unit | TBD |
| Gesture cards and posture | TBD | GVHD/A+B | TBD |
| Mode, fs, timestamp, ADC, gain | TBD | A+B | TBD |
| Placement and repeatability pilot | TBD | A+B/GVHD | TBD |
| Trial timing and randomization | TBD | A+B | TBD |
| QC thresholds, eligibility and retries | TBD | A+B/GVHD | TBD |
| Sample size / recruitment / resources | TBD | GVHD | TBD |
| SAP, primary outcome, split strategy | TBD | GVHD/A+B | TBD |
| Storage, retention, access, sharing | TBD | Authorized custodian | TBD |
| Main protocol final approval | TBD | GVHD / authorized reviewer | TBD |

### F. Preflight / postflight quick card

**Before:** gates → ID/schedule → approved hardware check → storage/clock test → consent/placement → baseline/practice → recording.  
**During:** observe, log, pause when needed, no silent parameter changes, stop on discomfort or abnormal equipment.  
**After:** baseline → safe removal → raw finalize → counts/QC → checksums/backup → reviewer → update run log.

---

## 17. Research decisions, blockers and handoff

### 17.1. Proposed decisions for shared decision register

| ID | Proposed decision | Required evidence |
|---|---|---|
| D02 | Freeze RAW/RECT/ENV and sampling after bench | Datasheet/bench, actual mode |
| D03 | Initial 5 gesture classes G00–G04 | Pilot class separability |
| D04 | P01 first, alternatives conditional | Anatomy, feasibility/re-placement |
| D05 | Simple baselines SVM/RF/LR | Development evaluation |
| D06 | Group split before windowing, nested LOSO if viable | Split manifests and leakage audit |
| D07 | All 7 nonempty subsets on same trials | Comparable eligibility and splits |
| D08 | Safety and ethics mandatory | Authorized evidence |
| D09 | Pi benchmark on actual causal pipeline | Latency/resource logs |
| D10 (candidate) | Pilot 2×1×5×6 = 60 | Budget and first-pass QC |
| D11 (candidate) | Main target 12×3×5×10 = 1.800 | Justification and resources |
| D12 (candidate) | 1+3+1+4 s cycle | Timing pilot |
| D13 (candidate) | Complete randomized blocks | Schedule tests |
| D14 (candidate) | Pilot usable first-pass yield primary | Approved definition |
| D15 (candidate) | Trial-level Macro-F1 primary contrast | SAP review |
| D16 (candidate) | Pilot separate from main evaluation | Subject IDs/release audit |
| D17 (candidate) | Freeze QC, split and SAP before main | Sign-off and version lock |

D10–D17 are candidate IDs; check latest decision register before appending. Existing D01–D09 remain draft unless approved. Do not overwrite history. Record alternatives, rationale, date, owner/reviewer, status and evidence.

### 17.2. Blockers / unresolved questions

| Blocker | Next action | Owner candidate |
|---|---|---|
| Electrical safety not established | Review actual connected chain, faults and isolation | A + qualified reviewer |
| Ethics status unknown | Consult institution; approval/exemption as applicable | A+B/GVHD |
| Output mode and fs not verified | Stage 03 bench, shield revision/path validation | A |
| Timing/skew/sync tolerance TBD | Measure and approve | A+B |
| Placement P01 untested; boards may overlap | Supervised placement feasibility after gates | A |
| Inventory only declared | Check pad type, expiry, sensor/cable revisions | A |
| 30 pads insufficient for two visits/person | Procure based on stock and reserve | A+B |
| Sample size not justified empirically | Literature, expanded pilot, SAP sensitivity | B/GVHD |
| Budget/deadline/recruitment unknown | Resource plan and feasibility check | A+B |
| No actual dataset/results | Bench then approved pilot | A+B |

No actual measurements, model scores, safety approval or ethics approval have been generated in this document. The prior PROMPT 03 hardware report and PROMPT 02 literature review full files were not present in the accessible project folder in this turn, so their detailed conclusions have not been assumed. This file is based on the accessible shared project documents, the PROMPT 04 discussion, and selected external references. Code snippets are illustrative and not a tested acquisition application. No existing project file has been modified.

### 17.3. Update shared files after review

| Shared document | Suggested change |
|---|---|
| PROJECT_CONTEXT.md | Add approved dataset scope, inventory and blockers |
| RESEARCH_DECISIONS.md | Add reviewed decision entries, do not erase draft history |
| EXPERIMENT_PROTOCOL.md | Add reference to this detailed spec; replace TBD only with verified/approved settings |
| RESULTS_LOG.md | Actual bench/pilot results, run IDs, metrics and evidence only |
| TASK_TRACKER.xlsx | Add DS01–DS15 tasks with actual owners, deadlines, acceptance criteria |

### 17.4. Handoff to PROMPT 05 — Signal Processing & Machine Learning

Required inputs: actual mode/fs, verified ADC/gain, dataset schema/version and manifest, gesture/placement definitions, trial timing and eligibility, split regime, primary outcome, pilot failure analysis. Build mode-specific preprocessing; do not assume RAW spectral properties for ENV. Develop with synthetic data for unit tests only until real data exists. Freeze training/validation pipeline, compare simple baselines first, evaluate channel ablation and robustness on locked test. Stage 06 benchmarks causal inference on Pi, not offline accuracy alone.

---

## 18. Scientific references & evidence map

Selected references checked via manufacturer, publisher, official or documentation pages when preparing this Markdown on 01/12/2026. The numerical design decisions in this file are proposed by the assistant, not claimed as mandatory values from references. Source list is a targeted methodological reference set, not a new systematic literature review.

| ID | Reference / URL | Application and limit |
|---|---|---|
| R1 | SparkFun. *Getting Started with the MyoWare 2.0 Muscle Sensor Ecosystem*. https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all | Hardware ecosystem, placement/handling precautions. Exact revision and system safety still need review. |
| R2 | SparkFun. *MyoWare 2.0 Muscle Sensor*. https://www.sparkfun.com/myoware-2-0-muscle-sensor.html | Sensor documentation entry point; verify physical device. |
| R3 | Atzori et al. (2014). *Electromyography data for non-invasive naturally-controlled robotic hand prostheses*. Scientific Data 1, 140053. https://doi.org/10.1038/sdata.2014.53 | Dataset methodology; not direct validation of this 3CH design. |
| R4 | NinaPro. *DB2*. https://ninapro.hevs.ch/instructions/DB2.html | Participant/gesture counts, repetition timing; planning reference. |
| R5 | SENIAM project. https://www.seniam.org/ | General sEMG placement/reporting resource; not a claim P01 is SENIAM validated. Consult actual applicable guidance. |
| R6 | Mogk & Keir (2003). *Crosstalk in surface electromyography of the proximal forearm during gripping tasks*. J Electromyogr Kinesiol. https://pubmed.ncbi.nlm.nih.gov/12488088/ | Forearm crosstalk and placement limitations. |
| R7 | Kaczmarek et al. (2019). *putEMG—A Surface Electromyography Hand Gesture Recognition Dataset*. Sensors 19(16), 3548. https://doi.org/10.3390/s19163548 | Multi-subject, multi-session dataset design. |
| R8 | Teresi et al. *Guidelines for Designing and Evaluating Feasibility Pilot Studies*. https://doi.org/10.1097/MLR.0000000000001664 | Feasibility aims, progression and limits of small pilot estimates. |
| R9 | *A Brief Overview of Pilot Studies and Their Sample Size Justification*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11128343/ | Precision and feasibility-oriented sample-size rationale. |
| R10 | scikit-learn. *Common pitfalls and recommended practices*. https://scikit-learn.org/stable/common_pitfalls.html | Training-only transformations and Pipeline. |
| R11 | scikit-learn. *Cross-validation: evaluating estimator performance*. https://scikit-learn.org/stable/modules/cross_validation.html | Grouped cross-validation reference; verify installed version. |
| R12 | scikit-learn. *Nested versus non-nested cross-validation*. https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html | Nested selection principle; group by subject for this project. |
| R13 | World Medical Association (2024). *Declaration of Helsinki — Ethical Principles for Medical Research Involving Human Participants*. https://www.wma.net/policies-post/wma-declaration-of-helsinki/ | Ethical principles; institutional requirements determine approval route. |
| R14 | Quốc hội Việt Nam. Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, hiệu lực 01/01/2026. https://vanban.chinhphu.vn/?docid=214590&pageid=27160 | Legal reference; verify applicable implementing requirements with institution. |
| R15 | Arduino. *UNO R3*. https://docs.arduino.cc/hardware/uno-rev3/ | Board reference; verify ADC configuration and reference. |

R5, R11 and R15 are supplementary documentation entry points retained for implementation review, not claims that every linked page/revision has been examined in full. Literature specifics and approved safety details must be rechecked when freezing the protocol.

---

## 19. Final recommendation

Start with a small, well-documented pilot: **2 participants × 1 session × 5 classes × 6 repetitions = 60 planned trials**, after safety and ethics gates. Then obtain sufficient electrodes for both second visits, review repeatability, lock protocol and expand only when justified. A 1.800-trial dataset with clear metadata, group-based evaluation, valid labels, independent sessions and transparent exclusions is scientifically more useful than a large number of highly overlapping windows from two individuals with uncontrolled leakage.

The deliverable is a detailed **design specification**, not a completed experiment. Priority of stage 04: data quality, repeatability, reproducibility, scientific validity and participant safety; not maximizing reported accuracy.

**End of document — v0.1.0 Draft / Proposed.**
