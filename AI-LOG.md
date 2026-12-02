# AI-LOG – Nhật ký tiến độ bài tập nhóm CT999

Đề tài: Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng.
File này là nguồn sự thật về tiến độ. Đọc đầu mỗi buổi làm; cuối buổi cập nhật bảng tiến độ và thêm một mục nhật ký (mới nhất ở trên). Ghi rõ người làm để cuối kỳ tính tỷ lệ đóng góp.

## Bảng tiến độ

| # | Việc | Thư mục | Phụ trách | Trạng thái | Cập nhật |
|---|---|---|---|---|---|
| 0 | Tiền xử lý dữ liệu | `98_data/` (script và ghi chú ở `_bk/`, chỉ có ở máy Ngọc) | Ngọc | Xong (còn kiểm tra giấy phép trên Kaggle) | 23/11/2026 |
| 0 | Báo cáo tiến độ, chọn đề tài | `_bk/baocao_tiendo/` (chỉ có ở máy Ngọc) | Ngọc | Xong slide, kịch bản, danh mục tham khảo | 01/12/2026 |
| 1 | Phân loại (KNIME) | `01_phanloai/` | Ngọc | Xong (KNIME + đối chiếu Python) | 02/12/2026 |
| 2 | Gom nhóm (KNIME) | `02_gomnhom/` | Hằng | Chưa bắt đầu | 01/12/2026 |
| 3 | Dashboard (Looker Studio) | `03_dashboard/` | Hằng | Chưa bắt đầu | 01/12/2026 |
| 4 | Diễn giải luật cây (KNIME) | `04_dien_giai_luat/` | Ngọc | Xong (KNIME + kiểm chứng Python, `nhan-xet.md`); còn đối chiếu nhóm khách khi kỹ năng 2 xong | 02/12/2026 |
| 5 | Hồi quy (KNIME) | `05_hoiquy/` | Hằng | Chưa bắt đầu | 01/12/2026 |
| 6 | Phân tích khảo sát (AI) | `06_khaosat/` | Chưa phân công | Chưa bắt đầu (chưa chốt nguồn dữ liệu) | 01/12/2026 |
| 7 | Tìm mối liên hệ (AI) | `07_moilienhe/` | An | Chưa bắt đầu | 01/12/2026 |
| 8 | Báo cáo LaTeX | `99_report/baocao_latex/` | Cả nhóm | Có khung, chưa có nội dung | 01/12/2026 |

## Việc còn mở

- [ ] Phân công kỹ năng 6 (kỹ năng 4: Ngọc nhận ngày 02/12/2026).
- [ ] Chốt nguồn dữ liệu kỹ năng 6: Google Form tự lập hay review khách sạn Việt Nam.
- [ ] Kiểm tra giấy phép trên trang Kaggle (mục B3 trong `_bk/ghi-chu-tien-xu-ly.md`).
- [ ] Điền công cụ nhóm dùng để chia sẻ dữ liệu (Drive, GitHub, Zalo...) vào mục Cam kết đạo đức.
- [ ] Thu thông tin thành viên cho trang cuối báo cáo: mã học viên, đơn vị công tác, ảnh.

## Nhật ký

### 02/12/2026 (tối) – Ngọc (cùng Claude)

- **Hoàn thành Kỹ năng 4 – Diễn giải luật cây** (`04_dien_giai_luat/`).
- KNIME:
  - thêm Random Forest Learner (100 cây, seed 42, Information Gain Ratio) vào tập huấn luyện;
  - xuất Attribute statistics ra `ketqua/rf_attribute_statistics.csv` (có RowID);
  - xuất `workflow/dien_giai_luat.knwf` (13 node, kèm kết quả đã chạy, 11,4 MB).
- Mức quan trọng đặc trưng theo 3 cách đo (`python/muc_quan_trong.py`, `ketqua/muc_quan_trong.csv`, `hinh/05`):
  - nhóm 5 biến dẫn đầu thống nhất: `deposit_type`, `lead_time`, `previous_cancellations`, `market_segment`, `total_of_special_requests`;
  - `deposit_type` chỉ hạng 4 theo Random Forest vì cách đo cộng 3 tầng (ở gốc được chọn 24/24 lần).
- Chọn 8 luật NẾU… THÌ… phủ 86,8% lượt huấn luyện, chênh huấn luyện/kiểm tra ≤ 0,8 điểm phần trăm (`ketqua/luat_chinh.csv`, `hinh/06`).
- Nghịch lý Non Refund (`python/phan_tich_chung_minh.py`, `hinh/07`):
  - 92,3% lượt Non Refund thuộc khối ≥ 10 dòng giống hệt, 97,2% ghi quốc gia PRT, phần lớn qua Groups và Offline TA/TO;
  - kết luận Non Refund là dấu hiệu của đặt khối, không phải nguyên nhân gây hủy.
- Lượt đặt trước > 365 ngày hủy 67,7%, nhưng bỏ Non Refund thì chỉ 20,6% (`hinh/08`).
- Viết khuyến nghị theo từng khách và từng nhóm khách, kèm số liệu chứng minh.
- Ghi hạn chế: nghi rò rỉ thông tin ở `required_car_parking_spaces` (0 hủy trên 7.408 lượt).
- Vẽ sơ đồ cách đọc một nhánh thành luật (`hinh/00_so_do_doc_luat.png`).
- Viết `nhan-xet.md`. Prompt P2.

### 02/12/2026 (chiều) – Ngọc (cùng Claude)

- **Bắt đầu Kỹ năng 4 – Diễn giải luật cây** (`04_dien_giai_luat/`).
- Rà nhận xét của giảng viên trong `yeu-cau-gv.md`, bổ sung vào mục Kỹ năng 4 của `tong-quan-de-tai.md`:
  - đổi cách gọi thành "các luật quyết định dạng NẾU… THÌ… trích từ cây quyết định, kèm tỷ lệ hủy và số lượt đặt" (nhận xét 4);
  - khuyến nghị tách theo từng khách và từng nhóm khách, có số liệu chứng minh (nhận xét 5);
  - prompt ghi đủ 6 thành phần (nhận xét 6).
- KNIME: nhân bản workflow `phanloai` thành `dien_giai_luat`, kiểm tra cây giống hệt Kỹ năng 1. Thêm Decision Tree to Ruleset và 2 CSV Writer, xuất:
  - `ketqua/bang_luat_knime.csv`: 20 luật, tổng 83.442 lượt;
  - `ketqua/tap_kiem_tra.csv`: 35.761 lượt.
- Script `python/kiem_tra_luat.py`:
  - viết lại luật sang tiếng Việt, ghi ra `ketqua/bang_luat.csv` (tỷ lệ hủy trên tập huấn luyện và tập kiểm tra);
  - áp 20 luật vào tập kiểm tra: mỗi lượt khớp đúng 1 luật, ma trận nhầm lẫn trùng KNIME Scorer (20.904/1.599/5.120/8.138).
- Luật lớn ổn định giữa hai tập: L01 Non Refund hủy 99,4%/99,3%; L02 đặt trước ≤ 13 ngày 12,0%/11,9%; L03 Direct/Corporate… 18,5%/18,3%; L19 có chỗ đỗ xe 0%/0%; L20 từng hủy 95,2%/94,5%.
- Ảnh: cây đánh dấu nhánh chính (`hinh/02_cay_nhanh_chinh.png`, `02b_cay_nhanh_duoi.png`, vẽ bằng `python/danh_dau_cay.py`), bảng luật KNIME (`03_bang_luat_knime.png`), cấu hình node (`pl_00`–`pl_04`). Prompt P1.
- Còn lại: Random Forest Learner (mức quan trọng đặc trưng), chọn 5–8 luật, khuyến nghị, nghịch lý Non Refund, `nhan-xet.md`, xuất `workflow/dien_giai_luat.knwf`.

### 02/12/2026 – Ngọc (cùng Claude)

- **Hoàn thành Kỹ năng 1 – Phân loại** (`01_phanloai/`).
- Cài KNIME Analytics Platform 5.12.0 (miễn phí). Dựng workflow 8 node: CSV Reader → Number to String → Column Filter (12 biến + nhãn) → Table Partitioner (70/30, phân tầng, seed 42) → Decision Tree Learner (Gini, MDL, min 500 records/node, binary nominal splits) → Predictor → Scorer, ROC Curve. Xuất `workflow/phanloai.knwf` (kèm kết quả đã chạy, 6,8 MB).
- Kết quả trên tập kiểm tra 35.761 lượt: Accuracy 0,812 (mốc đoán "không hủy" 0,629), kappa 0,574, Precision/Recall/F1 lớp hủy 0,836/0,614/0,708, AUC 0,839. Nút gốc `deposit_type` (Non Refund hủy 99,4%), tách tiếp `lead_time` ở 13,5 ngày. Cây 20 lá. Lỗi chủ yếu là bỏ sót lượt hủy (5.120 FN so với 1.599 FP).
- Đối chiếu Python scikit-learn (`python/doi_chieu_sklearn.py`): Accuracy 0,807–0,809, F1(hủy) 0,705–0,708, AUC 0,852–0,865; các tầng đầu của cây trùng KNIME. Có thêm mức quan trọng đặc trưng (`ketqua/python_muc_quan_trong.csv`), dùng được cho Kỹ năng 4.
- Đầu ra: 9 hình chính + 5 hình cấu hình node (`hinh/`), `ketqua/` (chỉ số, ma trận nhầm lẫn, so sánh KNIME–Python), `nhan-xet.md` (thiết lập, kết quả, diễn giải, so sánh công cụ), prompt P1–P2.
- Viết mục 5 `nhan-xet.md`: đối chiếu với Eşidir (2025) và Yang & Miao (2024) (đọc toàn văn); Herrera (2024), Mohsin (2026) chỉ nêu phương pháp vì không truy cập được toàn văn. Prompt P3.

### 01/12/2026 (tối) – Ngọc (cùng Claude)

- Giảng viên đã xác nhận nhóm làm đủ 7 kỹ năng; vì vậy kỹ năng 6 (khảo sát) bắt buộc phải có dữ liệu.
- Sắp lại thư mục: đổi `dulieu/` thành `data/` (chỉ giữ `hotel_bookings_clean.csv`), chuyển script và ghi chú tiền xử lý vào `_bk/`; đổi thư mục kỹ năng thành `01_...` đến `07_...`; tạo `report/`, chuyển `baocao_tiendo/` vào đó và chuyển `baocao/` thành `report/baocao_latex/`.

### 01/12/2026 – Ngọc (cùng Claude)

- **Chốt giữ bộ dữ liệu *Hotel Booking Demand*** sau khi xác nhận yêu cầu trích dẫn đáp ứng được.
- Lập danh mục tài liệu tham khảo 19 nguồn, 18 nguồn từ 2021 trở đi (94,7%), kiểu APA. Đã mở link kiểm tra từng nguồn. Bỏ bài Yoo và cộng sự (2024) vì không xác nhận được dữ liệu, thay bằng Eşidir (2025). File: `report/baocao_tiendo/TaiLieuThamKhao_LuocKhao.md`.
- Cập nhật slide báo cáo tiến độ:
  - slide 5: lược khảo 3 nghiên cứu trên cùng bộ dữ liệu;
  - slide 6: điểm khác của nhóm và hạn chế.
- Cập nhật kịch bản tương ứng; thêm danh mục tham khảo cuối kịch bản.
- Ghi lại yêu cầu của giảng viên trong `yeu-cau-gv.md`: outline báo cáo, trích dẫn, nén zip, trang đóng góp thành viên, nhiều hình ảnh.
- Tạo `ke-hoach-ky-nang.md`, 7 thư mục kết quả `01_...` đến `07_...` (mỗi thư mục có `README.md`), và file này.

### 23/11/2026 – Ngọc

- Tiền xử lý dữ liệu bằng `_bk/tien_xu_ly.py`: từ 119.390 còn 119.203 dòng, 35 cột, 17,3 MB. Ghi chú: `_bk/ghi-chu-tien-xu-ly.md`.
