# Gợi ý đề tài — Bài thực hành cuối kỳ nhóm (CT999)

Ngày ghi: 10/11/2026. Quy mô: 1 nhóm 3 người, chọn 1 đề tài. Nguồn đề: `docs/BTH-nhom.pdf`.

**Trạng thái:** đang tìm hiểu A1, chưa chốt. Giảng viên yêu cầu dữ liệu ≥ 5 MB. Với A1, chỉ các mục ghi "đã kiểm tra" là xác nhận từ trang gốc; các dataset của B và C (Beijing PM2.5, Metro Interstate Traffic, Diabetes 130-US) có giấy phép và số dòng theo hiểu biết sẵn có, **chưa kiểm tra**. Link ChatGPT tổng quan A1 của bạn nhóm chưa đọc được (cần dán nội dung).

## Đề yêu cầu gì

- Chọn 1 trong 3 lĩnh vực: A Giáo dục, B Đô thị thông minh, C Y tế thông minh (hoặc D tự chọn nếu đáp ứng tương đương).
- Mỗi lĩnh vực có 7 bài toán: Phân loại Decision Tree (KNIME), Gom nhóm (KNIME), Dashboard xu hướng Scorecard + Line chart (Looker Studio), Diễn giải luật cây quyết định (KNIME), Hồi quy (KNIME), Phân tích khảo sát (Gemini/Julius), Tìm mối liên hệ (Gemini/Julius).
- Báo cáo bằng LaTeX; có Cam kết đạo đức (nguồn, giấy phép, không dữ liệu nhạy cảm, ẩn danh hóa); trích dẫn đúng quy định; minh họa prompt; mô tả công cụ làm việc nhóm.
- **Chưa rõ:** phải làm đủ 7 bài hay chỉ một số bài. Cần hỏi giảng viên.

## So sánh 3 lĩnh vực

| | A. Giáo dục | B. Đô thị | C. Y tế |
|---|---|---|---|
| Hiểu ngữ cảnh | Dễ | Trung bình | Khó hơn (thuật ngữ y khoa) |
| Dữ liệu đủ cho 7 bài | Rất đủ | Đủ, phải ghép nhiều bộ | Đủ nhãn/số, thiếu cột thời gian |
| Rủi ro đạo đức | Thấp nếu dữ liệu đã ẩn danh | Rất thấp | Cao |
| Làm khảo sát | Dễ (tự lập Google Form) | Khó | Khó |

Khuyến nghị ban đầu: A (Giáo dục).

## Bài toán gợi ý theo lĩnh vực

### A. Giáo dục
- **A1. Phân loại Decision Tree + diễn giải luật (KNIME).** Đang tìm hiểu. Các dataset ứng viên:
  - **OULAD (nên chọn)** — đã kiểm tra trang gốc (10/11/2026): https://research.stem.open.ac.uk/ouanalyse/open-dataset-more/ ; tải: http://schools.stem.open.ac.uk/cdn/files/anonymisedData.zip . CC BY 4.0. Trang ghi là *anonymised* (không mô tả cách làm); nhân khẩu học ở dạng nhóm (`age_band`, `imd_band`, `region`). 7 bảng CSV: `studentInfo`, `studentAssessment`, `studentVle`, `assessments`, `courses`, `vle`, `studentRegistration`. Nhãn: `final_result` (trang không liệt kê đủ giá trị; nhớ là Pass/Fail/Distinction/Withdrawn). Dung lượng và số dòng trang không nêu (nhớ: zip ~450 MB, `studentVle` ~10 triệu dòng; chưa xác nhận) — vượt xa 5 MB. Nên lọc 1 `code_module` hoặc 1 `code_presentation`, và gộp `studentVle` thành tổng click theo học viên. Dùng chung cho cả 7 bài (Line chart theo `date`, hồi quy theo `score`). Trích dẫn: Kuzilek J., Hlosta M., Zdrahal Z. *Open University Learning Analytics dataset*. Sci. Data 4:170171, doi:10.1038/sdata.2017.171 (2017).
  - **PISA 2022 (lọc dữ liệu Việt Nam)** — https://www.oecd.org/en/data/datasets/pisa-2022-database.html . **Chưa kiểm tra được** (trang trả 403). Theo hiểu biết sẵn có: >600.000 học sinh, hàng nghìn biến, file SPSS/SAS rất nặng, Việt Nam có tham gia. Nhãn có thể lấy từ `PV1MATH` theo ngưỡng năng lực. Lưu ý: plausible values, trọng số mẫu, phải đổi SPSS sang CSV. Cần xem điều khoản sử dụng/giấy phép trong trình duyệt trước khi quyết định.
  - **UCI Student Performance** — https://archive.ics.uci.edu/dataset/320/student+performance (DOI 10.24432/C5TG7T). Đã kiểm tra: CC BY 4.0, 649 dòng, 30 đặc trưng, không thiếu giá trị, ~40 KB → **quá nhỏ so với yêu cầu ≥ 5 MB**, chỉ làm dữ liệu phụ. Không có tên/mã học sinh nhưng trang không nói rõ đã ẩn danh; có thuộc tính nhạy cảm (quan hệ tình cảm, uống rượu, sức khỏe, nghề cha mẹ) → nếu dùng nên bỏ các cột không cần thiết và nêu lý do trong Cam kết đạo đức. Biến mục tiêu `G3`; `G3` tương quan rất mạnh với `G1`/`G2`.
- **A2. Hồi quy điểm cuối kỳ (KNIME).** Cùng bộ dữ liệu với A1 (OULAD: `score`; UCI: `G3` liên tục). Không tốn công tìm dữ liệu mới; so sánh được với A1.

### B. Đô thị thông minh
- **B1. Dashboard xu hướng ô nhiễm (Looker Studio).** Dữ liệu: UCI *Beijing PM2.5* (theo giờ 2010–2014, ~43.000 dòng, CC BY 4.0). Có cột thời gian nên Line chart tự nhiên; không liên quan dữ liệu con người.
- **B2. Phân loại mức tắc nghẽn (KNIME).** Dữ liệu: UCI *Metro Interstate Traffic Volume* (~48.000 dòng, CC BY 4.0). Chia `traffic_volume` theo ngưỡng; đặc trưng: giờ, thứ, thời tiết, ngày lễ. Phải giải thích cách chia ngưỡng.

### C. Y tế thông minh (chỉ đề cập, chưa đề xuất cặp bài)
- UCI *Diabetes 130-US Hospitals* (~100.000 lượt nhập viện, CC BY 4.0): nhãn `readmitted` <30 ngày khớp đề; không có cột ngày; rủi ro đạo đức cao hơn.

## So sánh các cặp

| Cặp | Số bộ dữ liệu | Độ khó | Rủi ro đạo đức |
|---|---|---|---|
| A1 + A2 | 1 | Thấp nhất | Thấp, cần ghi nhận dữ liệu học sinh |
| B1 + B2 | 2 | Thấp | Thấp nhất, không có dữ liệu người |
