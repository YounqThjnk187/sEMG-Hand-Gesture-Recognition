# Chương 7. Tổng hợp kết quả, thảo luận và giới hạn

Chương này đặt ba khảo sát cạnh nhau để trả lời câu hỏi ở cấp hệ thống: một bộ nhận dạng sEMG cần được đánh giá như thế nào để kết quả không chỉ tốt trên cửa sổ phân loại mà còn đáng tin cậy khi phát lệnh? Ba bộ dữ liệu không có cùng số kênh, tần số lấy mẫu, nhãn, giao thức chia tập hoặc vùng chấm điểm. Vì vậy, chương không tính điểm trung bình chung, không xếp hạng trực tiếp ba bộ dữ liệu và không xem một mức accuracy/BA của nguồn này tương đương với nguồn khác. Thay vào đó, nhóm tổng hợp các xu hướng có thể đối chiếu về mặt khái niệm, đồng thời giữ nguyên phạm vi của từng phép đánh giá.

Thông điệp chính là: **không có một chỉ số đơn lẻ nào đủ để mô tả khả năng sử dụng của hệ thống nhận dạng sEMG**. Độ chính xác nhận dạng, khả năng tổng quát hóa sang người mới, hành vi trở về Rest, số lần kích hoạt sai, thời lượng lỗi và độ trễ khởi phát cần được xem xét đồng thời.

## 7.1. Tổng hợp ba khảo sát theo câu hỏi nghiên cứu

Ba khảo sát trả lời những câu hỏi khác nhau và bổ sung cho nhau:

| Khảo sát | Điều dữ liệu cho thấy | Điều chưa thể kết luận |
|---|---|---|
| Ozdemir, 4 kênh, bản ghi liên tục | Hậu xử lý có thể giảm FWR và FER, nhưng không loại bỏ được các đợt sai kéo dài; một số cấu hình còn đánh đổi bằng giảm BA hoặc tăng trễ khởi phát. | Không xác định được thời điểm cơ thực sự trở về nghỉ chỉ từ nhãn giao thức; chưa chứng minh cấu hình nào giải quyết triệt để lỗi kéo dài. |
| DS1, 3 kênh, các lần lặp ngắn | Kết quả trên lần lặp mới của người đã xuất hiện trong huấn luyện cao hơn đáng kể so với trung bình LOSO; khác biệt giữa người lớn và một số lớp có thể sụp ở nhiều mô hình. | Chưa có bằng chứng rằng một mô hình hoặc hiệu chuẩn biên độ có thể giải quyết tổng quát hóa sang người chưa thấy. |
| DS2, 3 kênh, các lần lặp có đoạn nghỉ đầu/cuối | Trong giao thức khác người, cải thiện nhận dạng Active có thể đi kèm FWR cao hơn; số đợt sai giảm không đồng nghĩa tổng số cửa sổ sai hoặc tổng thời lượng sai giảm. | Chưa chứng minh ưu thế thống kê của ba kênh so với hai kênh; chưa biết các đợt chạm giới hạn 1,72 giây sẽ kéo dài bao lâu nếu tiếp tục quan sát. |

Kết quả của Ozdemir cho thấy cần đánh giá chuỗi dự đoán liên tục thay vì chỉ đo accuracy trên cửa sổ. DS1 cho thấy cách chia dữ liệu quyết định câu hỏi mà con số accuracy đang trả lời. DS2 cho thấy các chỉ số nhận dạng và độ tin cậy khi nghỉ có thể biến động theo hướng trái chiều. Các quan sát này không phải phép lặp lại cùng một thí nghiệm; chúng là bằng chứng bổ sung về những khía cạnh khác nhau của một hệ thống.

## 7.2. Tổng quát hóa giữa người dùng: hiệu năng trên người quen không đại diện cho người mới

DS1 cung cấp minh họa rõ nhất về ảnh hưởng của giao thức chia tập. Với phép chia theo lần lặp, Random Forest đạt accuracy 91,78% trên 399 lần lặp kiểm thử, nhưng các cá nhân trong tập kiểm thử cũng đã xuất hiện trong tập huấn luyện. Khi chuyển sang LOSO, accuracy trung bình theo 20 người của Random Forest là 66,43% ± 10,31%, Macro-F1 là 62,57%. Hai con số không phải một phép đo suy giảm trên cùng tập kiểm thử; chúng trả lời hai câu hỏi khác nhau: nhận dạng lần lặp mới của người đã biết và nhận dạng người bị giữ lại hoàn toàn trong từng fold [14].

Độ phân tán theo người và hiện tượng sụp lớp ở 9/20 người cho thấy accuracy trung bình có thể che khuất một lệnh gần như không sử dụng được đối với một số cá nhân. Kết quả này củng cố yêu cầu báo cáo Macro-F1, recall từng lớp và kết quả theo người bên cạnh accuracy. Nó cũng cảnh báo rằng chọn mô hình chỉ dựa trên một giá trị trung bình có thể bỏ qua những trường hợp thất bại quan trọng.

DS2 cho thấy một khoảng cách khác giữa đánh giá trong người và khác người: với A00, BA trong người là 64,39%, trong khi BA khác người là 39,87% [8]. Tuy nhiên, giao thức trong người vẫn chia theo lần lặp của cùng người, không tách phiên đặt lại cảm biến. Do đó, không thể dùng kết quả này để khẳng định hiệu năng sẽ được duy trì sau khi tháo và đặt lại điện cực ở một phiên mới.

Thí nghiệm DS1 bước 0b cũng chưa giải quyết được vấn đề. Hiệu chuẩn oracle làm accuracy trung bình tăng 3,05 điểm phần trăm và Macro-F1 tăng 3,89 điểm phần trăm trên 16 người phát triển, nhưng các kiểm định ghép cặp chưa cho thấy khác biệt có ý nghĩa thống kê ở ngưỡng 0,05; một số người cải thiện, một số người giảm. Hơn nữa, oracle sử dụng thông tin của người kiểm thử và lần chạy còn thay đổi chưa commit, nên chỉ có giá trị chẩn đoán sơ bộ, chưa phải bằng chứng về một quy trình hiệu chuẩn có thể triển khai [15].

**Hàm ý:** nghiên cứu tiếp theo cần phân biệt ít nhất ba tình huống: (1) trial mới của người đã biết; (2) người mới trong cùng điều kiện ghi; và (3) phiên mới sau khi tháo, đặt lại cảm biến. Nếu nguồn lực chỉ cho phép đánh giá một tình huống, báo cáo phải giới hạn kết luận đúng với tình huống đó.

## 7.3. Độ tin cậy khi nghỉ: số đợt sai, số cửa sổ sai và thời lượng lỗi đo những khía cạnh khác nhau

Ở Ozdemir S40, hậu xử lý v9 giảm số cửa sổ Rest bị nhận nhầm từ 6.709 xuống 2.123 và giảm FWR từ 42,85% xuống 13,56%. Số đợt sai giảm từ 836 xuống 54. Tuy nhiên, đợt dài nhất gần như không đổi, từ 18,66 xuống 18,58 giây; thời lượng trung bình mỗi đợt tăng từ 160,50 lên 786,30 ms. Điều này cho thấy giảm số lần lỗi không đồng nghĩa loại bỏ được lỗi kéo dài. Các kết quả này thuộc riêng bản ghi S40 ở W02; không ghép chúng với các kết quả W04/W06 trên S01–S39 thành một phép so sánh trước–sau [12].

DS2 v1.5 thể hiện một dạng đánh đổi khác. Quy trình chọn lồng nhau làm Active→Rest giảm so với A00 và FER trung bình theo người giảm từ 31,02 xuống 21,45 đợt/phút. Tuy nhiên, FWR trung bình theo người tăng từ 6,52% lên 12,03%. Khi tổng hợp số đếm trên toàn bộ 391.212 cửa sổ nghỉ, số cửa sổ sai tăng từ 22.512 lên 39.433 và tổng thời lượng sai quy đổi tăng từ 450,24 lên 788,66 giây. Số đợt giảm từ 3.333 xuống 2.449, trong khi thời lượng trung bình mỗi đợt tăng từ 135,09 lên 322,03 ms [17].

Cần phân biệt hai cách tổng hợp FWR ở DS2. Bảng 13 của Chương 6 báo cáo trung bình tỷ lệ FWR của từng người, trong đó mỗi người có trọng số bằng nhau. Bảng 14 báo cáo FWR gộp từ tổng số cửa sổ sai chia cho tổng số cửa sổ nghỉ, do đó người có nhiều cửa sổ nghỉ đóng góp trọng số lớn hơn. Hai giá trị trả lời hai câu hỏi thống kê khác nhau và không nên thay thế cho nhau.

Một điểm quan trọng khác là 1,72 giây trong DS2 là giới hạn quan sát của đoạn nghỉ cuối gồm 86 bước, không phải ước lượng đầy đủ thời lượng sinh lý của một lỗi. Số lần lặp có đợt sai chạm giới hạn này tăng từ 2 lên 49. Vì không có phần dữ liệu nghỉ tiếp theo trong lần ghi, nhóm không biết các đợt đó sẽ kết thúc khi nào. Tương tự, nhãn Rest trong dữ liệu theo giao thức không chứng minh cơ đã hoàn toàn thư giãn. Muốn đo thời gian trở về nghỉ, nghiên cứu cần ghi cue, có đoạn nghỉ đủ dài sau động tác và nếu khả thi bổ sung một phương pháp tham chiếu độc lập.

Vì vậy, báo cáo hệ thống nên giữ đồng thời:
- **FWR:** tỷ lệ cửa sổ nghỉ bị nhận nhầm; không đồng nhất với phần trăm thời gian thực tế mà người dùng bị kích hoạt sai vì các cửa sổ chồng lấp.
- **FER:** tần suất xuất hiện các đợt sai trên thời gian nghỉ đủ điều kiện.
- **Thời lượng đợt:** thời lượng quy đổi theo số bước sai liên tiếp và bước dịch; không phải thời gian hoạt động sinh lý đã đo trực tiếp.
- **Đợt dài nhất và giới hạn quan sát:** cần ghi rõ khi vùng dữ liệu bị cắt ngắn hoặc kết thúc tại ranh giới trial.

## 7.4. Hiệu chuẩn, cá nhân hóa và số kênh: chưa có giải pháp đơn nhất được xác nhận

Các kết quả hiệu chuẩn chưa ủng hộ kết luận rằng chuẩn hóa biên độ đơn lẻ đủ để giải quyết khác biệt giữa người. Ở DS1, phương án oracle cải thiện trung bình nhưng không đồng đều giữa người và chưa vượt qua các yêu cầu về ý nghĩa thống kê, tính độc lập và tái lập. Ở Ozdemir W06, quy trình chọn lồng nhau chỉ đạt 3/7 tiêu chí khi tổng hợp các phần kiểm thử ngoài; 14 cấu hình mới khảo sát riêng lẻ không có cấu hình nào đạt đồng thời cả bảy tiêu chí. N00_pp vẫn được giữ làm mốc nghiên cứu, không phải phiên bản đã được xác nhận để triển khai [11].

Ở DS2, RMS cố định cải thiện một số kết quả so với phương án không chuẩn hóa, nhưng lựa chọn xác suất tiên nghiệm đồng đều làm tăng BA đồng thời tăng FWR đáng kể. Quy trình chọn lồng nhau v1.5 cải thiện BA và Macro-F1 ở đa số người, song FWR tăng ở cả 20 người và vượt giới hạn đã đặt 0,5193 điểm phần trăm. Vì vậy, nhóm giữ A00 làm tham chiếu thay vì chọn cấu hình có điểm nhận dạng cao hơn nhưng chưa đạt điều kiện về kích hoạt sai [17].

Phân tích số kênh trên DS2 cho thấy CH123 có BA/Macro-F1 39,87/37,38%, còn CH12 đạt 37,90/34,60%. Khoảng ước lượng ghép cặp của chênh lệch BA chứa 0. Kết quả hiện tại chưa chứng minh ba kênh tốt hơn hai kênh một cách có ý nghĩa, cũng không chứng minh hai cấu hình tương đương. Việc giữ ba kênh ở giai đoạn tiếp theo là lựa chọn kỹ thuật để tiếp tục khảo sát trên cùng tập trial và giao thức, không phải kết luận về số kênh tối ưu [8, 17].

**Hàm ý:** hiệu chuẩn nên được tách thành các giả thuyết riêng: chuẩn hóa biên độ, hiệu chuẩn có giám sát, thích nghi theo phiên và thích nghi sau khi đặt lại cảm biến. Các phép thử cần có ngân sách hiệu chuẩn được cố định trước, không sử dụng thông tin từ tập kiểm thử để tạo thang đo hoặc chọn cấu hình.

## 7.5. Đánh đổi giữa nhận dạng động tác và độ tin cậy phát lệnh

Ba khảo sát cho thấy tối ưu hóa một chỉ số có thể làm suy giảm khía cạnh khác. Ở Ozdemir, PP7 v9 giảm FWR/FER mạnh nhưng BA giảm so với LDA thô và trễ khởi phát p95 tăng. Ở DS2, A01 nâng BA khác người từ 39,87% lên 44,59% nhưng FWR tăng từ 6,52% lên 21,44%. Ở v1.5, quy trình chọn lồng nhau tăng BA và Macro-F1 nhưng FWR trung bình theo người tăng, vượt ngưỡng chấp nhận đã định [11, 17].

Các kết quả này không có nghĩa phải ưu tiên Rest hơn mọi cử chỉ hoặc ngược lại. Chúng cho thấy ngưỡng chấp nhận phải gắn với cách hệ thống được sử dụng. Với giao diện điều khiển, một lệnh bị bỏ sót có thể gây bất tiện; một lệnh tự kích hoạt khi người dùng không chủ định có thể gây hậu quả khác. Do đó, nhóm cần xác định trước chi phí tương đối của false activation, false rejection, độ trễ và trạng thái không chắc chắn. Không nên chọn cấu hình sau khi xem kết quả chỉ bằng cách tối đa hóa accuracy hoặc BA.

Ở giai đoạn tiếp theo, quyết định mô hình nên dựa trên một bộ tiêu chí đa chiều được khóa trước: Macro-F1/BA và recall từng lớp; FWR, FER và phân bố thời lượng đợt sai; độ trễ khởi phát và thời gian trở về Rest; tỷ lệ mất mẫu; cùng tài nguyên tính toán. Cần báo cáo kết quả theo từng người và từng phiên, bên cạnh chỉ số gộp.

## 7.6. Phạm vi chuyển giao sang Raspberry Pi và MyoWare

Các kết quả ở Chương 4–6 chủ yếu là đánh giá ngoại tuyến trên dữ liệu công khai. Chúng không chứng minh rằng cùng quy trình sẽ hoạt động tương đương với tín hiệu từ ba cảm biến MyoWare, vị trí điện cực của nhóm hoặc đường truyền Arduino–Raspberry Pi. Bằng chứng trên Pi hiện được giới hạn ở phát lại dữ liệu đã có và benchmark tính toán; chưa có phép đo đầy đủ từ thu tín hiệu trực tiếp đến xuất quyết định. Do đó, không sử dụng các kết quả ngoại tuyến để tuyên bố hệ thống MyoWare đã đạt thời gian thực.

Khi chuyển sang phần cứng, nhóm cần giữ riêng ba tầng bằng chứng: (1) phát lại ngoại tuyến để kiểm tra tính nhất quán phần mềm; (2) benchmark tính toán trên Pi với đầu vào và mô hình được mô tả rõ; (3) thu trực tiếp để đo tốc độ lấy mẫu thực, độ lệch giữa kênh, jitter, mất mẫu, clipping, độ trễ đầu cuối và hành vi khi nghỉ. Chỉ tầng thứ ba mới trực tiếp kiểm tra toàn chuỗi cảm biến–vi điều khiển–Pi. Việc thử trên người vẫn phụ thuộc kiểm tra an toàn, quy trình đạo đức và phê duyệt tương ứng; không suy ra quyền đo người từ việc thiết bị đã được nhận.

## 7.7. Giới hạn chung và bài học phương pháp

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
