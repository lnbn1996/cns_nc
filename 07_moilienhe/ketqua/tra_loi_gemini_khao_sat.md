```python
import pandas as pd
import numpy as np

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("\nMissing values:")
print(df.isnull().sum())
print("\nc03 value counts:")
print(df['c03_so_lan_dat_12_thang'].value_counts(dropna=False))
print("\nFirst 5 rows:")
print(df.head())


```

```text
Shape: (113, 20)
Columns: ['ma_phan_hoi', 'c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c04_dat_truoc', 'c05_kenh_dat', 'c06_loai_chuyen_di', 'c07_tung_huy_doi_lich', 'c08_ly_do_huy', 'c09_huy_mien_phi_de_dat', 'c10_gia', 'c10_vi_tri', 'c10_diem_danh_gia', 'c10_chinh_sach_huy', 'c10_tien_nghi', 'c10_hinh_anh_thuc_te', 'c11_thoi_diem_di', 'c12_san_sang_dung_ai_goi_y', 'c13_chap_nhan_ai_phan_tich_du_lieu', 'c14_y_kien_mo']

Missing values:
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

c03 value counts:
c03_so_lan_dat_12_thang
1–2             48
Chưa lần nào    32
3–5             22
6 trở lên       11
Name: count, dtype: int64

First 5 rows:
  ma_phan_hoi c01_nhom_tuoi     c02_nghe_nghiep c03_so_lan_dat_12_thang c04_dat_truoc                                                                            c05_kenh_dat    c06_loai_chuyen_di c07_tung_huy_doi_lich             c08_ly_do_huy  c09_huy_mien_phi_de_dat  c10_gia  c10_vi_tri  c10_diem_danh_gia  c10_chinh_sach_huy  c10_tien_nghi  c10_hinh_anh_thuc_te       c11_thoi_diem_di  c12_san_sang_dung_ai_goi_y  c13_chap_nhan_ai_phan_tich_du_lieu                                          c14_y_kien_mo
0        R001         18–24  Sinh viên/học viên            Chưa lần nào           NaN                                                                                     NaN                   NaN                   NaN                       NaN                      NaN      NaN         NaN                NaN                 NaN            NaN                   NaN                    NaN                         NaN                                 NaN                                                    NaN
1        R002         25–34           Nhân viên            Chưa lần nào           NaN                                                                                     NaN                   NaN                   NaN                       NaN                      NaN      NaN         NaN                NaN                 NaN            NaN                   NaN                    NaN                         NaN                                 NaN                                                    NaN
2        R003         25–34  Sinh viên/học viên                     1–2  Trên 30 ngày           Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka;Gọi điện hoặc nhắn tin  Cá nhân hoặc cặp đôi                  Chưa                       NaN                      5.0      5.0         4.0                5.0                 4.0            4.0                   4.0  Cuối tuần;Ngày thường                         3.0                                 3.0  Vị trí hoặc giá quá cao. Dịch vụ khách hàng không tốt
3        R004         25–34           Nhân viên                     1–2      1–3 ngày                                                                  Gọi điện hoặc nhắn tin              Gia đình                  Chưa                       NaN                      5.0      5.0         4.0                3.0                 5.0            5.0                   5.0              Cuối tuần                         4.0                                 4.0                            Hình ảnh không đúng thực tế
4        R005         25–34   Kinh doanh, tự do               6 trở lên     8–30 ngày  Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka;Qua công ty hoặc đại lý du lịch  Cá nhân hoặc cặp đôi         2 lần trở lên  Thời tiết hoặc thiên tai                      5.0      5.0         4.0                3.0                 2.0            3.0                   5.0               Cuối năm                         4.0                                 2.0                                          Bị tư vấn mệt


```

```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
sub = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
print("Filtered n =", len(sub))
print("Missing in sub:")
print(sub.isnull().sum())

# Create binary variable tung_huy
sub['tung_huy'] = (sub['c07_tung_huy_doi_lich'] != 'Chưa').astype(int)
print("\nc07 counts:")
print(sub['c07_tung_huy_doi_lich'].value_counts(dropna=False))
print("\ntung_huy counts:")
print(sub['tung_huy'].value_counts(dropna=False))

for col in ['c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c04_dat_truoc', 'c06_loai_chuyen_di', 'c07_tung_huy_doi_lich']:
    print(f"\n--- {col} ---")
    print(sub[col].value_counts(dropna=False))

# Split multi-select c05 and c11
c05_items = sub['c05_kenh_dat'].dropna().str.split(';').explode().str.strip()
print("\n--- c05_kenh_dat unique items ---")
print(c05_items.value_counts())

c11_items = sub['c11_thoi_diem_di'].dropna().str.split(';').explode().str.strip()
print("\n--- c11_thoi_diem_di unique items ---")
print(c11_items.value_counts())

c08_items = sub['c08_ly_do_huy'].dropna().str.split(';').explode().str.strip()
print("\n--- c08_ly_do_huy unique items ---")
print(c08_items.value_counts())


```

```text
Filtered n = 81
Missing in sub:
ma_phan_hoi                            0
c01_nhom_tuoi                          0
c02_nghe_nghiep                        0
c03_so_lan_dat_12_thang                0
c04_dat_truoc                          0
c05_kenh_dat                           0
c06_loai_chuyen_di                     0
c07_tung_huy_doi_lich                  0
c08_ly_do_huy                         39
c09_huy_mien_phi_de_dat                0
c10_gia                                0
c10_vi_tri                             0
c10_diem_danh_gia                      0
c10_chinh_sach_huy                     0
c10_tien_nghi                          0
c10_hinh_anh_thuc_te                   0
c11_thoi_diem_di                       0
c12_san_sang_dung_ai_goi_y             0
c13_chap_nhan_ai_phan_tich_du_lieu     0
c14_y_kien_mo                         52
dtype: int64

c07 counts:
c07_tung_huy_doi_lich
Chưa             39
1 lần            30
2 lần trở lên    12
Name: count, dtype: int64

tung_huy counts:
tung_huy
1    42
0    39
Name: count, dtype: int64

--- c01_nhom_tuoi ---
c01_nhom_tuoi
25–34         36
18–24         33
35–44         11
45 trở lên     1
Name: count, dtype: int64

--- c02_nghe_nghiep ---
c02_nghe_nghiep
Nhân viên             37
Sinh viên/học viên    29
Kinh doanh, tự do      8
Khác                   7
Name: count, dtype: int64

--- c03_so_lan_dat_12_thang ---
c03_so_lan_dat_12_thang
1–2          48
3–5          22
6 trở lên    11
Name: count, dtype: int64

--- c04_dat_truoc ---
c04_dat_truoc
1–3 ngày        39
4–7 ngày        20
8–30 ngày       10
Trong ngày       9
Trên 30 ngày     3
Name: count, dtype: int64

--- c06_loai_chuyen_di ---
c06_loai_chuyen_di
Cá nhân hoặc cặp đôi    26
Gia đình                25
Nhóm bạn                21
Công tác                 9
Name: count, dtype: int64

--- c07_tung_huy_doi_lich ---
c07_tung_huy_doi_lich
Chưa             39
1 lần            30
2 lần trở lên    12
Name: count, dtype: int64

--- c05_kenh_dat unique items ---
c05_kenh_dat
Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka    49
Gọi điện hoặc nhắn tin                                    43
Website hoặc ứng dụng của khách sạn                       29
Qua công ty hoặc đại lý du lịch                            7
Khác                                                       3
Name: count, dtype: int64

--- c11_thoi_diem_di unique items ---
c11_thoi_diem_di
Cuối tuần      38
Lễ, Tết        38
Nghỉ hè        36
Ngày thường    25
Cuối năm       20
Name: count, dtype: int64

--- c08_ly_do_huy unique items ---
c08_ly_do_huy
Thay đổi kế hoạch           30
Tìm được giá tốt hơn        14
Thời tiết hoặc thiên tai     7
Công việc hoặc sức khỏe      6
Khác                         3
Đặt nhiều nơi để so sánh     1
Name: count, dtype: int64


```

```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
sub = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
sub['tung_huy'] = (sub['c07_tung_huy_doi_lich'] != 'Chưa').astype(int)

def cramers_v(ct):
    chi2 = stats.chi2_contingency(ct, correction=False)[0]
    n = ct.sum().sum()
    r, k = ct.shape
    return np.sqrt(chi2 / (n * (min(r, k) - 1)))

def fisher_rxc_or_2x2(ct):
    # scipy.stats.fisher_exact supports 2x2; for rxc we can use permutation / monte carlo exact or fisher_exact if scipy supports it
    if ct.shape == (2, 2):
        oddr, p = stats.fisher_exact(ct)
        return p, oddr
    else:
        # Try scipy.stats.fisher_exact (newer scipy may not support rxc directly or uses hybrid)
        # Let's use chi2_contingency with permutation/Monte Carlo AND check if fisher_exact works
        try:
            res = stats.fisher_exact(ct)
            return res.pvalue, None
        except Exception as e:
            # Monte Carlo exact p-value for Fisher-Freeman-Halton / hypergeometric
            rng = np.random.default_rng(42)
            # Use scipy.stats.contingency.crosstab or permutation chi2 / likelihood
            # Actually let's implement exact Fisher-Freeman-Halton Monte Carlo via Patefield or hypergeometric permutation
            # Simpler & standard in scipy: permutation of labels with fixed marginals
            row_sums = ct.sum(axis=1).values
            col_sums = ct.sum(axis=0).values
            n = int(ct.sum().sum())
            # Build exact label arrays
            x_arr = np.repeat(np.arange(len(row_sums)), row_sums)
            y_arr = np.repeat(np.arange(len(col_sums)), col_sums)
            # Log-probability of a table under hypergeometric is proportional to -sum(lgamma(o_ij + 1))
            from scipy.special import gammaln
            obs_stat = -np.sum(gammaln(ct.values + 1))
            # Let's do 100,000 permutations for exact FFH p-value!
            B = 100000
            count_le = 0
            # Vectorized-ish loop or fast bincount
            r, c = ct.shape
            for _ in range(B):
                y_perm = rng.permutation(y_arr)
                idx = x_arr * c + y_perm
                tab = np.bincount(idx, minlength=r*c)
                stat = -np.sum(gammaln(tab + 1))
                if stat <= obs_stat + 1e-12:
                    count_le += 1
            return (count_le + 1) / (B + 1), None

def rank_biserial_r(u_stat, n1, n2):
    # Rank-biserial correlation: r_rb = 1 - (2*U)/(n1*n2) (or signed based on direction)
    # Also Z / sqrt(N)
    return 1 - (2 * u_stat) / (n1 * n2)

print("================ PAIR 1: c01_nhom_tuoi x tung_huy ================")
age_order = ['18–24', '25–34', '35–44', '45 trở lên']
ct1 = pd.crosstab(pd.Categorical(sub['c01_nhom_tuoi'], categories=age_order, ordered=True), sub['tung_huy'])
ct1.columns = ['Chưa hủy', 'Từng hủy']
ct1['Tổng'] = ct1.sum(axis=1)
ct1['Tỷ lệ từng hủy (%)'] = (ct1['Từng hủy'] / ct1['Tổng'] * 100).round(2)
print(ct1)
ct1_raw = ct1[['Chưa hủy', 'Từng hủy']]
chi2_1, p_chi1, dof1, exp1 = stats.chi2_contingency(ct1_raw)
print("Expected counts (4x2):\n", np.round(exp1, 2))
p_ffh1, _ = fisher_rxc_or_2x2(ct1_raw)
print(f"Chi2={chi2_1:.4f}, p_chi={p_chi1:.4f}, Fisher-Freeman-Halton p(MC)={p_ffh1:.4f}, Cramer's V={cramers_v(ct1_raw):.4f}")

# Merged c01: 18-24, 25-34, 35+
sub['c01_gop'] = sub['c01_nhom_tuoi'].replace({'35–44': '35 trở lên', '45 trở lên': '35 trở lên'})
ct1m = pd.crosstab(pd.Categorical(sub['c01_gop'], categories=['18–24', '25–34', '35 trở lên'], ordered=True), sub['tung_huy'])
ct1m.columns = ['Chưa hủy', 'Từng hủy']
ct1m['Tổng'] = ct1m.sum(axis=1)
ct1m['Tỷ lệ từng hủy (%)'] = (ct1m['Từng hủy'] / ct1m['Tổng'] * 100).round(2)
print("\nMerged c01 (3x2):")
print(ct1m)
ct1m_raw = ct1m[['Chưa hủy', 'Từng hủy']]
chi2_1m, p_chi1m, dof1m, exp1m = stats.chi2_contingency(ct1m_raw)
p_ffh1m, _ = fisher_rxc_or_2x2(ct1m_raw)
print("Expected counts (3x2):\n", np.round(exp1m, 2))
print(f"Merged 3x2: Chi2={chi2_1m:.4f}, p_chi={p_chi1m:.4f}, FFH p(MC)={p_ffh1m:.4f}, Cramer's V={cramers_v(ct1m_raw):.4f}")

# Also ordinal test for age vs tung_huy (Spearman & Mann-Whitney)
age_map = {'18–24': 1, '25–34': 2, '35–44': 3, '45 trở lên': 4}
sub['c01_ord'] = sub['c01_nhom_tuoi'].map(age_map)
rho1, p_sp1 = stats.spearmanr(sub['c01_ord'], sub['tung_huy'])
print(f"Spearman age_ord vs tung_huy: rho={rho1:.4f}, p={p_sp1:.4f}")

print("\n================ PAIR 2: c05_kenh_dat (each) x tung_huy ================")
channels = [
    'Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka',
    'Gọi điện hoặc nhắn tin',
    'Website hoặc ứng dụng của khách sạn',
    'Qua công ty hoặc đại lý du lịch',
    'Khác'
]
for ch in channels:
    has_ch = sub['c05_kenh_dat'].apply(lambda s: ch in [x.strip() for x in str(s).split(';')])
    ct = pd.crosstab(has_ch, sub['tung_huy'])
    ct.index = ['Không chọn', 'Có chọn']
    ct.columns = ['Chưa hủy', 'Từng hủy']
    # Ensure 2x2 order: [[not_ch & no_cancel, not_ch & cancel], [ch & no_cancel, ch & cancel]]
    # Standard OR for exposure (Có chọn) -> outcome (Từng hủy): (a*d)/(b*c) where
    # a = Có chọn & Từng hủy, b = Có chọn & Chưa hủy, c = Không chọn & Từng hủy, d = Không chọn & Chưa hủy
    a = ct.loc['Có chọn', 'Từng hủy']
    b = ct.loc['Có chọn', 'Chưa hủy']
    c = ct.loc['Không chọn', 'Từng hủy']
    d = ct.loc['Không chọn', 'Chưa hủy']
    table_or = np.array([[a, b], [c, d]])
    oddr, p_fish = stats.fisher_exact(table_or)
    chi2_c, p_chi_c, _, exp_c = stats.chi2_contingency(table_or, correction=False)
    chi2_y, p_chi_y, _, _ = stats.chi2_contingency(table_or, correction=True)
    v_c = cramers_v(pd.DataFrame(table_or))
    rate_yes = a / (a + b) * 100
    rate_no = c / (c + d) * 100
    print(f"\nChannel: {ch}")
    print(f"  Có chọn (n={a+b}): Từng hủy={a} ({rate_yes:.1f}%), Chưa={b}")
    print(f"  Không chọn (n={c+d}): Từng hủy={c} ({rate_no:.1f}%), Chưa={d}")
    print(f"  Min expected={exp_c.min():.2f} | Fisher p={p_fish:.4f}, OR={oddr:.4f} | Chi2(no corr) p={p_chi_c:.4f}, Chi2(Yates) p={p_chi_y:.4f}, Cramer's V/phi={v_c:.4f}")

# Also test number of channels used vs tung_huy!
sub['so_kenh_c05'] = sub['c05_kenh_dat'].apply(lambda s: len([x.strip() for x in str(s).split(';') if x.strip()]))
rho_ch, p_ch = stats.spearmanr(sub['so_kenh_c05'], sub['tung_huy'])
u_ch, p_u_ch = stats.mannwhitneyu(sub.loc[sub['tung_huy']==1, 'so_kenh_c05'], sub.loc[sub['tung_huy']==0, 'so_kenh_c05'])
print(f"\nBonus check - Number of channels (c05) vs tung_huy: rho={rho_ch:.4f} (p={p_ch:.4f}), MWU p={p_u_ch:.4f}")
print(pd.crosstab(sub['so_kenh_c05'], sub['tung_huy']))

print("\n================ PAIR 3: c04_dat_truoc x tung_huy ================")
c04_order = ['Trong ngày', '1–3 ngày', '4–7 ngày', '8–30 ngày', 'Trên 30 ngày']
ct3 = pd.crosstab(pd.Categorical(sub['c04_dat_truoc'], categories=c04_order, ordered=True), sub['tung_huy'])
ct3.columns = ['Chưa hủy', 'Từng hủy']
ct3['Tổng'] = ct3.sum(axis=1)
ct3['Tỷ lệ từng hủy (%)'] = (ct3['Từng hủy'] / ct3['Tổng'] * 100).round(2)
print(ct3)
ct3_raw = ct3[['Chưa hủy', 'Từng hủy']]
chi2_3, p_chi3, _, exp3 = stats.chi2_contingency(ct3_raw)
p_ffh3, _ = fisher_rxc_or_2x2(ct3_raw)
print("Expected counts (5x2):\n", np.round(exp3, 2))
print(f"5x2: Chi2={chi2_3:.4f}, p_chi={p_chi3:.4f}, FFH p(MC)={p_ffh3:.4f}, Cramer's V={cramers_v(ct3_raw):.4f}")

# Ordinal test for c04 vs tung_huy
c04_map = {'Trong ngày': 1, '1–3 ngày': 2, '4–7 ngày': 3, '8–30 ngày': 4, 'Trên 30 ngày': 5}
sub['c04_ord'] = sub['c04_dat_truoc'].map(c04_map)
rho3, p_sp3 = stats.spearmanr(sub['c04_ord'], sub['tung_huy'])
u3, p_u3 = stats.mannwhitneyu(sub.loc[sub['tung_huy']==1, 'c04_ord'], sub.loc[sub['tung_huy']==0, 'c04_ord'])
print(f"Ordinal c04 vs tung_huy: Spearman rho={rho3:.4f}, p={p_sp3:.4f} | MWU U={u3}, p={p_u3:.4f}")

# Merged c04 options:
# Option A: <=3 ngày (Trong ngày + 1-3 ngày), 4-7 ngày, >=8 ngày (8-30 + >30)
sub['c04_gop3'] = sub['c04_dat_truoc'].replace({
    'Trong ngày': '≤3 ngày', '1–3 ngày': '≤3 ngày',
    '4–7 ngày': '4–7 ngày',
    '8–30 ngày': '≥8 ngày', 'Trên 30 ngày': '≥8 ngày'
})
ct3m = pd.crosstab(pd.Categorical(sub['c04_gop3'], categories=['≤3 ngày', '4–7 ngày', '≥8 ngày'], ordered=True), sub['tung_huy'])
ct3m.columns = ['Chưa hủy', 'Từng hủy']
ct3m['Tổng'] = ct3m.sum(axis=1)
ct3m['Tỷ lệ từng hủy (%)'] = (ct3m['Từng hủy'] / ct3m['Tổng'] * 100).round(2)
print("\nMerged c04 (3x2: <=3d, 4-7d, >=8d):")
print(ct3m)
ct3m_raw = ct3m[['Chưa hủy', 'Từng hủy']]
chi2_3m, p_chi3m, _, exp3m = stats.chi2_contingency(ct3m_raw)
p_ffh3m, _ = fisher_rxc_or_2x2(ct3m_raw)
print("Expected counts (3x2):\n", np.round(exp3m, 2))
print(f"Merged 3x2: Chi2={chi2_3m:.4f}, p_chi={p_chi3m:.4f}, FFH p(MC)={p_ffh3m:.4f}, Cramer's V={cramers_v(ct3m_raw):.4f}")

# Option B: 2x2 <=3 ngày vs >=4 ngày
sub['c04_gop2'] = sub['c04_dat_truoc'].replace({
    'Trong ngày': '≤3 ngày', '1–3 ngày': '≤3 ngày',
    '4–7 ngày': '≥4 ngày', '8–30 ngày': '≥4 ngày', 'Trên 30 ngày': '≥4 ngày'
})
ct3m2 = pd.crosstab(pd.Categorical(sub['c04_gop2'], categories=['≤3 ngày', '≥4 ngày'], ordered=True), sub['tung_huy'])
a = ct3m2.loc['≥4 ngày', 1]; b = ct3m2.loc['≥4 ngày', 0]
c = ct3m2.loc['≤3 ngày', 1]; d = ct3m2.loc['≤3 ngày', 0]
oddr3b, p_f3b = stats.fisher_exact([[a, b], [c, d]])
print(f"Merged 2x2 (>=4d vs <=3d): >=4d {a}/{a+b} ({a/(a+b)*100:.1f}%) vs <=3d {c}/{c+d} ({c/(c+d)*100:.1f}%), Fisher p={p_f3b:.4f}, OR={oddr3b:.4f}")

print("\n================ PAIR 4: c10_chinh_sach_huy & c09 x tung_huy ================")
for col in ['c10_chinh_sach_huy', 'c09_huy_mien_phi_de_dat']:
    g1 = sub.loc[sub['tung_huy']==1, col]
    g0 = sub.loc[sub['tung_huy']==0, col]
    u, p_u = stats.mannwhitneyu(g1, g0, alternative='two-sided')
    # rank-biserial correlation: r_rb = (2*U)/(n1*n2) - 1 (positive when g1 > g0)
    r_rb = (2 * u) / (len(g1) * len(g0)) - 1
    rho, p_sp = stats.spearmanr(sub[col], sub['tung_huy'])
    print(f"\n{col}:")
    print(f"  Từng hủy (n={len(g1)}): mean={g1.mean():.2f}, sd={g1.std(ddof=1):.2f}, median={g1.median():.1f}, IQR={g1.quantile(0.25):.1f}-{g1.quantile(0.75):.1f}")
    print(f"  Chưa hủy (n={len(g0)}): mean={g0.mean():.2f}, sd={g0.std(ddof=1):.2f}, median={g0.median():.1f}, IQR={g0.quantile(0.25):.1f}-{g0.quantile(0.75):.1f}")
    print(f"  Distribution crosstab:")
    print(pd.crosstab(sub[col].astype(int), sub['tung_huy']).rename(columns={0:'Chưa hủy', 1:'Từng hủy'}))
    print(f"  Mann-Whitney U={u:.1f}, p={p_u:.4f}, rank-biserial r={r_rb:.4f} | Spearman rho={rho:.4f}, p={p_sp:.4f}")

print("\n================ PAIR 5: c03 x c12 ================")
c03_order = ['1–2', '3–5', '6 trở lên']
c03_map = {'1–2': 1, '3–5': 2, '6 trở lên': 3}
sub['c03_ord'] = sub['c03_so_lan_dat_12_thang'].map(c03_map)
for grp in c03_order:
    g = sub.loc[sub['c03_so_lan_dat_12_thang']==grp, 'c12_san_sang_dung_ai_goi_y']
    print(f"  {grp} (n={len(g)}): mean={g.mean():.2f}, sd={g.std(ddof=1):.2f}, median={g.median():.1f}, IQR={g.quantile(0.25):.1f}-{g.quantile(0.75):.1f}")
print("\nCrosstab c03 x c12:")
print(pd.crosstab(pd.Categorical(sub['c03_so_lan_dat_12_thang'], categories=c03_order, ordered=True), sub['c12_san_sang_dung_ai_goi_y'].astype(int)))
rho5, p_sp5 = stats.spearmanr(sub['c03_ord'], sub['c12_san_sang_dung_ai_goi_y'])
tau5, p_kt5 = stats.kendalltau(sub['c03_ord'], sub['c12_san_sang_dung_ai_goi_y'])
groups5 = [sub.loc[sub['c03_so_lan_dat_12_thang']==g, 'c12_san_sang_dung_ai_goi_y'] for g in c03_order]
h5, p_kw5 = stats.kruskal(*groups5)
# Epsilon-squared for Kruskal-Wallis: H / (n - 1) or (H - k + 1)/(n - k)
eps2_5 = h5 / (len(sub) - 1)
print(f"Spearman rho={rho5:.4f}, p={p_sp5:.4f} | Kendall tau-b={tau5:.4f}, p={p_kt5:.4f} | Kruskal-Wallis H={h5:.4f}, p={p_kw5:.4f}, eps^2={eps2_5:.4f}")


```

```text
================ PAIR 1: c01_nhom_tuoi x tung_huy ================
            Chưa hủy  Từng hủy  Tổng  Tỷ lệ từng hủy (%)
row_0                                                   
18–24             14        19    33               57.58
25–34             19        17    36               47.22
35–44              5         6    11               54.55
45 trở lên         1         0     1                0.00
Expected counts (4x2):
 [[15.89 17.11]
 [17.33 18.67]
 [ 5.3   5.7 ]
 [ 0.48  0.52]]
Chi2=1.8510, p_chi=0.6039, Fisher-Freeman-Halton p(MC)=0.6619, Cramer's V=0.1512

Merged c01 (3x2):
            Chưa hủy  Từng hủy  Tổng  Tỷ lệ từng hủy (%)
row_0                                                   
18–24             14        19    33               57.58
25–34             19        17    36               47.22
35 trở lên         6         6    12               50.00
Expected counts (3x2):
 [[15.89 17.11]
 [17.33 18.67]
 [ 5.78  6.22]]
Merged 3x2: Chi2=0.7586, p_chi=0.6843, FFH p(MC)=0.6862, Cramer's V=0.0968
Spearman age_ord vs tung_huy: rho=-0.0846, p=0.4525

================ PAIR 2: c05_kenh_dat (each) x tung_huy ================

Channel: Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka
  Có chọn (n=49): Từng hủy=28 (57.1%), Chưa=21
  Không chọn (n=32): Từng hủy=14 (43.8%), Chưa=18
  Min expected=15.41 | Fisher p=0.2634, OR=1.7143 | Chi2(no corr) p=0.2383, Chi2(Yates) p=0.3412, Cramer's V/phi=0.1310

Channel: Gọi điện hoặc nhắn tin
  Có chọn (n=43): Từng hủy=18 (41.9%), Chưa=25
  Không chọn (n=38): Từng hủy=24 (63.2%), Chưa=14
  Min expected=18.30 | Fisher p=0.0752, OR=0.4200 | Chi2(no corr) p=0.0556, Chi2(Yates) p=0.0907, Cramer's V/phi=0.2127

Channel: Website hoặc ứng dụng của khách sạn
  Có chọn (n=29): Từng hủy=13 (44.8%), Chưa=16
  Không chọn (n=52): Từng hủy=29 (55.8%), Chưa=23
  Min expected=13.96 | Fisher p=0.3645, OR=0.6444 | Chi2(no corr) p=0.3447, Chi2(Yates) p=0.4759, Cramer's V/phi=0.1050

Channel: Qua công ty hoặc đại lý du lịch
  Có chọn (n=7): Từng hủy=4 (57.1%), Chưa=3
  Không chọn (n=74): Từng hủy=38 (51.4%), Chưa=36
  Min expected=3.37 | Fisher p=1.0000, OR=1.2632 | Chi2(no corr) p=0.7694, Chi2(Yates) p=1.0000, Cramer's V/phi=0.0326

Channel: Khác
  Có chọn (n=3): Từng hủy=2 (66.7%), Chưa=1
  Không chọn (n=78): Từng hủy=40 (51.3%), Chưa=38
  Min expected=1.44 | Fisher p=1.0000, OR=1.9000 | Chi2(no corr) p=0.6007, Chi2(Yates) p=1.0000, Cramer's V/phi=0.0581

Bonus check - Number of channels (c05) vs tung_huy: rho=-0.0667 (p=0.5544), MWU p=0.5546
tung_huy      0   1
so_kenh_c05        
1            21  24
2            10  13
3             7   5
4             1   0

================ PAIR 3: c04_dat_truoc x tung_huy ================
              Chưa hủy  Từng hủy  Tổng  Tỷ lệ từng hủy (%)
row_0                                                     
Trong ngày           3         6     9               66.67
1–3 ngày            21        18    39               46.15
4–7 ngày             9        11    20               55.00
8–30 ngày            4         6    10               60.00
Trên 30 ngày         2         1     3               33.33
Expected counts (5x2):
 [[ 4.33  4.67]
 [18.78 20.22]
 [ 9.63 10.37]
 [ 4.81  5.19]
 [ 1.44  1.56]]
5x2: Chi2=2.0558, p_chi=0.7255, FFH p(MC)=0.7423, Cramer's V=0.1593
Ordinal c04 vs tung_huy: Spearman rho=-0.0062, p=0.9560 | MWU U=813.5, p=0.9596

Merged c04 (3x2: <=3d, 4-7d, >=8d):
          Chưa hủy  Từng hủy  Tổng  Tỷ lệ từng hủy (%)
row_0                                                 
≤3 ngày         24        24    48               50.00
4–7 ngày         9        11    20               55.00
≥8 ngày          6         7    13               53.85
Expected counts (3x2):
 [[23.11 24.89]
 [ 9.63 10.37]
 [ 6.26  6.74]]
Merged 3x2: Chi2=0.1660, p_chi=0.9203, FFH p(MC)=0.9516, Cramer's V=0.0453
Merged 2x2 (>=4d vs <=3d): >=4d 18/33 (54.5%) vs <=3d 24/48 (50.0%), Fisher p=0.8214, OR=1.2000

================ PAIR 4: c10_chinh_sach_huy & c09 x tung_huy ================

c10_chinh_sach_huy:
  Từng hủy (n=42): mean=4.02, sd=0.87, median=4.0, IQR=3.2-5.0
  Chưa hủy (n=39): mean=4.18, sd=0.88, median=4.0, IQR=4.0-5.0
  Distribution crosstab:
tung_huy            Chưa hủy  Từng hủy
c10_chinh_sach_huy                    
1                          1         0
2                          0         2
3                          6         9
4                         16        17
5                         16        14
  Mann-Whitney U=727.0, p=0.3553, rank-biserial r=-0.1123 | Spearman rho=-0.1039, p=0.3559

c09_huy_mien_phi_de_dat:
  Từng hủy (n=42): mean=4.57, sd=0.70, median=5.0, IQR=4.0-5.0
  Chưa hủy (n=39): mean=4.51, sd=0.85, median=5.0, IQR=4.0-5.0
  Distribution crosstab:
tung_huy                 Chưa hủy  Từng hủy
c09_huy_mien_phi_de_dat                    
2                               1         0
3                               6         5
4                               4         8
5                              28        29
  Mann-Whitney U=817.0, p=0.9859, rank-biserial r=-0.0024 | Spearman rho=-0.0026, p=0.9814

================ PAIR 5: c03 x c12 ================
  1–2 (n=48): mean=3.75, sd=1.02, median=4.0, IQR=3.0-5.0
  3–5 (n=22): mean=4.00, sd=0.87, median=4.0, IQR=3.2-5.0
  6 trở lên (n=11): mean=3.64, sd=1.12, median=4.0, IQR=3.0-4.5

Crosstab c03 x c12:
c12_san_sang_dung_ai_goi_y  1  2   3   4   5
row_0                                       
1–2                         1  3  17  13  14
3–5                         0  1   5   9   7
6 trở lên                   0  2   3   3   3
Spearman rho=0.0352, p=0.7552 | Kendall tau-b=0.0319, p=0.7477 | Kruskal-Wallis H=1.1859, p=0.5527, eps^2=0.0148


```

```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
sub = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
sub['tung_huy'] = (sub['c07_tung_huy_doi_lich'] != 'Chưa').astype(int)

# Map ordinals
sub['c01_ord'] = sub['c01_nhom_tuoi'].map({'18–24':1, '25–34':2, '35–44':3, '45 trở lên':4})
sub['c03_ord'] = sub['c03_so_lan_dat_12_thang'].map({'1–2':1, '3–5':2, '6 trở lên':3})
sub['c04_ord'] = sub['c04_dat_truoc'].map({'Trong ngày':1, '1–3 ngày':2, '4–7 ngày':3, '8–30 ngày':4, 'Trên 30 ngày':5})
sub['c07_ord'] = sub['c07_tung_huy_doi_lich'].map({'Chưa':0, '1 lần':1, '2 lần trở lên':2})

likert_cols = [
    'c09_huy_mien_phi_de_dat',
    'c10_gia', 'c10_vi_tri', 'c10_diem_danh_gia', 'c10_chinh_sach_huy',
    'c10_tien_nghi', 'c10_hinh_anh_thuc_te',
    'c12_san_sang_dung_ai_goi_y', 'c13_chap_nhan_ai_phan_tich_du_lieu'
]
ord_cols = ['c01_ord', 'c03_ord', 'c04_ord', 'c07_ord'] + likert_cols

print("=== 1. SPEARMAN CORRELATIONS AMONG ALL ORDINAL / LIKERT VARIABLES (p < 0.05) ===")
pairs_sp = []
for i in range(len(ord_cols)):
    for j in range(i+1, len(ord_cols)):
        c1, c2 = ord_cols[i], ord_cols[j]
        rho, p = stats.spearmanr(sub[c1], sub[c2])
        if p < 0.05:
            pairs_sp.append((c1, c2, rho, p))
pairs_sp.sort(key=lambda x: x[3])
for c1, c2, rho, p in pairs_sp:
    print(f"  {c1:35s} x {c2:35s} : rho={rho:+.4f}, p={p:.6f}")

print("\n=== 2. CATEGORICAL x tung_huy & c03_so_lan_dat_12_thang x tung_huy ===")
for cat in ['c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c06_loai_chuyen_di']:
    ct = pd.crosstab(sub[cat], sub['tung_huy'])
    chi2, p, _, exp = stats.chi2_contingency(ct)
    v = np.sqrt(chi2 / (len(sub) * (min(ct.shape)-1)))
    print(f"\n{cat} x tung_huy: Chi2={chi2:.4f}, p={p:.4f}, V={v:.4f}, min_exp={exp.min():.2f}")
    print(ct)

print("\n=== 3. MULTI-SELECT c11 (thoi diem di) x tung_huy ===")
c11_opts = ['Cuối tuần', 'Lễ, Tết', 'Nghỉ hè', 'Ngày thường', 'Cuối năm']
for opt in c11_opts:
    has_opt = sub['c11_thoi_diem_di'].apply(lambda s: opt in [x.strip() for x in str(s).split(';')])
    ct = pd.crosstab(has_opt, sub['tung_huy'])
    a = ct.loc[True, 1]; b = ct.loc[True, 0]
    c = ct.loc[False, 1]; d = ct.loc[False, 0]
    oddr, p_f = stats.fisher_exact([[a, b], [c, d]])
    print(f"  c11={opt:12s}: Có {a}/{a+b} ({a/(a+b)*100:.1f}%) vs Không {c}/{c+d} ({c/(c+d)*100:.1f}%) | Fisher p={p_f:.4f}, OR={oddr:.3f}")

print("\n=== 4. CATEGORICAL (c01, c02, c03, c06) x MULTI-SELECT (c05 channels, c11) ===")
channels = [
    'Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka',
    'Gọi điện hoặc nhắn tin',
    'Website hoặc ứng dụng của khách sạn',
    'Qua công ty hoặc đại lý du lịch',
    'Khác'
]
for ch in channels:
    has_ch = sub['c05_kenh_dat'].apply(lambda s: ch in [x.strip() for x in str(s).split(';')])
    for cat in ['c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c06_loai_chuyen_di']:
        ct = pd.crosstab(sub[cat], has_ch)
        chi2, p, _, exp = stats.chi2_contingency(ct)
        if p < 0.05:
            print(f"  {cat} x {ch[:30]}: Chi2={chi2:.3f}, p={p:.4f}, min_exp={exp.min():.2f}")
    for lk in likert_cols + ['c01_ord', 'c03_ord', 'c04_ord']:
        g1 = sub.loc[has_ch, lk]
        g0 = sub.loc[~has_ch, lk]
        u, p = stats.mannwhitneyu(g1, g0)
        if p < 0.05:
            r_rb = (2*u)/(len(g1)*len(g0)) - 1
            print(f"  {ch[:30]} x {lk}: MWU p={p:.4f}, r_rb={r_rb:+.3f} (Có mean={g1.mean():.2f}, Không mean={g0.mean():.2f})")

print("\n=== 5. CATEGORICAL (c01, c02, c06) x LIKERT (Kruskal-Wallis p < 0.05) ===")
for cat in ['c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c04_dat_truoc', 'c06_loai_chuyen_di']:
    for lk in likert_cols:
        groups = [g[lk].values for _, g in sub.groupby(cat)]
        h, p = stats.kruskal(*groups)
        if p < 0.05:
            print(f"  {cat} x {lk}: KW H={h:.3f}, p={p:.4f}")

print("\n=== 6. CATEGORICAL x CATEGORICAL (c01, c02, c03, c04, c06) p < 0.05 ===")
cats = ['c01_nhom_tuoi', 'c02_nghe_nghiep', 'c03_so_lan_dat_12_thang', 'c04_dat_truoc', 'c06_loai_chuyen_di']
for i in range(len(cats)):
    for j in range(i+1, len(cats)):
        ct = pd.crosstab(sub[cats[i]], sub[cats[j]])
        chi2, p, _, exp = stats.chi2_contingency(ct)
        if p < 0.05:
            v = np.sqrt(chi2 / (len(sub) * (min(ct.shape)-1)))
            print(f"  {cats[i]} x {cats[j]}: Chi2={chi2:.3f}, p={p:.4f}, V={v:.3f}, min_exp={exp.min():.2f}")

print("\n=== 7. C03 (12-month frequency) x tung_huy (also ordinal c03 x c07) ===")
rho_37, p_37 = stats.spearmanr(sub['c03_ord'], sub['c07_ord'])
rho_3th, p_3th = stats.spearmanr(sub['c03_ord'], sub['tung_huy'])
print(f"  c03_ord x c07_ord: rho={rho_37:.4f}, p={p_37:.4f}")
print(f"  c03_ord x tung_huy: rho={rho_3th:.4f}, p={p_3th:.4f}")


```

```text
=== 1. SPEARMAN CORRELATIONS AMONG ALL ORDINAL / LIKERT VARIABLES (p < 0.05) ===
  c12_san_sang_dung_ai_goi_y          x c13_chap_nhan_ai_phan_tich_du_lieu  : rho=+0.6833, p=0.000000
  c10_diem_danh_gia                   x c10_chinh_sach_huy                  : rho=+0.4727, p=0.000008
  c10_gia                             x c10_tien_nghi                       : rho=+0.4544, p=0.000020
  c10_tien_nghi                       x c10_hinh_anh_thuc_te                : rho=+0.4311, p=0.000059
  c10_vi_tri                          x c10_tien_nghi                       : rho=+0.4309, p=0.000059
  c10_vi_tri                          x c10_diem_danh_gia                   : rho=+0.4286, p=0.000066
  c10_gia                             x c10_hinh_anh_thuc_te                : rho=+0.4183, p=0.000102
  c10_chinh_sach_huy                  x c10_tien_nghi                       : rho=+0.4152, p=0.000116
  c10_vi_tri                          x c10_chinh_sach_huy                  : rho=+0.4080, p=0.000156
  c10_gia                             x c10_diem_danh_gia                   : rho=+0.3920, p=0.000296
  c03_ord                             x c07_ord                             : rho=+0.3796, p=0.000474
  c10_diem_danh_gia                   x c10_tien_nghi                       : rho=+0.3731, p=0.000602
  c10_chinh_sach_huy                  x c12_san_sang_dung_ai_goi_y          : rho=+0.3692, p=0.000694
  c09_huy_mien_phi_de_dat             x c10_chinh_sach_huy                  : rho=+0.3669, p=0.000755
  c10_vi_tri                          x c10_hinh_anh_thuc_te                : rho=+0.3542, p=0.001179
  c01_ord                             x c12_san_sang_dung_ai_goi_y          : rho=+0.3496, p=0.001377
  c10_tien_nghi                       x c13_chap_nhan_ai_phan_tich_du_lieu  : rho=+0.3405, p=0.001871
  c09_huy_mien_phi_de_dat             x c10_hinh_anh_thuc_te                : rho=+0.3351, p=0.002228
  c10_gia                             x c10_vi_tri                          : rho=+0.3064, p=0.005398
  c10_gia                             x c10_chinh_sach_huy                  : rho=+0.3044, p=0.005731
  c09_huy_mien_phi_de_dat             x c10_gia                             : rho=+0.2745, p=0.013135
  c09_huy_mien_phi_de_dat             x c10_vi_tri                          : rho=+0.2639, p=0.017278
  c09_huy_mien_phi_de_dat             x c12_san_sang_dung_ai_goi_y          : rho=+0.2623, p=0.017989
  c10_diem_danh_gia                   x c10_hinh_anh_thuc_te                : rho=+0.2538, p=0.022259
  c10_chinh_sach_huy                  x c10_hinh_anh_thuc_te                : rho=+0.2452, p=0.027347
  c10_chinh_sach_huy                  x c13_chap_nhan_ai_phan_tich_du_lieu  : rho=+0.2276, p=0.041027

=== 2. CATEGORICAL x tung_huy & c03_so_lan_dat_12_thang x tung_huy ===

c02_nghe_nghiep x tung_huy: Chi2=9.4653, p=0.0237, V=0.3418, min_exp=3.37
tung_huy             0   1
c02_nghe_nghiep           
Khác                 5   2
Kinh doanh, tự do    0   8
Nhân viên           20  17
Sinh viên/học viên  14  15

c03_so_lan_dat_12_thang x tung_huy: Chi2=9.7204, p=0.0077, V=0.3464, min_exp=5.30
tung_huy                  0   1
c03_so_lan_dat_12_thang        
1–2                      30  18
3–5                       6  16
6 trở lên                 3   8

c06_loai_chuyen_di x tung_huy: Chi2=2.9928, p=0.3927, V=0.1922, min_exp=4.33
tung_huy               0   1
c06_loai_chuyen_di          
Cá nhân hoặc cặp đôi  15  11
Công tác               4   5
Gia đình              13  12
Nhóm bạn               7  14

=== 3. MULTI-SELECT c11 (thoi diem di) x tung_huy ===
  c11=Cuối tuần   : Có 19/38 (50.0%) vs Không 23/43 (53.5%) | Fisher p=0.8254, OR=0.870
  c11=Lễ, Tết     : Có 21/38 (55.3%) vs Không 21/43 (48.8%) | Fisher p=0.6575, OR=1.294
  c11=Nghỉ hè     : Có 18/36 (50.0%) vs Không 24/45 (53.3%) | Fisher p=0.8250, OR=0.875
  c11=Ngày thường : Có 11/25 (44.0%) vs Không 31/56 (55.4%) | Fisher p=0.4707, OR=0.634
  c11=Cuối năm    : Có 11/20 (55.0%) vs Không 31/61 (50.8%) | Fisher p=0.8007, OR=1.183

=== 4. CATEGORICAL (c01, c02, c03, c06) x MULTI-SELECT (c05 channels, c11) ===
  c01_nhom_tuoi x Ứng dụng/trang đặt phòng như A: Chi2=9.898, p=0.0194, min_exp=0.40
  Ứng dụng/trang đặt phòng như A x c04_ord: MWU p=0.0107, r_rb=+0.315 (Có mean=2.71, Không mean=2.16)
  Gọi điện hoặc nhắn tin x c10_diem_danh_gia: MWU p=0.0468, r_rb=-0.240 (Có mean=4.07, Không mean=4.37)
  Gọi điện hoặc nhắn tin x c10_chinh_sach_huy: MWU p=0.0337, r_rb=-0.258 (Có mean=3.91, Không mean=4.32)
  Gọi điện hoặc nhắn tin x c10_hinh_anh_thuc_te: MWU p=0.0292, r_rb=-0.235 (Có mean=4.51, Không mean=4.74)
  Gọi điện hoặc nhắn tin x c12_san_sang_dung_ai_goi_y: MWU p=0.0045, r_rb=-0.352 (Có mean=3.51, Không mean=4.13)
  c01_nhom_tuoi x Qua công ty hoặc đại lý du lịc: Chi2=14.184, p=0.0027, min_exp=0.09
  c02_nghe_nghiep x Qua công ty hoặc đại lý du lịc: Chi2=11.477, p=0.0094, min_exp=0.60
  Khác x c03_ord: MWU p=0.0415, r_rb=+0.615 (Có mean=2.33, Không mean=1.51)

=== 5. CATEGORICAL (c01, c02, c06) x LIKERT (Kruskal-Wallis p < 0.05) ===
  c01_nhom_tuoi x c10_tien_nghi: KW H=8.157, p=0.0429
  c01_nhom_tuoi x c12_san_sang_dung_ai_goi_y: KW H=10.242, p=0.0166
  c04_dat_truoc x c12_san_sang_dung_ai_goi_y: KW H=10.220, p=0.0369
  c06_loai_chuyen_di x c10_tien_nghi: KW H=10.986, p=0.0118

=== 6. CATEGORICAL x CATEGORICAL (c01, c02, c03, c04, c06) p < 0.05 ===
  c01_nhom_tuoi x c02_nghe_nghiep: Chi2=49.123, p=0.0000, V=0.450, min_exp=0.09
  c01_nhom_tuoi x c04_dat_truoc: Chi2=24.576, p=0.0170, V=0.318, min_exp=0.04
  c02_nghe_nghiep x c03_so_lan_dat_12_thang: Chi2=19.408, p=0.0035, V=0.346, min_exp=0.95
  c03_so_lan_dat_12_thang x c06_loai_chuyen_di: Chi2=12.905, p=0.0446, V=0.282, min_exp=1.22

=== 7. C03 (12-month frequency) x tung_huy (also ordinal c03 x c07) ===
  c03_ord x c07_ord: rho=0.3796, p=0.0005
  c03_ord x tung_huy: rho=0.3361, p=0.0022


```

```python
import pandas as pd
import numpy as np
from scipy import stats
from scipy.special import gammaln

df = pd.read_csv('phan_hoi_an_danh.csv', encoding='utf-8')
sub = df[df['c03_so_lan_dat_12_thang'] != 'Chưa lần nào'].copy()
sub['tung_huy'] = (sub['c07_tung_huy_doi_lich'] != 'Chưa').astype(int)
sub['c01_ord'] = sub['c01_nhom_tuoi'].map({'18–24':1, '25–34':2, '35–44':3, '45 trở lên':4})
sub['c03_ord'] = sub['c03_so_lan_dat_12_thang'].map({'1–2':1, '3–5':2, '6 trở lên':3})
sub['c07_ord'] = sub['c07_tung_huy_doi_lich'].map({'Chưa':0, '1 lần':1, '2 lần trở lên':2})

def ffh_mc(ct, B=200000, seed=42):
    rng = np.random.default_rng(seed)
    row_sums = ct.sum(axis=1).values
    col_sums = ct.sum(axis=0).values
    x_arr = np.repeat(np.arange(len(row_sums)), row_sums)
    y_arr = np.repeat(np.arange(len(col_sums)), col_sums)
    obs_stat = -np.sum(gammaln(ct.values + 1))
    r, c = ct.shape
    count_le = 0
    for _ in range(B):
        y_perm = rng.permutation(y_arr)
        tab = np.bincount(x_arr * c + y_perm, minlength=r*c)
        if -np.sum(gammaln(tab + 1)) <= obs_stat + 1e-12:
            count_le += 1
    return (count_le + 1) / (B + 1)

def cramers_v(ct):
    chi2 = stats.chi2_contingency(ct, correction=False)[0]
    n = ct.sum().sum()
    return np.sqrt(chi2 / (n * (min(ct.shape) - 1)))

print("=== EXTRA 1: c03_so_lan_dat_12_thang x tung_huy ===")
c03_order = ['1–2', '3–5', '6 trở lên']
ct_e1 = pd.crosstab(pd.Categorical(sub['c03_so_lan_dat_12_thang'], categories=c03_order, ordered=True), sub['tung_huy'])
ct_e1.columns = ['Chưa hủy', 'Từng hủy']
ct_e1['Tổng'] = ct_e1.sum(axis=1)
ct_e1['Tỷ lệ (%)'] = (ct_e1['Từng hủy'] / ct_e1['Tổng'] * 100).round(2)
print(ct_e1)
ct_e1_raw = ct_e1[['Chưa hủy', 'Từng hủy']]
chi2_e1, p_chi_e1, dof_e1, exp_e1 = stats.chi2_contingency(ct_e1_raw)
p_ffh_e1 = ffh_mc(ct_e1_raw)
rho_e1, p_sp_e1 = stats.spearmanr(sub['c03_ord'], sub['tung_huy'])
rho_e1_ord, p_sp_e1_ord = stats.spearmanr(sub['c03_ord'], sub['c07_ord'])
print("Expected:\n", np.round(exp_e1, 2))
print(f"Chi2={chi2_e1:.4f}, p_chi={p_chi_e1:.4f}, FFH p(MC)={p_ffh_e1:.4f}, V={cramers_v(ct_e1_raw):.4f}")
print(f"Spearman (c03 vs tung_huy): rho={rho_e1:.4f}, p={p_sp_e1:.4f}")
print(f"Spearman (c03 vs c07 3-level): rho={rho_e1_ord:.4f}, p={p_sp_e1_ord:.6f}")

print("\n=== EXTRA 2: c12_san_sang_dung_ai_goi_y x c13_chap_nhan_ai_phan_tich_du_lieu ===")
ct_e2 = pd.crosstab(sub['c12_san_sang_dung_ai_goi_y'].astype(int), sub['c13_chap_nhan_ai_phan_tich_du_lieu'].astype(int))
print(ct_e2)
rho_e2, p_sp_e2 = stats.spearmanr(sub['c12_san_sang_dung_ai_goi_y'], sub['c13_chap_nhan_ai_phan_tich_du_lieu'])
tau_e2, p_kt_e2 = stats.kendalltau(sub['c12_san_sang_dung_ai_goi_y'], sub['c13_chap_nhan_ai_phan_tich_du_lieu'])
print(f"c12: mean={sub['c12_san_sang_dung_ai_goi_y'].mean():.2f}, sd={sub['c12_san_sang_dung_ai_goi_y'].std(ddof=1):.2f}, med={sub['c12_san_sang_dung_ai_goi_y'].median():.1f}, IQR={sub['c12_san_sang_dung_ai_goi_y'].quantile(0.25):.1f}-{sub['c12_san_sang_dung_ai_goi_y'].quantile(0.75):.1f}")
print(f"c13: mean={sub['c13_chap_nhan_ai_phan_tich_du_lieu'].mean():.2f}, sd={sub['c13_chap_nhan_ai_phan_tich_du_lieu'].std(ddof=1):.2f}, med={sub['c13_chap_nhan_ai_phan_tich_du_lieu'].median():.1f}, IQR={sub['c13_chap_nhan_ai_phan_tich_du_lieu'].quantile(0.25):.1f}-{sub['c13_chap_nhan_ai_phan_tich_du_lieu'].quantile(0.75):.1f}")
print(f"Spearman rho={rho_e2:.4f}, p={p_sp_e2:.2e} | Kendall tau-b={tau_e2:.4f}, p={p_kt_e2:.2e}")

print("\n=== EXTRA 3A: c01_nhom_tuoi x c12_san_sang_dung_ai_goi_y ===")
age_order = ['18–24', '25–34', '35–44', '45 trở lên']
for g_name in age_order:
    g = sub.loc[sub['c01_nhom_tuoi']==g_name, 'c12_san_sang_dung_ai_goi_y']
    print(f"  {g_name} (n={len(g)}): mean={g.mean():.2f}, sd={g.std(ddof=1) if len(g)>1 else np.nan:.2f}, med={g.median():.1f}, IQR={g.quantile(0.25):.1f}-{g.quantile(0.75):.1f}")
sub['c01_gop'] = sub['c01_nhom_tuoi'].replace({'35–44': '35 trở lên', '45 trở lên': '35 trở lên'})
print("Merged 35+:")
g35 = sub.loc[sub['c01_gop']=='35 trở lên', 'c12_san_sang_dung_ai_goi_y']
print(f"  35 trở lên (n={len(g35)}): mean={g35.mean():.2f}, sd={g35.std(ddof=1):.2f}, med={g35.median():.1f}, IQR={g35.quantile(0.25):.1f}-{g35.quantile(0.75):.1f}")
print(pd.crosstab(pd.Categorical(sub['c01_gop'], categories=['18–24', '25–34', '35 trở lên'], ordered=True), sub['c12_san_sang_dung_ai_goi_y'].astype(int)))
rho_e3a, p_sp_e3a = stats.spearmanr(sub['c01_ord'], sub['c12_san_sang_dung_ai_goi_y'])
groups_3a = [sub.loc[sub['c01_gop']==g, 'c12_san_sang_dung_ai_goi_y'] for g in ['18–24', '25–34', '35 trở lên']]
h_3a, p_kw_3a = stats.kruskal(*groups_3a)
print(f"Spearman (4-level age): rho={rho_e3a:.4f}, p={p_sp_e3a:.4f} | KW (3-level merged): H={h_3a:.4f}, p={p_kw_3a:.4f}, eps^2={h_3a/(len(sub)-1):.4f}")

print("\n=== EXTRA 3B: c02_nghe_nghiep x tung_huy ===")
occ_order = ['Sinh viên/học viên', 'Nhân viên', 'Kinh doanh, tự do', 'Khác']
ct_e3b = pd.crosstab(pd.Categorical(sub['c02_nghe_nghiep'], categories=occ_order, ordered=True), sub['tung_huy'])
ct_e3b.columns = ['Chưa hủy', 'Từng hủy']
ct_e3b['Tổng'] = ct_e3b.sum(axis=1)
ct_e3b['Tỷ lệ (%)'] = (ct_e3b['Từng hủy'] / ct_e3b['Tổng'] * 100).round(2)
print(ct_e3b)
ct_e3b_raw = ct_e3b[['Chưa hủy', 'Từng hủy']]
chi2_e3b, p_chi_e3b, _, exp_e3b = stats.chi2_contingency(ct_e3b_raw)
p_ffh_e3b = ffh_mc(ct_e3b_raw)
print("Expected:\n", np.round(exp_e3b, 2))
print(f"Chi2={chi2_e3b:.4f}, p_chi={p_chi_e3b:.4f}, FFH p(MC)={p_ffh_e3b:.4f}, V={cramers_v(ct_e3b_raw):.4f}")
print("Check confounding c02 x c03:")
print(pd.crosstab(pd.Categorical(sub['c02_nghe_nghiep'], categories=occ_order, ordered=True), pd.Categorical(sub['c03_so_lan_dat_12_thang'], categories=c03_order, ordered=True)))

print("\n=== EXTRA 3C: c09_huy_mien_phi_de_dat x c10_chinh_sach_huy ===")
print(pd.crosstab(sub['c09_huy_mien_phi_de_dat'].astype(int), sub['c10_chinh_sach_huy'].astype(int)))
rho_e3c, p_sp_e3c = stats.spearmanr(sub['c09_huy_mien_phi_de_dat'], sub['c10_chinh_sach_huy'])
print(f"Spearman rho={rho_e3c:.4f}, p={p_sp_e3c:.4f}")


```

```text
=== EXTRA 1: c03_so_lan_dat_12_thang x tung_huy ===
           Chưa hủy  Từng hủy  Tổng  Tỷ lệ (%)
row_0                                         
1–2              30        18    48      37.50
3–5               6        16    22      72.73
6 trở lên         3         8    11      72.73
Expected:
 [[23.11 24.89]
 [10.59 11.41]
 [ 5.3   5.7 ]]
Chi2=9.7204, p_chi=0.0077, FFH p(MC)=0.0079, V=0.3464
Spearman (c03 vs tung_huy): rho=0.3361, p=0.0022
Spearman (c03 vs c07 3-level): rho=0.3796, p=0.000474

=== EXTRA 2: c12_san_sang_dung_ai_goi_y x c13_chap_nhan_ai_phan_tich_du_lieu ===
c13_chap_nhan_ai_phan_tich_du_lieu  1  2   3   4   5
c12_san_sang_dung_ai_goi_y                          
1                                   1  0   0   0   0
2                                   0  4   2   0   0
3                                   1  0  13   6   5
4                                   0  1   2  18   4
5                                   0  0   1   3  20
c12: mean=3.80, sd=0.99, med=4.0, IQR=3.0-5.0
c13: mean=3.94, sd=1.03, med=4.0, IQR=3.0-5.0
Spearman rho=0.6833, p=2.09e-12 | Kendall tau-b=0.6354, p=2.73e-11

=== EXTRA 3A: c01_nhom_tuoi x c12_san_sang_dung_ai_goi_y ===
  18–24 (n=33): mean=3.45, sd=0.97, med=3.0, IQR=3.0-4.0
  25–34 (n=36): mean=3.92, sd=0.97, med=4.0, IQR=3.0-5.0
  35–44 (n=11): mean=4.36, sd=0.81, med=5.0, IQR=4.0-5.0
  45 trở lên (n=1): mean=5.00, sd=nan, med=5.0, IQR=5.0-5.0
Merged 35+:
  35 trở lên (n=12): mean=4.42, sd=0.79, med=5.0, IQR=4.0-5.0
c12_san_sang_dung_ai_goi_y  1  2   3   4   5
row_0                                       
18–24                       0  5  14   8   6
25–34                       1  1   9  14  11
35 trở lên                  0  0   2   3   7
Spearman (4-level age): rho=0.3496, p=0.0014 | KW (3-level merged): H=9.7972, p=0.0075, eps^2=0.1225

=== EXTRA 3B: c02_nghe_nghiep x tung_huy ===
                    Chưa hủy  Từng hủy  Tổng  Tỷ lệ (%)
row_0                                                  
Sinh viên/học viên        14        15    29      51.72
Nhân viên                 20        17    37      45.95
Kinh doanh, tự do          0         8     8     100.00
Khác                       5         2     7      28.57
Expected:
 [[13.96 15.04]
 [17.81 19.19]
 [ 3.85  4.15]
 [ 3.37  3.63]]
Chi2=9.4653, p_chi=0.0237, FFH p(MC)=0.0171, V=0.3418
Check confounding c02 x c03:
col_0               1–2  3–5  6 trở lên
row_0                                  
Sinh viên/học viên   17   10          2
Nhân viên            25    8          4
Kinh doanh, tự do     0    4          4
Khác                  6    0          1

=== EXTRA 3C: c09_huy_mien_phi_de_dat x c10_chinh_sach_huy ===
c10_chinh_sach_huy       1  2  3   4   5
c09_huy_mien_phi_de_dat                 
2                        0  0  0   1   0
3                        0  0  7   4   0
4                        0  0  1   9   2
5                        1  2  7  19  28
Spearman rho=0.3669, p=0.0008


```

## Phạm vi dữ liệu và quy ước phân tích

Trong tổng số 113 phản hồi từ file `phan_hoi_an_danh.csv`, có 32 người chọn "Chưa lần nào" ở `c03_so_lan_dat_12_thang` (dữ liệu từ `c04` đến `c13` để trống). Theo quy ước, toàn bộ kiểm định dưới đây thực hiện trên **$n = 81$** người đã từng đặt phòng trong 12 tháng qua (không có giá trị khuyết ở các biến phân tích `c01`–`c07`, `c09`–`c13`).

Biến mục tiêu `tung_huy` được tạo từ `c07_tung_huy_doi_lich`:

* Từng hủy/đổi lịch (`1 lần`: 30 người; `2 lần trở lên`: 12 người): **42/81** (51,85%).
* Chưa từng hủy/đổi lịch (`Chưa`): **39/81** (48,15%).

Mọi kiểm định được thực hiện hai phía ở mức ý nghĩa $\alpha = 0,05$. Vì đây là mẫu thuận tiện cỡ nhỏ ($n = 81$), các ô có tần số kỳ vọng $< 5$ được kiểm định bằng Fisher exact (bảng 2×2) hoặc Fisher–Freeman–Halton mô phỏng Monte Carlo ($B = 100.000$–$200.000$ lượt cho bảng $R \times C$), đồng thời kiểm tra lại bằng cách gộp nhóm hợp lý. Những nhận định mang tính suy luận được **in đậm**.

---

## I. Kiểm định 5 cặp biến theo yêu cầu

### 1. Nhóm tuổi (`c01_nhom_tuoi`) × Từng hủy (`tung_huy`)

**(1) Bảng chéo theo nhóm gốc và nhóm gộp ($n = 81$)**

| Nhóm tuổi (`c01`) | Chưa hủy ($n$) | Từng hủy ($n$) | Tổng ($n$) | Tỷ lệ từng hủy (%) |
| --- | --- | --- | --- | --- |
| 18–24 | 14 | 19 | 33 | 57,58% |
| 25–34 | 19 | 17 | 36 | 47,22% |
| 35–44 | 5 | 6 | 11 | 54,55% |
| 45 trở lên | 1 | 0 | 1 | 0,00% |
| *Gộp 35 trở lên (35–44 + 45+)* | *6* | *6* | *12* | *50,00%* |
| Tổng cộng | 39 | 42 | 81 | 51,85% |

**(2) Kiểm định và độ mạnh**

* Bảng gốc 4×2 có 2 ô kỳ vọng $< 5$ (tối thiểu $0,48$ ở nhóm `45 trở lên` vì chỉ có $n = 1$). Kiểm định Fisher–Freeman–Halton: $p = 0,6619$ ($\chi^2 = 1,8510$, $p = 0,6039$); Cramér's $V = 0,151$.
* Gộp `35–44` và `45 trở lên` thành `35 trở lên` ($n = 12$) để mọi ô kỳ vọng $\ge 5$ (tối thiểu $5,78$): $\chi^2 = 0,7586$, $p = 0,6843$ (Fisher–Freeman–Halton $p = 0,6862$); Cramér's $V = 0,097$.
* Kiểm định xu hướng thứ bậc (Spearman, tuổi 4 mức × `tung_huy`): $\rho = -0,085$, $p = 0,4525$.

**(3) Kết luận:** Không đủ bằng chứng thống kê về mối liên hệ giữa nhóm tuổi và việc từng hủy/đổi lịch ở mức $\alpha = 0,05$.

**(4) Chuỗi suy luận và mức độ chắc chắn:** Tỷ lệ từng hủy giữa nhóm 18–24 (57,6%) và 25–34 (47,2%) chênh nhau khoảng 10,4 điểm phần trăm, nhưng với cỡ mẫu nhỏ đây hoàn toàn nằm trong dao động ngẫu nhiên ($p = 0,6843$; $V < 0,10$). **Trong tệp khảo sát này, độ tuổi không giúp phân tách khách từng hủy hay chưa từng hủy, song dữ liệu quá thưa ở nhóm từ 35 tuổi trở lên ($n = 12$) và hầu như vắng nhóm từ 45 tuổi trở lên ($n = 1$) nên chưa thể khái quát hóa cho du khách trung niên.** Mức độ chắc chắn: **Vừa** (kết luận "không đủ bằng chứng" ổn định trên mọi cách gộp, nhưng lực kiểm định thấp với hiệu ứng nhỏ).

**(5) Lưu ý nhân quả:** Ngay cả khi có khác biệt ở mẫu lớn hơn, tương quan giữa tuổi và hành vi hủy phòng không chứng minh tuổi tác trực tiếp gây ra việc hủy, vì có thể bị nhiễu bởi thu nhập, nghề nghiệp hoặc loại chuyến đi.

---

### 2. Từng kênh đặt phòng (`c05_kenh_dat`, tách theo `;`) × Từng hủy (`tung_huy`)

Vì `c05` là câu hỏi chọn nhiều, mỗi kênh được kiểm định riêng dưới dạng nhị phân (*Có chọn* vs *Không chọn*) với `tung_huy` bằng Fisher's exact test 2×2, kèm Odds Ratio (OR) và hệ số Cramér's $V$ ($\phi$).

**(1) & (2) Bảng chéo từng kênh và kết quả kiểm định ($n = 81$)**

| Kênh đặt phòng (`c05`) | Có chọn: Từng hủy / Tổng (%) | Không chọn: Từng hủy / Tổng (%) | Kỳ vọng nhỏ nhất | Fisher exact $p$ | Odds Ratio (OR) | Cramér's $V$ ($\phi$) |
| --- | --- | --- | --- | --- | --- | --- |
| OTA (Agoda, Booking, Traveloka) | 28 / 49 (57,1%) | 14 / 32 (43,8%) | 15,41 | 0,2634 | 1,71 | 0,131 |
| Gọi điện hoặc nhắn tin | 18 / 43 (41,9%) | 24 / 38 (63,2%) | 18,30 | 0,0752 | 0,42 | 0,213 |
| Website hoặc ứng dụng khách sạn | 13 / 29 (44,8%) | 29 / 52 (55,8%) | 13,96 | 0,3645 | 0,64 | 0,105 |
| Qua công ty hoặc đại lý du lịch | 4 / 7 (57,1%) | 38 / 74 (51,4%) | 3,37 | 1,0000 | 1,26 | 0,033 |
| Khác | 2 / 3 (66,7%) | 40 / 78 (51,3%) | 1,44 | 1,0000 | 1,90 | 0,058 |

*(Số người chưa hủy của từng nhóm Có/Không lần lượt là: OTA 21/18; Gọi điện-nhắn tin 25/14; Website-app KS 16/23; Đại lý 3/36; Khác 1/38. Kiểm định bổ sung số lượng kênh sử dụng × `tung_huy`: Spearman $\rho = -0,067$, $p = 0,5544$.)*

```text
Biểu đồ 1: Tỷ lệ từng hủy/đổi lịch (%) theo từng kênh đặt phòng c05 (n = 81)
(Đường mốc --- là tỷ lệ chung toàn mẫu: 51,9%)

OTA (n=49)          | ████████████████████████████▌ 57,1% (28/49) | Fisher p=0,263
Gọi điện/nhắn (n=43)| █████████████████████         41,9% (18/43) | Fisher p=0,075
Web/App KS (n=29)   | ██████████████████████▍       44,8% (13/29) | Fisher p=0,365
Công ty/đại lý (n=7)| ████████████████████████████▌ 57,1% ( 4/ 7) | Fisher p=1,000
Khác (n=3)          | █████████████████████████████████▎ 66,7% (2/3) | Fisher p=1,000
                    +----+----+----+----+----+----+----+----+
                    0%  10%  20%  30%  40%  50%  60%  70%  80%

```

**(3) Kết luận:** Ở cả 5 kênh đặt phòng, đều **không đủ bằng chứng** thống kê về mối liên hệ với việc từng hủy/đổi lịch ở mức $\alpha = 0,05$ (mọi $p \ge 0,0752$).

**(4) Chuỗi suy luận và mức độ chắc chắn:** Kênh "Gọi điện hoặc nhắn tin" có tỷ lệ từng hủy thấp hơn rõ nhất về mặt mô tả (41,9% so với 63,2% ở nhóm không dùng kênh này; $\text{OR} = 0,42$; $\chi^2$ không hiệu chỉnh $p = 0,0556$, Fisher exact $p = 0,0752$). Tuy nhiên, kết quả vẫn chưa đạt ngưỡng 0,05 và khi xét kiểm định bội trên 5 kênh song song, xác suất dương tính giả càng tăng. **Tín hiệu khách đặt qua điện thoại/nhắn tin ít hủy hơn chỉ nên xem là giả thuyết sơ bộ đáng theo dõi ở mẫu lớn hơn — có thể liên quan đến việc đặt sát ngày hoặc ngại liên hệ trực tiếp để hủy — chứ không được xem là bằng chứng đã xác lập.** Hai kênh "Công ty/đại lý" ($n = 7$) và "Khác" ($n = 3$) quá nhỏ để ước lượng đáng tin cậy. Mức độ chắc chắn: **Thấp đến Vừa** (vừa cho OTA/Website, thấp cho "Gọi điện/nhắn tin" do $p$ sát biên và rất thấp cho 2 kênh $n \le 7$).

**(5) Lưu ý nhân quả:** Tương quan (nếu xuất hiện ở mẫu lớn hơn) không đồng nghĩa kênh đặt là nguyên nhân làm tăng hay giảm hủy phòng; một người chọn nhiều kênh và bản thân `c07` không cho biết lần hủy đó xảy ra trên kênh nào.

---

### 3. Thời gian đặt trước (`c04_dat_truoc`) × Từng hủy (`tung_huy`)

**(1) Bảng chéo theo 5 mức gốc và 3 mức gộp ($n = 81$)**

| Thời gian đặt trước (`c04`) | Chưa hủy ($n$) | Từng hủy ($n$) | Tổng ($n$) | Tỷ lệ từng hủy (%) |
| --- | --- | --- | --- | --- |
| Trong ngày | 3 | 6 | 9 | 66,67% |
| 1–3 ngày | 21 | 18 | 39 | 46,15% |
| 4–7 ngày | 9 | 11 | 20 | 55,00% |
| 8–30 ngày | 4 | 6 | 10 | 60,00% |
| Trên 30 ngày | 2 | 1 | 3 | 33,33% |
| *Gộp ≤3 ngày (Trong ngày + 1–3 ngày)* | *24* | *24* | *48* | *50,00%* |
| *Gộp 4–7 ngày* | *9* | *11* | *20* | *55,00%* |
| *Gộp ≥8 ngày (8–30 + Trên 30 ngày)* | *6* | *7* | *13* | *53,85%* |
| Tổng cộng | 39 | 42 | 81 | 51,85% |

**(2) Kiểm định và độ mạnh**

* Bảng gốc 5×2 có 5/10 ô kỳ vọng $< 5$ (nhỏ nhất $1,44$ ở `Trên 30 ngày`). Fisher–Freeman–Halton: $p = 0,7423$ ($\chi^2 = 2,0558$, $p = 0,7255$); Cramér's $V = 0,159$.
* Gộp thành 3 nhóm có thứ tự (`≤3 ngày`, `4–7 ngày`, `≥8 ngày`) để mọi kỳ vọng $\ge 5$ (nhỏ nhất $6,26$): $\chi^2 = 0,1660$, $p = 0,9203$ (Fisher–Freeman–Halton $p = 0,9516$); Cramér's $V = 0,045$. (Gộp 2×2 `≥4 ngày` 54,5% vs `≤3 ngày` 50,0%: Fisher $p = 0,8214$, $\text{OR} = 1,20$.)
* Kiểm định xu hướng thứ bậc (`c04` mã hóa 1→5 × `tung_huy`): Spearman $\rho = -0,006$, $p = 0,9560$ (Mann–Whitney $U = 813,5$, $p = 0,9596$).

**(3) Kết luận:** Không đủ bằng chứng thống kê về mối liên hệ giữa thời gian đặt phòng trước và việc từng hủy/đổi lịch ở mức $\alpha = 0,05$.

**(4) Chuỗi suy luận và mức độ chắc chắn:** Dù tỷ lệ mô tả dao động từ 33,3% (`Trên 30 ngày`, chỉ 1/3 người) đến 66,7% (`Trong ngày`, 6/9 người), sau khi gộp nhóm các tỷ lệ gần như phẳng (50,0% – 55,0% – 53,9%) và tương quan thứ bậc gần bằng 0 ($\rho = -0,006$). **Thói quen đặt trước phổ biến của khách (`c04`) không cho thấy xu hướng tuyến tính hay phi tuyến nào với lịch sử từng hủy (`c07`), một phần vì `c04` đo thói quen chung chứ không đo thời gian đặt trước của đúng đơn bị hủy.** Mức độ chắc chắn: **Vừa** (mẫu rất nhỏ ở 2 đuôi `Trong ngày` $n = 9$ và `Trên 30 ngày` $n = 3$).

**(5) Lưu ý nhân quả:** Kể cả khi có dữ liệu theo từng đơn đặt phòng, tương quan giữa đặt sớm và hủy phòng không tự chứng minh đặt sớm gây ra việc hủy, vì các chuyến đi xa ngày thường gắn với mục đích du lịch dài ngày dễ phát sinh biến cố lịch trình.

---

### 4. Đánh giá chính sách hủy (`c10_chinh_sach_huy`, `c09_huy_mien_phi_de_dat`) × Từng hủy (`tung_huy`)

**(1) Thống kê mô tả và phân bố số người theo thang Likert 1–5 ($n = 81$)**

| Biến Likert (1–5) | Nhóm | $n$ | TB (SD) | Trung vị (IQR) | Điểm 1 | Điểm 2 | Điểm 3 | Điểm 4 | Điểm 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `c10_chinh_sach_huy` | Chưa hủy | 39 | 4,18 (0,88) | 4,0 (4,0–5,0) | 1 | 0 | 6 | 16 | 16 |
| `c10_chinh_sach_huy` | Từng hủy | 42 | 4,02 (0,87) | 4,0 (3,2–5,0) | 0 | 2 | 9 | 17 | 14 |
| `c09_huy_mien_phi_de_dat` | Chưa hủy | 39 | 4,51 (0,85) | 5,0 (4,0–5,0) | 0 | 1 | 6 | 4 | 28 |
| `c09_huy_mien_phi_de_dat` | Từng hủy | 42 | 4,57 (0,70) | 5,0 (4,0–5,0) | 0 | 0 | 5 | 8 | 29 |

**(2) Kiểm định và độ mạnh (biến thứ bậc Likert giữa 2 nhóm độc lập)**

* `c10_chinh_sach_huy` × `tung_huy`: Mann–Whitney $U = 727,0$, $p = 0,3553$; độ mạnh tương quan hạng song phân (rank-biserial) $r = -0,112$ (Spearman $\rho = -0,104$, $p = 0,3559$).
* `c09_huy_mien_phi_de_dat` × `tung_huy`: Mann–Whitney $U = 817,0$, $p = 0,9859$; rank-biserial $r = -0,002$ (Spearman $\rho = -0,003$, $p = 0,9814$).

**(3) Kết luận:** Không đủ bằng chứng thống kê cho thấy người từng hủy và người chưa từng hủy khác nhau về mức coi trọng chính sách hủy (`c10_chinh_sach_huy`, $p = 0,3553$) hay mức đồng thuận rằng hủy miễn phí giúp dễ quyết định đặt phòng hơn (`c09`, $p = 0,9859$).

**(4) Chuỗi suy luận và mức độ chắc chắn:** Ở `c09`, tới 57/81 người (70,4%) chọn mức tối đa 5/5 (28/39 ở nhóm chưa hủy và 29/42 ở nhóm từng hủy), tạo hiệu ứng trần rất mạnh khiến hai nhóm gần như trùng khớp (trung vị đều là 5,0). **Chính sách hủy miễn phí có vẻ là kỳ vọng phổ quát để giảm rủi ro tâm lý ở hầu hết khách hàng, bất kể họ đã từng phải hủy phòng hay chưa.** Mức độ chắc chắn: **Vừa** (hiệu ứng trần ở `c09` làm giảm khả năng phân biệt giữa các nhóm nếu sự khác biệt thực tế rất tinh tế).

**(5) Lưu ý nhân quả:** Kể cả khi xuất hiện mối liên hệ, không thể suy ra "coi trọng chính sách hủy dẫn tới hay hủy phòng" hay ngược lại "từng bị phạt/hủy phòng khiến khách coi trọng chính sách hủy hơn" trong dữ liệu cắt ngang một thời điểm.

---

### 5. Số lần đặt phòng trong 12 tháng (`c03`) × Sẵn sàng dùng gợi ý AI (`c12`)

**(1) Thống kê theo nhóm và bảng phân bố điểm `c12` ($n = 81$)**

| Số lần đặt (`c03`) | $n$ | TB `c12` (SD) | Trung vị (IQR) | Điểm 1 | Điểm 2 | Điểm 3 | Điểm 4 | Điểm 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1–2 lần | 48 | 3,75 (1,02) | 4,0 (3,0–5,0) | 1 | 3 | 17 | 13 | 14 |
| 3–5 lần | 22 | 4,00 (0,87) | 4,0 (3,2–5,0) | 0 | 1 | 5 | 9 | 7 |
| 6 trở lên | 11 | 3,64 (1,12) | 4,0 (3,0–4,5) | 0 | 2 | 3 | 3 | 3 |

```text
Biểu đồ 2: Điểm sẵn sàng dùng gợi ý AI (c12, thang 1–5) theo số lần đặt phòng c03 (n = 81)
(Spearman rho = 0,035, p = 0,755 | Kruskal–Wallis H = 1,186, p = 0,553)

1–2 lần   (n=48) | ██████████████████████████████     TB=3,75 | TV=4,0 (IQR 3,0–5,0)
3–5 lần   (n=22) | ████████████████████████████████   TB=4,00 | TV=4,0 (IQR 3,2–5,0)
6 trở lên (n=11) | █████████████████████████████      TB=3,64 | TV=4,0 (IQR 3,0–4,5)
                 +-------+-------+-------+-------+-------+
                 0,0     1,0     2,0     3,0     4,0     5,0 (Điểm Likert)

```

**(2) Kiểm định và độ mạnh (2 biến thứ bậc)**

* Tương quan đơn điệu Spearman (`c03` mã hóa 1→3 × `c12`): $\rho = 0,035$, $p = 0,7552$ (Kendall $\tau_b = 0,032$, $p = 0,7477$).
* Kiểm định khác biệt phân phối giữa 3 nhóm (phòng khả năng phi tuyến dạng chữ U ngược): Kruskal–Wallis $H = 1,1859$, $p = 0,5527$, $\varepsilon^2 = 0,015$.

**(3) Kết luận:** Không đủ bằng chứng thống kê về mối liên hệ giữa tần suất đặt phòng trong 12 tháng và mức độ sẵn sàng dùng gợi ý AI về giá/thời điểm đặt phòng ở mức $\alpha = 0,05$.

**(4) Chuỗi suy luận và mức độ chắc chắn:** Cả 3 nhóm tần suất đều có trung vị bằng 4,0; nhóm `3–5 lần` có điểm trung bình nhỉnh hơn nhẹ (4,00 so với 3,75 và 3,64) nhưng độ lệch chuẩn lớn (~0,87–1,12) và nhóm `6 trở lên` chỉ có $n = 11$. **Tần suất đặt phòng không phải yếu tố giải thích rõ mức sẵn sàng dùng AI trong mẫu này; khách đi nhiều hay ít đều có phân hóa tương tự về thái độ với gợi ý AI.** Mức độ chắc chắn: **Vừa** (mẫu nhóm `6 trở lên` nhỏ nên không loại trừ được khác biệt nhỏ).

**(5) Lưu ý nhân quả:** Tần suất đặt phòng và thái độ với AI được đo đồng thời; nếu có mối liên hệ trong khảo sát khác, vẫn không thể kết luận đặt phòng nhiều làm tăng hay giảm niềm tin vào AI.

---

## II. Khám phá thêm 3 mối liên hệ có ý nghĩa thống kê

Sàng lọc thăm dò toàn bộ các cặp biến còn lại trên $n = 81$ (lưu ý: phân tích khám phá có rủi ro kiểm định bội nên các kết quả dưới đây cần được diễn giải thận trọng và kiểm chứng lại trên mẫu độc lập).

### 6. Số lần đặt phòng trong 12 tháng (`c03`) × Từng hủy (`tung_huy`)

**(1) Bảng chéo ($n = 81$)**

| Số lần đặt (`c03`) | Chưa hủy ($n$) | Từng hủy ($n$) | Tổng ($n$) | Tỷ lệ từng hủy (%) |
| --- | --- | --- | --- | --- |
| 1–2 lần | 30 | 18 | 48 | 37,50% |
| 3–5 lần | 6 | 16 | 22 | 72,73% |
| 6 trở lên | 3 | 8 | 11 | 72,73% |
| Tổng cộng | 39 | 42 | 81 | 51,85% |

**(2) Kiểm định và độ mạnh**

* Tất cả các ô đều có kỳ vọng $\ge 5$ (nhỏ nhất $5,30$). Chi-square: $\chi^2 = 9,7204$, $p = 0,0077$ (Fisher–Freeman–Halton $p = 0,0079$); Cramér's $V = 0,346$ (độ mạnh trung bình).
* Kiểm định thứ bậc Spearman: `c03` × `tung_huy` có $\rho = 0,336$, $p = 0,0022$; nếu giữ nguyên 3 bậc của `c07` (`Chưa` / `1 lần` / `2 lần trở lên`), Spearman tăng lên $\rho = 0,380$, $p = 0,0005$.

**(3) Kết luận:** Có bằng chứng thống kê về mối liên hệ thuận giữa số lần đặt phòng trong 12 tháng và khả năng từng hủy/đổi lịch ở mức $\alpha = 0,05$ ($p = 0,0077$).

**(4) Chuỗi suy luận và mức độ chắc chắn:** Tỷ lệ từng hủy nhảy vọt từ 37,5% ở nhóm đặt 1–2 lần lên 72,7% ở cả hai nhóm đặt từ 3 lần trở lên. **Đây rất có thể là hiệu ứng tích lũy cơ hội (exposure effect): ngay cả khi xác suất hủy trên mỗi đơn phòng là như nhau, người đặt nhiều chuyến trong năm đương nhiên có xác suất tích lũy cao hơn để gặp ít nhất một lần đổi/hủy lịch.** Đáng chú ý, đây cũng là biến gây nhiễu cần cảnh giác khi xem nghề nghiệp (`c02` × `tung_huy` có Fisher $p = 0,0171$ vì 8/8 người "Kinh doanh, tự do" đều từng hủy, nhưng toàn bộ 8 người này đều thuộc nhóm đặt phòng từ 3 lần trở lên — 4 người đặt 3–5 lần và 4 người đặt 6+ lần). Mức độ chắc chắn: **Cao** (trong phạm vi mẫu khảo sát, vì $p < 0,01$ và nhất quán trên cả Chi-square, Fisher và Spearman).

**(5) Lưu ý nhân quả:** Tương quan này không chứng minh việc đặt phòng thường xuyên làm thay đổi hành vi khiến khách "dễ hủy hơn trên mỗi lượt đặt".

---

### 7. Sẵn sàng dùng gợi ý AI (`c12`) × Chấp nhận AI phân tích dữ liệu ẩn danh (`c13`)

**(1) Bảng chéo 5×5 số người ở từng ô ($n = 81$)**

| `c12` \ `c13` | 1 | 2 | 3 | 4 | 5 | Tổng (`c12`) |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | 1 | 0 | 0 | 0 | 0 | 1 |
| **2** | 0 | 4 | 2 | 0 | 0 | 6 |
| **3** | 1 | 0 | 13 | 6 | 5 | 25 |
| **4** | 0 | 1 | 2 | 18 | 4 | 25 |
| **5** | 0 | 0 | 1 | 3 | 20 | 24 |
| **Tổng (`c13`)** | 2 | 5 | 18 | 27 | 29 | 81 |

*(Thống kê chung: `c12` có TB = 3,80, SD = 0,99, trung vị = 4,0, IQR = 3,0–5,0; `c13` có TB = 3,94, SD = 1,03, trung vị = 4,0, IQR = 3,0–5,0. Có 56/81 người — 69,1% — chọn cùng mức điểm trên cả hai câu.)*

**(2) Kiểm định và độ mạnh (2 biến thứ bậc Likert)**

* Spearman $\rho = 0,683$, $p = 2,09 \times 10^{-12}$ ($p < 0,0001$).
* Kendall $\tau_b = 0,635$, $p = 2,73 \times 10^{-11}$.

**(3) Kết luận:** Có bằng chứng thống kê rất mạnh về mối liên hệ đồng biến giữa mức độ sẵn sàng dùng gợi ý AI và mức chấp nhận để nền tảng dùng AI phân tích dữ liệu ẩn danh ở mức $\alpha = 0,05$.

**(4) Chuỗi suy luận và mức độ chắc chắn:** Đường chéo chính tập trung dày đặc (56/81 người), gần như không có trường hợp đồng ý mạnh một câu nhưng phản đối mạnh câu kia. **Khách hàng sẵn sàng nhận lợi ích từ AI gợi ý giá/thời điểm thường cũng cởi mở hơn với việc chia sẻ dữ liệu ẩn danh; tuy nhiên một phần độ mạnh $\rho = 0,683$ có thể bị khuếch đại bởi thiên lệch cùng phương pháp đo (common-method bias) vì `c12` và `c13` đặt liền kề nhau trên cùng thang Likert 1–5.** Mức độ chắc chắn: **Cao** ($p$ cực nhỏ, vượt xa mọi ngưỡng hiệu chỉnh kiểm định bội).

**(5) Lưu ý nhân quả:** Không thể kết luận sẵn sàng dùng gợi ý AI dẫn tới chấp nhận phân tích dữ liệu hay ngược lại; cả hai có thể cùng chịu chi phối bởi yếu tố nền là mức độ tin cậy công nghệ và nhận thức quyền riêng tư của từng cá nhân.

---

### 8. Nhóm tuổi (`c01_nhom_tuoi`) × Sẵn sàng dùng gợi ý AI (`c12`)

**(1) Thống kê theo nhóm tuổi và phân bố điểm `c12` ($n = 81$)**

| Nhóm tuổi (`c01`) | $n$ | TB `c12` (SD) | Trung vị (IQR) | Điểm 1 | Điểm 2 | Điểm 3 | Điểm 4 | Điểm 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 18–24 | 33 | 3,45 (0,97) | 3,0 (3,0–4,0) | 0 | 5 | 14 | 8 | 6 |
| 25–34 | 36 | 3,92 (0,97) | 4,0 (3,0–5,0) | 1 | 1 | 9 | 14 | 11 |
| 35–44 | 11 | 4,36 (0,81) | 5,0 (4,0–5,0) | 0 | 0 | 2 | 3 | 6 |
| 45 trở lên | 1 | 5,00 (—) | 5,0 (—) | 0 | 0 | 0 | 0 | 1 |
| *Gộp 35 trở lên* | *12* | *4,42 (0,79)* | *5,0 (4,0–5,0)* | *0* | *0* | *2* | *3* | *7* |

**(2) Kiểm định và độ mạnh**

* Kiểm định thứ bậc trên 4 mức tuổi gốc: Spearman $\rho = 0,350$, $p = 0,0014$ (độ mạnh trung bình).
* Kiểm định khác biệt phân phối trên 3 nhóm gộp (`18–24`, `25–34`, `35 trở lên` để khắc phục $n = 1$ ở nhóm 45+): Kruskal–Wallis $H = 9,7972$, $p = 0,0075$, $\varepsilon^2 = 0,123$.

**(3) Kết luận:** Có bằng chứng thống kê về mối liên hệ thuận giữa nhóm tuổi và mức độ sẵn sàng dùng gợi ý AI ở mức $\alpha = 0,05$ ($p = 0,0014$).

**(4) Chuỗi suy luận và mức độ chắc chắn:** Kết quả khá ngược trực giác thông thường: trung vị `c12` tăng đều từ 3,0 ở nhóm 18–24 lên 4,0 ở nhóm 25–34 và 5,0 ở nhóm từ 35 trở lên (TB tăng từ 3,45 lên 4,42). **Trong mẫu học viên cao học và người đi làm này, nhóm tuổi cao hơn lại sẵn sàng dùng AI gợi ý giá/thời điểm hơn nhóm 18–24 — có thể vì họ bận rộn, ưu tiên tiết kiệm thời gian tìm phòng hoặc đây chỉ là đặc thù chọn mẫu thuận tiện khi nhóm 35+ chỉ có $n = 12$ người vốn đã quen thuộc môi trường học thuật/công nghệ.** Mức độ chắc chắn: **Vừa** ($p = 0,0014$ khá rõ, nhưng là phát hiện khám phá và cỡ mẫu nhóm 35+ nhỏ, dễ chịu thiên lệch chọn mẫu).

**(5) Lưu ý nhân quả:** Tương quan này không chứng minh tuổi cao hơn làm tăng nhu cầu dùng AI; có thể do biến nhiễu như thu nhập, đặc thù công việc hoặc cơ cấu chọn mẫu thuận tiện.

---

## III. Bảng tổng hợp kết quả kiểm định ($n = 81$)

| stt | bien_1 | bien_2 | kiem_dinh | so_lieu_chinh | p_value | do_manh | co_y_nghia (có/không) | muc_chac_chan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | c01_nhom_tuoi (gộp 35+) | tung_huy | Chi-square 3×2 (FFH 4×2) | 18–24: 19/33 (57,6%); 25–34: 17/36 (47,2%); 35+: 6/12 (50,0%) | 0,6843 (FFH gốc: 0,6619) | V = 0,097 (gốc: 0,151) | không | vừa |
| 2a | c05: OTA | tung_huy | Fisher exact 2×2 | Có: 28/49 (57,1%) vs Không: 14/32 (43,8%) | 0,2634 | OR = 1,71; V = 0,131 | không | vừa |
| 2b | c05: Gọi điện/nhắn tin | tung_huy | Fisher exact 2×2 | Có: 18/43 (41,9%) vs Không: 24/38 (63,2%) | 0,0752 | OR = 0,42; V = 0,213 | không | thấp |
| 2c | c05: Website/app KS | tung_huy | Fisher exact 2×2 | Có: 13/29 (44,8%) vs Không: 29/52 (55,8%) | 0,3645 | OR = 0,64; V = 0,105 | không | vừa |
| 2d | c05: Công ty/đại lý | tung_huy | Fisher exact 2×2 | Có: 4/7 (57,1%) vs Không: 38/74 (51,4%) | 1,0000 | OR = 1,26; V = 0,033 | không | thấp |
| 2e | c05: Khác | tung_huy | Fisher exact 2×2 | Có: 2/3 (66,7%) vs Không: 40/78 (51,3%) | 1,0000 | OR = 1,90; V = 0,058 | không | thấp |
| 3 | c04_dat_truoc (gộp 3 mức / gốc) | tung_huy | Chi-square 3×2 (FFH 5×2; Spearman) | ≤3 ngày: 24/48 (50,0%); 4–7 ngày: 11/20 (55,0%); ≥8 ngày: 7/13 (53,8%) | 0,9203 (FFH gốc: 0,7423; Sp: 0,9560) | V = 0,045 (rho = -0,006) | không | vừa |
| 4a | c10_chinh_sach_huy | tung_huy | Mann–Whitney U | Từng hủy (n=42): TB 4,02, TV 4,0 vs Chưa (n=39): TB 4,18, TV 4,0 | 0,3553 | r_rb = -0,112 | không | vừa |
| 4b | c09_huy_mien_phi_de_dat | tung_huy | Mann–Whitney U | Từng hủy (n=42): TB 4,57, TV 5,0 vs Chưa (n=39): TB 4,51, TV 5,0 | 0,9859 | r_rb = -0,002 | không | vừa |
| 5 | c03_so_lan_dat_12_thang | c12_san_sang_dung_ai_goi_y | Spearman (Kruskal–Wallis) | 1–2 (n=48): TB 3,75; 3–5 (n=22): TB 4,00; 6+ (n=11): TB 3,64 (TV đều 4,0) | 0,7552 (KW: 0,5527) | rho = 0,035 (eps² = 0,015) | không | vừa |
| 6 | c03_so_lan_dat_12_thang | tung_huy | Chi-square 3×2 (Spearman) | 1–2: 18/48 (37,5%); 3–5: 16/22 (72,7%); 6+: 8/11 (72,7%) | 0,0077 (Sp: 0,0022) | V = 0,346 (rho = 0,336) | có | cao |
| 7 | c12_san_sang_dung_ai_goi_y | c13_chap_nhan_ai_phan_tich_du_lieu | Spearman (Kendall tau-b) | c12 TB 3,80 vs c13 TB 3,94; 56/81 (69,1%) trùng điểm | < 0,0001 (2,09e-12) | rho = 0,683 (tau-b = 0,635) | có | cao |
| 8 | c01_nhom_tuoi | c12_san_sang_dung_ai_goi_y | Spearman (Kruskal–Wallis 3 nhóm gộp) | 18–24 (n=33): TB 3,45, TV 3,0; 25–34 (n=36): TB 3,92, TV 4,0; 35+ (n=12): TB 4,42, TV 5,0 | 0,0014 (KW: 0,0075) | rho = 0,350 (eps² = 0,123) | có | vừa |

Nếu bạn muốn kiểm tra sâu hơn, bạn có muốn mình chạy thêm mô hình hồi quy logistic đa biến cho `tung_huy` (để kiểm soát đồng thời biến gây nhiễu `c03_so_lan_dat_12_thang` khi đánh giá kênh đặt phòng `c05` và nghề nghiệp `c02`) không?