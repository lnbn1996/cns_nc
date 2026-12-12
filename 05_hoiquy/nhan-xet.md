# Kỹ năng 5 – Hồi quy giá phòng (ADR): nhận xét

> Trạng thái: **xong** (04/12/2026). Mọi số của mô hình (mục 2–5) lấy từ KNIME (`ketqua/*.csv`, ảnh `hinh/`). Số trong mục 1 tính bằng Python trên `98_data/hotel_bookings_clean.csv`, chỉ để đối chiếu số dòng trước khi chạy KNIME.

## 1. Thiết lập

- **Biến mục tiêu:** `adr` (giá phòng trung bình mỗi đêm, EUR).
- **Biến đầu vào (mô hình gốc):** `lead_time`, `total_nights`, `adults`, `children` (số); `hotel`, `reserved_room_type`, `meal`, `arrival_date_month` (định danh, KNIME tự tạo biến giả). Tháng để dạng chuỗi thay cho `arrival_month_num`, vì giá theo tháng không tăng/giảm đều (cao vào hè), nên mỗi tháng cần hệ số riêng.
- **Chia dữ liệu:** Table Partitioner, 70/30, Draw randomly, seed 42.

### Hai quyết định lọc dữ liệu (đã chốt)

1. **Mô hình chính chỉ dùng lượt không hủy** (`is_canceled = 0`): câu hỏi nghiên cứu 3 hỏi giá phòng của lượt thật sự lưu trú (doanh thu thật); giá của lượt hủy chỉ là giá lúc đặt. Thống nhất với Kỹ năng 3 (doanh thu ước tính chỉ tính lượt không hủy).
   - **Mô hình đối chứng dùng tất cả lượt**, cùng biến, cùng cách chia, để kiểm tra kết quả có phụ thuộc vào cách lọc không. Lý do: bỏ lượt hủy làm lệch dữ liệu không đều giữa hai khách sạn. ADR trung bình (lượt `adr` > 0, `total_nights` > 0):

     | | Không hủy | Hủy |
     |---|---|---|
     | City Hotel | 108,3 | 104,9 |
     | Resort Hotel | 92,9 | 106,6 |

2. **Bỏ loại phòng `L`:** chỉ 6 lượt (4 lượt không hủy), giá rất phân tán (8–200 EUR), lượt không hủy đều được giao loại phòng khác (H, F, A, B). Quá ít để ước lượng hệ số đáng tin; nếu chỉ rơi vào tập kiểm tra thì Regression Predictor gặp giá trị chưa học. Không gộp vào loại khác vì mã loại phòng đã ẩn danh. Áp dụng cho cả hai mô hình.

### Số dòng sau lọc (đối chiếu)

| Mô hình | Row Filter | Số dòng |
|---|---|---|
| Chính | `adr` > 0, `total_nights` > 0, `is_canceled` = 0, `reserved_room_type` ≠ L | 73.383 |
| Đối chứng | `adr` > 0, `total_nights` > 0, `reserved_room_type` ≠ L | 117.387 |

## 2. Kết quả

| Mô hình | Dữ liệu | R² | RMSE | MAE |
|---|---|---|---|---|
| Hồi quy tuyến tính | Không hủy | 0,541 | 31,834 | 23,354 |
| Random Forest (Tree Ensemble Learner, Regression) | Không hủy | 0,648 | 27,875 | 20,769 |
| Hồi quy tuyến tính (đối chứng) | Tất cả lượt | 0,523 | 32,039 | 23,597 |

Mô hình chính (tập kiểm tra 22.015 lượt, `ketqua/chi_so.csv`): adjusted R² = 0,541 (26 biến dự đoán); MSE = 1.013,4; mean signed difference (dự đoán − thật) = −0,357; MAPE = 0,296 (bị đẩy lên do có lượt `adr` rất thấp, chỉ ghi kèm).

Random Forest (Tree Ensemble Learner + Tree Ensemble Predictor (Regression), 100 cây, bootstrap, căn bậc hai số biến mỗi nút, seed 42; cùng tập kiểm tra 22.015 lượt): R² = 0,648 (adjusted 0,648, 8 biến); MSE = 777,0; MSD = −0,039; MAPE = 0,281. So với hồi quy tuyến tính: R² tăng 0,107, RMSE giảm 3,96 EUR (12,4%), MAE giảm 2,58 EUR. Dự đoán trải 45,7–304,7 EUR, độ lệch chuẩn 31,26 (giá thật 47,0), trung bình 102,28 (thật 102,32). Bản đối chiếu Python cho R² ~0,73; chênh lệch có thể do cách xử lý biến định danh (KNIME tách nhị phân trên chuỗi, scikit-learn dùng biến giả) — chỉ ghi nhận, số chính thức lấy từ KNIME.

### Đối chiếu hồi quy tuyến tính bằng Python (`python/doi_chieu_linreg_sklearn.py`)

Cùng bộ lọc (73.383 dòng), cùng 26 biến dự đoán, cùng nhóm tham chiếu với KNIME (City Hotel, phòng A, BB, April), `LinearRegression` của scikit-learn, chia 70/30. Bộ sinh số ngẫu nhiên của hai công cụ khác nhau nên tập kiểm tra không trùng từng dòng; vì vậy chạy 5 seed (42, 7, 123, 2024, 999) để xem độ dao động (`ketqua/python_linreg_chi_so.csv`, `python_linreg_he_so.csv`).

| Công cụ | R² | RMSE | MAE |
|---|---|---|---|
| KNIME (seed 42) | 0,541 | 31,83 | 23,35 |
| Python (seed 42) | 0,541 | 32,06 | 23,55 |
| Python (5 seed) | 0,533–0,541 (TB 0,536) | 32,06–32,75 (TB 32,29) | 23,55–23,92 (TB 23,68) |

- Chỉ số KNIME nằm trong khoảng dao động do cách chia của Python; R² chênh không quá 0,01.
- Hệ số: **27/27 cùng dấu** (kể cả `meal=SC` dương, +2,32 so với +2,51); phần lớn chênh dưới 1 EUR. Chênh lớn nhất ở các nhóm ít lượt (phòng H −3,62; meal FB +2,93; phòng C −2,28; phòng F +2,30), do tập huấn luyện khác nhau.
- Kết luận: kết quả hồi quy tuyến tính của KNIME tái lập được bằng Python; các diễn giải ở mục 3 không phụ thuộc vào công cụ.

### Phần dư (hồi quy tuyến tính, tập kiểm tra 22.015 lượt)

- `phan_du` = giá thật − giá dự đoán (Math Formula): trung bình 0,357; độ lệch chuẩn 31,83; trung vị −2,4; Q1 −19,0; Q3 16,9; nhỏ nhất −184,3; lớn nhất +396,9. Phía dương kéo dài hơn: mô hình đoán thấp ở một số lượt giá rất cao.
- Biểu đồ vẽ trên mẫu 10.000 lượt (Row Sampler, random, seed 42), vì Scatter Plot của KNIME mặc định chỉ vẽ 2.500 dòng đầu.
- `hinh/04_thuc_te_theo_du_doan.png`: điểm đi theo xu hướng tăng nhưng tản rộng; giá dự đoán chỉ trong khoảng ~14–270 EUR trong khi giá thật lên tới ~400 EUR; có nhóm lượt giá thật gần 0 nhưng được đoán 50–150 EUR.
- `hinh/05_phan_du.png`: phần dư xoay quanh 0 nhưng **dạng phễu** (độ tản tăng theo giá dự đoán: phương sai không đều), và có các vệt chéo song song do nhiều lượt cùng một mức giá thật. Hai dấu hiệu này cho thấy quan hệ không hoàn toàn tuyến tính → lý do thử mô hình phi tuyến (Random Forest).

### Sự cố với node Random Forest Learner (Regression) – KNIME 5.12 (04/12/2026)

- Cấu hình: target `adr`, đủ 8 biến, không giới hạn độ sâu, 100 cây, seed 42 (`hinh/pl_10_random_forest_learner_cau_hinh_1.png`, `_2.png`). Khung cấu hình mới không có mục lấy mẫu dòng.
- Dự đoán trên tập kiểm tra (22.015 lượt) bị dồn về giữa: 74,7–174,5 EUR, độ lệch chuẩn 12,7 (giá thật: 1–508, độ lệch chuẩn 47,0).
- Cây có dùng đủ biến, kể cả biến chuỗi (`hinh/pl_10_random_forest_learner_attribute_statistics.png`; số lần tách ở gốc: loại phòng 27, tháng 26, trẻ em 15...).
- Bảng out-of-bag: cả 51.368 dòng đều trống ở dự đoán, phương sai và *model count* (`hinh/pl_10_random_forest_learner_oob_trong.png`) → không lượt nào nằm ngoài mẫu của cây nào, tức mỗi cây học trên toàn bộ dữ liệu, khác định nghĩa Random Forest (bootstrap).
- Đối chiếu Python (scikit-learn, cùng dữ liệu, 70/30, 100 cây; chỉ để chẩn đoán): R² 0,73, độ lệch chuẩn dự đoán ~42–43, kể cả khi chỉ xét 2 biến mỗi nút.
- Xử lý: thay bằng Tree Ensemble Learner (Regression), cấu hình Random Forest thủ công (bootstrap, căn bậc hai số biến, chọn biến khác nhau ở mỗi nút). Điểm này đưa vào phần so sánh công cụ (giới hạn của node "đóng gói sẵn", cần kiểm chứng chéo).

## 3. Diễn giải hệ số (mô hình chính, `ketqua/he_so.csv`)

**Cách đọc:** mỗi hệ số là số EUR mà giá phòng trung bình mỗi đêm (`adr`) tăng (+) hoặc giảm (−) khi biến đó thay đổi, **giữ nguyên các biến khác**. Với biến định danh, hệ số là chênh lệch so với **nhóm tham chiếu**: City Hotel, tháng 4 (April), bữa ăn BB (chỉ ăn sáng), phòng loại A. Hệ số chặn 74,31 là giá ước tính của nhóm tham chiếu khi các biến số bằng 0, nên không có ý nghĩa thực tế riêng.

### 3.1. Từng nhóm biến

| Nhóm biến | Hệ số (EUR/đêm) | Diễn giải |
|---|---|---|
| **Tháng đến** (so với tháng 4) | Tháng 8 +40,16; tháng 7 +29,86; tháng 6 +19,27; tháng 9 +13,47; tháng 5 +10,70; tháng 10 −4,33; tháng 12 −15,79; tháng 3 −18,05; tháng 11 −19,96; tháng 2 −24,65; tháng 1 −26,22 | Yếu tố mùa vụ mạnh nhất: cùng điều kiện, lượt đến tháng 8 đắt hơn tháng 1 khoảng **66 EUR/đêm**. Giá tăng dần từ tháng 5, đỉnh tháng 7–8, giảm từ tháng 9; thấp điểm tháng 11–3. |
| **Loại phòng đặt** (so với A) | H +71,22; G +66,84; F +49,45; C +41,15; E +32,69; D +20,88; B −10,66 | Yếu tố mạnh thứ hai. Các loại G, H đắt hơn A khoảng 67–71 EUR; chỉ B rẻ hơn A. Mã phòng đã được ẩn danh trong bộ dữ liệu nên không biết loại nào là phòng gì, chỉ so sánh được thứ bậc giá. |
| **Bữa ăn** (so với BB) | FB +42,85; HB +22,42; SC +2,51 | Gói ăn đủ 3 bữa (FB) cộng ~43 EUR, nửa gói (HB) ~22 EUR, phù hợp vì giá phòng đã gồm tiền ăn. SC (không ăn) chênh rất nhỏ so với BB (+2,5 EUR), khác kỳ vọng là phải rẻ hơn. **Đã kiểm tra** (`python/kiem_tra_meal_sc.py` → `ketqua/kiem_tra_meal_sc.csv`): dấu dương do mô hình thiếu hai biến liên quan đến cả SC lẫn giá. (1) **Năm đến:** tỷ lệ SC tăng 3,7% (2015) → 9,8% (2016) → 13,7% (2017) trong khi ADR trung bình tăng 92,14 → 98,78 → 113,16 EUR. (2) **Phân khúc:** 81,0% lượt SC thuộc Online TA (BB: 47,7%), mà trong cùng Online TA thì SC rẻ hơn BB (100,82 so với 114,27 EUR). Chạy OLS trên toàn bộ 73.383 lượt: 8 biến như KNIME cho SC +2,53; thêm năm → −1,18; thêm phân khúc → −2,86; thêm cả hai → −5,55 EUR (t = −14,1). Kết luận: khi kiểm soát năm và phân khúc, không kèm bữa **rẻ hơn** BB khoảng 5,5 EUR/đêm, đúng kỳ vọng. |
| **Khách sạn** | Resort Hotel −23,14 | Cùng tháng, loại phòng, bữa ăn, số khách…, Resort Hotel rẻ hơn City Hotel khoảng **23 EUR/đêm**. |
| **Số khách** | mỗi người lớn +15,45; mỗi trẻ em +17,29 | `adr` là giá **cả phòng** mỗi đêm, nên mỗi khách thêm làm giá tăng ~15–17 EUR. |
| **Đặt trước** (`lead_time`) | −0,089 mỗi ngày | Đặt sớm hơn 100 ngày thì giá thấp hơn ~**8,9 EUR/đêm**: phù hợp với giá ưu đãi đặt sớm. |
| **Số đêm** (`total_nights`) | −0,70 mỗi đêm | Ở thêm 7 đêm, giá mỗi đêm thấp hơn ~4,9 EUR: ảnh hưởng nhỏ. |

**Tóm tắt thứ bậc ảnh hưởng** (theo mức chênh lệch EUR trong khoảng giá trị thường gặp): tháng (~66) ≈ loại phòng (~82 giữa B và H) > bữa ăn (~43) > khách sạn (~23) ≈ số khách (~15–17 mỗi người) > đặt trước (~9 cho 100 ngày) > số đêm (~5 cho 7 đêm).

### 3.2. Lưu ý khi diễn giải

- **Mọi hệ số đều có p < 0,001** (lớn nhất `meal=SC`, p = 4,3·10⁻⁷). Với 51.368 lượt huấn luyện, gần như chênh lệch nào cũng có ý nghĩa thống kê; cần xét **độ lớn** hệ số để đánh giá ý nghĩa thực tế (ví dụ `meal=SC` có ý nghĩa thống kê nhưng chỉ 2,5 EUR).
- Mô hình giải thích được **54,1%** biến động giá (R² 0,541); 45,9% còn lại do các yếu tố không có trong mô hình (kênh đặt, loại khách, ngày trong tuần, sự kiện…) hoặc do quan hệ phi tuyến.
- Phần dư dạng phễu (mục 2) cho thấy phương sai không đều, nên sai số chuẩn và p-value có thể bị đánh giá thấp. Không ảnh hưởng đến dấu và độ lớn của hệ số, nhưng nên đọc p-value một cách thận trọng.
- Mô hình **không có biến tương tác**, nên giả định mức chênh theo mùa như nhau ở hai khách sạn, và chênh giữa hai khách sạn như nhau ở mọi tháng. Random Forest không bị giới hạn này và đạt R² cao hơn (0,648), nhưng không cho hệ số để đọc trực tiếp.
- Đây là **quan hệ tương quan** trong dữ liệu quá khứ (2015–2017, hai khách sạn ở Bồ Đào Nha), không phải quan hệ nhân quả.
- Mô hình đối chứng (tất cả lượt, mục 4) cho cùng dấu ở cả 26 hệ số: các kết luận trên không phụ thuộc vào việc bỏ lượt hủy.

## 4. So sánh mô hình chính và đối chứng

Mô hình đối chứng: 117.387 lượt (73.383 không hủy + 44.004 hủy), huấn luyện 82.170 / kiểm tra 35.217 (cùng cách chia 70/30, seed 42); 27 hệ số, không có phòng L.

- **Chỉ số (tập kiểm tra):** R² 0,523 (adjusted 0,523), RMSE 32,04, MAE 23,60, MSD 0,011, MAPE 0,295 — gần như ngang mô hình chính (R² 0,541, RMSE 31,83). Dự đoán 12,6–279,8 EUR, độ lệch chuẩn 33,66 (giá thật 46,40).
- **Hệ số:** cả 26 hệ số giữ nguyên dấu.

  | Biến | Chính (không hủy) | Đối chứng (tất cả) |
  |---|---|---|
  | hotel = Resort | −23,14 | −23,81 |
  | Tháng 8 / Tháng 7 | +40,16 / +29,86 | +36,83 / +26,19 |
  | Tháng 1 / Tháng 2 | −26,22 / −24,65 | −25,93 / −25,57 |
  | `lead_time` | −0,089 | −0,091 |
  | `total_nights` | −0,70 | −0,14 (p = 0,004) |
  | Bữa ăn FB / HB | +42,85 / +22,42 | +32,68 / +21,95 |
  | Phòng G / H | +66,84 / +71,22 | +69,56 / +75,28 |

- **Kết luận:** việc chỉ dùng lượt không hủy không làm đổi kết luận chính (chênh lệch giữa hai khách sạn, mùa cao điểm tháng 7–8, thấp điểm tháng 11–2, ảnh hưởng của loại phòng và bữa ăn). Khác biệt đáng kể: chênh lệch mùa hè so với tháng 4 hẹp đi ~3–4 EUR và ảnh hưởng của số đêm gần như mất khi thêm lượt hủy — phù hợp với việc lượt hủy (nhất là Resort) có giá lúc đặt khác giá lượt thật sự lưu trú.

## 5. Kết luận

1. **Hồi quy tuyến tính** (lượt không hủy, 8 biến) giải thích được 54,1% biến động giá phòng mỗi đêm; sai số trung bình (MAE) 23,4 EUR, RMSE 31,8 EUR trên tập kiểm tra 22.015 lượt.
2. **Mùa vụ và loại phòng** là hai yếu tố quyết định giá: tháng 8 đắt hơn tháng 1 khoảng 66 EUR/đêm; phòng G, H đắt hơn phòng A khoảng 67–71 EUR. Tiếp theo là gói bữa ăn, khách sạn (Resort rẻ hơn City ~23 EUR) và số khách. Đặt sớm giúp giá thấp hơn nhưng không nhiều (~9 EUR cho 100 ngày).
3. **Random Forest** (Tree Ensemble) cải thiện rõ: R² 0,648, RMSE 27,9 EUR (giảm 12,4%), xác nhận quan hệ giá có phần phi tuyến và tương tác. Vai trò của hai mô hình bổ sung cho nhau: hồi quy tuyến tính để **giải thích**, Random Forest để **dự đoán**.
4. **Mô hình đối chứng** (tất cả lượt) cho R² 0,523 và cùng dấu ở mọi hệ số: kết luận vững với cách lọc dữ liệu.
5. **Kinh nghiệm công cụ:** node *Random Forest Learner (Regression)* của KNIME 5.12 không lấy mẫu dòng (bảng out-of-bag trống), dự đoán dồn về giữa; phải dùng *Tree Ensemble Learner (Regression)* cấu hình thủ công. Nên kiểm chứng chéo kết quả của node đóng gói sẵn bằng công cụ khác (ở đây là Python).
