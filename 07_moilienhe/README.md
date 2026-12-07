# Kỹ năng 7 – Tìm mối liên hệ

- **Công cụ:** Gemini, đối chiếu bằng Julius AI (bản miễn phí, theo gợi ý của đề và của thầy)
- **Trạng thái:** Xong (07/12/2026): chạy Gemini và Julius trên file mẫu 30.000 dòng (P1) và dữ liệu khảo sát (P2); kiểm chứng Gemini 96/96, Julius 57/57 số đúng; xem `nhan-xet.md`
- **Mục tiêu:** Tìm và kiểm chứng mối liên hệ giữa các yếu tố trong dữ liệu.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv` (lấy mẫu 30.000 dòng, seed 42: `ketqua/mau_khach_san_30000.csv`) và `../06_khaosat/ketqua/phan_hoi_an_danh.csv`
- **Chạy lại** (đứng ở thư mục `assignment`): `python 07_moilienhe\python\tao_mau.py` → `python 07_moilienhe\python\tinh_moi_lien_he.py` → `python 07_moilienhe\python\kiem_chung_ai.py`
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
