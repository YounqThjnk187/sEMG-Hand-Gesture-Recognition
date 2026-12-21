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

[Tiếp theo](BAO_CAO_CUOI_KY_CHUONG_8_10.md) · [Tài liệu tham khảo](BAO_CAO_CUOI_KY_CHUONG_8_10.md#tài-liệu-tham-khảo)
