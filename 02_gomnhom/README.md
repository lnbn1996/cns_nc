# Kỹ năng 2 – Gom nhóm

- **Công cụ:** KNIME (k-Means)
- **Phụ trách:** Ngọc (tạm ghi, chia lại tên sau)
- **Trạng thái:** **Xong** – k = 6; workflow KNIME (bước 1–12), đặc điểm nhóm, biểu đồ, `nhan-xet.md`; mọi số mô tả nhóm lấy từ KNIME, Python chỉ để đối chiếu; còn soạn lại prompt P2 (xem `../AI-LOG.md` mục Việc còn mở) – 03/12/2026
- **Mục tiêu:** Phân khúc khách theo hành vi đặt phòng.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 2).

## Đầu ra cần có

Workflow, bảng đặc điểm từng nhóm, biểu đồ so sánh nhóm, cách chọn k, tên gọi và diễn giải từng nhóm.

## Cấu trúc thư mục

```
02_gomnhom/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (nếu có dùng AI hỗ trợ)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
