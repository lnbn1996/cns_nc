# Kỹ năng 6 – Phân tích khảo sát (Google Form + Gemini, Julius AI): nhận xét

> Mọi số liệu lấy từ `ketqua/` (tính bằng `python/lam_sach_khao_sat.py`, `python/kiem_chung_ai.py`, `python/doi_chieu_khach_san.py`).
> Những câu đánh dấu *(suy luận)* là diễn giải, không phải số đếm trực tiếp.

## 1. Thu thập và làm sạch dữ liệu (cho mục 3.6 báo cáo)

### 1.1. Form và cách thu

- Google Form "Khảo sát thói quen đặt phòng khách sạn", 14 câu theo mục 5 của `tong-quan-de-tai.md`, chia 2 phần: người chọn "Chưa lần nào" ở câu 3 được chuyển đến cuối Form.
- Cài đặt (ảnh `hinh/01_form_cai_dat.png`): **không thu thập email**, không bật "Giới hạn 1 lần trả lời" nên người trả lời không phải đăng nhập. Lời giới thiệu nêu rõ: chỉ dành cho người từ 18 tuổi, tự nguyện, ẩn danh, chỉ dùng cho mục đích học tập (ảnh `hinh/01_form.png`).
- Mẫu thuận tiện (bạn bè, lớp học, đồng nghiệp), thu từ 04/12 đến 07/12/2026, sau đó tắt nhận câu trả lời. **113 phản hồi** (vượt mục tiêu ≥ 50).
- Kiểm tra chất lượng trước khi phân tích: bản xuất ngày 06/12 có 7 ý kiến mở (câu 14) trùng nguyên văn; bản xuất sau đó chỉ khác ở câu 14 (dấu thời gian và các câu trắc nghiệm giữ nguyên). Nhóm không dùng hai bản này mà thu khảo sát lại, chỉ phân tích bản xuất trực tiếp từ Google Sheet ngày 07/12 sau khi tắt nhận câu trả lời; bản này không còn dấu hiệu chỉnh sửa.

### 1.2. Các bước làm sạch (`ketqua/nhat_ky_lam_sach.json`)

| Bước | Xử lý | Số phản hồi ảnh hưởng |
|---|---|---:|
| 1 | Xóa cột dấu thời gian, gán mã ẩn danh R001–R113 | 113 |
| 2 | Bỏ tiền tố "A. ", "B. "… (Form đổi nhãn đáp án giữa chừng), gộp "Nghỉ hè (tháng 6–8)" vào "Nghỉ hè" | 75 |
| 3 | Câu chọn nhiều đáp án (5, 8, 11): tách theo danh sách đáp án (vì "Lễ, Tết" và "Agoda, Booking, Traveloka" chứa dấu phẩy), nối lại bằng ";" | – |
| 4 | Câu 7 = "Chưa" nhưng vẫn chọn lý do ở câu 8: để trống câu 8 | 16 |
| 5 | Câu 14 ghi "Không", "Không có", "Không có ý kiến": coi là không trả lời | 3 |
| 6 | Chọn cùng mức 5 ở cả 9 câu Likert: **giữ lại**, chỉ ghi nhận (nêu ở hạn chế) | 8 |

Kết quả: **113 phản hồi; 81 người đã từng đặt phòng trong 12 tháng (trả lời đủ); 42 người từng hủy hoặc đổi lịch; 29 ý kiến mở.** Quy ước mẫu số: câu 1–3 trên 113 người; câu 4–13 trên 81 người; câu 8 trên 42 người. Quy ước "Nghỉ hè" = tháng 6–8 để đối chiếu với `arrival_month_num`.

## 2. Kết quả khảo sát (cho mục 4.7 báo cáo)

### 2.1. Hồ sơ mẫu (n = 113)

- Tuổi: 18–24 chiếm 48,7% (55), 25–34 chiếm 38,9% (44); 35 tuổi trở lên chỉ 12,4% (14).
- Nghề nghiệp: sinh viên/học viên 45,1% (51), nhân viên 39,8% (45).
- Số lần đặt trong 12 tháng: chưa lần nào 28,3% (32), 1–2 lần 42,5% (48), 3–5 lần 19,5% (22), từ 6 lần 9,7% (11).

### 2.2. Hành vi đặt phòng (n = 81)

| Câu | Kết quả chính |
|---|---|
| 4 – Đặt trước | 1–3 ngày 48,1% (39); 4–7 ngày 24,7% (20); trong ngày 11,1% (9); 8–30 ngày 12,3% (10); trên 30 ngày 3,7% (3). **84,0% đặt trước tối đa 7 ngày.** |
| 5 – Kênh (chọn nhiều) | Ứng dụng/trang đặt phòng 60,5% (49); gọi điện/nhắn tin 53,1% (43); website/app khách sạn 35,8% (29); công ty/đại lý 8,6% (7). 44,4% (36) dùng từ 2 kênh. |
| 6 – Loại chuyến đi | Cá nhân/cặp đôi 32,1% (26); gia đình 30,9% (25); nhóm bạn 25,9% (21); công tác 11,1% (9). |
| 11 – Thời điểm (chọn nhiều) | Lễ, Tết 46,9% (38); cuối tuần 46,9% (38); nghỉ hè 44,4% (36); ngày thường 30,9% (25); cuối năm 24,7% (20). |

### 2.3. Hủy phòng

- Câu 7 (n = 81): chưa từng 48,1% (39); 1 lần 37,0% (30); từ 2 lần 14,8% (12) → **51,9% từng hủy hoặc đổi lịch**.
- Câu 8 (n = 42, chọn nhiều): thay đổi kế hoạch **71,4%** (30); tìm được giá tốt hơn 33,3% (14); thời tiết/thiên tai 16,7% (7); công việc/sức khỏe 14,3% (6); đặt nhiều nơi để so sánh 2,4% (1).
- Câu 9 (n = 81): "Hủy miễn phí giúp dễ quyết định đặt phòng" trung bình **4,54** (ĐLC 0,78); 85,2% (69) chọn mức 4–5.

### 2.4. Yếu tố chọn khách sạn (câu 10, n = 81)

| Hạng | Yếu tố | Trung bình | ĐLC | % mức 4–5 |
|---:|---|---:|---:|---:|
| 1 | Hình ảnh thực tế | 4,62 | 0,56 | 96,3 |
| 2 | Tiện nghi | 4,52 | 0,73 | 92,6 |
| 3 | Giá | 4,51 | 0,71 | 90,1 |
| 4 | Vị trí | 4,37 | 0,77 | 88,9 |
| 5 | Điểm đánh giá | 4,21 | 0,80 | 79,0 |
| 6 | Chính sách hủy | 4,10 | 0,87 | 77,8 |

Cả 6 yếu tố đều trên 4. Ba yếu tố đầu chênh nhau rất ít (4,62 / 4,52 / 4,51), nên thứ hạng giữa chúng **không** cho thấy khác biệt rõ rệt (chưa kiểm định). Đáng chú ý: chính sách hủy đứng cuối ở câu 10, trong khi câu 9 (hủy miễn phí giúp dễ quyết định) đạt 4,54 *(suy luận: chính sách hủy ít khi là tiêu chí lọc đầu tiên, nhưng có vai trò trấn an khi chốt đặt phòng)*.

### 2.5. Thái độ với AI (n = 81)

- Câu 12 (sẵn sàng dùng gợi ý AI về giá/thời điểm): trung bình 3,80 (ĐLC 0,99); 60,5% (49) mức 4–5; 30,9% (25) trung lập.
- Câu 13 (chấp nhận AI phân tích dữ liệu đặt phòng đã ẩn danh): trung bình 3,94 (ĐLC 1,03); 69,1% (56) mức 4–5; 22,2% (18) trung lập.
- Hai câu có ĐLC cao nhất trong 9 câu Likert: ý kiến phân tán hơn so với các yếu tố chọn khách sạn. Đây là thái độ tự khai, không đo hành vi sử dụng thật.

### 2.6. Ý kiến mở (câu 14, 29 ý kiến)

Hai công cụ cùng gom thành 6 chủ đề, gần giống nhau:

| Chủ đề | Gemini | Julius | Ví dụ nguyên văn |
|---|---:|---:|---|
| Giá, phí, cọc, hoàn tiền, chính sách hủy | 10 | 10 | "không được hoàn tiền" (R096) |
| Hình ảnh/thông tin sai thực tế, đánh giá, sợ bị lừa | 9 | 9 | "Sợ bị lừa vs phòng ko giống trong ảnh hoặc khác so vs thực tế" (R048) |
| Giao tiếp, quy trình đặt, dịch vụ khách hàng | 8 | 6 | "Phải gọi điện để đặt phòng" (R025) |
| Chất lượng phòng, tiện nghi, vệ sinh | 4 | 5 | "Thiếu tiện nghi như không có thang máy khi phải ở tầng cao" (R028) |
| Thay đổi kế hoạch, lịch trình | 3 | 3 | "do sự thay đổi lịch trình bất ngờ" (R110) |
| Khác: an toàn, riêng tư, visa, tâm lý | 3 | 3 | "Riêng tư và không an toàn" (R089) |

Một ý kiến có thể thuộc nhiều chủ đề, nên tổng lượt lớn hơn 29. Chênh lệch ở chủ đề 3–4 do cách hiểu ý kiến nêu nhiều trở ngại (ví dụ R016 "Chất lượng dịch vụ và cơ sở vật chất"). Gemini liệt kê mã phản hồi cho từng chủ đề nên kiểm lại được; Julius chỉ đưa số lượng. Một chỗ Gemini xếp chưa hợp lý: R087 "Phải có visa" bị đưa vào chủ đề dịch vụ/quy trình đặt phòng.

*(Suy luận)* Hai nỗi ngại lớn nhất là **tiền** (phí hủy, mất cọc, phụ thu) và **niềm tin vào thông tin** (ảnh không đúng thực tế), khớp với câu 10 (hình ảnh thực tế hạng 1) và câu 9 (hủy miễn phí được đánh giá cao).

## 3. Kiểm chứng kết quả AI (`ketqua/bang_kiem_chung_ai.csv`)

Cùng file `ketqua/phan_hoi_an_danh.csv` và cùng prompt P2 (`prompts/P2_phan_tich_khao_sat_gemini_julius.txt`). So **192 chỉ số** (số người, tỷ lệ %, mẫu số của từng đáp án; n, trung bình, ĐLC, số người từng mức Likert) với số tự tính:

| | Gemini (mô hình "Neon", gói Education) | Julius AI (Julius 1.5 Lite, Free plan) |
|---|---:|---:|
| Chỉ số đúng | **192/192** | **192/192** |
| Tách câu chọn nhiều theo ";" (giữ "Lễ, Tết") | đúng | đúng |
| Mẫu số 113 / 81 / 42 | đúng | đúng |

Cả hai công cụ đều **viết và chạy code Python** trên file (code nằm trong câu trả lời) thay vì ước lượng, nên không có số bịa. Kết quả chính xác một phần nhờ dữ liệu đã được làm sạch trước và prompt ghi rõ quy ước mẫu số và cách tách đáp án *(suy luận: nếu tải file thô có tiền tố "A./B." và đáp án nối bằng dấu phẩy, khả năng đếm sai cao hơn nhiều)*. Phần dễ sai là **diễn giải**, không phải số đếm:
- Gemini viết "hình ảnh thực tế quan trọng ngang hoặc hơn cả giá" dựa trên chênh lệch 0,11 điểm chưa kiểm định; gọi việc vừa dùng kênh gọi điện vừa ngại giao tiếp là "nghịch lý" dựa trên 8/29 ý kiến mở (Gemini tự hạ mức chắc chắn xuống "thấp đến vừa").
- Julius thận trọng hơn: nói rõ thứ hạng câu 10 không chứng minh chênh lệch, thái độ với AI không đồng nghĩa với hành vi.

Điều này phù hợp với khuyến nghị phải kiểm chứng đầu ra của AI tạo sinh trước khi dùng trong nghiên cứu du lịch – khách sạn (Dwivedi et al., 2024; Sop & Kurçer, 2024).

## 4. So sánh công cụ (cho mục 3.4 và 4.9 báo cáo)

| Tiêu chí | Gemini ("Neon", gói Education qua email sinh viên) | Julius AI (Julius 1.5 Lite, Free plan) |
|---|---|---|
| 1. Chính xác, tái lập | 192/192 số đúng; có code Python để chạy lại | 192/192 số đúng; có code, bảng tổng hợp xuất ra CSV (`ketqua/julius_bang_tong_hop.csv`) |
| 2. Thời gian, công sức | Dán prompt dài kèm file bình thường. Thời gian chạy: khoảng ≤ 11 phút (07/12/2026, dữ liệu sẵn sàng 13:56 → lưu câu trả lời 14:07)\* | Đoạn dán dài bị tự chuyển thành `paste.txt` (ảnh `hinh/03_julius_08_hoi_thoai.png`), vẫn chạy được. Thời gian chạy: khoảng ≤ 26 phút, gồm cả xuất 7 biểu đồ PDF (07/12/2026, sau ảnh Gemini 14:12 → lưu câu trả lời 14:38)\* |
| 3. Khả năng giải thích | Chuỗi suy luận dài, in đậm phần suy luận, liệt kê mã phản hồi theo chủ đề | Ngắn gọn, nêu rõ giới hạn diễn giải; không liệt kê mã phản hồi theo chủ đề |
| 4. Biểu đồ | 3 ảnh gộp 7 biểu đồ, thêm điểm trung bình trên cột câu 10 | 7 biểu đồ riêng, xuất PDF vector (`ketqua/julius_bieu_do_khao_sat.pdf`) |
| 5. Chi phí | Không trả phí (gói Education cấp cho sinh viên; khác bản miễn phí cá nhân) | Free plan, có giới hạn lượt dùng |
| 6. Bảo mật khi tải lên | Tải lên dịch vụ đám mây của Google | Tải lên máy chủ Julius |

\* Không bấm giờ trực tiếp; mốc thời gian suy ra từ thời điểm lưu tệp (`ketqua/tra_loi_gemini.md`, `tra_loi_julius.md`, ảnh trong `hinh/`) và commit, nên là cận trên, gồm cả thao tác chép và chụp ảnh.

Ở cả hai công cụ, nhóm **chỉ tải file đã ẩn danh** (không dấu thời gian, không email, mã R001–R113), nên rủi ro lộ danh tính thấp; tuy vậy, ẩn danh không bảo đảm tuyệt đối khi dữ liệu có nhiều thuộc tính kết hợp (Gadotti et al., 2024).

**Lựa chọn:** dùng Gemini làm công cụ chính vì giải thích chi tiết và liệt kê mã phản hồi nên kiểm lại được; dùng Julius để đối chiếu vì cách diễn giải thận trọng hơn và có bảng tổng hợp xuất CSV. Với số đếm, hai công cụ ngang nhau trên bộ dữ liệu này.

## 5. Đối chiếu với dữ liệu khách sạn (`ketqua/doi_chieu_khach_san.csv`)

Hai nguồn khác nhau về đối tượng (người Việt tự khai, 2026 so với 119.203 lượt đặt tại 2 khách sạn Bồ Đào Nha, 2015–2017; Antonio et al., 2019) và đơn vị (người so với lượt đặt), nên **chỉ so sánh xu hướng**.

| Chủ đề | Khảo sát (n = 81) | Khách sạn (n = 119.203 lượt) |
|---|---|---|
| Đặt trước ≤ 7 ngày | 84,0% người trả lời | 16,5% lượt đặt (trung vị `lead_time` 69 ngày; trên 30 ngày 67,6%) |
| Kênh OTA | 60,5% người có dùng ứng dụng/trang đặt phòng | 47,3% lượt thuộc `Online TA` |
| Đặt trực tiếp | 35,8% dùng website/app khách sạn (và 53,1% gọi điện/nhắn tin) | 10,6% lượt thuộc `Direct` |
| Hủy | 51,9% người từng hủy/đổi lịch ít nhất 1 lần | 37,1% lượt đặt bị hủy |
| Mùa hè (tháng 6–8) | 44,4% người thường đi dịp hè | 31,4% lượt đến vào tháng 6–8 (mốc đều là 25%) |

*(Suy luận)* Cùng hướng: OTA là kênh lớn nhất ở cả hai nguồn; mùa hè là mùa cao điểm ở cả hai (dữ liệu khách sạn 31,4% so với mốc đều 25%). Khác hướng rõ nhất: người trả lời khảo sát đặt sát ngày hơn nhiều, có thể do chuyến đi trong nước ngắn ngày so với khách quốc tế đến Bồ Đào Nha, và do khảo sát hỏi "thường đặt" chứ không ghi từng lượt. Tỷ lệ "từng hủy" của khảo sát không so trực tiếp được với tỷ lệ hủy theo lượt; chỉ cho thấy hủy/đổi lịch là hành vi phổ biến ở cả hai nguồn, với lý do chính tự khai là thay đổi kế hoạch.

## 6. Hạn chế

- Mẫu thuận tiện, 113 người (81 trả lời đủ), tập trung 18–34 tuổi (87,6%) và sinh viên/nhân viên (85,0%); không đại diện cho người Việt nói chung.
- Hành vi tự khai có thể khác hành vi thật (nhất là thời gian đặt trước và số lần hủy).
- 16 người chọn "Chưa" từng hủy nhưng vẫn chọn lý do hủy (đã để trống câu 8); có thể họ hiểu câu 8 là lý do *có thể* khiến họ hủy.
- 8 người chọn mức 5 ở cả 9 câu Likert (có thể trả lời cho nhanh); đã giữ lại.
- Form đổi nhãn đáp án giữa chừng (thêm "A., B., …"); đã chuẩn hóa, không làm đổi ý nghĩa đáp án.
- Gom chủ đề câu 14 phụ thuộc cách hiểu của công cụ; hai công cụ lệch nhau ở 2/6 chủ đề.
- Gemini dùng gói Education, không phải bản miễn phí cá nhân; so sánh với Julius Free plan chưa hoàn toàn cùng điều kiện.

## 7. Checklist đầu ra bắt buộc (mục 4, Kỹ năng 6)

- [x] Ảnh Form: `hinh/01_form.png`, `hinh/01_form_cai_dat.png` (link Form: chưa ghi vào repo)
- [x] Dữ liệu ẩn danh: `ketqua/phan_hoi_an_danh.csv`
- [x] Prompt: `prompts/P1_kiem_tra_lam_sach_khao_sat.txt`, `prompts/P2_phan_tich_khao_sat_gemini_julius.txt`
- [x] Biểu đồ AI (≥ 4 ảnh) và ảnh hội thoại: `hinh/02_gemini_01..04`, `hinh/03_julius_01..08`
- [x] Bảng kiểm chứng: `ketqua/bang_kiem_chung_ai.csv` (192 chỉ số × 2 công cụ)
- [x] So sánh Gemini và Julius: mục 3–4 ở trên
- [x] Đối chiếu với dữ liệu khách sạn: mục 5, `ketqua/doi_chieu_khach_san.csv`

## Tài liệu tham khảo (trích từ mục 8 `tong-quan-de-tai.md`, APA 7)

- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- Dwivedi, Y. K., Pandey, N., Currie, W., & Micu, A. (2024). Leveraging ChatGPT and other generative artificial intelligence (AI)-based applications in the hospitality and tourism industry: Practices, challenges and research agenda. *International Journal of Contemporary Hospitality Management, 36*(1), 1–12. https://doi.org/10.1108/IJCHM-05-2023-0686
- Gadotti, A., Rocher, L., Houssiau, F., Creţu, A.-M., & de Montjoye, Y.-A. (2024). Anonymization: The imperfect science of using data while preserving privacy. *Science Advances, 10*(29), eadn7053. https://doi.org/10.1126/sciadv.adn7053
- Sop, S. A., & Kurçer, D. (2024). What if ChatGPT generates quantitative research data? A case study in tourism. *Journal of Hospitality and Tourism Technology, 15*(2), 329–343. https://doi.org/10.1108/JHTT-08-2023-0237
