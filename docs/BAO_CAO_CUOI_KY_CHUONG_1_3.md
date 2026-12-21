# Nhận dạng cử chỉ bàn tay bằng tín hiệu điện cơ bề mặt

**Báo cáo tiến độ cuối kỳ · Bản nền Chương 1–3 · 21/12/2026**

Dương Quốc Thịnh – 23521498 · Trương Quốc Thịnh – 23521516

Khoa Kỹ thuật Máy tính, Trường Đại học Công nghệ Thông tin, ĐHQG TP.HCM

*Bản thảo theo [đề cương v2.1](DE_CUONG_BAO_CAO_CUOI_KY_v2.1.md). Các số liệu thực nghiệm trong ba chương này mô tả những khảo sát đã có trên dữ liệu công khai. Cấu hình hệ thu MyoWare và giao thức đo trên người vẫn là đề xuất.*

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

Chế độ đầu ra của cảm biến cũng quyết định thông tin còn lại cho thuật toán. Tín hiệu RAW giữ dạng dao động trước bước chỉnh lưu; RECT biểu diễn tín hiệu sau chỉnh lưu; ENV biểu diễn đường bao biến thiên chậm hơn. Ví dụ, số lần đổi dấu của một tín hiệu quanh mức tham chiếu có thể mang thông tin về dao động của RAW. Sau chỉnh lưu, thông tin dấu ban đầu không còn nguyên vẹn. Do đó, một bộ đặc trưng được xây dựng cho RAW không thể chuyển nguyên trạng sang ENV mà không kiểm tra lại [1, 9].

### 2.2. Từ cửa sổ tín hiệu đến quyết định

Gọi \(f_s\) là tần số lấy mẫu theo từng kênh, \(N\) là số mẫu trong một cửa sổ và \(H\) là số mẫu dịch giữa hai cửa sổ liên tiếp. Độ dài cửa sổ là \(N/f_s\) giây, chu kỳ cập nhật là \(H/f_s\) giây và tỷ lệ chồng lấp là \(1-H/N\) khi \(H\leq N\).

Với DS1, một cửa sổ gồm 200 mẫu và dịch 50 mẫu ở 1.000 Hz. Hai cửa sổ kế tiếp dùng chung 150 mẫu, tương đương 75%. Mức chồng lấp này cho phép cập nhật đầu ra thường xuyên hơn so với cửa sổ không chồng lấp. Đồng thời, nếu phân chia ngẫu nhiên các cửa sổ vào tập huấn luyện và kiểm thử, cùng một đoạn tín hiệu có thể hiện diện ở cả hai phía. Đơn vị chia tập vì vậy phải được xác định từ người, phiên hoặc lần lặp trước khi sử dụng các cửa sổ cho học máy.

Với tín hiệu một kênh \(x_1,\ldots,x_N\), ba đặc trưng miền thời gian thường dùng trong các khảo sát của nhóm là:

**Bảng 2. Đặc trưng biên độ và tổng biến thiên trên một cửa sổ**

| Đặc trưng | Biểu thức | Thông tin biểu diễn |
|---|---|---|
| Giá trị tuyệt đối trung bình (MAV) | \(\frac{1}{N}\sum_i \lvert x_i\rvert\) | Mức biên độ trung bình |
| Căn trung bình bình phương (RMS) | \(\sqrt{\frac{1}{N}\sum_i x_i^2}\) | Mức biên độ hiệu dụng, nhạy với mẫu biên độ lớn |
| Độ dài dạng sóng (WL) | \(\sum_{i=2}^{N}\lvert x_i-x_{i-1}\rvert\) | Tổng biến thiên giữa các mẫu liên tiếp |

Số lần đổi dấu (ZC) và số lần đổi chiều độ dốc (SSC) bổ sung thông tin về dạng dao động. Khi so sánh các triển khai, cần xem cả mức tham chiếu và ngưỡng chống nhiễu dùng để đếm. Ozdemir và DS2 sử dụng năm đặc trưng trên mỗi kênh, còn DS1 sử dụng 11 đặc trưng mỗi kênh [6–8]. Việc hai nguồn cùng có ba kênh không có nghĩa là mô hình của chúng nhận cùng một dạng đầu vào.

Sau phân loại, hệ thống có thể phát ngay nhãn có xác suất cao nhất, làm mượt xác suất qua thời gian hoặc chờ đủ sự đồng thuận giữa nhiều cửa sổ. Một cơ chế khác là từ chối ra quyết định khi độ tin cậy thấp. **Từ chối** có nghĩa là hệ thống không đủ căn cứ để phát lệnh; **Rest** là một dự đoán cụ thể rằng người dùng đang nghỉ. Gộp hai trường hợp này có thể làm giảm số lệnh sai nhưng đồng thời bỏ sót các động tác thật.

### 2.3. Phạm vi tổng quan tài liệu

Nhóm bắt đầu từ danh mục tài liệu của Đồ án 1, kiểm tra lại nguồn và trích xuất thông tin về số kênh, số người, số phiên, cách chia dữ liệu và định nghĩa chỉ số. Khi một bài báo cáo nhiều mức accuracy, nhóm ghi kèm điều kiện tạo ra từng kết quả thay vì chỉ giữ giá trị cao nhất. Cách làm này đặc biệt cần thiết với các nghiên cứu có cơ chế từ chối hoặc có cả đánh giá ngoại tuyến và trực tuyến.

Ở phiên bản LR v2.2, bảng gốc có 47 hồ sơ ứng viên, 49 dòng luận điểm và 564 dòng đánh giá chất lượng theo tiêu chí. Đây là ba đơn vị kiểm kê khác nhau. Đến Pass14 ngày 16/12/2026, nhóm đã lập ma trận truy vấn, rà soát thêm nguồn và ghi nhận sáu ứng viên truy vết CT09–CT14. Năm nhóm kiểm thử ngoại tuyến của công cụ xuất PubMed đạt yêu cầu, nhưng lần truy cập trực tiếp chưa tạo được bản xuất để sàng lọc [3].

Tại thời điểm báo cáo, nhóm chưa hoàn tất việc xuất dữ liệu từ các cơ sở tìm kiếm, loại trùng, sàng lọc độc lập và thống nhất quyết định giữa hai người rà soát. Chưa có bài nào được chốt đưa vào tập cuối. Phần sau sử dụng một số nguồn đã đối chiếu để giải thích lựa chọn phương pháp, không trình bày chúng như kết quả của một tổng quan hệ thống đã hoàn tất.

### 2.4. Độ tin cậy của lệnh và chi phí của việc từ chối

Shinde và cộng sự [4] nghiên cứu hệ thống ba cảm biến MyoWare trên 13 người qua ba phiên. Trong Bảng 9 của bài báo, các tác giả đánh giá nhiều cơ chế ra quyết định trên cùng các cửa sổ kiểm thử. Hai cấu hình ở hai đầu phép so sánh cho thấy vai trò của mẫu số khi diễn giải accuracy.

**Bảng 3. Quan hệ giữa độ chính xác trên lệnh được phát, tỷ lệ từ chối và độ trễ**

| Cấu hình trong nghiên cứu [4] | Cửa sổ bị từ chối | Tỷ lệ đúng trên lệnh được chấp nhận | Trễ trung vị |
|---|---:|---:|---:|
| A — Random Forest, phát lệnh cho mọi cửa sổ | 0% | 80,20% | 0,60 s |
| D — Random Forest, lọc theo độ tin cậy và bỏ phiếu theo thời gian | 18,40% | 95,00% | 1,95 s |

*Nguồn: Shinde và cộng sự (2026), [Bảng 9, trang 13](https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2026.1864998/pdf#page=13), cấu hình A và D. Đây là kết quả của nghiên cứu liên quan, không phải số đo của nhóm.*

**Chú thích:** 95,00% là độ chính xác có điều kiện trên các lệnh được chấp nhận, không phải tỷ lệ nhận dạng đúng trên toàn bộ cử chỉ hoặc toàn bộ thời gian hoạt động.

Ở cấu hình A, mọi cửa sổ đều tạo lệnh. Ở cấu hình D, chỉ 81,60% cửa sổ còn lại sau khi từ chối. Độ trễ trung vị cũng tăng thêm 1,35 giây. Trong một giao diện yêu cầu phản hồi nhanh, đây là chi phí phải đánh giá bên cạnh lợi ích giảm lệnh sai.

Một vấn đề liên quan là sự khác nhau giữa đánh giá ngoại tuyến và thao tác trực tuyến. Các nghiên cứu được nhóm đối chiếu ở hồ sơ LR033 và LR037 [5] cho thấy cần làm rõ mốc bắt đầu, kết thúc chuyển động và nhiệm vụ mà người dùng phải thực hiện. Một dự đoán đúng trên đoạn cử chỉ ổn định không cho biết hệ thống có nhận ra lúc người dùng bắt đầu hoặc dừng động tác hay không.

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

```text
Bản ghi và nhãn nguồn
       │
       ├─ Kiểm tra liên kết, nhãn và điều kiện loại
       └─ Xác định nhóm huấn luyện và nhóm kiểm thử
              │
              ├─ Huấn luyện: ước lượng phép biến đổi, chọn cấu hình
              │              bằng các nhóm kiểm định bên trong nếu có
              └─ Kiểm thử: áp dụng cấu hình đã chọn, ghi chuỗi dự đoán
                              │
                              └─ Chấm theo lớp, theo người và theo đợt sai
```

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

Gọi \(e_i\) là số cửa sổ nghỉ bị nhận nhầm của người thứ \(i\), \(r_i\) là số cửa sổ nghỉ đủ điều kiện của người đó và \(m\) là số người có \(r_i>0\). Hai phép tổng hợp sau trả lời hai câu hỏi khác nhau:

$$
\mathrm{FWR}_{\text{theo người}}=\frac{1}{m}\sum_{i=1}^{m}\frac{e_i}{r_i},
\qquad
\mathrm{FWR}_{\text{gộp}}=\frac{\sum_{i=1}^{m}e_i}{\sum_{i=1}^{m}r_i}.
$$

Phép thứ nhất cho mỗi người một trọng số bằng nhau. Phép thứ hai cho mỗi cửa sổ một trọng số bằng nhau, nên người có nhiều dữ liệu nghỉ đóng góp nhiều hơn. Trong DS2, điều kiện lựa chọn về FWR dùng trung bình theo người. Tỷ lệ gộp hữu ích khi mô tả tổng số cửa sổ sai nhưng không thay thế được chỉ số đã dùng để đặt ngưỡng.

### 3.5. Đánh giá lỗi theo thời gian

Một đợt kích hoạt sai là một dãy dự đoán khác Rest ở các bước liên tiếp trong vùng có nhãn Rest đủ điều kiện. Đợt kết thúc khi dự đoán trở về Rest, khi thiếu một bước dịch, khi ra khỏi vùng được chấm hoặc khi kết thúc lần lặp (trial). Không nối đợt qua vùng không chấm hoặc ranh giới trial, kể cả khi hai phía có cùng nhãn dự đoán.

Theo quy ước [W02-E02](../research/Ozdemir/weekly_report_02/RESULTS_LOG.md) và cách tính trong mã [Ozdemir W04](../research/Ozdemir/weekly_report_04/ozdermir-2022-week-4.ipynb) và [DS2 v1.5](../research/DS2/v1.5/ds2-2025-3ch%20%284%29.ipynb), mỗi quyết định sai đại diện cho một khoảng bằng bước dịch \(h\) giây. Với \(L\) quyết định sai liên tiếp:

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

## Nguồn trích dẫn cho Chương 1–3

1. Dương Quốc Thịnh và Trương Quốc Thịnh. [Thuyết minh Đồ án 1](23521498_DuongQuocThinh_23521516_TruongQuocThinh_Baocao.pdf), mục B1–B3.
2. Dương Quốc Thịnh và Trương Quốc Thịnh. [Slide Đồ án 1](23521498_DuongQuocThinh_23521516_TruongQuocThinh.pdf), 26/05/2026, trang 8–18.
3. Nhóm đồ án. [LR v2.2 — bảng gốc](../paper/literature/LR_v2.2/README.md), [Pass14](../paper/literature/LR_v2.2/PASS14_HANDOFF.md) và [trạng thái rà soát](../paper/literature/LR_v2.2/EXIT_REGISTER_14.md), 16/12/2026.
4. Shinde và cộng sự (2026). [Confidence-gated temporal voting for EMG-based prosthetic arm control: a low-cost end-to-end pipeline with quantified rejection behaviour](https://doi.org/10.3389/fresc.2026.1864998). *Frontiers in Rehabilitation Sciences*, Bảng 9, trang 13.
5. Nhóm đồ án. [Ma trận tổng hợp bằng chứng](../paper/literature/LR_v2.2/EVIDENCE_SYNTHESIS.md), hồ sơ [LR033](https://doi.org/10.3389/fnbot.2017.00051) và [LR037](https://doi.org/10.3390/s21165677).
6. [Dữ liệu Ozdemir v2](https://doi.org/10.17632/ckwc76xr2z.2); nhóm đồ án, [nhật ký W01–W06](../research/Ozdemir/weekly_report_06/RESULTS_LOG_v1.5.md).
7. Nhóm đồ án. [Giao thức DS1 và kết quả LOSO](../research/DS1/emg_pipeline/reports/STATUS_AND_ROADMAP.md), [chẩn đoán bước 0b](../research/DS1/emg_pipeline/reports/diag_low_subjects.md).
8. [Bài mô tả dữ liệu DS1 và DS2](https://doi.org/10.3390/data10120194); nhóm đồ án, [kết quả DS2 v1.0–v1.5](../research/DS2/DS2_RESEARCH_RESULTS.md).
9. Nhóm đồ án. [Dự thảo giao thức thu và đánh giá](EXPERIMENT_PROTOCOL.md), chưa phê duyệt thu trên người.
10. Nhóm đồ án. [Nhật ký đo DS1 trên Raspberry Pi](../research/DS1/artifacts/emg_pipeline/Pi_deployment_result.txt).
