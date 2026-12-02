# AI-LOG – Nhật ký tiến độ bài tập nhóm CT999

Đề tài: Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng.
File này là nguồn sự thật về tiến độ. Đọc đầu mỗi buổi làm; cuối buổi cập nhật bảng tiến độ và thêm một mục nhật ký (mới nhất ở trên). Ghi rõ người làm để cuối kỳ tính tỷ lệ đóng góp.

## Bảng tiến độ

| # | Việc | Thư mục | Phụ trách | Trạng thái | Cập nhật |
|---|---|---|---|---|---|
| 0 | Tiền xử lý dữ liệu | `98_data/` (script và ghi chú ở `_bk/`, chỉ có ở máy Ngọc) | Ngọc | Xong (còn kiểm tra giấy phép trên Kaggle) | 23/11/2026 |
| 0 | Báo cáo tiến độ, chọn đề tài | `_bk/baocao_tiendo/` (chỉ có ở máy Ngọc) | Ngọc | Xong slide, kịch bản, danh mục tham khảo | 01/12/2026 |
| 1 | Phân loại (KNIME) | `01_phanloai/` | Ngọc | Chưa bắt đầu | 01/12/2026 |
| 2 | Gom nhóm (KNIME) | `02_gomnhom/` | Hằng | Chưa bắt đầu | 01/12/2026 |
| 3 | Dashboard (Looker Studio) | `03_dashboard/` | Hằng | Chưa bắt đầu | 01/12/2026 |
| 4 | Diễn giải luật cây (KNIME) | `04_dien_giai_luat/` | Chưa phân công | Chưa bắt đầu (chờ kỹ năng 1) | 01/12/2026 |
| 5 | Hồi quy (KNIME) | `05_hoiquy/` | Hằng | Chưa bắt đầu | 01/12/2026 |
| 6 | Phân tích khảo sát (AI) | `06_khaosat/` | Chưa phân công | Chưa bắt đầu (chưa chốt nguồn dữ liệu) | 01/12/2026 |
| 7 | Tìm mối liên hệ (AI) | `07_moilienhe/` | An | Chưa bắt đầu | 01/12/2026 |
| 8 | Báo cáo LaTeX | `99_report/baocao_latex/` | Cả nhóm | Có khung, chưa có nội dung | 01/12/2026 |

## Việc còn mở

- [ ] Phân công kỹ năng 4 và kỹ năng 6.
- [ ] Chốt nguồn dữ liệu kỹ năng 6: Google Form tự lập hay review khách sạn Việt Nam.
- [ ] Kiểm tra giấy phép trên trang Kaggle (mục B3 trong `_bk/ghi-chu-tien-xu-ly.md`).
- [ ] Điền công cụ nhóm dùng để chia sẻ dữ liệu (Drive, GitHub, Zalo...) vào mục Cam kết đạo đức.
- [ ] Thu thông tin thành viên cho trang cuối báo cáo: mã học viên, đơn vị công tác, ảnh.

## Nhật ký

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
