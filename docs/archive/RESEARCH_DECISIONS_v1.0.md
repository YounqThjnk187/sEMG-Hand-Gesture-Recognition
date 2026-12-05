# RESEARCH_DECISIONS — v1.0
Trạng thái: Draft | Chưa có quyết định khoa học đã phê duyệt.

## Hướng nghiên cứu ứng viên
Low-cost three-channel sEMG gesture recognition: channel reduction, robustness and real-time edge deployment.
Chỉ là hướng để kiểm chứng literature và pilot; chưa xác minh novelty.

| ID | Quyết định / câu hỏi | Đề xuất ban đầu | Trạng thái | Bằng chứng cần có |
|---|---|---|---|---|
| D01 | Research scope | Low-channel + edge; ưu tiên một đóng góp chính | Proposed | Literature matrix, GVHD review |
| D02 | Signal mode | So sánh khả thi RAW/RECT/ENV | Pending | Datasheet, bench test |
| D03 | Gesture set | Rest, fist, open hand, wrist flexion/extension là ứng viên | Proposed | Pilot separability |
| D04 | Electrode placement | Chọn theo cơ và tính lặp lại | Pending | Tài liệu giải phẫu, pilot |
| D05 | Baseline | SVM, Random Forest; thêm đơn giản nếu cần | Proposed | Dataset và split đã duyệt |
| D06 | Evaluation | Trial-group split; cross-session/subject nếu đủ dữ liệu | Proposed | Manifest, leakage audit |
| D07 | Channel ablation | 1/2/3 kênh, cùng trials/splits | Proposed | So sánh công bằng |
| D08 | Ethics / safety | Chỉ đo sau phê duyệt/kiểm tra áp dụng | Pending | Hướng dẫn trường, checklist |
| D09 | Deployment | Benchmark thực trên Pi 4 | Proposed | Hardware logs, latency protocol |

## Research questions / hypotheses (chưa duyệt)
- RQ1: Các tập con 1–3 kênh khác nhau ra sao về Macro-F1 trên cùng protocol? H1: thêm kênh có thể cải thiện khả năng phân biệt; không giả định cải thiện đơn điệu.
- RQ2: Các baseline và mô hình nhẹ khác nhau thế nào về Macro-F1, độ trễ, tài nguyên? H2: mô hình đơn giản có thể đạt trade-off tốt.
- RQ3 (tùy nguồn lực): thay đổi phiên đặt điện cực ảnh hưởng thế nào? H3: performance có thể giảm khi test ở phiên chưa thấy.

## Thiết kế đánh giá ứng viên
Primary metric: Macro-F1 (chờ duyệt). Secondary: balanced accuracy, per-class metrics, latency, dropped samples, CPU/RAM.
Dùng cùng dữ liệu và split để so sánh; chọn model/hyperparameter trên train/validation, khóa test. Không suy rộng từ 2 người sang quần thể.

## Nhật ký quyết định
| ID | Ngày | Quyết định | Lý do / nguồn | Người duyệt | Trạng thái |
|---|---|---|---|---|---|
| | | | | | |

Mỗi quyết định mới ghi ID, phương án thay thế, bằng chứng, ảnh hưởng, người duyệt; không sửa mất lịch sử.
