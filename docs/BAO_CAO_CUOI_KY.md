# Nhận dạng cử chỉ bàn tay bằng tín hiệu điện cơ bề mặt

ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH

TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN

KHOA KỸ THUẬT MÁY TÍNH

**BÁO CÁO TIẾN ĐỘ CUỐI KỲ**

Khảo sát khả năng tổng quát hóa, kích hoạt sai và triển khai trên Raspberry Pi

Dương Quốc Thịnh — 23521498

Trương Quốc Thịnh — 23521516

TP. Hồ Chí Minh, ngày 21 tháng 12 năm 2026

## Tóm tắt

Từ phương án xử lý tín hiệu đề xuất trong Đồ án 1, nhóm khảo sát ba bộ dữ liệu điện cơ bề mặt (sEMG) để xác định những điều kiện cần kiểm tra trước khi chuyển sang hệ thu ba kênh. Mỗi bộ dữ liệu trả lời một câu hỏi riêng; nhóm không xếp hạng các nguồn theo độ chính xác.

Trên DS1, Random Forest nhận đúng 91,78% cửa sổ kiểm thử của người đã biết. Khi lần lượt giữ lại từng người để kiểm thử, độ chính xác trung bình theo người là 66,43%. Trên bản ghi S40 của Ozdemir, hậu xử lý giảm số đợt nhận nhầm khi nghỉ từ 836 xuống 54, nhưng đợt dài nhất vẫn kéo dài 18,58 giây. Trên DS2, quy trình chọn cấu hình lồng nhau giảm số đợt sai trung bình từ 31,02 xuống 21,45 đợt/phút nghỉ, song tỷ lệ cửa sổ nghỉ bị nhận nhầm trung bình theo người tăng từ 6,52% lên 12,03%, vượt giới hạn đã đặt.

Nhóm đã kiểm tra phát lại ngoại tuyến và thời gian tính toán một số khâu trên Raspberry Pi 4, chưa xác nhận toàn bộ hệ thu trực tiếp. Nhóm đề xuất đánh giá hiệu chuẩn nhẹ giữa các phiên sau khi hoàn tất kiểm tra phần cứng và các phê duyệt cần thiết.

**Từ khóa:** sEMG, nhận dạng cử chỉ, tổng quát hóa, kích hoạt sai, Raspberry Pi.

## Abstract

This progress report examines generalization, false activations and deployment constraints for surface electromyography (sEMG) gesture recognition. Three public datasets address distinct questions rather than serving as a common accuracy benchmark.

On DS1, Random Forest classified 91.78% of test windows correctly for known users. Leave-one-subject-out evaluation yielded a mean subject accuracy of 66.43%. On Ozdemir recording S40, postprocessing reduced false activation events from 836 to 54, yet the longest event still lasted 18.58 seconds. On DS2, nested selection reduced the mean false event rate from 31.02 to 21.45 events per minute of rest. However, the mean fraction of rest windows misclassified as active rose from 6.52% to 12.03%, exceeding the predefined limit.

Raspberry Pi 4 tests covered offline replay and component timing, not live end-to-end acquisition. The proposed next step is to evaluate lightweight cross-session calibration after hardware verification and the required safety and ethics approvals.

**Keywords:** sEMG, gesture recognition, generalization, false activation, Raspberry Pi.

## Mục lục

- [Tóm tắt](#tóm-tắt)
- [Abstract](#abstract)
- [Danh mục bảng](#danh-mục-bảng)
- [Danh mục hình](#danh-mục-hình)
- [Danh mục chữ viết tắt](#danh-mục-chữ-viết-tắt)
- [Chương 1. Bài toán và phần kế thừa Đồ án 1](#chương-1-bài-toán-và-phần-kế-thừa-đồ-án-1)
- [Chương 2. Cơ sở lý thuyết và nghiên cứu liên quan](#chương-2-cơ-sở-lý-thuyết-và-nghiên-cứu-liên-quan)
- [Chương 3. Thiết kế khảo sát và nguyên tắc đánh giá](#chương-3-thiết-kế-khảo-sát-và-nguyên-tắc-đánh-giá)
- [Chương 4. Ozdemir — Vì sao kích hoạt sai vẫn kéo dài sau khi làm mượt?](#chương-4-ozdemir--vì-sao-kích-hoạt-sai-vẫn-kéo-dài-sau-khi-làm-mượt)
- [Chương 5. DS1 — Phân biệt lần lặp mới với người dùng mới](#chương-5-ds1--phân-biệt-lần-lặp-mới-với-người-dùng-mới)
- [Chương 6. DS2 — Đánh đổi giữa nhận dạng động tác và kích hoạt sai](#chương-6-ds2--đánh-đổi-giữa-nhận-dạng-động-tác-và-kích-hoạt-sai)
- [Chương 7. Tổng hợp kết quả, thảo luận và giới hạn](#chương-7-tổng-hợp-kết-quả-thảo-luận-và-giới-hạn)
- [Chương 8. Raspberry Pi và hệ MyoWare dự kiến](#chương-8-raspberry-pi-và-hệ-myoware-dự-kiến)
- [Chương 9. Tiến độ thực hiện và tổ chức công việc nhóm](#chương-9-tiến-độ-thực-hiện-và-tổ-chức-công-việc-nhóm)
- [Chương 10. Kết luận và định hướng tiếp theo](#chương-10-kết-luận-và-định-hướng-tiếp-theo)
- [Tài liệu tham khảo](#tài-liệu-tham-khảo)

## Danh mục bảng

- Bảng 1. Đối chiếu nội dung hai học kỳ
- Bảng 2. Đặc trưng biên độ và tổng biến thiên trên một cửa sổ
- Bảng 3. Sáu nghiên cứu liên quan và cách vận dụng vào thiết kế đánh giá
- Bảng 4. Dữ liệu và giao thức được sử dụng trong ba khảo sát
- Bảng 5. Các chỉ số bổ sung cho đánh giá theo cửa sổ
- Bảng 6. S40 trước và sau hậu xử lý v9, phân theo vùng chấm
- Bảng 7. Ảnh hưởng của giới hạn cửa sổ huấn luyện, Ozdemir W03
- Bảng 8. Ba phương án quyết định ở cùng giới hạn 45, W04, S01–S39
- Bảng 9. So sánh trên cùng vùng chấm sau hiệu chuẩn, W06, S01–S39
- Bảng 10. Kết quả trước bỏ phiếu của năm mô hình DS1
- Bảng 11. So sánh ghép cặp trên 16 người phát triển, DS1 bước 0b
- Bảng 12. Kết quả DS2 v1.4 theo cách chia và xác suất tiên nghiệm
- Bảng 13. DS2 v1.5 trên các phần kiểm thử ngoài, 20 người
- Bảng 14. Thống kê gộp trên 391.212 cửa sổ nghỉ của 2.832 lần lặp DS2
- Bảng 15. Khoảng trống bằng chứng và phép thử tiếp theo
- Bảng 16. Ba tầng bằng chứng triển khai và phạm vi kết luận
- Bảng 17. Tổng hợp tiến độ và mức độ bằng chứng
- Bảng 18. Các mốc có thể xác định từ hồ sơ dự án
- Bảng 19. Ma trận trách nhiệm đề xuất cho giai đoạn tiếp theo
- Bảng 20. Kết luận theo trạng thái bằng chứng
- Bảng 21. Kế hoạch chuyển tiếp và điều kiện nghiệm thu

## Danh mục hình

- Hình 1. Tách dữ liệu và đánh giá theo nhóm
- Hình 2. Diễn biến dự đoán trên S40 từ giây 370 đến 400
- Hình 3. Kết quả LOSO theo người và mô hình
- Hình 4. Ma trận nhầm lẫn LOSO trên DS1
- Hình 5. Đối chiếu và chọn dữ liệu DS2
- Hình 6. Các mốc thời gian trong một lần ghi DS2
- Hình 7. Nhận dạng và kích hoạt sai ở vòng ngoài DS2
- Hình 8. FWR gộp theo bối cảnh nghỉ
- Hình 9. Kiến trúc thu nhận và suy luận dự kiến

## Danh mục chữ viết tắt

- **sEMG:** Điện cơ bề mặt
- **ADC:** Bộ chuyển đổi tương tự – số
- **RMS:** Căn trung bình bình phương
- **LDA:** Phân tích phân biệt tuyến tính
- **RF / SVM:** Rừng ngẫu nhiên / máy vectơ hỗ trợ
- **CV / LOSO:** Kiểm định chéo / lần lượt giữ lại một người
- **BA:** Độ chính xác cân bằng
- **Macro-F1:** Trung bình F1 không trọng số giữa các lớp
- **FWR:** Tỷ lệ cửa sổ nghỉ bị dự đoán thành hoạt động
- **FER:** Số đợt kích hoạt sai trên mỗi phút nghỉ đủ điều kiện
- **EMA:** Trung bình động hàm mũ
- **QC:** Kiểm tra chất lượng
- **pp:** Điểm phần trăm
- **p95:** Phân vị thứ 95
- **GVHD:** Giảng viên hướng dẫn

## Chương 1. Bài toán và phần kế thừa Đồ án 1

### 1.1. Từ nhận dạng cử chỉ đến phát lệnh

Giả sử một người nắm tay theo hiệu lệnh rồi thả lỏng. Trong giai đoạn nắm tay, nhiệm vụ của bộ phân loại là phân biệt động tác này với các cử chỉ khác. Khi người dùng thả lỏng, yêu cầu thay đổi: hệ thống cần ngừng phát lệnh. Nếu dự đoán “nắm tay” vẫn được duy trì trong nhiều giây, người dùng có thể phải chờ rất lâu dù phần lớn dự đoán trong toàn bộ bản ghi đều đúng.

Tình huống trên minh họa hai cách đánh giá cùng một chuỗi dự đoán. Cách thứ nhất đếm số cửa sổ được phân loại đúng. Cách thứ hai xem các dự đoán sai xuất hiện vào lúc nào, có liên tiếp hay không và tồn tại trong bao lâu. Một hệ thống sai rải rác và một hệ thống sai liên tục có thể đạt cùng độ chính xác nhưng tạo ra chuỗi lệnh rất khác nhau.

Trong báo cáo này, **kích hoạt sai** là dự đoán một cử chỉ hoạt động trong vùng dữ liệu được gán nhãn nghỉ. Thuật ngữ này mô tả đầu ra thuật toán, không hàm ý rằng một cơ cấu vật lý đã chuyển động. Tương tự, mốc yêu cầu người tham gia thả lỏng là mốc của giao thức ghi dữ liệu, không nhất thiết là thời điểm hoạt động cơ đã trở về mức nghỉ. Sự phân biệt này đặc biệt quan trọng khi phân tích lỗi ngay sau một động tác.

### 1.2. Điểm xuất phát từ Đồ án 1

Đồ án 1 tập trung tổng hợp tài liệu về xử lý tín hiệu điện cơ bề mặt (surface electromyography, sEMG) cho nhận dạng cử chỉ thời gian thực. Nhóm đã xây dựng phương án hệ thống gồm cảm biến ít kênh, các bước lọc và phân đoạn tín hiệu, trích xuất đặc trưng, phân loại và đánh giá khả năng triển khai trên thiết bị nhúng [1, 2]. Các thông số trong phần kết quả dự kiến khi đó là cơ sở lựa chọn phương án thử nghiệm, chưa phải kết quả đo trên hệ thống của nhóm.

Một ví dụ là đề xuất cửa sổ 200 ms chồng lấp 50%. Cấu hình này cho phép dịch cửa sổ sau mỗi 100 ms. Tuy nhiên, nếu người dùng bắt đầu cử chỉ ở giữa một cửa sổ, dữ liệu trong cửa sổ kế tiếp có thể chứa cả trạng thái nghỉ và hoạt động. Nếu hệ thống còn yêu cầu nhiều dự đoán đồng thuận trước khi phát lệnh, thời gian phản hồi sẽ phụ thuộc cả vào chuỗi dự đoán đó. Do vậy, không thể dùng bước dịch 100 ms để cam kết thời gian phản hồi không quá 100 ms.

**Bảng 1. Đối chiếu nội dung hai học kỳ**

| Nội dung | Cơ sở từ Đồ án 1 | Công việc trong học kỳ này | Giới hạn còn lại |
|---|---|---|---|
| Cảm biến | Kiến trúc MyoWare ba kênh | Khảo sát hai nguồn ba kênh và một nguồn bốn kênh; đánh giá tập con kênh trên DS2 | Chưa xác minh vị trí đặt và chất lượng thu của hệ thống dự kiến |
| Xử lý tín hiệu | Lọc và phân đoạn theo thông số từ tài liệu | Triển khai quy trình riêng cho từng nguồn; khảo sát cửa sổ và hiệu chuẩn | Chưa xác định cấu hình phù hợp với chế độ đầu ra của MyoWare |
| Phân loại | Đối sánh các họ mô hình | Đánh giá trên lần lặp mới, người mới và điều kiện ghi khác nhau | Chưa kiểm chứng độc lập sau khi đặt lại điện cực ở phiên mới |
| Phản hồi | Độ chính xác và thời gian suy luận dự kiến | Đo tần suất, thời lượng lỗi và thời gian tính toán một số khâu trên Raspberry Pi 4 | Chưa đo độ trễ từ thu mẫu đến hiển thị quyết định |

*Nguồn: thuyết minh mục B2–B3 và slide 8–18 của Đồ án 1 [1, 2]; hồ sơ thực nghiệm [6–8, 10].*

### 1.3. Mục tiêu và câu hỏi nghiên cứu

Mục tiêu của học kỳ này là xác định những điều kiện cần kiểm tra trước khi chuyển một quy trình nhận dạng sEMG ít kênh từ dữ liệu có sẵn sang thiết bị thực. Nhóm sử dụng bốn câu hỏi để tổng hợp các thí nghiệm đã thực hiện. Đây là cách tổ chức báo cáo hồi cứu, không phải tuyên bố rằng tất cả giả thuyết đã được đăng ký trước khi quan sát dữ liệu.

1. **Đổi người dùng:** Nếu tập kiểm thử chứa người chưa xuất hiện trong tập huấn luyện, kết quả còn tương tự khi chỉ giữ lại một số lần lặp của người đã biết hay không?
2. **Kiểm soát kích hoạt sai:** Khi hậu xử lý làm giảm số đợt dự đoán sai trong vùng nghỉ, tổng thời gian sai và đợt sai dài nhất thay đổi như thế nào?
3. **Hiệu chuẩn và số kênh:** Điều chỉnh thang biên độ theo người có khắc phục được những lớp thường xuyên bị nhận nhầm không? Trên cùng dữ liệu, loại một kênh ảnh hưởng thế nào đến khả năng phân biệt cử chỉ?
4. **Triển khai:** Các phép thử trên Raspberry Pi đã kiểm chứng những khâu nào? Những đại lượng nào phải đo thêm trước khi có thể đánh giá khả năng hoạt động thời gian thực?

### 1.4. Phạm vi và sản phẩm

Ba nguồn dữ liệu phục vụ các mục đích khác nhau. Ozdemir cung cấp chuỗi dài để quan sát sự hình thành và kết thúc của một đợt sai. DS1 cho phép thay đổi cách chia tập mà vẫn giữ nguyên nguồn tín hiệu và tập cử chỉ. DS2 bổ sung các điều kiện ghi khác nhau và khoảng nghỉ sau động tác. Nhóm không xếp hạng ba nguồn theo độ chính xác vì thay đổi nguồn dữ liệu cũng làm thay đổi đồng thời người tham gia, nhãn, cảm biến và cách chấm điểm.

Sản phẩm của giai đoạn này gồm mã và hồ sơ xử lý dữ liệu, bảng kết quả theo giao thức, phân tích trường hợp thất bại, nhật ký thử nghiệm trên Pi và các yêu cầu cho hệ thu tiếp theo. Báo cáo chưa đưa ra kết luận về hiệu quả lâm sàng, an toàn điện hoặc khả năng điều khiển thiết bị trên người. Việc thu trực tiếp phải đáp ứng các điều kiện nêu trong giao thức dự thảo [9].

## Chương 2. Cơ sở lý thuyết và nghiên cứu liên quan

### 2.1. Tín hiệu sEMG và biểu diễn đầu vào

Điện cực đặt trên bề mặt da ghi nhận sự biến thiên điện thế liên quan đến hoạt động của các đơn vị vận động trong vùng thu. Một kênh sEMG có thể chịu ảnh hưởng của nhiều cơ lân cận. Vì thế, nhóm không gán một kênh dữ liệu công khai cho một cơ cụ thể nếu nguồn dữ liệu không xác nhận vị trí đặt điện cực.

Khi người dùng thực hiện cùng một cử chỉ, biên độ và phân bố tín hiệu giữa các kênh có thể thay đổi theo lực co, tư thế, tiếp xúc điện cực và vị trí đặt. Cần phân biệt hai trường hợp. Nếu tín hiệu trên một kênh chủ yếu thay đổi theo một hệ số khuếch đại, chuẩn hóa biên độ có thể làm giảm chênh lệch. Nếu mẫu hoạt động tương đối giữa các kênh cũng thay đổi, đưa biên độ về cùng thang đo chưa chắc khôi phục được ranh giới giữa các lớp. Đây là lý do nhóm tách thí nghiệm hiệu chuẩn khỏi thí nghiệm thay đổi bộ phân loại.

Chế độ đầu ra của cảm biến cũng quyết định thông tin còn lại cho thuật toán. Tín hiệu RAW giữ dạng dao động trước bước chỉnh lưu; RECT biểu diễn tín hiệu sau chỉnh lưu; ENV biểu diễn đường bao biến thiên chậm hơn [18]. Ví dụ, số lần đổi dấu của một tín hiệu quanh mức tham chiếu có thể mang thông tin về dao động của RAW. Sau chỉnh lưu, thông tin dấu ban đầu không còn nguyên vẹn. Do đó, một bộ đặc trưng được xây dựng cho RAW không thể chuyển nguyên trạng sang ENV mà không kiểm tra lại [1, 9].

### 2.2. Từ cửa sổ tín hiệu đến quyết định

Gọi $f_s$ là tần số lấy mẫu theo từng kênh, $N$ là số mẫu trong một cửa sổ và $H$ là số mẫu dịch giữa hai cửa sổ liên tiếp. Độ dài cửa sổ là $N/f_s$ giây, chu kỳ cập nhật là $H/f_s$ giây và tỷ lệ chồng lấp là $1-H/N$ khi $H\leq N$.

Với DS1, một cửa sổ gồm 200 mẫu và dịch 50 mẫu ở 1.000 Hz. Hai cửa sổ kế tiếp dùng chung 150 mẫu, tương đương 75%. Mức chồng lấp này cho phép cập nhật đầu ra thường xuyên hơn so với cửa sổ không chồng lấp. Đồng thời, nếu phân chia ngẫu nhiên các cửa sổ vào tập huấn luyện và kiểm thử, cùng một đoạn tín hiệu có thể hiện diện ở cả hai phía. Đơn vị chia tập vì vậy phải được xác định từ người, phiên hoặc lần lặp trước khi sử dụng các cửa sổ cho học máy.

Với tín hiệu một kênh $x_1,\ldots,x_N$, ba đặc trưng miền thời gian thường dùng trong các khảo sát của nhóm là:

**Bảng 2. Đặc trưng biên độ và tổng biến thiên trên một cửa sổ**

| Đặc trưng | Biểu thức | Thông tin biểu diễn |
|---|---|---|
| Giá trị tuyệt đối trung bình (MAV) | $\frac{1}{N}\sum_i \lvert x_i\rvert$ | Mức biên độ trung bình |
| Căn trung bình bình phương (RMS) | $\sqrt{\frac{1}{N}\sum_i x_i^2}$ | Mức biên độ hiệu dụng, nhạy với mẫu biên độ lớn |
| Độ dài dạng sóng (WL) | $\sum_{i=2}^{N}\lvert x_i-x_{i-1}\rvert$ | Tổng biến thiên giữa các mẫu liên tiếp |

Số lần đổi dấu (ZC) và số lần đổi chiều độ dốc (SSC) bổ sung thông tin về dạng dao động. Khi so sánh các triển khai, cần xem cả mức tham chiếu và ngưỡng chống nhiễu dùng để đếm. Ozdemir và DS2 sử dụng năm đặc trưng trên mỗi kênh, còn DS1 sử dụng 11 đặc trưng mỗi kênh [6–8]. Việc hai nguồn cùng có ba kênh không có nghĩa là mô hình của chúng nhận cùng một dạng đầu vào.

Sau phân loại, hệ thống có thể phát ngay nhãn có xác suất cao nhất, làm mượt xác suất qua thời gian hoặc chờ đủ sự đồng thuận giữa nhiều cửa sổ. Một cơ chế khác là từ chối ra quyết định khi độ tin cậy thấp. **Từ chối** có nghĩa là hệ thống không đủ căn cứ để phát lệnh; **Rest** là một dự đoán cụ thể rằng người dùng đang nghỉ. Gộp hai trường hợp này có thể làm giảm số lệnh sai nhưng đồng thời bỏ sót các động tác thật.

### 2.3. Phạm vi tổng quan tài liệu

Nhóm bắt đầu từ danh mục tài liệu của Đồ án 1, kiểm tra lại nguồn và trích xuất thông tin về số kênh, số người, số phiên, cách chia dữ liệu và định nghĩa chỉ số. Khi một bài báo cáo nhiều mức accuracy, nhóm ghi kèm điều kiện tạo ra từng kết quả thay vì chỉ giữ giá trị cao nhất. Cách làm này đặc biệt cần thiết với các nghiên cứu có cơ chế từ chối hoặc có cả đánh giá ngoại tuyến và trực tuyến.

Ở phiên bản LR v2.2, bảng gốc có 47 hồ sơ ứng viên, 49 dòng luận điểm và 564 dòng đánh giá chất lượng theo tiêu chí. Đây là ba đơn vị kiểm kê khác nhau. Đến Pass14 ngày 16/12/2026, nhóm đã lập ma trận truy vấn, rà soát thêm nguồn và ghi nhận sáu ứng viên truy vết CT09–CT14. Năm nhóm kiểm thử ngoại tuyến của công cụ xuất PubMed đạt yêu cầu, nhưng lần truy cập trực tiếp chưa tạo được bản xuất để sàng lọc [3].

Tại thời điểm báo cáo, nhóm chưa hoàn tất việc xuất dữ liệu từ các cơ sở tìm kiếm, loại trùng, sàng lọc độc lập và thống nhất quyết định giữa hai người rà soát. Chưa có bài nào được chốt đưa vào tập cuối. Phần sau sử dụng một số nguồn đã đối chiếu để giải thích lựa chọn phương pháp, không trình bày chúng như kết quả của một tổng quan hệ thống đã hoàn tất.

### 2.4. Độ tin cậy của lệnh và chi phí của việc từ chối

**Bảng 3. Sáu nghiên cứu liên quan và cách vận dụng vào thiết kế đánh giá**

| Hồ sơ | Phạm vi và giới hạn của kết quả | Cách vận dụng trong đồ án |
|---|---|---|
| LR034 [4] | Ba MyoWare, 13 người, ba phiên; có so sánh cơ chế từ chối và bỏ phiếu | Đọc độ chính xác trên lệnh phát cùng độ bao phủ và độ trễ |
| LR007 [21] | Khi chỉ giữ một phần dự đoán, mức cải thiện phụ thuộc vào tỷ trọng lớp nghỉ | Tách chỉ số trên Active khỏi kết quả chung có Rest |
| LR033 [22] | Đánh giá trực tuyến phân biệt lỗi lúc nghỉ và khi chuyển động | Theo dõi cả kích hoạt sai lẫn bỏ sót cử chỉ |
| LR037 [23] | Nhiệm vụ và mẫu số của phép thử ngoại tuyến và trực tuyến khác nhau | Báo cáo riêng phát lại, thời gian tính toán và thu trực tiếp |
| LR032 [24] | Nhận dạng cử chỉ rời rạc trên người mới, không phải dự đoán liên tục theo cửa sổ | Tách câu hỏi về người mới khỏi câu hỏi về lỗi kéo dài |
| LR047 [25] | Bản thảo tác giả khảo sát chuyển cử chỉ, độ trễ và tính ổn định; còn chờ đối chiếu phiên bản xuất bản | Phân biệt mốc bắt đầu, kết thúc và vùng cử chỉ ổn định |

*Nguồn: ma trận đối chiếu của nhóm [5] và các nguồn ghi trong từng dòng. Đây là các ví dụ phục vụ thiết kế phương pháp, không phải danh sách bài được chọn cuối cùng.*

Shinde và cộng sự [4] so sánh các cơ chế quyết định trên cùng cửa sổ kiểm thử. Theo [Bảng 9, trang 13 của bài gốc](https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2026.1864998/pdf#page=13), cấu hình A dùng Random Forest và phát lệnh cho mọi cửa sổ, đạt tỷ lệ đúng 80,20% với độ trễ trung vị 0,60 s. Cấu hình D thêm lọc theo độ tin cậy và bỏ phiếu theo thời gian, từ chối 18,40% cửa sổ và có độ trễ trung vị 1,95 s.

Ở cấu hình D, **95,00% là tỷ lệ đúng trên các lệnh được chấp nhận**, chỉ bao phủ 81,60% cửa sổ. Không thể coi đây là độ chính xác trên toàn bộ cử chỉ hay toàn bộ thời gian hoạt động. Mức tăng trễ trung vị 1,35 s là chi phí cần cân nhắc khi giao diện yêu cầu phản hồi nhanh.

Từ các kết quả trên, nhóm chọn báo cáo riêng khả năng phân loại, độ bao phủ, lỗi trong vùng nghỉ và thời gian phản hồi. Hướng đánh giá hiệu chuẩn nhẹ giữa các phiên với ba cảm biến vẫn cần được kiểm chứng. Việc sử dụng ba kênh hoặc bỏ phiếu theo thời gian tự nó không đủ để khẳng định tính mới.

## Chương 3. Thiết kế khảo sát và nguyên tắc đánh giá

### 3.1. Vai trò và đơn vị quan sát của từng bộ dữ liệu

Mỗi bộ dữ liệu đặt ra giới hạn riêng đối với câu hỏi có thể trả lời. Với bản ghi liên tục, nhóm có thể theo dõi dự đoán qua nhiều lần chuyển trạng thái. Với các lần lặp tách biệt, nhóm có thể giữ nguyên ranh giới của từng lần lặp khi chia tập nhưng không thể suy ra trạng thái giữa hai lần ghi.

**Bảng 4. Dữ liệu và giao thức được sử dụng trong ba khảo sát**

| Thuộc tính | Ozdemir 2022 v2 [6] | DS1 [7] | DS2 [8] |
|---|---|---|---|
| Quy mô | 40 người; 640 s/người | 20 người; 1.994 lần lặp hợp lệ | 20 người; 2.832 lần lặp hợp lệ |
| Kênh và tần số mỗi kênh | 4 kênh, 2.000 Hz; giảm còn 1.000 Hz sau lọc | 3 kênh, 1.000 Hz | 3 kênh, 1.500 Hz |
| Dạng bản ghi | Chuỗi liên tục | 4,5 s/lần lặp | 10 s/lần lặp, có đoạn nghỉ đầu và cuối |
| Cửa sổ / bước dịch | 100/20 ms | 200/50 ms | 100/20 ms |
| Phép so sánh chính | Dự đoán thô và sau xử lý theo thời gian | Lần lặp mới và người mới | Khác người, trong người và khác điều kiện |

**Ozdemir.** Nhóm dùng S01–S39 để phát triển phương pháp. Bản ghi S40 không tham gia chọn mô hình ban đầu nhưng đã được xem xét trong phân tích lỗi W02. Vì thế, S40 không còn là tập xác nhận mới cho những thay đổi dựa trên phân tích đó. Trong W04, nhóm khảo sát hậu xử lý trên dự đoán ngoài fold của 39 người phát triển. Đến W06, nhóm giới hạn vùng đánh giá sau khi hiệu chuẩn sẵn sàng và áp dụng quy trình lựa chọn lồng nhau. Các cực đại thời lượng ở W04 và W06 được tìm trên toàn bộ tập phát triển tương ứng, không phải trên S40.

**DS1.** Sau khi loại sáu lần lặp có nhãn xung đột, nhóm so sánh phép chia theo lần lặp với phép lần lượt giữ lại một người (leave-one-subject-out, LOSO). Trong phép chia đầu tiên, một người có thể đóng góp các lần lặp khác nhau cho cả tập huấn luyện và kiểm thử. Trong LOSO, toàn bộ dữ liệu của người được kiểm thử được tách khỏi 19 người dùng để huấn luyện. Chỉ số được tính riêng cho từng người rồi mới tổng hợp trên 20 lượt.

**DS2.** Nhóm xử lý riêng tập năm lớp và tập kiểm tra khác điều kiện. Tập năm lớp gồm 2.832 lần lặp sau đối chiếu nguồn. Tập khác điều kiện chỉ gồm 2.088 lần lặp hoạt động của 18 người. Các mã F0, F1 và F2 được giữ như nhãn phân loại vì chưa có cơ sở xác định chắc chắn thứ tự lực. Chênh lệch giữa các mã cho thấy sự thay đổi kết quả giữa điều kiện ghi, không cho phép kết luận quan hệ nhân quả với cường độ lực.

### 3.2. Kiểm soát rò rỉ dữ liệu

Nhóm xác định đơn vị cần giữ riêng theo mục tiêu đánh giá. Nếu mục tiêu là nhận dạng lần lặp mới, mọi cửa sổ thuộc một lần lặp phải ở cùng một phía của phép chia. Nếu mục tiêu là nhận dạng người mới, mọi lần lặp của người đó phải được giữ lại cùng nhau. Đánh giá khác phiên còn đòi hỏi mã phiên thực sự khác nhau; việc tách các lần lặp trong cùng phiên không đáp ứng yêu cầu này.

![Sơ đồ 1](figures/bao_cao_hinh_01.png)

*Hình 1. Sơ đồ nguyên tắc tách dữ liệu khi đánh giá. Nhóm tổng hợp từ các giao thức [6–9]. Đây là sơ đồ phương pháp, không phải sơ đồ thiết bị đã triển khai.*

Các tham số học từ nhiều bản ghi, chẳng hạn trung bình và độ lệch chuẩn để chuẩn hóa đặc trưng, phải được ước lượng từ phần huấn luyện của từng lượt. Cần phân biệt bước này với việc hiệu chuẩn bằng dữ liệu sẵn có trước thời điểm phát lệnh. Chẳng hạn, phương án RMS cố định của DS2 dùng đoạn nghỉ từ 0,5 đến 1,8 giây của chính lần ghi và bắt đầu nhận dạng tại mốc 2 giây. Phương pháp giả định hệ thống quan sát được một khoảng nghỉ trước khi nhận dạng. Kết quả không đại diện cho trường hợp người dùng đang thực hiện cử chỉ khi khởi động hệ thống.

Trong bước 0b của DS1, phương án *oracle* chủ động dùng thông tin của người kiểm thử để chẩn đoán vai trò của thang biên độ. Cách làm này không đáp ứng điều kiện đánh giá một hệ thống chưa biết người dùng. Bốn người được khóa cho các bước tiếp theo cũng đã xuất hiện trong phân tích LOSO trước đó. Hai giới hạn này ngăn việc sử dụng kết quả chẩn đoán như bằng chứng kiểm chứng độc lập.

### 3.3. Chọn cấu hình và đánh giá quy trình lựa chọn

Khi nhiều cấu hình được so sánh trên cùng dữ liệu, kết quả cao nhất có thể phản ánh cả sự phù hợp ngẫu nhiên với dữ liệu đang xét. Để tách bước lựa chọn khỏi bước chấm điểm, nhóm sử dụng kiểm định chéo lồng nhau trong Ozdemir W06 và DS2 v1.5. Vòng trong so sánh các ứng viên trên phần dữ liệu phát triển của lượt hiện tại. Vòng ngoài đánh giá cấu hình đã chọn trên những người được giữ lại khỏi bước lựa chọn của lượt đó.

Trong DS2 v1.5, mỗi ứng viên có một dòng tổng hợp kết quả kiểm định bên trong cho mỗi vòng ngoài. Nếu cùng một ứng viên đạt yêu cầu ở ba vòng ngoài, ứng viên đó đóng góp ba dòng đạt yêu cầu, không phải ba cấu hình khác nhau. Do đó, số dòng đạt tiêu chí vòng trong, số cấu hình riêng biệt và kết quả cuối của quy trình trên vòng ngoài là ba đại lượng khác nhau.

Kiểm định lồng nhau không xóa bỏ lịch sử khám phá dữ liệu trước đó. Nhóm dùng kết quả để xem quy trình lựa chọn có đáp ứng đồng thời các điều kiện kỹ thuật đã đặt ra hay không. Nếu một điều kiện không đạt, nhóm giữ nguyên ngưỡng khi báo cáo và trình bày cả lợi ích lẫn chi phí của phương án mới.

### 3.4. Chỉ số phân loại và cách tổng hợp

Accuracy là tỷ lệ cửa sổ dự đoán đúng trên tổng số cửa sổ được chấm. Khi thời gian nghỉ chiếm tỷ trọng lớn, một bộ phân loại thiên về Rest có thể đạt accuracy cao dù bỏ sót nhiều động tác. Nhóm bổ sung balanced accuracy (BA), tức trung bình recall theo lớp, và Macro-F1, tức trung bình F1 của các lớp. F1 của từng lớp kết hợp precision và recall bằng trung bình điều hòa. Với người không có đủ mọi lớp, báo cáo phải nêu tập lớp được tính. Ví dụ, DS2 thiếu dữ liệu Fist ở S04 nên BA theo người được tính trên các lớp có mẫu thật.

Để tách hai hướng nhầm lẫn, nhóm báo cáo tỷ lệ cửa sổ hoạt động bị dự đoán nghỉ (Active→Rest) và tỷ lệ cửa sổ nghỉ bị dự đoán hoạt động (FWR). Nếu hệ thống có quyền từ chối, báo cáo phải bổ sung tỷ lệ cửa sổ có quyết định và làm rõ cách xử lý các cửa sổ bị từ chối.

Đơn vị tính FWR là **cửa sổ được đánh giá**. Vì các cửa sổ có thể chồng lấp, FWR không nhất thiết bằng tỷ lệ thời gian thực bị dự đoán sai nếu mỗi khoảng tín hiệu chỉ được tính một lần.

Gọi $e_i$ là số cửa sổ nghỉ bị nhận nhầm của người thứ $i$, $r_i$ là số cửa sổ nghỉ đủ điều kiện của người đó và $m$ là số người có $r_i>0$. Hai phép tổng hợp sau trả lời hai câu hỏi khác nhau:

$$
\mathrm{FWR}_{\text{theo người}}=\frac{1}{m}\sum_{i=1}^{m}\frac{e_i}{r_i},
\qquad
\mathrm{FWR}_{\text{gộp}}=\frac{\sum_{i=1}^{m}e_i}{\sum_{i=1}^{m}r_i}.
$$

Phép thứ nhất cho mỗi người một trọng số bằng nhau. Phép thứ hai cho mỗi cửa sổ một trọng số bằng nhau, nên người có nhiều dữ liệu nghỉ đóng góp nhiều hơn. Trong DS2, điều kiện lựa chọn về FWR dùng trung bình theo người. Tỷ lệ gộp hữu ích khi mô tả tổng số cửa sổ sai nhưng không thay thế được chỉ số đã dùng để đặt ngưỡng.

### 3.5. Đánh giá lỗi theo thời gian

Một đợt kích hoạt sai là một dãy dự đoán khác Rest ở các bước liên tiếp trong vùng có nhãn Rest đủ điều kiện. Đợt kết thúc khi dự đoán trở về Rest, khi thiếu một bước dịch, khi ra khỏi vùng được chấm hoặc khi kết thúc lần lặp (trial). Không nối đợt qua vùng không chấm hoặc ranh giới trial, kể cả khi hai phía có cùng nhãn dự đoán.

Theo quy ước [W02-E02](../research/Ozdemir/weekly_report_02/RESULTS_LOG.md) và cách tính trong mã [Ozdemir W04](../research/Ozdemir/weekly_report_04/ozdermir-2022-week-4.ipynb) và [DS2 v1.5](../research/DS2/v1.5/ds2-2025-3ch%20%284%29.ipynb), mỗi quyết định sai đại diện cho một khoảng bằng bước dịch $h$ giây. Với $L$ quyết định sai liên tiếp:

$$
T_{\text{đợt}}=Lh,\qquad t_{\text{cuối}}-t_{\text{đầu}}=(L-1)h.
$$

Đại lượng đầu là thời lượng quy đổi dùng trong báo cáo. Đại lượng sau chỉ là khoảng cách giữa hai dấu thời gian, không tính bước cuối. Chẳng hạn, một quyết định sai đơn lẻ với bước 20 ms được tính là 20 ms dù hai mốc đầu và cuối trùng nhau. Cả hai đại lượng đều không đo trực tiếp thời gian cơ hoạt động hoặc thiết bị chuyển động.

**Bảng 5. Các chỉ số bổ sung cho đánh giá theo cửa sổ**

| Chỉ số | Cách tính | Ý nghĩa |
|---|---|---|
| FWR | Số cửa sổ nghỉ bị nhận nhầm / số cửa sổ nghỉ đủ điều kiện | Tỷ lệ cửa sổ nghỉ đủ điều kiện bị dự đoán thành hoạt động là bao nhiêu? |
| FER/phút | Số đợt sai / số phút nghỉ được chấm | Lỗi bắt đầu thường xuyên đến mức nào? |
| Thời lượng trung bình | Tổng số bước sai × bước dịch / số đợt sai, khi có đợt sai | Một đợt đã xuất hiện thường kéo dài bao lâu? |
| Thời lượng cực đại | Thời lượng lớn nhất quan sát được trong phạm vi báo cáo | Trường hợp kéo dài nhất được ghi nhận là bao lâu? |
| Trễ so với hiệu lệnh | Chênh lệch giữa mốc quyết định theo giao thức và mốc hiệu lệnh | Hệ thống phản ứng khi nào so với lịch hướng dẫn? |

Ví dụ minh họa: với bước dịch 20 ms, mười đợt sai, mỗi đợt một bước, chiếm tổng cộng 200 ms. Một đợt sai kéo dài 30 bước chiếm 600 ms. Trên cùng khoảng nghỉ, phương án thứ hai có ít đợt hơn nhưng tổng thời gian sai gấp ba lần. Đây là ví dụ tính toán, không phải số liệu thực nghiệm.

Độ dài của vùng chấm còn giới hạn thời lượng có thể quan sát. Ở DS2, đoạn nghỉ ổn định sau hiệu lệnh có 86 bước, mỗi bước 20 ms. Khi cả 86 bước đều sai liên tiếp, thời lượng quy đổi trong đoạn là 1,72 giây. Không có dữ liệu tiếp theo để xác định lỗi đã chấm dứt hay chưa. Vì thế, không thể kết luận DS2 kiểm soát lỗi kéo dài tốt hơn Ozdemir chỉ vì cực đại quan sát thấp hơn.

### 3.6. Giới hạn của bằng chứng triển khai

Nhóm phân biệt ba tầng bằng chứng. Thứ nhất, **phát lại ngoại tuyến** kiểm tra liệu cùng đầu vào đã chuẩn bị có cho cùng dự đoán trên máy tính và Raspberry Pi hay không. Thứ hai, **đo thời gian tính toán** xác định chi phí của từng khâu với đầu vào có sẵn. Thứ ba, **thu trực tiếp** đòi hỏi kiểm tra đồng thời việc lấy mẫu, truyền dữ liệu, xử lý, ra quyết định và hiển thị. Hiện nhóm có bằng chứng cho hai tầng đầu [6, 10].

Độ khớp giữa hai thiết bị không đo mức đúng so với nhãn thật. Tương tự, thời gian chạy bộ phân loại không bao gồm thời gian chờ đủ dữ liệu, truyền mẫu hay chờ các dự đoán đồng thuận. Khi đánh giá toàn hệ thống, nhóm cần đo trực tiếp từ mốc tham chiếu đã xác định đến đầu ra cuối cùng, thay vì cộng các phân vị thời gian của từng khâu.

Cách đánh giá trên là cơ sở để đọc ba chương thực nghiệm tiếp theo. Với Ozdemir, trọng tâm là diễn biến của lỗi theo thời gian. Với DS1, trọng tâm là người nào được giữ lại khi kiểm thử. Với DS2, trọng tâm là liệu cải thiện nhận dạng hoạt động có đi kèm mức kích hoạt sai chấp nhận được trong trạng thái nghỉ hay không.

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

![Sơ đồ 5](figures/bao_cao_hinh_05.png)

*Hình 5. Sơ đồ nhóm dựng lại từ đối chiếu nguồn DS2 v1.1–v1.2 [8, 16]. Hai nhánh cuối phục vụ hai phép đánh giá có dữ liệu chồng nhau, không cộng lại thành tổng số lần lặp.*

Ở tập năm lớp, S04 không có mẫu Fist hợp lệ nên BA theo người được tính trên các lớp có dữ liệu thật. Tập khác điều kiện không gồm S02 và S04. Các mã F0, F1, F2 được giữ nguyên; chưa đủ thông tin để diễn giải chúng như một thứ tự từ lực thấp đến lực cao.

Tín hiệu ba kênh được xử lý ở 1.500 Hz bằng bộ lọc thông dải nhân quả 20–400 Hz. Phương án RMS cố định lấy thang hiệu chuẩn từ 0,5–1,8 giây của từng lần ghi. Hệ thống bắt đầu nhận dạng từ mốc 2 giây. Vì vậy, kết quả chỉ áp dụng khi có đoạn nghỉ ban đầu, không đại diện cho trường hợp khởi động giữa động tác.

![Sơ đồ 6](figures/bao_cao_hinh_06.png)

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

Trong phép so sánh tập con kênh trên cùng giao thức, ba kênh CH123 đạt BA 39,87% và Macro-F1 37,38%. Với CH12, hai giá trị tương ứng là 37,90% và 34,60%. Trên 20 người, chênh lệch BA trung bình theo chiều CH12 trừ CH123 là −1,97 pp. Khoảng ước lượng mô tả ghép cặp [−4,33; +0,20] pp chứa 0 (dòng `CH12,BA` trong `metrics/paired_descriptive.csv` [17]). Kết quả chưa đủ để khẳng định ưu thế của ba kênh, cũng chưa chứng minh hai kênh tương đương.

Nhóm giữ A00 làm tham chiếu nghiên cứu: RMS cố định, LDA với xác suất tiên nghiệm theo dữ liệu huấn luyện và chọn lớp có xác suất lớn nhất, không hậu xử lý. Lý do là quy trình lựa chọn mới chưa đáp ứng điều kiện về kích hoạt sai khi nghỉ, dù nhận dạng động tác tốt hơn. Để kiểm tra lỗi kéo dài trong một nghiên cứu sau, cần ghi đoạn nghỉ đủ dài và phân biệt nghỉ đầu lần ghi với nghỉ sau động tác. Đây là yêu cầu thiết kế rút ra từ DS2, chưa phải kết quả đo trên MyoWare.

## Chương 7. Tổng hợp kết quả, thảo luận và giới hạn

Một lệnh có thể được nhận đúng khi người dùng giữ tư thế, nhưng phát quá chậm hoặc tiếp tục xuất hiện sau khi họ đã được yêu cầu thả lỏng. Để đánh giá độ tin cậy của lệnh, cần biết mô hình đã gặp người dùng đó hay chưa, quyết định sai kéo dài bao lâu và phép đo bao gồm những khâu nào của hệ thống.

### 7.1. Tổng hợp ba khảo sát theo câu hỏi nghiên cứu

DS1 làm rõ vai trò của cách chia tập khi đánh giá người mới. Ozdemir cho phép theo dõi lỗi dài trên chuỗi liên tục. DS2 cho thấy tác động của cách ra quyết định lên cả khả năng nhận dạng động tác và hành vi khi nghỉ. Ba khảo sát bổ sung cho nhau nhưng khác nhãn, số kênh và vùng chấm; nhóm không xếp hạng hoặc tính điểm trung bình chung. Bảng 15 liên kết từng phát hiện với phép thử còn thiếu.

### 7.2. Tổng quát hóa giữa người dùng: hiệu năng trên người quen không đại diện cho người mới

Trên DS1, Random Forest nhận đúng 91,78% trong **32.319 cửa sổ thuộc 399 lần lặp kiểm thử** của những người đã xuất hiện trong tập huấn luyện. Khi lần lượt giữ lại toàn bộ dữ liệu của từng người, accuracy LOSO trung bình trên 20 người là 66,43% (độ lệch chuẩn 10,31 pp) [14]. Cả hai kết quả đều tính trước bỏ phiếu. Chênh lệch này phản ánh hai giao thức với cách tổng hợp khác nhau, không phải mức suy giảm đo trên cùng tập kiểm thử.

Ở 9/20 người, ít nhất một lớp có recall dưới 0,10 trong ít nhất ba mô hình [7]. Khi nhiều mô hình cùng bỏ sót một động tác ở cùng một người, chỉ tăng độ phức tạp của bộ phân loại chưa chắc giải quyết được vấn đề. Cần kiểm tra cả khả năng phân biệt của tín hiệu đầu vào và recall từng lớp theo người.

DS2 cho thấy một khoảng cách khác giữa đánh giá trong người và khác người: với A00, BA trong người là 64,39%, trong khi BA khác người là 39,87% [8]. Tuy nhiên, giao thức trong người vẫn chia theo lần lặp của cùng người, không tách phiên đặt lại cảm biến. Do đó, không thể dùng kết quả này để khẳng định hiệu năng sẽ được duy trì sau khi tháo và đặt lại điện cực ở một phiên mới.

Trong bước 0b, thay thang biên độ theo người không khôi phục được lớp bị sụp ở một số trường hợp [15]. Nếu vị trí điện cực làm thay đổi phân bố hoạt động giữa các kênh, việc thay đổi một hệ số trên mỗi kênh có thể không đủ. Đây là giả thuyết cần kiểm tra bằng phép đo lặp lại sau khi đặt lại điện cực, chưa phải nguyên nhân đã xác định.

**Hàm ý:** nghiên cứu tiếp theo cần phân biệt ít nhất ba tình huống: (1) trial mới của người đã biết; (2) người mới trong cùng điều kiện ghi; và (3) phiên mới sau khi tháo, đặt lại cảm biến. Nếu nguồn lực chỉ cho phép đánh giá một tình huống, báo cáo phải giới hạn kết luận đúng với tình huống đó.

### 7.3. Độ tin cậy khi nghỉ: số đợt sai, số cửa sổ sai và thời lượng lỗi đo những khía cạnh khác nhau

Ở Ozdemir S40, hậu xử lý v9 giảm số cửa sổ Rest bị nhận nhầm từ 6.709 xuống 2.123 và giảm FWR từ 42,85% xuống 13,56%. Số đợt sai giảm từ 836 xuống 54. Tuy nhiên, đợt dài nhất gần như không đổi, từ 18,66 xuống 18,58 giây; thời lượng trung bình mỗi đợt tăng từ 160,50 lên 786,30 ms. Điều này cho thấy giảm số lần lỗi không đồng nghĩa loại bỏ được lỗi kéo dài. Các kết quả này thuộc riêng bản ghi S40 ở W02; không ghép chúng với các kết quả W04/W06 trên S01–S39 thành một phép so sánh trước–sau [12].

Ở DS2 v1.5, số đợt sai cũng giảm, từ 3.333 xuống 2.449. Tuy nhiên, số cửa sổ sai lại tăng từ 22.512 lên 39.433 [17]. Với cùng bước dịch 20 ms, tổng thời lượng sai quy đổi vì thế tăng, trái với xu hướng trên S40. Đây là hai nhận xét trong từng giao thức, không phải so sánh trực tiếp độ dài lỗi giữa hai bộ dữ liệu.

Cần phân biệt hai cách tổng hợp FWR ở DS2. Bảng 13 của Chương 6 báo cáo trung bình tỷ lệ FWR của từng người, trong đó mỗi người có trọng số bằng nhau. Bảng 14 báo cáo FWR gộp từ tổng số cửa sổ sai chia cho tổng số cửa sổ nghỉ, do đó người có nhiều cửa sổ nghỉ đóng góp trọng số lớn hơn. Hai giá trị trả lời hai câu hỏi thống kê khác nhau và không nên thay thế cho nhau.

Một điểm quan trọng khác là 1,72 giây trong DS2 là giới hạn quan sát của đoạn nghỉ cuối gồm 86 bước, không phải ước lượng đầy đủ thời lượng sinh lý của một lỗi. Số lần lặp có đợt sai chạm giới hạn này tăng từ 2 lên 49. Vì không có phần dữ liệu nghỉ tiếp theo trong lần ghi, nhóm không biết các đợt đó sẽ kết thúc khi nào. Tương tự, nhãn Rest trong dữ liệu theo giao thức không chứng minh cơ đã hoàn toàn thư giãn. Muốn đo thời gian trở về nghỉ, nghiên cứu cần ghi cue, có đoạn nghỉ đủ dài sau động tác và nếu khả thi bổ sung một phương pháp tham chiếu độc lập.

Vì vậy, báo cáo hệ thống nên giữ đồng thời:
- **FWR:** tỷ lệ cửa sổ nghỉ bị nhận nhầm; không đồng nhất với phần trăm thời gian thực tế mà người dùng bị kích hoạt sai vì các cửa sổ chồng lấp.
- **FER:** tần suất xuất hiện các đợt sai trên thời gian nghỉ đủ điều kiện.
- **Thời lượng đợt:** thời lượng quy đổi theo số bước sai liên tiếp và bước dịch; không phải thời gian hoạt động sinh lý đã đo trực tiếp.
- **Đợt dài nhất và giới hạn quan sát:** cần ghi rõ khi vùng dữ liệu bị cắt ngắn hoặc kết thúc tại ranh giới trial.

### 7.4. Hiệu chuẩn, cá nhân hóa và số kênh: chưa có giải pháp đơn nhất được xác nhận

Chưa có bằng chứng cho thấy chỉ cần chuẩn hóa biên độ là đủ để xử lý khác biệt giữa người. Ở DS1, mức cải thiện trung bình của oracle không đồng đều giữa người và kiểm định ghép cặp chưa cho thấy khác biệt có ý nghĩa ở ngưỡng 0,05 [15]. Ở Ozdemir W06, không cấu hình nào trong 14 cấu hình mới đạt đủ bảy tiêu chí. Khi đánh giá riêng quy trình chọn lồng nhau trên các phần kiểm thử ngoài, kết quả tổng hợp đạt 3/7 tiêu chí. Nhóm giữ N00_pp làm mốc nghiên cứu, chưa xác nhận để triển khai [11].

Ở DS2, RMS cố định cải thiện BA so với phương án không chuẩn hóa [8]. Quy trình chọn lồng nhau v1.5 cải thiện BA và Macro-F1 ở đa số người, song FWR tăng ở cả 20 người. FWR trung bình theo người vượt giới hạn 0,5193 điểm phần trăm. Vì vậy, nhóm giữ A00 làm tham chiếu thay vì chọn cấu hình có điểm nhận dạng cao hơn nhưng chưa đạt điều kiện về kích hoạt sai [17].

Phân tích số kênh trên DS2 cho thấy CH123 có BA/Macro-F1 39,87/37,38%, còn CH12 đạt 37,90/34,60%. Khoảng ước lượng ghép cặp của chênh lệch BA chứa 0. Kết quả hiện tại chưa chứng minh ba kênh tốt hơn hai kênh một cách có ý nghĩa, cũng không chứng minh hai cấu hình tương đương. Việc giữ ba kênh ở giai đoạn tiếp theo là lựa chọn kỹ thuật để tiếp tục khảo sát trên cùng tập trial và giao thức, không phải kết luận về số kênh tối ưu [8, 17].

**Hàm ý:** cần tách ba cách sử dụng dữ liệu. Tham số học từ nhiều bản ghi chỉ được ước lượng trong tập huấn luyện. Khi vận hành, hệ thống có thể dùng đoạn hiệu chuẩn quy định trước và đã quan sát xong trước quyết định đầu tiên, như đoạn nghỉ 0,5–1,8 giây của DS2 [8]. Không được dùng mẫu tương lai, nhãn của vùng kiểm thử hoặc điểm kiểm thử để chọn cấu hình. Oracle của DS1 dùng thêm thông tin người kiểm thử nên chỉ có giá trị chẩn đoán [15]. Khi so sánh khác phiên, phải cố định thời lượng và lượng thông tin được phép dùng để hiệu chuẩn.

### 7.5. Đánh đổi giữa nhận dạng động tác và độ tin cậy phát lệnh

Ở Ozdemir, PP7 v9 giảm FWR và FER nhưng BA giảm và trễ khởi phát p95 tăng [11]. Ở DS2, chuyển từ A00 sang A01 giúp nhận ra nhiều động tác hơn nhưng làm tăng nhầm lẫn khi nghỉ [8]. Một cửa sổ có độ tin cậy thấp có thể nằm giữa hai động tác, không nhất thiết là Rest. Nếu tự động đổi mọi dự đoán không chắc chắn thành Rest, hệ thống có thể che giấu lỗi bỏ sót động tác. Khi cho phép từ chối, cần báo cáo riêng độ bao phủ và recall trên Active [4, 5].

Các kết quả này không có nghĩa phải ưu tiên Rest hơn mọi cử chỉ hoặc ngược lại. Chúng cho thấy ngưỡng chấp nhận phải gắn với cách hệ thống được sử dụng. Với giao diện điều khiển, một lệnh bị bỏ sót có thể gây bất tiện; một lệnh tự kích hoạt khi người dùng không chủ định có thể gây hậu quả khác. Do đó, nhóm cần xác định trước chi phí tương đối của false activation, false rejection, độ trễ và trạng thái không chắc chắn. Không nên chọn cấu hình sau khi xem kết quả chỉ bằng cách tối đa hóa accuracy hoặc BA.

Ở giai đoạn tiếp theo, quyết định mô hình nên dựa trên một bộ tiêu chí đa chiều được khóa trước: Macro-F1/BA và recall từng lớp; FWR, FER và phân bố thời lượng đợt sai; độ trễ khởi phát và thời gian trở về Rest; tỷ lệ mất mẫu; cùng tài nguyên tính toán. Cần báo cáo kết quả theo từng người và từng phiên, bên cạnh chỉ số gộp.

### 7.6. Phạm vi chuyển giao sang Raspberry Pi và MyoWare

Các kết quả ở Chương 4–6 chủ yếu là đánh giá ngoại tuyến trên dữ liệu công khai. Chúng không chứng minh rằng cùng quy trình sẽ hoạt động tương đương với tín hiệu từ ba cảm biến MyoWare, vị trí điện cực của nhóm hoặc đường truyền Arduino–Raspberry Pi. Bằng chứng trên Pi hiện được giới hạn ở phát lại dữ liệu đã có và benchmark tính toán; chưa có phép đo đầy đủ từ thu tín hiệu trực tiếp đến xuất quyết định. Do đó, không sử dụng các kết quả ngoại tuyến để tuyên bố hệ thống MyoWare đã đạt thời gian thực.

Khi chuyển sang phần cứng, nhóm cần giữ riêng ba tầng bằng chứng: (1) phát lại ngoại tuyến để kiểm tra tính nhất quán phần mềm; (2) benchmark tính toán trên Pi với đầu vào và mô hình được mô tả rõ; (3) thu trực tiếp để đo tốc độ lấy mẫu thực, độ lệch giữa kênh, jitter, mất mẫu, clipping, độ trễ đầu cuối và hành vi khi nghỉ. Chỉ tầng thứ ba mới trực tiếp kiểm tra toàn chuỗi cảm biến–vi điều khiển–Pi. Việc thử trên người vẫn phụ thuộc kiểm tra an toàn, quy trình đạo đức và phê duyệt tương ứng; không suy ra quyền đo người từ việc thiết bị đã được nhận.

### 7.7. Giới hạn chung và bài học phương pháp

Các giới hạn cần được giữ rõ khi diễn giải kết quả:

1. **Khác biệt giữa bộ dữ liệu:** số kênh, tần số lấy mẫu, vị trí điện cực, lớp cử chỉ, nhãn, độ dài trial và vùng chấm khác nhau. Không tính điểm trung bình chung hoặc so sánh thứ hạng trực tiếp giữa ba nguồn.
2. **Nhãn theo giao thức:** nhãn Rest/Active phản ánh thiết kế ghi và cue, không phải phép đo trực tiếp trạng thái cơ. Sai khác thời điểm giữa cue và đáp ứng sinh lý có thể ảnh hưởng cách đếm lỗi.
3. **Thiếu phiên độc lập:** các phép chia trong người chưa mô phỏng đầy đủ việc tháo và đặt lại điện cực ở phiên mới. Kết quả cross-subject cũng không thay thế đánh giá cross-session.
4. **Khám phá nhiều cấu hình:** một số cấu hình được chọn sau quá trình thử nghiệm trên chính nguồn dữ liệu đang báo cáo. Nested CV giảm rò rỉ trong lựa chọn nội bộ nhưng không biến dữ liệu đã dùng để khám phá thành xác nhận độc lập trên nguồn mới.
5. **Độ không đồng đều giữa cá nhân:** chỉ số trung bình có thể che khuất người hoặc lớp có hiệu năng thấp. Cần công bố phân bố và kết quả theo người, không chỉ một con số tổng hợp.
6. **Giới hạn quan sát và tái lập:** một số đợt sai bị cắt bởi ranh giới vùng chấm; DS1 bước 0b còn yêu cầu tái lập từ commit sạch; W06 còn sai khác trong tái dựng xác suất. Những điểm này giới hạn mức độ chắc chắn của kết luận.

Bài học phương pháp quan trọng nhất là phải xác định trước đơn vị đánh giá, vùng chấm, cách trọng số, tiêu chí chọn và ngưỡng chấp nhận. Mọi thay đổi về mô hình hoặc hậu xử lý cần được đánh giá trên dữ liệu không tham gia lựa chọn; mọi phép đo triển khai phải có timestamp và log riêng. Cần giữ ranh giới giữa nhãn theo giao thức, suy luận thuật toán và trạng thái sinh lý thực tế.

**Bảng 15. Khoảng trống bằng chứng và phép thử tiếp theo**

| Quan sát từ kết quả hiện tại | Câu hỏi còn bỏ ngỏ | Phép thử cần thực hiện |
|---|---|---|
| DS1 có chênh lệch lớn giữa trial-split và LOSO; DS2 trong người tốt hơn khác người. | Hiệu chuẩn còn hữu ích sau khi tháo và đặt lại cảm biến không? | Cùng người, khác phiên; so sánh mốc chung với hiệu chuẩn nhẹ bằng cùng ngân sách và cùng protocol. |
| Ozdemir còn đợt sai dài; DS2 có nhiều đợt chạm giới hạn quan sát sau động tác. | Người dùng thực sự trở về nghỉ vào thời điểm nào? | Ghi cue và timestamp; tách nghỉ đầu với nghỉ sau động tác; kéo dài đoạn nghỉ và xác định phương pháp tham chiếu phù hợp. |
| Oracle DS1 thay đổi không đồng đều; W06 không vượt mốc trên toàn bộ tiêu chí. | Sai khác có chủ yếu do biên độ hay còn do hình thái tín hiệu và vị trí cảm biến? | Tách thử nghiệm chuẩn hóa biên độ khỏi thích nghi có nhãn; kiểm soát vị trí và phiên. |
| DS2 chưa chứng minh ưu thế của ba kênh. | Kênh nào ổn định khi đặt lại cảm biến? | Ablation 1/2/3 kênh trên cùng trial, người, phiên và quy trình chia tập; báo cáo bất định. |
| Pi mới có bằng chứng phát lại và benchmark tính toán. | Toàn chuỗi MyoWare–Arduino–Pi có thu ổn định và đáp ứng thời gian thực không? | Bench test không gắn người trước; đo sampling rate, jitter, mất mẫu, clipping, latency và tài nguyên; chỉ pilot trên người sau khi được duyệt. |

Từ các kết quả hiện có, nhóm chưa có cơ sở để tuyên bố đã tìm được một mô hình tối ưu cho mọi người dùng hoặc một hệ thống sẵn sàng triển khai. Đóng góp hiện tại là xây dựng được các giao thức đánh giá riêng, nhận diện những đánh đổi bị che khuất khi chỉ xem accuracy, và xác định các phép đo cần có để chuyển từ dữ liệu công khai sang hệ thống phần cứng. Đây là cơ sở để triển khai kiểm tra bàn và thiết kế pilot có kiểm soát, không phải bằng chứng thay thế cho các bước đó.

## Chương 8. Raspberry Pi và hệ MyoWare dự kiến

Nhóm đã phát lại dữ liệu có sẵn và đo thời gian tính toán của một số thành phần trên Raspberry Pi [10–12]. Hai phép thử này chưa kiểm chứng được toàn bộ đường thu trực tiếp từ MyoWare qua Arduino đến Pi. Theo khai báo nội bộ, nhóm đã tiếp nhận các thiết bị dự kiến. Hồ sơ quản lý ghi nhận số lượng nhưng chưa có nhật ký thử bàn xác minh hoạt động của hệ thu tích hợp [19].

### 8.1. Kiến trúc hệ thống mục tiêu

Kiến trúc đề xuất gồm ba cảm biến MyoWare 2.0, Arduino UNO R3 và shield tương ứng, đường truyền nối tiếp đến Raspberry Pi 4 Model B 8 GB, sau đó là các khối ghi dữ liệu, kiểm tra chất lượng, tiền xử lý, suy luận và hiển thị quyết định [18–20]. Đây chưa phải sơ đồ đấu nối đã được phê duyệt.

![Sơ đồ 9](figures/bao_cao_hinh_09.png)

*Hình 9. Kiến trúc thu nhận và suy luận dự kiến.*

Sơ đồ thể hiện luồng chức năng, không xác nhận pinout, nguồn cấp, cách ly, chế độ tín hiệu, tốc độ lấy mẫu, baud rate hoặc việc ba kênh được lấy mẫu đồng thời. Các thông số này phải được xác minh bằng tài liệu đúng revision và bench test trước khi kết nối cảm biến với người.

Ba loại dữ liệu cần được giữ tách biệt trong phần mềm:

1. **Dữ liệu phát lại:** tín hiệu hoặc đặc trưng đã lưu từ bộ dữ liệu công khai, dùng để kiểm tra tính nhất quán của pipeline.
2. **Dữ liệu bench:** tín hiệu điện hoặc dữ liệu giả lập/đầu vào kiểm thử không lấy từ cơ thể người, dùng để kiểm tra giao tiếp, parser, timestamp, mất mẫu và độ ổn định.
3. **Dữ liệu sinh học thu trực tiếp:** chỉ được ghi khi hệ thống đã qua kiểm tra an toàn và các phê duyệt cần thiết. Dữ liệu này phải có manifest, mã phiên và quy trình đồng thuận phù hợp.

Không trộn ba loại dữ liệu trên trong cùng một bảng kết quả mà không ghi rõ nguồn và điều kiện thu.

### 8.2. Bằng chứng triển khai hiện có

**Bảng 16. Ba tầng bằng chứng triển khai và phạm vi kết luận**

| Tầng kiểm tra | Bằng chứng hiện có | Có thể kết luận | Không thể kết luận |
|---|---|---|---|
| Phát lại ngoại tuyến trên Pi | Ozdemir W01 và lần lặp W02: mỗi lần phát lại đầy đủ có 31.996 quyết định; nhãn thô và nhãn sau làm mượt đều khớp bản tham chiếu [12] | Tái tạo được đầu ra tham chiếu với đầu vào đã tiền xử lý | Không phải accuracy nhận dạng hoặc kiểm chứng thu trực tiếp |
| Đo thời gian tính toán | Ozdemir, p95 trích đặc trưng và phân loại: W01 lần lượt 0,3463 và 0,0767 ms; W02 lần lượt 0,3571 và 0,0796 ms [12]. DS1: SVM huấn luyện trên toàn bộ dữ liệu, khoảng 10,25 MB; `predict()` trung bình 7,542 ms, p99 7,881 ms trên vector đặc trưng ngẫu nhiên [10] | Có số đo từng thành phần trên Pi theo từng cấu hình | Không cộng các p95 riêng lẻ để suy ra độ trễ đầu cuối |
| Thu trực tiếp MyoWare → Arduino → Pi | Chưa có log bench hoặc log thu trực tiếp được xác minh trong hồ sơ hiện tại | Chỉ có thể mô tả đây là kiến trúc và kế hoạch kiểm chứng | Chưa xác nhận sampling rate, độ lệch kênh, jitter, mất mẫu, clipping, latency, độ ổn định hoặc hiệu năng nhận dạng trên tín hiệu của nhóm |

Kết quả replay 100% ở Ozdemir là độ khớp giữa đầu ra tái tạo và bản tham chiếu trên dữ liệu đã tiền xử lý. Nó không có nghĩa mô hình phân loại đúng 100% cử chỉ. Tương tự, benchmark `predict()` của DS1 đo thời gian xử lý vector đặc trưng; nó không bao gồm thời gian chờ đủ cửa sổ, lấy mẫu, truyền serial, lọc, trích xuất đặc trưng, hậu xử lý và cập nhật giao diện.

Với **bản SVM đánh giá** của DS1, `predict()` trên PC và Pi cho accuracy 89,8388%. Trên cùng 32.319 cửa sổ, chọn lớp có xác suất lớn nhất từ `predict_proba` trên PC cho accuracy 89,9409%. Hai quy tắc cho nhãn khác nhau ở 149 cửa sổ [7, 10, 14]. Không quy chênh lệch này cho phần cứng Pi. Bản SVM huấn luyện lại trên toàn bộ dữ liệu để đo kích thước và thời gian tính toán không còn tập kiểm thử độc lập.

### 8.3. Các bước kiểm chứng phần cứng và phần mềm thu nhận

H0–H4 dưới đây là các bước kiểm tra kỹ thuật **đề xuất** cho hệ thu tích hợp, không thay thế sáu mốc nghiệm thu G1–G6 của dự án (mục 9.4). Trước khi thử bàn cần kiểm kê thiết bị, đối chiếu tài liệu và rà soát cấu hình. Chưa được thu tín hiệu trên người [9, 18–20].

#### H0 — Kiểm kê và xác minh tài liệu

- Ghi model, revision, số lượng, tình trạng vật lý và mã nhận dạng của từng thiết bị.
- Đối chiếu datasheet và hướng dẫn chính thức đúng phiên bản cho MyoWare 2.0, shield, Link Shield, Arduino UNO R3 và Raspberry Pi 4.
- Xác định rõ đường cấp nguồn, ground, mức điện áp, đầu ra tín hiệu, chế độ RAW/RECT/ENV, giới hạn đầu vào ADC và mọi yêu cầu cách ly.
- Lập sơ đồ kết nối được người có chuyên môn kiểm tra. Không suy ra pinout hoặc cách đấu từ hình minh họa không đúng revision.

#### H1 — Thử bàn không gắn người

Chỉ tiến hành sau khi hoàn tất kiểm tra tài liệu và đánh giá cấu hình bench. Bắt đầu với một kênh và một đường tín hiệu đã xác minh; sau đó mới mở rộng sang nhiều kênh. Ghi lại nguồn cấp, thiết bị đo, điều kiện thử, firmware, mã nguồn và kết quả.

Các phép đo tối thiểu gồm:
- Tốc độ mẫu thực tế từng kênh và độ ổn định theo thời gian.
- Thứ tự kênh, độ lệch thời gian giữa kênh và cách đóng gói frame.
- Throughput serial, baud rate thực tế, jitter, sequence gap, frame lỗi và dropped samples.
- Dải ADC, clipping/saturation, nhiễu nền, drift và hành vi khi đầu vào thay đổi.
- Khả năng phục hồi sau khi ngắt/kết nối lại, lỗi parser và buffer overflow.
- Tính toàn vẹn file ghi, timestamp, manifest và checksum.

Không giả định ba kênh được lấy mẫu đồng thời chỉ vì chúng được đọc trong cùng một vòng lặp. Nếu lấy tuần tự, cần đo và báo cáo skew.

#### H2 — Phần mềm thu nhận và kiểm thử dữ liệu

Logger cần lưu dữ liệu gốc trước mọi bước lọc hoặc chuẩn hóa. Schema ứng viên được mô tả trong `EXPERIMENT_PROTOCOL.md` gồm `sample_seq`, timestamp thiết bị/host và giá trị ADC từng kênh. Khi timestamp thiết bị không khả dụng, phải ghi rõ loại clock và giới hạn của timestamp host. Parser phải phát hiện frame thiếu, sai checksum nếu có, sequence reset/wrap, dữ liệu ngoài dải và khoảng mất mẫu.

Mỗi phiên ghi cần có manifest chứa mã người/phiên/trial giả danh, nhãn, sensor mode, sampling rate đo được, vị trí cảm biến, firmware commit, protocol version và quality flags. Thông tin nhận diện trực tiếp, nếu cần lưu theo quy định, phải tách khỏi dữ liệu nghiên cứu.

#### H3 — Rà soát an toàn, đạo đức và đo thử

`EXPERIMENT_PROTOCOL.md` hiện là bản dự thảo, chưa phải protocol đo người đã phê duyệt. Trước pilot cần xác định yêu cầu của nhà trường/hội đồng có thẩm quyền, đồng thuận tự nguyện, quyền rút lui, quy trình bảo mật và người review an toàn. Cần kiểm tra toàn bộ cấu hình gồm sensor, shield, Arduino, USB, máy tính, nguồn và đường nối đất; không mặc định nguồn USB hoặc pin tự động bảo đảm an toàn.

Chỉ sau khi các điều kiện áp dụng được đáp ứng mới xem xét pilot. Pilot dùng để đánh giá khả năng phân biệt cử chỉ, vị trí điện cực, fatigue, chất lượng tín hiệu và tiêu chí QC; không dùng làm tập kiểm thử cuối. Sau pilot phải review sai lệch và khóa gesture set, thời lượng, số phiên/lần lặp, tiêu chí loại và split trước main study.

#### H4 — Thu dữ liệu chính và kiểm chứng suy luận

Sau khi protocol được duyệt và khóa, nhóm mới thu dữ liệu chính. Chia train/validation/test theo trial, session hoặc subject trước khi windowing tùy câu hỏi nghiên cứu; không để các cửa sổ chồng lấp từ cùng trial đi qua nhiều split. Scaler, feature selection và tuning chỉ fit trong training folds.

Đánh giá trên Pi cần đo riêng:
- Acquisition throughput và dropped samples.
- Processing latency theo từng khâu.
- End-to-end latency từ mốc tham chiếu được định nghĩa trước đến quyết định đầu ra.
- p50, p95, p99, CPU, RAM, buffer backlog và thời gian phục hồi.
- Macro-F1, balanced accuracy, recall từng lớp, confusion matrix, FWR, FER và phân bố thời lượng đợt sai trên tập đánh giá khóa.

Không cộng các percentile của từng khâu để suy ra percentile end-to-end; cần đo trực tiếp toàn chuỗi bằng timestamp nhất quán.

### 8.4. Trạng thái hiện tại và điều kiện chuyển giai đoạn

Danh mục `HARDWARE_BOM` ghi nhận số lượng do nhóm khai báo; mục W07-HW-01 vẫn chờ bằng chứng kiểm kê và xác minh [19]. Vì vậy, **chưa xác minh hoạt động, khả năng tương thích và an toàn của hệ thu tích hợp**. Việc thiếu nhật ký không đủ để kết luận từng thiết bị chưa từng được cấp nguồn. Chưa có cơ sở đánh dấu H0–H4 đã đạt.

Việc chuyển sang thu người chỉ được xem xét khi có đủ: tài liệu đúng revision, sơ đồ và review an toàn, bench log đạt tiêu chí đã chốt, logger/parser được kiểm thử, protocol và yêu cầu đạo đức được đáp ứng, cùng người chịu trách nhiệm review. Nếu một điều kiện chưa đạt, nhóm phải dừng ở bench hoặc sửa thiết kế; không bỏ qua gate để kịp lịch.

### 8.5. Kết luận chương

Các kết quả replay và benchmark cho thấy Raspberry Pi 4 có thể thực hiện một số tác vụ xử lý và suy luận ngoại tuyến trong những cấu hình đã đo. Tuy nhiên, bằng chứng này chưa xác nhận hệ thống MyoWare–Arduino–Pi hoạt động thời gian thực. Bước tiếp theo có giá trị cao nhất không phải tiếp tục tối ưu mô hình trên dữ liệu công khai, mà là xác minh an toàn, đo đặc tính acquisition và tạo được một luồng dữ liệu có timestamp/manifest đáng tin cậy. Chỉ sau đó mới có thể đánh giá công bằng mô hình trên tín hiệu thực tế của nhóm.

## Chương 9. Tiến độ thực hiện và tổ chức công việc nhóm

Chương này mô tả tiến độ dựa trên bằng chứng có thể truy nguyên, phân biệt công việc đã thực hiện với kế hoạch chưa hoàn thành. Nhóm gồm hai thành viên. Các tài liệu quản lý hiện có xác định vai trò A/B ở mức phân công đề xuất, nhưng chưa đủ bằng chứng để quy đổi toàn bộ công việc thành giờ thực tế hoặc tỷ lệ đóng góp cá nhân. Vì vậy, chương không tự gán tên thành viên vào từng hạng mục khi chưa có nhật ký xác nhận.

### 9.1. Tiến độ theo nhóm công việc

**Bảng 17. Tổng hợp tiến độ và mức độ bằng chứng**

| Nhóm công việc | Công việc đã có bằng chứng | Trạng thái / phần còn thiếu |
|---|---|---|
| Định hướng và quản lý | Đã lập kế hoạch 16 tuần, hồ sơ quyết định và dự thảo giao thức [9, 19, 20] | Cần nhóm và GVHD thống nhất câu hỏi chính, tiêu chí nghiệm thu và giao thức |
| Tổng quan tài liệu | Bảng gốc LR v2.2 có 47 hồ sơ ứng viên, 49 dòng luận điểm và 564 dòng đánh giá chất lượng; bàn giao Pass14 ngày 16/12/2026 [3] | Chưa hoàn tất xuất dữ liệu, loại trùng, truy vết, sàng lọc độc lập và đồng thuận; chưa chốt danh sách bài cuối |
| Ozdemir | Đã thực hiện W01–W06 trên dữ liệu công khai; có baseline, phân tích lỗi theo thời gian, khảo sát lượng dữ liệu, hậu xử lý, phân tầng và hiệu chuẩn | Kết quả là nghiên cứu ngoại tuyến; chưa xác nhận cấu hình production-ready và không đại diện tín hiệu MyoWare |
| DS1 | Đã có pipeline nghiên cứu, trial split, LOSO và phân tích chẩn đoán hiệu chuẩn bước 0b | Bước 0b cần tái lập từ commit sạch; oracle chỉ có ý nghĩa chẩn đoán; không có mô hình thích nghi đã được xác nhận |
| DS2 | Hoàn thành khảo sát kỹ thuật v1.0–v1.5; giữ A00 làm mốc sau khi đánh giá lựa chọn lồng nhau và tập con kênh [8, 17] | Đề xuất tạm dừng tinh chỉnh trên cùng dữ liệu đang chờ GVHD xem xét (D19 [20]); chưa xác nhận độc lập |
| Raspberry Pi | Đã có replay ngoại tuyến và một số benchmark tính toán trên Pi | Chưa có benchmark end-to-end từ MyoWare; chưa đo acquisition trực tiếp |
| Phần cứng | Đã có danh mục thiết bị theo khai báo của nhóm [19] | Chưa có nhật ký xác minh hệ thu MyoWare tích hợp |
| Dataset tự thu | Đã có bản dự thảo protocol và schema/manifest đề xuất | Chưa có dữ liệu MyoWare của nhóm; protocol đo người chưa được phê duyệt; chưa có pilot hoặc main collection |
| Báo cáo | Đã có bản thảo Chương 1–10 | Còn ghép bản nộp, dàn trang và kiểm tra chéo |

Các kết quả Ozdemir, DS1 và DS2 là ba nhánh nghiên cứu trên dữ liệu công khai. Chúng không được tính là dữ liệu tự thu và không làm cho quality gate thu nhận phần cứng hoặc dataset tự thu tự động chuyển sang Passed.

### 9.2. Dòng thời gian theo bằng chứng

**Bảng 18. Các mốc có thể xác định từ hồ sơ dự án**

| Mốc | Công việc / bằng chứng | Cách diễn giải |
|---|---|---|
| 25/11/2026 | PROJECT_CONTEXT v1.0 được khởi tạo | Mốc tạo bộ tài liệu quản lý; không phải ngày bắt đầu mọi công việc nghiên cứu |
| W01–W06, theo nhật ký nghiên cứu | Ozdemir: baseline và replay, phân tích lỗi, scaling, hậu xử lý, phân tầng, calibration | Chuỗi khảo sát được lưu theo weekly reports; không suy ra tất cả hoàn thành trong đúng tuần lịch |
| 03/12/2026 | DS2 v1.5 run được ghi nhận | Mốc kết quả DS2 hiện dùng trong Chương 6 |
| W07 | Bàn giao kết quả DS2 và lập kế hoạch kiểm tra hệ thu [19] | Mốc quản lý, không đồng nghĩa toàn bộ công việc đã được nghiệm thu |
| 16/12/2026 | LR Pass14 và PR #19 được ghi nhận đã merge | LR v2.2 vẫn OPEN, không phải systematic review hoàn tất |
| 20/12/2026 | DS1 calibration diagnostic bước 0b được ghi nhận | Kết quả sơ bộ; cần tái lập từ commit sạch trước khi dùng làm bằng chứng cuối |
| 21/12/2026 | Mốc tổng hợp báo cáo | Đã có bản thảo 10 chương; chưa có nhật ký kiểm chứng toàn bộ hệ thu |

Không dùng tuần kế hoạch để thay thế ngày hoàn thành thực tế. Những hạng mục chỉ có trạng thái Planned/Backlog/Pending phải được ghi là kế hoạch hoặc chưa xác minh, kể cả khi có công việc liên quan đã diễn ra ở một nhánh khác.

### 9.3. Phân công và cơ chế kiểm tra chéo

Các tài liệu khởi tạo dùng ký hiệu A/B để mô tả hai nhóm trách nhiệm chức năng: A thiên về embedded, hardware và integration; B thiên về research, dataset và ML. Đây là cấu trúc phân công đề xuất trong hồ sơ quản lý, không tự động chứng minh ai đã thực hiện từng đầu việc hoặc số giờ thực tế. Khi hoàn thiện bản nộp, nhóm cần đối chiếu lịch sử commit, PR, notebook/run logs, biên bản họp và xác nhận của cả hai thành viên trước khi ghi tên cụ thể.

**Bảng 19. Ma trận trách nhiệm đề xuất cho giai đoạn tiếp theo**

| Workstream | Người phụ trách chính (vai trò) | Người hỗ trợ/reviewer | Sản phẩm cần lưu |
|---|---|---|---|
| Kiểm kê, datasheet, sơ đồ và bench | A — Embedded/Integration | B — kiểm tra manifest và yêu cầu nghiên cứu | Hardware matrix, sơ đồ revision, bench log |
| Firmware, serial framing và logger | A — Embedded/Integration | B — test parser, sequence và data schema | Firmware commit, parser tests, raw bench data |
| Protocol, QC và split | B — Research/ML | A — xác nhận khả năng acquisition | Protocol version, QC rules, split manifest |
| Pipeline và baseline | B — Research/ML | A — kiểm tra khả năng chạy trên Pi | Config, model artifact, run registry, metrics |
| Deployment và end-to-end benchmark | A — Embedded/Integration | B — kiểm tra tính tương đương preprocessing/model | Replay log, latency log, CPU/RAM, failure tests |
| Báo cáo và kiểm tra claim-evidence | Cả hai | Review chéo bắt buộc | Claim-evidence matrix, review log, commit |
| An toàn và phê duyệt | Cả hai phối hợp; người có chuyên môn/GVHD review theo thẩm quyền | Người được nhà trường chỉ định | Safety checklist, approval/ethics record |

Mỗi kết quả quan trọng cần có người thực hiện và người kiểm tra độc lập. Người viết phần kết quả không nên là người duy nhất xác nhận số liệu hoặc cách diễn giải. Khi có bất đồng, lưu issue và quyết định thay vì sửa trực tiếp để làm mất dấu lịch sử.

### 9.4. Tiến độ theo kế hoạch 16 tuần và điều kiện nghiệm thu

Nhóm sử dụng sổ quản lý 16 tuần gồm 23 trang tính và 72 đầu việc [19]. Sau đối soát ngày 21/12/2026, tại mốc kế hoạch W07 có 8 việc hoàn thành có bằng chứng, 5 việc chờ rà soát, 2 việc đang thực hiện và 57 việc chưa bắt đầu. Có 25 việc quá hạn theo tuần ghi nhận. Quá hạn là chỉ báo lịch trình, không phải nhóm trạng thái để cộng vào tổng số việc. **8/72 = 11,11% là tỷ lệ đầu việc được đánh dấu hoàn thành, không phải tỷ lệ hoàn thành đồ án.**

Chiến lược tìm kiếm tài liệu (WP01-02) đã chuyển sang chờ rà soát; kiểm tra DOI (WP01-03) đang thực hiện. Nhật ký đã bổ sung kết quả Ozdemir W06, DS1 và bản thảo báo cáo tiến độ. Các sản phẩm này không thay thế yêu cầu nghiệm thu dữ liệu tự thu, luận văn hay bài báo. Trở ngại khi xuất dữ liệu PubMed được ghi riêng trong nhật ký W07, không phải một đầu việc bị chặn trong bảng nhiệm vụ chính.

Tổng thời gian dự kiến là 143,5 giờ cho vai trò A và 157 giờ cho vai trò B. Đây không phải giờ thực tế. Bản kế hoạch 12 tuần đã được lưu trữ và không dùng để báo cáo trạng thái hiện hành.

Theo `MILESTONES_GATES` [19], cả sáu mốc đều ở trạng thái **NO-GO** tại W07:

- **G1 — Phần cứng:** xác minh cấu hình, an toàn và khả năng thu ba kênh; đo tốc độ và độ dao động thời gian lấy mẫu.
- **G2 — Giao thức:** đáp ứng yêu cầu đạo đức, đồng thuận, vật tư và đánh giá thử trước khi khóa giao thức chính.
- **G3 — Mô hình cơ sở:** kiểm tra chất lượng dữ liệu tự thu, cách chia nhóm và khả năng tái lập. Kết quả trên dữ liệu công khai không thay thế mốc này.
- **G4 — Bằng chứng khoa học:** đánh giá khác phiên, hiệu chuẩn, tập con kênh và độ bất định.
- **G5 — Trình diễn:** kiểm chứng luồng trực tiếp từ bộ chuyển đổi tín hiệu đến giao diện, độ trễ đầu cuối và xử lý lỗi.
- **G6 — Sẵn sàng nộp bản thảo:** hoàn tất hồ sơ nghiên cứu và rà soát của hai tác giả cùng GVHD. Đây không phải xác nhận bài đã được nộp hoặc chấp nhận.

Chỉ nên đánh dấu hoàn thành khi có sản phẩm truy xuất được, bằng chứng đạt tiêu chí nghiệm thu, mã phiên bản hoặc lần chạy, người kiểm tra và ngày kiểm tra. Ghi lại các sai lệch hoặc trở ngại nếu có.

### 9.5. Rủi ro và nguồn lực

Các rủi ro ưu tiên trong giai đoạn tiếp theo gồm: cấu hình nguồn/cách ly chưa được review; khác revision hoặc không tương thích giữa sensor và shield; tín hiệu nhiễu hoặc saturation; thiếu điện cực; chưa hoàn tất yêu cầu đạo đức; data leakage do chia window sai; gesture khó phân biệt; latency hoặc buffer backlog trên Pi; literature gap chưa đủ mạnh; và trễ deadline.

Theo `HARDWARE_BOM` [19], tồn kho khai báo là 30 điện cực dùng một lần. Kịch bản 12 người × 2 phiên × 3 cảm biến × 3 điện cực × 1,10 dự phòng cho kết quả 237,6, làm tròn lên 238 điện cực, chênh 208 so với tồn kho. Đây là dự toán, không phải cỡ mẫu hay ngân sách đã duyệt. Cần xác minh số điện cực mỗi lần đặt và chi phí thực tế trước khi chốt giao thức.

Nhóm nên ưu tiên hoàn tất H0/H1 và thống nhất phạm vi nghiên cứu trước khi khảo sát thêm mô hình. Nếu nguồn lực hoặc thời gian không đủ, có thể đề xuất giảm số lớp cử chỉ hoặc số câu hỏi nghiên cứu; không cắt bỏ bước an toàn hoặc dùng tập kiểm thử để chọn cấu hình.

### 9.6. Kết luận chương

Tiến độ hiện tại thể hiện sự chuyển dịch từ nền tảng lý thuyết sang các khảo sát ngoại tuyến có cấu trúc, đồng thời hình thành hồ sơ quản lý, Literature Review, protocol dự thảo và báo cáo khoa học. Tuy nhiên, dự án vẫn còn một khoảng cách rõ ràng giữa bằng chứng trên dữ liệu công khai và kiểm chứng hệ thống phần cứng. Ưu tiên quản lý tiếp theo là cập nhật tracker theo evidence thật, xác minh phần cứng không gắn người, hoàn thiện phê duyệt/protocol và tổ chức review chéo. Không sử dụng tỷ lệ task, giờ kế hoạch hoặc phân công A/B như bằng chứng về tỷ lệ đóng góp cá nhân khi chưa có xác nhận.

## Chương 10. Kết luận và định hướng tiếp theo

### 10.1. Kết luận chung

Đồ án đã phát triển từ nền tảng nghiên cứu về nhận dạng cử chỉ bàn tay bằng tín hiệu điện cơ bề mặt (sEMG) sang các khảo sát ngoại tuyến có giao thức, chỉ số và hồ sơ kết quả riêng. Ba nhánh dữ liệu công khai — Ozdemir, DS1 và DS2 — được sử dụng để xem xét những khía cạnh khác nhau của bài toán: nhận dạng cử chỉ, tổng quát hóa giữa người dùng, hành vi trở về trạng thái nghỉ và đánh đổi giữa hiệu năng phân loại với độ tin cậy phát lệnh.

Accuracy và BA không phản ánh đầy đủ khả năng sử dụng của hệ thống. Trên Ozdemir, hậu xử lý giảm số đợt sai nhưng vẫn để lại lỗi kéo dài [11, 12]. Trên DS1, accuracy theo cửa sổ ở người đã biết cao hơn giá trị trung bình LOSO theo người. Hai giao thức khác cả cách chia lẫn cách tổng hợp, nên chênh lệch này chỉ có ý nghĩa mô tả [14]. Trên DS2, quy trình chọn lồng nhau giảm số đợt sai nhưng làm tăng tỷ lệ cửa sổ nghỉ bị nhận nhầm và tổng thời lượng sai quy đổi [17]. Khi đánh giá hệ thống phát lệnh, cần báo cáo cả kết quả theo người, theo lớp, hành vi khi nghỉ và độ trễ.

Đóng góp hiện tại của nhóm là xây dựng và phân tích các giao thức đánh giá riêng cho ba nguồn dữ liệu, nhận diện những đánh đổi có thể bị che khuất khi chỉ xem accuracy, duy trì ranh giới giữa kết quả phát triển và đánh giá độc lập, và tạo cơ sở để chuyển sang kiểm chứng acquisition trên phần cứng. Các kết quả này là bằng chứng nghiên cứu ngoại tuyến; chúng không phải kết quả thu nhận từ MyoWare của nhóm.

### 10.2. Những nội dung đã hoàn thành và những nội dung chưa được xác nhận

**Bảng 20. Kết luận theo trạng thái bằng chứng**

| Hạng mục | Kết luận hiện tại |
|---|---|
| Nghiên cứu trên Ozdemir | Đã hoàn thành chuỗi khảo sát W01–W06 theo hồ sơ hiện có; N00_pp được giữ làm mốc nghiên cứu; chưa có cấu hình được xác nhận là production-ready |
| Nghiên cứu DS1 | Đã có trial-split, LOSO và chẩn đoán calibration; kết quả bước 0b chưa phải bằng chứng xác nhận hiệu chuẩn theo người; cần tái lập từ commit sạch |
| Nghiên cứu DS2 | Đã tổng kết v1.0–v1.5 và giữ A00 làm mốc. Đề xuất dừng tinh chỉnh trên cùng dữ liệu đang chờ GVHD xem xét [20]. Chưa xác nhận ưu thế của ba kênh so với hai kênh |
| Literature Review | LR v2.2 đã có hệ thống candidate, claim và QA; vẫn OPEN, chưa có final inclusion, reviewer consensus hoặc PRISMA counts |
| Raspberry Pi | Đã có replay ngoại tuyến và benchmark một số thành phần tính toán; chưa có phép đo end-to-end trên luồng MyoWare trực tiếp |
| Phần cứng MyoWare | Đã ghi nhận danh mục thiết bị theo khai báo [19]; chưa có nhật ký kiểm chứng toàn bộ hệ thu hoặc dữ liệu tự thu theo giao thức được phê duyệt |
| Protocol đo người | Có bản dự thảo; chưa phải protocol đã phê duyệt; chưa xác nhận ethics/safety gate |
| Hệ thống hoàn chỉnh | Chưa đủ bằng chứng để tuyên bố hệ thống MyoWare–Arduino–Pi hoạt động thời gian thực hoặc đạt hiệu năng nhận dạng trên người tham gia |

Nhóm giữ N00_pp và A00 làm các mốc tham chiếu trong những nhánh tương ứng, không thay thế chỉ vì một cấu hình khác tăng một chỉ số đơn lẻ. Đây là quyết định quản lý bằng chứng trong phạm vi các khảo sát đã thực hiện, không phải tuyên bố hai cấu hình này tối ưu hoặc sẵn sàng triển khai.

### 10.3. Định hướng nghiên cứu và triển khai tiếp theo

**Hướng chính đề xuất là nhận dạng sEMG ba kênh khác phiên với hiệu chuẩn nhẹ.** Sau khi tháo và đặt lại điện cực trên cùng người, một đoạn hiệu chuẩn ngắn ở đầu phiên mới có cải thiện khả năng nhận dạng mà vẫn kiểm soát được kích hoạt sai hay không? Đây là câu hỏi cần nhóm và GVHD thống nhất, chưa phải kết quả đã xác nhận [19, 20].

Phép thử đề xuất giữ riêng phiên đánh giá, dùng cùng tập lần lặp để so sánh mô hình chung với phương án có hiệu chuẩn. Cần chốt trước thời lượng, loại thông tin được phép dùng và tiêu chí chấp nhận. Đoạn hiệu chuẩn không được tính vào vùng chấm điểm. Không dùng nhãn của phần kiểm thử để chọn cấu hình.

- **Mục tiêu phụ:** đánh giá FWR, FER, thời lượng lỗi và độ trễ khi bắt đầu và kết thúc cử chỉ.
- **Phân tích hỗ trợ:** so sánh mô hình chung với mô hình cá nhân hóa và các tập con một, hai, ba kênh trên cùng người, phiên và lần lặp.
- **Điều kiện kỹ thuật:** xác minh luồng thu, dấu thời gian, mất mẫu và độ lệch kênh; đo độ trễ đầu cuối và tài nguyên trên Pi.

Nếu đủ điều kiện thu nhưng không đủ nguồn lực cho nhiều phiên, phương án dự phòng là đánh giá nhận dạng ba kênh trong phạm vi phiên đã đo, tập trung vào kích hoạt sai và độ trễ. Không suy rộng kết quả sang phiên mới. Nếu chưa đủ điều kiện an toàn hoặc phê duyệt, nhóm chỉ thử bàn không gắn người và phát lại dữ liệu được phép [9].

### 10.4. Kế hoạch công việc theo thứ tự phụ thuộc

**Bảng 21. Kế hoạch chuyển tiếp và điều kiện nghiệm thu**

| Giai đoạn | Công việc chính | Sản phẩm/bằng chứng đầu ra | Điều kiện chuyển tiếp |
|---|---|---|---|
| P1 — Xác minh phần cứng | Đối chiếu phiên bản, tài liệu, nguồn, nối đất, cách ly và sơ đồ | Danh mục thiết bị, sơ đồ đã rà soát, danh sách kiểm tra an toàn | Chỉ chuyển sang thử bàn không gắn người khi cấu hình thử đã được xác minh |
| P2 — Thử bàn | Kiểm tra từng kênh rồi nhiều kênh; đo tốc độ, độ lệch, mất mẫu và bão hòa | Nhật ký, dữ liệu thử, phiên bản phần mềm và cấu hình | Đạt ngưỡng đã thống nhất; nếu chưa đạt, ghi nguyên nhân, khắc phục và thử lại trước khi nghiệm thu |
| P3 — Hoàn thiện acquisition | Firmware frame, logger/parser, timestamp, manifest, QC tests | Firmware, parser tests, data schema, test report | Replay/bench stream không mất hoặc phát hiện lỗi theo tiêu chí đã định |
| P4 — Chốt nghiên cứu và protocol | Chốt RQ, gesture set, placement, sessions/trials, QC, split, metrics và thresholds | Protocol version được nhóm/GVHD review; hồ sơ phê duyệt phù hợp | Chỉ chuyển pilot khi các yêu cầu áp dụng về an toàn/đạo đức đã hoàn tất |
| P5 — Pilot có kiểm soát | Đánh giá chất lượng tín hiệu, khả năng phân biệt, fatigue và placement | Pilot report, deviation log, protocol revision | Review pilot và khóa protocol trước main collection |
| P6 — Thu và phân tích chính | Thu dữ liệu theo protocol; audit manifest; chia theo trial/session/subject; train và đánh giá | Dataset manifest, run registry, model/config, evaluation report | Test set độc lập; không leakage; kết quả tái lập và được review |
| P7 — Edge deployment | Export model, đồng nhất preprocessing, replay, benchmark end-to-end và recovery | Pi deployment package, latency/CPU/RAM logs, demo log | Có bằng chứng chạy trên thiết bị thật và xử lý được tình huống lỗi |
| P8 — Hoàn thiện luận văn | Review chéo, claim-evidence audit, sửa báo cáo, chuẩn bị bảo vệ | Bản luận văn, phụ lục, slide, demo và backup | Các claim chính có nguồn hoặc run ID; giới hạn được nêu rõ |

Các giai đoạn trên mô tả thứ tự phụ thuộc, không phải cam kết ngày hoàn thành. Nhóm sẽ cập nhật khối lượng công việc và thời hạn sau khi thống nhất với GVHD về lịch học, nguồn lực, điều kiện phòng thí nghiệm và các phê duyệt cần thiết.

### 10.5. Các nội dung cần xin ý kiến GVHD

Trước khi khóa protocol và mở các giai đoạn tiếp theo, nhóm cần xin ý kiến GVHD về các quyết định sau:

1. **Phạm vi đóng góp chính:** có chọn nhận dạng khác phiên với hiệu chuẩn nhẹ làm trọng tâm và giới hạn phân tích số kênh ở mức hỗ trợ như mục 10.3 không?
2. **Gesture set và vị trí cảm biến:** giữ tập cử chỉ ứng viên nào, cách xác định landmark và cách đánh giá tính lặp lại của placement?
3. **Thiết kế participant/session/trial:** số lượng dự kiến, số phiên, số lần lặp, thời lượng nghỉ và cách kiểm soát fatigue; các con số chỉ được khóa sau khi cân đối nguồn lực và yêu cầu phê duyệt.
4. **An toàn và đạo đức:** quy trình review cấu hình điện, nguồn, cách ly, USB/PC; yêu cầu của nhà trường/hội đồng; người có thẩm quyền ký duyệt và điều kiện dừng đo.
5. **Ngân sách điện cực và vật tư:** cách tính điện cực tiêu hao theo hướng dẫn nhà sản xuất, số phiên khả thi và phương án bổ sung nếu tồn kho không đủ.
6. **Tiêu chí đánh giá:** chọn primary metric; ngưỡng chấp nhận cho Macro-F1/BA, FWR, FER, thời lượng đợt sai, latency và tỷ lệ mất mẫu; chốt trước khi xem test set mới.
7. **Phạm vi Literature Review:** cách xử lý các bước còn mở của LR v2.2, yêu cầu reviewer độc lập và mức độ hoàn thiện cần có trước khi viết paper.
8. **Phạm vi demo và paper:** demo replay/bench hay demo thu trực tiếp; điều kiện nào cần đạt trước khi đưa claim triển khai hoặc chọn venue bài báo?
9. **Tiêu chí DS1 bước 0b:** xử lý thế nào khi mức tăng quan sát 3,05 pp nằm giữa ngưỡng G0 là 3,0 pp và ngưỡng cải tiến 3,5 pp cho 16 người [15]? Cần thống nhất quy tắc cho lần đánh giá tiếp theo, không hồi tố kết quả hiện tại thành đạt.

Các câu hỏi trên cần được ghi thành decision log có ID, phương án thay thế, bằng chứng, người duyệt và ngày quyết định. Không điều chỉnh ngưỡng sau khi đã xem kết quả test chỉ để một cấu hình được xem là đạt.

### 10.6. Giới hạn của kết luận

Kết luận của báo cáo bị giới hạn bởi khác biệt giữa ba bộ dữ liệu công khai, nhãn theo giao thức không đồng nhất với trạng thái sinh lý trực tiếp, số phiên độc lập còn hạn chế, một số phân tích mang tính khám phá và một số kết quả cần tái lập. Ngoài ra, nhóm chưa có dữ liệu MyoWare tự thu, chưa có bench validation và chưa có benchmark end-to-end từ cảm biến đến quyết định. Vì vậy, báo cáo không kết luận rằng mô hình đã tổng quát hóa tốt cho quần thể người dùng, không xác nhận một cấu hình tối ưu cho mọi điều kiện và không tuyên bố hệ thống đã sẵn sàng triển khai thực tế.

### 10.7. Kết luận cuối cùng

Giá trị chính của giai đoạn hiện tại là làm rõ sự khác biệt giữa một bộ phân loại đạt kết quả tốt trên dữ liệu đã có và một hệ thống có thể phát lệnh đáng tin cậy trong điều kiện sử dụng thực tế. Các khảo sát ngoại tuyến đã chỉ ra rằng khả năng nhận dạng, tổng quát hóa giữa người dùng và hành vi khi nghỉ có thể thay đổi theo những hướng khác nhau. Do đó, bước tiếp theo phải kiểm chứng đồng thời chất lượng tín hiệu, độ tin cậy của quyết định và chi phí triển khai.

Nhóm sẽ chỉ đưa ra kết luận về hệ thống MyoWare sau khi hoàn tất các bước xác minh phần cứng, protocol, thu nhận và đánh giá có kiểm soát. Mọi kết luận về paper hoặc triển khai sẽ được xây dựng từ kết quả có thể truy nguyên và tái lập, không từ thông số dự kiến hoặc kết quả ngoại tuyến được diễn giải vượt quá phạm vi.

## Tài liệu tham khảo

### Nghiên cứu và tài liệu kỹ thuật

- [4] Shinde và cộng sự (2026). [Confidence-gated temporal voting for EMG-based prosthetic arm control: a low-cost end-to-end pipeline with quantified rejection behaviour](https://doi.org/10.3389/fresc.2026.1864998). *Frontiers in Rehabilitation Sciences*, Bảng 9, trang 13.
- [18] MyoWare. [Advanced Guide, phiên bản 2.0](MyoWare_v2_AdvancedGuide-Updated.pdf), phần nguyên lý và các dạng tín hiệu đầu ra. Cần đối chiếu phiên bản thiết bị trước khi áp dụng.
- [21] Hồ sơ LR007. [Độ chính xác có điều kiện và độ bao phủ](https://doi.org/10.1007/s11517-026-03704-y).
- [22] Hồ sơ LR033. [Đánh giá lỗi khi nghỉ và chuyển động](https://doi.org/10.3389/fnbot.2017.00051).
- [23] Hồ sơ LR037. [So sánh đánh giá ngoại tuyến và trực tuyến](https://doi.org/10.3390/s21165677).
- [24] Hồ sơ LR032. [Nhận dạng cử chỉ rời rạc trên người mới](https://doi.org/10.3389/fbioe.2024.1463377).
- [25] Hồ sơ LR047. [Đánh giá chuyển trạng thái và độ ổn định](https://arxiv.org/abs/2409.14169v1), bản thảo tác giả, chưa đối chiếu đầy đủ phiên bản xuất bản.

### Nguồn dữ liệu và hồ sơ thực nghiệm

- [6] [Dữ liệu Ozdemir v2](https://doi.org/10.17632/ckwc76xr2z.2); nhóm đồ án, [nhật ký W01–W06](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md).
- [7] Nhóm đồ án. [Giao thức DS1 và kết quả LOSO](../research/DS1/emg_pipeline/reports/STATUS_AND_ROADMAP.md), [chẩn đoán bước 0b](../research/DS1/emg_pipeline/reports/diag_low_subjects.md).
- [8] [Bài mô tả dữ liệu DS1 và DS2](https://doi.org/10.3390/data10120194); nhóm đồ án, [kết quả DS2 v1.0–v1.5](../research/DS2/DS2_RESEARCH_RESULTS.md).
- [10] Nhóm đồ án. [Nhật ký đo DS1 trên Raspberry Pi](../research/DS1/artifacts/emg_pipeline/Pi_deployment_result.txt).
- [11] Nhóm đồ án. [Ozdemir, nhật ký tích lũy W01–W06, v1.5](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md), 30/11/2026; [báo cáo tổng kết](../research/Ozdemir/weekly_report_06/Ozdemir_Research_Summary_W01-W06.docx).
- [12] Nhóm đồ án. [Ozdemir W02, nhật ký W02-E01 đến W02-E05](../research/Ozdemir/weekly_report_02/RESULTS_LOG.md), 25/11/2026; [báo cáo phân tích lỗi](../research/Ozdemir/weekly_report_02/Weekly_Report_02_Ozdemir_4CH_Failure_Analysis.pdf), trang 11–19.
- [13] Nhóm đồ án. [Notebook W04](../research/Ozdemir/weekly_report_04/ozdermir-2022-week-4.ipynb), [W05](../research/Ozdemir/weekly_report_05/ozdemir-2022-week-5-hierarchical-classification.ipynb) và [W06](../research/Ozdemir/weekly_report_06/ozdemir-2022-week-6-calibration-robustness.ipynb).
- [14] Nhóm đồ án. DS1 bước 0: [báo cáo chia theo lần lặp](../research/DS1/artifacts/emg_pipeline/train_report.json), [tổng hợp LOSO](../research/DS1/artifacts/emg_pipeline/loso/loso_summary.csv), [kiểm định ghép cặp](../research/DS1/artifacts/emg_pipeline/loso/loso_paired_tests.csv), [bảng đối chiếu luận điểm và nguồn](../research/DS1/emg_pipeline/reports/CLAIMS_TO_SOURCES.csv).
- [15] Nhóm đồ án. DS1 bước 0b: [danh sách khóa](../research/DS1/emg_pipeline/reports/lockbox.json), [nhật ký E0b](../research/DS1/emg_pipeline/reports/experiments.csv), [bảng so sánh hiệu chuẩn](../research/DS1/artifacts/emg_pipeline/step0b/compare/oracle_vs_global_summary.csv) và [phân tích chẩn đoán](../research/DS1/emg_pipeline/reports/diag_low_subjects.md), 20/12/2026.
- [16] Nhóm đồ án. DS2: hồ sơ đối chiếu nguồn [v1.1](../research/DS2/v1.1/) và [v1.2](../research/DS2/v1.2/); khảo sát chuẩn hóa [v1.3](../research/DS2/v1.3/) và xác suất tiên nghiệm [v1.4](../research/DS2/v1.4/).
- [17] Nhóm đồ án. DS2, lần chạy `DS2_3CH_v1_5_20261203T061755651917Z`, 03/12/2026: [notebook v1.5](../research/DS2/v1.5/ds2-2025-3ch%20%284%29.ipynb) và [ZIP SUMMARY](../research/DS2/v1.5/DS2_3CH_v1_5_20261203T061755651917Z_SUMMARY.zip). Các bảng sử dụng `metrics/inner_candidates.csv`, `outer_summary.csv`, `outer_guardrails.csv`, `per_subject.csv`, `per_trial.csv`, `rest_context.csv`, `channel_ablation.csv` và `paired_descriptive.csv` trong thư mục `metrics` của lần chạy.

### Hồ sơ đồ án, tổng quan và quản lý

- [1] Dương Quốc Thịnh và Trương Quốc Thịnh. [Thuyết minh Đồ án 1](23521498_DuongQuocThinh_23521516_TruongQuocThinh_Baocao.pdf), mục B1–B3.
- [2] Dương Quốc Thịnh và Trương Quốc Thịnh. [Slide Đồ án 1](23521498_DuongQuocThinh_23521516_TruongQuocThinh.pdf), 26/05/2026, trang 8–18.
- [3] Nhóm đồ án. [LR v2.2 — bảng gốc](../paper/literature/LR_v2.2/README.md), [Pass14](../paper/literature/LR_v2.2/PASS14_HANDOFF.md) và [trạng thái rà soát](../paper/literature/LR_v2.2/EXIT_REGISTER_14.md), 16/12/2026.
- [5] Nhóm đồ án. [Ma trận tổng hợp bằng chứng](../paper/literature/LR_v2.2/EVIDENCE_SYNTHESIS.md).
- [9] Nhóm đồ án. [Dự thảo giao thức thu và đánh giá](EXPERIMENT_PROTOCOL.md), chưa phê duyệt thu trên người.
- [19] Nhóm đồ án. [Sổ quản lý 16 tuần cho hai thành viên](../project_management/sEMG_Project_Management_16Week_2Members.xlsx), mốc W07: `START_HERE`, `MASTER_BACKLOG`, `MILESTONES_GATES`, `HARDWARE_BOM`, `W07_EVIDENCE` và `W07_ACTION_PLAN`.
- [20] Nhóm đồ án. [Bối cảnh và danh mục thiết bị](PROJECT_CONTEXT.md); [nhật ký quyết định nghiên cứu](RESEARCH_DECISIONS.md), đặc biệt D15–D21. Trạng thái đề xuất không thay thế phê duyệt của GVHD.
