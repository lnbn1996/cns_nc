# Kỹ năng 6 – Phân tích khảo sát

- **Công cụ:** Google Form + Gemini, đối chiếu bằng Julius AI (bản miễn phí, theo gợi ý của đề và của thầy)
- **Trạng thái:** Xong (07/12/2026): 113 phản hồi (81 trả lời đủ); Gemini và Julius 192/192 chỉ số đúng; `nhan-xet.md` gồm kết quả, so sánh công cụ, đối chiếu dữ liệu khách sạn
- **Mục tiêu:** Hiểu hành vi và thái độ đặt, hủy phòng của khách hàng qua khảo sát ẩn danh.
- **Dữ liệu:** Google Form do nhóm tự thu (ẩn danh)
- **Link Google Form:** https://forms.gle/Mbu4atW2HNXnvoYw5 (đã đóng nhận phản hồi sau 07/12/2026)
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
