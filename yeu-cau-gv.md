# Yêu cầu của giảng viên — Báo cáo bài tập nhóm cuối kỳ

## Outline cơ bản (các học viên có thể tùy chỉnh cho hợp lý)

1. **Bìa** (có đầy đủ thông tin về đơn vị, mã số học viên, mã tên môn, tên chủ đề, thông tin GVHD, ...)
2. **Lời cám ơn** (nếu có)
3. **Mục lục**
4. **Mục lục hình**
5. **Mục lục bảng**
6. **Danh mục chữ viết tắt**
7. **Tóm tắt**
8. **Nội dung các chương**
9. **Phụ lục** (nếu có)
10. **Danh mục tài liệu tham khảo**

## Ghi chú

- *Trích dẫn trong **5 năm trở lại** chiếm **> 90%**, kiểu **APA**.*
- *Tất cả các **prompt** để phân tích, **cách thu thập dữ liệu**, **mã nguồn**, ... phải được mô tả rõ trong báo cáo. Source code, data, file Word báo cáo, các file có liên quan, ... được **nén vào zip**.*
- *Trang cuối cùng trong báo cáo ghi rõ **đóng góp của các thành viên** (tỷ lệ đóng góp quyết định điểm cá nhân). Ví dụ:*
  - *m2827228-NguyenVanA: 30%: thực hiện phân tích phần 1.2, trực quan hóa phần 2.1, ...*
  - *m2827229-TranThiB: 35%*
  - *m2827230-TranThiC: 35%*

  *Giới thiệu + hình ảnh các thành viên trong nhóm: đơn vị công tác, .... Ví dụ: <https://www.sciencedirect.com/science/article/pii/S1051200426006561>*
- *Càng **nhiều ảnh trực quan** càng được đánh giá cao.*

## Nhận xét của giảng viên khi báo cáo tiến độ (buổi báo cáo ngày 21/11/2026)

Ghi chú nhanh tại buổi báo cáo, đã diễn giải lại. Chỗ ghi "(cần xác nhận)" là phần nhóm tự hiểu, nên hỏi lại giảng viên nếu chưa chắc.

### 1. Dữ liệu: thu thập thêm để thể hiện tính nghiên cứu

> Ghi nhanh: "cào dữ liệu thêm, cập nhật thêm để thể hiện tính nghiên cứu"

- Hiểu là: dữ liệu Hotel Booking Demand đã cũ (2015–2017); chỉ dùng dữ liệu có sẵn thì chưa đủ "tính nghiên cứu". Nhóm cần **tự thu thập thêm dữ liệu mới, lấy trực tiếp từ người** để bổ sung và cập nhật.
- Cách làm: dùng **khảo sát Google Form của kỹ năng 6** làm nguồn dữ liệu mới, rồi dùng chính dữ liệu này cho **kỹ năng 7** (tìm mối liên hệ) và đối chiếu xu hướng với dữ liệu 2015–2017.
- Hệ quả: kỹ năng 6 không còn là phần phụ; cần chốt Form sớm, thu đủ phản hồi (đặt mục tiêu số lượng cụ thể) và có thời gian phân tích.
- Báo cáo phải mô tả rõ: cách thu thập (kênh gửi Form, thời gian mở Form, số phản hồi, đối tượng), bộ câu hỏi, cách ẩn danh hóa; đưa vào phần Cam kết đạo đức.

### 2. Lược khảo các độ đo đánh giá

> Ghi nhanh: "lược khảo các độ đo dùng để đánh giá"

- Báo cáo cần có phần lược khảo (có trích dẫn, trong 5 năm) giải thích các độ đo dùng để đánh giá mô hình và lý do chọn:
  - Phân loại (kỹ năng 1): accuracy, precision, recall, F1, ma trận nhầm lẫn, ROC-AUC. Dữ liệu lệch lớp (khoảng 37% lượt đặt bị hủy) nên không chỉ dùng accuracy.
  - Gom nhóm (kỹ năng 2): SSE và đồ thị khuỷu tay (elbow), hệ số Silhouette, chỉ số Davies–Bouldin.
  - Hồi quy (kỹ năng 5): MAE, RMSE, R².
- Nên đối chiếu với độ đo mà các nghiên cứu trong phần lược khảo đã dùng trên cùng bộ dữ liệu.

### 3. Lược khảo cách so sánh mối liên hệ có diễn giải

> Ghi nhanh: "lược khảo làm sao để so sánh mối liên hệ có diễn giải"

- Kỹ năng 7 không chỉ liệt kê mối liên hệ AI tìm ra, mà cần lược khảo các phương pháp đo và diễn giải mối liên hệ, rồi chọn phương pháp phù hợp với từng cặp biến:
  - Biến số với biến số: hệ số tương quan Pearson, Spearman.
  - Biến phân loại với biến phân loại: kiểm định Chi bình phương, hệ số Cramér's V.
  - Luật kết hợp: support, confidence, lift.
  - Mức ảnh hưởng của biến trong mô hình: độ quan trọng đặc trưng (feature importance), SHAP.
- Mỗi mối liên hệ phải có: số đo cụ thể, mức ý nghĩa (nếu có) và câu diễn giải bằng lời (ví dụ: đặt trước càng lâu thì tỷ lệ hủy càng cao). Lưu ý liên hệ không có nghĩa là quan hệ nhân quả.

### 4. "Các luật nguy cơ hủy bằng lời" chưa rõ nghĩa

> Ghi nhanh: "'Các luật nguy cơ huỷ bằng lời' ý này mơ hồ chưa hiểu rõ là gì?"

- Đổi cách gọi thành: **"Các luật quyết định dạng NẾU… THÌ… trích từ cây quyết định, kèm tỷ lệ hủy và số lượt đặt của mỗi luật"**.
- Trong báo cáo và slide phải có ví dụ cụ thể, ví dụ: "NẾU loại đặt cọc = Không hoàn tiền THÌ tỷ lệ hủy 99%, áp dụng cho N lượt đặt".
- Mô tả rõ phương pháp: đọc từng nhánh từ nút gốc đến lá, mỗi lá là một luật; chọn các luật có nhiều lượt đặt và tỷ lệ hủy rất cao hoặc rất thấp.

### 5. Kết luận phải có nhận xét, chiến lược, khuyến nghị hành động

> Ghi nhanh: "nên có những nhận xét, chiến lược, hành vi ntn để đạt kết quả cao" / "chiến lược liên quan đến cá nhân >> cần phân tích để thấy xu hướng dữ liệu"

- Từ kết quả 7 kỹ năng, báo cáo phải rút ra: nhận xét chính; chiến lược và hành vi nên áp dụng để đạt kết quả tốt (ví dụ: giảm tỷ lệ hủy, tăng doanh thu, chính sách đặt cọc phù hợp).
- Chiến lược theo **từng khách** và **từng nhóm khách**:
  - Từng khách: dựa trên dự đoán nguy cơ hủy của kỹ năng 1 (ví dụ lượt đặt nguy cơ cao thì yêu cầu đặt cọc, gửi nhắc xác nhận).
  - Từng nhóm khách: dựa trên phân khúc của kỹ năng 2, mỗi nhóm một chiến lược riêng.
  - Lý do của chiến lược lấy từ luật của kỹ năng 4.
- Mỗi chiến lược phải có số liệu chứng minh: phân tích xu hướng theo thời gian và theo nhóm (kỹ năng 3, kỹ năng 7), không đưa khuyến nghị chung chung.

### 6. Trình bày lệnh phân tích (prompt) trong báo cáo

> Ghi nhanh: "các lệnh phân tích, ghi rõ trong báo cáo, format theo định dạng" / "để lệnh ra được đầy đủ: ghi rõ vai trò, ngữ cảnh,..."

- Mọi lệnh phân tích (prompt gửi công cụ AI, lệnh và đoạn mã chính) phải ghi đầy đủ trong báo cáo, trình bày thống nhất theo một định dạng (khung riêng, có đánh số: Prompt 1, Prompt 2, ...).
- Mỗi prompt viết đủ các thành phần để công cụ AI cho kết quả đầy đủ:
  1. Vai trò (ví dụ: "Bạn là chuyên gia phân tích dữ liệu ngành khách sạn").
  2. Ngữ cảnh, bối cảnh (đề tài, mục tiêu phân tích).
  3. Dữ liệu đầu vào (file, các cột, ý nghĩa cột).
  4. Nhiệm vụ cụ thể.
  5. Định dạng đầu ra mong muốn (bảng, biểu đồ, số liệu kèm diễn giải).
  6. Ràng buộc và ví dụ (nếu có): không bịa số liệu, nêu cách tính, ví dụ mẫu.
- Kèm kết quả AI trả về (ảnh chụp hoặc trích) và ghi chú đã kiểm chứng lại kết quả như thế nào.
