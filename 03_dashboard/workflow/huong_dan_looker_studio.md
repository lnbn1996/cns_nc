# Hướng dẫn từng bước dựng Dashboard xu hướng trên Looker Studio (Kỹ năng 3)

> **Dữ liệu nguồn:** `98_data/hotel_bookings_clean.csv` (119.203 dòng, 35 cột, 17,3 MB, UTF-8, ngày `YYYY-MM-DD`, giai đoạn `2015-07-01` đến `2017-08-31`).
> **Nguyên tắc:** Không sửa file `98_data/hotel_bookings_clean.csv`. Mọi chỉ số tính trực tiếp trên Looker Studio và đối chiếu từng con số với các bảng trong `03_dashboard/ketqua/*.csv`.

---

## Bước 1. Nạp dữ liệu vào Looker Studio

1. Truy cập https://lookerstudio.google.com và đăng nhập tài khoản Google.
2. Chọn **Create** → **Data source** (hoặc **Create** → **Report** rồi chọn nguồn dữ liệu).
3. Trong danh sách connector của Google, chọn **File Upload** (tải trực tiếp file CSV).
   - *Vì sao chọn File Upload thay vì Google Sheets?* File `hotel_bookings_clean.csv` nặng 17,3 MB (119.203 × 35 = 4,17 triệu ô). Google Sheets tuy chịu được tối đa 10 triệu ô nhưng tải và kết nối rất chậm; ngược lại **File Upload** trên Looker Studio hỗ trợ tối đa **100 MB/tệp**, tải lên mất ~10–20 giây và truy vấn mượt hơn nhiều.
   - *Lưu ý kỹ thuật:* Nhấn **Click to upload files** → chọn `98_data/hotel_bookings_clean.csv` → chờ trạng thái chuyển sang **Uploaded** (màu xanh) → nhấn **Connect** ở góc phải trên.

## Bước 2. Kiểm tra kiểu dữ liệu và tạo trường tính toán (Calculated Fields)

Ngay tại màn hình danh sách trường dữ liệu (hoặc vào **Resource** → **Manage added data sources** → **Edit**):

1. **Kiểm tra kiểu dữ liệu bắt buộc:**
   - `arrival_date`: bắt buộc là **Date** (`YYYYMMDD` hoặc Date). Nếu Looker Studio nhận là Text, bấm vào cột Type → chọn **Date & Time** → **Date**.
   - `hotel`, `season`, `market_segment`, `country`, `deposit_type`: kiểu **Text** (riêng `country` có thể giữ Text cho bảng, hoặc nhân bản 1 trường đặt kiểu **Geo → Country** nếu vẽ Geo chart; lưu ý mã ISO-3 như `PRT`, `GBR`, `FRA` được Looker Studio nhận tự động khi đặt kiểu Geo → Country, trừ giá trị `CN` và `Unknown` cần chú thích).
   - `is_canceled`, `adr`, `revenue_est`, `total_nights`, `lead_time`: kiểu **Number**.
2. **Tạo 4 trường tính toán mới** (nhấn **Add a field** → **Add calculated field** ở góc phải trên):

| Tên trường (Field Name) | Công thức (copy nguyên văn) | Kiểu hiển thị (Type) |
|---|---|---|
| `Ty le huy` | `AVG(is_canceled)` | **Number → Percent (%)**, 2 chữ số thập phân |
| `ADR trung binh` | `AVG(adr)` | **Currency → Euro (EUR)** hoặc Number (2 chữ số thập phân) |
| `Doanh thu uoc tinh` | `SUM(CASE WHEN is_canceled = 0 THEN revenue_est ELSE 0 END)` | **Currency → Euro (EUR)** |
| `Doanh thu mat do huy` | `SUM(CASE WHEN is_canceled = 1 THEN revenue_est ELSE 0 END)` | **Currency → Euro (EUR)** |

*(Tùy chọn nâng cao để đối chiếu Kỹ năng 4)*: tạo thêm trường `Ty le Non Refund` = `AVG(CASE WHEN deposit_type = "Non Refund" THEN 1 ELSE 0 END)`, kiểu **Percent (%)**.

3. Nhấn **Save** / **Done** → **Create Report** → **Add to report**.
4. Đặt tên báo cáo ở góc trái trên: `CT999 - Dashboard Xu huong Dat phong Khach san (2015-2017)`.
5. Đổi kích thước trang cho rộng rãi (để chụp ảnh rõ chữ cho báo cáo LaTeX): chọn **Page** → **Current page settings** → **Style** → đặt **Width = 1400 px**, **Height = 1550 px** (hoặc chia thành **Trang 1: Tổng quan & Xu hướng theo tháng** và **Trang 2: Phân tích theo mùa, phân khúc & quốc gia** — khuyến nghị chia **2 trang** 1400×900 px để ảnh chụp toàn trang không bị nhỏ chữ khi chèn vào báo cáo LaTeX!).

---

## Bước 3. Bố cục Trang 1 — Tổng quan & Xu hướng theo thời gian (bắt buộc)

### 3.1. Thanh tiêu đề & Bộ lọc (Controls) ở phía trên cùng

Thêm 3 bộ lọc qua menu **Add a control**:

1. **Date range control** (Khoảng ngày đến):
   - Đặt Default date range: **Auto** (hoặc Fixed từ `Jul 1, 2015` đến `Aug 31, 2017`).
   - Kiểm tra trường Date Range Dimension của các biểu đồ đều là `arrival_date`.
2. **Drop-down list** cho `hotel`:
   - Control field: `hotel` (City Hotel, Resort Hotel).
3. **Drop-down list** cho `season`:
   - Control field: `season` (Xuan, He, Thu, Dong).

*(Khuyên dùng)*: thêm một **Text box** nhỏ ngay dưới tiêu đề ghi chú rõ:
> *"Dữ liệu: 119.203 lượt đặt (07/2015–08/2017). Lưu ý: năm 2015 chỉ có tháng 7–12, năm 2017 chỉ có tháng 1–8."*

### 3.2. Hàng 5 thẻ Scorecard (ngang nhau ngay dưới thanh bộ lọc)

Chọn **Add a chart** → **Scorecard** (lặp lại 5 lần, sắp thành 1 hàng ngang 5 ô đều nhau):

| # | Tiêu đề (Style / Label) | Metric | Bật Compact numbers? | Số chuẩn để đối chiếu (toàn tập) |
|---|---|---|---|---|
| 1 | **Tổng lượt đặt** | `Record Count` | Không (hoặc hiển thị `119,203`) | **119.203** |
| 2 | **Tỷ lệ hủy** | `Ty le huy` | Không (`37.07%`) | **37,07%** |
| 3 | **ADR trung bình (EUR)** | `ADR trung binh` | Không (`101.93 €`) | **101,93 EUR** |
| 4 | **Doanh thu ước tính (không hủy)** | `Doanh thu uoc tinh` | Có (`€25.99M`) | **25.986.412,53 EUR** |
| 5 | **Doanh thu mất do hủy** | `Doanh thu mat do huy` | Có (`€16.72M`) | **16.721.229,62 EUR** |

> **Mẹo kiểm chứng nhanh:** Chọn bộ lọc `hotel = City Hotel` → 5 Scorecard phải nhảy đúng: `79.158` | `41,78%` | `105,44 €` | `14,39M €` | `10,88M €`. Đổi sang `Resort Hotel` → `40.045` | `27,77%` | `94,99 €` | `11,60M €` | `5,84M €`. Nếu trùng khớp 100%, công thức đã hoàn toàn chính xác!

### 3.3. Ba biểu đồ đường (Line Chart) theo tháng, tách theo `hotel`

Với mỗi biểu đồ, chọn **Add a chart** → **Time series chart** (hoặc **Line chart**), cấu hình chung như sau:
- **Date Range Dimension:** `arrival_date`
- **Dimension:** `arrival_date` → bấm biểu tượng cây bút chì (Edit) bên trái trường `arrival_date` → **Data type** chọn **Date & Time → Year Month** (hiển thị dạng `Jul 2015`, `Aug 2015`, …, `Aug 2017`, đủ 26 điểm).
- **Breakdown Dimension:** `hotel`
- **Sort:** `arrival_date` (Year Month) **Ascending** (tăng dần theo thời gian).
- **Style (đồng bộ bảng màu toàn nhóm):**
  - Series 1 (`City Hotel`): xanh dương `#257de0`, bật **Show points** (hiện điểm nút) để dễ đọc đỉnh/đáy.
  - Series 2 (`Resort Hotel`): cam `#f47230`, bật **Show points**.
  - Đặt **Legend**: Top (phía trên), tăng cỡ chữ trục X/Y lên `12 px` để chụp ảnh vào LaTeX không bị mờ.

Cấu hình riêng từng biểu đồ:

1. **Line Chart 1 — Số lượt đặt theo tháng (City Hotel vs Resort Hotel):**
   - Metric: `Record Count` (đặt tên hiển thị: `Số lượt đặt`).
   - *Kiểm chứng đỉnh/đáy:* City đỉnh `2017-05` (**4.548**) và `2016-10` (**4.212**), đáy `2015-11` (**1.233**); Resort đỉnh `2016-10` (**1.984**), đáy `2016-01` (**884**).
2. **Line Chart 2 — Tỷ lệ hủy theo tháng (City Hotel vs Resort Hotel):**
   - Metric: `Ty le huy` (định dạng `%`).
   - Trong tab **Style** → **Add a reference line**: thêm đường tham chiếu ngang màu xám nét đứt ở giá trị hằng `0.3707` (ghi nhãn `TB chung: 37,1%`) để trực quan giống Kỹ năng 2!
   - *Kiểm chứng đỉnh/đáy:* City vọt đỉnh `2015-07` (**67,26%**), đáy `2015-11` (**24,41%**); Resort đáy `2016-01` (**13,46%**), tăng dần lên đỉnh `2017-08` (**38,50%**, vượt nhẹ City `35,89%`).
3. **Line Chart 3 — ADR trung bình theo tháng (City Hotel vs Resort Hotel):**
   - Metric: `ADR trung binh` (định dạng EUR).
   - *Kiểm chứng điểm giao cắt quan trọng:* 10 tháng/năm đường xanh (City) nằm trên đường cam (Resort); riêng **tháng 7–8 cả 3 năm** đường cam vọt vượt hẳn đường xanh, đạt đỉnh `2017-08` (**207,35 EUR** vs City **139,51 EUR**)!

---

## Bước 4. Bố cục Trang 2 — Phân tích theo mùa, phân khúc & quốc gia (bổ sung tăng điểm trực quan)

Nhấn **Page** → **New page**, đặt tên trang: `Phan tich theo mua, phan khuc & quoc gia`. Sao chép 3 bộ lọc (Controls) từ Trang 1 sang (hoặc bật *Make report-level* cho 3 bộ lọc ở Trang 1 để lọc đồng bộ cả 2 trang!).

Thêm 3 biểu đồ bổ sung theo gợi ý mục 4 (`tong-quan-de-tai.md`):

1. **Biểu đồ cột nhóm (Column chart) — ADR trung bình & Số lượt đặt theo Mùa (`season`), tách theo `hotel`:**
   - Dimension: `season`
   - Breakdown Dimension: `hotel`
   - Metric: `ADR trung binh` (bật **Show data labels**).
   - *Kiểm chứng:* Mùa `He` — Resort **156,67 EUR**, City **114,97 EUR**; Mùa `Dong` — Resort **58,24 EUR**, City **85,83 EUR**.
   - *(Có thể thêm 1 biểu đồ cột thứ hai bên cạnh cho Metric = `Doanh thu uoc tinh` theo `season` × `hotel` để thấy Mùa Hè Resort thu 6,47M EUR > City 5,13M EUR).*
2. **Biểu đồ cột ngang / Combo chart — Phân khúc thị trường (`market_segment`):**
   - Loại: **Combo chart** (cột + đường) hoặc **Bar chart**.
   - Dimension: `market_segment`
   - Metric 1 (Cột, trục trái): `Record Count` (Số lượt đặt)
   - Metric 2 (Đường, trục phải): `Ty le huy` (%)
   - Sort: `Record Count` Descending.
   - *Kiểm chứng:* `Online TA` dẫn đầu **56.407 lượt** (hủy **36,76%**); `Offline TA/TO` **24.181** (hủy **34,33%**); `Groups` **19.790** (hủy cao nhất **61,11%**); `Direct` **12.580** (hủy thấp **15,37%**).
3. **Bảng kèm Heatmap hoặc Bản đồ (Geo chart / Table with bars) — Top 10 quốc gia (`country`):**
   - Loại: **Table with heatmap** (hoặc **Table with bars**) — khuyến nghị dùng **Table** có cột màu nền (heatmap) vì vừa thấy rõ mã quốc gia (`PRT`, `GBR`, `FRA`, `ESP`, `DEU`...) vừa xem được đồng thời 4 chỉ số mà không bị lỗi map mã `Unknown`/`CN`. Có thể đặt thêm **Geo chart** (Dimension = `country` kiểu Geo, Metric = `Record Count`) ngay cạnh bảng để báo cáo thêm sinh động!
   - Dimensions: `country`
   - Metrics: `Record Count`, `Ty le huy`, `ADR trung binh`, `Doanh thu uoc tinh`
   - Rows per page: `10`, Sort: `Record Count` Descending.
   - *Kiểm chứng:* `PRT` **48.477** lượt (hủy **56,73%**), `GBR` **12.119** (hủy **20,23%**), `FRA` **10.401** (hủy **18,58%**), `ESP` **8.560** (hủy **25,43%**), `DEU` **7.285** (hủy **16,72%**).

---

## Bước 5. Chia sẻ link (chế độ công khai chỉ xem) và chụp ảnh đầu ra

1. **Chia sẻ link dashboard:**
   - Góc phải trên, nhấn **Share** → tab **Manage access** → đổi *Link settings* thành **Unlisted — Anyone on the internet with the link can view** (hoặc *Public*).
   - Nhấn **Save** → **Copy link**.
   - Dán đường link vào file `03_dashboard/workflow/link_dashboard.txt`.
   - *Kiểm tra:* mở link đó trong cửa sổ ẩn danh (Incognito) để chắc chắn giảng viên mở được mà không cần xin quyền!

2. **Danh sách ảnh cần chụp và lưu vào `03_dashboard/hinh/` (định dạng PNG, rõ chữ, tắt khung chỉnh sửa — chụp ở chế độ View!):**

| Tên file ảnh | Nội dung chụp |
|---|---|
| `01_toan_trang_1_xu_huong.png` | Toàn bộ Trang 1 ở chế độ View (tiêu đề, 3 bộ lọc, 5 Scorecard, 3 Line Chart) |
| `02_scorecard_va_bo_loc.png` | Cận cảnh hàng 5 Scorecard + 3 bộ lọc (khi chưa lọc) |
| `03_line_luot_dat_theo_thang.png` | Cận cảnh Line Chart 1: Số lượt đặt theo tháng (City vs Resort) |
| `04_line_ty_le_huy_theo_thang.png` | Cận cảnh Line Chart 2: Tỷ lệ hủy theo tháng (có đường tham chiếu 37,1%) |
| `05_line_adr_theo_thang.png` | Cận cảnh Line Chart 3: ADR trung bình theo tháng (rõ điểm giao cắt tháng 7–8) |
| `06_toan_trang_2_phan_tich_sau.png` | Toàn bộ Trang 2 ở chế độ View (Mùa, Phân khúc, Top quốc gia) |
| `07_minh_chung_loc_tuong_tac.png` | Ảnh chụp minh chứng khi chọn bộ lọc (ví dụ lọc `season = He` hoặc `hotel = Resort Hotel`) để chứng minh tính tương tác |
| `pl_01_nguon_du_lieu_va_cong_thuc.png` | Ảnh chụp màn hình Data Source cho thấy kiểu `arrival_date = Date` và các Calculated Fields (đưa vào Phụ lục báo cáo) |

---

## Bước 6. Khắc phục nhanh các lỗi thường gặp trên Looker Studio

- **Biểu đồ đường chỉ hiện 1 đường tổng, không tách City/Resort:** Kiểm tra mục *Breakdown Dimension* đã kéo trường `hotel` vào chưa.
- **Trục X bị xếp lộn xộn (`Apr 2016`, `Aug 2015`... theo bảng chữ cái):** Nguyên nhân do dùng cột `arrival_date_month` (chuỗi) hoặc Sort theo Metric. Phải dùng cột `arrival_date` đặt kiểu **Year Month** và Sort theo `arrival_date` tăng dần (Ascending).
- **Tỷ lệ hủy hiện `0.37` thay vì `37.07%`:** Nhấn biểu tượng bút chì bên cạnh trường `Ty le huy` → đổi Data type sang **Percent**.
- **Tổng doanh thu ước tính khác 25,99 triệu EUR:** Kiểm tra công thức đã viết đúng `is_canceled = 0` (số 0, không có dấu ngoặc kép `"0"` nếu `is_canceled` là kiểu Number). Nếu lỡ để `is_canceled` là Text thì đổi kiểu về Number.
