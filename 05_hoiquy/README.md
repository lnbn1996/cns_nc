# Kỹ năng 5 – Hồi quy

- **Công cụ:** KNIME Analytics Platform 5.12 (Linear Regression; Tree Ensemble cấu hình Random Forest)
- **Trạng thái:** Xong (04/12/2026): 3 mô hình trên KNIME, diễn giải trong `nhan-xet.md`.
- **Mục tiêu:** Dự đoán giá phòng trung bình mỗi đêm (`adr`, EUR).
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv`
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 5).

## Thiết lập

- 8 biến đầu vào: `lead_time`, `total_nights`, `adults`, `children`, `hotel`, `reserved_room_type`, `meal`, `arrival_date_month`.
- Lọc: `adr` > 0, `total_nights` > 0, bỏ loại phòng `L`; mô hình chính chỉ lấy lượt không hủy (`is_canceled` = 0).
- Chia 70/30 ngẫu nhiên, seed 42.

## Kết quả chính (tập kiểm tra)

| Mô hình | Dữ liệu | Tập kiểm tra | R² | RMSE | MAE |
|---|---|---|---|---|---|
| Hồi quy tuyến tính (mô hình chính) | không hủy, 73.383 lượt | 22.015 | 0,541 | 31,83 | 23,35 |
| Random Forest (Tree Ensemble, 100 cây) | không hủy, 73.383 lượt | 22.015 | **0,648** | **27,87** | **20,77** |
| Hồi quy tuyến tính (đối chứng) | tất cả lượt, 117.387 lượt | 35.217 | 0,523 | 32,04 | 23,60 |

Yếu tố ảnh hưởng mạnh nhất đến giá: tháng (tháng 8 đắt hơn tháng 1 ~66 EUR/đêm) và loại phòng; tiếp theo là bữa ăn, khách sạn (Resort rẻ hơn City ~23 EUR) và số khách. Diễn giải đầy đủ: `nhan-xet.md`.

## Mở lại workflow

1. KNIME: *Menu → Import workflow…* → chọn `workflow/hoiquy.knwf`.
2. File được xuất **kèm kết quả đã chạy** (~21 MB), nên mở ra xem được ngay bảng hệ số, chỉ số, biểu đồ mà không cần chạy lại.
3. Muốn chạy lại: mở CSV Reader, sửa đường dẫn (hiện là `D:\CaoHoc\CNS_NC\assignment\98_data\hotel_bookings_clean.csv`) cho đúng máy mình; sửa đường dẫn các CSV Writer; rồi Execute all. Seed 42 nên kết quả phải giống hệt.

Workflow có 3 nhánh từ cùng một CSV Reader:
- **Nhánh chính** (comment "Nhánh chính: không hủy, bỏ L"): Row Filter → Column Filter → Table Partitioner → Linear Regression Learner → Regression Predictor → Numeric Scorer; Math Formula (`phan_du`) → Row Sampler (10.000) → 2 Scatter Plot.
- **Random Forest:** dùng chung Table Partitioner của nhánh chính → Tree Ensemble Learner (Regression) → Tree Ensemble Predictor (Regression) → Numeric Scorer.
- **Đối chứng** (comment "Đối chứng: tất cả lượt, bỏ L"): cùng chuỗi node với nhánh chính, Row Filter không lọc `is_canceled`.

## Cấu trúc thư mục

```
05_hoiquy/
├── README.md     # file này
├── workflow/     # hoiquy.knwf (3 nhánh, kèm kết quả đã chạy)
├── hinh/         # 01–05: workflow, hệ số, chỉ số, biểu đồ; pl_01–pl_18: cấu hình và kết quả từng node (Phụ lục)
├── prompts/      # P1_huong_dan_workflow_knime.txt
├── ketqua/       # he_so.csv, chi_so.csv (chính); chi_so_random_forest.csv; he_so_doi_chung.csv, chi_so_doi_chung.csv; kiem_tra_meal_sc.csv; python_linreg_chi_so.csv, python_linreg_he_so.csv (đối chiếu Python)
├── python/       # kiem_tra_meal_sc.py (vì sao hệ số meal=SC dương); doi_chieu_linreg_sklearn.py (đối chiếu LinearRegression); kiem_dinh_bo_sung_kn5.py
└── nhan-xet.md   # diễn giải kết quả để đưa vào báo cáo (mục 3.5.5 và 4.6)
```
