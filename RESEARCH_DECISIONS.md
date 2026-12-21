# RESEARCH_DECISIONS — v1.1 | cập nhật 03/12/2026

**Trạng thái:** Technical recommendations / GVHD approval pending. Không ghi nhận approval hoặc human-study readiness khi chưa có bằng chứng.

## Lịch sử v1.0 (giữ nguyên)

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


## Quyết định bổ sung sau DS2 v1.5

| ID | Quyết định | Evidence / lý do | Status |
|---|---|---|---|
| D10 | Giữ Ozdemir 4CH N00_pp; DS2 3CH A00 raw | W6 0/14; DS2 nested 6/7; không transfer weights | Retain research references; Review pending |
| D11 | DS2 2.832 trials; quarantine 31 rows | v1.2 linkage 2.833/2.863; row209 mixed; giữ source labels | Technical protocol retained |
| D12 | Cross-condition cohort 18, F0/F1/F2 | S02 force anomaly, S04 unmatched; codebook chưa rõ | Retain; semantics pending |
| D13 | Fixed RMS reference; không ưu tiên floor/robust | v1.3 Fixed RMS cross F1 35,05 vs 31,01; floor/robust chưa hơn | Technical reference only |
| D14 | Không dùng low confidence = Rest mặc định | v1.4 threshold 0,5 giảm active recall; EMA-only candidate | Proposed for MyoWare |
| D15 | Không thay A00 bằng nested selected | v1.5 FWR 12,03 > 11,52; 6/7 | Retain; no guardrail relaxation |
| D16 | Giữ 3CH MyoWare | DS2 ablation 39,87 BA vs CH12 37,90; CI includes zero | Proposed; placement pending |
| D17 | Generic + personalized; trial/session split | v1.4 BA gap 24–27 pp; within not cross-session | Proposed; protocol review |
| D18 | Context-aware Rest + duration metrics | v1.5 events 3333→2449; duration 135→322 ms; post-Active 98,98% | Proposed; long Rest protocol |
| D19 | Kết thúc DS2 v1.5; không tuning v1.6 | 385 fits; post-exploration nested; independent data needed | Proposed closure / GVHD pending |
| D20 | W07 bench-only; safety/ethics NO-GO | No MyoWare measurement or sign-off evidence | Pending approvals |
| D21 | RAW/ENV mode phải xác minh trước pipeline | DS2 RAW; MyoWare signal domain khác | Pending bench verification |

## Phương án thay thế và tác động
- D10/D15: lựa chọn nested hoặc nới FWR guardrail bị từ chối ở mức technical recommendation; giữ A00/N00_pp chỉ là research reference.
- D11/D12: không suy gán 30 rows theo order, không majority-correct row 209; không diễn giải lực theo RMS.
- D13/D14: không mở rộng floor/robust grid; EMA hoặc Active-mass cần test mới.
- D16: không giảm sensor count từ kết quả DS2; placement chưa xác minh.
- D17/D18: không random window split; thêm long-duration Rest và cross-session.
- D19: recovery/codebook/window 250 ms là future work, không blocker của closure.
- D20/D21: không chốt mode, pinout, SPS, baud hoặc human session trước gate.

## Review log
| Date | Reviewer | Decision | Evidence |
|---|---|---|---|
| 03/12/2026 | GVHD / A+B | Pending | DS2_Research_Summary_v1.0-v1.5.docx; DS2_RESEARCH_RESULTS.md; W07 workbook |

Không gán người duyệt hay giờ thực tế; các quyết định cần được nhóm/GVHD xác nhận.
