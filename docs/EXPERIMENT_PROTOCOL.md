# EXPERIMENT_PROTOCOL — v1.0
Draft — chưa được phép sử dụng như protocol đo người đã phê duyệt.

## Gate 0: an toàn và đạo đức
- Đối chiếu đúng revision của sensor/shield, nguồn, đường nối đất, cách ly và hướng dẫn đo trên người. Nhờ người có chuyên môn kiểm tra toàn bộ hệ thống gồm USB/máy tính/nguồn; không mặc định USB hoặc nguồn pin là đủ an toàn.
- Bench test không gắn người trước. Không kết nối người vào cấu hình chưa đánh giá an toàn.
- Kiểm tra yêu cầu hội đồng đạo đức/nhà trường, đồng thuận tự nguyện, quyền rút lui, lưu trữ và thời hạn giữ dữ liệu. Chỉ thu dữ liệu khi đáp ứng các yêu cầu áp dụng.
- Dừng đo khi có khó chịu, kích ứng, thiết bị bất thường. Không dùng hệ thống để chẩn đoán y khoa.

## Cấu hình cần chốt
| Tham số | Giá trị | Cách xác minh |
|---|---|---|
| Output mode | TBD RAW/RECT/ENV | Datasheet + bench |
| Sampling rate mỗi kênh | TBD Hz | Timestamp/sequence, đo thực |
| Baud rate / format | TBD | Throughput test |
| ADC reference / units | TBD | Datasheet + đo |
| Channel mapping / placement | TBD | Sơ đồ, landmark, orientation |
| Gesture classes | TBD | Pilot |
| Participants / sessions / repetitions | TBD | Ethics, nguồn lực, mục tiêu thống kê |
| Gesture/rest duration | TBD | Pilot, fatigue |
| Acceptance thresholds | TBD | Chốt trước main study |

## Pilot và thu dữ liệu
1. Kiểm tra inventory, chất lượng điện cực, wiring và safety gate.
2. Gán mã người tham gia ẩn danh/pseudonymous; lưu thông tin nhận diện tách riêng.
3. Ghi cấu hình sensor, vị trí, tư thế, phiên và điều kiện. Không lưu ảnh nhận diện nếu không cần/không được phép.
4. Thử rest và tập cử chỉ ứng viên trong D03; thứ tự trial có kiểm soát/randomized nếu phù hợp.
5. Log cue, gesture onset nếu đo được, trial ID, thời gian nghỉ, bất thường. Không đồng nhất cue time với onset thật.
6. Đánh giá saturation, missing samples, jitter, artifact, nhãn và khả năng phân biệt.
7. Review pilot; khóa protocol chính, tiêu chí loại trial và split trước main study. Không dùng pilot để tuyên bố hiệu quả cuối.

## Data schema đề xuất
Sample CSV: `sample_seq,t_device_us,t_host_ns,ch1_adc,ch2_adc,ch3_adc`
- `sample_seq`: số thứ tự tăng theo frame; xử lý reset/wrap rõ ràng.
- `t_device_us`: timestamp thiết bị nếu khả dụng; `t_host_ns`: timestamp host, ghi clock type.
- `ch*_adc`: giá trị ADC nguyên; chưa quy đổi volt nếu thiếu calibration/reference.
- Mỗi frame có thể đọc tuần tự 3 kênh; ghi rõ skew và không gọi đồng thời tuyệt đối.
- Session manifest: subject_id, session_id, trial_id, gesture_label, file_path, sensor_mode, fs_measured_hz, placement_id, firmware_commit, protocol_version, quality_flags, cue timing, consent/approval reference (không lưu PII).
- Tách file sample/manifest; mã trial ánh xạ tới từng file hoặc khoảng sequence xác định.

## QC / split / evaluation
- Bảo toàn raw; ghi hash, mã lỗi, lý do loại bỏ, người review.
- Chia theo trial trước windowing; nếu cross-session/subject thì giữ nguyên nhóm tương ứng. Không chia các window overlap cùng trial giữa train/test.
- Fit scaler, feature selection và tuning trong training folds. Test giữ riêng; thống nhất split manifest cho mọi mô hình.
- ENV/RECT/RAW cần pipeline riêng; không áp spectral features của RAW cho ENV mặc định.
- Đo Macro-F1, balanced accuracy, confusion matrix, latency; báo cáo phạm vi suy rộng và bất định phù hợp cấp subject/session/trial.
- Benchmark end-to-end phải mô tả onset/reference, acquisition window, processing, smoothing và display riêng; tránh cộng trùng các thành phần latency.

## Phê duyệt
Protocol version: TBD | GVHD: TBD | Safety reviewer: TBD | Ethics status: TBD | Ngày duyệt: TBD
