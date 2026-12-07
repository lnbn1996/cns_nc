```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('mau_khach_san_30000.csv')
print("Shape:", df.shape)
print("\nColumns and dtypes:")
print(df.dtypes)
print("\nMissing values:")
print(df.isnull().sum()[df.isnull().sum() > 0])
print("\nHead:")
print(df.head(3))
print("\nBasic stats:")
print(df[['is_canceled', 'lead_time', 'adr', 'total_nights', 'total_guests', 'total_of_special_requests', 'booking_changes', 'previous_cancellations', 'required_car_parking_spaces']].describe())


```

```text
Shape: (30000, 35)

Columns and dtypes:
hotel                              object
is_canceled                         int64
lead_time                           int64
arrival_date_year                   int64
arrival_date_month                 object
arrival_date_week_number            int64
arrival_date_day_of_month           int64
stays_in_weekend_nights             int64
stays_in_week_nights                int64
adults                              int64
children                            int64
babies                              int64
meal                               object
country                            object
market_segment                     object
distribution_channel               object
is_repeated_guest                   int64
previous_cancellations              int64
previous_bookings_not_canceled      int64
reserved_room_type                 object
assigned_room_type                 object
booking_changes                     int64
deposit_type                       object
agent                             float64
days_in_waiting_list                int64
customer_type                      object
adr                               float64
required_car_parking_spaces         int64
total_of_special_requests           int64
arrival_month_num                   int64
arrival_date                       object
season                             object
total_nights                        int64
total_guests                        int64
revenue_est                       float64
dtype: object

Missing values:
agent    4076
dtype: int64

Head:
          hotel  is_canceled  lead_time  arrival_date_year arrival_date_month  arrival_date_week_number  arrival_date_day_of_month  stays_in_weekend_nights  stays_in_week_nights  adults  children  babies meal country market_segment distribution_channel  is_repeated_guest  previous_cancellations  previous_bookings_not_canceled reserved_room_type assigned_room_type  booking_changes deposit_type  agent  days_in_waiting_list customer_type    adr  required_car_parking_spaces  total_of_special_requests  arrival_month_num arrival_date season  total_nights  total_guests  revenue_est
0  Resort Hotel            0        342               2015               July                        27                          1                        0                     0       2         0       0   BB     PRT         Direct               Direct                  0                       0                               0                  C                  C                3   No Deposit    NaN                     0     Transient   0.00                            0                          0                  7   2015-07-01     He             0             2         0.00
1  Resort Hotel            0         13               2015               July                        27                          1                        0                     1       1         0       0   BB     GBR      Corporate            Corporate                  0                       0                               0                  A                  A                0   No Deposit  304.0                     0     Transient  75.00                            0                          0                  7   2015-07-01     He             1             1        75.00
2  Resort Hotel            0         72               2015               July                        27                          1                        2                     4       2         0       0   BB     PRT         Direct               Direct                  0                       0                               0                  D                  D                1   No Deposit  250.0                     0     Transient  99.67                            0                          1                  7   2015-07-01     He             6             2       598.02

Basic stats:
        is_canceled     lead_time           adr  total_nights  total_guests  total_of_special_requests  booking_changes  previous_cancellations  required_car_parking_spaces
count  30000.000000  30000.000000  30000.000000  30000.000000  30000.000000               30000.000000     30000.000000            30000.000000                 30000.000000
mean       0.374967    103.673833    102.010831      3.429600      1.970600                   0.571633         0.214933                0.089633                     0.062000
std        0.484122    106.057857     47.818314      2.508729      0.727567                   0.796674         0.620390                0.895820                     0.245814
min        0.000000      0.000000      0.000000      0.000000      1.000000                   0.000000         0.000000                0.000000                     0.000000
25%        0.000000     18.000000     70.000000      2.000000      2.000000                   0.000000         0.000000                0.000000                     0.000000
50%        0.000000     69.000000     95.000000      3.000000      2.000000                   0.000000         0.000000                0.000000                     0.000000
75%        1.000000    160.000000    126.000000      4.000000      2.000000                   1.000000         0.000000                0.000000                     0.000000
max        1.000000    629.000000    510.000000     46.000000     55.000000                   5.000000        17.000000               26.000000                     8.000000


```

```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('mau_khach_san_30000.csv')

def cramers_v(ct):
    chi2, p, dof, ex = stats.chi2_contingency(ct)
    n = ct.sum().sum()
    min_dim = min(ct.shape) - 1
    v = np.sqrt(chi2 / (n * min_dim)) if min_dim > 0 else 0
    return chi2, p, dof, v

print("=== OVERALL ===")
print(f"Total n = {len(df)}, Overall cancel rate = {df['is_canceled'].mean()*100:.2f}% ({df['is_canceled'].sum()}/{len(df)})")
print(f"Overall ADR: mean = {df['adr'].mean():.2f}, median = {df['adr'].median():.2f}, std = {df['adr'].std():.2f}")

# 1. deposit_type x is_canceled
print("\n=== 1. deposit_type x is_canceled ===")
ct1 = pd.crosstab(df['deposit_type'], df['is_canceled'])
chi2, p, dof, v = cramers_v(ct1)
for idx, row in ct1.iterrows():
    tot = row.sum()
    print(f"  {idx}: cancel={row[1]}/{tot} ({row[1]/tot*100:.2f}%)")
print(f"  Chi2={chi2:.2f}, p={p:.3e}, Cramér's V={v:.4f}")
# Check confounders for Non Refund
nr = df[df['deposit_type'] == 'Non Refund']
print("  Non Refund breakdown by market_segment:", nr['market_segment'].value_counts(normalize=True).head(3).to_dict())
print("  Non Refund breakdown by country PRT:", (nr['country'] == 'PRT').mean()*100)

# 2. lead_time x is_canceled
print("\n=== 2. lead_time x is_canceled ===")
r_pb, p_pb = stats.pointbiserialr(df['is_canceled'], df['lead_time'])
rho_lt, p_rho_lt = stats.spearmanr(df['lead_time'], df['is_canceled'])
bins = [-1, 7, 30, 90, 180, 365, 1000]
labels = ['0–7 ngày', '8–30 ngày', '31–90 ngày', '91–180 ngày', '181–365 ngày', '> 365 ngày']
df['lead_time_group'] = pd.cut(df['lead_time'], bins=bins, labels=labels)
ct2 = pd.crosstab(df['lead_time_group'], df['is_canceled'])
chi2_2, p_2, dof_2, v_2 = cramers_v(ct2)
for idx, row in ct2.iterrows():
    tot = row.sum()
    print(f"  {idx}: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Point-biserial r={r_pb:.4f} (p={p_pb:.3e}), Spearman rho={rho_lt:.4f} (p={p_rho_lt:.3e})")
print(f"  Chi2={chi2_2:.2f}, p={p_2:.3e}, Cramér's V={v_2:.4f}")
print(f"  Mean lead_time: canceled={df[df['is_canceled']==1]['lead_time'].mean():.2f}, not_canceled={df[df['is_canceled']==0]['lead_time'].mean():.2f}")

# 3. total_of_special_requests x is_canceled
print("\n=== 3. total_of_special_requests x is_canceled ===")
r_sr, p_sr = stats.pointbiserialr(df['is_canceled'], df['total_of_special_requests'])
rho_sr, p_rho_sr = stats.spearmanr(df['total_of_special_requests'], df['is_canceled'])
df['sr_group'] = df['total_of_special_requests'].apply(lambda x: str(x) if x < 3 else '≥ 3')
ct3 = pd.crosstab(df['sr_group'], df['is_canceled']).loc[['0', '1', '2', '≥ 3']]
chi2_3, p_3, dof_3, v_3 = cramers_v(ct3)
for idx, row in ct3.iterrows():
    tot = row.sum()
    print(f"  {idx} yêu cầu: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Point-biserial r={r_sr:.4f} (p={p_sr:.3e}), Spearman rho={rho_sr:.4f} (p={p_rho_sr:.3e}), Cramér's V={v_3:.4f}")

# 4. market_segment x is_canceled
print("\n=== 4. market_segment x is_canceled ===")
ct4 = pd.crosstab(df['market_segment'], df['is_canceled'])
chi2_4, p_4, dof_4, v_4 = cramers_v(ct4)
ct4_sorted = ct4.assign(rate=ct4[1]/ct4.sum(axis=1)*100, n=ct4.sum(axis=1)).sort_values('rate', ascending=False)
for idx, row in ct4_sorted.iterrows():
    print(f"  {idx}: n={int(row['n'])}, cancel={row['rate']:.2f}%")
print(f"  Chi2={chi2_4:.2f}, p={p_4:.3e}, Cramér's V={v_4:.4f}")

# 5. country (PRT vs International / Top 6) x is_canceled
print("\n=== 5. country x is_canceled ===")
df['is_PRT'] = np.where(df['country'] == 'PRT', 'Nội địa (PRT)', 'Quốc tế / Khác')
ct5 = pd.crosstab(df['is_PRT'], df['is_canceled'])
chi2_5, p_5, dof_5, v_5 = cramers_v(ct5)
for idx, row in ct5.iterrows():
    tot = row.sum()
    print(f"  {idx}: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Chi2={chi2_5:.2f}, p={p_5:.3e}, Cramér's V={v_5:.4f}")
top_countries = df['country'].value_counts().head(6).index
print("  Top 6 countries:")
for c in top_countries:
    sub = df[df['country'] == c]
    print(f"    {c}: n={len(sub)}, cancel={sub['is_canceled'].mean()*100:.2f}%, NonRefund={(sub['deposit_type']=='Non Refund').mean()*100:.2f}%")
# Check PRT without Non Refund
no_nr = df[df['deposit_type'] != 'Non Refund']
print(f"  Excluding Non Refund: PRT cancel={no_nr[no_nr['country']=='PRT']['is_canceled'].mean()*100:.2f}% (n={len(no_nr[no_nr['country']=='PRT'])}), Non-PRT cancel={no_nr[no_nr['country']!='PRT']['is_canceled'].mean()*100:.2f}% (n={len(no_nr[no_nr['country']!='PRT'])})")

# 6. room_mismatch (reserved != assigned) x is_canceled (DATA LEAKAGE)
print("\n=== 6. room_mismatch (reserved != assigned) x is_canceled [LEAKAGE] ===")
df['room_changed'] = (df['reserved_room_type'] != df['assigned_room_type']).astype(int)
ct6 = pd.crosstab(df['room_changed'], df['is_canceled'])
chi2_6, p_6, dof_6, v_6 = cramers_v(ct6)
for idx, row in ct6.iterrows():
    tot = row.sum()
    label = 'Đổi loại phòng (assigned != reserved)' if idx == 1 else 'Giữ nguyên loại phòng'
    print(f"  {label}: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Chi2={chi2_6:.2f}, p={p_6:.3e}, Cramér's V={v_6:.4f}")

# Also check required_car_parking_spaces x is_canceled (DATA LEAKAGE / COLLECTION QUIRK)
print("\n=== 6b. required_car_parking_spaces x is_canceled ===")
df['has_parking'] = (df['required_car_parking_spaces'] > 0).astype(int)
ct6b = pd.crosstab(df['has_parking'], df['is_canceled'])
chi2_6b, p_6b, dof_6b, v_6b = cramers_v(ct6b)
for idx, row in ct6b.iterrows():
    tot = row.sum()
    print(f"  parking>0={idx}: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Chi2={chi2_6b:.2f}, p={p_6b:.3e}, Cramér's V={v_6b:.4f}")

# 7. hotel x is_canceled
print("\n=== 7. hotel x is_canceled ===")
ct7 = pd.crosstab(df['hotel'], df['is_canceled'])
chi2_7, p_7, dof_7, v_7 = cramers_v(ct7)
for idx, row in ct7.iterrows():
    tot = row.sum()
    print(f"  {idx}: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Chi2={chi2_7:.2f}, p={p_7:.3e}, Cramér's V={v_7:.4f}")


```

```text
=== OVERALL ===
Total n = 30000, Overall cancel rate = 37.50% (11249/30000)
Overall ADR: mean = 102.01, median = 95.00, std = 47.82

=== 1. deposit_type x is_canceled ===
  No Deposit: cancel=7607/26310 (28.91%)
  Non Refund: cancel=3631/3650 (99.48%)
  Refundable: cancel=11/40 (27.50%)
  Chi2=6812.12, p=0.000e+00, Cramér's V=0.4765
  Non Refund breakdown by market_segment: {'Groups': 0.6224657534246575, 'Offline TA/TO': 0.34794520547945207, 'Corporate': 0.02410958904109589}
  Non Refund breakdown by country PRT: 97.17808219178082

=== 2. lead_time x is_canceled ===
  0–7 ngày: n=4986, cancel=9.99%
  8–30 ngày: n=4738, cancel=28.28%
  31–90 ngày: n=7410, cancel=38.33%
  91–180 ngày: n=6709, cancel=45.30%
  181–365 ngày: n=5384, cancel=56.32%
  > 365 ngày: n=773, cancel=64.68%
  Point-biserial r=0.2892 (p=0.000e+00), Spearman rho=0.3157 (p=0.000e+00)
  Chi2=3015.22, p=0.000e+00, Cramér's V=0.3170
  Mean lead_time: canceled=143.27, not_canceled=79.92

=== 3. total_of_special_requests x is_canceled ===
  0 yêu cầu: n=17712, cancel=48.22%
  1 yêu cầu: n=8282, cancel=22.29%
  2 yêu cầu: n=3270, cancel=22.69%
  ≥ 3 yêu cầu: n=736, cancel=16.44%
  Point-biserial r=-0.2356 (p=0.000e+00), Spearman rho=-0.2595 (p=0.000e+00), Cramér's V=0.2665

=== 4. market_segment x is_canceled ===
  Groups: n=5016, cancel=60.09%
  Online TA: n=14246, cancel=37.76%
  Offline TA/TO: n=6081, cancel=34.71%
  Aviation: n=67, cancel=32.84%
  Corporate: n=1356, cancel=19.03%
  Direct: n=3066, cancel=14.42%
  Complementary: n=168, cancel=13.69%
  Chi2=2048.30, p=0.000e+00, Cramér's V=0.2613

=== 5. country x is_canceled ===
  Nội địa (PRT): n=12173, cancel=57.07%
  Quốc tế / Khác: n=17827, cancel=24.13%
  Chi2=3346.91, p=0.000e+00, Cramér's V=0.3340
  Top 6 countries:
    PRT: n=12173, cancel=57.07%, NonRefund=29.14%
    GBR: n=2998, cancel=21.51%, NonRefund=1.03%
    FRA: n=2639, cancel=18.72%, NonRefund=0.00%
    ESP: n=2168, cancel=25.88%, NonRefund=1.75%
    DEU: n=1820, cancel=18.19%, NonRefund=0.33%
    ITA: n=934, cancel=35.97%, NonRefund=0.00%
  Excluding Non Refund: PRT cancel=39.53% (n=8626), Non-PRT cancel=23.74% (n=17724)

=== 6. room_mismatch (reserved != assigned) x is_canceled [LEAKAGE] ===
  Giữ nguyên loại phòng: n=26255, cancel=41.97%
  Đổi loại phòng (assigned != reserved): n=3745, cancel=6.11%
  Chi2=1796.60, p=0.000e+00, Cramér's V=0.2447

=== 6b. required_car_parking_spaces x is_canceled ===
  parking>0=0: n=28153, cancel=39.96%
  parking>0=1: n=1847, cancel=0.00%
  Chi2=1179.03, p=2.199e-258, Cramér's V=0.1982

=== 7. hotel x is_canceled ===
  City Hotel: n=19894, cancel=42.45%
  Resort Hotel: n=10106, cancel=27.75%
  Chi2=617.62, p=2.465e-136, Cramér's V=0.1435


```

```python
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('mau_khach_san_30000.csv')

def kw_epsilon_sq(groups):
    h, p = stats.kruskal(*groups)
    n = sum(len(g) for g in groups)
    k = len(groups)
    eps2 = (h - k + 1) / (n - k)
    return h, p, eps2

# 8. season / arrival_month_num x adr (split by City Hotel and Resort Hotel)
print("=== 8. season & month x adr (split by hotel) ===")
for h_name in ['City Hotel', 'Resort Hotel']:
    sub = df[df['hotel'] == h_name]
    print(f"\n--- {h_name} (n={len(sub)}, overall mean ADR={sub['adr'].mean():.2f}, median={sub['adr'].median():.2f}) ---")
    season_order = ['Xuan', 'He', 'Thu', 'Dong']
    groups = [sub[sub['season'] == s]['adr'].values for s in season_order]
    H, p, eps2 = kw_epsilon_sq(groups)
    for s in season_order:
        s_sub = sub[sub['season'] == s]['adr']
        print(f"  Season {s}: n={len(s_sub)}, mean={s_sub.mean():.2f}, median={s_sub.median():.2f}")
    print(f"  Kruskal-Wallis (season): H={H:.2f}, p={p:.3e}, epsilon^2={eps2:.4f}")
    
    # By month
    m_stats = sub.groupby('arrival_month_num')['adr'].agg(['count', 'mean', 'median'])
    min_m = m_stats['mean'].idxmin()
    max_m = m_stats['mean'].idxmax()
    m_groups = [sub[sub['arrival_month_num'] == m]['adr'].values for m in range(1, 13)]
    Hm, pm, eps2m = kw_epsilon_sq(m_groups)
    print(f"  Month lowest: Tháng {min_m} (mean={m_stats.loc[min_m, 'mean']:.2f}, median={m_stats.loc[min_m, 'median']:.2f}, n={int(m_stats.loc[min_m, 'count'])})")
    print(f"  Month highest: Tháng {max_m} (mean={m_stats.loc[max_m, 'mean']:.2f}, median={m_stats.loc[max_m, 'median']:.2f}, n={int(m_stats.loc[max_m, 'count'])})")
    print(f"  Kruskal-Wallis (month): H={Hm:.2f}, p={pm:.3e}, epsilon^2={eps2m:.4f}")

# 9. total_guests (and has_children) x adr
print("\n=== 9. total_guests & children x adr ===")
r_g, p_g = stats.pearsonr(df['total_guests'], df['adr'])
rho_g, p_rho_g = stats.spearmanr(df['total_guests'], df['adr'])
print(f"  total_guests x adr: Pearson r={r_g:.4f} (p={p_g:.3e}), Spearman rho={rho_g:.4f} (p={p_rho_g:.3e})")
df['guest_group'] = df['total_guests'].apply(lambda x: str(x) if x < 4 else '≥ 4')
for grp in ['1', '2', '3', '≥ 4']:
    sub = df[df['guest_group'] == grp]['adr']
    print(f"  {grp} khách: n={len(sub)}, mean={sub.mean():.2f}, median={sub.median():.2f}")
g_groups = [df[df['guest_group'] == grp]['adr'].values for grp in ['1', '2', '3', '≥ 4']]
Hg, pg, eps2g = kw_epsilon_sq(g_groups)
print(f"  Kruskal-Wallis (guest_group): H={Hg:.2f}, p={pg:.3e}, epsilon^2={eps2g:.4f}")

# Children vs no children
df['has_children'] = (df['children'] > 0).astype(int)
r_ch, p_ch = stats.pointbiserialr(df['has_children'], df['adr'])
print(f"  Có trẻ em (n={df['has_children'].sum()}): mean ADR={df[df['has_children']==1]['adr'].mean():.2f}, median={df[df['has_children']==1]['adr'].median():.2f}")
print(f"  Không có trẻ em (n={(df['has_children']==0).sum()}): mean ADR={df[df['has_children']==0]['adr'].mean():.2f}, median={df[df['has_children']==0]['adr'].median():.2f}")
print(f"  Point-biserial r (has_children x adr)={r_ch:.4f} (p={p_ch:.3e})")

# 10. market_segment x adr
print("\n=== 10. market_segment x adr ===")
ms_stats = df.groupby('market_segment')['adr'].agg(['count', 'mean', 'median']).sort_values('mean', ascending=False)
for idx, row in ms_stats.iterrows():
    print(f"  {idx}: n={int(row['count'])}, mean={row['mean']:.2f}, median={row['median']:.2f}")
ms_groups = [df[df['market_segment'] == m]['adr'].values for m in ms_stats.index]
Hms, pms, eps2ms = kw_epsilon_sq(ms_groups)
print(f"  Kruskal-Wallis: H={Hms:.2f}, p={pms:.3e}, epsilon^2={eps2ms:.4f}")

# Check hotel x adr
print("\n=== hotel x adr ===")
for h_name in ['City Hotel', 'Resort Hotel']:
    sub = df[df['hotel'] == h_name]['adr']
    print(f"  {h_name}: n={len(sub)}, mean={sub.mean():.2f}, median={sub.median():.2f}")
u_stat, p_u = stats.mannwhitneyu(df[df['hotel']=='City Hotel']['adr'], df[df['hotel']=='Resort Hotel']['adr'])
print(f"  Mann-Whitney U={u_stat:.1f}, p={p_u:.3e}")

# Check booking_changes x is_canceled (leakage)
print("\n=== booking_changes x is_canceled ===")
r_bc, p_bc = stats.pointbiserialr(df['is_canceled'], df['booking_changes'])
rho_bc, p_rho_bc = stats.spearmanr(df['booking_changes'], df['is_canceled'])
print(f"  booking_changes=0: n={(df['booking_changes']==0).sum()}, cancel={df[df['booking_changes']==0]['is_canceled'].mean()*100:.2f}%")
print(f"  booking_changes>=1: n={(df['booking_changes']>=1).sum()}, cancel={df[df['booking_changes']>=1]['is_canceled'].mean()*100:.2f}%")
print(f"  Point-biserial r={r_bc:.4f} (p={p_bc:.3e}), Spearman rho={rho_bc:.4f} (p={p_rho_bc:.3e})")

# Check adr x is_canceled
print("\n=== adr x is_canceled ===")
r_adr_c, p_adr_c = stats.pointbiserialr(df['is_canceled'], df['adr'])
rho_adr_c, p_rho_adr_c = stats.spearmanr(df['adr'], df['is_canceled'])
print(f"  adr x is_canceled: r={r_adr_c:.4f} (p={p_adr_c:.3e}), rho={rho_adr_c:.4f} (p={p_rho_adr_c:.3e})")
print(f"  Mean ADR: canceled={df[df['is_canceled']==1]['adr'].mean():.2f}, not_canceled={df[df['is_canceled']==0]['adr'].mean():.2f}")

# Check correlation matrix of numeric variables for heatmap
num_cols = ['is_canceled', 'lead_time', 'adr', 'total_nights', 'total_guests', 
            'total_of_special_requests', 'booking_changes', 'previous_cancellations', 
            'required_car_parking_spaces', 'is_repeated_guest', 'revenue_est']
print("\n=== Top correlations (Spearman) ===")
corr_sp = df[num_cols].corr(method='spearman')
print(corr_sp[['is_canceled', 'adr']].round(3))


```

```text
=== 8. season & month x adr (split by hotel) ===

--- City Hotel (n=19894, overall mean ADR=105.63, median=100.00) ---
  Season Xuan: n=5466, mean=109.73, median=104.00
  Season He: n=6292, mean=115.11, median=112.50
  Season Thu: n=4919, mean=101.53, median=96.60
  Season Dong: n=3217, mean=86.37, median=80.00
  Kruskal-Wallis (season): H=1704.43, p=0.000e+00, epsilon^2=0.0855
  Month lowest: Tháng 1 (mean=84.09, median=80.00, n=936)
  Month highest: Tháng 5 (mean=121.24, median=120.00, n=2034)
  Kruskal-Wallis (month): H=2809.12, p=0.000e+00, epsilon^2=0.1407

--- Resort Hotel (n=10106, overall mean ADR=94.89, median=76.00) ---
  Season Xuan: n=2620, mean=71.56, median=67.50
  Season He: n=3144, mean=156.38, median=154.00
  Season Thu: n=2333, mean=69.81, median=63.00
  Season Dong: n=2009, mean=58.24, median=50.00
  Kruskal-Wallis (season): H=4619.28, p=0.000e+00, epsilon^2=0.4570
  Month lowest: Tháng 11 (mean=48.87, median=46.00, n=611)
  Month highest: Tháng 8 (mean=185.43, median=186.00, n=1233)
  Kruskal-Wallis (month): H=5602.32, p=0.000e+00, epsilon^2=0.5539

=== 9. total_guests & children x adr ===
  total_guests x adr: Pearson r=0.3763 (p=0.000e+00), Spearman rho=0.3539 (p=0.000e+00)
  1 khách: n=5709, mean=82.23, median=79.00
  2 khách: n=20610, mean=97.99, median=92.00
  3 khách: n=2651, mean=143.04, median=140.43
  ≥ 4 khách: n=1030, mean=186.47, median=186.30
  Kruskal-Wallis (guest_group): H=4620.69, p=0.000e+00, epsilon^2=0.1539
  Có trẻ em (n=2179): mean ADR=157.75, median=152.10
  Không có trẻ em (n=27821): mean ADR=97.64, median=91.00
  Point-biserial r (has_children x adr)=0.3262 (p=0.000e+00)

=== 10. market_segment x adr ===
  Online TA: n=14246, mean=117.03, median=109.80
  Direct: n=3066, mean=116.02, median=107.37
  Aviation: n=67, mean=101.68, median=95.00
  Offline TA/TO: n=6081, mean=88.04, median=87.00
  Groups: n=5016, mean=79.68, median=70.00
  Corporate: n=1356, mean=69.82, median=65.00
  Complementary: n=168, mean=4.99, median=0.00
  Kruskal-Wallis: H=5018.13, p=0.000e+00, epsilon^2=0.1671

=== hotel x adr ===
  City Hotel: n=19894, mean=105.63, median=100.00
  Resort Hotel: n=10106, mean=94.89, median=76.00
  Mann-Whitney U=126954484.0, p=3.300e-304

=== booking_changes x is_canceled ===
  booking_changes=0: n=25497, cancel=41.39%
  booking_changes>=1: n=4503, cancel=15.46%
  Point-biserial r=-0.1494 (p=3.283e-149), Spearman rho=-0.1892 (p=7.172e-240)

=== adr x is_canceled ===
  adr x is_canceled: r=0.0562 (p=1.850e-22), rho=0.0605 (p=8.951e-26)
  Mean ADR: canceled=105.48, not_canceled=99.93

=== Top correlations (Spearman) ===
                             is_canceled    adr
is_canceled                        1.000  0.061
lead_time                          0.316  0.014
adr                                0.061  1.000
total_nights                       0.038  0.113
total_guests                       0.047  0.354
total_of_special_requests         -0.260  0.188
booking_changes                   -0.189  0.004
previous_cancellations             0.267 -0.147
required_car_parking_spaces       -0.198  0.030
is_repeated_guest                 -0.083 -0.147
revenue_est                        0.062  0.597


```

```python
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('mau_khach_san_30000.csv')

def cramers_v(ct):
    chi2, p, dof, ex = stats.chi2_contingency(ct)
    n = ct.sum().sum()
    min_dim = min(ct.shape) - 1
    v = np.sqrt(chi2 / (n * min_dim)) if min_dim > 0 else 0
    return chi2, p, dof, v

# Check previous_cancellations x is_canceled
print("=== previous_cancellations x is_canceled ===")
df['has_prev_cancel'] = (df['previous_cancellations'] > 0).astype(int)
ct_pc = pd.crosstab(df['has_prev_cancel'], df['is_canceled'])
chi2_pc, p_pc, dof_pc, v_pc = cramers_v(ct_pc)
r_pc, p_r_pc = stats.pointbiserialr(df['is_canceled'], df['previous_cancellations'])
rho_pc, p_rho_pc = stats.spearmanr(df['previous_cancellations'], df['is_canceled'])
for idx, row in ct_pc.iterrows():
    tot = row.sum()
    print(f"  has_prev_cancel={idx}: n={tot}, cancel={row[1]/tot*100:.2f}%")
print(f"  Chi2={chi2_pc:.2f}, p={p_pc:.3e}, Cramér's V={v_pc:.4f}")
print(f"  Point-biserial r={r_pc:.4f} (p={p_r_pc:.3e}), Spearman rho={rho_pc:.4f} (p={p_rho_pc:.3e})")
# Confounder check: previous_cancellations > 0 and Non Refund / PRT
pc_pos = df[df['previous_cancellations'] > 0]
print(f"  Among prev_cancel > 0: PRT={(pc_pos['country']=='PRT').mean()*100:.2f}%, Non Refund={(pc_pos['deposit_type']=='Non Refund').mean()*100:.2f}%")
no_nr = df[df['deposit_type'] != 'Non Refund']
print(f"  Excluding Non Refund: prev_cancel>0 cancel={no_nr[no_nr['previous_cancellations']>0]['is_canceled'].mean()*100:.2f}% (n={len(no_nr[no_nr['previous_cancellations']>0])}) vs prev_cancel=0 cancel={no_nr[no_nr['previous_cancellations']==0]['is_canceled'].mean()*100:.2f}% (n={len(no_nr[no_nr['previous_cancellations']==0])})")

# Confounder check for Groups without Non Refund
print("\n=== Groups excluding Non Refund ===")
grp_no_nr = no_nr[no_nr['market_segment'] == 'Groups']
print(f"  Groups (No Deposit / Refundable): n={len(grp_no_nr)}, cancel={grp_no_nr['is_canceled'].mean()*100:.2f}%")

# Confounder check for lead_time excluding Non Refund
r_lt_nonr, p_lt_nonr = stats.spearmanr(no_nr['lead_time'], no_nr['is_canceled'])
print(f"  lead_time x is_canceled (excluding Non Refund, n={len(no_nr)}): Spearman rho={r_lt_nonr:.4f} (p={p_lt_nonr:.3e})")

# Confounder check for total_guests x adr by hotel
for h in ['City Hotel', 'Resort Hotel']:
    sub = df[df['hotel'] == h]
    rho_h, p_h = stats.spearmanr(sub['total_guests'], sub['adr'])
    print(f"  total_guests x adr in {h} (n={len(sub)}): Spearman rho={rho_h:.4f} (p={p_h:.3e})")

# --- CHART 1: Correlation Heatmap ---
num_cols = ['is_canceled', 'lead_time', 'adr', 'total_nights', 'total_guests',
            'total_of_special_requests', 'booking_changes', 'previous_cancellations',
            'required_car_parking_spaces', 'is_repeated_guest', 'revenue_est']
vn_labels = {
    'is_canceled': 'Hủy phòng',
    'lead_time': 'Thời gian đặt trước',
    'adr': 'Giá phòng (ADR)',
    'total_nights': 'Tổng số đêm',
    'total_guests': 'Tổng số khách',
    'total_of_special_requests': 'Yêu cầu đặc biệt',
    'booking_changes': 'Số lần sửa đặt',
    'previous_cancellations': 'Số lần hủy trước đó',
    'required_car_parking_spaces': 'Yêu cầu chỗ đỗ xe',
    'is_repeated_guest': 'Khách quay lại',
    'revenue_est': 'Doanh thu ước tính'
}
corr_mat = df[num_cols].corr(method='spearman')
corr_mat.index = [vn_labels[c] for c in corr_mat.index]
corr_mat.columns = [vn_labels[c] for c in corr_mat.columns]

fig, ax = plt.subplots(figsize=(10.5, 8.5))
mask = np.triu(np.ones_like(corr_mat, dtype=bool), k=1)
sns.heatmap(corr_mat, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r', center=0,
            vmin=-0.6, vmax=0.8, linewidths=0.5, square=True, ax=ax,
            cbar_kws={'label': 'Hệ số tương quan Spearman (ρ)'})
ax.set_title('Biểu đồ 1: Ma trận tương quan Spearman giữa các biến số chính (n = 30.000)', fontsize=13, fontweight='bold', pad=14)
plt.xticks(rotation=35, ha='right', fontsize=9.5)
plt.yticks(rotation=0, fontsize=9.5)
plt.tight_layout()
plt.savefig('chart1_heatmap_correl.png', dpi=150)
plt.close()

# --- CHART 2: Cancellation rate by lead_time and market_segment ---
bins = [-1, 7, 30, 90, 180, 365, 1000]
labels_lt = ['0–7\nngày', '8–30\nngày', '31–90\nngày', '91–180\nngày', '181–365\nngày', '> 365\nngày']
df['lead_time_group'] = pd.cut(df['lead_time'], bins=bins, labels=labels_lt)
lt_summary = df.groupby('lead_time_group', observed=False)['is_canceled'].agg(['count', 'mean'])

ms_summary = df.groupby('market_segment')['is_canceled'].agg(['count', 'mean']).sort_values('mean', ascending=True)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

# Left: lead_time
bars1 = ax1.bar(lt_summary.index, lt_summary['mean']*100, color='#2b5c8f', edgecolor='white', width=0.65)
ax1.set_title('Tỷ lệ hủy phòng theo thời gian đặt trước (lead_time)\n(n = 30.000)', fontsize=11.5, fontweight='bold')
ax1.set_ylabel('Tỷ lệ hủy (%)', fontsize=10.5)
ax1.set_ylim(0, 78)
ax1.grid(axis='y', linestyle='--', alpha=0.4)
for bar, (idx, row) in zip(bars1, lt_summary.iterrows()):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
             f"{row['mean']*100:.1f}%\n(n={int(row['count']):,})", ha='center', va='bottom', fontsize=8.5)

# Right: market_segment
colors_ms = ['#7fa8d1' if m < 0.35 else '#d95f02' if m > 0.5 else '#2b5c8f' for m in ms_summary['mean']]
bars2 = ax2.barh(ms_summary.index, ms_summary['mean']*100, color=colors_ms, edgecolor='white', height=0.65)
ax2.set_title('Tỷ lệ hủy phòng theo phân khúc thị trường (market_segment)\n(n = 30.000)', fontsize=11.5, fontweight='bold')
ax2.set_xlabel('Tỷ lệ hủy (%)', fontsize=10.5)
ax2.set_xlim(0, 76)
ax2.grid(axis='x', linestyle='--', alpha=0.4)
for bar, (idx, row) in zip(bars2, ms_summary.iterrows()):
    ax2.text(bar.get_width() + 1.0, bar.get_y() + bar.get_height()/2,
             f"{row['mean']*100:.1f}% (n={int(row['count']):,})", ha='left', va='center', fontsize=9)

plt.suptitle('Biểu đồ 2: Tỷ lệ hủy phòng theo thời gian đặt trước và phân khúc thị trường (n = 30.000)', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('chart2_cancel_leadtime_segment.png', dpi=150, bbox_inches='tight')
plt.close()

# --- CHART 3: Cancellation rate by deposit_type, special_requests, and room_changed (leakage) ---
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# 3a: deposit_type
dep_sum = df.groupby('deposit_type')['is_canceled'].agg(['count', 'mean']).reindex(['No Deposit', 'Refundable', 'Non Refund'])
b3a = axes[0].bar(dep_sum.index, dep_sum['mean']*100, color=['#2b5c8f', '#6baed6', '#cb181d'], width=0.55)
axes[0].set_title('Theo loại đặt cọc\n(deposit_type)', fontsize=11, fontweight='bold')
axes[0].set_ylabel('Tỷ lệ hủy (%)', fontsize=10)
axes[0].set_ylim(0, 115)
axes[0].grid(axis='y', linestyle='--', alpha=0.4)
for bar, (idx, row) in zip(b3a, dep_sum.iterrows()):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                 f"{row['mean']*100:.1f}%\n(n={int(row['count']):,})", ha='center', va='bottom', fontsize=9)

# 3b: special_requests
df['sr_group'] = df['total_of_special_requests'].apply(lambda x: str(x) if x < 3 else '≥ 3')
sr_sum = df.groupby('sr_group')['is_canceled'].agg(['count', 'mean']).reindex(['0', '1', '2', '≥ 3'])
b3b = axes[1].bar(sr_sum.index, sr_sum['mean']*100, color='#3182bd', width=0.55)
axes[1].set_title('Theo số yêu cầu đặc biệt\n(total_of_special_requests)', fontsize=11, fontweight='bold')
axes[1].set_xlabel('Số yêu cầu đặc biệt', fontsize=10)
axes[1].set_ylim(0, 62)
axes[1].grid(axis='y', linestyle='--', alpha=0.4)
for bar, (idx, row) in zip(b3b, sr_sum.iterrows()):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
                 f"{row['mean']*100:.1f}%\n(n={int(row['count']):,})", ha='center', va='bottom', fontsize=9)

# 3c: room_changed (data leakage)
df['room_changed_lbl'] = np.where(df['reserved_room_type'] != df['assigned_room_type'], 'Đổi loại phòng\n(rò rỉ sau đặt)', 'Giữ nguyên\nloại phòng')
rc_sum = df.groupby('room_changed_lbl')['is_canceled'].agg(['count', 'mean']).reindex(['Giữ nguyên\nloại phòng', 'Đổi loại phòng\n(rò rỉ sau đặt)'])
b3c = axes[2].bar(rc_sum.index, rc_sum['mean']*100, color=['#756bb1', '#bdbdbd'], width=0.5)
axes[2].set_title('Theo thay đổi loại phòng được giao\n(Cảnh báo rò rỉ dữ liệu)', fontsize=11, fontweight='bold')
axes[2].set_ylim(0, 55)
axes[2].grid(axis='y', linestyle='--', alpha=0.4)
for bar, (idx, row) in zip(b3c, rc_sum.iterrows()):
    axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5,
                 f"{row['mean']*100:.1f}%\n(n={int(row['count']):,})", ha='center', va='bottom', fontsize=9)

plt.suptitle('Biểu đồ 3: Tỷ lệ hủy phòng theo đặt cọc, yêu cầu đặc biệt và biến rò rỉ loại phòng (n = 30.000)', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('chart3_cancel_deposit_sr_leakage.png', dpi=150, bbox_inches='tight')
plt.close()

# --- CHART 4: ADR by Month (City vs Resort Hotel) & ADR by total_guests ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.5, 5.5))

# Left: Monthly ADR split by hotel
city_m = df[df['hotel'] == 'City Hotel'].groupby('arrival_month_num')['adr'].mean()
resort_m = df[df['hotel'] == 'Resort Hotel'].groupby('arrival_month_num')['adr'].mean()
n_city = (df['hotel'] == 'City Hotel').sum()
n_resort = (df['hotel'] == 'Resort Hotel').sum()

months = range(1, 13)
ax1.plot(months, city_m.values, marker='o', linewidth=2.5, color='#1f77b4', label=f'City Hotel (Lisbon, n = {n_city:,})')
ax1.plot(months, resort_m.values, marker='s', linewidth=2.5, color='#ff7f0e', label=f'Resort Hotel (Algarve, n = {n_resort:,})')
ax1.set_title('Giá phòng trung bình (ADR) theo tháng\n(Tách riêng City Hotel & Resort Hotel)', fontsize=11.5, fontweight='bold')
ax1.set_xlabel('Tháng đến (arrival_month_num)', fontsize=10.5)
ax1.set_ylabel('ADR trung bình (EUR/đêm)', fontsize=10.5)
ax1.set_xticks(months)
ax1.set_xticklabels([f'T{m}' for m in months])
ax1.set_ylim(30, 210)
ax1.grid(True, linestyle='--', alpha=0.4)
ax1.legend(loc='upper left', frameon=True)
# Annotate peaks and troughs
ax1.annotate(f'Đỉnh Resort: {resort_m[8]:.1f}€', xy=(8, resort_m[8]), xytext=(8.5, 195),
             arrowprops=dict(arrowstyle='->', color='#ff7f0e'), fontsize=9, fontweight='bold', color='#d95f02')
ax1.annotate(f'Đỉnh City: {city_m[5]:.1f}€', xy=(5, city_m[5]), xytext=(2.2, 140),
             arrowprops=dict(arrowstyle='->', color='#1f77b4'), fontsize=9, fontweight='bold', color='#1f77b4')

# Right: ADR by total_guests
df['guest_group'] = df['total_guests'].apply(lambda x: f'{x} khách' if x < 4 else '≥ 4 khách')
g_order = ['1 khách', '2 khách', '3 khách', '≥ 4 khách']
g_sum = df.groupby('guest_group')['adr'].agg(['count', 'mean', 'median']).reindex(g_order)
x_pos = np.arange(len(g_order))
bars4 = ax2.bar(x_pos, g_sum['mean'], color='#2ca02c', alpha=0.85, width=0.55, label='Trung bình (Mean)')
ax2.plot(x_pos, g_sum['median'], marker='D', color='#00441b', linewidth=2, linestyle='--', label='Trung vị (Median)')
ax2.set_title('Giá phòng (ADR) theo tổng số khách trong lượt đặt\n(n = 30.000)', fontsize=11.5, fontweight='bold')
ax2.set_xticks(x_pos)
ax2.set_xticklabels(g_order)
ax2.set_ylabel('ADR (EUR/đêm)', fontsize=10.5)
ax2.set_ylim(0, 220)
ax2.grid(axis='y', linestyle='--', alpha=0.4)
ax2.legend(loc='upper left')
for bar, (idx, row) in zip(bars4, g_sum.iterrows()):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 4,
             f"{row['mean']:.1f}€\n(n={int(row['count']):,})", ha='center', va='bottom', fontsize=9)

plt.suptitle('Biểu đồ 4: Biến động giá phòng (ADR) theo mùa vụ từng khách sạn và quy mô khách (n = 30.000)', fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('chart4_adr_season_guests.png', dpi=150, bbox_inches='tight')
plt.close()

print("All 4 charts saved successfully!")


```

```text
=== previous_cancellations x is_canceled ===
  has_prev_cancel=0: n=28403, cancel=34.42%
  has_prev_cancel=1: n=1597, cancel=92.17%
  Chi2=2149.14, p=0.000e+00, Cramér's V=0.2677
  Point-biserial r=0.1087 (p=1.797e-79), Spearman rho=0.2672 (p=0.000e+00)
  Among prev_cancel > 0: PRT=94.93%, Non Refund=57.42%
  Excluding Non Refund: prev_cancel>0 cancel=81.62% (n=680) vs prev_cancel=0 cancel=27.51% (n=25670)

=== Groups excluding Non Refund ===
  Groups (No Deposit / Refundable): n=2744, cancel=27.51%
  lead_time x is_canceled (excluding Non Refund, n=26350): Spearman rho=0.2022 (p=3.212e-241)
  total_guests x adr in City Hotel (n=19894): Spearman rho=0.3186 (p=0.000e+00)
  total_guests x adr in Resort Hotel (n=10106): Spearman rho=0.4699 (p=0.000e+00)
All 4 charts saved successfully!


```

Trong mẫu dữ liệu gồm $n = 30.000$ lượt đặt phòng tại hai khách sạn ở Bồ Đào Nha (City Hotel: $n = 19.894$; Resort Hotel: $n = 10.106$), tỷ lệ hủy chung là 37,50% ($11.249 / 30.000$) và giá phòng trung bình (ADR) đạt 102,01 EUR/đêm (trung vị 95,00 EUR, độ lệch chuẩn 47,82 EUR). Ma trận tương quan Spearman dưới đây phác họa bức tranh tổng quan các biến số trước khi đi sâu vào 10 mối liên hệ nổi bật nhất xoay quanh việc hủy phòng (`is_canceled`) và giá phòng (`adr`).

*(Các nhận định mang tính suy luận được **in đậm** để phân biệt với số liệu tính trực tiếp từ file.)*

---

## I. Các mối liên hệ với việc hủy phòng (`is_canceled`)

### 1. `deposit_type` × `is_canceled` (Cảnh báo đặc điểm thu thập dữ liệu)

* **Phép tính / kiểm định:** Tỷ lệ hủy theo nhóm, bảng chéo + kiểm định Chi-square + Cramér's V.
* **Số liệu cụ thể ($n = 30.000$):** `No Deposit` hủy 28,91% ($7.607/26.310$); `Refundable` hủy 27,50% ($11/40$); `Non Refund` hủy tới 99,48% ($3.631/3.650$). $\chi^2 = 6.812,12$, $p < 10^{-300}$, Cramér's $V = 0,4765$ (liên hệ mạnh nhất trong bộ dữ liệu).
* **Suy luận:** **Kết quả nhóm đặt cọc không hoàn lại (`Non Refund`) bị hủy gần như 100% đi ngược lại logic thông thường, nên rất có thể phản ánh đặc điểm vận hành hoặc quy trình ghi nhận của hệ thống quản lý khách sạn (PMS) — chẳng hạn các lô phòng đặt đoàn bị giữ chỗ theo hợp đồng không hoàn cọc nhưng không hoàn tất thanh toán hoặc bị hủy đồng loạt trên hệ thống.** Trong dữ liệu, 62,25% lượt `Non Refund` thuộc phân khúc `Groups`, 34,79% thuộc `Offline TA/TO`, và 97,18% là khách `PRT`.
* **Mức độ chắc chắn:** Cao về liên hệ thống kê trong dữ liệu ($V = 0,4765$, $n$ lớn), nhưng **thấp về bản chất hành vi khách hàng / nhân quả** do nghi ngờ mạnh về cơ chế ghi nhận dữ liệu.
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả — **chính sách `Non Refund` không "gây ra" việc khách muốn hủy phòng**. Biến gây nhiễu trực tiếp là `market_segment` (`Groups`, `Offline TA/TO`), `country` (`PRT`) và quy trình nhập liệu của đại lý/khách sạn.

### 2. `lead_time` × `is_canceled`

* **Phép tính / kiểm định:** Chia 6 nhóm ranh giới rõ ràng (`0–7`, `8–30`, `31–90`, `91–180`, `181–365`, `> 365` ngày) + tỷ lệ hủy theo nhóm + Chi-square + Cramér's V + tương quan point-biserial ($r$) và Spearman ($\rho$).
* **Số liệu cụ thể ($n = 30.000$):** Tỷ lệ hủy tăng đơn điệu theo thời gian đặt trước:
* `0–7 ngày` ($n = 4.986$): 9,99%
* `8–30 ngày` ($n = 4.738$): 28,28%
* `31–90 ngày` ($n = 7.410$): 38,33%
* `91–180 ngày` ($n = 6.709$): 45,30%
* `181–365 ngày` ($n = 5.384$): 56,32%
* `> 365 ngày` ($n = 773$): 64,68%
* Trung bình `lead_time` nhóm hủy là 143,27 ngày so với 79,92 ngày ở nhóm không hủy. $r = 0,2892$, $\rho = 0,3157$, $\chi^2 = 3.015,22$, Cramér's $V = 0,3170$, tất cả $p < 10^{-300}$. Ngay cả khi loại nhóm `Non Refund` ($n = 26.350$), tương quan vẫn giữ vững với $\rho = 0,2022$ ($p = 3,21 \times 10^{-241}$).


* **Suy luận:** **Đặt phòng càng sớm trước ngày đến thì rủi ro hủy càng cao, nhiều khả năng vì lịch trình ở tương lai xa dễ phát sinh biến cố và khách có nhiều thời gian so sánh, tìm lựa chọn thay thế tốt hơn.**
* **Mức độ chắc chắn:** Cao về mối liên hệ (xu hướng đơn điệu rõ rệt ở cả 6 nhóm và vẫn bền vững sau khi loại `Non Refund`); vừa về cơ chế hành vi.
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả. Biến gây nhiễu gồm `market_segment` (đoàn du lịch thường đặt sớm), `deposit_type` (`Non Refund` tập trung ở `lead_time` dài) và `season` (mùa cao điểm thường được đặt trước nhiều tháng).

### 3. `country` (Nội địa `PRT` vs Quốc tế) × `is_canceled`

* **Phép tính / kiểm định:** Tỷ lệ hủy theo nhóm `PRT` so với các quốc gia khác, kiểm định Chi-square + Cramér's V; kiểm tra thêm top 6 quốc gia và kiểm soát biến `deposit_type`.
* **Số liệu cụ thể ($n = 30.000$):** Khách nội địa `PRT` ($n = 12.173$) hủy 57,07%, cao hơn gấp đôi nhóm quốc tế/khác ($n = 17.827$) chỉ hủy 24,13% ($\chi^2 = 3.346,91$, $p < 10^{-300}$, Cramér's $V = 0,3340$). Trong top 6 quốc gia: `PRT` 57,07% ($n=12.173$), `ITA` 35,97% ($n=934$), `ESP` 25,88% ($n=2.168$), `GBR` 21,51% ($n=2.998$), `FRA` 18,72% ($n=2.639$), `DEU` 18,19% ($n=1.820$). Khi loại `Non Refund`, tỷ lệ hủy của `PRT` giảm mạnh xuống 39,53% ($n = 8.626$) nhưng vẫn cao hơn rõ rệt so với nhóm còn lại là 23,74% ($n = 17.724$).
* **Suy luận:** **Khách nội địa dễ hủy phòng hơn khách quốc tế, một phần lớn do tập trung dày đặc các lượt đặt `Non Refund` (29,14% lượt đặt của `PRT` là `Non Refund`, so với dưới 2% ở các nước châu Âu khác), phần còn lại có thể vì khách nội địa không bị ràng buộc bởi vé máy bay hay lịch trình di chuyển xuyên biên giới nên chi phí cơ hội khi hủy thấp hơn.**
* **Mức độ chắc chắn:** Cao về liên hệ trong mẫu; vừa về giải thích hành vi do chịu tác động mạnh của yếu tố đặt cọc và kênh đặt.
* **Lưu ý nhiễu & nhân quả:** Quốc tịch không trực tiếp tạo ra hành vi hủy. Các biến gây nhiễu chính là `deposit_type`, `market_segment` và `agent` (các đại lý địa phương ở Bồ Đào Nha có thể gán mã `PRT` cho cả lô phòng trung gian).

### 4. `total_of_special_requests` × `is_canceled`

* **Phép tính / kiểm định:** Chia 4 nhóm (`0`, `1`, `2`, `≥ 3` yêu cầu) + tỷ lệ hủy + Chi-square + Cramér's V + tương quan point-biserial ($r$) và Spearman ($\rho$).
* **Số liệu cụ thể ($n = 30.000$):**
* `0 yêu cầu` ($n = 17.712$): 48,22%
* `1 yêu cầu` ($n = 8.282$): 22,29%
* `2 yêu cầu` ($n = 3.270$): 22,69%
* `≥ 3 yêu cầu` ($n = 736$): 16,44%
* $r = -0,2356$, $\rho = -0,2595$, Cramér's $V = 0,2665$, tất cả $p < 10^{-300}$.


* **Suy luận:** **Khách đã bỏ công đưa ra yêu cầu đặc biệt (tầng cao, giường phụ, nhận phòng sớm…) thường có mức độ cam kết thực tế với chuyến đi cao hơn hẳn nhóm không có yêu cầu nào, từ đó ít hủy phòng hơn.**
* **Mức độ chắc chắn:** Cao về liên hệ (chênh lệch hơn 25 điểm phần trăm giữa nhóm 0 yêu cầu và ≥ 1 yêu cầu); vừa về nhân quả.
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả — **bản thân việc khách sạn nhận thêm yêu cầu đặc biệt không làm giảm tỷ lệ hủy, mà đây là dấu hiệu phản ánh ý định ở thật sự của khách**. Biến gây nhiễu: `market_segment` (kênh `Online TA` thường ghi nhận yêu cầu đặc biệt tốt hơn `Groups`/`Offline TA/TO`) và `deposit_type`.

### 5. `market_segment` × `is_canceled`

* **Phép tính / kiểm định:** Tỷ lệ hủy theo 7 phân khúc thị trường + bảng chéo + Chi-square + Cramér's V.
* **Số liệu cụ thể ($n = 30.000$):** `Groups` hủy cao nhất 60,09% ($n=5.016$), tiếp theo là `Online TA` 37,76% ($n=14.246$), `Offline TA/TO` 34,71% ($n=6.081$), `Aviation` 32,84% ($n=67$), `Corporate` 19,03% ($n=1.356$), `Direct` 14,42% ($n=3.066$) và `Complementary` 13,69% ($n=168$). $\chi^2 = 2.048,30$, $p < 10^{-300}$, Cramér's $V = 0,2613$. Tuy nhiên, nếu loại bỏ `Non Refund`, tỷ lệ hủy của `Groups` giảm mạnh xuống còn 27,51% ($n = 2.744$).
* **Suy luận:** **Phân khúc đặt trực tiếp (`Direct`) và khách doanh nghiệp (`Corporate`) có độ ổn định kế hoạch cao hơn hẳn so với khách đặt qua đại lý trực tuyến (`Online TA` — nơi thường cho hủy miễn phí) và đặc biệt là đặt đoàn (`Groups` — nơi tỷ lệ hủy bị đẩy vọt lên do các lô phòng `Non Refund`).**
* **Mức độ chắc chắn:** Cao về sự khác biệt giữa các phân khúc; vừa về nguyên nhân trực tiếp vì phân khúc gắn chặt với chính sách đặt cọc.
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả. Biến gây nhiễu quan trọng nhất là `deposit_type` (làm thay đổi hoàn toàn bức tranh của nhóm `Groups`), `lead_time` và `hotel`.

### 6. `previous_cancellations` × `is_canceled`

* **Phép tính / kiểm định:** Chia 2 nhóm (`0 lần` vs `≥ 1 lần` hủy trước đó) + Chi-square + Cramér's V + tương quan Spearman ($\rho$) và point-biserial ($r$) trên biến gốc.
* **Số liệu cụ thể ($n = 30.000$):** Nhóm chưa từng hủy trước đó (`0 lần`, $n = 28.403$) có tỷ lệ hủy 34,42%, trong khi nhóm đã từng hủy (`≥ 1 lần`, $n = 1.597$) có tỷ lệ hủy vọt lên 92,17% ($\chi^2 = 2.149,14$, $p < 10^{-300}$, Cramér's $V = 0,2677$; biến gốc có $\rho = 0,2672$, $r = 0,1087$, $p = 1,80 \times 10^{-79}$). Trong nhóm từng hủy trước đó, 57,42% thuộc `Non Refund` và 94,93% là `PRT`; nhưng ngay cả khi loại `Non Refund`, nhóm này vẫn hủy tới 81,62% ($n = 680$) so với 27,51% ($n = 25.670$) ở nhóm chưa từng hủy.
* **Suy luận:** **Lịch sử từng hủy phòng là một chỉ báo rất mạnh cho hành vi hủy lặp lại ở các lượt đặt sau, có thể xuất phát từ thói quen giữ phòng trước của một số khách hàng hoặc các tài khoản đại lý thường xuyên đặt rồi hủy.**
* **Mức độ chắc chắn:** Cao về liên hệ (hiệu ứng vẫn rất lớn sau khi loại `Non Refund`); vừa về khả năng khái quát hóa do cỡ mẫu nhóm từng hủy chỉ chiếm 5,32% dữ liệu và tập trung chủ yếu ở `PRT`.
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả. Biến gây nhiễu: `country` (`PRT`), `deposit_type` (`Non Refund`) và `agent` (cùng một đại lý hoặc khách đoàn đặt nhiều lượt nối tiếp nhau).

### 7. Đổi loại phòng (`reserved_room_type ≠ assigned_room_type`) × `is_canceled` (Cảnh báo rò rỉ dữ liệu)

* **Phép tính / kiểm định:** Tạo biến nhị phân `room_changed` (1 nếu `assigned_room_type ≠ reserved_room_type`, 0 nếu giống nhau), tính tỷ lệ hủy + Chi-square + Cramér's V.
* **Số liệu cụ thể ($n = 30.000$):** Nhóm giữ nguyên loại phòng ($n = 26.255$) có tỷ lệ hủy 41,97%, trong khi nhóm bị/được đổi loại phòng ($n = 3.745$) chỉ hủy 6,11% ($\chi^2 = 1.796,60$, $p < 10^{-300}$, Cramér's $V = 0,2447$).
* **Cảnh báo rò rỉ dữ liệu (Data Leakage):** Theo mô tả dữ liệu, `assigned_room_type` được cập nhật cho đến tận lúc nhận phòng hoặc lúc hủy. **Việc nâng hạng hoặc đổi loại phòng thường chỉ diễn ra khi khách thực sự đến làm thủ tục nhận phòng (check-in), nên những lượt đã hủy từ trước hầu như không có cơ hội bị đổi phòng — tức kết quả "không hủy" mới là nguyên nhân dẫn đến "đổi phòng", chứ không phải ngược lại.** Tương tự, hai biến khác trong heatmap cũng mang dấu hiệu rò rỉ hoặc cập nhật hậu sự kiện là `required_car_parking_spaces > 0` (tỷ lệ hủy 0,00%, $n = 1.847$, $V = 0,1982$) và `booking_changes ≥ 1` (tỷ lệ hủy 15,46% so với 41,39% ở nhóm 0 lần sửa, $\rho = -0,1892$).
* **Mức độ chắc chắn:** Cao về liên hệ toán học trong bảng dữ liệu, nhưng **thấp (không hợp lệ)** để dùng dự báo trước thời điểm nhận phòng do rò rỉ thông tin từ tương lai.
* **Lưu ý nhiễu & nhân quả:** Đây là trường hợp **nhân quả ngược (reverse causality)** do thời điểm ghi nhận biến. Nếu đưa biến này vào mô hình dự báo hủy phòng sẽ gây rò rỉ mục tiêu nghiêm trọng.

---

## II. Các mối liên hệ với giá phòng (`adr`)

### 8. `arrival_month_num` & `season` × `adr` (Tách riêng City Hotel và Resort Hotel)

* **Phép tính / kiểm định:** Trung bình & trung vị `adr` theo mùa và theo 12 tháng tách riêng từng khách sạn + kiểm định Kruskal-Wallis ($H$) và độ mạnh hiệu ứng $\varepsilon^2$.
* **Số liệu cụ thể:**
* **Resort Hotel ở Algarve ($n = 10.106$, ADR trung bình 94,89 EUR, trung vị 76,00 EUR):** Biến động mùa vụ cực mạnh. Theo mùa: `He` đạt 156,38 EUR (trung vị 154,00, $n=3.144$) so với `Dong` chỉ 58,24 EUR (trung vị 50,00, $n=2.009$), `Xuan` 71,56 EUR ($n=2.620$), `Thu` 69,81 EUR ($n=2.333$); Kruskal-Wallis theo mùa $H = 4.619,28$, $p < 10^{-300}$, $\varepsilon^2 = 0,4570$. Theo tháng: thấp nhất tháng 11 (48,87 EUR, $n=611$) và đỉnh điểm tháng 8 (185,43 EUR, $n=1.233$ — gấp 3,79 lần tháng 11), $H = 5.602,32$, $p < 10^{-300}$, $\varepsilon^2 = 0,5539$.
* **City Hotel ở Lisbon ($n = 19.894$, ADR trung bình 105,63 EUR, trung vị 100,00 EUR):** Biến động theo mùa nhẹ hơn nhiều. Theo mùa: `He` 115,11 EUR ($n=6.292$), `Xuan` 109,73 EUR ($n=5.466$), `Thu` 101,53 EUR ($n=4.919$), `Dong` 86,37 EUR ($n=3.217$); $H = 1.704,43$, $p < 10^{-300}$, $\varepsilon^2 = 0,0855$. Theo tháng: thấp nhất tháng 1 (84,09 EUR, $n=936$) và cao nhất tháng 5 (121,24 EUR, $n=2.034$ — chỉ gấp 1,44 lần), $H = 2.809,12$, $p < 10^{-300}$, $\varepsilon^2 = 0,1407$.


* **Suy luận:** **Resort Hotel phụ thuộc nặng nề vào nhu cầu nghỉ dưỡng biển mùa hè (đặc biệt tháng 7–8) nên áp dụng biên độ giá động rất rộng, trong khi City Hotel đón nhu cầu công tác và du lịch đô thị trải đều quanh năm nên giá ổn định hơn và đạt đỉnh sớm vào mùa xuân (tháng 5).**
* **Mức độ chắc chắn:** Cao (mẫu lớn ở cả hai khách sạn, $\varepsilon^2$ tới 0,5539 ở Resort Hotel, tách biệt rõ cấu trúc mùa vụ).
* **Lưu ý nhiễu & nhân quả:** Thời điểm trong năm là biến đại diện cho cung–cầu thị trường chứ không tự quyết định giá. Biến gây nhiễu: `market_segment` (tỷ trọng khách công tác/đoàn thay đổi theo mùa), `total_guests` (gia đình có trẻ em đi nhiều vào mùa hè) và `reserved_room_type`.

### 9. `total_guests` (và yếu tố có trẻ em) × `adr`

* **Phép tính / kiểm định:** Tương quan Pearson ($r$) và Spearman ($\rho$) trên biến gốc; chia 4 nhóm (`1`, `2`, `3`, `≥ 4` khách) + Kruskal-Wallis ($H$, $\varepsilon^2$); kiểm tra thêm biến nhị phân có trẻ em (`children > 0`) bằng point-biserial $r$.
* **Số liệu cụ thể ($n = 30.000$):** `total_guests` tương quan dương rõ rệt với `adr`: $r = 0,3763$, $\rho = 0,3539$ ($p < 10^{-300}$). Theo nhóm quy mô khách:
* `1 khách` ($n = 5.709$): trung bình 82,23 EUR (trung vị 79,00)
* `2 khách` ($n = 20.610$): trung bình 97,99 EUR (trung vị 92,00)
* `3 khách` ($n = 2.651$): trung bình 143,04 EUR (trung vị 140,43)
* `≥ 4 khách` ($n = 1.030$): trung bình 186,47 EUR (trung vị 186,30)
* Kruskal-Wallis: $H = 4.620,69$, $p < 10^{-300}$, $\varepsilon^2 = 0,1539$. Khi tách theo khách sạn, tương quan mạnh hơn ở Resort Hotel ($\rho = 0,4699$, $n=10.106$) so với City Hotel ($\rho = 0,3186$, $n=19.894$). Riêng nhóm có trẻ em ($n = 2.179$) có ADR trung bình 157,75 EUR so với 97,64 EUR ở nhóm không có trẻ em ($n = 27.821$; $r = 0,3262$, $p < 10^{-300}$).


* **Suy luận:** **Lượt đặt càng nhiều người (đặc biệt là hộ gia đình có trẻ em) đòi hỏi hạng phòng lớn hơn, phụ thu người thứ 3–4 hoặc gói ăn kèm cao hơn, từ đó đẩy ADR mỗi đêm tăng mạnh.**
* **Mức độ chắc chắn:** Cao (xu hướng nhất quán ở cả trung bình, trung vị và khi tách riêng từng khách sạn).
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả hoàn toàn vì nhiều khách sạn định giá theo hạng phòng chứ không chỉ theo đầu người. Biến gây nhiễu: `reserved_room_type` (phòng gia đình/suite), `season` (nhóm gia đình đi nghỉ nhiều vào mùa hè giá cao) và `meal`.

### 10. `market_segment` × `adr`

* **Phép tính / kiểm định:** Trung bình & trung vị `adr` theo 7 phân khúc thị trường + kiểm định Kruskal-Wallis ($H$, $\varepsilon^2$).
* **Số liệu cụ thể ($n = 30.000$):**
* `Online TA` ($n = 14.246$): trung bình 117,03 EUR (trung vị 109,80)
* `Direct` ($n = 3.066$): trung bình 116,02 EUR (trung vị 107,37)
* `Aviation` ($n = 67$): trung bình 101,68 EUR (trung vị 95,00)
* `Offline TA/TO` ($n = 6.081$): trung bình 88,04 EUR (trung vị 87,00)
* `Groups` ($n = 5.016$): trung bình 79,68 EUR (trung vị 70,00)
* `Corporate` ($n = 1.356$): trung bình 69,82 EUR (trung vị 65,00)
* `Complementary` ($n = 168$): trung bình 4,99 EUR (trung vị 0,00)
* Kruskal-Wallis: $H = 5.018,13$, $p < 10^{-300}$, $\varepsilon^2 = 0,1671$.


* **Suy luận:** **Khách lẻ đặt qua `Online TA` và `Direct` chịu mức giá bán lẻ cao nhất, trong khi `Corporate`, `Groups` và `Offline TA/TO` được hưởng mức giá chiết khấu theo hợp đồng dài hạn hoặc số lượng lớn (còn `Complementary` là phòng miễn phí/đối ngoại nên giá tiệm cận 0).**
* **Mức độ chắc chắn:** Cao về sự phân tầng giá giữa các phân khúc ($H$ và $\varepsilon^2$ đều lớn, trung bình và trung vị đồng thuận).
* **Lưu ý nhiễu & nhân quả:** Tương quan không phải nhân quả thuần túy. Biến gây nhiễu: `season` (khách doanh nghiệp và đoàn thường lưu trú nhiều vào mùa thấp điểm hơn khách lẻ mùa hè), `total_guests` (khách `Corporate` thường đi 1 người), `hotel` và `meal`.

---

## III. Bảng tổng hợp 10 mối liên hệ

| stt | bien_1 | bien_2 | phep_tinh | so_lieu_chinh | p_value | do_manh | muc_chac_chan |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `deposit_type` | `is_canceled` | Tỷ lệ nhóm, Chi-square, Cramér's V | Non Refund: 99,48% ($n=3.650$) vs No Deposit: 28,91% ($n=26.310$), Refundable: 27,50% ($n=40$) | $< 10^{-300}$ | Cramér's $V = 0,4765$ | Cao về liên hệ; **Thấp** về hành vi (nghi đặc điểm thu thập PMS) |
| 2 | `lead_time` | `is_canceled` | Chia 6 nhóm, Chi-square, Cramér's V, $r$, $\rho$ | Hủy tăng từ 9,99% (0–7 ngày, $n=4.986$) lên 64,68% (>365 ngày, $n=773$); $n=30.000$ | $< 10^{-300}$ | $\rho = 0,3157$; $V = 0,3170$; $r = 0,2892$ | Cao về liên hệ; Vừa về nguyên nhân |
| 3 | `country` (`PRT` vs khác) | `is_canceled` | Tỷ lệ nhóm, Chi-square, Cramér's V | `PRT`: 57,07% ($n=12.173$) vs Quốc tế/khác: 24,13% ($n=17.827$); bỏ Non Refund: 39,53% vs 23,74% | $< 10^{-300}$ | Cramér's $V = 0,3340$ | Cao về liên hệ; Vừa về nguyên nhân (nhiễu Non Refund) |
| 4 | `total_of_special_requests` | `is_canceled` | Chia 4 nhóm, Chi-square, Cramér's V, $r$, $\rho$ | 0 yêu cầu: 48,22% ($n=17.712$) vs 1: 22,29% ($n=8.282$), 2: 22,69% ($n=3.270$), ≥3: 16,44% ($n=736$) | $< 10^{-300}$ | $\rho = -0,2595$; $V = 0,2665$; $r = -0,2356$ | Cao về liên hệ; Vừa về nguyên nhân |
| 5 | `market_segment` | `is_canceled` | Tỷ lệ 7 nhóm, Chi-square, Cramér's V | Groups: 60,09% ($n=5.016$), Online TA: 37,76% ($n=14.246$) vs Direct: 14,42% ($n=3.066$), Corporate: 19,03% ($n=1.356$) | $< 10^{-300}$ | Cramér's $V = 0,2613$ | Cao về liên hệ; Vừa về nguyên nhân (Groups nhiễu Non Refund) |
| 6 | `previous_cancellations` | `is_canceled` | Chia 2 nhóm (0 vs ≥1), Chi-square, Cramér's V, $\rho$ | Từng hủy (≥1): 92,17% ($n=1.597$) vs Chưa từng hủy (0): 34,42% ($n=28.403$); bỏ Non Refund: 81,62% vs 27,51% | $< 10^{-300}$ | Cramér's $V = 0,2677$; $\rho = 0,2672$ | Cao về liên hệ; Vừa về khái quát hóa (94,9% là PRT) |
| 7 | `room_changed` (`assigned ≠ reserved`) | `is_canceled` | Tỷ lệ nhóm, Chi-square, Cramér's V | Giữ nguyên phòng: 41,97% ($n=26.255$) vs Đổi loại phòng: 6,11% ($n=3.745$) | $< 10^{-300}$ | Cramér's $V = 0,2447$ | Cao về toán học; **Thấp / Không hợp lệ** dự báo (rò rỉ dữ liệu) |
| 8 | `arrival_month_num` & `season` (theo `hotel`) | `adr` | Mean/Median theo tháng & mùa, Kruskal-Wallis ($\varepsilon^2$) | **Resort** ($n=10.106$): T8 = 185,43€ vs T11 = 48,87€; **City** ($n=19.894$): T5 = 121,24€ vs T1 = 84,09€ | $< 10^{-300}$ | Resort: $\varepsilon^2 = 0,5539$ (tháng); City: $\varepsilon^2 = 0,1407$ (tháng) | Cao (mẫu lớn, tách biệt rõ 2 cấu trúc mùa vụ) |
| 9 | `total_guests` (và `children`) | `adr` | Pearson $r$, Spearman $\rho$, Kruskal-Wallis 4 nhóm | 1 khách: 82,23€ ($n=5.709$) → 2: 97,99€ → 3: 143,04€ → ≥4: 186,47€ ($n=1.030$); Có trẻ em: 157,75€ vs Không: 97,64€ | $< 10^{-300}$ | $r = 0,3763$; $\rho = 0,3539$; $\varepsilon^2 = 0,1539$ | Cao (nhất quán ở cả City và Resort Hotel) |
| 10 | `market_segment` | `adr` | Mean/Median 7 nhóm, Kruskal-Wallis ($\varepsilon^2$) | Online TA: 117,03€ ($n=14.246$), Direct: 116,02€ ($n=3.066$) vs Groups: 79,68€, Corporate: 69,82€, Complementary: 4,99€ | $< 10^{-300}$ | $\varepsilon^2 = 0,1671$ ($H = 5.018,13$) | Cao về phân tầng giá; Vừa về nguyên nhân (nhiễu mùa & số khách) |