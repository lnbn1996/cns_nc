# Kỹ năng 4 – Diễn giải luật cây

- **Công cụ:** KNIME (đọc cây của kỹ năng 1)
- **Phụ trách:** Chưa phân công
- **Trạng thái:** Chưa bắt đầu
- **Mục tiêu:** Giải thích vì sao khách hủy bằng các luật "nếu… thì…" trích từ cây quyết định.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 4).

## Đầu ra cần có

Bảng luật (điều kiện, tỷ lệ hủy, số lượt đặt), 5–8 luật viết bằng lời, khuyến nghị cho khách sạn.

## Cấu trúc thư mục

```
04_dien_giai_luat/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (nếu có dùng AI hỗ trợ)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
