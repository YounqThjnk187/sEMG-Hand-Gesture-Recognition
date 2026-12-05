# RESULTS_LOG — v1.3 | Weekly #01–#04

**Cập nhật:** 29/11/2026 (v11 run UTC 26/11/2026 08:06:13; W1–W3 retained).  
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


---

## Weekly #03 — Training Data Scaling (v10)

**Run:** `20261126T070136130029Z` · 26/11/2026 · owner đề xuất B / support A · review Pending.

**Evidence:** `Ozdemir_4CH_Weekly03_v10_20261126T070136130029Z_SUMMARY.zip`; ZIP integrity and all listed SUMMARY SHA-256 entries verified against supplied archive. Full ZIP, NPZ arrays and model files were not provided/independently inspected. No new Pi measurements. Actual hours, reviewer sign-off, Git commit TBD.

### Run registry W3

| Run | Objective | Config/split | Evidence | Review |
|---|---|---|---|---|
| W03-LEGACY | Reproduce v9 | 45 cap, balanced validation subset | `metrics/legacy_v9_cv.csv` | Pending |
| W03-E00 | Scaling cap 45 | Fixed 5-fold S01–S39 | `metrics/confusion_45.csv`, `metrics/scaling_summary.csv` | Pending |
| W03-E01 | Scaling cap 100 | Fixed 5-fold S01–S39 | `metrics/confusion_100.csv`, `metrics/scaling_summary.csv` | Pending |
| W03-E02 | Scaling cap 250 | Fixed 5-fold S01–S39 | `metrics/confusion_250.csv`, `metrics/scaling_summary.csv` | Pending |
| W03-E03 | Scaling cap 500 | Fixed 5-fold S01–S39 | `metrics/confusion_500.csv`, `metrics/scaling_summary.csv` | Pending |
| W03-TEMP | Rest/OOD temporal metrics | Full chronological OOF raw; stable mask | `metrics/rest_event_metrics.csv`, `metrics/false_event_durations.csv` | Pending |
| W03-STATS | Paired descriptive comparisons | 39 subject deltas | `metrics/paired_subject_deltas.csv` | Pending |

### Protocol/configuration

- Dataset DOI: 10.17632/ckwc76xr2z.2; core SHA-256 `bd06c5f29f1cca5a13486288c9e3286f11a899d47afee2418870566132218f9c`. All 4 channels; 20 TD features. Input 2 kHz, output 1 kHz, causal v9 preprocessing, window=100, hop=20, margin=200 ms, calibration 2–8 s. Feature-major; log1p first 12; ZC threshold 0.05. StandardScaler+LDA(lsqr, shrinkage=auto); seed 2026; caps 45/100/250/500. S40 excluded from all v10 model selection/training; diagnostic previously inspected. Full-data experiment not run.
- 39 RAW caches regenerated (`cache_audit.csv`), not reused; RAW hashes recorded. 31,996 full decisions/subject; 30,196 stable windows; 22,176 stable five-class windows (Rest 15,656; Flex/Extend/Close 1,380 each; Open 2,380); 864,864 scored windows per cap. OOD=-2 excluded from five-class scores; unspecified=-1. Overlap 80%.
- Fixed subject-wise five folds; nested samples, first 45 from v9; validation all stable five-class windows. Each scaler/model fit only on training subjects. Legacy metrics use original balanced validation subset. OOF arrays are reported exported by notebook but not independently inspected.
- Software versions: python=3.13.15 (main, Aug  6 2026, 11:06:22) [GCC 13.3.0], numpy=2.1.3, scipy=1.16.3, sklearn=1.6.1, pandas=2.3.3

### Legacy reproduction

| Fold | v9 rounded BA | v10 BA | Abs diff |
|---|---:|---:|---:|
| 1 | 0.7928 | 0.792777778 | 0.000022222 |
| 2 | 0.6878 | 0.687777778 | 0.000022222 |
| 3 | 0.7889 | 0.788888889 | 0.000011111 |
| 4 | 0.7494 | 0.749444444 | 0.000044444 |
| 5 | 0.7206 | 0.720634921 | 0.000034921 |

Mean legacy BA = 74.790476%; all folds within 0.0001 of rounded baseline. Do not directly compare with full stable validation.

### Scaling results (development only)

|          cap |   n_subjects |   mean_subject_BA |   sd_subject_BA |   mean_subject_MacroF1 |   mean_subject_Accuracy |   mean_subject_rest_FWR |   mean_subject_events_per_min |   max_event_s |   mean_subject_OOD_nonrest |   mean_fold_fit_s |   min_fold_train_windows |   max_fold_train_windows |   mean_model_bytes |          n_eval |   pooled_accuracy |   pooled_BA |   pooled_MacroF1 |
|-------------:|-------------:|------------------:|----------------:|-----------------------:|------------------------:|------------------------:|------------------------------:|--------------:|---------------------------:|------------------:|-------------------------:|-------------------------:|-------------------:|----------------:|------------------:|------------:|-----------------:|
|  45.00000000 |  39.00000000 |        0.74784782 |      0.11193141 |             0.63686173 |              0.67264795 |              0.36805255 |                  117.99359302 |   29.40000000 |                 0.70938679 |        0.02847591 |            6975.00000000 |            7200.00000000 |      4689.00000000 | 864864.00000000 |        0.67264795 |  0.74784782 |       0.62114635 |
| 100.00000000 |  39.00000000 |        0.74974398 |      0.10952075 |             0.63760625 |              0.67304224 |              0.36905160 |                  120.07193113 |   29.40000000 |                 0.70964256 |        0.04106317 |           15500.00000000 |           16000.00000000 |      4689.00000000 | 864864.00000000 |        0.67304224 |  0.74974398 |       0.62239182 |
| 250.00000000 |  39.00000000 |        0.75023629 |      0.10819439 |             0.63772366 |              0.67287574 |              0.36990815 |                  120.66644393 |   29.40000000 |                 0.71092141 |        0.08830654 |           38750.00000000 |           40000.00000000 |      4694.00000000 | 864864.00000000 |        0.67287574 |  0.75023629 |       0.62308314 |
| 500.00000000 |  39.00000000 |        0.75123362 |      0.10805426 |             0.63957795 |              0.67598489 |              0.36549107 |                  121.59014976 |   29.40000000 |                 0.70408914 |        0.13843965 |           77500.00000000 |           80000.00000000 |      4688.40000000 | 864864.00000000 |        0.67598489 |  0.75123362 |       0.62493293 |

### Per-class recall (mean subject)

|   cap |    Close |   Extend |     Flex |     Open |     Rest |
|------:|---------:|---------:|---------:|---------:|---------:|
|    45 | 0.696730 | 0.881308 | 0.794444 | 0.734809 | 0.631947 |
|   100 | 0.700725 | 0.880268 | 0.792048 | 0.744732 | 0.630948 |
|   250 | 0.703159 | 0.879301 | 0.788759 | 0.749871 | 0.630092 |
|   500 | 0.705240 | 0.879803 | 0.787737 | 0.748880 | 0.634509 |

### Confusion matrices (true rows; predicted columns: Rest, Flex, Extend, Close, Open)

**Cap 45**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 385857 |  48701 |     1208 |   95613 |  79205 |
| Flex   |   4383 |  42757 |        0 |    5135 |   1545 |
| Extend |    199 |      0 |    47432 |      40 |   6149 |
| Close  |   8352 |   3795 |      154 |   37498 |   4021 |
| Open   |   8033 |   3600 |     6726 |    6256 |  68205 |

**Cap 100**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 385247 |  48534 |     1224 |   94510 |  81069 |
| Flex   |   4446 |  42628 |        0 |    5181 |   1565 |
| Extend |    212 |      0 |    47376 |      41 |   6191 |
| Close  |   8306 |   3727 |      140 |   37713 |   3934 |
| Open   |   8170 |   3045 |     6747 |    5732 |  69126 |

**Cap 250**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 384724 |  47131 |     1235 |   96226 |  81268 |
| Flex   |   4514 |  42451 |        0 |    5308 |   1547 |
| Extend |    225 |      0 |    47324 |      51 |   6220 |
| Close  |   8200 |   3752 |      143 |   37844 |   3881 |
| Open   |   8047 |   2597 |     6784 |    5789 |  69603 |

**Cap 500**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 387421 |  47269 |     1246 |   95546 |  79102 |
| Flex   |   4556 |  42396 |        0 |    5328 |   1540 |
| Extend |    228 |      0 |    47351 |      56 |   6185 |
| Close  |   8239 |   3720 |      145 |   37956 |   3760 |
| Open   |   8332 |   2477 |     6829 |    5671 |  69511 |

### Temporal metrics (raw only; stable Rest)

|   cap |   false_windows |   false_events |   mean_FWR |   mean_FER |     max_s |   OOD_nonrest |
|------:|----------------:|---------------:|-----------:|-----------:|----------:|--------------:|
|    45 |   224727.000000 |   24015.000000 |   0.368053 | 117.993593 | 29.400000 |      0.709387 |
|   100 |   225337.000000 |   24438.000000 |   0.369052 | 120.071931 | 29.400000 |      0.709643 |
|   250 |   225860.000000 |   24559.000000 |   0.369908 | 120.666444 | 29.400000 |      0.710921 |
|   500 |   223163.000000 |   24747.000000 |   0.365491 | 121.590150 | 29.400000 |      0.704089 |

Pooled event duration summary (seconds):

|   cap |        count |     mean |       max |      p95 |
|------:|-------------:|---------:|----------:|---------:|
|    45 | 24015.000000 | 0.187156 | 29.400000 | 0.640000 |
|   100 | 24438.000000 | 0.184415 | 29.400000 | 0.620000 |
|   250 | 24559.000000 | 0.183933 | 29.400000 | 0.620000 |
|   500 | 24747.000000 | 0.180356 | 29.400000 | 0.600000 |

S20 max 29.40 s across caps; S05 cap45 FWR 91.43%, S13 cap45 max 28.56 s. These are output runs, not physical activations. No causal diagnosis; no exclusions based on errors.

### Paired subject comparison

|          cap |   n_subjects |   mean_delta_BA |   median_delta_BA |   descriptive_CI_low |   descriptive_CI_high |    improved |       worse |       ties |
|-------------:|-------------:|----------------:|------------------:|---------------------:|----------------------:|------------:|------------:|-----------:|
| 100.00000000 |  39.00000000 |      0.00189616 |        0.00004895 |          -0.00026694 |            0.00459417 | 20.00000000 | 19.00000000 | 0.00000000 |
| 250.00000000 |  39.00000000 |      0.00238847 |        0.00016461 |          -0.00136519 |            0.00712312 | 20.00000000 | 19.00000000 | 0.00000000 |
| 500.00000000 |  39.00000000 |      0.00338580 |        0.00101246 |          -0.00085069 |            0.00863127 | 21.00000000 | 18.00000000 | 0.00000000 |

500−45 mean ΔBA = +0.3386 pp. All descriptive intervals include zero; shared training folds, one seed, overlapping windows. Do not claim equivalence or confirmed improvement.

### Proposed decision / W4
- Cap45 primary, cap500 sensitivity (proposed; `selection_review.json` selected=null). v11 uses chronological OOF probabilities, no fitting; eight PP factorial variants and bounded parameter screening, asymmetric hold/hysteresis. Reset state per subject, mask only after inference. Guardrails proposed before run, not independently validated.
- Need full archive `Ozdemir_4CH_Weekly03_v10_20261126T070136130029Z.zip` for W4. Summary ZIP is insufficient. No S40 tuning; selection on OOF is exploratory, independent/nested confirmation remains necessary.
- Hardware safety, ethics, literature novelty and actual hours remain unverified. No claim of live hardware performance or journal acceptance.

### Artifacts
- `Weekly_Report_03_Ozdemir_4CH_TrainingScaling.pptx` (30 slides).
- `sEMG_Project_Management_16Week_2Members_W03.xlsx` (W03_EVIDENCE).
- `Ozdemir_2022_Research_Pipeline_v11_4CH_TemporalAblation.ipynb` (proposed W4; no real W4 results yet).


---

## Weekly #04 — Temporal Post-processing Ablation (v11)

Run ID `20261126T080613005389Z`; upstream v10 `20261126T070136130029Z`. Evidence: `ozdermir-2022-week-4.ipynb`, `Ozdemir_4CH_Weekly04_v11_20261126T080613005389Z_SUMMARY.zip`, `Ozdemir_4CH_Weekly04_v11_20261126T080613005389Z.zip`. Review status **Pending**; A/B assigned by plan only. Actual hours, Git commit, reviewer approval TBD. W3 notes preserved as historical context.

### W04 run registry

| Run | Objective | Evidence | Status |
|---|---|---|---|
| W04-E00 | Input hashes / OOF shape | `logs/input_hash_audit.csv; Cell 02–03` | Pending review; output available |
| W04-E01 | Raw metric parity | `logs/raw_v10_parity.csv; Cell 05` | Pending review; output available |
| W04-E02 | PP7 implementation parity | `Cell 04` | Pending review; output available |
| W04-E03 | Factorial PP0–PP7 | `metrics/screening_summary.csv; plots/01_factorial_ablation.png` | Pending review; output available |
| W04-E04 | 50-configuration screening | `metrics/primary_guardrails.csv` | Pending review; output available |
| W04-E05–06 | Asymmetric & hysteresis | `configs/candidate_grid.json; primary_guardrails.csv` | Pending review; output available |
| W04-E07 | Candidate selection | `configs/selection_review.json` | Pending review; output available |
| W04-E08 | Cap500 sensitivity | `screening_summary.csv; plots/06_cap_sensitivity.png` | Pending review; output available |
| W04-E09 | Paired subject analysis | `metrics/paired_descriptive_deltas.csv; per_subject_metrics.csv` | Pending review; output available |
| W04-E10 | Longest runs reanalysis | `predictions/pp_45_*.npz` | Pending review; output available |

### Provenance and scope

- FULL and SUMMARY ZIP CRC pass; SHA-256 manifests 84/84 and 78/78 match. 78 shared files byte-identical. Six exported prediction arrays independently re-scored against the corresponding confusion CSVs (all match). Full v10 OOF probability archive not supplied here; its eight input hash checks and fold validation are recorded in executed notebook logs.
- Nine code cells completed without recorded errors. Input OOF shape (39, 31996, 5) per cap; S01–S39 only, no S40, no fit. Raw v10 metric parity max absolute difference 1.42e-14; PP7 exact reference implementation parity 1.0 on both caps (not accuracy).
- Python 3.13.16, NumPy 2.1.3, pandas 2.3.3; x86_64 Kaggle. No new Pi measurements. 4CH, 20 TD features, fs 1 kHz after v9 filtering; 100 ms window, 20 ms hop. Full timeline before stable mask; reset state by subject; 864,864 stable five-class decisions per cap.
- Candidate grid: 8 factorial, 32 additional symmetric, 6 asymmetric, 4 hysteresis (50 cap45); 9 cap500 = 59 runs. EMA alpha in (0.15, 0.3, 0.6, 1); confidence in (0.5, 0.65, 0.8); H in (1, 3, 5). PP7: .3/.8/5.
- EMA: pbar[t] = alpha*p[t] + (1-alpha)*pbar[t-1]; zero initial state. Winner with confidence below tau maps to Rest. Hold requires consecutive candidate decisions; H=1 no additional confirmation wait.
- Engineering guardrails: BA drop ≤2 pp, each active recall drop ≤5 pp, max false duration nonincrease, FWR strictly lower. Rank passing candidates by FWR then FER, onset misses, p95 onset, BA. Not safety criteria or noninferiority.

### Factorial results (cap 45)

| name    |   mean_BA |   mean_MacroF1 |   mean_RestFWR |   mean_FER |   max_event_s |
|:--------|----------:|---------------:|---------------:|-----------:|--------------:|
| PP0_raw |  0.747848 |       0.636862 |       0.368053 | 117.993593 |     29.400000 |
| PP1     |  0.754056 |       0.644956 |       0.357471 |  49.835895 |     31.420000 |
| PP2     |  0.647606 |       0.649801 |       0.095030 |  42.539601 |     28.120000 |
| PP3     |  0.635554 |       0.644600 |       0.080408 |  14.607327 |     28.100000 |
| PP4     |  0.751044 |       0.641787 |       0.362140 |  24.316065 |     37.980000 |
| PP5     |  0.750605 |       0.642872 |       0.357730 |  23.834558 |     42.620000 |
| PP6     |  0.649155 |       0.650751 |       0.090166 |   9.507291 |     28.400000 |
| PP7_v9  |  0.630810 |       0.640628 |       0.079740 |   7.551786 |     28.400000 |

### Selection and passing configurations

Selected `grid_a0.3_t0.5_h1` (alpha 0.3, tau 0.5, enter/exit/switch=1, symmetric). 7/50 pass. Status `exploratory_candidate_only`. H5 alternative retained; FWR difference 0.0183 pp, FER lower but missed rate/timing worse. No post-hoc change of rank.

| name              |   mean_BA |   mean_RestFWR |   mean_FER |   max_event_s |   onset_miss_rate |   onset_p95_ms | pareto   |
|:------------------|----------:|---------------:|-----------:|--------------:|------------------:|---------------:|:---------|
| grid_a0.3_t0.5_h1 |  0.749820 |       0.246371 |  53.353838 |     29.380000 |          0.035897 |    1809.000000 | False    |
| grid_a0.3_t0.5_h5 |  0.748291 |       0.246554 |  23.937738 |     29.380000 |          0.051282 |    2080.000000 | True     |
| grid_a0.3_t0.5_h3 |  0.748981 |       0.246949 |  35.076255 |     29.380000 |          0.042308 |    1934.000000 | False    |
| grid_a0.6_t0.5_h3 |  0.748475 |       0.259029 |  43.954640 |     29.180000 |          0.035897 |    1740.000000 | False    |
| grid_a0.6_t0.5_h1 |  0.746866 |       0.260741 |  87.801187 |     28.960000 |          0.030769 |    1485.000000 | False    |
| grid_a1_t0.5_h3   |  0.749754 |       0.264927 |  43.487874 |     29.000000 |          0.035897 |    1720.000000 | False    |
| grid_a1_t0.5_h1   |  0.744300 |       0.270916 | 132.379820 |     29.000000 |          0.026923 |    1422.000000 | False    |

### Primary and sensitivity comparison (fractions unless indicated)

|   cap | name              |   mean_accuracy |   mean_BA |   mean_MacroF1 |   pooled_MacroF1 |   mean_RestFWR |   mean_FER |   false_windows |   false_events |   event_mean_s |   event_p95_s |   max_event_s |   mean_OOD_nonrest |
|------:|:------------------|----------------:|----------:|---------------:|-----------------:|---------------:|-----------:|----------------:|---------------:|---------------:|--------------:|--------------:|-------------------:|
|    45 | PP0_raw           |        0.672648 |  0.747848 |       0.636862 |         0.621146 |       0.368053 | 117.993593 |          224727 |          24015 |       0.187156 |      0.640000 |     29.400000 |           0.709387 |
|    45 | PP7_v9            |        0.807518 |  0.630810 |       0.640628 |         0.665029 |       0.079740 |   7.551786 |           48688 |           1537 |       0.633546 |      1.644000 |     28.400000 |           0.177770 |
|    45 | grid_a0.3_t0.5_h1 |        0.749646 |  0.749820 |       0.675112 |         0.667377 |       0.246371 |  53.353838 |          150430 |          10859 |       0.277061 |      0.860000 |     29.380000 |           0.538452 |
|   500 | PP0_raw           |        0.675985 |  0.751234 |       0.639578 |         0.624933 |       0.365491 | 121.590150 |          223163 |          24747 |       0.180356 |      0.600000 |     29.400000 |           0.704089 |
|   500 | PP7_v9            |        0.808015 |  0.639084 |       0.647594 |         0.671010 |       0.084945 |   8.372312 |           51866 |           1704 |       0.608756 |      1.577000 |     28.720000 |           0.191099 |
|   500 | grid_a0.3_t0.5_h1 |        0.746398 |  0.754151 |       0.676011 |         0.667844 |       0.255349 |  56.837388 |          155912 |          11568 |       0.269557 |      0.840000 |     28.960000 |           0.546736 |

### Class recall

|   cap | name              |     Rest |     Flex |   Extend |    Close |     Open |
|------:|:------------------|---------:|---------:|---------:|---------:|---------:|
|    45 | PP0_raw           | 0.631947 | 0.794444 | 0.881308 | 0.696730 | 0.734809 |
|    45 | PP7_v9            | 0.920260 | 0.637105 | 0.803883 | 0.375511 | 0.417292 |
|    45 | grid_a0.3_t0.5_h1 | 0.753629 | 0.767094 | 0.883575 | 0.653214 | 0.691586 |
|   500 | PP0_raw           | 0.634509 | 0.787737 | 0.879803 | 0.705240 | 0.748880 |
|   500 | PP7_v9            | 0.915055 | 0.633854 | 0.803289 | 0.397696 | 0.445529 |
|   500 | grid_a0.3_t0.5_h1 | 0.744651 | 0.761390 | 0.881921 | 0.664939 | 0.717852 |

### Timing and missed detections

|   cap | name              |   onset_trials |   onset_missed |   onset_miss_rate |   onset_p50_ms |   onset_p95_ms |   return_trials |   return_missed |   return_miss_rate |   return_p50_ms |   return_p95_ms |
|------:|:------------------|---------------:|---------------:|------------------:|---------------:|---------------:|----------------:|----------------:|-------------------:|----------------:|----------------:|
|    45 | PP0_raw           |            780 |             17 |          0.021795 |     320.000000 |    1080.000000 |             585 |              28 |           0.047863 |      440.000000 |     2464.000000 |
|    45 | PP7_v9            |            780 |            119 |          0.152564 |     860.000000 |    2840.000000 |             585 |               0 |           0.000000 |       20.000000 |      616.000000 |
|    45 | grid_a0.3_t0.5_h1 |            780 |             28 |          0.035897 |     500.000000 |    1809.000000 |             585 |               0 |           0.000000 |      260.000000 |      860.000000 |
|   500 | PP0_raw           |            780 |             16 |          0.020513 |     300.000000 |    1060.000000 |             585 |              22 |           0.037607 |      420.000000 |     2508.000000 |
|   500 | PP7_v9            |            780 |            103 |          0.132051 |     860.000000 |    2840.000000 |             585 |               0 |           0.000000 |       20.000000 |      616.000000 |
|   500 | grid_a0.3_t0.5_h1 |            780 |             27 |          0.034615 |     500.000000 |    1656.000000 |             585 |               0 |           0.000000 |      260.000000 |      836.000000 |

Timing relative to protocol label starts, first correct prediction among hits; missed segments reported separately. Not physiological onset, not hardware latency. FWR/FER computed over stable Rest; event duration run length ×20 ms; not actuator activations. OOD nonrest not a true OOD detector.

### Confusion matrices (counts; rows true, columns predicted)

**Cap 45, PP0_raw**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 385857 |  48701 |     1208 |   95613 |  79205 |
| Flex   |   4383 |  42757 |        0 |    5135 |   1545 |
| Extend |    199 |      0 |    47432 |      40 |   6149 |
| Close  |   8352 |   3795 |      154 |   37498 |   4021 |
| Open   |   8033 |   3600 |     6726 |    6256 |  68205 |

**Cap 45, PP7_v9**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 561896 |  25341 |      575 |   15246 |   7526 |
| Flex   |  18060 |  34289 |        0 |    1370 |    101 |
| Extend |   8363 |      0 |    43265 |       1 |   2191 |
| Close  |  32463 |    601 |       54 |   20210 |    492 |
| Open   |  50384 |    546 |     3113 |      44 |  38733 |

**Cap 45, grid_a0.3_t0.5_h1**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 460154 |  42468 |     1059 |   58646 |  48257 |
| Flex   |   8085 |  41285 |        0 |    3582 |    868 |
| Extend |    555 |      0 |    47554 |       4 |   5707 |
| Close  |  13377 |   2754 |      138 |   35156 |   2395 |
| Open   |  17152 |   2812 |     6268 |    2395 |  64193 |

**Cap 500, PP0_raw**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 387421 |  47269 |     1246 |   95546 |  79102 |
| Flex   |   4556 |  42396 |        0 |    5328 |   1540 |
| Extend |    228 |      0 |    47351 |      56 |   6185 |
| Close  |   8239 |   3720 |      145 |   37956 |   3760 |
| Open   |   8332 |   2477 |     6829 |    5671 |  69511 |

**Cap 500, PP7_v9**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 558718 |  25520 |      589 |   16301 |   9456 |
| Flex   |  18160 |  34114 |        0 |    1441 |    105 |
| Extend |   8292 |      0 |    43233 |       1 |   2294 |
| Close  |  31346 |    543 |       52 |   21404 |    475 |
| Open   |  47902 |    317 |     3198 |      49 |  41354 |

**Cap 500, grid_a0.3_t0.5_h1**
|        |   Rest |   Flex |   Extend |   Close |   Open |
|:-------|-------:|-------:|---------:|--------:|-------:|
| Rest   | 454672 |  41756 |     1078 |   60421 |  52657 |
| Flex   |   8215 |  40978 |        0 |    3747 |    880 |
| Extend |    588 |      0 |    47465 |       2 |   5765 |
| Close  |  13081 |   2582 |      122 |   35787 |   2248 |
| Open   |  15586 |   1862 |     6392 |    2349 |  66631 |

### Paired subject differences (candidate − raw)

|   cap | name              | metric      |   mean_delta |   descriptive_low |   descriptive_high |   n |
|------:|:------------------|:------------|-------------:|------------------:|-------------------:|----:|
|    45 | grid_a0.3_t0.5_h1 | BA          |   0.00197188 |       -0.00456697 |         0.00844654 |  39 |
|    45 | grid_a0.3_t0.5_h1 | MacroF1     |   0.03825048 |        0.02698785 |         0.04959729 |  39 |
|    45 | grid_a0.3_t0.5_h1 | RestFWR     |  -0.12168187 |       -0.14497285 |        -0.10016943 |  39 |
|    45 | grid_a0.3_t0.5_h1 | FER         | -64.63975473 |      -75.19395366 |       -53.60417240 |  39 |
|    45 | grid_a0.3_t0.5_h1 | event_max_s |  -0.01282051 |       -0.89901282 |         1.07232051 |  39 |
|   500 | grid_a0.3_t0.5_h1 | BA          |   0.00291688 |       -0.00310658 |         0.00889935 |  39 |
|   500 | grid_a0.3_t0.5_h1 | MacroF1     |   0.03643316 |        0.02615490 |         0.04702932 |  39 |
|   500 | grid_a0.3_t0.5_h1 | RestFWR     |  -0.11014209 |       -0.13065348 |        -0.09121902 |  39 |
|   500 | grid_a0.3_t0.5_h1 | FER         | -64.75276129 |      -75.40498113 |       -53.38688043 |  39 |
|   500 | grid_a0.3_t0.5_h1 | event_max_s |   0.16205128 |       -0.69385897 |         1.21491026 |  39 |

Cap45: FWR improves 39/39; FER 37/39; BA 21/39; Macro-F1 34/39; max duration improves 24/39, worsens 12/39, ties 3. Cap500 FWR improves 39/39. Intervals descriptive only (shared training folds and selected using same development data). Not independent confirmation.

### Longest candidate false runs (cap45; re-derived from FULL predictions)

|   sid |   start_s |   end_s |   duration_s | dominant   |
|------:|----------:|--------:|-------------:|:-----------|
|    33 |    374.10 |  403.48 |        29.38 | Flex       |
|    20 |    507.28 |  536.26 |        28.98 | Close      |
|    20 |    239.84 |  268.54 |        28.70 | Close      |
|    20 |    106.30 |  134.54 |        28.24 | Close      |
|    13 |    507.94 |  536.12 |        28.18 | Flex       |
|    10 |    373.56 |  400.96 |        27.40 | Flex       |
|     5 |    107.08 |  134.10 |        27.02 | Flex       |
|    33 |    509.06 |  535.60 |        26.54 | Flex       |
|    33 |    240.56 |  264.16 |        23.60 | Flex       |
|    13 |    112.76 |  134.56 |        21.80 | Flex       |

S20 raw max 29.40 s (507.02–536.42 s); selected S33 max 29.38 s (374.10–403.48 s). S05 highest selected FWR ~70.37%. No source EMG or probability arrays in v11 FULL; waveform, causes and true muscle state not established. Do not relabel or exclude because of errors.

### Interpretation / decision

- Candidate reduces Rest FWR ~33.06% relative and FER ~54.78% relative vs raw cap45, BA +0.197 pp and mean subject Macro-F1 +3.825 pp. Still sustained false runs and OOD errors, onset p95 increases 729 ms. Asymmetric/hysteresis variants tested: 0/10 pass active recall guardrail. Do not generalize to all variants.
- Keep candidate frozen as exploratory baseline, H5 comparator; cap500 sensitivity not independent. Future confirmatory evaluation: new independent dataset or nested outer group folds with classifier and PP selection within training portion. S40 already inspected.
- W5 proposed: audit S05/S20/S33 RAW/FILTERED; compare binary Rest–Active LDA/logistic and single-stage/two-stage pipelines with fixed splits, then nested evaluation. No v12 results yet. Hardware/safety/ethics/literature pending, no live human acquisition or real-time Pi claim.

### Deliverables

- `Weekly_Report_04_Ozdemir_4CH_TemporalAblation.pptx` (35 slides, seven original plots plus two re-derived timelines).
- `sEMG_Project_Management_16Week_2Members_W04.xlsx` (W04_EVIDENCE).
- Original input/output archives above; SHA256 manifest inside each; executed notebook preserved.
