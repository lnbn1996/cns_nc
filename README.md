# Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng

*Mining Hotel Booking Data to Understand Customer Behavior: Cancellation Prediction, Customer Segmentation, Room Price Modeling and Seasonal Demand*

Bài tập nhóm cuối kỳ môn **Công nghệ số nâng cao (CT999)**, chương trình cao học.

## Giới thiệu

Đề tài dùng các công cụ khai thác dữ liệu và AI miễn phí để phân tích hành vi đặt phòng khách sạn. Nhóm trả lời bốn câu hỏi:

- **Dự đoán hủy phòng:** yếu tố nào làm một lượt đặt phòng dễ bị hủy?
- **Phân khúc khách hàng:** khách hàng chia thành những nhóm nào theo hành vi đặt phòng?
- **Mô hình hóa giá phòng:** giá phòng trung bình mỗi đêm (ADR) phụ thuộc vào những yếu tố nào?
- **Nhu cầu theo mùa:** lượt đặt, tỷ lệ hủy và giá phòng thay đổi ra sao theo thời gian?

## Dữ liệu

- **Bộ dữ liệu:** *Hotel Booking Demand*, tải từ [Kaggle](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).
- **Nguồn gốc:** Antonio, N., Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- **Quy mô:** 119.390 lượt đặt phòng, 32 thuộc tính, của 2 khách sạn ở Bồ Đào Nha (City Hotel và Resort Hotel), ngày đến trong giai đoạn 2015–2017.
- **Giấy phép:** CC BY 4.0. Dữ liệu đã được ẩn danh từ nguồn, không chứa thông tin định danh khách hàng.

## Các bài toán và công cụ

| # | Bài toán | Công cụ chính |
|---|---|---|
| 1 | Phân loại nguy cơ hủy phòng (Decision Tree) | KNIME |
| 2 | Gom nhóm khách hàng (k-Means) | KNIME |
| 3 | Dashboard xu hướng (Scorecard, Line chart) | Looker Studio |
| 4 | Diễn giải luật cây quyết định | KNIME |
| 5 | Hồi quy giá phòng (ADR) | KNIME |
| 6 | Phân tích dữ liệu khảo sát | Google Form + công cụ AI (Gemini/Julius AI) |
| 7 | Tìm mối liên hệ giữa các yếu tố | Công cụ AI (Gemini/Julius AI) |

Báo cáo cuối kỳ soạn bằng LaTeX, theo cấu trúc một bài báo khoa học.

## Cấu trúc thư mục

```
├── 01_phanloai/          # Kỹ năng 1 – Phân loại
├── 02_gomnhom/           # Kỹ năng 2 – Gom nhóm
├── 03_dashboard/         # Kỹ năng 3 – Dashboard xu hướng
├── 04_dien_giai_luat/    # Kỹ năng 4 – Diễn giải luật cây
├── 05_hoiquy/            # Kỹ năng 5 – Hồi quy
├── 06_khaosat/           # Kỹ năng 6 – Phân tích khảo sát
├── 07_moilienhe/         # Kỹ năng 7 – Tìm mối liên hệ
├── 98_data/              # Dữ liệu đã tiền xử lý
├── 99_report/            # Báo cáo LaTeX
├── AI-LOG.md             # Nhật ký và bảng tiến độ của nhóm
├── tong-quan-de-tai.md   # Thông tin đề tài, cách làm 7 kỹ năng, outline báo cáo
├── huong-dan-lam-viec.md # Cách làm việc, prompt mẫu cho AI
└── yeu-cau-gv.md         # Yêu cầu trình bày báo cáo của giảng viên
```

## Cam kết đạo đức

Nhóm chỉ dùng dữ liệu công khai, đã ẩn danh, và ghi nguồn đầy đủ theo giấy phép CC BY 4.0. Nhóm không thu thập dữ liệu cá nhân nhạy cảm và không cố gắng tái định danh khách hàng. Khảo sát (nếu có) được thực hiện ẩn danh và trên tinh thần tự nguyện. Toàn bộ prompt, mã nguồn và quy trình xử lý dữ liệu đều được mô tả trong báo cáo.
