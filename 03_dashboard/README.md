# Kỹ năng 3 – Dashboard xu hướng

- **Công cụ:** Looker Studio (Scorecard, Line chart)
- **Phụ trách:** Hằng
- **Trạng thái:** Chưa bắt đầu
- **Mục tiêu:** Theo dõi lượt đặt, tỷ lệ hủy, giá phòng theo tháng, so sánh City Hotel và Resort Hotel.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 3).

## Đầu ra cần có

Link dashboard (chế độ xem), ảnh chụp từng trang, mô tả các chỉ số.

## Cấu trúc thư mục

```
03_dashboard/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (nếu có dùng AI hỗ trợ)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
