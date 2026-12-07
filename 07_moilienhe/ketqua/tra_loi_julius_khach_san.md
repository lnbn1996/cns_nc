# 10 mối liên hệ về hủy phòng và giá phòng

Trong 30.000 lượt đặt, có **11.249 lượt hủy (37,50%)**. `adr` trung bình là 102,01 EUR/đêm, trung vị là 95,00 EUR/đêm. Phân tích giữ nguyên 429 lượt có `adr = 0`; không giả định đó là giá thiếu hay giá sai.

**Kết luận chính: Loại đặt cọc và số ngày đặt trước nổi bật trong các so sánh hai biến với tỷ lệ hủy. Ngược lại, ADR chỉ có liên hệ rất yếu với việc hủy, dù p-value nhỏ. Về giá theo mùa, chênh lệch giữa hè và các mùa còn lại rõ hơn ở Resort Hotel so với City Hotel.**

## Cách đọc kết quả

- Tỷ lệ hủy dùng tổng số lượt đặt trong từng nhóm làm mẫu số. Mỗi phân tích hủy phòng dùng đủ 30.000 lượt.
- Chi-square Pearson kiểm tra sự khác biệt về tỷ lệ hủy; Cramér’s V đo độ mạnh của liên hệ, không cho biết chiều. Tương quan point-biserial đo liên hệ giữa một biến số và trạng thái hủy 0/1.
- Với ADR theo mùa, Kruskal–Wallis so sánh phân bố giá giữa **bốn mùa**, riêng cho từng khách sạn. Spearman bổ sung độ mạnh và chiều cho tương phản **hè so với ba mùa còn lại**; đó không phải hệ số cho cả bốn mùa. Xuân = tháng 3–5; hè = 6–8; thu = 9–11; đông = 12–2.
- P-value là giá trị danh nghĩa, chưa hiệu chỉnh cho nhiều phép kiểm định. `p < 10⁻³⁰⁰` được dùng khi phần mềm trả về 0 do giới hạn số học, không có nghĩa là p bằng 0. Mức chắc chắn nói về **liên hệ trong mẫu**, không phải về nguyên nhân hay khả năng khái quát sang khách sạn khác. Các kiểm định không điều chỉnh cho khả năng nhiều lượt đặt thuộc cùng khách hoặc cùng đoàn.

## Biểu đồ

**1. Heatmap Spearman giữa các biến số.** Dùng để đọc chiều và độ mạnh của liên hệ đơn biến. `booking_changes` được cập nhật đến lúc nhận phòng hoặc hủy, nên ô tương quan của biến này không phải bằng chứng rằng nó dùng được tại thời điểm đặt.

[[file:01_tuong_quan.png]]

**2. Tỷ lệ hủy theo số ngày đặt trước.** Sáu nhóm có ranh giới ghi trực tiếp trên trục ngang.

[[file:02_huy_theo_lead_time.png]]

**3. Tỷ lệ hủy theo phân khúc thị trường.** Cỡ mẫu dưới mỗi cột giúp phân biệt những nhóm nhỏ như Aviation với những nhóm lớn như Online TA.

[[file:03_huy_theo_phan_khuc.png]]

**4. ADR trung vị theo mùa, tách riêng hai khách sạn.** Hai biểu đồ dùng chung thang giá để so sánh mức chênh lệch theo mùa.

[[file:04_adr_theo_mua.png]]

## Diễn giải từng mối liên hệ

1. **Số ngày đặt trước × hủy phòng — chắc chắn cao.** Tỷ lệ hủy tăng qua cả sáu nhóm, từ 9,99% ở 0–7 ngày lên 64,68% ở trên 365 ngày. Kết quả trên số ngày gốc cũng cùng chiều (`r = 0,289`). **Suy luận: đặt xa ngày đến là một dấu hiệu nhận diện lượt đặt dễ hủy hơn trong mẫu.** Chưa thể nói thời gian chờ gây hủy; phân khúc, mùa đến và loại đặt cọc có thể góp phần tạo ra chênh lệch.

2. **Loại đặt cọc × hủy phòng — chắc chắn cao cho chênh lệch chính.** Non Refund có tỷ lệ hủy 99,48%, so với 28,91% ở No Deposit; đây là Cramér’s V lớn nhất trong các bảng chéo đã xét (`V = 0,477`). **Suy luận: nhãn Non Refund phân biệt hai nhóm rất rõ trong dữ liệu, nhưng không chứng minh chính sách không hoàn tiền làm tăng tỷ lệ hủy.** Cần kiểm tra cách gán nhãn và sự tập trung theo phân khúc hoặc khách sạn trước khi dùng kết quả để đổi chính sách. Refundable chỉ có 40 lượt nên tỷ lệ riêng của nhóm này ít chắc chắn hơn.

3. **Phân khúc thị trường × hủy phòng — chắc chắn cao cho khác biệt tổng thể.** Groups hủy 60,09% so với 14,42% ở Direct; cả hai nhóm có hàng nghìn lượt. **Suy luận: mức chênh lệch chung có thể phản ánh cách các phân khúc đặt phòng và điều kiện đặt phòng khác nhau**, chứ không phải bản thân tên phân khúc gây hủy. Lead time, đặt cọc và cơ cấu khách sạn là các yếu tố có thể gây nhiễu; không nên xếp hạng quá chắc các nhóm nhỏ.

4. **Khách sạn × hủy phòng — chắc chắn cao.** City Hotel hủy 42,45%, Resort Hotel 27,75%, chênh 14,70 điểm phần trăm. **Suy luận: đây là khác biệt giữa hai khách sạn quan sát được, không phải bằng chứng rằng khách sạn đô thị nói chung có tỷ lệ hủy cao hơn resort.** Dữ liệu không tách được loại hình khỏi địa điểm, chính sách, mùa và cơ cấu khách.

5. **Số yêu cầu đặc biệt × hủy phòng — chắc chắn cao về mô tả trong mẫu.** Nhóm không có yêu cầu hủy 48,22%, so với 22,29% ở nhóm có một yêu cầu. Tỷ lệ không giảm đều: nhóm hai yêu cầu là 22,69%. **Suy luận: khác biệt nổi bật nhất là giữa không có và có yêu cầu; chưa có bằng chứng rằng mỗi yêu cầu bổ sung đi kèm một mức giảm đều.** Kênh và phân khúc có thể gây nhiễu. File không cho biết thời điểm từng yêu cầu được ghi; nếu dùng để dự báo lúc đặt, cần xác minh giá trị đã có tại thời điểm đó.

6. **Khách quay lại × hủy phòng — chắc chắn cao về chênh lệch, nhưng liên hệ yếu trên toàn mẫu.** Khách quay lại hủy 15,08%, so với 38,22% ở khách không được ghi nhận là quay lại; `V = 0,083`. **Suy luận: tỷ lệ thấp hơn ở khách quay lại không đồng nghĩa với việc riêng biến này phân biệt tốt lượt hủy trong toàn mẫu.** Khách quay lại chỉ chiếm 935 lượt; khác biệt về kênh, lead time hoặc loại khách có thể giải thích một phần chênh lệch.

7. **Phòng được giao có trùng phòng đã đặt × hủy phòng — chắc chắn cao về mô tả, thấp nếu dùng để dự báo lúc đặt.** Tỷ lệ hủy là 6,11% khi mã phòng khác nhau và 41,97% khi trùng. **Suy luận: chênh lệch có thể phản ánh quy trình giao và ghi nhận phòng, không phải việc đổi phòng làm giảm hủy.** `assigned_room_type` được ghi nhận lúc nhận phòng hoặc hủy, nên đây là nguy cơ rò rỉ dữ liệu trực tiếp. Không dùng biến này hoặc biến “trùng/khác” để dự báo tại thời điểm đặt.

8. **ADR × hủy phòng — chắc chắn cao rằng liên hệ tuyến tính trong mẫu rất yếu.** Nhóm hủy có ADR trung bình 105,48 EUR/đêm, so với 99,93 EUR/đêm ở nhóm không hủy; `r = 0,056`. **Suy luận: p-value rất nhỏ không đồng nghĩa với khả năng phân biệt tốt; ADR riêng lẻ chỉ cho thấy liên hệ tuyến tính rất yếu.** Mùa, khách sạn, loại phòng và phân khúc có thể ảnh hưởng đồng thời đến giá và tỷ lệ hủy.

9. **Mùa đến × ADR tại City Hotel — chắc chắn cao về khác biệt trong mẫu.** ADR trung vị cao nhất vào hè (112,50 EUR/đêm), thấp nhất vào đông (80,00 EUR/đêm); tương quan hạng hè so với ngoài hè là `ρ = 0,180`. **Suy luận: phân bố giá khác nhau theo mùa, nhưng nhãn “mùa hè” chỉ phân biệt giá ở mức hạn chế tại City Hotel.** Loại phòng, phân khúc và cơ cấu các năm trong từng mùa có thể ảnh hưởng kết quả. Kiểm định chung không khẳng định mọi cặp mùa đều khác biệt.

10. **Mùa đến × ADR tại Resort Hotel — chắc chắn cao về khác biệt trong mẫu.** ADR trung vị mùa hè là 154,00 EUR/đêm, so với 50,00–67,50 EUR/đêm ở ba mùa còn lại; `ρ = 0,660` cho hè so với ngoài hè. **Suy luận: mùa hè phân biệt rõ các lượt đặt có giá cao hơn ở Resort Hotel; tương phản quan sát được lớn hơn ở City Hotel.** Đây là so sánh mô tả giữa hai khách sạn, chưa phải kiểm định tương tác. Cơ cấu loại phòng, phân khúc và năm đến có thể góp phần tạo ra chênh lệch.

## Bảng tổng hợp

Trong các dòng về tỷ lệ hủy, số trong ngoặc là `n` của nhóm. Đối với ADR theo mùa, số liệu là trung vị, tính bằng EUR/đêm.

| stt | bien_1 | bien_2 | phep_tinh | so_lieu_chinh | p_value | do_manh (Cramér's V hoặc hệ số tương quan) | muc_chac_chan |
|---:|---|---|---|---|---|---|---|
| 1 | `lead_time` | `is_canceled` | Tỷ lệ theo nhóm ngày; Chi-square; point-biserial trên số ngày gốc | 0–7: 9,99% (4.986); 8–30: 28,28% (4.738); 31–90: 38,33% (7.410); 91–180: 45,30% (6.709); 181–365: 56,32% (5.384); >365: 64,68% (773) | Cả hai < 10⁻³⁰⁰ | V = 0,317; r = +0,289 | Cao: tỷ lệ tăng qua cả sáu nhóm |
| 2 | `deposit_type` | `is_canceled` | Tỷ lệ nhóm; Chi-square | No Deposit: 28,91% (26.310); Non Refund: 99,48% (3.650); Refundable: 27,50% (40) | < 10⁻³⁰⁰ | V = 0,477 | Cao cho hai nhóm chính; thấp hơn với Refundable |
| 3 | `market_segment` | `is_canceled` | Tỷ lệ nhóm; Chi-square | Aviation: 32,84% (67); Complementary: 13,69% (168); Corporate: 19,03% (1.356); Direct: 14,42% (3.066); Groups: 60,09% (5.016); Offline TA/TO: 34,71% (6.081); Online TA: 37,76% (14.246) | < 10⁻³⁰⁰ | V = 0,261 | Cao cho khác biệt tổng thể |
| 4 | `hotel` | `is_canceled` | Tỷ lệ nhóm; Chi-square | City: 42,45% (19.894); Resort: 27,75% (10.106) | 1,80 × 10⁻¹³⁶ | V = 0,144 | Cao cho hai khách sạn trong mẫu |
| 5 | `total_of_special_requests` | `is_canceled` | Tỷ lệ theo nhóm 0, 1, 2, ≥3; Chi-square | 0: 48,22% (17.712); 1: 22,29% (8.282); 2: 22,69% (3.270); ≥3: 16,44% (736) | < 10⁻³⁰⁰ | V = 0,267 | Cao về mô tả; chưa rõ thời điểm ghi nhận |
| 6 | `is_repeated_guest` | `is_canceled` | Tỷ lệ nhóm; Chi-square | Không quay lại: 38,22% (29.065); quay lại: 15,08% (935) | 6,46 × 10⁻⁴⁷ | V = 0,083 | Cao về chênh lệch; độ mạnh thấp |
| 7 | `assigned_room_type` so với `reserved_room_type` | `is_canceled` | Tỷ lệ nhóm trùng/khác; Chi-square | Trùng: 41,97% (26.255); khác: 6,11% (3.745) | < 10⁻³⁰⁰ | V = 0,245 | Cao về mô tả; thấp cho dự báo lúc đặt do rò rỉ |
| 8 | `adr` | `is_canceled` | Trung bình, trung vị; point-biserial | Không hủy (18.751): TB 99,93, trung vị 92,50; hủy (11.249): TB 105,48, trung vị 98,00 | 1,85 × 10⁻²² | r = +0,056 | Cao rằng liên hệ tuyến tính trong mẫu rất yếu |
| 9 | `season` — City Hotel | `adr` | Trung vị; Kruskal–Wallis bốn mùa; Spearman hè so với ngoài hè | Xuân: 104,00 (5.466); hè: 112,50 (6.292); thu: 96,60 (4.919); đông: 80,00 (3.217); H = 1.704,43 | KW < 10⁻³⁰⁰; Spearman = 4,47 × 10⁻¹⁴⁴ | ρ = +0,180 (hè so với ngoài hè) | Cao về khác biệt theo mùa trong mẫu |
| 10 | `season` — Resort Hotel | `adr` | Trung vị; Kruskal–Wallis bốn mùa; Spearman hè so với ngoài hè | Xuân: 67,50 (2.620); hè: 154,00 (3.144); thu: 63,00 (2.333); đông: 50,00 (2.009); H = 4.619,28 | Cả hai < 10⁻³⁰⁰ | ρ = +0,660 (hè so với ngoài hè) | Cao: chênh lệch hè–ngoài hè rõ trong mẫu |