# RESULTS_LOG — v1.6 | Ozdemir W01–W06 + DS2 v1.0–v1.5 / W07

**Cập nhật 03/12/2026.** Giữ nguyên toàn bộ v1.5 bên dưới (historical snapshot), thêm DS2 và W07. GVHD sign-off, hardware evidence, actual hours và DS1 results chưa có trong bộ nguồn đã đối chiếu.

---

# RESULTS_LOG — v1.5 | Weekly #01–#06

**Cập nhật:** 30/11/2026 (v13 run UTC 30/11/2026 07:30:47; W1–W5 retained).  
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

---

## Weekly #05 — Rest–Active Detection & Hierarchical Classification (v12.1)


**Run:** `20261129T100724982175Z` (UTC). **Review:** Pending GVHD / independent review. **Decision:** no candidate passed; retain v11 cap45 exploratory reference.


### Run registry (W05)


| Run ID     | Scope                                       | Evidence                                                      |
|:-----------|:--------------------------------------------|:--------------------------------------------------------------|
| W05-AUDIT  | Input integrity / feature reconstruction    | logs/input_hashes.csv; feature_reconstruction.csv             |
| W05-PARITY | v12 failure → v12.1 bounded parity          | logs/parity_review_cap45.json; parity_worst_windows_cap45.csv |
| W05-BINARY | Five binary detectors, cap45                | metrics/binary_detector_metrics.csv; binary_pooled_auc_ap.csv |
| W05-STAGE2 | Active-only LDA                             | metrics/stage2_metrics.csv                                    |
| W05-SCREEN | 80 configurations, 78 candidates            | metrics/primary_guardrails.csv; hierarchical_metrics.csv      |
| W05-REST   | Inter-cycle Rest comparison                 | metrics/rest_type_comparison.csv                              |
| W05-CASES  | S05/S20/S33 waveform, scores, contributions | failure_analysis/; metrics/case_summary.csv                   |
| W05-COST   | 30 fits, computational cost                 | metrics/computational_cost.csv                                |
| W05-NESTED | Nested split design only                    | executed notebook Cell 12; splits/                            |



All runs exploratory; owner B for ML, A support/reproducibility (proposed, actual hours unreported).


### Provenance and configuration


- FULL `Ozdemir_4CH_Weekly05_v12_1_20261129T100724982175Z.zip` and `_SUMMARY.zip`: CRC pass; 181/181 and 147/147 SHA-256 entries verified; all 147 common manifest files byte-identical. Input v10 58 and v11 84 hashes passed per run logs.
- 39 development subjects S01–S39, 5 frozen group folds, cap45 (8,775 across subjects; 6,975–7,200 per fold); 4CH; 20 TD features; 2 kHz→1 kHz; 100 ms window, 20 ms hop, 200 ms transition margin; initial Rest RMS 2–8 s. No S40 tuning. 1,247,844 continuous decisions and 864,864 stable eligible per configuration.
- Six classifiers per fold, 30 fits. Binary Rest/Active empirical prior vs balanced prior; LR empirical vs balanced class weights. Hard/EMA gate thresholds 0.3–0.9, soft raw/fixed v11 post-processing. 80 configurations = 2 references + 78 new. Cap500 and nested training not run.


### Parity and deviations from initial protocol


| Metric                      | Value                    |
|:----------------------------|:-------------------------|
| n_windows                   | 1247844                  |
| max_probability_abs_diff    | 0.05160224996918447      |
| mean_window_error           | 5.056701497756357e-07    |
| p95_window_error            | 1.3127624013897769e-06   |
| p99_window_error            | 2.117910619774399e-06    |
| p999_window_error           | 3.482561795490488e-06    |
| windows_gt_1e5              | 8                        |
| windows_gt_1e4              | 5                        |
| fraction_windows_gt_1e4     | 4.006911120300294e-06    |
| label_disagreements         | 1                        |
| label_disagreement_fraction | 8.013822240600588e-07    |
| raw_agreement               | 0.999999198617776        |
| cap                         | 45                       |
| pp_label_disagreements      | 0                        |
| pp_agreement                | 1.0                      |
| status                      | bounded_exploratory_only |
| original_v12_strict_pass    | False                    |



Strict v12 parity failed (max >1e-5; 1 raw mismatch). v12.1 allowed bounded exploratory after seeing failure, not a prespecified criterion. Limits: max .10, p99.9 1e-4, fraction >1e-4 .001, label disagreement .0001. Frozen and local guardrails both enforced; pass/fail identical for all 78 candidates. Python 3.13.15→3.13.18; removing 2-thread limit did not resolve max error. No root-cause claim. Raw agreement is not classification accuracy.



|   sid |   fold |   time_s |   max_probability_abs_diff |   frozen_raw |   refit_raw |   frozen_pp |   refit_pp |
|------:|-------:|---------:|---------------------------:|-------------:|------------:|------------:|-----------:|
|    14 |      1 |   268.08 |                0.0516022   |            4 |           4 |           0 |          0 |
|    14 |      1 |   268.06 |                0.0127468   |            4 |           4 |           0 |          0 |
|    14 |      1 |   268.04 |                0.00933238  |            0 |           0 |           0 |          0 |
|    14 |      1 |   268.02 |                0.00442929  |            0 |           0 |           0 |          0 |
|     3 |      2 |   268.02 |                0.00019863  |            2 |           2 |           0 |          0 |
|    39 |      1 |   125.42 |                1.36406e-05 |            0 |           0 |           0 |          0 |
|    17 |      3 |   268.02 |                1.25804e-05 |            0 |           0 |           0 |          0 |
|     4 |      1 |   117.92 |                1.17977e-05 |            4 |           4 |           0 |          0 |



S14 four adjacent windows 268.02–268.08 s; largest error Extend probability .21864636→.27024861, both Raw Open and PP Rest. S31 144.86 s: single raw Rest→Close disagreement at ~7.35e-7, both PP Rest. Audit original features/frozen model before attributing to ZC/SSC or BLAS.


### Binary detector results (threshold .5, mean subject metrics)


| detector      |   roc_auc |       AP |   sensitivity |   specificity |   binary_BA |   pooled_auc |   pooled_AP |
|:--------------|----------:|---------:|--------------:|--------------:|------------:|-------------:|------------:|
| LDA_balanced  |  0.928365 | 0.868277 |      0.748085 |      0.846436 |    0.79726  |     0.879559 |    0.772393 |
| LDA_empirical |  0.919923 | 0.851129 |      0.95385  |      0.443466 |    0.698658 |     0.870808 |    0.754779 |
| LR_balanced   |  0.929038 | 0.870367 |      0.771166 |      0.833553 |    0.802359 |     0.881995 |    0.785056 |
| LR_empirical  |  0.928816 | 0.867733 |      0.939814 |      0.523456 |    0.731635 |     0.883095 |    0.783965 |
| collapsed     |  0.923851 | 0.864149 |      0.938792 |      0.553875 |    0.746333 |     0.894215 |    0.81309  |



Binary balanced accuracy = (sensitivity + specificity)/2. Balanced LR has highest mean subject binary BA; collapsed has highest pooled AUC/AP. Subject AUC and pooled AUC differ; calibration not verified. Empirical data 45 Rest:180 Active per subject; balanced policy affects decision operating point.


### Stage 2 (true Active windows only)


| metric   |     mean |
|:---------|---------:|
| accuracy | 0.824835 |
| BA       | 0.830317 |
| recall_1 | 0.839186 |
| recall_2 | 0.888109 |
| recall_3 | 0.799396 |
| recall_4 | 0.794576 |



Hard gate recall R_k = P(gate Active|y=k) × P(stage2=k|gate Active,y=k). Active-only Stage 2 results are not system-level results.


### Seven guardrails and negative finding


| guardrail          |   pass |   fail |
|:-------------------|-------:|-------:|
| pass_BA            |     30 |     48 |
| pass_active_recall |     25 |     53 |
| pass_FWR           |     39 |     39 |
| pass_FER           |     52 |     26 |
| pass_duration      |     39 |     39 |
| pass_onset_miss    |     55 |     23 |
| pass_onset_p95     |     44 |     34 |





|   number_passed |   candidates |
|----------------:|-------------:|
|               2 |            2 |
|               3 |           36 |
|               4 |           28 |
|               5 |           12 |



Guardrails: BA≥v11−.02, active recall≥raw−.05/class, FWR<v11, FER≤v11, duration≤v11, onset miss≤v11+.02, onset p95≤v11. Engineering thresholds, not clinical/safety or non-inferiority criteria. `selected:null`; no paired candidate CI (CSV empty).


### Full screening table (all 80 configurations)


| name                        |   mean_BA |   mean_MacroF1 |   mean_RestFWR |   mean_FER |   max_event_s |   onset_miss_rate |   onset_p95_ms |   mean_OOD_nonrest | pass_all   |
|:----------------------------|----------:|---------------:|---------------:|-----------:|--------------:|------------------:|---------------:|-------------------:|:-----------|
| Raw                         |  0.747848 |       0.636862 |      0.368053  |  117.994   |         29.4  |        0.0217949  |           1080 |           0.709387 | False      |
| v11                         |  0.74982  |       0.675112 |      0.246371  |   53.3538  |         29.38 |        0.0358974  |           1809 |           0.538452 | False      |
| LDA_empirical_hard_t0.3     |  0.720455 |       0.53506  |      0.686235  |   58.1394  |         47.52 |        0.00512821 |            925 |           0.93428  | False      |
| LDA_empirical_hard_ema_t0.3 |  0.722663 |       0.537017 |      0.69397   |   25.7557  |         47.52 |        0.0128205  |           1111 |           0.937844 | False      |
| LDA_empirical_hard_t0.4     |  0.726258 |       0.557283 |      0.625835  |   68.6982  |         47.52 |        0.00512821 |            965 |           0.90275  | False      |
| LDA_empirical_hard_ema_t0.4 |  0.729357 |       0.560311 |      0.631764  |   30.104   |         47.52 |        0.0153846  |           1120 |           0.906788 | False      |
| LDA_empirical_hard_t0.5     |  0.730063 |       0.580611 |      0.556534  |   80.2199  |         47.52 |        0.00641026 |           1026 |           0.863396 | False      |
| LDA_empirical_hard_ema_t0.5 |  0.733541 |       0.584404 |      0.561187  |   33.7005  |         47.52 |        0.0205128  |           1200 |           0.866168 | False      |
| LDA_empirical_hard_t0.6     |  0.73089  |       0.605615 |      0.472523  |   91.383   |         44.84 |        0.0102564  |           1060 |           0.814115 | False      |
| LDA_empirical_hard_ema_t0.6 |  0.734674 |       0.610631 |      0.473496  |   38.7613  |         46.6  |        0.024359   |           1360 |           0.815078 | False      |
| LDA_empirical_hard_t0.7     |  0.72698  |       0.630643 |      0.37036   |   91.1816  |         35.38 |        0.0128205  |           1180 |           0.747209 | False      |
| LDA_empirical_hard_ema_t0.7 |  0.730829 |       0.637457 |      0.363539  |   38.2159  |         44.2  |        0.0269231  |           1420 |           0.746    | False      |
| LDA_empirical_hard_t0.8     |  0.709094 |       0.647824 |      0.251905  |   76.1124  |         29.38 |        0.0217949  |           1440 |           0.646838 | False      |
| LDA_empirical_hard_ema_t0.8 |  0.711945 |       0.653514 |      0.242139  |   30.61    |         29.32 |        0.0410256  |           1640 |           0.642263 | False      |
| LDA_empirical_hard_t0.9     |  0.644219 |       0.627751 |      0.12171   |   45.8315  |         29.02 |        0.0525641  |           1982 |           0.466954 | False      |
| LDA_empirical_hard_ema_t0.9 |  0.642875 |       0.628171 |      0.11214   |   18.5527  |         29.08 |        0.102564   |           2041 |           0.453885 | False      |
| LDA_empirical_soft_raw      |  0.736406 |       0.599697 |      0.501507  |   97.1955  |         46.02 |        0.00897436 |           1060 |           0.828387 | False      |
| LDA_empirical_soft_pp       |  0.746285 |       0.650157 |      0.350514  |   74.5205  |         29.38 |        0.0333333  |           1500 |           0.683247 | False      |
| LDA_balanced_hard_t0.3      |  0.736351 |       0.643089 |      0.331714  |   89.5946  |         34.32 |        0.0128205  |           1320 |           0.708213 | False      |
| LDA_balanced_hard_ema_t0.3  |  0.741919 |       0.648118 |      0.333843  |   37.3855  |         40.84 |        0.0307692  |           1485 |           0.712801 | False      |
| LDA_balanced_hard_t0.4      |  0.716878 |       0.659689 |      0.225871  |   69.4106  |         29.24 |        0.0217949  |           1536 |           0.604754 | False      |
| LDA_balanced_hard_ema_t0.4  |  0.721262 |       0.664269 |      0.224636  |   28.7331  |         33.94 |        0.0397436  |           1820 |           0.607913 | False      |
| LDA_balanced_hard_t0.5      |  0.685015 |       0.655441 |      0.153564  |   51.6489  |         29.1  |        0.0346154  |           1900 |           0.505771 | False      |
| LDA_balanced_hard_ema_t0.5  |  0.688001 |       0.659147 |      0.150413  |   21.7022  |         29.12 |        0.0589744  |           2021 |           0.503948 | False      |
| LDA_balanced_hard_t0.6      |  0.644028 |       0.632953 |      0.101956  |   36.7075  |         29.08 |        0.0653846  |           2060 |           0.410586 | False      |
| LDA_balanced_hard_ema_t0.6  |  0.64406  |       0.633012 |      0.0983173 |   15.0692  |         29.08 |        0.108974   |           2280 |           0.404904 | False      |
| LDA_balanced_hard_t0.7      |  0.595041 |       0.596626 |      0.0633213 |   25.1661  |         29    |        0.117949   |           2473 |           0.31988  | False      |
| LDA_balanced_hard_ema_t0.7  |  0.594371 |       0.595887 |      0.0599803 |   10.1804  |         29.04 |        0.161538   |           2547 |           0.313236 | False      |
| LDA_balanced_hard_t0.8      |  0.533923 |       0.544345 |      0.0336776 |   13.5706  |         28.94 |        0.184615   |           2685 |           0.227438 | False      |
| LDA_balanced_hard_ema_t0.8  |  0.531287 |       0.540527 |      0.0308803 |    5.4931  |         28.92 |        0.247436   |           2708 |           0.220254 | False      |
| LDA_balanced_hard_t0.9      |  0.441121 |       0.452351 |      0.016422  |    4.11737 |         28.84 |        0.303846   |           2798 |           0.124161 | False      |
| LDA_balanced_hard_ema_t0.9  |  0.437055 |       0.446676 |      0.0151511 |    1.61157 |         28.78 |        0.374359   |           2839 |           0.117603 | False      |
| LDA_balanced_soft_raw       |  0.678084 |       0.660375 |      0.119667  |   45.1338  |         29.08 |        0.0512821  |           2001 |           0.440047 | False      |
| LDA_balanced_soft_pp        |  0.655744 |       0.655746 |      0.080893  |   17.2261  |         28.9  |        0.0974359  |           2434 |           0.334625 | False      |
| LR_empirical_hard_t0.3      |  0.720788 |       0.533553 |      0.682776  |   71.7886  |         47.52 |        0.00512821 |            905 |           0.933062 | False      |
| LR_empirical_hard_ema_t0.3  |  0.722666 |       0.534682 |      0.693297  |   30.5609  |         47.52 |        0.0128205  |           1111 |           0.937947 | False      |
| LR_empirical_hard_t0.4      |  0.730063 |       0.568666 |      0.585102  |   90.8032  |         47.52 |        0.00512821 |           1005 |           0.884865 | False      |
| LR_empirical_hard_ema_t0.4  |  0.732171 |       0.570307 |      0.594131  |   38.5402  |         47.52 |        0.0166667  |           1200 |           0.891147 | False      |
| LR_empirical_hard_t0.5      |  0.738104 |       0.604505 |      0.476544  |  100.861   |         42.62 |        0.00769231 |           1080 |           0.823592 | False      |
| LR_empirical_hard_ema_t0.5  |  0.742148 |       0.608898 |      0.479244  |   43.3159  |         47.52 |        0.0217949  |           1318 |           0.827064 | False      |
| LR_empirical_hard_t0.6      |  0.73913  |       0.637242 |      0.362846  |   94.8813  |         34.62 |        0.0141026  |           1172 |           0.748114 | False      |
| LR_empirical_hard_ema_t0.6  |  0.743625 |       0.643602 |      0.358783  |   39.852   |         42.18 |        0.0282051  |           1480 |           0.748395 | False      |
| LR_empirical_hard_t0.7      |  0.727949 |       0.65965  |      0.256322  |   77.719   |         32.16 |        0.0192308  |           1416 |           0.65462  | False      |
| LR_empirical_hard_ema_t0.7  |  0.732201 |       0.666752 |      0.248721  |   31.8777  |         34.26 |        0.0384615  |           1733 |           0.651451 | False      |
| LR_empirical_hard_t0.8      |  0.694026 |       0.660734 |      0.1607    |   52.7642  |         29.16 |        0.0333333  |           1900 |           0.532297 | False      |
| LR_empirical_hard_ema_t0.8  |  0.694723 |       0.664103 |      0.15267   |   21.5155  |         31    |        0.0551282  |           2052 |           0.524276 | False      |
| LR_empirical_hard_t0.9      |  0.618458 |       0.614847 |      0.0759535 |   28.5563  |         29.08 |        0.0935897  |           2328 |           0.364595 | False      |
| LR_empirical_hard_ema_t0.9  |  0.615727 |       0.61317  |      0.0696235 |   11.2957  |         29.04 |        0.141026   |           2400 |           0.353293 | False      |
| LR_empirical_soft_raw       |  0.746346 |       0.630733 |      0.399473  |  109.621   |         34.24 |        0.0102564  |           1169 |           0.772137 | False      |
| LR_empirical_soft_pp        |  0.75116  |       0.676193 |      0.262889  |   56.9995  |         29.24 |        0.0397436  |           1752 |           0.615823 | False      |
| LR_balanced_hard_t0.3       |  0.737269 |       0.642005 |      0.338125  |   94.277   |         39.5  |        0.0153846  |           1273 |           0.723461 | False      |
| LR_balanced_hard_ema_t0.3   |  0.742561 |       0.646797 |      0.341286  |   39.4196  |         42.16 |        0.0294872  |           1480 |           0.72857  | False      |
| LR_balanced_hard_t0.4       |  0.722721 |       0.660116 |      0.237525  |   76.8789  |         32.16 |        0.0230769  |           1420 |           0.634372 | False      |
| LR_balanced_hard_ema_t0.4   |  0.727648 |       0.665301 |      0.236067  |   32.5852  |         34.32 |        0.0423077  |           1848 |           0.636796 | False      |
| LR_balanced_hard_t0.5       |  0.696352 |       0.659923 |      0.166447  |   57.4122  |         29.12 |        0.0346154  |           1796 |           0.5464   | False      |
| LR_balanced_hard_ema_t0.5   |  0.700011 |       0.664817 |      0.162256  |   24.4242  |         32.16 |        0.0487179  |           2000 |           0.546381 | False      |
| LR_balanced_hard_t0.6       |  0.661729 |       0.644854 |      0.114174  |   42.1072  |         29.08 |        0.0423077  |           1974 |           0.457273 | False      |
| LR_balanced_hard_ema_t0.6   |  0.662497 |       0.646295 |      0.109625  |   17.462   |         29.1  |        0.0794872  |           2260 |           0.451835 | False      |
| LR_balanced_hard_t0.7       |  0.618527 |       0.614615 |      0.0749217 |   29.1901  |         29.06 |        0.0858974  |           2368 |           0.368345 | False      |
| LR_balanced_hard_ema_t0.7   |  0.617458 |       0.613561 |      0.0704293 |   11.6741  |         29.06 |        0.14359    |           2400 |           0.360049 | False      |
| LR_balanced_hard_t0.8       |  0.567866 |       0.572576 |      0.043989  |   17.7764  |         29    |        0.14359    |           2600 |           0.278058 | False      |
| LR_balanced_hard_ema_t0.8   |  0.564578 |       0.568581 |      0.0404547 |    7.25699 |         29    |        0.198718   |           2640 |           0.270164 | False      |
| LR_balanced_hard_t0.9       |  0.490511 |       0.500807 |      0.0206507 |    6.98184 |         28.9  |        0.260256   |           2784 |           0.172265 | False      |
| LR_balanced_hard_ema_t0.9   |  0.486462 |       0.495923 |      0.0182514 |    2.69742 |         28.88 |        0.325641   |           2740 |           0.163955 | False      |
| LR_balanced_soft_raw        |  0.691247 |       0.666711 |      0.131268  |   51.1281  |         29.1  |        0.0384615  |           1951 |           0.483103 | False      |
| LR_balanced_soft_pp         |  0.673664 |       0.667764 |      0.0877979 |   19.9186  |         28.9  |        0.0833333  |           2340 |           0.37184  | False      |
| collapsed_hard_t0.3         |  0.721801 |       0.552283 |      0.625177  |   91.9529  |         46.64 |        0.00897436 |            908 |           0.882221 | False      |
| collapsed_hard_ema_t0.3     |  0.724285 |       0.552911 |      0.6399    |   37.7933  |         47.52 |        0.0192308  |           1076 |           0.889168 | False      |
| collapsed_hard_t0.4         |  0.73235  |       0.582185 |      0.536657  |  106.03    |         45.5  |        0.0128205  |            940 |           0.833775 | False      |
| collapsed_hard_ema_t0.4     |  0.735949 |       0.584631 |      0.545394  |   44.9078  |         47.52 |        0.0217949  |           1118 |           0.840751 | False      |
| collapsed_hard_t0.5         |  0.740803 |       0.611137 |      0.446125  |  108.815   |         36.78 |        0.0179487  |            980 |           0.77786  | False      |
| collapsed_hard_ema_t0.5     |  0.746068 |       0.616179 |      0.446911  |   45.7038  |         42.52 |        0.025641   |           1160 |           0.782099 | False      |
| collapsed_hard_t0.6         |  0.74587  |       0.638962 |      0.355144  |  103.234   |         29.4  |        0.0192308  |           1116 |           0.707363 | False      |
| collapsed_hard_ema_t0.6     |  0.751341 |       0.64557  |      0.349446  |   41.7387  |         35.94 |        0.0294872  |           1328 |           0.70916  | False      |
| collapsed_hard_t0.7         |  0.744103 |       0.663564 |      0.267049  |   86.6466  |         29.22 |        0.0282051  |           1303 |           0.617648 | False      |
| collapsed_hard_ema_t0.7     |  0.748736 |       0.671063 |      0.25792   |   35.1254  |         29.28 |        0.0307692  |           1585 |           0.6129   | False      |
| collapsed_hard_t0.8         |  0.730815 |       0.681772 |      0.182877  |   65.7059  |         29.16 |        0.0358974  |           1580 |           0.500815 | False      |
| collapsed_hard_ema_t0.8     |  0.733161 |       0.689099 |      0.171035  |   26.0406  |         29.16 |        0.05       |           1920 |           0.487825 | False      |
| collapsed_hard_t0.9         |  0.688641 |       0.677912 |      0.101513  |   40.0043  |         29.06 |        0.0641026  |           2091 |           0.346323 | False      |
| collapsed_hard_ema_t0.9     |  0.686523 |       0.680649 |      0.0910882 |   15.3836  |         29.04 |        0.0858974  |           2328 |           0.332489 | False      |



Rates in table are fractions; FER events/minute stable Rest; duration seconds; cue-relative timing ms. Collapsed EMA .8: passes 5/7 but fails active recall and onset p95, retain as comparator only.


### Inter-cycle Rest


| name   | rest_type   |   windows |      FWR |
|:-------|:------------|----------:|---------:|
| Raw    | inter_cycle |    233376 | 0.331919 |
| Raw    | other_rest  |    377208 | 0.390408 |
| v11    | inter_cycle |    233376 | 0.288851 |
| v11    | other_rest  |    377208 | 0.220088 |





| name   |   sid | rest_type   |   n_windows |      FWR |
|:-------|------:|:------------|------------:|---------:|
| v11    |     5 | inter_cycle |        5984 | 0.929311 |
| v11    |     5 | other_rest  |        9672 | 0.564103 |
| v11    |    20 | inter_cycle |        5984 | 0.954713 |
| v11    |    20 | other_rest  |        9672 | 0.179797 |
| v11    |    33 | inter_cycle |        5984 | 0.90742  |
| v11    |    33 | other_rest  |        9672 | 0.26799  |



Inter-cycle FWR 33.19→28.89% (12.98% relative reduction); other Rest 39.04→22.01% (43.62% reduction). Only 15/39 have inter-cycle FWR greater than other Rest after v11; median difference −1.77 pp. Means affected by severe subset; no universal claim.


### Failure analysis: selected cases


|   sid |   start_s |   end_s |   duration_s | dominant   |   raw_mean_probability |   mean_score_margin | contribution_model         |      bias |   Raw_false_fraction |   v11_false_fraction |
|------:|----------:|--------:|-------------:|:-----------|-----------------------:|--------------------:|:---------------------------|----------:|---------------------:|---------------------:|
|     5 |    107.08 |  134.1  |        27.02 | Flex       |               0.943217 |             4.25526 | local_refit_five_class_LDA | -2.05646  |             1        |                    1 |
|    20 |    507.28 |  536.26 |        28.98 | Close      |               0.877817 |             4.39353 | local_refit_five_class_LDA |  0.139384 |             1        |                    1 |
|    33 |    374.1  |  403.48 |        29.38 | Flex       |               0.911658 |             2.89369 | local_refit_five_class_LDA | -2.35767  |             0.994554 |                    1 |



Centered RMS ratio (original FILTERED event/calibration):



| Subject   |      CH1 |      CH2 |      CH3 |     CH4 |
|:----------|---------:|---------:|---------:|--------:|
| S05       | 0.208896 | 0.406876 | 0.882432 | 11.6557 |
| S20       | 3.37754  | 0.468368 | 3.86827  | 13.6327 |
| S33       | 0.360488 | 0.362933 | 0.58713  | 16.1483 |



RMS_centered = sqrt(mean((x−mean(x))²)); ratio = RMS_event/RMS_cal. CH4 calibration denominator ~.002, ratio not direct muscle-contraction magnitude. Cases intentionally chosen for long errors; no causal inference.



#### S05 — original signal audit


| signal   | interval    |   channel |   n_samples |         mean |   centered_rms |
|:---------|:------------|----------:|------------:|-------------:|---------------:|
| RAW      | calibration |         1 |       12000 |  1.5751      |     0.0492495  |
| RAW      | calibration |         2 |       12000 |  1.48385     |     0.034571   |
| RAW      | calibration |         3 |       12000 |  1.21336     |     0.0191186  |
| RAW      | calibration |         4 |       12000 | -0.000577087 |     0.00233586 |
| RAW      | event       |         1 |       54040 |  1.24837     |     0.16297    |
| RAW      | event       |         2 |       54040 |  1.673       |     0.141475   |
| RAW      | event       |         3 |       54040 |  1.27369     |     0.039742   |
| RAW      | event       |         4 |       54040 | -0.000580862 |     0.0263797  |
| FILTERED | calibration |         1 |       12000 | -1.47305e-06 |     0.0276886  |
| FILTERED | calibration |         2 |       12000 | -1.19206e-05 |     0.0173903  |
| FILTERED | calibration |         3 |       12000 |  1.97065e-05 |     0.00781346 |
| FILTERED | calibration |         4 |       12000 | -1.29774e-06 |     0.00201651 |
| FILTERED | event       |         1 |       54040 | -1.05373e-06 |     0.00578404 |
| FILTERED | event       |         2 |       54040 | -2.65538e-06 |     0.00707569 |
| FILTERED | event       |         3 |       54040 |  7.01077e-07 |     0.00689484 |
| FILTERED | event       |         4 |       54040 | -3.12819e-06 |     0.0235039  |





#### S20 — original signal audit


| signal   | interval    |   channel |   n_samples |         mean |   centered_rms |
|:---------|:------------|----------:|------------:|-------------:|---------------:|
| RAW      | calibration |         1 |       12000 |  2.29079     |     0.110386   |
| RAW      | calibration |         2 |       12000 |  0.699985    |     0.0380421  |
| RAW      | calibration |         3 |       12000 |  0.00877302  |     0.0415621  |
| RAW      | calibration |         4 |       12000 | -0.000575612 |     0.00223666 |
| RAW      | event       |         1 |       57960 |  0.378675    |     0.23696    |
| RAW      | event       |         2 |       57960 | -0.821385    |     0.166032   |
| RAW      | event       |         3 |       57960 |  0.691362    |     0.274481   |
| RAW      | event       |         4 |       57960 | -0.000580798 |     0.031326   |
| FILTERED | calibration |         1 |       12000 |  3.81311e-05 |     0.0269438  |
| FILTERED | calibration |         2 |       12000 | -2.41757e-07 |     0.0246487  |
| FILTERED | calibration |         3 |       12000 |  2.00745e-05 |     0.0115399  |
| FILTERED | calibration |         4 |       12000 |  4.61696e-07 |     0.00192859 |
| FILTERED | event       |         1 |       57960 | -2.84979e-05 |     0.0910037  |
| FILTERED | event       |         2 |       57960 | -2.86086e-06 |     0.0115447  |
| FILTERED | event       |         3 |       57960 |  2.81488e-06 |     0.0446393  |
| FILTERED | event       |         4 |       57960 | -2.66029e-06 |     0.0262918  |





#### S33 — original signal audit


| signal   | interval    |   channel |   n_samples |         mean |   centered_rms |
|:---------|:------------|----------:|------------:|-------------:|---------------:|
| RAW      | calibration |         1 |       12000 | -5.17474     |     0.0492872  |
| RAW      | calibration |         2 |       12000 | -2.42376     |     0.234432   |
| RAW      | calibration |         3 |       12000 | -0.262613    |     0.0111989  |
| RAW      | calibration |         4 |       12000 | -0.000586726 |     0.00235443 |
| RAW      | event       |         1 |       58760 | -5.14469     |     0.0368939  |
| RAW      | event       |         2 |       58760 | -3.23508     |     0.0538582  |
| RAW      | event       |         3 |       58760 | -1.82745     |     0.0148307  |
| RAW      | event       |         4 |       58760 | -0.000576126 |     0.0377365  |
| FILTERED | calibration |         1 |       12000 | -1.29391e-05 |     0.0364157  |
| FILTERED | calibration |         2 |       12000 | -3.68059e-05 |     0.0515935  |
| FILTERED | calibration |         3 |       12000 |  2.51173e-05 |     0.00757042 |
| FILTERED | calibration |         4 |       12000 | -4.46294e-07 |     0.00200987 |
| FILTERED | event       |         1 |       58760 | -1.46698e-05 |     0.0131274  |
| FILTERED | event       |         2 |       58760 | -1.36502e-06 |     0.018725   |
| FILTERED | event       |         3 |       58760 |  4.21399e-05 |     0.00444482 |
| FILTERED | event       |         4 |       58760 |  2.16057e-06 |     0.0324561  |





### Computational cost (means over 5 folds)


| model         |     fit_s |   batch_predict_s |   model_bytes |
|:--------------|----------:|------------------:|--------------:|
| LDA_balanced  | 0.0144827 |         0.048007  |        3703.8 |
| LDA_empirical | 0.0148572 |         0.0465649 |        3703.8 |
| LR_balanced   | 0.0522746 |         0.0642678 |        1491.4 |
| LR_empirical  | 0.0387141 |         0.0670931 |        1485.2 |
| active4       | 0.0231782 |         0.0972903 |        4439   |
| single        | 0.0246071 |         0.131848  |        4686.6 |



Fit/batch seconds, serialized bytes. No new Pi latency or human acquisition.


### Research interpretation / limitations / next steps


- 0/78 passed; no candidate new. Stage 2 performance does not overcome Stage 1 misses; all five detectors classify event windows of S20 Active at τ=.5. S33 LR balanced suppresses many event windows locally; no global candidate.
- Rest heterogeneity and channel-wise shift justify calibration investigation, not evidence of electrode failure, motion or wrong labels. Do not remove channels/subjects or relabel selected failures.
- Development set repeatedly inspected; guardrails chosen for screening, not confirmatory claims. Nested split checks only; nested model/threshold selection and independent new data still needed. Cap500 not run; no actual Pi or MyoWare tests in W5.
- W6 proposed: parity root cause S14/S31; RMS/scale audit per subject/cycle; robust fixed scale and floor `z=x/max(s,epsilon)`; estimate choices within training folds. Any adaptation causal and no future/ground-truth Rest labels beyond initial protocol calibration. Safety, isolation, ethics and consent before human acquisition; bench ADC/serial and literature review in parallel.


### Deliverables


- `Weekly_Report_05_Ozdemir_4CH_HierarchicalClassification.pptx`: 40 slides, 23 original figures, notes.
- `sEMG_Project_Management_16Week_2Members_W05.xlsx`: W05_EVIDENCE, 72 tasks; actual hours remain unreported; no hardware/ethics completion claims.
- Original FULL/SUMMARY and executed notebook kept unchanged.


### Additional derived tables — selected false events

Active scores recalculated from FULL `predictions/scores_cap45.npz`; decision endpoints in [start, end), 20 ms hop (event interval convention). Fractions are not global test metrics.

|   sid | detector      |   n_windows |   mean_active_score |   fraction_ge_0.5 |
|------:|:--------------|------------:|--------------------:|------------------:|
|     5 | LDA_empirical |        1351 |            0.915751 |          1.000000 |
|     5 | LDA_balanced  |        1351 |            0.760513 |          0.993338 |
|     5 | LR_empirical  |        1351 |            0.934544 |          1.000000 |
|     5 | LR_balanced   |        1351 |            0.832809 |          0.999260 |
|     5 | collapsed     |        1351 |            0.981648 |          1.000000 |
|    20 | LDA_empirical |        1449 |            0.992287 |          1.000000 |
|    20 | LDA_balanced  |        1449 |            0.975924 |          1.000000 |
|    20 | LR_empirical  |        1449 |            0.995454 |          1.000000 |
|    20 | LR_balanced   |        1449 |            0.984555 |          1.000000 |
|    20 | collapsed     |        1449 |            0.988806 |          1.000000 |
|    33 | LDA_empirical |        1469 |            0.333573 |          0.107556 |
|    33 | LDA_balanced  |        1469 |            0.338192 |          0.076242 |
|    33 | LR_empirical  |        1469 |            0.479716 |          0.407080 |
|    33 | LR_balanced   |        1469 |            0.212772 |          0.045609 |
|    33 | collapsed     |        1469 |            0.920818 |          0.995235 |

#### S05 — Local-refit LDA contributions

| feature   |   mean_contribution |
|:----------|--------------------:|
| MAV_CH1   |          1.68722    |
| MAV_CH2   |          2.11482    |
| MAV_CH3   |         -0.0256065  |
| MAV_CH4   |          1.33221    |
| RMS_CH1   |          0.909783   |
| RMS_CH2   |         -0.99697    |
| RMS_CH3   |          0.889435   |
| RMS_CH4   |         -0.0818055  |
| WL_CH1    |         -2.19553    |
| WL_CH2    |         -0.263629   |
| WL_CH3    |         -0.130455   |
| WL_CH4    |          1.83769    |
| ZC_CH1    |         -0.17564    |
| ZC_CH2    |         -0.265014   |
| ZC_CH3    |          1.00663    |
| ZC_CH4    |          0.353067   |
| SSC_CH1   |          0.128783   |
| SSC_CH2   |          0.471097   |
| SSC_CH3   |         -0.290805   |
| SSC_CH4   |          0.00643718 |

#### S20 — Local-refit LDA contributions

| feature   |   mean_contribution |
|:----------|--------------------:|
| MAV_CH1   |         -0.10011    |
| MAV_CH2   |         -1.61451    |
| MAV_CH3   |          0.12783    |
| MAV_CH4   |         -0.573969   |
| RMS_CH1   |         -1.27066    |
| RMS_CH2   |          3.64131    |
| RMS_CH3   |         -0.0293367  |
| RMS_CH4   |         -1.79157    |
| WL_CH1    |          0.545578   |
| WL_CH2    |         -0.212387   |
| WL_CH3    |          2.443      |
| WL_CH4    |          2.38418    |
| ZC_CH1    |          0.369319   |
| ZC_CH2    |         -0.00920273 |
| ZC_CH3    |          0.521696   |
| ZC_CH4    |         -0.0128678  |
| SSC_CH1   |         -0.319311   |
| SSC_CH2   |          0.132347   |
| SSC_CH3   |          0.474585   |
| SSC_CH4   |         -0.451782   |

#### S33 — Local-refit LDA contributions

| feature   |   mean_contribution |
|:----------|--------------------:|
| MAV_CH1   |          1.17337    |
| MAV_CH2   |          2.35499    |
| MAV_CH3   |          1.21898    |
| MAV_CH4   |          1.15605    |
| RMS_CH1   |         -0.0602153  |
| RMS_CH2   |         -0.252385   |
| RMS_CH3   |          1.15801    |
| RMS_CH4   |          0.664908   |
| WL_CH1    |          0.0342223  |
| WL_CH2    |         -2.13276    |
| WL_CH3    |         -1.12869    |
| WL_CH4    |          2.16786    |
| ZC_CH1    |          0.516016   |
| ZC_CH2    |          0.174798   |
| ZC_CH3    |          0.0790466  |
| ZC_CH4    |         -0.8433     |
| SSC_CH1   |         -0.357676   |
| SSC_CH2   |         -0.582058   |
| SSC_CH3   |         -0.00280587 |
| SSC_CH4   |         -0.0870016  |


## Weekly #06 — Signal Robustness & Lightweight Calibration (v13)

**Run:** `20261130T073047035337Z` • 30/11/2026 • scope: exploratory Ozdemir development. No new MyoWare measurement. GVHD review pending.

### Evidence and provenance

- Executed `ozdemir-2022-week-6-calibration-robustness.ipynb`: 13 code cells, no error outputs. FULL ZIP 140 manifest entries and SUMMARY ZIP 75 entries verified; CRC and 75 common files matched. Inputs v10/v11/v12.1 logged 58/84/181 manifest hashes; 39 RAW hashes checked on Kaggle. Previous run IDs retained in config.
- 212 fits: 5 legacy, 40 fixed-policy ablation, 160 nested inner, 7 nested outer. 12 original figures. No independent validation.
- Source `source/semg_core_v9.py`, seed 2026, 4 channels, 20 features; LDA with StandardScaler, cap 45. Environment Python 3.13.18, NumPy 2.1.3, SciPy 1.16.3, scikit-learn 1.6.1, Pandas 2.3.3.

### Run registry W06

| ID | Scope | Evidence | State |
| --- | --- | --- | --- |
| W06-E00 | Integrity | logs/input_hashes.csv; manifests | Review pending |
| W06-E01 | Legacy parity | logs/parity_review.json; parity_diagnostics.csv | Review pending |
| W06-E02 | Ready mask | splits/primary_sample_order.csv | Review pending |
| W06-E03 | Calibration scales | metrics/calibration_scales.csv | Review pending |
| W06-E04 | Rest-state drift | metrics/rms_drift_by_cycle.csv | Review pending |
| W06-E05 | Normalization grid | metrics/normalization_ablation.csv | Review pending |
| W06-E06 | Guardrails | metrics/primary_guardrails.csv | Review pending |
| W06-E07 | Nested selection | configs/nested_selections.json; splits/nested_fold_manifest.json | Review pending |
| W06-E08 | Nested evaluation | metrics/nested_cv_metrics.csv | Review pending |
| W06-E09 | Failure cases | metrics/case_summary.csv; false_events_detailed.csv | Review pending |
| W06-E10 | Cost | metrics/computational_cost.csv | Review pending |

### Protocol change and mathematics

Legacy retains all 31,996 decisions, 22,176 eligible stable windows per subject. Primary: window start ≥8 s, first end 8.1 s; reset temporal state at first ready window. 31,596 decisions, 21,776 eligible, 15,256 Rest windows per subject (849,264 eligible and 594,984 Rest total). 41 pre-ready samples replaced by next eligible ranks; 8,775 development training rows retained. Subject folds, labels and features preserved. No S40 training/tuning/testing in v13. Compare only matched mask/protocol.

$$s_c=\sqrt{\frac{1}{6000}\sum_{n=2000}^{7999}u_c[n]^2},\quad z_c[n]=u_c[n]/s_c$$

$$s_c^{rob}=\mathrm{median}_{b=1}^{60}\sqrt{\frac{1}{100}\sum_{n\in b}u_c[n]^2}$$

$$s'_c=\max(s_c,Q_q(\{s_{i,c}:i\in D_{train}\})),\quad q\in\{0.10,0.25,0.50\}$$

Floors estimated exclusively from training subjects of each inner/outer split, estimator-specific. Recompute 20 features, including threshold-sensitive ZC/SSC. N00–N03 fixed RMS with no/P10/P25/P50 floor; N04–N07 robust RMS with analogous floors. Raw vs fixed v11 PP (EMA .3, confidence .5, hold 1). No adaptive updates or test-label use.

### Historical reproducibility

| Metric | Frozen v10 on reconstructed features | Local refit |
| --- | --- | --- |
| max_error | 0.05160087994 | 0.05160224997 |
| mean_error | 6.275421386e-08 | 5.056701498e-07 |
| p999 | 1.110223025e-16 | 3.482561795e-06 |
| fraction_gt_1e4 | 4.00691112e-06 | 4.00691112e-06 |
| raw_disagreements | 0 | 1 |
| pp_disagreements | 0 | 0 |

Both bounded_exploratory_only; no exact probability parity. Limits introduced after v12 failure and not relaxed in v13. Frozen model still exhibits S14 outlier, refit is not necessary for discrepancy; cannot distinguish feature reconstruction vs original probability generation without original v10 feature vectors. Local v13 parameters match v12.1. S31 144.86s near tie; raw one mismatch only; zero PP mismatch. No claim ZC/SSC caused outliers.

| sid | time (s) | Frozen recon vs saved | Local vs frozen recon |
| --- | --- | --- | --- |
| 4 | 117.92 | 0 | 1.1797695e-05 |
| 14 | 268.08 | 0.0516008799 | 1.37003358e-06 |
| 14 | 268.06 | 0.0127469473 | 3.79405607e-07 |
| 14 | 268.04 | 0.00933178203 | 6.01984827e-07 |
| 14 | 268.02 | 0.00442718524 | 2.10548463e-06 |
| 39 | 125.42 | 0 | 1.36406108e-05 |
| 3 | 268.02 | 0.000198610633 | 1.94529438e-08 |
| 17 | 268.02 | 0 | 1.2580407e-05 |
| 31 | 144.86 | 6.9388939e-18 | 7.35091752e-07 |

### Calibration distribution, correlations and Rest context

| Channel | Median fixed | Median robust | Median paired ratio |
| --- | --- | --- | --- |
| 1 | 0.033981 | 0.033156 | 0.9662 |
| 2 | 0.039542 | 0.038719 | 0.9749 |
| 3 | 0.013275 | 0.012895 | 0.9694 |
| 4 | 0.002943 | 0.002655 | 0.9717 |

Robust < fixed: 152/156. Minimum robust/fixed ratio 0.12575. Smaller denominator can increase normalized amplitude.

| Channel | Estimator | Spearman rho | Descriptive p | N |
| --- | --- | --- | --- | --- |
| 1 | fixed | -0.369838 | 0.0204855 | 39 |
| 1 | robust | -0.355668 | 0.0262765 | 39 |
| 2 | fixed | -0.375101 | 0.0186262 | 39 |
| 2 | robust | -0.359109 | 0.0247584 | 39 |
| 3 | fixed | -0.474696 | 0.00226294 | 39 |
| 3 | robust | -0.465789 | 0.00280497 | 39 |
| 4 | fixed | -0.661134 | 4.61599e-06 | 39 |
| 4 | robust | -0.710931 | 3.94537e-07 | 39 |

Correlations with frozen v11 FWR are exploratory; no multiple-testing correction or causal inference. RMS ratio by Rest type (median subject–interval values):

| Rest type | CH1 | CH2 | CH3 | CH4 |
| --- | --- | --- | --- | --- |
| inter_cycle | 0.16786 | 0.17205 | 0.38555 | 1.94405 |
| other_rest | 1.06567 | 1.09112 | 1.13638 | 1.15696 |

1,404 subject–channel–interval rows. Rest-state distribution shift is context-dependent; no monotonic temporal drift established. Protocol Rest is not verified physiological inactivity.

### Full normalization screening — matched primary protocol

Fractions converted to percentage in BA/F1/FWR/miss/OOD columns. FER per minute of stable Rest; duration in seconds; timing cue-relative, not hardware latency. Candidate must pass BA drop ≤2 pp vs N00_pp; active recall drop ≤5 pp/class vs N00_raw; strict FWR decrease; FER and max duration nonincrease; onset miss increase ≤2 pp; onset p95 nonincrease. Source `metrics/primary_guardrails.csv`.

| Method | BA (%) | Macro-F1 (%) | Rest FWR (%) | FER/min | Max event (s) | Onset p95 (ms) | Onset miss (%) | OOD non-Rest (%) | Guards/7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N00_raw | 74.617 | 63.495 | 37.889 | 119.499 | 29.400 | 1075.000 | 1.795 | 71.679 | 4 |
| N00_pp | 74.872 | 67.402 | 25.363 | 55.227 | 29.380 | 1764.000 | 3.462 | 54.361 | 6 |
| N01_raw | 75.403 | 64.268 | 36.939 | 120.341 | 29.240 | 1140.000 | 1.795 | 71.128 | 5 |
| N01_pp | 75.632 | 68.057 | 24.842 | 56.114 | 30.840 | 1640.000 | 3.333 | 54.049 | 5 |
| N02_raw | 75.371 | 64.363 | 37.463 | 119.141 | 29.400 | 1134.000 | 1.667 | 71.899 | 4 |
| N02_pp | 75.421 | 68.011 | 25.554 | 57.864 | 30.840 | 1540.000 | 3.205 | 53.976 | 4 |
| N03_raw | 75.337 | 64.940 | 37.730 | 112.445 | 29.760 | 1284.000 | 1.410 | 73.092 | 4 |
| N03_pp | 75.180 | 67.995 | 27.420 | 56.644 | 29.360 | 1640.000 | 3.077 | 57.090 | 5 |
| N04_raw | 74.542 | 63.362 | 38.446 | 117.855 | 29.400 | 1180.000 | 1.795 | 72.052 | 4 |
| N04_pp | 74.827 | 67.363 | 25.930 | 54.944 | 30.840 | 1933.000 | 4.103 | 54.055 | 4 |
| N05_raw | 75.289 | 64.154 | 37.429 | 120.054 | 29.240 | 1200.000 | 1.538 | 71.622 | 5 |
| N05_pp | 75.561 | 68.078 | 25.047 | 56.649 | 30.840 | 1790.000 | 3.718 | 53.450 | 4 |
| N06_raw | 75.250 | 64.362 | 37.423 | 119.323 | 29.400 | 1193.000 | 1.538 | 71.702 | 4 |
| N06_pp | 75.233 | 67.933 | 25.440 | 58.191 | 30.840 | 1609.000 | 3.590 | 53.136 | 4 |
| N07_raw | 75.152 | 64.797 | 37.572 | 112.536 | 29.400 | 1300.000 | 1.026 | 72.753 | 4 |
| N07_pp | 75.008 | 67.925 | 26.967 | 56.754 | 29.160 | 1627.000 | 3.333 | 56.294 | 5 |

| Guardrail | Pass / 14 |
| --- | --- |
| BA | 14 |
| Active recall | 14 |
| FWR | 2 |
| FER | 1 |
| Duration | 4 |
| Onset missed | 14 |
| Onset p95 | 12 |

0/14 new configurations pass; 5 reach 5/7, 9 reach 4/7. N01_pp improves BA and FWR slightly but FER and maximum duration worsen. No global candidate selected. N00_pp retained as research reference; N01_pp/N05_pp optional controls, not validated replacements.

### Nested 5×4 evaluation

Inner tuning entirely within outer training subjects; choose passing policy by FWR, FER, missed onset, p95, descending BA, name; fallback N00_pp if none. Fit floor/scaler/LDA within each training split. No outer feedback. 23 subjects receive fallback; 16 receive alternatives. Source `metrics/nested_outer_fold_metrics.csv` (BA, not accuracy).

| Fold | Used | Inner pass | Base BA | Selected BA | Base FWR | Selected FWR |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | N00_pp | 0 | 80.81% | 80.81% | 26.25% | 26.25% |
| 2 | N05_pp | 2 | 68.12% | 68.74% | 27.22% | 28.85% |
| 3 | N01_pp | 1 | 79.30% | 80.72% | 18.62% | 19.25% |
| 4 | N00_pp | 0 | 73.68% | 73.68% | 22.35% | 22.35% |
| 5 | N00_pp | 0 | 72.11% | 72.11% | 33.37% | 33.37% |

| Metric | N00_pp | Nested selection |
| --- | --- | --- |
| BA (%) | 74.872 | 75.292 |
| Macro-F1 (%) | 67.402 | 67.452 |
| Rest FWR (%) | 25.363 | 25.827 |
| FER/min | 55.227 | 56.780 |
| Max event (s) | 29.380 | 30.840 |
| Onset p95 (ms) | 1764.000 | 1769.000 |
| Onset miss (%) | 3.462 | 3.590 |
| OOD non-Rest (%) | 54.361 | 54.323 |
| False windows | 150906 | 153667 |
| False events | 10953 | 11261 |
| Accuracy (%) | 74.468 | 74.312 |

3/7 guards on nested aggregate; Rest FWR increases, 2,761 additional false Rest windows and 308 additional events. Both folds selecting new methods show worse FWR on outer test. Outer fold 1 BA is 80.805% (76.159% is accuracy); corrected earlier conversational table. Nested evaluation reduces selection bias within the specified search but cannot undo repeated exploration of Ozdemir.

### Paired descriptive differences (nested − baseline)

| metric | mean_delta | lo | hi | n_positive | n_negative | n_zero |
| --- | --- | --- | --- | --- | --- | --- |
| BA | 0.0041978021 | -0.00159472887 | 0.0125215789 | 8 | 8 | 23 |
| MacroF1 | 0.000503314388 | -0.00720120886 | 0.00894271894 | 6 | 10 | 23 |
| RestFWR | 0.00464046092 | -0.00423221465 | 0.014645814 | 13 | 3 | 23 |
| FER | 1.55298294 | 0.156306724 | 3.23201968 | 13 | 2 | 24 |
| event_max_s | 0.0841025641 | -0.000525641026 | 0.198461538 | 6 | 5 | 28 |

Native units (BA/F1/FWR fractions, FER/min, duration seconds); bootstrap descriptive only, not independent confirmatory inference. Positive/negative are numeric differences, not universally improvement.

### Rest-type FWR, failure and computational cost

| Policy | Inter-cycle FWR (%) | Other Rest FWR (%) |
| --- | --- | --- |
| N00_pp | 28.668 | 23.230 |
| N00_raw | 32.997 | 41.046 |
| N01_pp | 27.973 | 22.821 |
| N01_raw | 32.066 | 40.085 |
| N02_pp | 27.181 | 24.503 |
| N02_raw | 31.239 | 41.480 |
| N03_pp | 25.968 | 28.357 |
| N03_raw | 29.546 | 43.012 |
| N04_pp | 28.709 | 24.137 |
| N04_raw | 33.026 | 41.944 |
| N05_pp | 28.079 | 23.090 |
| N05_raw | 32.123 | 40.854 |
| N06_pp | 27.216 | 24.293 |
| N06_raw | 31.043 | 41.540 |
| N07_pp | 26.252 | 27.428 |
| N07_raw | 29.792 | 42.593 |

S05/S20/S33 baseline case plots compare N00_raw vs N00_pp because no candidate selected. Several alternatives yield S33 False Flex 30.84 s (374.08–404.92 s). S20 inter-cycle error remains ~95% in representative policies. No relabeling or sensor fault attribution.

| Policy | Median fit (ms) | Median model (KiB) |
| --- | --- | --- |
| N00 | 18.004 | 4.731 |
| N01 | 16.859 | 4.761 |
| N02 | 16.843 | 4.755 |
| N03 | 16.717 | 4.757 |
| N04 | 16.760 | 4.729 |
| N05 | 16.910 | 4.759 |
| N06 | 16.890 | 4.755 |
| N07 | 17.012 | 4.747 |

Fit time measured on Kaggle; not Pi latency. Full feature computation, serialization and timing scope separate. No cap500, adaptive normalization, signal-quality detector, Pi benchmark or live acquisition in W6.

### Decision / limitations / handover

Retain N00_pp as Ozdemir research reference; no production freeze. Transition W7 to 3CH acquisition bench tests, signal mode verification, logger, safety/isolation/ethics and protocol review. Never deploy 4CH 20-feature weights directly to 3CH. No human study until appropriate approvals. Independent/cross-session MyoWare study needed; novelty and journal acceptance not established. Actual hours, GVHD signoff, hardware and literature tasks remain unverified.

### Deliverables and sources

- `Weekly_Report_06_Ozdemir_4CH_CalibrationRobustness.pptx`
- `sEMG_Project_Management_16Week_2Members_W06.xlsx`
- `Ozdemir_Research_Summary_W01-W06.docx`
- Original FULL/SUMMARY ZIP run 20261130T073047035337Z, executed notebook; preceding v1.4 log retains W1–W5 history. All data tables above transcribed from run artifacts or derived from them; no independent replication of RAW data performed in this document-creation turn.


---

# PHẦN BỔ SUNG v1.6 — DS2 / W07

# DS2_RESEARCH_RESULTS — v1.0–v1.5

**Ngày cập nhật:** 03/12/2026 | **Trạng thái:** Technical complete / Review pending | **Owner:** B (đề xuất), A review.

Không thay thế các tệp nguồn. Tất cả đề xuất chưa được GVHD phê duyệt.

## 01 | Tóm tắt điều hành

Nhánh DS2 là nghiên cứu public dataset độc lập, nhằm kiểm tra độ bền của pipeline sEMG ít kênh, không phải kiểm chứng trực tiếp MyoWare. Từ v1.0 đến v1.5, nhóm hoàn thành audit nguồn, phân tích nhãn, 385 lượt fit thực tế (100 + 170 + 115), và nested CV hậu khám phá.

Kết quả chính: Fixed RMS là reference hợp lý; việc thay class priors làm giảm bỏ sót Active nhưng tăng false activations. Subject-dependent BA đạt 71,74% với uniform priors, so với 44,59% subject-independent. Nested selection tăng BA 39,87% → 41,93%, nhưng FWR tăng 6,52% → 12,03% và chỉ đạt 6/7 guardrails. Không thay thế A00. Ba kênh có BA/F1 trung bình cao nhất trong ablation, chưa khẳng định hơn CH12 một cách xác nhận.

Quyết định đề xuất: đóng nhánh DS2 ở v1.5, giữ A00 (Fixed RMS, empirical LDA, raw argmax) làm research reference, lưu candidate v1.5 như kết quả negative/partial. Không coi bất kỳ cấu hình nào là production-ready. Chuyển W07 sang acquisition bench-only, safety/ethics và protocol.

| KPI | Kết quả |
| --- | --- |
| RAW trials / verified subset | 2.863 / 2.832 |
| Cohort | 20 subjects; cross-condition 18 |
| Actual fits | 385 |
| Outer guardrails | 6/7; FWR FAIL |
| Human MyoWare acquisition | Chưa có bằng chứng; NO-GO |



## 02 | Nguồn dữ liệu và provenance

Zúñiga-Castillo et al., SurfaceEMG Datasets for Hand Gesture Recognition Under Constant and Three-Level Force Conditions, Data 2025, 10(12), 194. DOI: https://doi.org/10.3390/data10120194. DS2: https://www.kaggle.com/datasets/cinthyazuniga/ds2-emg-signals-three-force-type. Nguồn và DOI ghi trong configs/experiment_config.json. Không kiểm định lại giấy phép hoặc source publication trong lượt soạn báo cáo này.

DS2 có 20 subjects, 3 channels, 1.500 Hz, 10 s/trial: 2 s Rest + 6 s central + 2 s Rest. 2.863 RAW trials hợp lệ trong nguồn, 103 files (6 MAT, 97 TDMS). Tensor chuẩn hóa 2.863 × 15.000 × 3. Không phát hiện NaN/Inf trong audit v1.1; không suy ra mọi trial đều có chất lượng tốt.

Processed windows 375 samples, hop 75; 116 windows/trial. 2.863 × 116 = 332.108. v1.2 xác nhận exact waveform linkage float32 giữa toàn bộ RAW trials và các processed blocks, không mặc định thứ tự. 2.833 TDMS links duy nhất, 30 unmatched; mã force không được diễn giải bằng biên độ RMS.

| MATLAB variable / file | Shape / mục đích |
| --- | --- |
| data_final_all / Data_all_Raw.mat | 2863 × 3 × 15000 (source order) |
| final_matrix / EMG_WS_all.mat | 375 × 3 × 332108 (HDF5 order) |
| matrix_all_AAV / matrix_all_MAV | 332108 × 3 |
| y / LabelForces_All.mat | 332108 × 1 |
| y / Window_label_gestures.mat | 332108 × 1 |



## 03 | Quality control & cohort lock

V1.0 / lần v1.1 đầu: /kaggle/input trống; khắc phục mount và loại Kaggle metadata có dataSources rỗng. V1.1 lần hai audit dữ liệu thật. V1.2 lần đầu chưa có nptdms; lần sau đọc đủ 97 TDMS. Không tính các audit như model training.

Quarantine 30 rows 389–418 (0-based), có dấu hiệu liên quan S04–Mov1 nhưng chưa exact-match, và row 209 (S02–Mov3, 115 windows code 2 + 1 window code 3). Không sửa nhãn nguồn. S02–Mov3 force distribution 20/10/0 thay vì 10/10/10 dự kiến; giữ mã nguồn, loại S02/S04 khỏi toàn bộ cross-condition cohort. S20 Rest có 30 force code 0; Rest không tham gia nhánh cross-condition.

Five-class: 2.832 trials, 20 subjects. Cross-condition: 2.088 active trials, 18 subjects, đủ 216 subject×gesture×force combinations. S04 thiếu Fist; metric per-subject tính trên lớp có support, báo cáo sensitivity 19 subjects đủ 5 lớp. F0/F1/F2 là mã categorical, chưa xác minh Low/Medium/High. Không xác định cơ giải phẫu CH1–3.

| MAT code | Movement | Label nội bộ | Trials |
| --- | --- | --- | --- |
| 0 | Mov1 / Fist | 1 | 547 |
| 1 | Mov2 / Thumb–index | 2 | 586 |
| 2 | Mov3 / Middle–ring | 3 | 579 |
| 3 | Mov4 / Extension | 4 | 585 |
| 4 | Mov5 / Rest | 0 | 535 |
| Active gesture | F0 | F1 | F2 |
| --- | --- | --- | --- |
| Fist | 171 | 171 | 175 |
| Thumb–index | 178 | 178 | 170 |
| Middle–ring | 175 | 169 | 176 |
| Extension | 177 | 178 | 170 |



## 04 | Frozen experimental protocol

Causal Butterworth band-pass 20–400 Hz (prototype order 4), native 1.500 Hz; per-trial initial Rest calibration 0,5–1,8 s, recognition ready 2 s. W=150 samples (100 ms), H=30 (20 ms). Stable central 2,2–7,8 s: 276 windows; post-cue Rest 8,2–10 s: 86 windows. Transition windows vẫn đi qua temporal state; không tính stable metrics. 496 windows/trial, 396 recognition decisions, 362 stable windows; 1.025.184 stable windows (391.212 Rest, 633.972 Active).

15 time-domain features theo feature-major: MAV, RMS, WL, ZC, SSC × 3. log1p amplitude features, ngưỡng ZC/SSC chuẩn hóa 0,05. StandardScaler train-only; LDA lsqr, shrinkage auto. 24 evenly spaced training windows mỗi trial-region. Legacy sampling tạo Rest khoảng 59,45% toàn manifest; train-fold priors 59,13–59,86%. Seed 2026. Calibration của test trial dùng initial Rest, không nhãn Active; floor/scale statistics train-only.

5 frozen subject folds; within-subject 3-fold trial-disjoint. Nested v1.5: outer 5 × inner 3 group splits. Macro-F1 primary; BA mean recall trên lớp có support; FWR = false Active windows / true Rest windows; FER = false runs / phút Rest được đánh giá; duration = số hop liên tiếp × 20 ms. Không nối trial độc lập. Mean-subject và pooled phải phân biệt; intervals bootstrap descriptive (subject resampling) không là independent significance.

| Fold | Outer test subjects |
| --- | --- |
| 1 | S07, S09, S12, S20 |
| 2 | S05, S06, S17, S19 |
| 3 | S02, S03, S10, S13 |
| 4 | S04, S08, S11, S18 |
| 5 | S01, S14, S15, S16 |



## 05 | v1.3 — Normalization & classification

4 normalization policies × 5 folds = 20 five-class fits. 80 cross-condition fits: mỗi policy 3 single-condition và pooled-condition models trên 5 folds; tổng 100. D00 none, D01 fixed, D02 fixed+P10, D03 robust median block RMS+P10. Raw và legacy PP (EMA α=0,3, max probability <0,5 → Rest) dùng lại cùng models.

Fixed RMS cải thiện BA +3,55 pp, F1 +3,56 pp so với no normalization. Floor hoặc robust RMS chỉ thay đổi nhỏ, chưa đủ bằng chứng ưu tiên. Legacy PP giảm FWR và FER nhưng BA/F1 giảm mạnh. D01 pooled Active→Rest tăng 40,69% → 68,95%. Giữ D01 raw làm A00.

| Policy | Mode | BA (%) | Macro-F1 (%) | FWR (%) | FER/min |
| --- | --- | --- | --- | --- | --- |
| none | raw | 36.31 | 33.83 | 11.52 | 25.63 |
| none | pp | 29.12 | 24.26 | 5.75 | 11.76 |
| fixed | raw | 39.87 | 37.38 | 6.52 | 31.02 |
| fixed | pp | 32.69 | 28.03 | 2.35 | 8.33 |
| fixed_p10 | raw | 39.89 | 37.48 | 6.50 | 30.97 |
| fixed_p10 | pp | 32.63 | 28.02 | 2.34 | 8.40 |
| robust_p10 | raw | 39.79 | 37.41 | 6.37 | 30.00 |
| robust_p10 | pp | 32.62 | 28.00 | 2.38 | 8.24 |



## 06 | v1.3 — Cross-condition robustness

4 active classes trên cohort 18 subjects. Mỗi cell là mean subject macro-F1; off-diagonal = trung bình 6 cells. So sánh target giống nhau, không suy diễn về độ lớn lực. Pooled training dùng nhiều dữ liệu hơn single-condition, không tách causal force effect.

Fixed RMS tăng off-diagonal F1 31,01% → 35,05% (+4,04 pp); same-condition minus off-diagonal gap 5,62 → 4,32 pp. Không khẳng định khác biệt statistically confirmed. Force semantics vẫn pending; không đổi F0/F1/F2 thành Low/Medium/High.

| Policy | Same F1 % | Cross F1 % | Pooled F1 % | Gap pp |
| --- | --- | --- | --- | --- |
| none | 36.63 | 31.01 | 35.57 | 5.62 |
| fixed | 39.37 | 35.05 | 38.63 | 4.32 |
| fixed_p10 | 39.09 | 34.77 | 38.34 | 4.33 |
| robust_p10 | 39.09 | 34.87 | 38.43 | 4.22 |
| Fixed train/test | F0 | F1 | F2 |
| --- | --- | --- | --- |
| F0 | 38.19 | 33.21 | 35.43 |
| F1 | 35.03 | 37.07 | 37.55 |
| F2 | 33.58 | 35.47 | 42.84 |
| all | 37.32 | 36.70 | 41.86 |



## 07 | v1.4 — Class priors & sampling

A00 empirical; A01 legacy samples/uniform priors; A02 balanced/empirical; A03 balanced/uniform. 20 fits. Uniform priors làm tăng BA 4,73 pp, Macro-F1 5,29 pp nhưng FWR +14,93 pp. A02/A03 gần A01 với khoảng 52% training windows ít hơn; A02=A03 theo labels. Không xem balanced sampling và uniform priors là hai cải tiến độc lập khi priors đã đồng nhất.

LDA discriminant δ_k(x)=xᵀΣ⁻¹μ_k−½μ_kᵀΣ⁻¹μ_k+log π_k. Thay đổi priors trong lsqr có thể đổi covariance/parameters, không chỉ log prior. Với uniform priors, S01 FWR 99,17%, minh họa khác biệt giữa subjects.

| Config | BA % | F1 % | Active→Rest % | FWR % | FER/min |
| --- | --- | --- | --- | --- | --- |
| A00 | 39.87 | 37.38 | 40.80 | 6.52 | 31.02 |
| A01 | 44.59 | 42.67 | 15.64 | 21.44 | 63.62 |
| A02 | 44.58 | 42.65 | 15.64 | 21.48 | 64.28 |
| A03 | 44.58 | 42.65 | 15.64 | 21.48 | 64.28 |



## 08 | v1.4 — Personalization, window và classifier

120 fits within-subject (20×3×2), khác trial nhưng cùng subject; BA gap A00 +24,53 pp, A01 +27,14 pp. 19 subjects đủ 5 lớp vẫn giữ kết luận. Không chứng minh cross-session hoặc few-shot adaptation; training budget khác nhau. Ưu tiên personalized model cùng generic model trên MyoWare.

15 fits window: 100/150/250 ms, hop 20/50 ms. Common support có 198.240 endpoints, 250/20 BA +0,60 pp so với 100/20; lợi ích nhỏ và chưa đo onset latency. 15 classifier fits LR balanced, capped SVM-RBF và matched-cap LDA; LR cao nhất BA 45,62%, FWR 20,73%. SVM và LDA cap dùng cùng 6.000 training windows; không tuning.

| Config | Scope | BA % | F1 % | A→R % | FWR % | FER/min |
| --- | --- | --- | --- | --- | --- | --- |
| A00 | Independent | 39.87 | 37.38 | 40.80 | 6.52 | 31.02 |
| A00 | Dependent | 64.39 | 66.11 | 26.97 | 6.28 | 30.84 |
| A01 | Independent | 44.59 | 42.67 | 15.64 | 21.44 | 63.62 |
| A01 | Dependent | 71.74 | 71.52 | 10.16 | 18.63 | 85.61 |
| Window | BA % | F1 % | A→R % | FWR % |
| --- | --- | --- | --- | --- |
| A00 | 40.50 | 37.87 | 39.73 | 5.18 |
| W150_H20 | 40.88 | 38.34 | 37.83 | 6.45 |
| W250_H20 | 41.11 | 38.58 | 35.90 | 7.95 |
| W250_H50 | 41.03 | 38.48 | 36.27 | 7.79 |
| Classifier | BA (%) | Macro-F1 (%) | FWR (%) | FER/min |
| --- | --- | --- | --- | --- |
| A00 | 39.87 | 37.38 | 6.52 | 31.02 |
| A01 | 44.59 | 42.67 | 21.44 | 63.62 |
| LDA_matched_cap | 43.81 | 41.64 | 21.05 | 63.21 |
| SVM_RBF_cap | 44.26 | 42.85 | 18.34 | 64.60 |
| LR_balanced | 45.62 | 43.87 | 20.73 | 60.91 |



## 09 | v1.4 — Temporal component analysis

EMA-only giảm FER gần 50% với thay đổi BA nhỏ; fixed threshold 0,5 gây Active Recall collapse. A01 threshold-only đưa 348.927 Active predictions thành Rest, trong đó 126.316 predictions đúng gesture (phân tích đã báo cáo ở v1.4). Low max probability không đồng nghĩa Rest. LDA/LR phù hợp làm comparator nhỏ gọn, không kết luận Pi latency từ Kaggle fit time.

0/18 screened candidates qua toàn bộ guardrails. Screening chỉ balance/classifier/temporal, không gồm window ablation; native window supports khác nhau. Không tuyên bố mọi window đều fail.

| Config | Mode | BA % | F1 % | A→R % | FWR % | FER/min |
| --- | --- | --- | --- | --- | --- | --- |
| A00 | raw | 39.87 | 37.38 | 40.80 | 6.52 | 31.02 |
| A00 | ema_only | 39.67 | 36.96 | 41.82 | 6.31 | 15.65 |
| A00 | threshold_only | 33.13 | 28.77 | 67.36 | 2.58 | 17.68 |
| A00 | v11_pp | 32.69 | 28.03 | 69.22 | 2.35 | 8.33 |
| A01 | raw | 44.59 | 42.67 | 15.64 | 21.44 | 63.62 |
| A01 | ema_only | 44.86 | 42.69 | 16.43 | 20.58 | 31.30 |
| A01 | threshold_only | 31.97 | 27.50 | 70.89 | 4.92 | 33.65 |
| A01 | v11_pp | 31.54 | 26.68 | 73.06 | 4.47 | 14.46 |



## 10 | v1.5 — Nested design and selection

90 candidates = 9 prior methods (empirical + R20/R30/R40/R50 refit, bốn posterior adjustments) × 10 decisions (argmax raw/EMA, active mass 0,5/0,6/0,7/0,8 raw/EMA). p′_k ∝ p_k π′_k/π_k; không đồng nhất với refit. Active mass = 1−p(Rest), chọn argmax active khi vượt threshold; normalized EMA probability, α=0,3, reset mỗi trial.

75 inner fits, 5 outer reference, 5 selected refits, 30 channel subsets = 115. Inner-only guardrail selection, rank F1→BA→FWR→FER→candidate ID; fallback A00 nếu không có candidate. Guardrails: BA/F1 không giảm, pooled A→R giảm, từng active recall giảm tối đa 5 pp, mean-subject FWR tăng tối đa 5 pp, FER/max duration không tăng.

68/450 candidate–outer fold summaries pass; 66/68 dùng EMA. Cả 5 folds chọn được ứng viên, không fallback. Nested post-exploration: đã xem DS2 ở v1.3/v1.4, không độc lập.

| Fold | Selected candidate | Feasible | Base F1 % | Selected F1 % |
| --- | --- | --- | --- | --- |
| 1 | refit_emp_mass50_ema | 12 | 37.63 | 40.35 |
| 2 | posterior_r40_ema | 12 | 34.75 | 37.31 |
| 3 | refit_emp_mass50_ema | 12 | 36.72 | 38.84 |
| 4 | refit_emp_mass50_ema | 10 | 37.18 | 39.69 |
| 5 | posterior_r30_ema | 22 | 40.52 | 44.41 |



## 11 | v1.5 — Outer performance & guardrails

Nested selection cải thiện mean-subject BA +2,07 pp, F1 +2,39 pp, giảm A→R 11,49 pp và FER 9,57/min. FWR tăng 5,52 pp vượt tolerance 5 pp: limit 11,5154%, actual 12,0347%, vượt 0,5193 pp. Không nới ngưỡng sau khi xem test. Sáu điều kiện đạt, FWR fail; chưa thay thế A00.

Pooled A→R (guardrail) khác mean-subject A→R trong bảng. Max event toàn bộ giữ 1,72 s nhưng metric bị giới hạn bởi stable post-cue support. Mọi active class recall trung bình cải thiện, Rest recall giảm.

| Metric | A00 | Selected | Delta (pp / native) |
| --- | --- | --- | --- |
| accuracy | 51.99 | 52.75 | +0.76 |
| BA | 39.87 | 41.93 | +2.07 |
| macro_f1 | 37.38 | 39.77 | +2.39 |
| active_to_rest | 40.80 | 29.31 | -11.49 |
| FWR | 6.52 | 12.03 | +5.52 |
| FER | 31.02 | 21.45 | -9.57 |
| max_event_s | 1.72 | 1.72 | +0.00 |
| Guardrail | Kết quả |
| --- | --- |
| BA / F1 / pooled A→R / active recalls | PASS (4) |
| FWR ≤ baseline + 5 pp | FAIL |
| FER / max event | PASS (2) |



## 12 | v1.5 — Fold/subject failure & uncertainty

Fold 5 chọn posterior_r30_ema; FWR tăng 15,44%→32,30%. S01 BA 23,35→17,98%, FWR 31,70→79,55%; khoảng 43% tổng tăng mean-subject FWR. Không loại S01 hậu nghiệm. Sensitivity 19 subjects (không S01) FWR 5,19→8,48%, chỉ mô tả, không thay primary result.

19/20 subjects tăng BA, 18/20 tăng F1, 20/20 giảm A→R nhưng 20/20 tăng FWR. Paired bootstrap CI chỉ mô tả, không điều chỉnh phụ thuộc CV, multiple comparisons.

| Fold | Test subjects | Base BA | New BA | Base FWR | New FWR | Δ FWR pp |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | S07, S09, S12, S20 | 35.10 | 38.67 | 2.53 | 4.18 | 1.65 |
| 2 | S05, S06, S17, S19 | 40.92 | 44.52 | 2.29 | 3.84 | 1.55 |
| 3 | S02, S03, S10, S13 | 48.14 | 49.82 | 6.48 | 10.54 | 4.05 |
| 4 | S04, S08, S11, S18 | 41.21 | 43.09 | 5.83 | 9.32 | 3.49 |
| 5 | S01, S14, S15, S16 | 33.96 | 33.55 | 15.44 | 32.30 | 16.86 |
| Metric | Mean delta | 95% descriptive CI | Increase | Decrease |
| --- | --- | --- | --- | --- |
| BA | +2.07 | [+1.02; +2.98] | 19 | 1 |
| macro_f1 | +2.39 | [+1.49; +3.31] | 18 | 2 |
| FWR | +5.52 | [+2.49; +10.53] | 20 | 0 |
| FER | -9.57 | [-21.85; -2.26] | 4 | 15 |
| active_to_rest | -11.49 | [-14.41; -9.31] | 0 | 20 |
| max_event_s | +0.24 | [+0.16; +0.33] | 18 | 0 |



## 13 | v1.5 — Event duration & Rest contexts

FER giảm không đảm bảo reliability tốt hơn. Pooled false windows tăng 22.512→39.433; events giảm 3.333→2.449, mean observed duration tăng 135→322 ms. Duration = false windows×hop/events. 49 trials chạm 1,72 s so với 2 baseline. Max duration subject-level tăng ở 18/20; giới hạn quan sát post-cue 86×20 ms khiến max guardrail kém nhạy.

Post-Active Rest chứa 39.032/39.433 false windows (98,98%) của selected. A00 22.329/22.512 (99,19%). Cue-defined Rest không xác nhận cơ hoàn toàn thư giãn. Có thể do residual activation, relaxation delay, signal/label context; chưa chứng minh nguyên nhân. Đề xuất đo Rest dài, phân phối duration/P95, count sustained errors và ghi cue timestamps.

| Branch | False windows | Events | Trials with event | Mean ms | Trials ≥1.72s |
| --- | --- | --- | --- | --- | --- |
| baseline | 22512 | 3333 | 1280 | 135.09 | 2 |
| selected | 39433 | 2449 | 1481 | 322.03 | 49 |
| Branch | Context | False | Rest windows | Pooled FWR % |
| --- | --- | --- | --- | --- |
| baseline | central_rest | 143 | 147660 | 0.10 |
| baseline | post_active_rest | 22329 | 197542 | 11.30 |
| baseline | post_rest_trial | 40 | 46010 | 0.09 |
| selected | central_rest | 335 | 147660 | 0.23 |
| selected | post_active_rest | 39032 | 197542 | 19.76 |
| selected | post_rest_trial | 66 | 46010 | 0.14 |



## 14 | v1.5 — Channel ablation

Giữ A00 pipeline, same folds/support, train scaler và LDA riêng từng subset. 3CH đạt BA 39,87%, F1 37,38%; CH12 gần nhất BA 37,90%, gap 1,97 pp. CH12−CH123 BA descriptive CI [−4,33;+0,20] pp theo bảng paired; không chứng minh 3CH hơn 2CH xác nhận. CH2 standalone nhận diện extension tốt hơn Fist, các kênh có tính bổ sung; không gán chức năng cơ.

Giữ đủ 3 MyoWare do sẵn phần cứng và thông tin bổ sung. Electrode placement và channel anatomy cần xác minh; không suy luận từ DS2 sang vị trí tối ưu của MyoWare.

| Subset | BA (%) | Macro-F1 (%) | FWR (%) | FER/min |
| --- | --- | --- | --- | --- |
| CH1 | 30.03 | 25.35 | 2.75 | 16.53 |
| CH2 | 30.06 | 23.17 | 5.18 | 28.15 |
| CH3 | 29.10 | 25.49 | 4.76 | 19.45 |
| CH12 | 37.90 | 34.60 | 6.46 | 31.39 |
| CH13 | 34.61 | 32.04 | 5.52 | 25.90 |
| CH23 | 34.63 | 31.45 | 6.79 | 26.75 |
| CH123 | 39.87 | 37.38 | 6.52 | 31.02 |



## 15 | Tổng hợp RQ & giới hạn

RQ07/08: class priors có ảnh hưởng, balanced sampling giảm workload nhưng không giải quyết reliability. RQ09: subject-dependent tốt hơn song chưa cross-session. RQ10/11: LR/SVM, window dài chỉ cải thiện vừa/nhỏ. RQ12: threshold 0,5 gây giảm Active Recall, EMA-only giảm flickering. RQ13–15: prior trade-off và Rest-aware decision có triển vọng, nested selected fail FWR. RQ16: 3CH tốt nhất trung bình, 2CH mạnh gần tương đương.

Cross-dataset: Ozdemir W6 giữ N00_pp, BA 74,87%, FWR 25,36%; DS2 giữ A00 raw BA 39,87%, FWR 6,52%. Khác gesture, subject, Fs, Rest support, channel count và protocol; không so sánh để quy chênh lệch do 3CH/4CH. Không transfer weights 20 features sang 15 features. Không suy ra nguyên nhân sinh lý hoặc novelty đã xác lập.

Giới hạn: 31 quarantined, force semantics chưa rõ, S04 missing class, short Rest censoring, post-exploration nested CV, 20 subjects, chưa cross-session độc lập, chưa MyoWare pilot, chưa Pi online end-to-end benchmark, chưa GVHD/ethics signoff. Không tiếp tục v1.6 để tối ưu test. Future work: recover 30 rows, codebook, longer window/nested study trên dữ liệu mới.



## 16 | W07 — Hardware-first handover

Chỉ bench-only khi chưa có safety/ethics gate. Kiểm kê 3 MyoWare, Shield, Link Shield, TRS, UNO R3, Pi 4 8GB và điện cực; kiểm tra revision/pin mapping/RAW–RECT–ENV, power/isolation bằng tài liệu chính thức và qualified reviewer. Không kết nối người trước khi safety, ethics/consent và protocol được duyệt. Không tự chốt sampling rate/baud trước benchmark.

A (đề xuất): inventory, bench firmware 3 ADC, sequence/timestamp/CRC, SPS mỗi kênh, jitter, loss, clipping, serial logger; lưu config/commit, test logs, không coi ADC tuần tự là đồng thời. B: signal mode, manifest, labels/cues, Rest context, personalized vs generic trial/subject/cross-session splits, consent/ethics, literature và báo cáo. Mỗi nhiệm vụ có evidence và acceptance gate. W07 plan không ghi actual hours; phân công A/B cần xác nhận.

Dữ liệu RAW và ENV không tương đương; thiết kế filtering/features theo mode được xác minh. LDA reference, LR comparator, 100 ms vs 250 ms, fixed RMS only if appropriate. Unknown/uncertain gesture không mặc định Rest. Đánh giá onset/return latency, event duration, P95, FWR, FER, A→R, packet loss, CPU/RAM; hardware safety independent of model metrics.



## 17 | Evidence registry & reproducibility

Toàn bộ 10 ZIP DS2 được mở lại trong lượt lập tài liệu; CRC và SHA-256 đối chiếu nội dung từng manifest. Metrics trực tiếp từ SUMMARY CSV; event counts tái tổng hợp từ v1.5 per_trial.csv; không tái huấn luyện RAW, không tuyên bố independent replication. Notebook thực thi v1.5 được kiểm tra riêng. Source identifiers dưới đây giữ nguyên run ID UTC.

File truy vết chính: v1.2 readiness.json, raw_processed_linkage.csv, tdms_complete_candidates.csv; v1.3 fiveclass_summary.csv, crossforce_summary.csv, trial_manifest_reviewed_subset.csv; v1.4 summary.csv, exploratory_guardrails.csv, v13_prediction_parity.csv; v1.5 outer_summary.csv, outer_selections.csv, outer_guardrails.csv, inner_candidates.csv, channel_ablation.csv, per_trial.csv, paired_descriptive.csv, rest_context.csv, baseline_label_parity.csv. Original ZIPs giữ riêng trong archive.

| ZIP (bỏ prefix DS2_3CH_) | Hash PASS | CRC |
| --- | --- | --- |
| v1_1_20261202T025532946752Z_AUDIT.zip | 12/12 | PASS |
| v1_1_20261202T041655625832Z_AUDIT.zip | 15/15 | PASS |
| v1_2_20261202T063545729717Z_AUDIT.zip | 15/15 | PASS |
| v1_2_20261202T065435477865Z_AUDIT.zip | 15/15 | PASS |
| v1_3_20261202T073305228954Z_FULL.zip | 159/159 | PASS |
| v1_3_20261202T073305228954Z_SUMMARY.zip | 39/39 | PASS |
| v1_4_20261203T021745154534Z_FULL.zip | 384/384 | PASS |
| v1_4_20261203T021745154534Z_SUMMARY.zip | 44/44 | PASS |
| v1_5_20261203T061755651917Z_FULL.zip | 125/125 | PASS |
| v1_5_20261203T061755651917Z_SUMMARY.zip | 45/45 | PASS |



## Phụ lục A — Full cross-condition F1 / BA matrix (48 rows)

| Policy | Train | Test | Macro-F1 % | BA % | n |
|---|---|---|---:|---:|---:|
| fixed | F0 | F0 | 38.19 | 42.52 | 18 |
| fixed | F0 | F1 | 33.21 | 37.29 | 18 |
| fixed | F0 | F2 | 35.43 | 40.40 | 18 |
| fixed | F1 | F0 | 35.03 | 38.01 | 18 |
| fixed | F1 | F1 | 37.07 | 40.87 | 18 |
| fixed | F1 | F2 | 37.55 | 42.35 | 18 |
| fixed | F2 | F0 | 33.58 | 37.39 | 18 |
| fixed | F2 | F1 | 35.47 | 38.89 | 18 |
| fixed | F2 | F2 | 42.84 | 45.43 | 18 |
| fixed | all | F0 | 37.32 | 41.07 | 18 |
| fixed | all | F1 | 36.70 | 40.55 | 18 |
| fixed | all | F2 | 41.86 | 44.93 | 18 |
| fixed_p10 | F0 | F0 | 37.42 | 41.75 | 18 |
| fixed_p10 | F0 | F1 | 32.99 | 36.91 | 18 |
| fixed_p10 | F0 | F2 | 35.52 | 40.58 | 18 |
| fixed_p10 | F1 | F0 | 34.70 | 37.64 | 18 |
| fixed_p10 | F1 | F1 | 37.04 | 40.74 | 18 |
| fixed_p10 | F1 | F2 | 37.30 | 42.10 | 18 |
| fixed_p10 | F2 | F0 | 33.23 | 36.94 | 18 |
| fixed_p10 | F2 | F1 | 34.85 | 38.20 | 18 |
| fixed_p10 | F2 | F2 | 42.82 | 45.35 | 18 |
| fixed_p10 | all | F0 | 36.57 | 40.36 | 18 |
| fixed_p10 | all | F1 | 36.40 | 40.21 | 18 |
| fixed_p10 | all | F2 | 42.03 | 45.02 | 18 |
| none | F0 | F0 | 34.96 | 39.28 | 18 |
| none | F0 | F1 | 29.78 | 34.80 | 18 |
| none | F0 | F2 | 28.09 | 35.49 | 18 |
| none | F1 | F0 | 27.19 | 31.73 | 18 |
| none | F1 | F1 | 33.96 | 38.05 | 18 |
| none | F1 | F2 | 37.90 | 43.98 | 18 |
| none | F2 | F0 | 30.10 | 33.02 | 18 |
| none | F2 | F1 | 32.97 | 36.31 | 18 |
| none | F2 | F2 | 40.96 | 43.80 | 18 |
| none | all | F0 | 31.76 | 35.25 | 18 |
| none | all | F1 | 34.12 | 37.62 | 18 |
| none | all | F2 | 40.83 | 44.42 | 18 |
| robust_p10 | F0 | F0 | 37.49 | 41.85 | 18 |
| robust_p10 | F0 | F1 | 33.11 | 37.11 | 18 |
| robust_p10 | F0 | F2 | 35.49 | 40.77 | 18 |
| robust_p10 | F1 | F0 | 34.52 | 37.46 | 18 |
| robust_p10 | F1 | F1 | 36.72 | 40.45 | 18 |
| robust_p10 | F1 | F2 | 37.79 | 42.45 | 18 |
| robust_p10 | F2 | F0 | 33.33 | 37.04 | 18 |
| robust_p10 | F2 | F1 | 34.99 | 38.44 | 18 |
| robust_p10 | F2 | F2 | 43.07 | 45.48 | 18 |
| robust_p10 | all | F0 | 36.60 | 40.43 | 18 |
| robust_p10 | all | F1 | 36.32 | 40.19 | 18 |
| robust_p10 | all | F2 | 42.37 | 45.21 | 18 |



## Phụ lục B — Subject-level v1.5 (mean metrics, matched)

| Subject | BA base | BA selected | FWR base | FWR selected | FER base | FER selected |
|---|---:|---:|---:|---:|---:|---:|
| S01 | 23.35 | 17.98 | 31.70 | 79.55 | 212.79 | 98.26 |
| S02 | 47.09 | 48.21 | 9.50 | 17.34 | 53.06 | 44.26 |
| S03 | 54.89 | 55.06 | 3.47 | 5.14 | 12.37 | 13.94 |
| S04 | 43.98 | 47.46 | 10.80 | 17.72 | 42.58 | 26.29 |
| S05 | 52.96 | 56.46 | 2.85 | 4.39 | 12.94 | 12.37 |
| S06 | 32.41 | 33.77 | 3.37 | 4.75 | 11.29 | 9.12 |
| S07 | 44.27 | 47.79 | 4.19 | 5.55 | 15.01 | 13.17 |
| S08 | 42.91 | 45.26 | 2.18 | 4.62 | 13.23 | 13.23 |
| S09 | 33.36 | 38.38 | 1.51 | 2.57 | 6.45 | 5.74 |
| S10 | 51.00 | 54.37 | 8.52 | 12.52 | 30.81 | 19.15 |
| S11 | 28.92 | 30.28 | 5.08 | 7.25 | 14.05 | 11.33 |
| S12 | 34.88 | 38.57 | 3.86 | 7.70 | 28.28 | 24.78 |
| S13 | 39.57 | 41.65 | 4.44 | 7.14 | 19.47 | 15.98 |
| S14 | 46.56 | 47.22 | 17.10 | 25.15 | 49.34 | 30.39 |
| S15 | 39.64 | 40.93 | 8.60 | 14.70 | 33.14 | 27.20 |
| S16 | 26.29 | 28.10 | 4.38 | 9.79 | 21.48 | 23.25 |
| S17 | 31.66 | 37.42 | 1.51 | 3.28 | 10.54 | 11.13 |
| S18 | 49.02 | 49.36 | 5.27 | 7.71 | 20.33 | 16.26 |
| S19 | 46.64 | 50.44 | 1.42 | 2.93 | 9.01 | 8.26 |
| S20 | 27.90 | 29.93 | 0.56 | 0.89 | 4.21 | 4.81 |
