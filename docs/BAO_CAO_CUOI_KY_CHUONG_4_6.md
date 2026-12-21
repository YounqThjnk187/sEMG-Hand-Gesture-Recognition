# Nhận dạng cử chỉ bàn tay bằng tín hiệu điện cơ bề mặt

**Báo cáo tiến độ cuối kỳ · Bản khóa nội dung Chương 4–6 sau hiệu chỉnh · 21/12/2026**

[Chương 1–3: phương pháp và định nghĩa chỉ số](BAO_CAO_CUOI_KY_CHUONG_1_3.md) · [Đề cương nền v2.1](DE_CUONG_BAO_CAO_CUOI_KY_v2.1.md)

Các chương này tổng hợp những lần chạy đã lưu. Các phép tính bổ sung từ số đếm được ghi rõ dưới bảng. Ký hiệu pp chỉ điểm phần trăm. Với các đợt dự đoán sai, mỗi bước được quy đổi thành 20 ms theo quy ước ở mục 3.5. Thời lượng này không phải phép đo thời gian hoạt động của cơ hoặc thiết bị.

## Chương 4. Ozdemir — Vì sao kích hoạt sai vẫn kéo dài sau khi làm mượt?

### 4.1. W01 — Thiết lập mốc phân loại

Bản ghi liên tục cho phép quan sát một vấn đề khó thấy trong bảng độ chính xác: sau khi kết thúc một cử chỉ, bộ phân loại có trở về trạng thái nghỉ hay vẫn duy trì dự đoán cũ? Nhóm sử dụng dữ liệu Ozdemir 2022 v2 gồm 40 người, bốn kênh và 640 giây mỗi người. Dữ liệu của S01–S39 được dùng để phát triển phương pháp. S40 không tham gia huấn luyện và chọn mô hình ban đầu [11].

Nhóm giữ cả bốn kênh RAW ở 2.000 Hz, lọc chống chồng phổ trước khi giảm tần số lấy mẫu xuống 1.000 Hz, sau đó áp dụng bộ lọc thông cao 20 Hz và lọc chắn dải hẹp tại 50 Hz. Thang hiệu chuẩn RMS cố định được tính từ đoạn 2–8 giây. Mỗi cửa sổ dài 100 ms, dịch 20 ms, tạo 20 đặc trưng từ MAV, RMS, WL, ZC và SSC trên bốn kênh. Các phép lọc phục vụ dự đoán không sử dụng mẫu tương lai.

Năm lớp mục tiêu là Rest, Flex, Extend, Close và Open. Close tương ứng với Grip; Open được ánh xạ từ Abduction trong nguồn này. Các cử chỉ ngoài phạm vi được xem xét riêng. Việc dùng tên Open không có nghĩa nhãn này tương đương mọi động tác mở bàn tay trong các bộ dữ liệu khác.

Trong kiểm định chéo năm phần theo người ở W01, BA trung bình của LDA, SVM-RBF và HistGB lần lượt là 74,79%, 75,35% và 74,41%. LDA thấp hơn SVM-RBF 0,56 pp. Nhóm chọn LDA theo tiêu chí ưu tiên mô hình đơn giản khi chênh lệch dưới 1 pp so với kết quả cao nhất. Lựa chọn này tạo mốc để khảo sát hậu xử lý; nó không chứng minh LDA vượt trội về độ chính xác.

### 4.2. W02 — Một đợt False Close trên S40

Ở W02, nhóm giữ nguyên bộ phân loại và đối chiếu hai chuỗi dự đoán trên **cùng bản ghi S40**: nhãn trực tiếp từ LDA và nhãn sau làm mượt, kiểm tra độ tin cậy và giữ trạng thái theo cấu hình v9. Đây là đánh giá ngoại tuyến. Sau khi nhóm phân tích lỗi của S40, bản ghi này không còn là phép kiểm chứng độc lập cho những thay đổi xuất phát từ phân tích đó.

**Bảng 6. S40 trước và sau hậu xử lý v9, phân theo vùng chấm**

| Phạm vi | Chỉ số | LDA thô | Sau v9 |
|---|---|---:|---:|
| 22.176 cửa sổ ổn định | Accuracy (%) | 67,69 | 80,09 |
| Cùng tập năm lớp | BA (%) | 86,62 | 73,95 |
| Cửa sổ Rest | Recall Rest (%) | 57,15 | 86,44 |
| Cửa sổ Close | Recall Close (%) | 92,39 | 60,36 |
| Cửa sổ Open | Recall Open (%) | 87,61 | 31,81 |
| 15.656 cửa sổ Rest ổn định | Cửa sổ sai | 6.709 | 2.123 |
| Cùng vùng Rest | FWR (%) | 42,85 | 13,56 |
| Cùng vùng Rest | Số đợt sai | 836 | 54 |
| Cùng vùng Rest | FER/phút | 160,19 | 10,35 |
| Cùng vùng Rest | Thời lượng trung bình mỗi đợt (ms) | 160,50 | 786,30 |
| Cùng vùng Rest | Đợt dài nhất (s) | 18,66 | 18,58 |

*Nguồn: W02-E01 và W02-E02 [12]. FER dùng 15.656 × 0,02 = 313,12 giây nghỉ quy đổi. Đợt sai ngắt khi ra khỏi vùng Rest được chấm hoặc khi các bước không còn liên tiếp.*

Rest chiếm khoảng 70,6% cửa sổ ổn định. Khi recall Rest tăng, số cửa sổ được nhận đúng trong lớp đông nhất tăng đủ để nâng accuracy chung. Ngược lại, BA cho mỗi lớp trọng số bằng nhau nên phản ánh rõ mức giảm recall của Close và Open. Vì vậy, nếu chỉ xem accuracy, người đọc có thể bỏ qua việc hệ thống nhận ra chưa đến một phần ba số cửa sổ Open sau xử lý.

![Nhãn giao thức, LDA thô và sau làm mượt trong đoạn 370–400 giây của S40](figures/oz_w02_s40_timeline.png)

*Hình 2. Diễn biến dự đoán trên S40 từ giây 370 đến 400. Trích nguyên hình W02-E04, Figure 04, [báo cáo tuần 2, trang 19](../research/Ozdemir/weekly_report_02/Weekly_Report_02_Ozdemir_4CH_Failure_Analysis.pdf#page=19). Bảng 6 dùng toàn bộ vùng đủ điều kiện của S40, không chỉ đoạn minh họa.*

Trong khoảng 375,22–393,88 giây, nhãn giao thức là Rest nhưng LDA thô duy trì dự đoán Close. Chuỗi sau xử lý cũng không trở về Rest trong phần lớn khoảng này. Như vậy, ở ca minh họa, lỗi đã có trước bước làm mượt. Chỉ từ nhãn và xác suất dự đoán, nhóm chưa thể xác định nguyên nhân là tín hiệu sinh lý, tiếp xúc điện cực hay sai lệch thời điểm so với hiệu lệnh. Do dữ liệu hiện tại chỉ cung cấp tín hiệu và nhãn theo giao thức, nhóm chưa có phép đo độc lập về thời điểm cơ thực sự trở về trạng thái nghỉ.

Tổng thời lượng sai quy đổi giảm từ 6.709 × 0,02 = 134,18 giây xuống 2.123 × 0,02 = 42,46 giây. Tuy vậy, đợt dài nhất chỉ ngắn hơn 0,08 giây. Thời lượng trung bình mỗi đợt tăng vì số đợt giảm nhanh hơn tổng thời lượng sai. Kết quả này phù hợp với khả năng nhiều đợt ngắn đã biến mất; không thể kết luận từng đợt còn lại đều bị kéo dài bởi bộ làm mượt.

### 4.3. W03 — Tăng số cửa sổ huấn luyện

Từ W03, câu hỏi chuyển từ một bản ghi cụ thể sang tập phát triển S01–S39. Nhóm cố định năm phần chia theo người và thay đổi giới hạn số cửa sổ huấn luyện cho mỗi lớp của mỗi người. Cách làm này khảo sát lượng dữ liệu đưa vào mô hình mà không thay đổi danh sách người dùng để đánh giá.

**Bảng 7. Ảnh hưởng của giới hạn cửa sổ huấn luyện, Ozdemir W03**

| Giới hạn mỗi lớp/người | BA (%) | Macro-F1 (%) | FWR (%) | FER/phút | Đợt dài nhất (s) |
|---:|---:|---:|---:|---:|---:|
| 45 | 74,78 | 63,69 | 36,81 | 117,99 | 29,40 |
| 100 | 74,97 | 63,76 | 36,91 | 120,07 | 29,40 |
| 250 | 75,02 | 63,77 | 36,99 | 120,67 | 29,40 |
| 500 | 75,12 | 63,96 | 36,55 | 121,59 | 29,40 |

*Nguồn: W03-E00 đến W03-E03, bảng `scaling_summary.csv` được ghi trong nhật ký [11]. Chỉ số phân loại và tỷ lệ lỗi được tổng hợp theo người; cột cuối là cực đại quan sát.*

Tăng giới hạn từ 45 lên 500 tương ứng hơn 11 lần nhưng BA chỉ tăng khoảng 0,34 pp. FER không giảm, trong khi thời lượng cực đại không đổi ở cả bốn mức. Nhóm giữ mức 45 cho khảo sát chính và dùng mức 500 để kiểm tra độ nhạy. Thí nghiệm không bao gồm phương án sử dụng tất cả cửa sổ hợp lệ, nên không thể kết luận rằng bổ sung dữ liệu nói chung là vô ích.

### 4.4. W04–W05 — Đánh đổi giữa lọc lỗi và bỏ sót động tác

W04 sử dụng dự đoán ngoài fold: mỗi chuỗi được tạo bởi mô hình không huấn luyện trên người có chuỗi đó. Nhóm khảo sát 50 cấu hình ở giới hạn 45 và chín cấu hình ở giới hạn 500. Bảy trong 50 cấu hình ở mức 45 đạt các điều kiện kỹ thuật của W04. Vì nhóm dùng chính các dự đoán này để chọn cấu hình, kết quả vẫn mang tính phát triển [11, 13].

**Bảng 8. Ba phương án quyết định ở cùng giới hạn 45, W04, S01–S39**

| Phương án | BA (%) | Macro-F1 (%) | FWR (%) | FER/phút | Đợt dài nhất (s) | Trễ khởi phát p95 theo hiệu lệnh (ms) |
|---|---:|---:|---:|---:|---:|---:|
| LDA thô | 74,78 | 63,69 | 36,81 | 117,99 | 29,40 | 1.080 |
| PP7 v9 | 63,08 | 64,06 | 7,97 | 7,55 | 28,40 | 2.840 |
| v11 | 74,98 | 67,51 | 24,64 | 53,35 | 29,38 | 1.809 |

*Nguồn: W04, các dòng `PP0_raw`, `PP7_v9`, `grid_a0.3_t0.5_h1` và bảng thời điểm khởi phát [11, 13]. Trễ theo hiệu lệnh không phải trễ tính toán trên Raspberry Pi.*

PP7 v9 có FER thấp nhất trong ba phương án nhưng BA giảm 11,70 pp so với LDA thô. Với v11, nhóm dùng trung bình động hàm mũ (EMA) có hệ số 0,3, ngưỡng xác suất 0,5 và thời gian giữ một bước. FWR giảm trên cả 39 người so với dự đoán thô. Mặt khác, trễ khởi phát p95 tăng từ 1.080 lên 1.809 ms và đợt dài nhất vẫn là 29,38 giây. Cấu hình này phù hợp làm mốc để nghiên cứu tiếp, chưa đáp ứng mục tiêu xử lý lỗi kéo dài.

W05 kiểm tra một cách khác: trước hết phân biệt Rest với Active, sau đó mới phân loại bốn cử chỉ hoạt động. Với cổng quyết định cứng, nếu tầng đầu gán nhầm một động tác thành Rest, tầng sau không còn cơ hội sửa. BA 83,03% của tầng hai khi đầu vào chỉ gồm các cửa sổ Active thật vì vậy không phải BA toàn hệ thống. Trong 78 phương án phân tầng mới, không phương án nào đạt cả bảy tiêu chí [11].

### 4.5. W06 — Đánh giá sau khi hoàn tất hiệu chuẩn

W06 chỉ chấm các cửa sổ bắt đầu từ mốc 8 giây, sau khi đã quan sát đủ đoạn hiệu chuẩn. Cửa sổ đầu tiên kết thúc tại 8,1 giây. Mỗi người còn 21.776 cửa sổ ổn định, tổng cộng 849.264 cửa sổ trên 39 người. Nhóm sử dụng năm phần ngoài và bốn phần trong để đánh giá quy trình chọn phương án chuẩn hóa.

**Bảng 9. So sánh trên cùng vùng chấm sau hiệu chuẩn, W06, S01–S39**

| Chỉ số | N00_pp: RMS cố định, LDA và v11 | Quy trình chọn lồng nhau |
|---|---:|---:|
| BA (%) | 74,87 | 75,29 |
| Macro-F1 (%) | 67,40 | 67,45 |
| FWR (%) | 25,36 | 25,83 |
| FER/phút | 55,23 | 56,78 |
| Đợt dài nhất (s) | 29,38 | 30,84 |
| Trễ khởi phát p95 theo hiệu lệnh (ms) | 1.764 | 1.769 |

*Nguồn: bảng `N00_pp / Nested selection` của W06 [11]. Các cực đại trong Bảng 8–9 thuộc tập phát triển, không gồm S40. Không ghép với Bảng 6 thành một phép so sánh trước–sau. Ngay giữa W04 và W06, vùng chấm và quy trình chọn cấu hình cũng đã thay đổi.*

Trong 14 cấu hình mới được khảo sát riêng lẻ, không cấu hình nào đạt đồng thời cả bảy tiêu chí. Khi đánh giá toàn bộ quy trình lựa chọn lồng nhau trên các phần kiểm thử vòng ngoài, kết quả tổng hợp đạt 3/7 tiêu chí. Hai kết quả này mô tả hai đối tượng đánh giá khác nhau: cấu hình riêng lẻ và hiệu năng của quy trình lựa chọn. So với N00_pp, BA tăng khoảng 0,42 pp nhưng có thêm 2.761 cửa sổ nghỉ bị nhận nhầm và 308 đợt sai. Nhóm giữ N00_pp làm mốc nghiên cứu.

Một giới hạn tái lập còn tồn tại ở bước tái dựng xác suất: trên S14, sai khác tuyệt đối lớn nhất xấp xỉ 0,0516. Không ghi nhận sai khác nhãn sau hậu xử lý trong đối chiếu đã báo cáo, nhưng việc nhãn trùng nhau không chứng minh xác suất trùng khớp. Vì thế, nhóm không xem N00_pp là phiên bản đã được xác nhận để triển khai.

## Chương 5. DS1 — Phân biệt lần lặp mới với người dùng mới

### 5.1. Từ tín hiệu ba kênh đến mẫu phân loại

DS1 gồm 20 người, mỗi lần lặp chứa 4.500 mẫu trên mỗi kênh ở 1.000 Hz. Sau khi loại sáu lần lặp xung đột nhãn, nhóm giữ 1.994 lần lặp. Quy trình gồm loại thành phần một chiều, lọc chắn dải hẹp tại 50 Hz và lọc thông dải Butterworth 20–450 Hz. Nhóm bỏ 300 mẫu đầu để hạn chế ảnh hưởng của quá độ bộ lọc [7].

Với 4.200 mẫu còn lại, cửa sổ 200 mẫu và bước dịch 50 mẫu tạo ra 1 + (4.200 − 200) / 50 = 81 cửa sổ mỗi lần lặp. Tổng số cửa sổ là 161.514, nhưng số người độc lập vẫn chỉ là 20. Mỗi cửa sổ có 11 đặc trưng trên một kênh, tương ứng 33 thành phần đầu vào.

Thang hiệu chuẩn được xây dựng từ phân vị 95 của RMS cửa sổ theo người và kênh. Khi đánh giá người chưa có dữ liệu hiệu chuẩn, nhóm dùng trung vị thang đo của những người thuộc tập huấn luyện. Do đó, đổi cách chia tập cũng làm thay đổi thông tin hiệu chuẩn sẵn có lúc dự đoán.

### 5.2. Ba cách chia và hai câu hỏi đánh giá

Ở phép chia theo lần lặp, nhóm dùng 1.595 lần lặp huấn luyện và 399 lần lặp kiểm thử. Những người có mặt trong kiểm thử đã có dữ liệu ở tập huấn luyện. Trong phép chia giữ lại bốn người trước đây, kết quả phụ thuộc vào thành phần của một nhóm kiểm thử duy nhất. LOSO khắc phục giới hạn này bằng cách lần lượt giữ lại từng người trong 20 lượt. Mỗi lượt ước lượng lại các phép biến đổi từ phần huấn luyện tương ứng [7, 14].

**Bảng 10. Kết quả trước bỏ phiếu của năm mô hình DS1**

| Mô hình | Accuracy chia theo lần lặp (%) | Accuracy LOSO, trung bình ± độ lệch chuẩn (%) | Macro-F1 LOSO (%) |
|---|---:|---:|---:|
| LDA | 74,21 | 65,22 ± 12,41 | 60,98 |
| kNN | 86,44 | 62,79 ± 12,08 | 60,61 |
| Random Forest | 91,78 | 66,43 ± 10,31 | 62,57 |
| MLP | 89,63 | 64,85 ± 12,40 | 61,55 |
| SVM | 89,94 | 63,69 ± 11,91 | 60,67 |

*Nguồn: `evaluation.models` của báo cáo huấn luyện và `loso_summary.csv` [14]. Cột thứ hai tính trên 32.319 cửa sổ kiểm thử gộp; hai cột LOSO cho 20 người trọng số bằng nhau. Accuracy SVM ở cột thứ hai dùng nhãn có xác suất lớn nhất theo báo cáo đánh giá, không phải phép đo `predict()` trên Pi.*

Random Forest đạt 91,78% khi nhận dạng lần lặp mới của người đã biết và 66,43% khi lấy trung bình LOSO theo người. Chênh lệch này không phải phép đo suy giảm trên cùng tập kiểm thử. Hai giao thức khác nhau về người được quan sát khi huấn luyện, nguồn hiệu chuẩn và cách tổng hợp chỉ số.

Ở phép chia giữ lại bốn người, LDA từng có accuracy cao nhất trong các mô hình được đánh giá. Khi lần lượt kiểm thử cả 20 người, Random Forest có trung bình cao nhất. Tuy nhiên, trong các phép kiểm định Wilcoxon ghép cặp hai phía theo người cho accuracy, giá trị p nhỏ nhất là 0,0759 giữa kNN và Random Forest [14]. Các phép kiểm định mang tính mô tả, chưa điều chỉnh cho nhiều so sánh. Chưa đủ bằng chứng để khẳng định một mô hình vượt trội; cũng không thể coi các mô hình là tương đương.

### 5.3. Phân tích theo người và theo lớp

![Accuracy LOSO theo từng người và năm mô hình DS1](../research/DS1/emg_pipeline/reports/figures/fig_b2_subject_model_heatmap.png)

*Hình 3. Kết quả LOSO theo người và mô hình. Nguồn: DS1 bước 0, hình `fig_b2_subject_model_heatmap.png` [7, 14]. Mỗi người đóng góp một kết quả kiểm thử cho mỗi mô hình.*

Hình 3 cho phép kiểm tra liệu một người có kết quả thấp ở một mô hình hay đồng thời ở nhiều mô hình. Trong phép phân rã phương sai accuracy của nhóm, thành phần theo người chiếm 85,5%, theo mô hình 1,2% và phần dư 13,3%. Các tỷ lệ mô tả bộ dữ liệu cùng cách phân rã hiện tại, không phải tỷ lệ nhân quả hay ước lượng phổ quát về khác biệt sinh lý.

![Ma trận nhầm lẫn của các mô hình trong đánh giá LOSO DS1](../research/DS1/emg_pipeline/reports/figures/fig_e_loso_confusions.png)

*Hình 4. Ma trận nhầm lẫn LOSO trên DS1. Nguồn: DS1 bước 0, hình `fig_e_loso_confusions.png` và các ma trận theo mô hình [7, 14].*

Hướng nhầm nổi bật là Fist → Middle+ring: tùy mô hình, khoảng 36–50% cửa sổ Fist được dự đoán thành Middle+ring. Mẫu số ở đây là số cửa sổ Fist thật, không phải toàn bộ cửa sổ hoặc số lần dự đoán Middle+ring. Ma trận cho thấy hướng nhầm, chưa xác định được nguyên nhân cơ học hoặc sinh lý.

Để phát hiện trường hợp một động tác hầu như không được nhận ra, nhóm đánh dấu hiện tượng “sụp lớp” khi cùng một lớp có recall dưới 0,10 ở ít nhất ba trong năm mô hình của một người. Có 9/20 người thỏa tiêu chí này [7]. Như vậy, ngay cả khi accuracy trung bình của một người không quá thấp, khả năng sử dụng một lệnh cụ thể vẫn có thể rất hạn chế.

### 5.4. Bước 0b — Hiệu chuẩn theo người có khắc phục được lỗi không?

Ngày 20/12/2026, nhóm khóa S8, S16, S17 và S19 cho các thí nghiệm tiếp theo. Nhóm đã dùng độ khó quan sát từ LOSO bước 0 để phân tầng trước khi chọn bốn người này. Vì vậy, đây là biện pháp hạn chế tiếp tục khai thác kết quả của họ, không tạo thành một tập kiểm chứng độc lập chưa từng được xem [15].

Trên 16 người còn lại, nhóm so sánh thang hiệu chuẩn chung lấy từ tập huấn luyện với phương án *oracle* có thông tin của người kiểm thử. Phép so sánh nhằm chẩn đoán vai trò của thang biên độ, không mô phỏng một người dùng mới chưa được hiệu chuẩn. Chỉ số chính `mean3` lấy trung bình accuracy của LDA, MLP và SVM trên từng người rồi mới tổng hợp giữa người.

**Bảng 11. So sánh ghép cặp trên 16 người phát triển, DS1 bước 0b**

| Chỉ số `mean3` | Hiệu chuẩn chung | Oracle | Chênh lệch (pp) | p hai phía |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,21 | 66,26 | +3,05 | 0,193 |
| Macro-F1 (%) | 59,94 | 63,83 | +3,89 | 0,117 |

*Nguồn: `oracle_vs_global_summary.csv`, dòng `mean3` [15]. Chênh lệch được tính trước khi làm tròn. Không so trực tiếp cột hiệu chuẩn chung với LOSO 20 người ở Bảng 10.*

Accuracy tăng ở 10 người và giảm ở sáu người. Mức thay đổi lớn nhất theo hai hướng là +17,13 pp ở S18 và −9,19 pp ở S12. Trong các ca được chẩn đoán, việc thay thang đo không khôi phục được lớp bị sụp ở S11, S20 và S12. Điều này không ủng hộ giả định rằng chỉ cần hiệu chỉnh biên độ là có thể xử lý mọi trường hợp nhận dạng kém.

Mức tăng trung bình 3,05 pp vượt ngưỡng 3,0 pp của G0 nhưng thấp hơn ngưỡng cải tiến 3,5 pp áp dụng cho 16 người. Việc mức tăng trung bình vượt 3,0 pp không đủ để xác nhận G0, vì kết luận còn phụ thuộc các điều kiện đánh giá và khả năng tái lập của lần chạy. Kết quả hiện tại chỉ hỗ trợ nhận định rằng hiệu chuẩn biên độ đáng được khảo sát tiếp, chưa chứng minh hiệu chuẩn theo người giải quyết được vấn đề tổng quát hóa. Nhóm **chưa kết luận đạt G0**. Ngoài ra, nhật ký E0b-02 và E0b-03 ghi nhận mã cơ sở `1206e17` cùng thay đổi chưa commit. Trước khi sử dụng làm kết quả cuối, cần tái lập từ commit chứa đầy đủ thay đổi, cây làm việc sạch và cùng dữ liệu, cách chia, seed. Hiện các số liệu này chỉ là bằng chứng chẩn đoán sơ bộ.

## Chương 6. DS2 — Đánh đổi giữa nhận dạng động tác và kích hoạt sai

### 6.1. v1.0–v1.2 — Xác định dữ liệu đủ điều kiện

Nhóm đối chiếu 2.863 lần lặp RAW với dữ liệu đã xử lý và các bản ghi TDMS. Việc tìm được dạng sóng tương ứng không tự động xác nhận đầy đủ nhãn điều kiện. Có 2.833 liên kết TDMS duy nhất; 30 dòng không ghép được và một dòng có nhãn lực không nhất quán được cách ly. Nhóm không điền lại nhãn theo thứ tự dòng hoặc theo biên độ [8].

```text
2.863 lần lặp RAW
  └─ 2.833 liên kết TDMS duy nhất                 (30 dòng không ghép được)
       └─ 2.832 lần lặp sau kiểm tra nhãn         (1 dòng không nhất quán)
            ├─ Năm lớp: 20 người, 2.832 lần lặp
            └─ Khác điều kiện: 18 người, 2.088 lần lặp Active
```

*Hình 5. Sơ đồ nhóm dựng lại từ đối chiếu nguồn DS2 v1.1–v1.2 [8, 16]. Hai nhánh cuối phục vụ hai phép đánh giá có dữ liệu chồng nhau, không cộng lại thành tổng số lần lặp.*

Ở tập năm lớp, S04 không có mẫu Fist hợp lệ nên BA theo người được tính trên các lớp có dữ liệu thật. Tập khác điều kiện không gồm S02 và S04. Các mã F0, F1, F2 được giữ nguyên; chưa đủ thông tin để diễn giải chúng như một thứ tự từ lực thấp đến lực cao.

Tín hiệu ba kênh được xử lý ở 1.500 Hz bằng bộ lọc thông dải nhân quả 20–400 Hz. Phương án RMS cố định lấy thang hiệu chuẩn từ 0,5–1,8 giây của từng lần ghi. Hệ thống bắt đầu nhận dạng từ mốc 2 giây. Vì vậy, kết quả chỉ áp dụng khi có đoạn nghỉ ban đầu, không đại diện cho trường hợp khởi động giữa động tác.

```text
Mốc (s)       0        0,5      1,8   2    2,2          7,8   8    8,2      10
Giao thức     |------ nghỉ đầu -------|----- trung tâm -------|--- nghỉ cuối ---|
Hiệu chuẩn             [--- RMS ---]
Vùng chấm                                    [276 cửa sổ]           [86 cửa sổ]
```

*Hình 6. Các mốc của một lần ghi DS2, sơ đồ không theo tỷ lệ. Nguồn: quy tắc `geometry` và nhãn cửa sổ trong notebook v1.5 [17]. Vùng trung tâm mang nhãn của lần lặp, có thể là Rest hoặc Active.*

Với cửa sổ 150 mẫu và bước dịch 30 mẫu, mỗi lần lặp có 362 cửa sổ ổn định. Tổng cộng có 1.025.184 cửa sổ, gồm 391.212 Rest và 633.972 Active. Các cửa sổ chuyển tiếp có thể cập nhật trạng thái hậu xử lý nhưng không tham gia tính chỉ số ổn định. Khi đếm đợt sai, những cửa sổ không được chấm ngắt chuỗi; hai lần lặp độc lập không được nối với nhau.

### 6.2. v1.3–v1.4 — Chuẩn hóa, xác suất tiên nghiệm và cá nhân hóa

Trong v1.3, khi dùng nhãn trực tiếp từ bộ phân loại, RMS cố định nâng BA năm lớp từ 36,31% lên 39,87%, đồng thời hạ FWR từ 11,52% xuống 6,52%. FER lại tăng từ 25,63 lên 31,02 đợt/phút. Trên tập khác điều kiện chỉ gồm Active, Macro-F1 trung bình của sáu cặp huấn luyện–kiểm thử khác mã tăng từ 31,01% lên 35,05%. Với cùng mã điều kiện, kết quả của RMS cố định là 39,37%. Đây là hai phép đánh giá khác nhau; không diễn giải chênh lệch như tác động nhân quả của lực [8, 16].

Từ mốc RMS cố định, v1.4 so sánh LDA dùng xác suất tiên nghiệm theo phân bố huấn luyện (A00) và LDA dùng xác suất tiên nghiệm đồng đều (A01). Giao thức khác người dùng năm phần tách theo người. Giao thức trong người dùng ba phần tách theo lần lặp của cùng một người.

**Bảng 12. Kết quả DS2 v1.4 theo cách chia và xác suất tiên nghiệm**

| Giao thức | Phương án | BA (%) | Macro-F1 (%) | Active→Rest (%) | FWR (%) | FER/phút |
|---|---|---:|---:|---:|---:|---:|
| Khác người | A00 | 39,87 | 37,38 | 40,80 | 6,52 | 31,02 |
| Khác người | A01 | 44,59 | 42,67 | 15,64 | 21,44 | 63,62 |
| Trong người | A00 | 64,39 | 66,11 | 26,97 | 6,28 | 30,84 |
| Trong người | A01 | 71,74 | 71,52 | 10,16 | 18,63 | 85,61 |

*Nguồn: DS2 v1.4, bảng so sánh `Independent / Dependent` [8]. Chỉ số tổng hợp theo người. Phép thử trong người không tách theo phiên và không đánh giá thích nghi từ một vài mẫu.*

Ở giao thức khác người, thay A00 bằng A01 làm tỷ lệ bỏ sót Active giảm 25,16 pp nhưng FWR tăng 14,92 pp. Do đó, kết quả BA cao hơn không đủ để chọn A01 cho hệ thống cần hạn chế phát lệnh trong vùng nghỉ. Cũng không nên quy toàn bộ khác biệt cho việc dịch một ngưỡng quyết định, vì thay đổi xác suất tiên nghiệm trong bộ ước lượng LDA có thể ảnh hưởng đến các tham số được học.

Thử nghiệm kéo dài cửa sổ đến 250 ms chỉ tăng khoảng 0,60 pp BA khi so trên cùng các mốc đánh giá. Trong một phép sàng lọc riêng, không cấu hình nào trong 18 phương án cân bằng dữ liệu, phân loại và hậu xử lý đạt toàn bộ tiêu chí. Con số 18 không bao gồm thí nghiệm độ dài cửa sổ [8].

### 6.3. v1.5 — Đánh giá quy trình chọn cấu hình

Trong mỗi vòng ngoài, nhóm đánh giá 90 ứng viên bằng ba phần kiểm định bên trong. Tệp `inner_candidates.csv` có 450 cặp ứng viên–vòng ngoài khác nhau. Số cặp đạt cả bảy tiêu chí bên trong lần lượt là 12, 12, 12, 10 và 22, tổng cộng 68 cặp thuộc 22 cấu hình riêng biệt [17]. Không dùng kết quả vòng ngoài để xếp hạng ứng viên.

Thứ tự ưu tiên khi chọn là Macro-F1, BA, FWR, FER rồi mã ứng viên. Số dòng đánh giá không phải số lần huấn luyện mô hình: các phiên bản v1.3, v1.4 và v1.5 có lần lượt 100, 170 và 115 lượt fit, tổng cộng 385. Các bước đối chiếu nguồn không được tính là lượt fit.

**Bảng 13. DS2 v1.5 trên các phần kiểm thử ngoài, 20 người**

| Chỉ số | A00 | Quy trình chọn lồng nhau |
|---|---:|---:|
| Accuracy (%) | 51,99 | 52,75 |
| BA (%) | 39,87 | 41,93 |
| Macro-F1 (%) | 37,38 | 39,77 |
| Active→Rest trung bình theo người (%) | 40,80 | 29,31 |
| FWR trung bình theo người (%) | 6,52 | 12,03 |
| FER trung bình theo người (đợt/phút) | 31,02 | 21,45 |
| Đợt dài nhất quan sát được (s) | 1,72 | 1,72 |

*Nguồn: `metrics/outer_summary.csv`, hai dòng `baseline` và `selected` [17]. Trừ cực đại ở dòng cuối, mỗi người có trọng số bằng nhau. Điều kiện kỹ thuật về Active→Rest dùng tỷ lệ gộp, khác với dòng Active→Rest trong bảng.*

Các chỉ số FWR ở Bảng 13 là trung bình của tỷ lệ theo từng người; FWR ở Bảng 14 được tính từ tổng số cửa sổ sai chia cho tổng số cửa sổ nghỉ. Vì vậy, hai bảng không sử dụng cùng cách trọng số và không nhất thiết cho cùng giá trị.

![So sánh BA, Macro-F1, FWR và tỷ lệ Active bị nhận nhầm thành Rest trên các phần kiểm thử ngoài](figures/ds2_v15_outer.png)

*Hình 7. Các chỉ số nhận dạng và lỗi ở vòng ngoài. Nguồn: `plots/outer_recognition_reliability.png` trong ZIP SUMMARY v1.5 [17]. Ba cặp cột đầu dùng trung bình theo người; cặp cuối là Active→Rest **gộp** (40,69% và 29,18%), không phải dòng trung bình theo người trong Bảng 13.*

BA tăng ở 19/20 người và Macro-F1 tăng ở 18/20 người. Tỷ lệ Active→Rest giảm ở cả 20 người, nhưng FWR cũng tăng ở cả 20 người. Xu hướng tăng FWR không chỉ đến từ một trường hợp ngoại lệ. Nhóm giữ nguyên toàn bộ người trong đánh giá.

Quy trình chọn lồng nhau đạt **6/7 tiêu chí vòng ngoài**. Giới hạn FWR trung bình theo người là mức của A00 cộng 5 pp, tương ứng 11,5154%. Giá trị quan sát là 12,0347%, vượt 0,5193 pp. Nhóm không nới ngưỡng sau khi xem kết quả. Đây là đánh giá sau khi đã khám phá DS2, không phải xác nhận độc lập trên nguồn dữ liệu mới.

### 6.4. Ít đợt sai hơn nhưng tổng thời lượng sai tăng

Để giải thích vì sao FER giảm trong khi FWR tăng, nhóm xem xét các đợt sai trong từng lần lặp. Trước hết, nhóm đếm các bước dự đoán khác Rest liên tiếp trong vùng Rest hợp lệ. Sau đó, nhóm cộng số đợt và số cửa sổ sai giữa các lần lặp, không nối chuỗi qua vùng không chấm hoặc ranh giới lần ghi.

**Bảng 14. Thống kê gộp trên 391.212 cửa sổ nghỉ của 2.832 lần lặp DS2**

| Đại lượng | A00 | Quy trình chọn lồng nhau |
|---|---:|---:|
| Số cửa sổ nghỉ bị nhận nhầm | 22.512 | 39.433 |
| FWR gộp (%) | 5,75 | 10,08 |
| Số đợt sai | 3.333 | 2.449 |
| Tổng thời lượng sai quy đổi (s) | 450,24 | 788,66 |
| Thời lượng trung bình mỗi đợt (ms) | 135,09 | 322,03 |
| Số lần lặp có đợt sai chạm giới hạn quan sát 1,72 s | 2 | 49 |

*Nguồn: tổng hợp lại từ `metrics/per_trial.csv` và đối chiếu với `metrics/rest_context.csv` [17]. Tổng thời lượng = số cửa sổ sai × 0,02 s. Thời lượng trung bình = tổng thời lượng chia cho tổng số đợt. Đây không phải trung bình của các thời lượng trung bình theo người.*

Phương án mới có ít hơn 884 đợt sai nhưng nhiều hơn 16.921 cửa sổ sai. Tổng thời lượng quy đổi tăng 338,42 giây trên toàn bộ các lần lặp. Vì vậy, số đợt ít hơn không có nghĩa người dùng ít gặp dự đoán sai hơn khi nghỉ. FWR gộp 10,08% cũng không thể dùng thay cho FWR trung bình theo người 12,03% để xét tiêu chí ở mục 6.3.

![FWR gộp trong đoạn nghỉ trung tâm, sau động tác và sau lần lặp nghỉ](figures/ds2_v15_rest_context.png)

*Hình 8. FWR gộp theo bối cảnh nghỉ. Nguồn: `plots/rest_context.png` và `metrics/rest_context.csv` [17]. Mỗi cột dùng số cửa sổ nghỉ của chính bối cảnh đó làm mẫu số.*

Sau một động tác, 39.032 trong 197.542 cửa sổ nghỉ bị nhận nhầm ở phương án mới, tức FWR gộp **19,76%** trong bối cảnh này. Nếu đổi mẫu số thành toàn bộ 39.433 cửa sổ sai, cùng 39.032 cửa sổ trên chiếm **98,98% số lỗi**. Tỷ lệ thứ nhất mô tả nguy cơ nhận nhầm trong đoạn nghỉ sau động tác; tỷ lệ thứ hai xác định nơi tập trung lỗi. Không thể diễn giải 98,98% là tỷ lệ sai của mọi cửa sổ sau động tác.

Đoạn nghỉ ổn định sau động tác chỉ gồm 86 bước. Một đợt sai chiếm cả đoạn có thời lượng quy đổi 86 × 20 ms = 1,72 giây, dù khoảng cách giữa mốc dự đoán đầu và cuối là 1,70 giây. Việc cực đại bằng nhau ở hai phương án che khuất thay đổi từ hai lên 49 lần lặp chạm mức này. Không có quan sát tiếp sau để xác định những đợt đó sẽ kết thúc lúc nào. Cũng chưa thể phân biệt độ trễ thả lỏng thực tế với lỗi phân loại chỉ từ nhãn theo hiệu lệnh.

### 6.5. Đóng góp của số kênh và quyết định giữ mốc

Trong phép so sánh tập con kênh trên cùng giao thức, ba kênh CH123 đạt BA 39,87% và Macro-F1 37,38%. Với CH12, hai giá trị tương ứng là 37,90% và 34,60%. Ước lượng trung bình nghiêng về ba kênh, nhưng khoảng ước lượng mô tả ghép cặp của chênh lệch BA giữa CH12 và CH123 chứa 0 [8, 17]. Kết quả chưa đủ để khẳng định ưu thế của ba kênh, cũng chưa chứng minh hai kênh tương đương.

Nhóm giữ A00 làm tham chiếu nghiên cứu: RMS cố định, LDA với xác suất tiên nghiệm theo dữ liệu huấn luyện và chọn lớp có xác suất lớn nhất, không hậu xử lý. Lý do là quy trình lựa chọn mới chưa đáp ứng điều kiện về kích hoạt sai khi nghỉ, dù nhận dạng động tác tốt hơn. Để kiểm tra lỗi kéo dài trong một nghiên cứu sau, cần ghi đoạn nghỉ đủ dài và phân biệt nghỉ đầu lần ghi với nghỉ sau động tác. Đây là yêu cầu thiết kế rút ra từ DS2, chưa phải kết quả đo trên MyoWare.

## Nguồn bổ sung cho Chương 4–6

Các mã [7] và [8] dùng lại danh mục ở cuối [Chương 1–3](BAO_CAO_CUOI_KY_CHUONG_1_3.md). Các mã sau tiếp nối danh mục đó.

11. Nhóm đồ án. [Ozdemir, nhật ký tích lũy W01–W06, v1.5](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md), 30/11/2026; [báo cáo tổng kết](../research/Ozdemir/weekly_report_06/Ozdemir_Research_Summary_W01-W06.docx).
12. Nhóm đồ án. [Ozdemir W02, nhật ký W02-E01 đến W02-E05](../research/Ozdemir/weekly_report_02/RESULTS_LOG.md), 25/11/2026; [báo cáo phân tích lỗi](../research/Ozdemir/weekly_report_02/Weekly_Report_02_Ozdemir_4CH_Failure_Analysis.pdf), trang 11–19.
13. Nhóm đồ án. [Notebook W04](../research/Ozdemir/weekly_report_04/ozdermir-2022-week-4.ipynb), [W05](../research/Ozdemir/weekly_report_05/ozdemir-2022-week-5-hierarchical-classification.ipynb) và [W06](../research/Ozdemir/weekly_report_06/ozdemir-2022-week-6-calibration-robustness.ipynb).
14. Nhóm đồ án. DS1 bước 0: [báo cáo chia theo lần lặp](../research/DS1/artifacts/emg_pipeline/train_report.json), [tổng hợp LOSO](../research/DS1/artifacts/emg_pipeline/loso/loso_summary.csv), [kiểm định ghép cặp](../research/DS1/artifacts/emg_pipeline/loso/loso_paired_tests.csv), [bảng đối chiếu luận điểm và nguồn](../research/DS1/emg_pipeline/reports/CLAIMS_TO_SOURCES.csv).
15. Nhóm đồ án. DS1 bước 0b: [danh sách khóa](../research/DS1/emg_pipeline/reports/lockbox.json), [nhật ký E0b](../research/DS1/emg_pipeline/reports/experiments.csv), [bảng so sánh hiệu chuẩn](../research/DS1/artifacts/emg_pipeline/step0b/compare/oracle_vs_global_summary.csv) và [phân tích chẩn đoán](../research/DS1/emg_pipeline/reports/diag_low_subjects.md), 20/12/2026.
16. Nhóm đồ án. DS2: hồ sơ đối chiếu nguồn [v1.1](../research/DS2/v1.1/) và [v1.2](../research/DS2/v1.2/); khảo sát chuẩn hóa [v1.3](../research/DS2/v1.3/) và xác suất tiên nghiệm [v1.4](../research/DS2/v1.4/).
17. Nhóm đồ án. DS2, lần chạy `DS2_3CH_v1_5_20261203T061755651917Z`, 03/12/2026: [notebook v1.5](../research/DS2/v1.5/ds2-2025-3ch%20%284%29.ipynb) và [ZIP SUMMARY](../research/DS2/v1.5/DS2_3CH_v1_5_20261203T061755651917Z_SUMMARY.zip). Các bảng sử dụng `metrics/inner_candidates.csv`, `outer_summary.csv`, `outer_guardrails.csv`, `per_subject.csv`, `per_trial.csv`, `rest_context.csv`, `channel_ablation.csv` và `paired_descriptive.csv` trong thư mục `metrics` của lần chạy.
