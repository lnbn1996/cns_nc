# Phân tích khảo sát thói quen đặt phòng khách sạn

Trong **81 người đã đặt phòng trong 12 tháng qua**, 68 người (84,0%) đặt trước không quá một tuần và 42 người (51,9%) từng hủy hoặc đổi lịch. Trong nhóm từng hủy hoặc đổi lịch, **thay đổi kế hoạch** là lý do được chọn nhiều nhất (30/42; 71,4%). Đây là kết quả mô tả mẫu khảo sát thuận tiện, không phải ước lượng cho toàn bộ khách đặt phòng tại Việt Nam.

## 1. Làm sạch và mô tả mẫu

- **113 phản hồi, 113 mã duy nhất.** Cả 113 người đều trả lời đủ các câu bắt buộc áp dụng cho mình: 32 người kết thúc đúng nhánh sau c03, còn **81 người hoàn thành nhánh dành cho người đã đặt phòng**. Không tính c14 vào tiêu chí hoàn thành vì đây là câu tự nguyện.
- **42 người từng hủy hoặc đổi lịch**, và cả 42 đều trả lời c08. Các ô trống do rẽ nhánh không được tính là thiếu dữ liệu.
- Đọc CSV theo UTF-8, bỏ khoảng trắng thừa ở đầu và cuối. Với c05, c08 và c11, chỉ tách theo dấu `;`, rồi đếm mỗi lựa chọn tối đa một lần cho mỗi người. Dấu phẩy trong tên kênh đặt phòng và trong “Lễ, Tết” được giữ nguyên. Tổng tỷ lệ ở câu chọn nhiều có thể vượt 100%.

## 2. Tần suất trả lời

Mỗi mục trong cột cuối ghi **số người (tỷ lệ trên mẫu số của câu)**. Dấu `*` chỉ câu chọn nhiều.

| Câu | Mẫu số | Đáp án — số người (%) |
|---|---:|---|
| c01 – Nhóm tuổi | 113 | 18–24: 55 (48,7%); 25–34: 44 (38,9%); 35–44: 12 (10,6%); 45 trở lên: 2 (1,8%) |
| c02 – Nghề nghiệp | 113 | Sinh viên/học viên: 51 (45,1%); Nhân viên: 45 (39,8%); Kinh doanh, tự do: 8 (7,1%); Khác: 9 (8,0%) |
| c03 – Số lần đặt trong 12 tháng | 113 | Chưa lần nào: 32 (28,3%); 1–2: 48 (42,5%); 3–5: 22 (19,5%); 6 trở lên: 11 (9,7%) |
| c04 – Thời gian đặt trước | 81 | Trong ngày: 9 (11,1%); 1–3 ngày: 39 (48,1%); 4–7 ngày: 20 (24,7%); 8–30 ngày: 10 (12,3%); Trên 30 ngày: 3 (3,7%) |
| c05 – Kênh đặt phòng* | 81 | Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka: 49 (60,5%); Website hoặc ứng dụng của khách sạn: 29 (35,8%); Gọi điện hoặc nhắn tin: 43 (53,1%); Qua công ty hoặc đại lý du lịch: 7 (8,6%); Khác: 3 (3,7%) |
| c06 – Loại chuyến đi | 81 | Cá nhân hoặc cặp đôi: 26 (32,1%); Gia đình: 25 (30,9%); Nhóm bạn: 21 (25,9%); Công tác: 9 (11,1%) |
| c07 – Số lần từng hủy hoặc đổi lịch | 81 | Chưa: 39 (48,1%); 1 lần: 30 (37,0%); 2 lần trở lên: 12 (14,8%) |
| c08 – Lý do hủy hoặc đổi lịch* | 42 | Thay đổi kế hoạch: 30 (71,4%); Tìm được giá tốt hơn: 14 (33,3%); Công việc hoặc sức khỏe: 6 (14,3%); Thời tiết hoặc thiên tai: 7 (16,7%); Đặt nhiều nơi để so sánh: 1 (2,4%); Khác: 3 (7,1%) |
| c11 – Thời điểm đi* | 81 | Lễ, Tết: 38 (46,9%); Nghỉ hè (tháng 6–8): 36 (44,4%); Cuối năm: 20 (24,7%); Cuối tuần: 38 (46,9%); Ngày thường: 25 (30,9%) |

## 3. Kết quả Likert

Các cột **1–5** là số người chọn từng mức. Độ lệch chuẩn mẫu dùng mẫu số \(n-1\). Sáu yếu tố c10 được xếp hạng theo điểm trung bình trước khi làm tròn.

| Câu / yếu tố | n | Trung bình | Độ lệch chuẩn mẫu | 1 | 2 | 3 | 4 | 5 | Hạng c10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| c09 – Hủy miễn phí giúp dễ quyết định đặt | 81 | 4,543 | 0,775 | 0 | 1 | 11 | 12 | 57 | — |
| c10 – Hình ảnh thực tế | 81 | 4,617 | 0,561 | 0 | 0 | 3 | 25 | 53 | 1 |
| c10 – Tiện nghi | 81 | 4,519 | 0,726 | 1 | 0 | 5 | 25 | 50 | 2 |
| c10 – Giá | 81 | 4,506 | 0,709 | 0 | 1 | 7 | 23 | 50 | 3 |
| c10 – Vị trí | 81 | 4,370 | 0,766 | 1 | 0 | 8 | 31 | 41 | 4 |
| c10 – Điểm đánh giá | 81 | 4,210 | 0,802 | 0 | 1 | 16 | 29 | 35 | 5 |
| c10 – Chính sách hủy | 81 | 4,099 | 0,875 | 1 | 2 | 15 | 33 | 30 | 6 |
| c12 – Sẵn sàng dùng gợi ý AI | 81 | 3,802 | 0,993 | 1 | 6 | 25 | 25 | 24 | — |
| c13 – Chấp nhận AI phân tích dữ liệu ẩn danh | 81 | 3,938 | 1,029 | 2 | 5 | 18 | 27 | 29 | — |

## 4. Biểu đồ

PDF gồm bảy biểu đồ: tròn cho c04, c06, c07; cột ngang cho c05, c08, c11; và cột chồng 100% cho c10. Mỗi biểu đồ có tiêu đề tiếng Việt, mẫu số và nhãn tỷ lệ. Các đoạn dưới 4% trong biểu đồ c10 không ghi nhãn để tránh chồng chữ; số đếm đầy đủ có trong bảng Likert.

[[file:bieu_do_khao_sat.pdf]]

## 5. Chủ đề từ câu trả lời mở c14

Có **29 ý kiến có nội dung**. Tôi đọc từng ý kiến và gắn nhãn theo nội dung được nêu: chẳng hạn, một ý kiến vừa lo phòng không đúng mô tả vừa lo mất cọc được tính vào cả hai nhóm tương ứng. Mỗi ý kiến chỉ được tính một lần trong mỗi nhóm, nên tổng số lượt gắn nhãn có thể vượt 29. Nhóm cuối gom các ý kiến ít lặp lại để không bỏ sót phản hồi.

| Chủ đề | Số ý kiến | Trích dẫn nguyên văn |
|---|---:|---|
| Giá, phí, tiền cọc, hoàn tiền hoặc chính sách hủy | 10 | “không được hoàn tiền” |
| Độ tin cậy của thông tin, hình ảnh và đánh giá | 9 | “Hình ảnh không đúng thực tế” |
| Bất tiện khi tìm, đặt hoặc trao đổi với nơi lưu trú | 6 | “Phải gọi điện để đặt phòng” |
| Chất lượng phòng, tiện nghi, vệ sinh hoặc dịch vụ | 5 | “Chất lượng dịch vụ và cơ sở vật chất” |
| Thay đổi kế hoạch hoặc lịch trình | 3 | “do sự thay đổi lịch trình bất ngờ” |
| Mối lo khác: an toàn, riêng tư, visa hoặc nỗi lo cá nhân | 3 | “Riêng tư và không an toàn” |

## 6. Nhận xét chính

Mức chắc chắn dưới đây áp dụng cho **diễn giải**, không phải độ chính xác của số đếm trong tệp. Mẫu thuận tiện và số người ở từng nhánh còn nhỏ, nên không dùng các kết quả này để khái quát ra thị trường.

1. **Người đã đặt phòng trong mẫu thường đặt sát ngày ở.** Có 68/81 người (84,0%) đặt trong ngày hoặc trước 1–7 ngày; riêng nhóm 1–3 ngày là 39/81 (48,1%). *Chắc chắn: cao trong mẫu.*
2. **Không nên xem gọi điện hoặc nhắn tin là kênh thứ yếu trong mẫu này.** Có 43/81 người (53,1%) chọn kênh này, so với 49/81 (60,5%) chọn ứng dụng/trang đặt phòng. Vì được chọn nhiều, kết quả không cho biết kênh nào là kênh chính của từng người. *Chắc chắn: vừa.*
3. **Sự linh hoạt khi hủy có vẻ hữu ích cho quyết định đặt, nhưng chưa có bằng chứng rằng nó làm tăng lượt đặt thực tế.** Trong 42 người từng hủy hoặc đổi lịch, 30 người (71,4%) chọn thay đổi kế hoạch. Ở c09, 69/81 người (85,2%) chọn mức 4–5 cho phát biểu về hủy miễn phí. *Chắc chắn: vừa.*
4. **Hình ảnh thực tế là yếu tố nổi bật trong mẫu, nhưng không nên đọc thứ hạng như bằng chứng về chênh lệch rõ rệt giữa các yếu tố dẫn đầu.** Hình ảnh đạt 4,617/5 và 78/81 người chọn mức 4–5; tiện nghi đạt 4,519 và giá đạt 4,506. Ý kiến mở cũng ghi nhận lo ngại về hình ảnh hoặc mô tả không đúng thực tế. *Chắc chắn: vừa.*
5. **Có tín hiệu cởi mở với AI, nhưng chưa thể suy ra mức sử dụng thực tế.** Có 49/81 người (60,5%) chọn mức 4–5 về dùng gợi ý AI và 56/81 (69,1%) chọn mức 4–5 về chấp nhận phân tích dữ liệu đặt phòng ẩn danh. Đây là hai câu hỏi khác nhau, đều đo thái độ tự báo cáo. *Chắc chắn: vừa với thái độ trong mẫu; thấp nếu dự đoán hành vi.*

## 7. Bảng tổng hợp duy nhất cho bước 2–3

Bảng CSV gộp toàn bộ số đếm, tỷ lệ, thống kê Likert và thứ hạng c10. Số đếm và tỷ lệ của mỗi đáp án được lưu thành hai dòng riêng theo đúng bốn cột: `cau | dap_an_hoac_chi_so | gia_tri | mau_so`.

[[file:bang_tong_hop.csv]]