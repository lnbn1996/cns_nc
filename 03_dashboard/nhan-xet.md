# Nhận xét – Kỹ năng 3: Dashboard xu hướng (Looker Studio)

> **Trạng thái:** **Xong** (07/12/2026 — đã hoàn tất cả bản chính **Looker Studio** và bản đối chiếu **Power BI Desktop**). Toàn bộ số liệu trên Looker Studio và Power BI Desktop đều đã được kiểm chứng khớp **100%** với các bảng tính độc lập từ `98_data/hotel_bookings_clean.csv` (119.203 lượt đặt) lưu trong `03_dashboard/ketqua/*.csv`. **Link xem công khai Looker Studio (Unlisted – Anyone on the internet with the link can view):** https://datastudio.google.com/reporting/978534c9-f827-4fa7-b63c-30cc68e7ed38/page/FH2EG (lưu trong `workflow/link_dashboard.txt`); **file Power BI Desktop đối chiếu:** `workflow/dashboard_xu_huong.pbix` (1,44 MB); bộ 12 ảnh chế độ View/PDF lưu tại `hinh/01_*.png` – `hinh/11_*.png` và `hinh/pl_01_*.png`.
> Các nhận định **in đậm có ghi "(suy luận)"** là diễn giải nghiệp vụ từ dữ liệu, không phải số đếm trực tiếp. Mọi quan hệ mô tả dưới đây là thống kê mô tả, không hàm ý quan hệ nhân quả.

---

## 1. Thiết lập Dashboard và mô tả chỉ số (cho mục 3.5.3 báo cáo)

### 1.1. Nguồn dữ liệu và phạm vi thời gian

- **Nguồn dữ liệu:** `98_data/hotel_bookings_clean.csv` (119.203 dòng, 35 cột, 17,3 MB, UTF-8), gồm hai khách sạn tại Bồ Đào Nha là City Hotel (Lisbon) và Resort Hotel (Algarve) (Antonio và cộng sự, 2019). Không chỉnh sửa file gốc; dữ liệu được nạp trực tiếp lên Looker Studio bằng kết nối **File Upload** (hỗ trợ tối đa 100 MB/tệp, nhanh và ổn định hơn Google Sheets khi bảng có 4,17 triệu ô).
- **Trường thời gian và kinh nghiệm kỹ thuật thực tế:** Khi nạp `hotel_bookings_clean.csv` qua `CSV File Upload`, Looker Studio (hiện hiển thị tên *Data Studio*) mặc định nhận cột `arrival_date` (`YYYY-MM-DD`) là kiểu `Text` và báo lỗi *"Can't convert to date"* khi đổi kiểu trực tiếp. Nhóm giữ nguyên file CSV gốc và tạo trường tính toán **`Ngay den`** bằng công thức `PARSE_DATE("%Y-%m-%d", arrival_date)` (tự động nhận kiểu **Date**), sau đó hiển thị theo mức **Year Month** (`Jul 2015` – `Aug 2017`) trên các biểu đồ đường.
- **Lưu ý quan trọng về phạm vi 26 tháng:** Dữ liệu trải từ **01/07/2015 đến 31/08/2017** (26 tháng), trong đó **năm 2015 chỉ có 6 tháng (tháng 7–12)**, **năm 2016 đủ 12 tháng**, và **năm 2017 chỉ có 8 tháng (tháng 1–8)**. Vì vậy:
  - không so trực tiếp tổng lượt đặt giữa các năm mà phải quy về **trung bình lượt/tháng** hoặc so sánh **từng tháng (`Year-Month`)**;
  - khi gộp theo tháng lịch (1–12), **tháng 7 và tháng 8 xuất hiện 3 năm** còn các tháng khác chỉ xuất hiện 2 năm; tương tự, **mùa Hè (`He`) gồm 8 tháng dữ liệu** trong khi Xuân, Thu, Đông mỗi mùa chỉ gồm 6 tháng.

### 1.2. Cấu trúc Dashboard (2 trang, 3 bộ lọc đồng bộ)

- **Bộ lọc tương tác (Controls, áp dụng Report-level đồng bộ cả 2 trang):**
  1. Khách sạn (`hotel`: City Hotel / Resort Hotel);
  2. Mùa (`season`: `Xuan`, `He`, `Thu`, `Dong`);
  3. Khoảng thời gian (`Date range control` trên `Ngay den`, mặc định `Jul 1, 2015 - Aug 31, 2017`).
- **Trang 1 (`1. Tong quan & Xu huong`):** Header + dải lưu ý phạm vi 26 tháng + thanh 3 bộ lọc + 5 thẻ Scorecard tô màu phân biệt + 3 biểu đồ đường (Line Chart) theo `Ngay den (Year Month)` tách theo `hotel` (số lượt đặt, tỷ lệ hủy kèm đường tham chiếu 37,1%, ADR trung bình) [`hinh/01_toan_trang_1_xu_huong.png` – `hinh/05_line_adr_theo_thang.png`].
- **Trang 2 (`2. Mua, Phan khuc & Quoc gia`):** 2 biểu đồ cột đôi so sánh ADR và doanh thu ước tính theo `season` × `hotel`; 1 Combo chart (cột + đường) theo `market_segment`; 1 bảng nhiệt (Table with heatmap) Top 10 quốc gia theo `country` [`hinh/06_toan_trang_2_phan_tich_sau.png` – `hinh/09_top_10_quoc_gia.png`].
- **Link xem Dashboard Looker Studio (Unlisted – công khai chỉ xem):** https://datastudio.google.com/reporting/978534c9-f827-4fa7-b63c-30cc68e7ed38/page/FH2EG (lưu tại `workflow/link_dashboard.txt`; Data credentials = *Owner's credentials*).
- **Bản xem trước tương tác cục bộ:** `workflow/dashboard_xem_truoc.html` (nhúng toàn bộ số liệu thực từ `hotel_bookings_clean.csv`, có đầy đủ 3 bộ lọc để kiểm chứng đối chiếu).

### 1.3. Bảng mô tả chỉ số (đầu ra bắt buộc)

Nguồn kiểm chứng: `ketqua/mo_ta_chi_so.csv`, `ketqua/tong_quan_scorecard.csv`.

| Tên chỉ số | Thành phần | Công thức trên Looker Studio | Định dạng | Giá trị toàn tập | Ý nghĩa kinh doanh |
|---|---|---|---|---|---|
| Tổng lượt đặt | Scorecard, Line chart | `Record Count` | Số nguyên | **119.203** | Quy mô nhu cầu đặt phòng tổng thể và biến động theo thời gian, khách sạn. |
| Tỷ lệ hủy | Scorecard, Line chart | `AVG(is_canceled)` | Phần trăm (`%`) | **37,07%** | Tỷ trọng lượt bị hủy trên tổng lượt đặt; thước đo rủi ro vận hành chính. |
| ADR trung bình | Scorecard, Line chart | `AVG(adr)` | Tiền tệ (`EUR`) | **101,93 EUR** | Giá phòng bình quân mỗi đêm (Average Daily Rate); phản ánh sức cầu và chiến lược giá. |
| Doanh thu ước tính (không hủy) | Scorecard (tùy chọn) | `SUM(CASE WHEN is_canceled = 0 THEN revenue_est ELSE 0 END)` | Tiền tệ (`EUR`) | **25.986.412,53 EUR** | Doanh thu phòng thực thu ước tính từ 75.009 lượt thật sự lưu trú (`adr × total_nights`). |
| Doanh thu mất do hủy | Scorecard (tùy chọn) | `SUM(CASE WHEN is_canceled = 1 THEN revenue_est ELSE 0 END)` | Tiền tệ (`EUR`) | **16.721.229,62 EUR** | Quy mô thất thu tiềm năng từ 44.194 lượt hủy (chiếm **39,15%** tổng doanh thu tiềm năng). |
| Số đêm lưu trú TB | Chỉ số bổ sung | `AVG(total_nights)` | Số thập phân | **3,43 đêm** | Giải thích chênh lệch tỷ trọng doanh thu giữa Resort Hotel (4,32 đêm) và City Hotel (2,97 đêm). |
| Thời gian đặt trước TB | Chỉ số bổ sung | `AVG(lead_time)` | Số thập phân | **104,11 ngày** | Liên kết với rủi ro hủy ở Kỹ năng 1 và Kỹ năng 4. |

---

## 2. Kết quả phân tích xu hướng và nhu cầu theo mùa (cho mục 4.4 báo cáo)

### 2.1. Tổng quan và khác biệt giữa City Hotel và Resort Hotel

Nguồn: `ketqua/tong_quan_scorecard.csv`.

| Chỉ số | Toàn tập | City Hotel | Resort Hotel | Chênh lệch (City − Resort) |
|---|---|---|---|---|
| Tổng lượt đặt (% tỷ trọng) | 119.203 (100,0%) | 79.158 (66,41%) | 40.045 (33,59%) | +39.113 (+32,82 đpt) |
| Lượt không hủy / Lượt hủy | 75.009 / 44.194 | 46.084 / 33.074 | 28.925 / 11.120 | — |
| Tỷ lệ hủy | **37,07%** | **41,78%** | **27,77%** | **+14,01 đpt** |
| ADR trung bình (toàn tập) | **101,93 EUR** | **105,44 EUR** | **94,99 EUR** | **+10,45 EUR** |
| ADR TB lượt không hủy / lượt hủy | 100,17 / 104,91 | 106,04 / 104,61 | 90,83 / 105,81 | — |
| Doanh thu ước tính (không hủy) | **25,99 triệu EUR** | 14,39 triệu EUR (55,36%) | 11,60 triệu EUR (44,64%) | +2,78 triệu EUR |
| Doanh thu mất do hủy (% tiềm năng) | **16,72 triệu EUR (39,15%)** | 10,88 triệu EUR (43,06%) | 5,84 triệu EUR (33,49%) | +5,04 triệu EUR |
| Số đêm TB / Đặt trước TB | 3,43 đêm / 104,11 ngày | 2,97 đêm / 109,89 ngày | 4,32 đêm / 92,69 ngày | −1,35 đêm / +17,20 ngày |

**Nhận xét chính:**
- **Quy mô và cơ cấu doanh thu:** City Hotel chiếm đúng **2/3 tổng lượt đặt (66,41%)**, gần gấp đôi Resort Hotel (33,59%), nhưng chỉ đóng góp **55,36% doanh thu thực tế** (14,39 triệu EUR so với 11,60 triệu EUR của Resort Hotel). Nguyên nhân trực tiếp gồm hai yếu tố: Resort Hotel có tỷ lệ hủy thấp hơn **14,01 điểm phần trăm** (27,77% so với 41,78%) và thời gian lưu trú trung bình dài hơn **45,5%** (4,32 đêm so với 2,97 đêm).
- **Rò rỉ doanh thu do hủy phòng:** Tổng doanh thu tiềm năng mất do hủy lên tới **16,72 triệu EUR**, tương đương **39,15%** tổng giá trị đặt phòng (42,71 triệu EUR). Riêng City Hotel mất tới **43,06%** doanh thu tiềm năng. Điều này xác nhận mức độ nghiêm trọng của bài toán thất thu do hủy phòng được nêu trong nghiên cứu của Kmiecik và Antonio (2026) và Ramos Mir và cộng sự (2026).
- **Chênh lệch giá giữa lượt hủy và không hủy ở Resort Hotel:** Tại Resort Hotel, lượt bị hủy có ADR trung bình **105,81 EUR**, cao hơn hẳn lượt thật sự lưu trú (**90,83 EUR**, chênh +14,98 EUR), trong khi ở City Hotel hai mức này gần ngang nhau (104,61 vs 106,04 EUR). **(Suy luận) Điều này cho thấy khách đặt Resort vào mùa cao điểm giá đắt dễ thay đổi kế hoạch hoặc hủy khi tìm được mức giá tốt hơn**, khớp với quyết định lập thêm mô hình đối chứng ở Kỹ năng 5.

### 2.2. Tháng cao điểm về lượt đặt và lưu ý hiệu ứng lịch 26 tháng

Nguồn: `ketqua/xu_huong_theo_thang.csv`, `ketqua/theo_thang_trong_nam.csv`, `ketqua/theo_nam.csv`.

- **Trên chuỗi thời gian 26 tháng (`Year-Month`, đúng cách hiển thị trên Looker Studio):**
  - **Tháng có tổng lượt đặt cao nhất:** **2017-05** đạt **6.305 lượt** (City 4.548; Resort 1.757), theo sau là **2016-10** với **6.196 lượt** (City 4.212; Resort 1.984), **2017-04** (5.653 lượt) và **2017-06** (5.639 lượt).
  - **Tháng thấp điểm lượt đặt nhất:** **2016-01** chỉ có **2.248 lượt** (City 1.364; Resort 884) và **2015-11** có **2.337 lượt** (City 1.233; Resort 1.104).
  - **Động lực tăng trưởng qua các năm (tính theo trung bình lượt/tháng để loại sai lệch số tháng):** tổng lượt đặt tăng đều từ **3.660,3 lượt/tháng** (2015, 6 tháng) → **4.718,5 lượt/tháng** (2016, 12 tháng) → **5.077,4 lượt/tháng** (2017, 8 tháng). Tuy nhiên, cần lưu ý 2015 thiếu mùa Xuân (tháng 3–6) và 2017 thiếu mùa Thu–Đông cuối năm (tháng 9–12).
- **Phát hiện phương pháp về tháng cao điểm (bẫy cộng dồn 3 năm):**
  - Nếu cộng tổng đơn thuần theo tháng lịch 1–12, tháng 8 (13.857 lượt) và tháng 7 (12.643 lượt) đứng đầu chỉ vì **xuất hiện 3 lần** (2015, 2016, 2017).
  - Khi chia đúng theo số năm có dữ liệu (`ketqua/theo_thang_trong_nam.csv`), **tháng 5 mới là tháng cao điểm nhất về lượng lượt đặt bình quân/năm (5.890,0 lượt/năm)**, tiếp đến là **tháng 10 (5.573,5)**, **tháng 4 (5.539,0)** và **tháng 6 (5.464,5)**; tháng 8 xếp thứ 6 (**4.619,0 lượt/năm**) và tháng 7 xếp thứ 8 (**4.214,3 lượt/năm**); thấp nhất là **tháng 1 (2.960,5 lượt/năm)**.
- **Khác biệt nhịp cầu theo tháng giữa hai khách sạn:**
  - **City Hotel** mang mô hình **hai đỉnh rõ rệt**: Xuân muộn (**tháng 4–6**, đỉnh `2017-05`: 4.548 lượt) và Thu sớm (**tháng 9–10**, đỉnh `2016-10`: 4.212 lượt), rồi giảm sâu vào mùa Đông (`2015-11`: 1.233; `2016-01`: 1.364). **(Suy luận) Nhịp cầu hai đỉnh Xuân–Thu đặc trưng cho khách sạn đô thị tại thủ đô Lisbon, nơi kết hợp khách du lịch ngắm cảnh thời tiết ôn hòa với khách hội nghị, công tác ngoài kỳ nghỉ hè.**
  - **Resort Hotel** có số lượt đặt theo tháng ổn định hơn nhiều (dao động **884–1.984 lượt/tháng**, đỉnh `2016-10`: 1.984 lượt, `2016-04`: 1.867, `2017-08`: 1.800), nhưng doanh thu lại dồn cực mạnh vào mùa Hè do giá phòng tăng vọt và số đêm lưu trú dài.

### 2.3. Mùa có ADR cao nhất và hiện tượng đảo chiều giá City/Resort

Nguồn: `ketqua/theo_mua.csv`, `ketqua/xu_huong_theo_thang.csv`.

| Mùa (`season`) | Số tháng dữ liệu | ADR City (EUR) | ADR Resort (EUR) | ADR chung (EUR) | DT ước tính City (triệu EUR) | DT ước tính Resort (triệu EUR) | Tỷ lệ hủy chung |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xuân (`Xuan`, T3–5) | 6 | 109,65 | 71,72 | 97,44 | 4,03 | 2,11 | 37,83% |
| **Hè (`He`, T6–8)** | **8** | **114,97** | **156,67** | **128,91** | **5,13** | **6,47** | **38,75%** |
| Thu (`Thu`, T9–11) | 6 | 101,31 | 69,07 | 90,99 | 3,29 | 1,95 | 36,88% |
| Đông (`Dong`, T12–2) | 6 | 85,83 | 58,24 | 75,26 | 1,94 | 1,07 | 33,12% |

- **Mùa có ADR cao nhất:** **Mùa Hè (`He`)** dẫn đầu tuyệt đối với ADR trung bình **128,91 EUR**, cao hơn mùa Đông (**75,26 EUR**) tới **+53,65 EUR (+71,3%)**. Riêng **Resort Hotel** mùa Hè đạt **156,67 EUR**, gấp **2,69 lần** mùa Đông (**58,24 EUR**), và tạo ra **6,47 triệu EUR** doanh thu thực tế — **vượt cả City Hotel (5,13 triệu EUR)** dù số lượt đặt mùa Hè của Resort chỉ bằng một nửa City (12.510 so với 24.919 lượt).
- **Hiện tượng giao cắt (đảo chiều) ADR giữa hai khách sạn trên Line Chart:**
  - Trong **10 tháng mỗi năm (tháng 9 đến tháng 6 năm sau)**, đường ADR của **City Hotel luôn nằm trên Resort Hotel** (thường cao hơn 20–45 EUR/đêm).
  - Riêng **tháng 7 và tháng 8 ở cả 3 năm (2015, 2016, 2017)**, đường ADR của **Resort Hotel vọt vượt hẳn lên trên City Hotel**:
    - `2015-08`: Resort **155,55 EUR** vs City **78,00 EUR** (+77,55 EUR);
    - `2016-08`: Resort **190,96 EUR** vs City **119,13 EUR** (+71,83 EUR);
    - `2017-08`: Resort **207,35 EUR** (đỉnh toàn chuỗi) vs City **139,51 EUR** (+67,84 EUR).
  - Biên độ mùa vụ của Resort Hotel cực rộng: đỉnh `2017-08` (**207,35 EUR**) gấp **4,49 lần** đáy `2015-11` (**46,14 EUR**) và **4,42 lần** `2016-01` (**46,93 EUR**), trong khi City Hotel chỉ dao động gấp ~2,0 lần (`2015-07`: 69,92 EUR đến `2017-08`: 139,51 EUR).
- **Xu hướng tăng giá theo năm (lạm phát giá phòng / nhu cầu du lịch tăng):** So sánh cùng kỳ tháng 8 qua 3 năm, ADR chung tăng từ **106,17 EUR (2015)** → **143,07 EUR (2016)** → **164,32 EUR (2017)** (**+54,8%** sau 2 năm). Tương tự, tháng 7 tăng từ 97,90 → 125,80 → 143,10 EUR (+46,2%).
- **Liên kết chặt chẽ với Kỹ năng 5 (Hồi quy):** Hiện tượng đảo chiều ADR vào tháng 7–8 giải thích trực quan vì sao mô hình hồi quy tuyến tính không có biến tương tác ở Kỹ năng 5 chỉ ước lượng một hệ số cố định `Resort = −23,14 EUR` ở mọi tháng (đạt R² = 0,541), còn mô hình phi tuyến Random Forest bắt được tương tác `hotel × tháng` đã nâng R² lên 0,648.

### 2.4. Xu hướng tỷ lệ hủy theo thời gian

Nguồn: `ketqua/xu_huong_theo_thang.csv`.

- **Chênh lệch bền vững giữa hai khách sạn:** City Hotel có tỷ lệ hủy cao hơn Resort Hotel ở **24/26 tháng**. Trung bình City hủy **41,78%** (dao động 24,41%–67,26%), Resort hủy **27,77%** (dao động 13,46%–38,50%).
- **Các điểm cực trị đáng chú ý:**
  - **Đỉnh đột biến `2015-07` ở City Hotel (67,26% — 939/1.396 lượt hủy):** cao bất thường ngay tháng đầu của tập dữ liệu, trong khi Resort cùng tháng chỉ hủy 23,24%.
  - **Đáy toàn chuỗi:** `2015-11` có tỷ lệ hủy chung thấp nhất (**20,80%**: City 24,41%, Resort 16,76%); riêng Resort Hotel đạt đáy vào `2016-01` (**13,46%**, chỉ 119/884 lượt).
- **Xu hướng tăng rủi ro hủy tại Resort Hotel năm 2017:** Tỷ lệ hủy của Resort tăng đều qua các năm: **25,73%** (2015) → **26,55%** (2016) → **30,78%** (2017). Đặc biệt vào mùa Hè 2017 (`2017-06`: 37,67%; `2017-07`: 37,63%; `2017-08`: 38,50%), tỷ lệ hủy của Resort đã **vượt nhẹ City Hotel** trong 2 tháng cuối (`2017-07`: 37,23%; `2017-08`: 35,89%). **(Suy luận) Khi giá phòng Resort tăng kịch trần lên 178–207 EUR/đêm vào Hè 2017, khách đặt nghỉ dưỡng có xu hướng đặt sớm giữ chỗ rồi hủy cao hơn rõ rệt.**
- **Đối chiếu với phát hiện đặt khối `Non Refund` ở Kỹ năng 4:** Các tháng tỷ lệ hủy của City Hotel bật cao (`2015-08`: 49,72%; `2016-10`: 46,23%; `2017-04`: 49,12%; `2017-05`: 48,75%) đều trùng với các tháng tỷ lệ đặt cọc `Non Refund` đạt mức cao (16,9%–28,0% tổng lượt City). Ngược lại, tháng 7–8 năm 2016 và 2017 có tỷ lệ `Non Refund` rất thấp (1,9%–8,9%) thì tỷ lệ hủy của City Hotel lại hạ xuống mức 33,3%–37,2%. Tuy vậy, tương quan theo tháng giữa tỷ lệ hủy và tỷ lệ `Non Refund` của City Hotel chỉ ở **mức vừa** (Pearson r = 0,43; Spearman ρ = 0,64; 26 tháng). Bỏ lượt `Non Refund` thì bốn tháng đỉnh trên chỉ còn hủy 34,3%–37,1%, nghĩa là đặt khối `Non Refund` **góp phần tạo các đỉnh hủy** của City Hotel, phù hợp với Kỹ năng 4, nhưng không giải thích toàn bộ biến động theo tháng.

### 2.5. Phân tích bổ sung theo phân khúc thị trường và quốc gia

Nguồn: `ketqua/theo_phan_khuc.csv`, `ketqua/top_quoc_gia.csv`.

- **Phân khúc thị trường (`market_segment`):**
  - **Online TA** là nguồn khách lớn nhất: **56.407 lượt (47,32%)**, ADR cao nhất (**117,32 EUR**), mang về **13,71 triệu EUR** doanh thu thực (52,75% tổng doanh thu) nhưng cũng mất **10,23 triệu EUR** do hủy (tỷ lệ hủy 36,76%).
  - **Offline TA/TO** đứng thứ hai về lượt (**24.181 lượt, 20,29%**), tỷ lệ hủy 34,33% (nhưng chênh rất mạnh giữa City 42,88% và Resort 15,21%).
  - **Groups** (**19.790 lượt, 16,60%**) có **tỷ lệ hủy cao nhất toàn hệ thống: 61,11%** (City Hotel tới **68,92%**), làm doanh thu mất do hủy (**2,80 triệu EUR**) vượt xa doanh thu thực thu (**1,87 triệu EUR**).
  - **Direct** (**12.580 lượt, 10,55%**) là kênh ổn định nhất trong bốn phân khúc lớn: ADR **115,64 EUR** (gần ngang Online TA) trong khi tỷ lệ hủy chỉ **15,37%** (Resort chỉ 13,49%), mang về **4,10 triệu EUR** doanh thu thực. *(Suy luận: đặt trực tiếp không phải trả hoa hồng đại lý nên biên lợi nhuận có thể cao hơn; dữ liệu không có thông tin chi phí hoa hồng.)*
- **Quốc gia (`country`):**
  - **PRT (Bồ Đào Nha – khách nội địa)** chiếm **40,67% tổng lượt (48.477 lượt)** nhưng có tỷ lệ hủy cao đột biến **56,73%** (khớp phát hiện ở Kỹ năng 2 và Kỹ năng 4 rằng 97,2% lượt đặt khối `Non Refund` ghi mã `PRT`).
  - Các thị trường khách quốc tế châu Âu trọng điểm gồm **GBR (12.119 lượt, 10,17%; hủy 20,23%)**, **FRA (10.401 lượt, 8,73%; hủy 18,58%)**, **ESP (8.560 lượt, 7,18%; hủy 25,43%)**, **DEU (7.285 lượt, 6,11%; hủy 16,72%)** đều có tỷ lệ hủy thấp hơn PRT từ 2,2 đến 3,4 lần và đóng góp doanh thu thực tế rất bền vững (riêng GBR + FRA + ESP + DEU mang về **11,52 triệu EUR**, bằng 44,3% tổng doanh thu thực tế toàn bộ dữ liệu).

---

## 3. So sánh công cụ trực quan hóa (cho mục 3.4 và 4.9 báo cáo)

Đáp ứng yêu cầu bậc cao học, nhóm đối chiếu **Looker Studio** (công cụ chính) với **Python (`matplotlib`)** (`python/phan_tich_xu_huong.py`) và **Power BI Desktop** (bản miễn phí cài cục bộ) trên cùng tập dữ liệu `hotel_bookings_clean.csv` theo 6 tiêu chí quy định ở mục 4 (`tong-quan-de-tai.md`):

| Tiêu chí | Looker Studio (Công cụ chính) | Python (`matplotlib` / `plotly`) | Power BI Desktop (Miễn phí) |
|---|---|---|---|
| **1. Độ chính xác & tái lập** | Chính xác 100% khi cấu hình đúng kiểu `Date` và công thức Calculated Field (đã kiểm chứng trùng khớp `ketqua/*.csv`). Tái lập thao tác kéo-thả phải ghi lại bằng tài liệu hướng dẫn và ảnh cấu hình. | Chính xác tuyệt đối và **tái lập hoàn toàn tự động** bằng mã nguồn (`.py`), thuận lợi kiểm chứng hàng loạt số liệu. | Chính xác cao (DAX chặt chẽ), lưu thành file `.pbix` để mở lại nguyên trạng. |
| **2. Thời gian & công sức** | **Nhanh nhất** (khoảng 30–45 phút để dựng đủ 2 trang có bộ lọc tương tác); không cần viết code. | Tốn thời gian viết code và căn chỉnh thẩm mỹ biểu đồ; tạo dashboard có bộ lọc tương tác phức tạp hơn (cần Dash/Streamlit). | Trung bình (45–60 phút), cần làm quen cú pháp DAX cho các chỉ số có điều kiện. |
| **3. Khả năng giải thích & tương tác** | **Rất cao:** người xem (giảng viên, quản lý) bấm trực tiếp vào link web để lọc theo khách sạn, mùa, khoảng ngày mà không cần cài phần mềm. | Biểu đồ tĩnh (`matplotlib`) đẹp, sắc nét cho báo cáo LaTeX nhưng **không tương tác** (trừ khi xuất HTML bằng Plotly). | Tương tác cục bộ rất mạnh, nhưng **bản miễn phí không chia sẻ link web công khai** cho người ngoài dễ dàng như Looker Studio. |
| **4. Giới hạn dung lượng** | File Upload hỗ trợ tới **100 MB/tệp** (file dữ liệu 17,3 MB chạy mượt); nếu nối qua Google Sheets sẽ chậm (giới hạn 10 triệu ô). | Chỉ phụ thuộc RAM máy tính (xử lý 119.203 dòng trong < 2 giây). | Bản miễn phí hỗ trợ tệp `.pbix` tới ~1 GB, xử lý 119 nghìn dòng rất nhanh trên máy Windows. |
| **5. Chi phí** | **Miễn phí hoàn toàn** với tài khoản Google. | **Miễn phí**, mã nguồn mở. | **Miễn phí** bản Desktop (chia sẻ online cần giấy phép Pro trả phí). |
| **6. Bảo mật khi tải dữ liệu** | Dữ liệu phải **tải lên máy chủ đám mây Google** — chỉ phù hợp với dữ liệu đã ẩn danh như *Hotel Booking Demand*; không được tải dữ liệu cá nhân nhạy cảm. | **An toàn nhất:** toàn bộ dữ liệu chạy cục bộ trên máy, không gửi lên bên thứ ba. | **An toàn cao** khi chỉ chạy cục bộ trên máy tính; rủi ro chỉ phát sinh nếu xuất bản lên dịch vụ đám mây. |

**Phương án lựa chọn đề xuất & kết quả đối chiếu thực nghiệm với Power BI Desktop:**
Nhóm đã trực tiếp dựng lại **cùng Dashboard 2 trang** trên **Power BI Desktop 2.159** (`workflow/dashboard_xu_huong.pbix`, 1,44 MB; ảnh xuất 200 DPI tại `hinh/10_powerbi_trang_1.png`, `hinh/11_powerbi_trang_2.png`) và đối chiếu với Looker Studio:
- **Độ khớp số liệu:** Cả 5 chỉ số KPI (`119.203` | `37,07%` | `101,93 €` | `25,99 triệu €` | `16,72 triệu €`), 3 đường xu hướng 26 tháng, 4 mùa, 7 phân khúc và Top 10 quốc gia (riêng Top 10 chiếm `100.644` lượt = `84,43%` tổng lượt và `21,04 triệu €` doanh thu thực) đều **trùng khớp 100%** giữa Looker Studio, Power BI Desktop và các bảng CSV đối chiếu.
- **Điểm mạnh thực tế quan sát được ở Power BI Desktop:** (1) Nén 17,3 MB CSV còn đúng **1,44 MB** trong file `.pbix` nhờ động cơ cột VertiPaq và chạy ngoại tuyến hoàn toàn an toàn; (2) Hỗ trợ `Sort by column` (`ThuTuMua`) giúp trục 4 mùa hiển thị đúng thứ tự tự nhiên `Xuan → He → Thu → Dong` thay vì sắp xếp theo giá trị hoặc bảng chữ cái; (3) Hỗ trợ xuất PDF sắc nét độ phân giải cao không dính thanh công cụ; (4) Hỗ trợ lưu dạng dự án `.pbip` (thư mục văn bản) để quản lý bằng Git (`workflow/powerbi/`: `model.bim` chứa 5 thước đo DAX, 2 cột `ThangNam`, `ThuTuMua` và bước nạp CSV; `report.json` chứa 27 đối tượng của 2 trang, trùng với file `.pbix`).
- **Điểm mạnh thực tế ở Looker Studio:** Chia sẻ **link web công khai hoàn toàn miễn phí** (*Unlisted — Anyone on the internet with the link can view*) giúp giảng viên và nhà quản trị mở xem và bấm lọc tương tác ngay trên trình duyệt mà không cần cài phần mềm hay mua bản quyền Pro.
- **Lưu ý khi dùng ảnh Power BI:** ảnh `hinh/10–11_*.png` hiển thị số theo định dạng Hoa Kỳ (`119,203`; `37.07%`) do Power BI Desktop dùng ngôn ngữ báo cáo mặc định en-US; giá trị trùng với số kiểu Việt Nam trong báo cáo (`119.203`; `37,07%`). Ở biểu đồ 6 (trang 2), nhãn của đường tỷ lệ hủy đè lên cột, và cột Aviation hiện nhãn `0 nghìn` do làm tròn theo nghìn (thực tế 235 lượt).
- **Kết luận lựa chọn:** Dùng **Looker Studio** làm công cụ chính để trình bày và chia sẻ trực tuyến miễn phí; dùng **Power BI Desktop** và **Python** làm hai công cụ đối chiếu độc lập để kiểm chứng số liệu và bảo đảm độ tin cậy khoa học.

---

## 4. Khuyến nghị quản trị theo mùa và hạn chế

### 4.1. Khuyến nghị hành động có số liệu chứng minh

1. **Chiến lược định giá và phân bổ công suất tách biệt giữa City Hotel và Resort Hotel:**
   - **Với Resort Hotel:** Mùa Hè (tháng 6–8) đóng góp **55,75% doanh thu thực cả năm** của Resort (6,47/11,60 triệu EUR) với đỉnh ADR tháng 8 đạt 186,79–207,35 EUR, trong khi mùa Đông ADR tụt còn 58,24 EUR (đáy tháng 1 chỉ 49,51 EUR). **(Suy luận) Resort cần áp dụng chiến lược tối ưu giá trần và kiểm soát điều kiện hủy nghiêm ngặt hơn vào tháng 7–8 (khi tỷ lệ hủy Hè 2017 đã leo lên 37,6%–38,5%), đồng thời tung gói nghỉ dưỡng dài ngày/nghỉ đông ưu đãi giá thấp (tận dụng tệp khách lưu trú dài C3 của Kỹ năng 2) vào tháng 11–2 để lấp đầy công suất** — phù hợp với hướng dự báo nhu cầu theo cụm đường cong đặt phòng của Viverit và cộng sự (2023) và dự báo công suất của Kozlovskis và cộng sự (2023).
   - **Với City Hotel:** Cầu đạt đỉnh kép vào **tháng 4–6** và **tháng 9–10**, tỷ lệ hủy duy trì cao quanh năm (40,0%–42,9% ở cả 4 mùa). **(Suy luận) City Hotel cần trọng tâm giảm thất thu 10,88 triệu EUR do hủy bằng cách rà soát hợp đồng đặt khối phân khúc `Groups` (hủy tới 68,92%) và ưu tiên đẩy kênh đặt trực tiếp `Direct` (ADR 119,85 EUR, hủy chỉ 17,38%)**, kết hợp cờ cảnh báo sớm từng lượt đặt từ Kỹ năng 1 và Kỹ năng 4.
2. **Mở rộng kênh đặt trực tiếp (`Direct`) và chăm sóc thị trường quốc tế châu Âu:** Kênh `Direct` đạt ADR 115,64 EUR (gần ngang Online TA 117,32 EUR) nhưng tỷ lệ hủy thấp hơn 2,4 lần (15,37% vs 36,76%); khách từ GBR, FRA, DEU hủy chỉ 16,7%–20,2%. **(Suy luận) Chuyển dịch một phần nhu cầu mùa cao điểm từ Online TA sang đặt trực tiếp (qua ưu đãi đi kèm như bữa sáng/đỗ xe) giúp giảm đồng thời chi phí hoa hồng và rủi ro hủy phòng.**

### 4.2. Hạn chế

- **Độ dài chuỗi thời gian chưa tròn năm:** Chuỗi 26 tháng khiến năm 2015 và 2017 khuyết lần lượt 6 tháng đầu và 4 tháng cuối; mọi so sánh theo mùa hoặc năm phải kèm ghi chú số tháng để tránh diễn giải sai lệch.
- **Dữ liệu trước đại dịch COVID-19 (2015–2017):** Như Silvestre và cộng sự (2026) chỉ ra, hành vi đặt phòng và mô hình hủy phòng thay đổi đáng kể sau các cú sốc lớn của ngành du lịch; do đó kết quả chỉ phản ánh bối cảnh lịch sử của hai khách sạn tại Bồ Đào Nha và cần đối chiếu xu hướng với khảo sát người Việt ở Kỹ năng 6.
- **Doanh thu ước tính là doanh thu phòng thuần (`adr × total_nights`):** Chưa bao gồm thuế, phí dịch vụ ăn uống ngoài gói phòng, chi phí hoa hồng OTA hay chi phí hủy/phạt giữ cọc thực tế (nếu có).

---

## 5. Checklist đầu ra bắt buộc (Kỹ năng 3)

- [x] `workflow/link_dashboard.txt` — Link Looker Studio công khai (*Unlisted – Anyone on the internet with the link can view*): https://datastudio.google.com/reporting/978534c9-f827-4fa7-b63c-30cc68e7ed38/page/FH2EG
- [x] `hinh/01_toan_trang_1_xu_huong.png` — Toàn trang 1 chế độ View
- [x] `hinh/02_scorecard_va_bo_loc.png` — Cận cảnh Header, dải lưu ý, 3 bộ lọc và 5 thẻ Scorecard
- [x] `hinh/03_line_luot_dat_theo_thang.png` — Line chart 1: Số lượt đặt theo tháng
- [x] `hinh/04_line_ty_le_huy_theo_thang.png` — Line chart 2: Tỷ lệ hủy theo tháng (có đường tham chiếu 37,1%)
- [x] `hinh/05_line_adr_theo_thang.png` — Line chart 3: ADR trung bình theo tháng (điểm giao cắt tháng 7–8)
- [x] `hinh/06_toan_trang_2_phan_tich_sau.png` — Toàn trang 2 chế độ View
- [x] `hinh/07_mua_adr_va_doanh_thu.png` — Cột đôi ADR và Doanh thu ước tính theo mùa
- [x] `hinh/08_phan_khuc_thi_truong.png` — Combo chart Số lượt đặt & Tỷ lệ hủy theo phân khúc
- [x] `hinh/09_top_10_quoc_gia.png` — Bảng Heatmap Top 10 quốc gia (Looker Studio)
- [x] `hinh/pl_01_nguon_du_lieu_va_cong_thuc.png` — Ảnh cấu hình Data Source Looker Studio (Phụ lục)
- [x] `workflow/dashboard_xu_huong.pbix`, `workflow/dashboard_xu_huong.pdf` — Bản đối chiếu hoàn chỉnh trên Power BI Desktop (1,44 MB)
- [x] `hinh/10_powerbi_trang_1.png`, `hinh/11_powerbi_trang_2.png` — 2 ảnh độ phân giải cao (200 DPI) của bản đối chiếu Power BI Desktop
- [x] `ketqua/mo_ta_chi_so.csv` và 7 bảng số liệu kiểm chứng (`tong_quan_scorecard.csv`, `xu_huong_theo_thang.csv`, `theo_thang_trong_nam.csv`, `theo_mua.csv`, `theo_nam.csv`, `theo_phan_khuc.csv`, `top_quoc_gia.csv`)
- [x] `workflow/huong_dan_looker_studio.md`, `workflow/huong_dan_power_bi.md` & `workflow/dashboard_xem_truoc.html`
- [x] `python/phan_tich_xu_huong.py` (Mã Python đối chiếu công cụ)
- [x] `prompts/P1_huong_dan_va_phan_tich_dashboard.txt`
- [x] `nhan-xet.md` (file này — sẵn sàng đưa vào mục 3.5.3, 4.4 và 4.9 báo cáo LaTeX)

---

## Tài liệu tham khảo (trích từ mục 8 `tong-quan-de-tai.md`, chuẩn APA 7)

- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- Kmiecik, M., & Antonio, N. (2026). Cancel, rebook, save: Revenue leakage from price cuts in hotels. *International Journal of Hospitality Management, 135*, Article 104647. https://doi.org/10.1016/j.ijhm.2026.104647
- Kozlovskis, K., Liu, Y., Lace, N., & Meng, Y. (2023). Application of machine learning algorithms to predict hotel occupancy. *Journal of Business Economics and Management, 24*(3), 594–613. https://doi.org/10.3846/jbem.2023.19775
- Ramos Mir, V., Deyà Tortella, B., Leoni, V., & Nicolau, J. L. (2026). Decoding booking cancellations: Quantitative insights and theoretical advances in tourism behavior. *Tourism Management, 114*, Article 105384. https://doi.org/10.1016/j.tourman.2025.105384
- Silvestre, P., Antonio, N., & Carrasco, P. (2026). Navigating uncertainty: Enhancing hotel cancellation predictions with adaptive machine learning. *Information Technology & Tourism, 28*, Article 9. https://doi.org/10.1007/s40558-025-00349-9
- Viverit, L., Heo, C. Y., Pereira, L. N., & Tiana, G. (2023). Application of machine learning to cluster hotel booking curves for hotel demand forecasting. *International Journal of Hospitality Management, 111*, 103455. https://doi.org/10.1016/j.ijhm.2023.103455
