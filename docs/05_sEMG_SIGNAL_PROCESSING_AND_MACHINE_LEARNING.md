# 05 – sEMG SIGNAL PROCESSING & MACHINE LEARNING

> **Research & Engineering Design — v1.0**  
> Đề tài: Hand Gesture Recognition using Surface Electromyography (sEMG)  
> Ngày: 01/12/2026 | Nhóm: 2 thành viên (A/B, chưa gán tên)  
> Trạng thái: **Proposed / Draft — chưa phê duyệt, chưa có kết quả sEMG thực nghiệm**.  
> Phạm vi: Biomedical Signal Processing, Low-Channel sEMG, Classical ML, Lightweight DL và Edge AI.

## Mục lục

- [0. Executive summary](#0-executive-summary)
- [1. Signal processing architecture](#1-signal-processing-architecture)
- [2. Preprocessing và quality control](#2-preprocessing-và-quality-control)
- [3. Windowing strategy](#3-windowing-strategy)
- [4. Feature engineering và selection](#4-feature-engineering-và-selection)
- [5. Classical ML baselines](#5-classical-ml-baselines)
- [6. Deep learning experiment plan](#6-deep-learning-experiment-plan)
- [7. Training và validation protocol](#7-training-và-validation-protocol)
- [8. Evaluation metrics và statistics](#8-evaluation-metrics-và-statistics)
- [9. Research experiments A–H](#9-research-experiments-ah)
- [10. Ablation study matrix](#10-ablation-study-matrix)
- [11. Python architecture và starter code](#11-python-architecture-và-starter-code)
- [12. Data leakage prevention checklist](#12-data-leakage-prevention-checklist)
- [13. Reproducibility checklist](#13-reproducibility-checklist)
- [14. Task distribution và milestones](#14-task-distribution-và-milestones)
- [15. Scientific reporting plan](#15-scientific-reporting-plan)
- [16. Reviewer critical review](#16-reviewer-critical-review)
- [17. Deliverables và acceptance gates](#17-deliverables-và-acceptance-gates)
- [18. Research decisions, blockers và handoff](#18-research-decisions-blockers-và-handoff)
- [19. References](#19-references)
- [20. Final recommendation](#20-final-recommendation)

---

## 0. Executive summary

### 0.1. Bối cảnh và nguồn dữ liệu thiết kế

Tài liệu này tổng hợp đầy đủ thiết kế PROMPT 05, đối chiếu bốn tài liệu chung `PROJECT_CONTEXT.md`, `RESEARCH_DECISIONS.md`, `EXPERIMENT_PROTOCOL.md`, `RESULTS_LOG.md` (v1.0) và nội dung starter code v0.1. Các thông số, phương pháp và lịch làm việc chưa được duyệt là **đề xuất**, không thay đổi trạng thái của các tài liệu chung. Không có dataset đo người, accuracy, Macro-F1 hay latency đã xác minh tại thời điểm soạn. Kết quả unit/integration test là bằng chứng phần mềm, không phải bằng chứng sinh học.

| Hardware | SL | Trạng thái |
|---|---:|---|
| MyoWare 2.0 Muscle Sensor | 3 | Inventory khai báo |
| MyoWare Arduino Shield | 1 | Chờ xác minh revision/wiring |
| MyoWare Link Shield | 3 | Chờ xác minh |
| TRS cable | 3 | Chờ xác minh |
| Arduino UNO R3 | 1 | Acquisition ứng viên |
| Raspberry Pi 4 Model B 8GB | 1 | Edge inference ứng viên |
| Điện cực | 30 | Tồn kho khai báo, không suy ra số phiên đo |

**Gate 0 (bắt buộc):** kiểm tra an toàn điện và toàn bộ đường nối nguồn/USB/ground/cách ly bởi người có chuyên môn; bench test không gắn người; đáp ứng yêu cầu ethics và consent của nhà trường trước thu dữ liệu trên người. Không coi nguồn pin hoặc USB là bảo đảm an toàn. Không dùng hệ thống cho chẩn đoán y khoa.

### 0.2. Chiến lược nghiên cứu

| Thành phần | Baseline đề xuất | Trạng thái |
|---|---|---|
| Signal mode | RAW / RECT / ENV | D02 – Pending |
| Sampling frequency | Đo thực theo kênh | TBD |
| Processing | Mode-specific, causal-compatible | Proposed |
| Window / hop | 200 ms / 50 ms | Ứng viên, chưa tối ưu |
| Feature set | MAV, RMS, VAR, WL (FS01) | Proposed |
| Main models | SVM-RBF, Random Forest | D05 – Proposed |
| References | Dummy, Logistic Regression; kNN tùy chọn | Proposed |
| Validation | Group-aware theo trial/session/subject; nested CV nếu khả thi | D06 – Proposed |
| Primary metric | Macro-F1 | Chờ duyệt |
| Core experiments | Channel, feature, window, computational cost | D07, D09 |
| DL | 1D CNN, CNN-Lite, TCN có điều kiện | Không bắt buộc |
| Deployment | Raspberry Pi 4 CPU | Chưa benchmark |
| Reproducibility | Immutable raw, manifests, hashes, configs, seeds, tests | Proposed |

RQ1: Tập con 1–3 kênh khác nhau như thế nào về Macro-F1 trên cùng protocol? H1: thông tin bổ sung có thể cải thiện performance, không giả định tăng đơn điệu.

RQ2: Các mô hình khác nhau ra sao về performance, latency và tài nguyên? H2: classical ML có thể cho trade-off tốt.

RQ3: Thay đổi session/đặt lại điện cực ảnh hưởng thế nào? H3: performance có thể giảm ở session chưa thấy. Cross-subject là mục tiêu mở rộng khi đủ người tham gia.

### 0.3. Roadmap

1. Safety/ethics → xác minh acquisition và QC.
2. Pilot → khóa mode, sampling, gesture set, placement, tiêu chí loại mẫu.
3. Baseline feature pipeline → SVM và Random Forest.
4. Group-aware validation và audit leakage.
5. Experiments A/B/D/G; E nếu đủ phiên.
6. Quyết định có cần DL dựa trên development evidence.
7. Khóa model → held-out evaluation → benchmark trên Pi.
8. Báo cáo có giới hạn, lưu evidence, review độc lập.

---

## 1. Signal processing architecture

### 1.1. End-to-end architecture

```mermaid
flowchart TD
    S[3 MyoWare 2.0] --> A[Arduino UNO R3 ADC]
    A --> L[Serial logger on Raspberry Pi]
    L --> R[Immutable raw samples and metadata]
    R --> Q[Data validation and QC]
    Q --> G[Locked group split manifest]
    G --> M{Signal mode}
    M --> RAW[RAW: bias removal and justified filters]
    M --> RECT[RECT: amplitude-preserving processing]
    M --> ENV[ENV: minimal envelope processing]
    RAW --> W[Trial-safe sliding windows]
    RECT --> W
    ENV --> W
    W --> F[Mode-compatible features]
    F --> T[Training-only scaling and feature selection]
    T --> C[SVM and Random Forest]
    C --> V[Grouped CV and model selection]
    V --> E[Locked held-out evaluation]
    E --> D[Model bundle and Pi benchmark]
    W -. conditional .-> DL[Lightweight CNN or TCN]
    DL --> V
```

Offline research pipeline phục vụ đánh giá và lựa chọn mô hình. Online pipeline tiếp nhận liên tục, duy trì trạng thái causal filter, ring buffer, trích xuất feature theo đúng thứ tự, inference và optional post-processing. Đánh giá offline hướng deployment không được dùng thông tin sau thời điểm dự đoán. `sosfiltfilt` có thể hữu ích khi khảo sát offline riêng, nhưng không thay thế được causal filtering khi tuyên bố online latency/performance.

### 1.2. Phân biệt RAW, RECT, ENV

MyoWare 2.0 cung cấp RAW, RECT, ENV; tài liệu nhà sản xuất là điểm xuất phát, nhưng phải đối chiếu revision, cách routing output qua shield và thực tế bench. ENV là output mặc định theo tài liệu tham khảo MyoWare. RAW ở đây đã qua analog front-end, không phải điện thế cơ chưa khuếch đại/lọc.

| Đặc điểm | RAW | RECT | ENV |
|---|---|---|---|
| Dạng tín hiệu | Dao động quanh bias | Sau chỉnh lưu | Đường bao mức hoạt động cơ |
| Thông tin tần số EMG | Nhiều nhất trong 3 mode, có giới hạn analog | Đã biến đổi | Suy giảm mạnh |
| Biên độ hoạt động | Có | Có | Có |
| Sampling | Phụ thuộc băng thông analog; thường cao hơn | Phụ thuộc băng thông sau chỉnh lưu | Phụ thuộc băng thông envelope; thường thấp hơn |
| Time-domain | Phù hợp | Amplitude-oriented | Amplitude/dynamics-oriented |
| MNF/MDF của RAW | Có điều kiện | Không tương đương | Không phù hợp mặc định |
| ZC/SSC truyền thống | Có điều kiện | Hạn chế | Không ưu tiên |
| Processing cost | Có thể cao hơn | Trung bình | Có thể thấp hơn |

Không có căn cứ để khẳng định RAW có accuracy tốt nhất. ENV có thể đủ cho bộ gesture đơn giản và 3 kênh. So sánh mode là thí nghiệm riêng nếu có dữ liệu tương thích; không coi ba mode là ba kênh đo độc lập hay trộn tùy ý trong một run.

### 1.3. Mode-specific pipelines

**RAW:** validation → loại DC bias dựa trên calibration độc lập hoặc phương pháp xác định trước → optional digital band-pass/notch có căn cứ → artifact QC → segmentation → time-domain / optional spectral features → scaling → classifier.

**RECT:** validation → rest baseline correction nếu phù hợp → optional low-pass/smoothing → artifact QC → segmentation → amplitude/waveform features → scaling → classifier. Không chỉnh lưu lần nữa hoặc dùng band-pass RAW mặc định; phổ RECT không phải phổ RAW.

**ENV:** validation → giữ biên độ đường bao → optional rest calibration → minimal processing, chỉ smoothing nếu pilot cho thấy cần → segmentation → amplitude và envelope dynamics → scaling → classifier. Không trừ mean mỗi window hoặc chuẩn hóa mỗi window về biên độ cố định một cách mặc định vì làm mất thông tin mức co cơ. Không dùng MNF/MDF để diễn giải phổ EMG gốc.

Mọi bộ lọc áp dụng độc lập trên chuỗi liên tục hợp lệ hoặc từng trial theo protocol; quy định reset/warm-up và không truyền state qua ranh giới không hợp lệ. Với liên tục real-time, phải kiểm chứng parity với offline. Tín hiệu đã bị saturation hoặc aliasing không thể phục hồi đáng tin cậy bằng preprocessing.

---

## 2. Preprocessing và quality control

### 2.1. So sánh phương pháp

| Phương pháp | Mục đích | Ưu điểm | Hạn chế / điều kiện |
|---|---|---|---|
| DC offset removal | Loại bias ADC | RAW ZC, biên độ quanh zero | Có thể mất amplitude ENV; offset cần nguồn độc lập hoặc fit đúng fold |
| Band-pass | Giới hạn dải tín hiệu | Giảm nhiễu ngoài dải | Không khôi phục aliasing; méo amplitude/phase; không dùng mặc định cho RECT/ENV |
| Notch | Giảm nhiễu điện lưới | Loại nhiễu hẹp băng | Có thể mất thành phần hữu ích; chỉ bật nếu PSD có bằng chứng |
| Smoothing | Giảm biến thiên nhanh | Ổn định amplitude, predictions | Làm trễ onset, mất dynamics; phân biệt smoothing signal và output |
| Normalization | Điều chỉnh scale | Hỗ trợ SVM, LR, kNN | Rủi ro mất thông tin lực co/khác biệt kênh; fit trên train |
| Artifact handling | Đánh dấu dữ liệu lỗi | Tăng độ tin cậy | Loại nhiều gây selection bias; không loại dựa trên prediction |
| Sliding window | Chuyển stream thành mẫu ML | Hỗ trợ update liên tục | Windows overlap phụ thuộc nhau; nguy cơ leakage |

| Operation | RAW | RECT | ENV |
|---|---|---|---|
| DC bias removal | Có | Calibration có điều kiện | Calibration có điều kiện |
| RAW band-pass | Có điều kiện | Không mặc định | Không |
| Notch 50 Hz | Nếu có nhiễu và phù hợp fs | Có điều kiện | Không mặc định |
| Low-pass | Có điều kiện | Có điều kiện | Có điều kiện |
| Feature scaler | Có | Có | Có |
| QC / sliding window | Có | Có | Có |

Tần số điện lưới 50 Hz là ứng viên cần kiểm tra tại Việt Nam, không phải cutoff đã chốt.

### 2.2. Filter selection protocol

- Thu pilot hợp lệ có rest, gesture, thông tin acquisition mode và timestamps.
- Xác minh `fs_measured_hz` từng kênh, ADC reference/range, inter-channel skew, analog bandwidth và khả năng anti-aliasing.
- Vẽ time series, histogram, PSD ở rest và gesture, kiểm tra peak nhiễu, baseline drift, clipping, jitter.
- Chọn candidate filter type/order/cutoffs dựa trên pilot; kiểm tra đáp ứng magnitude/phase, delay, warm-up và độ ổn định.
- Chỉ dùng digital cutoff thỏa `0 < fc < fs/2`; band-pass thỏa `0 < f_low < f_high < fs/2`. Cần cả transition band và analog anti-aliasing phù hợp.
- Ưu tiên SOS (second-order sections) với causal Butterworth khi cần. So sánh no-additional-filter với candidate trên development set; khóa config trước test.
- Không lựa chọn cutoff trước khi có sampling và dữ liệu. Nếu sampling không đáp ứng băng thông, giải quyết ở acquisition hoặc đổi mode, không dùng digital filter để che lỗi.

Sampling estimate ứng viên: `fs_est = 1e6 / median(diff(t_device_us))` với timestamp microsecond đã xử lý wrap/reset. Cần đánh giá distribution của `dt`, missing sequences, clock semantics và đo throughput riêng; host arrival timestamps có thể phản ánh buffering hơn là thời gian ADC.

### 2.3. QC và xử lý artifact

| Lỗi | Detection | Action |
|---|---|---|
| Missing samples/reset | Sequence gaps, wrap | Flag, tách đoạn hoặc loại window theo protocol; không nối khoảng mất mẫu |
| Saturation | ADC rail fraction | Flag, kiểm tra gain/acquisition |
| Flatline | Low variance kéo dài | Kiểm tra sensor/electrode; phân biệt rest hợp lệ |
| Timing jitter | dt distribution | Kiểm tra sampling stability/transport |
| Nonfinite / corrupt data | NaN, inf, schema invalid | Reject/repair adapter có log theo protocol |
| Motion artifact | Amplitude/slope, log hành vi | Flag và review, không xóa tùy ý |
| Power-line noise | PSD | Xem xét notch nếu cần |
| Electrode detachment | Dạng bất thường kéo dài | Dừng đo và kiểm tra an toàn |
| Label inconsistency | Cue/trial log | Review nhãn theo quy tắc đã khóa |
| Channel mapping error | Bench mapping | Sửa trước training, version hóa |

Tỷ lệ rail, jitter, flatline, missing tolerance và ngưỡng artifact đều TBD. Xác định từ pilot độc lập, không dùng test để tối ưu QC. Báo cáo số trial/window được giữ và loại theo class, subject, session; nếu loại lỗi có hệ thống thì phân tích bias. Giữ nguyên raw bytes và hash; tạo derived data với provenance. Starter hiện fail closed với các lỗi nó phát hiện, không tự động repair/resample.

### 2.4. Normalization / calibration policy

- Baseline SVM: `StandardScaler` trên feature matrix, fit bên trong mỗi training fold; RF không cần scaler mặc định.
- RobustScaler hoặc train-only signal scaling là candidate bổ sung. Không fit trên toàn dataset.
- Rest reference hay MVC normalization chỉ dùng khi có protocol hiệu chuẩn, an toàn và nguồn calibration hợp lệ. Nếu dùng calibration của người/session mới, gọi đúng là calibrated/personalized setting; báo cáo tách zero-calibration cross-subject/session.
- Không sử dụng toàn bộ held-out recording để ước lượng mean/std/bias nếu deployment không có quyền truy cập dữ liệu đó.

---

## 3. Windowing strategy

### 3.1. Định nghĩa và công thức

Với sampling rate theo kênh $f_s$, window length $W$ (s), hop $H$ (s):

$$N_W=\operatorname{round}(f_s W),\quad N_H=\operatorname{round}(f_s H)$$

$$Overlap=100(1-N_H/N_W)\%,\qquad UpdateRate=f_s/N_H$$

Số cửa sổ đầy đủ trong đoạn L mẫu: $\max(0,1+\lfloor (L-N_W)/N_H\rfloor)$ nếu hop hợp lệ. Shape quy ước starter: `(n_windows, n_samples, n_channels)`. CNN PyTorch thường dùng `(batch, channels, samples)`; transpose có test.

Ví dụ minh họa, không phải sampling đã đo: nếu fs=1000 Hz, W=200 ms, H=50 ms → 200 mẫu/kênh/window, 600 ADC values/3 kênh, hop 50 mẫu, overlap 75%, 20 updates/s nếu xử lý kịp.

```text
Window 1: [====================]
Window 2:      [====================]
Window 3:           [====================]
          |---- hop ----> (minh họa)
```

### 3.2. Candidate configurations

| ID | Window (ms) | Hop (ms) | Overlap danh nghĩa | Updates/s |
|---|---:|---:|---:|---:|
| W01 | 100 | 50 | 50% | 20 |
| W02 | 150 | 50 | 66.7% | 20 |
| W03 | 200 | 50 | 75% | 20 |
| W04 | 250 | 50 | 80% | 20 |
| W05 | 300 | 50 | 83.3% | 20 |
| W06 | 400 | 50 | 87.5% | 20 |
| W07 | 500 | 50 | 90% | 20 |

W03 là baseline candidate dựa trên điểm khởi đầu thực dụng và literature về myoelectric control [R1], không phải tối ưu cho MyoWare. Giữ hop 50 ms khi so window, sau đó giữ W đã chọn trên development và thử hop 25/50/100 ms. Ghi lại số mẫu sau làm tròn, tần số update thực, số windows/trial. Khi fs thấp, W ngắn có thể thiếu mẫu; không giữ candidate bất khả thi.

Cửa sổ ngắn: phản ứng nhanh hơn tiềm năng nhưng feature có thể không ổn định. Cửa sổ dài: nhiều context nhưng có thể chứa nhiều gesture/transitions. Overlap cao tăng số lần dự đoán và redundancy, không làm tăng số quan sát sinh học độc lập. ENV có độ trễ đường bao analog riêng, không được bỏ qua.

### 3.3. Labeling và boundaries

- Chia theo nhóm trial/session/subject **trước** windowing; không window qua ranh giới trial, discontinuity hoặc partition.
- Baseline stable-gesture classification: chỉ dùng cửa sổ nằm hoàn toàn trong stable interval đã định nghĩa/ghi nhận. Cue không bằng onset thực. Transition guard interval và label rule phải khóa sau pilot.
- Đánh giá online riêng với transition windows, rest, gesture switching, false activations và thời gian ổn định đầu ra. Không báo cáo stable-only accuracy như online accuracy.
- Với window comparison, dùng cùng QC-eligible trials và khoảng thời gian đánh giá chung, hoặc báo cáo khác biệt coverage rõ ràng. Không thay đổi tập test để có kết quả tốt.

### 3.4. Latency definitions

| Latency | Định nghĩa / đo |
|---|---|
| Window duration | Số mẫu/fs; không đồng nhất end-to-end delay |
| Initial buffer fill | Chờ đủ mẫu cho prediction đầu tiên |
| Update interval | Khoảng thời gian giữa predictions theo lịch |
| Acquisition/transport | Analog response, ADC, serial/buffer/host receive |
| Processing | Preprocessing + feature extraction + inference theo một update |
| Post-processing | Voting, reject threshold, output smoothing |
| End-to-end | Output time trừ onset reference thực tế |

$$L_{E2E}=t_{output}-t_{onset}$$

Định nghĩa output: ví dụ prediction đúng ổn định theo tiêu chí được phê duyệt trước. Ghi nhận trial timeout/miss, không chỉ tính latency của lần thành công. Nếu chỉ có cue, báo cue-to-output (gồm reaction time). Dùng clock đồng bộ hoặc reference chung cho end-to-end. Không cộng trùng window duration và transport/filter/processing; khi buffer đã đầy, latency phụ thuộc lượng evidence mới cần để đổi dự đoán.

---

## 4. Feature engineering và selection

### 4.1. Time-domain features

$x_i$ là mẫu sau preprocessing phù hợp; $N$ là số mẫu, $\bar{x}$ là mean. Đơn vị phụ thuộc dữ liệu ADC count hay volt đã calibration.

| Feature | Công thức | Ý nghĩa / lưu ý |
|---|---|---|
| MAV | $\frac{1}{N}\sum_i |x_i|$ | Biên độ trung bình, nhẹ |
| RMS | $\sqrt{\frac{1}{N}\sum_i x_i^2}$ | Biên độ hiệu dụng, nhạy với peak |
| VAR | $\frac{1}{N}\sum_i(x_i-\bar{x})^2$ | Biến thiên; starter dùng ddof=0 |
| WL | $\sum_{i=1}^{N-1}|x_{i+1}-x_i|$ | Dạng sóng; phụ thuộc fs và W |
| ZC | $\sum_{i=1}^{N-1}\mathbf{1}[x_i x_{i+1}<0,\ |x_{i+1}-x_i|\geq\theta_z]$ | RAW đổi dấu vượt ngưỡng nhiễu; zero exact policy cần thống nhất |
| SSC | $\sum_{i=1}^{N-2}\mathbf{1}[d_i d_{i+1}<0,\ \min(|d_i|,|d_{i+1}|)\geq\theta_s]$ | Đổi dấu slope, $d_i=x_{i+1}-x_i$; quy ước starter |
| iEMG | $\frac{1}{f_s}\sum_i|x_i|$ | Xấp xỉ tích phân biên độ; ghi rõ biến thể tổng không chia fs nếu dùng |

Threshold ZC/SSC cần thiết lập từ calibration hoặc development, cùng đơn vị và định nghĩa; không tự động chọn từ test. VAR không phải mean-square nếu mean khác zero. MAV/iEMG tỷ lệ với nhau khi W/fs cố định, RMS/VAR cũng có quan hệ; kiểm tra redundancy.

### 4.2. Frequency-domain features

Với PSD $P_k$ tại $f_k$ trong dải đã phê duyệt:

$$MNF=\frac{\sum_k f_kP_k}{\sum_kP_k}$$

$$MDF=f_j,\quad j=\min\{j:\sum_{k\le j}P_k\ge\tfrac12\sum_kP_k\}$$

$$P_{band}\approx\sum_kP_k\Delta f,\qquad \Delta f=f_s/N$$

PSD tích phân cho power (biên độ bình phương), không tự động là energy. Nếu cần spectral energy, định nghĩa chuẩn hóa FFT/Parseval và duration rõ ràng; với ước lượng power trung bình phù hợp, energy trong window có thể ước lượng bằng power × duration. Không lẫn hai đại lượng. Starter chỉ triển khai band power.

Periodogram (Hann, detrend constant, scaling density trong starter) hoặc Welch là ứng viên. Welch cần đủ segment; W ngắn làm PSD/MNF/MDF kém ổn định. Zero-padding không tạo thêm độ phân giải vật lý. Cần tối thiểu số bin có ích, dải phổ hợp lệ dưới Nyquist và xử lý total power bằng zero theo protocol. Starter reject nếu ít hơn 3 bin hoặc zero power; ngưỡng 3 bin chỉ là guard phần mềm, không bảo đảm giá trị khoa học. Spectral features chỉ dùng khi RAW, fs, analog bandwidth và chất lượng PSD phù hợp. Phổ RECT/ENV có thể nghiên cứu riêng như modulation dynamics, không diễn giải như RAW EMG.

### 4.3. Feature compatibility

| Feature | RAW | RECT | ENV |
|---|---|---|---|
| Mean | Hạn chế sau centering | Có | Có |
| MAV/RMS | Có | Có | Có |
| VAR/WL | Có | Có | Có |
| ZC | Có điều kiện | Không ưu tiên | Không ưu tiên |
| SSC | Có điều kiện | Có điều kiện (waveform dynamics) | Không ưu tiên |
| iEMG | Có | Có | Có |
| MNF/MDF | Có điều kiện | Không mặc định | Không mặc định |
| Spectral power | Có điều kiện | Nghiên cứu riêng | Nghiên cứu riêng |
| Slope / peak / percentile | Tùy mục tiêu | Có | Có |
| Channel amplitude ratio | Có điều kiện | Có điều kiện | Có điều kiện |

Ratio cần quy tắc denominator gần zero ở Rest, không lấy epsilon tùy tiện dựa trên test. Channel feature ordering phải ổn định.

### 4.4. Feature sets

| ID | Features/channel | 3-channel dimension | Mode | Starter mapping |
|---|---|---:|---|---|
| FS01 | MAV, RMS, VAR, WL | 12 | All | `basic` |
| FS02 | FS01 + ZC, SSC, iEMG | 21 | RAW | `extended` (RAW) |
| FS03 | FS02 + MNF, MDF, bandpower | 30 | RAW | `raw_spectral` |
| FS04 | FS01 + envelope slope, peak | 18 | ENV/RECT có điều kiện | Chưa triển khai |
| FS05 (tùy chọn) | FS01 + iEMG | 15 | RECT/ENV | `extended` (không ZC/SSC) |

FS05 là cách gọi bổ sung để phân biệt hành vi thực của code, không phải feature set đã duyệt. Với FS01, 1/2/3 kênh cho 4/8/12 features. Starter sử dụng feature-major ordering, sau đó channel order (ví dụ `mav:ch1_adc`, `mav:ch2_adc`, ...).

### 4.5. Feature selection plan

| Method | Ưu điểm | Rủi ro / lưu ý |
|---|---|---|
| Correlation analysis | Tìm redundancy | Không trực tiếp đo separability |
| ANOVA / Kruskal–Wallis | Khảo sát khác biệt class | Không coi overlapping windows độc lập; multiple testing |
| Mutual Information | Quan hệ phi tuyến | Estimator biến động khi ít dữ liệu |
| RFE | Loại feature có ít đóng góp theo estimator | Tốn training; không ổn định với feature tương quan |
| Model-based selection | Dựa vào coefficient/importance | Scale, correlation, impurity bias |
| Permutation importance | Đo thay đổi performance | Feature tương quan có thể chia sẻ importance; làm trên validation |

Quy trình: FS01 → so sánh FS02/03/04 nếu phù hợp → thử correlation filtering, MI hoặc RFE trong training pipeline → chọn trên grouped development CV theo Macro-F1 và complexity → khóa ordering. Số feature giữ lại là hyperparameter. Feature selection không được fit trước CV. Kiểm định dùng trial/subject/session summary hoặc phương pháp có xét repeated measures; điều chỉnh multiple comparisons (ví dụ Holm) nếu kiểm định nhiều giả thuyết. Importance không chứng minh cơ nào gây ra gesture hoặc ý nghĩa sinh lý nhân quả.

---
## 5. Classical ML baselines

### 5.1. Model comparison

| Model | Data requirement tương đối | Training / inference cost | Memory | Robustness / Pi suitability |
|---|---|---|---|---|
| Dummy | Thấp | Rất thấp | Nhỏ | Reference, không phải mô hình hữu ích |
| Logistic Regression | Thấp | Thấp / rất thấp | Nhỏ | Linear baseline; scale-sensitive |
| SVM-RBF | Thấp–trung bình | Tăng theo n / support vectors | Phụ thuộc SV | Phi tuyến, nhạy scaling và drift; phù hợp khảo sát Pi |
| Random Forest | Thấp–trung bình | Phụ thuộc số cây/depth | Phụ thuộc nodes | Không yêu cầu scaling; có thể overfit, không miễn nhiễm drift |
| kNN | Thấp–trung bình | Fit thấp / tăng theo training size | Lưu training vectors | Nhạy distance/scale; có điều kiện trên Pi |
| 1D CNN | Trung bình–cao | Cao hơn / theo MACs | Theo architecture | Học local patterns; cần đánh giá thực |
| CNN-Lite | Trung bình–cao | Tùy architecture | Có thể nhỏ | Ứng viên edge nếu benchmark chứng minh |
| TCN | Trung bình–cao | Theo receptive field/blocks | Tùy architecture | Temporal context, cần causal design khi streaming |

Các nhận định chi phí là định tính, không phải benchmark. Window count lớn không đồng nghĩa sample size độc lập lớn.

### 5.2. Baseline 1: SVM-RBF

$$K(x_i,x_j)=\exp(-\gamma\|x_i-x_j\|^2)$$

SVM là baseline ưu tiên với feature vector nhỏ; RBF cho phép decision boundary phi tuyến. Chi phí training phụ thuộc số windows, và inference phụ thuộc số support vectors. Không mặc định SVM thắng RF.

| Parameter | Candidate search |
|---|---|
| kernel | `rbf` |
| C | 0.1, 1, 10, 100 |
| gamma | `scale`, 0.01, 0.1 |
| class_weight | `None`, `balanced` |
| scaling | StandardScaler (fit trong fold) |
| probability | False mặc định |

24 hyperparameter combinations. Nếu cần confidence calibration, thiết kế group-aware calibration riêng; không bật `probability=True` như một giải pháp calibration đã kiểm chứng. Decision score không phải calibrated probability.

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

svm = Pipeline([
    ('scale', StandardScaler()),
    ('clf', SVC(kernel='rbf', probability=False)),
])
```

### 5.3. Baseline 2: Random Forest

RF aggregate class probabilities từ cây quyết định; phù hợp đánh giá feature tương tác phi tuyến. Không yêu cầu StandardScaler. Cây sâu/nhiều cây có thể tăng RAM, model size và latency. Feature importance impurity có bias; không dùng như bằng chứng nhân quả.

| Parameter | Candidate search |
|---|---|
| n_estimators | 100, 300 |
| max_depth | None, 10, 20 |
| min_samples_leaf | 1, 3, 5 |
| max_features | sqrt (mặc định) |
| class_weight | None, balanced |
| random_state | 42 (đề xuất) |
| n_jobs | 1 (starter, kiểm soát threads khi benchmark) |

36 combinations. Hai model có tổng 60 candidate combinations mỗi inner CV; nếu outer/inner đều 3 folds thì có 540 inner candidate-fold fits cho hai model trong outer CV, chưa kể refit cuối mỗi search và final search. Đây là số phép fit theo cấu hình giả định, không phải training time đã đo. Nếu ngân sách tính toán hạn chế, định trước search budget và lý do giảm grid, không điều chỉnh theo test.

```python
from sklearn.ensemble import RandomForestClassifier

rf = Pipeline([
    ('clf', RandomForestClassifier(random_state=42, n_jobs=1))
])
```

### 5.4. Reference models và selection rule

- DummyClassifier (most_frequent hoặc stratified, ghi rõ strategy/seed): kiểm tra mức reference.
- Logistic Regression: thử C trên log scale và class_weight có điều kiện; StandardScaler nằm trong pipeline.
- kNN: n_neighbors 3/5/7/11; uniform/distance; kiểm tra số mẫu training mỗi fold; scaling bắt buộc trong candidate pipeline.
- Chọn model bằng grouped development CV; primary Macro-F1, secondary balanced accuracy, resource cost, per-class performance. Nếu gần nhau trong practical margin đã duyệt, ưu tiên mô hình đơn giản và nhanh hơn. Starter hiện chọn outer mean window Macro-F1 lớn nhất, tie ưu tiên SVM; chưa triển khai multi-objective selection.
- Không lấy test score để chọn model/feature/channel/window. Nếu mục tiêu cần báo cáo tất cả model trên test, khóa trước toàn bộ candidate và kế hoạch so sánh, không quay lại tuning sau khi thấy test.

---

## 6. Deep learning experiment plan

### 6.1. Development gate

Chỉ mở DL khi SVM/RF đã chạy đúng protocol và development evidence chỉ ra hạn chế có thể giải quyết bằng học temporal patterns, feature learning hoặc resource trade-off. Không tăng complexity chỉ để luận văn có CNN. Nếu classical ML đạt mục tiêu, dừng ở baseline là lựa chọn hợp lệ.

| Gate condition | Evidence cần có |
|---|---|
| Baseline chưa đạt target | Development metrics và per-class errors, target đã duyệt |
| Temporal patterns có thể hữu ích | Signal/feature analysis, confusion patterns |
| Đủ dữ liệu | Số subject/session/trial và learning curves; không chỉ window count |
| DL khả thi | Resource budget, training time, Pi inference plan |
| Fair comparison | Cùng group split, mode, window, channels, tuning policy |

### 6.2. Candidate architectures

Standard 1D CNN: Conv1D blocks → pooling → classifier; baseline deep model, số layer/filter được giới hạn để tránh overfitting.

CNN-Lite đề xuất:

```text
Input (B, C=3, N samples)
  -> Conv1d(3, 16, kernel=7) + ReLU
  -> Depthwise Conv1d(16, 16, kernel=5, groups=16)
  -> Pointwise Conv1d(16, 32, kernel=1) + ReLU
  -> Global Average Pooling
  -> Dropout(0.2) [training only]
  -> Linear(32, K)
  -> logits (B, K)
```

Kernel sizes 7/5 là ứng viên theo sample index, phải xem lại theo fs và mode. GAP giúp giảm parameters so với flatten. Định nghĩa padding, stride, activations, shape và parameter count trong config/model summary. CNN dùng toàn bộ trailing window đã có thì có thể sử dụng thông tin hai phía bên trong window, nhưng không được dùng mẫu sau thời điểm prediction.

TCN (temporal convolutional network) là ứng viên thứ ba: dilated causal convolution, residual blocks, receptive field phù hợp temporal context. Khi streaming phải kiểm tra left padding và state, không dùng tương lai. Không triển khai đồng thời mọi DL model nếu thiếu thời gian.

### 6.3. Candidate training settings

| Parameter | Candidate |
|---|---|
| Framework | PyTorch; TensorFlow là phương án thay thế |
| Optimizer | AdamW |
| LR | 0.0003 / 0.001 |
| Batch size | 16 / 32 / 64 |
| Loss | CrossEntropyLoss (logits, class indices) |
| Epochs | 50–100 max |
| Early stopping | patience 10 trên validation group |
| Weight decay | 0.0001 / 0.001 |
| Dropout | 0.1 / 0.2 / 0.3 |
| Seeds | Danh sách chốt trước; nhiều run nếu ngân sách cho phép |

Fit signal normalization, class weights và augmentation policies trong training fold; augmentation chỉ áp dụng sau split trên training, không làm biến đổi validation/test. Save checkpoint theo validation, ghi epoch và seed. Final retraining cần policy epoch/early stopping không dùng test. Báo parameters, MACs (theo input shape), model bytes, CPU/RAM, latency. Nếu quantization/export được thử, calibration và optimization chỉ dùng development, đo accuracy và latency của chính artifact triển khai. DL, quantization và TCN chưa có trong starter.

---

## 7. Training và validation protocol

### 7.1. Dataset schema và identity

Nguồn raw immutable theo `EXPERIMENT_PROTOCOL.md`:

```csv
sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc
```

Không quy đổi ADC counts thành volt nếu thiếu ADC reference/calibration. Ghi clock type; ba kênh ADC có thể lấy tuần tự, không gọi là đồng thời tuyệt đối. Manifest chính cần subject/session/trial, label, file, mode, measured fs, placement, firmware commit, protocol, quality flags, cue/onset/interval, consent/approval reference không chứa PII. Giữ consent/PII tách biệt, quyền truy cập phù hợp.

Starter adapter chỉ hỗ trợ mỗi trial một file chứa **stable labeled interval đã duyệt**, không phải continuous raw stream. Adapter cần lưu provenance, sequence range và source hash; không sửa raw. Composite IDs: `(subject_id, session_id, trial_id)`; session `(subject_id, session_id)`; subject `(subject_id)`. Không dùng ID làm predictors.

Candidate labels (chờ pilot): 0 rest, 1 fist, 2 open_hand, 3 wrist_flexion, 4 wrist_extension. Có thể dùng string labels như starter; giữ class order/mapping nhất quán, không tự suy ra gesture list đã chốt.

### 7.2. Evaluation levels

| Protocol | Grouping và evaluation | Claim hợp lệ |
|---|---|---|
| P00 | Random window split | Không dùng để kết luận generalization; có thể minh họa leakage nếu tách rõ |
| P01 | Trial hold-out, cùng subject/session theo mục tiêu | Within-session / personalized recognition trong phạm vi đó |
| P02 | Session hold-out, không có cùng session group | Cross-session; phải định nghĩa subject coverage |
| P03 | Subject hold-out / LOSO | Unseen-subject; cần đủ subject độc lập |

P01 tối thiểu bắt buộc. Nếu pooled trial split giữa nhiều session/subject, không gọi mặc định là subject-specific within-session; mô tả chính xác phân bố groups. P02 personalized nên chia riêng mỗi subject hoặc bảo đảm subject có training session, test session khác. P03 không dùng calibration test subject trừ protocol adaptation riêng. Hai người tham gia chỉ đủ feasibility/LOSO thăm dò, không suy rộng quần thể; nested subject CV với hai người không khả thi nếu cần inner unseen-subject folds. Khi không đủ group, giảm folds, dùng protocol pre-specified hoặc thu thêm; không hạ xuống random window split để đạt điểm cao.

### 7.3. Locked test và nested CV

```mermaid
flowchart TD
    D[QC-eligible group manifest] --> DEV[Development groups]
    D --> TEST[Held-out groups: locked]
    DEV --> OUT[Outer group CV]
    OUT --> IN[Inner group CV: fit preprocessing and tune]
    IN --> OV[Outer validation scores]
    OV --> SEL[Select configurations on development]
    SEL --> FIT[Final fit on development only]
    FIT --> LOCK[Freeze config and artifact]
    LOCK --> EVAL[One-time held-out evaluation]
    TEST --> EVAL
```

Outer validation ước lượng performance của mỗi candidate family với inner tuning; nếu dùng outer means để chọn family thì mean của winner có selection optimism, không gọi là unbiased final estimate. Held-out set độc lập phục vụ đánh giá cuối. Nếu không đủ dữ liệu cho cả nested CV và hold-out, có thể dùng nested grouped CV làm final evaluation với policy đã khóa và ghi rõ không có separate held-out test; không thay đổi policy sau khi thấy kết quả.

GroupKFold / StratifiedGroupKFold / LeaveOneGroupOut [R7–R8]. Kiểm tra số groups và class coverage ở mọi fold; group stratification không bảo đảm cân bằng hoàn hảo. Chốt seed, fold manifests từ group IDs, không tạo lại split theo feature matrix hay window count mỗi variant. Đặc biệt khi W thay đổi, window-level stratification có thể đổi assignments; cần dùng group-level fold manifest cố định.

### 7.4. Training steps và outputs

| Step | Operation | Output / kiểm tra |
|---:|---|---|
| 1 | Load manifest and raw | Identity, schema, raw hash |
| 2 | QC | Eligibility, exclusion log, coverage |
| 3 | Label encoding | Predeclared class mapping |
| 4 | Group split | Locked development/test & inner/outer folds |
| 5 | Preprocessing | Fixed or fold-fitted processing; causal parity |
| 6 | Segmentation | Windows, times, group IDs |
| 7 | Feature extraction | Feature matrix and names |
| 8 | Inner CV | Train-only scaler/selector, search params |
| 9 | Outer CV | Validation results, uncertainty where possible |
| 10 | Model selection | Predeclared rule, selection record |
| 11 | Refit development | Frozen estimator + processing config |
| 12 | Held-out evaluation | Predictions, metrics, confusion matrix |
| 13 | Export | Complete inference bundle + version/metadata |

Nếu preprocessing dùng learned parameters, cần fit bên trong inner training folds; fixed transform per trial chỉ hợp lệ khi parameters được xác định độc lập hoặc khóa trước, không học từ outer validation/test. Test set không dùng để lựa chọn preprocessing hoặc loại mẫu theo performance.

### 7.5. Pseudocode cho grouped baseline

```python
# Minh họa quy trình, không thay thế starter CLI.
# groups, outer_splits và inner_splits được khóa bằng group IDs.
for train_idx, val_idx in outer_splits:
    assert set(groups[train_idx]).isdisjoint(groups[val_idx])
    # inner_splits là indices tương đối trong outer training set.
    search = GridSearchCV(pipeline, param_grid,
                          scoring=macro_f1_scorer,
                          cv=inner_splits,
                          error_score='raise')
    search.fit(X[train_idx], y[train_idx])
    pred = search.predict(X[val_idx])
    # lưu predictions và scores; không truy cập test
# Chọn trên development; refit; khóa artifact; unlock test đúng protocol.
```

Dùng cùng data eligibility và split giữa các model. Nếu trial lengths khác nhau, pooled window score cho trọng số lớn hơn với trial dài; báo cáo trial-level majority vote và subject/session metrics; cân nhắc weighting/group-balanced primary estimand trước main study. Majority vote toàn trial là static offline metric, không gọi là online voting latency.

---

## 8. Evaluation metrics và statistics

### 8.1. Classification metrics

$$Accuracy=\frac{\text{correct predictions}}{\text{total predictions}}$$

$$Precision_k=\frac{TP_k}{TP_k+FP_k},\quad Recall_k=\frac{TP_k}{TP_k+FN_k}$$

$$F1_k=\frac{2Precision_k Recall_k}{Precision_k+Recall_k}$$

$$MacroF1=\frac1K\sum_{k=1}^{K} F1_k,\quad BalancedAccuracy=\frac1K\sum_{k=1}^{K} Recall_k$$

Macro-F1 là primary metric đề xuất vì coi trọng mọi class; balanced accuracy trung bình recall khi full class coverage. Ghi zero-division policy, class mapping, support, weighted-F1/overall accuracy secondary. Confusion matrix rows=true labels, cols=predicted labels; báo raw counts và row-normalized values, không điền giả nếu chưa đo.

| Reporting level | Metrics |
|---|---|
| Window | Accuracy, balanced acc., macro-F1, per-class precision/recall/F1/support |
| Trial | Majority vote hoặc aggregation rule đã duyệt; n trials |
| Session/subject | Per-group performance, variability và class coverage |
| Online stream | Rest false activation, transition errors, missed decisions, latency, coverage |

Nếu một group thiếu class, ghi rõ missing classes và estimand, không tự bỏ group khỏi báo cáo mà không nêu. Starter `by_group` chỉ xuất group đủ classes, nên trial-group thường không xuất chi tiết nếu một trial chỉ có một label; cần bổ sung subject/session aggregation.

### 8.2. Statistical plan

- Xác định đơn vị suy rộng (subject, session trong subject, trial) trước analysis. Overlap windows phụ thuộc; không dùng naive window bootstrap hoặc binomial CI giả định độc lập cho kết luận cấp người.
- Báo 95% CI nếu số cluster đủ; cluster bootstrap phù hợp với estimand (resample subject và giữ observations thuộc subject; nếu cần hierarchical bootstrap theo session/trial). Ghi số resamples, seed, interval method, handling class coverage.
- So sánh channel/model bằng paired differences trên cùng group/test observations; bootstrap paired theo đơn vị độc lập hoặc phép kiểm định paired phù hợp, không dùng folds như độc lập mặc định. Multiple comparisons: định trước primary contrasts và correction nếu làm inferential tests.
- Báo effect size/delta Macro-F1, CI, practical margin. Không suy luận tương đương chỉ vì p-value không có ý nghĩa; nếu muốn non-inferiority, đặt margin và thiết kế riêng trước thu dữ liệu.
- Với hai subject, báo từng người, mô tả range/case study; không đưa population CI đáng tin cậy nếu số cluster quá ít. Số lượng người và session cần được xác định trong PROMPT 04, không tính từ số windows.

### 8.3. Computational benchmarking protocol

| Metric | Unit / note |
|---|---|
| Single fit time | s, tách khỏi search time |
| Total tuning time | s, config + hardware |
| Feature extraction | ms/update |
| Model inference | ms/update, batch size=1 |
| Processing latency | p50/p95/p99, ms |
| E2E / cue-to-output | ms, onset reference và timeout |
| Model size | bytes; classifier vs full bundle |
| RAM | MB, peak RSS / baseline delta nếu cần |
| CPU utilization | %, ghi normalization per core hay total |
| CPU temperature | °C; throttling status |
| Throughput | predictions/s |
| Dropped samples | %, denominator rõ |
| Missed deadlines | %, queue depth/buildup |

Benchmark thực Pi 4 với OS, CPU architecture, dependencies, number of threads, power/cooling, temperature, workload, warm-up, repetitions và timing tool được ghi. Dùng `time.perf_counter_ns()` cho processing latency; dùng clock/reference đồng bộ cho E2E. Test isolated inference và full streaming workload đồng thời logging. Không claim real-time chỉ vì mean inference nhỏ hơn hop; kiểm tra tail latency, queue, dropped frames, sustained load. Candidate requirement: processing kịp update interval (ví dụ p95 dưới hop và deadline miss/drop rate dưới ngưỡng đã phê duyệt); chưa chốt ngưỡng số. Không suy ra performance Pi từ laptop hoặc test suite.

---
## 9. Research experiments A–H

Tất cả hypotheses là giả thuyết cần kiểm chứng, không phải kết quả dự kiến được điền bằng số giả. Expected output là loại evidence cần tạo. Acceptance criteria dưới đây kiểm tra chất lượng phương pháp; ngưỡng performance, resource budget và practical margins cần được nhóm/GVHD phê duyệt trước main study. Mỗi experiment có run ID, config, eligibility list, split ID, source hash và reviewer.

### Experiment A — One vs Two vs Three Channels (P0, RQ1)

| Field | Design |
|---|---|
| Hypothesis | Thêm kênh có thể tăng separability, không giả định tăng đơn điệu |
| Independent variable | Channel count và tổ hợp vị trí kênh |
| Controlled variables | Cùng trials/splits, gesture set, signal mode/fs, window/hop, feature definitions, model family/search policy |
| Protocol | P01; P02 nếu đủ dữ liệu; paired group comparison |
| Metrics | Macro-F1, balanced accuracy, per-class, feature dimensions, processing/model latency |
| Expected output | Bảng 7 tổ hợp; paired delta và performance-resource trade-off |
| Acceptance | Đánh giá đủ 7 tổ hợp trên cùng QC-eligible trials và fixed splits, chọn best subset trên development |

| Config | CH1 | CH2 | CH3 | FS01 dimensions |
|---|:---:|:---:|:---:|---:|
| A01 | ✓ | – | – | 4 |
| A02 | – | ✓ | – | 4 |
| A03 | – | – | ✓ | 4 |
| A04 | ✓ | ✓ | – | 8 |
| A05 | ✓ | – | ✓ | 8 |
| A06 | – | ✓ | ✓ | 8 |
| A07 | ✓ | ✓ | ✓ | 12 |

Đối chiếu CH1/2/3 với placement IDs trong acquisition manifest, không suy diễn kênh từ tên cơ khi chưa xác minh. Software ablation trên ba kênh thu đồng thời đánh giá đóng góp thông tin; không hoàn toàn tương đương thu lại bằng hệ thống ít cảm biến vật lý. Dùng chung eligibility list để tránh cấu hình ít kênh được hưởng lợi do khác tập trial. Nếu muốn so sánh triển khai một cảm biến thật, cần acquisition benchmark riêng.

### Experiment B — Feature Set Comparison (P0)

| Field | Design |
|---|---|
| Hypothesis | FS01 đơn giản có thể đạt performance gần tập features lớn |
| Independent variable | FS01 vs FS02/FS03/FS04 (và FS05 tùy chọn) theo mode |
| Controlled variables | Channels, split manifest, model family, W/H, eligibility |
| Protocol | Grouped nested CV; feature selection trong train |
| Metrics | Macro-F1, feature count, processing cost, per-class |
| Expected output | Feature complexity-performance comparison, selected feature list |
| Acceptance | Không dùng feature không tương thích; định nghĩa threshold/order rõ; không fit selector trước split |

### Experiment C — Classical ML vs Lightweight DL (P1, conditional, RQ2)

| Field | Design |
|---|---|
| Hypothesis | Classical ML có thể cho trade-off tốt hơn DL trên dataset nhỏ |
| Independent variable | SVM/RF/LR và CNN-Lite/standard CNN/TCN nếu qua gate |
| Controlled variables | Same mode, trials, groups, channel count, window duration, evaluation times; declared tuning budgets |
| Protocol | Grouped development selection và locked evaluation |
| Metrics | Macro-F1, per-class, parameters/SV/tree nodes, Pi latency, RAM, size |
| Expected output | Performance-resource Pareto frontier và decision record |
| Acceptance | Báo tuning budget, fair split, actual Pi benchmark; không ưu ái DL |

### Experiment D — Different Window Sizes (P0)

| Field | Design |
|---|---|
| Hypothesis | W dài hơn có thể cải thiện recognition nhưng tăng thời gian quan sát |
| Independent variable | W = 100/150/200/250/300/400/500 ms; hop fixed 50 ms |
| Controlled variables | Same groups, eligibility, channels, features/model policy |
| Protocol | P01, P02 nếu khả thi; common evaluation intervals |
| Metrics | Macro-F1, window count/trial, processing & E2E latency |
| Expected output | Performance-window plot và selected W/H |
| Acceptance | Không regenerate group folds theo window count; báo coverage và transition policy |

Sau khi chọn W trên development, khảo sát hop 25/50/100 ms nếu khả thi. Đo online responsiveness riêng, không suy ra từ stable-only scores.

### Experiment E — Cross-Session Robustness (P0 nếu đủ phiên, RQ3)

| Field | Design |
|---|---|
| Hypothesis | Performance giảm khi session mới/đặt lại điện cực |
| Independent variable | Train/test session và điều kiện repositioning |
| Controlled variables | Subject coverage, gesture set, placement procedure, mode/fs |
| Protocol | Leave-one-session-out hoặc held-out session theo subject |
| Metrics | Macro-F1, per-session scores, delta so within-session, coverage |
| Expected output | Cross-session matrix, drift/error analysis |
| Acceptance | Không dùng test session trong fit/tune; ghi electrode reapplication, calibration policy và interval giữa phiên |

Không gọi test session mới của subject chưa thấy là personalized cross-session. Nếu electrode không tháo/đặt lại, mô tả đúng giới hạn biến thiên.

### Experiment F — Cross-Subject Generalization (P2, dataset-dependent)

| Field | Design |
|---|---|
| Hypothesis | Unseen-subject recognition có thể khó hơn personalized recognition |
| Independent variable | Subject identity, personalization/calibration setting |
| Controlled variables | Gesture set, mode, channels, model policy |
| Protocol | LOSO / subject GroupKFold; no test subject in training |
| Metrics | Macro-F1, per-subject variability, uncertainty nếu đủ subject |
| Expected output | Generalization report và limitations |
| Acceptance | Subject disjoint; không test adaptation ngoài protocol; đủ independent groups cho claim |

Nếu chỉ hai subject, fixed-policy LOSO mang tính thăm dò; nested subject tuning có thể không khả thi. Không tuyên bố population generalization.

### Experiment G — Computational Complexity (P0, RQ2/D09)

| Field | Design |
|---|---|
| Hypothesis | Một số classical models cho edge trade-off tốt hơn |
| Independent variable | Models, feature sets, channel subsets |
| Controlled variables | Pi 4, OS, threads, power/cooling, workload, batch=1, warm-up |
| Protocol | Isolated + sustained streaming benchmark, repeated trials |
| Metrics | P50/P95/P99, CPU/RAM, model size, throughput, deadline misses, dropped frames, temperature |
| Expected output | Edge resource table và performance-latency plot |
| Acceptance | Benchmark thực, processing kịp update target và queue/drop rate đạt ngưỡng duyệt; báo E2E riêng |

### Experiment H — Model Ablation Study (P1)

| Field | Design |
|---|---|
| Hypothesis | Một số pipeline components có thể không mang lại practical benefit |
| Independent variable | Bỏ/thay một component tại một thời điểm |
| Controlled variables | Các component còn lại, fixed groups, eligibility, tuning policy |
| Protocol | Paired grouped comparison; choose on development |
| Metrics | Delta Macro-F1, latency, model complexity |
| Expected output | Ablation matrix có effect size/CI nếu phù hợp |
| Acceptance | Một yếu tố mỗi comparison; nếu interaction thì thiết kế và báo riêng; không bỏ component vì test score |

---

## 10. Ablation study matrix

| ID | Factor | Baseline | Variant | Condition |
|---|---|---|---|---|
| AB01 | Channel count | 3 | 1 (all subsets) | Same trials |
| AB02 | Channel count | 3 | 2 (all subsets) | Same trials |
| AB03 | Feature | FS01 | MAV only | All modes |
| AB04 | Feature | FS01 | Extended TD | Mode-specific |
| AB05 | Spectral | RAW TD | RAW TD + FD | Verified RAW/fs |
| AB06 | Selector | All | MI / RFE | Fold-fitted |
| AB07 | Band-pass | Approved filter | No additional filter | RAW only |
| AB08 | Notch | Off | On | Noise evidence |
| AB09 | Smoothing | Off | On | Justified per mode |
| AB10 | W | 200 ms | 100–500 ms | Fixed hop/split |
| AB11 | H | 50 ms | 25/100 ms | Fixed W |
| AB12 | Class weight | None | Balanced | Same folds |
| AB13 | Classifier | SVM | RF/LR | Same tuning policy |
| AB14 | CNN architecture | Standard CNN | CNN-Lite | DL gate |
| AB15 | CNN pooling | Flatten | GAP | DL gate |
| AB16 | Output smoothing | Off | On | Online evaluation |
| AB17 | Calibration | None | Approved calibration | Separate claims |

Không chạy full factorial với nhóm 2 người. Stage 1: baseline 3 kênh, FS01, W03, SVM/RF. Stage 2: A/B/D và chọn configuration theo development. Stage 3: G và E nếu khả thi. Stage 4: H/C/F theo evidence và nguồn lực. Chốt một số primary contrasts, ví dụ best 1/2-channel subset được chọn từ development vs 3-channel, tránh multiple comparisons không kiểm soát. Nếu cần kiểm tra interaction, chỉ chọn cặp yếu tố có lý do khoa học và khai báo trước.

---

## 11. Python architecture và starter code

### 11.1. Target repository structure

```text
sEMG-Hand-Gesture-Recognition/
├── configs/
│   ├── acquisition.yaml
│   ├── preprocessing.yaml
│   ├── baseline_svm.yaml
│   ├── baseline_rf.yaml
│   └── experiments/
├── data/
│   ├── raw/                # immutable, access-controlled, not committed
│   ├── interim/
│   ├── processed/
│   ├── manifests/
│   └── splits/
├── src/semg/
│   ├── acquisition/
│   ├── data_loader/
│   ├── validation/
│   ├── preprocessing/
│   │   ├── raw.py
│   │   ├── rect.py
│   │   └── envelope.py
│   ├── segmentation/
│   ├── features/
│   │   ├── time_domain.py
│   │   ├── frequency_domain.py
│   │   └── selection.py
│   ├── models/
│   │   ├── svm.py
│   │   ├── random_forest.py
│   │   └── cnn_lite.py
│   ├── training/
│   ├── evaluation/
│   ├── visualization/
│   ├── inference/
│   └── utils/
├── tests/{unit,integration,regression}/
├── experiments/
├── benchmarks/
├── notebooks/
├── artifacts/
├── reports/
├── logs/
├── docs/
├── pyproject.toml
├── requirements.txt
├── README.md
└── .gitignore
```

| Module | Responsibility | Contract / tests |
|---|---|---|
| data_loader | Manifest, CSV, IDs, hashes | Missing schema/duplicate IDs |
| validation | QC and eligibility | Missing samples, rails, jitter, invalid config |
| preprocessing | Mode-specific transform and state | Nyquist, causal, amplitude preservation |
| segmentation | Trial-safe windows and timestamps | Shape, boundary, label, short signals |
| features | Named deterministic vectors | Known-array formulas, feature order, mode guard |
| models | Estimator factory / DL architectures | Fit/predict interface, export parity |
| training | Split audit, search, refit | Group disjointness, no test reads during selection |
| evaluation | Metrics, group summaries, stats | Known confusion matrix, labels, absent class policy |
| visualization | Figures/tables from saved metrics | No fake or manually edited results |
| inference | Ring buffer, streaming preprocessing, model bundle | Offline/online parity, reset, throughput |
| tests | Unit / integration / regression | CI, known fixture hashes |
| configs | Versioned experiment contracts | Explicit required fields, schema validation |

Technology stack: Python, NumPy, SciPy, Pandas, scikit-learn, Matplotlib, Joblib, PySerial, pytest, psutil, logging, Git; PyTorch hoặc TensorFlow nếu qua DL gate. Notebook chỉ cho EDA/visualization; core logic trong module testable. Không commit human raw data hoặc credentials vào Git. Dùng config schema, logging theo run, immutable output directory và dependency lock riêng cho PC/Pi.

### 11.2. Actual starter v0.1 (đã tạo trong PROMPT 05)

Artifact đi kèm: `sEMG_ML_Baseline_Starter_v0.1.zip`.

```text
semg_ml_starter/
├── configs/template.json
├── semg/__init__.py
├── semg/pipeline.py
├── semg/train.py
├── tests/test_pipeline.py
├── README.md
├── requirements-tested.txt
└── TEST_REPORT.txt
```

Không nhầm target repository với starter nhỏ gọn. Starter đã triển khai: manifest/duplicate file hash validation, fixed mode-specific preprocessing, ADC/sequence/timestamp checks, sliding windows, time-domain và optional RAW spectral features, SVM/RF search, nested grouped CV, StandardScaler trong pipeline, selected-model held-out evaluation, trial majority vote, model export và provenance. Một run dùng một signal mode.

### 11.3. Installation và run command

Giải nén ZIP, vào `semg_ml_starter/`. Khuyến nghị kiểm thử trên development PC trước.

```bash
python -m venv .venv
# Linux / Raspberry Pi OS:
source .venv/bin/activate
# Windows PowerShell (thay lệnh trên): .venv\Scripts\activate
pip install -r requirements-tested.txt
python -m pytest -q
```

`requirements-tested.txt` ghi versions đã kiểm thử trong container, không bảo đảm wheel tương thích Pi. Ghi Python version, OS/architecture và resolved dependency lock cho môi trường chính thức.

Tạo `configs/approved.json` từ template sau khi thông số đã được duyệt. Manifest input tối thiểu:

```csv
subject_id,session_id,trial_id,gesture_label,file_path,sensor_mode,fs_measured_hz,partition
```

Sample CSV cho starter:

```csv
sample_seq,t_device_us,ch1_adc,ch2_adc,ch3_adc
```

Không phải schema thay thế raw acquisition. Các paths tương đối với manifest; một file unique chứa stable interval mỗi trial. `partition` là `development` hoặc `test`, gán trước ở group level. Sequence contiguous, device timestamps tăng nghiêm ngặt, integer ADC. Không hỗ trợ wraps/resets/gaps/continuous transitions trực tiếp; cần adapter upstream có validation/log. Không điền dữ liệu giả để chạy nghiên cứu.

```bash
python -m semg.train --manifest data/manifest.csv --config configs/approved.json --out runs/run001
```

Output directory phải mới (không ghi đè). CLI hiện tự đánh giá locked test cho model family thắng sau development; **không chạy lặp để chọn window, channel hoặc feature set từ held-out metrics**. Trước main study cần tách development-only runner và one-time test-unlock runner, cố định folds bằng group manifest cho mọi variant. Với test evaluation nhiều mô hình pre-specified, bổ sung runner theo protocol đã duyệt.

### 11.4. Configuration template (đúng nội dung starter)

```json
{
  "mode": "TBD",
  "fs_hz": null,
  "fs_relative_tolerance": null,
  "max_relative_timestamp_jitter": null,
  "channels": ["ch1_adc", "ch2_adc", "ch3_adc"],
  "adc_min": null,
  "adc_max": null,
  "rail_margin": null,
  "max_rail_fraction": null,
  "fixed_offset_adc": null,
  "filter": null,
  "feature_set": "basic",
  "window_ms": 200,
  "hop_ms": 50,
  "group_level": "trial",
  "classes": ["rest", "fist", "open_hand", "wrist_flexion", "wrist_extension"],
  "seed": 42,
  "outer_folds": 3,
  "inner_folds": 3
}
```

Các giá trị null/TBD là cố ý; chưa có sampling rate, ADC bounds, rail thresholds hoặc jitter thresholds. RAW bắt buộc fixed offset từ nguồn calibration độc lập; RECT/ENV optional. Filter `null` = không thêm digital filter; nếu approved có thể dùng `{"kind":"bandpass","order":4,"cutoff_hz":[...]}` cho RAW hoặc `lowpass` với cutoff scalar. Order 4 trong ví dụ chỉ minh họa schema, không phải filter order đã duyệt. `extended` RAW cần `zc_threshold_adc` và `ssc_threshold_adc`; `raw_spectral` cần thêm `spectral_band_hz`. Khi đổi subset, đổi `channels` và offset vector tương ứng, giữ common eligibility/splits. Seed 42 và 3 inner/outer folds là ứng viên, không phải lựa chọn bắt buộc.

### 11.5. Outputs và provenance

| File | Nội dung |
|---|---|
| `config.json` | Snapshot config |
| `manifest_snapshot.csv` | Metadata và SHA256 từng trial |
| `provenance.json` | Manifest/config SHA256, Python/platform/package versions |
| `folds.json` | Outer/inner group IDs |
| `nested_cv.json` | Fold Macro-F1, balanced acc., params và search seconds |
| `selection.json` | Winner, final params, feature names, CV groups |
| `model.joblib` | Classifier và scaler nếu có |
| `held_out_metrics.json` | Window metrics, confusion matrix, trial majority, group metrics nếu full class coverage |
| `held_out_predictions.csv` | Group/trial IDs, labels, predictions |

Serialized model size chỉ là estimator bytes. Search time không phải single fit time. Export complete bundle còn cần preprocessing/feature code, config, class mapping, expected fs/mode/channel order, dependency versions và checksums. Không load joblib không tin cậy. Ghi Git commit thủ công hoặc mở rộng provenance; starter chưa tự capture commit.

### 11.6. Automated software test evidence

`TEST_REPORT.txt` của starter ghi:

```text
..........                                                               [100%]
10 passed in 2.54s
```

| Test coverage | Purpose |
|---|---|
| Window dimensions / feature values | Công thức và shape |
| ENV amplitude preservation | Không vô tình centering |
| RAW bias / Nyquist validation | Reject config invalid |
| Causal filter | Không phụ thuộc mẫu tương lai |
| RAW spectral mode guard | Reject trên ENV |
| Composite group identity / fold isolation | Tránh group overlap |
| Manifest leakage detection | Train/test identities |
| Missing sample detection | Sequence gaps |
| Scaler in pipeline | Fold-fitted scaling |
| End-to-end synthetic smoke test | CLI workflow với synthetic arrays chỉ để test |

Báo cáo trước ghi đã sửa lỗi scorer binary string labels rồi chạy lại 10/10. Đây là software tests, không phải validation sinh học hoặc Pi benchmark. Không có accuracy/F1 giả trong tài liệu này. Cần rerun trên môi trường triển khai và bổ sung tests cho config ranges, fixed split reuse, streaming parity, timestamp wraps, duplicate/near-duplicate recordings, filter reset/warm-up, complete model bundle và test lock.

### 11.7. Known limitations và backlog

| Limitation hiện có | Việc cần làm trước main study |
|---|---|
| CLI mở test sau khi chọn SVM/RF | Tách development-only / final unlock |
| Stratification trên window labels với groups | Cố định folds theo group manifest, kiểm soát trial length weighting |
| QC chỉ kiểm tra subset đã cấu hình | Upstream common QC; flatline/artifact detection, full hardware QC |
| No automatic notch, repair, resampling | Chỉ thêm khi pilot/protocol yêu cầu |
| Fixed bias / filter reset từng trial | Calibration policy, online state & warm-up parity |
| Feature selector, FS04, reference models, DL chưa có | Triển khai theo priorities/gate |
| By-group metrics chỉ full class coverage | Bổ sung per-subject/session, missing-class policy, CIs |
| No inference latency / Pi resource instrumentation | PROMPT 06 benchmark |
| Model file không chứa signal pipeline | Complete bundle, version/shape validation |
| No explicit window time columns trong prediction CSV | Thêm start/end timestamps và source sequence IDs |

Các điểm này được đối chiếu với code thực, không đánh dấu completed chỉ vì target architecture đã được thiết kế.

---

## 12. Data leakage prevention checklist

- [ ] Raw và derived dataset có hash, traceability và duplicate audit (hash không bắt được mọi near-duplicate).
- [ ] Gesture mapping, QC thresholds, exclusions, stable interval policy được khóa trước main study.
- [ ] Composite subject/session/trial ID duy nhất; group split trước windowing.
- [ ] Train/test không trùng trial; P02 không trùng session; P03 không trùng subject.
- [ ] Cùng group fold manifests và eligibility giữa các variants.
- [ ] Không window/augment/filter qua boundary partition hoặc discontinuity.
- [ ] Learned preprocessing chỉ fit training fold; fixed parameters có nguồn độc lập.
- [ ] Scaler và feature selector nằm trong pipeline inner CV.
- [ ] Thresholds, calibration, augmentation và class weights chỉ dùng nguồn dữ liệu được phép.
- [ ] Không dùng subject/session/trial ID hoặc tương lai làm predictors.
- [ ] Inner tuning tách outer validation; không test hyperparameter optimization.
- [ ] Early stopping chỉ trên validation group.
- [ ] Khóa test trước model/feature/channel/window selection.
- [ ] Development-only runs không đọc held-out metrics.
- [ ] Không chọn best subset theo test; không loại trial do sai prediction.
- [ ] Online processing không dùng future samples; test parity với offline.
- [ ] Separate zero-calibration và adapted evaluation nếu có calibration người mới.
- [ ] Review class coverage, trial count và grouping claims.
- [ ] Reviewer còn lại xác minh evidence, log và protocol deviations.

---

## 13. Reproducibility checklist

- [ ] Dataset version, raw SHA-256, manifest hash, QC/exclusion report.
- [ ] Protocol version, consent/ethics/safety approval reference phù hợp.
- [ ] Hardware revision, sensor placement/channel mapping, ADC units/reference.
- [ ] Signal mode, measured per-channel fs, timing/skew/jitter, firmware commit.
- [ ] Label mapping, stable interval definition, group split/fold manifests.
- [ ] Config file, filter coefficients/order/cutoff nếu có, state/reset policy.
- [ ] Window/hop sample counts, feature formulas, ordering, thresholds.
- [ ] Model family, hyperparameter grid, selection rule, tuning budget.
- [ ] Random seeds, deterministic settings khi khả thi; ghi non-determinism.
- [ ] Python và package versions, lockfile, OS/CPU architecture/threads.
- [ ] Git commit, dirty state nếu có, run command, run ID duy nhất.
- [ ] Training logs, validation predictions, held-out predictions, metrics và plots.
- [ ] Model bundle checksum, expected input/output schema, export/load parity.
- [ ] Pi benchmark setup, workload, warm-up, timing method, temperature.
- [ ] Software test report và independent rerun/review.
- [ ] Limitations, deviations, failure reasons và reviewer status.

Run registry theo `RESULTS_LOG.md`: run ID; objective/hypothesis; date/owner/reviewer; hardware/mode/fs; dataset/split hashes; Git/config/dependencies/seed/command; actual metrics và sample sizes; deviations; artifact paths; interpretation; review status (Pending/Verified/Invalidated); next task. Không ghi đè run, chỉ tạo ID mới và giữ history. Không gán Verified nếu chưa review evidence.

---

## 14. Task distribution và milestones

Chưa biết tên/kỹ năng/deadline của A/B; phân công dưới đây là đề xuất theo vai trò, không phải cam kết lịch.

| Workstream | Member A – Signal & Edge | Member B – ML & Evaluation |
|---|---|---|
| Acquisition & QC | Lead mode/fs/ADC/QC, adapter | Review metadata/splits |
| Signal processing | Lead RAW/RECT/ENV, causal | Review leakage và filter configs |
| Features | Implement/test definitions | Feature comparison & selection |
| Baseline | Assist feature contract | Lead SVM/RF, grouped validation |
| Experiments A/B/D | Channel/window processing | Model runs, metrics/statistics |
| E/F | Session logging/placement | Group protocols and robustness |
| G | Lead Pi profiling/inference | Verify comparability |
| H/C | Processing ablations | Model ablations; DL gate |
| Reporting | Hardware/DSP/deployment | ML/evaluation/statistics |
| Review | Cross-review B | Cross-review A |

Candidate relative schedule sau khi có dataset hợp lệ; có thể điều chỉnh theo thực tế:

| Week | Deliverable | Owner |
|---|---|---|
| W1 | QC validation, lock grouping and eligibility, starter tests | A+B |
| W2 | Preprocessing/features and SVM/RF grouped baseline | A+B |
| W3 | Baseline review, reference models, split audit | B lead |
| W4 | Experiments A/B/D; Pi setup | A+B |
| W5 | G and E if feasible; H and DL decision | A+B |
| W6 | Freeze evaluation, reproducibility audit, figures, thesis write-up | A+B |

Không ước tính đây là deadline đã duyệt. Nếu acquisition/safety/ethics hoặc dataset chưa sẵn sàng thì W1 chưa bắt đầu theo nghĩa main study; có thể viết/test code offline trước.

---

## 15. Scientific reporting plan

### 15.1. Required figures

| ID | Figure |
|---|---|
| F01 | System architecture |
| F02 | Acquisition & mode-specific signal pipeline |
| F03 | Actual gesture traces with units and metadata |
| F04 | RAW PSD if applicable |
| F05 | Sliding window / labeling illustration |
| F06 | Feature distribution by class/group |
| F07 | Group-aware split/nested validation |
| F08 | Confusion matrices |
| F09 | Seven channel subsets comparison |
| F10 | Feature set comparison |
| F11 | Window length vs Macro-F1 / latency |
| F12 | Cross-session matrix if feasible |
| F13 | Per-subject generalization if feasible |
| F14 | Performance vs Pi inference latency Pareto plot |
| F15 | Pi resource use and deadline misses |

### 15.2. Required tables

| ID | Table |
|---|---|
| T01 | Verified hardware specs |
| T02 | Dataset characteristics and eligibility |
| T03 | Signal preprocessing configuration |
| T04 | Feature definitions / units |
| T05 | Model hyperparameters and search budget |
| T06 | Baseline metrics |
| T07 | Channel ablation |
| T08 | Feature ablation |
| T09 | Window/hop comparison |
| T10 | Pi computational benchmark |
| T11 | Related studies with protocol differences |
| T12 | Limitations and threats to validity |

### 15.3. Results templates (TBD, not observations)

| Model | Accuracy | Bal. Acc. | Macro-F1 | p95 processing (ms) | Model size |
|---|---:|---:|---:|---:|---:|
| Dummy | TBD | TBD | TBD | TBD | TBD |
| LR | TBD | TBD | TBD | TBD | TBD |
| SVM-RBF | TBD | TBD | TBD | TBD | TBD |
| RF | TBD | TBD | TBD | TBD | TBD |
| kNN | TBD | TBD | TBD | TBD | TBD |
| CNN-Lite (conditional) | TBD | TBD | TBD | TBD | TBD |

| Run ID | Protocol / split | Subset | Feature set | W/H | Macro-F1 | Delta | Evidence |
|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

| True / Predicted | Rest | Fist | Open | Flexion | Extension |
|---|---:|---:|---:|---:|---:|
| Rest | — | — | — | — | — |
| Fist | — | — | — | — | — |
| Open | — | — | — | — | — |
| Flexion | — | — | — | — | — |
| Extension | — | — | — | — | — |

Thứ tự gesture ở đây là ứng viên. Không điền số liệu trước run verified. Khi đối chiếu related studies, ghi mode/channels/sampling/dataset/subject/session, evaluation protocol, metric level và device; không so sánh trực tiếp random window split accuracy với cross-subject Macro-F1. Schematic/synthetic waveform phải có caption rõ là minh họa, không phải raw signal thật.

### 15.4. Paper / thesis methods outline

Introduction (research problem, verified gap, RQs) → Related Work → Hardware & Dataset (ethics, placement, mode, sampling, trials) → Signal Processing & Features → Baselines and optional DL → Evaluation Protocol (grouping, QC, statistics) → Results (pre-specified experiments) → Discussion (resource-performance, error analysis, limitations) → Conclusion → Reproducibility / data & code availability theo consent/license. Không tuyên bố novelty chỉ vì dùng 3 sensors hoặc Raspberry Pi; xác minh qua PROMPT 02.

---

## 16. Reviewer critical review

| Concern | Risk | Mitigation / evidence |
|---|---|---|
| Mode/wiring chưa xác minh | Rất cao | Datasheet revision + bench logs |
| Fs, skew, jitter, aliasing | Rất cao | Per-channel timing, analog bandwidth, throughput |
| Random window leakage | Rất cao | Locked groups, audit |
| Selection bias from QC | Cao | Predefined thresholds, exclusion table |
| Quá ít independent subjects | Cao | Feasibility claim, collect more if needed |
| Overlap tạo pseudo-replication | Cao | Group statistics, trial counts |
| Unfair comparison | Cao | Same eligibility/splits, budget |
| Best subset chọn trên test | Cao | Dev-only selection, lock |
| Session drift / electrode replacement | Cao | Protocol + E |
| Accuracy-only report | Cao | Macro-F1, per-class, uncertainty |
| Offline-online mismatch | Cao | Causal parity, streaming tests |
| Real-time claim thiếu Pi benchmark | Cao | Actual sustained-load timing |
| Generalization claim quá mức | Cao | Explicit estimand và group scope |
| Novelty chưa xác minh | Cao | Literature matrix and reviewer check |
| Safety / ethics | Bắt buộc | Approved gates before human acquisition |

Câu hỏi tự phản biện: Vì sao 3 kênh? Kênh nào mang thông tin bổ sung? Cửa sổ được chọn như thế nào? Baseline phi tuyến có cần thiết? Session mới có giảm performance? Các kết quả có phụ thuộc split? Latency thực tế trên Pi bao nhiêu? Có thể tái tạo từ raw/config/commit không? Nếu chưa có evidence, trả lời là pending, không thay bằng giả định.

---

## 17. Deliverables và acceptance gates

| ID | Deliverable | Current status |
|---|---|---|
| A | Signal processing architecture | Designed |
| B | Preprocessing comparison | Designed |
| C | Feature selection plan | Designed, selector chưa code |
| D | Baseline ML strategy | Designed + starter SVM/RF |
| E | Deep learning plan | Designed, conditional |
| F | Training & evaluation protocol | Designed, starter partial |
| G | Leakage checklist | Prepared |
| H | Ablation matrix | Designed |
| I | Python architecture | Target designed + starter |
| J | Reproducibility checklist | Prepared |
| K | Task distribution | Proposed |
| L | Scientific reporting | Designed |
| M | Automated tests | 10/10 trong báo cáo phần mềm |
| N | Actual sEMG results | Pending |
| O | Pi benchmark | Pending |

| Gate | Acceptance evidence | Status |
|---|---|---|
| G05.1 | Verified mode/fs/QC + safety/ethics | Pending |
| G05.2 | Feature unit/integration tests, real-data sanity | Partial: starter tests only |
| G05.3 | SVM/RF grouped baseline with actual data | Pending |
| G05.4 | Leakage audit and fixed folds + test lock | Pending main study |
| G05.5 | A/B/D reproducible results | Pending |
| G05.6 | Actual Pi benchmark (G) | Pending |
| G05.7 | Document DL go/no-go based on development evidence | Pending |
| G05.8 | Reviewed report, verified runs, limitations | Pending |

Designed không đồng nghĩa Approved hoặc Verified. Acceptance criteria về accuracy/Macro-F1, practical margin, drop rate, latency và RAM chưa chốt. Không bắt buộc giả thuyết đúng để nghiệm thu experiment; yêu cầu phương pháp đúng và evidence có thể kiểm tra.

---

## 18. Research decisions, blockers và handoff

### 18.1. Proposed research decisions (không ghi đè tài liệu chung)

| ID dự kiến | Decision | Proposed value | Approval evidence |
|---|---|---|---|
| D10 | Primary baseline (chi tiết D05) | SVM-RBF + RF | Grouped dataset và review |
| D11 | Initial features | FS01 MAV/RMS/VAR/WL | Mode, feature tests |
| D12 | Window candidate | 200 ms | Experiment D |
| D13 | Hop candidate | 50 ms | Throughput/latency test |
| D14 | Primary metric | Macro-F1 | Estimand & GVHD review |
| D15 | Evaluation | Group-aware nested CV + hold-out if feasible | Class/group coverage |
| D16 | Processing | Mode-specific, causal-compatible | Pilot + parity |
| D17 | Selection | Performance-resource trade-off | Predeclared rule/margin |
| D18 | DL gate | Evidence-based | Development review |
| D19 | Testing | pytest + integration/regression | Test report |
| D20 | Reproducibility | Immutable data, configs, hashes, seeds | Independent rerun |

Tất cả Proposed; ID cần kiểm tra trùng trước khi thêm vào `RESEARCH_DECISIONS.md`. Ghi phương án thay thế, lý do, evidence, ngày, người duyệt và status; giữ lịch sử. Không sửa trực tiếp các tài liệu chung trong lần export này.

### 18.2. Blockers

| Blocker | Dependency / next task |
|---|---|
| Mode, fs, analog bandwidth, ADC, serial throughput chưa chốt | PROMPT 03 bench validation |
| Placement, gesture set, rest/stable interval | PROMPT 03–04 pilot |
| Dataset chưa có, subject/session counts TBD | PROMPT 04, ethics/safety before collection |
| QC thresholds, ZC/SSC offsets, spectral band | Pilot and development, not test |
| Separate development runner/fixed folds chưa hoàn thiện | B lead, trước official ablation |
| Online parity, ring buffer, benchmark | PROMPT 06 |
| Deadline, budget, targets chưa duyệt | A+B/GVHD |
| Novelty chưa verified | PROMPT 02 and literature review |

### 18.3. Immediate tasks for A/B

A: xác minh acquisition gate, schema adapter, mode-specific QC và feature parity; chưa đo người nếu chưa approved. B: bổ sung fixed group folds, development-only runner, Dummy/LR, reporting theo group, test-lock audit. Cả hai review code, chốt RQs/estimands/thresholds và common protocol sau pilot. Sau đó chạy baseline thật, lưu evidence vào run registry; chỉ khi cần mở DL. Không cập nhật `RESULTS_LOG.md` bằng synthetic test metrics như biological performance.

### 18.4. Handoff PROMPT 06 – REAL-TIME DEPLOYMENT & EDGE AI

Input cần bàn giao: verified fs/mode/channel order, acquisition transport contract, feature definitions, frozen preprocessing config, W/H, selected model bundle, expected labels, test fixtures, benchmark acceptance targets. Nhiệm vụ tiếp: streaming ingestion, ring buffer, causal filter state, queue management, prediction timing, restart/recovery, output smoothing, calibration policy, resource monitoring, parity tests và actual Pi benchmark. Nếu model chưa trained, dùng fixtures để test software only, không tạo gesture performance claims.

---

## 19. References

Các liên kết dưới đây được giữ từ phân tích PROMPT 05; đây là reading list, không phải systematic review mới. Cần đối chiếu metadata/DOI và revision với nguồn gốc khi đưa vào bibliography chính thức; lần export Markdown này không thực hiện lại việc xác minh trực tuyến.

| ID | Reference / link | Relevance |
|---|---|---|
| R1 | Smith et al. (2011), *Determining the Optimal Window Length for Pattern Recognition-Based Myoelectric Control*. [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4241762/) | Window length vs controller delay; context-specific 150–250 ms |
| R2 | *Real-Time Hand Gesture Recognition Using Surface Electromyography and Machine Learning: A Systematic Literature Review* (2020). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7250028/) | Real-time recognition methodology |
| R3 | *Gesture Recognition Using Surface Electromyography and Deep Learning for Prostheses Hand: State-of-the-Art, Challenges, and Future* (2021). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8107289/) | Feature engineering and DL |
| R4 | *Selection of the Best Set of Features for sEMG-Based Hand Gesture Recognition Applying a CNN Architecture* (2022). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9269838/) | Feature comparison |
| R5 | *Comparative Study of sEMG Feature Evaluation Methods Based on the Hand Gesture Classification Performance* (2024). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11175337/) | Feature evaluation |
| R6 | [MyoWare Technical Specifications](https://myoware.com/products/technical-specifications/) | Output modes; verify hardware revision |
| R7 | [Scikit-learn Cross-Validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Group-aware splitting |
| R8 | [Scikit-learn Nested CV example](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html) | Inner/outer CV methodology; example must be adapted to grouped data |

Internal project basis: `PROJECT_CONTEXT.md`, `RESEARCH_DECISIONS.md`, `EXPERIMENT_PROTOCOL.md`, `RESULTS_LOG.md`, PROMPT 05 analysis, `semg_ml_starter/README.md`, `configs/template.json`, `semg/pipeline.py`, `semg/train.py`, `TEST_REPORT.txt`. Các file PROMPT 01–04 chi tiết chưa được cung cấp trực tiếp trong lần export này; các điểm phụ thuộc chúng được giữ Pending, không suy diễn nội dung chưa kiểm tra.

---

## 20. Final recommendation

Pipeline ưu tiên: **3-channel MyoWare → verified mode/fs → mode-specific QC/preprocessing → candidate 200 ms window / 50 ms hop → 12 FS01 features → SVM-RBF và Random Forest → group-aware evaluation → channel/feature/window ablation → cross-session nếu đủ dữ liệu → Pi benchmark thực**.

Research title ứng viên: *An Experimental Evaluation of Low-Channel sEMG-Based Hand Gesture Recognition Using Classical Machine Learning on Resource-Constrained Edge Devices.*

Đóng góp tiềm năng là channel contribution analysis, mode-specific processing, rigorous group-aware evaluation, cross-session robustness và performance-resource trade-off trên edge device. SVM/RF/CNN hay số lượng ba cảm biến tự chúng không chứng minh novelty. Cần xác minh literature gap, hardware và actual data.

Model/thinking effort đề xuất cho PROMPT 06: GPT-6.2, High nếu tài khoản hỗ trợ. Đây là gợi ý cấu hình làm việc, không phải yêu cầu kỹ thuật của hệ thống sEMG.

**Trạng thái kết thúc PROMPT 05:** hoàn thành thiết kế nghiên cứu, có starter SVM/RF và báo cáo 10 software tests pass; chưa có dataset thật, accuracy, Macro-F1 hoặc latency verified. Tài liệu ở trạng thái Draft/Proposed. Các quyết định mới, ngưỡng, lịch và tiêu chí nghiệm thu cần nhóm/GVHD duyệt.
