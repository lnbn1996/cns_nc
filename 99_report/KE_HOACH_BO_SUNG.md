# KẾ HOẠCH BỔ SUNG CHƯƠNG 1 VÀ CHƯƠNG 2 — BÁO CÁO CT999

> **Ngày lập:** 06/12/2026  
> **Phạm vi chỉnh sửa:** Chỉ bổ sung, nâng cao tính khoa học cho **Chương 1** (`99_report/baocao_latex/chapters/ch01_gioithieu/`) và **Chương 2** (`99_report/baocao_latex/chapters/ch02_tong_quan/`). Không chỉnh sửa Chương 3, 4, 5, phần đầu (`00_frontmatter/`), phụ lục (`appendices/`) hay `main.tex`.  
> **Engine biên dịch hiện tại:** XeLaTeX (`main.tex`, lớp `book`, font Times New Roman `13bp/15bp`, giãn dòng `1,2`, lề trái `3,0cm`, phải/trên/dưới `2,0cm`).

---

## 1. HIỆN TRẠNG VÀ KẾ HOẠCH BỔ SUNG — CHƯƠNG 1 (GIỚI THIỆU)

### 1.1. Mục đích và hiện trạng
- **File hiện có:** `chapters/ch01_gioithieu/ch01_main.tex`, `chapters/ch01_gioithieu/ch01_sec01_dat_van_de.tex`.
- **Vai trò:** Giới thiệu bối cảnh thực tiễn bài toán hủy phòng khách sạn, mục tiêu và bốn câu hỏi nghiên cứu, đối tượng – phạm vi – giới hạn, lý do chọn lĩnh vực tự chọn D và mức đáp ứng bảy kỹ năng học phần CT999, đóng góp chính và bố cục báo cáo.
- **Số trang hiện tại:** **14 trang** (trang 1 đến trang 14 trong `main.pdf`).
- **Các ý còn thiếu hoặc chưa rõ:**
  1. **Chưa có biểu đồ thực chứng minh họa quy mô vấn đề ở Mục 1.1:** Phần đặt vấn đề mới có Bảng 1.1 tóm tắt 7 chỉ tiêu, chưa trực quan hóa quy mô thất thu doanh thu ước tính (`16,72 triệu EUR`, bằng `39,15%` doanh thu tiềm năng) giữa City Hotel và Resort Hotel cũng như sự phân hóa tỷ lệ hủy theo phân khúc thị trường (`Groups` `61,11%` so với `Direct` `15,37%`).
  2. **Thiếu mục tiêu đo lường được và hệ thống giả thuyết nghiên cứu (Mục 1.2):** Đã có câu hỏi nghiên cứu nhưng chưa phát biểu rõ các giả thuyết định lượng có thể kiểm định ($H_1$–$H_5$) gắn với ngưỡng/chỉ tiêu đo lường cụ thể cho từng bài toán (và phân biệt rõ quan hệ thống kê với quan hệ nhân quả).
  3. **Thiếu tiểu mục tách bạch về Giới hạn nghiên cứu (Mục 1.3):** Các giới hạn dữ liệu (chuỗi 26 tháng không tròn năm 2015/2017, dữ liệu tiền đại dịch 2015–2017 tại Bồ Đào Nha, 32.246 bản ghi trùng lặp, mẫu khảo sát thuận tiện, doanh thu phòng thuần chưa trừ hoa hồng/thuế) mới nêu rải rác, cần gom thành tiểu mục 1.3.4 rõ ràng.
  4. **Thiếu đoạn dẫn chuyển tiếp cuối Chương 1 sang Chương 2.**
  5. **Một số cảnh báo `Overfull \hbox` ở các bảng Chương 1** (do tổng độ rộng cột `p{...}` + `tabcolsep` vượt `\textwidth`) và **cập nhật tên công cụ Kỹ năng 6–7** cho khớp với quyết định ngày 04/12/2026 trong `AI-LOG.md` (`Gemini` chính, `Julius AI` đối chiếu).

### 1.2. Hình, bảng, sơ đồ hiện có và đề xuất bổ sung (Chương 1)
- **Hiện có:**
  - `Bảng 1.1` (`tab:ch01_thong_ke_nhanh`): Đặc trưng thực nghiệm ban đầu của 119.203 lượt đặt sạch.
  - `Hình 1.1` (`fig:ch01_khung_nghien_cuu`, TikZ): Khung tổng quan mối liên hệ giữa dữ liệu, câu hỏi nghiên cứu, bảy kỹ năng và mục tiêu quản trị doanh thu.
  - `Bảng 1.2` (`tab:ch01_lien_ket_muc_tieu`): Ma trận liên kết câu hỏi nghiên cứu, kỹ năng và công cụ.
  - `Bảng 1.3` (`tab:ch01_pham_vi`): Tổng hợp phạm vi dữ liệu, công cụ và nguyên tắc kiểm soát rủi ro.
  - `Bảng 1.4` (`tab:ch01_doi_chieu_7_kynang`): Đối chiếu yêu cầu học phần CT999 với thiết kế bảy kỹ năng.
  - `Hình 1.2` (`fig:ch01_bo_cuc_bao_cao`, TikZ): Sơ đồ bố cục năm chương và hệ thống phụ lục.
- **Đề xuất bổ sung cho Chương 1:**
  - **Hình mới (`fig:ch1-thuc-trang-huy-doanh-thu`):** Biểu đồ 2 khung (300 dpi, PNG/PDF vector, bảng màu thân thiện người mù màu Okabe–Ito): (a) Cơ cấu doanh thu ước tính thực thu và doanh thu mất do hủy theo loại khách sạn (`City Hotel` vs `Resort Hotel`); (b) Tỷ lệ hủy phòng và quy mô lượt đặt theo 5 phân khúc thị trường chính kèm đường trung bình toàn tập (`37,07%`).
    - *Nguồn số liệu:* Tính trực tiếp từ `98_data/hotel_bookings_clean.csv` (119.203 lượt) bằng script tái lập `99_report/baocao_latex/figures/tao_hinh_ch01.py` (cố định `seed = 42`), đối chiếu khớp 100% với `03_dashboard/ketqua/tong_quan_scorecard.csv` và `03_dashboard/ketqua/theo_phan_khuc.csv`.
  - **Bảng mới (`tab:ch1-muc-tieu-gia-thuyet`):** Bảng tổng hợp giả thuyết nghiên cứu ($H_1$–$H_5$), chỉ tiêu đo lường định lượng và tiêu chí kiểm định tương ứng cho 4 bài toán chính và 2 mục tiêu bổ sung.
    - *Nguồn cơ sở:* Thiết kế từ `tong-quan-de-tai.md`, `yeu-cau-gv.md` và các mốc cơ sở tính từ `98_data/hotel_bookings_clean.csv`.

---

## 2. HIỆN TRẠNG VÀ KẾ HOẠCH BỔ SUNG — CHƯƠNG 2 (TỔNG QUAN TÀI LIỆU)

### 2.1. Mục đích và hiện trạng
- **File hiện có:** `chapters/ch02_tong_quan/ch02_main.tex`.
- **Vai trò:** Tổng quan tài liệu 2019–2026 về hủy phòng và quản trị doanh thu khách sạn, tổng hợp các công trình trên bộ *Hotel Booking Demand*, cơ sở toán học của các thuật toán học máy (cây quyết định, $k$-Means, hồi quy), lược khảo độ đo đánh giá mô hình và phương pháp đo mối liên hệ thống kê có diễn giải, cơ hội/rủi ro AI sinh tạo và đạo đức dữ liệu, xác định khoảng trống nghiên cứu.
- **Số trang hiện tại:** **16 trang** (trang 15 đến trang 30 trong `main.pdf`).
- **Các ý còn thiếu hoặc có thể bổ sung sâu hơn (sẽ thực hiện khi người dùng yêu cầu Bước 2 cho Chương 2):**
  1. **Câu dẫn mở đầu liên kết trực tiếp với Chương 1** (nhắc lại 4 câu hỏi nghiên cứu và khoảng trống thực tiễn đã đặt ra ở Chương 1).
  2. **Bảng tóm tắt cấu trúc bộ dữ liệu gốc *Hotel Booking Demand* và nhóm thuộc tính chính (32 thuộc tính gốc → 35 thuộc tính sạch)** gắn với cơ chế rò rỉ nhãn được thảo luận trong tổng quan tài liệu (Antonio và cộng sự, 2019; Yang \& Miao, 2024).
  3. **Biểu đồ định lượng minh họa đặc trưng phân bố dữ liệu nền** hỗ trợ cơ sở lý thuyết chọn thuật toán/độ đo ở Mục 2.3 (ví dụ: phân bố lệch phải của `lead_time` và `adr` để chứng minh lý do cần chuẩn hóa $z$-score cho $k$-Means, dùng Spearman thay vì chỉ Pearson, và dùng RMSE/MAE + phân tích phần dư phi tuyến cho hồi quy ADR — tính trực tiếp từ `98_data/hotel_bookings_clean.csv` qua script Python lưu trong `figures/`).
  4. **Biểu đồ/sơ đồ phân loại rủi ro rò rỉ dữ liệu theo dòng thời gian vòng đời lượt đặt phòng** (từ thời điểm đặt → trước ngày đến → lúc nhận phòng/hủy), làm rõ cơ sở học thuật cho việc loại bỏ `reservation_status`, `assigned_room_type` và thận trọng với `country`, `booking_changes`, `required_car_parking_spaces`.
  5. **Đoạn tổng kết chương và liên kết sang Chương 3** (chỉ rõ mỗi khung lý thuyết/độ đo ở Chương 2 sẽ được cụ thể hóa thành thiết kế thực nghiệm nào ở Chương 3).

### 2.2. Hình, bảng, sơ đồ hiện có và đề xuất bổ sung (Chương 2)
- **Hiện có:**
  - `Hình 2.1` (`fig:ch02_co_che_doanh_thu`, TikZ): Tác động hủy phòng và bốn nhóm nhiệm vụ khai thác dữ liệu.
  - `Bảng 2.1` (`tab:ch02_tong_hop_nghien_cuu`): Tổng hợp 12 nhóm nghiên cứu (2019–2026).
  - `Hình 2.2` (`fig:ch02_khung_phuong_phap`, TikZ): Bốn nhánh phương pháp học máy – thống kê và độ đo đánh giá.
  - `Bảng 2.2` (`tab:ch02_do_do_danh_gia`): Hệ thống độ đo đánh giá theo từng bài toán.
  - `Bảng 2.3` (`tab:ch02_do_do_moi_lien_he`): Khung phương pháp đo và diễn giải mối liên hệ theo kiểu biến.
  - `Hình 2.3` (`fig:ch02_quy_trinh_ai`, TikZ): Quy trình ứng dụng AI sinh tạo có kiểm soát và nguyên tắc đạo đức.
  - `Bảng 2.4` (`tab:ch02_khoang_trong`): Tổng hợp khoảng trống nghiên cứu và định hướng giải quyết.
- **Đề xuất bổ sung cho Chương 2 (chờ yêu cầu triển khai):**
  - **Hình mới (`fig:ch2-vong-doi-ro-ri`):** Sơ đồ TikZ dòng thời gian vòng đời một lượt đặt phòng và phân vùng biến hợp lệ tại thời điểm đặt so với biến có nguy cơ rò rỉ thông tin (cơ sở: Antonio và cộng sự, 2019; Yang \& Miao, 2024).
  - **Hình mới (`fig:ch2-phan-bo-thang-do`):** Biểu đồ 300 dpi (PNG/PDF) minh họa sự chênh lệch thang đo và độ lệch phân bố của `lead_time`, `adr`, `total_of_special_requests` và chênh lệch ADR theo tháng giữa City/Resort làm căn cứ trực quan cho chuẩn hóa $z$-score, kiểm định phi tham số và mô hình phi tuyến (nguồn: `98_data/hotel_bookings_clean.csv` qua `figures/tao_hinh_ch02.py`).
  - **Bảng mới (`tab:ch2-nhom-thuoc-tinh-du-lieu`):** Bảng phân nhóm 32 thuộc tính gốc của bộ *Hotel Booking Demand* theo vai trò phân tích, thang đo và trạng thái kiểm soát rò rỉ dữ liệu.

---

## 3. CÁC MÂU THUẪN VÀ VẤN ĐỀ PHÁT HIỆN Ở CÁC PHẦN NGOÀI PHẠM VI (CHỈ LIỆT KÊ, KHÔNG TỰ SỬA)

1. **Chuẩn trích dẫn trong `main.tex` và `references.bib` chưa khớp `yeu-cau-gv.md`:**
   - `yeu-cau-gv.md` yêu cầu trích dẫn kiểu **APA** (>90% trong 5 năm gần đây).
   - Hiện `main.tex` (dòng 72–77) vẫn cấu hình `biblatex` với `style=numeric, backend=bibtex`, và `references.bib` mới chỉ có 3 mục mẫu (`sample_article2024`, `sample_book2022`, `ctu_qd1799`), chưa có 19 nguồn APA 7 trong mục 8 của `tong-quan-de-tai.md`.
2. **Mâu thuẫn công cụ AI Kỹ năng 6–7 trong phần Tóm tắt/Abstract (`front_04_tomtat_tiengviet.tex`, `front_05_abstract_tienganh.tex`):**
   - Hai file này vẫn ghi công cụ là `Claude và Gemini`, trong khi `AI-LOG.md` (04/12/2026), `README.md`, `06_khaosat/README.md` và `07_moilienhe/README.md` đã đổi sang **`Gemini` (chính) và `Julius AI` (đối chiếu)** bản miễn phí.
3. **Các ô điền khuyết (`placeholder`) còn tồn tại trong `front_04_tomtat_tiengviet.tex` và `front_05_abstract_tienganh.tex`:**
   - Vẫn còn `[điền $R^2$ Tree Ensemble trên KNIME]` (dù Kỹ năng 5 đã xong với $R^2 = 0{,}648$), `[bổ sung tháng cao điểm và khác biệt giữa City/Resort]` (dù Kỹ năng 3 đã xong ngày 06/12/2026), `[điền số phản hồi]` và `[điền số lượng]` (do Kỹ năng 6 và 7 chưa thực hiện).
4. **Mâu thuẫn tên học phần và lỗi chính tả trên Trang bìa (`front_01_bia.tex`, `front_01b_bia_phu.tex`):**
   - `front_01_bia.tex` ghi tên môn `"CÔNG NGHỆ SỐ NÂNG CAO"` (trong khi `README.md`, `tong-quan-de-tai.md` và Chương 1 ghi `"Năng lực số nâng cao (CT999)"`) và lỗi gõ `"Cao học Hệ thông thông tin Khóa 33"` (thiếu dấu sắc ở chữ `"thống"`).
5. **Mâu thuẫn trạng thái tiến độ Kỹ năng 3 trong `AI-LOG.md`:**
   - Thư mục `03_dashboard/` đã hoàn tất đầy đủ (link Looker Studio, 10 ảnh, 8 file CSV, `nhan-xet.md` ngày 06/12/2026), nhưng bảng tiến độ trong `AI-LOG.md` vẫn ghi `"Chưa bắt đầu"`.
6. **Chương 3, 4, 5 và Phụ lục vẫn là khung mẫu template:**
   - `ch03_main.tex`, `ch04_main.tex`, `ch05_main.tex` hiện mới có nội dung mẫu (3 trang), chưa tích hợp nội dung các kỹ năng đã hoàn thành (`01_phanloai`, `02_gomnhom`, `03_dashboard`, `04_dien_giai_luat`, `05_hoiquy`).
7. **Lề trái trong `main.tex` là `3,0cm`:**
   - Cần nhóm xác nhận lại với QĐ 1799/QĐ-ĐHCT (thường quy định lề trái 3,0–3,5 cm tùy phiên bản mẫu của trường).
8. **Kỹ năng 6 và Kỹ năng 7 chưa có kết quả thực nghiệm:**
   - Chưa có dữ liệu khảo sát thực tế ($N$ phản hồi) và chưa có bảng số lượng mối liên hệ kiểm chứng đúng/sai của AI. Các vị trí liên quan đến kết quả chưa có trong Chương 1 được đánh dấu `% TODO` rõ ràng.
