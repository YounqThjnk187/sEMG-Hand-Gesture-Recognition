# DS1 — nhận dạng 5 cử chỉ từ sEMG 3 kênh

Đọc [kết quả tổng hợp](DS1_RESEARCH_RESULTS.md) trước. Đây là khảo sát dữ liệu công khai, không phải giao thức thu MyoWare.

| Nội dung | Nguồn |
|---|---|
| Dữ liệu và pipeline | [Mô tả DS1](Document/DS1_Dataset_Report.docx) · [Hướng dẫn](emg_pipeline/README.md) · [Kiểm thử](tests/) |
| Bước 0: LOSO 20 người | [Báo cáo và lộ trình](emg_pipeline/reports/STATUS_AND_ROADMAP.md) · [Bảng kết quả](artifacts/emg_pipeline/loso/loso_summary.csv) |
| Bước 0b: chẩn đoán 16 người phát triển | [Cập nhật 20/12/2026](emg_pipeline/reports/diag_low_subjects.md) · [So sánh oracle](artifacts/emg_pipeline/step0b/compare/oracle_vs_global_summary.csv) |
| Raspberry Pi | [Log benchmark](artifacts/emg_pipeline/Pi_deployment_result.txt) |
| Truy nguyên | [Nhật ký](emg_pipeline/reports/experiments.csv) · [Mẫu cho lần chạy mới](RUN_TEMPLATE.md) |

Chạy các lệnh module từ thư mục này, không phải gốc repo chính. Dữ liệu nguồn, bản ghi và model cục bộ không mặc định đi kèm. Dùng thư mục kết quả mới khi chạy lại.

Các script đánh số ở đây là tiện ích cũ, không phải các bước của `emg_pipeline`. Hướng dẫn xuất C của `pipeline/` cũ không áp dụng. Không dùng các cấu hình thu cũ để kết nối người; xem [quy trình và điều kiện an toàn](../../docs/EXPERIMENT_PROTOCOL.md).
