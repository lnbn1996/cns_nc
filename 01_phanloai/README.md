# Kỹ năng 1 – Phân loại

- **Công cụ:** KNIME Analytics Platform 5.12.0 (Decision Tree)
- **Phụ trách:** Ngọc
- **Trạng thái:** Xong (02/12/2026): KNIME và đối chiếu Python scikit-learn.
- **Mục tiêu:** Dự đoán một lượt đặt có bị hủy hay không (`is_canceled`).
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 1).

## Kết quả chính (tập kiểm tra 35.761 lượt)

| Chỉ số | Giá trị |
|---|---|
| Accuracy | 0,812 (mốc đoán "không hủy" cho mọi lượt: 0,629) |
| Cohen's kappa | 0,574 |
| Precision / Recall / F1 lớp hủy (1) | 0,836 / 0,614 / 0,708 |
| AUC | 0,839 |
| Nút gốc | `deposit_type`, tách tiếp `lead_time` (13,5 ngày) |

Diễn giải: `nhan-xet.md`. Số liệu: `ketqua/chi_so.csv`, `ketqua/ma_tran_nham_lan.csv`.

## Mở lại workflow

1. KNIME: *Menu → Import workflow…* → chọn `workflow/phanloai.knwf`.
2. File được xuất **kèm kết quả đã chạy** (6,8 MB), nên mở ra xem được ngay cây, Scorer, ROC mà không cần chạy lại.
3. Muốn chạy lại: mở CSV Reader, sửa đường dẫn (hiện là `D:\CaoHoc\CNS_NC\assignment\98_data\hotel_bookings_clean.csv`) cho đúng máy mình, rồi Execute all. Seed 42 nên kết quả phải giống hệt.

## Đối chiếu Python

```
python 01_phanloai/python/doi_chieu_sklearn.py
```
Cần pandas, scikit-learn, matplotlib. Ghi đè `ketqua/python_*.csv`, `ketqua/so_sanh_knime_python.csv`, `hinh/07–09_python_*.png`. Đọc `ketqua/chi_so.csv` (KNIME) để lập bảng so sánh.

## Cấu trúc thư mục

```
01_phanloai/
├── README.md       # file này
├── workflow/       # phanloai.knwf
├── python/         # doi_chieu_sklearn.py – đối chiếu bằng scikit-learn
├── hinh/           # 01–06: KNIME; 07–09: Python; pl_01–pl_05: cấu hình node (Phụ lục D)
├── prompts/        # P1 (hướng dẫn KNIME), P2 (đối chiếu Python)
├── ketqua/         # KNIME: chi_so, ma_tran_nham_lan; Python: python_*; so_sanh_knime_python.csv
└── nhan-xet.md     # diễn giải kết quả để đưa vào báo cáo
```
