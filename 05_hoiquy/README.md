# Kỹ năng 5 – Hồi quy

- **Công cụ:** KNIME (Linear Regression)
- **Phụ trách:** Hằng
- **Trạng thái:** Chưa bắt đầu
- **Mục tiêu:** Dự đoán giá phòng trung bình mỗi đêm (`adr`).
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 5).

## Đầu ra cần có

Workflow, hệ số hồi quy, RMSE, R², biểu đồ giá trị thật so với dự đoán.

## Cấu trúc thư mục

```
05_hoiquy/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (nếu có dùng AI hỗ trợ)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
