# Kỹ năng 5 – Hồi quy giá phòng (ADR): nhận xét

> Trạng thái: đã chốt thiết lập (03/12/2026), **chưa có kết quả KNIME**. Mọi số trong mục 1 tính bằng Python trên `98_data/hotel_bookings_clean.csv` để đối chiếu số dòng; số của mô hình điền sau khi chạy KNIME.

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

## 3. Diễn giải hệ số

Chưa có.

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
