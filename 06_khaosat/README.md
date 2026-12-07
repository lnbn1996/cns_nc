# Kỹ năng 6 – Phân tích khảo sát

- **Công cụ:** Google Form + Gemini, đối chiếu bằng Julius AI (bản miễn phí, theo gợi ý của đề và của thầy)
- **Trạng thái:** Đang làm: đã làm sạch dữ liệu (bản cuối 113 phản hồi, 81 trả lời đủ; Form đã tắt nhận câu trả lời), có prompt P2; chưa chạy Gemini/Julius (07/12/2026)
- **Mục tiêu:** Hiểu hành vi và thái độ đặt, hủy phòng của khách hàng qua khảo sát ẩn danh.
- **Dữ liệu:** Google Form do nhóm tự thu (ẩn danh)
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 6).

## Đầu ra cần có

Link Form, CSV phản hồi đã ẩn danh, prompt đã dùng, biểu đồ, nhận xét.

## Cấu trúc thư mục

```
06_khaosat/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (bắt buộc)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
