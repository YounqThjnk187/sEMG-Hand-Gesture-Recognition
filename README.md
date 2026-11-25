# sEMG Hand Gesture Recognition — v1.0
Bộ khởi tạo đồ án tốt nghiệp cho nhóm 2 thành viên, ngày 25/11/2026.
**Trạng thái:** kế hoạch sơ bộ; chưa xác nhận đo tín hiệu, kết quả, tính mới hay phê duyệt đạo đức. Không phải phần mềm chạy được.

## Bắt đầu
1. Đọc `docs/PROJECT_CONTEXT.md`; xác nhận với giảng viên hướng dẫn.
2. Mở `docs/TASK_TRACKER.xlsx`, thống nhất vai trò A/B, deadline thật và công suất làm việc.
3. Dùng Chat 01/02 để rà soát literature và Chat 03 để xác minh phần cứng. Chưa đo trên người trước khi qua kiểm tra an toàn.
4. Chốt protocol, thực hiện pilot, sau đó mới mở rộng dữ liệu và huấn luyện.
5. Ghi mọi quyết định vào `RESEARCH_DECISIONS.md` và kết quả thật vào `RESULTS_LOG.md`.

## Tổ chức
| Thư mục | Nội dung |
|---|---|
| docs | 5 tài liệu nguồn chung |
| hardware | Datasheet, wiring, firmware |
| data | Dữ liệu raw/processed (lưu riêng, không commit mặc định) |
| src | Acquisition, preprocessing, features, training, inference |
| tests | Unit/integration tests |
| configs | Cấu hình thí nghiệm |
| experiments | Kế hoạch, manifest và kết quả |
| paper | Literature, manuscript, figures |
| models | Model artifacts (không commit mặc định) |

## Chat / Work / Codex
- ChatGPT Project (Project-only): 8 chat nghiên cứu; tải lên 5 tài liệu trong docs theo phiên bản mới.
- Work: mở thư mục cục bộ này hoặc cung cấp bản sao cần thiết; không cấp quyền thư mục dữ liệu cá nhân.
- Codex: mở thư mục gốc, đọc AGENTS.md, triển khai từng task có test. Không tự thay đổi quyết định đã duyệt.
- Sau mỗi phiên AI: lưu deliverable, kiểm tra diff, cập nhật decision/result/task, review chéo rồi commit.
- Bản trên GitHub private là nguồn chính đối với code/tài liệu đã duyệt; dữ liệu người tham gia lưu riêng theo quy định nhà trường. Không tự động đồng bộ bản upload vào ChatGPT.
- Excel là file nhị phân: chỉ một người chỉnh cùng thời điểm hoặc thống nhất cơ chế khóa phiên bản.
- Không coi repo private hay Local Work là bảo đảm tuyệt đối về quyền riêng tư.

## Phiên bản
v1.0 = khung ban đầu, chưa có code và dữ liệu thực. Mọi ngày theo tuần tương đối; lịch chính thức chờ xác nhận.
