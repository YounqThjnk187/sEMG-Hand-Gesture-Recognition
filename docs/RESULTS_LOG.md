# RESULTS_LOG — v1.0
Chưa có dữ liệu hoặc kết quả đo thực nghiệm được cung cấp. Không có accuracy, F1 hay latency đã xác nhận.

## Run registry
| Run ID | Ngày | Protocol | Dataset hash / split ID | Git commit / config | Người chạy | Trạng thái | Evidence path |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Template cho mỗi run (sao chép)
- Run ID / objective / hypothesis:
- Ngày, người thực hiện, người review:
- Hardware revision, signal mode, measured sampling rate:
- Dataset manifest, checksum, split IDs, exclusions:
- Git commit, config path, dependencies, seed, command:
- Metrics, units, sample size, uncertainty:
- Actual observations (không điền giả):
- Deviations, failures, confounders:
- Artifacts: raw log reference, metric CSV, plots, test report:
- Interpretation / limitations:
- Review status: Pending / Verified / Invalidated:
- Follow-up task / decision ID:

## Hardware validation log
| Test ID | Điều kiện | Metric / unit | Tiêu chí đã duyệt | Kết quả thật | Pass/Fail | Evidence |
|---|---|---|---|---|---|---|
| | | | | | | |

## Quy tắc
- Phân biệt simulation/unit test và dữ liệu đo người; không dùng simulation như kết quả sinh học.
- Không ghi đè run; dùng ID mới và ghi lý do khi vô hiệu kết quả.
- Chỉ chuyển Verified khi người review kiểm tra evidence và protocol; không suy ra tính mới từ một kết quả.
