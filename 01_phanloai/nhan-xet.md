# Nhận xét – Kỹ năng 1: Phân loại nguy cơ hủy phòng (Decision Tree, KNIME)

> Khung để điền sau khi chạy KNIME. Mọi số lấy từ `ketqua/chi_so.csv`, `ketqua/ma_tran_nham_lan.csv` và ảnh trong `hinh/`. Chưa chạy thì để "chưa có".

## 1. Thiết lập (cho mục 3.5.1 báo cáo)

- Dữ liệu: `98_data/hotel_bookings_clean.csv`, 119.203 lượt, tỷ lệ hủy 37,07%.
- Công cụ: KNIME Analytics Platform 5.12.0 (miễn phí).
- Workflow: CSV Reader → Number to String (`is_canceled`) → Column Filter → Table Partitioner → Decision Tree Learner → Decision Tree Predictor → Scorer.
- Biến đầu vào (12): `hotel`, `lead_time`, `market_segment`, `distribution_channel`, `is_repeated_guest`, `previous_cancellations`, `deposit_type`, `customer_type`, `adr`, `required_car_parking_spaces`, `total_of_special_requests`, `season`; nhãn `is_canceled` (chuỗi). Ảnh: `hinh/pl_03_column_filter_1.png`, `_2.png`.
- Biến không dùng và lý do: `assigned_room_type` (rò rỉ nhãn), `arrival_date_year` (không áp dụng cho năm khác), `booking_changes`, `days_in_waiting_list` (cập nhật đến lúc nhận phòng hoặc hủy).
- Chia dữ liệu: Table Partitioner, Relative 70%, Stratified theo `is_canceled`, fixed random seed = 42 (`hinh/pl_04_table_partitioner.png`). Tập huấn luyện: 83.442 lượt (nút gốc của cây: 52.506 không hủy = 62,9%; 30.936 hủy = 37,1%). Tập kiểm tra: 35.761 lượt (= 119.203 − 83.442; đã xác nhận ở Decision Tree Predictor, `hinh/pl_05_predictor.png`).
- Tham số Learner (`hinh/02_cau_hinh_learner_1.png`, `_2.png`): Gini index; pruning MDL; Reduced error pruning bật; Minimum number of records per node = 500; Average split point bật; Binary nominal splits bật; Maximum number of nominal values = 10; các mục còn lại mặc định.

## 2. Kết quả (cho mục 4.2 báo cáo)

Đánh giá trên **tập kiểm tra 35.761 lượt** (13.258 hủy, 22.503 không hủy). Nguồn: KNIME Scorer (`hinh/04_ma_tran_nham_lan.png`, `hinh/05_bang_chi_so_1.png`, `_2.png`); số đầy đủ ở `ketqua/chi_so.csv`, `ketqua/ma_tran_nham_lan.csv` (tính lại từ ma trận nhầm lẫn, khớp KNIME đến 3 chữ số thập phân).

**Ma trận nhầm lẫn** (hàng = thực tế, cột = dự đoán):

| Thực tế \ Dự đoán | 0 (không hủy) | 1 (hủy) | Tổng |
|---|---|---|---|
| 0 (không hủy) | 20.904 | 1.599 | 22.503 |
| 1 (hủy) | 5.120 | 8.138 | 13.258 |
| Tổng | 26.024 | 9.737 | 35.761 |

**Chỉ số:**

| Lớp | Precision | Recall | Specificity | F1 |
|---|---|---|---|---|
| 0 – không hủy | 0,803 | 0,929 | 0,614 | 0,862 |
| 1 – hủy | 0,836 | 0,614 | 0,929 | 0,708 |

- **Accuracy = 0,812 (81,2%)**, cao hơn mốc đoán "không hủy" cho mọi lượt là 62,9% (22.503/35.761), tức hơn khoảng 18 điểm phần trăm.
- **Cohen's kappa = 0,574**: mức đồng thuận vừa phải sau khi trừ phần đoán trúng do ngẫu nhiên.
- **AUC (ROC) = 0,839** (node ROC Curve, lớp dương = 1, cột xác suất `P (is_canceled=1)`; `hinh/06_roc.png`). Đường ROC nằm hẳn trên đường chéo của bộ phân loại ngẫu nhiên (AUC = 0,5). Đường cong gồm các đoạn thẳng gãy khúc vì cây chỉ cho ra một số ít mức xác suất (mỗi lá một mức).
- Ghi chú: Decision Tree Predictor báo cảnh báo "Tree only stored first 10000 (of 35761) rows for HiLiting!". Cảnh báo này chỉ liên quan tính năng tô sáng (HiLite) trong giao diện; dự đoán vẫn được tính cho đủ 35.761 lượt (Scorer đếm đủ 35.761), nên không ảnh hưởng kết quả. Bản cuối đã đặt "Number of patterns for hiliting" = 40000 để hết cảnh báo (`hinh/pl_05_predictor.png`).
- Số lá / độ sâu cây: 20 lá, nhánh sâu nhất 12 lần tách (đếm từ `hinh/03_cay_day_du.png`; tổng số lượt ở 20 lá = 83.442, khớp nút gốc).

## 3. Diễn giải

Số liệu dưới đây đọc từ cây trên **tập huấn luyện** (`hinh/03_cay_day_du.png`, `03_cay_3_tang.png`, `03_cay_2_tang.png`).

- **Nút gốc: `deposit_type`.** Khớp dự đoán ở mục 2.4 file tổng quan.
  - `Non Refund` → dự đoán **hủy**: 10.115/10.179 lượt hủy (99,4%). Đây là nghịch lý cần bàn (Kỹ năng 4).
  - `No Deposit, Refundable` → dự đoán không hủy: 73.263 lượt, hủy 28,4% (20.821).
- **Tách thứ 2: `lead_time` ở ngưỡng 13,5 ngày** (trong nhánh No Deposit/Refundable).
  - ≤ 13,5 ngày → không hủy: 17.940 lượt, hủy 12,0% (2.153).
  - > 13,5 ngày → 55.323 lượt, hủy 33,7% (18.668).
- **Tách thứ 3: `previous_cancellations`.**
  - > 0,5 (từng hủy ít nhất 1 lần) → dự đoán **hủy**: 1.446/1.519 lượt (95,2%).
  - ≤ 0,5 → 53.804 lượt, hủy 32,0%.
- **Tách thứ 4: `market_segment`.**
  - Nhóm [Direct, Corporate, …] → không hủy: 22.920 lượt, hủy 18,5% (4.249).
  - Nhóm [Online TA, Aviation, …] (tên nhóm bị cắt trong ảnh) → 30.884 lượt, hủy 42,0% (12.973).
- **Tách thứ 5 (trong nhánh Online TA): `total_of_special_requests`.**
  - ≤ 0,5 (không có yêu cầu đặc biệt) → dự đoán **hủy**: 7.114/11.299 lượt (63,0%).
  - > 0,5 → không hủy: 19.585 lượt, hủy 29,9%.
- Các tầng sâu hơn dùng `customer_type`, `required_car_parking_spaces` (lá > 0,5 chỗ đỗ xe: 1.283 lượt, hủy 0%), `lead_time`, `adr`, `hotel`, `season`.
- Biến trong 12 biến đầu vào **không xuất hiện** trên cây: `distribution_channel`, `is_repeated_guest`.
- **Lỗi chủ yếu nằm ở lớp 1 (hủy).** Mô hình bỏ sót 5.120 lượt hủy thật (đoán là không hủy), gấp khoảng 3,2 lần số báo nhầm 1.599 lượt không hủy thành hủy. Vì vậy Recall(hủy) chỉ 0,614: cứ 10 lượt hủy thật thì mô hình bắt được khoảng 6. Ngược lại, khi mô hình đã báo "hủy" thì đúng 83,6% (Precision 0,836).
- Ý nghĩa với khách sạn: mô hình phù hợp để **đánh dấu lượt đặt nguy cơ cao** (ít báo nhầm), nhưng chưa đủ để ước lượng hết số phòng sẽ bị hủy khi tính overbooking, vì gần 4/10 lượt hủy bị bỏ sót. Có thể tăng Recall(hủy) bằng cách hạ ngưỡng xác suất `P (is_canceled=1)` xuống dưới 0,5, đánh đổi bằng nhiều báo nhầm hơn (chưa thử).
- Đối chiếu với nghiên cứu trước: xem mục 5.

## 4. Đối chiếu Python scikit-learn (phục vụ so sánh công cụ, mục 3.4 và 4.9)

Script: `python/doi_chieu_sklearn.py` (Python 3.13.0, scikit-learn 1.9.1; môi trường ghi ở `ketqua/python_thong_tin_chay.json`). Số liệu: `ketqua/so_sanh_knime_python.csv`, `ketqua/python_chi_so.csv`, `ketqua/python_ma_tran_nham_lan.csv`, `ketqua/python_muc_quan_trong.csv`. Hình: `hinh/07_python_cay.png`, `08_python_roc.png`, `09_python_muc_quan_trong.png`.

**Thiết lập giống KNIME:** 12 biến đầu vào như trên; chia 70/30 phân tầng, `random_state=42` (83.442 / 35.761 lượt); Gini; `min_samples_leaf=500`.

**Khác KNIME (cần nêu khi so sánh):**
- scikit-learn không nhận biến định danh trực tiếp, phải mã hóa one-hot (12 biến → 30 cột). KNIME tách nhóm giá trị (binary nominal splits) nên một lần tách có thể gom nhiều giá trị.
- scikit-learn không có pruning MDL. Chạy 2 cấu hình: `sklearn_min_la_500` (không cắt tỉa) và `sklearn_20_la` (thêm `max_leaf_nodes=20` cho bằng số lá cây KNIME).
- Cùng seed 42 nhưng bộ sinh số ngẫu nhiên khác nhau, nên các dòng rơi vào tập kiểm tra không trùng với KNIME; cỡ tập và tỷ lệ hủy thì như nhau.

**Kết quả trên tập kiểm tra:**

| Chỉ số | KNIME 5.12 | sklearn_min_la_500 | sklearn_20_la |
|---|---|---|---|
| Accuracy | 0,812 | 0,809 | 0,807 |
| Cohen's kappa | 0,574 | 0,568 | 0,567 |
| AUC | 0,839 | 0,865 | 0,852 |
| Precision (hủy) | 0,836 | 0,826 | 0,809 |
| Recall (hủy) | 0,614 | 0,615 | 0,629 |
| F1 (hủy) | 0,708 | 0,705 | 0,708 |
| Số lá / độ sâu | 20 / 12 (đếm từ ảnh cây) | 113 / 16 | 20 / 10 |
| Thời gian huấn luyện | không đo | 0,24 giây | 0,20 giây |

**Nhận xét:**
- Hai công cụ cho kết quả gần như nhau: Accuracy chênh ≤ 0,5 điểm phần trăm, F1(hủy) chênh ≤ 0,003. Kết quả KNIME vì vậy tái lập được bằng công cụ khác.
- Cấu trúc cây trùng ở các tầng đầu: nút gốc `deposit_type` (Non Refund), rồi `lead_time` ở **cùng ngưỡng 13,5 ngày**, rồi `previous_cancellations` ở ngưỡng 0,5, sau đó `market_segment`.
- AUC của sklearn cao hơn (0,852–0,865 so với 0,839). Có thể do cây sklearn không bị cắt tỉa MDL nên có nhiều mức xác suất hơn; đây là suy luận, chưa kiểm chứng riêng.
- Mức quan trọng đặc trưng (sklearn_20_la, tổng giảm Gini): `deposit_type` 0,560; `total_of_special_requests` 0,110; `lead_time` 0,099; `market_segment` 0,095; `previous_cancellations` 0,074. `distribution_channel`, `season`, `is_repeated_guest` = 0. KNIME Decision Tree không có sẵn chỉ số này; Kỹ năng 4 có thể dùng bảng `ketqua/python_muc_quan_trong.csv` (ghi rõ là tính bằng Python).
- So sánh công cụ (gợi ý cho bảng tiêu chí): KNIME kéo thả, xem cây trực quan, không cần code, xử lý biến định danh trực tiếp; Python cần code nhưng tự động hóa, tái chạy nhanh, có sẵn độ quan trọng đặc trưng và vẽ hình tùy biến. Cả hai miễn phí và chạy trên máy cục bộ (không tải dữ liệu lên dịch vụ ngoài).

## 5. Đối chiếu với nghiên cứu trước (cho mục 4.2 và 4.10 báo cáo)

Chỉ dùng nguồn trong mục 8 file tổng quan. Số liệu của các bài lấy từ chính văn bản bài báo (đọc ngày 02/12/2026); bài nào không đọc được toàn văn thì chỉ nêu phương pháp, không nêu số.

**Bảng so sánh với hai nghiên cứu đọc được toàn văn:**

| Nghiên cứu | Dữ liệu, cách chia | Mô hình tốt nhất | Accuracy | Precision (hủy) | Recall (hủy) | F1 (hủy) | AUC |
|---|---|---|---|---|---|---|---|
| **Nhóm (KNIME, 1 cây quyết định)** | 119.203 lượt; 70/30 ngẫu nhiên phân tầng | Decision Tree | 0,812 | 0,836 | 0,614 | 0,708 | 0,839 |
| Eşidir (2025), Bảng 2 | 119.390 lượt; 80/20 ngẫu nhiên phân tầng; SMOTE; tinh chỉnh siêu tham số | Random Forest | 0,81 | 0,84 | 0,62 | 0,71 | 0,89 |
| Yang và Miao (2024), Bảng 3 | Tách riêng 2 khách sạn; 75/25 **theo thời gian** | Tree-based neural network | không báo cáo | 0,374 (H1) / 0,454 (H2) | 0,995 / 0,993 | 0,544 / 0,623 | 0,855 / 0,837 |

**Nhận xét:**

- **Một cây quyết định đơn đạt mức tương đương mô hình tổ hợp phức tạp hơn.** Accuracy, Precision, Recall và F1 lớp hủy của nhóm gần như trùng với Random Forest đã tinh chỉnh của Eşidir (2025). Chênh lệch rõ nhất là AUC (0,839 so với 0,89): cây đơn chỉ cho khoảng 20 mức xác suất, còn rừng cây cho xác suất mịn hơn nên xếp hạng tốt hơn. Đây là đánh đổi đã biết: cây đơn **dễ diễn giải** (đọc được thành luật, phục vụ Kỹ năng 4), còn mô hình tổ hợp tăng nhẹ khả năng xếp hạng nhưng cần SHAP để giải thích.
- **Cùng một điểm yếu: bỏ sót lượt hủy.** Recall lớp hủy của nhóm (0,614) và của Eşidir (2025) (0,62) đều thấp hơn hẳn Precision (0,836 và 0,84). Vậy việc bỏ sót khoảng 4/10 lượt hủy là đặc điểm chung của bài toán trên bộ dữ liệu này, không phải lỗi riêng của KNIME. Eşidir (2025) đã dùng SMOTE để cân bằng lớp mà Recall vẫn chỉ 0,62.
- **Cách chia dữ liệu ảnh hưởng lớn đến con số.** Yang và Miao (2024) chia theo thời gian (huấn luyện đến đầu 2017, kiểm tra các tháng sau), sát với cách dùng thực tế hơn; bốn mô hình cây tổ hợp nền của họ (GB, XGB, RF, ERT) chỉ đạt AUC 0,743–0,784 trên tập kiểm tra (Bảng 3). Nhóm chia ngẫu nhiên nên các lượt cùng giai đoạn nằm ở cả hai tập, kết quả có thể **lạc quan hơn** khi áp dụng cho tương lai. Cần nêu đây là hạn chế; có thể thử chia theo `arrival_date` nếu còn thời gian.
- **Biến quan trọng nhất có khác nhau giữa các nghiên cứu.** Cây của nhóm tách đầu tiên ở `deposit_type`, rồi `lead_time`, `previous_cancellations`, `market_segment` (Python: `deposit_type` chiếm 0,560 độ quan trọng). Eşidir (2025, Hình 12–13) thấy `lead_time`, `hotel`, `adr` ảnh hưởng nhiều nhất theo SHAP của Random Forest, và nhóm biến xuất hiện chung ở cả 4 mô hình là `lead_time`, `customer_type`, `market_segment`, `previous_cancellations`. Ba trong bốn biến này cũng nằm trên các tầng đầu cây của nhóm. Khác biệt về `deposit_type` có thể do cách đo (giảm Gini so với SHAP) và do cây đơn dồn hết tác động vào một lần tách đầu; đây là suy luận, chưa kiểm chứng.
- **Xử lý rò rỉ dữ liệu.** Yang và Miao (2024) loại `Country` vì thông tin này "chỉ được xác nhận và sửa lúc nhận phòng" (rò rỉ thông tin), và loại `AssignedRoomType`. Nhóm cũng không đưa `country` và `assigned_room_type` vào mô hình, nên lựa chọn biến của nhóm phù hợp với nghiên cứu này. Eşidir (2025) không nêu rõ đã loại `reservation_status` hay `assigned_room_type` hay chưa, nên khi so sánh cần lưu ý điểm này.
- **Các nghiên cứu khác trong mục 8** (chỉ nêu phương pháp, vì không truy cập được toàn văn khi viết): Herrera và cộng sự (2024) so sánh cây quyết định với Random Forest, AdaBoost, XGBoost và mạng nơ-ron trên cùng bộ dữ liệu; Mohsin và cộng sự (2026) so sánh hồi quy logistic, SVM, cây quyết định và Random Forest. Muốn đưa số của hai bài này vào báo cáo thì cần mở toàn văn qua thư viện trường.
- **Hạn chế về thời điểm dữ liệu.** Dữ liệu 2015–2017 là trước đại dịch; Silvestre và cộng sự (2026) cho thấy hành vi hủy phòng thay đổi theo thời gian và cần mô hình thích ứng, nên kết quả của nhóm chỉ đại diện cho giai đoạn này.

**Nguồn đã đọc để viết mục này:**
- Eşidir (2025): toàn văn PDF trên DergiPark, https://dergipark.org.tr/tr/download/article-file/5036451 (Bảng 2; Hình 12, 13; mục chia dữ liệu 80/20). **Ngọc đã đối chiếu Bảng 2 với bài gốc (02/12/2026): khớp.**
- Yang và Miao (2024): toàn văn trên PubMed Central, https://pmc.ncbi.nlm.nih.gov/articles/PMC11623061 (Bảng 1, 3; mục Datasets). **Ngọc đã đối chiếu Bảng 3 với bài gốc (02/12/2026): khớp; đã sửa khoảng AUC mô hình nền từ 0,764–0,784 thành 0,743–0,784 vì lần đầu bỏ sót XGB và ERT.**
- Herrera và cộng sự (2024), Mohsin và cộng sự (2026), Rodrigues và cộng sự (2025), Xiao và cộng sự (2024): trang web chặn truy cập tự động, chưa đọc được toàn văn.
