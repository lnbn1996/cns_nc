```python
import pandas as pd
import numpy as np

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nMissing values per column:")
print(df.isna().sum())
print("\nFirst 5 rows:")
print(df.head())
print("\nUnique values in c01, c02, c03, c04, c06, c07:")
for col in ['c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c04_dat_truoc', 'c06_loai_chuyen_di', 'c07_tung_huy_doi_lich']:
    print(f"--- {col} ---")
    print(df[col].value_counts(dropna=False))


```

```text
Shape: (113, 20)
Columns: ['ma_phan_hoi', 'c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c04_dat_truoc', 'c05_kenh_dat', 'c06_loai_chuyen_di', 'c07_tung_huy_doi_lich', 'c08_ly_do_huy', 'c09_huy_mien_phi_de_dat', 'c10_gia', 'c10_vi_tri', 'c10_diem_danh_gia', 'c10_chinh_sach_huy', 'c10_tien_nghi', 'c10_hinh_anh_thuc_te', 'c11_thoi_diem_di', 'c12_san_sang_dung_ai_goi_y', 'c13_chap_nhan_ai_phan_tich_du_lieu', 'c14_y_kien_mo']

Missing values per column:
ma_phan_hoi                            0
c01_nhom_tuoi                          0
c02_nghe_nghiep                        0
c03_so_lan_dat_12_thang                0
c04_dat_truoc                         32
c05_kenh_dat                          32
c06_loai_chuyen_di                    32
c07_tung_huy_doi_lich                 32
c08_ly_do_huy                         71
c09_huy_mien_phi_de_dat               32
c10_gia                               32
c10_vi_tri                            32
c10_diem_danh_gia                     32
c10_chinh_sach_huy                    32
c10_tien_nghi                         32
c10_hinh_anh_thuc_te                  32
c11_thoi_diem_di                      32
c12_san_sang_dung_ai_goi_y            32
c13_chap_nhan_ai_phan_tich_du_lieu    32
c14_y_kien_mo                         84
dtype: int64

First 5 rows:
  ma_phan_hoi c01_nhom_tuoi     c02_nghe_nghiep c03_so_lan_dat_12_thang c04_dat_truoc                                                                            c05_kenh_dat    c06_loai_chuyen_di c07_tung_huy_doi_lich             c08_ly_do_huy  c09_huy_mien_phi_de_dat  c10_gia  c10_vi_tri  c10_diem_danh_gia  c10_chinh_sach_huy  c10_tien_nghi  c10_hinh_anh_thuc_te       c11_thoi_diem_di  c12_san_sang_dung_ai_goi_y  c13_chap_nhan_ai_phan_tich_du_lieu                                          c14_y_kien_mo
0        R001         18–24  Sinh viên/học viên            Chưa lần nào           NaN                                                                                     NaN                   NaN                   NaN                       NaN                      NaN      NaN         NaN                NaN                 NaN            NaN                   NaN                    NaN                         NaN                                 NaN                                                    NaN
1        R002         25–34           Nhân viên            Chưa lần nào           NaN                                                                                     NaN                   NaN                   NaN                       NaN                      NaN      NaN         NaN                NaN                 NaN            NaN                   NaN                    NaN                         NaN                                 NaN                                                    NaN
2        R003         25–34  Sinh viên/học viên                     1–2  Trên 30 ngày           Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka;Gọi điện hoặc nhắn tin  Cá nhân hoặc cặp đôi                  Chưa                       NaN                      5.0      5.0         4.0                5.0                 4.0            4.0                   4.0  Cuối tuần;Ngày thường                         3.0                                 3.0  Vị trí hoặc giá quá cao. Dịch vụ khách hàng không tốt
3        R004         25–34           Nhân viên                     1–2      1–3 ngày                                                                  Gọi điện hoặc nhắn tin              Gia đình                  Chưa                       NaN                      5.0      5.0         4.0                3.0                 5.0            5.0                   5.0              Cuối tuần                         4.0                                 4.0                            Hình ảnh không đúng thực tế
4        R005         25–34   Kinh doanh, tự do               6 trở lên     8–30 ngày  Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka;Qua công ty hoặc đại lý du lịch  Cá nhân hoặc cặp đôi         2 lần trở lên  Thời tiết hoặc thiên tai                      5.0      5.0         4.0                3.0                 2.0            3.0                   5.0               Cuối năm                         4.0                                 2.0                                          Bị tư vấn mệt

Unique values in c01, c02, c03, c04, c06, c07:
--- c01_nhom_tuoi ---
c01_nhom_tuoi
18–24         55
25–34         44
35–44         12
45 trở lên     2
Name: count, dtype: int64
--- c02_nghe_nghiep ---
c02_nghe_nghiep
Sinh viên/học viên    51
Nhân viên             45
Khác                   9
Kinh doanh, tự do      8
Name: count, dtype: int64
--- c03_so_lan_dat_12_thang ---
c03_so_lan_dat_12_thang
1–2             48
Chưa lần nào    32
3–5             22
6 trở lên       11
Name: count, dtype: int64
--- c04_dat_truoc ---
c04_dat_truoc
1–3 ngày        39
NaN             32
4–7 ngày        20
8–30 ngày       10
Trong ngày       9
Trên 30 ngày     3
Name: count, dtype: int64
--- c06_loai_chuyen_di ---
c06_loai_chuyen_di
NaN                     32
Cá nhân hoặc cặp đôi    26
Gia đình                25
Nhóm bạn                21
Công tác                 9
Name: count, dtype: int64
--- c07_tung_huy_doi_lich ---
c07_tung_huy_doi_lich
Chưa             39
NaN              32
1 lần            30
2 lần trở lên    12
Name: count, dtype: int64


```

```python
import pandas as pd
import numpy as np

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')

# 1. Data integrity checks
print("Duplicate ma_phan_hoi:", df['ma_phan_hoi'].duplicated().sum())

booked = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
not_booked = df[df['c03_so_lan_dat_12_thang'] == 'Chưa lần nào'].copy()
print(f"Total: {len(df)}, Booked (c03 != Chưa lần nào): {len(booked)}, Not booked: {len(not_booked)}")

# Check if not_booked has any non-null in c04..c14
c04_to_c14 = df.columns[4:]
print("Any non-null in c04..c14 for not_booked:", not_booked[c04_to_c14].notna().any().any())

# Check if booked has any null in c04..c13 (excluding c08)
c04_to_c13_no_c08 = [c for c in df.columns[4:-1] if c != 'c08_ly_do_huy']
print("Any null in c04..c13 (excl c08) for booked:", booked[c04_to_c13_no_c08].isna().any().any())

# Check c07 and c08 consistency
cancelled = booked[booked['c07_tung_huy_doi_lich'] != 'Chưa'].copy()
not_cancelled = booked[booked['c07_tung_huy_doi_lich'] == 'Chưa'].copy()
print(f"Cancelled (c07 != Chưa): {len(cancelled)}, Not cancelled: {len(not_cancelled)}")
print("Any null in c08 for cancelled:", cancelled['c08_ly_do_huy'].isna().any())
print("Any non-null in c08 for not_cancelled:", not_cancelled['c08_ly_do_huy'].notna().any())

# 2. Frequencies for single-select: c01, c02, c03, c04, c06, c07
def freq_single(series, order=None):
    n = len(series)
    vc = series.value_counts()
    if order:
        res = [(k, int(vc.get(k, 0)), vc.get(k, 0)/n*100) for k in order]
        # check if any missing keys
        extra = set(vc.index) - set(order)
        if extra:
            print("EXTRA KEYS:", extra)
    else:
        res = [(k, int(v), v/n*100) for k, v in vc.items()]
    return n, res

def freq_multi(series):
    n = len(series)
    counts = {}
    for val in series.dropna():
        parts = [p.strip() for p in str(val).split(';') if p.strip()]
        for p in parts:
            counts[p] = counts.get(p, 0) + 1
    # sort descending by count
    res = sorted([(k, v, v/n*100) for k, v in counts.items()], key=lambda x: -x[1])
    return n, res

single_specs = [
    ('c01_nhom_tuoi', df['c01_nhom_tuoi'], ['18–24', '25–34', '35–44', '45 trở lên']),
    ('c02_nghe_nghiep', df['c02_nghe_nghiep'], ['Sinh viên/học viên', 'Nhân viên', 'Kinh doanh, tự do', 'Khác']),
    ('c03_so_lan_dat_12_thang', df['c03_so_lan_dat_12_thang'], ['Chưa lần nào', '1–2', '3–5', '6 trở lên']),
    ('c04_dat_truoc', booked['c04_dat_truoc'], ['Trong ngày', '1–3 ngày', '4–7 ngày', '8–30 ngày', 'Trên 30 ngày']),
    ('c06_loai_chuyen_di', booked['c06_loai_chuyen_di'], ['Cá nhân hoặc cặp đôi', 'Gia đình', 'Nhóm bạn', 'Công tác']),
    ('c07_tung_huy_doi_lich', booked['c07_tung_huy_doi_lich'], ['Chưa', '1 lần', '2 lần trở lên']),
]

print("\n=== SINGLE SELECT ===")
for name, s, order in single_specs:
    n, res = freq_single(s, order)
    print(f"\n{name} (n={n}):")
    for k, cnt, pct in res:
        print(f"  {k}: {cnt} ({pct:.2f}%)")

print("\n=== MULTI SELECT ===")
multi_specs = [
    ('c05_kenh_dat', booked['c05_kenh_dat']),
    ('c08_ly_do_huy', cancelled['c08_ly_do_huy']),
    ('c11_thoi_diem_di', booked['c11_thoi_diem_di']),
]
for name, s in multi_specs:
    n, res = freq_multi(s)
    print(f"\n{name} (n={n}):")
    for k, cnt, pct in res:
        print(f"  {k}: {cnt} ({pct:.2f}%)")

# 3. Likert scales
likert_cols = [
    'c09_huy_mien_phi_de_dat',
    'c10_gia', 'c10_vi_tri', 'c10_diem_danh_gia',
    'c10_chinh_sach_huy', 'c10_tien_nghi', 'c10_hinh_anh_thuc_te',
    'c12_san_sang_dung_ai_goi_y', 'c13_chap_nhan_ai_phan_tich_du_lieu'
]
print("\n=== LIKERT STATS (n=81) ===")
likert_rows = []
for col in likert_cols:
    s = booked[col].astype(int)
    n = len(s)
    mean = s.mean()
    std = s.std(ddof=1)
    vc = s.value_counts()
    counts = [int(vc.get(i, 0)) for i in range(1, 6)]
    likert_rows.append((col, n, mean, std, counts))
    print(f"{col}: n={n}, mean={mean:.2f} ({mean:.4f}), std={std:.2f} ({std:.4f}), counts(1-5)={counts}")

print("\n=== C10 RANKING ===")
c10_rows = [r for r in likert_rows if r[0].startswith('c10_')]
c10_rows.sort(key=lambda x: (-x[2], x[3]))
for rank, r in enumerate(c10_rows, 1):
    print(f"Rank {rank}: {r[0]} | mean={r[2]:.2f} ({r[2]:.4f}) | std={r[3]:.2f} ({r[3]:.4f}) | counts={r[4]}")

# 4. Open-ended c14
print("\n=== C14 OPEN-ENDED RESPONSES ===")
c14_non_empty = df[df['c14_y_kien_mo'].notna() & (df['c14_y_kien_mo'].astype(str).str.strip() != '')][['ma_phan_hoi', 'c14_y_kien_mo']]
print(f"Total non-empty c14 responses: {len(c14_non_empty)}")
for idx, row in c14_non_empty.iterrows():
    print(f"  {row['ma_phan_hoi']}: {repr(row['c14_y_kien_mo'])}")


```

```text
Duplicate ma_phan_hoi: 0
Total: 113, Booked (c03 != Chưa lần nào): 81, Not booked: 32
Any non-null in c04..c14 for not_booked: False
Any null in c04..c13 (excl c08) for booked: False
Cancelled (c07 != Chưa): 42, Not cancelled: 39
Any null in c08 for cancelled: False
Any non-null in c08 for not_cancelled: False

=== SINGLE SELECT ===

c01_nhom_tuoi (n=113):
  18–24: 55 (48.67%)
  25–34: 44 (38.94%)
  35–44: 12 (10.62%)
  45 trở lên: 2 (1.77%)

c02_nghe_nghiep (n=113):
  Sinh viên/học viên: 51 (45.13%)
  Nhân viên: 45 (39.82%)
  Kinh doanh, tự do: 8 (7.08%)
  Khác: 9 (7.96%)

c03_so_lan_dat_12_thang (n=113):
  Chưa lần nào: 32 (28.32%)
  1–2: 48 (42.48%)
  3–5: 22 (19.47%)
  6 trở lên: 11 (9.73%)

c04_dat_truoc (n=81):
  Trong ngày: 9 (11.11%)
  1–3 ngày: 39 (48.15%)
  4–7 ngày: 20 (24.69%)
  8–30 ngày: 10 (12.35%)
  Trên 30 ngày: 3 (3.70%)

c06_loai_chuyen_di (n=81):
  Cá nhân hoặc cặp đôi: 26 (32.10%)
  Gia đình: 25 (30.86%)
  Nhóm bạn: 21 (25.93%)
  Công tác: 9 (11.11%)

c07_tung_huy_doi_lich (n=81):
  Chưa: 39 (48.15%)
  1 lần: 30 (37.04%)
  2 lần trở lên: 12 (14.81%)

=== MULTI SELECT ===

c05_kenh_dat (n=81):
  Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka: 49 (60.49%)
  Gọi điện hoặc nhắn tin: 43 (53.09%)
  Website hoặc ứng dụng của khách sạn: 29 (35.80%)
  Qua công ty hoặc đại lý du lịch: 7 (8.64%)
  Khác: 3 (3.70%)

c08_ly_do_huy (n=42):
  Thay đổi kế hoạch: 30 (71.43%)
  Tìm được giá tốt hơn: 14 (33.33%)
  Thời tiết hoặc thiên tai: 7 (16.67%)
  Công việc hoặc sức khỏe: 6 (14.29%)
  Khác: 3 (7.14%)
  Đặt nhiều nơi để so sánh: 1 (2.38%)

c11_thoi_diem_di (n=81):
  Cuối tuần: 38 (46.91%)
  Lễ, Tết: 38 (46.91%)
  Nghỉ hè: 36 (44.44%)
  Ngày thường: 25 (30.86%)
  Cuối năm: 20 (24.69%)

=== LIKERT STATS (n=81) ===
c09_huy_mien_phi_de_dat: n=81, mean=4.54 (4.5432), std=0.78 (0.7754), counts(1-5)=[0, 1, 11, 12, 57]
c10_gia: n=81, mean=4.51 (4.5062), std=0.71 (0.7093), counts(1-5)=[0, 1, 7, 23, 50]
c10_vi_tri: n=81, mean=4.37 (4.3704), std=0.77 (0.7656), counts(1-5)=[1, 0, 8, 31, 41]
c10_diem_danh_gia: n=81, mean=4.21 (4.2099), std=0.80 (0.8018), counts(1-5)=[0, 1, 16, 29, 35]
c10_chinh_sach_huy: n=81, mean=4.10 (4.0988), std=0.87 (0.8747), counts(1-5)=[1, 2, 15, 33, 30]
c10_tien_nghi: n=81, mean=4.52 (4.5185), std=0.73 (0.7265), counts(1-5)=[1, 0, 5, 25, 50]
c10_hinh_anh_thuc_te: n=81, mean=4.62 (4.6173), std=0.56 (0.5605), counts(1-5)=[0, 0, 3, 25, 53]
c12_san_sang_dung_ai_goi_y: n=81, mean=3.80 (3.8025), std=0.99 (0.9927), counts(1-5)=[1, 6, 25, 25, 24]
c13_chap_nhan_ai_phan_tich_du_lieu: n=81, mean=3.94 (3.9383), std=1.03 (1.0289), counts(1-5)=[2, 5, 18, 27, 29]

=== C10 RANKING ===
Rank 1: c10_hinh_anh_thuc_te | mean=4.62 (4.6173) | std=0.56 (0.5605) | counts=[0, 0, 3, 25, 53]
Rank 2: c10_tien_nghi | mean=4.52 (4.5185) | std=0.73 (0.7265) | counts=[1, 0, 5, 25, 50]
Rank 3: c10_gia | mean=4.51 (4.5062) | std=0.71 (0.7093) | counts=[0, 1, 7, 23, 50]
Rank 4: c10_vi_tri | mean=4.37 (4.3704) | std=0.77 (0.7656) | counts=[1, 0, 8, 31, 41]
Rank 5: c10_diem_danh_gia | mean=4.21 (4.2099) | std=0.80 (0.8018) | counts=[0, 1, 16, 29, 35]
Rank 6: c10_chinh_sach_huy | mean=4.10 (4.0988) | std=0.87 (0.8747) | counts=[1, 2, 15, 33, 30]

=== C14 OPEN-ENDED RESPONSES ===
Total non-empty c14 responses: 29
  R003: 'Vị trí hoặc giá quá cao. Dịch vụ khách hàng không tốt'
  R004: 'Hình ảnh không đúng thực tế'
  R005: 'Bị tư vấn mệt'
  R012: 'phòng khác so với giới thiệu'
  R016: 'Chất lượng dịch vụ và cơ sở vật chất'
  R019: 'ít người ở và đánh giá thấp'
  R025: 'Phải gọi điện để đặt phòng'
  R026: 'Chất lượng phòng quá tệ hoặc mất tiền cọc khi hủy'
  R028: 'Thiếu tiện nghi như không có thang máy khi phải ở tầng cao'
  R029: 'Hủy phòng bị tốn phí'
  R032: 'treo đầu dê bán thịt chóa'
  R033: 'hình ảnh thực tế trên trang web'
  R038: 'Đặt phòng không biết chỗ đó cod thật hay không và sợ mất cọc'
  R040: 'Không có hình ảnh khi chọn phòng khiến tôi ngại đặt phòng'
  R042: 'Quá nhiều lựa chọn'
  R048: 'Sợ bị lừa vs phòng ko giống trong ảnh hoặc khác so vs thực tế'
  R050: 'Giá cả kh rõ ràng hoặc nhân viên không niềm nở khi trao đổi'
  R053: 'sợ ma'
  R066: 'là phải trao đổi trực tiếp'
  R071: 'giá và thái độ và thời gian phản hồi'
  R077: 'chính sách hủy'
  R082: 'Tốn phí'
  R084: 'So được giá tốt hơn ở nền tảng khác, thay đổi kế hoạch, đọc thêm về đánh giá ở nơi khác'
  R087: 'Phải có visa'
  R089: 'Riêng tư và không an toàn'
  R096: 'không được hoàn tiền'
  R103: 'Vệ sinh không đảm bảo'
  R104: 'Ngại vì thay đổi kế hoạch'
  R110: 'do sự thay đổi lịch trình bất ngờ'


```

```python
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import pandas as pd
import numpy as np

# Check available fonts supporting Vietnamese
fonts = [f.name for f in fm.fontManager.ttflist]
preferred = ['DejaVu Sans', 'Liberation Sans', 'Noto Sans', 'Arial', 'Roboto']
avail = [p for p in preferred if p in fonts]
print("Available preferred fonts:", avail)

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
booked = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
cancelled = booked[booked['c07_tung_huy_doi_lich'] != 'Chưa'].copy()

# Verify combined metrics for insights
print("18-34 age:", len(df[df['c01_nhom_tuoi'].isin(['18–24', '25–34'])]), "/", len(df), f"({len(df[df['c01_nhom_tuoi'].isin(['18–24', '25–34'])])/len(df)*100:.2f}%)")
print("SV + NV:", len(df[df['c02_nghe_nghiep'].isin(['Sinh viên/học viên', 'Nhân viên'])]), "/", len(df), f"({len(df[df['c02_nghe_nghiep'].isin(['Sinh viên/học viên', 'Nhân viên'])])/len(df)*100:.2f}%)")
print("c04 <=3 days:", len(booked[booked['c04_dat_truoc'].isin(['Trong ngày', '1–3 ngày'])]), "/", len(booked), f"({len(booked[booked['c04_dat_truoc'].isin(['Trong ngày', '1–3 ngày'])])/len(booked)*100:.2f}%)")
print("c04 <=7 days:", len(booked[booked['c04_dat_truoc'].isin(['Trong ngày', '1–3 ngày', '4–7 ngày'])]), "/", len(booked), f"({len(booked[booked['c04_dat_truoc'].isin(['Trong ngày', '1–3 ngày', '4–7 ngày'])])/len(booked)*100:.2f}%)")
print("c07 cancelled >=1:", len(cancelled), "/", len(booked), f"({len(cancelled)/len(booked)*100:.2f}%)")
print("c09 >=4:", len(booked[booked['c09_huy_mien_phi_de_dat'] >= 4]), "/", len(booked), f"({len(booked[booked['c09_huy_mien_phi_de_dat'] >= 4])/len(booked)*100:.2f}%)")
print("c09 ==5:", len(booked[booked['c09_huy_mien_phi_de_dat'] == 5]), "/", len(booked), f"({len(booked[booked['c09_huy_mien_phi_de_dat'] == 5])/len(booked)*100:.2f}%)")
print("c10_hinh_anh >=4:", len(booked[booked['c10_hinh_anh_thuc_te'] >= 4]), "/", len(booked), f"({len(booked[booked['c10_hinh_anh_thuc_te'] >= 4])/len(booked)*100:.2f}%)")
print("c12 >=4:", len(booked[booked['c12_san_sang_dung_ai_goi_y'] >= 4]), "/", len(booked), f"({len(booked[booked['c12_san_sang_dung_ai_goi_y'] >= 4])/len(booked)*100:.2f}%)")
print("c12 ==3:", len(booked[booked['c12_san_sang_dung_ai_goi_y'] == 3]), "/", len(booked), f"({len(booked[booked['c12_san_sang_dung_ai_goi_y'] == 3])/len(booked)*100:.2f}%)")
print("c13 >=4:", len(booked[booked['c13_chap_nhan_ai_phan_tich_du_lieu'] >= 4]), "/", len(booked), f"({len(booked[booked['c13_chap_nhan_ai_phan_tich_du_lieu'] >= 4])/len(booked)*100:.2f}%)")
print("c13 ==3:", len(booked[booked['c13_chap_nhan_ai_phan_tich_du_lieu'] == 3]), "/", len(booked), f"({len(booked[booked['c13_chap_nhan_ai_phan_tich_du_lieu'] == 3])/len(booked)*100:.2f}%)")

# Average channels selected in c05
c05_counts = booked['c05_kenh_dat'].apply(lambda x: len([p.strip() for p in str(x).split(';') if p.strip()]))
print("c05 avg channels per person:", c05_counts.mean(), "multi-channel count:", (c05_counts >= 2).sum(), f"({(c05_counts >= 2).mean()*100:.2f}%)")

# Verify c14 themes
themes = {
    'Giá cả, phí hủy và chính sách hoàn/cọc': ['R003', 'R026', 'R029', 'R038', 'R050', 'R071', 'R077', 'R082', 'R084', 'R096'],
    'Hình ảnh/thông tin sai thực tế, đánh giá thấp và lo ngại lừa đảo': ['R004', 'R012', 'R019', 'R032', 'R033', 'R038', 'R040', 'R048', 'R084'],
    'Dịch vụ khách hàng và rào cản giao tiếp/quy trình đặt phòng': ['R003', 'R005', 'R016', 'R025', 'R050', 'R066', 'R071', 'R087'],
    'Chất lượng cơ sở vật chất, vệ sinh và tiện nghi': ['R016', 'R026', 'R028', 'R103'],
    'Thay đổi kế hoạch, lịch trình đột xuất': ['R084', 'R104', 'R110'],
    'Tâm lý, an toàn/riêng tư và yếu tố khác': ['R042', 'R053', 'R089'],
}
c14_ids = set(df[df['c14_y_kien_mo'].notna() & (df['c14_y_kien_mo'].astype(str).str.strip() != '')]['ma_phan_hoi'])
covered = set()
for k, v in themes.items():
    print(f"Theme '{k}': {len(v)} ý kiến -> {v}")
    covered.update(v)
print("Uncovered c14 IDs:", c14_ids - covered)
print("Extra IDs:", covered - c14_ids)


```

```text
Available preferred fonts: ['DejaVu Sans', 'Liberation Sans', 'Noto Sans']
18-34 age: 99 / 113 (87.61%)
SV + NV: 96 / 113 (84.96%)
c04 <=3 days: 48 / 81 (59.26%)
c04 <=7 days: 68 / 81 (83.95%)
c07 cancelled >=1: 42 / 81 (51.85%)
c09 >=4: 69 / 81 (85.19%)
c09 ==5: 57 / 81 (70.37%)
c10_hinh_anh >=4: 78 / 81 (96.30%)
c12 >=4: 49 / 81 (60.49%)
c12 ==3: 25 / 81 (30.86%)
c13 >=4: 56 / 81 (69.14%)
c13 ==3: 18 / 81 (22.22%)
c05 avg channels per person: 1.617283950617284 multi-channel count: 36 (44.44%)
Theme 'Giá cả, phí hủy và chính sách hoàn/cọc': 10 ý kiến -> ['R003', 'R026', 'R029', 'R038', 'R050', 'R071', 'R077', 'R082', 'R084', 'R096']
Theme 'Hình ảnh/thông tin sai thực tế, đánh giá thấp và lo ngại lừa đảo': 9 ý kiến -> ['R004', 'R012', 'R019', 'R032', 'R033', 'R038', 'R040', 'R048', 'R084']
Theme 'Dịch vụ khách hàng và rào cản giao tiếp/quy trình đặt phòng': 8 ý kiến -> ['R003', 'R005', 'R016', 'R025', 'R050', 'R066', 'R071', 'R087']
Theme 'Chất lượng cơ sở vật chất, vệ sinh và tiện nghi': 4 ý kiến -> ['R016', 'R026', 'R028', 'R103']
Theme 'Thay đổi kế hoạch, lịch trình đột xuất': 3 ý kiến -> ['R084', 'R104', 'R110']
Theme 'Tâm lý, an toàn/riêng tư và yếu tố khác': 3 ý kiến -> ['R042', 'R053', 'R089']
Uncovered c14 IDs: set()
Extra IDs: set()


```

```python
import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd
import numpy as np

# Configure font for Vietnamese
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Noto Sans', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
booked = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
cancelled = booked[booked['c07_tung_huy_doi_lich'] != 'Chưa'].copy()

# Color palette (clean, muted professional palette)
palette_pie = ['#2B5B84', '#4A89B8', '#7FB3D5', '#B0D4E8', '#D9EAF4']
palette_pie3 = ['#2B5B84', '#5B9BD5', '#A9CCE3']
palette_pie4 = ['#2B5B84', '#4A89B8', '#85B8D8', '#C4DFEE']

# ==========================================
# CHART 1: Pie charts for c04, c06, c07
# ==========================================
fig, axes = plt.subplots(1, 3, figsize=(18, 6.2), dpi=180)
fig.patch.set_facecolor('white')

# c04
c04_order = ['Trong ngày', '1–3 ngày', '4–7 ngày', '8–30 ngày', 'Trên 30 ngày']
c04_counts = [int((booked['c04_dat_truoc'] == k).sum()) for k in c04_order]
c04_n = len(booked)
wedges, texts, autotexts = axes[0].pie(
    c04_counts,
    autopct=lambda p: f'{p:.1f}%' if p >= 3.5 else '',
    startangle=140,
    colors=palette_pie,
    pctdistance=0.72,
    wedgeprops=dict(edgecolor='white', linewidth=1.5)
)
for at in autotexts:
    at.set_fontsize(10)
    at.set_fontweight('bold')
    at.set_color('#1A1A1A')
axes[0].set_title(f'c04. Thời gian đặt phòng trước ngày ở\n(n = {c04_n})', fontsize=12.5, fontweight='bold', pad=12, color='#1F2937')
c04_legend = [f'{k}: {v} ({v/c04_n*100:.1f}%)' for k, v in zip(c04_order, c04_counts)]
axes[0].legend(wedges, c04_legend, loc='upper center', bbox_to_anchor=(0.5, -0.02), frameon=False, fontsize=9.5, ncol=1)

# c06
c06_order = ['Cá nhân hoặc cặp đôi', 'Gia đình', 'Nhóm bạn', 'Công tác']
c06_counts = [int((booked['c06_loai_chuyen_di'] == k).sum()) for k in c06_order]
c06_n = len(booked)
wedges, texts, autotexts = axes[1].pie(
    c06_counts,
    autopct='%1.1f%%',
    startangle=140,
    colors=palette_pie4,
    pctdistance=0.68,
    wedgeprops=dict(edgecolor='white', linewidth=1.5)
)
for at in autotexts:
    at.set_fontsize(10)
    at.set_fontweight('bold')
    at.set_color('#1A1A1A')
axes[1].set_title(f'c06. Loại chuyến đi thường đặt phòng\n(n = {c06_n})', fontsize=12.5, fontweight='bold', pad=12, color='#1F2937')
c06_legend = [f'{k}: {v} ({v/c06_n*100:.1f}%)' for k, v in zip(c06_order, c06_counts)]
axes[1].legend(wedges, c06_legend, loc='upper center', bbox_to_anchor=(0.5, -0.02), frameon=False, fontsize=9.5, ncol=1)

# c07
c07_order = ['Chưa', '1 lần', '2 lần trở lên']
c07_counts = [int((booked['c07_tung_huy_doi_lich'] == k).sum()) for k in c07_order]
c07_n = len(booked)
wedges, texts, autotexts = axes[2].pie(
    c07_counts,
    autopct='%1.1f%%',
    startangle=140,
    colors=palette_pie3,
    pctdistance=0.68,
    wedgeprops=dict(edgecolor='white', linewidth=1.5)
)
for at in autotexts:
    at.set_fontsize(10)
    at.set_fontweight('bold')
    at.set_color('#1A1A1A')
axes[2].set_title(f'c07. Tần suất từng hủy hoặc đổi lịch\n(n = {c07_n})', fontsize=12.5, fontweight='bold', pad=12, color='#1F2937')
c07_legend = [f'{k}: {v} ({v/c07_n*100:.1f}%)' for k, v in zip(c07_order, c07_counts)]
axes[2].legend(wedges, c07_legend, loc='upper center', bbox_to_anchor=(0.5, -0.02), frameon=False, fontsize=9.5, ncol=1)

plt.tight_layout()
plt.subplots_adjust(bottom=0.22, wspace=0.15)
plt.savefig('bieu_do_tron_c04_c06_c07.png', dpi=180, bbox_inches='tight', facecolor='white')
plt.close()

# ==========================================
# CHART 2: Horizontal bar charts for c05, c08, c11
# ==========================================
def get_multi_counts(series):
    n = len(series)
    counts = {}
    for val in series.dropna():
        for p in [x.strip() for x in str(val).split(';') if x.strip()]:
            counts[p] = counts.get(p, 0) + 1
    items = sorted(counts.items(), key=lambda x: x[1]) # ascending for horizontal bar
    labels = [x[0] for x in items]
    vals = [x[1] for x in items]
    pcts = [v / n * 100 for v in vals]
    return n, labels, vals, pcts

fig, axes = plt.subplots(3, 1, figsize=(11.5, 13.5), dpi=180)
fig.patch.set_facecolor('white')

multi_configs = [
    (booked['c05_kenh_dat'], 'c05. Kênh đặt phòng thường sử dụng (chọn nhiều đáp án)', '#2B5B84'),
    (cancelled['c08_ly_do_huy'], 'c08. Lý do hủy hoặc đổi lịch phòng (chọn nhiều đáp án)', '#3B7A9E'),
    (booked['c11_thoi_diem_di'], 'c11. Thời điểm thường đi du lịch/đặt phòng (chọn nhiều đáp án)', '#4E94B8'),
]

for ax, (series, title, color) in zip(axes, multi_configs):
    n, labels, vals, pcts = get_multi_counts(series)
    # Shorten long label slightly only if needed? No, wrap it cleanly!
    wrapped_labels = []
    for lb in labels:
        if len(lb) > 38:
            wrapped_labels.append('Ứng dụng/trang đặt phòng\n(Agoda, Booking, Traveloka)')
        else:
            wrapped_labels.append(lb)
    bars = ax.barh(wrapped_labels, pcts, color=color, height=0.6, edgecolor='none')
    ax.set_xlim(0, max(pcts) + 18)
    ax.set_xlabel('Tỷ lệ người chọn (%)', fontsize=10, color='#374151')
    ax.set_title(f'{title} (n = {n})', fontsize=12.5, fontweight='bold', pad=10, loc='left', color='#1F2937')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#D1D5DB')
    ax.spines['bottom'].set_color('#D1D5DB')
    ax.xaxis.grid(True, linestyle='--', alpha=0.5, color='#CBD5E1')
    ax.set_axisbelow(True)
    ax.tick_params(axis='y', labelsize=10.5)
    for bar, v, p in zip(bars, vals, pcts):
        ax.text(p + 1.2, bar.get_y() + bar.get_height()/2, f'{p:.1f}% ({v}/{n})',
                va='center', ha='left', fontsize=10, fontweight='bold', color='#1F2937')

plt.tight_layout(h_pad=3.0)
plt.savefig('bieu_do_cot_ngang_c05_c08_c11.png', dpi=180, bbox_inches='tight', facecolor='white')
plt.close()

# ==========================================
# CHART 3: Stacked column chart for c10 matrix
# ==========================================
c10_map = [
    ('c10_hinh_anh_thuc_te', 'Hình ảnh\nthực tế'),
    ('c10_tien_nghi', 'Tiện nghi'),
    ('c10_gia', 'Giá phòng'),
    ('c10_vi_tri', 'Vị trí'),
    ('c10_diem_danh_gia', 'Điểm\nđánh giá'),
    ('c10_chinh_sach_huy', 'Chính sách\nhủy'),
]

n_c10 = len(booked)
x_labels = [m[1] for m in c10_map]
means = [booked[m[0]].mean() for m in c10_map]

# Compute % for each Likert level 1..5
pct_matrix = {lvl: [] for lvl in range(1, 6)}
for col, _ in c10_map:
    vc = booked[col].astype(int).value_counts()
    for lvl in range(1, 6):
        pct_matrix[lvl].append(vc.get(lvl, 0) / n_c10 * 100)

fig, ax = plt.subplots(figsize=(11.5, 6.8), dpi=180)
fig.patch.set_facecolor('white')

likert_colors = {
    1: '#C0392B',  # Đỏ trầm - Không quan trọng
    2: '#E67E22',  # Cam - Ít quan trọng
    3: '#BDC3C7',  # Xám nhạt - Bình thường
    4: '#5DADE2',  # Xanh dương sáng - Quan trọng
    5: '#1F618D',  # Xanh dương đậm - Rất quan trọng
}
likert_names = {
    1: 'Mức 1 (Không quan trọng)',
    2: 'Mức 2',
    3: 'Mức 3 (Trung lập)',
    4: 'Mức 4',
    5: 'Mức 5 (Rất quan trọng)',
}

x = np.arange(len(x_labels))
bottom = np.zeros(len(x_labels))

for lvl in range(1, 6):
    vals = np.array(pct_matrix[lvl])
    bars = ax.bar(x, vals, bottom=bottom, width=0.58, color=likert_colors[lvl], edgecolor='white', linewidth=0.8, label=likert_names[lvl])
    for i, v in enumerate(vals):
        if v >= 5.0:
            text_color = 'white' if lvl in [1, 5] else '#1A1A1A'
            ax.text(x[i], bottom[i] + v/2, f'{v:.1f}%', ha='center', va='center', fontsize=9.5, fontweight='bold', color=text_color)
    bottom += vals

# Annotate mean score above each column
for i, mean_val in enumerate(means):
    ax.text(x[i], 102.2, f'TB: {mean_val:.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold', color='#1F2937')

ax.set_ylim(0, 112)
ax.set_xticks(x)
ax.set_xticklabels(x_labels, fontsize=10.5, fontweight='bold', color='#1F2937')
ax.set_ylabel('Tỷ lệ phân bố mức đánh giá (%)', fontsize=10.5, color='#374151')
ax.set_title(f'c10. Phân bố mức độ quan trọng của 6 yếu tố khi chọn khách sạn (n = {n_c10})\n(Sắp xếp giảm dần theo điểm trung bình)', fontsize=12.5, fontweight='bold', pad=14, color='#1F2937')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#D1D5DB')
ax.spines['bottom'].set_color('#D1D5DB')
ax.yaxis.grid(True, linestyle='--', alpha=0.45, color='#CBD5E1')
ax.set_axisbelow(True)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.14), ncol=5, frameon=False, fontsize=9.5)

plt.tight_layout()
plt.savefig('bieu_do_cot_chong_c10.png', dpi=180, bbox_inches='tight', facecolor='white')
plt.close()

print("Saved all 3 charts successfully!")


```

```text
Saved all 3 charts successfully!


```

### 1. Làm sạch dữ liệu và mô tả mẫu

* **Tổng số phản hồi:** 113 phản hồi hợp lệ (`R001`–`R113`), không có mã trùng lặp và không có dữ liệu khuyết ở các câu cơ bản (`c01`–`c03`).
* **Số người trả lời đủ (`c03` khác "Chưa lần nào"):** 81 người (71,68% trên tổng 113). Toàn bộ 81 người này trả lời đầy đủ các cột `c04`–`c13` (ngoại trừ `c08` chỉ áp dụng theo nhánh lọc). Nhóm 32 người chọn "Chưa lần nào" (28,32%) dừng khảo sát đúng quy ước, toàn bộ các cột từ `c04` đến `c14` đều trống.
* **Số người từng hủy/đổi lịch (`c07` khác "Chưa"):** 42 người (51,85% trên mẫu số $n = 81$). Toàn bộ 42 người này đều có dữ liệu ở `c08`; 39 người chọn "Chưa" đều để trống `c08`.
* **Cách tách câu chọn nhiều đáp án (`c05`, `c08`, `c11`):** Tách chuỗi thuần túy theo ký tự dấu chấm phẩy `;` và loại bỏ khoảng trắng thừa ở hai đầu mỗi mục. Không tách theo dấu phẩy `,` nhằm giữ nguyên các đáp án có chứa dấu phẩy bên trong gồm *"Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka"* (`c05`) và *"Lễ, Tết"* (`c11`).

---

### 2. Bảng tần suất cho các câu c01–c08 và c11

*Ghi chú: Tỷ lệ % được làm tròn 2 chữ số thập phân. Với các câu chọn nhiều đáp án (`c05`, `c08`, `c11`), tổng % vượt quá 100% do một người có thể chọn nhiều phương án.*

| Câu | Đáp án | Số lượng | Tỷ lệ (%) | Mẫu số ($n$) |
| --- | --- | --- | --- | --- |
| **c01 – Nhóm tuổi** | 18–24 | 55 | 48,67% | 113 |
|  | 25–34 | 44 | 38,94% | 113 |
|  | 35–44 | 12 | 10,62% | 113 |
|  | 45 trở lên | 2 | 1,77% | 113 |
| **c02 – Nghề nghiệp** | Sinh viên/học viên | 51 | 45,13% | 113 |
|  | Nhân viên | 45 | 39,82% | 113 |
|  | Kinh doanh, tự do | 8 | 7,08% | 113 |
|  | Khác | 9 | 7,96% | 113 |
| **c03 – Số lần đặt (12 tháng)** | Chưa lần nào | 32 | 28,32% | 113 |
|  | 1–2 | 48 | 42,48% | 113 |
|  | 3–5 | 22 | 19,47% | 113 |
|  | 6 trở lên | 11 | 9,73% | 113 |
| **c04 – Đặt trước ngày ở** | Trong ngày | 9 | 11,11% | 81 |
|  | 1–3 ngày | 39 | 48,15% | 81 |
|  | 4–7 ngày | 20 | 24,69% | 81 |
|  | 8–30 ngày | 10 | 12,35% | 81 |
|  | Trên 30 ngày | 3 | 3,70% | 81 |
| **c05 – Kênh đặt phòng (chọn nhiều)** | Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka | 49 | 60,49% | 81 |
|  | Gọi điện hoặc nhắn tin | 43 | 53,09% | 81 |
|  | Website hoặc ứng dụng của khách sạn | 29 | 35,80% | 81 |
|  | Qua công ty hoặc đại lý du lịch | 7 | 8,64% | 81 |
|  | Khác | 3 | 3,70% | 81 |
| **c06 – Loại chuyến đi** | Cá nhân hoặc cặp đôi | 26 | 32,10% | 81 |
|  | Gia đình | 25 | 30,86% | 81 |
|  | Nhóm bạn | 21 | 25,93% | 81 |
|  | Công tác | 9 | 11,11% | 81 |
| **c07 – Từng hủy/đổi lịch** | Chưa | 39 | 48,15% | 81 |
|  | 1 lần | 30 | 37,04% | 81 |
|  | 2 lần trở lên | 12 | 14,81% | 81 |
| **c08 – Lý do hủy (chọn nhiều)** | Thay đổi kế hoạch | 30 | 71,43% | 42 |
|  | Tìm được giá tốt hơn | 14 | 33,33% | 42 |
|  | Thời tiết hoặc thiên tai | 7 | 16,67% | 42 |
|  | Công việc hoặc sức khỏe | 6 | 14,29% | 42 |
|  | Khác | 3 | 7,14% | 42 |
|  | Đặt nhiều nơi để so sánh | 1 | 2,38% | 42 |
| **c11 – Thời điểm đi (chọn nhiều)** | Cuối tuần | 38 | 46,91% | 81 |
|  | Lễ, Tết | 38 | 46,91% | 81 |
|  | Nghỉ hè | 36 | 44,44% | 81 |
|  | Ngày thường | 25 | 30,86% | 81 |
|  | Cuối năm | 20 | 24,69% | 81 |

---

### 3. Thống kê 9 câu thang đo Likert (c09, c10, c12, c13) và xếp hạng c10

Tất cả 9 câu được tính trên mẫu số $n = 81$. Độ lệch chuẩn mẫu (ĐLC) sử dụng công thức chia $n - 1$.

| Mã câu | Nội dung | $n$ | Trung bình | ĐLC mẫu | Mức 1 | Mức 2 | Mức 3 | Mức 4 | Mức 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **c09** | Hủy miễn phí khiến dễ quyết định đặt phòng hơn | 81 | 4,54 | 0,78 | 0 | 1 | 11 | 12 | 57 |
| **c10_hinh_anh_thuc_te** | Hình ảnh thực tế | 81 | 4,62 | 0,56 | 0 | 0 | 3 | 25 | 53 |
| **c10_tien_nghi** | Tiện nghi | 81 | 4,52 | 0,73 | 1 | 0 | 5 | 25 | 50 |
| **c10_gia** | Giá phòng | 81 | 4,51 | 0,71 | 0 | 1 | 7 | 23 | 50 |
| **c10_vi_tri** | Vị trí | 81 | 4,37 | 0,77 | 1 | 0 | 8 | 31 | 41 |
| **c10_diem_danh_gia** | Điểm đánh giá | 81 | 4,21 | 0,80 | 0 | 1 | 16 | 29 | 35 |
| **c10_chinh_sach_huy** | Chính sách hủy | 81 | 4,10 | 0,87 | 1 | 2 | 15 | 33 | 30 |
| **c12** | Sẵn sàng dùng gợi ý của AI về giá/thời điểm | 81 | 3,80 | 0,99 | 1 | 6 | 25 | 25 | 24 |
| **c13** | Chấp nhận AI phân tích dữ liệu ẩn danh | 81 | 3,94 | 1,03 | 2 | 5 | 18 | 27 | 29 |

**Xếp hạng 6 yếu tố trong ma trận c10 theo điểm trung bình giảm dần ($n = 81$):**

1. **Hình ảnh thực tế** (`c10_hinh_anh_thuc_te`): 4,62 (ĐLC = 0,56)
2. **Tiện nghi** (`c10_tien_nghi`): 4,52 (ĐLC = 0,73)
3. **Giá phòng** (`c10_gia`): 4,51 (ĐLC = 0,71)
4. **Vị trí** (`c10_vi_tri`): 4,37 (ĐLC = 0,77)
5. **Điểm đánh giá** (`c10_diem_danh_gia`): 4,21 (ĐLC = 0,80)
6. **Chính sách hủy** (`c10_chinh_sach_huy`): 4,10 (ĐLC = 0,87)

---

### 4. Biểu đồ trực quan hóa

Ba nhóm biểu đồ dưới đây (hiển thị trực tiếp từ dữ liệu tính toán ở trên) gồm: biểu đồ tròn cho `c04`, `c06`, `c07`; biểu đồ cột ngang cho `c05`, `c08`, `c11`; và biểu đồ cột chồng 100% cho ma trận `c10`.

*(Các biểu đồ đã được xuất và hiển thị trực tiếp ở khung kết quả phía trên với đầy đủ tiêu đề tiếng Việt, cỡ mẫu $n$ và nhãn %).*

---

### 5. Phân nhóm ý kiến mở (c14)

Trong 113 phản hồi, có **29 ý kiến** có nội dung ở câu `c14_y_kien_mo` (84 phản hồi để trống, gồm 32 người dừng ở `c03` và 52 người đã từng đặt phòng nhưng không ghi thêm).

**Cách xếp loại:** Đọc toàn bộ 29 phản hồi nguyên văn và gán nhãn theo nội dung cốt lõi. Những ý kiến nêu từ 2 trở ngại trở lên (ví dụ `R003`, `R016`, `R026`, `R038`, `R050`, `R071`, `R084`) được tính vào tất cả các chủ đề tương ứng (do đó tổng lượt đếm theo chủ đề là 37 lượt trên 29 ý kiến).

| STT | Chủ đề | Số ý kiến | Mã phản hồi thuộc chủ đề | Trích dẫn nguyên văn tiêu biểu |
| --- | --- | --- | --- | --- |
| 1 | **Giá cả, phí hủy và chính sách hoàn/cọc** | 10 | R003, R026, R029, R038, R050, R071, R077, R082, R084, R096 | *"Chất lượng phòng quá tệ hoặc mất tiền cọc khi hủy"* (R026) |
| 2 | **Hình ảnh/thông tin sai thực tế, đánh giá thấp và lo ngại lừa đảo** | 9 | R004, R012, R019, R032, R033, R038, R040, R048, R084 | *"Sợ bị lừa vs phòng ko giống trong ảnh hoặc khác so vs thực tế"* (R048) |
| 3 | **Dịch vụ khách hàng và rào cản giao tiếp/quy trình đặt phòng** | 8 | R003, R005, R016, R025, R050, R066, R071, R087 | *"Giá cả kh rõ ràng hoặc nhân viên không niềm nở khi trao đổi"* (R050) |
| 4 | **Chất lượng cơ sở vật chất, vệ sinh và tiện nghi** | 4 | R016, R026, R028, R103 | *"Thiếu tiện nghi như không có thang máy khi phải ở tầng cao"* (R028) |
| 5 | **Thay đổi kế hoạch, lịch trình đột xuất** | 3 | R084, R104, R110 | *"do sự thay đổi lịch trình bất ngờ"* (R110) |
| 6 | **Tâm lý, an toàn/riêng tư và yếu tố khác** | 3 | R042, R053, R089 *(lưu ý R003 có nhắc thêm "vị trí")* | *"Riêng tư và không an toàn"* (R089) |

---

### 6. Nhận xét chính và mức độ chắc chắn

1. **Đặt phòng sát ngày đi chiếm ưu thế rõ rệt:**
`c04` ($n = 81$): Trong ngày 11,11% (9/81), 1–3 ngày 48,15% (39/81) → cộng dồn trong vòng 3 ngày đạt 59,26% (48/81); cộng thêm nhóm 4–7 ngày (24,69%, 20/81) thì có tới 83,95% (68/81) đặt trước tối đa 1 tuần, trong khi trên 30 ngày chỉ chiếm 3,70% (3/81). → **Suy luận: nhóm khách hàng trong mẫu có xu hướng chốt phòng rất sát ngày lưu trú, ít lập kế hoạch dài hạn** (mức chắc chắn: **vừa** — tín hiệu trong mẫu rất rõ, nhưng mẫu thuận tiện tập trung 87,61% ở độ tuổi 18–34 và 84,96% là sinh viên/nhân viên nên không đại diện cho mọi phân khúc du lịch).
2. **Tồn tại nghịch lý giữa hành vi đặt qua kênh trực tiếp và sự e ngại khi giao tiếp:**
`c05` ($n = 81$): Ứng dụng/trang đặt phòng (OTA) dẫn đầu với 60,49% (49/81), nhưng kênh "Gọi điện hoặc nhắn tin" đứng ngay thứ hai với 53,09% (43/81), còn website/app khách sạn đạt 35,80% (29/81); trung bình mỗi người dùng 1,62 kênh và 44,44% (36/81) dùng từ 2 kênh trở lên. Tuy nhiên, ở `c14`, có 8/29 ý kiến nêu trở ngại về thái độ nhân viên, phản hồi chậm hoặc ngại liên hệ trực tiếp (*"Phải gọi điện để đặt phòng"*, *"là phải trao đổi trực tiếp"*, *"Bị tư vấn mệt"*). → **Suy luận: nhiều người vẫn dùng kênh nhắn tin/gọi điện song song với OTA, nhưng trải nghiệm giao tiếp rườm rà hoặc thái độ tư vấn chưa tốt là điểm nghẽn dễ làm họ bỏ cuộc** (mức chắc chắn: **thấp đến vừa** — số liệu `c05` rõ ràng trên $n = 81$, nhưng `c14` là câu mở tự nguyện chỉ có 29 người trả lời nên không đo được tỷ lệ chung của toàn mẫu).
3. **Tỷ lệ hủy/đổi lịch cao và chính sách hủy miễn phí đóng vai trò đòn bẩy quyết định:**
`c07` ($n = 81$): 51,85% (42/81) từng hủy hoặc đổi lịch ít nhất 1 lần (37,04% 1 lần; 14,81% từ 2 lần trở lên). Trong 42 người này (`c08`), 71,43% (30/42) hủy do "Thay đổi kế hoạch" và 33,33% (14/42) do "Tìm được giá tốt hơn". Tương ứng, ở `c09` ($n = 81$), có 85,19% (69/81) chọn mức 4–5 (riêng mức 5 đạt 70,37%, TB = 4,54), đồng thời chủ đề lớn nhất ở `c14` (10/29 ý kiến) cũng liên quan đến phí hủy, mất cọc và hoàn tiền. Đáng chú ý, khi đặt cạnh 5 yếu tố khác ở `c10`, "Chính sách hủy" có điểm trung bình thấp nhất (4,10/5,00), dù vẫn ở mức cao. → **Suy luận: chính sách hủy miễn phí có thể không phải tiêu chí lọc đầu tiên mạnh bằng hình ảnh hay giá, nhưng lại là yếu tố chốt tâm lý rất quan trọng giúp người dùng vượt qua nỗi sợ rủi ro thay đổi kế hoạch** (mức chắc chắn: **vừa** — kết hợp nhất quán giữa `c07`, `c08`, `c09` và `c14`, nhưng cỡ mẫu nhánh hủy phòng nhỏ với $n = 42$).
4. **Hình ảnh thực tế là điểm tựa niềm tin lớn nhất khi chọn phòng:**
`c10` ($n = 81$): "Hình ảnh thực tế" đứng hạng 1 với điểm trung bình cao nhất (4,62) và độ lệch chuẩn thấp nhất (0,56), với 96,30% (78/81) đánh giá mức 4–5 và không ai chọn mức 1 hoặc 2; theo sát là "Tiện nghi" (4,52) và "Giá" (4,51). Ở `c14`, có 9/29 ý kiến trực tiếp phàn nàn về ảnh sai sự thật, thiếu ảnh hoặc sợ bị lừa (*"treo đầu dê bán thịt chóa"*, *"Hình ảnh không đúng thực tế"*). → **Suy luận: nỗi lo chênh lệch giữa quảng cáo và thực tế là rào cản niềm tin hàng đầu; sự đồng thuận rất cao trong mẫu cho thấy ảnh chụp trung thực quan trọng ngang hoặc hơn cả yếu tố giá** (mức chắc chắn: **vừa đến cao trong phạm vi mẫu khảo sát**, nhưng vẫn chỉ ở mức **vừa** nếu suy rộng ra ngoài do hạn chế mẫu thuận tiện $n = 81$).
5. **Thái độ với AI tích cực ở mức vừa phải nhưng còn độ phân tán và dè dặt:**
`c12` ($n = 81$): TB = 3,80 (ĐLC = 0,99), có 60,49% (49/81) đồng ý ở mức 4–5, nhưng tỷ lệ trung lập (mức 3) chiếm tới 30,86% (25/81). `c13` ($n = 81$): TB = 3,94 (ĐLC = 1,03), có 69,14% (56/81) ở mức 4–5 và 22,22% (18/81) ở mức 3. Cả hai câu đều có độ lệch chuẩn cao nhất trong 9 câu Likert (0,99 và 1,03). → **Suy luận: đa số người trả lời cởi mở với việc dùng AI gợi ý và phân tích dữ liệu ẩn danh, nhưng sự đồng thuận chưa cao bằng các yếu tố truyền thống và vẫn còn khoảng 1/4 đến gần 1/3 người ở trạng thái lưỡng lự** (mức chắc chắn: **vừa** — cỡ mẫu $n = 81$ và mẫu thiên về người trẻ 18–34 tuổi có thể khiến mức độ chấp nhận công nghệ cao hơn so với nhóm tuổi lớn hơn vốn chỉ chiếm 12,39% trong tổng mẫu).

---

### 7. Bảng tổng hợp toàn bộ chỉ số (bước 2 và bước 3)

| cau | dap_an_hoac_chi_so | gia_tri | mau_so |
| --- | --- | --- | --- |
| c01 | 18–24 | 55 (48,67%) | 113 |
| c01 | 25–34 | 44 (38,94%) | 113 |
| c01 | 35–44 | 12 (10,62%) | 113 |
| c01 | 45 trở lên | 2 (1,77%) | 113 |
| c02 | Sinh viên/học viên | 51 (45,13%) | 113 |
| c02 | Nhân viên | 45 (39,82%) | 113 |
| c02 | Kinh doanh, tự do | 8 (7,08%) | 113 |
| c02 | Khác | 9 (7,96%) | 113 |
| c03 | Chưa lần nào | 32 (28,32%) | 113 |
| c03 | 1–2 | 48 (42,48%) | 113 |
| c03 | 3–5 | 22 (19,47%) | 113 |
| c03 | 6 trở lên | 11 (9,73%) | 113 |
| c04 | Trong ngày | 9 (11,11%) | 81 |
| c04 | 1–3 ngày | 39 (48,15%) | 81 |
| c04 | 4–7 ngày | 20 (24,69%) | 81 |
| c04 | 8–30 ngày | 10 (12,35%) | 81 |
| c04 | Trên 30 ngày | 3 (3,70%) | 81 |
| c05 | Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka | 49 (60,49%) | 81 |
| c05 | Gọi điện hoặc nhắn tin | 43 (53,09%) | 81 |
| c05 | Website hoặc ứng dụng của khách sạn | 29 (35,80%) | 81 |
| c05 | Qua công ty hoặc đại lý du lịch | 7 (8,64%) | 81 |
| c05 | Khác | 3 (3,70%) | 81 |
| c06 | Cá nhân hoặc cặp đôi | 26 (32,10%) | 81 |
| c06 | Gia đình | 25 (30,86%) | 81 |
| c06 | Nhóm bạn | 21 (25,93%) | 81 |
| c06 | Công tác | 9 (11,11%) | 81 |
| c07 | Chưa | 39 (48,15%) | 81 |
| c07 | 1 lần | 30 (37,04%) | 81 |
| c07 | 2 lần trở lên | 12 (14,81%) | 81 |
| c08 | Thay đổi kế hoạch | 30 (71,43%) | 42 |
| c08 | Tìm được giá tốt hơn | 14 (33,33%) | 42 |
| c08 | Thời tiết hoặc thiên tai | 7 (16,67%) | 42 |
| c08 | Công việc hoặc sức khỏe | 6 (14,29%) | 42 |
| c08 | Khác | 3 (7,14%) | 42 |
| c08 | Đặt nhiều nơi để so sánh | 1 (2,38%) | 42 |
| c11 | Cuối tuần | 38 (46,91%) | 81 |
| c11 | Lễ, Tết | 38 (46,91%) | 81 |
| c11 | Nghỉ hè | 36 (44,44%) | 81 |
| c11 | Ngày thường | 25 (30,86%) | 81 |
| c11 | Cuối năm | 20 (24,69%) | 81 |
| c09 | Trung bình | 4,54 | 81 |
| c09 | Độ lệch chuẩn mẫu (n − 1) | 0,78 | 81 |
| c09 | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 0 / 1 / 11 / 12 / 57 | 81 |
| c10_hinh_anh_thuc_te | Trung bình (Hạng 1) | 4,62 | 81 |
| c10_hinh_anh_thuc_te | Độ lệch chuẩn mẫu (n − 1) | 0,56 | 81 |
| c10_hinh_anh_thuc_te | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 0 / 0 / 3 / 25 / 53 | 81 |
| c10_tien_nghi | Trung bình (Hạng 2) | 4,52 | 81 |
| c10_tien_nghi | Độ lệch chuẩn mẫu (n − 1) | 0,73 | 81 |
| c10_tien_nghi | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 1 / 0 / 5 / 25 / 50 | 81 |
| c10_gia | Trung bình (Hạng 3) | 4,51 | 81 |
| c10_gia | Độ lệch chuẩn mẫu (n − 1) | 0,71 | 81 |
| c10_gia | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 0 / 1 / 7 / 23 / 50 | 81 |
| c10_vi_tri | Trung bình (Hạng 4) | 4,37 | 81 |
| c10_vi_tri | Độ lệch chuẩn mẫu (n − 1) | 0,77 | 81 |
| c10_vi_tri | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 1 / 0 / 8 / 31 / 41 | 81 |
| c10_diem_danh_gia | Trung bình (Hạng 5) | 4,21 | 81 |
| c10_diem_danh_gia | Độ lệch chuẩn mẫu (n − 1) | 0,80 | 81 |
| c10_diem_danh_gia | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 0 / 1 / 16 / 29 / 35 | 81 |
| c10_chinh_sach_huy | Trung bình (Hạng 6) | 4,10 | 81 |
| c10_chinh_sach_huy | Độ lệch chuẩn mẫu (n − 1) | 0,87 | 81 |
| c10_chinh_sach_huy | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 1 / 2 / 15 / 33 / 30 | 81 |
| c12 | Trung bình | 3,80 | 81 |
| c12 | Độ lệch chuẩn mẫu (n − 1) | 0,99 | 81 |
| c12 | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 1 / 6 / 25 / 25 / 24 | 81 |
| c13 | Trung bình | 3,94 | 81 |
| c13 | Độ lệch chuẩn mẫu (n − 1) | 1,03 | 81 |
| c13 | Số người chọn mức 1 / 2 / 3 / 4 / 5 | 2 / 5 / 18 / 27 / 29 | 81 |