# Nhận xét – Kỹ năng 2: Gom nhóm khách hàng (k-Means, KNIME)

> Mọi số lấy từ `ketqua/` và ảnh trong `hinh/`. Số trong ngoặc vuông [ ] là tên file nguồn.

## 1. Thiết lập (cho mục 3.5.2 báo cáo)

- **Công cụ:** KNIME Analytics Platform 5.12.0 (miễn phí). Workflow `workflow/gomnhom.knwf` (kèm kết quả đã chạy) [`hinh/01_workflow.png`].
- **Dữ liệu:** `98_data/hotel_bookings_clean.csv`, 119.203 lượt. Row Filter giữ `adr` > 0 (bỏ phòng tặng hoặc giá 0) → **117.393 lượt**, tỷ lệ hủy 37,5%. Bước lọc này cũng loại luôn lượt ngoại lai 55 khách và lượt 0 đêm.
- **5 biến gom nhóm:** `lead_time` (số ngày đặt trước), `adr` (giá phòng trung bình/đêm), `total_of_special_requests`, `total_nights`, `total_guests`.
- **5 biến chỉ dùng để mô tả nhóm** (không đưa vào k-Means): `is_canceled`, `hotel` (thành cột `la_city`), `market_segment`, `customer_type`, `deposit_type`. Không đưa `is_canceled` vào gom nhóm, để tỷ lệ hủy của mỗi nhóm là kết quả quan sát được, không phải tiêu chí chia nhóm.
- **Chuẩn hóa:** Normalizer z-score cho 5 biến. Bắt buộc phải chuẩn hóa vì thang đo chênh nhau rất lớn: `lead_time` 0–709 so với yêu cầu đặc biệt 0–5. Không chuẩn hóa thì k-Means gần như chỉ chia theo `lead_time` và `adr`.
- **k-Means:** k = 3, 4, 5, 6; khởi tạo ngẫu nhiên (Random initialization), seed 42, tối đa 99 vòng lặp [`hinh/pl_06_kmeans_cau_hinh.png`].
- **Chọn k:** Silhouette Coefficient trên mẫu 10.000 lượt (Row Sampler, seed 42) [`hinh/02_silhouette_k3–k6.png`], đối chiếu với đồ thị SSE theo k (phương pháp khuỷu tay – elbow method) và Silhouette tính bằng Python cho k = 2–8 [`hinh/03_chon_k.png`]. Đồ thị SSE giảm đều, không có điểm gãy (khuỷu) rõ, nên **Silhouette là tiêu chí chính**, SSE chỉ dùng để tham khảo.
- **Mô tả nhóm:**
  - 2 Denormalizer đưa số về đơn vị gốc: một cho bảng tâm nhóm, một cho bảng dữ liệu;
  - GroupBy theo `Cluster`: trung bình, trung vị, số lượt, tỷ lệ hủy, tỷ lệ City Hotel. Phải nâng *Maximum unique values per group* từ 10.000 lên 100.000, nếu không cột trung vị bị bỏ trống vì nhóm nào cũng lớn hơn 10.000 lượt;
  - 2 Pivot theo `market_segment` và `deposit_type`.
- **Biểu đồ:**
  - Scatter Plot `lead_time` × `adr`, tô màu theo nhóm. Màu gắn bằng Color Palette Designer + Color Designer (Apply), do KNIME 5.12 đã thay node Color Manager;
  - Bar Chart tỷ lệ hủy và số lượt;
  - Box Plot (Condition column = `Cluster`) cho `lead_time`, `adr`, `total_nights`.

## 2. Chọn số nhóm k (cho mục 4.3)

| k | Silhouette KNIME | Silhouette Python | Nhóm nhỏ nhất (KNIME) | Nhóm tách thêm so với k − 1 |
|---|---|---|---|---|
| 3 | 0,232 | 0,229 | 24,5% | – |
| 4 | 0,207 | 0,227 | 16,7% | Đi một mình |
| 5 | 0,231 | 0,247 | 10,8% | Ở dài ngày |
| **6** | **0,260** | **0,257** | 9,4% | Nhiều yêu cầu đặc biệt |
| 7 | – | 0,242 | – | – |
| 8 | – | 0,241 | – | – |

[`ketqua/silhouette_theo_k.csv`, `python_sse_silhouette.csv`, `so_luot_theo_k.csv`]

- **Chọn k = 6.** Silhouette cao nhất ở cả hai công cụ (0,260 và 0,257). Từ k = 7, Silhouette giảm lại. Đồ thị SSE theo k không có khuỷu rõ, chỉ giảm chậm dần sau k = 6, nên không dùng làm căn cứ chính.
- Không có nhóm nào nhỏ hơn 9,4%, và nhóm nào cũng diễn giải được. Mỗi lần tăng k chỉ tách thêm đúng 1 nhóm có ý nghĩa, nên cấu trúc nhóm ổn định.
- **Silhouette 0,26 là mức cấu trúc yếu đến trung bình**: các nhóm có ranh giới nhưng chồng lấn nhau, thấy rõ ở góc trái dưới của biểu đồ phân tán. Đây là đặc điểm thường gặp của dữ liệu hành vi khách hàng, vốn biến thiên liên tục chứ không chia thành cụm tách biệt. Vì vậy nên coi 6 nhóm là **phân khúc để hành động**, không phải 6 loại khách tách bạch hoàn toàn.
- Silhouette từng nhóm (k = 6): C4 0,340 và C5 0,332 tách rõ nhất; C3 0,115 và C2 0,121 chồng lấn nhiều nhất.
- KNIME k = 4 cho Silhouette thấp hơn Python (0,207 so với 0,227) vì KNIME chỉ khởi tạo ngẫu nhiên 1 lần, còn scikit-learn chạy k-means++ 10 lần rồi giữ lần tốt nhất. Ở k = 6 hai công cụ cho kích thước nhóm gần như trùng nhau, lệch tối đa 17 lượt mỗi nhóm, nên kết quả không phụ thuộc vào công cụ.

## 3. Đặc điểm 6 nhóm (cho mục 4.3)

Nguồn: `ketqua/knime_dac_diem_nhom.csv` (CSV Writer sau GroupBy, khớp `dac_diem_nhom.csv`) [`hinh/04_groupby_dac_diem_nhom.png`, `13_ho_so_nhom.png`].

| Nhóm | Số lượt (%) | Đặt trước TB / trung vị (ngày) | adr TB (trung vị) | Yêu cầu đặc biệt | Số đêm TB (trung vị) | Số khách | Tỷ lệ hủy | City Hotel |
|---|---|---|---|---|---|---|---|---|
| C0 | 13.162 (11,2%) | 86 / 61 | 113 (108) | **2,23** | 3,5 (3) | 2,1 | **21,2%** | 66% |
| C1 | 45.571 (38,8%) | 59 / 47 | 96 (93) | 0,37 | 2,7 (3) | 2,0 | 35,1% | 72% |
| C2 | 12.158 (10,4%) | 82 / 62 | **188 (185)** | 0,66 | 3,8 (3) | **3,1** | 40,5% | 57% |
| C3 | 11.032 (9,4%) | 136 / 130 | 91 (85) | 0,49 | **8,8 (7)** | 2,0 | 34,5% | **27%** |
| C4 | 17.583 (15,0%) | **294 / 279** | 85 (85) | 0,20 | 2,9 (3) | 1,9 | **64,6%** | 80% |
| C5 | 17.887 (15,2%) | 46 / **18** | 85 (80) | 0,21 | 2,2 (2) | **1,0** | 28,7% | 70% |
| Chung | 117.393 | 105 / 71 | 103 (95) | 0,57 | 3,5 (3) | 2,0 | 37,5% | 66,5% |

Kênh đặt phòng và loại đặt cọc [`ketqua/pivot_kenh_dat_phong.csv`, `pivot_loai_dat_coc.csv`; `hinh/15_kenh_dat_phong_nhom.png`]:

| Nhóm | Kênh chính | Non Refund trong nhóm | Phần của nhóm trong tổng số Non Refund |
|---|---|---|---|
| C0 | Online TA 82% | 0,0% (1 lượt) | 0,0% |
| C1 | Online TA 51%, Offline TA/TO 20%, Groups 15% | 10,3% | 32,2% |
| C2 | Online TA 76%, Direct 17% | 0,5% | 0,4% |
| C3 | Online TA 44%, **Offline TA/TO 37%** | 3,3% | 2,5% |
| C4 | **Groups 48%**, Offline TA/TO 31% | **40,9%** | **49,3%** |
| C5 | Online TA 26%, Offline 22%, **Corporate 21%** | 12,7% | 15,5% |

Quốc gia và khách quay lại. Nhánh riêng: Column Filter lấy `country`, `is_repeated_guest` từ CSV Reader → Joiner theo RowID với bảng có `Cluster` (117.393 lượt) → Rule Engine `la_PRT` → GroupBy. Column Filter đầu workflow giữ nguyên nên k-Means không đổi. [`ketqua/knime_prt_khach_quay_lai.csv`, `hinh/17_groupby_prt_khach_quay_lai.png`]

PRT là mã quốc gia ISO 3 chữ cái của Bồ Đào Nha. Cả hai khách sạn đều ở Bồ Đào Nha, nên PRT là **khách trong nước**. Đây là quốc gia ghi trên lượt đặt; với lượt bị hủy, khách sạn có thể chưa kiểm lại, nên không chắc là quốc tịch thật của khách.

| Nhóm | PRT (khách trong nước) | Khách quay lại |
|---|---|---|
| C0 | 23,7% | 2,9% |
| C1 | 37,4% | 1,4% |
| C2 | 27,2% | 0,7% |
| C3 | 27,1% | 0,8% |
| C4 | **59,1%** | 1,2% |
| C5 | 56,9% | **10,3%** |
| Chung | 40,1% | 2,8% |

## 4. Tên gọi và diễn giải từng nhóm

**C0 – Khách chu đáo, nhiều yêu cầu đặc biệt** (11,2%)
- Trung bình 2,23 yêu cầu đặc biệt mỗi lượt, gấp khoảng 4 lần mức chung; giá phòng khá cao (113).
- Đặt gần như hoàn toàn qua Online TA (82%) và không dùng Non Refund; chủ yếu khách quốc tế (PRT 23,7%, thấp nhất).
- **Hủy ít nhất: 21,2%.** Khách đã bỏ công ghi yêu cầu riêng (giường, tầng, phòng yên tĩnh…) thì đã gắn bó với chuyến đi. Điều này khớp Kỹ năng 1: không có yêu cầu đặc biệt là một nhánh dự đoán hủy (63,0%).

**C1 – Khách phổ thông** (38,8%)
- Nhóm lớn nhất, mọi chỉ số gần mức chung: đặt trước khoảng 1,5 tháng, 2 khách, 2–3 đêm, giá 96.
- Đến từ đủ các kênh. Tỷ lệ hủy 35,1% gần mức chung; bỏ lượt Non Refund thì còn 27,8%.

**C2 – Gia đình hoặc nhóm đông, giá cao** (10,4%)
- Giá cao nhất (188, gần gấp đôi mức chung), 3,1 khách mỗi phòng, chủ yếu đặt online (76%), phần lớn là khách quốc tế (PRT 27,2%).
- **Tỷ lệ hủy 40,5% và gần như không do Non Refund**: bỏ Non Refund vẫn hủy 40,2%. Đây là nhóm **rủi ro hủy thật**, có thể do so sánh giá rồi đặt lại ở nơi rẻ hơn (giả thuyết, dữ liệu không đủ để kiểm chứng).

**C3 – Nghỉ dưỡng dài ngày** (9,4%)
- Ở trung bình 8,8 đêm (trung vị 7, đáy râu biểu đồ hộp khoảng 6 đêm) [`hinh/12_box_total_nights_knime.png`]; đặt trước khoảng 4 tháng.
- 73% ở Resort Hotel, 37% qua đại lý tour offline: kiểu kỳ nghỉ trọn gói.
- Tỷ lệ hủy 34,5%, dưới mức chung.

**C4 – Đặt rất sớm, chủ yếu đặt khối** (15,0%)
- Đặt trước trung bình 294 ngày (trung vị 279). Trên biểu đồ hộp, đáy râu (khoảng 168 ngày) vẫn cao hơn đỉnh hộp của mọi nhóm khác [`hinh/10_box_lead_time_knime.png`]. Giá thấp (85), ít yêu cầu đặc biệt.
- Kênh Groups chiếm 48%; nhóm này chứa **49,3% tổng số lượt Non Refund của toàn bộ dữ liệu**; 59,1% lượt ghi quốc gia PRT (khách trong nước), cao nhất trong 6 nhóm. Kết quả này khớp Kỹ năng 4: 97,2% lượt Non Refund ghi PRT.
- Trên biểu đồ phân tán có **một dải điểm nằm ngang cùng mức giá khoảng 62**, kéo dài từ khoảng 250 đến 630 ngày [`hinh/07_scatter_lead_time_adr_knime.png`]: rất nhiều lượt có cùng mức giá, đúng hình mẫu đặt khối.
- **Tỷ lệ hủy cao nhất: 64,6%, nhưng phần lớn là do các khối Non Refund**: bỏ Non Refund thì còn 40,1%, ngang C2. Kết quả này khớp Kỹ năng 4: Non Refund là dấu hiệu của đặt khối (đại lý giữ chỗ cho đoàn rồi trả lại), không phải nguyên nhân gây hủy.

**C5 – Khách đi một mình, đặt sát ngày** (15,2%)
- Đúng 1 khách mỗi lượt, đặt trước trung vị 18 ngày, ở ngắn nhất (trung vị 2 đêm), giá thấp.
- Corporate 21%, cao nhất trong 6 nhóm; tỷ lệ khách quay lại 10,3%, gấp khoảng 3,5–15 lần các nhóm khác (0,7–2,9%): chân dung khách công tác. 56,9% là khách trong nước, gần bằng C4, nhưng C5 có hồ sơ ngược hẳn C4 (1 khách, đặt sát ngày, hay quay lại), nên đây là khách công tác trong nước, không phải đặt khối.
- Tỷ lệ hủy 28,7%; bỏ Non Refund chỉ còn **18,6%**, thấp nhất.

## 5. Tỷ lệ hủy theo nhóm, trước và sau khi bỏ lượt Non Refund

| Nhóm | Hủy (tất cả) | Hủy (bỏ Non Refund) | Hủy trong lượt Non Refund |
|---|---|---|---|
| C0 | 21,2% | 21,2% | – (1 lượt) |
| C1 | 35,1% | 27,8% | 99,2% |
| C2 | 40,5% | **40,2%** | 96,9% |
| C3 | 34,5% | 32,3% | 99,7% |
| C4 | **64,6%** | 40,1% | 99,9% |
| C5 | 28,7% | **18,6%** | 98,1% |
| Chung | 37,5% | 28,7% | |

Tất cả các cột đều tính bằng nhãn nhóm của KNIME:
- Cột 2: GroupBy ở bước 9b [`ketqua/knime_dac_diem_nhom.csv`, `hinh/14_ty_le_huy_nhom.png`].
- Cột 3: nhánh Row Filter (`deposit_type` ≠ Non Refund, còn 102.807 lượt) → GroupBy → CSV Writer [`ketqua/knime_huy_bo_non_refund.csv`, `hinh/16_groupby_huy_bo_non_refund.png`].
- Cột 4: suy ra từ hai bảng trên và Pivot loại đặt cọc. Số lượt hủy Non Refund = số lượt hủy cả nhóm − số lượt hủy không phải Non Refund; đem chia cho số lượt Non Refund của nhóm.

Python (nhãn scikit-learn ghép theo tâm gần nhất) cho cùng kết quả đến 3 chữ số thập phân.

**Kết luận:**
- Sau khi bỏ hiệu ứng đặt khối, tỷ lệ hủy của các nhóm còn chênh nhau khoảng 22 điểm phần trăm (18,6% đến 40,2%). Hành vi đặt phòng vẫn phân biệt được rủi ro hủy, dù k-Means không hề dùng `is_canceled`.
- Hai nhóm đáng lo nhất về hủy thật là **C2** (giá cao, gia đình) và **C4** (đặt rất sớm).

## 6. Khuyến nghị theo nhóm

| Nhóm | Khuyến nghị | Căn cứ |
|---|---|---|
| C4 – Đặt khối | Quản lý theo **hợp đồng giữ chỗ** với đại lý hoặc đoàn: hạn chót xác nhận danh sách (ví dụ 30–60 ngày trước khi đến), trả lại phòng chưa xác nhận để bán lại, không tính Non Refund là "đã chắc chắn". | Hủy 64,6%; 49,3% tổng số Non Refund; Groups 48% |
| C2 – Gia đình, giá cao | Ưu đãi giữ chân: xác nhận lại 2–4 tuần trước ngày đến, tặng ưu đãi nhỏ (bữa sáng cho trẻ em, nâng hạng) khi khách đặt thẳng với khách sạn. Đây là nhóm doanh thu mỗi lượt cao nhất. | Hủy 40,2% dù gần như không có Non Refund; adr 188 |
| C0 – Nhiều yêu cầu | Khuyến khích khách ghi yêu cầu đặc biệt ngay khi đặt (ô chọn có sẵn trên trang đặt phòng): đây là dấu hiệu cam kết. Đáp ứng đủ yêu cầu để giữ đánh giá tốt trên OTA. | Hủy thấp nhất 21,2%; Online TA 82% |
| C5 – Công tác | Chương trình khách doanh nghiệp, khách quay lại; ít cần chính sách chống hủy. | Hủy 18,6% sau khi bỏ Non Refund; khách quay lại 10,3% |
| C3 – Nghỉ dài ngày | Gói lưu trú dài ngày cho Resort qua đại lý tour; giảm giá theo số đêm. | 8,8 đêm; Resort 73%; Offline TA/TO 37% |
| C1 – Phổ thông | Áp dụng mô hình dự đoán hủy của Kỹ năng 1 cho từng lượt, vì nhóm này quá rộng để có chính sách chung. | 38,8% số lượt; chỉ số gần mức chung |

## 7. Hạn chế

- Silhouette 0,26: các nhóm chồng lấn, nhất là C2 và C3 (Silhouette từng nhóm khoảng 0,12). Ranh giới giữa các nhóm mang tính tương đối.
- k-Means chỉ dùng 5 biến số; các biến định danh như kênh, quốc gia, loại khách chỉ dùng để mô tả nhóm sau khi gom. Nếu đưa các biến này vào (ví dụ bằng k-Prototypes) có thể ra phân khúc khác.
- k-Means nhạy với ngoại lai và giả định nhóm có dạng cầu; KNIME chỉ khởi tạo 1 lần. Đã giảm rủi ro bằng cách đối chiếu Python (k-means++, 10 lần): kết quả trùng.
- Silhouette tính trên mẫu 10.000 lượt, không phải toàn bộ.
- `adr` > 0 đã loại 1.810 lượt (1,5%), gồm phòng tặng; kết luận không áp dụng cho nhóm này.
- Lý giải "so sánh giá rồi hủy" cho C2 và "khách công tác" cho C5 là giả thuyết từ đặc điểm nhóm, dữ liệu không có biến xác nhận trực tiếp.

## 8. So sánh công cụ (gợi ý cho mục 4.9)

| Tiêu chí | KNIME 5.12 | Python (scikit-learn, matplotlib) |
|---|---|---|
| Dựng quy trình | Kéo thả, thấy toàn bộ luồng; dễ trình bày trong báo cáo | Viết mã; cần biết lập trình |
| k-Means | Khởi tạo ngẫu nhiên 1 lần; phải tự chạy nhiều k bằng nhiều node | k-means++, n_init = 10; vòng lặp k = 2–8 chỉ vài dòng |
| Chọn k | Có node Silhouette; không có sẵn đồ thị SSE theo k (elbow method) | Tính SSE và Silhouette, vẽ đồ thị dễ dàng |
| Mô tả nhóm | GroupBy, Pivot, Denormalizer trực quan; có bẫy mặc định (giới hạn 10.000 giá trị làm trung vị bị trống) | groupby/pivot linh hoạt; tính thêm một chỉ số chỉ cần vài dòng, còn KNIME cần một nhánh node riêng (ví dụ hủy khi bỏ Non Refund: Row Filter → GroupBy) |
| Biểu đồ | Scatter, Bar, Box tương tác; đổi tên node Color Manager gây lúng túng; Bar Chart không có đường tham chiếu | Kiểm soát hoàn toàn bố cục, màu, chú thích; phù hợp hình cho báo cáo |
| Kết luận | Phù hợp để dựng và trình bày quy trình | Phù hợp để kiểm chứng và vẽ hình cuối; hai công cụ bổ sung cho nhau |
