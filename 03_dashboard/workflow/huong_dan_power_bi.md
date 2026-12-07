# Hướng dẫn từng bước dựng Dashboard xu hướng trên Power BI Desktop (Giao diện tiếng Việt)

> **Mục đích:** Dựng lại cùng Dashboard 2 trang trên **Power BI Desktop (bản miễn phí, giao diện tiếng Việt)** từ đúng file dùng chung `98_data/hotel_bookings_clean.csv` để kiểm chứng độc lập 100% số liệu với Looker Studio và làm minh chứng cho bảng **So sánh công cụ bậc cao học** (mục 3.4 và 4.9 báo cáo LaTeX).
> **Nguyên tắc:** Không sửa file `98_data/hotel_bookings_clean.csv`. Lưu file kết quả tại `03_dashboard/workflow/dashboard_xu_huong.pbix`.

---

## Bước 1. Nạp file CSV và kiểm tra kiểu dữ liệu (Power Query)

1. Mở **Power BI Desktop** → chọn **Báo cáo trống** (hoặc đóng màn hình chào mừng).
2. Trên thanh menu chọn tab **`Trang đầu`** → bấm **`Tải dữ liệu`** → chọn **`Văn bản/CSV`**.
3. Chọn file `98_data/hotel_bookings_clean.csv` trong thư mục dự án.
4. Trong cửa sổ xem trước:
   - **Nguồn gốc tệp:** chọn `65001: Unicode (UTF-8)`
   - **Dấu phân cách:** chọn `Dấu phẩy`
   - Bấm nút **`Chuyển đổi dữ liệu`** (không bấm thẳng *Tải* để kiểm tra kỹ dấu chấm thập phân).
5. Trong cửa sổ **Trình chỉnh sửa Power Query**:
   - Kiểm tra nhanh kiểu dữ liệu của các cột quan trọng (nhìn biểu tượng bên trái tên cột):
     - `arrival_date`: biểu tượng lịch (**Ngày**)
     - `adr` và `revenue_est`: biểu tượng `1.2` (**Số thập phân**) — kiểm tra dòng 4–5 phải là `75`, `98`, `196` (không bị nhân thành `750` hay `980`).
     - `is_canceled`: biểu tượng `123` (**Số nguyên**).
   - *Nếu `adr` hoặc `revenue_est` bị lệch do máy Windows cài vùng Việt Nam (dùng dấu phẩy làm dấu thập phân):*
     1. Nhìn khung **`Các bước đã áp dụng`** bên phải, bấm dấu `X` xóa bước **`Loại đã thay đổi`**.
     2. Chọn cột `adr` và `revenue_est` → bấm chuột phải vào tiêu đề cột → **`Thay đổi loại`** → **`Sử dụng ngôn ngữ…`** → Loại dữ liệu: **`Số thập phân`**, Ngôn ngữ: **`Tiếng Anh (Hoa Kỳ)`** → **OK**.
     3. Làm tương tự cho cột `arrival_date`: chuột phải → **`Thay đổi loại`** → **`Sử dụng ngôn ngữ…`** → Loại dữ liệu: **`Ngày`**, Ngôn ngữ: **`Tiếng Anh (Hoa Kỳ)`** → **OK**.
6. Bấm góc trái trên **`Đóng & Áp dụng`** để nạp đủ **119.203 dòng**.

---

## Bước 2. Tạo 2 cột phụ (hiển thị 26 tháng và sắp xếp đúng 4 mùa)

Nhìn thanh dọc ngoài cùng bên trái, bấm vào biểu tượng thứ 2 (**`Dạng xem bảng`** — hình bảng lưới), bấm chọn bảng `hotel_bookings_clean` bên phải, rồi trên thanh menu chọn **`Công cụ bảng`** → bấm **`Cột mới`** và dán lần lượt 2 công thức sau:

*(Lưu ý: tên hàm DAX luôn viết tiếng Anh. Nếu máy bạn báo gạch đỏ dấu phẩy `,` trong công thức DAX do cài đặt Windows tiếng Việt, hãy đổi dấu `,` giữa các tham số thành dấu chấm phẩy `;`.)*

1. **Cột Năm–Tháng (`ThangNam`)** — giúp trục X biểu đồ đường hiện đủ 26 tháng `2015-07` → `2017-08`:
   ```dax
   ThangNam = FORMAT(hotel_bookings_clean[arrival_date], "yyyy-MM")
   ```
   Bấm **Enter** để lưu.

2. **Cột thứ tự mùa (`ThuTuMua`)** — giúp 4 mùa xếp đúng thứ tự tự nhiên `Xuan → He → Thu → Dong` (không bị xếp theo bảng chữ cái `Dong, He, Thu, Xuan`):
   ```dax
   ThuTuMua = SWITCH(
       hotel_bookings_clean[season],
       "Xuan", 1,
       "He", 2,
       "Thu", 3,
       "Dong", 4,
       5
   )
   ```
   Bấm **Enter** để lưu.
   - **Bước quan trọng:** Bấm chọn cột **`season`** → trên thanh menu chọn tab **`Công cụ cột`** → bấm **`Sắp xếp theo cột`** → chọn **`ThuTuMua`**.

---

## Bước 3. Tạo 5 Thước đo KPI (DAX Measures)

Quay lại biểu tượng trên cùng bên trái (**`Dạng xem báo cáo`** — hình biểu đồ cột). Bấm chọn bảng `hotel_bookings_clean` ở khung **`Dữ liệu`** bên phải → trên tab **`Trang đầu`** bấm **`Thước đo mới`**, lần lượt dán 5 công thức dưới đây (tạo xong mỗi thước đo thì chỉnh ngay định dạng ở tab **`Công cụ đo lường`** phía trên):

| # | Công thức DAX (copy nguyên văn) | Định dạng trên tab `Công cụ đo lường` | Số chuẩn kiểm chứng |
|---|---|---|---|
| 1 | `Tong luot dat = COUNTROWS(hotel_bookings_clean)` | Định dạng: **Số nguyên**, bấm biểu tượng dấu phẩy `,` | **119.203** |
| 2 | `Ty le huy = AVERAGE(hotel_bookings_clean[is_canceled])` | Bấm biểu tượng **`%`**, đặt **2** chữ số thập phân | **37,07%** |
| 3 | `ADR trung binh = AVERAGE(hotel_bookings_clean[adr])` | Định dạng: **Tiền tệ (`€` Euro)** hoặc Số thập phân **2** số lẻ | **101,93 €** |
| 4 | `Doanh thu uoc tinh = CALCULATE(SUM(hotel_bookings_clean[revenue_est]), hotel_bookings_clean[is_canceled] = 0)` | Định dạng: **Tiền tệ (`€` Euro)**, **2** số lẻ | **25,99 triệu €** (`25.986.412,53`) |
| 5 | `Doanh thu mat do huy = CALCULATE(SUM(hotel_bookings_clean[revenue_est]), hotel_bookings_clean[is_canceled] = 1)` | Định dạng: **Tiền tệ (`€` Euro)**, **2** số lẻ | **16,72 triệu €** (`16.721.229,62`) |

---

## Bước 4. Dựng Trang 1 (`1. Tong quan & Xu huong`)

### 4.1. Chỉnh khổ trang và màu nền
1. Bấm đúp vào tên trang `Trang 1` ở góc dưới bên trái → đổi tên thành `1. Tong quan & Xu huong`.
2. Bấm chuột vào vùng trống trên trang → trong khung **`Trực quan hóa`** bên phải, bấm biểu tượng **cọ vẽ / con lăn** (**`Định dạng trang báo cáo của bạn`**):
   - **`Thiết đặt bảng tùy biến`** → Loại: **`Tùy chỉnh`**, Chiều rộng: **`1280`**, Chiều cao: **`1550`** *(hoặc giữ 16:9 nếu muốn chụp gọn 1 màn hình)*.
   - **`Nền bảng tùy biến`** → Màu: **`#F4F6F9`** (xám nhạt), Độ trong suốt: **`0%`**.

### 4.2. Thêm Header & Dải lưu ý
1. Tab **`Chèn`** → **`Hộp văn bản`**:
   - Gõ tiêu đề: `Dashboard Xu hướng Đặt phòng Khách sạn (2015–2017)` (cỡ chữ 20, In đậm, màu `#102A43`) và dòng phụ `Kỹ năng 3 – CT999 • Nguồn: hotel_bookings_clean.csv (119.203 lượt đặt)`.
   - Chọn hộp văn bản → khung Định dạng → **`Hiệu ứng`**: bật **`Nền`** `#FFFFFF`, bật **`Viền trực quan`** (`#DFE5EC`, Góc bo tròn `8 px`).
2. Thêm 1 **`Hộp văn bản`** nhỏ ngay dưới làm dải lưu ý (Nền `#FFF8E6`, Viền `#F5D78E`, chữ `#6B4E00`):
   - `Lưu ý phạm vi thời gian: Dữ liệu trải dài 26 tháng từ 01/07/2015 đến 31/08/2017 (năm 2015 chỉ có tháng 7–12; năm 2017 chỉ có tháng 1–8).`

### 4.3. Thêm 3 Bộ lọc (`Bộ cắt`) xếp ngang
Trong khung **`Trực quan hóa`**, chọn biểu tượng **`Bộ cắt`** (hình cái phễu trên bảng) **3 lần**, xếp 1 hàng ngang:
1. Bộ cắt 1: kéo **`hotel`** vào ô *Trường* → sang tab Định dạng → **`Thiết đặt bộ cắt`** → Kiểu: **`Danh sách thả xuống`**. Đổi tiêu đề thành `KHÁCH SẠN`.
2. Bộ cắt 2: kéo **`season`** vào ô *Trường* → Kiểu: **`Danh sách thả xuống`**. Đổi tiêu đề thành `MÙA (SEASON)`.
3. Bộ cắt 3: kéo **`arrival_date`** vào ô *Trường* → Kiểu: **`Ở giữa`** (hiện 2 ô chọn ngày + thanh trượt từ `01/07/2015` đến `31/08/2017`). Đổi tiêu đề thành `KHOẢNG THỜI GIAN`.

### 4.4. Tạo hàng 5 thẻ KPI tô màu bằng **`Thẻ (mới)`** (nhanh hơn Looker Studio!)
1. Trong khung **`Trực quan hóa`**, chọn **`Thẻ (mới)`** (biểu tượng hình chữ nhật có chữ `123` kèm tia sét).
2. Kéo **cả 5 Thước đo** vào ô **`Dữ liệu`** của đúng 1 visual `Thẻ (mới)` này theo thứ tự:
   - `Tong luot dat` → `Ty le huy` → `ADR trung binh` → `Doanh thu uoc tinh` → `Doanh thu mat do huy`.
   *(Power BI sẽ tự xếp 5 thẻ thành 1 hàng ngang đều tăm tắp!)*
3. Chuyển sang tab **`Định dạng hình ảnh của bạn`** (biểu tượng cọ vẽ):
   - **`Bố trí`**: Sắp xếp = **`Một hàng`**, Khoảng cách giữa các thẻ = `12 px`.
   - **`Thẻ`**:
     - Hình dạng: **`Hình chữ nhật bo góc`** (`8 px`)
     - Bật **`Nền`** `#FFFFFF`, bật **`Viền`** `#DFE5EC`, bật **`Đổ bóng`**.
     - Bật **`Thanh nhấn`** → Vị trí: **`Trên cùng`**, Độ rộng: **`4 px`**.
     - Ở ô **`Áp dụng thiết đặt cho`** (ngay đầu mục *Thẻ*), chọn lần lượt từng thước đo để đặt màu thanh nhấn riêng biệt:
       - `Tong luot dat`: **`#257DE0`** (xanh dương)
       - `Ty le huy`: **`#D93025`** (đỏ)
       - `ADR trung binh`: **`#F47230`** (cam)
       - `Doanh thu uoc tinh`: **`#1E8E3E`** (xanh lá)
       - `Doanh thu mat do huy`: **`#D93025`** (đỏ)
   - Trong mục **`Giá trị chú thích`**, bạn cũng có thể đổi màu chữ số tương ứng cho từng thước đo giống bản mẫu!

### 4.5. Tạo 3 Biểu đồ đường (`Biểu đồ đường`) xếp dọc
1. Chọn **`Biểu đồ đường`** trong khung *Trực quan hóa*, kéo rộng hết chiều ngang trang:
   - **Trục X:** kéo `ThangNam`
   - **Chú giải:** kéo `hotel`
   - **Trục Y:** kéo `Tong luot dat`
2. Sắp xếp đúng thứ tự thời gian: bấm dấu **`…`** ở góc phải trên của biểu đồ → **`Sắp xếp trục`** → **`ThangNam`** → **`Sắp xếp tăng dần`**.
3. Chỉnh đẹp ở tab **Định dạng**:
   - **`Trục X`**: Loại = **`Phân loại`** (để hiện rõ nhãn tháng).
   - **`Đường`** → **`Màu`**: `City Hotel` = `#257DE0`, `Resort Hotel` = `#F47230`; bật **`Dấu đánh dấu`** = Bật (hiện chấm tròn trên đường).
   - **`Chung`** → **`Tiêu đề`**: `1. Số lượt đặt phòng theo tháng (City Hotel vs Resort Hotel)`; **`Hiệu ứng`**: Nền `#FFFFFF`, Viền `#DFE5EC`, góc bo `8 px`.
4. Chọn biểu đồ đường vừa làm → bấm **`Ctrl+C`, `Ctrl+V` 2 lần** kéo thẳng xuống dưới:
   - **Biểu đồ 2:** thay *Trục Y* thành **`Ty le huy`**, đổi tiêu đề thành `2. Tỷ lệ hủy phòng theo tháng (%), tách theo khách sạn`.
     - Thêm đường trung bình 37,1%: bấm vào biểu tượng **kính lúp** (**`Thêm phân tích khác vào hình ảnh của bạn`**) ở khung *Trực quan hóa* → mở **`Đường hằng số trục Y`** → bấm **`+ Thêm đường`** → nhập Giá trị **`0.3707`** (hoặc `0,3707`), Kiểu đường nét đứt màu xám, bật **`Nhãn dữ liệu`**.
   - **Biểu đồ 3:** thay *Trục Y* thành **`ADR trung binh`**, đổi tiêu đề thành `3. Giá phòng trung bình mỗi đêm – ADR theo tháng (EUR)`.

---

## Bước 5. Dựng Trang 2 (`2. Mua, Phan khuc & Quoc gia`)

1. Bấm dấu **`+`** ở đáy màn hình để thêm trang mới, đổi tên thành `2. Mua, Phan khuc & Quoc gia`, đặt cùng khổ trang và nền `#F4F6F9`.
2. **Đồng bộ 3 Bộ cắt sang Trang 2:**
   - Quay lại Trang 1 → trên thanh menu chọn tab **`Xem`** → tích chọn **`Đồng bộ hóa bộ cắt`**.
   - Lần lượt bấm vào từng Bộ cắt (`hotel`, `season`, `arrival_date`) trên Trang 1 → ở bảng *Đồng bộ hóa bộ cắt* bên phải, tích chọn **cả 2 ô (Đồng bộ & Hiển thị)** ở dòng Trang 2. Ba bộ lọc sẽ tự xuất hiện đúng vị trí trên Trang 2!
   - Copy Header và Dải lưu ý sang Trang 2 rồi đổi tiêu đề thành `Phân tích Theo Mùa, Phân khúc Thị trường & Quốc gia (2015–2017)`.
3. Dựng 4 biểu đồ trên Trang 2:
   - **Biểu đồ 4 (góc trái trên – `Biểu đồ cột theo cụm`):**
     - **Trục X:** `season` | **Chú giải:** `hotel` | **Trục Y:** `ADR trung binh`.
     - Tab Định dạng: bật **`Nhãn dữ liệu`**, màu `City Hotel` = `#257DE0`, `Resort Hotel` = `#F47230`, tiêu đề: `4. ADR trung bình theo mùa và khách sạn (EUR)`.
   - **Biểu đồ 5 (góc phải trên – `Biểu đồ cột theo cụm`):**
     - `Ctrl+C` / `Ctrl+V` Biểu đồ 4 sang bên phải → đổi *Trục Y* thành **`Doanh thu uoc tinh`**, tiêu đề: `5. Doanh thu ước tính (không hủy) theo mùa (EUR)`.
   - **Biểu đồ 6 (giữa trang, rộng toàn chiều ngang – `Biểu đồ đường và cột theo cụm`):**
     - **Trục X:** `market_segment`
     - **Trục Y cột:** `Tong luot dat` (màu `#257DE0`)
     - **Trục Y đường:** `Ty le huy` (màu `#F47230`, bật Dấu đánh dấu)
     - Bấm `…` góc phải trên biểu đồ → **`Sắp xếp trục`** → `Tong luot dat` → **`Sắp xếp giảm dần`**; bật **`Nhãn dữ liệu`**; tiêu đề: `6. Số lượt đặt và tỷ lệ hủy theo phân khúc thị trường`.
   - **Biểu đồ 7 (dưới cùng, rộng toàn chiều ngang – `Bảng`):**
     - Kéo vào mục **`Cột`**: `country`, `Tong luot dat`, `Ty le huy`, `ADR trung binh`, `Doanh thu uoc tinh`.
     - **Lọc đúng Top 10 quốc gia:** mở bảng **`Bộ lọc`** (ngay bên trái khung *Trực quan hóa*) → mở rộng mục `country` (dưới *Bộ lọc trên hình ảnh này*) → **Loại bộ lọc** chọn **`Top N`** → Hiển thị mục: **`Trên cùng`** nhập **`10`** → kéo **`Tong luot dat`** vào ô **`Theo giá trị`** → bấm **`Áp dụng bộ lọc`**.
     - **Tô màu Heatmap cho 4 cột số:** trong khung *Trực quan hóa* mục `Cột`, bấm mũi tên thả xuống bên cạnh từng Thước đo → **`Định dạng có điều kiện`** → **`Màu nền`** → chọn dải màu nhạt đến đậm (xanh dương cho Lượt đặt, cam cho Tỷ lệ hủy, tím cho ADR, xanh lá cho Doanh thu) → **OK**.

---

## Bước 6. Kiểm chứng chéo, lưu file `.pbix` và chụp ảnh đối chiếu

1. **Kiểm chứng chéo với Looker Studio:**
   - Khi chưa lọc: 5 thẻ KPI phải khớp chính xác **`119.203` | `37,07%` | `101,93 €` | `25,99 triệu €` | `16,72 triệu €`**.
   - Thử chọn `hotel = Resort Hotel` trên Bộ cắt: 5 thẻ phải nhảy đúng **`40.045` | `27,77%` | `94,99 €` | `11,60 triệu €` | `5,84 triệu €`**.
   - Bỏ chọn lọc để đưa Dashboard về trạng thái ban đầu.
2. **Lưu file dự án:** **`Tệp`** → **`Lưu dưới dạng`** → `03_dashboard/workflow/dashboard_xu_huong.pbix`.
3. **Chụp ảnh đối chiếu lưu vào `03_dashboard/hinh/`:**
   - `10_powerbi_trang_1.png` (toàn Trang 1 trên Power BI Desktop)
   - `11_powerbi_trang_2.png` (toàn Trang 2 trên Power BI Desktop)
   - `pl_02_powerbi_dax.png` (tùy chọn – chụp công thức DAX đưa vào Phụ lục)
