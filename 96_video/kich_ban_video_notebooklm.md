# KỊCH BẢN TẠO VIDEO LỒNG TIẾNG TRÊN NOTEBOOKLM (TỐI ĐA 5 PHÚT)
**Đề tài:** Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng (*Mining Hotel Booking Data to Understand Customer Behavior*)  
**Học phần:** Công nghệ số nâng cao (CT999) — Cao học Hệ thống thông tin Khóa 33, Trường CNTT&TT, Đại học Cần Thơ  
**Giảng viên hướng dẫn:** PGS. TS. Nguyễn Thanh Hải  
**Nhóm thực hiện:** Lê Nguyễn Bảo Ngọc (M2526009) · Trần Thị Thanh Hằng (M2526004) · Nguyễn Thành An (M2526001)  
**Thời lượng mục tiêu:** **4 phút 30 giây – 5 phút 00 giây** (tối đa 5 phút, ~700 từ lời thoại)

---

## PHẦN 1: HƯỚNG DẪN TẠO VIDEO ≤ 5 PHÚT TRÊN NOTEBOOKLM (4 BƯỚC)

1. **Tạo Notebook mới** trên [NotebookLM](https://notebooklm.google.com/).
2. **Tải nguồn (Add Sources):**
   - **Chỉ tải duy nhất tệp `kich_ban_video_notebooklm.md` này** để giữ thời lượng gọn dưới 5 phút *(nếu tải kèm toàn bộ `main.pdf` dài hàng trăm trang, NotebookLM rất dễ tự kéo dài video lên 7–9 phút)*.
3. **Chọn ngôn ngữ đầu ra:** Vào **Cài đặt (Settings) → Ngôn ngữ đầu ra → Tiếng Việt**.
4. **Tạo Tổng quan video (Video Overview):**
   - Trong khung **Studio**, bấm biểu tượng **cây bút (Tùy chỉnh / Customize)** ở mục **Tổng quan video (Video Overview)**.
   - Chọn phong cách hình ảnh gọn, rõ số liệu (**Classic** hoặc **Whiteboard**).
   - Dán **Prompt tùy chỉnh** ở Phần 2 bên dưới và bấm **Tạo (Generate)**.

---

## PHẦN 2: PROMPT TÙY CHỈNH DÁN VÀO NOTEBOOKLM (CHUẨN ≤ 5 PHÚT)

```text
Hãy tạo một Video Overview lồng tiếng bằng tiếng Việt có thời lượng TỐI ĐA 5 PHÚT (lý tưởng từ 4 phút 15 giây đến 4 phút 45 giây), nhịp độ súc tích, mạch lạc, khách quan, đúng văn phong báo cáo khoa học cao học, sử dụng slide trực quan và làm nổi bật các con số chính.

Đối tượng người xem: Giảng viên và học viên cao học ngành Hệ thống thông tin, cùng nhà quản trị khách sạn.

Yêu cầu đi gọn đúng 6 phần sau (khoảng 40–60 giây mỗi phần, không giải thích dài dòng hay lặp ý):
1. Mở đầu & Đặt vấn đề (~35 giây): Phòng khách sạn là tài sản "dễ hư hỏng". Trên 119.203 lượt đặt sạch, tỷ lệ hủy là 37,07%, tương ứng 16,72 triệu EUR doanh thu phòng tiềm năng (39,15%). Giới thiệu đề tài CT999 (ĐH Cần Thơ), nhóm thực hiện (Lê Nguyễn Bảo Ngọc, Trần Thị Thanh Hằng, Nguyễn Thành An) và GVHD PGS. TS. Nguyễn Thanh Hải.
2. Dữ liệu & Kiến trúc 7 kỹ năng miễn phí (~40 giây): Kết hợp 2 nguồn độc lập — Hotel Booking Demand (119.203 lượt, Bồ Đào Nha 2015–2017) và khảo sát ẩn danh 113 người Việt (2026), chỉ đối chiếu xu hướng. Nhấn mạnh kiểm soát rò rỉ dữ liệu (loại reservation_status, assigned_room_type) và dùng 100% công cụ miễn phí (KNIME, Looker Studio, Power BI, Gemini, Julius AI) có kiểm chứng chéo bằng Python.
3. Dự đoán hủy phòng & Lý giải hiện tượng Non Refund (~60 giây): Cây quyết định KNIME 20 lá đạt Accuracy 81,2%, Precision lớp hủy 83,6%, AUC 0,839 (kiểm định độ nhạy bỏ trùng & chia thời gian AUC 0,760–0,818). Nêu nhanh 8 luật NẾU… THÌ… phủ 86,8% dữ liệu (L20 hủy 95,2%, L09 74,3%, L02 chỉ 12,0%). Lý giải ngắn gọn hiện tượng Non Refund hủy 99,4%: 92,3% là cụm >= 10 dòng giống hệt do đại lý đặt theo đoàn, không suy diễn nhân quả.
4. Hành vi khách, Mùa vụ & Giá phòng ADR (~60 giây):
   - k-Means (k=6, ARI 0,9997): C0 (21,2%) & C5 (18,6% khi bỏ Non Refund) có tỷ lệ hủy thấp nhất; hai trọng tâm rủi ro là C4 (đặt sớm/đoàn: 64,6%) và C2 (nhóm đông giá cao 188 EUR: hủy thực chất 40,2%).
   - Looker Studio (khớp Power BI & Python): Tháng 5 là đỉnh lượt đặt (5.890 lượt/năm); hiện tượng đảo chiều ADR tháng 7–8 khi Resort đạt đỉnh 207,35 EUR vượt City; kênh Direct cân bằng tốt giữa giá và tỷ lệ giữ chỗ (ADR 115,64 EUR, hủy 15,37%).
   - Hồi quy ADR (73.383 lượt ở): OLS đạt R² = 0,541 (loại phòng ~82 EUR, mùa vụ ~66 EUR, gói ăn +43 EUR), còn Random Forest phi tuyến nâng R² lên 0,648 (giảm RMSE 12,4%).
5. Khảo sát người Việt & Kiểm chứng AI (~50 giây): Khảo sát người Việt (n=81 trả lời đủ) cùng xu hướng về OTA (60,5%) và hủy do đổi kế hoạch (71,4%), nhưng khác rõ nhất là 84,0% đặt sát ngày <= 7 ngày (vs. 16,5% Bồ Đào Nha) và coi trọng ảnh thực tế (4,62/5), hủy miễn phí (4,54/5). Với Prompt 6 thành phần, Gemini & Julius AI tính đúng 100% số đếm (192/192 KN6; 96/96 & 57/57 KN7), nhưng rủi ro nằm ở diễn giải (Gemini không hiệu chỉnh kiểm định bội Holm, Julius bỏ sót 4 liên hệ mạnh).
6. Phối hợp công cụ & Chiến lược 2 tầng (~45 giây): Không có công cụ đơn lẻ nào tối ưu cho mọi khâu; mô hình phối hợp là KNIME dựng luồng, Python kiểm chứng, Looker Studio chia sẻ, Gemini tìm, Julius thẩm định. Tóm tắt 5 trụ cột quản trị doanh thu 2 tầng (gắn cờ từng lượt đặt, tách phòng đặt đoàn, giữ nhóm giá cao & Direct, định giá mùa vụ riêng, thích ứng khách Việt bằng hủy linh hoạt & ảnh thật) và nhắc rõ tương quan ≠ nhân quả, cần thử nghiệm A/B.

Ràng buộc bắt buộc:
- TUYỆT ĐỐI giữ tổng thời lượng KHÔNG VƯỢT QUÁ 5 PHÚT; trình bày cô đọng, trực diện, không mở rộng ngoài tài liệu nguồn.
- VĂN PHONG KHOA HỌC, TRUNG LẬP: TUYỆT ĐỐI KHÔNG dùng các từ khen ngợi chủ quan, cảm thán hoặc cường điệu như "xuất sắc", "tuyệt vời", "đáng kinh ngạc", "ấn tượng", "đột phá", "ngoạn mục", "hoàn hảo", "vượt trội", "đỉnh cao", "cực kỳ", "siêu", "thần kỳ". Chỉ nêu số liệu thực nghiệm và nhận định có căn cứ.
- Giữ chính xác mọi con số trong nguồn; đọc rõ các từ viết tắt (ADR là giá phòng trung bình mỗi đêm, OTA là đại lý du lịch trực tuyến, Non Refund là đặt cọc không hoàn tiền).
```

---

## PHẦN 3: KỊCH BẢN PHÂN CẢNH CHI TIẾT (~4 PHÚT 45 GIÂY · ~710 TỪ)

---

### PHÂN CẢNH 1: MỞ ĐẦU & ĐẶT VẤN ĐỀ (0:00 – 0:35)

**Gợi ý hình ảnh:**
- Slide bìa: Tên đề tài · Học phần CT999, Trường CNTT&TT, ĐH Cần Thơ · Nhóm: Lê Nguyễn Bảo Ngọc, Trần Thị Thanh Hằng, Nguyễn Thành An · GVHD: PGS. TS. Nguyễn Thanh Hải.
- 3 thẻ KPI lớn: **119.203 lượt đặt** | **37,07% bị hủy** | **16,72 triệu EUR tiềm năng bị hủy (39,15%)**.

**Lời thuyết minh (~85 từ):**
> Trong ngành lưu trú, phòng khách sạn là tài sản "dễ hư hỏng": một đêm phòng trống đồng nghĩa doanh thu đêm đó mất vĩnh viễn. Trên **119.203 lượt đặt phòng thực tế**, chúng tôi ghi nhận tỷ lệ hủy lên tới **37,07%**, gắn với **16,72 triệu Euro** doanh thu phòng tiềm năng — chiếm gần **40%** tổng giá trị ước tính.
>
> Từ bài toán đó, nhóm học viên Cao học Hệ thống thông tin, Đại học Cần Thơ — gồm Lê Nguyễn Bảo Ngọc, Trần Thị Thanh Hằng và Nguyễn Thành An, dưới sự hướng dẫn của Phó giáo sư, Tiến sĩ Nguyễn Thanh Hải — thực hiện đề tài **"Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng"**.

---

### PHÂN CẢNH 2: DỮ LIỆU, CHỐNG RÒ RỈ & KIẾN TRÚC 7 KỸ NĂNG MIỄN PHÍ (0:35 – 1:15)

**Gợi ý hình ảnh:**
- Sơ đồ 2 nguồn độc lập (mũi tên nét đứt "Chỉ đối chiếu xu hướng"):
  - *Hotel Booking Demand* (Bồ Đào Nha, 2015–2017, CC BY 4.0): 119.390 → **119.203 lượt sạch, 35 cột**.
  - *Khảo sát ẩn danh người Việt* (Google Forms, 12/2026): **113 phản hồi** (81 người đã đặt phòng).
- Cảnh báo chống rò rỉ dữ liệu: gạch bỏ `reservation_status`, `assigned_room_type` (đổi phòng chỉ hủy **5,41%** vs. **41,56%**).
- Bộ công cụ miễn phí + kiểm chứng: **KNIME ↔ Python** · **Looker Studio ↔ Power BI & Python** · **Gemini ↔ Julius AI & Python**.

**Lời thuyết minh (~100 từ):**
> Nghiên cứu kết hợp hai nguồn độc lập: bộ dữ liệu mở *Hotel Booking Demand* của hai khách sạn tại Bồ Đào Nha giai đoạn 2015–2017 sau 10 bước tiền xử lý còn **119.203 lượt sạch**, và khảo sát ẩn danh **113 người Việt** năm 2026 để đối chiếu xu hướng hiện hành mà không ghép chung bảng.
>
> Nhóm kiểm soát chặt **rò rỉ dữ liệu**, loại bỏ các biến hậu kiểm như trạng thái cuối hay loại phòng được giao — nơi nhóm đổi phòng chỉ hủy **5,41%** so với **41,56%** ở nhóm còn lại. Toàn bộ **7 kỹ năng** đều chạy trên công cụ miễn phí — KNIME, Looker Studio, Power BI Desktop, Gemini, Julius AI — và kiểm chứng độc lập bằng **Python**.

---

### PHÂN CẢNH 3: DỰ ĐOÁN HỦY PHÒNG & GIẢI MÃ NGHỊCH LÝ NON REFUND (1:15 – 2:15)

**Gợi ý hình ảnh:**
- Chỉ số Cây quyết định KNIME 20 lá: **Accuracy 81,2%** · **Precision 83,6%** · **Recall 61,4%** · **AUC 0,839** · Độ nhạy khử trùng & chia thời gian: **AUC 0,760–0,818**.
- Các luật NẾU… THÌ… nổi bật (8 luật phủ **86,8%**):
  - Cờ đỏ: **L20** (từng hủy + đặt ≥ 14 ngày → **95,2%**), **L09** (Online TA + ≥ 131 ngày + 0 yêu cầu ĐB → **74,3%**).
  - Cờ xanh: **L02** (đặt ≤ 13 ngày → **12,0%**).
- Hộp "GIẢI MÃ NGHỊCH LÝ": **Non Refund hủy 99,4%** → **92,3%** là cụm ≥ 10 dòng giống hệt (đại lý đặt đoàn). Bỏ NR: nhóm > 365 ngày giảm hủy từ **67,7%** → **20,6%**.

**Lời thuyết minh (~145 từ):**
> Ở Kỹ năng 1 và 4, Cây quyết định 20 lá trên KNIME đạt **Accuracy 81,2%**, **Precision lớp hủy 83,6%** và **ROC-AUC 0,839**, tương đồng với kết quả đối chiếu bằng Python. Khi kiểm định độ nhạy bằng cách loại bản ghi trùng và chia theo thời gian 2015–2016 sang 2017, AUC vẫn duy trì ở mức **0,760 đến 0,818**.
>
> **Tám luật NẾU… THÌ… trọng yếu** phủ **86,8%** dữ liệu huấn luyện cho thấy ba yếu tố liên hệ mạnh nhất là loại đặt cọc, thời gian đặt trước và lịch sử hủy. Khách từng hủy mà đặt trước từ 14 ngày có tỷ lệ hủy **95,2%**; khách Online TA không có yêu cầu đặc biệt hủy tới **74,3%**; còn khách đặt sát ngày trong 13 ngày chỉ hủy **12%**.
>
> Về hiện tượng **"đặt cọc không hoàn tiền Non Refund hủy tới 99,4%"**, phân tích hồ sơ cho thấy đây không phải khách lẻ chấp nhận mất cọc: **92,3%** là các cụm từ 10 dòng giống hệt do đại lý giữ chỗ theo đoàn rồi trả lại hàng loạt. Khi loại nhóm này ra, tỷ lệ hủy ở nhóm đặt trên 1 năm giảm từ **67,7%** xuống còn **20,6%**.

---

### PHÂN CẢNH 4: HÀNH VI KHÁCH, MÙA VỤ & MÔ HÌNH GIÁ PHÒNG ADR (2:15 – 3:20)

**Gợi ý hình ảnh:**
- **k-Means ($k=6$, 117.393 lượt, ARI 0,9997):** Biểu đồ 6 cụm gồm **C0** (nhiều yêu cầu ĐB: hủy **21,2%**), **C5** (công tác, 10,3% quay lại: hủy bỏ NR **18,6%**), so với **C4** (đặt đoàn sớm 294 ngày: **64,6%**) và **C2** (nhóm đông giá cao **188 EUR**: hủy thực chất **40,2%**).
- **Dashboard Looker Studio (khớp Power BI & Python):** Đỉnh lượt đặt **tháng 5** (5.890 lượt/năm); **đảo chiều ADR tháng 7–8** khi Resort đạt đỉnh **207,35 EUR** vượt City Hotel; kênh **Direct** có ADR **115,64 EUR**, tỷ lệ hủy **15,37%**.
- **Hồi quy ADR (73.383 lượt ở):** OLS ($R^2 = 0{,}541$: loại phòng ~82 EUR ≈ mùa vụ ~66 EUR > gói ăn +43 EUR) vs. **Random Forest** ($R^2 = 0{,}648$, giảm RMSE **12,4%**).

**Lời thuyết minh (~155 từ):**
> Chuyển sang Kỹ năng 2, thuật toán **k-Means** phân tách hơn 117 nghìn lượt đặt có giá dương thành **6 nhóm hồ sơ hành vi** có độ ổn định cao giữa các lần khởi tạo. Trong khi nhóm nhiều yêu cầu đặc biệt **C0** và khách đi một mình **C5** có tỷ lệ hủy thấp, hai trọng tâm rủi ro chính là **C4** — nhóm đặt rất sớm theo đoàn, hủy **64,6%** — và **C2** — gia đình chi trả cao nhất ở mức **188 Euro mỗi đêm** nhưng vẫn hủy thực chất **40,2%**, tạo mức thất thu ước tính lớn nhất trên mỗi lượt hủy.
>
> Trên **Dashboard Looker Studio** đối chiếu khớp 100% với Power BI, sau khi chuẩn hóa chuỗi 26 tháng, **tháng 5** là đỉnh lượt đặt bình quân. Một quy luật đáng chú ý là **hiện tượng đảo chiều giá phòng**: suốt 10 tháng City Hotel có giá cao hơn, nhưng vào **tháng 7 và tháng 8**, Resort vượt lên và đạt đỉnh **207 Euro mỗi đêm**. Đồng thời, kênh đặt trực tiếp **Direct** đạt mức giá gần tương đương đại lý trực tuyến nhưng tỷ lệ hủy chỉ **15,37%**.
>
> Ở Kỹ năng 5, **Hồi quy tuyến tính** giải thích **54,1%** biến động giá phòng — lớn nhất là loại phòng chênh khoảng **82 Euro** và mùa vụ **66 Euro** — còn **Random Forest** nắm bắt được quan hệ phi tuyến mùa vụ, nâng R-bình phương lên **0,648** và giảm sai số RMSE **12,4%**.

---

### PHÂN CẢNH 5: KHẢO SÁT NGƯỜI VIỆT & KIỂM CHỨNG ĐỘ TIN CẬY CỦA AI (3:20 – 4:10)

**Gợi ý hình ảnh:**
- Đối chiếu Việt Nam ($n=81$) vs. Bồ Đào Nha ($n=119.203$):
  - Đặt sát ngày ≤ 7 ngày: **84,0%** vs. **16,5%**.
  - Kênh đặt VN: OTA **60,5%**, gọi điện/nhắn tin **53,1%**.
  - Likert (thang 5): **Hình ảnh thực tế 4,62** · **Hủy miễn phí 4,54** · **Thái độ AI 3,80–3,94**.
  - Hủy/đổi lịch: **51,9%**, chủ yếu đổi kế hoạch (**71,4%**).
- Kiểm chứng AI (Prompt 6 thành phần):
  - **Đếm số chính xác 100%:** 192/192 (KN6); Gemini 96/96 & Julius 57/57 (KN7).
  - **Rủi ro diễn giải:** Gemini không hiệu chỉnh Holm; Julius bỏ sót 4 mối liên hệ mạnh.

**Lời thuyết minh (~120 từ):**
> Mở rộng sang Kỹ năng 6, khảo sát **81 người Việt đã đặt phòng** — phần lớn từ 18 đến 34 tuổi — cho thấy điểm tương đồng là ứng dụng OTA vẫn dẫn đầu ở mức **60,5%** và hủy phòng chủ yếu do đổi kế hoạch (**71,4%**). Khác biệt lớn nhất là **84% người tham gia trong mẫu đặt trước tối đa 7 ngày**, so với chỉ **16,5%** ở Bồ Đào Nha, và hơn một nửa vẫn gọi điện hoặc nhắn tin trực tiếp. Hai yếu tố được đánh giá cao là **hình ảnh thực tế** (4,62/5) và **chính sách hủy miễn phí** (4,54/5).
>
> Khi chạy **Gemini** và **Julius AI** bằng **Prompt 6 thành phần** trên Kỹ năng 6 và 7, cả hai đều **tính đúng 100% số liệu** nhờ thực thi mã Python. Rủi ro thực sự nằm ở phần **diễn giải**: Gemini tìm được nhiều mối liên hệ hơn nhưng không hiệu chỉnh kiểm định bội Holm ở mẫu nhỏ, còn Julius thận trọng hơn về thống kê nhưng bỏ sót 4 mối liên hệ mạnh.

---

### PHÂN CẢNH 6: PHỐI HỢP CÔNG CỤ, CHIẾN LƯỢC 2 TẦNG & KẾT LUẬN (4:10 – 4:50)

**Gợi ý hình ảnh:**
- Phương án phối hợp công cụ miễn phí: **KNIME** (dựng luồng) → **Python** (kiểm chứng) → **Looker Studio** (trình bày) → **Gemini** (tìm) + **Julius AI** (thẩm định).
- **5 trụ cột quản trị doanh thu 2 tầng:**
  1. Gắn cờ đỏ từng lượt đặt (L20, L09, L08) trên PMS; giữ bán thoáng khách sát ngày (L02).
  2. Tách hợp đồng đặt đoàn (C4) với ngày chốt danh sách 30–60 ngày.
  3. Giữ chân nhóm giá cao (C2) & khuyến khích kênh Direct.
  4. Định giá mùa vụ riêng: Resort điều chỉnh giá tháng 7–8, gói dài ngày mùa Đông; City chăm khách công tác (C5).
  5. Thích ứng khách Việt: hủy linh hoạt ngắn hạn, minh bạch biểu phí & ảnh thật, chuẩn hóa kênh nhắn tin.
- Lưu ý cuối: *Tương quan ≠ Nhân quả — cần thử nghiệm thí điểm A/B*. Slide cảm ơn nhóm tác giả ĐH Cần Thơ.

**Lời thuyết minh (~105 từ):**
> Từ thực nghiệm, nhóm nhận thấy không có công cụ đơn lẻ nào tối ưu cho mọi khâu. Phương án phối hợp phù hợp là dùng **KNIME** dựng luồng trực quan, **Python** kiểm chứng độc lập, **Looker Studio** chia sẻ bảng điều khiển, **Gemini để tìm** và **Julius AI để thẩm định**.
>
> Về quản trị doanh thu, khách sạn có thể áp dụng **mô hình hai tầng gồm 5 trụ cột**: gắn cờ rủi ro cho từng lượt đặt; tách riêng hợp đồng đặt đoàn theo ngày chốt danh sách; giữ chân nhóm giá cao C2 và khuyến khích kênh trực tiếp Direct; định giá mùa vụ riêng cho City và Resort; đồng thời thích ứng khách nội địa Việt Nam bằng chính sách hủy linh hoạt khung ngắn và thông tin minh bạch.
>
> Mọi đề xuất đều xuất phát từ tương quan lịch sử và cần thử nghiệm A/B thực tế trước khi triển khai rộng rãi. Cảm ơn thầy và các bạn đã theo dõi!

---

## PHẦN 4: BẢNG TRA CỨU SỐ LIỆU CHUẨN (CHỐNG SAI LỆCH CHO NOTEBOOKLM)

| Hạng mục | Chỉ số chính xác từ báo cáo |
|---|---|
| Dữ liệu khách sạn | 119.390 gốc → **119.203 lượt sạch**, 35 cột (17,3 MB), 26 tháng (07/2015–08/2017) |
| Tỷ lệ hủy & Doanh thu | Hủy **37,07%** (City **41,78%**, Resort **27,77%**) · Ở **25,99 tr. EUR** · Hủy tiềm năng **16,72 tr. EUR (39,15%)** |
| Phân loại & Luật (KN1, KN4) | DT 20 lá: Acc **81,2%**, Prec **83,6%**, Rec **61,4%**, AUC **0,839** (độ nhạy **0,760–0,818**) · 8 luật phủ **86,8%** · NR hủy **99,4%** (92,3% cụm ≥ 10 dòng) · L20 **95,2%** · L02 **12,0%** |
| Gom nhóm (KN2) | 117.393 lượt, **$k = 6$**, Sil **0,260**, ARI **0,9997** · C0 **21,2%**, C1 **35,1%**, C2 **40,5%** (bỏ NR **40,2%**, ADR 188 EUR), C3 **34,5%**, C4 **64,6%** (bỏ NR **40,1%**), C5 **28,7%** (bỏ NR **18,6%**) |
| Dashboard & Hồi quy (KN3, KN5) | Đỉnh lượt đặt **tháng 5** (5.890/năm) · Resort T8/2017 đỉnh **207,35 EUR** · Direct ADR **115,64 EUR**, hủy **15,37%** · 73.383 lượt: OLS $R^2 = \mathbf{0{,}541}$ (RMSE 31,83) vs. RF $R^2 = \mathbf{0{,}648}$ (RMSE 27,87, giảm 12,4%) |
| Khảo sát & AI (KN6, KN7) | **$N=113$** (**81** trả lời đủ) · **84,0%** đặt ≤ 7 ngày (vs. 16,5%) · OTA **60,5%**, gọi/nhắn tin **53,1%** · Ảnh thật **4,62/5**, hủy miễn phí **4,54/5** · AI đúng **192/192** (KN6); **96/96** & **57/57** (KN7) · Mạnh nhất: `deposit_type` ($V = 0{,}477$) |
