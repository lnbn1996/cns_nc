# Đề tài (lĩnh vực D): Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng

Dự đoán hủy phòng, phân khúc khách hàng, mô hình hóa giá phòng và nhu cầu theo mùa.

**Trạng thái (12/11/2026):** người dùng đã chọn tên này; chuẩn bị trao đổi với 2 teammate để chốt. Các tên cũ xem mục "Tên đề tài".
**Việc còn mở trước khi chốt:** (1) hỏi giảng viên phải làm đủ 7 bài hay một số bài; (2) giấy phép: đã chốt CC BY 4.0 (Kaggle + bài báo gốc), không còn việc mở; (3) quyết định nguồn dữ liệu cho bài khảo sát (Google Form tự lập hoặc review khách sạn Việt Nam); (4) quyết định có làm phần lượng hóa doanh thu phụ hay không; (5) chọn Gemini hay Julius làm công cụ đối chiếu với Claude.

Dữ liệu: *Hotel Booking Demand* (Kaggle: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand), file `datasets/hotel_bookings.csv.zip`. Nguồn gốc: Antonio, Almeida & Nunes (2019), *Data in Brief*. 119.390 dòng, 32 cột, 2 khách sạn ở Bồ Đào Nha (City Hotel, Resort Hotel), đặt phòng đến ngày 2015–2017, CSV 16,9 MB sau giải nén. **Giấy phép:** bài báo gốc (Data in Brief 22:41–49, doi 10.1016/j.dib.2018.11.126; bản PMC https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/) ghi "open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)". Bài báo nói mọi thông tin định danh khách sạn/khách hàng đã bị xóa ("all data elements pertaining hotel or costumer identification were deleted"); Agent, Company, loại phòng là mã "for anonymity reasons". Dữ liệu được chia sẻ công khai với sự cho phép của khách sạn. **Giấy phép trên Kaggle: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) theo thông tin người dùng cung cấp ngày 12/11/2026**; Claude không đọc được trang Kaggle nên chưa tự xác minh, nhưng khớp với bài báo gốc (CC BY) và trang tổng hợp hyper.ai.

| Yêu cầu | Kỹ năng / Phân tích liên quan | Nguồn tham khảo |
|---|---|---|
| Bài toán Phân loại (Sử dụng KNIME) | Xây dựng mô hình Cây quyết định (Decision Tree) để phân loại lượt đặt phòng thuộc nhóm "Hủy" hoặc "Không hủy" (`is_canceled`) dựa trên các yếu tố đầu vào (ví dụ: thời gian đặt trước `lead_time`, loại tiền đặt cọc `deposit_type`, kênh phân phối `market_segment`, số lần hủy trước đó `previous_cancellations`, loại khách `customer_type`). Loại các cột gây rò rỉ nhãn (`reservation_status`, `reservation_status_date`). | Quy trình xây dựng mô hình Cây quyết định được mô tả chi tiết. |
| Bài toán Gom nhóm (KNIME) | Sử dụng kỹ thuật Gom nhóm (Clustering, k-Means) (tương tự bài tập gom nhóm hoa Iris) để phân khúc khách hàng thành các nhóm dựa trên hành vi đặt phòng: thời gian đặt trước, số đêm lưu trú (`stays_in_weekend_nights`, `stays_in_week_nights`), số khách, giá phòng trung bình mỗi đêm (`adr`), số yêu cầu đặc biệt (`total_of_special_requests`). | Bài tập gom nhóm dữ liệu (Clustering). |
| Trực quan hóa Xu hướng (Looker Studio) | Xây dựng Dashboard trên Looker Studio để theo dõi xu hướng số lượt đặt phòng, tỷ lệ hủy phòng và giá phòng trung bình (`adr`) theo tuần/tháng/mùa (từ các cột ngày đến), so sánh City Hotel và Resort Hotel (sử dụng Biểu đồ đường (Line charts)) để đánh giá nhu cầu theo mùa và hỗ trợ định giá, quản lý công suất phòng. | Hướng dẫn xây dựng Dashboard Looker Studio, tập trung vào Scorecard và Biểu đồ đường. |
| Diễn giải Quy tắc Phân loại (KNIME) | Diễn giải các quy tắc phân loại từ cây quyết định về nguy cơ hủy phòng. Ví dụ: xác định "đặc trưng quan trọng" (Feature Importance) nào (như loại tiền đặt cọc, thời gian đặt trước dài, kênh đặt qua đại lý) là yếu tố quyết định nhất đến việc "Hủy phòng". | Hướng dẫn diễn giải cây quyết định, bao gồm phân tích nút gốc, phân tách và các quy tắc. |
| Mô hình Hồi quy (KNIME) | Thực hiện một bài tập Hồi quy (Regression) đơn giản để dự đoán giá phòng trung bình mỗi đêm (`adr`) dựa trên các biến số khác như thời gian đặt trước, số đêm lưu trú, số người lớn/trẻ em và tuần trong năm. | Tương tự như dự đoán mức tiêu thụ nhiên liệu Auto MPG. |
| Phân tích Dữ liệu Khảo sát (Claude) | Sử dụng Claude (thay cho Gemini/Julius AI gợi ý trong đề) để xử lý, tổng hợp và trực quan hóa dữ liệu từ bài khảo sát ngắn (Google Form ẩn danh do nhóm tự lập) về mức độ ưu tiên của người dùng khi đặt phòng (giá, chính sách hủy, đánh giá) (ví dụ: biểu đồ tròn thể hiện tỷ lệ phần trăm các ý kiến). **Đây là bài duy nhất không có sẵn trong dataset công khai.** | Phân tích Dữ liệu Khảo sát (Gemini/Julius). |
| Phân tích Tìm mối liên hệ (Claude) | Sử dụng Claude (thay cho Gemini/Julius AI) để khám phá mối liên hệ ẩn giữa thời gian đặt trước (`lead_time`) và xác suất hủy phòng, hoặc giữa mùa vụ và giá phòng. | Tính năng Tìm mối liên hệ giữa các yếu tố. |

## Tên đề tài

- **Tên đã chọn (người dùng quyết định 12/11/2026, chờ teammate đồng ý): Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng: dự đoán hủy phòng, phân khúc khách hàng, mô hình hóa giá phòng và nhu cầu theo mùa**
- Tiếng Anh: *Mining Hotel Booking Data to Understand Customer Behavior: Cancellation Prediction, Customer Segmentation, Room Price Modeling and Seasonal Demand*
- Tên bao quát 7 bài: phân loại + diễn giải luật (dự đoán hủy phòng), gom nhóm (phân khúc), hồi quy (giá phòng), Line chart (nhu cầu theo mùa), khảo sát + tìm mối liên hệ (hành vi khách hàng).
- Phần lượng hóa doanh thu (`adr` × số đêm bị hủy) **không bắt buộc**; nếu muốn có thì đặt làm 1 Scorecard trong Dashboard Looker Studio và 1–2 câu ở phần Kết luận/khuyến nghị, không tạo thêm bài toán riêng.
- Tên đã bỏ: *Khai thác dữ liệu đặt phòng khách sạn hỗ trợ quản trị doanh thu: phân loại nguy cơ hủy, gom nhóm khách hàng và trực quan hóa nhu cầu* (không có bài nào của đề trực tiếp đỡ phần "quản trị doanh thu").
- Tên cũ (không dùng nữa): *Ứng dụng AI trong phân tích dữ liệu đặt phòng khách sạn: dự đoán hủy phòng, phân khúc khách hàng và xu hướng nhu cầu*
- Phương án khác: nhấn mạnh công cụ ("...bằng KNIME, Looker Studio và AI sinh tạo"); hoặc thêm cụm "tại Bồ Đào Nha" ở phụ đề vì dữ liệu không phải của Việt Nam.

## Cam kết đạo đức (bản nháp)

> **Cam kết đạo đức.**
> **Nguồn và giấy phép.** Nghiên cứu sử dụng bộ dữ liệu *Hotel Booking Demand* do Antonio, Almeida và Nunes (2019) công bố trên *Data in Brief* (22, tr. 41–49, doi:10.1016/j.dib.2018.11.126), tải từ Kaggle (jessemostipak/hotel-booking-demand). Bài báo gốc được công bố truy cập mở theo giấy phép Creative Commons Attribution (CC BY 4.0), dữ liệu được các khách sạn cho phép chia sẻ công khai. Nhóm ghi nguồn đầy đủ và nêu rõ các chỉnh sửa đã thực hiện.
> **Dữ liệu cá nhân.** Theo mô tả của tác giả, mọi thông tin định danh khách sạn và khách hàng đã bị loại bỏ; các trường đại lý, công ty và loại phòng được mã hóa để bảo đảm ẩn danh. Bộ dữ liệu không chứa họ tên, thông tin liên hệ hay thanh toán. Nhóm không thu thập thêm dữ liệu cá nhân và không cố gắng tái định danh khách hàng. Các thuộc tính còn lại (quốc gia, ngày đến, số khách) chỉ được dùng ở mức tổng hợp theo nhóm.
> **Xử lý dữ liệu.** Nhóm loại các cột `reservation_status` và `reservation_status_date` để tránh rò rỉ nhãn, bỏ cột `company` do thiếu gần 95% giá trị; không cần ẩn danh hóa thêm vì dữ liệu đã được ẩn danh từ nguồn.
> **Chia sẻ dữ liệu an toàn.** Dữ liệu gốc chỉ tải từ nguồn chính thức; trong nhóm chia sẻ qua [Google Drive/GitHub riêng tư — ghi đúng công cụ nhóm dùng], chỉ thành viên nhóm có quyền truy cập, không đăng công khai bản đã chỉnh sửa trái với điều kiện giấy phép.
> **Khảo sát (nếu có).** Google Form ẩn danh, không thu thập email hay thông tin định danh, có nêu mục đích và việc tự nguyện tham gia.
> **Hạn chế.** Dữ liệu cũ (2015–2017) và chỉ gồm hai khách sạn ở Bồ Đào Nha, nên kết quả không đại diện cho thị trường Việt Nam.

Cần kiểm tra trước khi dùng:
- Giấy phép: CC BY 4.0 — bài báo gốc ghi CC BY (đã xác nhận), trang Kaggle theo thông tin người dùng cung cấp.- Phần "Chia sẻ dữ liệu an toàn" và "Khảo sát" chỉ giữ nếu đúng thực tế nhóm làm; điền đúng công cụ nhóm dùng (Drive, GitHub, Zalo...). Đề yêu cầu mô tả rõ quy trình chia sẻ dữ liệu an toàn.
- Câu "không cần ẩn danh hóa thêm" chỉ đúng nếu nhóm không ghép dữ liệu khác vào.

## Công cụ AI: dùng Claude thay Gemini/Julius

Đề ghi "tên công cụ chỉ là gợi ý", nên dùng Claude cho hai bài khảo sát và tìm mối liên hệ. Báo cáo cần minh họa prompt đã dùng (vai trò, bối cảnh, ngữ cảnh, ví dụ few-shot, yêu cầu nêu chuỗi suy luận — theo ghi chú buổi học).

## Mục so sánh công cụ (cho bậc cao học: điểm mạnh/yếu, chọn phương án tốt nhất)

Mỗi bài so sánh ít nhất 2 công cụ trên cùng dữ liệu, bằng cùng tiêu chí. Gợi ý:

| Bài toán | Công cụ A | Công cụ B |
|---|---|---|
| Phân loại / gom nhóm / hồi quy | KNIME (không cần code) | Python (scikit-learn) |
| Dashboard xu hướng | Looker Studio | Python (matplotlib/plotly) hoặc Excel/Power BI Desktop |
| Khảo sát, tìm mối liên hệ | Claude | Gemini (bản miễn phí; tạm chọn, có thể đổi sang Julius AI) |

Tiêu chí: độ chính xác/kết quả có tái lập được không; thời gian và công sức; khả năng giải thích; giới hạn dung lượng dữ liệu; chi phí (ưu tiên miễn phí); bảo mật khi tải dữ liệu lên dịch vụ. Kết thúc bằng bảng điểm mạnh/yếu và lựa chọn đề xuất kèm lý do. Chỉ cần so sánh trên một mẫu nhỏ (ví dụ 1 bài) nếu thiếu thời gian.

## Đánh giá mức phù hợp với BTH-nhom.pdf (để tổng hợp cho nhóm)

### Điểm phù hợp
- Đúng cơ chế của đề: mục D cho phép chọn lĩnh vực khác, miễn đáp ứng các yêu cầu như A–C. Đề tài đi theo khung 7 bài toán và các công cụ gợi ý (KNIME, Looker Studio, công cụ AI).
- 6/7 bài toán có dữ liệu thật: phân loại, gom nhóm, Line chart, diễn giải luật, hồi quy, tìm mối liên hệ. Bài còn thiếu dữ liệu là **Phân tích Dữ liệu Khảo sát**.
- Dữ liệu đủ lớn: 119.390 dòng, 16,9 MB (yêu cầu của giảng viên ≥ 5 MB).
- Nguồn rõ ràng: bài báo khoa học gốc, giấy phép CC BY, mô tả ẩn danh của tác giả → phần Cam kết đạo đức dễ viết.

### Điểm yếu cần xử lý
1. **Bài khảo sát không có dữ liệu sẵn.** Hướng xử lý: nhóm tự lập Google Form ẩn danh, hoặc dùng dữ liệu review khách sạn Việt Nam (Zenodo/Mendeley, chưa kiểm tra giấy phép). Nếu không xử lý, đề tài chỉ phủ 6/7.
2. **Chưa rõ đề yêu cầu làm đủ 7 bài hay chọn một số bài.** Cần hỏi giảng viên trước; nếu chỉ cần một số bài thì vấn đề ở mục 1 gần như biến mất.
3. **Không thuộc nhóm lĩnh vực "thông minh" của đề (A, B, C).** Hợp lệ ở mục D, nhưng nên nêu rõ trong phần mở đầu lý do đề tài đáp ứng yêu cầu của mục D.
4. **Dữ liệu cũ và ở nước ngoài** (2015–2017, hai khách sạn ở Bồ Đào Nha) → nêu thành hạn chế.
5. **Cao học cần đánh giá điểm mạnh/yếu của công cụ** → đã bổ sung mục "So sánh công cụ" ở trên (KNIME vs Python; Looker Studio vs Python/Power BI; Claude vs Gemini).

### Những việc kỹ thuật nhỏ
- Loại `reservation_status` và `reservation_status_date` để tránh rò rỉ nhãn.
- Ghép cột năm, tháng, ngày đến thành một cột ngày để Looker Studio vẽ Line chart.
- Cột `company` thiếu gần 95% → bỏ.

### Kết luận
Với điều kiện xử lý được bài khảo sát và xác nhận phạm vi với giảng viên, đề tài phù hợp và thực hiện được; rủi ro đạo đức thấp. Việc cần làm trước tiên: hỏi giảng viên xem có bắt buộc làm đủ 7 bài không.

## Bài khảo sát (Phân tích Dữ liệu Khảo sát)

Mục tiêu: bổ sung cho dữ liệu *Hotel Booking Demand* (hành vi thật ở Bồ Đào Nha) bằng hành vi/thái độ tự khai của người Việt khi đặt phòng, tập trung vào hủy phòng. Hai nguồn chỉ so sánh ở mức xu hướng, không ghép chung bảng.

Nhóm thông tin: hồ sơ (ẩn danh) · hành vi đặt phòng · hủy phòng · yếu tố chọn khách sạn · nhu cầu theo mùa · thái độ với AI · ý kiến mở. Tổng **14 câu** (~5 phút); bảng kết quả khoảng 20–25 cột do ma trận Likert và câu chọn nhiều đáp án.

Hạn chế cần nêu: mẫu thuận tiện (khoảng 50–150 người từ lớp/bạn bè), không đại diện cả nước; hành vi tự khai khác hành vi thật trong dữ liệu.

### Phần giới thiệu đầu Form

> **Khảo sát thói quen đặt phòng khách sạn.** Khảo sát phục vụ bài tập học phần Năng lực số nâng cao (CT999). Chỉ dành cho người từ 18 tuổi trở lên, mất khoảng 5 phút. Việc tham gia là tự nguyện, bạn có thể dừng bất cứ lúc nào. Form **không thu thập họ tên, email, số điện thoại hay nơi ở**; câu trả lời được ẩn danh, chỉ dùng để tổng hợp thống kê chung và không chia sẻ cho bên thứ ba. Bằng việc gửi câu trả lời, bạn đồng ý cho nhóm sử dụng dữ liệu ẩn danh này cho mục đích học tập.

Cài đặt Form: tắt "Thu thập địa chỉ email", không yêu cầu đăng nhập Google, không bật "Giới hạn 1 phản hồi" nếu yêu cầu đăng nhập.

### Danh sách câu hỏi

**A. Hồ sơ**
1. Nhóm tuổi của bạn? (18–24 / 25–34 / 35–44 / 45 trở lên)
2. Bạn thuộc nhóm nào? (Sinh viên/học viên / Nhân viên / Kinh doanh, tự do / Khác)
3. Trong 12 tháng qua bạn đặt khách sạn bao nhiêu lần? (Chưa lần nào → chuyển đến cuối Form / 1–2 / 3–5 / 6 trở lên)

**B. Hành vi đặt phòng** (đối chiếu `lead_time`, `market_segment`, `customer_type`)
4. Bạn thường đặt phòng trước ngày ở bao lâu? (Trong ngày / 1–3 ngày / 4–7 ngày / 8–30 ngày / Trên 30 ngày)
5. Bạn thường đặt qua kênh nào? (chọn nhiều: Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka / Website hoặc ứng dụng của khách sạn / Gọi điện hoặc nhắn tin / Qua công ty hoặc đại lý du lịch / Khác)
6. Loại chuyến đi thường gặp nhất? (Cá nhân hoặc cặp đôi / Gia đình / Nhóm bạn / Công tác)

**C. Hủy phòng** (đối chiếu `is_canceled`, `deposit_type`)
7. Bạn đã từng hủy hoặc đổi lịch đặt phòng chưa? (Chưa / 1 lần / 2 lần trở lên)
8. Nếu đã từng, lý do chính? (chọn nhiều: Thay đổi kế hoạch / Tìm được giá tốt hơn / Công việc hoặc sức khỏe / Thời tiết hoặc thiên tai / Đặt nhiều nơi để so sánh / Khác; không bắt buộc)
9. "Chính sách hủy miễn phí khiến tôi dễ quyết định đặt phòng hơn." (thang 1 = hoàn toàn không đồng ý … 5 = hoàn toàn đồng ý)

**D. Yếu tố chọn khách sạn**
10. Mức quan trọng của từng yếu tố khi chọn khách sạn (ma trận, 1 = không quan trọng … 5 = rất quan trọng): Giá / Vị trí / Điểm đánh giá / Chính sách hủy / Tiện nghi / Hình ảnh thực tế.

**E. Nhu cầu theo mùa**
11. Bạn thường đi vào thời điểm nào? (chọn nhiều: Tết / Hè (tháng 6–8) / Lễ 30-4, 1-5 / Lễ 2-9 / Cuối năm / Cuối tuần / Ngày thường)

**F. Thái độ với AI**
12. "Tôi sẵn sàng dùng gợi ý của AI về giá hoặc thời điểm đặt phòng." (1–5)
13. "Tôi chấp nhận để nền tảng đặt phòng dùng AI phân tích dữ liệu đặt phòng đã ẩn danh của tôi để cải thiện giá và dịch vụ." (1–5)

**G. Ý kiến mở**
14. Điều khiến bạn ngại đặt phòng hoặc muốn hủy phòng nhất là gì? (văn bản ngắn, không bắt buộc)

### Gợi ý cặp cần tìm mối liên hệ
Nhóm tuổi / kênh đặt với việc từng hủy (câu 1, 5 với 7) · thời gian đặt trước với việc từng hủy (câu 4 với 7) · mức quan trọng chính sách hủy với việc từng hủy (câu 10 với 7) · số lần đặt với mức sẵn sàng dùng AI (câu 3 với 12).
