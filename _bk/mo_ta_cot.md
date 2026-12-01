# Mô tả các cột - Hotel Booking Demand

Sinh tự động bởi `tien_xu_ly.py`. Nguồn ý nghĩa cột: Antonio, Almeida & Nunes (2019), Data in Brief 22:41-49, doi:10.1016/j.dib.2018.11.126.

| # | Cột | Ý nghĩa | Kiểu | Thiếu (gốc) | Trong file sạch |
|---|---|---|---|---|---|
| 1 | `hotel` | Loại khách sạn: City Hotel (thành phố, Lisbon) hoặc Resort Hotel (nghỉ dưỡng, Algarve) | chuỗi | 0 | giữ |
| 2 | `is_canceled` | Nhãn: 1 = lượt đặt bị hủy, 0 = không hủy | số | 0 | giữ |
| 3 | `lead_time` | Số ngày từ lúc đặt đến ngày đến | số | 0 | giữ |
| 4 | `arrival_date_year` | Năm đến | số | 0 | giữ |
| 5 | `arrival_date_month` | Tháng đến (tên tiếng Anh) | chuỗi | 0 | giữ |
| 6 | `arrival_date_week_number` | Tuần trong năm của ngày đến (1-53) | số | 0 | giữ |
| 7 | `arrival_date_day_of_month` | Ngày trong tháng của ngày đến | số | 0 | giữ |
| 8 | `stays_in_weekend_nights` | Số đêm cuối tuần (thứ Bảy, Chủ Nhật) đã đặt | số | 0 | giữ |
| 9 | `stays_in_week_nights` | Số đêm ngày thường (thứ Hai-thứ Sáu) đã đặt | số | 0 | giữ |
| 10 | `adults` | Số người lớn | số | 0 | giữ |
| 11 | `children` | Số trẻ em | số | 4 | giữ |
| 12 | `babies` | Số em bé | số | 0 | giữ |
| 13 | `meal` | Gói ăn: BB (bữa sáng), HB (2 bữa), FB (3 bữa), SC (không gói ăn) | chuỗi | 0 | giữ |
| 14 | `country` | Quốc gia của khách (mã ISO 3166-1 alpha-3) | chuỗi | 488 | giữ |
| 15 | `market_segment` | Phân khúc thị trường (TA = đại lý du lịch, TO = hãng lữ hành) | chuỗi | 0 | giữ |
| 16 | `distribution_channel` | Kênh phân phối | chuỗi | 0 | giữ |
| 17 | `is_repeated_guest` | 1 = khách quay lại, 0 = khách mới | số | 0 | giữ |
| 18 | `previous_cancellations` | Số lượt đặt khách đã hủy trước lượt này | số | 0 | giữ |
| 19 | `previous_bookings_not_canceled` | Số lượt đặt khách không hủy trước lượt này | số | 0 | giữ |
| 20 | `reserved_room_type` | Mã loại phòng đã đặt (ẩn danh) | chuỗi | 0 | giữ |
| 21 | `assigned_room_type` | Mã loại phòng được giao (ẩn danh) | chuỗi | 0 | giữ |
| 22 | `booking_changes` | Số lần thay đổi lượt đặt đến lúc nhận phòng hoặc hủy | số | 0 | giữ |
| 23 | `deposit_type` | Loại đặt cọc: No Deposit, Non Refund, Refundable | chuỗi | 0 | giữ |
| 24 | `agent` | Mã đại lý đặt phòng (ẩn danh); 'None' = không qua đại lý | số | 16340 | giữ |
| 25 | `company` | Mã công ty đặt/thanh toán (ẩn danh) | số | 112593 | đã loại |
| 26 | `days_in_waiting_list` | Số ngày nằm trong danh sách chờ trước khi được xác nhận | số | 0 | giữ |
| 27 | `customer_type` | Loại khách: Transient, Transient-Party, Contract, Group | chuỗi | 0 | giữ |
| 28 | `adr` | Giá phòng trung bình mỗi đêm (tổng tiền lưu trú / số đêm) | số | 0 | giữ |
| 29 | `required_car_parking_spaces` | Số chỗ đỗ xe ô tô khách yêu cầu | số | 0 | giữ |
| 30 | `total_of_special_requests` | Số yêu cầu đặc biệt | số | 0 | giữ |
| 31 | `reservation_status` | Trạng thái cuối: Canceled, Check-Out, No-Show | chuỗi | 0 | đã loại |
| 32 | `reservation_status_date` | Ngày cập nhật trạng thái cuối | chuỗi | 0 | đã loại |
| 33 | `arrival_month_num` | [Tạo thêm] Tháng đến dạng số 1-12 | số | - | tạo thêm |
| 34 | `arrival_date` | [Tạo thêm] Ngày đến dạng YYYY-MM-DD (ghép năm, tháng, ngày) cho Looker Studio | chuỗi | - | tạo thêm |
| 35 | `season` | [Tạo thêm] Mùa theo ngày đến (Bắc bán cầu): Xuan 3-5, He 6-8, Thu 9-11, Dong 12-2 | chuỗi | - | tạo thêm |
| 36 | `total_nights` | [Tạo thêm] Tổng số đêm = đêm cuối tuần + đêm ngày thường | số | - | tạo thêm |
| 37 | `total_guests` | [Tạo thêm] Tổng số khách = người lớn + trẻ em + em bé | số | - | tạo thêm |
| 38 | `revenue_est` | [Tạo thêm] Doanh thu ước tính = adr x total_nights (tùy chọn cho Scorecard) | số | - | tạo thêm |
