# Kỹ năng 7 – Tìm mối liên hệ (Gemini, Julius AI): nhận xét

Dùng cho mục 3.5.6 (phương pháp) và mục 4.8 (kết quả) của báo cáo. Số trong file này lấy từ `ketqua/bang_moi_lien_he.csv` (do `python/kiem_chung_ai.py` tính), `ketqua/so_tu_tinh_khach_san.csv` và `ketqua/so_tu_tinh_khao_sat.csv` (do `python/tinh_moi_lien_he.py` tính). Những câu đánh dấu *(suy luận)* là diễn giải, không phải số tính trực tiếp.

## 1. Cách làm (cho mục 3.5.6)

| Bước | Dữ liệu khách sạn | Dữ liệu khảo sát |
|---|---|---|
| File tải lên AI | `ketqua/mau_khach_san_30000.csv`: 30.000 dòng chọn ngẫu nhiên không lặp (seed = 42) từ 119.203 dòng đã làm sạch; 4,4 MB (`python/tao_mau.py`) | `../06_khaosat/ketqua/phan_hoi_an_danh.csv`: 113 phản hồi ẩn danh; phân tích 81 người đã đặt phòng trong 12 tháng |
| Prompt | `prompts/P1_moi_lien_he_khach_san.txt`: AI tự tìm 8–10 mối liên hệ, ưu tiên hủy phòng và giá | `prompts/P2_moi_lien_he_khao_sat.txt`: 5 cặp cho trước + 2–3 cặp AI tự tìm |
| Công cụ | Gemini (mô hình "Neon", gói Education) và Julius AI (Julius 1.5 Lite, Free plan); mỗi công cụ một cuộc trò chuyện mới, cùng file, cùng prompt | như cột bên; Gemini chọn mức suy luận "Neon High" |
| Kiểm chứng | Tính lại bằng Python (pandas, SciPy) trên đúng file đã tải lên; so từng con số AI đưa ra | như cột bên |

Lý do lấy mẫu: file đầy đủ 17 MB có thể vượt giới hạn tải lên của bản miễn phí, và hai công cụ cần chạy trên cùng một file. Mẫu đại diện tốt cho file đầy đủ (cột `day_du` trong `so_tu_tinh_khach_san.csv`). Tỷ lệ hủy chung là 37,50% so với 37,07%. Mọi hệ số (V, r, ρ) lệch dưới 0,01. Tỷ lệ hủy theo nhóm lệch dưới 1 điểm phần trăm, trừ các nhóm nhỏ: Aviation (67 lượt) 32,84% so với 22,13%; Refundable (40 lượt) 27,50% so với 22,22%; lead_time > 365 ngày (773 lượt) 64,68% so với 67,65%; Groups 60,09% so với 61,11%.

Quy tắc so khớp: làm tròn số tự tính tới số chữ số AI ghi, chấp nhận lệch 1 đơn vị ở chữ số cuối. Với p-value ước lượng bằng hoán vị, chấp nhận sai số Monte Carlo (ghi trong script). Số của AI được chép nguyên văn từ `ketqua/tra_loi_*.md`; script tự kiểm tra lại rằng mỗi số đều có trong file trả lời tương ứng.

## 2. Mối liên hệ trong dữ liệu khách sạn (n = 30.000)

Gộp các mối liên hệ hai công cụ tìm được (G = Gemini, J = Julius). Mọi p-value ở bảng này < 10⁻²⁰.

| # | Mối liên hệ | Số liệu chính (đã kiểm chứng) | Độ mạnh | G | J |
|---|---|---|---|:-:|:-:|
| 1 | `deposit_type` × hủy | Non Refund hủy 99,48% (n = 3.650); No Deposit 28,91%; Refundable 27,50% (n = 40) | V = 0,477 | ✓ | ✓ |
| 2 | `country` (PRT) × hủy | PRT 57,07% so với nước ngoài 24,13% | V = 0,334 | ✓ | – |
| 3 | `lead_time` × hủy | 9,99% (0–7 ngày) tăng dần lên 64,68% (> 365 ngày, n = 773) | V = 0,317; r = 0,289 | ✓ | ✓ |
| 4 | `previous_cancellations` × hủy | từng hủy ≥ 1 lần: 92,17% (n = 1.597) so với 34,42% | V = 0,268 | ✓ | – |
| 5 | `total_of_special_requests` × hủy | 0 yêu cầu 48,22%; 1: 22,29%; 2: 22,69%; ≥ 3: 16,44% | V = 0,267 | ✓ | ✓ |
| 6 | `market_segment` × hủy | Groups 60,09%; Direct 14,42% | V = 0,261 | ✓ | ✓ |
| 7 | đổi loại phòng × hủy (**rò rỉ**) | đổi phòng 6,11% (n = 3.745) so với giữ phòng 41,97% | V = 0,245 | ✓ | ✓ |
| 8 | `hotel` × hủy | City 42,45% so với Resort 27,75% | V = 0,144 | – | ✓ |
| 9 | `is_repeated_guest` × hủy | khách quay lại 15,08% so với 38,22% | V = 0,083 | – | ✓ |
| 10 | `adr` × hủy | ADR TB 105,48 (hủy) so với 99,93 EUR | r = 0,056 (rất yếu) | – | ✓ |
| 11 | mùa/tháng × `adr`, Resort | trung vị hè 154,00 so với đông 50,00 EUR; TB tháng 8 185,43 so với tháng 11 48,87 EUR | H = 4.619,28; ε² theo tháng = 0,554 | ✓ | ✓ |
| 12 | mùa/tháng × `adr`, City | trung vị hè 112,50 so với đông 80,00 EUR; tháng cao nhất là tháng 5 (121,24 EUR) | H = 1.704,43; ε² theo tháng = 0,141 | ✓ | ✓ |
| 13 | `total_guests` × `adr` | 1 khách 82,23 → ≥ 4 khách 186,47 EUR; có trẻ em 157,75 EUR | r = 0,376; ρ = 0,354 | ✓ | – |
| 14 | `market_segment` × `adr` | Online TA 117,03 so với Corporate 69,82 EUR | H = 5.018,13; ε² = 0,167 | ✓ | – |

Kiểm tra biến gây nhiễu do Gemini đề xuất (đã tính lại, đúng):
- Non Refund tập trung ở nhóm Groups (62,25% lượt Non Refund) và khách PRT (97,18%). Sau khi bỏ các lượt Non Refund: tỷ lệ hủy của PRT giảm từ 57,07% còn 39,53%; của Groups từ 60,09% còn 27,51%; của nhóm từng hủy từ 92,17% còn 81,62%; Spearman giữa `lead_time` và hủy giảm từ 0,316 còn 0,202.
- *(Suy luận)* Một phần lớn mối liên hệ 2, 4 và 6 đi qua nhóm Non Refund. Tỷ lệ hủy 99,48% của Non Refund trái với trực giác (không hoàn tiền mà vẫn hủy gần hết), nên có thể do cách hệ thống ghi nhận các lượt đặt theo đoàn, không phải hành vi của khách lẻ. Hai công cụ đều đã cảnh báo điểm này. Cần thận trọng khi đưa `deposit_type` vào cây quyết định (Kỹ năng 1, 4).

Rò rỉ dữ liệu: `assigned_room_type` (qua biến đổi phòng), `required_car_parking_spaces` và `booking_changes` được cập nhật đến lúc nhận phòng hoặc lúc hủy. Lượt cần chỗ đỗ xe có tỷ lệ hủy 0,00% (n = 1.847). Lượt có sửa đặt phòng hủy 15,46%, so với 41,39% ở lượt không sửa. Cả hai công cụ đều nhận ra rò rỉ ở biến đổi phòng; Gemini nêu thêm hai biến còn lại.

## 3. Mối liên hệ trong khảo sát (n = 81)

| Cặp | Kiểm định (p thô) | Độ mạnh | Kết luận |
|---|---|---|---|
| c01 nhóm tuổi × từng hủy | Fisher–Freeman–Halton 4×2, p ≈ 0,66 | V = 0,151 | không đủ bằng chứng |
| c05 từng kênh × từng hủy | Fisher 2×2; nhỏ nhất là kênh gọi điện/nhắn tin, p = 0,0752 | OR = 0,42 | không đủ bằng chứng |
| c04 đặt trước × từng hủy | FFH 5×2, p ≈ 0,74 | V = 0,159 | không đủ bằng chứng |
| c10 chính sách hủy, c09 × từng hủy | Mann-Whitney, p = 0,355 và 0,986 | r_rb = −0,112 và −0,002 | không đủ bằng chứng |
| c03 số lần đặt × c12 sẵn sàng dùng AI | Spearman, p = 0,755 | ρ = 0,035 | không đủ bằng chứng |
| *khám phá:* c12 × c13 (G, J) | Spearman, p < 0,0001 | ρ = 0,683 | **có**, vẫn có ý nghĩa sau hiệu chỉnh Holm |
| *khám phá:* c09 × c10 chính sách hủy (J) | Spearman, p = 0,00066 | ρ = 0,367 | **có**, Holm p = 0,008 |
| *khám phá:* nhóm tuổi × c12 (G) | Spearman, p = 0,0014; c12 TB 3,45 / 3,92 / 4,42 (18–24 / 25–34 / 35+) | ρ = 0,350 | có, Holm p ≈ 0,017 (họ 13 phép thử của Gemini) |
| *khám phá:* c03 × từng hủy (G) | Chi-square, p = 0,0077; từng hủy 18/48, 16/22, 8/11 | V = 0,346 | p thô < 0,05 nhưng **mất ý nghĩa sau Holm** (≈ 0,085) |
| *khám phá:* c02 nghề nghiệp × từng hủy (G) | FFH, p ≈ 0,017; 8/8 người kinh doanh tự do từng hủy | – | chỉ có 8 người; không kiểm định lại có hiệu chỉnh |
| *khám phá:* c06 loại chuyến đi × từng hủy (J) | FFH, p ≈ 0,40 | V = 0,192 | không đủ bằng chứng |

Hai công cụ cùng kết luận: **không cặp nào trong 5 cặp đặt trước có bằng chứng về mối liên hệ**. Đây là kết quả hợp lý với n = 81 (cỡ mẫu nhỏ, chỉ phát hiện được liên hệ mạnh). *(Suy luận)* Hai cặp khám phá vững nhất (c12 × c13, c09 × c10) là các câu cùng chủ đề đặt cạnh nhau trong Form, nên tương quan một phần có thể do cách trả lời theo thói quen; 8 người chọn mức 5 ở mọi câu Likert (mục 6, nhận xét Kỹ năng 6) cũng làm tăng hệ số này.

## 4. Kiểm chứng kết quả AI (`ketqua/bang_moi_lien_he.csv`)

| | Gemini | Julius AI |
|---|---:|---:|
| Khách sạn: số AI đưa ra, đã đối chiếu | **67/67 đúng** | **36/36 đúng** |
| Khảo sát | **29/29 đúng** | **21/21 đúng** |
| Tổng | **96/96** | **57/57** |
| Số mối liên hệ khách sạn | 10 | 10 |
| Có kiểm tra biến gây nhiễu bằng số liệu | có (bỏ Non Refund, tách theo khách sạn) | không, chỉ nêu bằng lời |
| Có hiệu chỉnh kiểm định bội | không | có (Holm, 13 phép thử) |

Cột "không nêu" trong file CSV là chỉ số mà công cụ đó không đưa ra. Không có số nào bị sai, nên **không phát hiện bịa số**: cả hai công cụ đều viết và chạy code Python trên file. Ba khác biệt nhỏ ban đầu đều do cách tính khác nhau, không phải do AI sai:
- **p-value Chi-square bảng 2×2:** SciPy mặc định hiệu chỉnh Yates; Julius dùng Pearson không hiệu chỉnh. Script so theo cách Julius đã ghi.
- **ε² của Kruskal-Wallis:** Gemini dùng (H − k + 1)/(n − k), không phải H/(n − 1). Hai công thức lệch khoảng 0,0005.
- **p kiểm định chính xác cho bảng lớn hơn 2×2:** phải xếp hạng theo xác suất của bảng (Fisher–Freeman–Halton), không theo χ². Sau khi sửa, p Monte Carlo khớp với cả hai công cụ.

## 5. Độ tin cậy của AI

| Loại lỗi (theo mục 4, Kỹ năng 7) | Gemini | Julius AI |
|---|---|---|
| Bịa số | không (96/96 đúng) | không (57/57 đúng) |
| Nhầm tương quan với nhân quả | không; mỗi mối liên hệ có mục "lưu ý nhân quả" và in đậm phần suy luận | không; nhấn mạnh "trong mẫu", "không chứng minh" |
| Rò rỉ dữ liệu | nhận ra 3 biến (đổi phòng, chỗ đỗ xe, sửa đặt phòng) | nhận ra 1 biến (đổi phòng) |
| Bỏ sót | không xét `hotel` × hủy và `is_repeated_guest`; nhưng đã có các mối liên hệ mạnh hơn | bỏ sót 4 mối liên hệ mạnh: PRT (V = 0,334), từng hủy (V = 0,268), `total_guests` × `adr` (r = 0,376), phân khúc × `adr`; trong khi lại chọn 2 mối liên hệ yếu (`adr` × hủy, r = 0,056; khách quay lại, V = 0,083) |
| Kiểm định bội, "câu cá p-value" | **lỗi diễn giải:** thử 13 cặp ở khảo sát nhưng không hiệu chỉnh; xếp c03 × từng hủy là "có ý nghĩa, chắc chắn cao" dù p Holm ≈ 0,085; nêu 8/8 người kinh doanh tự do như một phát hiện dù n = 8 | dùng Holm, báo cả p thô và p hiệu chỉnh, nói rõ "không đủ bằng chứng ≠ không có liên hệ" |
| Mức chắc chắn | có ghi, đôi khi quá cao với mẫu nhỏ | có ghi, tách "chắc chắn về mô tả" với "chắc chắn về nguyên nhân" |

Nhận xét chung: với dữ liệu đã làm sạch và prompt ghi rõ cột, cách chia nhóm và yêu cầu "chỉ dùng số tính từ file", **số liệu của AI đáng tin**. Rủi ro chính nằm ở **chọn mối liên hệ nào để báo cáo và diễn giải mức chắc chắn**: Gemini dễ kết luận quá mức ở mẫu nhỏ, còn Julius bỏ qua một số mối liên hệ quan trọng. Vì vậy vẫn phải kiểm chứng đầu ra của AI tạo sinh trước khi dùng trong nghiên cứu du lịch – khách sạn (Dwivedi et al., 2024; Sop & Kurçer, 2024).

## 6. So sánh công cụ (cho mục 3.4 và 4.9 báo cáo)

| Tiêu chí | Gemini ("Neon", gói Education qua email sinh viên) | Julius AI (Julius 1.5 Lite, Free plan) |
|---|---|---|
| 1. Chính xác, tái lập | 96/96 số đúng; code Python nằm trong câu trả lời | 57/57 số đúng; có code |
| 2. Thời gian, công sức | Dán prompt kèm file bình thường; câu trả lời rất dài (831 và 1.204 dòng, gồm cả code) nên mất công đọc. Thời gian chạy: khoảng 4 phút (khách sạn) và 10 phút (khảo sát, mức "High") | Prompt dài bị chuyển thành `paste.txt` nhưng vẫn chạy (`hinh/03_julius_hoi_thoai.png`); câu trả lời gọn (68 và 119 dòng). Thời gian chạy: khoảng 1 phút (khách sạn) và 2 phút (khảo sát) |
| 3. Phát hiện, giải thích | Rộng hơn: kiểm tra biến gây nhiễu bằng số liệu, nhận ra 3 biến rò rỉ; nhưng không hiệu chỉnh kiểm định bội | Thận trọng hơn về thống kê (Holm, p hoán vị); nhưng ít mối liên hệ mạnh hơn và không định lượng biến gây nhiễu |
| 4. Biểu đồ | 4 ảnh (heatmap Spearman, tỷ lệ hủy theo nhóm, ADR theo tháng tách theo khách sạn) + 3 ảnh khảo sát | 4 ảnh (heatmap, tỷ lệ hủy, ADR theo mùa) + 2 ảnh khảo sát |
| 5. Chi phí | Không trả phí (gói Education; khác bản miễn phí cá nhân) | Free plan, giới hạn lượt dùng |
| 6. Bảo mật khi tải lên | Tải lên đám mây Google | Tải lên máy chủ Julius |

Dữ liệu khách sạn không có thông tin cá nhân (Antonio et al., 2019). Dữ liệu khảo sát đã ẩn danh trước khi tải lên. Tuy vậy, ẩn danh không bảo đảm tuyệt đối (Gadotti et al., 2024).

**Lựa chọn:** dùng Gemini để **tìm** mối liên hệ, vì phát hiện được nhiều hơn và tự kiểm tra biến gây nhiễu. Dùng Julius để **thẩm định** kết luận ở mẫu nhỏ, vì có hiệu chỉnh kiểm định bội. Mọi con số vẫn phải tính lại bằng script trước khi đưa vào báo cáo.

## 7. Hạn chế

- Phân tích trên mẫu 30.000 dòng, không phải toàn bộ 119.203 dòng; độ lệch so với file đầy đủ nhỏ (mục 1), trừ các nhóm ít lượt như Aviation (67 lượt, lệch 10,7 điểm phần trăm) và Refundable (40 lượt).
- Dữ liệu khách sạn là dữ liệu quan sát từ 2 khách sạn, giai đoạn 2015–2017, trước đại dịch (Silvestre et al., 2026). Mối liên hệ tìm được không suy rộng cho khách sạn khác và không chứng minh nhân quả.
- Với n = 30.000, gần như mọi chênh lệch đều có p rất nhỏ; nên đọc độ mạnh (V, r, ε²) thay vì p-value.
- Khảo sát chỉ có n = 81, mẫu thuận tiện; các cặp "khám phá" được chọn sau khi xem dữ liệu nên chỉ là giả thuyết cần kiểm chứng ở mẫu khác.
- Thời gian chạy tính từ giờ gửi prompt đến giờ AI trả lời xong, xem lại trong lịch sử trò chuyện; giờ chỉ ghi đến phút nên sai số khoảng ±1 phút.
- Mỗi công cụ chỉ chạy một lần; câu trả lời của AI có thể khác nếu chạy lại.
- Gemini dùng gói Education (khảo sát còn ở mức suy luận "High"), không cùng điều kiện với Julius Free plan.

## 8. Checklist đầu ra bắt buộc (mục 4, Kỹ năng 7)

- [x] Prompt: `prompts/P1_moi_lien_he_khach_san.txt`, `prompts/P2_moi_lien_he_khao_sat.txt`
- [x] Ảnh kết quả AI (≥ 4 ảnh), có heatmap: `hinh/02_gemini_01..04`, `hinh/03_julius_01..04` (khách sạn); `hinh/04_gemini_01..03`, `hinh/05_julius_01..02` (khảo sát); ảnh hội thoại `hinh/0x_*_hoi_thoai.png`
- [x] `ketqua/bang_moi_lien_he.csv`: mối liên hệ, chỉ số, số Gemini, số Julius, số kiểm chứng, đúng/sai
- [x] So sánh Gemini và Julius: mục 4–6
- [x] `nhan-xet.md`: file này

## Tài liệu tham khảo (trích từ mục 8 `tong-quan-de-tai.md`, APA 7)

- Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- Dwivedi, Y. K., Pandey, N., Currie, W., & Micu, A. (2024). Leveraging ChatGPT and other generative artificial intelligence (AI)-based applications in the hospitality and tourism industry: Practices, challenges and research agenda. *International Journal of Contemporary Hospitality Management, 36*(1), 1–12. https://doi.org/10.1108/IJCHM-05-2023-0686
- Gadotti, A., Rocher, L., Houssiau, F., Creţu, A.-M., & de Montjoye, Y.-A. (2024). Anonymization: The imperfect science of using data while preserving privacy. *Science Advances, 10*(29), eadn7053. https://doi.org/10.1126/sciadv.adn7053
- Silvestre, P., Antonio, N., & Carrasco, P. (2026). Navigating uncertainty: Enhancing hotel cancellation predictions with adaptive machine learning. *Information Technology & Tourism, 28*, Article 9. https://doi.org/10.1007/s40558-025-00349-9
- Sop, S. A., & Kurçer, D. (2024). What if ChatGPT generates quantitative research data? A case study in tourism. *Journal of Hospitality and Tourism Technology, 15*(2), 329–343. https://doi.org/10.1108/JHTT-08-2023-0237
