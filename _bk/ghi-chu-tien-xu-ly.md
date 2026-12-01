# Ghi chú tiền xử lý dữ liệu (việc B2-B6)

Ngày: 23/11/2026. Người làm: Ngọc. Script: `tien_xu_ly.py` (chạy lại ra đúng file này, không sửa dữ liệu gốc).

**File dùng chung cho cả nhóm: `hotel_bookings_clean.csv`** — 119.203 dòng, 35 cột, 17,3 MB, UTF-8, dấu phẩy, ngày dạng `YYYY-MM-DD`. Bảng mô tả cột: `mo_ta_cot.md`. Số liệu từng bước: `thong_ke_tien_xu_ly.json`.

## B2. Kiểm tra dữ liệu gốc

- `datasets/hotel_bookings.csv.zip` → `hotel_bookings.csv`, 16,86 MB (đạt yêu cầu ≥ 5 MB), 119.390 dòng, 32 cột — khớp mô tả.
- Ngày đến: 01/07/2015 – 31/08/2017. City Hotel 79.330 dòng, Resort Hotel 40.060 dòng. Tỷ lệ hủy 37,0 %.
- Giá trị thiếu: `company` 112.593 (94 %), `agent` 16.340, `country` 488, `children` 4.

## B5. Các bước xử lý

| # | Bước | Lý do | Ảnh hưởng |
|---|---|---|---|
| 1 | Loại `reservation_status`, `reservation_status_date` | Rò rỉ nhãn: trạng thái "Canceled" chính là nhãn | −2 cột |
| 2 | Loại `company` | Thiếu 94 % | −1 cột |
| 3 | `children` thiếu → 0 | Chỉ 4 dòng | — |
| 4 | `country` thiếu → `Unknown` | Giữ dòng, không đoán quốc gia | — |
| 5 | `agent` thiếu → `None`, đổi sang kiểu chuỗi | Thiếu nghĩa là không qua đại lý; mã đại lý là nhãn, không phải số | — |
| 6 | `meal`: `Undefined` → `SC` | Bài báo gốc: Undefined/SC đều là không gói ăn | 1.169 dòng đổi nhãn |
| 7 | Loại dòng `market_segment`/`distribution_channel` = `Undefined` | Lỗi nhập, quá ít để thành nhóm | −5 dòng |
| 8 | Loại dòng tổng số khách = 0 | Không có khách là lỗi dữ liệu | −180 dòng |
| 9 | Loại dòng `adr` < 0 hoặc > 1000 | 1 dòng −6,38 và 1 dòng 5.400 (gấp 10 lần giá trị lớn thứ hai) | −2 dòng |
| 10 | Tạo cột `arrival_date`, `arrival_month_num`, `season`, `total_nights`, `total_guests`, `revenue_est` | Phục vụ Looker Studio (C3), gom nhóm (C2), hồi quy (C5) | +6 cột |

Tổng: 119.390 → **119.203 dòng** (loại 187 dòng, 0,16 %). Tỷ lệ hủy sau xử lý 37,1 % (City 41,8 %, Resort 27,8 %).

**Giữ lại có chủ ý:**
- 32.246 dòng trùng hoàn toàn: dữ liệu không có mã lượt đặt (đã bị xóa khi ẩn danh), nên các dòng giống nhau có thể là nhiều phòng thật trong cùng một đoàn. Không xóa; nêu trong báo cáo.
- 1.810 dòng `adr` = 0 (phòng tặng `Complementary`, khách nội bộ...) và 645 dòng `total_nights` = 0 (thuê trong ngày): hợp lệ cho phân loại, nhưng xem lưu ý C5.

## Lưu ý cho từng kỹ năng

- **C1 Phân loại (Ngọc):** KHÔNG dùng `assigned_room_type` (và các biến suy ra từ nó). Phòng được giao lúc nhận phòng nên đây là rò rỉ nhãn: lượt có phòng giao khác phòng đặt chỉ hủy 5,4 %, còn lại 41,6 %. `booking_changes` và `days_in_waiting_list` cũng cập nhật đến lúc nhận phòng/hủy — cân nhắc và ghi lý do nếu dùng. Không dùng `arrival_date_year` nếu muốn mô hình áp dụng được cho năm khác. Kiểm tra nhanh: `deposit_type = Non Refund` hủy 99,4 %; `lead_time` > 365 ngày hủy 67,7 % so với ≤ 7 ngày 9,6 % → cây gần như chắc chắn tách ở hai biến này.
- **C2 Gom nhóm (Hằng):** dùng `total_nights`, `total_guests` thay cho từng cột lẻ; chuẩn hóa (Normalizer) trước k-Means vì `lead_time` (0–737) và `adr` (0–510) lớn hơn nhiều so với số yêu cầu đặc biệt (0–5).
- **C3 Dashboard (Hằng):** dùng `arrival_date` làm trường thời gian; chỉ số tỷ lệ hủy = AVG(`is_canceled`); doanh thu tùy chọn từ `revenue_est`. Tháng đầu (07/2015) và tháng cuối (08/2017) là dữ liệu trọn tháng, nhưng năm 2015 và 2017 không đủ 12 tháng — khi so theo năm phải ghi rõ.
- **C5 Hồi quy (Hằng):** lọc `adr` > 0 và `total_nights` > 0 trước khi huấn luyện; nên lọc thêm `is_canceled` = 0 nếu muốn dự đoán giá của lượt thật sự lưu trú (ghi rõ lựa chọn).
- **C7 Tìm mối liên hệ (An):** chỉ tải lên Claude/Gemini file sạch này (không có dữ liệu cá nhân); kết quả của AI phải đối chiếu lại bằng số liệu ở trên hoặc chạy lại.

## B3. Giấy phép (còn mở)

Bài báo gốc: CC BY 4.0 (đã xác nhận). Trang Kaggle: theo thông tin người dùng cung cấp là CC BY 4.0, **Ngọc cần tự mở trang Kaggle kiểm tra và tick B3**.
