# Nhận xét – Kỹ năng 4: Diễn giải luật cây quyết định (KNIME)

> Mọi số lấy từ file trong `ketqua/` và ảnh trong `hinh/`. Các nhận định **in đậm và có ghi "(suy luận)"** là phần nhóm suy luận, không phải số đếm trực tiếp. Mọi mối liên hệ dưới đây là thống kê mô tả, không phải quan hệ nhân quả.

## 1. Thiết lập (cho mục 3.5.4 báo cáo)

**Mục tiêu.** Giải thích vì sao khách hủy phòng bằng **các luật quyết định dạng NẾU… THÌ… trích từ cây quyết định, kèm tỷ lệ hủy và số lượt đặt của mỗi luật**.

**Cây dùng để trích luật.** Dùng đúng cây của Kỹ năng 1:
- Decision Tree Learner: Gini, cắt tỉa MDL, tối thiểu 500 bản ghi/nút;
- 12 biến đầu vào;
- tập huấn luyện 83.442 lượt (70%, phân tầng, seed 42).

Workflow `phanloai` được nhân bản thành `dien_giai_luat`. Trước khi làm tiếp, nhóm kiểm tra lại cây trên Decision Tree View: nút gốc 83.442 lượt, nhánh Non Refund 10.179 lượt (10.115 hủy), tách tiếp `lead_time` ở 13,5. Kết quả khớp Kỹ năng 1 (`hinh/pl_01_kiem_tra_cay.png`).

**Phương pháp đọc luật.**
- Mỗi đường đi từ nút gốc đến một lá là một luật.
- Phần **NẾU** là tất cả các phép tách trên đường đi.
- Phần **THÌ** là lớp chiếm đa số ở lá.
- Số lượt và tỷ lệ hủy của luật là phân bố lớp ở lá (trên tập huấn luyện).

Hình minh họa `hinh/00_so_do_doc_luat.png` lấy luật L20 làm ví dụ: đi từ nút gốc qua 3 phép tách (`deposit_type`, `lead_time`, `previous_cancellations`), ghép 3 điều kiện thành phần NẾU, lấy lớp đa số ở lá làm phần THÌ, rồi tính tỷ lệ hủy 1.446 ÷ 1.519 = 95,2%.

Cây có 20 lá nên có 20 luật. Chọn luật để diễn giải theo hai tiêu chí: **nhiều lượt đặt**, và **tỷ lệ hủy rất cao hoặc rất thấp**. Ưu tiên luật có tỷ lệ hủy ổn định khi kiểm tra trên tập kiểm tra.

**Workflow KNIME** (`workflow/dien_giai_luat.knwf`, ảnh `hinh/01_workflow.png`), thêm vào workflow Kỹ năng 1:

| Node thêm | Cấu hình | Đầu ra |
|---|---|---|
| Decision Tree to Ruleset (nối cổng mô hình của Decision Tree Learner) | Tích: tách điều kiện/kết quả; thêm cột confidence và weight; thêm Record count, Number of correct; thêm ngoặc (`hinh/pl_02_cau_hinh_ruleset.png`) | Bảng 20 luật → CSV Writer → `ketqua/bang_luat_knime.csv` |
| CSV Writer (nối cổng dưới Table Partitioner) | UTF-8, ghi đè | Tập kiểm tra 35.761 lượt → `ketqua/tap_kiem_tra.csv` |
| Random Forest Learner (nối cổng trên Table Partitioner) | Đích `is_canceled`, 12 biến, Information Gain Ratio, 100 cây, seed 42 (`hinh/pl_05_rf_cau_hinh_1.png`, `_2.png`) | Attribute statistics → CSV Writer (có RowID) → `ketqua/rf_attribute_statistics.csv` |

**Mã Python hỗ trợ** (`python/`, chạy lại được):
- `kiem_tra_luat.py`:
  - viết lại 20 luật sang tiếng Việt, gộp điều kiện trùng biến; với biến số nguyên, ngưỡng 13,5 đổi thành "≤ 13" hoặc "≥ 14";
  - tính tỷ lệ hủy của từng luật trên tập kiểm tra;
  - kiểm chứng bảng luật bằng cách dùng 20 luật dự đoán lại tập kiểm tra.
- `muc_quan_trong.py`: tính mức quan trọng đặc trưng theo 3 cách đo.
- `phan_tich_chung_minh.py`: số liệu chứng minh cho khuyến nghị (thống kê mô tả trên toàn bộ 119.203 lượt).
- `danh_dau_cay.py`: khoanh các nhánh chính trên ảnh cây.
- `so_do_doc_luat.py`: vẽ sơ đồ cách đọc một nhánh thành luật.

## 2. Kết quả (cho mục 4.5 báo cáo)

### 2.1. Bảng luật và kiểm chứng

- Node Decision Tree to Ruleset xuất **20 luật**. Tổng số lượt ở các lá là **83.442**, đúng bằng tập huấn luyện (`hinh/03_bang_luat_knime.png`). Bảng đầy đủ bằng tiếng Việt ở `ketqua/bang_luat.csv`.
- Cột *Confidence* và *Weight* của KNIME để trống. Vì vậy tỷ lệ hủy được tính từ *Record count* và *Number of correct*:
  - luật dự đoán "hủy": tỷ lệ hủy = đúng ÷ số lượt;
  - luật dự đoán "không hủy": tỷ lệ hủy = 1 − đúng ÷ số lượt.
- **Kiểm chứng trên tập kiểm tra 35.761 lượt:**
  - mỗi lượt khớp đúng 1 luật;
  - dùng 20 luật để dự đoán cho ra ma trận nhầm lẫn **20.904 / 1.599 / 5.120 / 8.138**, trùng từng số với KNIME Scorer của Kỹ năng 1 (`ketqua/kiem_tra_luat_tap_kt.csv`).

  Vậy bảng luật biểu diễn đúng và đủ cây quyết định.
- Độ dài luật từ 1 đến 9 điều kiện. Các luật sâu 7–9 điều kiện đều nhỏ (513–2.066 lượt) và có tỷ lệ hủy 38–53%. Một số luật trong nhóm này lệch 5–6 điểm phần trăm giữa hai tập: L04 43,7% so với 38,4%; L12 44,2% so với 38,1%. Các luật này kém ổn định và khó diễn giải, nên không chọn.

### 2.2. Tám luật được chọn

Tám luật dưới đây phủ **72.460/83.442 lượt (86,8%)** tập huấn luyện. Hình: `hinh/06_luat_chinh.png`; cây đánh dấu nhánh: `hinh/02_cay_nhanh_chinh.png`, `hinh/02b_cay_nhanh_duoi.png`. Số liệu: `ketqua/luat_chinh.csv`. "Không Non Refund" nghĩa là loại đặt cọc là Không đặt cọc hoặc Có hoàn tiền.

| Mã | NẾU… | THÌ | Số lượt (huấn luyện) | Tỷ lệ hủy huấn luyện | Tỷ lệ hủy kiểm tra (số lượt) |
|---|---|---|---|---|---|
| L01 | loại đặt cọc = Không hoàn tiền | Hủy | 10.179 (12,2%) | 99,4% | 99,3% (4.407) |
| L20 | không Non Refund VÀ đặt trước ≥ 14 ngày VÀ từng hủy ≥ 1 lần | Hủy | 1.519 (1,8%) | 95,2% | 94,5% (667) |
| L09 | không Non Refund VÀ đặt trước ≥ 131 ngày VÀ chưa từng hủy VÀ phân khúc Online TA/Aviation VÀ không có yêu cầu đặc biệt VÀ khách lẻ (Transient) | Hủy | 3.213 (3,9%) | 74,3% | 74,0% (1.424) |
| L08 | không Non Refund VÀ đặt trước 14–130 ngày VÀ chưa từng hủy VÀ Online TA/Aviation VÀ không có yêu cầu đặc biệt VÀ khách lẻ VÀ ADR > 101,7 EUR | Hủy | 4.627 (5,5%) | 66,7% | 66,5% (1.967) |
| L15 | không Non Refund VÀ đặt trước 14–223 ngày VÀ chưa từng hủy VÀ Online TA/Aviation VÀ ≥ 1 yêu cầu đặc biệt VÀ không cần chỗ đỗ xe VÀ khách lẻ VÀ City Hotel | Không hủy | 10.779 (12,9%) | 29,0% | 28,4% (4.600) |
| L03 | không Non Refund VÀ đặt trước ≥ 14 ngày VÀ chưa từng hủy VÀ phân khúc Direct/Corporate/Offline TA/TO/Groups/Complementary | Không hủy | 22.920 (27,5%) | 18,5% | 18,3% (9.821) |
| L02 | không Non Refund VÀ đặt trước ≤ 13 ngày | Không hủy | 17.940 (21,5%) | 12,0% | 11,9% (7.566) |
| L19 | không Non Refund VÀ đặt trước ≥ 14 ngày VÀ chưa từng hủy VÀ Online TA/Aviation VÀ ≥ 1 yêu cầu đặc biệt VÀ cần ≥ 1 chỗ đỗ xe | Không hủy | 1.283 (1,5%) | 0,0% | 0,0% (600) |

Cả 8 luật đều ổn định: tỷ lệ hủy trên tập kiểm tra chênh với tập huấn luyện không quá 0,8 điểm phần trăm.

**Viết lại bằng lời** (tỷ lệ chung của dữ liệu là 37,1%):
1. **L01.** NẾU lượt đặt có đặt cọc không hoàn tiền THÌ gần như chắc chắn bị hủy: 99,4% trên 10.179 lượt. Đây là nghịch lý, xem mục 2.4.
2. **L20.** NẾU khách từng hủy ít nhất một lần trước đó (và đặt trước từ 14 ngày) THÌ 95,2% sẽ hủy tiếp.
3. **L09.** NẾU khách lẻ đặt qua đại lý trực tuyến, không có yêu cầu đặc biệt nào, đặt trước từ 131 ngày THÌ 74,3% hủy, gấp đôi mức chung.
4. **L08.** Cùng nhóm khách trực tuyến không có yêu cầu đặc biệt, đặt trước 14–130 ngày, NẾU giá phòng trên 101,7 EUR/đêm THÌ 66,7% hủy.
5. **L15.** NẾU khách lẻ đặt City Hotel qua đại lý trực tuyến và có ít nhất một yêu cầu đặc biệt THÌ tỷ lệ hủy chỉ 29,0%. Đây là nhóm lớn thứ ba (10.779 lượt).
6. **L03.** NẾU khách chưa từng hủy, đặt từ 14 ngày, qua phân khúc trực tiếp, doanh nghiệp, đại lý truyền thống hay đoàn THÌ tỷ lệ hủy 18,5%. Đây là nhóm lớn nhất (22.920 lượt).
7. **L02.** NẾU đặt sát ngày, trong vòng 13 ngày (không Non Refund) THÌ tỷ lệ hủy chỉ 12,0%.
8. **L19.** NẾU khách có yêu cầu đặc biệt và cần chỗ đỗ xe THÌ không có lượt nào hủy: 0/1.283. Cần thận trọng với luật này, xem mục 4.

**Luật gộp ở nút trung gian** (`hinh/02b_cay_nhanh_duoi.png`). Trong nhóm khách Online TA/Aviation chưa từng hủy, đặt từ 14 ngày (30.884 lượt):
- **không có yêu cầu đặc biệt nào:** hủy **63,0%** (11.299 lượt);
- **có ít nhất 1 yêu cầu:** hủy **29,9%** (19.585 lượt).

Một yêu cầu đặc biệt đi kèm tỷ lệ hủy giảm hơn một nửa.

### 2.3. Mức quan trọng đặc trưng

KNIME Decision Tree không có sẵn chỉ số mức quan trọng, nên nhóm dùng 3 cách đo. Số liệu ở `ketqua/muc_quan_trong.csv`, hình ở `hinh/05_muc_quan_trong.png`.
1. **Random Forest (KNIME):** cộng tỷ lệ `#splits/#candidates` qua 3 tầng đầu của 100 cây (`hinh/04_rf_attribute_statistics.png`).
   - `#candidates` là số lần biến được đưa ra xét ở một nút; `#splits` là số lần biến được chọn để tách.
   - Lấy tỷ lệ để hiệu chỉnh việc mỗi nút chỉ xét một tập con ngẫu nhiên các biến.
2. **Gini (Python scikit-learn, mô hình 20 lá của Kỹ năng 1):** tổng mức giảm Gini, chuẩn hóa để tổng bằng 1.
3. **Cây KNIME (20 luật):** % lượt đặt thuộc các luật có điều kiện về biến.

| Biến | Random Forest (hạng) | Gini Python (hạng) | Cây KNIME, % lượt đặt (hạng) |
|---|---|---|---|
| `lead_time` | 1,66 (1) | 0,099 (3) | 88% (2) |
| `previous_cancellations` | 1,28 (2) | 0,074 (5) | 66% (3) |
| `market_segment` | 1,25 (3) | 0,095 (4) | 64% (4) |
| `deposit_type` | 1,14 (4) | 0,560 (1) | 100% (1) |
| `total_of_special_requests` | 0,96 (5) | 0,110 (2) | 37% (5) |
| `required_car_parking_spaces` | 0,93 (6) | 0,022 (7) | 23% (7) |
| `customer_type` | 0,92 (7) | 0,029 (6) | 35% (6) |
| `is_repeated_guest` | 0,82 (8) | 0,000 | 0% |
| `distribution_channel` | 0,78 (9) | 0,000 | 0% |
| `adr` | 0,78 (10) | 0,006 (8) | 12% (9) |
| `hotel` | 0,51 (11) | 0,005 (9) | 18% (8) |
| `season` | 0,38 (12) | 0,000 | 3% (10) |

- **Cả ba cách đo cho cùng nhóm 5 biến dẫn đầu:** `deposit_type`, `lead_time`, `previous_cancellations`, `market_segment`, `total_of_special_requests`. Chỉ thứ tự bên trong nhóm là khác nhau.
- **Cả ba cách đo cùng xếp `season`, `hotel`, `adr` ở cuối.** `distribution_channel` và `is_repeated_guest` có Gini bằng 0 và không xuất hiện trên cây đơn: thông tin của hai biến này đã nằm trong `market_segment` và `previous_cancellations`. **(suy luận)**
- **`deposit_type` chỉ hạng 4 theo Random Forest vì cách đo, không phải mâu thuẫn:**
  - ở nút gốc, mỗi lần được đưa ra xét, biến này luôn được chọn: 24/24, tỷ lệ 1,00, cao nhất trong 12 biến;
  - sau một lần tách, biến không còn gì để tách tiếp: tỷ lệ ở tầng 1 bằng 0;
  - phép cộng qua 3 tầng vì vậy có lợi cho biến số liên tục như `lead_time`, vốn được tách lại nhiều lần ở nhiều ngưỡng.

  Kết luận: **không có thước đo mức quan trọng nào là duy nhất đúng**. Báo cáo nên trình bày cả ba và nêu rõ cách tính.
- **Ba biến quan trọng nhất** (điền mục 6 file tổng quan): `deposit_type`, `lead_time`, `previous_cancellations`. Đây là ba biến có tổng thứ hạng nhỏ nhất qua ba cách đo; `market_segment` đứng ngay sau.

### 2.4. Nghịch lý "Non Refund hủy 99%"

Trên toàn bộ dữ liệu có 14.586 lượt Non Refund (12,2%), hủy 99,4%. Lượt không đặt cọc hoặc có hoàn tiền chỉ hủy 28,4%. Nghe ngược đời: khách đã trả tiền không hoàn lại thì lẽ ra ít hủy hơn. So sánh hồ sơ hai nhóm (`ketqua/non_refund_so_sanh.csv`, `hinh/07_non_refund.png`):

| Đặc điểm | Non Refund | Còn lại |
|---|---|---|
| Thuộc nhóm ≥ 10 dòng giống hệt nhau | **92,3%** | 6,9% |
| Dòng trùng hoàn toàn | 98,2% | 25,0% |
| Quốc gia ghi là Bồ Đào Nha (PRT) | **97,2%** | 32,8% |
| Phân khúc Groups / Offline TA/TO | 62,9% / 34,3% | 10,2% / 18,3% |
| Đặt qua đại lý mã 1 | 27,9% | 3,0% |
| Không có yêu cầu đặc biệt nào | 99,8% | 53,2% |
| Từng hủy trước đó | 25,0% | 2,7% |
| City Hotel | 88,2% | 63,4% |
| Số ngày đặt trước, trung vị | 183 ngày | 57 ngày |

**Diễn giải (suy luận):**
- **Phần lớn lượt Non Refund không giống lượt đặt của từng khách lẻ.** Chúng là những khối phòng giống hệt nhau, do đại lý, hãng lữ hành hoặc đoàn đặt trước khoảng nửa năm. Quốc gia gần như toàn ghi PRT và gần như không có yêu cầu đặc biệt. Khối phòng không dùng đến thì bị hủy cả loạt.
- **Việc quốc gia gần như toàn là PRT hợp với nhận xét của Yang và Miao (2024):** quốc gia chỉ được xác nhận lúc nhận phòng. Lượt đặt bị hủy trước khi khách đến có thể giữ giá trị mặc định.
- Do đó `deposit_type = Non Refund` trong dữ liệu này **là dấu hiệu nhận ra một loại lượt đặt**, gồm đặt khối, đặt đoàn qua đại lý, **chứ không phải nguyên nhân gây hủy**. Không thể kết luận "bỏ chính sách không hoàn tiền sẽ giảm hủy phòng".
- Dữ liệu không cho biết khách sạn có thực thu tiền của các lượt hủy này hay không, nên không đánh giá được thiệt hại doanh thu.

**Hệ quả với `lead_time`** (`hinh/08_huy_theo_lead_time.png`, `ketqua/ty_le_huy_theo_nhom.csv`):
- Mục 2.4 file tổng quan ghi lượt đặt trước hơn 365 ngày hủy 67,7%. Nhưng khi bỏ lượt Non Refund, nhóm này chỉ hủy **20,6%** (1.282 lượt).
- Phần lớn lượt đặt rất sớm là các khối Non Refund: 1.865/3.147 lượt.
- Bỏ Non Refund đi, tỷ lệ hủy tăng đều theo số ngày đặt trước: 6,4% (đặt trong ngày) → 10,4% (1–7 ngày) → 21,2% (8–13) → 28,4% (14–30) → 32,2% (31–90) → 34,8% (91–180) → 39,8% (181–365).

  Quan hệ "đặt càng sớm càng dễ hủy" vẫn đúng trong vòng một năm, nhưng con số 67,7% phóng đại hiệu ứng này.

### 2.5. Khuyến nghị cho khách sạn, kèm số liệu chứng minh

Số liệu chứng minh lấy từ toàn bộ 119.203 lượt (`ketqua/ty_le_huy_theo_nhom.csv`), trừ khi ghi khác. Đây là liên hệ thống kê; hiệu quả của từng biện pháp cần thử nghiệm thực tế.

**A. Theo từng khách** (gắn cờ cho từng lượt đặt khi lượt đặt được tạo; nối với mô hình dự đoán của Kỹ năng 1):

| Cờ | Luật | Số liệu chứng minh | Hành động đề xuất |
|---|---|---|---|
| 🔴 Khách từng hủy | L20 | Lượt không Non Refund: khách từng hủy 1 lần thì hủy 86,6% (2.516 lượt); chưa từng hủy chỉ 26,9% (101.784 lượt). Mức ≥ 2 lần chỉ 36,0% nhưng nhóm nhỏ (317 lượt). | Yêu cầu xác nhận lại trước ngày đến hoặc đặt cọc một phần; tính lượt này vào số phòng có thể bán vượt (overbooking). |
| 🔴 Khách trực tuyến, không có yêu cầu đặc biệt, đặt sớm | L09, L08 | Online TA không Non Refund: 0 yêu cầu hủy 54,6% (20.652 lượt); 1 yêu cầu 27,6%; 2 yêu cầu 24,8%; ≥ 3 yêu cầu 19,9%. | Gửi email xác nhận, mời khách chọn yêu cầu (giờ nhận phòng, loại giường…) để tăng gắn kết; nhắc thanh toán trước ngày hết hạn hủy miễn phí. |
| 🟢 Đặt sát ngày | L02 | Đặt trong ngày hủy 6,4%, 1–7 ngày 10,4% (không Non Refund) | Không cần can thiệp; ưu tiên bán phòng trống phút chót cho nhóm này. |

**B. Theo từng nhóm khách** (theo phân khúc thị trường; khi Kỹ năng 2 có kết quả gom nhóm thì đối chiếu thêm):

| Nhóm khách | Luật | Số liệu chứng minh | Chiến lược đề xuất |
|---|---|---|---|
| Đặt khối qua đại lý, hãng lữ hành, đoàn (Non Refund) | L01 | 14.586 lượt, hủy 99,4%; 92,3% là khối ≥ 10 dòng giống hệt; đại lý mã 1 chiếm 27,9% | Quản lý bằng hợp đồng khối phòng có ngày trả phòng (release date); theo dõi tỷ lệ hủy theo từng đại lý; **tách nhóm này khỏi dự báo công suất của khách lẻ**. |
| Khách qua đại lý trực tuyến (Online TA) | L09, L08, L15 | Không Non Refund: Online TA hủy 36,7% (56.351 lượt), cao nhất; Direct 15,3%, Corporate 13,7%, Offline TA/TO 17,2% | Ưu đãi khi đặt trực tiếp trên website khách sạn (giá, quyền lợi) để chuyển dần khách sang kênh ít hủy hơn. |
| Khách trực tiếp, doanh nghiệp, đại lý truyền thống | L03 | 22.920 lượt huấn luyện, hủy 18,5% | Nhóm ổn định: chăm sóc khách quen, ưu đãi khách doanh nghiệp. |

## 3. Đối chiếu với nghiên cứu trước (cho mục 4.5 và 4.10)

Chỉ dùng nguồn trong mục 8 file tổng quan. Số liệu của Eşidir (2025) và Yang và Miao (2024) đã được đối chiếu với toàn văn khi làm Kỹ năng 1 (xem `01_phanloai/nhan-xet.md`, mục 5).

- **Eşidir (2025)** dùng SHAP trên Random Forest.
  - Ba biến ảnh hưởng nhiều nhất trong nghiên cứu này là `lead_time`, `hotel`, `adr`. Nhóm biến chung của cả 4 mô hình là `lead_time`, `customer_type`, `market_segment`, `previous_cancellations`.
  - Ba trong bốn biến chung này (`lead_time`, `market_segment`, `previous_cancellations`) nằm trong nhóm 5 biến dẫn đầu của nhóm theo cả ba cách đo.
  - Khác biệt: nhóm thấy `hotel` và `adr` ít quan trọng, còn `deposit_type` quan trọng nhất. Lý do có thể là cách đo khác (SHAP so với số lần tách và mức giảm Gini) và cây đơn dồn tác động vào lần tách đầu. **(suy luận)**
- **Yang và Miao (2024)** loại biến quốc gia vì quốc gia chỉ được xác nhận lúc nhận phòng. Quan sát 97,2% lượt Non Refund ghi PRT ở mục 2.4 phù hợp với lý do đó. Nhóm cũng không đưa `country` vào mô hình.
- **Antonio và cộng sự (2019)** là nguồn dữ liệu. Các đặc điểm nêu ở mục 2.4 là quan sát của nhóm trên dữ liệu, không trích từ bài báo gốc.

## 4. Hạn chế

- **Nghi rò rỉ thông tin ở `required_car_parking_spaces` (suy luận).** Có đúng 0 lượt hủy trong 7.408 lượt có yêu cầu chỗ đỗ xe (toàn bộ dữ liệu). Mức tuyệt đối này gợi ý số chỗ đỗ xe có thể được ghi hoặc cập nhật lúc khách đến, giống `booking_changes`. Cần kiểm tra mô tả biến trong Antonio và cộng sự (2019) trước khi dùng L19 làm khuyến nghị. `total_of_special_requests` có thể có vấn đề tương tự nhưng nhẹ hơn, vì tỷ lệ hủy không bằng 0.
- **Liên hệ không phải nhân quả.** Ví dụ, mời khách thêm yêu cầu đặc biệt chưa chắc làm giảm hủy phòng; khách có yêu cầu có thể vốn là khách chắc chắn sẽ đến.
- **Cây đơn với tối thiểu 500 bản ghi/nút** chỉ cho 20 luật thô. Các luật sâu kém ổn định (mục 2.1).
- **Dữ liệu trùng.** 98,2% lượt Non Refund là dòng trùng. Dòng trùng làm luật L01 "nặng" hơn trong mô hình.
- **Dữ liệu 2015–2017, trước đại dịch** (Silvestre và cộng sự, 2026), chỉ gồm hai khách sạn ở Bồ Đào Nha.

## 5. So sánh công cụ (gợi ý cho mục 4.9)

| Tiêu chí | KNIME | Python scikit-learn |
|---|---|---|
| Xuất luật | Node Decision Tree to Ruleset cho bảng luật kèm số lượt, không cần code | `export_text` cho dạng văn bản; muốn có số lượt và tỷ lệ hủy theo luật thì phải tự viết code |
| Mức quan trọng | Cây đơn không có; phải chạy thêm Random Forest và tự diễn giải `#splits/#candidates` | Có sẵn `feature_importances_` |
| Kiểm chứng, đổi ngôn ngữ luật | Khó làm trong giao diện | Linh hoạt; nhóm dùng Python để kiểm chứng và viết lại luật tiếng Việt |
| Chi phí, bảo mật | Miễn phí, chạy cục bộ | Miễn phí, chạy cục bộ |
