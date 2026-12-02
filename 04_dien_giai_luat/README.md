# Kỹ năng 4 – Diễn giải luật cây

- **Công cụ:** KNIME (đọc cây của kỹ năng 1)
- **Phụ trách:** Ngọc
- **Trạng thái:** Xong (02/12/2026); còn đối chiếu nhóm khách của kỹ năng 2
- **Mục tiêu:** Giải thích vì sao khách hủy bằng các luật "nếu… thì…" trích từ cây quyết định.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 4).

## Đầu ra cần có

Các luật quyết định dạng NẾU… THÌ… trích từ cây quyết định, kèm tỷ lệ hủy và số lượt đặt của mỗi luật. Gồm:
- bảng luật, có kiểm tra lại trên tập kiểm tra;
- mức quan trọng đặc trưng;
- 5–8 luật chính, mỗi luật kèm khuyến nghị theo từng khách và từng nhóm khách, có số liệu chứng minh;
- thảo luận nghịch lý Non Refund.

Xem checklist đầy đủ ở `../tong-quan-de-tai.md`, mục 4. Yêu cầu của giảng viên ở `../yeu-cau-gv.md`, nhận xét 4–6.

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
