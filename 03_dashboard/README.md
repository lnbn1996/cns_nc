# Kỹ năng 3 – Dashboard xu hướng

- **Công cụ chính:** Looker Studio / Google Data Studio (2 trang: 5 Scorecard, 3 Line chart, 2 Column chart, 1 Combo chart, 1 Heatmap table, 3 Controls Report-level)
- **Công cụ đối chiếu:** **Power BI Desktop 2.159 (miễn phí)** (`workflow/dashboard_xu_huong.pbix`, `hinh/10–11_*.png`) và **Python (`matplotlib`)** (`python/phan_tich_xu_huong.py`)
- **Trạng thái:** **Xong** (07/12/2026 — hoàn tất cả Looker Studio và bản đối chiếu Power BI Desktop)
- **Link Dashboard Looker Studio (chế độ xem công khai – Unlisted):** https://datastudio.google.com/reporting/978534c9-f827-4fa7-b63c-30cc68e7ed38/page/FH2EG
- **Mục tiêu:** Theo dõi lượt đặt, tỷ lệ hủy, giá phòng (ADR) và doanh thu ước tính theo tháng; so sánh City Hotel và Resort Hotel; phân tích nhu cầu theo mùa, phân khúc và quốc gia.
- **Dữ liệu:** `../98_data/hotel_bookings_clean.csv` (119.203 lượt, 01/07/2015 – 31/08/2017; không sửa file gốc).
- **Chi tiết cách làm:** xem `../tong-quan-de-tai.md`, mục 4 (Kỹ năng 3), `workflow/huong_dan_looker_studio.md` và `workflow/huong_dan_power_bi.md`.

## Danh mục file đầu ra trong `03_dashboard/`

### 1. Link, file Power BI, hướng dẫn và bản xem trước (`workflow/`)
- `workflow/link_dashboard.txt` — Link xem công khai Looker Studio Trang 1 & Trang 2 (Unlisted – Anyone on the internet with the link can view)
- `workflow/dashboard_xu_huong.pbix` — File Power BI Desktop đối chiếu hoàn chỉnh (1,44 MB, chứa sẵn 119.203 dòng & 2 trang)
- `workflow/dashboard_xu_huong.pdf` — Bản xuất PDF 2 trang sắc nét từ Power BI Desktop
- `workflow/powerbi/` — Dự án Power BI dạng thư mục (`.pbip`, `model.bim`, `report.json`); mở `dashboard_xu_huong.pbip` bằng Power BI Desktop. Lưu ý: nguồn CSV trong `model.bim` là đường dẫn tuyệt đối trên máy người dựng, máy khác cần sửa lại đường dẫn tới `98_data/hotel_bookings_clean.csv` (Transform data → Data source settings)
- `workflow/huong_dan_looker_studio.md` — Hướng dẫn từng bước dựng Looker Studio
- `workflow/huong_dan_power_bi.md` — Hướng dẫn từng bước dựng Power BI Desktop (giao diện tiếng Việt)
- `workflow/dashboard_xem_truoc.html` — Bản Dashboard tương tác cục bộ kiểm chứng số liệu

### 2. Ảnh chụp chế độ View & Power BI đối chiếu (`hinh/` – 12 ảnh PNG rõ nét)
- `hinh/01_toan_trang_1_xu_huong.png` — Looker Studio: Toàn trang 1 (`1. Tong quan & Xu huong`)
- `hinh/02_scorecard_va_bo_loc.png` — Looker Studio: Header, dải lưu ý, 3 bộ lọc và 5 thẻ Scorecard
- `hinh/03_line_luot_dat_theo_thang.png` — Looker Studio: Line chart 1 – Số lượt đặt theo tháng
- `hinh/04_line_ty_le_huy_theo_thang.png` — Looker Studio: Line chart 2 – Tỷ lệ hủy theo tháng (có đường tham chiếu 37,1%)
- `hinh/05_line_adr_theo_thang.png` — Looker Studio: Line chart 3 – ADR trung bình theo tháng (điểm giao cắt tháng 7–8)
- `hinh/06_toan_trang_2_phan_tich_sau.png` — Looker Studio: Toàn trang 2 (`2. Mua, Phan khuc & Quoc gia`)
- `hinh/07_mua_adr_va_doanh_thu.png` — Looker Studio: Biểu đồ cột đôi ADR & Doanh thu ước tính theo mùa
- `hinh/08_phan_khuc_thi_truong.png` — Looker Studio: Combo chart phân khúc thị trường (`market_segment`)
- `hinh/09_top_10_quoc_gia.png` — Looker Studio: Bảng Heatmap Top 10 quốc gia (`country`)
- `hinh/10_powerbi_trang_1.png` — Power BI Desktop (đối chiếu, 200 DPI): Toàn trang 1
- `hinh/11_powerbi_trang_2.png` — Power BI Desktop (đối chiếu, 200 DPI): Toàn trang 2
- `hinh/pl_01_nguon_du_lieu_va_cong_thuc.png` — Cấu hình Data Source Looker Studio (Phụ lục)

### 3. Bảng số liệu kiểm chứng (`ketqua/`)
- `ketqua/mo_ta_chi_so.csv` — Bảng mô tả chỉ số (tên, công thức Looker Studio, định dạng, ý nghĩa)
- `ketqua/tong_quan_scorecard.csv`, `xu_huong_theo_thang.csv`, `theo_thang_trong_nam.csv`, `theo_mua.csv`, `theo_nam.csv`, `theo_phan_khuc.csv`, `top_quoc_gia.csv`

### 4. Mã đối chiếu, prompt & nhận xét
- `python/phan_tich_xu_huong.py` — Mã nguồn Python đối chiếu công cụ (`matplotlib`)
- `prompts/P1_huong_dan_va_phan_tich_dashboard.txt` — Nhật ký prompt đã dùng
- `nhan-xet.md` — Diễn giải kết quả, bảng mô tả chỉ số và so sánh thực nghiệm 3 công cụ (sẵn sàng đưa vào mục 3.5.3, 4.4 và 4.9 báo cáo LaTeX)
