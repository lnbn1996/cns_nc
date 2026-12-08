# TỔNG QUAN ĐỀ TÀI — Bài tập nhóm cuối kỳ CT999

> Thông tin đề tài: đề bài, dữ liệu, cách làm 7 kỹ năng, bộ câu hỏi khảo sát, kết quả, outline báo cáo và tài liệu tham khảo.
> Cách làm việc và prompt mẫu cho AI: xem `huong-dan-lam-viec.md`.
> Cập nhật: 02/12/2026

---

## 1. Thông tin chung

### 1.1. Môn học và đề bài

- **Môn:** Công nghệ số nâng cao, mã **CT999**, chương trình cao học, Trường CNTT&TT, Đại học Cần Thơ.
- **Đề bài:** `docs/BTH-nhom.pdf` (ngoài repo, ở máy của một thành viên), tóm tắt như sau:
  - Chọn 1 lĩnh vực trong A (Giáo dục), B (Đô thị thông minh), C (Y tế thông minh). Nhóm chọn **D (lĩnh vực tự chọn)**, được phép nếu đáp ứng đủ các yêu cầu như A–C.
  - Làm **đủ 7 bài toán**. Giảng viên đã xác nhận phải làm cả 7 bài.
  - Báo cáo soạn bằng **LaTeX**, trình bày như một báo cáo khoa học.
  - Mô tả **công cụ làm việc nhóm** (Google Drive, GitHub, Zalo/Teams…) và **quy trình chia sẻ dữ liệu an toàn**.
  - Có mục **Cam kết đạo đức**: nêu nguồn và giấy phép dữ liệu, khẳng định không dùng dữ liệu cá nhân nhạy cảm, mô tả việc ẩn danh hóa.
  - Trích dẫn theo quy định và **minh họa prompt** đã dùng để tạo kết quả chính.
  - Mục "Nội dung chung" của đề: đưa vào báo cáo các công việc nhóm đã làm tại lớp.
  - Tên công cụ trong đề chỉ là gợi ý. Giảng viên **không khuyến khích công cụ trả tiền**. Với cao học, cần **so sánh điểm mạnh và điểm yếu của công cụ** để chọn phương án tốt nhất.
- **Yêu cầu thêm của giảng viên** (chi tiết ở `yeu-cau-gv.md`):
  - Hơn 90% trích dẫn thuộc **5 năm gần đây** (từ 2021), kiểu **APA**.
  - Mô tả rõ mọi prompt, cách thu thập dữ liệu và mã nguồn. Source code, dữ liệu, báo cáo và file liên quan **nén chung một file zip**.
  - **Trang cuối** báo cáo ghi tỷ lệ đóng góp của từng thành viên (ví dụ `m2827228-NguyenVanA: 30%: làm phần…`). Tỷ lệ này quyết định điểm cá nhân. Kèm giới thiệu và ảnh từng thành viên (đơn vị công tác…).
  - **Càng nhiều ảnh trực quan càng tốt.**
  - Dữ liệu tối thiểu **5 MB**.

### 1.2. Đề tài

- **Tên tiếng Việt:** Khai thác dữ liệu đặt phòng khách sạn để hiểu hành vi khách hàng: dự đoán hủy phòng, phân khúc khách hàng, mô hình hóa giá phòng và nhu cầu theo mùa
- **Tên tiếng Anh:** *Mining Hotel Booking Data to Understand Customer Behavior: Cancellation Prediction, Customer Segmentation, Room Price Modeling and Seasonal Demand*
- **Lĩnh vực:** D – Du lịch, khách sạn thông minh (tự chọn).
- **Bốn câu hỏi nghiên cứu:**
  1. **Dự đoán hủy phòng:** yếu tố nào làm một lượt đặt dễ bị hủy? (kỹ năng 1, 4)
  2. **Phân khúc khách hàng:** khách chia thành những nhóm nào theo hành vi đặt phòng? (kỹ năng 2)
  3. **Mô hình hóa giá phòng:** giá phòng trung bình mỗi đêm (ADR) phụ thuộc vào gì? (kỹ năng 5)
  4. **Nhu cầu theo mùa:** lượt đặt, tỷ lệ hủy và giá thay đổi ra sao theo thời gian? (kỹ năng 3)
  - Bổ sung: hành vi và thái độ tự khai của người Việt khi đặt, hủy phòng (kỹ năng 6), và các mối liên hệ ẩn giữa các yếu tố (kỹ năng 7).
- **Lý do đề tài đáp ứng mục D** (cần nêu trong Chương 1):
  - đủ 7 bài toán với đúng loại công cụ của đề (KNIME, Looker Studio, AI);
  - dữ liệu thật, lớn (17 MB), có giấy phép mở và đã ẩn danh từ nguồn, nên rủi ro đạo đức thấp;
  - bài toán có ý nghĩa thực tiễn cho quản trị doanh thu khách sạn.

### 1.3. Các phần việc

| # | Nội dung | Thư mục |
|---|---|---|
| 0 | Tiền xử lý dữ liệu, báo cáo tiến độ, danh mục tham khảo | `98_data/` |
| 1 | Phân loại – Decision Tree (KNIME) | `01_phanloai/` |
| 2 | Gom nhóm – k-Means (KNIME) | `02_gomnhom/` |
| 3 | Dashboard xu hướng (Looker Studio) | `03_dashboard/` |
| 4 | Diễn giải luật cây quyết định (KNIME) | `04_dien_giai_luat/` |
| 5 | Hồi quy giá phòng (KNIME) | `05_hoiquy/` |
| 6 | Phân tích khảo sát (Google Form + AI) | `06_khaosat/` |
| 7 | Tìm mối liên hệ (AI) | `07_moilienhe/` |
| 8 | Báo cáo LaTeX | `99_report/baocao_latex/` |

Thông tin cần thu từ mỗi thành viên cho bìa và trang cuối: họ tên đầy đủ, **mã số học viên**, đơn vị công tác, ảnh chân dung, 2–3 dòng giới thiệu.

---

## 2. Dữ liệu

### 2.1. Nguồn và giấy phép

- **Bộ dữ liệu:** *Hotel Booking Demand*. Tải từ Kaggle: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Bài báo gốc:** Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
- **Giấy phép:** **CC BY 4.0**. Bài báo gốc ghi CC BY (đã xác nhận). Trang Kaggle cũng ghi CC BY 4.0, nhưng nhóm còn phải tự mở trang để kiểm tra lại.
- **Ẩn danh:** theo tác giả, mọi trường định danh khách sạn và khách hàng đã bị xóa; mã đại lý, mã công ty và loại phòng được mã hóa "for anonymity reasons". Dữ liệu không có họ tên, liên hệ hay thông tin thanh toán.
- **Quy mô gốc:** 119.390 lượt đặt, 32 cột, 16,9 MB. Gồm 2 khách sạn ở Bồ Đào Nha: City Hotel (Lisbon) và Resort Hotel (Algarve). Ngày đến từ 01/07/2015 đến 31/08/2017.

### 2.2. File dùng chung: `98_data/hotel_bookings_clean.csv`

- **119.203 dòng, 35 cột, 17,3 MB.** Mã hóa UTF-8, phân cách bằng dấu phẩy, ngày dạng `YYYY-MM-DD`.
- Tạo ngày 23/11/2026 bằng script `98_data/tien_xu_ly.py` từ file gốc `98_data/hotel_bookings.csv.zip` (bản tải từ Kaggle, 1,3 MB nén, nộp kèm). Chạy lại script sẽ ghi đè file sạch; kết quả chạy lại ngày 08/12/2026 trùng khớp hoàn toàn với file hiện tại.
- **Các bước tiền xử lý** (dùng cho mục 3.3 báo cáo):

| # | Bước | Lý do | Ảnh hưởng |
|---|---|---|---|
| 1 | Loại `reservation_status`, `reservation_status_date` | Rò rỉ nhãn: trạng thái "Canceled" chính là nhãn | −2 cột |
| 2 | Loại `company` | Thiếu 94% giá trị | −1 cột |
| 3 | `children` thiếu → 0 | Chỉ 4 dòng | — |
| 4 | `country` thiếu → `Unknown` | Giữ dòng, không đoán quốc gia | — |
| 5 | `agent` thiếu → `None`, đổi sang kiểu chuỗi | Thiếu nghĩa là không qua đại lý; mã đại lý là nhãn, không phải số | — |
| 6 | `meal`: `Undefined` → `SC` | Bài báo gốc: Undefined và SC đều là không có gói ăn | 1.169 dòng đổi nhãn |
| 7 | Loại dòng có `market_segment`/`distribution_channel` = `Undefined` | Lỗi nhập, quá ít để thành nhóm | −5 dòng |
| 8 | Loại dòng có tổng số khách = 0 | Lượt đặt không có khách là lỗi dữ liệu | −180 dòng |
| 9 | Loại dòng có `adr` < 0 hoặc > 1000 | Hai ngoại lai: −6,38 và 5.400 | −2 dòng |
| 10 | Tạo 6 cột mới (xem bảng 2.3) | Phục vụ Looker Studio, gom nhóm, hồi quy | +6 cột |

- **Giữ lại có chủ ý:**
  - 32.246 dòng trùng hoàn toàn. Dữ liệu không có mã lượt đặt, nên các dòng giống nhau có thể là nhiều phòng thật của cùng một đoàn. Nêu điểm này trong báo cáo.
  - 1.810 dòng `adr` = 0 (phòng tặng…) và 645 dòng `total_nights` = 0 (thuê trong ngày).

### 2.3. Mô tả cột

| Cột | Ý nghĩa | Kiểu |
|---|---|---|
| `hotel` | City Hotel hoặc Resort Hotel | chuỗi |
| `is_canceled` | **Nhãn**: 1 = hủy, 0 = không hủy | số (0/1) |
| `lead_time` | Số ngày từ lúc đặt đến ngày đến | số |
| `arrival_date_year` / `_month` / `_week_number` / `_day_of_month` | Năm, tháng (tên tiếng Anh), tuần (1–53), ngày đến | số/chuỗi |
| `stays_in_weekend_nights` / `stays_in_week_nights` | Số đêm cuối tuần / ngày thường | số |
| `adults`, `children`, `babies` | Số người lớn, trẻ em, em bé | số |
| `meal` | Gói ăn: BB (bữa sáng), HB (2 bữa), FB (3 bữa), SC (không có) | chuỗi |
| `country` | Quốc gia (ISO 3166-1 alpha-3), `Unknown` nếu thiếu | chuỗi |
| `market_segment` | Phân khúc thị trường (Online TA, Offline TA/TO, Direct, Groups, Corporate…) | chuỗi |
| `distribution_channel` | Kênh phân phối | chuỗi |
| `is_repeated_guest` | 1 = khách quay lại | số |
| `previous_cancellations` | Số lượt khách đã hủy trước đó | số |
| `previous_bookings_not_canceled` | Số lượt khách không hủy trước đó | số |
| `reserved_room_type` | Mã loại phòng đã đặt (ẩn danh) | chuỗi |
| `assigned_room_type` | Mã loại phòng được giao (**rò rỉ nhãn**, không dùng cho phân loại) | chuỗi |
| `booking_changes` | Số lần sửa lượt đặt (cập nhật đến lúc nhận phòng hoặc hủy) | số |
| `deposit_type` | No Deposit, Non Refund, Refundable | chuỗi |
| `agent` | Mã đại lý (ẩn danh), `None` = không qua đại lý | chuỗi |
| `days_in_waiting_list` | Số ngày trong danh sách chờ | số |
| `customer_type` | Transient, Transient-Party, Contract, Group | chuỗi |
| `adr` | Giá phòng trung bình mỗi đêm (EUR) | số |
| `required_car_parking_spaces` | Số chỗ đỗ xe yêu cầu | số |
| `total_of_special_requests` | Số yêu cầu đặc biệt | số |
| `arrival_month_num` | [Tạo thêm] Tháng đến, 1–12 | số |
| `arrival_date` | [Tạo thêm] Ngày đến `YYYY-MM-DD` (trường thời gian cho Looker Studio) | chuỗi/ngày |
| `season` | [Tạo thêm] Mùa: `Xuan` (3–5), `He` (6–8), `Thu` (9–11), `Dong` (12–2) | chuỗi |
| `total_nights` | [Tạo thêm] Tổng số đêm = đêm cuối tuần + đêm ngày thường | số |
| `total_guests` | [Tạo thêm] Tổng số khách = người lớn + trẻ em + em bé | số |
| `revenue_est` | [Tạo thêm] Doanh thu ước tính = `adr` × `total_nights` | số |

### 2.4. Số liệu nhanh (dùng để đối chiếu kết quả)

- Tỷ lệ hủy chung là **37,1%**: City Hotel 41,8% (79.158 lượt), Resort Hotel 27,8% (40.045 lượt).
- `adr`: trung bình 101,9; trung vị 95,0; độ lệch chuẩn 48,0; giá trị nhỏ nhất 0, lớn nhất 510.
- `deposit_type = Non Refund` hủy **99,4%**. Điều này nghe ngược đời, nhưng là đặc điểm đã biết của bộ dữ liệu; cần bàn trong báo cáo.
- `lead_time` > 365 ngày hủy **67,7%**; ≤ 7 ngày chỉ hủy **9,6%**.
- Lượt có phòng được giao khác phòng đã đặt chỉ hủy 5,4%, các lượt còn lại hủy 41,6%. Đây là bằng chứng `assigned_room_type` rò rỉ nhãn.

---

## 3. Cấu trúc repo và quy ước

```
assignment/                    (gốc repo GitHub)
├── tong-quan-de-tai.md        # FILE NÀY – thông tin đề tài
├── huong-dan-lam-viec.md      # cách làm việc, prompt mẫu và quy tắc cho AI
├── AI-LOG.md                  # bảng tiến độ + nhật ký (mới nhất ở trên), dùng tính % đóng góp
├── README.md                  # giới thiệu ngắn
├── yeu-cau-gv.md              # yêu cầu trình bày của giảng viên
├── 01_phanloai/               # kỹ năng 1 – Phân loại
├── 02_gomnhom/                # kỹ năng 2 – Gom nhóm
├── 03_dashboard/              # kỹ năng 3 – Dashboard xu hướng
├── 04_dien_giai_luat/         # kỹ năng 4 – Diễn giải luật cây
├── 05_hoiquy/                 # kỹ năng 5 – Hồi quy
├── 06_khaosat/                # kỹ năng 6 – Phân tích khảo sát
├── 07_moilienhe/              # kỹ năng 7 – Tìm mối liên hệ
├── 98_data/
│   └── hotel_bookings_clean.csv   # dữ liệu đã tiền xử lý, dùng chung
└── 99_report/
    └── baocao_latex/          # báo cáo LaTeX (mẫu QĐ 1799 ĐHCT, XeLaTeX)
        ├── main.tex           # file biên dịch chính
        ├── references.bib     # tài liệu tham khảo
        ├── 00_frontmatter/    # bìa, tóm tắt, abstract, danh mục viết tắt
        ├── chapters/          # ch01_gioithieu … ch05_ket_luan
        ├── appendices/        # phụ lục
        └── images/            # logo, hình dùng trong báo cáo
```

Trong mỗi thư mục kỹ năng:

```
0N_.../
├── README.md      # trạng thái
├── workflow/      # .knwf (KNIME: File > Export Workflow), link dashboard, mã nguồn
├── hinh/          # ảnh chụp: 01_..., 02_... (PNG, rõ chữ)
├── prompts/       # P<n>_<ten>.txt – nguyên văn prompt + công cụ + ngày dùng
├── ketqua/        # bảng số xuất ra (.csv/.xlsx)
└── nhan-xet.md    # diễn giải kết quả, viết sẵn để đưa vào báo cáo
```

**Mẫu `prompts/P<n>_<ten>.txt`:**

```
Công cụ: [tên và phiên bản, ví dụ Gemini 2.x / Julius AI – ghi rõ bản miễn phí]   Ngày: dd/mm/yyyy
Mục đích: [...]
File đính kèm: [...]
--- PROMPT ---
[nguyên văn]
--- GHI CHÚ KẾT QUẢ ---
[AI trả lời gì; đã kiểm chứng ra sao; ảnh chụp ở hinh/xx_...png]
```

**Nguyên tắc thiết kế prompt** (theo bài giảng, cần thể hiện trong báo cáo):
1. Xác định **vai trò** và **bối cảnh**.
2. Cung cấp **ngữ cảnh**: mô tả dữ liệu, cột, mục tiêu.
3. Đưa 1–2 **ví dụ mẫu** (few-shot) khi cần định dạng đầu ra.
4. Yêu cầu nêu **chuỗi suy luận**, để biết vì sao AI ra kết quả đó.
5. Yêu cầu **đánh dấu (tô màu, in đậm)** phần do AI suy luận, phân biệt với phần tính từ dữ liệu.

---

## 4. Bảy kỹ năng – cách làm và đầu ra

Mỗi kỹ năng gồm: mục tiêu, đầu vào, các bước, **đầu ra bắt buộc** (checklist), cách kiểm tra, ảnh cần chụp, và mục báo cáo nhận nội dung.

**So sánh công cụ (bắt buộc với cao học):** mỗi nhóm kỹ năng so sánh ít nhất 2 công cụ trên cùng dữ liệu, theo cùng tiêu chí:
- kết quả có chính xác, tái lập được không;
- thời gian và công sức;
- khả năng giải thích;
- giới hạn dung lượng;
- chi phí;
- bảo mật khi tải dữ liệu lên.

| Kỹ năng | Công cụ chính | Công cụ đối chiếu (gợi ý) |
|---|---|---|
| 1, 2, 4, 5 | KNIME (không cần code) | Python scikit-learn (có thể nhờ AI viết code) |
| 3 | Looker Studio | Python matplotlib/plotly, hoặc Power BI Desktop (miễn phí) |
| 6, 7 | Gemini (bản miễn phí) | Julius AI (bản miễn phí) |

---

### Kỹ năng 1 – Phân loại nguy cơ hủy phòng (KNIME, Decision Tree)

- **Mục tiêu:** dự đoán `is_canceled` (1 = hủy, 0 = không hủy).
- **Đầu vào gợi ý:** `lead_time`, `deposit_type`, `market_segment`, `previous_cancellations`, `customer_type`, `total_of_special_requests`, `required_car_parking_spaces`, `hotel`, `adr`. Có thể thêm `is_repeated_guest`, `distribution_channel`, `season`.
- **Không dùng:**
  - `assigned_room_type` (rò rỉ nhãn);
  - `arrival_date_year` (mô hình không áp dụng được cho năm khác);
  - `booking_changes` và `days_in_waiting_list`: chỉ dùng nếu ghi rõ lý do, vì hai cột này cập nhật đến lúc nhận phòng hoặc hủy.
- **Workflow KNIME:**
  1. **CSV Reader**: đọc `98_data/hotel_bookings_clean.csv`.
  2. **Number To String** cho `is_canceled`. Decision Tree Learner cần nhãn dạng chuỗi (nominal), và đây là lỗi hay gặp.
  3. **Column Filter**: giữ các cột đầu vào và nhãn.
  4. **Partitioning**: 70/30, chọn *Stratified sampling* theo `is_canceled`, **đặt random seed cố định** (ví dụ 42) để tái lập được.
  5. **Decision Tree Learner**: chọn Gini, pruning MDL, và tăng *Min number records per node* (ví dụ 200–1000) để cây đủ nhỏ, đọc được.
  6. **Decision Tree Predictor** trên tập kiểm tra.
  7. **Scorer**: ra ma trận nhầm lẫn, accuracy, Cohen's kappa, precision, recall, F1 theo lớp.
  8. Nếu kịp: **ROC Curve** (cần bật xuất xác suất ở Predictor).
- **Đầu ra bắt buộc:**
  - [ ] `workflow/phanloai.knwf`
  - [ ] Ảnh: workflow, cấu hình Learner, cây (Decision Tree View), ma trận nhầm lẫn, bảng chỉ số
  - [ ] `ketqua/chi_so.csv` (accuracy, precision, recall, F1 từng lớp)
  - [ ] Đối chiếu với Python `DecisionTreeClassifier` cùng tham số (tùy chọn, phục vụ so sánh công cụ)
  - [ ] `nhan-xet.md`: biến ở nút gốc, độ chính xác, lỗi chủ yếu nằm ở lớp nào
- **Kiểm tra:** cây gần như chắc chắn tách sớm ở `deposit_type` và `lead_time` (xem mục 2.4). Accuracy dưới 63% (tức là kém hơn đoán "không hủy" cho mọi lượt) thì phải xem lại.
- **Vào báo cáo:** mục 3.5.1 (thiết kế) và 4.2 (kết quả).

### Kỹ năng 2 – Gom nhóm khách hàng (KNIME, k-Means)

- **Mục tiêu:** phân khúc khách theo hành vi đặt phòng.
- **Đầu vào:** `lead_time`, `total_nights`, `total_guests`, `adr`, `total_of_special_requests`. Có thể thêm `is_repeated_guest`; ghi rõ nếu thêm.
- **Workflow KNIME:**
  1. **CSV Reader**.
  2. **Column Filter**.
  3. Có thể dùng **Row Filter** bỏ dòng `adr` = 0; ghi rõ nếu dùng.
  4. **Normalizer** (min-max hoặc z-score). Bước này bắt buộc vì `lead_time` (0–737) và `adr` (0–510) có thang đo lớn hơn nhiều so với số yêu cầu đặc biệt (0–5).
  5. **k-Means** với k = 3, 4, 5, 6.
  6. **Silhouette Coefficient**. Chạy trên mẫu 5.000–10.000 dòng (node **Row Sampling**), vì tính trên 119 nghìn dòng rất chậm. Kèm đồ thị khuỷu tay (elbow).
  7. Chọn k. Dùng **Denormalizer** hoặc nối lại cột gốc, rồi **GroupBy** theo cluster: tính trung bình từng biến, số lượt, **tỷ lệ hủy** và tỷ lệ City/Resort của mỗi nhóm.
  8. Biểu đồ so sánh nhóm: Bar Chart hoặc Box Plot, và Scatter Plot (ví dụ `lead_time` theo `adr`, tô màu theo nhóm).
- **Đầu ra bắt buộc:**
  - [ ] `workflow/gomnhom.knwf`
  - [ ] Bảng Silhouette/SSE theo k và ảnh đồ thị chọn k
  - [ ] `ketqua/dac_diem_nhom.csv`: trung bình từng biến, số lượt, tỷ lệ hủy của mỗi nhóm
  - [ ] Ảnh biểu đồ so sánh nhóm (ít nhất 2 ảnh)
  - [ ] Tên gọi và diễn giải từng nhóm (ví dụ "khách đặt sớm, ở dài", "khách gia đình, giá cao", "khách lẻ đặt sát ngày")
- **Vào báo cáo:** mục 3.5.2 và 4.3.

### Kỹ năng 3 – Dashboard xu hướng (Looker Studio)

- **Mục tiêu:** theo dõi lượt đặt, tỷ lệ hủy và giá phòng theo thời gian; so sánh City Hotel với Resort Hotel; nhìn ra nhu cầu theo mùa.
- **Nguồn dữ liệu:** tải CSV lên Looker Studio (File upload) hoặc nhập vào Google Sheets rồi kết nối. Đặt kiểu của `arrival_date` là **Date**.
- **Thành phần:**
  - **Scorecard:**
    - tổng lượt đặt (Record Count);
    - tỷ lệ hủy, là trường tính toán `AVG(is_canceled)` định dạng %;
    - ADR trung bình;
    - doanh thu ước tính (tùy chọn), là `SUM(revenue_est)` của các lượt không hủy;
    - doanh thu mất do hủy (tùy chọn).
  - **Line chart** theo **tháng** (`arrival_date` chọn mức Year Month), **tách theo `hotel`**:
    1. số lượt đặt;
    2. tỷ lệ hủy;
    3. ADR trung bình.
  - **Bộ lọc** (Control): `hotel`, `season`, khoảng ngày.
  - Có thể thêm: biểu đồ cột theo `season` hoặc `market_segment`, bảng hoặc bản đồ theo `country`.
- **Lưu ý:** năm 2015 chỉ có tháng 7–12 và năm 2017 chỉ có tháng 1–8. Khi so theo năm phải ghi rõ; tốt nhất so theo tháng.
- **Đầu ra bắt buộc:**
  - [ ] Link dashboard ở chế độ xem (Share > anyone with link can view), lưu trong `workflow/link_dashboard.txt`
  - [ ] Ảnh chụp toàn trang và ảnh từng biểu đồ
  - [ ] Bảng mô tả chỉ số: tên, công thức, ý nghĩa
  - [ ] `nhan-xet.md`: tháng cao điểm, mùa có ADR cao nhất, khác biệt City/Resort, xu hướng tỷ lệ hủy
- **Vào báo cáo:** mục 3.5.3 và 4.4.

### Kỹ năng 4 – Diễn giải luật cây quyết định (KNIME)

- **Phụ thuộc:** cần cây của kỹ năng 1 (dùng file `01_phanloai/workflow/phanloai.knwf`).
- **Mục tiêu:** giải thích vì sao khách hủy, bằng **các luật quyết định dạng NẾU… THÌ… trích từ cây quyết định, kèm tỷ lệ hủy và số lượt đặt của mỗi luật**. Dùng đúng cách gọi này trong báo cáo và slide; không dùng "luật nguy cơ hủy bằng lời", vì giảng viên thấy cách gọi đó mơ hồ (`yeu-cau-gv.md`, nhận xét 4).
- **Các bước:**
  1. Mở cây bằng **Decision Tree View**, phân tích nút gốc và các lần tách đầu tiên.
  2. Dùng node **Decision Tree to Ruleset** (kiểm tra lại tên node trong KNIME) để xuất toàn bộ luật ra bảng.
  3. Mỗi luật lấy: điều kiện, lớp dự đoán, số lượt ở lá, tỷ lệ hủy ở lá.
  4. Chọn **5–8 luật** có nhiều lượt và tỷ lệ hủy rất cao hoặc rất thấp.
  5. Viết lại theo mẫu cố định: "**NẾU** [điều kiện] **THÌ** [dự đoán], tỷ lệ hủy X%, áp dụng cho N lượt đặt (Y% tập huấn luyện)". Ví dụ: "NẾU loại đặt cọc = Không hoàn tiền THÌ hủy, tỷ lệ hủy 99,4%, áp dụng cho 10.179 lượt đặt".
  6. **Mức quan trọng của đặc trưng:** KNIME Decision Tree không có sẵn chỉ số này. Có thể đếm số lần và độ sâu mỗi biến được dùng để tách, hoặc chạy **Random Forest Learner** và xem *attribute statistics*, hoặc tính bằng Python `feature_importances_`. Ghi rõ đã dùng cách nào. Đây cũng là một phương pháp đo mối liên hệ mà kỹ năng 7 cần lược khảo (nhận xét 3).
  7. Kiểm tra tính hợp lý của từng luật:
     - đối chiếu mục 2.4 và các nghiên cứu ở mục 8;
     - **tính lại từng luật trên tập kiểm tra 30%** (xuất tập kiểm tra bằng CSV Writer từ cổng dưới của Table Partitioner) để chứng minh luật không chỉ đúng trên tập huấn luyện.
  8. **Số liệu chứng minh cho khuyến nghị** (nhận xét 5): với mỗi luật dùng làm khuyến nghị, phân tích thêm theo nhóm và theo thời gian. Ví dụ, chia lượt Non Refund theo `market_segment`, `customer_type`, `agent`, `lead_time`, tháng đến; chia tỷ lệ hủy theo mức `lead_time`. Không đưa khuyến nghị chung chung.
- **Mô tả phương pháp trong báo cáo** (mục 3.5.4): mỗi đường đi từ nút gốc đến một lá là một luật; điều kiện là các phép tách trên đường đi, kết luận là lớp đa số ở lá; tỷ lệ hủy và số lượt lấy từ phân bố lớp ở lá (tập huấn luyện); chọn luật theo hai tiêu chí là nhiều lượt đặt và tỷ lệ hủy rất cao hoặc rất thấp. Nên có hình sơ đồ minh họa cách đọc một nhánh thành luật.
- **Đầu ra bắt buộc:**
  - [ ] `workflow/dien_giai_luat.knwf`
  - [ ] `ketqua/bang_luat.csv`: mã luật, điều kiện NẾU (tiếng Việt), dự đoán THÌ, số lượt, tỷ lệ hủy, % trên tổng, tỷ lệ hủy trên tập kiểm tra
  - [ ] Ảnh cây với nhánh quan trọng được đánh dấu, ảnh bảng luật, hình sơ đồ cách đọc nhánh thành luật
  - [ ] Bảng hoặc biểu đồ mức quan trọng đặc trưng, ghi rõ cách tính
  - [ ] Biểu đồ tỷ lệ hủy và số lượt theo từng luật (càng nhiều ảnh trực quan càng tốt)
  - [ ] 5–8 luật NẾU… THÌ…, mỗi luật kèm **khuyến nghị cho khách sạn** có số liệu chứng minh. Tách khuyến nghị theo **từng khách** (dùng làm cờ nguy cơ cho từng lượt đặt, nối với kỹ năng 1) và theo **từng nhóm khách** (theo phân khúc thị trường; đối chiếu nhóm của kỹ năng 2 khi có). Ví dụ: chính sách đặt cọc, nhắc khách đặt sớm, ưu tiên kênh trực tiếp.
  - [ ] Thảo luận nghịch lý "Non Refund hủy 99%" (có thể do đặt hàng loạt qua đại lý hoặc nhóm), kèm bảng chia nhỏ theo nhóm làm bằng chứng
  - [ ] Prompt (nếu dùng AI) lưu ở `prompts/`, ghi đủ 6 thành phần theo nhận xét 6: vai trò, ngữ cảnh, dữ liệu đầu vào, nhiệm vụ, định dạng đầu ra, ràng buộc và ví dụ. Code Python (nếu có) lưu ở `python/`.
- **Vào báo cáo:** mục 3.5.4 và 4.5.

### Kỹ năng 5 – Hồi quy giá phòng ADR (KNIME, Linear Regression)

- **Mục tiêu:** dự đoán `adr`.
- **Đầu vào:** `lead_time`, `total_nights`, `adults`, `children`, `arrival_date_week_number` hoặc `season`/`arrival_month_num`, `hotel`, `reserved_room_type`, `meal`. Có thể thêm `market_segment`, `customer_type`.
- **Lọc trước:** `adr` > 0 và `total_nights` > 0. Nên lọc thêm `is_canceled` = 0 để dự đoán giá của lượt thật sự lưu trú. **Ghi rõ lựa chọn.**
- **Workflow KNIME:**
  1. **CSV Reader**.
  2. **Row Filter**.
  3. **Column Filter**.
  4. **Partitioning** 70/30, có seed.
  5. **Linear Regression Learner**: biến định danh tự tạo biến giả (dummy); kiểm tra lại trong bảng hệ số.
  6. **Regression Predictor**.
  7. **Numeric Scorer**: R², MAE, RMSE.
  8. **Scatter Plot**: giá trị thật theo giá trị dự đoán.
- **Mở rộng (để so sánh):** thêm **Simple Regression Tree** hoặc **Random Forest Regression** trong KNIME. Hồi quy tuyến tính thường cho R² thấp vì giá theo mùa là quan hệ phi tuyến; đây là điểm thảo luận tốt.
- **Đầu ra bắt buộc:**
  - [x] `workflow/hoiquy.knwf`
  - [x] `ketqua/he_so.csv` (hệ số, p-value) và `ketqua/chi_so.csv` (R², RMSE, MAE)
  - [x] Ảnh: workflow, bảng hệ số, biểu đồ giá trị thật theo dự đoán, biểu đồ phần dư (nếu có)
  - [x] `nhan-xet.md`: biến nào đẩy giá lên hay xuống, mô hình giải thích được bao nhiêu phần trăm biến động
- **Vào báo cáo:** mục 3.5.5 và 4.6.

### Kỹ năng 6 – Phân tích khảo sát (Google Form + AI)

- **Mục tiêu:** hiểu hành vi và thái độ đặt, hủy phòng của người Việt (tự khai), để bổ sung cho dữ liệu Bồ Đào Nha. Hai nguồn **chỉ so sánh ở mức xu hướng**, không ghép chung bảng.
- **Còn mở:** chốt dùng Google Form tự lập (đề xuất) hay dữ liệu review khách sạn Việt Nam.
- **Thu thập:**
  - Google Form ẩn danh theo **bộ câu hỏi ở mục 5**;
  - **tắt thu thập email, không yêu cầu đăng nhập**;
  - mục tiêu **≥ 50 phản hồi**, mẫu thuận tiện (lớp, bạn bè, đồng nghiệp).
- **Các bước:**
  1. Thu phản hồi. Lưu link Form và ảnh chụp Form.
  2. Xuất Google Sheet sang CSV, **xóa cột dấu thời gian**, lưu `ketqua/phan_hoi_an_danh.csv`.
  3. Tải CSV lên **Gemini** (và **Julius AI** để so sánh) với prompt có vai trò, ngữ cảnh, yêu cầu suy luận: bảng tần suất, biểu đồ tròn và cột, điểm trung bình Likert, phân tích câu mở theo chủ đề.
  4. **Kiểm chứng:** tự đếm lại bằng Pivot table trên Google Sheets hoặc Python, rồi ghi lại chỗ AI đúng hoặc sai.
  5. Đối chiếu với dữ liệu khách sạn: thời gian đặt trước, kênh đặt, lý do hủy, mùa.
- **Đầu ra bắt buộc:**
  - [ ] Link Form và ảnh Form (`hinh/01_form.png`)
  - [ ] `ketqua/phan_hoi_an_danh.csv`
  - [ ] `prompts/P1_...txt`, `P2_...txt`… (nguyên văn)
  - [ ] Biểu đồ do AI tạo (≥ 4 ảnh) và ảnh chụp hội thoại AI
  - [ ] Bảng kiểm chứng: số AI đưa ra so với số tự đếm
  - [ ] So sánh Gemini và Julius AI trên cùng prompt
- **Prompt mẫu (P1):**

```
Vai trò: Bạn là chuyên viên phân tích dữ liệu khảo sát trong ngành du lịch – khách sạn.
Bối cảnh: File CSV đính kèm là [N] phản hồi ẩn danh của khảo sát "Thói quen đặt phòng khách sạn" (14 câu, mô tả cột bên dưới).
[dán danh sách câu hỏi và kiểu trả lời]
Yêu cầu:
1. Làm sạch: liệt kê số phản hồi hợp lệ, xử lý ô trống, tách câu chọn nhiều đáp án.
2. Bảng tần suất và % cho mỗi câu; điểm trung bình, độ lệch chuẩn cho câu Likert 1–5.
3. Vẽ biểu đồ tròn cho câu 4, 6, 7; biểu đồ cột ngang cho câu 5, 8, 11; biểu đồ cột cho ma trận câu 10.
4. Nhóm câu trả lời mở (câu 14) thành 3–6 chủ đề, mỗi chủ đề kèm số lượt và 1 trích dẫn ví dụ.
5. Trình bày chuỗi suy luận ngắn cho từng nhận xét; **in đậm** những nhận định là suy luận, không phải số đếm trực tiếp.
Định dạng ví dụ cho một câu: "Câu 4 – Thời gian đặt trước: 8–30 ngày 42% (21/50) …"
```

- **Vào báo cáo:** mục 3.6 và 4.7. Bộ câu hỏi đưa vào Phụ lục A.

### Kỹ năng 7 – Tìm mối liên hệ (AI)

- **Mục tiêu:** phát hiện và **kiểm chứng** các mối liên hệ giữa các yếu tố.
- **Đầu vào:** `98_data/hotel_bookings_clean.csv` (không có dữ liệu cá nhân) và CSV khảo sát của kỹ năng 6. File 17 MB có thể vượt giới hạn tải lên của bản miễn phí Gemini/Julius; nếu vậy, lấy mẫu ngẫu nhiên khoảng 20–30 nghìn dòng có seed, và ghi rõ trong báo cáo.
- **Các cặp gợi ý** từ dữ liệu khách sạn:

| Cặp | Phép kiểm tra gợi ý |
|---|---|
| `lead_time` × `is_canceled` | chia nhóm lead_time, tỷ lệ hủy; point-biserial |
| `deposit_type` × `is_canceled` | bảng chéo, Chi-square, Cramér's V |
| `market_segment` / `distribution_channel` × `is_canceled` | bảng chéo, Chi-square |
| `total_of_special_requests`, `required_car_parking_spaces` × `is_canceled` | tỷ lệ hủy theo mức |
| `previous_cancellations`, `is_repeated_guest` × `is_canceled` | tỷ lệ hủy |
| `season` / `arrival_month_num` × `adr` (tách theo `hotel`) | trung bình theo tháng, ANOVA hoặc Kruskal |
| `total_guests`, `reserved_room_type` × `adr` | tương quan, trung bình nhóm |
| `country` (PRT so với nước ngoài) × `is_canceled` | bảng chéo |

- **Các cặp gợi ý** từ khảo sát (đánh số theo mục 5):
  - câu 1, 5 với câu 7;
  - câu 4 với câu 7;
  - câu 10 (chính sách hủy) với câu 7;
  - câu 3 với câu 12.
- **Các bước:**
  1. Viết prompt có vai trò, bối cảnh, mô tả cột (copy mục 2.3), yêu cầu nêu chuỗi suy luận và mức độ chắc chắn.
  2. Tải file lên Gemini và Julius AI (bản miễn phí). Lưu prompt và chụp kết quả.
  3. Lập bảng các mối liên hệ AI tìm được.
  4. **Kiểm chứng từng mối liên hệ** bằng cách tính lại (KNIME GroupBy/Pivot, Python, hoặc Google Sheets), ghi các cột: đúng/sai, số AI đưa, số tính lại.
  5. Nhận xét độ tin cậy của AI: các lỗi như bịa số, nhầm tương quan với nhân quả, bỏ sót.
- **Prompt mẫu (P1):**

```
Vai trò: Bạn là nhà khoa học dữ liệu nghiên cứu hành vi khách hàng khách sạn.
Bối cảnh: File đính kèm là bộ Hotel Booking Demand (Antonio và cộng sự, 2019) đã làm sạch, [N] lượt đặt của 2 khách sạn ở Bồ Đào Nha, 2015–2017. Mô tả cột: [dán bảng mục 2.3].
Nhiệm vụ: Tìm 8–10 mối liên hệ đáng chú ý giữa các yếu tố, ưu tiên các yếu tố liên quan đến việc hủy phòng (is_canceled) và giá phòng (adr).
Với mỗi mối liên hệ, hãy cho biết: (1) hai biến; (2) phép tính hoặc kiểm định đã dùng; (3) con số cụ thể; (4) chuỗi suy luận ngắn; (5) mức độ chắc chắn; (6) lưu ý tương quan ≠ nhân quả.
Ví dụ định dạng: "lead_time × is_canceled — tỷ lệ hủy tăng từ 9,6% (≤7 ngày) lên 67,7% (>365 ngày); …"
Chỉ dùng số tính từ file, không dùng kiến thức bên ngoài; nếu không tính được thì nói rõ.
```

- **Đầu ra bắt buộc:**
  - [ ] `prompts/P*.txt`
  - [ ] Ảnh kết quả AI (≥ 4 ảnh), biểu đồ heatmap tương quan hoặc bảng chéo
  - [ ] `ketqua/bang_moi_lien_he.csv` (mối liên hệ, số AI đưa, số kiểm chứng, đúng/sai)
  - [ ] So sánh Gemini và Julius AI
  - [ ] `nhan-xet.md`
- **Vào báo cáo:** mục 3.5.6 và 4.8.

---

## 5. Bộ câu hỏi khảo sát (Google Form – kỹ năng 6)

**Lời giới thiệu đầu Form:**

> **Khảo sát thói quen đặt phòng khách sạn.** Khảo sát phục vụ bài tập học phần Công nghệ số nâng cao (CT999). Chỉ dành cho người từ 18 tuổi trở lên, mất khoảng 5 phút. Việc tham gia là tự nguyện, bạn có thể dừng bất cứ lúc nào. Form **không thu thập họ tên, email, số điện thoại hay nơi ở**; câu trả lời được ẩn danh, chỉ dùng để tổng hợp thống kê chung và không chia sẻ cho bên thứ ba. Bằng việc gửi câu trả lời, bạn đồng ý cho nhóm sử dụng dữ liệu ẩn danh này cho mục đích học tập.

**Cài đặt Form:**
- tắt "Thu thập địa chỉ email";
- không yêu cầu đăng nhập Google;
- không bật "Giới hạn 1 phản hồi", vì tùy chọn này bắt người trả lời đăng nhập.

**A. Hồ sơ (ẩn danh)**
1. Nhóm tuổi của bạn? (18–24 / 25–34 / 35–44 / 45 trở lên)
2. Bạn thuộc nhóm nào? (Sinh viên/học viên / Nhân viên / Kinh doanh, tự do / Khác)
3. Trong 12 tháng qua bạn đặt khách sạn bao nhiêu lần? (Chưa lần nào → chuyển đến cuối Form / 1–2 / 3–5 / 6 trở lên)

**B. Hành vi đặt phòng** (đối chiếu `lead_time`, `market_segment`, `customer_type`)

4. Bạn thường đặt phòng trước ngày ở bao lâu? (Trong ngày / 1–3 ngày / 4–7 ngày / 8–30 ngày / Trên 30 ngày)
5. Bạn thường đặt qua kênh nào? (*chọn nhiều*: Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka / Website hoặc ứng dụng của khách sạn / Gọi điện hoặc nhắn tin / Qua công ty hoặc đại lý du lịch / Khác)
6. Loại chuyến đi thường gặp nhất? (Cá nhân hoặc cặp đôi / Gia đình / Nhóm bạn / Công tác)

**C. Hủy phòng** (đối chiếu `is_canceled`, `deposit_type`)

7. Bạn đã từng hủy hoặc đổi lịch đặt phòng chưa? (Chưa / 1 lần / 2 lần trở lên)
8. Nếu đã từng, lý do chính? (*chọn nhiều, không bắt buộc*: Thay đổi kế hoạch / Tìm được giá tốt hơn / Công việc hoặc sức khỏe / Thời tiết hoặc thiên tai / Đặt nhiều nơi để so sánh / Khác)
9. "Chính sách hủy miễn phí khiến tôi dễ quyết định đặt phòng hơn." (1 = hoàn toàn không đồng ý … 5 = hoàn toàn đồng ý)

**D. Yếu tố chọn khách sạn**

10. Mức quan trọng của từng yếu tố khi chọn khách sạn (*ma trận*, 1 = không quan trọng … 5 = rất quan trọng): Giá / Vị trí / Điểm đánh giá / Chính sách hủy / Tiện nghi / Hình ảnh thực tế.

**E. Nhu cầu theo mùa**

11. Bạn thường đi vào thời điểm nào? (*chọn nhiều*: Lễ, Tết / Nghỉ hè / Cuối năm / Cuối tuần / Ngày thường)
    - Quy ước khi xử lý dữ liệu: "Nghỉ hè" = tháng 6–8, để đối chiếu với `arrival_date_month`. Nêu quy ước này ở mục 3.6 của báo cáo.

**F. Thái độ với AI**

12. "Tôi sẵn sàng dùng gợi ý của AI về giá hoặc thời điểm đặt phòng." (1–5)
13. "Tôi chấp nhận để nền tảng đặt phòng dùng AI phân tích dữ liệu đặt phòng đã ẩn danh của tôi để cải thiện giá và dịch vụ." (1–5)

**G. Ý kiến mở**

14. Điều khiến bạn ngại đặt phòng hoặc muốn hủy phòng nhất là gì? (văn bản ngắn, không bắt buộc)

Bảng kết quả sẽ có khoảng 20–25 cột, do có câu ma trận và câu chọn nhiều đáp án. Hạn chế cần nêu trong báo cáo: mẫu thuận tiện, không đại diện cả nước; hành vi tự khai có thể khác hành vi thật.

---

## 6. Kết quả thu được (mỗi người tự điền khi xong)

| # | Kỹ năng | Trạng thái | Kết quả chính (số liệu) | File/ảnh chính | Ngày |
|---|---|---|---|---|---|
| 0 | Tiền xử lý | Xong | 119.390 → 119.203 dòng, 35 cột, 17,3 MB; tỷ lệ hủy 37,1% | `98_data/hotel_bookings_clean.csv` | 23/11/2026 |
| 1 | Phân loại | Xong | Accuracy = 0,812 ; Recall(hủy) = 0,614 ; F1(hủy) = 0,708 ; AUC = 0,839 ; nút gốc = `deposit_type` (tách tiếp `lead_time` 13,5 ngày) ; Python sklearn: Accuracy 0,807–0,809 | `01_phanloai/workflow/phanloai.knwf`, `01_phanloai/ketqua/chi_so.csv`, `01_phanloai/nhan-xet.md` | 02/12/2026 |
| 2 | Gom nhóm | Xong (còn prompt P2) | 117.393 lượt (`adr` > 0), 5 biến z-score ; k = 6 ; Silhouette KNIME 0,260 / Python 0,257 ; 6 nhóm: C0 nhiều yêu cầu đặc biệt (hủy 21,2%), C1 phổ thông (35,1%), C2 gia đình giá cao (40,5%), C3 nghỉ dài ngày (34,5%), C4 đặt rất sớm/đặt khối (64,6%; bỏ Non Refund còn 40,1%), C5 đi một mình (28,7%) | `02_gomnhom/workflow/gomnhom.knwf`, `02_gomnhom/ketqua/dac_diem_nhom.csv`, `02_gomnhom/nhan-xet.md` | 03/12/2026 |
| 3 | Dashboard | Chưa bắt đầu | Link: … ; tháng cao điểm: … | | |
| 4 | Diễn giải luật | Xong (đã đối chiếu nhóm khách: xem `02_gomnhom/nhan-xet.md` mục 5) | Số luật: 20 (chọn 8, phủ 86,8% lượt huấn luyện; 20 luật dự đoán lại tập kiểm tra trùng ma trận nhầm lẫn KNIME) ; 3 biến quan trọng nhất: `deposit_type`, `lead_time`, `previous_cancellations` (tổng hạng qua 3 cách đo: Random Forest KNIME, Gini Python, % lượt trên cây) ; Non Refund hủy 99,4%: 92,3% là khối ≥ 10 dòng giống hệt | `04_dien_giai_luat/workflow/dien_giai_luat.knwf`, `04_dien_giai_luat/ketqua/bang_luat.csv`, `04_dien_giai_luat/nhan-xet.md` | 02/12/2026 |
| 5 | Hồi quy | Xong | Lượt không hủy, bỏ phòng L (73.383; kiểm tra 22.015) ; hồi quy tuyến tính R² = 0,541 ; RMSE = 31,83 ; MAE = 23,35 ; Random Forest (Tree Ensemble) R² = 0,648 ; RMSE = 27,87 ; đối chứng tất cả lượt R² = 0,523 (cùng dấu 26 hệ số) ; tháng 8 đắt hơn tháng 1 ~66 EUR/đêm, Resort rẻ hơn City ~23 EUR | `05_hoiquy/workflow/hoiquy.knwf`, `05_hoiquy/ketqua/he_so.csv`, `chi_so*.csv`, `05_hoiquy/nhan-xet.md` | 04/12/2026 |
| 6 | Khảo sát | Xong | N = 113 phản hồi (81 đã đặt phòng, 42 từng hủy/đổi lịch) ; 84,0% đặt trước ≤ 7 ngày ; OTA 60,5%, gọi điện/nhắn tin 53,1% ; lý do hủy chính: thay đổi kế hoạch 71,4% ; hủy miễn phí giúp dễ đặt TB 4,54 ; yếu tố quan trọng nhất: hình ảnh thực tế 4,62 ; thái độ với AI TB 3,80–3,94 ; Gemini và Julius 192/192 chỉ số đúng | `06_khaosat/ketqua/phan_hoi_an_danh.csv`, `bang_kiem_chung_ai.csv`, `doi_chieu_khach_san.csv`, `06_khaosat/nhan-xet.md` | 07/12/2026 |
| 7 | Mối liên hệ | Xong | Mẫu 30.000 lượt (seed 42): 14 mối liên hệ từ 2 công cụ; mạnh nhất deposit_type × hủy (V 0,477), PRT (V 0,334), lead_time (V 0,317); ADR Resort hè 154 so với đông 50 EUR (trung vị) ; khảo sát n = 81: 5 cặp yêu cầu không đủ bằng chứng, c12 × c13 ρ 0,683 ; Gemini 96/96, Julius 57/57 số đúng; Gemini không hiệu chỉnh kiểm định bội | `07_moilienhe/ketqua/bang_moi_lien_he.csv`, `07_moilienhe/nhan-xet.md` | 07/12/2026 |

---

## 7. Outline báo cáo LaTeX

**Khung:** `99_report/baocao_latex/`, mẫu QĐ 1799 của ĐHCT. Biên dịch bằng **XeLaTeX** (`latexmk main.tex`, hoặc Overleaf/CoCalc với compiler XeLaTeX). Chữ Times New Roman 13bp, giãn dòng 1,2. Mỗi chương nằm trong `chapters/chNN_.../`; mỗi mục lớn nên tách thành một file `chNN_secMM_<ten>.tex` để nhiều người sửa song song mà không đụng nhau trên Git.

**Việc cần sửa ở khung:**
- `main.tex` đang dùng biblatex `style=numeric`, phải đổi sang **APA**: `style=apa`, `backend=biber`; nếu dùng `backend=bibtex` thì đổi sang gói `natbib` với `apalike`.
- Bìa cần thêm dòng cho thành viên thứ 3.
- Các đoạn văn mẫu (lipsum) phải xóa.

### Phần đầu
1. **Bìa chính và bìa phụ** (`front_01_bia.tex`, `front_01b_bia_phu.tex`): ĐẠI HỌC CẦN THƠ – TRƯỜNG CNTT&TT; "BÁO CÁO BÀI TẬP NHÓM CUỐI KỲ – HỌC PHẦN: CÔNG NGHỆ SỐ NÂNG CAO (CT999)"; tên đề tài tiếng Việt và tiếng Anh; giảng viên hướng dẫn; 3 học viên kèm mã số; chuyên ngành, lớp; "Cần Thơ, tháng 12/2026".
2. **Lời cảm ơn** (tùy chọn).
3. **Tóm tắt** tiếng Việt và **Abstract** tiếng Anh, 200–300 từ: bối cảnh, dữ liệu, 7 phương pháp, kết quả chính có số liệu, kết luận. Thêm 4–6 từ khóa. *Viết sau cùng.*
4. **Mục lục, Danh sách bảng, Danh sách hình**: tự sinh.
5. **Danh mục chữ viết tắt:** ADR, AI, CSV, DT (Decision Tree), KNIME, LLM, MAE, RMSE, R², TA/TO (Travel Agent/Tour Operator), CC BY, APA, EDA…

### Chương 1 – Giới thiệu
- 1.1. Đặt vấn đề: hủy phòng gây thất thu, khó dự báo công suất; vai trò của khai thác dữ liệu và AI trong khách sạn thông minh (#8, #9, #10, #17).
- 1.2. Mục tiêu nghiên cứu: mục tiêu tổng quát và 4 câu hỏi nghiên cứu (mục 1.2 file này).
- 1.3. Đối tượng và phạm vi: dữ liệu 2015–2017, 2 khách sạn ở Bồ Đào Nha, khảo sát người Việt; công cụ miễn phí.
- 1.4. Lý do chọn lĩnh vực D và mức đáp ứng 7 yêu cầu kỹ năng (bảng đối chiếu đề bài với đề tài).
- 1.5. Đóng góp của đề tài.
- 1.6. Bố cục báo cáo.

### Chương 2 – Tổng quan tài liệu
- 2.1. Bài toán hủy phòng và quản trị doanh thu khách sạn (#8–#11).
- 2.2. Các nghiên cứu trên bộ *Hotel Booking Demand* (#2–#7). **Bảng tóm tắt:** tác giả, năm, phương pháp, kết quả.
- 2.3. Cơ sở phương pháp: cây quyết định, k-Means, hồi quy tuyến tính, chỉ số đánh giá (#13, #12, #14, #15, #16).
- 2.4. AI sinh tạo trong phân tích dữ liệu du lịch: cơ hội và rủi ro (#17, #18).
- 2.5. Khoảng trống và điểm khác của nhóm: dùng công cụ không cần code và miễn phí, kết hợp khảo sát người Việt, kiểm chứng kết quả AI.

### Chương 3 – Dữ liệu và phương pháp
- 3.1. Quy trình nghiên cứu tổng thể. **Hình sơ đồ:** dữ liệu → tiền xử lý → 7 kỹ năng → kiểm chứng → báo cáo.
- 3.2. Dữ liệu: nguồn, giấy phép, mô tả cột (bảng mục 2.3), thống kê mô tả và EDA (phân bố `is_canceled`, `lead_time`, `adr`).
- 3.3. Tiền xử lý dữ liệu (bảng mục 2.2), mã nguồn `tien_xu_ly.py` (trích ở Phụ lục C).
- 3.4. Công cụ sử dụng và **so sánh lựa chọn công cụ**: KNIME, Looker Studio, Gemini, Julius AI, Python (Claude Code chỉ dùng làm trợ lý soạn hướng dẫn và mã kiểm chứng). Bảng tiêu chí điểm mạnh/yếu, chi phí, bảo mật.
- 3.5. Thiết kế 7 bài toán:
  - 3.5.1. Phân loại;
  - 3.5.2. Gom nhóm;
  - 3.5.3. Dashboard;
  - 3.5.4. Diễn giải luật;
  - 3.5.5. Hồi quy;
  - 3.5.6. Tìm mối liên hệ (thiết kế khảo sát ở mục 3.6).
  - Mỗi mục gồm ảnh workflow và tham số.
- 3.6. Thiết kế khảo sát: mục tiêu, cấu trúc 14 câu, cách thu, cỡ mẫu, ẩn danh.
- 3.7. Thiết kế prompt: nguyên tắc ở mục 3 file này; minh họa 1–2 prompt chính (đầy đủ ở Phụ lục B).
- 3.8. **Tổ chức làm việc nhóm và chia sẻ dữ liệu an toàn**:
  - công cụ: GitHub (repo riêng tư, LaTeX + workflow), Google Drive (file lớn, ảnh), Zalo (trao đổi);
  - phân quyền, quy trình commit/pull, `AI-LOG.md`;
  - chỉ chia sẻ dữ liệu đã ẩn danh; không tải dữ liệu cá nhân lên AI.
  - Chèn ảnh chụp repo, Drive, nhóm Zalo (che thông tin cá nhân).
- 3.9. **Cam kết đạo đức** (xem bản nháp ở cuối mục này).

### Chương 4 – Kết quả và thảo luận
- 4.1. Tổng quan dữ liệu: các hình EDA.
- 4.2. Phân loại nguy cơ hủy phòng (kỹ năng 1).
- 4.3. Phân khúc khách hàng (kỹ năng 2).
- 4.4. Dashboard xu hướng và nhu cầu theo mùa (kỹ năng 3).
- 4.5. Diễn giải luật và các yếu tố quyết định hủy phòng (kỹ năng 4).
- 4.6. Mô hình hồi quy giá phòng (kỹ năng 5).
- 4.7. Kết quả khảo sát (kỹ năng 6).
- 4.8. Các mối liên hệ và mức tin cậy của AI (kỹ năng 7).
- 4.9. So sánh công cụ: bảng tổng hợp KNIME/Python, Looker/Python, Gemini/Julius AI, và phương án đề xuất.
- 4.10. Thảo luận chung:
  - đối chiếu kết quả với các nghiên cứu trước (#2–#7);
  - đối chiếu khảo sát người Việt với dữ liệu Bồ Đào Nha;
  - ý nghĩa thực tiễn của kết quả.

### Chương 5 – Kết luận và đề xuất
- 5.1. Kết luận: trả lời 4 câu hỏi nghiên cứu.
- 5.2. Khuyến nghị cho khách sạn: chính sách đặt cọc, chăm sóc khách đặt sớm, định giá theo mùa…
- 5.3. Hạn chế: dữ liệu cũ (trước COVID, #8), chỉ 2 khách sạn ở nước ngoài, dòng trùng, mẫu khảo sát thuận tiện, AI có thể sai.
- 5.4. Hướng phát triển.

### Phần cuối
- **Tài liệu tham khảo:** APA 7, sắp theo họ tác giả (A–Z), lấy từ mục 8.
- **Phụ lục:**
  - A – Bộ câu hỏi khảo sát và ảnh Form;
  - B – Toàn bộ prompt đã dùng;
  - C – Mã nguồn tiền xử lý và code Python đối chiếu;
  - D – Ảnh cấu hình các node KNIME;
  - E – Nội dung công việc nhóm đã thực hiện tại lớp (mục "Nội dung chung" của đề).
- **Trang cuối – Đóng góp thành viên:**
  - mỗi dòng có dạng `MSHV-HoTen: xx%: các việc đã làm`, tổng 100%, lấy theo `AI-LOG.md`;
  - giới thiệu kèm ảnh từng thành viên: đơn vị công tác, vai trò trong nhóm.

### Danh sách hình nên có (≥ 25 hình)

| Phần | Hình |
|---|---|
| Chương 3 | sơ đồ quy trình; phân bố `is_canceled` theo khách sạn; histogram `lead_time`, `adr`; ảnh repo GitHub/Drive |
| Kỹ năng 1 | workflow; cấu hình Learner; cây; ma trận nhầm lẫn; ROC |
| Kỹ năng 2 | workflow; đồ thị elbow/Silhouette; scatter theo nhóm; biểu đồ so sánh nhóm |
| Kỹ năng 3 | toàn trang dashboard; 3 line chart; scorecard |
| Kỹ năng 4 | cây có đánh dấu nhánh; bảng luật; mức quan trọng đặc trưng |
| Kỹ năng 5 | workflow; bảng hệ số; giá trị thật theo dự đoán |
| Kỹ năng 6 | ảnh Form; 4–6 biểu đồ khảo sát; ảnh hội thoại AI |
| Kỹ năng 7 | ảnh hội thoại AI; heatmap hoặc bảng chéo; bảng kiểm chứng |

### Bản nháp mục Cam kết đạo đức (3.9)

> **Nguồn và giấy phép.** Nghiên cứu sử dụng bộ dữ liệu *Hotel Booking Demand* do Antonio, de Almeida và Nunes (2019) công bố trên *Data in Brief*, tải từ Kaggle (jessemostipak/hotel-booking-demand), theo giấy phép Creative Commons Attribution 4.0 (CC BY 4.0). Dữ liệu được các khách sạn cho phép chia sẻ công khai. Nhóm ghi nguồn đầy đủ và nêu rõ các chỉnh sửa đã thực hiện (mục 3.3).
> **Dữ liệu cá nhân.** Theo mô tả của tác giả, mọi thông tin định danh khách sạn và khách hàng đã bị loại bỏ; các trường đại lý, công ty và loại phòng được mã hóa. Bộ dữ liệu không chứa họ tên, thông tin liên hệ hay thanh toán. Nhóm không cố gắng tái định danh khách hàng; các thuộc tính quốc gia, ngày đến, số khách chỉ được dùng ở mức tổng hợp.
> **Xử lý dữ liệu.** Nhóm loại các cột `reservation_status`, `reservation_status_date` để tránh rò rỉ nhãn và bỏ cột `company` do thiếu 94% giá trị. Dữ liệu đã được ẩn danh từ nguồn, và nhóm không ghép thêm nguồn dữ liệu cá nhân nào.
> **Khảo sát.** Google Form ẩn danh, không thu thập email, họ tên hay thông tin định danh; có nêu mục đích và việc tự nguyện tham gia; cột dấu thời gian bị xóa trước khi phân tích và trước khi tải lên công cụ AI.
> **Chia sẻ dữ liệu an toàn.** [Điền đúng thực tế: GitHub repo riêng tư, chỉ thành viên nhóm có quyền; Google Drive chia sẻ theo email thành viên; không đăng công khai dữ liệu khảo sát thô.]
> **Sử dụng AI.** Mọi kết quả do AI tạo ra đều được nhóm kiểm chứng lại bằng tính toán độc lập; toàn bộ prompt được công bố ở Phụ lục B.
> **Hạn chế.** Dữ liệu cũ (2015–2017) và chỉ gồm hai khách sạn ở Bồ Đào Nha, nên kết quả không đại diện cho thị trường Việt Nam.

---

## 8. Tài liệu tham khảo (19 nguồn, APA 7; 18/19 từ 2021 trở đi = 94,7%)

Mọi nguồn đã được mở link kiểm tra (01/12/2026). **Chỉ trích dẫn trong danh sách này.** Muốn thêm nguồn thì nguồn đó phải từ 2021 trở đi và đã tự mở link kiểm tra, để giữ tỷ lệ trên 90%.

**Nguồn dữ liệu**
1. Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets. *Data in Brief, 22*, 41–49. https://doi.org/10.1016/j.dib.2018.11.126 — *nguồn cũ duy nhất, bắt buộc giữ.*

**Nghiên cứu trên đúng bộ dữ liệu**

2. Yang, D., & Miao, X. (2024). Predicting hotel booking cancellations using tree-based neural network. *PeerJ Computer Science, 10*, e2473. https://doi.org/10.7717/peerj-cs.2473
3. Xiao, J., Zainal Abidin, S., Vermol, V. V., & Gong, B. (2024). Dynamic temporal reinforcement learning and policy-enhanced LSTM for hotel booking cancellation prediction. *PeerJ Computer Science, 10*, e2442. https://doi.org/10.7717/peerj-cs.2442
4. Eşidir, K. A. (2025). Veri bilimi ile otel rezervasyon iptallerinin tahmini: SHAP tabanlı açıklanabilirlik ve performans analizi [Predicting hotel reservation cancellations with data science: SHAP-based explainability and performance analysis]. *Uluslararası Yönetim Akademisi Dergisi, 8*(3), 767–785. https://doi.org/10.33712/mana.1737947
5. Herrera, A., Arroyo, Á., Jiménez, A., & Herrero, Á. (2024). Forecasting hotel cancellations through machine learning. *Expert Systems, 41*(9), e13608. https://doi.org/10.1111/exsy.13608 — *so sánh cây quyết định với các mô hình khác (kỹ năng 1, 4).*
6. Rodrigues, D., Jardim, B., & Neto, M. de C. (2025). Predicting key touchpoints in hotel customer journey: A comparison of machine learning models. *Journal of Travel & Tourism Marketing, 42*(5), 609–626. https://doi.org/10.1080/10548408.2025.2456083
7. Mohsin, A. A., Ali, B. A., Challoob, A. L., Al-Khaleefa, A. S., Almihi, A. J. M., & Ataalla, A. F. (2026). Predicting hotel booking cancellation state based on machine learning techniques. In N. G. Nhu, A. Jaiswal, & T. M. Thanh (Eds.), *Proceedings of International Conference on Computational Technologies for Research in Data Analytics* (pp. 371–382). Springer. https://doi.org/10.1007/978-3-032-26898-3_34

**Hủy phòng khách sạn**

8. Silvestre, P., Antonio, N., & Carrasco, P. (2026). Navigating uncertainty: Enhancing hotel cancellation predictions with adaptive machine learning. *Information Technology & Tourism, 28*, Article 9. https://doi.org/10.1007/s40558-025-00349-9 — *hạn chế dữ liệu trước đại dịch.*
9. Ramos Mir, V., Deyà Tortella, B., Leoni, V., & Nicolau, J. L. (2026). Decoding booking cancellations: Quantitative insights and theoretical advances in tourism behavior. *Tourism Management, 114*, Article 105384. https://doi.org/10.1016/j.tourman.2025.105384
10. Kmiecik, M., & Antonio, N. (2026). Cancel, rebook, save: Revenue leakage from price cuts in hotels. *International Journal of Hospitality Management, 135*, Article 104647. https://doi.org/10.1016/j.ijhm.2026.104647
11. Chalupa, S., Petricek, M., & Koklarova, B. (2026). Will they come or not? The investigation of the non-attendance behavior of the hotel guests. *Tourism and Hospitality Management, 32*(3), 332–342. https://doi.org/10.20867/thm.32.3.1
12. C-Sánchez, E., & Sánchez-Medina, A. J. (2024). Detecting short-notice cancellation in hotels with machine learning. *Engineering Proceedings, 68*, 43. https://doi.org/10.3390/engproc2024068043

**Phương pháp**

13. Han, J., Pei, J., & Tong, H. (2022). *Data mining: Concepts and techniques* (4th ed.). Morgan Kaufmann. https://doi.org/10.1016/C2013-0-18660-6 — *cây quyết định, k-Means, hồi quy.*
14. Viverit, L., Heo, C. Y., Pereira, L. N., & Tiana, G. (2023). Application of machine learning to cluster hotel booking curves for hotel demand forecasting. *International Journal of Hospitality Management, 111*, 103455. https://doi.org/10.1016/j.ijhm.2023.103455
15. Chalupa, S., & Petricek, M. (2024). Understanding customer's online booking intentions using hotel big data analysis. *Journal of Vacation Marketing, 30*(1), 110–122. https://doi.org/10.1177/13567667221122107 — *gom nhóm khách theo lead time, số đêm, giá, kênh (kỹ năng 2).*
16. Kozlovskis, K., Liu, Y., Lace, N., & Meng, Y. (2023). Application of machine learning algorithms to predict hotel occupancy. *Journal of Business Economics and Management, 24*(3), 594–613. https://doi.org/10.3846/jbem.2023.19775

**Công cụ AI**

17. Dwivedi, Y. K., Pandey, N., Currie, W., & Micu, A. (2024). Leveraging ChatGPT and other generative artificial intelligence (AI)-based applications in the hospitality and tourism industry: Practices, challenges and research agenda. *International Journal of Contemporary Hospitality Management, 36*(1), 1–12. https://doi.org/10.1108/IJCHM-05-2023-0686
18. Sop, S. A., & Kurçer, D. (2024). What if ChatGPT generates quantitative research data? A case study in tourism. *Journal of Hospitality and Tourism Technology, 15*(2), 329–343. https://doi.org/10.1108/JHTT-08-2023-0237

**Đạo đức dữ liệu**

19. Gadotti, A., Rocher, L., Houssiau, F., Creţu, A.-M., & de Montjoye, Y.-A. (2024). Anonymization: The imperfect science of using data while preserving privacy. *Science Advances, 10*(29), eadn7053. https://doi.org/10.1126/sciadv.adn7053

Không đưa link Kaggle (Mostipak, 2020) vào danh mục tham khảo, vì đó cũng là nguồn cũ; chỉ ghi link này trong phần mô tả dữ liệu.

