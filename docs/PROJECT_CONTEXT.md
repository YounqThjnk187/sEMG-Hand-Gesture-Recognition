# PROJECT_CONTEXT — v1.0
Ngày khởi tạo: 25/11/2026 | Owner đề xuất: A + B | Trạng thái: Draft

## Mục tiêu và phạm vi
- Đồ án: Hand Gesture Recognition using Surface Electromyography (sEMG).
- Nhóm: 2 sinh viên (A/B chưa gán tên và kỹ năng).
- Mục tiêu chính: prototype nhận dạng cử chỉ có kiểm chứng và luận văn tốt nghiệp.
- Mục tiêu mở rộng: nghiên cứu có thể tái lập, đánh giá khả năng công bố quốc tế; không cam kết đăng bài.
- Ưu tiên phần cứng hiện có, chỉ bổ sung khi xác minh nhu cầu.

## Inventory (do nhóm cung cấp)
| Thiết bị | SL | Kiểm tra thực tế |
|---|---:|---|
| MyoWare 2.0 Muscle Sensor | 3 | Pending |
| MyoWare 2.0 Arduino Shield | 1 | Pending |
| MyoWare 2.0 Link Shield | 3 | Pending |
| Dây TRS | 3 | Pending |
| Arduino UNO R3 | 1 | Pending |
| Raspberry Pi 4 Model B 8GB | 1 | Pending |
| Điện cực (3 packs × 10) | 30 | Pending |

## Kiến trúc ứng viên
3 MyoWare → Arduino UNO + shield → serial → Raspberry Pi → lưu dữ liệu / xử lý / inference.
Chưa phê duyệt wiring, nguồn, cách ly điện, pinout, output mode RAW/RECT/ENV, tốc độ lấy mẫu mỗi kênh hoặc baud rate. Tham khảo tài liệu chính thức và đo bench trước khi chốt.
- Manufacturer resources (điểm bắt đầu, cần xác minh revision): https://myoware.com/ ; https://learn.sparkfun.com/ ; https://docs.arduino.cc/hardware/uno-rev3/ ; https://www.raspberrypi.com/documentation/

## Ràng buộc / chưa biết
- Deadline, ngân sách, kỹ năng và thời gian rảnh A/B: TBD.
- Gesture set, sensor placement, số subject/session/trial: TBD.
- Nguồn dữ liệu, giấy phép, phê duyệt đạo đức và cơ chế lưu trữ: TBD.
- Đã có [mã và bằng chứng thực nghiệm trên dữ liệu công khai](../research/). Chưa có xác nhận thu dữ liệu MyoWare trên người theo giao thức được duyệt.
- 30 điện cực là tồn kho khai báo, không phải số phiên đo đã tính. Cần tính tiêu hao theo cấu hình và hướng dẫn nhà sản xuất.

## Quy tắc trạng thái
Confirmed = thông tin do nhóm xác nhận hoặc có bằng chứng; Proposed = đề xuất; Pending = chưa kiểm tra; Approved = đã duyệt có người/ngày/bằng chứng; Rejected = loại bỏ có lý do.
Thông tin inventory và mục tiêu là do nhóm khai báo; khả năng kỹ thuật chưa xác minh.

## Quy trình 8 chat
01 Research Direction; 02 Literature Review; 03 Hardware & Signal Acquisition; 04 Dataset & Experiment Design; 05 Signal Processing & ML; 06 Real-Time Deployment; 07 Scientific Paper; 08 Project Management.
Mỗi chat phải đọc tài liệu hiện hành và kết thúc bằng quyết định đề xuất, bằng chứng, blocker, task tiếp theo.
