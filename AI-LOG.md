# AI-LOG – Nhật ký tiến độ bài tập nhóm CT999

Đề tài: Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng.
File này là nguồn sự thật về tiến độ. Đọc đầu mỗi buổi làm; cuối buổi cập nhật bảng tiến độ và thêm một mục nhật ký (mới nhất ở trên). Ghi rõ người làm để cuối kỳ tính tỷ lệ đóng góp.

## Bảng tiến độ

| # | Việc | Thư mục | Phụ trách | Trạng thái | Cập nhật |
|---|---|---|---|---|---|
| 0 | Tiền xử lý dữ liệu | `98_data/` (script `tien_xu_ly.py` đã đưa vào repo; ghi chú vẫn ở `_bk/`, chỉ có ở máy Ngọc) | Ngọc | Xong (còn kiểm tra giấy phép trên Kaggle) | 08/12/2026 |
| 0 | Báo cáo tiến độ, chọn đề tài | `_bk/baocao_tiendo/` (chỉ có ở máy Ngọc) | Ngọc | Xong slide, kịch bản, danh mục tham khảo | 01/12/2026 |
| 1 | Phân loại (KNIME) | `01_phanloai/` | Ngọc | Xong (KNIME + đối chiếu Python) | 02/12/2026 |
| 2 | Gom nhóm (KNIME) | `02_gomnhom/` | Ngọc (tạm ghi, chia lại tên sau) | **Xong** (k = 6, KNIME + đối chiếu Python, `nhan-xet.md`; mọi số mô tả nhóm lấy từ KNIME, Python chỉ để đối chiếu); prompt P2 soạn sau | 03/12/2026 |
| 3 | Dashboard (Looker Studio & Power BI) | `03_dashboard/` | Hằng | **Xong** (link Looker Studio Unlisted, Power BI `.pbix`/`.pdf` + 2 ảnh, 9 ảnh Looker View, 8 CSV, Python đối chiếu, `nhan-xet.md`) | 08/12/2026 |
| 4 | Diễn giải luật cây (KNIME) | `04_dien_giai_luat/` | Ngọc | Xong (KNIME + kiểm chứng Python, `nhan-xet.md`); đã đối chiếu nhóm khách ở kỹ năng 2 | 02/12/2026 |
| 5 | Hồi quy (KNIME) | `05_hoiquy/` | Ngọc (tạm ghi, chia lại tên sau) | **Xong**: tuyến tính (R² 0,541; RMSE 31,83), Random Forest/Tree Ensemble (R² 0,648; RMSE 27,87), đối chứng tất cả lượt (R² 0,523); `.knwf`, CSV, ảnh, `nhan-xet.md` (diễn giải hệ số, so sánh, kết luận) | 04/12/2026 |
| 6 | Phân tích khảo sát (AI) | `06_khaosat/` | Ngọc (tạm ghi, chia lại tên sau) | **Xong**: 113 phản hồi (81 trả lời đủ); Gemini ("Neon", gói Education) và Julius 1.5 Lite (Free) cùng 192/192 chỉ số đúng; `nhan-xet.md` (kết quả, chủ đề câu 14, so sánh công cụ, đối chiếu dữ liệu khách sạn) | 07/12/2026 |
| 7 | Tìm mối liên hệ (AI) | `07_moilienhe/` | An | **Xong**: mẫu 30.000 dòng (seed 42) + khảo sát n = 81; Gemini ("Neon", gói Education) và Julius 1.5 Lite (Free) mỗi công cụ 10 mối liên hệ khách sạn; kiểm chứng Gemini 96/96, Julius 57/57 số đúng; Gemini không hiệu chỉnh kiểm định bội, Julius bỏ sót PRT/previous_cancellations; `nhan-xet.md` | 07/12/2026 |
| 8 | Báo cáo LaTeX | `99_report/baocao_latex/` | Cả nhóm | **Hoàn thiện nội dung 7/7 kỹ năng** (Tóm tắt/Abstract, Chương 1–5, APA 7, Phụ lục 1–4, Trang đóng góp 34/33/33%); đã đổi tên môn *Công nghệ số nâng cao*, bổ sung link Form & GitHub, chuẩn hóa 145 tham chiếu chéo và văn phong học thuật; chỉ còn bổ sung ảnh chân dung/đơn vị công tác khi đóng gói zip (`tien_xu_ly.py` đã có ở `98_data/`) | 08/12/2026 |

## Việc còn mở

- [x] Kỹ năng 2 – (a) tỷ lệ hủy khi bỏ Non Refund đã làm trên KNIME (nhánh Row Filter → GroupBy → CSV Writer, 03/12/2026).
- [x] Kỹ năng 2 – (b) tỷ lệ PRT và khách quay lại đã làm trên KNIME (bước 12, 03/12/2026).
- [x] (12/12/2026, Ngọc rút gọn chỉ giữ phần prompt) Kỹ năng 2 – soạn lại prompt `prompts/P2_*.txt` (bản cũ đã xoá theo yêu cầu, còn trong commit `98526ce`).
- [x] Kỹ năng 5 – Random Forest: Tree Ensemble Predictor (Regression) → Numeric Scorer → `ketqua/chi_so_random_forest.csv` (04/12/2026).
- [x] Kỹ năng 5 – canvas đã sạch node Random Forest Learner cũ (04/12/2026).
- [x] Kỹ năng 5 – mô hình đối chứng (tất cả lượt): R² 0,523, RMSE 32,04; `he_so_doi_chung.csv`, `chi_so_doi_chung.csv`; so sánh ở mục 4 `nhan-xet.md` (04/12/2026).
- [x] Kỹ năng 5 – sửa tiêu đề biểu đồ giá thật theo giá dự đoán thành "(mẫu 10.000 lượt tập kiểm tra)", chụp lại `hinh/04_thuc_te_theo_du_doan.png` (04/12/2026).
- [x] Kỹ năng 5 – ảnh toàn workflow `hinh/01_workflow.png`, export `workflow/hoiquy.knwf` (04/12/2026; export lại sau khi sửa tiêu đề biểu đồ).
- [x] Kỹ năng 5 – đối chiếu Python `LinearRegression` cùng biến, chia 70/30 (`python/doi_chieu_linreg_sklearn.py`, 12/12/2026): R² 0,541 (seed 42), 0,533–0,541 qua 5 seed; 27/27 hệ số cùng dấu KNIME. Đã ghi vào `nhan-xet.md` và Mục 4.6 báo cáo.
- [x] Kỹ năng 5 – **đã kiểm tra 08/12/2026** (`05_hoiquy/python/kiem_tra_meal_sc.py`): dấu dương do thiếu biến năm đến và phân khúc; thêm cả hai thì SC = −5,55 EUR so với BB. Đã sửa `nhan-xet.md` và Mục 4.6 báo cáo. Ghi chú gốc: hệ số `meal=SC` = +2,51 (p = 4,3·10⁻⁷), tức không ăn lại đắt hơn BB, ngược kỳ vọng. `nhan-xet.md` mục 3.1 mới nêu khả năng "SC tập trung ở một số kênh/khách sạn mà mô hình không đưa vào", **chưa kiểm chứng**. Hướng kiểm tra: phân bố SC theo `hotel`, `market_segment`, `distribution_channel` và ADR trung bình của SC so với BB trong từng nhóm. Kiểm tra xong thì sửa hoặc giữ câu trong `nhan-xet.md`.
- [x] Kỹ năng 5 – **đã xử lý 08/12/2026** (`05_hoiquy/python/kiem_dinh_bo_sung_kn5.py`): giải thích rõ chênh lệch RF KNIME ($R^2 = 0{,}648$, tách nhị phân trên biến chuỗi, $\sqrt{p}$ thuộc tính/nút) và Python chẩn đoán ($\sim 0{,}73$, one-hot 26 biến giả, `max_features=1,0`); đồng thời kiểm chứng sai số chuẩn vững HC3 (26/26 biến giữ $p_{\text{HC3}} < 0{,}001$) và chia theo thời gian 2015–2016 $\rightarrow$ 2017 ($R^2 = 0{,}514$, lệch $+15{,}98$ EUR).
- [x] Kỹ năng 5 – `nhan-xet.md` mục 3 (diễn giải hệ số) và 5 (kết luận); mục 6 `tong-quan-de-tai.md`; `05_hoiquy/README.md` (04/12/2026).
- [x] (12/12/2026) Kỹ năng 2 – (tùy chọn) đổi cách gọi "đường khuỷu tay" thành "đồ thị SSE theo k (phương pháp khuỷu tay – elbow method)" trong `nhan-xet.md` và chú thích hình 03; ghi rõ đồ thị SSE không có khuỷu rõ, Silhouette là tiêu chí chính.
- [x] Kỹ năng 3 – **đã dựng bản Power BI Desktop thực tế (08/12/2026)**: `03_dashboard/workflow/dashboard_xu_huong.pbix`, `dashboard_xu_huong.pdf`, 2 ảnh đối chiếu và cập nhật vào Chương 1, 3, 4.
- [x] (12/12/2026, sửa không chờ Hằng: Pearson r = 0,43, Spearman ρ = 0,64 trên 26 tháng; Direct thêm nhãn suy luận; báo cáo LaTeX đã đúng từ trước) Kỹ năng 3 – **cần xác nhận sau** (báo Hằng): câu ở mục 2.4 `nhan-xet.md` "biến động hủy của City Hotel chịu tác động mạnh từ các đợt đặt khối `Non Refund`" nên viết nhẹ lại (tương quan theo tháng giữa tỷ lệ hủy và tỷ lệ Non Refund của City ≈ 0,43, mức vừa); câu "Direct không tốn hoa hồng đại lý" (mục 2.5) là suy luận, cần thêm nhãn "(suy luận)".
- [x] Phân công và hoàn thành Kỹ năng 6 (kỹ năng 4: Ngọc nhận ngày 02/12/2026; kỹ năng 6 hoàn thành 07/12/2026).
- [x] Chốt nguồn dữ liệu kỹ năng 6: Google Form tự lập (113 phản hồi, 04–07/12/2026; đã tắt nhận câu trả lời).
- [x] Kỹ năng 6 – chạy prompt P2 trên Gemini và Julius AI, ảnh ở `06_khaosat/hinh/`, `ketqua/bang_kiem_chung_ai.csv`, `nhan-xet.md` (07/12/2026).
- [x] Kỹ năng 6 – đã ghi link Form (`https://forms.gle/Mbu4atW2HNXnvoYw5`) vào `06_khaosat/README.md` và Phụ lục 1 báo cáo (08/12/2026); thời gian chạy Gemini/Julius của KN6 đã bổ sung 12/12/2026 dạng ước lượng từ thời điểm lưu tệp (Gemini ≤ 11 phút, Julius ≤ 26 phút; không bấm giờ trực tiếp).
- [x] Kỹ năng 7 – chạy P1 (khách sạn) và P2 (khảo sát) trên Gemini và Julius AI, `ketqua/bang_moi_lien_he.csv`, `nhan-xet.md` (07/12/2026).
- [x] Kỹ năng 7 – cột phụ trách hàng 7: trả lại "An" theo phân công ban đầu (xác nhận 07/12/2026).
- [x] Kỹ năng 7 – thời gian chạy (giờ gửi prompt → giờ trả lời xong, ngày 07/12/2026, chính xác đến phút): Gemini P1 15:29–15:33 (4 phút), P2 15:55–16:05 (10 phút); Julius P1 15:35–15:36 (1 phút), P2 16:22–16:24 (2 phút). Đã ghi vào tiêu chí 2, mục 6 `07_moilienhe/nhan-xet.md`.
- [x] (12/12/2026: giữ, viết lại trung tính theo nhật ký 07/12; báo cáo không đưa vào) Kỹ năng 6 – **cần xác nhận**: `nhan-xet.md` mục 1.1 có 1 câu nêu việc bản xuất trung gian bị chỉnh câu 14 và nhóm đã thu lại; quyết định giữ hay bỏ câu này khi đưa vào báo cáo.
- [x] (báo cáo ghi CC BY 4.0) Kiểm tra giấy phép trên trang Kaggle (mục B3 trong `_bk/ghi-chu-tien-xu-ly.md`).
- [x] (Mục 3.8: GitHub riêng tư, Zalo) Điền công cụ nhóm dùng để chia sẻ dữ liệu (Drive, GitHub, Zalo...) vào mục Cam kết đạo đức.
- [x] Thu thông tin thành viên cho trang cuối báo cáo: mã học viên, đơn vị công tác, ảnh (An không điền đơn vị công tác theo quyết định nhóm).

## Nhật ký

### 12/12/2026 (tối) – Ngọc (cùng Claude) – Dọn việc còn mở, đối chiếu Python KN5, đưa video vào repo

- Ghi chú: từ 08/12 đến 12/12 các thay đổi báo cáo (soát lỗi lần 1–2, poster, Phụ lục 5, bìa) chỉ ghi trong commit, xem `git log`.
- KN2: đổi "đường khuỷu tay" thành "đồ thị SSE theo k (phương pháp khuỷu tay – elbow method)" trong `nhan-xet.md`, docstring `chon_k_sklearn.py` và đoạn chọn k của Kỹ năng 2 ở Chương 4 báo cáo; ghi rõ SSE không có khuỷu rõ, Silhouette là tiêu chí chính.
- KN5: thêm `python/doi_chieu_linreg_sklearn.py` → `ketqua/python_linreg_chi_so.csv`, `python_linreg_he_so.csv`. Cùng bộ lọc 73.383 dòng, 26 biến, nhóm tham chiếu City/A/BB/April. Seed 42: R² 0,541, RMSE 32,06 (KNIME 0,541; 31,83); 5 seed: R² 0,533–0,541; 27/27 hệ số cùng dấu, chênh lớn nhất phòng H −3,62. Thêm mục đối chiếu vào `nhan-xet.md`, README và 1 đoạn ở Mục 4.6 báo cáo (trang 99; vẫn 150 trang, cảnh báo biên dịch không đổi).
- KN6: viết lại câu kiểm tra chất lượng ở `nhan-xet.md` mục 1.1 (nêu đúng sự việc 06–07/12); điền thời gian chạy Gemini/Julius ở bảng so sánh công cụ, ghi rõ là ước lượng.
- Commit thư mục `96_video/` (video NotebookLM `hanh_vi_dat_phong.mp4`, kịch bản).
- KN3: viết lại 2 câu trong `03_dashboard/nhan-xet.md` (mục 2.4: Non Refund góp phần tạo đỉnh hủy City, tương quan theo tháng mức vừa r = 0,43, bỏ Non Refund 4 tháng đỉnh còn 34,3–37,1%; mục 2.5: Direct "ổn định nhất trong bốn phân khúc lớn", hoa hồng đại lý ghi là suy luận).
- Soạn lại `02_gomnhom/prompts/P2_dac_diem_nhom_va_nhan_xet.txt` (Ngọc rút gọn, chỉ giữ phần prompt; đã commit).
- Còn mở: phụ đề `.pbix` (ảnh 10/11 render từ PDF 200 dpi, chỉ cần xuất lại PDF). Đã thử sửa trên máy Ngọc nhưng Power BI Desktop giao diện tiếng Anh làm nhãn đổi sang All/M€/K/Total (bản cũ: Tất cả/triệu€/nghìn/Tổng) nên đã revert `.pbix` và `.pdf`; muốn sửa cần đặt Application language và Model language = Tiếng Việt, hoặc nhờ Hằng sửa trên máy cũ.
- Cập nhật 12/12 23:14: commit `1e37333` (tài khoản ttthang) đã sửa phụ đề trong `.pbix` thành "Công nghệ số nâng cao". **Còn lại:** `dashboard_xu_huong.pdf` và ảnh `10_powerbi_trang_1` trong báo cáo vẫn là bản cũ; cần xuất lại PDF từ máy có giao diện tiếng Việt rồi render lại ảnh.
- **Xong (12/12 23:20):** commit `707b3cf` (ttthang) xuất lại `dashboard_xu_huong.pdf` (nhãn tiếng Việt, chỉ đổi dòng phụ đề). Lần pull bị gộp vào merge commit `ef138aa` và giữ nhầm PDF cũ; đã lấy lại PDF của `707b3cf`, render lại `hinh/10_powerbi_trang_1.png` (200 dpi) và ảnh tương ứng trong báo cáo (Hình Power BI trang 1, Chương 4); biên dịch lại, vẫn 150 trang.

### 08/12/2026 (chiều) – Ngọc (cùng Claude) – Đưa script tiền xử lý vào repo, đổi tên môn còn sót

- Chép `_bk/tien_xu_ly.py` vào `98_data/tien_xu_ly.py` (sửa docstring: đường dẫn chạy `assignment\98_data\...`, lưu ý chạy lại sẽ ghi đè file sạch; logic xử lý giữ nguyên). Chạy thử bản sao ở thư mục tạm: 119.390 → 119.203 dòng, 35 cột, trùng khớp hoàn toàn với `98_data/hotel_bookings_clean.csv`.
- Chép file gốc `datasets/hotel_bookings.csv.zip` vào `98_data/hotel_bookings.csv.zip` (1,3 MB, hash trùng bản gốc) để nộp kèm; sửa script đọc file gốc cùng thư mục. Chạy thử lại ở thư mục tạm: vẫn 119.203 × 35, trùng khớp file sạch.
- Phụ lục 3.1 mục 5 (`app_sec03_ma_nguon.tex`): đổi thành "Kịch bản tiền xử lý và dữ liệu gốc", nêu đường dẫn script và file gốc nộp kèm; bỏ comment chờ bổ sung script. Biên dịch lại `main.pdf` (latexmk XeLaTeX): vẫn 138 trang, không tràn trang. Cập nhật mục 2.2 `tong-quan-de-tai.md`.
- Ghi nhận: Phụ lục đánh số trang lại từ 1 là do template (`app_main.tex`, có từ commit đầu `82b225a`, README template ghi theo QĐ 1799), không phải sơ suất; hệ quả là 24 cảnh báo `Object @page.N already defined` khi biên dịch (vô hại). Chưa đổi, chờ nhóm quyết định.
- Đổi tên môn còn sót sang *Công nghệ số nâng cao*: `03_dashboard/workflow/dashboard_xem_truoc.html`, `powerbi/dashboard_xu_huong.Report/report.json`. **Còn lại:** phụ đề trang 1 trong `dashboard_xu_huong.pbix` (cần mở Power BI Desktop sửa tay, xuất lại `.pdf`).

### 08/12/2026 – Trợ lý AI (Antigravity) – Rà soát tổng thể báo cáo, đồng bộ 7 kỹ năng và chuẩn hóa văn phong học thuật

- **Đồng bộ nội dung toàn báo cáo sau khi hoàn thành KN6, KN7 và Power BI Desktop:**
  - Cập nhật Chương 1 (`ch01_sec01_dat_van_de.tex`): bổ sung Power BI Desktop vào Mục tiêu tổng quát, Hình 1.4, Bảng 1.4, Hình 1.5 và Bố cục; thống nhất ký hiệu hệ thống `Phụ lục 1--4` khớp cấu hình QĐ 1799 ở `app_main.tex`.
  - Cập nhật Chương 4 (`ch04_main.tex`): đồng bộ Mục 4.10.1–4.10.2 từ "năm kỹ năng/năm bài toán" sang đầy đủ bảy kỹ năng kèm liên kết KN6–7; xóa ghi chú chờ cũ ở Mục 4.8.
  - Cập nhật Chương 5 (`ch05_main.tex`): bổ sung Power BI Desktop, Gemini và Julius AI ở Mục 5.1; sửa mâu thuẫn "ba trụ cột" và mở rộng Bảng 5.2 lên 5 trụ cột (tích hợp khuyến nghị từ khảo sát người Việt KN6); bỏ cụm "phần thực nghiệm AI còn mở" ở Mục 5.3.
  - Cập nhật Phụ lục 1–4 (`app_sec01..04`) và Từ viết tắt (`front_09_danhmuc_viettat.tex`): thống nhất đánh số tiểu mục `1.1–4.4`, bổ sung đủ **22 script Python (3.234 dòng mã)** và tài nguyên Power BI vào Phụ lục 3, ẩn tên thành viên cá nhân ở Phụ lục 2 theo quy tắc `huong-dan-lam-viec.md`, bổ sung từ viết tắt `BI, DAX, IQR, OLS, PMS`.
- **Chuẩn hóa văn phong nghiên cứu nghiêm túc & sửa cảnh báo bố cục LaTeX:**
  - Hiệu chỉnh 9 vị trí diễn đạt cảm tính/khẩu ngữ ở Tóm tắt, Chương 2, 4, 5 sang văn phong khoa học trung tính; bổ sung từ khóa `Power BI, Gemini, Julius AI` ở Tóm tắt/Abstract.
  - Sửa cảnh báo `Float too large` ở Phụ lục 4 (`fig:app_kn5_cfg2`), `Overfull \hbox` ở Trang đóng góp (`app_sec05_dong_gop.tex`) và Phụ lục 2 (`app_sec02_minh_chung.tex`).
  - Đổi đồng bộ toàn bộ tên học phần từ `Năng lực số nâng cao (CT999)` sang `Công nghệ số nâng cao (CT999)` trên toàn bộ báo cáo LaTeX (bìa chính, bìa phụ, Chương 1, Phụ lục 1–2), tài liệu gốc (`README.md`, `tong-quan-de-tai.md`, `huong-dan-lam-viec.md`) và các tệp prompt (`01_`–`06_`).
  - **Hoàn thiện theo báo cáo phản biện học thuật sơ bộ:** chuẩn hóa 145 tham chiếu chéo bấm được cả cụm (màu đen), chuẩn hóa 48/48 bảng theo mẫu 3 đường ngang `booktabs`, xử lý từ mồ côi & khoảng trống dư thừa; bổ sung 3 kịch bản Python kiểm định độ nhạy (`kiem_dinh_do_nhay_kn1.py`, `kiem_dinh_on_dinh_cum.py`, `kiem_dinh_bo_sung_kn5.py`), bảng luồng lọc cỡ mẫu thống nhất (`119.203 → 117.393 → 117.387 → 73.383`), bảng kiểm tra thời điểm khả dụng 12 biến KN1, quy ước đơn vị phân tích nhóm hồ sơ hành vi lượt đặt phòng, cách gọi giá trị doanh thu phòng ước tính/tiềm năng, sai số chuẩn vững HC3 và kiểm chứng chia theo thời gian.
  - **Rà soát vòng 2 trước nộp bài (Mục 2.1–2.5):** phân biệt rõ hiệu năng đánh giá nội bộ 70/30 (`AUC 0,839`) với từng kịch bản kiểm định bổ sung (`0,806 / 0,795 / 0,818 / 0,760`) và lý do giữ KNIME 70/30 làm mô hình chính tại Tóm tắt, Abstract, Thảo luận 4.10.1 và Kết luận 5.1; thống nhất toàn văn thuật ngữ *phân nhóm hành vi đặt phòng / nhóm hồ sơ lượt đặt phòng*; bổ sung câu phân biệt kết quả lịch sử với đề xuất cần thử nghiệm thực địa tại Mục 5.2; đồng bộ phát biểu và kiểm định giả thuyết $H_1$–$H_5$ giữa Bảng 1.3 và Bảng 5.1.

### 07/12/2026 (tối) – Ngọc (cùng Claude) – Kỹ năng 7: tìm và kiểm chứng mối liên hệ

- Lấy mẫu `07_moilienhe/ketqua/mau_khach_san_30000.csv` (30.000 dòng, seed 42, 4,4 MB; tỷ lệ hủy 37,50% so với 37,07% file đầy đủ) bằng `python/tao_mau.py`; tính sẵn số để kiểm chứng bằng `python/tinh_moi_lien_he.py` (`so_tu_tinh_khach_san.csv`, `so_tu_tinh_khao_sat.csv`).
- Chạy P1 (khách sạn) trên Gemini ("Neon", gói Education) và Julius AI (Julius 1.5 Lite, Free plan); chạy P2 (khảo sát, n = 81) trên Gemini ("Neon High") và Julius. Lưu câu trả lời ở `ketqua/tra_loi_*.md`, ảnh ở `hinh/02..05_*`.
- Viết `python/kiem_chung_ai.py` → `ketqua/bang_moi_lien_he.csv`: **Gemini 96/96, Julius 57/57** số đúng, không có số bịa. Khác biệt ban đầu chỉ do cách tính: Yates hay không, công thức ε² (H − k + 1)/(n − k), p Fisher–Freeman–Halton xếp hạng theo xác suất bảng.
- Nhận xét chính: hai công cụ cùng kết luận 5 cặp khảo sát yêu cầu "không đủ bằng chứng"; Gemini kiểm tra biến gây nhiễu (bỏ Non Refund) và nhận ra 3 biến rò rỉ, nhưng không hiệu chỉnh kiểm định bội (c03 × từng hủy, p 0,0077, mất ý nghĩa sau Holm); Julius dùng Holm nhưng bỏ sót PRT, previous_cancellations, total_guests × adr. Viết `07_moilienhe/nhan-xet.md`; cập nhật P1, P2, README, mục 6 `tong-quan-de-tai.md`.

### 07/12/2026 – Ngọc (cùng Claude) – Kỹ năng 6: kiểm tra, làm sạch khảo sát; bỏ tên khỏi file kết quả

- Kiểm tra `06_khaosat/ket_qua_khao_sat.csv`: lần đầu (06/12) câu 14 ở dòng 67–101 có 7 câu trùng nguyên văn; bản sửa sau đó chỉ đổi câu 14, giữ nguyên dấu thời gian và câu trắc nghiệm, nên không dùng. Nhóm thu khảo sát lại: bản xuất ngày 07/12 có 101 phản hồi (65 cũ + 36 mới ngày 07/12), không còn dấu hiệu sửa tay.
- Viết `06_khaosat/python/lam_sach_khao_sat.py` → `ketqua/phan_hoi_an_danh.csv` (bỏ dấu thời gian, bỏ tiền tố "A. B. ...", tách câu chọn nhiều đáp án theo danh sách đáp án, để trống câu 8 của 16 người chọn câu 7 = "Chưa", 3 câu 14 "Không" coi là không trả lời, ghi nhận 8 người toàn điểm 5), `kiem_chung_tan_suat.csv`, `kiem_chung_likert.csv`, `y_kien_mo.csv`, `nhat_ky_lam_sach.json`. Kết quả: 101 phản hồi, 72 trả lời đủ, 37 từng hủy/đổi lịch, 26 ý kiến mở.
- Tắt nhận câu trả lời trên Form, xuất lại bản cuối: **113 phản hồi** (101 dòng cũ giữ nguyên thứ tự, thêm 12 dòng ngày 07/12) → **81 trả lời đủ, 42 từng hủy/đổi lịch, 29 ý kiến mở**; 12 dòng mới không có mâu thuẫn câu 7–8 hay chọn toàn một điểm. Lưu ảnh `06_khaosat/hinh/01_form.png`, `01_form_cai_dat.png` (không thu email, không bắt đăng nhập).
- Chạy P2 trên Gemini (mô hình "Neon", gói Education) và Julius AI (Julius 1.5 Lite, Free plan; prompt dài bị chuyển thành `paste.txt` nhưng vẫn chạy). Tách 7 biểu đồ từ PDF của Julius thành `hinh/03_julius_01..07`. Viết `python/kiem_chung_ai.py` → `ketqua/bang_kiem_chung_ai.csv`: **Gemini 192/192, Julius 192/192** chỉ số đúng. Viết `python/doi_chieu_khach_san.py` → `ketqua/doi_chieu_khach_san.csv` (đối chiếu xu hướng: đặt trước ≤ 7 ngày 84,0% khảo sát so với 16,5% lượt đặt; OTA 60,5% so với 47,3%; hè 44,4% so với 31,4%). Viết `06_khaosat/nhan-xet.md`; cập nhật mục 6 `tong-quan-de-tai.md`.
- Prompt: `06_khaosat/prompts/P1_kiem_tra_lam_sach_khao_sat.txt` (Claude), `P2_phan_tich_khao_sat_gemini_julius.txt` (cho Gemini và Julius AI, đã chạy).
- Quy tắc mới: **tên thành viên chỉ ghi trong `AI-LOG.md`**. Đã bỏ tên ở 10 file prompt, 7 README kỹ năng, `03_dashboard/workflow/link_dashboard.txt`, mục 1, 2, 3, 6 của `tong-quan-de-tai.md`; thêm quy tắc vào mục 3 `huong-dan-lam-viec.md`. Giữ tên ở trang bìa LaTeX.

### 06/12/2026 (chiều, tiếp) – Trợ lý AI (Antigravity) – Hoàn thiện toàn bộ phần viết được ngay (~85% báo cáo)

- **Phần AI thực hiện:**
  - **Tối ưu tốc độ biên dịch XeLaTeX (~4× nhanh hơn):** Viết `99_report/baocao_latex/figures/toi_uu_anh_latex.py` xuất 65 bản sao tối ưu JPEG 4:4:4 (`images/opt/`, giữ nguyên 100% PNG gốc trong `01_`–`05_`), giảm thời gian build từ ~22 giây xuống **~5,6 giây/lượt**.
  - **Cập nhật Tóm tắt & Abstract (`front_04_tomtat_tiengviet.tex`, `front_05_abstract_tienganh.tex`):** Bổ sung đầy đủ số liệu KN3 & KN5 ($R^2 = 0{,}648$), đồng bộ tên công cụ `Gemini và Julius AI`, chỉ còn các ô chờ KN6–7.
  - **Viết Chương 3 (`chapters/ch03_phuong_phap/ch03_main.tex`):** Trọn bộ Mục 3.1–3.9 trong 1 file duy nhất (sơ đồ TikZ 5 giai đoạn, mô tả dữ liệu, bảng 10 bước tiền xử lý, khung công cụ miễn phí, thiết kế chi tiết 3.5.1–3.5.6 + bảng 7 công thức Looker Studio, thiết kế 14 câu hỏi khảo sát ẩn danh 3.6, khung Prompt 6 thành phần 3.7, tổ chức nhóm & chia sẻ dữ liệu 3.8, Cam kết đạo đức 3.9).
  - **Mở rộng Chương 4 (`ch04_main.tex`) & Viết Chương 5 (`ch05_main.tex`):** Bổ sung khung chờ 4.7–4.8, bảng tổng hợp so sánh công cụ 4.9 và thảo luận đối chiếu nghiên cứu trước 4.10; viết trọn bộ Chương 5 (5.1 trả lời 4 câu hỏi & bảng kiểm định giả thuyết $H_1$–$H_5$, 5.2 ma trận khuyến nghị quản trị 4 trụ cột có số liệu, 5.3 sáu hạn chế, 5.4 năm hướng phát triển).
  - **Hoàn thiện Phụ lục 1–3 & khung Trang cuối (`appendices/app_sec01..03, 05`):** Đưa toàn văn 14 câu hỏi khảo sát (Phụ lục 1), tổng hợp 8 Prompt đã dùng KN1–5 (Phụ lục 2), danh mục 14 script Python 2.115 dòng & liên kết tài nguyên (Phụ lục 3) và khung Trang đóng góp/giới thiệu 3 thành viên (cuối báo cáo). Đồng thời cập nhật trạng thái Kỹ năng 3 thành **Xong** trên bảng tiến độ.
  - **Chuẩn hóa văn phong nghiên cứu & đồng bộ tên học phần (commit `1dea6f4`):** Rà soát và hiệu chỉnh toàn bộ các cách diễn đạt mang tính nhấn mạnh/cảm tính trong Tóm tắt, Abstract, Chương 3–5 và Phụ lục sang văn phong khoa học trung tính; đồng bộ đổi tên học phần thành **Công nghệ số nâng cao** / **CÔNG NGHỆ SỐ NÂNG CAO** trên toàn bộ báo cáo LaTeX (`front_01_bia.tex`, `front_01b_bia_phu.tex`, `ch01_sec01_dat_van_de.tex`, `app_sec01_bieu_mau.tex`, `app_sec02_minh_chung.tex` — 0 chỗ sót `Năng lực số nâng cao`); biên dịch kiểm chứng `latexmk -xelatex` đạt **124 trang, 0 lỗi, 0 tham chiếu lỗi**.
- **Phần con người cần kiểm tra:**
  - Mở `99_report/baocao_latex/main.pdf` rà soát trực quan Chương 3, 4, 5, Phụ lục 1–4 và Trang đóng góp thành viên.
  - Tiếp tục triển khai song song 5 đầu việc mở khóa 15% cuối (KN6, KN7, `tien_xu_ly.py` + ảnh 3.8, Phụ lục 5 tại lớp, và ảnh/% thành viên).

### 06/12/2026 (chiều) – Trợ lý AI (Antigravity) – Chuẩn hóa APA 7, sửa bìa, viết Chương 4 (4.1–4.6) và Phụ lục KNIME

- **Phần AI thực hiện:**
  - **Chuẩn hóa trích dẫn APA 7 & Sửa bìa:** Nạp đủ 19 nguồn APA 7 (18/19 từ 2022–2026 = 94,7%) từ mục 8 `tong-quan-de-tai.md` vào `99_report/baocao_latex/references.bib`; chuyển `main.tex` sang `biblatex` (`backend=biber, style=apa, sorting=nyt`), thêm `csquotes` và `xurl`; sửa tên môn `NĂNG LỰC SỐ NÂNG CAO (CT999)` và lỗi gõ `Hệ thống` trên `front_01_bia.tex`, `front_01b_bia_phu.tex`.
  - **Chương 4 (`99_report/baocao_latex/chapters/ch04_ket_qua/ch04_main.tex`):** Viết trọn bộ Mục 4.1–4.6 thống nhất trong duy nhất `ch04_main.tex` (không tách file ngoài theo yêu cầu thành viên): 4.1 EDA tổng quan + script `figures/tao_hinh_ch04_eda.py` xuất `ch4_eda_tong_quan.{pdf,png}`; 4.2 Phân loại (KN1, KNIME + Python + đối chiếu Eşidir 2025, Yang & Miao 2024); 4.3 Gom nhóm $k = 6$ (KN2, 6 phân khúc, đối chiếu bỏ `Non Refund` và PRT); 4.4 Dashboard Looker Studio & mùa vụ (KN3, đảo chiều ADR tháng 7–8, đánh giá công cụ); 4.5 Diễn giải 8 luật NẾU… THÌ…, 3 thước đo độ quan trọng, giải mã nghịch lý `Non Refund` và khuyến nghị 2 tầng (KN4); 4.6 Hồi quy giá phòng ADR (KN5, tuyến tính $R^2=0{,}541$, Random Forest/Tree Ensemble $R^2=0{,}648$, đối chứng $R^2=0{,}523$ cùng bảng hệ số đối chiếu chính xác từ CSV và ghi nhận sự cố OOB KNIME 5.12).
  - **Phụ lục ảnh cấu hình KNIME (`99_report/baocao_latex/appendices/app_sec04_cau_hinh_knime.tex`):** Đóng gói bảng kiểm kê 134 ảnh `pl_*.png` và 40 ảnh cấu hình nút trọng yếu của KN1, KN2, KN4, KN5 (kèm minh chứng OOB trống/hợp lệ của KN5), ghép vào `appendices/app_main.tex`.
  - **Biên dịch kiểm chứng:** XeLaTeX + Biber ra `main.pdf` (101 trang, 0 lỗi, 0 undefined reference/citation, 0 Overfull `\hbox` ở Chương 4 và Phụ lục KNIME).
- **Phần con người cần kiểm tra:**
  - Mở `99_report/baocao_latex/main.pdf` kiểm tra trực quan trang bìa, Chương 4 (4.1–4.6), Danh mục Tài liệu tham khảo APA 7 và Phụ lục ảnh cấu hình KNIME.
  - Kiểm tra `git status` / `git diff` trước khi commit và `git push`.

### 06/12/2026 (tiếp) – Trợ lý AI (Antigravity) – Mở rộng Chương 1 (20 trang) và Chương 2 (22 trang)

- **Prompt đã dùng:** Yêu cầu mở rộng thêm chiều sâu nội dung, hình, bảng và sơ đồ khoa học cho cả Chương 1 và Chương 2 (không độn chữ, mọi số liệu tính trực tiếp từ `98_data/hotel_bookings_clean.csv` bằng script Python lưu trong repo, văn phong nghiên cứu trung tính).
- **Phần AI thực hiện:**
  - **Chương 1 (commit `f231b96`, tăng từ 14 → 20 trang, +6 trang):** Tạo script `figures/tao_hinh_ch01_mo_rong.py` xuất biểu đồ vector/300 dpi `ch1_leadtime_mua_vu.{pdf,png}`; bổ sung Hình 1.2 & Bảng 1.2 (tỷ lệ hủy theo 8 khoảng `lead_time` trước/sau bỏ `Non Refund` và ADR theo 4 mùa), Tiểu mục 1.2.4 & Hình 1.4 TikZ (`fig:ch1-ban-do-quyet-dinh`, bản đồ chuyển hóa câu hỏi sang quyết định bộ phận), Tiểu mục 1.4.3 & Bảng 1.7 (`tab:ch1-tieu-chi-so-sanh-cong-cu`, khung 6 tiêu chí so sánh công cụ).
  - **Chương 2 (tăng từ 16 → 22 trang, +6 trang):** Tạo script `figures/tao_hinh_ch02.py` xuất biểu đồ 4 khung vector/300 dpi `ch2_phan_bo_thang_do.{pdf,png}` và tính thống kê mô tả 9 biến định lượng; bổ sung câu dẫn liên kết từ Chương 1, Hình 2.2 TikZ (`fig:ch2-vong-doi-ro-ri`, phân vùng rò rỉ theo vòng đời đặt phòng), Bảng 2.1 `longtable` (`tab:ch2-cau-truc-32-thuoc-tinh`, đặc tả đủ 32 thuộc tính gốc + 6 cột dẫn xuất), Bảng 2.3 (`tab:ch2-thong-ke-mo-ta-bien-so`), Hình 2.3 (`fig:ch2-phan-bo-thang-do`), bổ sung 5 công thức toán học đánh số (Information Gain Ratio, Cohen's $\kappa$, Davies--Bouldin, Adjusted $R^2$, Support/Confidence/Lift — tổng 15 công thức), Bảng 2.6 (`tab:ch2-khung-prompt-6-thanh-phan`) và đoạn tổng kết nối sang Chương 3.
  - Biên dịch toàn bộ `main.tex` bằng XeLaTeX (2 lượt) ra `main.pdf`: **0 lỗi, 0 undefined reference, 0 cảnh báo Overfull/Underfull `\hbox` ở cả Chương 1 và Chương 2**; tổng dung lượng Chương 1 + Chương 2 đạt **42 trang nội dung** (toàn PDF ~59 trang).
- **Phần con người cần kiểm tra:**
  - Mở `main.pdf` kiểm tra trực quan các hình/bảng mới ở Chương 1 (trang 3–5, 7–8, 12, 18) và Chương 2 (trang 24–27, 31, 40).
  - Kiểm tra commit (`git log -n 3`, `git show`) trước khi `git push` lên GitHub.

### 06/12/2026 – Trợ lý AI (Antigravity) – Rà soát kế hoạch & Bổ sung Chương 1 báo cáo LaTeX

- **Prompt đã dùng:** Prompt chuẩn hóa quy trình 3 bước (Bước 0 đọc toàn bộ repo, Bước 1 lập `99_report/KE_HOACH_BO_SUNG.md`, Bước 2 bổ sung nội dung/hình/bảng/sơ đồ khoa học cho Chương 1 với văn phong học thuật trung tính và toàn vẹn dữ liệu).
- **Phần AI thực hiện:**
  - Lập `99_report/KE_HOACH_BO_SUNG.md` đánh giá hiện trạng Chương 1 (14 trang) và Chương 2 (16 trang), đề xuất bổ sung hình/bảng/sơ đồ và liệt kê 8 mâu thuẫn/vấn đề ở các phần ngoài phạm vi.
  - Tạo script Python tái lập `99_report/baocao_latex/figures/tao_hinh_ch01.py` (`RANDOM_SEED = 42`, đọc `98_data/hotel_bookings_clean.csv`) xuất biểu đồ vector PDF và PNG 300 dpi `ch1_thuc_trang_huy_doanh_thu.{pdf,png}` (bảng màu Okabe–Ito).
  - Bổ sung vào `99_report/baocao_latex/chapters/ch01_gioithieu/ch01_sec01_dat_van_de.tex`: Hình 1.1 mới (`fig:ch1-thuc-trang-huy-doanh-thu`) kèm phân tích định lượng thất thu doanh thu và phân khúc, Tiểu mục 1.2.3 & Bảng 1.2 mới (`tab:ch1-muc-tieu-gia-thuyet`, 5 giả thuyết $H_1$–$H_5$ gắn chỉ tiêu đo lường), Tiểu mục 1.3.4 (`sec:ch1-gioi-han`, 5 giới hạn nghiên cứu), đoạn chuyển tiếp sang Chương 2, đồng bộ công cụ Kỹ năng 6–7 (`Gemini` và `Julius AI`), tối ưu độ rộng cột bảng và biên dịch `main.pdf` bằng XeLaTeX không lỗi (Chương 1 tăng từ 14 lên 17 trang).
- **Phần con người cần kiểm tra:**
  - Kiểm tra lại các ngưỡng định lượng của giả thuyết $H_1$–$H_5$ trong Bảng 1.2 và đối chiếu trực quan Hình 1.1 trong `main.pdf` (trang 3, 7, 8).
  - Cập nhật phần `% TODO` của giả thuyết $H_5$ sau khi Kỹ năng 6 và 7 có dữ liệu khảo sát và bảng kiểm chứng AI thực tế.
  - Xem mục 3 của `99_report/KE_HOACH_BO_SUNG.md` để xử lý các mâu thuẫn ở phần ngoài phạm vi (trang bìa, Tóm tắt/Abstract, cấu hình `biblatex` APA trong `main.tex` và `references.bib`, bảng tiến độ Kỹ năng 3).
  - Tự kiểm tra commit (`git show`) trước khi `git push`.

### 04/12/2026 (tối) – Ngọc (cùng Claude) – Đổi công cụ kỹ năng 6, 7

- Kỹ năng 6 (phân tích khảo sát) và 7 (tìm mối liên hệ) đổi công cụ từ Claude/Gemini sang **Gemini (chính) và Julius AI (đối chiếu)**, bản miễn phí, theo đúng gợi ý trong `docs/BTH-nhom.pdf` và vì thầy khuyên dùng công cụ miễn phí. Đã sửa `README.md`, `06_khaosat/README.md`, `07_moilienhe/README.md` và `tong-quan-de-tai.md` (bảng so sánh công cụ, các bước, đầu ra, mục 3.4 và 4.9 dàn ý báo cáo, mẫu prompt).
- Ranh giới hai kỹ năng: kỹ năng 6 mô tả từng câu khảo sát (tỷ lệ %, biểu đồ tròn/cột); kỹ năng 7 tìm liên hệ giữa hai biến trở lên, trên dữ liệu khách sạn và ghép các câu khảo sát.

### 04/12/2026 (chiều, cuối) – Ngọc (cùng Claude) – Kỹ năng 5 hoàn tất

- Sửa tiêu đề Scatter Plot giá thật theo giá dự đoán thành "(mẫu 10.000 lượt tập kiểm tra)", chụp lại `hinh/04_thuc_te_theo_du_doan.png`; ảnh toàn workflow `hinh/01_workflow.png`; export lại `workflow/hoiquy.knwf` (21 MB, đã kiểm tra tiêu đề mới nằm trong file).
- Viết `nhan-xet.md` mục 3 (diễn giải hệ số theo nhóm tham chiếu City Hotel / tháng 4 / BB / phòng A; thứ bậc ảnh hưởng: tháng ≈ loại phòng > bữa ăn > khách sạn ≈ số khách > lead_time > số đêm; lưu ý p-value với mẫu lớn, phương sai không đều, không có tương tác, không nhân quả) và mục 5 (kết luận). Cập nhật `05_hoiquy/README.md`, mục 4 và 6 `tong-quan-de-tai.md`.

### 04/12/2026 (chiều, tiếp) – Ngọc (cùng Claude) – Kỹ năng 5, mô hình đối chứng

- Nhánh mới từ CSV Reader: Row Filter `adr` > 0, `total_nights` > 0, `reserved_room_type` ≠ L → **117.387 dòng** (73.383 không hủy + 44.004 hủy); copy Column Filter … Numeric Scorer từ nhánh chính. Table Partitioner 82.170 / 35.217.
- Linear Regression Learner: 27 hệ số (không có phòng L), cả 26 hệ số cùng dấu với mô hình chính; Resort −23,81 (chính −23,14); tháng 8 +36,83 (chính +40,16); `total_nights` −0,14, p = 0,004 (chính −0,70).
- Numeric Scorer (`doi_chung`, predictors = 26): **R² 0,523; RMSE 32,04; MAE 23,60**; MSD 0,011; MAPE 0,295 → gần ngang mô hình chính; kết luận chính không phụ thuộc cách lọc lượt hủy (mục 4 `nhan-xet.md`).
- CSV: `ketqua/he_so_doi_chung.csv` (không RowID), `ketqua/chi_so_doi_chung.csv` (có RowID). Lần đầu CSV Writer nối Numeric Scorer nhưng đặt tên `he_so_…` → đã sửa đường dẫn và thêm CSV Writer từ cổng hệ số của Learner.
- Ảnh: `hinh/pl_14_row_filter_doi_chung_*`, `pl_15_linear_regression_doi_chung_he_so.png`, `pl_16_regression_predictor_doi_chung_*`, `pl_17_numeric_scorer_doi_chung_*`, `pl_18_csv_writer_*_doi_chung.png`.

### 04/12/2026 (chiều) – Ngọc (cùng Claude) – Kỹ năng 5, Random Forest

- Tree Ensemble Predictor (Regression) trên tập kiểm tra (cổng dưới Table Partitioner, 22.015 dòng), cột `du_doan_rf`: dự đoán 45,7–304,7, độ lệch chuẩn 31,26, trung bình 102,28 (thật 102,32). Lần đầu kéo nhầm Tree Ensemble Predictor bản phân loại (có *soft voting*, *class probabilities*) → node lỗi; thay bằng bản (Regression). Node bản này không có mục *Append prediction variance* nhưng vẫn thêm cột `du_doan_rf (Prediction Variance)`.
- Numeric Scorer (`random_forest`, predictors = 8): **R² 0,648; adjusted R² 0,648; MAE 20,77; RMSE 27,87**; MSD −0,039; MAPE 0,281 → `ketqua/chi_so_random_forest.csv` (Write RowIDs, Create missing folders, Overwrite). So với tuyến tính: R² +0,107, RMSE −12,4%. Python đối chiếu R² ~0,73, số chính thức lấy KNIME.
- Ảnh: `hinh/pl_11_tree_ensemble_predictor_*`, `pl_12_numeric_scorer_rf_*`, `pl_13_csv_writer_chi_so_rf.png`. Điền mục 2 `05_hoiquy/nhan-xet.md`.

### 04/12/2026 (tối 03/12 – rạng sáng 04/12) – Ngọc (cùng Claude) – Kỹ năng 5

- Chốt thiết lập (ghi ở `05_hoiquy/nhan-xet.md` mục 1): mô hình chính chỉ dùng lượt không hủy (`is_canceled` = 0) và bỏ loại phòng `L` (4 lượt không hủy, giá phân tán); thêm mô hình đối chứng dùng tất cả lượt (lý do: Resort Hotel lượt hủy ADR 106,6 so với lượt ở 92,9). Tháng dùng `arrival_date_month` dạng chuỗi.
- KNIME workflow `hoiquy` (nhánh chính), mỗi bước đều chụp ảnh `hinh/pl_*`:
  - CSV Reader (119.203 × 35) → Row Filter 4 điều kiện, Column domains = **Compute** (73.383 dòng) → Column Filter 9 cột → Table Partitioner 70/30 random seed 42 (51.368 / 22.015; 8 loại phòng ở cả hai tập);
  - Linear Regression Learner: 27 hệ số, nhóm tham chiếu City Hotel / April / BB / phòng A; mọi p < 0,001 (lớn nhất `meal=SC` 4,3e-7) → `ketqua/he_so.csv`, `hinh/02_bang_he_so.png`;
  - Regression Predictor (tập kiểm tra) → Numeric Scorer (predictors = 26): **R² 0,541; adjusted R² 0,5406; MAE 23,35; RMSE 31,83**; MSD −0,357; MAPE 0,296 → `ketqua/chi_so.csv` (có RowID), `hinh/03_chi_so.png`;
  - Math Formula `phan_du` = adr − dự đoán (TB 0,357; trung vị −2,4; −184 … +397) → Row Sampler 10.000 seed 42 (Scatter Plot mặc định chỉ vẽ 2.500 dòng đầu) → `hinh/04_thuc_te_theo_du_doan.png`, `hinh/05_phan_du.png` (phần dư dạng phễu, có vệt chéo → quan hệ phi tuyến).
- Random Forest (Regression): node *Random Forest Learner (Regression)* của KNIME 5.12 cho dự đoán dồn về 74,7–174,5 (độ lệch chuẩn 12,7); bảng out-of-bag trống cả 51.368 dòng (`model count` trống). Đối chiếu Python cùng dữ liệu (chỉ để chẩn đoán): R² 0,73. Nguyên nhân (thấy ở Tree Ensemble Learner): mặc định không lấy mẫu dòng và chọn cùng một bộ biến cho cả cây; node Random Forest Learner không có mục chỉnh. Chuyển sang **Tree Ensemble Learner (Regression)**: bật row sampling (fraction 1, có hoàn lại), Square root, khác nhau mỗi nút, 100 cây, seed 42 → out-of-bag đã có giá trị (`model count` 30–43). Ghi trong `nhan-xet.md` để đưa vào phần so sánh công cụ.
- Lỗi đã gặp và cách sửa (dùng cho phần kinh nghiệm): Math Formula không nhận `phan_du = …` (tên cột đặt ở Append Column); CSV Writer cần tích Write RowIDs để giữ tên chỉ số; Predictor phải lấy cổng dưới Table Partitioner.
- Prompt: `05_hoiquy/prompts/P1_huong_dan_workflow_knime.txt`.
- Còn lại: xem mục "Việc còn mở" (Kỹ năng 5).

### 03/12/2026 – Ngọc (cùng Claude)

- Kỹ năng 2: **chốt k = 6** (Silhouette cao nhất ở KNIME 0,260 và Python 0,257; nhóm nhỏ nhất 9,4%). Bắt đầu bước 9 (Denormalizer + GroupBy).
- KNIME bước 9 (đặc điểm nhóm):
  - 2 Denormalizer: một cho bảng tâm nhóm (`ketqua/tam_nhom_goc_k6.csv`), một cho bảng 117.393 dòng có `Cluster`;
  - GroupBy theo `Cluster` (mean/median 5 biến, count, tỷ lệ hủy, tỷ lệ City) → `ketqua/dac_diem_nhom.csv`. Median bị trống cho đến khi đổi *Maximum unique values per group* từ 10.000 lên 100.000 (nhóm nào cũng > 10.000 lượt). Số khớp Python (k-means++, n_init 10);
  - 2 Pivot: theo `market_segment` và `deposit_type` (`ketqua/pivot_kenh_dat_phong.csv`, `pivot_loai_dat_coc.csv`). cluster_4 (đặt rất sớm, hủy 64,6%): Groups 48%, chiếm 49,3% tổng lượt Non Refund, khớp phát hiện đặt khối ở Kỹ năng 4; cluster_5: Corporate 21%; cluster_0 (hủy thấp nhất 21,2%) gần như không có Non Refund.
- KNIME bước 10 (biểu đồ):
  - Row Sampler 10.000 (seed 42) → Color Palette Designer + Color Designer (Apply) (KNIME 5.12 thay Color Manager) → Scatter Plot `lead_time` × `adr` (`hinh/07`); thấy dải cluster_4 cùng giá ~62, đặt trước 250–630 ngày (dấu hiệu đặt khối);
  - Bar Chart tỷ lệ hủy (`hinh/08`) và số lượt (`hinh/09`) từ GroupBy; Bar Chart KNIME 5.12 không có đường tham chiếu, đường 37,5% sẽ thêm ở bản Python;
  - Box Plot (Condition column `Cluster`) cho `lead_time`, `adr`, `total_nights` (`hinh/10`–`12`).
- Bước 11–12: CSV Writer → `ketqua/knime_dac_diem_nhom.csv` (khớp bảng chép tay); export lại `workflow/gomnhom.knwf` (19 MB, kèm kết quả); ảnh `hinh/01_workflow.png`.
- Python `python/ve_bieu_do_nhom.py` (đọc CSV của KNIME, không chạy lại k-Means): `hinh/13_ho_so_nhom.png` (heatmap z-score tâm nhóm + giá trị gốc), `14_ty_le_huy_nhom.png` (có đường 37,5%), `15_kenh_dat_phong_nhom.png`. Bảng màu kiểm bằng validator của skill dataviz.
- Đối chiếu Kỹ năng 4: bỏ lượt Non Refund thì C4 hủy 64,6% → 40,1%, ngang C2 (40,2%, gần như không có Non Refund) → C2 mới là nhóm rủi ro hủy thật; C5 còn 18,6%.
- Viết `nhan-xet.md`: thiết lập, chọn k, đặc điểm, tên 6 nhóm (C0 nhiều yêu cầu đặc biệt, C1 phổ thông, C2 gia đình giá cao, C3 nghỉ dài ngày, C4 đặt rất sớm/đặt khối, C5 đi một mình), khuyến nghị theo nhóm, hạn chế, so sánh KNIME/Python. Điền mục 6 `tong-quan-de-tai.md`.
- Phần chính của Kỹ năng 2 đã xong (workflow, bảng đặc điểm nhóm, biểu đồ, `nhan-xet.md`).
- Trao đổi thêm:
  - Ngọc hỏi vì sao tỷ lệ hủy khi bỏ Non Refund không làm trên KNIME → AI hướng dẫn Row Filter + GroupBy (chưa làm);
  - Python chỉ là kiểm chứng/bổ sung, không lệch đề (đề ghi tên công cụ chỉ là gợi ý; cao học cần so sánh công cụ); 2 số còn lấy từ Python có thể chuyển sang KNIME bằng Joiner;
  - "Đường khuỷu tay" = elbow method; cách gọi chính xác hơn là đồ thị SSE (tổng bình phương sai số trong nhóm, WCSS) theo k.
- Soạn prompt P2 rồi xoá theo yêu cầu của Ngọc.
- Quyết định làm (a) trên KNIME. Nhánh mới sau Denormalizer (bảng dữ liệu):
  - Row Filter `deposit_type` *Is not equal* `Non Refund` → 102.807 dòng (tỷ lệ hủy chung 28,7%);
  - GroupBy `Cluster` (Count `hotel`, Mean `is_canceled`) → CSV Writer `ketqua/knime_huy_bo_non_refund.csv`;
  - kết quả trùng số Python: C0 0,212; C1 0,278; C2 0,402; C3 0,323; C4 0,401; C5 0,186 (số lượt 13.161 / 40.878 / 12.093 / 10.669 / 10.386 / 15.620);
  - cột "Hủy trong lượt Non Refund" suy ra từ số KNIME (hủy cả nhóm − hủy không Non Refund, chia số lượt Non Refund từ Pivot): 99,2 / 96,9 / 99,7 / 99,9 / 98,1%, trùng Python;
  - `nhan-xet.md` mục 5 ghi nguồn KNIME, mục 8 thêm nhận xét so sánh công cụ; ảnh `hinh/16_groupby_huy_bo_non_refund.png`, `pl_11_*`; chụp lại `hinh/01_workflow.png`; export lại `workflow/gomnhom.knwf`.
- Ngọc quyết định: mọi số trong báo cáo lấy từ KNIME, Python chỉ để so sánh → làm luôn (b). Bước 12:
  - Column Filter mới từ CSV Reader (`country`, `is_repeated_guest`; 119.203 dòng) → Joiner theo RowID, inner, với Denormalizer (dữ liệu) → 117.393 dòng;
  - Rule Engine `$country$ = "PRT" => 1`, `TRUE => 0`, append `la_PRT` (Sum 47.021 = số lượt PRT) → GroupBy `Cluster` (Count, Mean `la_PRT`, Mean `is_repeated_guest`) → CSV Writer `ketqua/knime_prt_khach_quay_lai.csv`;
  - PRT theo nhóm C0–C5: 23,7 / 37,4 / 27,2 / 27,1 / **59,1** / 56,9% (chung 40,1%); khách quay lại 2,9 / 1,4 / 0,7 / 0,8 / 1,2 / **10,3**% (chung 2,8%); trùng số Python;
  - phát hiện thêm: C5 cũng nhiều khách trong nước (56,9%) nhưng hồ sơ là khách công tác, không phải đặt khối; C0, C2 chủ yếu khách quốc tế.
- `nhan-xet.md`: thêm bảng PRT/khách quay lại ở mục 3, giải thích PRT = Bồ Đào Nha (khách trong nước), sửa mô tả C0, C2, C4, C5. Ảnh `hinh/17_groupby_prt_khach_quay_lai.png`, `pl_12_*`; chụp lại `01_workflow.png`; export lại `gomnhom.knwf`.
- Đặt nhãn "Bỏ Non Refund" cho Row Filter, chụp lại `01_workflow.png`, export lại `gomnhom.knwf`. Ngọc xác nhận **Kỹ năng 2 xong**.
- **Buổi sau:** soạn lại prompt P2.

### 02/12/2026 (khuya) – Ngọc (cùng Claude)

- **Bắt đầu Kỹ năng 2 – Gom nhóm k-Means** (`02_gomnhom/`). Bảng tiến độ ghi Hằng phụ trách; theo yêu cầu, tạm ghi tên Ngọc, cuối kỳ chia lại.
- KNIME 5.12, workflow `gomnhom`, đã export bản giữa chừng `workflow/gomnhom.knwf` (22 node, kèm kết quả đã chạy, 16,8 MB; sẽ export lại sau bước 9–12):
  1. CSV Reader: 119.203 dòng, 35 cột.
  2. Column Filter: 10 cột (5 biến gom nhóm `lead_time`, `adr`, `total_of_special_requests`, `total_nights`, `total_guests` + 5 biến mô tả `is_canceled`, `hotel`, `market_segment`, `customer_type`, `deposit_type`).
  3. Row Filter `adr` > 0: còn 117.393 dòng (tỷ lệ hủy 37,5%). Bước lọc này cũng loại luôn ngoại lai 55 khách (max còn 12) và lượt 0 đêm (min còn 1).
  4. Rule Engine + Column Renamer: cột `la_city` (City = 1), Mean 0,665 khớp 78.087 lượt. Rule Engine trong KNIME 5.12 là hộp thoại cũ, không có ô đặt tên cột nên phải thêm Column Renamer.
  5. Normalizer z-score 5 biến (lần đầu chọn nhầm Min-max, đã sửa; kiểm tra Row2: `lead_time` −0,918, `adr` −0,61 khớp tính tay).
  6. k-Means k = 3, 4, 5, 6 (Random initialization, seed 42, 99 vòng) + Value Counter đếm lượt mỗi nhóm. Không có nhóm < 1%; mỗi lần tăng k chỉ tách thêm 1 nhóm (k 4: đi một mình; k 5: ở dài ngày; k 6: nhiều yêu cầu đặc biệt).
  7. Row Sampler (KNIME 5.12 đổi tên từ Row Sampling): 10.000 dòng, Random, seed 42 (mẫu đại diện: tỷ lệ hủy 0,380, City 0,670) + Silhouette Coefficient. Overall: k3 0,232; k4 0,207; k5 0,231; k6 0,260. Chạy lại k = 4 ra đúng số cũ (tái lập được).
- Đối chiếu Python (`python/chon_k_sklearn.py`, k-means++ n_init 10, k = 2–8): Silhouette k6 0,257 cao nhất, k7 0,242, k8 0,241; SSE giảm chậm dần sau k = 6; ở k = 6 kích thước nhóm khớp KNIME gần như tuyệt đối (11.032 = 11.032). KNIME k = 4 thấp hơn Python (0,207 so với 0,227) do chỉ khởi tạo ngẫu nhiên 1 lần.
- File: `ketqua/so_luot_theo_k.csv`, `tam_nhom_zscore_theo_k.csv`, `silhouette_theo_k.csv` (chép từ ảnh KNIME), `python_sse_silhouette.csv`, `python_so_luot_theo_k.csv`, `python_thong_tin_chay.json`; `hinh/02_silhouette_k3–k6.png`, `03_chon_k.png`, các ảnh cấu hình `pl_01`–`pl_07`. Prompt `prompts/P1_huong_dan_workflow_knime.txt`.
- **Buổi sau tiếp tục:**
  1. Chốt k (6 đề xuất, 5 dự phòng – xem "Việc còn mở").
  2. Bước 9: Denormalizer (nối cổng mô hình của Normalizer) + GroupBy theo `Cluster`: mean/median 5 biến, count, mean `is_canceled` (tỷ lệ hủy), mean `la_city`; Pivot theo `market_segment` (tùy chọn).
  3. Bước 10: biểu đồ Scatter (`lead_time` × `adr` tô màu nhóm, mẫu 10.000), Bar (tỷ lệ hủy, số lượt), Box Plot.
  4. Bước 11–12: CSV Writer `ketqua/dac_diem_nhom.csv`, export `workflow/gomnhom.knwf`, chụp ảnh `01_workflow.png`.
  5. Đặt tên nhóm, viết `nhan-xet.md`; cập nhật mục 6 `tong-quan-de-tai.md`; báo Kỹ năng 4 đối chiếu nhóm khách.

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
