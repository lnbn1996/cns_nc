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
| Hồi quy tuyến tính | Không hủy | chưa có | chưa có | chưa có |
| Random Forest (Regression) | Không hủy | chưa có | chưa có | chưa có |
| Hồi quy tuyến tính | Tất cả lượt | chưa có | chưa có | chưa có |

## 3. Diễn giải hệ số

Chưa có.

## 4. So sánh mô hình chính và đối chứng

Chưa có.
