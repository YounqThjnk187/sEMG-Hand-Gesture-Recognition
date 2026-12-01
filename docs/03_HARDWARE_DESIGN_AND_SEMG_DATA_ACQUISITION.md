# HARDWARE DESIGN & sEMG DATA ACQUISITION

> **PROMPT 03 — sEMG Hand Gesture Recognition – Graduation Thesis**  
> Version: **v0.2** | Ngày: **01/12/2026** | Owner đề xuất: Member A + Member B  
> Trạng thái: **Design proposed — Bench validation pending — Human acquisition blocked**  
> Phạm vi: thiết kế kỹ thuật, triển khai acquisition pipeline, kế hoạch kiểm chứng và chuẩn hóa dataset. Không phải chứng nhận an toàn thiết bị y tế hay báo cáo kết quả thực nghiệm.

## Mục lục

1. [Executive summary và phạm vi](#1-executive-summary-và-phạm-vi)
2. [A. Hardware Compatibility Matrix](#2-a-hardware-compatibility-matrix)
3. [B. System Block Diagram](#3-b-system-block-diagram)
4. [C. Wiring Plan](#4-c-wiring-plan)
5. [D. Power and Safety Checklist](#5-d-power-and-safety-checklist)
6. [Signal selection](#6-signal-selection)
7. [E. Sampling Strategy](#7-e-sampling-strategy)
8. [F. Arduino Firmware Architecture](#8-f-arduino-firmware-architecture)
9. [G. Python Acquisition Architecture](#9-g-python-acquisition-architecture)
10. [H. CSV Schema and Dataset Engineering](#10-h-csv-schema-and-dataset-engineering)
11. [I. Hardware Validation Test Cases](#11-i-hardware-validation-test-cases)
12. [J. Acceptance Criteria](#12-j-acceptance-criteria)
13. [K. Troubleshooting Guide](#13-k-troubleshooting-guide)
14. [L. Work Breakdown Structure](#14-l-work-breakdown-structure)
15. [Research integration và stage gates](#15-research-integration-và-stage-gates)
16. [References và evidence register](#16-references-và-evidence-register)
17. [Appendices — biểu mẫu và checklist](#17-appendices--biểu-mẫu-và-checklist)

---

## 1. Executive summary và phạm vi

### 1.1. Mục tiêu

Xây dựng acquisition subsystem ba kênh với MyoWare 2.0, Arduino UNO R3 và Raspberry Pi 4 Model B; lưu dữ liệu gốc kèm sequence, timestamp, metadata, QC và evidence để phục vụ nghiên cứu low-channel sEMG, channel ablation, SVM/Random Forest/CNN và edge deployment. Mục tiêu không phải chỉ thu được waveform hoặc đạt accuracy cao trong demo mà phải chứng minh được dữ liệu có nguồn gốc, chất lượng và khả năng tái lập.

### 1.2. Tài liệu dự án làm cơ sở

| Tài liệu | Vai trò | Trạng thái hiện tại |
|---|---|---|
| `PROJECT_CONTEXT.md` v1.0 | Inventory, phạm vi, ràng buộc, kiến trúc ứng viên | Draft |
| `RESEARCH_DECISIONS.md` v1.0 | D01–D09, RQ/hypotheses, đánh giá | Draft, chưa phê duyệt |
| `EXPERIMENT_PROTOCOL.md` v1.0 | Safety gate, acquisition schema, QC và split | Draft, chưa được phép dùng để đo người |
| `RESULTS_LOG.md` v1.0 | Registry, hardware validation log | Chưa có kết quả thực nghiệm |
| `TASK_TRACKER.xlsx` | Quản lý tiến độ và nghiệm thu | Không sửa trực tiếp trong tài liệu này |

Không suy diễn dữ liệu từ tài liệu design là kết quả thực nghiệm. Nội dung chính kế thừa PROMPT 03, có bổ sung làm rõ mâu thuẫn tài liệu TRS, cách kiểm chứng và ví dụ mã Python. Không thay đổi năm file chung.

### 1.3. Quy ước evidence và trạng thái

- **DOC-VERIFIED:** được tài liệu hãng hỗ trợ; không đồng nghĩa board vật lý đúng revision hoặc đã đo đạt.
- **DERIVED:** tính toán từ thông số danh định và giả định nêu rõ.
- **PROPOSED:** lựa chọn kỹ thuật/tiêu chí do tài liệu này đề xuất; chờ nhóm duyệt.
- **PENDING:** chưa có bằng chứng cần thiết.
- **CONFLICT:** nguồn tài liệu mâu thuẫn; không dùng để đấu dây rời trước khi giải quyết.
- **BLOCKED:** chưa được thực hiện công việc phụ thuộc cho đến khi qua gate.
- **MEASURED / VERIFIED RUN:** chỉ dùng khi có raw evidence, protocol, người chạy và người review.

### 1.4. Configuration baseline

| Parameter | ENV-01 (bring-up) | RAW-01 (research candidate) |
|---|---|---|
| Channels | 3 (A0, A1, A2) | 3 (A0, A1, A2) |
| Supply / reference | 5 V danh định trên bench; đo thực | Tương tự, cần đánh giá lại |
| Signal | ENV | RAW |
| Target rate/channel | 200 Hz | 2,000 Hz |
| UART | 250,000 baud, 8N1 | 500,000 baud, 8N1 |
| Transport | ASCII | Binary COBS + CRC-16 (thiết kế) |
| Scheduler | `micros()` deadline | Timer-driven / ADC state machine (thiết kế) |
| Host | Raspberry Pi 4, Python | Raspberry Pi 4, Python |
| Status | Proposed, starter code | Proposed, chưa triển khai |

**Quyết định đề xuất:** ENV để bring-up; ưu tiên RAW nếu vượt qua kiểm tra ADC, bandwidth, anti-aliasing, noise và timing. Không khóa signal mode cho main study khi chưa có pilot và review. Không thu dữ liệu trên người trước safety/ethics approval.

## 2. A. Hardware Compatibility Matrix

### 2.1. Inventory và kiểm tra vật lý

| ID | Thiết bị | SL | Chức năng | Evidence còn thiếu |
|---|---|---:|---|---|
| S01–S03 | MyoWare 2.0 Muscle Sensor | 3 | Analog sEMG conditioning | PCB revision, gain setting, tình trạng snap |
| LS01–LS03 | MyoWare 2.0 Link Shield | 3 | Nguồn, chọn output, TRS | Jumper, switch, pogo pin |
| AS01 | MyoWare 2.0 Arduino Shield | 1 | Sáu đường analog và phân phối nguồn | PWR jumper, mapping |
| C01–C03 | 3.5 mm male–male TRS | 3 | Ba conductor | Continuity, không chập, strain relief |
| MCU01 | Arduino UNO R3 | 1 | ADC, scheduler, serial | Chính hãng/clone, USB bridge, firmware core |
| HOST01 | Raspberry Pi 4 Model B 8 GB | 1 | USB host, acquisition, ML | OS, storage, PSU, USB stability |
| E01–E30 | Điện cực | 30 | Skin interface | Type, lot, expiry, snap compatibility |
| TBD | USB isolator / isolated supply | 0 xác nhận | Rào cách ly ứng viên | Model, dòng rò, tải, hồ sơ an toàn |

### 2.2. MyoWare technical characteristics [R01–R04]

| Parameter | Giá trị danh định / đặc điểm | Status |
|---|---|---|
| Muscle Sensor supply | Min 2.27 V; typ. 3.3 V hoặc 5 V; max 5.47 V | DOC-VERIFIED; không coi max là mức đặt nguồn |
| RAW / RECT gain | 200× danh định | DOC-VERIFIED |
| ENV gain | Thay đổi bằng potentiometer; tầng gain bổ sung | DOC-VERIFIED |
| High-pass cutoff | 20.8 Hz | DOC-VERIFIED |
| Low-pass cutoff | 498.4 Hz | DOC-VERIFIED |
| Envelope cutoff | 3.6 Hz | DOC-VERIFIED |
| Rectification | Full-wave | DOC-VERIFIED |
| RAW bias | Khoảng VIN/2 so với GND mặc định | DOC-VERIFIED |
| Output swing | Phụ thuộc nguồn, mode, tải, analog clipping; ENV danh định trong miền nguồn | PENDING đo biên độ thực |
| Sampling rate nội tại | Không có; sensor analog | DOC-VERIFIED |
| Link Shield | Chọn một trong ba mode; ENV mặc định; power switch | DOC-VERIFIED |
| Arduino Shield | Sáu jack, A0–A5, Uno R3 footprint, PWR 3.3/5 V | DOC-VERIFIED |
| Link/Arduino TRS pin names | Nguồn +Vs trên Ring; Tip/Sleeve mâu thuẫn giữa tài liệu (mục 4) | CONFLICT |
| Three-channel acquisition | Ba sensor trên ba ADC inputs | DOC-VERIFIED về chức năng; bench PENDING |
| Simultaneous sampling | UNO dùng một ADC multiplexed | Limitation |

Ghi chú: thông số filter lấy từ tài liệu hãng; mô tả số tầng lọc giữa trang Technical Specifications và Advanced Guide chưa hoàn toàn đồng nhất, không tự suy ra attenuation chính xác từ cutoff. Kiểm tra schematic đúng revision và sweep thực tế. Không lấy thông số CMRR của riêng linh kiện làm CMRR của hệ thống hoàn chỉnh.

### 2.3. Analog conditioning và ý nghĩa RAW

```mermaid
flowchart TD
    A[MID END REF electrodes] --> B[Differential amplification and analog filtering]
    B --> C[RAW output with DC bias]
    B --> D[Full-wave rectification]
    D --> E[RECT output]
    D --> F[Envelope detection LPF 3.6 Hz nominal]
    F --> G[Adjustable ENV gain]
    G --> H[ENV output]
```

Sơ đồ chức năng, không phải schematic. RAW của MyoWare là tín hiệu **đã được khuếch đại và lọc analog**, không phải điện thế sinh học chưa qua xử lý. Với nguồn và tham chiếu 5 V, bias lý tưởng khoảng 2.5 V (~512 ADC counts). Đo offset, output swing và gain từng sensor trên bench; không suy ra biên độ EMG ở da chỉ từ ADC counts nếu chưa hiệu chuẩn hệ thống.

### 2.4. Arduino UNO và Raspberry Pi [R07–R12]

| Interface | UNO R3 | Raspberry Pi 4 | Kết luận |
|---|---|---|---|
| CPU / board | ATmega328P, 16 MHz danh định | Linux SBC | Phân vai MCU / host |
| ADC | 10-bit, 6 analog inputs | Không có ADC analog tích hợp dùng như UNO | UNO thu nhận |
| Digital range | 0–1023 ADC counts | Không áp dụng | Lưu integer gốc |
| Logic level | 5 V danh định | GPIO 3.3 V | Không nối UART 5 V trực tiếp |
| USB | USB device / serial bridge | USB host | Dùng USB serial; xác minh bridge và baud |
| Power | USB hoặc nguồn đúng theo board | Khuyến nghị USB-C 5 V, 3 A | Không cấp Pi từ rail UNO |
| Timing | MCU scheduler, `micros()` | OS/USB scheduling không hard real-time | Timestamp lấy trên MCU |

Tương thích chức năng không xác nhận tương thích an toàn điện hoặc độ chính xác analog. Không dùng Arduino `VIN` thô (barrel jack) làm nguồn MyoWare; nhãn VIN trên sensor khác với chân VIN của Arduino.

## 3. B. System Block Diagram

### 3.1. Kiến trúc hệ thống

```mermaid
flowchart TD
    S1[MyoWare S01 + LS01] -->|TRS C01| AS[Arduino Shield A0 A1 A2]
    S2[MyoWare S02 + LS02] -->|TRS C02| AS
    S3[MyoWare S03 + LS03] -->|TRS C03| AS
    AS --> MCU[UNO R3 ADC and sampling scheduler]
    MCU -->|USB serial bench only before approval| PI[Raspberry Pi 4]
    PI --> P[Parser and validation]
    P --> W[CSV and metadata]
    P --> Q[Quality control]
    P --> V[Live visualization]
    W --> ML[Offline training / future inference]
```

Sơ đồ plain text để đọc cả khi Markdown renderer không hỗ trợ Mermaid:

```text
S01 + LS01 -- TRS C01 --> A0 --+
S02 + LS02 -- TRS C02 --> A1 --+--> Arduino UNO --> USB Serial --> Pi 4
S03 + LS03 -- TRS C03 --> A2 --+                                  |
                                                   Parser / QC / Storage / UI
```

### 3.2. Responsibility boundaries

| Component | Responsibility | Không đảm nhiệm |
|---|---|---|
| Sensor | Analog amplification/filtering | Timestamp, số hóa |
| Link Shield | Chọn mode, dẫn nguồn/tín hiệu | ADC, giao thức digital |
| Arduino Shield | Route tín hiệu và nguồn | Lấy mẫu đồng thời |
| UNO | ADC schedule, timestamp, sequence, framing, drop counters | ML training |
| USB serial | Transport | Clock synchronization chính xác |
| Pi | Parse, validate, store, visualize, QC | Điều khiển thời gian từng conversion |
| ML pipeline | Feature/label/model/evaluation | Sửa dữ liệu raw một cách âm thầm |

Các trạng thái lỗi phải đi vào logs/metadata, không tự chèn sample giả hoặc bỏ qua session reset. Khi mất kết nối, đóng segment hiện tại và đánh dấu incomplete; reconnect tạo segment mới, không nối chuỗi timestamp hai boot như một session liên tục.

## 4. C. Wiring Plan

> **BENCH ONLY**: không gắn điện cực lên người trong tất cả bước đấu nối, đo điện, continuity, scope và fault injection. Wiring dưới đây là kế hoạch theo model được công bố, chưa phải wiring as-built đã nghiệm thu.

### 4.1. TRS — phát hiện mâu thuẫn tài liệu cần xử lý

Trong [R01], hãng Advancer Technologies mô tả Link/Arduino Shield như sau:

| Conductor | Link/Arduino theo R01 | Cable Shield theo R01 |
|---|---|---|
| Tip | GND | MID |
| Ring | +Vs | END |
| Sleeve | Sensor Output | REF |

Tuy nhiên hướng dẫn SparkFun Link/Arduino Shield [R05–R06] và bản sao hướng dẫn trên DigiKey [R13] có bảng ghi GND ở Sleeve. Do đó thông tin Tip/Sleeve **không được coi là pinout đã xác minh tuyệt đối cho PCB hiện có**. Đây là điểm làm rõ so với phân tích PROMPT 03 trước đó. Không dùng TRS breakout, không tự đấu Tip/Sleeve dựa trên màu dây; ưu tiên dây TRS thẳng với cặp shield tương thích sau kiểm tra.

- Chụp nhãn và revision của từng board; tải schematic chính xác từ trang product/resources.
- Khi chưa cấp điện, dùng test plug/breakout chỉ cho mục đích đo continuity để xác định conductor nối với net GND, net nguồn và net analog theo schematic; lưu kết quả. Với Link Shield cần xét trạng thái power switch và selector, không suy diễn từ phép đo điện trở qua mạch active.
- Kiểm tra cable Tip–Tip, Ring–Ring, Sleeve–Sleeve và không short giữa chúng. Không dùng TS/TRRS, splitter audio hoặc cáp có wiring khác.
- Đối chiếu continuity cả hai đầu shield. Nếu tài liệu và board không khớp hoặc chưa xác định net, **dừng cấp nguồn**, liên hệ hãng/người phụ trách lab.
- Tuyệt đối không nối Link Shield/Arduino Shield vào **Cable Shield** (jack điện cực). Hai loại jack giống hình thức nhưng khác chức năng; hãng cảnh báo không cắm chéo [R04].

### 4.2. Channel mapping ứng viên

| Sensor | Link | Cable | Port in trên Arduino Shield | ADC | Dataset field |
|---|---|---|---|---|---|
| S01 | LS01 | C01 | A0 | A0 | ch1_adc |
| S02 | LS02 | C02 | A1 | A1 | ch2_adc |
| S03 | LS03 | C03 | A2 | A2 | ch3_adc |

Mapping theo nhãn port, cần kiểm tra từng kênh bằng tín hiệu bench đã biết. Không gán tên cơ cố định trước PROMPT 04 (sensor placement D04).

### 4.3. Bench assembly SOP

1. Ngắt tất cả nguồn, rút USB, tháo điện cực khỏi người (nếu đã có cấu hình khác).
2. Kiểm kê đúng MyoWare 2.0 Muscle Sensor, Link Shield và Arduino Shield. Kiểm tra hư hỏng, cong chân, solder bridge, tiếp xúc snap/pogo.
3. Xác định PWR jumper của Arduino Shield; mặc định thiết kế 5 V [R04–R06]. Không nối tắt hai rail 3.3/5 V. Không thay jumper REF/GND khi chưa có schematic và đánh giá.
4. Xác minh mapping conductor theo mục 4.1; kiểm tra không chập nguồn/GND.
5. Lắp Arduino Shield lên UNO đúng chiều; lắp Link Shield vào sensor tương ứng. Chọn ENV, giữ jumper GND mặc định đã xác minh, tắt switch trước khi nối.
6. Dùng đúng cable đã kiểm tra, cắm đầy đủ vào port A0; các kênh còn lại kiểm tra lần lượt.
7. Cấp nguồn bench (không có người), đo rail và dòng tải; kiểm tra VIN–GND của sensor, ADC reference và trạng thái nguồn. Không lấy giới hạn tuyệt đối 5.47 V làm mục tiêu.
8. Kiểm tra output ở trạng thái bench và bằng simulator phù hợp; disconnected electrode có thể floating, không phải baseline sinh học.
9. Tắt nguồn rồi lặp với A1, A2; cuối cùng kiểm tra ba sensor cùng tải. Lưu bảng điện áp, dòng tải, ảnh wiring, log và pass/fail.
10. Chỉ đổi mode RAW/RECT/ENV hoặc cắm/rút TRS khi không cấp nguồn. Cố định cable và enclosure để giảm strain.

### 4.4. Electrical limits và calibration

- Với `analogReference(DEFAULT)`, reference nominal là AVcc. Sensor output phải nằm trong input range hợp lệ của ADC và không vượt rail của MCU. Kiểm tra thực đo, kể cả startup/transient.
- Không nối nguồn tín hiệu bench vào đường output sensor đang drive; tách sensor trước khi inject vào ADC. Dùng nguồn thử giới hạn biên độ và đúng reference, dưới giám sát lab.
- Đo current budget từng sensor, ba sensor, Arduino/USB bridge và isolator nếu có; kiểm tra voltage drop khi tải cao. Chưa có dòng tiêu thụ đo thật, không giả định isolator đủ công suất.
- Calibration ứng viên: mức DC khoảng 10/25/50/75/90% Vref; ghi voltage DMM và mean/std ADC từng kênh. Fit gain/offset chỉ cho derived data; giữ raw ADC counts. Không đưa điện áp ngoài giới hạn vào ADC.

## 5. D. Power and Safety Checklist

### 5.1. Safety policy

Quick Start Guide [R03] yêu cầu cách ly USB đối với desktop, và nếu laptop không có isolator thì phải ngắt dây điện lưới. Raspberry Pi dùng adapter không được xem như laptop chạy pin. Không áp dụng câu quảng cáo về cách ly như bảo chứng cho cấu hình ba sensor thực tế. Nhiều reference electrode và đường GND chung có thể tạo đường dẫn cần thẩm định.

```mermaid
flowchart LR
    subgraph BODY[Body-side domain - pending approval]
      S[3 sensors] --> U[UNO and shield]
      BP[Evaluated isolated power] --> U
    end
    subgraph HOST[Host-side domain]
      P[Pi 4] --- PS[Pi power supply]
      P --- D[Display and peripherals]
    end
    U --> I[Evaluated isolation barrier]
    I --> P
```

Đây là kiến trúc phân vùng cần người có chuyên môn review; không phải hướng dẫn tự chế bộ cách ly hoặc xác nhận đạt IEC. Không bắc cầu GND, USB shield, scope ground, charger hoặc peripheral qua rào cách ly. Một USB isolator thương mại không mặc định đạt mức bảo vệ bệnh nhân. Nguồn pin cũng không tự chứng minh an toàn (dòng lỗi, charging path, các thiết bị khác, nhiều điện cực).

| Power option | Bench (không người) | Human use |
|---|---|---|
| Pi adapter + USB trực tiếp | Có thể sau kiểm tra điện | BLOCKED |
| Pi adapter + USB isolator | Test được | Chờ review barrier, power, leakage và đường dẫn |
| Battery-only, không dây nối lưới | Test được | Chờ review toàn cấu hình |
| Body-side battery + wireless | Kiến trúc thay thế cần thêm HW | Chờ review; không sạc khi gắn người |

Không tuyên bố tuân thủ IEC 60601-1 hoặc tiêu chuẩn tương tự nếu không có đánh giá thích hợp. Người phụ trách an toàn xác định yêu cầu và phương pháp đo dòng rò/fault conditions; không tự thử lỗi điện trên người.

### 5.2. Checklist trước mỗi phiên

**Electrical safety**

- [ ] Board revision, wiring, power domains, REF/GND và PWR jumper được xác nhận.
- [ ] Có approval bằng văn bản của người phụ trách phù hợp cho cấu hình thực tế.
- [ ] Giải pháp cách ly, dòng rò, dòng tải, fault path và toàn bộ phụ kiện được đánh giá.
- [ ] Không có đường dẫn ngoài dự kiến qua USB, Ethernet, HDMI, dock, charger, scope hoặc bench supply.
- [ ] Không sạc pin khi đang kết nối người; không debug điện bằng thiết bị nối đất lưới khi gắn người.
- [ ] Vỏ bảo vệ, dây cố định, không conductor lộ ra ngoài vùng electrode contact; không có nóng bất thường.
- [ ] Có phương án dừng đo, người quan sát và quy trình xử lý sự cố.

**Participant / hygiene / ethics**

- [ ] Yêu cầu nhà trường/hội đồng đạo đức đã được xác định và đáp ứng; consent tự nguyện, quyền rút lui.
- [ ] Không đo vùng da tổn thương, viêm, kích ứng; sàng lọc thiết bị điện tử cấy ghép và tình trạng liên quan theo protocol đã duyệt; không đo nếu chưa được đánh giá phù hợp.
- [ ] Điện cực đúng snap, còn hạn, bảo quản đúng; không tái sử dụng loại single-use.
- [ ] Làm sạch da theo hướng dẫn hãng/điện cực và để khô; gắn snap lên sensor trước khi đặt lên da để tránh lực ép.
- [ ] Người tham gia hiểu gesture, mức co thoải mái và có thể dừng bất kỳ lúc nào.
- [ ] Gán subject ID; không ghi thông tin định danh vào sample data.

**Stop rules**

- [ ] Dừng ngay nếu người tham gia đau, tê bất thường, kích ứng, nghi điện giật hoặc khó chịu; dừng nếu nguồn, nhiệt độ, cable, thiết bị bất thường.
- [ ] Ngắt nguồn/tháo theo quy trình an toàn đã duyệt; nếu nghi sự cố điện, không chạm vào phần có thể đang mang điện, xử lý theo quy trình khẩn cấp của lab và tìm hỗ trợ y tế khi cần.
- [ ] Ghi incident, bảo toàn dữ liệu, đánh dấu session invalid/incomplete; không tiếp tục trước khi review lại.
- [ ] Thiết bị chỉ dùng cho nghiên cứu, không chẩn đoán y khoa.

### 5.3. Electrode budget

Ba điện cực MID/END/REF mỗi sensor × 3 sensor = 9 miếng mỗi lượt đặt đầy đủ. Với 30 miếng: tối đa 3 lượt đặt + 3 miếng dư (giả định không hao hụt). Một lượt có thể chứa nhiều trials nếu không tháo electrode và trong thời lượng cho phép; không tương đương 3 participants hoặc 3 sessions mặc định. Cross-session cần đặt lại điện cực mới, nên mua bổ sung sau khi khóa protocol. Công thức dự trù: `9 × tổng lượt đặt ba sensor + số miếng thay thế + dự phòng`. Không giảm REF để tiết kiệm khi chưa thẩm định.

## 6. Signal selection

### 6.1. RAW vs RECT vs ENV

| Tiêu chí | RAW | RECT | ENV |
|---|---|---|---|
| Signal representation | Amplified, filtered, biased | Full-wave rectified | Smoothed amplitude envelope |
| Sign information | Có sau offset removal | Mất | Mất |
| Biến thiên nhanh | Nhiều | Còn, tạo harmonics | Hạn chế |
| Typical acquisition target | 2 kHz/channel ứng viên | 2 kHz/channel hoặc hơn tùy band | 100–200 Hz/channel |
| Analog gain potentiometer | Không ảnh hưởng | Không ảnh hưởng | Có |
| Spectral information of original EMG | Giữ tương đối trong passband | Không tương đương RAW | Không giữ |
| Firmware/transport cost | Cao | Cao | Thấp |
| Prototype feasibility | Cần bench validation | Cần bench validation | Ưu tiên bring-up |
| Research limitation | Anti-alias, ADC resolution, skew | Nonlinear spectral distortion | Smoothing và response delay |

ENV cutoff 3.6 Hz là thông số analog, không phải hard bandwidth; chọn 200 Hz để dư địa đo timing, capture envelope dynamics và QC. Không khẳng định 200 Hz làm ENV có thông tin RAW. RECT không mặc định band-limited 498.4 Hz vì phép chỉnh lưu sinh thêm thành phần tần số.

### 6.2. Features and models

| Feature | RAW | RECT | ENV |
|---|---|---|---|
| MAV/RMS | Loại DC bias trước | Có ý nghĩa amplitude | Mean/RMS envelope, không tương đương RMS raw |
| Waveform length | Có | Có thể | Chỉ mô tả envelope dynamics |
| Zero crossings / SSC | Có với threshold noise | Hạn chế | Không áp dụng như RAW |
| Mean/median frequency | Có trong band đã xác minh | Không diễn giải như RAW | Không dùng để suy ra phổ EMG gốc |
| SVM / Random Forest | Feature engineering | Feature engineering | Amplitude/temporal features |
| 1D-CNN | Waveform sequences | Rectified sequences | Envelope sequences; cần dữ liệu đủ |

Không giả định RAW luôn cho F1 cao hơn ENV. So sánh các mode phải dùng protocol tương đương; vì một Link Shield chỉ output một mode, các lượt đo đổi mode là trials khác, cần counterbalancing/repeatability. RAW có thể chỉnh lưu và tạo software envelope nhưng không tự động bằng ENV analog của MyoWare. Nếu nghiên cứu chủ yếu amplitude gesture và RAW không đạt, ENV vẫn là lựa chọn hợp lý với phạm vi claim hẹp hơn.

### 6.3. Decision rule D02

- ENV-01: chứng minh pipeline trên bench; chỉ pilot sau safety gate.
- RAW-01: bench validation với simulator/tín hiệu đã biết, đánh giá ADC counts, anti-alias, jitter, skew và transport.
- Pilot có approval: đánh giá separability, clipping, stability và feature requirements. Không dùng pilot làm final test.
- Khóa mode, gain, FS, placement, window, QC và split trước main study; mọi thay đổi phải có protocol version.

## 7. E. Sampling Strategy

### 7.1. ADC resolution, reference và throughput

UNO R3 có ADC 10-bit, 1024 mức, kết quả 0–1023. Với Vref = 5 V danh định, LSB lý tưởng = 5/1024 = 4.8828125 mV. Nếu sensor supply 3.3 V nhưng reference 5 V, khoảng 676 code khả dụng (lý tưởng). Resolution không phải accuracy, effective number of bits hoặc input-referred noise. Chỉ quy đổi điện áp sau khi có Vref đo và calibration nếu cần; lưu counts gốc.

Với AVR core điển hình, CPU 16 MHz, prescaler 128, ADC clock 125 kHz; conversion thường 13 ADC clocks = 104 µs (conversion đầu tiên sau enable có thể dài hơn). Derived aggregate = 9615 conversions/s; ba kênh chia đều lý tưởng 3205 samples/s/channel. Overhead `analogRead`, MUX, interrupts, UART, buffer, dummy conversions và settling làm giảm throughput thật. ADC của ATmega328P khuyến nghị clock 50–200 kHz để đạt độ phân giải tối đa theo datasheet [R08]. Không tăng ADC clock rồi mặc định vẫn đạt 10-bit accuracy.

| Rate per channel | Frame period | ADC conversions/s | Ideal conversion load |
|---:|---:|---:|---:|
| 100 Hz | 10000 µs | 300 | 3.12% |
| 200 Hz | 5000 µs | 600 | 6.24% |
| 500 Hz | 2000 µs | 1500 | 15.6% |
| 1000 Hz | 1000 µs | 3000 | 31.2% |
| 1500 Hz | 666.7 µs | 4500 | 46.8% |
| 2000 Hz | 500 µs | 6000 | 62.4% |
| 3000 Hz | 333.3 µs | 9000 | 93.6% |

`load = fs × 3 × 104e-6`. Nếu cần đọc bỏ một conversion sau mỗi MUX switch, RAW 2 kHz đòi 12,000 conversions/s, vượt ngân sách danh định. Phải đo settling và source impedance; nếu không đạt, giảm bandwidth có căn cứ hoặc chọn ADC khác. Không đơn giản tăng tốc ADC để che lỗi.

### 7.2. Channel skew và settling

```text
RAW candidate: frame period 500 us (nominal)
| CH1 104 us | CH2 104 us | CH3 104 us | remaining 188 us |
^ frame start
CH1-to-CH3 aperture skew ideal ~208 us, plus overhead.
```

Các conversion tuần tự, không phải simultaneous sampling. 208 µs tương đương ~37.4° ở 500 Hz. Frame timestamp chỉ đại diện thời điểm đầu đọc CH1, không phải aperture của cả ba. Đo từng kênh bằng debug pulse và common test waveform; ghi min/median/p99 skew, mapping và uncertainty. Tránh phase-based interpretation nếu skew chưa được định lượng. Kiểm tra MUX crosstalk bằng tín hiệu khác nhau trên từng kênh; nếu thấy ghosting, đánh giá source impedance, settling/dummy conversion, external buffer/ADC với reviewer.

### 7.3. Nyquist / aliasing

- RAW upper cutoff danh định 498.4 Hz; 1 kHz có Nyquist 500 Hz, hầu như không có transition margin. RAW 2 kHz tạo margin nhưng không bảo đảm attenuation ngoài Nyquist đủ.
- Sweep simulator/analog stimulus phù hợp trên bench, đo transfer response và aliased frequency ở ADC; so sánh với scope/ADC tham chiếu. Chọn mức attenuation theo spectral/feature requirements và noise floor trước main study.
- Nếu aliasing không đạt: bổ sung anti-alias filter được thiết kế/đo đúng, ADC nhanh hơn, hoặc giới hạn band nghiên cứu có justification. Digital filtering không loại bỏ thành phần đã alias.
- RECT sinh harmonics; ENV chỉ giữ biến thiên amplitude chậm. Mỗi mode phải có pipeline riêng.

### 7.4. UART budget và transport

UART 8N1 = 10 bits/byte. `utilization = fs × bytes_per_frame × 10 / baud`. Dòng ASCII starter tối đa 38 bytes (seq/timestamp mỗi trường 10 digits, ADC mỗi trường 4, flags 1, prefix, comma, LF); dùng 42 bytes để dự trù dư địa. Binary candidate 19 bytes gồm payload + CRC + COBS delimiter.

| Configuration | Payload estimate | Baud | Utilization | Decision |
|---|---:|---:|---:|---|
| ENV 200 Hz, ASCII 42 B | 8.4 kB/s | 115200 | 72.9% | Feasible candidate, ít headroom hơn |
| ENV 200 Hz, ASCII 42 B | 8.4 kB/s | 250000 | 33.6% | Proposed |
| RAW 2000 Hz, ASCII 42 B | 84 kB/s | 500000 | 168% | Not feasible |
| RAW 2000 Hz, binary 19 B | 38 kB/s | 500000 | 76% | Proposed, benchmark required |
| RAW 2000 Hz, binary 19 B | 38 kB/s | 1000000 | 38% | Alternative only after bridge test |

Baud 250000 và 500000 tạo được chính xác với clock AVR 16 MHz danh định, nhưng phải xác minh USB bridge (ATmega16U2 hoặc clone), OS driver, cable và isolator. Không mặc định USB bus nominal speed là UART throughput. Wire data/hour: ENV 30.24 MB, RAW binary 136.8 MB, chưa tính CSV expansion, logs và metadata. Đo bytes/file thực và dự trù disk space. Không dùng `Serial.flush()` hoặc `Serial.print()` nhiều lần trong sampling loop tốc độ cao; nếu TX buffer không đủ, drop có counters hoặc dùng ring buffer giới hạn, không block làm sai lịch sampling.

### 7.5. Clock definitions

| Clock | Definition | Limitations |
|---|---|---|
| `t_device_us` | MCU monotonic counter; timestamp trước CH1 | `micros()` step ~4 µs ở UNO 16 MHz core chuẩn; wraps sau 2^32 µs = 71m34.967s; drift |
| `t_host_ns` | Pi `time.monotonic_ns()` sau khi nhận đủ frame | USB/OS buffering, không phải ADC time; clock scope host boot |
| `started_utc` | UTC ISO-8601 lúc bắt đầu host session | Wall clock có thể thay đổi; không tính jitter từ đây |
| `event_host_ns` | Timestamp cue/event trên cùng host clock | Không tự đồng nhất với onset hay device time |

Unwrap uint32 theo modular arithmetic trong cùng boot/segment. Chỉ chấp nhận delta tiến hợp lý, reject duplicate/out-of-order; boot banner/reset phải đóng segment. Clock wrap bình thường phải qua test riêng. Nếu host không nhận dữ liệu quá lâu để suy ra wrap không mơ hồ, đóng segment. Không dùng timestamp đơn độc để khẳng định latency end-to-end.

### 7.6. Sampling metrics

Với N frame hợp lệ, sequence đầu/cuối s1/sN, device timestamp unwrap t1/tN (µs):

- `fs_received = (N-1)*1e6/(tN-t1)`; mật độ frame đã nhận, bị giảm nếu loss.
- `fs_slots = (sN-s1)*1e6/(tN-t1)`; rate theo scheduled sequence, không phải chứng minh ADC thực hiện mọi slot.
- `jitter_i = (t_i-t_(i-1))-T_target` cho frame liên tiếp (delta seq = 1); báo cáo mean signed, std, p95/p99 absolute, max, số cặp hợp lệ. Với gap báo gap riêng, không giấu bằng chia trung bình.
- `missing = expected - unique_valid_received` sau khi đối chiếu `#END` total slots; nếu không có END, chỉ biết lower bound (internal gaps, leading gaps nếu start được xác nhận); trailing loss unknown.
- `loss_rate = missing/expected*100%`; tách missed schedule, device TX drops, parser error, host drops; tránh cộng trùng do nhiều biểu hiện của cùng frame.
- ADC timing đo thêm GPIO debug pulse bằng scope/logic analyzer có independent timebase; kiểm tra clock drift, execution time và skew. Host arrival intervals chỉ là transport metrics.

## 8. F. Arduino Firmware Architecture

### 8.1. State machine và modules

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> RECORDING: S / START
    RECORDING --> RECORDING: deadline / ADC / nonblocking TX
    RECORDING --> IDLE: X / END counters
    RECORDING --> IDLE: reset (host marks incomplete)
```

```text
firmware/semg_acquisition/
  semg_acquisition.ino   # setup, loop, control state
  config.h              # FS, baud, mode ID, ADC pins, protocol version
  sampler.h/.cpp        # scheduler, ADC timing, sequence
  protocol.h/.cpp       # serialization, commands, CRC (RAW future)
  diagnostics.h/.cpp    # counters, test mode, debug GPIO
  README.md             # hardware, build, flash, tests, limitations
```

ENV reference implementation dưới đây gộp các module để dễ thử bench. FS, baud, test mode là compile-time. Mode trong firmware là khai báo, không tự đọc được selector vật lý: đối chiếu switch và metadata. Sequence bắt đầu từ 0 mỗi START, tăng theo scheduled slot, kể cả skipped slot/TX drop. `#END,total_slots,missed_slots,tx_dropped` chốt counters. Test mode synthetic không đọc sensor; flag=1. Không cần gắn người để test.

### 8.2. Firmware ENV-01 starter (`semg_acquisition.ino`)

```cpp
#include <Arduino.h>
#include <stdio.h>

constexpr uint32_t BAUD = 250000;
constexpr uint16_t FS = 200;
constexpr uint32_t PERIOD_US = 1000000UL / FS;
static_assert(1000000UL % FS == 0, "Use exact period or fractional scheduler");
constexpr bool TEST_MODE = true; // first bench run synthetic; false for ADC bench
constexpr uint8_t PINS[3] = {A0, A1, A2};

bool running = false;
uint32_t nextTick = 0, seq = 0, missedSlots = 0, txDropped = 0;

void ready() {
  Serial.print(F("#READY,ENV01,")); Serial.print(FS);
  Serial.print(','); Serial.println(TEST_MODE ? 1 : 0);
}
void startAcquisition() {
  if (running) return;
  seq = missedSlots = txDropped = 0;
  Serial.println(F("#START"));
  nextTick = micros() + PERIOD_US;
  running = true;
}
void stopAcquisition() {
  if (!running) return;
  running = false;
  Serial.print(F("#END,")); Serial.print(seq);
  Serial.print(','); Serial.print(missedSlots);
  Serial.print(','); Serial.println(txDropped);
}
void processCommands() {
  for (uint8_t i = 0; i < 8 && Serial.available(); i++) {
    char cmd = Serial.read();
    if (cmd == 'S') startAcquisition();
    else if (cmd == 'X') stopAcquisition();
    else if (cmd == '?' && !running) ready();
  }
}
void setup() {
  Serial.begin(BAUD);
  analogReference(DEFAULT);
  if (!TEST_MODE) {
    analogRead(A0); analogRead(A1); analogRead(A2);
  }
  ready();
}
void loop() {
  processCommands();
  if (!running) return;
  const uint32_t now = micros();
  if ((int32_t)(now - nextTick) < 0) return;
  const uint32_t skipped = (now - nextTick) / PERIOD_US;
  missedSlots += skipped;
  seq += skipped;
  nextTick += (skipped + 1) * PERIOD_US;
  const uint32_t frameSeq = seq++;
  const uint32_t t = micros();
  uint16_t ch[3];
  for (uint8_t i = 0; i < 3; i++) {
    ch[i] = TEST_MODE ? ((frameSeq + i * 100UL) % 1024)
                      : analogRead(PINS[i]);
  }
  char line[48];
  const int n = snprintf(line, sizeof(line), "D,%lu,%lu,%u,%u,%u,%u\n",
    (unsigned long)frameSeq, (unsigned long)t,
    (unsigned int)ch[0], (unsigned int)ch[1], (unsigned int)ch[2],
    (unsigned int)(TEST_MODE ? 1 : 0));
  if (n <= 0 || n >= (int)sizeof(line) || Serial.availableForWrite() < n) {
    txDropped++;
    return;
  }
  Serial.write((const uint8_t*)line, n);
}
```

### 8.3. Build/bring-up và giới hạn starter

- Arduino IDE: Board Arduino UNO, đúng port, Arduino AVR Boards core version ghi lại; upload khi không gắn người. Nếu dùng CLI, `arduino-cli compile --fqbn arduino:avr:uno firmware/semg_acquisition`; sau compile lưu build size, compiler/core version, commit. Không có bằng chứng compile/upload trong tài liệu này.
- Bắt đầu `TEST_MODE=true`; Pi gửi `?`, đợi `#READY,ENV01,200,1`, gửi `S`, nhận `#START`, đọc frame; `X`, đợi `#END`. Test ADC bench mới đổi false và build lại.
- Không burst sample bù; scheduler giữ absolute deadline và skip. `micros()` chỉ an toàn trong khoảng deadline compare nhỏ hơn 2^31 µs; starter không bảo vệ MCU treo dài. Sequence/counters uint32 có thể wrap; session starter giới hạn không cho sequence wrap.
- ASCII chưa có checksum, lỗi digit hợp lệ có thể không bị phát hiện. Không dùng starter để khẳng định integrity tuyệt đối. Test pattern deterministic giúp phát hiện mismatch khi synthetic.
- Không có hardware timer, ring buffer ứng dụng, watchdog, end-to-end flow control hoặc tự detect disconnect sensor. STOP chỉ dừng ghi/ADC, không ngắt nguồn điện sensor.
- Lệnh `?` chỉ được xử lý khi idle. Host mở port có thể reset UNO qua DTR; nếu không có READY/START đúng, không ghi main dataset. Sau host mất kết nối phải reset/dừng MCU trên bench trước phiên mới. Future version có timeout/heartbeat/session ID nếu cần.

### 8.4. RAW-01 binary design (chưa triển khai)

```mermaid
flowchart LR
    T[Timer1 periodic trigger] --> A[ADC sequence state machine]
    A --> B[Fixed ring buffer]
    B --> C[Foreground encode CRC and COBS]
    C --> D[Nonblocking UART]
    A --> E[Missed slot counter]
    B --> F[Overflow counter]
```

Không dùng trực tiếp ENV starter tại FS=2000. Đề xuất timer định kỳ tạo frame, ISR ngắn hoặc ADC interrupt state machine, không format ASCII trong ISR; không thao tác I/O blocking. Timestamp tại trigger/start conversion với semantics rõ. Với timer trigger và ISR latency, đo thực tế aperture skew. Ring buffer kích thước cố định phù hợp SRAM UNO (2 KB), có high-water mark, atomic index/counter access; kiểm tra stack margin. Khi full, báo drop và giữ sequence, không overwrite âm thầm.

| Data frame field (candidate v1) | Type | Size |
|---|---|---:|
| seq | uint32 little-endian | 4 |
| t_device_us | uint32 little-endian | 4 |
| ch1, ch2, ch3 | 3 × uint16 little-endian | 6 |
| flags | uint8 | 1 |
| CRC | uint16 little-endian | 2 |
| COBS overhead + 0x00 delimiter | 2 for 17-byte payload | 2 |
| Total | | 19 |

Đề xuất CRC-16/CCITT-FALSE: polynomial 0x1021, init 0xFFFF, refin/refout false, xorout 0x0000; check vector `123456789` -> 0x29B1. CRC tính trên 15 bytes trước CRC, COBS trên toàn bộ 17 bytes, delimiter 0x00. Control frames phải có type/length/version khác hoặc protocol riêng được chốt; nếu thêm header vào data frame phải cập nhật bandwidth. Golden vectors, truncated/corrupted packet, recovery và rollover tests bắt buộc trước merge. Chưa có implementation RAW hoặc test binary trong phạm vi tài liệu này.

## 9. G. Python Acquisition Architecture

### 9.1. Module design

```text
raspberry_pi/
  acquisition/
    __init__.py
    serial_reader.py    # USB, timeout, bounded framing, reconnect policy
    protocol.py         # data/control decoding, range validation
    validator.py        # sequence and timestamp unwrap, QC counters
    recorder.py         # writer thread, CSV, flush, file finalization
    session.py          # start/stop, config snapshot, metadata, states
    visualizer.py       # rolling buffer, refresh 10–20 FPS
    quality_control.py  # metrics, plots, reports
    main.py             # CLI orchestration
  configs/env_200hz.json
  configs/raw_2000hz.json
  tests/test_protocol.py
  tests/test_timestamp.py
  tests/test_sequence.py
  tests/test_recorder.py
  requirements.txt
  README.md
```

```mermaid
flowchart TD
    USB[Serial reader] --> P[Bounded parser]
    P --> V[Validator / sequence / timestamp]
    V --> Q[Bounded writer queue]
    Q --> CSV[CSV writer / raw archive]
    V --> L[Rolling plot buffer]
    L --> UI[Plot 10-20 FPS]
    V --> QC[QC counters and report]
    SM[Session manager and logs] --> USB
    SM --> CSV
```

Reader phải liên tục drain serial; không chờ GUI refresh, ML inference hoặc disk flush từng sample. Writer queue có maxsize, lưu high-water, fatal khi full, không silently drop. Plot buffer có thể bỏ điểm cũ/decimate vì chỉ để hiển thị; không ảnh hưởng dữ liệu gốc. Thread shutdown: stop command, drain đến END, queue join với timeout/exception, flush, finalize. Khi disconnect hoặc reset: mark incomplete, bảo toàn partial data, reconnect với segment ID mới.

### 9.2. Environment và command

```bash
sudo apt update
sudo apt install python3-venv python3-pip
python3 -m venv .venv
source .venv/bin/activate
pip install pyserial numpy matplotlib pandas
python -m serial.tools.list_ports -v
ls -l /dev/serial/by-id/
# Only if permission denied and policy allows:
sudo usermod -aG dialout "$USER"
# log out and log in again after group change
```

Chọn đúng `/dev/serial/by-id/...` nếu có; `/dev/ttyACM0` phổ biến với UNO chính hãng, clone có thể `/dev/ttyUSB0`. Không hardcode nếu có nhiều serial device. Không nối trực tiếp GPIO UART 5 V của UNO vào GPIO 3.3 V của Pi. Ghi OS image, Python/dependency versions (`pip freeze`), serial bridge, firmware and software commit.

### 9.3. Data parser and validator (`protocol.py`)

Mã tham chiếu bổ sung vào bản Markdown, không phải package đã chạy trên Pi.

```python
from dataclasses import dataclass

U32 = 1 << 32
HALF = 1 << 31

@dataclass(frozen=True)
class Sample:
    sample_seq: int
    t_device_us: int
    ch1_adc: int
    ch2_adc: int
    ch3_adc: int
    flags: int


def parse_frame(raw: bytes) -> Sample:
    if not raw.endswith(b"\n") or len(raw) > 48:
        raise ValueError("invalid length or incomplete frame")
    fields = raw.decode("ascii").rstrip("\r\n").split(",")
    if len(fields) != 7 or fields[0] != "D":
        raise ValueError("invalid frame format")
    if any(not s or not s.isascii() or not s.isdecimal() for s in fields[1:]):
        raise ValueError("invalid integer syntax")
    seq, t, c1, c2, c3, flags = map(int, fields[1:])
    if not (0 <= seq < U32 and 0 <= t < U32):
        raise ValueError("uint32 out of range")
    if not all(0 <= c <= 1023 for c in (c1, c2, c3)):
        raise ValueError("ADC out of range")
    if flags not in (0, 1):
        raise ValueError("invalid flags")
    return Sample(seq, t, c1, c2, c3, flags)


class Validator:
    """One START/END segment; sequence wrap unsupported in ENV starter."""
    def __init__(self, test_mode: bool, period_us: int = 5000):
        self.test_mode = test_mode
        self.period_us = period_us
        self.first = None
        self.last = None
        self.first_t = None
        self.last_t = None
        self.received = 0
        self.gaps = 0
        self.jitter_abs = [] # for short bench; use streaming histogram in production

    def accept(self, s: Sample) -> int:
        if s.flags != int(self.test_mode):
            raise ValueError("test-mode mismatch")
        if self.test_mode:
            want = tuple((s.sample_seq + k*100) % 1024 for k in range(3))
            if (s.ch1_adc, s.ch2_adc, s.ch3_adc) != want:
                raise ValueError("synthetic data mismatch")
        if self.last is None:
            if s.sample_seq >= HALF:
                raise ValueError("unexpected starting sequence")
            t = s.t_device_us
            self.gaps += s.sample_seq # leading loss, START acknowledged
            self.first, self.first_t = s, t
        else:
            ds = s.sample_seq - self.last.sample_seq
            if ds <= 0:
                raise ValueError("duplicate, reset or out-of-order sequence")
            dt = (s.t_device_us - self.last.t_device_us) % U32
            if not 0 < dt < HALF:
                raise ValueError("timestamp reversal or ambiguous gap")
            t = self.last_t + dt
            self.gaps += ds - 1
            if ds == 1:
                self.jitter_abs.append(abs(dt - self.period_us))
        self.last, self.last_t = s, t
        self.received += 1
        return t

    def report(self, end=None):
        import statistics
        elapsed = None if self.last is None else self.last_t - self.first_t
        fs = (self.received - 1)*1e6/elapsed if elapsed else None
        slots = ((self.last.sample_seq-self.first.sample_seq)*1e6/elapsed
                 if elapsed else None)
        p99 = (statistics.quantiles(self.jitter_abs, n=100, method="inclusive")[-1]
               if len(self.jitter_abs) >= 2 else None)
        expected, missed, txdrop = end if end is not None else (None,None,None)
        missing = None if expected is None else expected-self.received
        valid_end = (end is not None and 0 <= missed+txdrop <= expected
                     and missing >= self.gaps and missing >= missed+txdrop
                     and (self.last is None or self.last.sample_seq < expected))
        return dict(frames_expected=expected, frames_received=self.received,
                    frames_missing=missing if valid_end else None,
                    missing_lower_bound=self.gaps,
                    scheduler_missed_slots=missed, device_tx_dropped=txdrop,
                    fs_measured_hz=fs, fs_slots_hz=slots,
                    jitter_p99_us=p99, end_consistent=valid_end)
```

### 9.4. Bench CLI reference (`bench_record.py`)

Dùng cho test ngắn, không gắn người. Ví dụ này dùng writer đồng bộ để dễ đọc; chưa triển khai writer queue/GUI live. Lưu wire log nguyên byte và sample CSV; đọc stream có timeout, xử lý line fragmentation và bỏ oversize đến newline. Dừng session khi gặp lỗi thay vì tự heal; metadata luôn phân biệt transport completion với acceptance. Nếu chạy 90 phút hoặc RAW, cần hoàn thiện kiến trúc production ở 9.1 và benchmark trước.

```python
import argparse, csv, json, time, logging, hashlib
from pathlib import Path
from datetime import datetime, timezone
import serial
from protocol import parse_frame, Validator

LOG = logging.getLogger("bench")
HEADER = ["sample_seq", "t_device_us", "t_host_ns", "ch1_adc",
          "ch2_adc", "ch3_adc", "flags"]

class Lines:
    def __init__(self, ser, wire):
        self.ser, self.wire = ser, wire
        self.buf = bytearray()
    def get(self, deadline):
        while time.monotonic() < deadline:
            nl = self.buf.find(b"\n")
            if nl >= 0:
                row = bytes(self.buf[:nl+1]); del self.buf[:nl+1]
                if len(row) > 96: raise ValueError("oversize line")
                return row, time.monotonic_ns()
            if len(self.buf) > 96: raise ValueError("oversize partial line")
            chunk = self.ser.read(self.ser.in_waiting or 1)
            if chunk:
                self.wire.write(chunk)
                self.buf.extend(chunk)
        raise TimeoutError("no complete serial line before deadline")


def wait_for(lines, prefix, timeout):
    deadline = time.monotonic() + timeout
    while True:
        row, _ = lines.get(deadline)
        if row.startswith(prefix): return row
        LOG.warning("startup/control line: %r", row)


def record(args):
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=False) # never overwrite a session
    logging.basicConfig(filename=out / "acquisition.log", level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
    val = Validator(args.test_mode)
    end, errors, status = None, 0, "incomplete"
    meta = dict(schema_version="1.0", session_id=out.name,
                recording_type="synthetic" if args.test_mode else "bench",
                sensor_mode="ENV", fs_target_hz=200, baud_rate=250000,
                started_utc=datetime.now(timezone.utc).isoformat(),
                host_clock="monotonic_ns", device_clock="micros",
                firmware_commit=None, hardware_revision=None,
                adc_reference_measured_v=None)
    ser = None
    started = False
    try:
        with (out / "serial.bin").open("wb") as wire, \
             (out / "samples.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(HEADER)
            ser = serial.Serial(args.port, 250000, timeout=0.1, write_timeout=1)
            lines = Lines(ser, wire)
            ser.write(b"?")
            ready = wait_for(lines, b"#READY,", 8).strip()
            expected_ready = f"#READY,ENV01,200,{int(args.test_mode)}".encode()
            if ready != expected_ready: raise ValueError(f"config mismatch {ready!r}")
            ser.write(b"S")
            wait_for(lines, b"#START", 3)
            started = True
            until = time.monotonic() + args.seconds
            stop_deadline = None
            while True:
                if stop_deadline is None and time.monotonic() >= until:
                    ser.write(b"X"); stop_deadline = time.monotonic() + 5
                deadline = stop_deadline if stop_deadline else time.monotonic() + 2
                row, host_ns = lines.get(deadline)
                if row.startswith(b"#END,"):
                    if stop_deadline is None: raise ValueError("unexpected END")
                    end = tuple(map(int, row.decode().strip().split(",")[1:]))
                    if len(end) != 3 or any(x < 0 for x in end):
                        raise ValueError("invalid END counters")
                    started = False
                    status = "transport_complete" if val.report(end)["end_consistent"] else "incomplete"
                    break
                if row.startswith(b"#"):
                    raise ValueError(f"unexpected control/reset: {row!r}")
                s = parse_frame(row)
                t = val.accept(s)
                w.writerow([s.sample_seq, t, host_ns, s.ch1_adc, s.ch2_adc, s.ch3_adc, s.flags])
    except (Exception, KeyboardInterrupt) as exc:
        errors += 1
        LOG.exception("session incomplete: %s", exc)
    finally:
        if ser is not None:
            if started:
                try: ser.write(b"X") # best effort; no END recovery in this starter
                except Exception: LOG.exception("STOP failed")
            ser.close()
        qc = val.report(end)
        qc.update(session_status=status, fatal_errors=errors)
        meta.update(session_status=status, fs_measured_hz=qc["fs_measured_hz"])
        if (out / "samples.csv").exists():
            with (out / "samples.csv").open("rb") as f:
                meta["samples_sha256"] = hashlib.file_digest(f, "sha256").hexdigest() # Python 3.11+
        (out / "quality_report.json").write_text(json.dumps(qc, indent=2))
        (out / "metadata.json").write_text(json.dumps(meta, indent=2))
    return status

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--port", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--seconds", type=float, default=10)
    p.add_argument("--test-mode", action="store_true")
    a = p.parse_args()
    if not 0 < a.seconds <= 600: p.error("short bench only: 0 < seconds <= 600")
    raise SystemExit(0 if record(a) == "transport_complete" else 1)
```

Run khi firmware synthetic đúng cấu hình, không nối người:

```bash
python bench_record.py --port /dev/ttyACM0 --output data/synthetic/BENCH_001 --seconds 10 --test-mode
```

Mã ví dụ yêu cầu Python 3.11+ cho `hashlib.file_digest`. Host timestamp trong starter là thời điểm xử lý từng line đã buffer, không phải timestamp kernel USB. Không dùng code này để benchmark end-to-end latency. Nếu disk full, việc ghi final metadata cũng có thể thất bại: production phải có disk reserve, exception guard/fallback report và recovery procedure. `transport_complete` có thể vẫn có loss và không đồng nghĩa PASS. Graceful KeyboardInterrupt trong production phải drain END; starter chỉ best-effort STOP. Các điểm này là giới hạn có chủ đích, chưa phải software hoàn chỉnh.

### 9.5. Visualization và QC

Live UI target: 3 plots đồng trục thời gian; 5 s rolling buffer; ADC 0–1023; mode/FS/segment hiển thị; frame rate/loss/error/clipping counters; start/stop state. Dùng matplotlib animation hoặc GUI thread tách khỏi acquisition; refresh 10–20 FPS; decimate chỉ cho hiển thị, không thay raw. Offline plot example:

```python
import pandas as pd
import matplotlib.pyplot as plt
x = pd.read_csv("data/synthetic/BENCH_001/samples.csv")
t = (x.t_device_us - x.t_device_us.iloc[0]) / 1e6
fig, ax = plt.subplots(3, 1, sharex=True)
for i, a in enumerate(ax, 1):
    a.plot(t, x[f"ch{i}_adc"], linewidth=.7)
    a.set_ylabel(f"CH{i} ADC")
    a.set_ylim(0, 1023)
ax[-1].set_xlabel("Device time (s)")
fig.tight_layout()
plt.show()
```

### 9.6. Error policies

| Condition | Required response |
|---|---|
| No READY / config mismatch | Abort; verify firmware, selector, baud |
| Timeout/USB disconnect | Stop if possible; mark incomplete; new segment on reconnect |
| Partial/corrupt data | Log raw evidence, count parse error, recover framing in production |
| Sequence gap/duplicate | Record exact range; never synthesize replacement raw samples |
| Timestamp wrap | Unwrap only within valid segment; ambiguous -> abort |
| Reset or unexpected START | Close segment incomplete |
| Queue full | Fatal integrity error, no silent drop |
| Disk full | Stop, preserve partial data and write recovery report if possible |
| UI slow | Drop display points only |
| STOP timeout | Mark incomplete, trailing losses unknown |
| Ctrl-C | Production sends STOP/drains END/flush; starter marks incomplete |

## 10. H. CSV Schema and Dataset Engineering

### 10.1. Sample schema v1.0

| Column | Type | Unit | Definition |
|---|---|---|---|
| sample_seq | uint32 | frame | Scheduled slot sequence; start 0 per segment |
| t_device_us | uint64 | µs | Unwrapped timestamp before CH1 ADC |
| t_host_ns | uint64 | ns | Host monotonic timestamp at line receipt/processing |
| ch1_adc | uint16 | count | A0, 0–1023 |
| ch2_adc | uint16 | count | A1, 0–1023 |
| ch3_adc | uint16 | count | A2, 0–1023 |
| flags | uint8 | bits | bit0 synthetic; rest reserved for v1 |

Example synthetic data matching firmware test pattern, not human EMG:

```csv
sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc,flags
0,5000,1000000000,0,100,200,1
1,10000,1005000000,1,101,201,1
2,15000,1010000000,2,102,202,1
3,20000,1015000000,3,103,203,1
```

CSV UTF-8, comma delimiter, header required, decimal integer counts, no NaN or interpolated raw sample. Preserve wire log bytes where possible; compute SHA-256 for raw files. `sample_seq` unique only within segment; global sample identity = dataset/session/segment/seq. Device timestamp unwrap only within same boot/session. Store actual mode; raw folder means immutable original data, not necessarily RAW signal mode.

### 10.2. Metadata template (`metadata.json`)

```json
{
  "schema_version": "1.0",
  "protocol_version": null,
  "session_id": "BENCH_001",
  "segment_id": "SEG001",
  "subject_id": null,
  "recording_type": "bench",
  "sensor_mode": "ENV",
  "profile_id": "ENV-01",
  "channel_mapping": {"ch1": "A0", "ch2": "A1", "ch3": "A2"},
  "sensor_ids": ["S01", "S02", "S03"],
  "link_shield_ids": ["LS01", "LS02", "LS03"],
  "hardware_revision": null,
  "placement_id": null,
  "gain_settings": null,
  "electrode_type_lot": null,
  "fs_target_hz": 200,
  "fs_measured_hz": null,
  "fs_slots_hz": null,
  "baud_rate": 250000,
  "wire_format": "ASCII_ENV01",
  "adc_resolution_bits": 10,
  "adc_reference_nominal_v": 5.0,
  "adc_reference_measured_v": null,
  "sensor_supply_measured_v": null,
  "host_clock": "monotonic_ns",
  "device_clock": "micros",
  "device_timestamp_semantics": "before_first_channel_read",
  "sampling_order": ["A0", "A1", "A2"],
  "channel_skew_measured_us": null,
  "clock_alignment_method": null,
  "clock_alignment_uncertainty_ms": null,
  "started_utc": null,
  "ended_utc": null,
  "firmware_commit": null,
  "software_commit": null,
  "dependency_lock_sha256": null,
  "safety_approval_ref": null,
  "ethics_approval_ref": null,
  "samples_sha256": null,
  "session_status": "not_started",
  "review_status": "pending",
  "quality_flags": [],
  "notes": null
}
```

Null = chưa đo/không có dữ liệu; required field applicability phụ thuộc recording type. Bench không có subject/consent, human session bắt buộc approval/placement. Không dùng template này như evidence đã đo. Với `session_status`: not_started, recording, transport_complete, incomplete, aborted; review_status: pending, accepted, rejected. Tách trạng thái transport và QC.

### 10.3. Event log and trial manifest

```csv
trial_id,gesture_label,event_type,t_host_ns,t_device_est_us,alignment_uncertainty_us
```

Event types: trial_start, cue_start, cue_end, gesture_onset (chỉ nếu xác minh), trial_end, artifact, stop. Host cue timestamp không bằng physiological onset. Clock alignment ứng viên: đồng bộ hai clock bằng marker/trigger đã đo hoặc clock mapping có uncertainty; USB arrival chỉ là proxy. Chưa có alignment validation nên không claim reaction time/latency chính xác. Nếu event mapping không đáng tin, dùng trial file riêng hoặc khoảng seq được xác định có kiểm tra, ghi giới hạn.

`trial_manifest.csv`:

```csv
subject_id,session_id,segment_id,trial_id,gesture_label,seq_start,seq_end,file_path,sensor_mode,placement_id,protocol_version,quality_flags,review_status
```

Giữ khóa trial ổn định. Không lưu PII; bảng mapping identity lưu tách biệt theo quy định. Nếu có ảnh placement, hạn chế nhận dạng và xin consent. Dataset export cho publication cần approval/consent phù hợp, data license, retention plan và de-identification review.

### 10.4. Quality report schema

```json
{
  "session_status": "not_started",
  "frames_expected": null,
  "frames_received": null,
  "frames_missing": null,
  "missing_lower_bound": null,
  "loss_rate_pct": null,
  "scheduler_missed_slots": null,
  "device_tx_dropped": null,
  "parse_errors": null,
  "duplicate_frames": null,
  "timestamp_errors": null,
  "writer_queue_overflow": null,
  "fs_measured_hz": null,
  "fs_slots_hz": null,
  "fs_external_reference_hz": null,
  "jitter_p95_us": null,
  "jitter_p99_us": null,
  "max_gap_us": null,
  "saturation_ratio_by_channel": null,
  "near_rail_ratio_by_channel": null,
  "baseline_rms_by_channel": null,
  "end_consistent": null,
  "review_status": "pending"
}
```

Các chỉ số QC tính từ evidence, không fill zero khi chưa đo. Report starter chỉ triển khai một tập con; các field còn thiếu phải hoàn thiện trước nghiệm thu. Saturation: ghi tỷ lệ counts = 0/1023 và near-rail separately, theo rest/active. ENV gần 0 khi nghỉ có thể bình thường; kiểm tra analog clipping riêng. Baseline RMS của RAW phải loại bias theo phương pháp định nghĩa trước. Không gộp SNR và active/rest ratio nếu chưa định nghĩa signal/noise.

### 10.5. Directory layout

```text
sEMG-Hand-Gesture-Recognition/
  firmware/
  raspberry_pi/
  configs/
  data/
    synthetic/BENCH_001/
    bench/BENCH_002/
    pilot/
    raw/P001/S001/SEG001/
      samples.csv
      serial.bin
      events.csv
      metadata.json
      quality_report.json
      acquisition.log
    processed/
  manifests/trial_manifest.csv
  manifests/split_manifest.csv
  manifests/exclusions.csv
  tests/
  reports/hardware_validation/
  docs/references/hardware/
  README.md
```

Raw file immutable sau finalize; correction tạo revision/derived file với provenance, hash, reason và commit. Backup theo chính sách trường. Không upload raw human data lên GitHub công khai. Cần ghi biến đổi DSP, parameters và code commit. Split theo trial trước windowing; cross-session/subject giữ nguyên group, train-only scaler/feature selection/tuning; same split cho SVM/RF/CNN và channel ablation 1/2/3. Không lấy overlapping windows cùng trial chia ngẫu nhiên train/test. Hai thành viên không đại diện quần thể; không claim generalization ngoài thiết kế.

## 11. I. Hardware Validation Test Cases

### 11.1. Validation sequence

Gate B0: inventory và wiring docs -> B1: electrical bench -> B2: synthetic/ADC tests -> B3: ENV integration -> B4: RAW feasibility -> B5: long-duration/fault injection -> safety & ethics approval -> human pilot -> main protocol lock. B4 có thể kết luận RAW không đạt và chọn ENV với phạm vi phù hợp. Không trì hoãn safety review đến khi gắn người; review thiết kế sớm và review as-built trước human test.

### 11.2. Eight required experiments

| ID | Purpose / setup | Procedure (proposed) | Metrics / expected evidence | Gate |
|---|---|---|---|---|
| T01 | Disconnected / idle bench | Board off inspect; test cable/net; sensor absent, known DC inputs, connect one sensor then three; no person | VIN, Vref, current, map, floating behavior, rail excursions; DMM table and scope captures | Bench |
| T02 | Resting muscle | After approval, fixed comfortable posture; 3 × ~30 s rest segments, record placement/conditions | Mean/std/RMS, drift, mains artifact as applicable; waveform + metadata | Human approval |
| T03 | Voluntary contraction | 5 cycles proposed, 3 s comfortable contraction + 5 s rest; no max-force requirement | Active/rest response, clipping, consistency; event log | Human approval |
| T04 | Three-channel acquisition | Bench inject distinguishable signals / common waveform for skew; approved human pilot check three sensors across gestures | Mapping, cross-channel electrical bleed, skew, loss; do not infer electrical crosstalk from physiological correlation | Bench then human |
| T05 | Noise / saturation | Known input and simulator sweep; observe clipping and rail; approved human rest/active comparison | Baseline noise, ADC rail rates, analog clipping, 50 Hz PSD for RAW/RECT as applicable, alias behavior | Bench then human |
| T06 | Sampling stability | Synthetic then ADC real mode, 10 min nominal run, Pi idle vs UI/CPU/storage load, independent timing reference | Fs received/slot/external, p95/p99 jitter, max gap, execution time, queue high-water | Bench |
| T07 | Long-duration | >=90 min per chosen profile after production implementation, cross `micros()` wrap, monitor disk/RAM/temperature | Loss, rollover, reset, resource use, final counters, hashes | Bench |
| T08 | Cable movement / motion artifact | Bench gentle connector/cable movement and strain relief; approved human mild controlled movement separately | Transient amplitude/duration, disconnect, recovery, artifact annotations | Bench then human |

### 11.3. Expanded test protocols

**T01:** disconnected ADC is floating and may read nonzero. Do not mark fail solely because not zero. Verify known input with sensor disconnected and appropriate lab reference; test A0 only then A1 and A2; record unwanted response other channels when held at known DC. Test supply with one and three modules, cold start, load and power-off. Record source current and output rails; no shorts or unexpected heating. Do not attach electrodes to people during this stage.

**T02–T03:** durations/repetitions are pilot proposals not approved protocol. Record dominant hand, forearm posture, placement orientation, gain, electrode lot, subject code, rest duration and cue events. Stop fatigue/discomfort per safety rules. For RAW, compare bias-removed RMS or band-limited amplitude; ENV mean/median level may be more appropriate. No expected numeric physiological amplitude asserted. Do not discard poor trials selectively after seeing classification results; predefine QC exclusions.

**T04–T05:** isolate electrical and physiological phenomena. Use known waveforms to measure mux settling and phase delay, not only correlation. Determine ADC clipping AND analog clipping (flat tops, gain compression); measure reference and waveform source. For RAW verify frequency band including out-of-band stimuli and observe aliased components. For ENV assess delay, drift and envelope response. Keep scope/cable-ground measurements on bench only.

**T06:** capture debug GPIO pulse with external timebase and compare actual elapsed time to device timestamp; repeat with diagnostics on/off to evaluate instrumentation overhead. Capture sample interval histogram and sequence gaps. Test host CPU load separately from MCU scheduler. Synthetic test pattern should match all accepted samples; ADC real-mode timing may be slower. Verify max line size when sequence/time counters become large, and TX buffer policy.

**T07:** record continuously for at least 90 minutes on bench using full production recorder, not short CLI starter. At 200 Hz about 1.08 million scheduled slots over 90 min; at 2 kHz ~10.8 million (target only). Check first/last raw/unwrap time, no silent sequence reset, END counters, periodic free disk, CPU/RAM, Pi thermal state and write throughput. Inspect file hashes and reopen CSV; verify row count. Test actual selected power/isolator/USB cable configuration without human. Repeat if hardware changes.

**T08:** cable movement test without people first; no powered plug/unplug of TRS. For human motion artifact protocol after approval, compare stationary rest to controlled mild motion outside target gesture, without pulling electrodes. Record artifact event and duration. No universal threshold; set rule during pilot before main study.

### 11.4. Additional fault injection & unit tests (bench only)

| ID | Fault / test | Expected behavior |
|---|---|---|
| FI01 | USB disconnect while recording | Incomplete status, preserve partial, no silent concat after reconnect |
| FI02 | MCU reset / boot banner | Detect reset, new segment after fresh handshake |
| FI03 | Invalid prefix/non-ASCII/truncated line/ADC>1023 | Reject; error and raw evidence; production resync |
| FI04 | Missing seq / duplicate / out of order | Count gap, reject duplicate/backward; no fake values |
| FI05 | Device clock wrap simulated and real | Correct unwrap for valid forward delta |
| FI06 | Synthetic flags/pattern mismatch | Reject; cannot enter human dataset |
| FI07 | Slow consumer / queue full | Explicit fatal or recorded drop; never silent overwrite |
| FI08 | Disk full simulated in test volume | Stop, preserve existing file, recovery status |
| FI09 | Baud/config mismatch | Refuse start or abort with diagnostics |
| FI10 | STOP or END lost / invalid counters | Incomplete, unknown trailing loss |
| FI11 | RAW CRC bit flip/truncated COBS | Reject corrupt packet, delimiter resync, sequence gap |
| FI12 | Event clock alignment error | Record uncertainty; reject latency claim if unsupported |

### 11.5. Evidence output per test

```text
reports/hardware_validation/HW_RUN_YYYYMMDD_001/
  run_metadata.json
  wiring_photo_or_diagram/
  voltage_current.csv
  scope_and_logic_analyzer/
  serial.bin
  samples.csv
  qc_report.json
  plots/
  test_results.csv
  incident_log.md
  reviewer_signoff.md
```

No photographs of participants unless approved/necessary. Run ID unique; preserve failures and mark Invalidated rather than overwrite. Store exact configuration, firmware/host commit, measurement instrument make/model/calibration info where available, test stimulus, environment, date/operator/reviewer, acceptance rule version. Use `RESULTS_LOG.md` registry after evidence generated.

## 12. J. Acceptance Criteria

### 12.1. Proposed engineering targets (not manufacturer guarantees)

| AC | Metric | Proposed PASS rule | Evidence |
|---|---|---|---|
| AC01 | Hardware inventory | 100% modules identified, revision documented | Photos/labels/inventory |
| AC02 | TRS mapping | Resolve Tip/Sleeve conflict for actual board pair; no unverified wiring | Schematic + continuity |
| AC03 | Supply/ADC input | Within approved operating range; no abnormal transient, droop or heat | DMM/scope/current |
| AC04 | Active channels | 3/3, mapping 100% correct | Known input tests |
| AC05 | ENV observed Fs | 200 Hz ±1% | Device logs + independent clock |
| AC06 | RAW observed Fs | 2000 Hz ±1% if selected | Device logs + independent clock |
| AC07 | ENV absolute jitter p99 | <=100 µs on adjacent sequence pairs | Histogram/logic analyzer |
| AC08 | RAW absolute jitter p99 | <=25 µs on adjacent pairs if selected | Histogram/logic analyzer |
| AC09 | Nominal short bench | 0 missing/duplicate/invalid frames in 10 min, END reconciled | Raw CSV, counters |
| AC10 | Long-duration bench | >=90 min; loss <=0.1%, all detectable gaps logged, no unexplained reset | Logs/QC/wrap test |
| AC11 | Accepted gesture trial | 0 unhandled gaps/parse errors; preapproved exclusion policy | Trial manifest/QC |
| AC12 | Timestamp | Strictly increasing after unwrap per segment, reset detected | Unit + long test |
| AC13 | Active clipping | Candidate upper-rail ratio <1%, pilot review; analog clipping separately | ADC/analog plots |
| AC14 | Metadata | 100% applicable required fields complete, hashes match | Schema and hash verification |
| AC15 | Sensor placement/noise | Repeatability, active/rest response and artifact thresholds locked after pilot | Pilot evidence |
| AC16 | Anti-alias/skew | Meets research-specific predeclared criteria (TBD; RAW gate) | Sweep/skew measurement |
| AC17 | Fault injection | Expected behaviors FI01–FI12 for supported profile | Test report |
| AC18 | Safety & ethics | Explicit approval of actual configuration and human protocol | Approval references |

All targets proposed, none measured. Thresholds of Fs/jitter/loss/clipping are engineering candidates, not biological/clinical standards. Define exact denominator, inclusion/exclusion and test duration before testing. 0.1% long bench tolerance does not authorize gaps in accepted gesture trials. A run passing transport is not automatically accepted for ML. For RAW, anti-alias/skew and settling are blocking if spectral claims require them. Define quantitative attenuation/SNR criteria with lab reviewer based on actual research band, not fabricated values. If any required gate fails, root cause -> revise design -> new run ID -> re-evaluate; do not lower thresholds just to pass.

### 12.2. Hardware validation report template

| Test ID | Condition | Metric/unit | Approved target | Actual result | PASS/FAIL/PENDING | Evidence path | Reviewer |
|---|---|---|---|---|---|---|---|
| T01 | Board + cable inspection | — | TBD | — | PENDING | — | — |
| T06 | ENV synthetic nominal | Fs/jitter/loss | TBD | — | PENDING | — | — |
| T07 | Selected profile | duration/loss/wrap | TBD | — | PENDING | — | — |

Include waveform plots, interframe histogram, sequence-gap table, clip/rail ratio, PSD only for appropriate modes, supply report, long-duration resource plots and limitations. Do not label simulated figures as experimental data.

## 13. K. Troubleshooting Guide

| Symptom | Possible causes | Bench diagnostic / response |
|---|---|---|
| VIN LED off | No power, switch OFF, cable, jumper | Power off inspect; check rail and continuity before energizing |
| UNO repeatedly resets | Supply droop, shorts, USB/DTR | Isolate modules on bench; measure rail; log reset banners |
| ADC=1023 | Clipping, wrong reference/power, wiring | Measure output/Vref; verify ENV gain; never exceed input rail |
| ADC=0 | ENV rest, disconnected, no power | Check mode, power, known stimulus; do not infer rest if disconnected |
| RAW around 512 | Nominal DC bias | Check measured Vref/supply, remove bias in derived processing |
| Floating or unstable disconnected input | Open ADC/electrodes | Known input bench; no claim of muscle noise |
| RAW/RECT unavailable | Selector, pogo contact | Power off, inspect LS, confirm switch before new session |
| All channels identical | Incorrect mapping/parser, actual common input | Test known distinct inputs and inspect raw wire |
| 50 Hz noise | Mains coupling, electrode contact, EMI | Stop human measurement; reassess power/isolation; evaluate on bench |
| ENV high or clipped | Excess gain, poor contact, motion | Check setup first; record gain adjustment as new configuration |
| Actual Fs too low | ADC overhead/settling, serial block, scheduler | Measure GPIO timing and TX drops; review bandwidth |
| Missing samples | Missed slots, device TX, host queue/disk | Compare seq and END counters, check logs; no interpolation in raw |
| Timestamp wraps/resets | `micros()` overflow or reboot | Check boot/START/END and modular deltas; new segment if reset |
| USB not enumerated | Cable power-only, permission, driver, isolator | List ports, correct cable, verified bridge/isolator; bench only |
| Parser many invalid frames | Baud mismatch, partial line, noise | Verify handshake/config; log raw bytes; bounded parser |
| Pi UI lags | Plot rate, CPU, SD writes | Separate acquisition and plotting; decimate display only |
| CSV stops growing | Disk full, USB drop, writer error | Stop session; preserve partial and report incomplete |
| Sensor/board hot or participant discomfort | Fault or unexpected condition | Immediate stop per safety plan, no resume until reviewed |

Không thêm dây GND, thay jumper, cắm/rút TRS, nối scope hoặc sửa nguồn khi đang gắn người. Mọi thay đổi liên quan safety làm mất hiệu lực approval cấu hình cũ cho đến khi review.

## 14. L. Work Breakdown Structure

### 14.1. RACI đơn giản cho nhóm hai người

Member A: Embedded & Hardware Lead; Member B: Software & Data Lead. Cả hai review chéo. GVHD/người đủ chuyên môn duyệt safety, trường/hội đồng duyệt ethics theo yêu cầu; sinh viên không tự ký thay người có thẩm quyền.

| ID | Task | Owner | Review | Prerequisite | Deliverable / DoD |
|---|---|---|---|---|---|
| HW01 | Inventory and schematic | A | B | None | PCB photos, revision, source map |
| HW02 | Cable/pinout/wiring validation | A | B | HW01 | TRS conflict resolved, mapping evidence |
| HW03 | Power/safety design and review | A + reviewer | GVHD/safety expert | HW01/02 | As-built safety assessment, approval pending until verified |
| FW01 | ENV firmware | A | B | HW01 | Build/upload, synthetic output, counters |
| FW02 | RAW feasibility | A | B | FW01, HW02 | Timer/ADC/transport/alias evidence, go/no-go |
| SW01 | Pi USB and environment | B | A | Pi supply/storage | Serial enumeration, dependency lock |
| SW02 | Acquisition package | B | A | protocol agreement | Parser, reader, writer, session lifecycle, tests |
| SW03 | Dataset schema | B | A | protocol alignment | Samples/manifest/QC schema and examples |
| SW04 | Plot/QC | B | A | SW02/03 | Live monitor, offline QC and metrics |
| VT01 | ENV integration | A+B | Cross-review | HW02, FW01, SW02 | 3-channel bench evidence |
| VT02 | Fault injection | A+B | Cross-review | VT01 | FI test results and deviations |
| VT03 | Long-duration | A+B | Cross-review | Production recorder + VT02 | >=90 min logs, rollover, counters |
| DOC01 | Hardware validation report | A+B | GVHD | VT01–03, FW02 | Evidence registry, decision update |
| ETH01 | Human protocol approval | A+B + GVHD | Authorized body | Safety assessment | Approval references and consent materials |

### 14.2. Relative schedule (10 working days, proposed)

| Day | Member A | Member B | Integration checkpoint |
|---|---|---|---|
| D1 | Inventory, PCB revisions | Pi OS/storage/USB | Shared repo + config |
| D2 | TRS schematic/continuity, power plan | Serial enumeration, schema | Mapping and protocol contract |
| D3 | ENV scheduler and test mode | Parser + validator + unit tests | Synthetic handshake |
| D4 | ADC bench tests | CSV/metadata, start/stop | Single channel then 3 channels |
| D5 | ENV integration | Visualization and QC | ENV bring-up report |
| D6 | RAW timing prototype | Writer queue, fault tests | Throughput and integrity |
| D7 | RAW alias/skew/settling tests | Binary parser design/test vectors | RAW go/no-go preliminary |
| D8 | Long-duration setup | Storage/CPU/QC monitoring | 90 min run(s) on bench |
| D9 | Review timing and power | Review errors/metadata | Repeat failed tests as needed |
| D10 | Documentation and design review | Dataset/QC documentation | Decisions + next tasks |

Không bao gồm thời gian approval, mua vật tư hoặc thu người; không phải deadline cam kết. Nếu chưa giải quyết TRS/nguồn, có thể phát triển synthetic software nhưng không cấp điện cho wiring chưa xác minh.

### 14.3. Procurement priorities

| Item | Priority | Rationale |
|---|---|---|
| Suitable evaluated isolation solution | Safety gate | Need actual model, data/power, leakage review; not a generic USB accessory guarantee |
| DMM | High | Continuity, rail, Vref |
| USB data cable / appropriate Pi PSU / storage | Required if absent | Stable host and transport |
| More electrodes | High before main study | 30 pieces only ~3 full placements |
| Logic analyzer / oscilloscope | Borrow lab | Timing, skew, transient, noise |
| Signal generator / EMG simulator | Borrow lab | Known stimuli and transfer response |
| External ADC | Conditional | Only after resolution/throughput/skew/alias shortfall demonstrated |

No current price or product recommendation asserted. No need to replace UNO/Pi at design stage; conditional on validated requirements.

## 15. Research integration và stage gates

### 15.1. Proposed decision register updates

| ID (candidate) | Decision | Alternatives / rationale | Evidence needed | Status |
|---|---|---|---|---|
| D02 | ENV bring-up then RAW feasibility | ENV simpler; RAW preserves richer information | Datasheet, bench, pilot | Proposed |
| D08 | Electrical safety and ethics gate | No human use until approved | Reviewer/approval evidence | Blocked for human |
| D10 | UNO as MCU, Pi as host | External ADC if needed | Timing and stability | Proposed |
| D11 | ENV-01 200 Hz, 250k baud ASCII | 100 Hz, 115200 baud alternatives | Bench validation | Proposed |
| D12 | RAW-01 2k Hz, 500k baud binary | Other FS/ADC if justified | ADC/alias/skew/transport | Proposed |
| D13 | Device + host monotonic timestamp | Hardware sync if latency needed | Wrap/clock alignment tests | Proposed |
| D14 | Immutable raw + metadata/QC | No silent modification | Hash and manifest tests | Proposed |
| D15 | Resolve TRS pinout conflict before powering | Revision-specific schematic + continuity | Actual board evidence | Pending |

IDs D10–D15 are suggestions, not reserved IDs until project owner confirms. Preserve D01–D09 history and approval field in `RESEARCH_DECISIONS.md`. D03 gesture set and D04 placement stay pending for PROMPT 04. D05–D07 ML/split/channel ablation inherit same-data requirement. D09 edge benchmark requires actual end-to-end timing; do not double-count acquisition window and latency components.

### 15.2. Shared file update plan

- `PROJECT_CONTEXT.md`: verified specification references, actual revision/mapping once measured; limitations and acquisition architecture.
- `RESEARCH_DECISIONS.md`: add candidate decision entries with alternatives, evidence, date, reviewer; do not mark Approved now.
- `EXPERIMENT_PROTOCOL.md`: acquisition profile, time semantics, safety, test order, accepted trial rule, QC and split after review.
- `RESULTS_LOG.md`: add hardware test runs only with real evidence; synthetic/unit tests explicitly labeled.
- `TASK_TRACKER.xlsx`: add HW01–03, FW01–02, SW01–04, VT01–03, DOC01, ETH01 after owners/deadlines agreed.

### 15.3. Stage gates

| Gate | Exit requirement | Status today |
|---|---|---|
| G0 documentation | Specifications and conflict identified, revision evidence collected | Partial: docs reviewed, PCB pending |
| G1 electrical bench | Wiring/net/voltage/current validated | Pending |
| G2 software | Three-channel synthetic + ADC, serial + CSV correct, unit tests | Pending |
| G3 performance | Fs, jitter, loss, rollover, fault tests and selected mode | Pending |
| G4 safety/ethics | Approved actual configuration and human protocol | BLOCKED until approval |
| G5 human pilot | Approved rest/contraction and artifact data, placement decision | Blocked by G4 |
| G6 main dataset lock | Mode/FS/placement/trial/split/exclusion frozen | Pending |

### 15.4. Research claims and handoff to PROMPT 04

This document does not establish novelty, accuracy, F1, subject generalization or deployment latency. Low-channel architecture, channel ablation and cross-session/edge evaluation are candidate research directions; literature review and experimental evidence determine contribution. Preserve train/validation/test split and avoid treating windows as independent subjects. PROMPT 04 should define gesture classes, anatomical targets and placement, number of participants/sessions/trials, electrode budget, randomization, cue duration, fatigue rules, labels, QC exclusion and group splits. Hardware acceptance and human approval are dependencies, not automatically complete because design document exists.

### 15.5. Deliverable register

| Deliverable | Status in v0.2 |
|---|---|
| A Hardware Compatibility Matrix | Document-level, PCB pending |
| B System Block Diagram | Proposed, Mermaid + plain text |
| C Verified Wiring Plan | Model-level interface verified; conductor conflict and as-built verification pending |
| D Power and Safety Checklist | Proposed; no human approval |
| E Sampling Strategy | Derived budgets, measured rates pending |
| F Arduino Firmware Architecture | ENV starter + RAW design, uncompiled |
| G Python Acquisition Architecture | Modules, parser, validator, short bench recorder, offline plot; production queue/live GUI pending |
| H CSV Schema | Samples, metadata, events, QC and manifests proposed |
| I Test Cases | T01–T08 and FI01–FI12 |
| J Acceptance Criteria | AC01–AC18, proposed |
| K Troubleshooting Guide | Bench-oriented matrix |
| L Work Breakdown | A/B roles and 10-day relative plan |

## 16. References và evidence register

URLs are retained for source tracing; relevant source material was rechecked for v0.2 on 01/12/2026 where indicated. Manufacturer documentation supports nominal values only; actual revision and calibration remain pending. The SparkFun direct full guide returned HTTP 403 during recheck; search excerpts and mirrored guide indicate the TRS inconsistency, so schematic/continuity is mandatory. PDF text for R02–R03 was accessible; attempts to render page screenshots failed (not independently visually inspected in this revision). No claim is made that all external schematics were inspected.

| ID | Source | Use / recheck status |
|---|---|---|
| R01 | Advancer Technologies, [MyoWare 2.0 Technical Specifications](https://myoware.com/products/technical-specifications/) | Rechecked: supply, gain, cutoff, modes, manufacturer TRS mapping |
| R02 | Advancer Technologies, [MyoWare 2.0 Advanced Guide](https://myoware.com/wp-content/uploads/2022/03/MyoWare_v2_AdvancedGuide-Updated.pdf), 2022 | PDF text rechecked: RAW bias, gain, analog processing |
| R03 | Advancer Technologies, [MyoWare 2.0 Quick Start Guide](https://myoware.com/wp-content/uploads/2022/03/MyoWare_v2_QuickStartGuide.pdf), 2022 | PDF text rechecked: isolation, electrode hygiene and placement |
| R04 | Advancer Technologies, [Link & Arduino Shields](https://myoware.com/products/link-and-arduino-shields/) | Rechecked: six channels, default 5 V, selector, warning against Cable Shield |
| R05 | SparkFun, [MyoWare 2.0 Link Shield hookup](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/-myoware-20-link-shield) | Search excerpt: REF/GND, PWR, TRS conflict |
| R06 | SparkFun, [MyoWare 2.0 Arduino Shield hookup](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/-myoware-20-arduino-shield) | Search excerpt: PWR, six ports, TRS conflict |
| R07 | Arduino, [UNO R3 documentation](https://docs.arduino.cc/hardware/uno-rev3/) | Rechecked search result: MCU board, 16 MHz, 6 analog inputs |
| R08 | Microchip, [ATmega328P product and datasheet](https://www.microchip.com/en-us/product/ATmega328P) | ADC timing, input range, source impedance; retained reference from PROMPT 03, check actual datasheet revision during build |
| R09 | Arduino, [ArduinoCore-avr](https://github.com/arduino/ArduinoCore-avr) | Reference implementation for analogRead, micros, UART; pin exact installed core version; not rebuilt here |
| R10 | Raspberry Pi, [Hardware documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) | Rechecked: host hardware, GPIO |
| R11 | Raspberry Pi, [Getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html) | Rechecked: Pi 4 supply 5 V, 3 A |
| R12 | Arduino, [Language reference](https://docs.arduino.cc/language-reference/) | analogRead, analogReference, micros, Serial API; reference for build |
| R13 | SparkFun guide reproduced on DigiKey, [Getting Started with MyoWare 2.0](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2996/MyoWare_2.0_Getting_Started_Web.pdf) | Search excerpts, especially printed pp. 41–46; TRS/jumpers; full schematic not confirmed |
| R14 | SparkFun, [Full ecosystem hookup guide](https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all) | Hookup, safety, selector; direct full page 403 at recheck |
| R15 | pySerial, [Documentation](https://pyserial.readthedocs.io/en/latest/) | API reference to consult for implementation; not runtime tested here |

## 17. Appendices — biểu mẫu và checklist

### A1. Inventory / wiring signoff template

```text
Hardware ID:
Manufacturer / model / PCB revision:
Serial number (if appropriate):
Schematic URL / revision / download date:
Cable ID:
Tip actual net:
Ring actual net:
Sleeve actual net:
Continuity test method and instrument:
PWR jumper position:
REF/GND jumper position:
Measured sensor supply / Vref / load current:
Expected ADC port / observed port:
Observed anomalies:
Evidence files:
Operator / date / reviewer:
Bench signoff: Pending / Pass / Fail
Human-use approval: separate document required
```

### A2. Run registration template

```text
Run ID / test IDs / objective:
Date/time / operator / reviewer:
Protocol version / acceptance version:
Hardware revision / power and isolation configuration:
Mode / target FS / baud / firmware and software commit:
ADC reference / mapping / gain:
Stimulus / measurement instrument / environment:
Samples and logs path / SHA256:
Measured Fs received / slot / external reference:
Jitter distribution / skew / gap report:
Missing / parse / TX / scheduler counters:
Noise / clipping / alias metrics:
Deviations / failure / incident:
Acceptance decision and reason:
Status: Pending / Verified / Invalidated
Next action and decision ID:
```

### A3. Readiness checklist for project handoff

- [ ] All hardware IDs/revisions photographed or recorded.
- [ ] TRS contradiction resolved using exact board evidence.
- [ ] Bench power, reference, continuity and mapping pass.
- [ ] Firmware compiled and commit recorded; synthetic test passed.
- [ ] Pi serial handshake, parser and CSV verified.
- [ ] Actual Fs, jitter, skew, ADC range and loss measured.
- [ ] Long-duration test and fault injection passed for selected profile.
- [ ] QC, hashes, metadata and trial manifest documented.
- [ ] RAW/ENV decision reviewed and limitations recorded.
- [ ] Human safety and ethics approval documented separately.
- [ ] Human pilot completed only after approvals; main protocol locked.
- [ ] Evidence registered in `RESULTS_LOG.md`, decisions/tasks proposed for shared files.

### A4. Change log

| Version | Date | Changes | Approval |
|---|---|---|---|
| v0.1 | 30/11/2026 | PROMPT 03 design analysis, proposed ENV/RAW profiles | Not approved |
| v0.2 | 01/12/2026 | Standalone Markdown, TRS evidence conflict, clarified aliasing/clock semantics, bench Python examples, extended schema/tests/gates | Not approved |

### A5. Limitations and explicit decisions

- No physical PCB inspection, current/voltage measurement, signal acquisition, leakage test, compile/upload on UNO or execution on Raspberry Pi has been performed. No empirical PASS, accuracy, F1, latency or safety certification is asserted.
- The conductor assignment in earlier PROMPT 03 was too categorical; v0.2 preserves the manufacturer's statement but blocks conductor-level wiring until conflict resolved. The specified shield-to-shield connection is still supported at design level.
- ENV 200 Hz/250k, RAW 2 kHz/500k, COBS/CRC candidate, threshold table, pilot durations, electrode budgeting assumptions, extra metadata fields, task IDs, A/B assignments and schedule are proposed by the assistant. Group/GVHD must approve or revise before use.
- ENV firmware and Python snippets are reference code. Python short CLI is not production acquisition with asynchronous writer or live UI. RAW firmware/binary parser and production fault recovery are not implemented. Local checks for v0.2: Python syntax parsed for three code blocks; isolated synthetic parser/validator assertions passed for timestamp wrap, sequence gap, END reconciliation, invalid range/length/syntax and duplicate sequence. JSON examples parsed successfully. These are software-only checks, not Arduino/Pi integration or physical tests; real hardware tests remain mandatory.
- Do not use this document alone as a human experiment protocol. Follow current approved version of `EXPERIMENT_PROTOCOL.md` and actual lab safety assessment.
- Model choice for future work: GPT-6.2 High for firmware/software/review, Extra High for complex ADC/architecture review if available; Instant/Medium for simple debugging. Model choice does not replace manufacturer evidence, lab review or real measurements.

**Final status: DESIGN PROPOSED — BENCH VALIDATION PENDING — HUMAN ACQUISITION BLOCKED.**
