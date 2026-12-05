# RESULTS_LOG — v1.1 | Weekly #01–#02

**Cập nhật:** 25/11/2026 (theo log Raspberry Pi; ngày Kaggle audit không được xác nhận riêng).  
**Dự án:** sEMG Hand Gesture Recognition — hai sinh viên.  
**Trạng thái:** kết quả public-dataset và offline replay có minh chứng; independent review/GVHD approval còn Pending. Không có kết quả acquisition MyoWare trên người. Bản v1.0 là template chưa có run; bản này bổ sung lịch sử, không tuyên bố đã thay thế file trong Project tự động.

## 1. Run registry

| Run ID | Ngày / kỳ | Protocol / dataset | Config / split | Owner đề xuất | Review | Evidence |
|---|---|---|---|---|---|---|
| W01-EDA | W1 | Ozdemir 2022 v2 audit/EDA | 40 subjects, 4CH, RAW/FILTERED | B | Pending | `ozdemir-2022.ipynb` |
| W01-CV | W1 | 5-fold GroupKFold theo subject | S01–S39, 45 windows/class/subject | B | Pending | `ozdemir-2022.ipynb`, Cell 17–18 |
| W01-S40 | W1 | Stable-window test, 5 classes | v9 LDA, S40 không train/tune; Rest calibration | B | Pending | `ozdemir-2022.ipynb`, Cell 19 |
| W01-PI | W1 | Offline replay 1,000 + 31,996 decisions | exported v9 / S40 preprocessed | A | Pending | W1 user terminal log, `Weekly_Report_01_Ozdemir_2022_4CH_RaspberryPi4.pptx` |
| W02-FREEZE | 25/11/2026 | Repeat full replay, record hashes | same v9 LDA / S40 | A | Pending | `baseline_checksums.txt`, `pi_replay_W01_baseline.json` |
| W02-E01 | 25/11/2026 | All-valid vs stable; raw vs smooth | S40 reference, same predictions | B | Pending | `evaluation_comparison.json` |
| W02-E02 | 25/11/2026 | Stable Rest contiguous false runs | 20 ms hop; raw/smooth | B | Pending | `rest_event_analysis.json` |
| W02-E03 | 25/11/2026 | Rank false runs by duration | same stable Rest mask | B | Pending | `false_events_detailed.csv` |
| W02-E04 | W2 | Local waveform/RMS/probability/timeline | S40 preprocessed; event 375.22–393.88 s | B | Pending | `long_event_analysis.json`, `analyze_longest_false_event.py`, 5 PNGs |
| W02-E05 | W2 | Original signal audit | S40 RAW/FILTERED 2 kHz; 3 intervals | B | Pending | `original_signal_audit.json`, `01_original_raw_filtered_S40.png` |

Owner A/B theo kế hoạch phân công, không xác nhận danh tính hoặc người thực hiện từng task. Actual hours, Git commit, Kaggle version ID, seed và reviewer sign-off chưa có log đầy đủ; ghi TBD. Không đánh dấu Verified trước khi người review kiểm tra evidence và protocol.

## 2. Shared configuration — v9 (W1/W2)

- Ozdemir 2022 v2: 40 subjects, 4 kênh cố định CH1–4, fs_in=2,000 Hz, 640 s/subject, 1,280,000 samples/channel; RAW/FILTERED MAT/CSV.
- Preprocessing trên RAW: causal elliptic LP pass420 stop490 (1 dB/60 dB @2 kHz) → decimate2 → HP20 order4 → notch50 Q30 @1 kHz; fixed Rest RMS calibration 2–8 s.
- fs_out=1,000 Hz; window=100 samples (100 ms), hop=20 samples (20 ms), ZC threshold 0.05 (normalized); log amplitude; 20 features (MAV, RMS, WL, ZC, SSC × 4 channels).
- Classes: 0 Rest, 1 Flex, 2 Extend, 3 Close, 4 Open. Open proxy = Abduction theo mapping v9. OOD/unspecified loại khỏi 5-class metrics. Giữ nguyên bốn kênh theo yêu cầu GVHD; MyoWare 3CH là domain khác.
- Training S01–S39, 45 eligible windows/class/subject, 8,775 total final development samples; S40 không train/chọn model trong W1. LDA được chọn theo tiêu chí đơn giản trong 1 pp BA so với mô hình tốt nhất.
- Post-processing: EMA alpha=0.3, confidence=0.8 (nếu thấp → Rest), hold=5 consecutive candidate decisions. EMA state khởi tạo zero. scikit-learn 1.6.1 (config); Pi NumPy 2.2.4, SciPy 1.15.3 (W1 terminal).
- Hardware scope: Raspberry Pi 4 Model B, preprocessed offline replay; không gồm ADC, live sensor, filtering, I/O, GUI hoặc end-to-end latency.

## 3. Weekly #01 results

### W01-EDA / W01-CV

160 files (40 mỗi RAW MAT, RAW CSV, FILTERED MAT, FILTERED CSV). MAT–CSV chỉ đối chiếu 64 mẫu đầu, không phải toàn bộ recording. Các hình EDA chính minh họa S01, không suy rộng đặc điểm cho 40 người. LDA mean CV BA 74.79%, SVM-RBF 75.35%, HistGB 74.41%. S40 không tham gia model selection. LDA không phải mô hình BA cao nhất.

### W01-S40

22,176 stable eligible windows, accuracy 67.6902958153%, balanced accuracy 86.6171589740%, macro-F1 67.6477596303%. Subject-specific Rest calibration được sử dụng. Confusion matrix xem W02-E01 (raw stable khớp W1).

### W01-PI

Full replay 31,996 decisions; raw/smooth agreement=1.0; max probability absolute diff=3.480673664846279e-07. All-valid metrics trên 23,496 windows: accuracy=66.3006469186%, BA=83.8495130941%, macro-F1=66.0605536677%. 1,000-decision run chỉ chứa Rest và Extend trong ground truth; không coi BA/Macro-F1 là toàn bộ năm lớp. W1 full replay latency (ms): feature p50/p95/p99 = 0.330257/0.346275/0.3588499; inference = 0.074721/0.076703/0.089017. Parity là độ khớp reference, không phải accuracy.

## 4. Weekly #02 — W02-FREEZE

Command on Pi: `python3 pi_replay.py --export . | tee ~/emg/weekly02/pi_replay_W01_baseline.json`. Baseline hashes ghi bằng `sha256sum config.json model_lda.json pi_replay.py S40.npz ref_S40_best.npz > ~/emg/weekly02/baseline_checksums.txt`.

| Artifact | SHA-256 recorded on Pi |
|---|---|
| `config.json` | `72c10117f7ee1b882d19d8823b6fbe7eb7719bd55abc6f0b36f325c04cd854bb` |
| `model_lda.json` | `9a45e7a00cec11875c79635b7288862d0a7a81032b3b2939280807f894c03276` |
| `pi_replay.py` | `181ebc028aed13c4c35d0e59f51d19731c3febfc2347db8328dfa658461a9cd9` |
| `S40.npz` | `79bba59cc67df3b7b483f88f50e35f82a939eaf2b67a2b1ed468fcb831387751` |
| `ref_S40_best.npz` | `292a333d2474cc773a23e0ccb6e27e84cd519aa38e81765be7f676a35e5975b2` |

W2 full replay: 31,996 decisions; raw/smooth agreement=1.0; max probability diff=3.480673664846279e-07; confusion matrix và recognition metrics giống W1 all-valid. Hashes được ghi nhận từ log, không tái tính từ các file model/NPZ từ xa.

| Component | W1 p50/p95/p99 (ms) | W2 p50/p95/p99 (ms) |
|---|---|---|
| Feature | 0.330257 / 0.346275 / 0.3588499 | 0.331481 / 0.3570515 / 0.49213865 |
| Classifier | 0.074721 / 0.076703 / 0.089017 | 0.074977 / 0.07955 / 0.1126339 |

Không cộng các percentile riêng thành p95 end-to-end; cần repeated benchmark và mô tả điều kiện máy.

## 5. W02-E01 — Evaluation consistency

Nhãn `y_i=label[ends_i-1]`. All-valid = y_i thuộc 0..4. Stable = toàn bộ label trong [end−window−margin, end+margin) (clipped tại biên) giống y_i, với window 100 và margin 200 samples ở 1 kHz. Mask chỉ dùng offline; không dùng future ground truth trong inference. 1,320 windows bị loại, 5.62% all valid.

| Evaluation | N | Accuracy | BA |
|---|---:|---:|---:|
| raw_all | 23,496 | 66.30065% | 83.84951% |
| raw_stable | 22,176 | 67.69030% | 86.61716% |
| smooth_all | 23,496 | 79.05601% | 71.38333% |
| smooth_stable | 22,176 | 80.09109% | 73.95363% |

Accuracy = trace(C)/N; BA = mean recall over 5 classes. Raw-stable CM matches W1 notebook. Smooth increases accuracy (+12.40 pp), decreases BA (−12.66 pp). Rest comprises 15,656/22,176 (~70.6%).

### raw_all
| True \ Pred | Rest | Flex | Extend | Close | Open |
|---|---:|---:|---:|---:|---:|
| Rest | 9272 | 1162 | 58 | 3081 | 2923 |
| Flex | 40 | 1433 | 0 | 24 | 3 |
| Extend | 17 | 0 | 1383 | 4 | 96 |
| Close | 93 | 31 | 0 | 1339 | 37 |
| Open | 118 | 42 | 136 | 53 | 2151 |

### raw_stable
| True \ Pred | Rest | Flex | Extend | Close | Open |
|---|---:|---:|---:|---:|---:|
| Rest | 8947 | 1094 | 30 | 2929 | 2656 |
| Flex | 10 | 1366 | 0 | 4 | 0 |
| Extend | 5 | 0 | 1338 | 1 | 36 |
| Close | 44 | 31 | 0 | 1275 | 30 |
| Open | 69 | 40 | 136 | 50 | 2085 |

### smooth_all
| True \ Pred | Rest | Flex | Extend | Close | Open |
|---|---:|---:|---:|---:|---:|
| Rest | 14208 | 687 | 34 | 1428 | 139 |
| Flex | 105 | 1395 | 0 | 0 | 0 |
| Extend | 100 | 0 | 1341 | 0 | 59 |
| Close | 632 | 0 | 0 | 868 | 0 |
| Open | 1686 | 0 | 51 | 0 | 763 |

### smooth_stable
| True \ Pred | Rest | Flex | Extend | Close | Open |
|---|---:|---:|---:|---:|---:|
| Rest | 13533 | 636 | 1 | 1398 | 88 |
| Flex | 43 | 1337 | 0 | 0 | 0 |
| Extend | 37 | 0 | 1301 | 0 | 42 |
| Close | 547 | 0 | 0 | 833 | 0 |
| Open | 1572 | 0 | 51 | 0 | 757 |

| Recall | Raw stable | Smooth stable |
|---|---:|---:|
| Rest | 57.147% | 86.440% |
| Flex | 98.986% | 96.884% |
| Extend | 96.957% | 94.275% |
| Close | 92.391% | 60.362% |
| Open | 87.605% | 31.807% |

## 6. W02-E02 — Temporal stability

Stable Rest exposure = 15,656 × 0.02 = 313.12 s. False run = consecutive non-Rest predictions inside stable Rest; split at mask gaps or non-contiguous hops. D_j = L_j × hop; FER = 60 × events / stable Rest exposure in seconds. Không phải số lần kích hoạt thiết bị vật lý.

| Metric | Raw | Smooth |
|---|---:|---:|
| false_windows | 6709 | 2123 |
| false_window_rate | 0.4285258 | 0.13560296 |
| false_prediction_events | 836 | 54 |
| events_per_minute_of_stable_rest | 160.19417 | 10.347471 |
| mean_event_duration_ms | 160.50239 | 786.2963 |
| max_event_duration_ms | 18660 | 18580 |

False runs giảm 93.54%; mean duration tăng ~4.90×; longest duration gần như không đổi. Wrong decision exposure 134.18 s → 42.46 s. Không suy luận hold kéo dài mọi lỗi: selection effect do loại lỗi ngắn cũng có thể làm mean tăng.

## 7. W02-E03 — Longest false events

| Method | Start (s) | End exclusive (s) | Duration (s) | Windows | Dominant |
|---|---:|---:|---:|---:|---|
| Raw | 375.22 | 393.88 | 18.66 | 933 | Close 100% |
| Smooth | 375.38 | 393.96 | 18.58 | 929 | Close 100% |

Nằm trong inter-cycle Rest theo segmentation 372–402 s. Smooth start muộn 160 ms, end muộn 80 ms, không phải onset/offset latency cử chỉ thật. 929/2,123 = 43.76% smooth false windows. Top 10 mỗi method lưu trong `false_events_detailed.csv`; rank không phải matched events.

## 8. W02-E04 — Localized signal/probability analysis

Postprocessing reference agreement=1.0; event n=933; mean raw Close probability=0.991375810; EMA mean=0.989403564; fraction EMA Close >= 0.8=0.995712755 (929/933). Probability calibration chưa kiểm tra; không đồng nhất posterior với empirical correctness.

| Group | N windows | CH1 RMS median | CH2 | CH3 | CH4 |
|---|---:|---:|---:|---:|---:|
| Calibration Rest | 296 | 0.976131 | 0.966366 | 0.875063 | 1.000856 |
| Other stable Rest | 14723 | 1.013141 | 1.071459 | 1.046646 | 1.121851 |
| False Close event | 933 | 0.152692 | 0.182558 | 2.839481 | 1.651444 |
| True Close | 1380 | 0.355827 | 0.825684 | 2.190357 | 10.548678 |

RMS window = sqrt(mean(x²)), 100 samples. Causal RMS envelope = sqrt(mean(x[n−24:n+1]²)), 25 samples. Calibration subset may overlap Other Rest; windows overlap and are not independent. Five original plots: `plots/01_long_event_emg.png`, `02_long_event_rms_envelope.png`, `03_long_event_probabilities.png`, `04_long_event_timeline.png`, `05_rest_close_rms_boxplot.png`. CH1/2 lower, CH3/4 higher than calibration; True Close CH4 differs notably. High-confidence false label already in raw LDA.

## 9. W02-E05 — Original RAW/FILTERED quality audit

Kaggle S40 2 kHz original MAT; calibration 2–8 s (12,000 samples/channel), event 375.22–393.88 s (37,320), after 394–400 s (12,000). FILTERED is dataset-provided, not v9 filter. Centered RMS = sqrt(mean((x−mean(x))²)) = population std. RAW centered RMS retains low-frequency drift. Units from MAT metadata not reproduced in audit JSON, so no asserted physical unit.

| Channel | RAW calibration mean | RAW event mean | Δ mean | FILTERED calibration RMS | Event RMS | After RMS | Event/calibration |
|---|---:|---:|---:|---:|---:|---:|---:|
| CH1 | 1.086221 | 1.377860 | +0.291639 | 0.026000 | 0.005570 | 0.008514 | 0.214× |
| CH2 | 6.561751 | 6.861434 | +0.299683 | 0.024080 | 0.005701 | 0.015839 | 0.237× |
| CH3 | 0.865482 | -0.330636 | -1.196118 | 0.008939 | 0.028337 | 0.014345 | 3.170× |
| CH4 | -0.000564 | -0.000576 | -0.000012 | 0.001511 | 0.002721 | 0.002483 | 1.800× |

Original and v9 show same directional RMS shift (CH1/2 down, CH3/4 up); not numerical filter equivalence: whole-interval centered RMS vs median per-window RMS. Evidence shows changes present in original signal, reduces plausibility of explanation solely by v9/Pi. Does not identify cause (actual motion, electrode contact, noise, labeling, fixed normalization). Do not delete/relabel interval because classifier is wrong.

## 10. Interpretation / limitations / follow-up

- S40 đã được dùng để phân tích khám phá. W1 được đánh giá held-out theo training/model selection v9; từ W2 trở đi S40 không còn là test hoàn toàn chưa quan sát. Không tối ưu tham số trên S40; chỉ dùng diagnostic benchmark. Nested subject-wise evaluation có thể đánh giá quy trình cải tiến, nhưng cần báo cáo exploratory history; independent prospective/external validation cho claim xác nhận.
- Không gọi lỗi là label error, electrode failure hay confirmed motion. Chỉ biết output không khớp protocol label, tín hiệu khác calibration; chưa có ground truth sinh lý trực tiếp. Không chứng minh novelty.
- W3: 45/100/250/500 cap, fixed subject folds S01–S39, actual counts, train runtime, BA/Macro-F1/class recall/per-subject; full eligible data phải xử lý imbalance riêng; test không dùng để fit scaler/tune.
- PP0–PP7 ablation trên chronological out-of-fold probabilities từ development subjects; kiểm tra semantics bypass, không reset giữa window được chọn; đánh giá false run rate/duration, BA/recall, OOD riêng, onset/offset theo protocol. Chưa chạy, kết quả TBD.
- Hardware 3CH acquisition, ADC, power/isolation, safety, ethics, consumables và consent: pending; không được thu người trước gate. Literature/gap và paper submission: chưa có đủ evidence để đánh dấu Done.
- Review: A kiểm tra system evidence, B kiểm tra metric/protocol; GVHD xác nhận scope. Thêm actual hours, split manifests và commit khi có; giữ các run cũ.

## 11. Hardware validation log

| Test ID | Điều kiện | Metric / unit | Tiêu chí | Kết quả | Status | Evidence |
|---|---|---|---|---|---|---|
| W01-PI / W02-FREEZE | Preprocessed offline replay | raw/smooth agreement | khớp reference | 1.0 / 1.0 | observed; review pending | Pi logs |
| HW-LIVE | MyoWare/Arduino/Pi, chưa đo | SPS/channel, jitter, drop, latency | TBD sau safety & protocol | TBD | Pending / NO-GO for human study | TBD |

## 12. Template cho mỗi run (giữ lại từ v1.0)

- Run ID / objective / hypothesis:
- Ngày, người thực hiện, người review:
- Hardware revision, signal mode, measured sampling rate:
- Dataset manifest, checksum, split IDs, exclusions:
- Git commit, config path, dependencies, seed, command:
- Metrics, units, sample size, uncertainty:
- Actual observations:
- Deviations, failures, confounders:
- Artifacts: raw log reference, metric CSV, plots, test report:
- Interpretation / limitations:
- Review status: Pending / Verified / Invalidated:
- Follow-up task / decision ID:

Quy tắc: phân biệt simulation/unit test, public dataset offline replay và dữ liệu đo người. Không ghi đè run; tạo ID mới khi rerun, ghi lý do nếu invalidated. Chỉ chuyển Verified khi người review kiểm tra evidence/protocol; không suy ra novelty từ một kết quả.

## 13. Evidence manifest

- `ozdemir-2022.ipynb` (executed W1 notebook).
- `Weekly_Report_01_Ozdemir_2022_4CH_RaspberryPi4.pptx`, W1 terminal transcript.
- `Weekly02_Analysis.7z`: `Weekly02_Analysis/` chứa `baseline_checksums.txt`, `pi_replay_W01_baseline.json`, `evaluation_comparison.json`, `rest_event_analysis.json`, `false_events_detailed.csv`, `long_event_analysis.json`, `analyze_longest_false_event.py`, `plots/01–05`.
- `original_signal_audit.json`, `01_original_raw_filtered_S40.png`.
- Output: `Weekly_Report_02_Ozdemir_4CH_Failure_Analysis.pptx`; `sEMG_Project_Management_16Week_2Members_W02.xlsx` (sheet W02_EVIDENCE).
