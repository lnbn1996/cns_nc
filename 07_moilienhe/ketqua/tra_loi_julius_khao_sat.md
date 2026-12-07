## Kết quả chính

**Không đủ bằng chứng về mối liên hệ ở bất kỳ cặp nào được yêu cầu trước.** Hai cặp khám phá có bằng chứng về tương quan thuận ngay cả sau hiệu chỉnh Holm: mức sẵn sàng dùng gợi ý AI với mức chấp nhận AI phân tích dữ liệu đã ẩn danh; và mức đồng ý rằng hủy miễn phí giúp dễ quyết định đặt phòng với mức coi trọng chính sách hủy.

Phân tích gồm **81/113 người** đã đặt phòng trong 12 tháng qua. Trong số đó, **42 người từng hủy hoặc đổi lịch (51,9%)** và 39 người chưa từng. Không có dữ liệu thiếu ở các biến được kiểm định. Tỷ lệ này tính theo **người**, không phải theo lượt đặt phòng.

## 1. Các cặp kiểm định theo yêu cầu

Tất cả kiểm định đều hai phía, với ngưỡng 0,05. Các bảng nhiều hàng có ô kỳ vọng dưới 5 được kiểm định Fisher chính xác mở rộng, giữ nguyên nhóm và liệt kê các bảng có cùng tổng biên. Với các kênh, dùng Fisher chính xác 2×2. Với Mann–Whitney và Spearman, p-value được ước lượng bằng 99.999 hoán vị để xử lý các điểm đồng hạng. Bảng cuối trình bày cả p thô và p hiệu chỉnh Holm trên toàn bộ 13 phép thử.

### Nhóm tuổi và thời gian đặt trước × từng hủy/đổi lịch

Các ô dưới đây là số người.

| Biến | Nhóm | Chưa từng | Từng | Tổng |
|---|---|---:|---:|---:|
| Nhóm tuổi | 18–24 | 14 | 19 | 33 |
| | 25–34 | 19 | 17 | 36 |
| | 35–44 | 5 | 6 | 11 |
| | 45 trở lên | 1 | 0 | 1 |
| Thời gian đặt trước | Trong ngày | 3 | 6 | 9 |
| | 1–3 ngày | 21 | 18 | 39 |
| | 4–7 ngày | 9 | 11 | 20 |
| | 8–30 ngày | 4 | 6 | 10 |
| | Trên 30 ngày | 2 | 1 | 3 |

- **Nhóm tuổi: không đủ bằng chứng về mối liên hệ** (p = 0,6634; Cramér’s V = 0,151). Nhóm từ 45 tuổi chỉ có một người, nên 0/1 không phải là ước lượng đáng tin cậy về tỷ lệ của nhóm tuổi này. **Mức chắc chắn: thấp.**
- **Thời gian đặt trước: không đủ bằng chứng về mối liên hệ** (p = 0,7442; V = 0,159). Chênh lệch tỷ lệ quan sát được không đi kèm bằng chứng thống kê, và nhóm đặt trước trên 30 ngày chỉ có ba người. **Mức chắc chắn: thấp.**

{image_urls_dict['d7f1df5c']}

### Từng kênh đặt × từng hủy/đổi lịch

Mỗi kênh là một biến có/không riêng. Câu trả lời chỉ được tách theo `;`, nên các tên chứa dấu phẩy vẫn được giữ nguyên. Một người có thể xuất hiện ở nhiều nhóm “Có chọn”. OR là tỷ số odds từng hủy/đổi lịch của người **có chọn** so với người **không chọn** kênh đó.

| Kênh | Có chọn: chưa từng / từng | Không chọn: chưa từng / từng | p Fisher | OR |
|---|---:|---:|---:|---:|
| Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka | 21 / 28 | 18 / 14 | 0,2634 | 1,714 |
| Website hoặc ứng dụng của khách sạn | 16 / 13 | 23 / 29 | 0,3645 | 0,644 |
| Gọi điện hoặc nhắn tin | 25 / 18 | 14 / 24 | 0,0752 | 0,420 |
| Qua công ty hoặc đại lý du lịch | 3 / 4 | 36 / 38 | 1,0000 | 1,263 |
| Khác | 1 / 2 | 38 / 40 | 1,0000 | 1,900 |

**Không đủ bằng chứng về mối liên hệ đối với từng kênh.** Gọi điện hoặc nhắn tin có p thô nhỏ nhất, nhưng vẫn trên 0,05 và tăng lên 0,8277 sau hiệu chỉnh. **Mức chắc chắn: vừa** đối với ba kênh phổ biến hơn; **thấp** đối với đại lý và kênh khác vì chỉ có 7 và 3 người chọn.

### Mức coi trọng chính sách hủy và c09 × từng hủy/đổi lịch

| Biến | Nhóm | Điểm 1 | Điểm 2 | Điểm 3 | Điểm 4 | Điểm 5 | n | Trung vị |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| c10_chinh_sach_huy | Chưa từng | 1 | 0 | 6 | 16 | 16 | 39 | 4 |
| | Từng | 0 | 2 | 9 | 17 | 14 | 42 | 4 |
| c09: Hủy miễn phí giúp dễ quyết định đặt | Chưa từng | 0 | 1 | 6 | 4 | 28 | 39 | 5 |
| | Từng | 0 | 0 | 5 | 8 | 29 | 42 | 5 |

- **c10_chinh_sach_huy: không đủ bằng chứng cho thấy điểm khác nhau giữa hai nhóm.** Hai nhóm có cùng trung vị; Mann–Whitney cho U = 727, p = 0,3548 và tương quan lưỡng phân theo hạng \(r_{rb}=-0,112\). **Mức chắc chắn: vừa.**
- **c09: không đủ bằng chứng cho thấy điểm khác nhau giữa hai nhóm.** Điểm tập trung ở mức 5 trong cả hai nhóm; U = 817, p = 1,0000 và \(r_{rb}=-0,002\). Sự tập trung ở mức cao **hạn chế khả năng phân biệt hai nhóm**. **Mức chắc chắn: vừa.**

Dấu âm của \(r_{rb}\) biểu thị nhóm từng hủy/đổi lịch có xu hướng xếp hạng thấp hơn nhóm chưa từng; dấu âm tự nó không chứng minh có khác biệt.

### Số lần đặt trong 12 tháng × sẵn sàng dùng gợi ý AI

| Số lần đặt | Điểm 1 | Điểm 2 | Điểm 3 | Điểm 4 | Điểm 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| 1–2 | 1 | 3 | 17 | 13 | 14 | 48 |
| 3–5 | 0 | 1 | 5 | 9 | 7 | 22 |
| 6 trở lên | 0 | 2 | 3 | 3 | 3 | 11 |

**Không đủ bằng chứng về mối liên hệ đơn điệu giữa số lần đặt và mức sẵn sàng dùng gợi ý AI.** Spearman \(\rho=0,035\), gần 0 trong mẫu, và p = 0,7535. Nhóm đặt từ 6 lần trở lên chỉ có 11 người. **Mức chắc chắn: vừa.**

{image_urls_dict['ce419610']}

## 2. Ba cặp khám phá

Trong hai bảng Likert dưới đây, mỗi hàng là số người ở từng mức điểm của biến thứ hai, theo thứ tự từ 1 đến 5.

| Cặp biến | Điểm biến thứ nhất | Số người ở điểm 1 / 2 / 3 / 4 / 5 của biến thứ hai | n |
|---|---:|---:|---:|
| c12 Sẵn sàng dùng gợi ý AI × c13 Chấp nhận AI phân tích dữ liệu đã ẩn danh | 1 | 1 / 0 / 0 / 0 / 0 | 1 |
| | 2 | 0 / 4 / 2 / 0 / 0 | 6 |
| | 3 | 1 / 0 / 13 / 6 / 5 | 25 |
| | 4 | 0 / 1 / 2 / 18 / 4 | 25 |
| | 5 | 0 / 0 / 1 / 3 / 20 | 24 |
| c09 Hủy miễn phí giúp dễ quyết định đặt × c10_chinh_sach_huy | 1 | 0 / 0 / 0 / 0 / 0 | 0 |
| | 2 | 0 / 0 / 0 / 1 / 0 | 1 |
| | 3 | 0 / 0 / 7 / 4 / 0 | 11 |
| | 4 | 0 / 0 / 1 / 9 / 2 | 12 |
| | 5 | 1 / 2 / 7 / 19 / 28 | 57 |

| Loại chuyến đi (c06) | Chưa từng hủy/đổi lịch | Từng | Tổng |
|---|---:|---:|---:|
| Cá nhân hoặc cặp đôi | 15 | 11 | 26 |
| Công tác | 4 | 5 | 9 |
| Gia đình | 13 | 12 | 25 |
| Nhóm bạn | 7 | 14 | 21 |

- **c12 × c13: có bằng chứng về tương quan thuận trong mẫu.** Điểm cao ở hai câu thường đi cùng nhau; Spearman \(\rho=0,683\), p hoán vị = 0,00001 và p Holm = 0,00013. **Mức chắc chắn: cao trong mẫu**, không phải cho toàn bộ khách đặt phòng.
- **c09 × c10_chinh_sach_huy: có bằng chứng về tương quan thuận trong mẫu.** Người đồng ý hơn rằng hủy miễn phí giúp dễ quyết định đặt cũng có xu hướng coi trọng chính sách hủy hơn; \(\rho=0,367\), p = 0,00066 và p Holm = 0,00792. Hai câu có nội dung gần nhau và điểm c09 tập trung ở mức 5. **Mức chắc chắn: vừa.**
- **c06 × từng hủy/đổi lịch: không đủ bằng chứng về mối liên hệ.** Tỷ lệ quan sát ở nhóm bạn cao hơn các nhóm còn lại, nhưng kiểm định chung không có ý nghĩa (p = 0,4054; V = 0,192). **Mức chắc chắn: thấp**, do có nhóm nhỏ và đây là phân tích khám phá.

**Tương quan không phải nhân quả.** Đây là khảo sát tự báo cáo trên mẫu thuận tiện. Kết quả không cho biết việc chọn kênh, đặt sớm hay coi trọng chính sách hủy có làm thay đổi hành vi hủy/đổi lịch hay không. “Không đủ bằng chứng” cũng không có nghĩa là đã chứng minh không có liên hệ. Mức chắc chắn dưới đây phản ánh độ vững của diễn giải **trong mẫu**, không phải khả năng suy rộng.

## Bảng tổng hợp

`p_value` ghi **p thô / p Holm**. `co_y_nghia` dựa trên p Holm ở ngưỡng 0,05. Với các hàng về hủy/đổi lịch, số đếm trong `so_lieu_chinh` ghi theo thứ tự **từng/tổng**.

| stt | bien_1 | bien_2 | kiem_dinh | so_lieu_chinh | p_value | do_manh | co_y_nghia | muc_chac_chan |
|---:|---|---|---|---|---|---|---|---|
| 1 | c01 Nhóm tuổi | Từng hủy/đổi lịch | Fisher chính xác 4×2 | Theo thứ tự tuổi: 19/33; 17/36; 6/11; 0/1 | 0,6634 / 1,0000 | V = 0,151 | không | thấp |
| 2 | c05 Ứng dụng/trang đặt phòng | Từng hủy/đổi lịch | Fisher 2×2 | Có chọn 28/49; không chọn 14/32 | 0,2634 / 1,0000 | OR = 1,714 | không | vừa |
| 3 | c05 Website/ứng dụng khách sạn | Từng hủy/đổi lịch | Fisher 2×2 | Có chọn 13/29; không chọn 29/52 | 0,3645 / 1,0000 | OR = 0,644 | không | vừa |
| 4 | c05 Gọi điện/nhắn tin | Từng hủy/đổi lịch | Fisher 2×2 | Có chọn 18/43; không chọn 24/38 | 0,0752 / 0,8277 | OR = 0,420 | không | vừa |
| 5 | c05 Công ty/đại lý du lịch | Từng hủy/đổi lịch | Fisher 2×2 | Có chọn 4/7; không chọn 38/74 | 1,0000 / 1,0000 | OR = 1,263 | không | thấp |
| 6 | c05 Kênh khác | Từng hủy/đổi lịch | Fisher 2×2 | Có chọn 2/3; không chọn 40/78 | 1,0000 / 1,0000 | OR = 1,900 | không | thấp |
| 7 | c04 Thời gian đặt trước | Từng hủy/đổi lịch | Fisher chính xác 5×2 | Từ trong ngày đến trên 30 ngày: 6/9; 18/39; 11/20; 6/10; 1/3 | 0,7442 / 1,0000 | V = 0,159 | không | thấp |
| 8 | c10_chinh_sach_huy | Từng hủy/đổi lịch | Mann–Whitney, hoán vị | Trung vị 4 và 4; U = 727 | 0,3548 / 1,0000 | \(r_{rb}=-0,112\) | không | vừa |
| 9 | c09 Hủy miễn phí giúp dễ quyết định đặt | Từng hủy/đổi lịch | Mann–Whitney, hoán vị | Trung vị 5 và 5; U = 817 | 1,0000 / 1,0000 | \(r_{rb}=-0,002\) | không | vừa |
| 10 | c03 Số lần đặt | c12 Sẵn sàng dùng gợi ý AI | Spearman, hoán vị | n theo thứ tự số lần đặt: 48; 22; 11 | 0,7535 / 1,0000 | \(\rho=0,035\) | không | vừa |
| 11 | c12 Sẵn sàng dùng gợi ý AI | c13 Chấp nhận AI phân tích dữ liệu đã ẩn danh | Spearman, hoán vị | n = 81; 20 người chấm 5 ở cả hai câu | 0,00001 / 0,00013 | \(\rho=0,683\) | **có** | cao |
| 12 | c09 Hủy miễn phí giúp dễ quyết định đặt | c10_chinh_sach_huy | Spearman, hoán vị | n = 81; 28 người chấm 5 ở cả hai câu | 0,00066 / 0,00792 | \(\rho=0,367\) | **có** | vừa |
| 13 | c06 Loại chuyến đi | Từng hủy/đổi lịch | Fisher chính xác 4×2 | Cá nhân/cặp đôi 11/26; công tác 5/9; gia đình 12/25; nhóm bạn 14/21 | 0,4054 / 1,0000 | V = 0,192 | không | thấp |