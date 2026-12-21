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
