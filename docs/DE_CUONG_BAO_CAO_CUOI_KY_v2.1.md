# Đề cương báo cáo tiến độ cuối kỳ — Nhận dạng cử chỉ bàn tay bằng sEMG

**Bản nền v2.1 · 21/12/2026** · [Bản v2 giữ nguyên](DE_CUONG_BAO_CAO_CUOI_KY_v2.md). Chỉ chỉnh lý phạm vi kết quả, nguồn trích dẫn và điều kiện tái lập; không bổ sung thí nghiệm.

**Tên đề xuất:** Từ khảo sát xử lý tín hiệu đến kiểm chứng khả năng nhận dạng cử chỉ tay ít kênh trên người dùng mới.

**Phạm vi:** báo cáo tiến độ đồ án, không phải nghiệm thu hệ thống. Mốc bằng chứng mới nhất dùng trong đề cương: DS1 bước 0b, 20/12/2026. Các số sau đây trích từ kết quả nhóm đã lưu, không phải kết quả chạy lại. Phân biệt **đã thực hiện**, **diễn giải** và **đề xuất** trên cả báo cáo lẫn slide.

> Câu hỏi xuyên suốt: Nếu bộ phân loại nhận đúng phần lớn cửa sổ của người đã biết, điều gì còn ngăn nhóm dùng nó để phát lệnh cho một người mới?

**Gợi ý trình bày:** 30–36 trang nội dung, chưa kể phụ lục. Dành khoảng một nửa cho thí nghiệm, phân tích lỗi và quyết định. Mỗi chương thực nghiệm kết thúc bằng một kết quả, một giới hạn và một thay đổi cụ thể cho thiết kế tiếp theo.

## Phần đầu

- **Bìa:** ĐHQG TP.HCM – Trường Đại học Công nghệ Thông tin – Khoa Kỹ thuật Máy tính. Dương Quốc Thịnh (23521498), Trương Quốc Thịnh (23521516). Điền tên học phần, tên đề tài, học kỳ và GVHD theo đăng ký hiện tại. Slide cũ ghi TS. Phạm Quốc Hùng và ThS. Nguyễn Thành Nhân; đối chiếu trước khi dùng lại.
- **Lời cảm ơn, phân công, mục lục, danh mục hình và bảng** theo mẫu khoa. Danh mục viết tắt: sEMG, ADC, RMS, LDA, RF, SVM, LOSO, CV, BA, FWR, FER, EMA, OOD. Quy ước pp = điểm phần trăm.
- **Tóm tắt tiếng Việt và Abstract:** mỗi bản khoảng 150–200 từ. Theo thứ tự: bài toán → ba phép kiểm chứng → hai kết quả định lượng → giới hạn → bước kế tiếp. Không mở đầu bằng danh sách phần mềm.

**Đoạn tóm tắt gợi ý**

Từ quy trình xử lý sEMG ít kênh đề xuất ở Đồ án 1, nhóm kiểm tra khả năng nhận dạng trên ba bộ dữ liệu công khai. Trên DS1, Random Forest nhận đúng 91,8% cửa sổ kiểm thử ở những người đã có dữ liệu huấn luyện. Khi lần lượt giữ lại từng người để kiểm thử, accuracy trung bình theo người là 66,43%. Hai kết quả khác cả cách chia lẫn cách tổng hợp. Trên Ozdemir, đánh giá ngoại tuyến W04 và W06 trên 39 người phát triển ghi nhận đợt dự đoán sai khi nghỉ kéo dài gần 30 giây dù đã hậu xử lý. Riêng bản ghi S40 ở W02, đợt sai dài nhất sau làm mượt là 18,58 giây. Trên DS2, quy trình chọn cấu hình lồng nhau giảm số đợt sai mỗi phút nhưng tăng tỷ lệ cửa sổ nghỉ bị nhận nhầm trung bình theo người từ 6,52% lên 12,03%. Nhóm đã phát lại dữ liệu và đo thời gian tính toán trên Raspberry Pi 4, chưa kiểm chứng toàn bộ hệ thu trực tiếp. Bước tiếp theo là xác minh phần cứng và thiết kế thử nghiệm khác phiên sau khi đáp ứng yêu cầu an toàn.

## Chương 1. Bài toán và phần kế thừa Đồ án 1 (2–3 trang)

### 1.1. Từ tín hiệu đến lệnh điều khiển

Mô tả tình huống người dùng nắm tay rồi thả lỏng. Nếu hệ thống tiếp tục báo “nắm” khi đã có tín hiệu yêu cầu nghỉ, một đoạn sai liên tục có thể quan trọng hơn nhiều lỗi ngắn. Phân biệt nhãn theo tín hiệu hướng dẫn với thời điểm cơ thực sự thư giãn. Đây là động cơ đánh giá, không khẳng định nhóm đã điều khiển thiết bị thật.

### 1.2. Đối chiếu hai học kỳ

Nguồn gốc: [thuyết minh Đồ án 1, 15 trang](23521498_DuongQuocThinh_23521516_TruongQuocThinh_Baocao.pdf), mục B1–B4; [slide ngày 26/05/2026, 23 trang](23521498_DuongQuocThinh_23521516_TruongQuocThinh.pdf), đặc biệt trang 8–18. Tên cũ nhấn mạnh “dựa trên phân tích tổng hợp tài liệu”. B3 và slide 16–18 là **dự kiến**, không phải số đo của nhóm.

**Bảng 1. Từ đề xuất đến bằng chứng**

| Đồ án 1 | Học kỳ này đã kiểm tra | Còn thiếu |
|---|---|---|
| Cấu hình MyoWare 3 kênh và vị trí điện cực | Hai nguồn 3 kênh, một nguồn 4 kênh; bỏ bớt kênh trên DS2 | Đo thực trên đúng thiết bị và vị trí |
| Notch 50 Hz, dải 20–450 Hz, cửa sổ 200 ms chồng 50% | DS1 dùng bước 50 ms; Ozdemir và DS2 dùng 100/20 ms | Chưa có cấu hình tối ưu chung; bước 100 ms không bảo đảm trễ ≤100 ms |
| Đối sánh đặc trưng và mô hình từ tài liệu | Huấn luyện, chia theo người, phân tích nhầm lớp và hiệu chuẩn | Kiểm chứng khác phiên; không nhận đã huấn luyện mọi mạng trong tổng quan |
| Tiêu chí phân loại và độ trễ lý thuyết | Thêm tỷ lệ, số đợt, thời lượng kích hoạt sai; chạy lại trên Pi | Độ trễ từ thu mẫu đến hiển thị |
| Dự kiến công bố | Ma trận tài liệu và hồ sơ thí nghiệm | Chưa xác nhận tính mới, nộp bài hay chấp nhận |

### 1.3. Câu hỏi dùng để tổ chức báo cáo

1. **Người mới:** đổi đơn vị chia dữ liệu từ lần lặp sang người làm kết quả thay đổi thế nào? → DS1, DS2.
2. **Ở trạng thái nghỉ:** giảm số lần kích hoạt sai có giảm cả tổng thời gian sai không? → Ozdemir, DS2.
3. **Hiệu chuẩn và số kênh:** thay đổi nào đáng thử với ba cảm biến? → DS1 bước 0b, Ozdemir W06, DS2 v1.5.
4. **Triển khai:** Pi đã chạy được phần nào và còn thiếu phép đo nào? → Chương 8.

Đây là câu hỏi hồi cứu cho báo cáo, không thay đổi [giả thuyết và quyết định đã ghi](RESEARCH_DECISIONS.md).

## Chương 2. Nền tảng và nghiên cứu liên quan (3–4 trang)

### 2.1. Giải thích vừa đủ cho thí nghiệm

- Minh họa đường đi từ hoạt động cơ đến điện cực bề mặt. Giải thích ảnh hưởng có thể có của vị trí, tiếp xúc, tư thế, lực co và đặt lại điện cực; không quy một ca sai cho nguyên nhân chưa đo.
- Phân biệt RAW, chỉnh lưu (RECT) và đường bao (ENV). Nêu vì sao đặc trưng số lần đổi dấu trên RAW không thể mặc định chuyển sang ENV.
- Gom đặc trưng theo thông tin: biên độ (MAV, RMS), mức biến thiên (WL), đổi dấu và đổi chiều (ZC, SSC). Giải thích đánh đổi giữa cửa sổ dài, tốc độ cập nhật và phản ứng khi chuyển cử chỉ.

### 2.2. Quy trình tổng quan tài liệu của nhóm

Vẽ sơ đồ từ [kiểm kê v2.0](../paper/literature/LR_v2.0/EVIDENCE_AUDIT.md) → [đối chiếu nguồn v2.1](../paper/literature/LR_v2.1/EVIDENCE_UPDATE.md) → [ma trận truy vấn Pass12](../paper/literature/LR_v2.2/SEARCH_QUERY_MATRIX_12.md) → [khôi phục nguồn Pass13](../paper/literature/LR_v2.2/PASS13_HANDOFF.md) → [truy vết Pass14](../paper/literature/LR_v2.2/PASS14_HANDOFF.md).

- Phân biệt truy vấn dự kiến trên PubMed, IEEE Xplore, Scopus, Web of Science với kết quả xuất thực tế. Pass14: năm nhóm kiểm thử ngoại tuyến đạt; lần truy cập trực tiếp không thu được dữ liệu. Sáu ứng viên CT09–CT14 chưa phải sáu bài được chọn.

**Trạng thái LR v2.2 — chưa hoàn tất.** Phân biệt quy mô [bảng tổng hợp ban đầu](../paper/literature/LR_v2.2/README.md) với [tiến độ đến Pass14, 16/12/2026](../paper/literature/LR_v2.2/EXIT_REGISTER_14.md).

| Hạng mục | Cách báo cáo |
|---|---|
| Hồ sơ ứng viên | 47 hồ sơ trong bảng gốc, không cộng cơ học các ứng viên truy vết |
| Luận điểm | 49 dòng trong bảng gốc; một hồ sơ có thể đóng góp nhiều luận điểm |
| Đánh giá chất lượng sơ bộ | 564 dòng theo tiêu chí: 150 Yes, 278 Partial, 70 Unclear, 29 No, 37 Not applicable |
| Bài đã chốt đưa vào tổng quan | 0; chưa quyết định cuối cùng, không có nghĩa đã loại hết |
| Hai người rà soát và đồng thuận | Chưa hoàn tất; đánh giá sơ bộ không thay cho hai lượt độc lập |
| Tìm kiếm chính thức | Chưa có bộ bản xuất đầy đủ và kết quả loại trùng; chưa lập lưu đồ PRISMA cuối cùng |

### 2.3. So sánh theo thiết kế thay vì xếp hạng accuracy

**Bảng 2. Bài liên quan và quyết định rút ra** — dựa trên [tổng hợp bằng chứng LR](../paper/literature/LR_v2.2/EVIDENCE_SYNTHESIS.md); đối chiếu bài gốc trước khi nộp.

| Hồ sơ | Chi tiết cần trình bày | Liên hệ |
|---|---|---|
| LR034 — [Shinde và cộng sự (2026), Bảng 9, tr. 13](https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2026.1864998/pdf#page=13) | 3 MyoWare, 13 người, 3 phiên. RF không từ chối: accuracy 80,2%. Khi thêm cơ chế lọc lệnh và bỏ phiếu theo thời gian: đúng 95,0% **trên các lệnh được chấp nhận**, từ chối 18,4% cửa sổ; trễ trung vị tăng từ 0,60 lên 1,95 s | Hai tỷ lệ đúng có mẫu số khác nhau. Báo cáo đồng thời độ chính xác có điều kiện, tỷ lệ từ chối và độ trễ |
| [LR007](https://doi.org/10.1007/s11517-026-03704-y) | Khi từ chối dự đoán, kết quả phụ thuộc tỷ lệ được giữ và lớp Rest | Tách kết quả toàn bộ, lệnh đã phát và lớp Active |
| [LR033](https://doi.org/10.3389/fnbot.2017.00051) và [LR037](https://doi.org/10.3390/s21165677) | Lỗi nghỉ/chuyển động, khác biệt bài toán offline và online | Đo khi chuyển trạng thái thay vì chỉ cửa sổ ổn định |

**Kết chương:** đề xuất kiểm tra hiệu chuẩn nhẹ khác phiên trong cùng một quy trình có tính đến thời lượng lỗi. Không tuyên bố đây là khoảng trống chưa từng được nghiên cứu.

## Chương 3. Thiết kế khảo sát và nguyên tắc đánh giá (3–4 trang)

### 3.1. Vai trò của từng nguồn

| Thuộc tính | Ozdemir 2022 v2 | DS1 | DS2 |
|---|---|---|---|
| Câu hỏi chính | Lỗi kéo dài trên chuỗi liên tục | Tổng quát hóa sang người mới | Đổi điều kiện, prior và quyết định theo thời gian |
| Dữ liệu | 40 người, 4 kênh, 2 kHz, 640 s/người | 20 người, 3 kênh, 1 kHz, 4,5 s/lần | 20 người, 3 kênh, 1,5 kHz, 10 s/lần |
| Cửa sổ / bước | 100/20 ms sau giảm mẫu | 200/50 ms | 100/20 ms |
| Đánh giá | 39 người phát triển, S40 đã phân tích lỗi | Trial, giữ 4 người, LOSO 20; bước 0b dùng 16 | 5 fold tách người; trong người tách trial; khác điều kiện 18 người |

Không gộp nhãn giữa các nguồn. Ví dụ Open của Ozdemir là đại diện từ Abduction, không tự động tương đương mở bàn tay trong thiết kế cũ. Không dùng chênh lệch giữa Ozdemir và DS1 để ước lượng lợi ích của kênh thứ tư.

### 3.2. Hình 1 — Luồng xử lý và chống rò rỉ

Vẽ hai nhánh: **nguồn → kiểm tra nhãn → lập danh sách train/test theo nhóm**; sau đó **lọc → hiệu chuẩn → cửa sổ → đặc trưng → phân loại → quyết định thời gian → chỉ số**. Đánh dấu bằng màu các bước phải học trong train. Hiệu chuẩn từ đoạn nghỉ đầu bản ghi chỉ dùng dữ liệu đã có trước quyết định. Oracle là ngoại lệ chẩn đoán, không phải phép thử độc lập.

Tách chọn cấu hình ở vòng trong và ước lượng ở vòng ngoài. Không chia ngẫu nhiên cửa sổ chồng lấn của một trial. So sánh ghép cặp trên cùng người và cùng khoảng thời gian đủ điều kiện; không coi hàng triệu cửa sổ là hàng triệu quan sát độc lập.

### 3.3. Bảng 3 — Từ điển chỉ số

| Chỉ số | Mẫu số và ý nghĩa |
|---|---|
| Accuracy, BA, Macro-F1 | Tỷ lệ đúng; trung bình recall theo lớp; trung bình F1 theo lớp. Ghi lớp có dữ liệu, đặc biệt DS2 |
| Active→Rest | Cửa sổ đang hoạt động bị dự đoán nghỉ / tổng cửa sổ hoạt động |
| FWR | Cửa sổ nghỉ bị dự đoán hoạt động / tổng cửa sổ nghỉ đủ điều kiện |
| FER/phút | Số đoạn kích hoạt sai liên tiếp / số phút nghỉ được đánh giá; không nối qua trial |
| Thời lượng sai | Số bước sai liên tiếp × độ dài bước; nêu giới hạn quan sát và phân vị nếu có |
| Coverage | Tỷ lệ mẫu có quyết định. Phân biệt đúng trên toàn bộ và đúng có điều kiện trên phần đã quyết định |
| Thời gian | Trễ so với cue, thời gian tính toán và trễ toàn hệ thống là ba phép đo khác nhau |

Ví dụ minh họa, **không phải dữ liệu đo**: với bước 20 ms, mười đợt sai một bước chiếm 200 ms; một đợt sai 30 bước chiếm 600 ms. Cùng thời gian nghỉ, FER giảm nhưng FWR tăng. Dùng ví dụ này dẫn vào DS2.

## Chương 4. Ozdemir — Vì sao lỗi kéo dài vẫn còn? (4–5 trang)

Nguồn: [tổng kết W01–W06](../research/Ozdemir/weekly_report_06/Ozdemir_Research_Summary_W01-W06.docx), [nhật ký v1.5](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md).

### 4.1. W01 — Dựng mốc so sánh

Giữ 4 kênh RAW, lọc chống chồng phổ rồi giảm còn 1 kHz, thông cao 20 Hz, notch 50 Hz, RMS cố định từ 2–8 s. Trích 5 đặc trưng/kênh, chuẩn hóa theo train. Nêu Rest, Flex, Extend, Close, Open và cách tách cử chỉ ngoài phạm vi.

CV 5 phần theo người trên S01–S39: BA của LDA 74,79%, SVM-RBF 75,35%, HistGB 74,41%. Chọn LDA làm mốc vì đơn giản, kém mốc cao nhất dưới 1 pp. Tách kết quả S40 khỏi trung bình CV; sau khi xem lỗi, S40 không còn là tập kiểm chứng mới.

### 4.2. W02–W03 — Hai giả định bị thử thách

**Hình 2 (đề xuất):** dựng lại đoạn 375,22–393,88 s của S40 với cue, xác suất Close, nhãn thô và sau xử lý. Đây là một ví dụ False Close, không phải toàn bộ khoảng dùng để tính bảng dưới.

*Nguồn hình và bảng: OZ-W02, [nhật ký phân tích S40](../research/Ozdemir/weekly_report_02/RESULTS_LOG.md). Đánh giá ngoại tuyến trên bản ghi, không phải số lần thiết bị vật lý phát lệnh.*

Trên các cửa sổ ổn định của cả năm lớp, hậu xử lý v9 nâng accuracy từ 67,69% lên 80,09% nhưng BA giảm từ 86,62% xuống 73,95%; recall Open giảm từ 87,61% xuống 31,81%. Như vậy, tỷ lệ đúng chung tăng trong khi khả năng nhận ra các lớp một cách cân bằng giảm.

| Chỉ tính vùng Rest ổn định của S40 | Dự đoán thô | Sau v9 |
|---|---:|---:|
| Cửa sổ sai / 15.656 cửa sổ nghỉ | 6.709 | 2.123 |
| FWR (%) | 42,85 | 13,56 |
| Số đợt sai liên tiếp | 836 | 54 |
| FER/phút nghỉ | 160,19 | 10,35 |
| Thời lượng trung bình mỗi đợt (ms) | 160,50 | 786,30 |
| Đợt dài nhất (s) | 18,66 | 18,58 |

Thời gian nghỉ được chấm là 15.656 × 20 ms = 313,12 s. Ngắt đợt khi có khoảng trống trong vùng chấm hoặc bước dự đoán không liên tục. Tổng thời gian sai giảm từ 134,18 xuống 42,46 s, nhưng đợt dài nhất gần như không đổi. Trung bình có thể tăng vì nhiều đợt ngắn biến mất, không nhất thiết vì từng đợt bị kéo dài. Đối chiếu với DS2 ở mục 6.4: số đợt cũng giảm nhưng tổng thời gian sai lại tăng.

- **Bảng 4:** [tăng giới hạn cửa sổ huấn luyện](../research/Ozdemir/weekly_report_03/) mỗi lớp/người từ 45, 100, 250 đến 500 cho BA tương ứng 74,78; 74,97; 75,02; 75,12%. Tăng giới hạn hơn 11 lần chỉ thêm 0,34 pp. Không suy ra dùng toàn bộ dữ liệu chắc chắn vô ích.

### 4.3. W04–W05 — Làm mượt và tách Rest/Active

**Phạm vi của Bảng 5 và bảng W06 ở mục 4.4:** cả hai đánh giá ngoại tuyến trên tập phát triển S01–S39, không gồm S40. W04 dùng dự đoán ngoài fold để khảo sát hậu xử lý; W06 thay đổi vùng chấm sau hiệu chuẩn và dùng kiểm định chéo lồng nhau. Thời lượng dài nhất là cực đại trên toàn tập tương ứng, không phải trung bình theo người. Không so sánh trực tiếp với W02 trên riêng S40 vì khác phạm vi đánh giá và cách chọn cấu hình.

**Bảng 5. Kết quả W04, giới hạn 45, cùng quy tắc chọn cửa sổ**

| Phương án | BA (%) | Macro-F1 (%) | FWR (%) | FER/phút | Lỗi dài nhất (s) | Trễ khởi phát p95 theo cue (ms) |
|---|---:|---:|---:|---:|---:|---:|
| LDA thô | 74,78 | 63,69 | 36,81 | 117,99 | 29,40 | 1.080 |
| v9 PP7 | 63,08 | 64,06 | 7,97 | 7,55 | 28,40 | 2.840 |
| v11 | 74,98 | 67,51 | 24,64 | 53,35 | 29,38 | 1.809 |

v11 dùng EMA α=0,3, ngưỡng 0,5, giữ 1 bước. FWR giảm ở 39/39 người phát triển nhưng thời gian phản ứng tăng. Cấu hình được chọn trên dự đoán ngoài fold của tập phát triển. W05: 0/78 ứng viên phân tầng đạt cả 7 tiêu chí. BA 83,03% của tầng hai trên cửa sổ Active thật không tính lỗi bị tầng một loại.

### 4.4. W06 — Đánh giá sau hiệu chuẩn

Đổi quy tắc: cửa sổ hợp lệ đầu tiên kết thúc tại 8,1 s, còn 849.264 cửa sổ ổn định trên 39 người. Không nối các dòng W04 và W06 như một bảng xếp hạng. Kiểm định lồng 5×4, 212 lượt fit, 0/14 ứng viên mới đạt toàn bộ tiêu chí.

| Cùng giao thức W06 | BA (%) | FWR (%) | FER/phút | Lỗi dài nhất (s) |
|---|---:|---:|---:|---:|
| N00_pp: RMS cố định + LDA + v11 | 74,87 | 25,36 | 55,23 | 29,38 |
| Quy trình chọn lồng nhau | 75,29 | 25,83 | 56,78 | 30,84 |

**Kết luận:** giữ N00_pp làm tham chiếu nghiên cứu. Phương án chọn lồng chỉ đạt 3/7 tiêu chí. Tương quan thang hiệu chuẩn CH4 với FWR không chứng minh lỗi điện cực. Ghi rõ sai khác xác suất khi tái dựng ở S14 còn mở dù so sánh nhãn sau xử lý không ghi nhận sai khác.

## Chương 5. DS1 — Từ người đã biết đến người mới (4–5 trang)

Nguồn: [báo cáo bước 0](../research/DS1/emg_pipeline/reports/STATUS_AND_ROADMAP.docx), [bảng truy nguyên](../research/DS1/emg_pipeline/reports/CLAIMS_TO_SOURCES.csv), [cập nhật bước 0b](../research/DS1/emg_pipeline/reports/diag_low_subjects.md).

### 5.1. Chuẩn bị dữ liệu

Loại 6 lần lặp xung đột nhãn, còn 1.994. Tách DC, notch 50 Hz, Butterworth 20–450 Hz, bỏ 300 mẫu đầu. Mỗi trial còn 81 cửa sổ, 11 đặc trưng/kênh, tổng 33 chiều. Hiệu chuẩn theo P95 RMS; khi người mới chưa có hiệu chuẩn, dùng trung vị từ người huấn luyện. Nêu notch 50 Hz là cấu hình lịch sử cần kiểm tra lại với nguồn có dấu vết 60/120 Hz, không thay ngầm.

### 5.2. Bảng 6 — Đổi cách chia làm thay đổi câu trả lời

Các chỉ số đều tính trước bỏ phiếu, nhưng đơn vị tổng hợp khác nhau:

- **[Chia theo trial 80/20](../research/DS1/artifacts/emg_pipeline/train_report.json):** 1.595 trial huấn luyện và 399 trial kiểm thử. Cùng người có mặt ở cả hai tập, không trùng trial. Accuracy = số cửa sổ đúng / 32.319 cửa sổ kiểm thử.
- **[LOSO](../research/DS1/artifacts/emg_pipeline/loso/loso_summary.csv):** mỗi lượt huấn luyện trên 19 người, kiểm thử người còn lại. Tính chỉ số riêng từng người rồi lấy trung bình của 20 người với trọng số bằng nhau. Dấu ± biểu thị độ lệch chuẩn giữa người.

| Mô hình | Trial accuracy (%) | LOSO accuracy (%) | LOSO Macro-F1 (%) |
|---|---:|---:|---:|
| LDA | 74,2 | 65,22 ± 12,41 | 60,98 |
| kNN | 86,4 | 62,79 ± 12,08 | 60,61 |
| RF | 91,8 | 66,43 ± 10,31 | 62,57 |
| MLP | 89,6 | 64,85 ± 12,40 | 61,55 |
| SVM | 89,9 | 63,69 ± 11,91 | 60,67 |

**Chú thích Bảng 6:** chênh lệch khoảng 25,4 pp của RF không phải mức giảm đo trên cùng tập kiểm thử hoặc cùng cách tổng hợp. Không dùng con số này để dự báo mức giảm cho một người mới cụ thể.

RF có trung bình LOSO cao nhất nhưng [kiểm định Wilcoxon ghép cặp](../research/DS1/artifacts/emg_pipeline/loso/loso_paired_tests.csv) không có cặp nào đạt p<0,05. Không kết luận các mô hình tương đương.

### 5.3. Người nào và lớp nào gặp khó khăn?

- **Hình 3:** [bản đồ nhiệt người × mô hình](../research/DS1/emg_pipeline/reports/figures/fig_b2_subject_model_heatmap.png). Trong phép phân rã phương sai accuracy của 20 người và 5 mô hình ở bước 0, thành phần theo người chiếm 85,5%, theo mô hình 1,2%, phần dư 13,3%. Đây là mô tả phụ thuộc dữ liệu và cách phân rã, không phải quan hệ nhân quả hay tỷ lệ phổ quát.
- **Hình 4:** [ma trận nhầm lẫn LOSO](../research/DS1/emg_pipeline/reports/figures/fig_e_loso_confusions.png). Có 9/20 người bị “sụp lớp”: ít nhất một lớp có recall dưới 0,10 ở ít nhất 3/5 mô hình. Phân tích hướng Fist → Middle+ring; không suy nguyên nhân sinh lý chỉ từ nhầm lẫn.

### 5.4. Bước 0b đã chạy, không còn là kế hoạch

Ngày 20/12, nhóm [khóa S8, S16, S17 và S19](../research/DS1/emg_pipeline/reports/lockbox.json) trước các thí nghiệm bước 0b. Bốn người được chọn theo độ khó đã quan sát trong LOSO bước 0 trên cả 20 người. Việc khóa chỉ hạn chế sử dụng họ trong các thử nghiệm tiếp theo, **không tạo ra tập kiểm chứng độc lập chưa từng được xem**. Trên 16 người phát triển, nhóm so sánh thang hiệu chuẩn chung với oracle có dùng thông tin người kiểm thử.

Theo [bảng đối chiếu](../research/DS1/artifacts/emg_pipeline/step0b/compare/oracle_vs_global_summary.csv), trung bình accuracy của LDA/MLP/SVM tăng 63,21→66,26% (+3,05 pp); 10/16 cải thiện, p=0,193. Mức tăng nằm giữa hai ngưỡng 3,0 và 3,5 pp. **Chưa kết luận đạt G0.** Không dùng oracle để quảng bá hiệu năng thực tế. [Nhật ký chạy](../research/DS1/emg_pipeline/reports/experiments.csv) ghi có thay đổi mã chưa commit tại thời điểm chạy.

**Điều kiện dùng làm kết quả cuối:** tái lập bước 0b từ một commit chứa đầy đủ thay đổi, với cây làm việc sạch, cùng dữ liệu, phân chia và seed; đối chiếu kết quả từng người với E0b-02 và E0b-03. Trước khi hoàn tất, chỉ báo cáo đây là kết quả chẩn đoán sơ bộ.

**Đề xuất:** thống nhất tiêu chí trước khi thử tiếp; ưu tiên kiểm tra lọc theo nguồn và hiệu chuẩn ngắn thực hiện được. Các bước tinh chỉnh, tăng cường dữ liệu và đánh giá cuối trong lộ trình chưa được tính là hoàn thành.

## Chương 6. DS2 — Đổi điều kiện và đánh đổi giữa nhận đúng với phát lệnh sai (5–6 trang)

Nguồn: [báo cáo v1.0–v1.5](../research/DS2/DS2_Research_Summary_v1.0-v1.5.docx), [bảng kết quả và tiêu chí](../research/DS2/DS2_RESEARCH_RESULTS.md), [slide chuyên đề](../research/DS2/DS2_Research_Report.pptx).

### 6.1. Hình 5 — Từ nguồn đến hai tập đánh giá

Vẽ nhánh [v1.1](../research/DS2/v1.1/) → [v1.2](../research/DS2/v1.2/): 2.863 trial RAW → 2.833 liên kết TDMS duy nhất → loại riêng 1 dòng nhãn lực không nhất quán → 2.832 trial, 20 người, 5 lớp. Tổng cách ly 31 dòng; không tự đoán nhãn. S04 thiếu Fist. Nhánh khác điều kiện chỉ dùng 2.088 trial Active ở 18 người, không gồm S02 và S04. Giữ mã F0/F1/F2, không tự gán thấp/vừa/cao.

**Hình 6:** trục 10 s gồm 2 s nghỉ, 6 s trung tâm, 2 s nghỉ. Tô vùng RMS 0,5–1,8 s, sẵn sàng từ 2 s, vùng chấm 2,2–7,8 và 8,2–10 s. Lọc nhân quả 20–400 Hz, 15 đặc trưng, 362 cửa sổ ổn định/trial, tổng 1.025.184. Không ghép các trial để đếm sự kiện.

### 6.2. v1.3–v1.4 — Chuẩn hóa, xác suất tiên nghiệm và cá nhân hóa

- [v1.3](../research/DS2/v1.3/): RMS cố định so với không chuẩn hóa nâng BA năm lớp 36,31→39,87%; Macro-F1 Active khác điều kiện 31,01→35,05%. Đây là hai tập đánh giá khác nhau, không phải bằng chứng nhân quả về lực.
- [v1.4](../research/DS2/v1.4/): lập Bảng 7. Tách 5 fold theo người với 3 fold tách trial trong cùng người. Không gọi phép thử trong người là khác phiên hay học từ vài mẫu.

| Prior LDA | BA khác người (%) | BA trong người (%) | Active→Rest khác người (%) | FWR khác người (%) |
|---|---:|---:|---:|---:|
| A00 theo phân bố train | 39,87 | 64,39 | 40,80 | 6,52 |
| A01 đồng đều | 44,59 | 71,74 | 15,64 | 21,44 |

Giải thích vì sao giảm bỏ sót Active lại làm tăng nhầm Rest. Cửa sổ 250 ms chỉ thêm khoảng 0,60 pp BA trên cùng vùng chấm. Không ứng viên nào trong 18 cấu hình cân bằng/phân loại/thời gian đạt toàn bộ tiêu chí; thử nghiệm độ dài cửa sổ không thuộc 18 cấu hình này.

### 6.3. v1.5 — Thử quy trình chọn cấu hình

[Hồ sơ v1.5](../research/DS2/v1.5/): tại mỗi vòng ngoài, nhóm tổng hợp kết quả của 3 phần kiểm định bên trong cho từng ứng viên. Với 90 ứng viên × 5 vòng ngoài, `metrics/inner_candidates.csv` trong ZIP SUMMARY có 450 cặp `(candidate, outer_fold)` khác nhau. **68/450 cặp đạt cả 7 tiêu chí vòng trong** (`all_pass=True`), tương ứng 22 cấu hình khác nhau. Một cấu hình có thể đạt ở nhiều vòng ngoài. Đây không phải tỷ lệ đạt trên tập kiểm thử ngoài.

Chọn theo Macro-F1, BA, FWR, FER rồi mã ứng viên. Phân biệt **385 lượt fit thực** (100 + 170 + 115) với số cấu hình đánh giá. Đây là nested CV sau khám phá, không phải xác nhận trên nguồn mới.

**Bảng 8. Kết quả vòng ngoài** — trung bình theo người cho các tỷ lệ và FER; cực đại quan sát cho thời lượng. Tách tỷ lệ Active→Rest gộp dùng kiểm tra tiêu chí khỏi trung bình theo người.

| Chỉ số | A00 | Chọn lồng nhau |
|---|---:|---:|
| Accuracy (%) | 51,99 | 52,75 |
| BA (%) | 39,87 | 41,93 |
| Macro-F1 (%) | 37,38 | 39,77 |
| Active→Rest (%) | 40,80 | 29,31 |
| FWR (%) | 6,52 | 12,03 |
| FER/phút | 31,02 | 21,45 |
| Đợt sai dài nhất (s) | 1,72 | 1,72 |

**Chú thích Bảng 8:** FWR 6,52% và 12,03% là trung bình của 20 tỷ lệ riêng từng người, mỗi người có trọng số bằng nhau. FER cũng tính riêng số đợt trên mỗi phút Rest đủ điều kiện của từng người rồi mới lấy trung bình. Không dùng số đếm gộp ở mục 6.4 để tái tạo hai dòng này.

**Quyết định:** quy trình chọn lồng nhau đạt 6/7 tiêu chí trên DS2 đã dùng để khám phá, không xác nhận một mô hình tốt nhất. FWR 12,0347% vượt giới hạn 11,5154% đúng 0,5193 pp. Không nới ngưỡng sau khi xem kết quả. Giữ A00 (RMS cố định, LDA prior thực nghiệm, chọn xác suất lớn nhất, không hậu xử lý) làm tham chiếu.

### 6.4. Hình 7 — Ít đợt hơn nhưng mỗi đợt dài hơn

Vẽ ba cặp cột riêng đơn vị trên **vùng nghỉ đủ điều kiện của DS2**, đếm đợt riêng trong từng trial rồi cộng trên toàn bộ người. Từ A00 sang phương án chọn lồng nhau: số đợt 3.333→2.449; số cửa sổ sai 22.512→39.433; thời lượng trung bình mỗi đợt = số cửa sổ sai × 20 ms / số đợt, tương ứng 135→322 ms.

*Nguồn Hình 7: DS2-v1.5, [phân tích lỗi gộp](../research/DS2/DS2_RESEARCH_RESULTS.md). Không gộp với OZ-W02 vì khác bản ghi, ranh giới trial và vùng nghỉ được chấm.*

**Minh họa sự khác biệt về trọng số:** chia hai số đếm cho 391.212 cửa sổ Rest cho FWR gộp lần lượt 5,75% và 10,08%. Đây là phép tính bổ sung từ số đếm, trong đó người có nhiều cửa sổ nghỉ có trọng số lớn hơn. Không dùng tỷ lệ gộp để xét ngưỡng FWR ở Bảng 8.

Khi xét từng người, BA tăng ở 19/20 người nhưng FWR tăng ở cả 20. Không loại người có FWR cao sau khi xem kết quả.

98,98% cửa sổ sai của phương án mới nằm ở đoạn nghỉ sau Active. Có 49 thay vì 2 trial chạm trần 1,72 s (86 bước × 20 ms). Cực đại không đổi vì khoảng quan sát bị giới hạn; chưa biết nếu tiếp tục ghi thì lỗi kéo dài bao lâu. Đây là lý do đề xuất đoạn nghỉ dài.

### 6.5. Số kênh

CH123 đạt BA/Macro-F1 39,87/37,38%; CH12 đạt 37,90/34,60%. Khoảng ước lượng ghép cặp của chênh lệch BA chứa 0. Giữ ba kênh để khảo sát tiếp, không kết luận ba kênh chắc chắn hơn hai.

## Chương 7. Tổng hợp và giới hạn (2–3 trang)

**Bảng 9. Trả lời câu hỏi nghiên cứu bằng quyết định thiết kế**

| Quan sát | Điều chưa biết | Phép thử đề xuất |
|---|---|---|
| DS1 có chênh lệch lớn khi đổi người; DS2 trong người tốt hơn | Hiệu chuẩn còn hữu ích sau khi tháo và đặt lại cảm biến không? | Cùng người, khác phiên; so mốc chung và hiệu chuẩn nhẹ với cùng ngân sách |
| Ozdemir còn đợt sai dài; DS2 ít đợt hơn nhưng thời gian sai tăng | Người dùng thực nghỉ từ lúc nào? | Ghi cue, tách nghỉ đầu và sau động tác, thêm đoạn nghỉ dài |
| Oracle DS1 thay đổi không đồng đều; W06 không vượt mốc | Sai khác có chỉ do biên độ không? | Tách thử nghiệm chuẩn hóa khỏi thích nghi có nhãn |
| DS2 chưa chứng minh ưu thế 3 kênh | Kênh nào ổn định khi đặt lại? | So tập con kênh trên cùng trial, người và phiên |

**Giới hạn cần nói rõ:** nhãn và cách ghi khác nhau; thiếu phiên độc lập; đã khám phá nhiều cấu hình; kết quả trung bình che khuất người có lỗi nặng; dữ liệu nghỉ theo cue có thể khác trạng thái sinh lý. Không tính điểm trung bình chung ba dataset, không chuyển trọng số 4 kênh sang 3 kênh.

## Chương 8. Raspberry Pi và hệ MyoWare dự kiến (3 trang)

### 8.1. Bảng 10 — Ba tầng bằng chứng triển khai

| Thử nghiệm | Kết quả đã lưu | Không chứng minh |
|---|---|---|
| 1. Phát lại ngoại tuyến — [Ozdemir W01](../research/Ozdemir/weekly_report_01/) | Pi 4 xử lý dữ liệu đã tiền xử lý; 31.996 quyết định, nhãn thô và sau làm mượt khớp bản tham chiếu 100% | Độ khớp giữa hai lần chạy không phải accuracy nhận dạng |
| 2. Đo thời gian tính toán — Ozdemir W01 và [DS1 trên Pi](../research/DS1/artifacts/emg_pipeline/Pi_deployment_result.txt) | Ozdemir: p95 đặc trưng 0,3463 ms, phân loại 0,0767 ms. DS1: SVM fit toàn bộ khoảng 10,25 MB; `predict()` trung bình 7,542 ms, p99 7,881 ms trên vector đặc trưng ngẫu nhiên | Không cộng các p95 để suy ra trễ đầu cuối; hai nguồn dùng đầu vào khác nhau |
| 3. Thu trực tiếp — MyoWare → Arduino → Pi → quyết định | Chưa có phép đo đầy đủ trên toàn chuỗi | Chưa xác nhận hoạt động thời gian thực; thu trên người vẫn NO-GO |

Giải thích hai bản SVM: bản đánh giá có dữ liệu giữ lại; bản fit toàn bộ không có test riêng. Với bản đánh giá, `predict()` trên PC/Pi đạt 89,8388%, còn chọn cực đại `predict_proba` trên PC đạt 89,9409%; khác 149/32.319 cửa sổ. Không quy sai khác quy tắc quyết định cho phần cứng.

### 8.2. Hình 8 — Sơ đồ dự kiến và các điểm cần đo

Vẽ nét đứt cho khâu chưa xác minh: 3 MyoWare 2.0 → shield/Arduino UNO R3 → serial → Raspberry Pi 4 → lưu, xử lý, dự đoán, hiển thị. Phân biệt đường thu dữ liệu với đường xử lý lại từ file. Không điền chân nối, tốc độ lấy mẫu, baud hay chế độ tín hiệu theo dataset công khai.

### 8.3. Điều kiện chuyển giai đoạn

1. **Không gắn người:** kiểm kê, xác minh phiên bản, nguồn, cách ly và chế độ tín hiệu. Đo tốc độ từng kênh, độ lệch giữa kênh, jitter, mất gói, clipping và ổn định ghi. Không giả sử lấy mẫu đồng thời.
2. **Trước pilot:** người có chuyên môn kiểm tra an toàn toàn hệ thống; hoàn tất yêu cầu đạo đức, đồng thuận, quyền rút lui và lưu trữ riêng. Hiện **NO-GO** cho thu trên người. Xem [giao thức dự thảo](EXPERIMENT_PROTOCOL.md).
3. **Nếu được duyệt:** dùng pilot để chốt vị trí, nhãn, lịch nghỉ, tiêu chí loại, chia phiên và ngưỡng trước nghiên cứu chính. Đo trễ theo timestamp từ thu đến xuất quyết định, báo p50/p95/p99, CPU/RAM và mẫu mất. Không dùng pilot làm test cuối.

## Chương 9. Tiến độ và đóng góp hai thành viên (1–2 trang)

Nguồn: [workbook 16 tuần, 23 sheet](../project_management/sEMG_Project_Management_16Week_2Members.xlsx). Trích `START_HERE`, `MASTER_BACKLOG`, `WEEKLY_PLAN`, `W07_EVIDENCE`, `W07_ACTION_PLAN`, `MILESTONES_GATES`. Không coi tuần kế hoạch là ngày hoàn thành thực tế.

### 9.1. Hình 9 — Hai dòng thời gian song song

- **Theo hồ sơ tuần:** W01 baseline và Pi; W02 lỗi kéo dài; W03 lượng dữ liệu; W04 hậu xử lý; W05 phân tầng; W06 hiệu chuẩn; W07 tổng kết DS2, tài liệu và chuẩn bị phần cứng.
- **Theo bằng chứng bổ sung:** DS2 tổng kết 03/12; LR Pass14 ngày 16/12; DS1 bước 0b ngày 20/12. Ghi rõ bảng tuần W06 còn “Planned” dù có bằng chứng W06. Không ép DS1 vào một tuần chưa xác nhận.
- **Kế hoạch:** W08–W16 tô màu riêng; không ghi đã hoàn thành hay nộp bài.

### 9.2. Bảng 11 — Quản lý công việc và phân công viết đề xuất

W07 ghi nhận 8/72 việc Done có bằng chứng (11,11%). Đây là tỷ lệ đầu việc được đánh dấu Done, **không phải phần trăm hoàn thành đồ án**. Đối soát DS1, W06 và LR trước khi đưa bảng chi tiết vào Phụ lục E.

| Vai trò kế hoạch | Giờ kế hoạch 16 tuần | Phân công soạn và kiểm tra đề xuất |
|---|---:|---|
| A – Embedded & Integration | 143,5 | Sơ đồ, Pi, an toàn, tiến độ; kiểm tra lại số liệu thí nghiệm |
| B – Research & ML | 157 | DS1, bảng giao thức và phân tích mô hình; kiểm tra cách diễn giải benchmark |
| Cả hai | Không suy từ kế hoạch | Đối chiếu Ozdemir/DS2 với log, sàng lọc tài liệu độc lập, viết thảo luận và tập phản biện |

Thành viên B phụ trách nguồn DS1 theo bàn giao. Chỉ gán tên A/B sau khi xác nhận; không suy giờ thực tế hay tỷ lệ đóng góp từ kế hoạch.

### 9.3. Rủi ro và nguồn lực

G1 phần cứng, G2 giao thức, G3 baseline trên dữ liệu tự thu, G4 bằng chứng khoa học, G5 demo, G6 nộp bài đều NO-GO theo workbook. Việc có baseline công khai không tự mở G3.

Tồn kho khai báo 30 điện cực. Kịch bản dự toán 12 người × 2 phiên × 3 cảm biến × 3 điện cực × 1,10, làm tròn lên 238, chênh 208 so với tồn kho. Xác minh cách sử dụng và ngân sách trước khi chốt; đây không phải cỡ mẫu đã duyệt hoặc số người đã đo.

## Chương 10. Kết luận và nội dung xin ý kiến GVHD (1–2 trang)

1. **Đã làm:** chuyển từ tổng hợp tài liệu sang ba khảo sát có giao thức riêng, phân tích thất bại, kiểm tra một phần suy luận trên Pi và xây dựng hồ sơ truy nguyên.
2. **Đã quyết định ở mức kỹ thuật:** giữ N00_pp và A00 làm mốc; không thay mốc vì một chỉ số tăng. DS1 có LOSO và chẩn đoán bước 0b, chưa có phương án thích nghi được xác nhận.
3. **Hướng chính đề xuất:** nhận dạng ba kênh khác phiên với hiệu chuẩn nhẹ. Nếu không đủ nguồn lực cho nhiều phiên, thu hẹp sang đánh giá kích hoạt sai và độ trễ, nêu rõ giới hạn suy rộng. Nếu chưa được phép thu, chỉ trình diễn phát lại dữ liệu cho phép và thử bàn không gắn người.
4. **Xin ý kiến:** ưu tiên câu hỏi nào; cách xử lý hai ngưỡng G0; ngân sách điện cực; điều kiện duyệt an toàn và protocol; tiêu chí chấp nhận về FWR, thời lượng lỗi, độ bao phủ và trễ. Chốt trước khi xem tập kiểm thử mới.

**Câu kết gợi ý:** Điều nhóm học được trong học kỳ này là cách phân biệt một bộ phân loại đạt điểm cao trên dữ liệu quen thuộc với một hệ thống có thể phát lệnh đáng tin cậy. Phép thử tiếp theo phải đo được cả lúc hệ thống nên nhận ra cử chỉ và lúc nó cần giữ im lặng.

## Tài liệu tham khảo và phụ lục

- **Tài liệu tham khảo:** dùng một chuẩn thống nhất theo khoa. Ghi bài gốc, phiên bản dữ liệu, DOI hoặc URL và ngày truy cập thực tế. Đối chiếu [bài mô tả DS1/DS2](https://doi.org/10.3390/data10120194) và nguồn Ozdemir v2 trước khi hoàn thiện thư mục. Không dùng lại số thứ tự trích dẫn trên slide cũ nếu chưa khớp tác giả và tiêu đề.
- **Phụ lục A:** bảng ánh xạ nhãn theo từng nguồn, tiêu chí loại trial, khoảng chấm điểm, sơ đồ train/validation/test.
- **Phụ lục B:** cấu hình lọc, đặc trưng, hiệu chuẩn, seed, phiên bản notebook và tiêu chí chọn. Liên kết [sổ hiện vật](../research/ARTIFACT_REGISTRY.md); ghi mã chạy, SHA-256 và hạn chế tái lập.
- **Phụ lục C:** bảng theo người, confusion matrix, phân phối độ dài lỗi, phân biệt chỉ số gộp và trung bình theo người. Không đính kèm bản ghi cá nhân hoặc thông tin nhận diện.
- **Phụ lục D:** log Pi, quy tắc `predict`/xác suất, sơ đồ điểm đo trễ, checklist thử bàn. Đánh dấu mục chưa đo thay vì điền số dự kiến.
- **Phụ lục E:** Gantt, ma trận người thực hiện/người kiểm tra, minh chứng và trạng thái duyệt. **Phụ lục F:** ma trận tìm kiếm, tiêu chí chọn bài, các bất đồng chưa xử lý.

### Phụ lục G — Tra cứu nguồn khi chuyển sang Word hoặc PDF

Trong bản nộp, dùng số tài liệu tham khảo cho bài báo và mã nguồn nội bộ dưới hình/bảng. Giữ liên kết tương đối để biên tập trong repo, nhưng chép các liên kết cố định dưới đây vào phụ lục khi xuất bản. Commit lưu hồ sơ không nhất thiết là phiên bản mã đã chạy.

| Mã | Vị trí sử dụng | Bằng chứng cố định |
|---|---|---|
| LR-14 | Mục 2.2 | [Trạng thái rà soát ngày 16/12](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/blob/2a1d417625f786243bba29df416e7493e35ab392/paper/literature/LR_v2.2/EXIT_REGISTER_14.md) |
| OZ-W02 | Hình 2, mục 4.2 | [Nhật ký W02, S40](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/blob/2a1d417625f786243bba29df416e7493e35ab392/research/Ozdemir/weekly_report_02/RESULTS_LOG.md#L128-L139) |
| DS1-0 | Bảng 6, Hình 3–4 | [Bảng đối chiếu luận điểm và nguồn](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/blob/2a1d417625f786243bba29df416e7493e35ab392/research/DS1/emg_pipeline/reports/CLAIMS_TO_SOURCES.csv) |
| DS1-0b | Mục 5.4 | [Nhật ký E0b-02 và E0b-03](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/blob/2a1d417625f786243bba29df416e7493e35ab392/research/DS1/emg_pipeline/reports/experiments.csv), 20/12/2026, mã cơ sở `1206e17` kèm thay đổi chưa commit |
| DS2-v1.5 | Bảng 8, Hình 7 | [Run DS2_3CH_v1_5_20261203T061755651917Z](https://github.com/YounqThjnk187/sEMG-Hand-Gesture-Recognition/tree/2a1d417625f786243bba29df416e7493e35ab392/research/DS2/v1.5), 03/12/2026, `metrics/per_subject.csv` trong ZIP SUMMARY |

SHA-256 của ZIP SUMMARY DS2-v1.5 trên máy khi biên tập: `65c80fb50d46a0270a3ef06905c900a869d256abf8a4b29934fa2435902d4188`. Đây là mã của tệp ZIP, không phải mã Git LFS pointer hay mã của CSV bên trong.

**Mẫu chú thích:** “Hình 7. Số đợt, số cửa sổ và thời lượng kích hoạt sai trên vùng nghỉ DS2. Nguồn: nhóm dựng lại từ DS2-v1.5, thống kê gộp theo trial, bước 20 ms.” Chỉ dùng chú thích này sau khi dựng hình; ghi rõ nếu hình chỉ minh họa thiết kế.

## Gợi ý rút thành 12 slide trong 12 phút

| Slide | Thời gian | Thông điệp và hình nên dùng |
|---|---:|---|
| 1 | 0:30 | Đặt tình huống: đã thả tay nhưng hệ thống còn báo nắm |
| 2 | 0:50 | Đồ án 1 đề xuất gì, kỳ này kiểm tra gì — Bảng 1 |
| 3 | 0:50 | LR034: nhận đúng trên phần được chấp nhận khác với nhận đúng toàn bộ |
| 4 | 1:00 | Ba nguồn, ba câu hỏi; minh họa chia theo người |
| 5 | 1:10 | S40 ngoại tuyến: 836→54 đợt sai khi nghỉ nhưng đợt dài nhất vẫn hơn 18 s |
| 6 | 1:15 | DS1: RF 91,8% và 66,43% trả lời hai câu hỏi khác nhau |
| 7 | 0:55 | DS1 bước 0b: vì sao hiệu chuẩn không sửa được mọi ca sụp lớp |
| 8 | 1:00 | DS2: sơ đồ chọn 2.832 trial và tác động của prior |
| 9 | 1:25 | DS2: phân biệt số đợt gộp với FWR trung bình theo người; vì sao 6/7 chưa đủ thay A00 |
| 10 | 1:10 | Pi đã đo gì; sơ đồ MyoWare phân biệt phần đã đo và dự kiến |
| 11 | 1:00 | Dòng thời gian hai thành viên, sản phẩm và điểm nghẽn |
| 12 | 0:55 | Hướng khác phiên, phương án dự phòng và nội dung xin duyệt |

**Chuẩn bị phản biện**

- **Vì sao không chọn RF theo điểm 91,8%?** Đó là trial mới ở người đã biết. LOSO thấp hơn và chưa cho thấy RF vượt các mô hình khác có ý nghĩa.
- **Tại sao dùng SVM trên Pi?** Bản DS1 chọn theo CV F1 trên train, không theo accuracy test. Benchmark là bằng chứng về chi phí tính toán, không phải quyết định cuối.
- **Vì sao giữ A00 khi Macro-F1 thấp hơn?** FWR của quy trình mới vượt ngưỡng và tăng trên mọi người. Cần thử lại trên dữ liệu độc lập, không sửa ngưỡng hồi cứu.
- **Có thể demo gì ngay?** Trình bày log, biểu đồ và phát lại dữ liệu đã được phép sử dụng. Không mô tả đó là thu trực tiếp hay cho người đeo thiết bị khi chưa qua kiểm tra.

**Trước khi nộp:** đối chiếu từng hình với mã thí nghiệm, ghi đơn vị và mẫu số, kiểm tra tên học phần/GVHD và phân công, cập nhật trạng thái workbook với hai thành viên, kiểm tra quyền dùng hình và nguồn trích dẫn. Để kết quả âm trong phần chính, không đẩy toàn bộ sang phụ lục.
