# Kỹ năng 1 – Phân loại

- **Công cụ:** KNIME (Decision Tree)
- **Phụ trách:** Ngọc
- **Trạng thái:** Chưa bắt đầu
- **Mục tiêu:** Dự đoán một lượt đặt có bị hủy hay không (`is_canceled`).
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 1).

## Đầu ra cần có

Workflow `.knwf`, ảnh cây quyết định, ma trận nhầm lẫn, độ chính xác, precision/recall theo lớp.

## Cấu trúc thư mục

```
01_phanloai/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (nếu có dùng AI hỗ trợ)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
