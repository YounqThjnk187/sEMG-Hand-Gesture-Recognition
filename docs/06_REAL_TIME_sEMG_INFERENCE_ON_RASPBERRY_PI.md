# REAL-TIME sEMG INFERENCE ON RASPBERRY PI

> **PROMPT 06 — Technical Architecture, Edge AI Deployment & Benchmark Protocol**  
> Project: sEMG Hand Gesture Recognition – Graduation Thesis  
> Version: 1.0 | Ngày: 01/12/2026 | Status: **Draft / Proposed — chưa triển khai, chưa nghiệm thu**  
> Đối tượng: Nhóm 2 thành viên, GVHD, Codex, người review mã nguồn và thực nghiệm.

## 0. Executive summary

Mục tiêu giai đoạn 06 là chuyển pipeline sEMG và Machine Learning từ nghiên cứu offline sang hệ thống nhận dạng cử chỉ tay trực tuyến trên Raspberry Pi 4 Model B 8GB. Arduino UNO R3 đảm nhiệm thu mẫu ba kênh, còn Raspberry Pi chịu trách nhiệm giải mã, xử lý tín hiệu, tạo cửa sổ, inference, smoothing, hiển thị, lưu dữ liệu và đánh giá hiệu năng. Hệ thống phải có replay mode để phát triển, kiểm thử và tái lập kết quả mà không cần kết nối cảm biến.

Đây là kiến trúc **soft real-time**, không phải hệ thống hard real-time, thiết bị y tế hoặc bộ điều khiển an toàn. Không đánh đồng prototype chạy được với hệ thống đã được chứng minh đáng tin cậy. Mục tiêu nghiên cứu là đo trade-off giữa hiệu quả nhận dạng, độ trễ, tài nguyên, tính toàn vẹn dữ liệu và độ ổn định trên edge device.

### 0.1. Phạm vi và trạng thái bằng chứng

| Nội dung | Trạng thái tại thời điểm lập tài liệu |
|---|---|
| Phần cứng: 3 MyoWare 2.0, 3 Link Shields, 1 Arduino Shield, 3 TRS cables, UNO R3, Pi 4 8GB | Inventory do nhóm khai báo; chưa xác minh revision và cấu hình |
| Signal mode, channel mapping, sampling rate, wiring, ADC reference | Pending / TBD |
| Gesture classes, subject/session/trial, model cuối cùng | Pending / TBD |
| Safety và ethics | Gate 0 / D08 chưa có bằng chứng phê duyệt |
| Dataset, source code, trained model, kết quả hardware benchmark | Chưa được cung cấp để kiểm tra |
| D09 – Pi deployment | Proposed |
| T20/T21/G6 | Backlog/Backlog/Pending |

Tài liệu này tổng hợp và chi tiết hóa phân tích PROMPT 06 đã trao đổi. Các hợp đồng giao tiếp, ngưỡng nghiệm thu, cấu hình mẫu và milestone là thiết kế đề xuất; không phải firmware hoặc source code đã được chạy. Các tài liệu PROMPT 03–05 phiên bản riêng không có trong các file hiện hành được cung cấp cho lượt này; cần đối chiếu khi tích hợp. Không tự thay đổi `RESEARCH_DECISIONS.md`, `EXPERIMENT_PROTOCOL.md`, `RESULTS_LOG.md` hay `TASK_TRACKER.xlsx`.

### 0.2. Nguồn nội bộ và truy vết

| Nguồn | Nội dung kế thừa |
|---|---|
| `PROJECT_CONTEXT.md` v1.0 | Inventory, 2 thành viên, mục tiêu prototype và nghiên cứu, giới hạn chưa xác minh |
| `RESEARCH_DECISIONS.md` v1.0 | D02 mode, D05 SVM/RF, D06 group-aware split, D07 channel ablation, D08 safety, D09 Pi deployment |
| `EXPERIMENT_PROTOCOL.md` v1.0 | Gate 0, raw sample schema, metadata, QC, split trước windowing, latency decomposition |
| `RESULTS_LOG.md` v1.0 | Run registry, evidence, trạng thái Verified/Invalidated; chưa có số liệu thật |
| `TASK_TRACKER.xlsx` | T16 preprocessing (A), T17 baseline (B), T20 streaming/replay/export (A, 12h, tuần 8–9), T21 benchmark/UI/recovery (A, 12h, tuần 9–10), G6 real-time demo tuần 10 |

### 0.3. Technology stack đề xuất

| Thành phần | P0 / ưu tiên | Phương án mở rộng |
|---|---|---|
| Firmware | Arduino C/C++, ADC scheduler | Tối ưu timer/ADC sau bench |
| OS | Raspberry Pi OS 64-bit | Lite cho headless |
| Giao tiếp | USB Serial, pySerial; CSV debug, binary v1 | Batch binary nếu benchmark cần |
| Processing | Python, NumPy, SciPy | Tối ưu native khi có profiling |
| ML | scikit-learn + model bundle | ONNX Runtime; LiteRT/TFLite, PyTorch nếu có model phù hợp |
| Visualization | PyQtGraph + PySide6/Qt | Tkinter fallback, headless |
| Config / logs | YAML, JSONL, CSV | Parquet sau khi có lý do và schema tương thích |
| Monitoring / tests | psutil, monotonic clock, pytest | HIL, fault injection |
| Version control | Git, GitHub, Codex, peer review | CI và release artifacts |

### 0.4. Các nguyên tắc không được vi phạm

1. Architecture/contract trước code; triển khai từng milestone có test.
2. Không hardcode đường dẫn theo máy, port hoặc gesture mapping.
3. Không silent data loss, không unbounded queues, không inference trên dữ liệu invalid.
4. Preprocessing, feature order, normalization, windowing và model phải đồng nhất training–serving.
5. Không fit scaler/selector trên test hoặc stream online ngoài calibration đã duyệt.
6. Không giả lập rồi trình bày là dữ liệu đo người hoặc benchmark phần cứng thật.
7. Không đo trên người khi Gate 0 chưa được đáp ứng; bench/replay trước.
8. Không chọn runtime bằng giả định nhanh hơn; đo trên cùng Pi, model và input.
9. Mọi quyết định khoa học, threshold, thay đổi protocol có version, người duyệt và bằng chứng.

## Mục lục

- [1. Kiến trúc tổng thể](#1-kiến-trúc-tổng-thể)
- [2. Communication protocol](#2-communication-protocol)
- [3. Raspberry Pi software architecture](#3-raspberry-pi-software-architecture)
- [4. Circular buffer](#4-circular-buffer)
- [5. Real-time signal processing](#5-real-time-signal-processing)
- [6. Model deployment](#6-model-deployment)
- [7. Model artifact contract](#7-model-artifact-contract)
- [8. Latency và performance metrics](#8-latency-và-performance-metrics)
- [9. GUI specification](#9-gui-specification)
- [10. Reliability engineering](#10-reliability-engineering)
- [11. Benchmark experiments A–H](#11-benchmark-experiments-ah)
- [12. Installation và configuration](#12-installation-và-configuration)
- [13. Automated test plan](#13-automated-test-plan)
- [14. Milestone roadmap M00–M11](#14-milestone-roadmap-m00m11)
- [15. Phân công và tiến độ](#15-phân-công-và-tiến-độ)
- [16. Codex instructions](#16-codex-instructions)
- [17. Demonstration checklist](#17-demonstration-checklist)
- [18. Deliverable register và quality gates](#18-deliverable-register-và-quality-gates)
- [19. Decisions, risks, blockers](#19-decisions-risks-blockers)
- [20. Tài liệu tham khảo và kết luận](#20-tài-liệu-tham-khảo-và-kết-luận)

---

## 1. Kiến trúc tổng thể

### 1.1. Full system architecture

```mermaid
flowchart TD
    C1[MyoWare CH1] --> SH[Link Shields + TRS + Arduino Shield]
    C2[MyoWare CH2] --> SH
    C3[MyoWare CH3] --> SH
    SH --> ADC[Arduino UNO: ADC scheduler]
    ADC --> PK[Sequence + device timestamp + frame + CRC]
    PK --> USB[USB Serial - safety gate required]
    USB --> SR[Pi: serial reader / decoder]
    RP[Recorded dataset / Replay Source] --> VAL
    SR --> VAL[Sample validator / continuity / quality events]
    VAL --> RAW[Raw recording queue]
    VAL --> PP[Causal preprocessing + state]
    PP --> RB[Fixed-size circular buffer]
    RB --> WM[Window manager]
    WM --> FE[Feature extraction / tensor adapter]
    FE --> ML[Model engine + scaler]
    ML --> SM[Prediction smoothing + validity gate]
    SM --> GUI[GUI / CLI / latest prediction]
    VAL --> MET[Performance + health monitor]
    WM --> MET
    ML --> MET
    SM --> MET
    RAW --> DISK[Run artifacts + manifest]
    MET --> DISK
    SM --> DISK
```

Sơ đồ logic, không phải sơ đồ đấu nối điện. Toàn bộ dây, nguồn, USB, thiết bị ngoại vi cần kiểm tra an toàn trước khi kết nối với người. Signal mode đi qua Link Shield/Arduino Shield phải xác minh theo revision và bench, không suy ra từ tên sensor.

### 1.2. Hardware responsibilities

Arduino UNO R3 (ATmega328P, 16 MHz, SRAM 2 KB, ADC 10-bit theo thông số thiết bị [R01]) chỉ làm acquisition: lên lịch chu kỳ, đọc ba kênh tuần tự, gán sequence và timestamp lấy mẫu, mã hóa frame, gửi serial, cung cấp counter và status. Không thực hiện FFT, classifier, GUI, dataset management hay cấp phát buffer lớn. Không giả định ADC đọc đồng thời ba kênh; phải đo/sketch channel skew và settling time khi đổi ADC mux. Không giả định ADC reference bằng 5 V chính xác; lưu ADC counts nếu chưa calibration.

Pi 4 chịu trách nhiệm tất cả processing cấp cao. CPU, RAM 8GB và hệ điều hành Linux không bảo đảm deadline; theo dõi p95/p99, thermal throttling, nguồn và scheduling jitter. Không cần accelerator trong MVP.

### 1.3. Bottleneck analysis

| Điểm nghẽn | Dấu hiệu | Phòng ngừa / bằng chứng |
|---|---|---|
| ADC tuần tự, settling | Timing jitter, channel skew | Đo thời gian acquisition, kiểm tra nguồn tín hiệu và cấu hình ADC |
| UART bão hòa | TX queue đầy, sampling miss | Tính bandwidth, đo nominal/stress, bounded TX |
| CRC/packing quá chậm | Deadline miss firmware | Profile, golden frame, tối ưu sau đo |
| Serial host đọc chậm | OS backlog, frame age tăng | Đọc chunk, parser riêng, timeout hữu hạn |
| Python GIL / CPU threads | Queue age, deadline miss | NumPy vectorization, giới hạn BLAS/runtime threads; chỉ tách process khi cần |
| Filter/feature quá nặng | Compute p95 vượt hop | Shared code, causal filter, profile |
| GUI repaint | Acquisition jitter / dropped UI frames | Latest snapshot, FPS giới hạn, plot downsample |
| Disk I/O | Logger queue đầy | Batch writes, writer riêng, free-space check |
| Memory growth | RSS tăng liên tục | Fixed buffers, bounded queues, không lưu history vô hạn |
| Thermal / undervoltage | Latency tăng, clock giảm | Theo dõi nguồn, nhiệt độ, throttling |

### 1.4. Hai operating profiles

- **Research mode:** không được bỏ mẫu hoặc cửa sổ âm thầm. Bất kỳ discontinuity, queue overflow, invalid input hoặc deadline violation đều được log; áp dụng criteria đã duyệt để đánh dấu window/run invalid hoặc dừng recording. Không tự gộp trial bị ngắt.
- **Demo mode:** ưu tiên kết quả mới nhất, có thể bỏ window đã lỗi thời để không tăng backlog; đếm skipped windows, không gọi chúng là dropped samples. Nếu mất tín hiệu hoặc dự đoán quá cũ, hiển thị Unknown/Invalid/Disconnected thay vì giữ nhãn như đang hợp lệ.

## 2. Communication protocol

### 2.1. Initial candidate configuration

| Parameter | Candidate | Điều kiện |
|---|---:|---|
| Channels | 3 | Channel mapping đã xác minh |
| Signal mode | ENV | Chỉ là ứng viên MVP, chờ D02 |
| Nominal Fs/channel | 500 Hz | Đo Fs, jitter, skew và tương thích model |
| ADC conversions | 1.500/s | Ba conversions mỗi frame |
| Baud / framing | 250.000, 8N1 | Kiểm tra UNO, bridge, driver, pySerial |
| Packet format | binary v1 | CSV debug riêng |
| Sequence | uint32 | Một ID mỗi sampling slot dự kiến |
| Device timestamp | uint32 microseconds | Capture-time semantics phải cố định |
| Byte order | Little-endian | Không serialize C struct trực tiếp |
| Analysis window / hop | 200 / 50 ms | 100 / 25 samples ở 500 Hz |
| Signal history / GUI | 10 s / 15–20 FPS | Độc lập sampling |

RAW/RECT/ENV không tương đương. 500 Hz không mặc nhiên đủ cho phổ RAW; cần anti-aliasing, bandwidth và ADC validation. Nếu Giai đoạn 03–05 đã khóa một cấu hình khác, phải ưu tiên contract đã duyệt thay vì ép defaults này.

### 2.2. CSV text streaming

CSV dùng debug và prototype, dễ kiểm tra bằng mắt, nhưng frame length biến đổi, tốn conversion overhead, thiếu integrity nếu không bổ sung checksum. Ví dụ wire stream, không phải dữ liệu đo:

```csv
1000,2000000,512,421,610
1001,2002000,515,425,613
1002,2004000,518,429,617
```

Wire fields: `sample_seq,t_device_us,ch1_adc,ch2_adc,ch3_adc`. ASCII decimal, dấu phẩy, LF terminator, không header lặp lại; giới hạn tối đa 37 bytes với hai uint32 (10 digits mỗi trường), ba ADC 10-bit (4 digits mỗi trường), 4 commas, LF. Thêm `,` và bốn ký tự CRC hex → 42 bytes nếu thiết kế CRC CSV. Không tự chuyển sang CRLF (tăng 1 byte), space hoặc float mà không version protocol. Schema lưu CSV trên Pi khác wire schema vì có `t_host_ns`.

### 2.3. Binary v1 data frame (23 bytes)

```text
| A5 5A | VER | TYPE | LEN | SEQ | T_US | CH1 | CH2 | CH3 | FLAGS | CRC16 |
|  2 B  | 1 B | 1 B  | 1 B | 4 B | 4 B  | 2 B | 2 B | 2 B |  2 B  |  2 B  |
```

| Offset | Field | Type | Bytes | Validation |
|---:|---|---|---:|---|
| 0 | Sync | raw bytes | 2 | A5 5A |
| 2 | Version | u8 | 1 | 1 |
| 3 | Type | u8 | 1 | DATA = 0x10 (đề xuất) |
| 4 | Payload length | u8 | 1 | 16 với DATA |
| 5 | Sample sequence | u32 | 4 | Theo modulo 2^32, theo epoch |
| 9 | Device time | u32 | 4 | µs, capture reference |
| 13 | CH1 | u16 | 2 | 0–1023 nếu ADC 10-bit |
| 15 | CH2 | u16 | 2 | 0–1023 |
| 17 | CH3 | u16 | 2 | 0–1023 |
| 19 | Status flags | u16 | 2 | Bitmask versioned |
| 21 | CRC | u16 | 2 | CRC của bytes offsets 2..20 |

CRC-16/CCITT-FALSE (CRC-16/IBM-3740): poly 0x1021, init 0xFFFF, refin=false, refout=false, xorout=0x0000. Check ASCII `123456789` → `0x29B1`. CRC value ghi little-endian trên wire. CRC không chứng minh mọi lỗi đều phát hiện được, không phải authentication. Dùng serialization byte-by-byte hoặc Python `struct` format `<IIHHHH` cho payload; không dựa vào compiler padding.

Flags đề xuất, cần M00 review:

| Bit | Mask | Meaning |
|---:|---|---|
| 0 | 0x0001 | ADC rail/clipping nghi ngờ CH1 |
| 1 | 0x0002 | ADC rail/clipping nghi ngờ CH2 |
| 2 | 0x0004 | ADC rail/clipping nghi ngờ CH3 |
| 3 | 0x0008 | Firmware TX overflow đã xảy ra kể từ DATA trước |
| 4 | 0x0010 | Sampling overrun đã xảy ra kể từ DATA trước |
| 5–15 | reserved | Gửi 0, không diễn giải là lỗi sinh học |

Rail hit chỉ là indicator, không khẳng định amplifier saturation hay detached electrode. Cumulative firmware counters là nguồn đối chiếu các event; status flags không thay thế counters.

### 2.4. Throughput budget

8N1 yêu cầu 10 bit/byte trên UART. `required_bps = fs_frames_per_s × bytes_per_frame × 10`; `utilization = required_bps / baud`. USB bus có overhead riêng; đây chỉ là lower-level UART budget, không phải throughput đo thực tế.

| Fs/channel | Binary 23B | CSV 37B worst-case | CSV 42B có CRC | Baud ứng viên |
|---:|---:|---:|---:|---:|
| 200 | 46.000 | 74.000 | 84.000 | 115.200 hoặc 250.000 |
| 500 | 115.000 | 185.000 | 210.000 | 250.000 (binary) |
| 1.000 | 230.000 | 370.000 | 420.000 | 500.000 (binary) |

Ở 500 Hz / 250k, binary dùng 46% UART, CSV 37B dùng 74%, CSV 42B dùng 84%. 500 Hz binary / 115.200 dùng ~99,8%, không có headroom hợp lý. Ngưỡng utilization ≤70% là mục tiêu thiết kế đề xuất, không phải chuẩn bắt buộc. Loại cấu hình vượt bandwidth; benchmark cấu hình còn lại. Trường hợp 1 kHz/ch chưa xác minh ADC/firmware đủ sức; không tự tăng Fs chỉ vì UART đủ.

### 2.5. Sequence, timestamp, stream epoch

- Sequence tăng theo **sampling slot** danh định kể cả slot bị bỏ hoặc TX không enqueue; nếu scheduler bỏ qua nhiều slot, tăng tương ứng và cập nhật counter. Không increment chỉ khi frame gửi thành công, vì sẽ che giấu mất mẫu.
- `t_device_us`: thời điểm bắt đầu đọc ADC của frame (đề xuất); ghi semantics, skew từng kênh và độ phân giải thực. Không timestamp lúc gửi frame thay cho lúc lấy mẫu.
- `t_host_ns`: host monotonic timestamp khi frame đã nhận đủ bytes/được decode, định nghĩa nhất quán; nếu một chunk có nhiều frame thì có thể cùng receive timestamp. Không dùng làm clock lấy mẫu thật.
- `epoch_id`: host tạo mỗi handshake/start/reset/reconnect. Sequence và timestamp không nối qua epoch. Cần lưu mapping row range → epoch trong events/manifest để replay tái lập.
- uint32 `micros()` wrap khoảng 71,58 phút, sequence ở 500 Hz wrap khoảng 99,42 ngày. Unwrap theo modulo, chỉ trong epoch có tính liên tục được xác minh.
- Với delta sequence `d = (new-old) mod 2^32`: d=0 duplicate; d=1 contiguous; 1<d<2^31 candidate gap d−1; delta lớn hoặc timestamp bất hợp lý → out-of-order/reset suspect. Không tự nhận mọi delta modulo là gap hợp lệ; xác minh bằng handshake/status và giới hạn plausibility. Khi không thể phân biệt reset với wrap thì đóng epoch, tạo discontinuity.
- Mẫu CRC lỗi, ADC invalid và gap log riêng; tránh đếm trùng cùng slot. Đối chiếu STATUS/STOP counters để phát hiện mất ở đầu/cuối.

### 2.6. Parser state machine

```mermaid
flowchart TD
    A[Read chunk with finite timeout] --> B[Append to bounded decoder buffer]
    B --> C{Sync found?}
    C -->|No| D[Discard garbage; keep possible sync prefix]
    C -->|Yes| E{Header valid and complete?}
    E -->|Need more| F[Return to reader]
    E -->|Invalid| G[Count error; advance one byte]
    E -->|Valid| H{Complete payload + CRC?}
    H -->|No| F
    H -->|Yes| I{CRC valid?}
    I -->|No| G
    I -->|Yes| J[Dispatch message type]
    J --> K[Validate DATA values and continuity]
    K --> L[Publish frame or quality event]
    G --> C
    D --> F
```

Bound decoder buffer, payload length và parser work per iteration; giữ một byte A5 cuối chunk nếu sync chưa đủ. CRC sai thì tìm lại từ byte sau candidate start, không bỏ tùy ý cả vùng bytes. Unknown version/type không được xử lý như DATA. Header valid nhưng incomplete phải có timeout/length cap để chống chờ vô hạn. ACK/STATUS và DATA có cùng frame envelope, payload khác nhau.

### 2.7. Control messages — proposed contract for M00

Bảng dưới chi tiết hóa phần control message từ phân tích ban đầu, chưa phải firmware được nghiệm thu. M00 phải khóa mã, layout, state transition, timeout, golden vectors và compatibility trước khi M01/M02 triển khai.

| Type | Name | Direction | Payload ứng viên (LE) |
|---:|---|---|---|
| 0x01 | HELLO | UNO → Pi | firmware_major:u8, minor:u8, patch:u8, capabilities:u16 |
| 0x02 | GET_CONFIG | Pi → UNO | request_id:u16 |
| 0x03 | CONFIG | Pi → UNO | request_id:u16, fs_hz:u16, channels:u8, mode:u8, mapping_id:u16 |
| 0x04 | START | Pi → UNO | request_id:u16 |
| 0x05 | STOP | Pi → UNO | request_id:u16 |
| 0x06 | ACK | UNO → Pi | request_id:u16, acknowledged_type:u8 |
| 0x07 | NACK | UNO → Pi | request_id:u16, rejected_type:u8, error_code:u8 |
| 0x08 | STATUS | UNO → Pi | request_id:u16, state:u8, fs_hz:u16, channels:u8, mode:u8, mapping_id:u16, scheduled:u32, acquired:u32, tx_enqueued:u32, tx_sent:u32, tx_dropped:u32, overrun:u32 |
| 0x10 | DATA | UNO → Pi | 16-byte payload đã mô tả |

`mode` là metadata do cấu hình/kiểm tra phần cứng xác định, không phải lệnh chuyển mode sensor vật lý. CONFIG không thay đổi phần cứng tùy ý. Max payload ứng viên 64 bytes, types chưa biết reject. `request_id=0` dành cho unsolicited STATUS. Status counters theo stream, reset lúc START; M00 định nghĩa chính xác scheduled/acquired/enqueued/sent/overrun và việc sample missed không tăng acquired. STOP ACK chỉ xác nhận command; STATUS cuối xác nhận counters và end-of-stream, có ordering rõ (final DATA trước final STATUS). Không claim `complete` nếu thiếu end marker. START/STOP retry phải idempotent theo request ID hoặc query state; không reset stream âm thầm khi ACK mất. Không tự động thay baud giữa stream.

Handshake: mở port → chờ boot/HELLO với timeout (UNO có thể reset do DTR) → GET_CONFIG/STATUS → xác minh identity, capabilities, signal configuration → CONFIG nếu được phép → START → ACK → nhận DATA. Khi reset/reconnect, clear parser, buffer, filters, smoother, pending windows; tạo epoch mới; warm-up. Device identity dựa trên USB metadata/by-id và handshake; nếu có nhiều thiết bị giống nhau, yêu cầu operator chọn config/port, không auto chọn ngẫu nhiên.

### 2.8. Firmware scheduling và overflow prevention

Ưu tiên fixed periodic schedule (timer hoặc nonblocking scheduler đã đo), không dùng `delay()` để lấy mẫu. Nếu dùng ISR, ISR tối giản, không serial printing hay blocking I/O. Dùng ring/TX buffer có capacity được tính theo SRAM, không dynamic allocation trong hot path. Kiểm tra khả năng enqueue đủ frame trước khi write, theo dõi TX overflow và missed slots, không busy-wait làm trễ sampling. Dùng atomic snapshot cho counters multi-byte trên MCU 8-bit. Ghi memory map, firmware compile report, scheduler timing. M01 lựa chọn kỹ thuật cụ thể theo hardware evidence; đây không phải chỉ dẫn wiring.

---
## 3. Raspberry Pi software architecture

### 3.1. Worker architecture

```mermaid
flowchart LR
    SRC[Serial / replay worker] --> AQ[Bounded acquisition queue]
    AQ --> PP[Processing worker]
    PP --> WQ[Bounded window queue]
    WQ --> INF[Inference worker + smoother]
    INF --> LATEST[Latest state snapshot]
    LATEST --> GUI[Qt main thread / CLI]
    PP --> PLOT[Latest plot snapshot]
    PLOT --> GUI
    SRC --> LQ[Bounded recorder queue]
    INF --> LQ
    MET[Monitoring worker] --> LQ
    LQ --> WR[Disk writer]
    SUP[Supervisor] -. lifecycle and health .-> SRC
    SUP -. lifecycle and health .-> PP
    SUP -. lifecycle and health .-> INF
    SUP -. lifecycle and health .-> WR
```

| Worker | Input / Output | Scheduling / constraint |
|---|---|---|
| Serial reader | Byte chunks → validated sample batches | Finite read timeout, no blocking on ML/GUI/disk |
| Processing | Samples → filtered ring + windows | Process in timestamp order, causal state retained |
| Inference | Immutable window → raw/stable predictions | Batch size 1, no stale output, one ordered stream |
| GUI | Latest plot + prediction snapshots | Main Qt thread, ~15–20 FPS |
| Writer | Raw, events, predictions, metrics → files | Batch writes, explicit flush policy |
| Monitor | Process/system counters → telemetry | ~1 Hz, no expensive polling hot path |
| Supervisor | Commands and worker events | Lifecycle, fatal error, session integrity, shutdown |

MVP có thể gộp processing và inference nếu profiling cho thấy đủ headroom. Threading ưu tiên trước multiprocessing; giới hạn số thread của BLAS/ONNX/PyTorch để tránh oversubscription. Đo trước khi tối ưu. Qt widgets chỉ được cập nhật ở GUI main thread.

### 3.2. Backpressure và queue policy

| Queue | Initial capacity | Full policy | Metric |
|---|---|---|---|
| Acquisition | 2 s tương đương 1.000 frames | Không block reader vô hạn; báo overflow, mark gap; nghiên cứu dừng/invalid run | sample overflow count + high watermark |
| Inference | 2 windows | Demo discard oldest, research flag missed window / fail theo protocol | skipped windows, queue wait |
| GUI snapshot | 1 latest | Replace previous | UI refresh misses |
| Recorder | 5 s raw data, giới hạn cả events/bytes | Không silent drop; báo lỗi và dừng recording, mark incomplete | writer backlog, recording failure |
| Metrics | Bounded, capacity khóa ở M00 | Có thể drop telemetry không thiết yếu với counter; integrity events không bỏ âm thầm | telemetry drop |

Capacity của queue batch phải định nghĩa theo sample count/bytes, không chỉ số object vì kích thước batch thay đổi. Control/error event path riêng hoặc priority để Stop/Error không bị chặn bởi data queue. Buffer overwrite bình thường do ring capacity không đồng nghĩa mất mẫu nếu chúng đã được ghi/consume. Phân biệt scheduled acquisition misses, transport loss, host processing overflow, skipped windows, dropped UI frames và lost log records.

### 3.3. Repository layout

```text
sEMG-Hand-Gesture-Recognition/
├── firmware/arduino_uno/
│   ├── acquisition.ino
│   ├── sampler.cpp
│   ├── sampler.h
│   ├── protocol.cpp
│   └── protocol.h
├── configs/
│   ├── base.yaml
│   ├── env.yaml
│   ├── raw.yaml
│   └── benchmark.yaml
├── src/
│   ├── acquisition/
│   │   ├── base_source.py
│   │   ├── serial_source.py
│   │   ├── replay_source.py
│   │   ├── protocol.py
│   │   └── validator.py
│   ├── processing/
│   │   ├── circular_buffer.py
│   │   ├── filters.py
│   │   ├── windowing.py
│   │   ├── features.py
│   │   └── quality.py
│   ├── inference/
│   │   ├── base_engine.py
│   │   ├── sklearn_engine.py
│   │   ├── onnx_engine.py
│   │   ├── smoother.py
│   │   └── pipeline.py
│   ├── recording/
│   │   ├── recorder.py
│   │   └── session_manifest.py
│   ├── monitoring/
│   │   ├── latency.py
│   │   ├── system_metrics.py
│   │   └── health_monitor.py
│   ├── gui/
│   │   ├── main_window.py
│   │   ├── signal_plot.py
│   │   └── status_panel.py
│   ├── core/
│   │   ├── config.py
│   │   ├── contracts.py
│   │   ├── state_machine.py
│   │   └── supervisor.py
│   └── main.py
├── models/                    # trusted model bundles; not necessarily in Git
├── data/                      # protected recordings; ignore in Git
├── benchmarks/
├── tests/{unit,integration,replay,hardware}/
├── scripts/
├── docs/
├── logs/
├── runs/
├── pyproject.toml
├── requirements-pi.lock
├── AGENTS.md
├── README.md
└── .gitignore
```

Không tạo lại modules đã tồn tại từ PROMPT 03–05. M00 phải kiểm tra repo, chọn cấu trúc tương thích. `.gitignore` loại recordings cá nhân, credentials, `.venv`, caches, generated logs và model artifacts không được phép chia sẻ. Golden fixtures phải không chứa dữ liệu nhận diện hoặc có quyền lưu/chia sẻ rõ ràng.

### 3.4. Interface và data contracts

| Interface | Input | Output / invariants |
|---|---|---|
| `SampleSource` | Resolved config, stop token | Ordered `SampleBatch` và source events; start/stop/close có timeout |
| `PacketDecoder` | Byte chunks | Frame hoặc error event; bounded state |
| `SampleValidator` | Frame + epoch state | Validity, sequence gap, unwrapped timestamp |
| `Preprocessor` | Samples/epoch, config | Processed samples, filter state, warm-up mask |
| `CircularBuffer` | Ordered samples | Immutable window snapshot, chronological order |
| `WindowManager` | Contiguous processed sample index | Window ID, sample range, ready time, valid mask |
| `FeatureExtractor` | Window + schema | Fixed-order vector / tensor; no fit |
| `InferenceEngine` | Valid model input | Raw label, scores nếu hỗ trợ, model ID, timings |
| `PredictionSmoother` | Ordered raw predictions | Stable label / Unknown; reset at discontinuity |
| `QualityMonitor` | Samples, metadata, flags | Valid/Suspect/Invalid + reason codes |
| `Recorder` | Typed events/samples | Persisted files + session integrity state |
| `Supervisor` | Worker events / commands | Lifecycle state, recording state, shutdown |

Contract fields đề xuất:

- `SampleBatch`: `epoch_id`, `seq` array, `device_us` array (raw + unwrapped khi cần), `host_ns`, `adc` shape `(n,3)` uint16, flags, validity mask, source kind.
- `Window`: `window_id`, `epoch_id`, `seq_start`, `seq_end`, `device_start_us`, `device_end_us`, `ready_ns`, `data` shape `(N,3)` float32 hoặc dtype theo model, quality flags, config ID.
- `Prediction`: `window_id`, `epoch_id`, `model_id`, raw label, stable label, optional scores, score type, quality state, reason, stage timings, valid/freshness flag. Không reuse output từ epoch cũ.
- `Event`: `event_id`, `host_ns`, `epoch_id`, severity, code, details, affected sample range; log UTC riêng cho truy vết.

Arrays được chuyển ownership hoặc copied trước khi publish; producer không mutate snapshot đang được consumer dùng. Định nghĩa dtypes, units, clock domain, nullability và reset semantics trong `docs/data_contract.md`.

## 4. Circular buffer

### 4.1. Capacity và layout

Ở Fs=500 Hz, history 10 s: capacity `ceil(fs × duration)=5000 frames`. NumPy arrays preallocated: raw ADC `(5000,3)` uint16 ~30 KB; processed `(5000,3)` float32 ~60 KB; timestamps, seq, masks riêng. Metadata cũng nhỏ so với RAM 8GB, nhưng không dùng Python object cho từng sample nếu chưa cần. Buffer capacity ít nhất bằng window size + processing slack đã đo; history GUI không thay đổi segmentation.

| Variable | Meaning |
|---|---|
| `write_index` | Slot ghi tiếp theo, modulo capacity |
| `size` | Số mẫu hiện có, tối đa capacity |
| `total_written` | Monotonic counter trong epoch hoặc segment |
| `last_seq` | Sequence cuối cùng |
| `epoch_id` | Stream reset boundary |
| `segment_id` | Contiguous segment giữa gaps |
| `next_window_end` | Sample index cuối cửa sổ kế tiếp |

### 4.2. Algorithm / pseudocode (specification, chưa chạy)

```text
on_batch(batch):
  verify epoch and order
  split batch at discontinuities
  for each contiguous segment:
    if new epoch or gap:
      reset causal state, ring and window alignment
      reset smoother; invalidate latest prediction
    process new samples causally in order
    append bounded chunks to ring
    as each scheduled window end is reached:
      if full contiguous window and warm-up valid:
        copy last N rows in chronological order
        publish immutable window using queue policy
      else:
        record rejected window and reason if window was scheduled
      next_window_end += H
```

Không append batch rất lớn rồi mới cố lấy mọi window đã bị overwrite. Hoặc chia batch ở boundary window, hoặc tạo snapshot các window trước khi overwrite. `append_batch` khi n≥capacity phải có documented behavior; trong pipeline live/research không bỏ các window chưa xử lý mà không có counter. Đọc ring qua hai slices khi wrap, concatenate/copy có giới hạn; dùng lock ngắn hoặc single-owner worker. Không giữ lock khi inference, GUI rendering hoặc disk I/O.

### 4.3. Acceptance criteria

- Với capacity nhỏ, ghi nhiều vòng và đọc lại đúng thứ tự, timestamps và channel mapping.
- Buffer không trả window trước khi đủ N mẫu; N/H phải là số nguyên dương, H≤N trừ thiết kế đặc biệt được duyệt.
- Epoch hoặc discontinuity reset ring/filter/smoother; không window bắc cầu qua missing sample, trial boundary hoặc reset.
- Test batch arbitrary sizes, wrap-around, duplicate/gap, concurrent reader snapshots và overwrite.
- Memory bounded; snapshot độc lập không bị mutate; kiểm tra bằng stress test.

## 5. Real-time signal processing

### 5.1. Processing order

1. Acquire samples (live/replay).
2. Decode, validate, timestamp và detect missing sequence.
3. Preserve raw ADC before preprocessing.
4. Apply causal preprocessing theo mode; maintain filter state per channel.
5. Append raw/processed samples vào circular buffer, generate windows theo sample index.
6. Reject invalid windows, compute features hoặc tensor.
7. Transform bằng frozen scaler/selector, inference batch size 1.
8. Quality gate, score threshold (nếu được duyệt), smoothing, freshness check.
9. Publish latest prediction, GUI/CLI cập nhật độc lập.
10. Log performance timestamps, counters, prediction state và run metadata.

Không dùng GUI clock hoặc `sleep(hop)` làm nguồn quyết định window boundaries; sample index và model contract là căn cứ. Nếu pipeline offline quy định per-window filtering thay vì continuous filtering, online phải triển khai đúng contract đã xác minh hoặc retrain và review thay đổi. Không filter từng chunk độc lập nếu offline continuous.

### 5.2. Windowing design

`N = round(Fs × window_ms / 1000)`, `H = round(Fs × hop_ms / 1000)`. M00 định nghĩa rounding rule nhất quán hoặc dùng N,H nguyên là nguồn chuẩn; báo cáo actual duration và nominal span. 500 Hz, 200 ms, 50 ms → N=100, H=25, overlap=75%, 20 predictions/s danh định, first-to-last sample span 198 ms. First complete window đòi đủ 100 mẫu; warm-up filter có thể kéo dài hơn. Overlapping windows không phải độc lập thống kê.

```text
sample index: 0........................99........................199
W0:           [-------------------------]
W1:                 [-------------------------]   (start 25)
W2:                       [-------------------------] (start 50)
W3:                             [-------------------------] (start 75)
```

Grid ứng viên ở giai đoạn 05 có thể gồm 100/150/200/250/300/400 ms và hop 25/50/100 ms; tune trên validation nhóm, không tune trên test. Giai đoạn 06 chỉ dùng kết quả đã khóa hoặc benchmark ứng viên có protocol rõ ràng.

### 5.3. Preprocessing theo mode

| Mode | Có thể dùng | Không mặc định |
|---|---|---|
| ENV | QC, ADC scaling đã calibration, mean/amplitude, optional causal smoothing | Band-pass RAW 20–450 Hz, phổ RAW |
| RECT | Kiểm tra DC, amplitude, causal filtering phù hợp | Xem tương đương RAW hoặc ENV |
| RAW | Causal DC removal, band-pass, notch nếu có evidence, anti-aliasing | 500 Hz đủ bandwidth, zero-phase online |

Dùng `scipy.signal.sosfilt` với state `zi` nếu chọn causal IIR [R06]. Filter coefficients, initialization, dtype, reset, warm-up, sample rate và thứ tự kênh phải được serialize/version. Offline `filtfilt`/`sosfiltfilt` có thể dùng tương lai; không đổi sang causal ở Pi mà không kiểm tra training–serving parity. Nếu warm-up chưa đủ hoặc gap xảy ra, reject window và log lý do; không zero-pad để che dữ liệu mất.

### 5.4. Feature extraction và normalization

| Feature | ENV | RAW | Ghi chú |
|---|---|---|---|
| Mean / MAV | Ưu tiên ứng viên | MAV hữu ích, mean phụ thuộc DC | Mean ≠ MAV với signed RAW |
| RMS | Có | Có | Cùng units, scaling |
| Variance / SD | Có thể | Có | Freeze ddof |
| Waveform Length | Có thể | Có | Định nghĩa sum absolute differences |
| Zero Crossing | Không ưu tiên | Có thể | Threshold và DC removal |
| Slope Sign Changes | Cần validation | Có thể | Threshold thống nhất |
| Median/Mean Frequency | Không diễn giải là phổ RAW | Có thể | Fs, FFT/PSD/window đã xác minh |

Dùng chính shared feature code từ training, không copy công thức thành phiên bản khác. Nếu có CNN, tensor adapter phải kiểm tra layout `(batch,channels,time)` hoặc layout model yêu cầu, dtype và normalization. Scaler/selector/classifier fit trong training folds; online chỉ `transform`/`predict`. Calibration cho subject mới phải là protocol riêng được duyệt; không dùng test labels để calibration. Xử lý NaN/Inf bằng reject hoặc quy tắc đã huấn luyện, không tự impute.

### 5.5. Prediction smoothing và quality gate

| Method | Priority | Trade-off |
|---|---|---|
| No smoothing | P0 reference | Phản ứng nhanh, nhãn có thể dao động |
| Majority vote k=3 | P0 candidate | Thêm delay khi chuyển nhãn |
| Majority vote k=5 | P1 compare | Ổn định hơn có thể chậm hơn |
| Probability moving average / EMA | P1 nếu score hợp lệ | Calibration / tau phải khóa |
| Hysteresis / FSM / HMM | P2 | Tăng complexity, cần validation |

Majority vote đề xuất: chỉ sử dụng k prediction **hợp lệ liên tiếp** trong cùng epoch/segment. Nếu chưa đủ k hoặc tie/không có strict majority, output Unknown. Nếu invalid window, gap, skip window hoặc prediction quá cũ, reset history hoặc xử lý theo quy tắc đã khóa; mặc định reset để tránh kéo dài nhãn lỗi. Với k=3 và hop 50 ms, khi raw predictions chuyển hẳn sang nhãn mới, vote thường thêm 1 hop (~50 ms); không đảm bảo nếu model dao động. k=5 thường cần thêm 2 hop trong điều kiện lý tưởng. Đây là phân tích thuật toán, không phải latency đo.

Ví dụ giả định:

```text
Raw:       Rest Rest Fist Rest Fist Fist Fist Open Fist Open Open Open
Vote 3:    ?    ?    Rest Rest Fist Fist Fist Fist Fist Open Open Open
```

`REST` là gesture class sinh học, không đồng nghĩa Unknown/Invalid/Disconnected. Output states:

| State | Condition | GUI / logs |
|---|---|---|
| Gesture | Valid input, compatible model, fresh prediction, decision accepted | Label + optional score |
| Unknown | Warm-up, no majority, threshold rejection | Unknown + reason |
| Invalid signal | QC fails, discontinuity, clipping suspicion theo rules | Invalid, không hiển thị gesture như hiện tại |
| No data / Disconnected | Timeout hoặc mất source | Clear prediction, disable unsafe actions |
| Stale | Latest age vượt limit | Stale / Unknown, log deadline |

SVM decision score không phải xác suất. RF probabilities có thể chưa calibrated. Không tự đặt threshold 80/90%; chọn trên validation hoặc bỏ confidence. Quality heuristic không đủ để chẩn đoán sensor detached; xem §10.

---

## 6. Model deployment

### 6.1. Framework comparison

| Criterion | scikit-learn | ONNX Runtime | LiteRT/TFLite | PyTorch |
|---|---|---|---|---|
| Installation | Tương đối đơn giản nếu wheels hỗ trợ | Trung bình, ARM64 + ops | Trung bình, ABI/operators | Trung bình–cao, package lớn có thể xảy ra |
| SVM / RF / LDA / LR | Native | Converter-dependent | Không ưu tiên | Không ưu tiên |
| MLP / CNN | MLP nhỏ native; không ưu tiên CNN | Có nếu convert | Có nếu model phù hợp | Native nếu train PyTorch |
| CPU / RAM / latency | TBD đo Pi | TBD đo Pi | TBD đo Pi | TBD đo Pi |
| Model size | TBD đo artifact | TBD | TBD | TBD |
| Portability | Phụ thuộc Python/dependency version | Tốt nếu op/runtime supported | Tốt nếu op/runtime supported | Phụ thuộc runtime/version |
| Reliability | Shared training Pipeline, deserialize trust | Conversion/parity risk | Quantization/operator risk | Version/device/thread risk |
| Priority | P0 | P1 | P2 | P2 |

Không có framework nào được tuyên bố nhanh hơn khi chưa đo trên cùng model, input, phần cứng và conditions. Tách model comparison và runtime comparison.

### 6.2. Baseline scikit-learn (P0)

Ưu tiên deploy SVM, RF, LDA, LR hoặc model đã chọn từ PROMPT 05. Đóng gói `Pipeline` gồm scaler, selector nếu có và classifier; preprocessing upstream shared module phải versioned. `joblib`/pickle có thể thực thi mã khi deserialize, chỉ load artifact do nhóm tạo/kiểm soát và kiểm tra provenance/checksum; checksum không thay thế chữ ký/trust. Giữ tương thích phiên bản scikit-learn/NumPy/SciPy [R07]. Không train model trên Pi trong hot path. Preload model và warm-up trước Running.

### 6.3. ONNX Runtime (P1)

Export bằng converter phù hợp (ví dụ skl2onnx cho estimator được hỗ trợ), freeze opset, input names/shape/dtype, label order, output semantics. Validate golden vectors trên training machine và Pi, kiểm tra unsupported operators, runtime wheel ARM64, configure CPUExecutionProvider và intra/inter-op threads. Nếu output map/probabilities khác dạng, adapter phải ánh xạ class order chính xác. Báo numerical tolerance và label disagreement. Giữ native baseline khi ONNX không đáp ứng parity hoặc không cải thiện trade-off.

### 6.4. LiteRT/TFLite và PyTorch (P2)

Chỉ triển khai nếu neural model đã được lựa chọn vì lý do khoa học. LiteRT: verify Linux ARM64/Python ABI, operator support, interpreter package; FP32 baseline trước, INT8 representative data lấy từ train (không test), so sánh F1 và resource. PyTorch: `model.eval()`, `torch.inference_mode()`, CPU device, thread count, trusted weights và versions. Không cài toàn bộ framework không dùng trên Pi. Không mặc định quantization cải thiện latency hoặc accuracy.

### 6.5. Decision criteria

1. Backend must pass model integrity, compatibility and golden parity tests.
2. Benchmark cold start, warm steady-state, full pipeline headless/GUI/recording.
3. Compare accuracy/Macro-F1 and label agreement on locked held-out recordings.
4. Compare p95/p99, deadline misses, CPU/RSS, model/runtime size, install success and recovery.
5. Select on validation and engineering constraints đã duyệt; test cuối giữ độc lập. Báo Pareto trade-off, không chỉ winner. Nếu native đã đáp ứng mục tiêu và conversion không có lợi ích rõ, giữ native.

## 7. Model artifact contract

```text
models/model_v001/
├── model.joblib           # optional model.onnx / model.tflite / trusted weights
├── metadata.yaml
├── feature_schema.json
├── class_mapping.json
├── preprocessing.yaml
├── requirements.lock
├── validation_metrics.json
├── golden_inputs.npz
├── golden_outputs.npz
└── SHA256SUMS
```

| Required metadata | Purpose |
|---|---|
| model_id/type/backend/version | Identity and compatibility |
| signal_mode, fs_hz, fs_tolerance | Prevent invalid input |
| channel_order / placement_id | Avoid permutation mismatch |
| adc_units/reference/calibration | Match training units |
| N/H samples, alignment | Exact segmentation |
| feature names/order/dtype/shape | Input contract |
| filter coefficients/state/warm-up | Reproducibility |
| scaler and selector provenance | No refit |
| class mapping, score semantics, threshold | Output contract |
| dataset hash, split_id, training commit | Research traceability |
| software versions, artifact hashes | Reproducibility and integrity |
| golden inputs/outputs and tolerances | Parity regression |

Golden data phải được phép lưu/chia sẻ; fixture tổng hợp dùng test được đánh dấu rõ. Không dùng golden inputs thay thế held-out evaluation. On startup: parse schema safely, validate required fields, verify trusted source and hashes, verify model/config shape/mode/Fs/channel order, load backend, run golden smoke test, prewarm, mark Ready. Nếu fail: disable inference, report exact mismatch, chỉ acquisition-only khi operator chọn rõ ràng. Không auto-correct class mapping, resample, reorder kênh hoặc normalize nếu không có approved contract.

---
## 8. Latency và performance metrics

### 8.1. Clock domains và measurement points

| Timestamp | Clock / units | Event |
|---|---|---|
| `t_device_us` | UNO, µs | Start ADC acquisition của frame |
| `t_host_ns` | Pi monotonic, ns | Complete frame received/decoded theo contract |
| `t_preprocess_start_ns`, `t_preprocess_end_ns` | Pi monotonic | Causal processing batch |
| `t_window_ready_ns` | Pi monotonic | Immutable window sẵn sàng để enqueue |
| `t_worker_start_ns` | Pi monotonic | Worker nhận window |
| `t_feature_start_ns`, `t_feature_end_ns` | Pi monotonic | Feature / tensor conversion |
| `t_inference_start_ns`, `t_inference_end_ns` | Pi monotonic | Model call |
| `t_prediction_ns` | Pi monotonic | Publish raw/stable decision |
| `t_display_ns` | Pi monotonic | Software UI update theo semantics đã định |
| `session_start_utc` | Wall clock UTC | Run provenance |
| `t_onset_ref` | External reference / validated mapped clock | Gesture onset, nếu đo được |

Pi dùng `time.perf_counter_ns()` nhất quán trong cùng host. Không trừ trực tiếp clock UNO với clock Pi. Muốn đo one-way transport latency cần clock synchronization có uncertainty hoặc reference đo độc lập; nếu chưa có, báo inter-arrival, queue wait, RTT và clock mapping ước lượng đúng tên. RTT/2 không phải one-way latency đã xác minh. USB batching làm nhiều sample nhận cùng host timestamp.

### 8.2. Latency decomposition

```mermaid
flowchart LR
    A[Gesture onset / reference] --> B[Relevant signal acquisition and window alignment]
    B --> C[Last ADC sample]
    C --> D[Transport / host receive]
    D --> E[Causal processing and window ready]
    E --> F[Queue wait]
    F --> G[Features + model]
    G --> H[Raw prediction]
    H --> I[Smoothing / accepted decision]
    I --> J[Software GUI update]
    J --> K[Physical display if measured]
```

- Nominal acquisition window duration = N/Fs; first-to-last span = (N−1)/Fs. Với 100 mẫu ở 500 Hz: 200 ms và 198 ms. Startup còn có filter warm-up.
- `L_queue = (t_worker_start_ns - t_window_ready_ns)/1e6` ms.
- `L_feature = (t_feature_end_ns - t_feature_start_ns)/1e6` ms.
- `L_model = (t_inference_end_ns - t_inference_start_ns)/1e6` ms.
- `L_ready_to_raw = (t_raw_prediction_ns - t_window_ready_ns)/1e6` ms. Phải ghi raw prediction time riêng với smoothed decision time.
- `L_display = (t_display_ns - t_stable_prediction_ns)/1e6` ms nếu GUI thực sự hiển thị prediction đó; skipped UI updates được đếm riêng.
- `L_gesture = t_correct_stable_display - t_onset_ref` sau khi xác định clock domain và onset definition; nếu chỉ có software update thì báo software response latency.

Không cộng cứng window length vào tất cả gesture latencies; window overlap có thể chứa dữ liệu trước onset. Không cộng lại preprocessing nếu đã tính trong stage trước `window_ready`, cũng không cộng smoothing delay hai lần. Với continuous causal preprocessing, batch time thuộc acquisition-to-window-ready, không thuộc ready-to-prediction; nếu xử lý theo window, phải định nghĩa lại mốc rõ. Cue timestamp không phải biological onset; nếu chỉ đo từ cue, gọi cue-to-output latency và bao gồm reaction time. Software update khác photon xuất hiện trên màn hình.

Ví dụ budget minh họa (không phải số đo): queue 5 ms, snapshot 1 ms, preprocessing 3 ms, features 4 ms, inference 5 ms, decision 1 ms → tổng 19 ms nếu tất cả stage được tính đúng một lần; không bao gồm acquisition span, transport, extra hops của smoothing, physical display. Deadline 50 ms/hop danh định; khi average service time vượt hop, backlog sẽ tăng. p95/p99 và deadline misses quan trọng hơn mean đơn độc.

### 8.3. Sampling rate, jitter, loss và throughput

Trong một đoạn liên tục có N mẫu, device time đã unwrap:

```text
Fs_valid = (N - 1) × 10^6 / (t_last_us - t_first_us)
Fs_slot  = (seq_last_unwrapped - seq_first_unwrapped) × 10^6 / Δt_us
T_nominal_us = 10^6 / Fs_target
jitter_i = (t_i - t_(i-1)) - T_nominal_us  # only adjacent valid slots
```

Fs_slot ước lượng cadence kể cả gaps; Fs_valid đo mật độ mẫu hợp lệ trên khoảng thời gian đó, không phải baud throughput. Ghi sample duration, timestamp resolution, clock accuracy, gaps, p50/p95/p99 absolute jitter, min/max. Host valid throughput tính received frames/host elapsed time, không nhầm với acquisition frequency.

`drop_rate = missing_slots / expected_slots × 100%` với expected slots đối chiếu firmware counters trong epoch hoàn chỉnh. Khi chỉ có sequence gaps nội bộ, báo observed internal gap estimate, không suy diễn loss đầu/cuối. Tách scheduled slots không acquired, acquired không gửi, frames nhận CRC invalid, host queue drops, duplicate, invalid ADC và recorder loss; reconciliation không double count. Nếu thiếu counters final hoặc reset, ghi denominator incomplete/uncertain. Window skip rate = skipped scheduled windows / eligible scheduled windows; deadline miss denominator được định nghĩa riêng.

### 8.4. CPU, RAM, thermal và storage

Dùng psutil process CPU, RSS, peak/median/p95, system CPU và memory available ở interval 1 s. Process CPU có thể >100% khi dùng nhiều core; báo raw process percent và normalized percent = raw / số logical cores khả dụng (ghi cách chuẩn hóa). Nếu có subprocess, ghi sum CPU/RSS cùng caveat RSS có thể double-count shared pages. Ghi OS, Python, packages, runtime threads, governor, temperature, clock, throttling/undervoltage, cooling, nguồn, background load. Track memory trend, disk free space, file sizes, write failures. Không benchmark với `sudo` hoặc tuning nguồn/clock không được duyệt.

### 8.5. Proposed initial engineering targets

| Metric | Candidate acceptance target | Validation |
|---|---|---|
| Sampling rate | 500 Hz/channel | Device timing + counters |
| Relative Fs error | ≤1% | Nominal run |
| Absolute jitter p99 | ≤10% nominal period (200 µs nếu 500 Hz) | Adjacent slot timing |
| Nominal 30-min sample loss | 0 | Reconciled counters |
| Stress sample loss | ≤0,1% | Report all losses and invalid runs; not valid research data by default |
| Undetected corruption in defined test vectors | 0 | CRC/fault suite, không phải universal guarantee |
| Ready→raw p95 / p99 | ≤25 / ≤50 ms | Pi measurement |
| Model inference p95 | ≤10 ms | Steady-state batch=1 |
| Skipped windows nominal | 0 | Eligible windows reconciliation |
| GUI actual refresh | 15–20 FPS | Instrumented update count |
| Stable prediction→software UI p95 | ≤100 ms | Matched window/prediction ID |
| Gesture response p95 | ≤350 ms | Valid onset reference, report misses separately |
| Normalized application mean CPU | ≤50% | State conditions and normalization |
| Baseline application RSS | ≤500 MB | State peak/mean definition; use peak as strict candidate |
| Continuous operation | ≥2 h | Bench/replay, optional 8 h |
| Reconnect recovery | ≤10 s from device availability | To verified stream + valid fresh prediction |

Tất cả là mục tiêu đề xuất, chưa có giá trị đo. Nhóm/GVHD review và khóa sau pilot/bench screening, trước main benchmark. Nếu threshold sửa, giữ version/reason, không sửa sau khi thấy main results rồi tuyên bố pass theo ngưỡng ban đầu. Report fail, distribution, run-to-run variance, không cherry-pick.

## 9. GUI specification

### 9.1. Framework selection

| Candidate | Pros | Limitations |
|---|---|---|
| PyQtGraph + PySide6 | Live plots, Qt signals/slots, downsampling | Wheel/Qt deps cần kiểm tra |
| Tkinter | Đơn giản, fallback | Live plotting cần thêm code |
| Matplotlib | Research figures | Redraw continuous có thể tốn resources |
| Streamlit/web dashboard | Nhanh làm dashboard | Overhead / network / refresh semantics, không ưu tiên MVP |

GUI đề xuất PyQtGraph + PySide6, headless mode bắt buộc. Nếu không cài được Qt tương thích, không chặn benchmark CLI; fallback Qt distro packages/Tkinter theo review. Không thêm network control khi không cần.

### 9.2. Wireframe (illustrative, no measured values)

```text
+-------------------------------------------------------------------+
| sEMG Gesture Monitor          Source: LIVE / REPLAY    [Status]   |
| Device: ---    Target Fs: 500 Hz   Measured Fs: ---    REC: OFF   |
+---------------------------------------+---------------------------+
| CH1 ADC counts (time series)          | Current prediction        |
| ------------------------------------- |                           |
| CH2 ADC counts (time series)          | [Gesture / Unknown]       |
| ------------------------------------- | Score: ---                |
| CH3 ADC counts (time series)          | Signal quality: ---       |
| ------------------------------------- | Model ID / Mode: ---      |
| History: [1 s] [3 s] [5 s]           | Prediction age: ---       |
+---------------------------------------+---------------------------+
| CPU: --- RAM: --- Latency p95: ---  Lost samples: ---             |
| CRC errors: ---  Skipped windows: ---  Queue depth: ---            |
| Event / error message: ---                                         |
| [Start] [Stop] [Record] [Open replay] [Export run summary]         |
+-------------------------------------------------------------------+
```

### 9.3. Functional requirements and acceptance

| Component | Requirement / test |
|---|---|
| Three-channel plot | Correct channel names/mapping, timestamp axis, ADC counts or calibrated units; display gaps rather than fake continuous line |
| Predicted gesture | Raw/stable optional; clear when invalid/disconnected/stale; label mapping from bundle |
| Confidence | Only if supported, label score type; not percentage by default for uncalibrated score |
| Recording status | Actual writer/session state, not just button state; error/incomplete visible |
| Fs display | Target and measured separately, stale indicator |
| Connection | Idle/Connecting/WarmingUp/Running/Degraded/Reconnecting/Error |
| Start/Stop | Idempotent commands, no duplicate threads; stop accessible while reconnecting |
| Errors | Human-readable reason + recovery action, detailed logs separately |
| Performance panel | Stage timings, p95 over defined rolling range, CPU, RAM, loss/skips |
| Replay | Persistent REPLAY badge, playback speed, source/run ID; cannot mistake for live |
| Settings | Config changes requiring new epoch/model compatibility only while Idle |

Plot recent 3–5 seconds, refresh ~15–20 FPS, downsample only visualization. Use latest snapshot queue of size 1; do not call serial.read, model inference or disk I/O in Qt main thread. Display blanks or `N/A` for unavailable metrics. No simulated number presented as measured. GUI errors should not silently stop acquisition; supervisor handles fault, headless fallback optional with explicit status.

## 10. Reliability engineering

### 10.1. State machine

```mermaid
stateDiagram-v2
    [*] --> Initializing
    Initializing --> Idle: Preflight success
    Initializing --> Error: Preflight fail
    Idle --> Connecting: Start
    Connecting --> WarmingUp: Handshake/config verified
    Connecting --> Reconnecting: Timeout
    WarmingUp --> Running: Valid fresh window
    Running --> Degraded: Quality/deadline error
    Degraded --> Running: Recovery and warm-up complete
    Running --> Reconnecting: Source lost
    Degraded --> Reconnecting: Source lost
    WarmingUp --> Reconnecting: Source lost
    Reconnecting --> WarmingUp: New verified epoch
    Reconnecting --> Error: Limit exceeded
    Connecting --> Stopping: Stop
    WarmingUp --> Stopping: Stop
    Running --> Stopping: Stop
    Degraded --> Stopping: Stop
    Reconnecting --> Stopping: Stop
    Error --> Stopping: Stop/exit
    Stopping --> Idle: Workers closed
    Idle --> [*]: Exit
```

Recording state riêng: OFF → STARTING → RECORDING → STOPPING → COMPLETE / INCOMPLETE / ERROR. Model loading failure không tự chuyển sang inference; operator có thể chọn acquisition-only với nhãn rõ. State transitions centralized in supervisor; all workers report health. Unknown, invalid and stale states never represented by REST.

### 10.2. Failure mode and recovery matrix

| Fault | Detection | Action / acceptance |
|---|---|---|
| Arduino disconnected | Read exception, timeout/heartbeat | Immediately invalidate latest prediction, event, cancel workers appropriately, reconnect with backoff |
| Arduino reboot/reset | HELLO, sequence/time discontinuity, handshake | New epoch; clear pending buffers, filter/smoother; no cross-reset window |
| Electrode detached / cable fault | QC heuristic, operator inspection | Mark suspect/invalid; do not claim definitive lead-off detection |
| Poor quality | Rail hits, flatline, abrupt drift, noise metrics | Reject according to validated thresholds, clear output, operator guidance |
| Invalid packet | CRC/version/length/ADC validation | Resync, counters, recovery test |
| Missing model / checksum mismatch | Preflight | Disable inference, actionable message |
| Missing dependency | `doctor`, import failure | Fail fast or headless/optional fallback |
| Delayed inference | Window age / deadline / backlog | Demo skip stale; research mark missed and apply policy |
| Buffer overflow | Queue full, counter | Mark discontinuity, stop invalid research recording, no silent data drop |
| Disk full / write failure | Free-space check, exception | Stop recording, incomplete manifest, error visible |
| User Stop / Ctrl+C | Supervisor command / signal | Bounded safe shutdown; no stuck workers |
| Crash / power loss | Worker exception / missing end marker | Preserve partial raw/logs, recover as incomplete, do not overwrite |
| Thermal throttling | Temperature/throttle telemetry | Flag run, inspect environment, do not hide slower results |

### 10.3. Sensor detachment limitation

ADC-based QC cannot always distinguish true rest from detached electrode, loose cable or unusual activation. Do not claim electrode impedance measurement or hardware lead-off detection unless device capability verified. Candidate heuristics (flatline duration, rail clipping, baseline shift, amplitude range) require pilot validation, sensitivity/false positive/false negative analysis including Rest. For suspected detachment, notify operator, mark data invalid as protocol specifies; do not generate a valid gesture. Do not test electrical faults on a person.

### 10.4. Reconnection and freshness

Exponential backoff candidate 0.5, 1, 2, 4, capped 5 s; stop token interruptible. Limit retries or allow operator control per mode. At reconnect: find expected USB identity, new handshake, config verify, create epoch, reset parser/sequence/clock mapping/filter/ring/smoother, discard stale queue entries, warm-up then valid prediction. Research run with disconnect marked incomplete/segment break according to approved protocol. Never silently reconnect and continue the same contiguous trial.

Freshness timeout candidate 250 ms since last eligible prediction (tune with window/hop and quality gate). Age from source/window timestamps only within valid clock domain; separate host-arrival age from actual signal age. If model result arrives late or epoch differs, discard and log. Stop, invalid input and disconnect override all previous predictions.

### 10.5. Recording and logs

```text
runs/<run_id>/
├── manifest.json
├── resolved_config.yaml
├── samples.csv
├── predictions.csv
├── performance.csv
├── system_metrics.csv
├── events.jsonl
├── application.log
├── errors.log
└── summary.json
```

`run_id` unique, never overwrite existing run. Sample CSV per EXPERIMENT_PROTOCOL:

```csv
sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc
```

Store raw ADC values unchanged, `t_device_us` raw uint32 (or document schema revision if unwrapped). `t_host_ns` monotonic clock type recorded. Epoch/segment row ranges, gaps and quality flags mapped in event log or companion manifest. Do not insert invented missing samples. Candidate schemas for auxiliary files:

```text
predictions.csv: epoch_id,window_id,seq_start,seq_end,model_id,raw_label,stable_label,score,score_type,quality,reason,prediction_ns
performance.csv: epoch_id,window_id,window_ready_ns,worker_start_ns,feature_start_ns,feature_end_ns,inference_start_ns,inference_end_ns,raw_prediction_ns,stable_prediction_ns,display_ns,queue_wait_ms,model_ms,ready_to_raw_ms,deadline_missed
system_metrics.csv: host_ns,cpu_process_pct,cpu_normalized_pct,cpu_system_pct,rss_bytes,temp_c,throttled,acq_queue_size,inf_queue_size,writer_queue_size,dropped_samples,skipped_windows
```

Event example (synthetic schema illustration only):

```json
{"event_id":"example-1","epoch_id":"example-epoch","host_ns":0,"severity":"WARNING","code":"SEQUENCE_GAP","details":{"missing_slots":2},"source":"synthetic_test_data"}
```

Manifest fields: run ID, source kind (live_human/bench/replay/synthetic), participant pseudonym if applicable, session/trial ID, ethics/safety reference, sensor revision/mode/placement, clock types, Fs target/measured, hardware/OS/runtime versions, firmware/model/config hashes, split ID, worker settings, start/end UTC, final counters, file paths/hashes, status (running/complete/incomplete/invalid), reasons and reviewer. Do not include names/contact data or consent documents containing PII in research logs. Keep subject identity mapping separate, access controlled, retention policy approved.

Writer batch interval 0.5 s candidate; distinguish data buffered, flushed and durable (fsync policy). Atomic manifest updates via temp file + rename; crash may leave partial last line; preserve original, recover separate derivative and record recovery. Rotate application logs as needed, not raw research data without manifest mapping. Check disk before and during run; estimate raw storage from actual CSV bytes/row × Fs × duration plus telemetry and headroom. Do not assume 8GB RAM is storage.

### 10.6. Safe shutdown procedure

1. Supervisor receives Stop/SIGINT/SIGTERM, sets stop token and invalidates displayed prediction.
2. Stop creating new windows; request STOP to Arduino, wait bounded time for final DATA/STATUS or mark missing end marker.
3. Finish or cancel pending inference according to mode; log skipped windows.
4. Drain recorder queue within documented timeout; flush, fsync per policy, close files.
5. Close serial port, release Qt timers/resources, join workers with timeout; detect remaining worker leaks.
6. Reconcile counters, hash artifacts, finalize manifest complete only if integrity conditions pass; otherwise incomplete/invalid.
7. Return Idle or exit; no orphan worker, no false claim of full recording.

Signal handlers should signal supervisor, not perform blocking disk I/O. Unexpected worker exception must propagate to supervisor. On startup, detect prior manifest still `running`; mark recovery/incomplete without altering original evidence. Auto-restart service is optional after MVP; do not auto-start human acquisition without operator readiness.

### 10.7. Electrical safety and ethics gate

MyoWare ecosystem guidance includes cautions about computer/mains connection [R03]. USB isolator or battery operation alone does not establish biomedical electrical safety. Entire system (sensors, shields, power supplies, USB, display, peripherals, grounds and isolation) requires review by qualified personnel, per exact revision and applicable institution requirements. Before approval, **bench test without a person and replay only**. No human-connected fault injection, no uncontrolled wiring modifications on person. If discomfort, irritation or abnormal equipment occurs, stop immediately under approved protocol. No diagnostic/medical claim. Use informed consent, privacy and ethics requirements from EXPERIMENT_PROTOCOL.

---

## 11. Benchmark experiments A–H

### 11.1. Common protocol and evidence requirements

Freeze protocol version, model/split hash, hardware/firmware revision, OS and package versions, thread limits, sample mode/Fs, window/hop, smoothing, source kind, run order, warm-up, measurement duration and acceptance criteria. Run only feasible configurations; randomize or counterbalance where reasonable to reduce thermal/order bias. Use identical input recordings and conditions for paired comparisons. For timing tests, report sample count, median/mean/p95/p99/max, run-to-run variation and raw timing logs. For biological accuracy, respect trial/session/subject grouping and frozen test split; no overlapping-window pseudo-replication. Do not claim generalization from 2 people to a population.

### Experiment A — Offline vs Online Prediction Comparison

**Objective:** prove training–serving consistency before measuring speed. Input: same held-out recording, offline causal-compatible reference and deterministic replay, same sample indices, trial boundaries, feature schema, scaler and backend. No wall-clock scheduling variability in correctness test.

Procedure:

1. Generate reference windows and record exact epoch/trial + start/end sample IDs.
2. Process recording in replay using different chunk sizes (1, small batches, irregular chunks) without changing boundaries.
3. Align output windows by IDs/ranges; report missing/extra windows before comparing values.
4. Compare filtered samples, features, scaler output, score vector and raw label. Compare smoother separately using same history.
5. Report max abs/relative error and mismatches; specify dtype-specific `atol/rtol` in M00 before test.

Acceptance candidate: same backend/dtype labels 100% agreement on eligible windows and features within frozen tolerance; no unexpected missing/extra windows. Conversion tolerances separate, report label disagreements and F1 delta; not require bitwise equality across frameworks. Evidence: golden input/output, `parity_report.md`, mismatched-window CSV, pytest report. Do not choose tolerances after looking at final test results.

### Experiment B — Streaming Performance Test

**Objective:** find sustainable acquisition/transport settings. Bench source without human connection; nominal Fs candidates 200/500/1000 Hz, baud 115200/250000/500000, CSV/binary. Screen theoretical bandwidth first, verify ADC timing and hardware support. 10 min/config × 3 runs proposed, followed by nominal 30 min test. Example matrix:

| Config | Fs | Baud | Format | Eligibility |
|---|---:|---:|---|---|
| B01 | 200 | 115200 | Binary | Candidate |
| B02 | 200 | 115200 | CSV | Candidate, high worst-case usage |
| B03 | 500 | 250000 | Binary | Preferred initial |
| B04 | 500 | 250000 | CSV | Stress/comparison, >70% worst-case |
| B05 | 500 | 115200 | Binary | Screening only, near saturation; not nominal |
| B06 | 1000 | 500000 | Binary | Only after ADC/firmware validation |
| B07 | 1000 | 500000 | CSV | Optional stress, if feasible |

Collect scheduled/acquired/enqueued/sent/received counts, missing slots, CRC, duplicates, Fs/jitter, skew, host throughput, queue depth, CPU. Record UART config and actual availability. Reject silent loss; document invalid runs and configuration limitations. Deliverable: `streaming_report.md`, logs and selected config justification.

### Experiment C — Latency Test

**Objective:** decompose latency and characterize deadlines. Conditions: headless inference, GUI enabled, GUI + recording. Candidate warm-up 100 windows (cold-start separately), ≥1,000 measured eligible windows/run × 3 runs. Use same input sequence, schedule and model. Capture per-stage timestamps, queue wait, raw/stable latency, GUI update latency, skipped windows, deadline misses. For end-to-end gesture latency use validated onset reference; report reaction/cue metrics under correct label if onset not measured. For physical display/one-way transport, record reference and synchronization uncertainty or mark unavailable. Output `latency_summary.csv`, histogram/ECDF and trace logs.

### Experiment D — CPU and Memory Benchmark

**Objective:** resource trade-off of pipeline components. Conditions: idle, acquisition-only, inference headless, GUI, GUI + recording; optionally each backend. 10 min/run × 3 runs; psutil interval 1 s, log temperature, clock, power/throttling and background load. Compare CPU mean/p95, normalized CPU, RSS median/peak, storage bytes, model load time. Use same cooling and thread configuration. Report actual conditions, not extrapolated Pi performance from PC.

### Experiment E — Continuous Operation Stability

**Objective:** long-running stability and wrap handling. Minimum 2 h, optional 8 h; use bench source or replay (not prolonged human wear). Record memory trend, sample losses, skipped windows, queue watermarks, disk space, temperature/throttle, crashes, restart/reconnect. If bench device timestamp uint32 wraps during run, verify no false reset or negative time. Deterministic replay can test synthetic wrap separately but does not substitute hardware endurance. Acceptance: no crashes or silent corruption, bounded memory, all discontinuities logged; nominal loss criteria per approved thresholds. Deliverable `stability_report.md` + time series/counters.

### Experiment F — Gesture Transition Test

**Objective:** quantify smoothing versus responsiveness. Candidate gestures from D03: Rest, Fist, Open Hand, Wrist Flexion/Extension only if finalized. Example directed transitions Rest→Fist, Fist→Open, Open→Rest; compare no smoothing, vote3, vote5; proposed 10 repetitions/directed transition/person/condition subject to protocol, fatigue and feasibility. Prefer applying alternative smoothers to same raw prediction stream to reduce repetitions and maintain paired comparison. If actual human measurement, Gate 0 and approved consent/ethics mandatory.

Measure true onset if reference feasible, cue time separately, first accepted correct label, stable duration, false switches, missed transitions and timeout. Define success (e.g. correct stable label for K windows within observation period) in advance; K and period TBD. Report response distribution among successes plus failure/miss rate, not latency only on selected successful transitions. Transition labels and trial boundaries must not leak into inference. Deliverable: `transition_report.md` and paired plots.

### Experiment G — Disconnection and Recovery

**Objective:** safe behavior and recovery under fault injection. Bench/replay only for electrical faults; each scenario proposed 10 repetitions. Cases: USB disconnect/reconnect, reset, partial frame, random byte corruption, missing/duplicate sequence, slow logger, slow inference, queue overflow, disk unavailable, missing model/dependency, Stop during reconnect, repeated start/stop, crash recovery. Measure detection delay, stale output incidents, recovery time from device available to valid output, failed retries, incomplete runs, thread leaks. Pass only when output invalidation, events, epoch reset and integrity policy are correct. Evidence `recovery_report.md` with event traces and actual outcome per trial.

### Experiment H — Performance Comparison of Different Models

**Objective:** characterize model and runtime trade-offs. Candidate models based on D05/PROMPT 05 (SVM/RF first, LDA/LR or neural models if actually trained). Model comparison: same held-out split, channel set, features where appropriate, evaluation definition. Runtime comparison: same model artifact/parameters and input, native vs converted backend, parity checked first. Quantization calibration on train only. Do not attribute all differences between SVM/scikit-learn and CNN/LiteRT to runtime.

| Candidate | Native | Optional export | Macro-F1 | p95 model latency | CPU | RSS | Artifact bytes |
|---|---|---|---|---|---|---|---|
| LDA | sklearn | ONNX | TBD | TBD | TBD | TBD | TBD |
| SVM | sklearn | ONNX if supported | TBD | TBD | TBD | TBD | TBD |
| RF | sklearn | ONNX if supported | TBD | TBD | TBD | TBD | TBD |
| MLP | training framework | ONNX/LiteRT | TBD | TBD | TBD | TBD | TBD |
| 1D-CNN | PyTorch/TF | ONNX/LiteRT | TBD | TBD | TBD | TBD | TBD |

Only report candidates actually tested. In addition, log balanced accuracy, per-class recall/F1, confusion matrix, raw vs smoothed evaluation, coverage/rejection rate (Unknown not silently removed), missed windows, model load time, runtime installation and parity. Use trial/session/subject appropriate intervals; do not infer independent uncertainty from overlapping windows. If only two people, report limited scope and individual/session results. Select backend using frozen validation/engineering rules; preserve test for final evaluation. Output `model_comparison.csv`, Pareto chart and explanation of confounders.

### 11.2. Run registry template (copy into RESULTS_LOG after actual execution)

```yaml
run_id: TBD
objective: TBD
experiment_id: TBD  # A-H
protocol_version: TBD
source_kind: TBD    # live_human / bench / replay / synthetic
hardware_revision: TBD
firmware_commit: TBD
signal_mode: TBD
fs_target_hz: TBD
fs_measured_hz: null
dataset_hash: TBD
split_id: TBD
model_hash: TBD
git_commit: TBD
config_hash: TBD
os_python_runtime_versions: TBD
thread_count: TBD
operator: TBD
reviewer: TBD
measurement_duration_s: null
sample_count: null
metrics: {}         # actual values only
uncertainty: TBD
faults_and_deviations: []
evidence_paths: []
status: Pending
review_date: null
```

Hardware and scientific results stay TBD until evidence. Simulation, unit-test results, replay and real live measurements must be labeled distinctly. Preserve failed and invalid runs with reason; use new run ID for retries. Do not modify past results to make thresholds pass.

---
## 12. Installation và configuration

Các lệnh cài đặt dưới đây là hướng dẫn ứng viên. Chưa chạy trên Pi của nhóm. Kiểm tra OS release, Python ABI, package wheels ARM64 và tài liệu chính thức trước khi khóa dependencies. Không cài dependencies tùy chọn nếu model không sử dụng.

### 12.1. OS và preflight

Cài Raspberry Pi OS 64-bit bằng Raspberry Pi Imager; Desktop nếu cần GUI trực tiếp, Lite nếu headless. Chọn image được hỗ trợ, ghi version; backup trước khi update. Không mặc định OS/Python mới nhất tương thích mọi runtime. Từ Bookworm, dùng virtual environment thay vì cài pip vào system Python [R04].

```bash
sudo apt update
sudo apt upgrade
sudo apt install -y git python3 python3-venv python3-pip build-essential
uname -m
cat /etc/os-release
python3 --version
free -h
df -h
```

`uname -m` kỳ vọng `aarch64` đối với 64-bit ARM OS. Kiểm tra nguồn và cooling theo hướng dẫn Raspberry Pi; không overclock để đạt benchmark targets.

### 12.2. Python environment

Tại repo root đã clone theo quyền của nhóm:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install numpy scipy scikit-learn joblib pyserial pyyaml psutil pytest
python -c "import numpy, scipy, sklearn, serial, psutil; print('Core imports OK')"
python -m pip check
```

GUI optional, sau khi headless chạy:

```bash
python -m pip install pyqtgraph PySide6
```

Nếu không có wheel phù hợp, kiểm tra official Qt dependency/install guide, chọn supported OS/Python environment hoặc distro Qt packages; nếu dùng system packages với venv, ghi rõ cách expose system site-packages và lock versions. Headless và Tkinter fallback không phụ thuộc Qt. Không dùng `--break-system-packages` để ép cài global.

ONNX optional:

```bash
python -m pip install onnxruntime
```

Converter (`skl2onnx`) có thể chỉ cài ở training machine. LiteRT/PyTorch cài theo official instructions dành cho ARM64/Python phù hợp, không đưa lệnh pin version tùy ý khi chưa kiểm chứng. Cài dependency trong các group `core`, `gui`, `onnx`, `dev` ở `pyproject.toml` sau M00.

### 12.3. Serial permission / device discovery

```bash
lsusb
ls -l /dev/serial/by-id/
python -m serial.tools.list_ports -v
```

`/dev/serial/by-id/` có thể không tồn tại tùy bridge/USB descriptor; dùng device discovery + explicit operator selection. Kiểm tra `ls -l` serial port. Nếu port thuộc group `dialout` và user chưa có quyền:

```bash
sudo usermod -aG dialout "$USER"
```

Log out/in và xác minh `groups`. Không chạy app bằng root, không `chmod 777`, không mặc định `/dev/ttyACM0` luôn đúng. Handshake kiểm tra identity/capabilities. Serial port opening có thể reset UNO; chờ boot và handshake thay vì sleep tùy ý.

### 12.4. Reproducible environment

```bash
python -m pip check
python -m pip freeze > requirements-pi.lock
```

`pip freeze` là snapshot, không tự đảm bảo reproducibility across platforms. Khi release, pin versions, record OS/Python/architecture, optional hashes, test clean install trên Pi. Cài lại theo lock sau khi đã kiểm tra tương thích; không dùng lock Windows/x86 mặc định cho ARM64. Lưu Git commit, environment report và doctor output trong evidence.

### 12.5. CLI specification (chưa implemented)

```bash
# Validate OS/dependencies/config/model/port/disk
python -m src.main doctor --config configs/env.yaml

# Live source; only approved safety setup if human-connected
python -m src.main run --source serial --config configs/env.yaml --headless

# Deterministic/real-time replay without hardware
python -m src.main run --source replay --input "$REPLAY_FILE" --config configs/env.yaml --headless

# GUI live/replay
python -m src.main run --source replay --input "$REPLAY_FILE" --config configs/env.yaml --gui

# Benchmarks and tests
python -m src.main benchmark --config configs/benchmark.yaml --headless
python -m pytest tests/unit tests/integration -q
```

CLI contract đề xuất; Codex M00/M07 xác định parser, help, exit codes và flags thực. Exit codes ứng viên 0 success, 2 config/preflight error, 3 source error, 4 model error, 5 integrity/recording failure; document và test. `doctor` không bắt buộc mở serial, đặc biệt khi không có approval. Dry-run kiểm tra config/model mà không thu mẫu. Use pathlib, relative paths resolved from config/repo or CLI explicit path; log resolved paths (redact sensitive portions nếu cần). Không hardcode machine-specific locations.

### 12.6. Example YAML config

```yaml
schema_version: 1
app:
  mode: demo
  log_level: INFO
acquisition:
  source: serial
  port: auto
  baud_rate: 250000
  protocol: binary_v1
  channels: 3
  sampling_rate_hz: 500
  signal_mode: ENV
  read_timeout_s: 0.05
  connection_timeout_s: 2.0
  acquisition_queue_duration_s: 2
processing:
  buffer_duration_s: 10
  window_ms: 200
  hop_ms: 50
  reject_discontinuous_windows: true
  preprocessing_source: model_bundle
inference:
  backend: sklearn
  model_bundle: models/model_v001
  batch_size: 1
  max_window_queue: 2
  stale_prediction_timeout_ms: 250
smoothing:
  method: majority_vote
  history_size: 3
  confidence_threshold: null
gui:
  enabled: true
  refresh_fps: 20
  display_duration_s: 3
recording:
  enabled: false
  output_directory: runs
  batch_write_interval_s: 0.5
  queue_duration_s: 5
reliability:
  auto_reconnect: true
  reconnect_initial_delay_s: 0.5
  reconnect_max_delay_s: 5
monitoring:
  enabled: true
  system_metrics_interval_s: 1
```

Proposed defaults, not approved configuration. Parse YAML safely; validate enum/range/unknown fields, N/H, buffer capacity, positive timeout, queue memory, model compatibility, explicit hardware mode. Model metadata and approved acquisition configuration must match; fail if conflict instead of silently overriding. Configuration precedence documented (e.g. approved base → profile → explicit CLI overrides with validation), save fully resolved config + hash per run. Research mode explicitly enabled with approved policy; defaults demo do not silently collect human data.

## 13. Automated test plan

### 13.1. Testing strategy

Unit tests cover deterministic math and parsing, integration tests cover contracts and worker behavior, replay tests cover end-to-end correctness, hardware-in-the-loop (HIL) tests verify actual devices. CI can execute software-only tests; hardware tests marked `hardware` and opt-in, skip reason not pass. Synthetic fixtures explicitly labeled. Mock serial/fault injection not evidence of actual UART performance. Use fixed seeds for fixtures, deterministic clocks where possible, fake clock for timeout, tmp directories for logs. Timing-sensitive acceptance on Pi separate from flaky wall-clock CI tests.

### 13.2. Unit test matrix

| ID | Module | Scenario | Expected |
|---|---|---|---|
| UT01 | Protocol | Valid binary frame | Exact field values |
| UT02 | Protocol | CRC standard vector and firmware-host golden bytes | 0x29B1, matching frame |
| UT03 | Protocol | Invalid CRC | Reject, error counter |
| UT04 | Protocol | Partial packet, all split positions | Decode once complete |
| UT05 | Protocol | Multiple packets/chunk | All frames ordered |
| UT06 | Protocol | Garbage, sync inside payload, truncated frame | Resync, bounded parser |
| UT07 | Protocol | Invalid len/version/type/ADC | Reject or defined unknown-type event |
| UT08 | Validator | Missing seq | Exact missing slots |
| UT09 | Validator | Duplicate/out-of-order | No false contiguous output |
| UT10 | Validator | Sequence wrap | Correct modulo continuity |
| UT11 | Validator | Timestamp wrap | Monotonic unwrapped within epoch |
| UT12 | Validator | Reset versus wrap ambiguity | New epoch/invalid, no bridge |
| UT13 | Ring | Append/read | Chronological order |
| UT14 | Ring | Wrap around | Correct slices |
| UT15 | Ring | Large/arbitrary batch | Documented bounded policy, no silent window loss |
| UT16 | Window | N/H alignment | Exact sample indices |
| UT17 | Window | Gap/trial boundary | Reject cross-boundary |
| UT18 | Filter | Chunked vs continuous | Numerical parity |
| UT19 | Features | Golden reference | Match schema/tolerance |
| UT20 | Inference | Wrong dtype/shape/feature order | Fail before prediction |
| UT21 | Inference | Missing model | Explicit failure |
| UT22 | Inference | Hash/config mismatch | Reject artifact |
| UT23 | Smoother | Majority vote | Correct expected labels |
| UT24 | Smoother | Tie/warm-up/Unknown | Correct state |
| UT25 | Smoother | Reset/disconnect/stale | Clear history/output |
| UT26 | Recorder | Write/flush error | Incomplete, error propagated |
| UT27 | Config | Invalid range/unknown fields | Validation error |
| UT28 | Metrics | Known stage timestamps | Correct duration, no mixed clock domains |
| UT29 | Supervisor | Idempotent start/stop | Valid transitions |
| UT30 | Protocol | ACK retry / wrong request ID | No duplicate START/epoch |
| UT31 | Quality | Flatline/rest/invalid fixture | Expected rules; no biological claim |
| UT32 | Replay | Pacing and boundaries | Deterministic output, fake clock correctness |

### 13.3. Integration and replay tests

| ID | Test | Pass condition |
|---|---|---|
| IT01 | Mock serial → parser | All valid frames exactly once |
| IT02 | Replay → buffer | No ordering or channel mismatch |
| IT03 | Buffer → features | Golden alignment and values |
| IT04 | Features → model | Golden output parity |
| IT05 | Model → smoother | Expected transition sequence |
| IT06 | Full pipeline → recorder | Raw values preserved, metadata/counters reconcile |
| IT07 | Fault injection → recovery | Explicit invalidation and epoch reset |
| IT08 | Repeated start/stop | No thread/port/file handle leaks |
| IT09 | Slow logger | No silent acquisition loss, recording failure surfaced |
| IT10 | Slow inference | Bounded queue, documented skip/fail policy |
| IT11 | Headless import/run | No Qt dependency required |
| IT12 | GUI integration | Correct display state, no stale prediction |
| IT13 | Crash recovery | Previous run marked incomplete, originals preserved |
| IT14 | Model conversion | Report numerical and label parity |
| IT15 | Epoch and trial boundaries | No cross-gap or cross-trial window |

### 13.4. Hardware-in-the-loop tests

| ID | Test | Required evidence |
|---|---|---|
| HT01 | UNO handshake | Physical serial log |
| HT02 | 3-channel acquisition | Bench capture, verified mapping |
| HT03 | Fs/jitter | Device timing report |
| HT04 | Channel skew | Reference timing or measured instrumentation |
| HT05 | Baud/throughput | Actual nominal/stress logs |
| HT06 | Arduino reset | Reconnection trace |
| HT07 | USB disconnect | Bench recovery trace |
| HT08 | Continuous operation | 2 h minimum stability logs |
| HT09 | CPU/RAM | Pi resource log |
| HT10 | Thermal stability | Temperature/throttle log |

Không chạy HIL trên người khi chưa được duyệt. Nếu không có thiết bị hoặc dữ liệu, status `Not Run` kèm reason, không `Passed`. Compile firmware không chứng minh timing/safety.

### 13.5. Replay engine acceptance

- Deterministic mode: no wall-clock pacing, exact ordering and output regression.
- Real-time mode: schedule based on recorded device/validated timestamps, elapsed host monotonic clock; preserve gaps and trial boundaries; report pacing error, do not pretend actual hardware transport.
- Stress mode: controlled speed factor or injected fault; source explicitly stress/synthetic, no biological performance claim.
- Replay raw records read-only; no alteration to original recording. If missing timestamps or metadata, reject or document limited replay semantics. Session/epoch IDs reconstructed from manifest/event map; do not stitch resets into one window.
- Run same `SampleSource` interface for serial and replay. UI always marks REPLAY; logs source kind, input hash, playback mode and speed.

### 13.6. CI and Definition of Done

For each PR: lint/format if configured, unit tests, integration/replay suite, optional firmware compile, review changed contracts and docs, JUnit XML logs. Never hide failing tests by deleting assertions or broad skipping. Require peer review for changes to signal processing, data schema, protocol, model metadata and safety/quality behavior. Coverage threshold may be proposed but behavior-critical cases mandatory regardless percentage. HIL evidence added manually with run ID and reviewer; separate software-tested from hardware-verified.

---
## 14. Milestone roadmap M00–M11

Mỗi milestone là một Codex task độc lập về phạm vi, có dependencies và test; không có nghĩa là chúng hoàn toàn không phụ thuộc nhau. Không giao Codex toàn bộ hệ thống trong một prompt. M00 chốt interfaces, sau đó từng milestone tạo PR nhỏ; reviewer là thành viên còn lại. P0 bắt buộc cho nghiên cứu; P1 GUI và runtime optimization theo kế hoạch; P2 optional.

```mermaid
flowchart TD
    M00[M00 Architecture and contracts] --> M01[M01 Firmware]
    M00 --> M02[M02 Serial source]
    M00 --> M03[M03 Replay]
    M00 --> M04[M04 Buffer]
    M01 --> M07[M07 Pipeline integration]
    M02 --> M07
    M03 --> M07
    M04 --> M05[M05 Processing parity]
    M05 --> M06[M06 Model engine]
    M05 --> M07
    M06 --> M07
    M07 --> M08[M08 Recording and metrics]
    M07 --> M09[M09 GUI]
    M08 --> M10[M10 Reliability]
    M09 --> M10
    M10 --> M11[M11 Benchmark and release]
```

M08 logging contract cần thiết kế từ M00; instrumentation tối thiểu được thêm ngay từ M01/M02/M07, không chờ đến M08 mới log lỗi. Reliability được áp dụng từ đầu; M10 tập trung fault injection và nghiệm thu tổng hợp. M11 benchmark từng phần có thể chạy sớm khi module tương ứng sẵn sàng.

### M00 — Architecture & Project Contracts

**P0 | Owner A+B | 3–5 giờ công | Depends on project docs/repo inspection**

Scope: đọc tài liệu và repo, inventory reusable modules, xác định schema, protocol, model contract, queue policy, error/state semantics, naming, config, versioning, measurement definitions. Chưa viết feature implementation ngoài scaffolding cần thiết.

Deliverables: `docs/architecture.md`, `docs/protocol_v1.md`, `docs/data_contract.md`, `docs/model_contract.md`, `docs/test_plan.md`, `AGENTS.md`, `configs/base.yaml`, `pyproject.toml` hoặc cập nhật file hiện có; compatibility report PROMPT 03–05.

Acceptance:
- [ ] Không mâu thuẫn sample schema, clock, signal mode, model input và acquisition contract.
- [ ] Binary layout/control codes, state transitions và golden vector specification được review.
- [ ] TBD/Proposed rõ ràng; chưa chốt D02/D08 thay nhóm.
- [ ] Có dependency list, test IDs, queue/drop policy, review/approval owner.
- [ ] Existing repository changes minimal; không duplicate module.

Codex task: “Inspect the repo and current project documents. Deliver architecture and contracts only; list conflicts and open decisions. Do not implement unrelated firmware/GUI.”

### M01 — Arduino Firmware & Communication Protocol

**P0 | A | reviewer B | 6–10h | Depends M00 + hardware design validation**

Scope: sampler, periodic scheduling, ADC three-channel, sequence per scheduled slot, capture timestamp, packet encoder/CRC, bounded TX, HELLO/CONFIG/START/STOP/STATUS, firmware counters. Review actual revision/pinout outside this document; bench only unless approved.

Deliverables: firmware source, compile/memory report, wire golden fixtures, README flash/config instructions, HT01–05 evidence when hardware available.

Acceptance:
- [ ] Compile for UNO R3, inspect SRAM/flash usage; no hot-path dynamic growth.
- [ ] Golden frame matches host decoder and CRC vector.
- [ ] No blocking delay/write that breaks sampling cadence; actual timing measured separately.
- [ ] Missed slots, TX overflow and stop counters explicit.
- [ ] Hardware test results actual or Not Run, never assumed Pass.

Codex task: “Implement firmware protocol and sampler under M00 contracts. Add compile and golden-vector tests; do not claim measured timing or electrical safety from compilation.”

### M02 — Raspberry Pi Serial Acquisition

**P0 | B | reviewer A | 5–8h | Depends M00; M01 for physical integration**

Scope: pySerial source, finite timeouts, identity discovery, parser, CRC, length/version validation, epoch/sequence/timestamp tracker, events, mock transport, graceful close. No GUI dependency.

Deliverables: acquisition modules, UT01–12/30, IT01, serial test guide.

Acceptance:
- [ ] All frame split positions, multi-frame chunks, garbage, partial timeout and corrupted frames handled.
- [ ] Decoder memory bounded, resync correct; no invalid DATA emitted.
- [ ] Duplicate, wrap, gap/reset ambiguity explicitly handled.
- [ ] Disconnect detected and output invalidation event published.
- [ ] Port selected by config/identity rather than hardcoded name.

Codex task: “Implement SerialSource and PacketDecoder matching frozen protocol; use mock transport and golden bytes, report unavailable physical tests.”

### M03 — Replay Engine

**P0 | B | reviewer A | 3–5h | Depends M00 SampleSource contract**

Scope: read-only recording source, manifest/epoch/label metadata handling, deterministic/realtime/stress pacing, source marker, stop token. No feature computation here.

Deliverables: `replay_source.py`, fixture schema, replay CLI option, UT32/IT02 and tests with gaps/reset.

Acceptance:
- [ ] Raw ADC values/order preserved; no invented samples.
- [ ] Boundaries and missing slots preserved, no stitching.
- [ ] Deterministic outputs across chunk sizes; realtime pacing tests with fake clock.
- [ ] Every replay run clearly labeled; synthetic fixtures separately labeled.

Codex task: “Implement replay source using same interface as serial, with deterministic and timestamp-paced playback; preserve original data and boundaries.”

### M04 — Circular Buffer & Window Manager

**P0 | A | reviewer B | 4–6h | Depends M00 contracts**

Scope: NumPy preallocated ring, batch append, chronological snapshot, window schedule, epoch/gap boundary, concurrency ownership and valid mask.

Deliverables: `circular_buffer.py`, `windowing.py`, UT13–17, stress/memory test.

Acceptance:
- [ ] Window size/hop exact in sample indices.
- [ ] Wrap and arbitrary batches correct, including batches larger than ring.
- [ ] Memory bounded, immutable snapshots, short locking only.
- [ ] No cross-discontinuity/trial windows, no silent overwritten windows.

Codex task: “Implement ring and sample-indexed window scheduler; test wrap, large batches, gaps and immutable snapshots without hardware.”

### M05 — Signal Processing Integration

**P0 | B | reviewer A | 4–8h | Depends M04, T16/T17 and PROMPT 05**

Scope: reuse existing preprocessing and feature extraction, causal state/warm-up/reset, dtype/feature order, offline reference/golden outputs. If actual PROMPT 05 pipeline unavailable, stop at adapter/contract and report blocker; do not invent scientific features as finalized.

Deliverables: shared module adapters, parity tests UT18–19/IT03, Experiment A feature report.

Acceptance:
- [ ] Identical mode, Fs, filter coefficients, boundary/state semantics and features with training.
- [ ] No online fit or leakage; scaler frozen.
- [ ] Chunked versus reference continuous filtering within frozen tolerance.
- [ ] Missing/invalid windows rejected and logged.

Codex task: “Reuse approved training preprocessing, implement streaming state and golden parity. Do not silently change feature definitions or fit on test/live.”

### M06 — ML Inference Engine

**P0 | B | reviewer A | 4–6h | Depends M00/M05, trained bundle from T17**

Scope: baseline sklearn engine, trusted bundle load, checksums, metadata validation, output schema, warm-up. ONNX adapter optional separate PR after baseline parity.

Deliverables: engine modules, bundle validation, UT20–22/IT04, model smoke test and optional IT14.

Acceptance:
- [ ] Incompatible mode/Fs/channel/features/model artifact rejected.
- [ ] Golden output parity and class order verified.
- [ ] Model failure disables inference; acquisition-only explicit.
- [ ] No untrusted pickle; dependency versions recorded.

Codex task: “Implement model-bundle validation and sklearn inference adapter. Use test fixtures for software only if real artifact missing; do not report model accuracy from fixtures.”

### M07 — Real-Time Pipeline Integration

**P0 | A | reviewer B | 6–10h | Depends M02–M06**

Scope: supervisor, headless run, bounded queues, worker lifecycle, sample→window→features→inference→smoothing, stale/invalid state, CLI output. Integrate serial and replay sources; minimum logging and metrics.

Deliverables: `pipeline.py`, `supervisor.py`, CLI, UT23–25/29, IT05/07/08/10/11/15.

Acceptance:
- [ ] Replay headless end-to-end executes with valid compatible model or explicit test fixture.
- [ ] Same source contract for serial/replay; no blocking reader by ML.
- [ ] No unbounded queue, stale prediction or silent loss; count skipped windows/deadlines.
- [ ] Start/Stop/exception clean lifecycle.

Codex task: “Integrate headless soft real-time pipeline using existing modules. Do not implement GUI yet; prove replay correctness and bounded-queue behavior.”

**M07 là functional MVP gate quan trọng nhất.** Chưa làm GUI hoàn chỉnh nếu headless chưa ổn định.

### M08 — Recording & Performance Monitoring

**P0 | B | reviewer A | 4–7h | Depends M07, instrumentation contract M00**

Scope: async recorder, manifests, hashes, raw preservation, stage timestamps, system telemetry, final counter reconciliation, run summary, crash/incomplete handling.

Deliverables: recording/monitoring modules, schemas, `summary.json` generator, UT26/28, IT06/09/13.

Acceptance:
- [ ] Sample CSV matches EXPERIMENT_PROTOCOL; metadata maps epochs and gaps.
- [ ] Host timing metrics computed in same clock domain, no false one-way transport latency.
- [ ] Disk failure, overflow and shutdown failures explicit.
- [ ] Run provenance complete; no fabricated metric values.

Codex task: “Implement bounded writer and measurement instrumentation. Preserve raw data, reconcile counters, mark incomplete runs; include disk failure tests.”

### M09 — GUI Development

**P1 (required for final demo) | A | reviewer B | 5–8h | Depends M07 and M08 interfaces**

Scope: PyQtGraph/Qt GUI, three channel live plots, predicted gesture, score optional, quality/status, target/measured Fs, Start/Stop, recording, metrics, replay marker. No separate inference logic.

Deliverables: GUI modules, wireframe mapping, IT12, headless vs GUI performance comparison.

Acceptance:
- [ ] GUI main thread no blocking serial/inference/disk.
- [ ] Latest snapshots, limited refresh, plot-only downsampling.
- [ ] Disconnect clears stale prediction, Stop works while reconnecting.
- [ ] Display values actual/N/A, replay visibly distinct, no fake confidence.

Codex task: “Build GUI on existing snapshots and supervisor. Keep acquisition and inference independent; add state and error-handling tests.”

### M10 — Reliability & Recovery

**P0 | A+B | cross-review | 5–8h | Depends M07–M09**

Scope: fault injection, reconnect/backoff, stale output, queue overflow, slow inference/logger, reset/wrap, missing model/deps, crash recovery, graceful shutdown, review quality heuristics.

Deliverables: reliability matrix, fault tests, event traces, known limitations, Experiment G report when run.

Acceptance:
- [ ] All approved fault cases execute safely or Not Run with blocker.
- [ ] No stale label on invalid input; no cross-epoch smoothing/windowing.
- [ ] No silent data loss or thread leaks; incomplete runs preserved.
- [ ] Reconnection revalidates configuration; operator control preserved.

Codex task: “Harden existing pipeline with deterministic fault injection and recovery tests. Do not introduce new hardware safety claims or test electrical faults on a person.”

### M11 — Benchmark & Release

**P0 | A+B | cross-review/GVHD | 8–12h active effort | Depends M10 and available Pi/model/data**

Scope: execute approved A–H as feasible, collect hardware logs and scientific evidence, profile/compare backends, freeze release and demo backup. Do not require every optional runtime if no scientific benefit.

Deliverables:
- `benchmark_report.md`, `parity_report.md`, `streaming_report.md`;
- `model_comparison.csv`, `latency_summary.csv`, `stability_report.md`, `recovery_report.md`, `transition_report.md` (if eligible);
- raw logs and manifests, JUnit/test reports, `DEMO_GUIDE.md`, `KNOWN_LIMITATIONS.md`, environment lock, release tag;
- results registry entries and reviewer sign-off, not fabricated evidence.

Acceptance:
- [ ] Physical Pi benchmark actual, reproducible commands/config hashes.
- [ ] All proposed/approved targets compared with measurements, failures retained.
- [ ] A–H status complete/partial/not run with reasons; no unsupported generalization.
- [ ] Second member can reproduce installation and demo.
- [ ] G6 acceptance evidence available for review, not automatically approved.

Codex task: “Implement benchmark harness and evidence summaries, run software tests available in environment. For Pi/human tests unavailable, provide exact commands and mark Not Run. Do not fabricate performance metrics.”

## 15. Phân công và tiến độ

### 15.1. Role allocation

Member A – Embedded & Edge AI: firmware, serial integration, ring/window scheduling, supervisor, Raspberry Pi environment, GUI, hardware benchmark and recovery.

Member B – Signal Processing & ML: serial parser, replay, preprocessing, model bundle, parity, recorder/metrics, statistical analysis and reproducibility.

Đây là phân công đề xuất, chưa biết kỹ năng/thời gian rảnh từng thành viên. T16 hiện owner A; M05 owner B chỉ đảm nhiệm tích hợp và phải review với A. T20/T21 hiện owner A, reviewer B; không tự đổi workbook. Nếu chốt roadmap mới, cập nhật tracker sau khi nhóm đồng ý.

| Milestone | Owner | Reviewer | Effort (person-hours) |
|---|---|---|---:|
| M00 Architecture | A+B | Both | 3–5 |
| M01 Firmware | A | B | 6–10 |
| M02 Serial | B | A | 5–8 |
| M03 Replay | B | A | 3–5 |
| M04 Buffer | A | B | 4–6 |
| M05 Processing | B | A | 4–8 |
| M06 Model | B | A | 4–6 |
| M07 Integration | A | B | 6–10 |
| M08 Metrics | B | A | 4–7 |
| M09 GUI | A | B | 5–8 |
| M10 Reliability | A+B | Both | 5–8 |
| M11 Benchmark | A+B | Both/GVHD | 8–12 |
| **Total** | | | **57–93** |

A riêng 21–34h; B riêng 20–34h; shared 16–25h (tổng giờ công, không nhân đôi). Đây là planning estimate; không gồm toàn bộ wall-clock của endurance tests, thời gian chờ thiết bị, ethics approval, thu dataset/retrain hay xử lý issue lớn. T20+T21 chỉ 24h trong tracker; roadmap trên bao gồm phần việc có thể đã được làm ở giai đoạn 03–05. Review repo để loại duplicate, re-estimate và ưu tiên headless/benchmark core. Không xem 57–93h là deadline cam kết.

### 15.2. Four-week relative schedule

| Milestone | Week 1 | Week 2 | Week 3 | Week 4 |
|---|:---:|:---:|:---:|:---:|
| M00 architecture | X | | | |
| M01 firmware | X | | | |
| M02 serial | X | X | | |
| M03 replay | X | X | | |
| M04 buffer | X | X | | |
| M05 processing | | X | | |
| M06 inference | | X | | |
| M07 integration | | X | X | |
| M08 metrics | | | X | |
| M09 GUI | | | X | |
| M10 reliability | | | X | X |
| M11 benchmark | | | | X |

Week 1 gate: contracts + acquisition/replay interfaces. Week 2: offline parity + model compatibility. Week 3: headless and GUI/recording. Week 4: recovery and evidence. Schedule tương đối, không thay deadline 12 tuần hiện tại; T20 tuần 8–9, T21 tuần 9–10, G6 tuần 10. Nếu thiếu thời gian, cắt optional ONNX/DL/advanced UI trước; giữ integrity, replay, baseline, benchmark, safety.

## 16. Codex instructions

### 16.1. Master AGENTS.md candidate

Copy and adapt only after inspecting existing `AGENTS.md`; do not overwrite working project rules without review.

```markdown
# sEMG Hand Gesture Recognition — Engineering Instructions

## Objective
Build a modular, reproducible, reliable soft real-time sEMG recognition
system using Arduino UNO R3 and Raspberry Pi 4.

## Mandatory rules
1. Read project context, research decisions, experiment protocol, current
   architecture and existing repository before editing.
2. Implement only the assigned milestone; reuse existing modules.
3. Preserve interface compatibility; justify and review breaking changes.
4. Use modular Python and Arduino C/C++; avoid machine-specific paths/ports.
5. Validate configs, data contracts, model bundles and dependency versions.
6. Keep acquisition independent of GUI, inference and disk I/O.
7. Use bounded queues and fixed-size buffers; explicit overflow policies.
8. Detect invalid packets, missing samples, timestamp wraps, resets and
   disconnections. Never silently discard research data.
9. Preserve raw samples and record quality events and provenance.
10. Ensure training-serving equivalence; no fit on held-out/live data
    unless an approved calibration protocol permits it.
11. Support replay and automated tests; distinguish synthetic fixtures,
    replay, bench data and real human measurements.
12. Never fabricate results or claim hardware tests passed without evidence.
13. Do not perform human-connected tests before applicable safety/ethics approval.
14. Do not add unnecessary dependencies or unrelated architecture changes.
15. Provide reproducible commands, changed files, tests and known limitations.

## Milestone workflow
Inspect -> short plan -> scoped implementation -> tests -> review error handling
-> documentation -> completion report. Stop after assigned scope.

## Completion report
Milestone ID; summary; created/modified files; decisions; commands; actual test
results; hardware verification status; blockers; limitations; acceptance checklist.
Use Not Run for unavailable tests. Verified requires reviewed evidence.
```

### 16.2. Reusable milestone prompt

```text
You are a Senior Embedded AI Engineer and Python Software Architect.
Project: sEMG Hand Gesture Recognition (Arduino UNO R3 + Raspberry Pi 4).
Implement milestone [MILESTONE_ID] — [MILESTONE_NAME].

Before implementation, read AGENTS.md, PROJECT_CONTEXT.md,
RESEARCH_DECISIONS.md, EXPERIMENT_PROTOCOL.md, the deployment architecture
and existing repository. Identify reusable modules, dependencies and open decisions.

Scope:
[INSERT SCOPE FROM SECTION 14]
Deliverables:
[INSERT DELIVERABLES]
Acceptance criteria:
[INSERT ACCEPTANCE CHECKLIST]

Constraints:
- No unrelated milestones or unapproved contract changes.
- No hardcoded machine paths; use config and validated contracts.
- Bounded queues/buffers, explicit exceptions and structured logging.
- Preserve serial/replay compatibility and raw data integrity.
- Add and run unit/integration tests where available.
- Do not fabricate measurements or claim unavailable hardware tests passed.
- Respect safety/ethics gate; no human-connected testing without approval.

First provide a short implementation plan; then implement and test scoped changes.
Report actual results, files, architecture decisions, commands, blockers,
known limitations and acceptance status. Stop after this milestone.
```

### 16.3. First task to submit — M00 only

```text
Implement M00 — Architecture & Project Contracts only.
Use REAL_TIME_sEMG_INFERENCE_ON_RASPBERRY_PI.md as a proposed design,
not as evidence that parameters are already approved.
Inspect existing repository and documents from stages 03–05. Create or update
architecture.md, protocol_v1.md, data_contract.md, model_contract.md,
test_plan.md, base config and AGENTS.md as appropriate. Resolve interface naming
and list conflicts for team review; keep unverified mode/Fs/baud/model as TBD or
proposed. Include binary golden-vector specification, control-message state
machine, sample/epoch semantics, queue policies and acceptance test mapping.
Do not write full firmware, GUI, training pipeline or inference implementation.
Provide a review-ready change summary and list of blocking decisions for M01–M06.
```

### 16.4. Git and review process

Use `main` as reviewed branch; feature branches `feature/m01-firmware`, `feature/m02-serial`, `feature/m03-replay`, `feature/m04-buffer`, `feature/m05-processing`, `feature/m06-inference`, `feature/m07-pipeline`, `feature/m08-monitoring`, `feature/m09-gui`, `feature/m10-reliability`; release candidate/tag after M11. `develop` optional only if useful. One reviewer other than author for each PR. Attach test logs and actual limitations. Avoid committing recordings/PII, untrusted model bundles, machine-specific secrets. Link issue to milestone/Task Tracker ID and decision IDs.

Completion report template:

```markdown
## Milestone completion — MXX
- Status: Proposed / In progress / Software tested / Hardware verified / Blocked
- Scope completed:
- Changed files:
- Decisions / deviations:
- Commands executed:
- Tests: pass / fail / skip / not run (actual counts)
- Hardware evidence and run IDs:
- Acceptance criteria status and evidence paths:
- Known limitations / unresolved blockers:
- Reviewer / date:
- Next eligible milestone:
```

## 17. Demonstration checklist

### Hardware & safety

- [ ] Inventory and sensor/shield revisions verified.
- [ ] Safety/ethics approval documented for any human-connected demo; otherwise replay/bench only.
- [ ] Three-channel mapping and firmware version correct.
- [ ] Power, isolation, USB, peripherals and cooling checked.
- [ ] Electrode/placement protocol and quality checks followed if applicable.

### Software readiness

- [ ] Clean Pi install reproduced; Python/runtime versions locked.
- [ ] Trusted model bundle and hashes valid; config compatible.
- [ ] Serial handshake and actual Fs verified.
- [ ] Unit/integration/replay tests pass or unresolved issues disclosed.
- [ ] Replay mode works without hardware; real recording provenance retained.

### Real-time operation

- [ ] Three plots and correct channel labels; measured units/time axis.
- [ ] Current prediction and Unknown/Invalid/Disconnected states correct.
- [ ] Confidence only if meaningful; no stale label.
- [ ] Start/Stop, record, save and status indicators functional.
- [ ] CPU/RAM/latency and loss counters display actual values or N/A.

### Reliability and evidence

- [ ] Disconnect/reconnect and epoch reset tested on bench.
- [ ] Continuous operation test complete; no unresolved critical error.
- [ ] Graceful shutdown and incomplete-run recovery tested.
- [ ] Benchmark logs, actual tables/plots, manifests and reviewers available.
- [ ] Release tag, README, demo guide and known limitations complete.
- [ ] Backup prerecorded demo or valid replay available and labeled.
- [ ] No synthetic test result misrepresented as live or biological result.

### Backup plan

| Plan | Use when | Disclosure |
|---|---|---|
| A – Live inference | Approved safe human configuration and reliable system | Actual live source |
| B – Real-time replay | Hardware fault or human demo not approved; valid recording available | Clearly say REPLAY |
| C – Recorded demonstration | Application/Pi unavailable | Clearly say prerecorded |
| D – Architecture + verified benchmark | No valid live/replay evidence | Present only evidence actually obtained |

## 18. Deliverable register và quality gates

| ID | User-required deliverable | Design reference | Implementation milestone |
|---|---|---|---|
| D06-01 | Full System Architecture | §1 | M00 |
| D06-02 | Communication Protocol | §2 | M00–M02 |
| D06-03 | Raspberry Pi Software Architecture | §3 | M00 |
| D06-04 | Real-Time Pipeline Design | §5 | M04–M07 |
| D06-05 | Model Deployment Strategy | §6–7 | M06 |
| D06-06 | Circular Buffer Design | §4 | M04 |
| D06-07 | GUI Design Specification | §9 | M09 |
| D06-08 | Performance Benchmark Protocol | §8, §11 | M08/M11 |
| D06-09 | Reliability Test Plan | §10, §11G | M10 |
| D06-10 | Installation Instructions | §12 | M00/M11 |
| D06-11 | Automated Test Plan | §13 | M01–M11 |
| D06-12 | Demonstration Checklist | §17 | M11 |
| D06-13 | Task Breakdown for Two Members | §14–15 | M00 |

All 13 are covered at specification level here, not completed software/hardware deliverables. The following quality gates are local PROMPT 06 sub-gates, not replacements for project gates.

| Gate | Requirements | Evidence | Status |
|---|---|---|---|
| RT-G0 | Contracts reviewed, safety status explicit | M00 docs, D08 status | Pending |
| RT-G1 | Acquisition/replay integrity | Golden vectors, bench/decoder logs | Pending |
| RT-G2 | Offline/online parity and model compatibility | Experiment A, bundle | Pending |
| RT-G3 | Headless end-to-end MVP | M07 test logs, run manifests | Pending |
| RT-G4 | Recording, GUI, recovery | M08–M10 reports | Pending |
| RT-G5 | Verified performance on Pi, reproducible release | M11 benchmark logs, second-member reproduction | Pending |

Map T20 to M00–M07 and relevant model export/recording, T21 to M08–M11; reuse earlier work T16/T17, hardware stages. G6 in TASK_TRACKER requires T21 evidence (Pi benchmark + recovery logs). No gate is approved by this document alone.

## 19. Decisions, risks, blockers

### 19.1. Proposed extensions of D09

| ID | Candidate decision | Required evidence |
|---|---|---|
| D09.01 | Arduino acquisition, Pi inference | Interface/bench validation |
| D09.02 | USB Serial | Safety review, port validation |
| D09.03 | CSV debug, binary v1 production candidate | Throughput and parser tests |
| D09.04 | 500 Hz/channel, 250k baud candidate | B benchmark and ADC timing |
| D09.05 | Fixed-size NumPy ring, 10 s | Unit/stress tests |
| D09.06 | Window 200 ms, hop 50 ms candidate | PROMPT 05 validation, latency |
| D09.07 | scikit-learn baseline | Model bundle and parity |
| D09.08 | ONNX optional | Conversion parity and actual improvement |
| D09.09 | Majority vote 3 candidate | Transition experiment F |
| D09.10 | PyQtGraph + Qt | Dependency and GUI benchmark |
| D09.11 | Mandatory replay | Replay and correctness tests |
| D09.12 | Separate acquisition, processing, gesture latency | Valid measurement clocks |
| D09.13 | Bounded queues and fault recovery | Fault tests |
| D09.14 | Actual Pi hardware benchmark | Run registry/evidence |
| D09.15 | Headless before GUI | M07 pass |

All Proposed. Review alternatives, record rationale, approver/date, evidence and protocol impact in RESEARCH_DECISIONS after agreement. D02/D03/D04/D08 remain Pending/Proposed as existing documents; no automatic decision lock. Additional detailed control-message IDs/layout, metadata, queue capacities, test IDs, timeouts and local quality gates in this file are design suggestions made without prior approval; M00 must reconcile and freeze them.

### 19.2. Risk register

| Risk | Impact | Mitigation / owner candidate |
|---|---|---|
| Unapproved human-connected electrical setup | Critical | Gate 0 review, no human tests; A+B/GVHD |
| Output mode / sample rate mismatch | High | Exact hardware mode + model validation; A+B |
| ADC skew / throughput insufficient | High | Bench measurements and alternative settings; A |
| Training–serving skew | Critical | Shared causal preprocessing + golden parity; B |
| Data loss/corruption | High | CRC, sequence, counters, bounded buffers; A+B |
| Inference lag/stale labels | High | Queue policy, deadline metrics, lightweight baseline; A+B |
| ARM64 package incompatibility | Medium | OS/ABI check, lock + headless fallback; A |
| Detached sensor not detectable from ADC | High | QC validation and operator inspection; A+B |
| Disk full or crash | High | Incomplete manifest, batch writer, recovery; B |
| GUI blocks pipeline | Medium | Worker separation, GUI benchmark; A |
| Thermal throttling | Medium | Temperature/clock/voltage logs; A |
| Data privacy / consent | High | Pseudonymization, controlled access, retention; A+B |
| Codex scope creep / duplicated modules | High | AGENTS.md, PR review, M00 contracts; A+B |
| Timeline 24h allocation insufficient | High | Reuse stage 03–05, core first, re-estimate; A+B |
| Novelty/accuracy overclaim | High | Evidence, held-out metrics, literature review; A+B/GVHD |

### 19.3. Outstanding blockers and decisions to verify

- [ ] Exact hardware revisions, wiring, signal mode and safety/ethics approvals.
- [ ] Actual Fs, ADC skew/reference, baud compatibility, anti-aliasing if RAW.
- [ ] Finalized gesture set, placement, trial/session structure, approved dataset/split.
- [ ] Current source code and PROMPT 03–05 detailed artifacts not inspected for this file.
- [ ] Trained model bundle, feature schema, causal preprocessing compatibility, golden inputs.
- [ ] Real recording with manifest for replay; no actual Pi/Arduino benchmark logs supplied.
- [ ] Raspberry Pi OS/Python/ARM64 package install verified on hardware.
- [ ] Deadline and skills/time of both members; reconcile roadmap with tracker.
- [ ] Review and lock engineering targets before final benchmark; onset reference feasibility.

Do not write proposed numbers into RESULTS_LOG as results. No hardware/software tests were executed for this design document. No source repository was accessed or modified. No original project files were modified. The only generated deliverable is this Markdown design specification.

## 20. Tài liệu tham khảo và kết luận

### 20.1. Technical references

Danh sách tài liệu kỹ thuật chính thức kế thừa từ phân tích PROMPT 06; dùng để xác minh revision, API và version tại M00/M01/M06. Không phải bibliography của literature review, không khẳng định đã kiểm tra wheel/version hiện tại trong lượt tạo file này.

| ID | Reference | URL / application |
|---|---|---|
| R01 | Arduino UNO Rev3 specifications | https://store.arduino.cc/products/arduino-uno-rev3 — board limits |
| R02 | MyoWare technical specifications | https://myoware.com/ — exact sensor/shield revision and signal mode |
| R03 | SparkFun MyoWare 2.0 ecosystem guide | https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all — safety and connection guidance |
| R04 | Raspberry Pi OS documentation | https://www.raspberrypi.com/documentation/computers/os.html — OS and Python environment |
| R05 | pySerial API | https://pyserial.readthedocs.io/en/latest/pyserial_api.html — serial timeout and transport |
| R06 | SciPy sosfilt | https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.sosfilt.html — causal filter state |
| R07 | scikit-learn model persistence | https://scikit-learn.org/stable/model_persistence.html — serialization security and versions |
| R08 | ONNX Runtime Python | https://onnxruntime.ai/docs/get-started/with-python.html — runtime installation and inference |
| R09 | Google AI Edge LiteRT | https://developers.google.com/edge/litert/overview — lightweight inference |
| R10 | PyTorch installation | https://pytorch.org/get-started/locally/ — supported runtime/platform |
| R11 | PyQtGraph PlotDataItem | https://pyqtgraph.readthedocs.io/en/latest/api_reference/graphicsItems/plotdataitem.html — plotting/downsampling |

Các nguồn nội bộ được liệt kê §0.2. Khi dùng trong luận văn/bài báo, bổ sung ngày truy cập, version, datasheet revision và citation style IEEE theo hướng dẫn trường. Chỉ trích dẫn thông tin nguồn thực sự hỗ trợ; không dùng tài liệu API để chứng minh accuracy/latency chưa đo.

### 20.2. Recommended implementation levels

| Level | Scope | Priority |
|---|---|---|
| 1 – Functional MVP | Arduino + serial + replay + causal preprocessing + sklearn + CLI | Mandatory |
| 2 – Research-grade prototype | GUI + logging + metrics + reliability + actual Pi benchmark | Mandatory for final research/demo |
| 3 – Advanced Edge AI | ONNX optimization, quantization, deep learning, advanced smoothing | Optional, only justified by evidence |

Initial candidate: ENV 500 Hz/channel, 250k 8N1, 23-byte binary frame, 10 s fixed ring, 200 ms window, 50 ms hop, sklearn batch1, vote3, PyQtGraph + Qt, CSV/JSONL manifests, psutil and monotonic timings. All subject to hardware/model validation. If PROMPT 03–05 locked another compatible configuration, use that rather than treating these defaults as mandatory.

### 20.3. Definition of success

1. **Correctness:** valid online prediction matches reference offline pipeline; no cross-gap windows, no training-serving skew.
2. **Soft real-time performance:** approved sampling/latency/resource targets evaluated on actual Pi with distributions and deadline counts.
3. **Reliability:** invalid input, loss, overflow, disconnection and crash handled explicitly; raw evidence preserved.
4. **Reproducibility:** second member can reproduce setup, replay, tests and benchmark with versioned artifacts.
5. **Scientific evidence:** conclusions about low-channel edge feasibility supported by actual data and appropriate scope; no invented results, no unverified generalization.

### 20.4. Next actions (before code)

- Both members review this design and reconcile with actual stages 03–05 artifacts and repository.
- Start Codex M00 using §16.3. Freeze architecture/interface contracts, list unresolved choices, and map work to T20/T21.
- In parallel, prepare safe bench validation and approved model/replay contracts. Do not start human-connected tests before Gate 0.
- Proceed M01/M02/M03/M04, then M05–M07. Headless parity first; M08/M09/M10/M11 after functional integration.
- After evidence review, update RESEARCH_DECISIONS, EXPERIMENT_PROTOCOL if necessary, RESULTS_LOG and TASK_TRACKER through agreed versioned changes.

### 20.5. Gợi ý model / thinking effort

| Work | Suggested tool / effort |
|---|---|
| Architecture and reliability review | GPT-6.2 Extra High if available |
| Protocol and benchmark analysis | GPT-6.2 High |
| Milestone implementation and tests | Codex |
| Debugging | Codex or GPT-6.2 High |
| Documentation | GPT-6.2 Medium |

Availability depends on plan. No model or code agent substitutes actual hardware validation, peer review or safety approval.

**Kết luận:** ưu tiên một hệ thống ba kênh nhỏ, có thể tái lập và benchmark minh bạch. Giá trị của PROMPT 06 không nằm ở việc dùng framework phức tạp nhất hay tạo GUI đẹp nhất, mà ở việc chứng minh tính nhất quán, hiệu năng và độ tin cậy của pipeline trên thiết bị Edge AI thật. Đây là cầu nối từ PROMPT 05 sang PROMPT 07 — Scientific Paper Writing.

---

**Document status:** Draft / Proposed | Reviewers: A, B, GVHD (TBD) | Approval date: TBD | Actual measurements: none provided.
