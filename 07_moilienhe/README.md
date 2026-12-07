# Kỹ năng 7 – Tìm mối liên hệ

- **Công cụ:** Gemini, đối chiếu bằng Julius AI (bản miễn phí, theo gợi ý của đề và của thầy)
- **Trạng thái:** Đang làm (07/12/2026): đã có file mẫu 30.000 dòng, số tự tính để kiểm chứng, prompt P1 (khách sạn) và P2 (khảo sát); chờ chạy Gemini/Julius
- **Mục tiêu:** Tìm và kiểm chứng mối liên hệ giữa các yếu tố trong dữ liệu.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 7).

## Đầu ra cần có

Prompt, ảnh chụp kết quả AI, bảng mối liên hệ đã kiểm chứng, nhận xét độ tin cậy.

## Cấu trúc thư mục

```
07_moilienhe/
├── README.md     # file này: cập nhật trạng thái khi làm
├── workflow/     # file .knwf, link dashboard hoặc mã nguồn
├── hinh/         # ảnh chụp kết quả, đặt tên có số thứ tự (01_..., 02_...)
├── prompts/      # P<n>_<ten>.txt — prompt đã dùng (bắt buộc)
├── ketqua/       # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo
```

Khi làm xong một phần, ghi một dòng vào `../AI-LOG.md` (ngày, người làm, việc đã làm).
