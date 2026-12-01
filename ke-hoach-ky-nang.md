# Kế hoạch 7 kỹ năng – Bài tập nhóm cuối kỳ CT999

Đề tài: **Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng**
Lĩnh vực: Du lịch – khách sạn thông minh (D, tự chọn)
Cập nhật: 01/12/2026

**Đã chốt (01/12/2026):** giữ bộ dữ liệu *Hotel Booking Demand* (Antonio, de Almeida và Nunes, 2019; CC BY 4.0). Danh mục tài liệu tham khảo giữ như `report/baocao_tiendo/TaiLieuThamKhao_LuocKhao.md` (19 nguồn, 94,7% trong 5 năm).

## Dữ liệu dùng chung

- File: `data/hotel_bookings_clean.csv` (119.203 dòng, 35 cột, 17,3 MB). Mô tả cột: `_bk/mo_ta_cot.md`. Các bước làm sạch: `_bk/ghi-chu-tien-xu-ly.md`, script `_bk/tien_xu_ly.py` (cần nộp kèm vì giảng viên yêu cầu mô tả mã nguồn và cách xử lý dữ liệu).
- Đã loại: `reservation_status`, `reservation_status_date` (rò rỉ nhãn), `company` (thiếu 94%), 187 dòng lỗi.
- Cột tạo thêm: `arrival_date`, `arrival_month_num`, `season`, `total_nights`, `total_guests`, `revenue_est`.
- Kỹ năng 6 không dùng file này: nhóm tự thu bằng Google Form ẩn danh.

## Tổng quan

| # | Kỹ năng | Loại bài toán | Công cụ | Câu hỏi trả lời | Thư mục kết quả | Phụ trách |
|---|---|---|---|---|---|---|
| 1 | Phân loại | Phân loại có giám sát | KNIME (Decision Tree) | Ai có nguy cơ hủy phòng? | `01_phanloai/` | Ngọc |
| 2 | Gom nhóm | Học không giám sát | KNIME (k-Means) | Khách hàng chia thành những nhóm nào? | `02_gomnhom/` | Hằng |
| 3 | Dashboard xu hướng | Trực quan hóa | Looker Studio (Scorecard, Line chart) | Giá phòng và nhu cầu đổi thế nào theo mùa? | `03_dashboard/` | Hằng |
| 4 | Diễn giải luật cây | Diễn giải mô hình | KNIME (đọc cây của kỹ năng 1) | Vì sao khách hủy? | `04_dien_giai_luat/` | Chưa phân công |
| 5 | Hồi quy | Hồi quy | KNIME (Linear Regression) | Giá phòng trung bình mỗi đêm phụ thuộc vào gì? | `05_hoiquy/` | Hằng |
| 6 | Phân tích khảo sát | Thống kê mô tả | Các công cụ AI như Claude hoặc Gemini + Google Form | Khách hàng đặt và hủy phòng ra sao? | `06_khaosat/` | Chưa phân công |
| 7 | Tìm mối liên hệ | Khai phá mối liên hệ | Các công cụ AI như Claude hoặc Gemini | Các yếu tố nào liên quan đến nhau? | `07_moilienhe/` | An |

Phụ trách lấy theo `_bk/ghi-chu-tien-xu-ly.md`; kỹ năng 4 và 6 nhóm cần phân công.

## Yêu cầu chung cho mọi kỹ năng (theo `yeu-cau-gv.md`)

- Ghi rõ **cách thu thập dữ liệu, mã nguồn hoặc workflow, và mọi prompt** đã dùng để phân tích.
- **Càng nhiều ảnh trực quan càng tốt**: chụp workflow, cấu hình node, kết quả, biểu đồ.
- Trích dẫn kiểu APA, hơn 90% trong 5 năm. Chỉ trích nguồn có trong danh mục, hoặc bổ sung nguồn mới từ 2021 trở đi.
- Mỗi người ghi phần mình làm vào `AI-LOG.md` để cuối kỳ tính tỷ lệ đóng góp.
- Toàn bộ thư mục kết quả sẽ được nén vào file zip nộp kèm báo cáo.

Mỗi thư mục kỹ năng có cùng cấu trúc:

```
0N_.../
├── README.md        # mô tả, trạng thái, người làm
├── workflow/        # file .knwf (KNIME) hoặc link dashboard, mã nguồn
├── hinh/            # ảnh chụp kết quả, biểu đồ (đặt tên có số thứ tự)
├── prompts/         # P<n>_<ten>.txt — prompt đã dùng (kỹ năng 6, 7 bắt buộc)
├── ketqua/          # bảng số liệu xuất ra (.csv, .xlsx)
└── nhan-xet.md      # diễn giải kết quả, đưa vào báo cáo
```

## Chi tiết từng kỹ năng

### Kỹ năng 1 – Phân loại (KNIME, Decision Tree)

- **Mục tiêu:** dự đoán một lượt đặt có bị hủy hay không (`is_canceled`).
- **Đầu vào gợi ý:** `lead_time`, `deposit_type`, `market_segment`, `previous_cancellations`, `customer_type`, `total_of_special_requests`, `required_car_parking_spaces`, `hotel`, `adr`.
- **Không dùng:** `assigned_room_type` (rò rỉ nhãn), `arrival_date_year`. Cân nhắc và ghi lý do nếu dùng `booking_changes`, `days_in_waiting_list`.
- **Các bước:**
  1. CSV Reader.
  2. Column Filter.
  3. Partitioning 70/30, lấy mẫu phân tầng theo `is_canceled`.
  4. Decision Tree Learner, giới hạn độ sâu để cây đọc được.
  5. Decision Tree Predictor.
  6. Scorer.
- **Đầu ra:** workflow `.knwf`, ảnh cây, ma trận nhầm lẫn, độ chính xác, độ chính xác theo lớp (precision, recall).
- **Kiểm tra nhanh:** `deposit_type = Non Refund` hủy 99,4%; `lead_time` > 365 ngày hủy 67,7%, còn ≤ 7 ngày chỉ 9,6%.

### Kỹ năng 2 – Gom nhóm (KNIME, k-Means)

- **Mục tiêu:** phân khúc khách theo hành vi đặt phòng.
- **Đầu vào:** `lead_time`, `total_nights`, `total_guests`, `adr`, `total_of_special_requests`.
- **Các bước:**
  1. CSV Reader.
  2. Column Filter.
  3. Normalizer (bắt buộc vì thang đo khác nhau).
  4. k-Means, thử k = 3–6.
  5. Chọn k theo điểm Silhouette hoặc đồ thị khuỷu tay (elbow).
  6. GroupBy để mô tả từng nhóm.
- **Đầu ra:** workflow, bảng đặc điểm trung bình mỗi nhóm, biểu đồ so sánh nhóm, tên gọi và diễn giải từng nhóm.

### Kỹ năng 3 – Dashboard xu hướng (Looker Studio)

- **Mục tiêu:** theo dõi lượt đặt, tỷ lệ hủy, giá phòng theo thời gian, so sánh City Hotel và Resort Hotel.
- **Đầu vào:** `arrival_date` (trường thời gian), `is_canceled`, `adr`, `hotel`, `season`, `revenue_est` (tùy chọn).
- **Thành phần:**
  - Scorecard: tổng lượt đặt, tỷ lệ hủy = AVG(`is_canceled`), giá phòng trung bình.
  - Line chart theo tháng: lượt đặt, tỷ lệ hủy, giá phòng, tách theo khách sạn.
  - Bộ lọc khách sạn và mùa.
- **Lưu ý:** năm 2015 và 2017 không đủ 12 tháng; khi so theo năm phải ghi rõ.
- **Đầu ra:** link dashboard (chế độ xem), ảnh chụp từng trang, mô tả các chỉ số.

### Kỹ năng 4 – Diễn giải luật cây (KNIME)

- **Mục tiêu:** giải thích vì sao khách hủy, từ cây của kỹ năng 1.
- **Phương pháp:** trích luật từ cây quyết định. Đọc nút gốc, các lần tách, biến quan trọng; mỗi nhánh thành một luật "nếu… thì…", kèm tỷ lệ hủy và số lượt đặt của lá.
- **Các bước:**
  1. Xem cây trong Decision Tree View.
  2. Dùng Decision Tree to Ruleset để xuất luật (kiểm tra tên node khi làm).
  3. Chọn các luật có nhiều lượt đặt và tỷ lệ hủy rất cao hoặc rất thấp.
  4. Viết lại bằng lời.
  5. Kiểm tra tính hợp lý của từng luật.
- **Đầu ra:** bảng luật (điều kiện, tỷ lệ hủy, số lượt), 5–8 luật viết bằng lời, khuyến nghị cho khách sạn.
- **Phụ thuộc:** cần kỹ năng 1 xong trước.

### Kỹ năng 5 – Hồi quy (KNIME, Linear Regression)

- **Mục tiêu:** dự đoán giá phòng trung bình mỗi đêm (`adr`).
- **Đầu vào:** `lead_time`, `total_nights`, `adults`, `children`, `arrival_date_week_number` hoặc `season`, `hotel`, `reserved_room_type`, `meal`.
- **Lọc trước:** `adr` > 0 và `total_nights` > 0. Có thể lọc thêm `is_canceled` = 0 để dự đoán giá của lượt thật sự lưu trú (ghi rõ lựa chọn).
- **Các bước:**
  1. CSV Reader.
  2. Row Filter.
  3. Partitioning.
  4. Linear Regression Learner.
  5. Regression Predictor.
  6. Numeric Scorer.
- **Đầu ra:** workflow, hệ số hồi quy, RMSE, R², biểu đồ giá trị thật so với giá trị dự đoán.

### Kỹ năng 6 – Phân tích khảo sát (Google Form + công cụ AI như Claude hoặc Gemini)

- **Mục tiêu:** hiểu hành vi và thái độ đặt, hủy phòng của khách hàng.
- **Thu thập:** Google Form ẩn danh theo bộ câu hỏi trong `mo-ta-de-tai-hotel.md`. Tắt thu thập email, không yêu cầu đăng nhập, có lời giới thiệu và đồng ý tham gia.
- **Các bước:**
  1. Thu phản hồi.
  2. Xuất Google Sheet sang CSV và xóa mốc thời gian nếu không cần.
  3. Dùng AI tổng hợp bảng tần suất và vẽ biểu đồ.
  4. Đối chiếu số liệu AI đưa ra bằng cách tự đếm lại.
- **Đầu ra:** link Form, file CSV phản hồi (ẩn danh), prompt đã dùng, biểu đồ, nhận xét.
- **Còn mở:** chốt nguồn dữ liệu (Form tự lập hay review khách sạn Việt Nam).

### Kỹ năng 7 – Tìm mối liên hệ (công cụ AI như Claude hoặc Gemini)

- **Mục tiêu:** phát hiện mối liên hệ giữa các yếu tố, ví dụ thời gian đặt trước và hủy phòng, mùa và giá, loại đặt cọc và hủy.
- **Đầu vào:** `data/hotel_bookings_clean.csv` (không có dữ liệu cá nhân) và dữ liệu khảo sát của kỹ năng 6.
- **Các bước:**
  1. Viết prompt có vai trò, bối cảnh và yêu cầu nêu chuỗi suy luận.
  2. Tải file lên công cụ AI.
  3. Ghi lại các mối liên hệ AI tìm được.
  4. Kiểm chứng lại bằng số liệu, KNIME hoặc tính lại.
- **Đầu ra:** prompt, ảnh chụp kết quả AI, bảng mối liên hệ đã kiểm chứng, nhận xét về độ tin cậy của AI.

## Thứ tự thực hiện gợi ý

1. Kỹ năng 1, 2, 3, 5 làm song song (cùng dùng file dữ liệu sạch).
2. Kỹ năng 4 làm sau kỹ năng 1.
3. Kỹ năng 6: lập Form và thu phản hồi càng sớm càng tốt vì cần thời gian.
4. Kỹ năng 7 làm sau khi có dữ liệu khảo sát.
5. Gom kết quả vào báo cáo LaTeX (`report/baocao_latex/`) và nén zip.
