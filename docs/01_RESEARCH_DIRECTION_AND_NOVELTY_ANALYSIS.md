# 01 — RESEARCH DIRECTION & NOVELTY ANALYSIS

**Project:** sEMG Hand Gesture Recognition – Graduation Thesis  
**Document ID:** RDNA-01  
**Version:** v1.0 (detailed research proposal)  
**Ngày biên soạn / đối chiếu nguồn:** 01/12/2026  
**Ngôn ngữ:** Tiếng Việt, giữ thuật ngữ chuyên ngành tiếng Anh  
**Owner đề xuất:** A + B (nhóm 2 sinh viên)  
**Trạng thái:** DRAFT / PROPOSED — chưa được GVHD phê duyệt  
**Tài liệu liên quan:** `PROJECT_CONTEXT.md`, `RESEARCH_DECISIONS.md`, `EXPERIMENT_PROTOCOL.md`, `RESULTS_LOG.md`, `TASK_TRACKER.xlsx`.

> **Điều kiện sử dụng:** Đây là bản phân tích định hướng nghiên cứu và tiền khả thi, không phải protocol đã phê duyệt, báo cáo kết quả thí nghiệm, xác nhận an toàn điện hay manuscript sẵn sàng nộp. Chưa có dataset, firmware, sampling logs, accuracy, macro-F1 hoặc latency thực nghiệm được cung cấp. Không có cam kết công bố quốc tế. Mọi thiết kế và ngưỡng đề xuất phải được review trước khi triển khai.

## Mục lục

1. [Executive Summary](#1-executive-summary)
2. [Hardware Feasibility Analysis](#2-hardware-feasibility-analysis)
3. [Five Research Directions & Novelty Verification](#3-five-research-directions--novelty-verification)
4. [Comparative Evaluation Matrix](#4-comparative-evaluation-matrix)
5. [Selected Research Direction](#5-selected-research-direction)
6. [Detailed Research Proposal](#6-detailed-research-proposal)
7. [Twelve-Week Preliminary Roadmap](#7-twelve-week-preliminary-roadmap)
8. [Five Critical Risks](#8-five-critical-risks)
9. [Ten Actions We Should Take First](#9-ten-actions-we-should-take-first)
10. [Phụ lục A — Evidence & References](#phụ-lục-a--evidence--references)
11. [Phụ lục B — Decision Register & Project Handoff](#phụ-lục-b--decision-register--project-handoff)
12. [Phụ lục C — Templates và thuật ngữ](#phụ-lục-c--templates-và-thuật-ngữ)

### Quy ước về bằng chứng và trạng thái

| Nhãn | Ý nghĩa |
|---|---|
| Confirmed (declared) | Nhóm đã khai báo thông tin; chưa đồng nghĩa đã kiểm kê hoặc đo thực tế |
| Documented | Có nguồn kỹ thuật/học thuật hỗ trợ; cần đối chiếu revision và điều kiện áp dụng |
| Proposed | Khuyến nghị hoặc giả định thiết kế, chưa phê duyệt |
| Pending / TBD | Chưa đủ dữ liệu hoặc chưa được quyết định |
| Approved | Được người có thẩm quyền phê duyệt với ngày, phiên bản và bằng chứng |
| Verified | Kết quả đo được kiểm tra theo protocol và lưu evidence |
| Rejected / Invalidated | Loại bỏ hoặc vô hiệu, có lý do và lịch sử |

Không chuyển một thông số từ Documented sang Verified chỉ vì nó xuất hiện trong datasheet. Không chuyển một research gap từ Proposed sang Confirmed chỉ vì chưa tìm thấy công trình giống hệt. Các mã [Hxx] và [Rxx] dẫn đến Phụ lục A; [Pxx] là tài liệu nội bộ, không phải tài liệu peer-reviewed.

---

## 1. Executive Summary

### 1.1. Bối cảnh và mục tiêu

Nhóm thực hiện đồ án đại học với 3 MyoWare 2.0, Arduino UNO R3, Raspberry Pi 4 Model B 8 GB, các shield kết nối và 30 điện cực. Mục tiêu là xây dựng hệ thống nhận dạng cử chỉ tay có kiểm chứng, hoàn thành luận văn, đồng thời đánh giá khả năng phát triển thành nghiên cứu có thể công bố quốc tế. Phần cứng được ưu tiên sử dụng tối đa, chỉ mua thêm khi có căn cứ thực nghiệm hoặc yêu cầu an toàn. Deadline chính thức, ngân sách, năng lực từng thành viên, phê duyệt ethics và điều kiện phòng thí nghiệm vẫn là TBD theo [P01–P04].

### 1.2. Kết luận tiền khả thi

**Có cơ sở kỹ thuật để bắt đầu nghiên cứu Personalized Hand Gesture Recognition với ba kênh sEMG**, nhưng chưa thể khẳng định hệ thống sẽ nhận dạng tốt bất kỳ tập cử chỉ cụ thể nào. Các module hỗ trợ thu tín hiệu analog, UNO có ADC đa kênh, Pi có thể xử lý dữ liệu và chạy inference [H01–H06]. Ba kênh có thể chứa đủ thông tin phân biệt một số trạng thái co cơ; giới hạn về spatial information, crosstalk và domain shift là thực tế cần đánh giá [R02, R04].

| Mức độ thành công | Mục tiêu | Đánh giá ban đầu |
|---|---|---|
| Engineering MVP | Thu ổn định 3 kênh, phân loại 4–5 trạng thái ứng viên, hiển thị kết quả trên Pi | Khả thi có điều kiện |
| Graduation thesis | Có protocol, dữ liệu độc lập, baseline, metrics và hạn chế rõ ràng | Khả thi nếu qua các gate |
| Publishable study | Trả lời một câu hỏi khoa học cụ thể bằng đối chứng và bằng chứng đủ mạnh | Chưa xác nhận; phụ thuộc literature và thực nghiệm |

### 1.3. Hướng nghiên cứu đề xuất

**Primary:** *Calibration-Efficient Cross-Session Hand Gesture Recognition Using Three-Channel Surface Electromyography on Low-Cost Embedded Hardware*.

Câu hỏi chính: khi cùng một người sử dụng lại thiết bị sau khi tháo/dán điện cực, một lượng nhỏ dữ liệu calibration có thể cải thiện hiệu năng bao nhiêu so với frozen model và simple adaptation baselines? Lợi ích có đáng với thời gian, số repetitions và chi phí tính toán không?

**Fallback:** *A Reproducible Low-Channel sEMG Benchmark for Personalized Hand Gesture Recognition*. Tập trung đánh giá các tập con 1/2/3 kênh trên cùng recordings và splits; so sánh LDA/SVM/RF, đo inference trên Pi.

**Novelty warning:** Bài của Shinde, Shete và Mehendale (2026) đã báo cáo pipeline dùng 3 MyoWare trên 13 người qua 3 phiên [R01]. Li et al. đã khảo sát tối ưu số kênh với 24 người [R02]. Cross-session adaptation, few-shot prototypes, electrode placement và embedded inference cũng đã được nghiên cứu [R03–R11]. Vì vậy, không coi số lượng cảm biến, sự kết hợp Arduino–Pi, Random Forest, temporal voting hoặc centroid adaptation là novelty tự thân. Đóng góp khả dĩ là bằng chứng mới về calibration-dose, re-donning và trade-off trong một thiết kế kiểm soát đủ tốt. Cần literature review sâu hơn trước khi chốt claim.

### 1.4. Ưu tiên nguồn lực

1. Electrical safety và ethics trước đo trên người; bench test off-body trước.
2. Xác minh throughput, sampling fidelity, channel skew, clipping và dữ liệu lưu được.
3. Chọn tập cử chỉ và electrode placement qua pilot.
4. Khóa protocol, split strategy và primary outcome trước main study.
5. Baselines đơn giản trước Deep Learning; cross-session là một đóng góp chính, edge deployment là hỗ trợ.
6. Không mở rộng sang robot hand, app, subject-independent full study hoặc optimization nhiều vị trí nếu ảnh hưởng tiến độ nghiên cứu chính.

### 1.5. Quyết định quản lý

Không ghi bất kỳ kết quả dự báo nào vào `RESULTS_LOG.md`. Chỉ cập nhật `RESEARCH_DECISIONS.md` sau review, giữ lịch sử. Roadmap 12 tuần là giả định lập kế hoạch, chưa phải deadline thực tế. Các tài liệu chung hiện hành vẫn là nguồn trạng thái chính thức; bản này không tự động sửa chúng.

---

## 2. Hardware Feasibility Analysis

### 2.1. Inventory và vai trò thiết bị

| Thiết bị | Số lượng khai báo | Vai trò | Trạng thái / cần kiểm tra |
|---|---:|---|---|
| MyoWare 2.0 Muscle Sensor | 3 | Analog front-end: khuếch đại, lọc và xuất RAW/RECT/ENV | Pending kiểm kê, revision, gain, chất lượng |
| MyoWare 2.0 Arduino Shield | 1 | Nhận các tín hiệu qua TRS, đưa về analog inputs của Arduino | Pending revision, nguồn, mapping |
| MyoWare 2.0 Link Shield | 3 | Kết nối sensor với shield, chọn output mode và cấp/ngắt nguồn | Pending switch, tiếp xúc pogo pins |
| TRS-to-TRS cable | 3 | Dẫn nguồn, ground và một analog output theo pinout hệ MyoWare | Pending continuity, đúng loại và pinout |
| Arduino UNO R3 | 1 | ADC, acquisition timebase, serial packetization | Pending actual sampling và serial benchmark |
| Raspberry Pi 4 Model B 8 GB | 1 | Serial host, logging, DSP, ML, edge inference | Pending OS, nguồn, lưu trữ, thermal/load |
| Điện cực | 30 (3 × 10) | Tiếp xúc da theo cấu hình MID/END/REF | Pending loại, hạn dùng, tiêu hao |

MyoWare Arduino Shield có sáu cổng TRS tương ứng các đầu vào analog; UNO R3 có A0–A5. Link Shield chọn một output mode tại một thời điểm; không lấy đồng thời ba mode từ một đường TRS. Đối chiếu revision thực tế, orientation, power jumper và pinout trước khi cấp điện; không suy ra pinout từ hình dạng jack âm thanh [H01–H04]. Không chuyển công tắc chọn RAW/RECT/ENV trên Link Shield khi đang cấp nguồn theo hướng dẫn SparkFun [H02].

### 2.2. Signal path và ranh giới an toàn

```mermaid
flowchart TD
    A[Forearm muscle activity] --> B[3 MyoWare 2.0 sensors]
    B --> C[3 Link Shields + TRS cables]
    C --> D[MyoWare Arduino Shield]
    D --> E[UNO R3: ADC + sequence + timebase]
    E --> F[Reviewed isolation / safe power boundary]
    F --> G[Pi 4: serial receive + raw logging]
    G --> H[QC + preprocessing + windowing]
    H --> I[Feature extraction + inference]
    I --> J[Display + prediction logs]
```

Sơ đồ là kiến trúc logic, không phải wiring diagram đã duyệt. Raspberry Pi 4 không có ADC analog tích hợp phù hợp để thay UNO; Pi là processing node. Không dùng GPIO Pi để đưa trực tiếp analog output vào. Không giả định các đường ground, shield, USB và nguồn đều an toàn vì kết nối được về mặt chức năng.

**Gate 0 — Electrical safety / ethics (bắt buộc):**

- Đối chiếu hướng dẫn nhà sản xuất, đúng revision, nguồn và isolation; người có chuyên môn kiểm tra toàn bộ hệ thống, kể cả máy tính, USB, cáp hiển thị, adapter, thiết bị đo và các đường nối đất khác. USB isolator hoặc nguồn pin riêng lẻ không tự chứng minh an toàn cho phép đo trên người.
- Bench test không gắn người trước; không gắn cảm biến lên người trong cấu hình chưa được đánh giá. Không kết nối oscilloscope hoặc thiết bị đo nối đất vào hệ đang gắn trên người nếu chưa có phương án đã được người có chuyên môn kiểm tra.
- Xác nhận yêu cầu ethics/IRB của trường, consent, tiêu chí dừng, bảo vệ dữ liệu, quyền rút lui. Không dùng thiết bị để chẩn đoán hoặc điều trị; nghiên cứu trên người chỉ khi đủ điều kiện.
- Nếu chưa có phương án an toàn hoặc chưa được phép thu dữ liệu người: dừng human-data acquisition; tiếp tục bench, literature, software tests hoặc public dataset hợp lệ. [P03, H02]

### 2.3. Static và dynamic recognition

| Tiêu chí | Static / sustained gestures | Dynamic / sequential gestures |
|---|---|---|
| Đích phân loại | Tư thế hoặc trạng thái co cơ được giữ | Diễn biến vận động, trình tự, onset/offset |
| Thông tin chính | Distribution, amplitude, features trên đoạn ổn định | Temporal order, duration, velocity-related variability |
| Ground truth | Cue + đoạn giữ ổn định được xác định | Đồng bộ nhãn thời gian, onset reference và chuỗi |
| Baseline | LDA, SVM, Random Forest | HMM, TCN, 1D-CNN, temporal models (tùy bài toán) |
| Rủi ro | Force variability, fatigue, crosstalk | Segmentation, timing jitter, movement speed, transitions |
| Khuyến nghị | Primary scope | Chỉ mở rộng sau khi baseline ổn định |

Một cử chỉ tĩnh vẫn có đoạn chuyển tiếp. Static offline classifier có thể chỉ dùng steady-state segment; nhưng online interface phải được thử ở Rest và chuyển tiếp để đo false activation, delay và prediction stability. Không sử dụng future samples hoặc ground-truth gesture boundaries trong pipeline real-time nếu các thông tin này không có tại thời điểm inference.

### 2.4. Gesture vocabulary ứng viên

| Class | Đặc điểm dự kiến | Ưu tiên / rủi ro |
|---|---|---|
| Rest | Nghỉ cơ tương đối, không chủ động co | Bắt buộc nếu đánh giá continuous inference; dễ bị nhầm với co nhẹ |
| Fist | Co các cơ gấp ngón và đồng kích hoạt cẳng tay | Cao |
| Wrist Flexion | Co nhóm gấp cổ tay | Cao, phụ thuộc posture |
| Wrist Extension | Co nhóm duỗi cổ tay | Cao, phụ thuộc posture |
| Hand Open | Chủ động duỗi ngón, không phải Rest | Ứng viên thứ năm; có thể nhầm Rest/Extension |
| Pinch | Phối hợp ngón cái–trỏ | Optional; dễ bị crosstalk và biến thiên lực |
| Point/V-sign | Điều khiển ngón riêng lẻ | Khó hơn, chưa nên cam kết |
| Swipe/sequence | Chuyển động chuỗi | Ngoài primary scope |

Pilot nên bắt đầu 3 active gestures + Rest (4 classes), cân nhắc Hand Open để thành 4 active + Rest (5 classes). Chọn tập cử chỉ bằng pilot và mục tiêu ứng dụng; khóa trước main study. Không thêm/bớt class sau khi xem final test để nâng score. Không tuyên bố 5 classes khả thi chắc chắn nếu chưa có dữ liệu.

### 2.5. Giới hạn vật lý và sinh lý của ba kênh

- Spatial resolution: mỗi kênh là tín hiệu tổng hợp vùng cơ, không ánh xạ một-một tới từng ngón.
- Crosstalk: tín hiệu cơ lân cận có thể lẫn vào kênh; thêm classifier không thể tái tạo thông tin không được đo.
- Muscle redundancy và co-contraction: nhiều tổ hợp kích hoạt có thể tạo cùng tư thế, hoặc một cơ tham gia nhiều cử chỉ.
- Inter-subject variability: anatomy, mô dưới da, lực, kỹ thuật thực hiện khác nhau.
- Inter-session variability: reattachment, skin-electrode contact, fatigue, posture, gain và environmental interference.
- ADC resolution, analog bandwidth, sampling skew và serial bottleneck có thể làm giảm fidelity độc lập với thuật toán.

Li et al. [R02] khảo sát 63 tập con không rỗng của 6 kênh trên 24 người bằng LOSO với hệ acquisition riêng; 3 kênh đạt 91,65%, 4 kênh 94,44% theo báo cáo. Kết quả 3 kênh có variability đáng kể giữa người. Những số liệu này chỉ thuộc nghiên cứu đó, không phải expected accuracy của MyoWare, không phải target bắt buộc của nhóm và không thiết lập clinical suitability của prototype.

### 2.6. Sensor placement và reproducibility

| Channel | Muscle region ứng viên | Giả thuyết chức năng |
|---|---|---|
| CH1 | Flexor Carpi Radialis (FCR) region | Thông tin liên quan nhóm gấp cổ tay |
| CH2 | Extensor Carpi Radialis (ECR) region | Thông tin liên quan nhóm duỗi cổ tay |
| CH3 | Flexor Carpi Ulnaris (FCU) hoặc Extensor Carpi Ulnaris (ECU) region | Bổ sung hướng hoạt hóa và phân biệt cử chỉ |

Đây là lựa chọn sơ bộ, không phải tọa độ chuẩn hoặc cấu hình tối ưu. Cần kiểm tra anatomical landmarks, muscle palpation, kích thước sensor, electrode snaps và các vùng cơ thực sự tham gia gesture set. Dựa vào hướng dẫn manufacturer và tài liệu anatomy/sEMG [H01–H02, R03–R04]. MID/END theo hướng muscle fibers ở vùng phù hợp; REF theo hướng dẫn thiết bị ở vị trí thích hợp. Tránh suy đoán chỉ từ ảnh. Cố định tư thế, tay đo, orientation; ghi khoảng cách tương đối đến landmark, placement ID và attachment ID. Ảnh chỉ lưu nếu cần và được phép, không đưa dữ liệu nhận diện vào dataset công khai.

Không mặc định rằng tháo/dán lại tạo dịch chuyển đúng một số mm hay là nguyên nhân duy nhất của thay đổi performance. Muốn kết luận tác động của một dịch chuyển xác định, cần đo vị trí và có đối chứng phù hợp. Với MyoWare board-mounted electrodes, geometry và khoảng cách contact bị ràng buộc, khác hệ HD-sEMG có thể chọn electrode subset linh hoạt.

### 2.7. RAW, RECT và ENV

Thông số dưới đây là nominal từ [H01–H02], không phải thông số đo của ba board nhóm đang sở hữu.

| Mode | Signal content | Lợi ích | Giới hạn | Proposed use |
|---|---|---|---|---|
| RAW | Tín hiệu EMG đã khuếch đại/lọc analog, có DC bias | Giữ waveform, signed variation và spectral information trong dải đo | Cần sampling cao, nhiễu, quantization, aliasing | Ưu tiên nếu qua fidelity gate |
| RECT | RAW sau chỉnh lưu toàn sóng | Biên độ dễ khai thác hơn trong một số pipeline | Mất dấu, phổ thay đổi; không dùng ZC như RAW | Optional comparator |
| ENV | Rectified signal làm trơn (envelope) | Dễ quan sát activation, sampling thấp hơn | Mất thông tin nhanh/tần số; filter delay, gain khác | Initial functional validation; fallback |

MyoWare công bố high-pass cutoff khoảng 20,8 Hz, low-pass khoảng 498,4 Hz, các stage first-order; ENV low-pass khoảng 3,6 Hz; RAW có bias gần nửa điện áp cấp theo tài liệu [H01–H02]. Gain và reference phải đối chiếu revision, đo thực; lưu gain/switch setting. Không gán cùng amplitude scale cho ba output.

So sánh hardware modes không đồng thời: phải dùng protocol repeated measures, kiểm soát gain/placement và thứ tự mode; một lần đo RAW khác một lần đo ENV. Software-derived envelope từ RAW là phân tích riêng, không phải tín hiệu ENV hardware đã được đo. Nếu chuyển mode giữa phiên sẽ gây confounding nghiêm trọng cho cross-session primary study; chọn và khóa một mode trước main study. Không áp RAW spectral features cho ENV mặc định.

### 2.8. Arduino UNO R3 — ADC, throughput, sampling

UNO R3 dùng ATmega328P, 16 MHz, 2 KB SRAM, ADC 10-bit và sáu analog inputs [H04–H05]. Một lần `analogRead()` trên ATmega thường mất khoảng 100 µs, giới hạn đơn giản khoảng 10.000 reads/s; không bảo đảm throughput toàn hệ thống. Ba kênh lấy mẫu tuần tự (multiplexed), không đồng thời tuyệt đối.

Với tần số `fs` mỗi kênh, tổng ADC reads/s = `3 × fs`. Frame là nhóm ba mẫu có timestamp/sequence, không phải ba mẫu có cùng thời điểm vật lý.

| Target fs/channel | ADC reads/s | Nyquist | Dữ liệu ADC nếu 3 × uint16/frame | Nhận định |
|---:|---:|---:|---:|---|
| 100 Hz | 300 | 50 Hz | 600 B/s | ENV candidate |
| 200 Hz | 600 | 100 Hz | 1.200 B/s | ENV candidate |
| 500 Hz | 1.500 | 250 Hz | 3.000 B/s | RAW bandwidth bị giới hạn/aliasing risk |
| 1.000 Hz | 3.000 | 500 Hz | 6.000 B/s | RAW Nyquist sát cutoff; benchmark có điều kiện |
| 2.000 Hz | 6.000 | 1.000 Hz | 12.000 B/s | RAW candidate; cần đo fidelity và throughput |

Bảng là phép tính thiết kế, không phải dữ liệu. First-order analog filtering không phải brick-wall filter; tần số cutoff không phải ranh giới tín hiệu bằng 0. 2 kHz/channel tăng khoảng cách đến Nyquist nhưng không tự đảm bảo anti-aliasing; kiểm tra response/noise bằng nguồn thử phù hợp và cấu hình off-body. Digital filtering sau ADC không phục hồi thông tin đã alias.

ADC quantization step lý tưởng: `Vref / 1024`. Với Vref thực là 5 V, bước xấp xỉ 4,88 mV. Đây không phải độ nhạy điện áp tại da: sensor đã khuếch đại tín hiệu và có noise/bias. Cần đo Vref, effective resolution, signal range, clipping, settling khi đổi kênh, offset, channel-to-channel skew và nguồn.

Với serial UART 8N1, 115.200 baud tương đương khoảng 11.520 byte/s lý tưởng. Ở 2.000 frame/s, chỉ 6 byte ADC đã vượt giới hạn này, chưa có framing. Ví dụ frame 16 byte (3 mẫu, sequence, timestamp, overhead) cần 32.000 byte/s, tức 320.000 bit/s ở 8N1. 250.000 baud không đủ cho ví dụ 16 byte/frame; 500.000 baud là candidate để benchmark, không phải tốc độ đã được xác nhận. Có thể dùng block framing để amortize overhead, nhưng phải xử lý reset/wrap, corruption, buffer overrun và timestamp consistency. Tính lại bandwidth theo protocol cuối, USB bridge, isolator và host.

### 2.9. Proposed acquisition design

- Timer-controlled acquisition, ADC conversion theo schedule xác định. Không dùng thời gian host nhận USB packet làm timestamp mẫu duy nhất.
- Binary framing, sequence number, device timestamp hoặc block timebase, integrity check phù hợp. Không in ASCII từng sample trong high-rate main loop.
- Log raw ADC counts và sample sequence; timestamp host dùng monotonic clock để đo interval, wall-clock dùng metadata nếu cần.
- Bounded buffers, không silently drop; ghi loss counters, queue high-water marks, resynchronization events và firmware version.
- Đo fs actual từ timestamps/known timebase và xác nhận independent timing khi có điều kiện. Characterize clock drift, intra-frame skew, jitter distribution (median/p95/max), packet gaps và corruption.
- Bench one channel → three channels → logging đồng thời → stress test lâu đủ để quan sát overflow/thermal/load. Không giả định timing đã ổn vì plot trông mượt.

| Validation ID | Test | Proposed evidence | Trạng thái |
|---|---|---|---|
| HV-01 | Inventory, revision, wiring, nguồn | Checklist, sơ đồ đã review | Pending |
| HV-02 | Safety boundary | Người có chuyên môn ký xác nhận cấu hình | Pending |
| HV-03 | ADC range và bias off-body | Known input, reference voltage, clipping/linearity logs | Pending |
| HV-04 | 1/3-channel timing | Actual fs, skew, jitter logs | Pending |
| HV-05 | Serial integrity | Sequence gaps, corrupted frames, resync counters | Pending |
| HV-06 | Signal fidelity | Off-body test signal, alias/noise/response characterization phù hợp | Pending |
| HV-07 | Sustained recording | Duration, drop, buffer, file integrity | Pending |
| HV-08 | Human pilot (sau Gate 0) | Rest/activation logs, signal QC, separability | Pending |

Ngưỡng nghiệm thu cụ thể là Proposed/TBD. Ví dụ có thể đặt internal target `fs` sai lệch không quá 1% và packet loss không quá 0,1% trong bench 10 phút, kèm không có đoạn mất liên tục vượt giới hạn đã duyệt; phải điều chỉnh theo mục tiêu và đo thực, không coi là tiêu chuẩn y sinh hay đảm bảo dữ liệu usable. Không tự nội suy đoạn mất dài và không giấu loss. Khóa QC criteria trước main study.

### 2.10. Raspberry Pi 4 processing role

Pi nhận binary stream, parse frame, kiểm tra loss, ghi raw data trước preprocessing, chạy rolling buffer, feature extraction, classifier, optional causal smoothing, và hiển thị predicted class. Training có thể thực hiện trên Pi hoặc workstation, nhưng inference benchmark phải thực trên Pi và ghi OS, Python/dependencies, model version, CPU threads, thermal condition, power/load. RAM 8 GB không đồng nghĩa real-time deterministic scheduling.

Không trộn lẫn inference time (model predict), processing time (feature + model), update interval (hop), window length và end-to-end response time. Đo distribution và missed deadlines trên stream thực. Optional dashboard không được làm acquisition mất dữ liệu; tách logging và UI nếu cần.

### 2.11. Vật tư, ngân sách và feasibility gate

Cấu hình ba điện cực trên mỗi MyoWare mặc định → dự toán 9 miếng/lần dán đầy đủ. 30 miếng đủ 3 lần dán đầy đủ (27 miếng), còn 3 miếng theo cách tính bảo thủ; không mặc định tái sử dụng điện cực dùng một lần hoặc dùng chung REF nếu chưa được xác minh về kỹ thuật/an toàn. Dự toán cho 12 người × 3 attachments × 9 = 324 miếng; 16 người tương ứng 432 miếng, chưa pilot và hao hụt. Thêm 10–20% reserve chỉ là phương án ngân sách. Ví dụ 3 pilot participants × 3 attachments × 9 = 81 miếng nữa, nếu dùng full protocol. Same-electrode repeat không tạo attachment mới nếu giữ nguyên đúng protocol. Chốt số lượng theo actual electrode configuration, manufacturer instructions và consent/ethics.

| Hạng mục | Mức ưu tiên | Điều kiện |
|---|---|---|
| Safety/isolation solution phù hợp toàn hệ thống | Bắt buộc trước human measurement | Người có chuyên môn review; không mua chỉ vì quảng cáo isolation |
| Điện cực mới | Thiết yếu cho main study | Tính theo attachments và dự phòng |
| Marker da phù hợp, thước, fixture/cố định | Cao | Placement reproducibility |
| Nguồn, SD card/storage, cáp, phụ kiện | Kiểm kê trước | Mua nếu thiếu hoặc không đạt bench |
| ADC/MCU khác | Có điều kiện | Chỉ nếu RAW target cần thiết và UNO không đạt sau benchmark |
| Sensor thứ tư trở lên, robot hand, GPU | Chưa cần | Ngoài scope hiện tại |

### 2.12. Bảng phân biệt documented và unknown

| Hạng mục | Trạng thái |
|---|---|
| RAW/RECT/ENV, nominal filtering và module functions | Documented [H01–H03]; revision Pending |
| UNO ADC 10-bit/6 analog inputs; Pi xử lý số | Documented [H04–H06] |
| Dây, nguồn, cách ly thực tế và wiring | Pending |
| Actual fs, skew, jitter, loss, ADC range, SNR/clipping | Pending |
| Gesture separability và optimal placement | Pending |
| Cross-session performance, calibration benefit | Pending |
| Accuracy/F1, latency, memory, CPU | Pending — không có kết quả |
| Ethics, participants, deadline, budget | Pending |

**Go/No-Go:** Không mở main study trước khi qua safety/ethics, hardware fidelity và pilot gate. Nếu RAW không đạt, xác định lý do, giảm scope hoặc đổi mode có kiểm soát trước khi khóa protocol; không pha trộn data không tương thích chỉ để đủ sample count.

---

## 3. Five Research Directions & Novelty Verification

### 3.1. Phạm vi rà soát và giới hạn

Đây là targeted literature review phục vụ định hướng, không phải systematic review hay meta-analysis. Bản này kiểm tra lại DOI và metadata của 12 công trình trong phân tích trước bằng publisher/PubMed hoặc trang chỉ mục học thuật; mức đọc khác nhau (full text nếu truy cập được, abstract/metadata nếu không). Không khẳng định đã rà hết Scopus, Web of Science hay IEEE Xplore. Không tạo số PRISMA, số lượng bài screened hoặc quality score giả. Một số URL DOI bị chặn/timeout khi mở trực tiếp, nhưng metadata được đối chiếu qua đường dẫn thay thế; cần đọc full text trước final novelty claim. Chi tiết tại Phụ lục A.

### 3.2. Prior-art matrix

| Ref | Công trình (năm) | Vấn đề đã nghiên cứu | Ý nghĩa cho đề tài | Evidence level lần rà này |
|---|---|---|---|---|
| R01 | Shinde et al. (2026), Frontiers in Rehabilitation Sciences | Low-cost three-channel MyoWare pipeline, multi-session, confidence gating/voting/rejection | Đối chứng gần nhất; không claim hardware combo/voting mới | Publisher full text/abstract |
| R02 | Li et al. (2026), JNER | Minimal channel topology, 24 subjects, LOSO, signal fidelity | Channel reduction đã có bằng chứng mạnh; không chuyển accuracy sang MyoWare | PubMed abstract |
| R03 | Prakash & Kunju (2025), ESWA | Optimized electrode configuration cho wrist wearable EMG | Placement optimization không mới tự thân | Publisher metadata/abstract |
| R04 | Influence of electrode placement (2025), Frontiers in Neuroscience | Placement theo gesture categories, HD-sEMG | Tương tác vị trí/cử chỉ đã được xem xét | Publisher/PubMed metadata |
| R05 | Inter-session domain adaptation (2024), IJNS | Locality preserving, maximum margin, inter-session recognition | Cross-session adaptation đã có prior art | PubMed metadata/abstract record |
| R06 | Multi-user unsupervised transfer (2024), IEEE TNSRE | Unknown calibration gestures, unsupervised transfer | Calibration reduction và cross-user transfer không mới | PubMed record |
| R07 | Few-shot prototype adaptation (2026), Scientific Reports | Few-shot generalizable EMG recognition | Không claim prototype adaptation mới | Publisher/PubMed record |
| R08 | SRM (2026), Sensors | Source reprojection cho cross-day recognition | Đối chứng adaptation nhẹ, cần kiểm tra đúng setup | Publisher/PubMed record |
| R09 | Uncertainty-aware single-channel (2026), MBEC | Low-resource subject-independent classification | Một kênh và subject-independent/rejection đã được nghiên cứu | PubMed record |
| R10 | TinyML for embedded HD-EMG (2024), IEEE EMBC | Embedded real-time và on-device fine-tuning | Edge inference không mới tự thân; hardware khác | IEEE/PubMed record |
| R11 | Zhang et al. (2024), Electronics | Window, overlap, features, channel count, sliding voting | Baseline/parameter/voting prior art | Publisher full text |
| R12 | Atzori et al. (2014), Scientific Data | NinaPro sEMG dataset | Public data, benchmark, reproducibility; khác sensor/protocol | Publisher/PubMed record |

R01 là prior art cần đọc kỹ nhất. Công trình đã có dữ liệu live ba kênh từ 13 người qua ba phiên, đặt cảm biến quanh forearm flexor region, cùng phân tích pipeline và rejection. Cần trích xuất output mode, actual rate, gesture vocabulary, session split, train/test domain, latency definition và calibration design trước khi kết luận điểm khác. Nếu một kết quả train/test riêng trong mỗi domain thì không diễn giải nó như transfer source-to-target. R01 không tự chứng minh phương án của nhóm mới hoặc tốt hơn.

### 3.3. Direction 1 — Low-Channel sEMG Gesture Recognition

**English title:** *A Systematic Evaluation of One-, Two-, and Three-Channel sEMG for Personalized Hand Gesture Recognition Using Low-Cost Hardware*.

**Research problem & motivation:** Xác định đóng góp của từng kênh và tổ hợp kênh vào classification trên cùng dataset; ít cảm biến có thể giảm chi phí, điện cực, preparation và compute. Không assume mỗi kênh tăng accuracy đơn điệu.

**Potential gap:** Hardware/protocol-specific channel contribution, gesture-wise error và stability giữa sessions trong hệ ba MyoWare. Channel ablation nói chung đã có [R02, R11]; gap yếu nếu chỉ trình bày accuracy.

| RQ | Hypothesis |
|---|---|
| D1-RQ1: 1/2/3 kênh khác nhau ra sao? | Ba kênh có thể cải thiện macro-F1 so với một kênh; không giả định monotonic cho mọi subset |
| D1-RQ2: Kênh nào quan trọng với từng class? | Channel contribution phụ thuộc gesture và người |
| D1-RQ3: Trade-off giữa channel count, compute và preparation? | Subset nhỏ có thể cạnh tranh trong tập cử chỉ hạn chế |

**Experiments:** Ghi đồng thời cả ba kênh, tạo 7 non-empty subsets (3 singles, 3 pairs, 1 triple). Cùng trials, splits, features và model-selection budget; chọn subset trên training/validation, không chọn best trên test. Báo cáo cả fixed subsets và validation-selected subset. Offline dropping channels chỉ đo informational contribution; nếu claim giảm thời gian dán/điện năng/serial load, phải đo cấu hình vật lý thực sự tương ứng.

**Expected contributions:** Paired channel-ablation benchmark, per-class confusion, subset sensitivity, reproducible dataset và split manifest. **Hardware:** Rất cao, không cần thêm cảm biến. **Difficulty/risk:** Thấp–trung bình; nguy cơ thiếu scientific novelty. **Publication potential:** Thấp nếu chỉ accuracy, có thể trung bình khi có robust protocol, repeated-session evidence và insight thực nghiệm mới. **Status:** Proposed fallback; novelty chưa xác minh.

### 3.4. Direction 2 — Sensor Placement Optimization

**English title:** *Subject-Adaptive Placement of Three Low-Cost sEMG Sensors for Forearm Gesture Recognition*.

**Problem & motivation:** Cùng số kênh nhưng vị trí khác nhau có thể cho discriminability khác; fixed placement có thể không phù hợp mọi người.

**Potential gap:** Fixed anatomical vs limited personalized placement dưới geometry của MyoWare và calibration budget thấp; phải so với các electrode configuration studies [R03–R04]. Không claim placement optimization mới.

| RQ | Hypothesis |
|---|---|
| D2-RQ1: Placement tác động tới macro-F1 và từng class? | Có interaction placement × gesture |
| D2-RQ2: Best placement có khác giữa người? | Có subject-specific variability |
| D2-RQ3: Short calibration có chọn được placement tốt trên independent trials? | Personalized selection có thể cải thiện fixed baseline |

**Experiments:** 2–3 anatomically documented configurations; repeated measures, counterbalanced order, fixed gesture/force/posture guidance, independent placement-selection và test data. Không dùng cùng recording để chọn best configuration và báo cáo unbiased test. Ghi attachments và fatigue/rest. Chỉ khảo sát các vị trí phù hợp safety/anatomy. **Expected contributions:** Placement sensitivity map, repeatability protocol, evidence về individualized choice. **Hardware:** Cao nhưng tốn điện cực và sessions. **Difficulty:** Trung bình–cao, có confounding bởi order, fatigue và reattachment. **Publication potential:** Trung bình có điều kiện, cần controlled experiment. **Status:** Proposed secondary/future work; không tối ưu placement lớn trong primary study.

### 3.5. Direction 3 — Lightweight Machine Learning for Edge Deployment

**English title:** *Accuracy–Latency–Resource Trade-offs in Edge-Based Three-Channel sEMG Gesture Recognition*.

**Problem & motivation:** Offline accuracy không đảm bảo usable real-time interface; model, feature cost, window và decision smoothing quyết định delay, CPU/RAM và stability.

**Potential gap:** Cross-layer benchmark có cùng input protocol, đo acquisition-to-decision và compute burden trên Pi 4. Embedded EMG và voting đã có [R01, R10, R11]; port một classifier sang Pi không đủ novelty.

| RQ | Hypothesis |
|---|---|
| D3-RQ1: LDA, SVM, RF và optional small CNN trade-off ra sao? | Feature-based models có thể cạnh tranh trên dữ liệu nhỏ |
| D3-RQ2: Window/hop/smoothing tác động response thế nào? | Voting giảm switching nhưng có thể tăng decision delay |
| D3-RQ3: Mode và features tác động resource/accuracy ra sao? | Different modes cho các operating points khác nhau |

**Experiments:** Matched splits, preprocessing, tuning budget; optional window/hop sensitivity; cùng stream replay và live tests, đo p50/p95/p99 processing, memory, model size, CPU, false activations, time-to-stable decision và dropped frames. RAW vs ENV chỉ khi có protocol riêng phù hợp. **Expected contributions:** Pareto benchmark, measured reproducibility. **Hardware:** Rất cao; Pi phù hợp chạy thử. **Difficulty:** Trung bình. **Publication potential:** Thấp–trung bình nếu deployment đơn thuần; tốt hơn nếu trade-off mới có bằng chứng. **Status:** Hướng hỗ trợ primary/fallback.

### 3.6. Direction 4 — Cross-Session Robustness and Minimal Calibration

**English title:** *Calibration-Efficient Cross-Session Hand Gesture Recognition Using Three-Channel Low-Cost sEMG*.

**Problem & motivation:** Source model có thể giảm performance ở phiên mới sau re-donning. Thu lại full training data mỗi lần sử dụng tạo calibration burden. Mục tiêu định lượng liệu ít repetitions có đủ cải thiện và chi phí đổi lại là gì.

**Potential gap:** Joint empirical characterization của re-donning conditions, cross-day transfer, calibration-dose curves, fixed independent target tests và low-cost edge adaptation. Domain adaptation, few-shot adaptation và source reprojection đã có [R05–R08]; R01 có repeated-session MyoWare data. Gap cần được kiểm chứng trực tiếp, không phải thuật toán mới tự thân.

| RQ | Hypothesis |
|---|---|
| D4-RQ1: Within-session vs same-day re-donning vs cross-day giảm bao nhiêu? | Performance có thể giảm ở phiên mới |
| D4-RQ2: k = 0/1/2/3 calibration repetitions/class ảnh hưởng thế nào? | Labeled calibration có thể cải thiện frozen baseline |
| D4-RQ3: Shrinkage centroid adaptation có lợi gì so với pooled retraining? | Một số cấu hình nhẹ đạt trade-off cạnh tranh |
| D4-RQ4: Effect có nhất quán giữa người/condition? | Heterogeneity giữa participants và sessions |

**Experiments:** Source session training, same-day re-donning, cross-day, optional same-electrode control; fixed target held-out trials; paired calibration-dose comparison; subject-level effect/CI; measured compute/calibration burden. **Expected contributions:** Controlled repeated-session dataset, transfer-gap characterization, calibration-efficiency curves, baseline comparison, edge evidence. **Hardware:** Cao; vật tư và ethics là điều kiện. **Difficulty/risk:** Trung bình–cao. **Publication potential:** Tương đối tốt nếu có insight vượt mô tả thông thường, đủ evidence và không lặp nguyên prior art. **Status:** Primary Proposed.

### 3.7. Direction 5 — Subject-Independent Gesture Recognition

**English title:** *Evaluating Subject-Independent Hand Gesture Recognition with Sparse Three-Channel sEMG and Limited User Adaptation*.

**Problem & motivation:** Generalization sang người hoàn toàn chưa thấy giúp giảm training riêng; khác anatomy/placement tạo domain shift lớn.

**Potential gap:** Calibration-free vs limited adaptation trên hardware ít kênh; single-channel subject-independent và multi-user/few-shot đã có [R06–R07, R09]. Không dùng study personalized làm bằng chứng subject-independent.

| RQ | Hypothesis |
|---|---|
| D5-RQ1: LOSO vs personalized performance? | Personalized có thể tốt hơn trong protocol này |
| D5-RQ2: Training cohort size ảnh hưởng generalization? | Thêm người có thể cải thiện, không bảo đảm monotonic |
| D5-RQ3: Few-shot target-user adaptation có giảm gap? | Labeled calibration có thể cải thiện zero-shot |

**Experiments:** Participant-disjoint LOSO outer folds, inner group tuning, target-user calibration/test tách độc lập, learning curve theo số training participants. Không chia ngẫu nhiên windows across participants. **Expected contributions:** Cross-user benchmark, heterogeneity, zero/few-shot comparison. **Hardware:** Cao về tương thích, thấp hơn về feasibility thực nghiệm. **Difficulty/risk:** Cao; recruitment, calibration và statistical power. **Publication potential:** Có ý nghĩa nhưng khó đủ bằng chứng trong 12 tuần/2 người. **Status:** Future work; nếu đủ cohort có thể exploratory LOSO nhưng không là primary.

### 3.8. Novelty verification: claim–evidence–boundary

| Claim dự kiến | Đã nghiên cứu? | Evidence còn thiếu | Cách chứng minh/giới hạn |
|---|---|---|---|
| Nhận dạng cử chỉ với 3 MyoWare + Arduino | Có [R01] | Không phải gap | Engineering replication; không claim first |
| Tối ưu số kênh/vị trí | Có [R02–R04] | Kết quả trong hardware/protocol cụ thể | Paired controlled benchmark, không claim universal optimum |
| Edge inference/voting | Có [R01, R10–R11] | Latency/resource trên cấu hình nhóm | Measured engineering evidence |
| Cross-session adaptation/few-shot | Có [R05–R08] | Dose, conditions, target split, baseline khác biệt với prior art | Paired study; novelty chỉ có điều kiện |
| Centroid shrinkage update | Phương pháp cổ điển, prototype adaptation đã có | Chưa chứng minh lợi ích/khác biệt | Baseline comparison, không claim algorithmic novelty |
| Joint calibration-effort + re-donning + edge burden trong low-cost setup | Chưa đủ bằng chứng để xác nhận gap | Full-text comparison, search log, pilot/main study | Potential empirical contribution; có thể bị bác bỏ |
| Generalization cho bệnh nhân/amputees | Không được kiểm tra trong study đề xuất | Clinical cohort, protocol riêng | Không claim clinical efficacy |

### 3.9. Search protocol chuyển giao cho Chat 02

Dùng IEEE Xplore, PubMed, Scopus/WoS nếu trường có quyền, Google Scholar để citation chasing, publisher/Crossref để xác minh DOI. Ưu tiên 2022–01/12/2026 và foundational papers trước đó. Đề xuất các query:

```text
(sEMG OR "surface electromyography") AND ("hand gesture" OR "myoelectric control") AND ("low channel" OR "three channel" OR sparse OR MyoWare)
(sEMG OR EMG) AND ("cross-session" OR "inter-session" OR "cross-day" OR "electrode shift" OR redonning) AND (calibration OR adaptation OR transfer)
("few-shot" OR "prototype adaptation" OR "centroid adaptation") AND (EMG OR myoelectric)
(EMG AND "hand gesture") AND ("electrode placement" OR "channel selection")
(EMG AND "gesture recognition") AND (embedded OR TinyML OR "Raspberry Pi") AND (latency OR "real-time")
```

Screening: peer-reviewed journal/conference, sEMG hand/forearm gesture recognition, mô tả sensor/channels, population, protocol và evaluation; loại duplicate, irrelevant modalities, abstract không đủ căn cứ cho quantitative comparison. Preprint có thể ghi riêng, không gọi peer-reviewed. Lưu query, database, ngày tìm, inclusion/exclusion, DOI, full text availability, exact split, data access/license, mode/fs, electrode geometry, participant/session/trial counts, adaptation target data và metrics. Đọc cả công trình không ủng hộ hypothesis. Snowball references/citations của R01/R02/R05–R08. Không so sánh accuracy giữa datasets như leaderboard nếu protocol khác nhau.

---

## 4. Comparative Evaluation Matrix

### 4.1. Scoring rubric

Điểm 1–5, 5 thuận lợi nhất. Với complexity, data difficulty và completion risk, đảo chiều để 5 = dễ/rủi ro thấp. Điểm là expert judgment đề xuất, không phải probability of publication. Giả định 12 tuần, 2 thành viên, hardware hoạt động, được phép nghiên cứu người và có kinh phí vật tư thiết yếu. Nếu các giả định không đúng, phải chấm lại.

| Criterion | Weight (%) | Score 1 | Score 3 | Score 5 |
|---|---:|---|---|---|
| Scientific novelty potential (N) | 25 | Trùng prior art | Gap hẹp, cần kiểm chứng | Gap rõ, testable, có căn cứ literature mạnh |
| Technical feasibility (F) | 15 | Thiếu khả năng kỹ thuật | Khả thi cần tối ưu đáng kể | Baseline khả thi với năng lực/thiết bị hiện có |
| Hardware compatibility (H) | 10 | Cần đổi nhiều thiết bị | Cần bổ sung có điều kiện | Dùng được cấu hình hiện có (sau gate) |
| Experimental simplicity (E) | 10 | Nhiều biến, khó kiểm soát | Repeated measures vừa phải | Ít điều kiện, thiết kế đơn giản |
| Data collection ease (D) | 10 | Recruitment/session rất khó | Cần nhiều buổi có kiểm soát | Dataset nhỏ/cùng trial ablation |
| Reproducibility (R) | 10 | Khó tái lập/thiếu metadata | Có protocol nhưng nhiều biến | Thiết kế rõ, split và evidence dễ tái lập |
| Publication potential (P) | 15 | Chỉ demo | Có empirical question, evidence còn thiếu | Đóng góp mạnh, có thiết kế kiểm chứng |
| Low completion risk (K) | 5 | Khả năng trễ/không hoàn thành cao | Có fallback | Ít phụ thuộc và scope nhỏ |
| **Total** | **100** | | | |

Công thức: `Score = Σ(weight_j × rating_j) / 5` (thang 0–100 về mặt chuẩn hóa; với rubric 1–5, điểm thực có thể từ 20–100).

### 4.2. Matrix

| Direction | N | F | H | E | D | R | P | K | Weighted score /100 | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Low-Channel | 2 | 5 | 5 | 5 | 5 | 4 | 2 | 5 | 74 | 2 |
| Placement | 3 | 4 | 5 | 2 | 2 | 3 | 3 | 3 | 63 | 4 |
| Edge ML | 2 | 5 | 5 | 4 | 4 | 4 | 3 | 4 | 72 | 3 |
| Cross-Session | 4 | 4 | 5 | 3 | 3 | 4 | 4 | 3 | 77 | 1 |
| Subject-Independent | 3 | 2 | 5 | 2 | 1 | 3 | 3 | 2 | 54 | 5 |

```text
Cross-Session       77  ###################
Low-Channel         74  ##################
Edge ML             72  ##################
Placement           63  ################
Subject-Independent 54  ##############
```

Giải thích: Low-Channel dùng cùng trials, ít data burden nhưng novelty thấp. Edge ML tận dụng Pi, song deployment đã phổ biến. Placement có thêm confounders/attachments. Cross-Session cân bằng câu hỏi thực tế và khả năng triển khai; điểm N/P = 4 chỉ là optimistic working assumption. Subject-Independent có hardware phù hợp nhưng recruitment/power hạn chế. Tất cả điểm H = 5 phản ánh architecture, không xác nhận electrical safety.

### 4.3. Sensitivity analysis

Khoảng cách giữa Cross-Session và Low-Channel chỉ 3 điểm. Nếu Cross-Session novelty giảm từ 4 xuống 3 do literature, tổng từ 77 xuống 72, thấp hơn Low-Channel 74. Nếu chỉ publication potential giảm từ 4 xuống 3, tổng thành 74, hòa Low-Channel. Nếu cả hai giảm, tổng thành 69. Vì vậy chọn primary là quyết định có điều kiện, không nên trình bày như kết quả khách quan tuyệt đối. Khi ưu tiên completion hơn novelty hoặc ethics/recruitment chậm, fallback có thể là lựa chọn tốt hơn. Safety là hard gate, không được bù bằng điểm số cao ở tiêu chí khác.

---

## 5. Selected Research Direction

### 5.1. Primary direction (Proposed)

**Calibration-Efficient Cross-Session Hand Gesture Recognition Using Three-Channel Surface Electromyography on Low-Cost Embedded Hardware.**

Trọng tâm: *personalized cross-session transfer*, cùng người nhưng khác phiên, không phải subject-independent. Giữ một fixed acquisition mode/placement protocol. Test frozen model từ source session trên independent target repetitions; so với adaptation có calibration budget xác định. Đánh giá performance recovery, variability, calibration time và compute. Edge inference là secondary engineering objective. Channel ablation là optional secondary study nếu không ảnh hưởng primary.

**Lý do:** Phù hợp toàn bộ hardware; domain shift có ý nghĩa ứng dụng; câu hỏi định lượng có thể bác bỏ; không cần neural network mới; có baseline đơn giản và fallback; có thể báo cáo negative findings nếu protocol đáng tin. Tuy vậy, literature đã có nhiều kết quả liên quan: hướng này chỉ nên khóa khi Chat 02 xác định được gap và reviewer/GVHD đồng ý.

### 5.2. Fallback (Proposed)

**A Reproducible Low-Channel sEMG Benchmark for Personalized Hand Gesture Recognition.**

Dùng cùng 3-channel recordings để đánh giá 7 subsets, fixed trial splits, LDA/SVM/RF, per-class metrics và Pi runtime. Nếu chỉ có một vài người, kết quả là case study/pilot, không suy rộng population. Không chuyển sang cross-subject hoặc thêm phức tạp để bù thiếu dữ liệu. Nếu không thể đo trên người hợp lệ, dùng public dataset có license phù hợp cho algorithmic benchmark và off-body engineering validation; nói rõ không phải MyoWare human-data validation.

### 5.3. Scope boundaries & switching rules

| In scope | Out of scope / optional |
|---|---|
| 3 sensors; fixed mode; 4–5 candidate states | Nhiều ngón độc lập, 15–20 gestures, dynamic sequence |
| Personalized repeated-session study | Large-cohort subject-independent study |
| LDA/RF/SVM, simple adaptation | Transformer/LSTM lớn hoặc architecture novelty ép buộc |
| Same-day + cross-day re-donning | Extensive placement optimization |
| Independent offline tests và Pi continuous inference | Robot hand/clinical prosthesis efficacy |
| Reproducible code/metadata | Public data release nếu consent/license không cho phép |

Switch primary → fallback nếu (i) literature làm gap không đủ rõ và không thể sửa research question hợp lý; (ii) recruitment hoặc repeated sessions không đủ theo plan được duyệt; (iii) hardware chỉ đạt một mode/pipeline hẹp nhưng vẫn đủ dữ liệu hợp lệ; (iv) deadline thực tế không hỗ trợ multi-session. Không dùng fallback để bỏ qua safety, ethics, leakage hoặc QC. Quyết định do GVHD/nhóm phê duyệt, ghi decision log.

---

## 6. Detailed Research Proposal

### 6.1. Research title

**English:** Calibration-Efficient Cross-Session Hand Gesture Recognition Using Three-Channel Surface Electromyography on Low-Cost Embedded Hardware.

**Tiếng Việt:** Nghiên cứu nhận dạng cử chỉ tay liên phiên sử dụng ba kênh điện cơ bề mặt và hiệu chuẩn ít dữ liệu trên phần cứng nhúng chi phí thấp.

**Working short name:** 3-Channel sEMG Cross-Session Calibration Study. Tiêu đề mô tả nghiên cứu, không khẳng định phương pháp đã đạt robustness.

### 6.2. Problem statement

sEMG biểu diễn muscle activation và có thể dùng suy luận motor intent, nhưng phân bố feature thay đổi khi sensor được dán lại hoặc khi đo ở ngày khác. Một classifier huấn luyện từ source session có thể không giữ performance. Với 3 kênh, mất thông tin do spatial sampling và thay đổi electrode contact có thể làm vấn đề trầm trọng hơn. Cần đánh giá mức độ transfer degradation và hiệu quả của small labeled calibration set dưới cùng protocol.

### 6.3. Motivation

Within-session results thường không trả lời câu hỏi sử dụng lại thiết bị. Full retraining có thể tốn thời gian và làm giảm usability. Một lightweight adaptation method có thể là giải pháp thực dụng nếu chứng minh được lợi ích so với frozen và simple retraining, trên target data chưa thấy. Study này hướng đến bằng chứng về robustness và calibration effort chứ không chỉ demo hoặc maximum offline accuracy.

### 6.4. Research objectives

| ID | Objective | Deliverable |
|---|---|---|
| O1 | Xây dựng và xác minh 3-channel acquisition | Hardware validation logs và firmware version |
| O2 | Thiết lập personalized baselines | Independent within-session metrics, confusion matrices |
| O3 | Đo re-donning/cross-day transfer gap | Paired subject-level estimates và CI |
| O4 | Đánh giá calibration dose | Curves k=0/1/2/3 trên fixed target test |
| O5 | So sánh adaptation methods công bằng | Frozen, normalization, calibration-only, pooled, centroid update |
| O6 | Đo edge behavior trên Pi 4 | Runtime, memory, latency và continuous prediction logs |
| O7 | Tạo nghiên cứu tái lập | Protocol, manifest, split IDs, code, data sharing statement |

### 6.5. Research questions and hypotheses

| ID | Research question | Testable hypothesis (Proposed) | Endpoint |
|---|---|---|---|
| RQ1/H1 | Source → target giảm thế nào sau re-donning/cross-day? | Macro-F1 frozen cross-session thấp hơn within-session | Paired difference theo participant và condition |
| RQ2/H2 | Calibration ít repetitions có giúp không? | k>0 cải thiện so với k=0 trong setting xác định | Paired calibration gain |
| RQ3/H3 | Candidate adaptation có cạnh tranh với pooled retraining? | Có thể đạt trade-off tốt hơn về burden/compute với performance cạnh tranh | F1, calibration time, adaptation runtime |
| RQ4/H4 | Effect có đồng nhất giữa người? | Có inter-subject variability | Individual effects, dispersion, CI |
| RQ5/H5 | Pi đáp ứng real-time target nội bộ? | Lightweight pipeline có thể xử lý kịp hop interval | Processing p95/p99, missed deadline, latency |

**Primary endpoint đề xuất:** subject-level macro-F1 trên cross-day target test. Primary contrast ứng viên: M4 tại k=2 vs M0 frozen (cùng test trials); k=2 là lựa chọn lập kế hoạch, chưa được duyệt, không chọn sau khi nhìn final test. Nếu GVHD chọn contrast khác, ghi trước main study. Same-day và dose curves là secondary/exploratory tùy plan. H3 không tuyên bố non-inferiority/equivalence nếu chưa định trước margin, power và test phù hợp.

### 6.6. System architecture & acquisition configuration

```mermaid
flowchart LR
    A[3-channel sEMG] --> B[UNO ADC and packetization]
    B --> C[Reviewed safe transport]
    C --> D[Pi raw recorder]
    D --> E[QC and causal preprocessing]
    E --> F[Window and feature extraction]
    F --> G[Classifier or adapted LDA]
    G --> H[Optional causal decision smoothing]
    H --> I[Prediction and timing logs]
    D --> J[Immutable raw files and manifest]
    J --> K[Grouped offline evaluation]
    K --> L[Versioned model and scaler]
    L --> G
```

| Parameter | Candidate value | Status / evidence |
|---|---|---|
| Channels | 3 | Declared inventory; hardware Pending |
| Mode | RAW preferred, ENV fallback | Proposed; fidelity gate |
| fs/channel | 2 kHz RAW target; ENV 100–200 Hz candidate | Proposed; actual measure required |
| ADC | UNO 10-bit; Vref measured | Documented + Pending reference |
| Serial | Binary framing, sequence, timebase | Proposed; baud/format after benchmark |
| Window/hop | 250 ms / 50 ms (80% overlap) | Proposed; validate only on development data |
| Gesture set | Rest + Fist + Flexion + Extension (+ Hand Open) | Proposed; pilot gate |
| Participants | 12–16 adults target for planning | Proposed; ethics/power/resource check |
| Attachments | Source, same-day re-donning, cross-day | Proposed |
| Primary classifier | LDA with regularized covariance if needed | Proposed |
| Comparators | SVM, RF; simple adaptation baselines | Proposed |

At 2 kHz, 250 ms = 500 samples/channel; hop 50 ms = 100 samples/channel. At ENV 200 Hz, corresponding 50 and 10 samples. Không dùng cùng sample-count window khi fs thay đổi mà không điều chỉnh duration. Không đổi mode/fs giữa main study sessions. Ghi exact versions và measured values.

### 6.7. Preprocessing và feature extraction

1. Preserve raw file, checksum, manifest; audit sequence gaps, timestamps, ADC range, clipping, flatline và artifacts.
2. RAW: xác định DC bias phù hợp; filtering bổ sung chỉ nếu có căn cứ. Causal pipeline để deploy; nếu offline zero-phase filtering, ghi rõ không tương đương online và không filter qua ranh giới train/test.
3. RECT: kiểm tra baseline/rectification và amplitude features. ENV: features về mean/variance, amplitude, slope tùy protocol; không diễn giải phổ ENV như muscle RAW spectrum.
4. Split theo repetition/session trước windowing và trước fit preprocessing. Giữ full trial (active + paired rest/transitions nếu có) trong một partition. Không window qua trial boundaries cho offline labeled dataset.
5. Segment steady-state theo protocol trước, tránh dùng cue time như onset thật. Continuous real-time evaluation là một điều kiện riêng, dùng stream đầy đủ.
6. Fit thresholds, scaler, feature selection trên training folds; target normalization chỉ dùng calibration/reference segments được phép. Không dùng toàn target test distribution để fit normalization trong inductive experiment.

RAW time-domain feature candidates, với `x_i` là centered signal trong window N mẫu:

| Feature | Formula/definition | Ý nghĩa |
|---|---|---|
| MAV | `sum(abs(x_i))/N` | Average activation magnitude |
| RMS | `sqrt(sum(x_i^2)/N)` | Amplitude/power proxy |
| WL | `sum(abs(x_(i+1)-x_i))` | Waveform variation |
| ZC | Count sign changes with amplitude threshold | Oscillation-related measure; RAW only |
| SSC | Count slope sign changes with threshold | Local variation; threshold suppress noise |

3 × 5 = 15 features trong baseline RAW; MAV và RMS có thể tương quan. Ngưỡng ZC/SSC dựa development noise, không tuned trên final test. WL và count features phụ thuộc fs/window; giữ điều kiện nhất quán hoặc định nghĩa normalization. Optional variance, median/mean frequency chỉ khi RAW acquisition fidelity đủ, window/spectral resolution thích hợp và có research question cụ thể. Không feature fishing sau test.

### 6.8. Classifier baselines

| Model | Vai trò | Hyperparameter control |
|---|---|---|
| LDA | Lightweight linear baseline, class means/covariance dễ cập nhật | Solver/shrinkage, scaler fit source only |
| RF | Nonlinear ensemble baseline | Number/depth of trees, min leaf, seed |
| SVM | Margin-based baseline | Kernel, C, gamma; scaling |
| Optional small 1D-CNN | Comparator nếu có thời gian/dữ liệu | Architecture, training budget, early stopping trên validation |

Dùng cùng trial partitions, metrics, class handling và tuning budget hợp lý. Không dùng nhiều windows từ một trial như n độc lập. Chọn hyperparameters qua inner grouped validation hoặc pilot/development cohort. Final test khóa; mọi model selection log commit/config/seed. Khi comparing calibration methods chính, dùng cùng underlying LDA và feature space để tách tác động adaptation khỏi model family.

### 6.9. Candidate calibration method

Source LDA class mean `mu_c_source`, covariance `Sigma_source`, priors được fit ở source training. Với k labeled repetitions/class ở target, tính centroid cho từng repetition rồi trung bình theo repetitions để tránh trial dài có trọng số quá lớn, nếu protocol yêu cầu.

```text
mu_c_target(k) = average(repetition-level feature centroids for class c)
lambda(k) = k / (k + kappa), kappa > 0
mu_c_adapt(k) = (1 - lambda(k)) * mu_c_source + lambda(k) * mu_c_target(k)
```

Tại k=0, dùng source model trực tiếp, không tính centroid target không tồn tại. Giữ source covariance và priors cố định trong M4 để kiểm tra mean adaptation; regularize covariance trên source nếu cần. Thực hiện trong cùng source feature coordinate system. Có thể dùng discriminant score:

```text
delta_c(x) = x^T Sigma_source^-1 mu_c_adapt
             - 0.5 mu_c_adapt^T Sigma_source^-1 mu_c_adapt
             + log(prior_c)
```

Dùng numerical solver phù hợp thay vì nghịch đảo trực tiếp không ổn định. Kappa và lựa chọn feature phải chốt từ development data. Đây là simple shrinkage update, không phải claim phát minh mới. Nếu kết hợp normalization, định nghĩa variant M4+norm riêng, kiểm soát cùng data budget, không nhập chung mọi lợi ích vào một method không ablate được.

| ID | Method | Data permitted | Purpose |
|---|---|---|---|
| M0 | Frozen source model | Source training only | Primary control |
| M1 | Session-level normalization | Predefined target reference segment, no target gesture labels | Test normalization benefit; report extra data/time |
| M2 | Calibration-only retraining | k labeled target repetitions/class | Target-only simple baseline; undefined for k=0 |
| M3 | Pooled retraining | Source training + k target repetitions/class | Supervised simple adaptation baseline |
| M4 | Shrinkage centroid adaptation | Source model + k target repetitions/class | Lightweight candidate |
| M4+norm | Optional combination | Same permitted reference segment and labeled budget as relevant comparator | Ablation if enough time |

M1 không phải zero-target-data dù không dùng target gesture labels; nếu reference segment có hướng dẫn Rest, phải mô tả assumption và thời gian. M2 với k=1 có thể ill-conditioned; dùng prespecified regularized training hoặc báo cáo không fit được, không bỏ selectively. M3 thống nhất sample weighting để tránh source windows áp đảo calibration; lựa chọn bằng development data. Tại k=0, M0 là đối chứng và M4 trùng M0; không giả tạo score cho M2. Mọi method dùng chính xác target held-out set. Không lấy future test windows làm unlabeled target adaptation nếu không định nghĩa transductive setting riêng.

### 6.10. Participants, ethics và sample size

Planning target 12–16 healthy adult volunteers, không phải power-justified minimum. Pilot 2–3 người chỉ nếu được phép và an toàn; ưu tiên tách pilot/development khỏi confirmatory cohort hoặc ghi rõ nếu overlap và hạn chế inference. Hai thành viên nhóm không đại diện quần thể. Không extrapolate sang amputees, người bệnh hoặc clinical efficacy.

Cần ethics determination theo quy định trường, consent tự nguyện, participant code, quyền rút, data retention, quy trình dừng nếu khó chịu/kích ứng, bảo mật. Không lưu PII trong research manifest; identity key nếu cần lưu riêng với quyền hạn chế. Quy định trước inclusion/exclusion, dominant hand/hand used, posture, participant instructions và nghỉ. Không dùng consent là thay thế safety review.

Sample-size planning: dùng pilot để ước lượng SD của paired subject-level macro-F1 difference và practical effect of interest, thống nhất primary contrast, alpha/power, expected attrition; tính size phù hợp bằng phương pháp paired test hoặc simulation. Công thức xấp xỉ tham khảo `n ≈ [(z_(1-alpha/2)+z_(1-beta))*SD_diff/delta]^2` chỉ dùng khi giả định phù hợp, không thay thế power analysis. Không bịa SD/delta. Nếu không đủ nguồn lực đạt n cần thiết, ghi exploratory, CI rộng và không tuyên bố absence of effect từ p>0.05.

### 6.11. Gesture and recording protocol candidate

- Gesture classes: 3 active + Rest bắt đầu; optional Hand Open sau pilot. Ghi định nghĩa Rest và Hand Open chủ động, tránh nhãn trùng.
- Standardize hand/forearm posture, movement range, cue timing, effort instructions; không yêu cầu co tối đa kéo dài nếu chưa có lý do và protocol được duyệt.
- Một repetition ứng viên: cue/prepare (nếu cần), 2 s sustained gesture, 3 s rest/recovery; timing và fatigue checks được pilot xác nhận. Gesture order random/counterbalanced theo rounds; nghỉ giữa blocks đủ và ghi lại.
- Mỗi round chứa một repetition/class theo order đã định; explicit Rest trials hoặc predefined rest segments để đo Rest. Nếu dùng rest segment từ active trial, rest và active part phải cùng group split. Có thể dùng explicit Rest trial cho cân bằng lớp; không nhân số windows để làm giả n.
- 8 rounds/block là planning value. Với 4 active classes, mỗi block có 32 active reps; thêm 8 explicit Rest trials nếu protocol chọn 5 class trials/round, tổng 40. Giữa ba blocks có 120 class trials/người (5 classes, không tính optional control). Đây là planning arithmetic, chưa phải actual dataset count.
- Labels log cue time, planned gesture, observed deviations, onset reference nếu đo được. Không gọi cue-to-prediction delay là physiological onset-to-decision delay.

### 6.12. Session structure and transfer comparisons

| Day | Session/block | Attachment | Role |
|---|---|---|---|
| Day 1 | S1-A | Initial | Source training/validation + within-session held-out test |
| Day 1 | S1-C (optional) | Same electrode, no removal | Short-term drift control; record matched interval if possible |
| Day 1 | S1-B | Remove and reapply | Same-day re-donning target |
| Day 2+ | S2 | New attachment | Cross-day target (primary) |

S1-A candidate split: 5 rounds source training, 1 round validation, 2 rounds within-session test. Một validation round có thể không đủ cho tuning; ưu tiên inner grouped CV trong source training hoặc development/pilot cohort, ghi chính xác và giữ test riêng. Có thể đổi số rounds trước lock nếu power/QC yêu cầu. Không tối ưu hyperparameters trên hai held-out rounds.

S1-B/S2: rounds 1–3 calibration pool, rounds 4–8 fixed target test. Nested k=1 uses first round, k=2 first two, k=3 all three; k=0 none. Same test rounds cho mọi method/dose. Lựa chọn sequential calibration phản ánh thực tế nhưng có thể bị order/drift; ghi rõ và cân nhắc calibration subset sensitivity chỉ trong prespecified analysis, không chọn best subset từ test. Nếu S1-C dùng, định nghĩa calibration/test role trước; không vô tình train source bằng optional target control.

```text
Source S1-A:  [train train train train train] [val] [within-test within-test]
Target S1-B:  [cal1  cal2  cal3] [fixed test x5]
Target S2:    [cal1  cal2  cal3] [fixed test x5]
                              ^ never fit using the held-out target test
```

So sánh within vs target phản ánh session-associated degradation, không chứng minh causal effect riêng electrode shift. Same-electrode control có thể giúp phân biệt short-term drift với re-donning-associated change nhưng time/order/fatigue vẫn confound. Ghi thời gian giữa blocks, placement deviation, contact condition, sensor gain, posture và environmental changes. Nếu cần causal electrode-shift study, thiết kế riêng có randomized/counterbalanced matched controls.

### 6.13. Dataset schema and traceability

Giữ schema tương thích [P03]. Raw sample CSV (hoặc binary raw gốc + deterministic export):

```csv
sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc
```

Không tạo dòng số liệu giả trong results. `sample_seq` tăng theo frame, xử lý reset/wrap; device timestamp và host monotonic timestamp ghi clock type/units, không mặc định đồng bộ. ADC counts nguyên, không chuyển sang µV sinh lý nếu thiếu gain/reference calibration. Frame đọc tuần tự, lưu channel order/skew metadata.

| Manifest field | Purpose |
|---|---|
| subject_id / session_id / attachment_id / trial_id / round_id | Grouped evaluation và audit |
| gesture_label / condition | Ground truth và session condition |
| file_path / seq_start / seq_end / raw_hash | Mapping tới raw samples |
| sensor_mode / sensor_revision / channel_mapping / placement_id | Hardware configuration |
| fs_target_hz / fs_measured_hz / adc_reference_v / gain_setting | Acquisition interpretation |
| cue timing / observed onset reference / rest duration | Label/time alignment |
| firmware_commit / software_commit / protocol_version | Reproducibility |
| quality_flags / exclusion_reason / reviewer | QC and provenance |
| approval_reference | Ethics/consent tracking without PII |

Proposed directory structure:

```text
project/
  firmware/
  acquisition/
  configs/
  data/
    raw/          # immutable, access-controlled
    manifests/    # sessions, trials, QC, hashes
    splits/       # frozen grouped partitions
    processed/    # derived outputs, versioned
  src/            # features, training, adaptation, inference
  experiments/    # run configs and outputs
  reports/        # figures, tables, thesis
  docs/           # approved protocol, decisions, research analysis
```

Data availability phải phù hợp consent/license. Có thể share anonymized features, split scripts hoặc synthetic demo nếu raw data không được phép; không gọi pseudonymization là anonymization tuyệt đối. Lưu environment/dependency versions, Git commit, seed, run ID, split ID và data checksum. Mọi exclusion có rule/reason, không loại participant chỉ vì score thấp.

### 6.14. Data leakage prevention checklist

- [ ] Assign source/target and grouped trial splits before creating overlapping windows.
- [ ] All windows of one repetition (including paired Rest/transitions) in one partition.
- [ ] Feature scaler, thresholds, model selection and filtering boundaries obey train/calibration permissions.
- [ ] No target test labels or test statistics in adaptation/hyperparameter search.
- [ ] Fixed held-out target tests for all k and methods; identical eligible recordings.
- [ ] Participant-disjoint outer folds for any optional subject-independent analysis.
- [ ] Development/pilot decisions documented before main data lock.
- [ ] Test set accessed only according to prespecified evaluation; deviations logged.
- [ ] Causal online pipeline uses no future samples or oracle boundaries.
- [ ] Audit with script assertions and independent teammate review.

Potential leakage examples: random split overlapping 250 ms windows with 50 ms hop; z-score fitted on whole dataset; select best channel from test; tune kappa using target held-out data; filter continuously across train/test boundaries; reuse rejected test trials as calibration. All invalidate or change the interpretation of evaluation; report and rerun with correct partitions.

### 6.15. Evaluation metrics and statistical plan

**Primary:** macro-F1 per participant on fixed cross-day test; aggregate across participants (equal participant weighting unless prespecified otherwise). Report window-level and trial-level aggregation separately; trial-level majority or other rule fixed in advance, not cherry-picked. For online application, measure stream metrics separately.

```text
Precision_c = TP_c / (TP_c + FP_c)
Recall_c    = TP_c / (TP_c + FN_c)
F1_c        = 2 * Precision_c * Recall_c / (Precision_c + Recall_c)
Macro-F1    = mean(F1_c over all prespecified classes)
Balanced accuracy = mean(Recall_c over classes)
Session gap = F1_within - F1_frozen_target
Gain_k = F1_adapt(k) - F1_frozen_target
```

Định nghĩa zero-denominator handling và class eligibility trước. Confusion matrix: raw counts + normalized per true class. Với rejection, không chỉ báo accuracy của accepted samples: report coverage, rejected fraction, overall outcomes và false activation. Rest false activation có thể báo fraction of rest windows và/hoặc event rate per minute theo định nghĩa event cố định. Không dùng optional smoothing tuned on final stream.

Calibration effort: `k × number_of_classes` labeled repetitions, total acquisition+cue/rest/setup time nếu thuộc calibration workflow, reference segment time, adaptation runtime riêng. Ví dụ k=2 với 5 classes là 10 labeled trials, nếu Rest được thu như trial riêng. Không gọi 10 trials = 10 samples (mỗi trial có nhiều samples/windows). Không báo chỉ 2 s × trials mà bỏ thời gian nghỉ nếu claim user burden.

Statistics: paired participant-level difference, mean/median, SD/IQR, individual effect plots và 95% CI (participant-level bootstrap hoặc phương pháp phù hợp). Paired permutation/sign-flip test chỉ khi giả định và design phù hợp; ghi test choice trước, exact/simulation settings, seed. Primary comparison prespecified; secondary dose/method comparisons multiple-testing control như Holm nếu có inferential claims; exploratory label cho các phân tích còn lại. Với small n, CI và raw individual effects quan trọng; bootstrap không thay thế recruitment/power. Không coi thousands of windows là thousands of participants. Không tuyên bố no effect chỉ từ p>0.05. Không tuyên bố non-inferiority/equivalence nếu không có prespecified margin/design.

**Suggested reporting tables (empty until measured):**

| Condition | Method | k | n participants | Macro-F1 mean / CI | Calibration time | Status |
|---|---|---:|---:|---|---|---|
| Cross-day | M0 | 0 | TBD | Not measured | Not measured | Pending |
| Cross-day | M4 | 2 | TBD | Not measured | Not measured | Pending |
| Same-day | M3 | 1 | TBD | Not measured | Not measured | Pending |

Planned figures: per-subject paired lines; calibration-dose curve with uncertainty; within vs target confusion matrices; QC flow and exclusions; latency distributions; resource/performance Pareto plot; optional 7-subset ablation. Không tạo figures có simulated performance và trình bày như data thật.

### 6.16. Edge deployment and real-time validation

Đo trên Raspberry Pi 4 với versioned preprocessing/model, bounded ring buffer và monotonic clock. Window length 250 ms không nhất thiết bằng observed onset delay; rolling window/hop và detector behavior quyết định phần delay. Model inference p95 dưới 50 ms là candidate engineering target, nhưng full per-hop processing cũng cần kịp 50 ms nếu dùng hop đó. Ghi CPU%, RSS/peak RAM, model size, clock/thermal/load, duration, packet loss và missed updates.

| Metric | Measurement |
|---|---|
| Acquisition throughput / jitter | Device sequence/timebase, independent timing check khi có |
| Transport / parsing | Host receive/parse timing; không suy ra one-way latency nếu clocks chưa đồng bộ |
| Feature processing | Monotonic elapsed per window |
| Model inference | `predict` elapsed, warm-up và steady state tách biệt |
| Smoothing/decision | Extra delay to stable decision, policy fixed |
| End-to-end response | Defined onset/reference → stable output/display; explicit measurement method |
| Runtime stability | Long stream, missed deadlines, losses, thermal behavior |

Không cộng trùng window delay với measured end-to-end interval. Nếu không đo được onset thật, gọi đúng tên cue-to-decision (bao gồm human reaction time) hoặc replay-to-output latency. Offline presegmented accuracy không chứng minh continuous live reliability. Dùng replay benchmark và live evaluation sau safety/ethics; report khác nhau. Không dùng prediction điều khiển thiết bị nguy hiểm hoặc clinical actuator trong MVP.

### 6.17. Expected contributions — engineering vs scientific

| Engineering contribution | Candidate scientific contribution (conditional) |
|---|---|
| 3-channel acquisition, firmware và QC | Quantification of session-associated degradation under documented conditions |
| Serial/data logging, metadata, split tooling | Calibration-dose vs cross-session gain on fixed target tests |
| LDA/SVM/RF inference on Pi | Comparison of lightweight adaptation with simple retraining, including limits |
| Reproducible scripts, visualization | Subject-level heterogeneity and calibration-effort–performance trade-off |
| Optional channel-subset benchmark | Channel-specific insight nếu literature/empirical evidence đủ mạnh |

Không tự nhận algorithmic novelty từ class mean update. Evidence mới có thể là negative findings nếu thiết kế và controls đủ mạnh, ví dụ calibration không ổn định giữa người; không ép improvement. Dataset release chỉ là contribution nếu có documentation, consent/license và đủ utility.

### 6.18. Reviewer objections and responses

| Reviewer question | Response cần có bằng chứng |
|---|---|
| Three-channel recognition is not novel | Cite R01/R02; define exact question beyond hardware count |
| Calibration/adaptation already exists | Full-text claim comparison R05–R08, matched baselines |
| How does this differ from Shinde et al.? | Explain dose-based source→target transfer with frozen comparator, fixed tests, session conditions; verify prior design before claim |
| Small n / inflated window count | Power planning, participant-level inference, CI, limitations |
| Test leakage | Frozen manifest, group assertions, scaler/tuning logs |
| Reattachment uncontrolled | Landmark documentation, attachment IDs, matched control if feasible, causal limitation |
| Insufficient RAW bandwidth | Actual fs, anti-aliasing characterization, jitter/drop/clipping evidence |
| Why not DL? | Resource constraint and strong simple baselines; optional matched comparator if meaningful |
| Calibration fairness | Same k trials, target tests, preprocessing permissions; time and compute measured |
| Real-time claim unsupported | Defined online latency, coverage, false activation, long-run logs |
| Healthy adults ≠ patients | Limit to healthy participants and studied gestures/setup |
| Missing data/exclusions bias results | Prespecified QC, participant flow, exclusion reasons, sensitivity |
| Results cannot be reproduced | Code/configs/manifest/checksums/dependencies/data-sharing statement |

### 6.19. Publication strategy

**Level 1: Thesis-quality study (mandatory).** Reliable acquisition, safe/ethical data collection, transparent baseline and grouped evaluation, measured engineering limitations. Complete thesis even if adaptation fails.

**Level 2: Conference-oriented study (conditional).** A focused question, direct prior-art comparison, repeated sessions, credible paired results, sufficient evidence, reproducible artifacts. Consider biomedical engineering/signal processing/embedded systems venues whose scope matches actual contribution. No acceptance guarantee.

**Level 3: Journal extension (conditional).** May require larger cohort, more independent days, replicated placements, external validation, stronger adaptation comparator or method contribution. Select venue after results and scope; check official author guidelines, publication fees, review process and ethics/data policies when deciding. Do not claim Q1/IEEE acceptance or indexing without verification.

Proposed paper outline: Introduction (problem/gap) → Related Work (direct comparison) → Methods (hardware fidelity, participants, protocol, split, calibration) → Results (actual data only) → Discussion (effect, practical burden, limitations, comparison) → Conclusion → Ethics/Data/Code statements. Avoid broad prosthetic/clinical claims. Public dataset benchmarking may validate ML implementation, not cross-hardware transfer without dedicated evidence.

### 6.20. Minimum viable prototype (MVP)

| Deliverable | Acceptance criterion candidate | Evidence |
|---|---|---|
| Safety + bench | Approved safe configuration before human use | Safety/ethics records, HV logs |
| Acquisition | 3 channels with known fs, sequence, integrity | Raw files, timing/QC report |
| Gesture set | At least 4 distinct states selected via pilot | Pilot report, protocol lock |
| Baseline | Independent trial test, macro-F1/confusion | Split manifest, run logs |
| Pi inference | Continuous processing, known latency | Timing/CPU/RAM logs |
| UI | Predicted class and signal/QC status | Demo/video if consent permits |
| Reproducibility | Rerun scripts + metadata + versions | Git commit and documentation |

Candidate internal targets: independent within-session macro-F1 ≥0.75, model inference p95 <50 ms, full pipeline meets chosen hop deadline and QC thresholds. These are illustrative acceptance goals, not measured results, scientific standards or publication conditions. Set targets with GVHD after pilot and before main test; if not met, report honestly and narrow scope rather than alter labels/split to pass.

### 6.21. Minimum publishable study (MPS) — readiness checklist

- [ ] Ethics determination/approval, consent, safe setup confirmed.
- [ ] Measured acquisition fidelity, actual fs, loss, jitter, QC and limitations.
- [ ] Multiple participants and independent recording days appropriate for research question; sample-size justification or explicit exploratory scope.
- [ ] Prespecified source/target transfer evaluation, independent trial groups.
- [ ] Frozen model and simple supervised adaptation baselines.
- [ ] Fixed target test, calibration budget and leakage audit.
- [ ] Participant-level paired effects, uncertainty, transparent exclusions.
- [ ] Calibration burden and actual edge performance measured if claimed.
- [ ] Direct novelty comparison with nearest prior art, gap still defensible.
- [ ] Reproducible protocol/code/config/split and appropriate data availability statement.

Checklist completion is necessary evidence planning, not sufficient proof of novelty, statistical power or acceptance. Main study may reveal no useful improvement; report limits. Do not promote experimental status to Verified without evidence review.

---

## 7. Twelve-Week Preliminary Roadmap

### 7.1. Work packages

12 weeks from project start is a planning horizon, not confirmed calendar deadline. Adjust after ethics approval timing, academic deadlines, member availability and supply budget. No human pilot until Gate 0 passes.

| Week | Work package | Owner proposed | Deliverable | Dependency / acceptance |
|---:|---|---|---|---|
| 1 | Inventory, official documentation, safety/ethics, targeted literature | A+B | Hardware inventory, risk register, literature matrix | Correct revisions; reviewer/approval process identified |
| 2 | Off-body wiring/bench, firmware and serial logging | A lead, B review | Bench capture and timing logs | No human attached; sequence/frame tests |
| 3 | 1/3-channel benchmark, RAW/ENV feasibility, long-run QC | A lead | HV report | Known fs/loss/skew; Gate 0 before any human measurement |
| 4 | Pilot (only after approval), gesture/placement selection, power planning | A+B | Pilot report, locked protocol | Gate 1: safe hardware + pilot + gap review |
| 5 | Recruit and collect source/re-donning recordings | A+B | Session manifests + raw files | Approved protocol and QC after each visit |
| 6 | Continue same-day and cross-day data collection | A+B | Repeated-session data | Track attrition and attachments |
| 7 | Complete collection, finalize deviations/exclusions | A+B | Dataset v1 candidate | No silent data deletion |
| 8 | Dataset audit, group split, freeze manifest/features plan | B lead, A review | Frozen dataset/splits | Gate 2: data sufficiency, leakage audit |
| 9 | LDA/RF/SVM source baseline and cross-session transfer | B lead | Baseline runs | Configs/seeds/metrics, no test tuning |
| 10 | Calibration doses, adaptation comparisons, statistics | B lead | Primary analysis tables/figures | Fixed tests, paired effects, uncertainty |
| 11 | Pi live/replay inference, latency/resource, robustness checks | A lead, B review | Deployment benchmark + result audit | Gate 3: verified evidence |
| 12 | Thesis, figures, limitations, reproducibility, manuscript assessment | A+B | Thesis package, publication decision | Results traceable, scope/claims reviewed |

### 7.2. Division of responsibility

| A — Hardware/acquisition lead | B — Research/ML lead | Shared |
|---|---|---|
| Inventory, electrical safety coordination, firmware, timing, QC | Literature, protocol design, feature/ML pipeline, split audit | Ethics, participant scheduling, data collection, decisions |
| Serial logger, raw storage, Pi deployment, latency | Baselines, calibration experiments, statistics, figures | Cross-review each other's artifacts, thesis writing |
| Hardware limitations report | Model/generalization limitations report | Novelty verification, final claim review |

A/B labels are proposed, skills and actual availability TBD. Each task has evidence path, due date and reviewer once approved. Use `TASK_TRACKER.xlsx` to assign approved tasks; this document does not edit it.

### 7.3. Milestone gates

| Gate | Timing | Go condition | No-Go / mitigation |
|---|---|---|---|
| G0 | Before any human test | Safe configuration and ethics requirements fulfilled | Off-body work/public data only |
| G1 | End week 4 | Valid hardware, pilot separability, chosen mode/classes, protocol + novelty reviewed | Fix acquisition; RAW→ENV only before lock; narrow question |
| G2 | End week 8 or earlier if recruitment issue | Enough valid sessions/participants for stated claims; frozen splits | Switch to fallback/exploratory, report shortfall |
| G3 | End week 11 | Evidence traceable, tests fair, uncertainty and online metrics measured | Report negative/uncertain results; do not invent improvement |
| G4 | Week 12 | Thesis complete; manuscript claims match evidence | Defer submission or propose extension, no publication promise |

Review each week: completed evidence, blockers, resource status, protocol changes, risk and next task. If research approval takes longer, shift schedule rather than rush data collection. Early switch decision before week 8 if known impossible to recruit or schedule cross-day sessions.

---

## 8. Five Critical Risks

| Risk ID | Critical risk | Likelihood/impact (qualitative planning) | Mitigation and stop rule | Owner proposed |
|---|---|---|---|---|
| K1 | Electrical safety / ethics failure | Unknown likelihood; critical impact | Expert safety review, approved procedure, off-body first. Stop human tests until resolved. | A+B + qualified reviewer |
| K2 | Inadequate acquisition (aliasing, clipping, loss, skew) | Medium–high until bench; high impact | HV tests, measured fs, robust packetization, QC. No main study with unknown fidelity. | A |
| K3 | Poor placement / unstable data | Medium–high; high impact | Landmarks, standardized preparation, pilot, record gain/condition; choose manageable gestures; do not exclude by score. | A+B |
| K4 | Leakage/confounding/statistical pseudoreplication | Medium; critical scientific impact | Trial/session grouped splits, fixed test, controls, participant-level inference, independent audit. Invalidate leaked runs. | B + A review |
| K5 | Weak novelty / insufficient recruitment / scope creep | High until gap and resources reviewed; high impact | Full-text comparison, single primary question, realistic sample plan, early fallback; report limitations. | A+B + GVHD |

Additional dependency: electrode supply and safe-power hardware; log as blockers under K1/K2/K3. Data privacy and loss prevention are mandatory throughout. Do not assign numeric risk probabilities without evidence.

### 8.1. Failure scenarios and response

| Scenario | Decision |
|---|---|
| 2 kHz/channel cannot be sustained | Measure bottleneck, improve framing/schedule, assess lower bandwidth/mode with honest limitation; new ADC/MCU only if justified |
| Signals indistinguishable across 5 classes | Pilot check labels/placement/QC; reduce to 4 classes or revise candidate set before lock |
| Calibration benefit inconsistent | Report individual effects/CI, compare controls; no test-driven selection |
| Only 2–3 participants available | Case study/pilot; no population-level or subject-independent conclusion |
| Existing study matches proposed gap | Narrow question with genuine difference or use reproducible replication/thesis fallback; no false first claim |
| Human study not permitted | Off-body engineering + licensed public dataset benchmark, clearly separate evidence |

---

## 9. Ten Actions We Should Take First

| Priority | Action | Owner proposed | Definition of done / evidence |
|---:|---|---|---|
| 1 | Read and archive official hardware documentation | A | Revision-specific resource list, module functions, pinout/source checklist |
| 2 | Resolve safety/ethics requirements | A+B | Qualified reviewer, safety plan and ethics determination; no human test before G0 |
| 3 | Inventory and budget essential supplies | A+B | Actual hardware condition, electrode reserve, safe-power needs, missing accessories |
| 4 | Off-body assemble candidate signal chain | A | Reviewed wiring/power plan, bench continuity and function test |
| 5 | Implement minimal acquisition firmware and logger | A | Binary parser/sequence/timebase tests, versioned source code |
| 6 | Benchmark sampling integrity | A, B review | One/three channels, actual rate, drop, skew/jitter and sustained logging evidence |
| 7 | Draft experimental protocol and consent materials | B+A | Gesture candidates, placement metadata, split, QC, consent/ethics submission as applicable |
| 8 | Conduct safe pilot and review separability | A+B | G0 pass, pilot dataset/flags, proposed mode/class/placement lock |
| 9 | Complete direct literature comparison | B | R01/R02/R05–R08 full-text extraction, broader search log and claim matrix |
| 10 | Lock research question, analysis and Go/No-Go plan | A+B + GVHD | Approved decision register, protocol version, primary contrast, baseline budgets and timeline |

Actions 1–3 and literature can run in parallel. Action 8 is conditional on G0. Action 9 should begin immediately and finish before G1, not be postponed until after data collection. Checklist:

- [ ] A01 official documentation & revision review
- [ ] A02 electrical safety & ethics
- [ ] A03 inventory/budget
- [ ] A04 off-body assembly
- [ ] A05 firmware/logger
- [ ] A06 sampling integrity
- [ ] A07 protocol/consent
- [ ] A08 approved pilot
- [ ] A09 literature matrix
- [ ] A10 supervisor-approved research plan

**Final assessment:** Build reliable acquisition → establish credible personalized baselines → quantify cross-session degradation → evaluate minimal calibration fairly → measure edge behavior → report reproducible evidence. Do not start with a complex deep model or make a novelty claim before knowing data and literature. Primary direction is Proposed; fallback preserves graduation feasibility. Actual results remain absent.

---

## Phụ lục A — Evidence & References

### A.1. Hardware / manufacturer documentation

Các links là điểm đối chiếu, không xác nhận revision board thực tế hoặc an toàn toàn hệ thống. Technical specs và SparkFun guide được đối chiếu bằng trang web/metadata trong lần biên soạn; cần lưu bản tài liệu đúng revision trước wiring.

| ID | Resource | URL | Use |
|---|---|---|---|
| H01 | Advancer Technologies, MyoWare technical specifications | https://myoware.com/products/technical-specifications/ | Nominal modes, filters, module specs |
| H02 | SparkFun, Getting Started with the MyoWare 2.0 Muscle Sensor Ecosystem | https://learn.sparkfun.com/tutorials/getting-started-with-the-myoware-20-muscle-sensor-ecosystem/all | Module connections, mode selection, safety warnings; actual revision review required |
| H03 | SparkFun, MyoWare 2.0 Link Shield | https://www.sparkfun.com/myoware-2-0-link-shield.html | One selected analog mode, TRS, switches |
| H04 | Arduino UNO Rev3 official hardware documentation | https://docs.arduino.cc/hardware/uno-rev3/ | Board specs, ADC and pin mapping |
| H05 | Arduino reference (analogRead) | https://github.com/arduino/reference-en/blob/master/Language/Functions/Analog%20IO/analogRead.adoc | 10-bit ADC, approximate ATmega analogRead time |
| H06 | Raspberry Pi official documentation | https://www.raspberrypi.com/documentation/ | Pi platform, GPIO and host integration |

### A.2. Research bibliography (12 DOI records)

DOIs below were rechecked against publisher/PubMed/index records on 01/12/2026. Where direct DOI/full-text access failed, use the alternative record; metadata confirmation is not full methodological appraisal. For formal IEEE bibliography, import DOI metadata into Zotero/BibTeX and check author order, journal, volume, issue, pages/date against final publisher record. Titles are listed to make retrieval unambiguous; some entries omit full author lists rather than invent them.

| ID | Citation / exact title | DOI | Alternative verified record | Access / interpretation boundary |
|---|---|---|---|---|
| R01 | Shinde, Shete & Mehendale (2026). Confidence-gated temporal voting for EMG-based prosthetic arm control: a low-cost end-to-end pipeline with quantified rejection behaviour. *Frontiers in Rehabilitation Sciences*. | https://doi.org/10.3389/fresc.2026.1864998 | [Publisher](https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2026.1864998/full) | Full article available; closest hardware and repeated-session prior art; extract exact protocol before final claim |
| R02 | Li, Liu, Shangguan & Zhang (2026). How few channels suffice? A hierarchical validation framework for minimal-channel wearable sEMG in upper-limb rehabilitation gesture recognition. *Journal of NeuroEngineering and Rehabilitation*, 23, 247. | https://doi.org/10.1186/s12984-026-02039-x | [PubMed](https://pubmed.ncbi.nlm.nih.gov/42286700/) | Abstract confirmed; 24 participants, six-channel candidate pool, LOSO, custom acquisition; no transfer of numerical results to MyoWare |
| R03 | Prakash & Kunju (2025). An optimized electrode configuration for wrist wearable EMG-based hand gesture recognition using machine learning. *Expert Systems with Applications*. | https://doi.org/10.1016/j.eswa.2025.127040 | [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0957417425006621) | Publisher/index metadata; need full protocol extraction |
| R04 | Influence of electrode placement on the recognition of different gesture categories using high-density sEMG (2025). *Frontiers in Neuroscience*, 19, 1750792. | https://doi.org/10.3389/fnins.2025.1750792 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/41531754/) | Publisher/PubMed record; HD-sEMG geometry differs from MyoWare |
| R05 | sEMG-Based Inter-Session Hand Gesture Recognition via Domain Adaptation with Locality Preserving and Maximum Margin (2024). *International Journal of Neural Systems*. | https://doi.org/10.1142/S0129065724500102 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/38369904/) | PubMed record; inter-session domain adaptation prior art |
| R06 | EMG-based Multi-User Hand Gesture Classification via Unsupervised Transfer Learning Using Unknown Calibration Gestures (2024). *IEEE Transactions on Neural Systems and Rehabilitation Engineering*. | https://doi.org/10.1109/TNSRE.2024.3372002 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/38427548/) | PubMed record; multi-user calibration is different from personalized cross-session |
| R07 | Few-shot prototype adaptation for generalizable electromyography gesture recognition (2026). *Scientific Reports*, 16, 12546. | https://doi.org/10.1038/s41598-026-40352-6 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/41794879/) | Publisher/PubMed metadata; direct full-text access restricted in this check; need exact adaptation comparison |
| R08 | SRM: A Source-Reprojection Module for Cross-Day sEMG Gesture Recognition (2026). *Sensors*, 26(12), 3870. | https://doi.org/10.3390/s26123870 | [Publisher](https://www.mdpi.com/1424-8220/26/12/3870) / [PubMed](https://pubmed.ncbi.nlm.nih.gov/42356843/) | Record confirmed; cross-day method prior art, extract cohort/method |
| R09 | Uncertainty-Aware Single-Channel Surface EMG Classification for Low-Resource Hand Gesture Recognition: A Subject-Independent Evaluation (2026). *Medical & Biological Engineering & Computing*. | https://doi.org/10.1007/s11517-026-03704-y | [PubMed](https://pubmed.ncbi.nlm.nih.gov/42946884/) | Record confirmed; low-resource and subject-independent, different evaluation setting |
| R10 | TinyML for Real-Time Embedded HD-EMG Hand Gesture Recognition with On-Device Fine-Tuning (2024). *IEEE EMBC*. | https://doi.org/10.1109/EMBC53108.2024.10781755 | [IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/10781755) / [PubMed](https://pubmed.ncbi.nlm.nih.gov/40039349/) | Conference record; HD-EMG embedded prior art |
| R11 | Zhang et al. (2024). Improving sEMG-Based Hand Gesture Recognition through Optimizing Parameters and Sliding Voting Classifiers. *Electronics*, 13(7), 1322. | https://doi.org/10.3390/electronics13071322 | [Publisher](https://www.mdpi.com/2079-9292/13/7/1322) | Full text accessed; window/overlap/channel/features and voting prior art |
| R12 | Atzori et al. (2014). Electromyography data for non-invasive naturally-controlled robotic hand prostheses. *Scientific Data*, 1, 140053. | https://doi.org/10.1038/sdata.2014.53 | [Publisher](https://www.nature.com/articles/sdata201453) / [PubMed](https://pubmed.ncbi.nlm.nih.gov/25977804/) | Dataset record; check dataset-specific licensing/protocol before reuse |

### A.3. Internal project documents

| ID | File | State reviewed |
|---|---|---|
| P01 | `PROJECT_CONTEXT.md` v1.0 | Draft: inventory declared, architecture candidate, no verified hardware/data, deadlines/skills/budget TBD |
| P02 | `RESEARCH_DECISIONS.md` v1.0 | Draft: D01–D09 Proposed/Pending; no approved scientific decisions |
| P03 | `EXPERIMENT_PROTOCOL.md` v1.0 | Draft: Gate 0, all acquisition/gesture/recruitment thresholds TBD, sample/manifest schema |
| P04 | `RESULTS_LOG.md` v1.0 | Empty run registry, no verified accuracy/F1/latency or experimental data |
| P05 | `TASK_TRACKER.xlsx` | Related project tracker; not audited or modified in this document creation task |

### A.4. Evidence limitations and editorial decisions

- The original analysis was used as the basis; this detailed version preserves the nine requested sections, five research directions, primary/fallback choice and weighted scores.
- Rechecked the 12 DOI records, but did not conduct an exhaustive database search or independently appraise every full text. Some direct DOI pages blocked access; alternative records listed. The novelty gap remains potential, not established. Exact protocol details for papers with limited access were intentionally not filled in.
- Expanded safety gate, serial bandwidth example, fixed primary contrast candidate, participant-level analysis, same-electrode control caveat and decision handoff. These are proposed improvements, not user-approved decisions. Primary contrast k=2, target values, 8 rounds, participants and roles are planning assumptions requiring review.
- Retained 12-week horizon as proposed, not an official deadline. No hardware was operated, no ethics approval checked directly with institution, no experiment executed. No actual metrics provided or invented.
- No edits to the five shared project files. The separate report can be uploaded alongside them and approved decisions later transferred using the register below.

---

## Phụ lục B — Decision Register & Project Handoff

### B.1. Proposed updates to existing decision IDs (not applied)

| ID existing | Proposed update | Current status remains | Evidence needed / approver |
|---|---|---|---|
| D01 | Primary personalized cross-session calibration; fallback low-channel benchmark | Proposed | Full-text matrix, GVHD approval |
| D02 | RAW preferred if 2 kHz/channel candidate passes; ENV fallback, mode locked | Pending | HV logs, safety and fidelity review |
| D03 | Rest/Fist/Flexion/Extension; optional Hand Open | Proposed | Pilot separability, protocol lock |
| D04 | FCR/ECR + FCU or ECU regions as candidates | Pending | Anatomy, manufacturer geometry, pilot/landmarks |
| D05 | LDA primary adaptation backbone; RF/SVM baselines | Proposed | Development protocol, fair comparison |
| D06 | Trial-group split, personalized source→target, fixed target tests | Proposed | Manifest and independent leakage audit |
| D07 | 7 channel subsets on same data; optional secondary/fallback | Proposed | Prespecified ablation, same splits |
| D08 | Hard safety/ethics gate before human measurement | Pending | Institutional determination, qualified safety review |
| D09 | Pi measured inference/processing/decision timing | Proposed | Runtime logs, latency reference definition |

Additional decision proposals (IDs provisional; check existing register before assigning): RDNA-P01 primary contrast cross-day M4 k=2 vs M0; RDNA-P02 12–16 planned participants with pilot-based power review; RDNA-P03 3 attachments per person; RDNA-P04 candidate 250/50 ms window/hop; RDNA-P05 Go/No-Go fallback criteria. Do not mark Approved until reviewer/date/evidence recorded. If changed, preserve prior entry and reason.

### B.2. Handoff to other project chats

| Chat | Input from this document | Expected output |
|---|---|---|
| 02 Systematic Literature Review | R01–R12, gap claims, query plan | Full-text extraction matrix, search log, confirmed/rejected gap with limits |
| 03 Hardware & Signal Acquisition | HV-01–08, mode/fs/serial targets, G0 | Reviewed wiring/safety procedure, measured benchmark, decision D02 |
| 04 Dataset & Experiment Design | Participants, sessions, repetitions, metadata, split | Approved protocol, ethics status, sample plan, data schema |
| 05 Signal Processing & ML | Features, LDA/RF/SVM, M0–M4, leakage prevention | Versioned pipelines, locked splits, actual run evidence |
| 06 Real-Time Deployment | Pi architecture, latency metrics and MVP targets | Measured real-time report and operational limitations |
| 07 Scientific Paper | Conditional contributions, reviewer questions, references | Evidence-based manuscript; claims matched to results |
| 08 Project Management | Roadmap, owners, risks, gates, first actions | Approved tracker tasks, dates, resource plan, status reviews |

### B.3. Open blockers (as of document creation)

| Blocker | Effect | Next evidence/action |
|---|---|---|
| Hardware revision and actual condition unknown | Cannot approve wiring | Inventory/official docs, off-body tests |
| Safe-power/isolation procedure not reviewed | No human recording | Qualified safety reviewer |
| Ethics status unknown | No approved human study | GVHD/institution determination and consent |
| 30 electrodes insufficient for planned multi-session cohort | Main study resource risk | Attachment budget and procurement decision |
| No measured fs/SNR/accuracy/latency | Feasibility only | HV and pilot evidence |
| Novelty not established | Primary conditional | Full-text targeted/systematic review |
| Deadline, budget, skills, recruitment unknown | Roadmap/power uncertain | Confirm project constraints, assign A/B |

**Proposed disposition:** Proceed with literature + off-body bench preparation only while blockers are resolved. No primary human study until approvals and pilot gates are satisfied.

---

## Phụ lục C — Templates và thuật ngữ

### C.1. Literature extraction template

```text
Paper ID / DOI / exact citation:
Database / query / search date / screening decision:
Full text access and peer-review status:
Population, participant count, sessions/days, gestures, trials:
Sensor/hardware, output mode, fs per channel, electrode layout:
Preprocessing, window/hop, features, classifiers:
Train/validation/test grouping, adaptation/calibration data allowed:
Metrics, actual reported values, uncertainty and latency definition:
Data/code access and license:
Closest claim to our project, limitations, risk of bias/leakage:
What is already known / what evidence remains insufficient:
Exact page/section/table supporting extraction:
Reviewer and review date:
```

### C.2. Experiment/decision evidence template

```text
Run ID / hypothesis / objective:
Protocol version / approval reference / date / operator / reviewer:
Hardware revision / measured fs / mode / gain / channel mapping:
Raw evidence paths / hashes / dataset manifest / split ID:
Git commit / config / dependency versions / seed / command:
Permitted training and calibration data / fixed test reference:
QC criteria, exclusions, deviations:
Actual metrics with units / n participants / uncertainty:
Latency reference and clocks, if relevant:
Interpretation and limits (no unsupported claims):
Status: Pending / Verified / Invalidated:
Decision ID and next task:
```

Use this with `RESULTS_LOG.md`; never overwrite run history. Templates are empty intentionally.

### C.3. Key terms

| Term | Ý nghĩa trong project |
|---|---|
| sEMG | Surface Electromyography, đo hoạt động điện cơ qua da |
| Channel | Một đường tín hiệu sensor; 3 kênh không phải 3 người/3 ngón |
| RAW / RECT / ENV | Ba output modes khác nhau của sensor |
| Sampling rate | Số mẫu mỗi giây trên từng kênh; khác tổng ADC reads/s |
| Channel skew | Chênh thời điểm lấy mẫu giữa các kênh trong frame |
| Trial / repetition / round | Đơn vị thực hiện cử chỉ / lần lặp / nhóm lần lặp theo protocol |
| Session / attachment | Phiên đo / lần bố trí điện cực; không nhất thiết đồng nghĩa |
| Re-donning | Tháo và dán/đeo lại hệ cảm biến |
| Domain shift | Thay đổi phân bố giữa source và target |
| Personalized | Model training/adaptation cho cùng người |
| Subject-independent | Test người chưa xuất hiện trong training, tách theo participant |
| Frozen model | Model/scaler không dùng target adaptation data |
| Calibration dose | Số repetitions/class hoặc budget dữ liệu/thời gian được định trước |
| Macro-F1 | Trung bình F1 của các lớp, không đồng nhất accuracy |
| LOSO | Leave-One-Subject-Out evaluation |
| Data leakage | Thông tin từ test đi vào training/tuning/preprocessing không hợp lệ |
| MVP | Minimum Viable Prototype, mục tiêu kỹ thuật tối thiểu |
| MPS | Minimum Publishable Study, checklist evidence đề xuất, không đảm bảo acceptance |
| Engineering contribution | Hệ thống/pipeline/implementation được kiểm chứng |
| Scientific contribution | Hiểu biết/kết luận có bằng chứng thực nghiệm và đối chiếu literature |

### C.4. Approval block

| Role | Name | Decision | Date / evidence |
|---|---|---|---|
| Member A | TBD | Pending | TBD |
| Member B | TBD | Pending | TBD |
| Academic supervisor | TBD | Pending | TBD |
| Safety reviewer | TBD | Pending | TBD |
| Ethics determination | TBD | Pending | TBD |

**End of document — RDNA-01 v1.0.**
