# HƯỚNG DẪN LÀM VIỆC — dành cho thành viên nhóm và AI hỗ trợ

> Thông tin đề tài, dữ liệu, cách làm 7 kỹ năng và outline báo cáo nằm trong **`tong-quan-de-tai.md`**.
> File này chỉ nói **cách làm việc**: mỗi người bắt đầu thế nào, giao việc cho AI ra sao, cần tuân theo quy tắc gì.
> Cập nhật: 03/12/2026

---

## 1. Dành cho thành viên

1. `git pull` để lấy bản mới nhất.
2. Xem phần việc của mình ở bảng tiến độ trong `AI-LOG.md`, rồi đọc kỹ năng tương ứng ở **mục 4 của `tong-quan-de-tai.md`**.
3. Làm việc trong đúng thư mục kỹ năng (`01_phanloai/` … `07_moilienhe/`), theo quy ước ở **mục 3 của file tổng quan**.
4. Làm xong, điền kết quả vào **mục 6 (Kết quả thu được) của file tổng quan** và ghi nhật ký vào `AI-LOG.md` (ngày, tên, việc đã làm). Nhật ký này dùng để tính tỷ lệ đóng góp.
5. Viết phần nhận xét trong `nhan-xet.md` của thư mục kỹ năng. Nội dung này sẽ được đưa vào báo cáo theo outline ở **mục 7 của file tổng quan**.
6. `git add` → `git commit` (ghi rõ việc đã làm) → `git pull` → `git push`.

## 2. Prompt mẫu để giao việc cho AI (Claude Code, Gemini, ChatGPT…)

Copy prompt dưới đây, thay phần trong `[...]`. Prompt chia theo các thành phần vai trò, ngữ cảnh, tài liệu đầu vào, nhiệm vụ, yêu cầu, định dạng đầu ra, đúng định dạng giảng viên yêu cầu (xem mục 6 của `yeu-cau-gv.md`).

```
# VAI TRÒ
Bạn là trợ lý phân tích dữ liệu cho bài tập nhóm môn Công nghệ số nâng cao (CT999, cao học).

# NGỮ CẢNH
- Đề tài: Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng.
- Tôi là người phụ trách [Kỹ năng N – tên kỹ năng].
- Báo cáo cuối kỳ viết bằng LaTeX như một bài báo khoa học, tiếng Việt.

# TÀI LIỆU ĐẦU VÀO (đọc trước khi làm)
- tong-quan-de-tai.md (thư mục gốc repo): thông tin đề tài, dữ liệu, cách làm từng kỹ năng, outline báo cáo. Đây là nguồn thông tin chính.
- huong-dan-lam-viec.md (thư mục gốc repo): quy tắc làm việc ở mục 3.
- [Tài liệu riêng của buổi này, nếu có: file trong ketqua/, ảnh trong hinh/, ...]

# NHIỆM VỤ
[Ví dụ: hướng dẫn tôi từng bước dựng workflow KNIME cho kỹ năng N / viết nhan-xet.md từ kết quả trong ketqua/ / viết phần LaTeX mục 4.x]

# YÊU CẦU
- Làm đúng phạm vi, đầu vào, đầu ra của kỹ năng N trong mục 4 của file tổng quan.
- Mọi số liệu phải lấy từ kết quả thật (file trong ketqua/ hoặc ảnh chụp), không bịa số. Chưa có kết quả thì ghi "chưa có".
- Chỉ trích dẫn tài liệu có trong mục 8 của file tổng quan (APA 7). Cần nguồn mới thì phải từ 2021 trở đi và ghi rõ link để tôi kiểm tra.
- Viết tiếng Việt, tên file không dấu, lưu đúng thư mục theo mục 3 của file tổng quan.

# ĐỊNH DẠNG ĐẦU RA
- [Ví dụ: các bước đánh số, mỗi bước có tên node KNIME và cấu hình / file nhan-xet.md / đoạn mã LaTeX]
- Ghi rõ file nào đã tạo hoặc sửa, nằm ở thư mục nào.
- Cuối buổi, nhắc tôi cập nhật AI-LOG.md và mục 6 của file tổng quan.
```

## 3. Quy tắc cho AI khi làm việc trong repo này

- Ngôn ngữ báo cáo: **tiếng Việt**; tên file và thư mục: **không dấu**.
- **Không sửa** `98_data/hotel_bookings_clean.csv`. Mọi lọc hay biến đổi phải làm trong KNIME hoặc script riêng, rồi ghi lại các bước.
- **Không bịa** số liệu, trích dẫn hay link. Chưa chạy thì ghi "chưa có".
- Prompt nào dùng để ra kết quả chính đều phải lưu thành `prompts/P<n>_<ten>.txt` (mẫu ở mục 3 của file tổng quan), vì giảng viên yêu cầu minh họa prompt.
- **Tên thành viên chỉ ghi trong `AI-LOG.md`.** Không ghi tên người làm trong prompt (`prompts/P*.txt`), README kỹ năng, `nhan-xet.md`, mục 6 của file tổng quan hay bất kỳ file kết quả nào. Trang bìa báo cáo LaTeX là ngoại lệ.
- Ảnh đặt tên có số thứ tự (`hinh/01_workflow.png`, `hinh/02_cay.png`…), để chèn vào LaTeX cho dễ.
- Chỉ sửa file trong phạm vi phần việc của mình. Muốn sửa file chung (`tong-quan-de-tai.md`, `main.tex`, `references.bib`) thì sửa đúng mục liên quan, không viết lại cả file.
- **AI chỉ được commit, không được push.** Push là việc của thành viên: người push chịu trách nhiệm cuối cùng nên phải tự kiểm tra lại commit (`git show`, `git log`) trước khi `git push`.
