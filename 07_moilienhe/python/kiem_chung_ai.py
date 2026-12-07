# -*- coding: utf-8 -*-
"""Kỹ năng 7 - Kiểm chứng từng mối liên hệ do Gemini và Julius AI đưa ra.

Số của AI được chép tay từ ketqua/tra_loi_{gemini,julius}_{khach_san,khao_sat}.md (bảng tổng hợp và phần diễn giải);
số kiểm chứng tính lại ở đây trên cùng file đã tải lên AI.
Đầu ra: ../ketqua/bang_moi_lien_he.csv
  cột: nguon, moi_lien_he, chi_so, so_gemini, so_julius, so_kiem_chung, gemini, julius
  (gemini/julius: "đúng" | "sai" | "không nêu"; so khớp sau khi làm tròn số kiểm chứng tới số chữ số AI ghi,
   cho phép lệch 1 đơn vị ở chữ số cuối; p-value từ hoán vị/Monte Carlo hoặc phương pháp khác: cho phép sai số ghi ở cột 6 của KHS)

Chạy: python 07_moilienhe\\python\\kiem_chung_ai.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import gammaln

GOC = Path(__file__).resolve().parent.parent
KQ = GOC / "ketqua"
RNG = np.random.default_rng(42)


def chi2_v(a, b, yates=True):
    bang = pd.crosstab(a, b)
    c, p, _, _ = stats.chi2_contingency(bang, correction=yates)
    return c, p, np.sqrt(c / (bang.to_numpy().sum() * (min(bang.shape) - 1)))


def ty_le(mask_nhom, y):
    return 100 * y[mask_nhom].mean(), int(mask_nhom.sum())


def _log_xs(bang):
    """log xác suất của bảng chéo khi cố định tổng hàng/cột (phân phối siêu bội nhiều chiều)."""
    t = np.asarray(bang)
    return (gammaln(t.sum(1) + 1).sum() + gammaln(t.sum(0) + 1).sum() - gammaln(t.sum() + 1)
            - gammaln(t + 1).sum())


def p_hoan_vi_chi2(a, b, lan=20000):
    """p-value kiểm định chính xác Fisher–Freeman–Halton, xấp xỉ Monte Carlo 20.000 hoán vị:
    tỷ lệ bảng hoán vị có xác suất ≤ xác suất bảng quan sát."""
    l0 = _log_xs(pd.crosstab(a, b))
    b = np.asarray(b)
    dem = sum(_log_xs(pd.crosstab(a, RNG.permutation(b))) <= l0 + 1e-9 for _ in range(lan))
    return (dem + 1) / (lan + 1)


def eps2(h, n, k):
    """epsilon² của Kruskal-Wallis, dạng hiệu chỉnh (H − k + 1)/(n − k)."""
    return (h - k + 1) / (n - k)


def khach_san():
    d = pd.read_csv(KQ / "mau_khach_san_30000.csv")
    y = d.is_canceled
    k = {}
    nr = d.deposit_type == "Non Refund"
    k["n hủy"] = int(y.sum())
    k["tỷ lệ hủy"] = 100 * y.mean()
    k["số lượt adr = 0"] = int((d.adr == 0).sum())
    # deposit_type
    for t in ["No Deposit", "Non Refund", "Refundable"]:
        k[f"dep hủy {t}"], k[f"dep n {t}"] = ty_le(d.deposit_type == t, y)
    k["dep chi2"], _, k["dep V"] = chi2_v(d.deposit_type, y)
    k["NR % Groups"] = 100 * (d[nr].market_segment == "Groups").mean()
    k["NR % Offline"] = 100 * (d[nr].market_segment == "Offline TA/TO").mean()
    k["NR % PRT"] = 100 * (d[nr].country == "PRT").mean()
    # lead_time
    nhom = pd.cut(d.lead_time, [-1, 7, 30, 90, 180, 365, 10**6])
    for khoang, ten in zip(nhom.cat.categories, ["0–7", "8–30", "31–90", "91–180", "181–365", ">365"]):
        k[f"lt hủy {ten}"], k[f"lt n {ten}"] = ty_le(nhom == khoang, y)
    k["lt chi2"], _, k["lt V"] = chi2_v(nhom, y)
    k["lt r"] = stats.pointbiserialr(y, d.lead_time)[0]
    k["lt rho"] = stats.spearmanr(y, d.lead_time)[0]
    k["lt rho bỏ NR"] = stats.spearmanr(y[~nr], d.lead_time[~nr])[0]
    k["lt TB hủy"], k["lt TB không hủy"] = d.lead_time[y == 1].mean(), d.lead_time[y == 0].mean()
    # country
    prt = d.country == "PRT"
    k["PRT hủy"], k["PRT n"] = ty_le(prt, y)
    k["ngoài PRT hủy"], k["ngoài PRT n"] = ty_le(~prt, y)
    k["PRT chi2"], _, k["PRT V"] = chi2_v(prt, y)
    k["PRT hủy bỏ NR"], k["PRT n bỏ NR"] = ty_le(prt & ~nr, y)
    k["ngoài PRT hủy bỏ NR"], k["ngoài PRT n bỏ NR"] = ty_le(~prt & ~nr, y)
    k["PRT % NR"] = 100 * nr[prt].mean()
    for c in ["ITA", "ESP", "GBR", "FRA", "DEU"]:
        k[f"hủy {c}"], k[f"n {c}"] = ty_le(d.country == c, y)
    # special requests
    sr = d.total_of_special_requests.clip(upper=3)
    for m in range(4):
        k[f"sr hủy {m}"], k[f"sr n {m}"] = ty_le(sr == m, y)
    _, _, k["sr V"] = chi2_v(sr, y)
    k["sr r"] = stats.pointbiserialr(y, d.total_of_special_requests)[0]
    k["sr rho"] = stats.spearmanr(y, d.total_of_special_requests)[0]
    # market_segment
    for s in ["Groups", "Online TA", "Offline TA/TO", "Aviation", "Corporate", "Direct", "Complementary"]:
        k[f"ms hủy {s}"], k[f"ms n {s}"] = ty_le(d.market_segment == s, y)
        k[f"ms adr {s}"] = d.adr[d.market_segment == s].mean()
    k["ms chi2"], _, k["ms V"] = chi2_v(d.market_segment, y)
    k["Groups hủy bỏ NR"], k["Groups n bỏ NR"] = ty_le((d.market_segment == "Groups") & ~nr, y)
    h = stats.kruskal(*[g.adr for _, g in d.groupby("market_segment")])[0]
    k["ms adr H"], k["ms adr eps2"] = h, eps2(h, len(d), d.market_segment.nunique())
    # previous_cancellations
    pc = d.previous_cancellations > 0
    k["pc hủy ≥1"], k["pc n ≥1"] = ty_le(pc, y)
    k["pc hủy 0"], k["pc n 0"] = ty_le(~pc, y)
    k["pc chi2"], _, k["pc V"] = chi2_v(pc, y)
    k["pc rho"] = stats.spearmanr(y, d.previous_cancellations)[0]
    k["pc hủy ≥1 bỏ NR"], k["pc n ≥1 bỏ NR"] = ty_le(pc & ~nr, y)
    k["pc hủy 0 bỏ NR"], k["pc n 0 bỏ NR"] = ty_le(~pc & ~nr, y)
    k["pc % NR"], k["pc % PRT"] = 100 * nr[pc].mean(), 100 * prt[pc].mean()
    # đổi phòng (rò rỉ)
    doi = d.assigned_room_type != d.reserved_room_type
    k["đổi phòng hủy"], k["đổi phòng n"] = ty_le(doi, y)
    k["giữ phòng hủy"], k["giữ phòng n"] = ty_le(~doi, y)
    k["đổi phòng chi2"], _, k["đổi phòng V"] = chi2_v(doi, y)
    k["đỗ xe hủy ≥1"], k["đỗ xe n ≥1"] = ty_le(d.required_car_parking_spaces > 0, y)
    k["đỗ xe V"] = chi2_v(d.required_car_parking_spaces > 0, y)[2]
    k["bc rho"] = stats.spearmanr(y, d.booking_changes)[0]
    k["bc hủy ≥1"], k["bc n ≥1"] = ty_le(d.booking_changes > 0, y)
    k["bc hủy 0"], k["bc n 0"] = ty_le(d.booking_changes == 0, y)
    # hotel, repeated guest (Julius dùng Chi-square không hiệu chỉnh Yates)
    for t in ["City Hotel", "Resort Hotel"]:
        k[f"hủy {t}"], k[f"n {t}"] = ty_le(d.hotel == t, y)
    _, k["hotel p (không Yates)"], k["hotel V"] = chi2_v(d.hotel, y, yates=False)
    k["rep hủy 1"], k["rep n 1"] = ty_le(d.is_repeated_guest == 1, y)
    k["rep hủy 0"], k["rep n 0"] = ty_le(d.is_repeated_guest == 0, y)
    _, k["rep p (không Yates)"], k["rep V"] = chi2_v(d.is_repeated_guest, y, yates=False)
    # adr × hủy
    k["adr TB hủy"], k["adr TB không hủy"] = d.adr[y == 1].mean(), d.adr[y == 0].mean()
    k["adr TV hủy"], k["adr TV không hủy"] = d.adr[y == 1].median(), d.adr[y == 0].median()
    k["adr r"], k["adr p"] = stats.pointbiserialr(y, d.adr)
    # mùa / tháng × adr theo khách sạn
    for ks, g in d.groupby("hotel"):
        t = ks.split()[0]
        k[f"{t} n"], k[f"{t} adr TB"], k[f"{t} adr TV"] = len(g), g.adr.mean(), g.adr.median()
        for mua in ["Xuan", "He", "Thu", "Dong"]:
            k[f"{t} {mua} TB"] = g.adr[g.season == mua].mean()
            k[f"{t} {mua} TV"] = g.adr[g.season == mua].median()
        h = stats.kruskal(*[x.adr for _, x in g.groupby("season")])[0]
        k[f"{t} mùa H"], k[f"{t} mùa eps2"] = h, eps2(h, len(g), 4)
        h = stats.kruskal(*[x.adr for _, x in g.groupby("arrival_month_num")])[0]
        k[f"{t} tháng H"], k[f"{t} tháng eps2"] = h, eps2(h, len(g), 12)
        thang = g.groupby("arrival_month_num").adr.mean()
        k[f"{t} tháng max"], k[f"{t} ADR tháng max"] = thang.idxmax(), thang.max()
        k[f"{t} tháng min"], k[f"{t} ADR tháng min"] = thang.idxmin(), thang.min()
        k[f"{t} rho hè"] = stats.spearmanr(g.season == "He", g.adr)[0]
        k[f"{t} rho khách"] = stats.spearmanr(g.total_guests, g.adr)[0]
    # total_guests × adr
    k["tg r"], k["tg rho"] = stats.pearsonr(d.total_guests, d.adr)[0], stats.spearmanr(d.total_guests, d.adr)[0]
    tg = d.total_guests.clip(upper=4)
    for m in [1, 2, 3, 4]:
        k[f"tg adr {m}"] = d.adr[tg == m].mean()
    h = stats.kruskal(*[d.adr[tg == m] for m in [1, 2, 3, 4]])[0]
    k["tg H"], k["tg eps2"] = h, eps2(h, len(d), 4)
    tre = d.children > 0
    k["trẻ em adr"], k["không trẻ em adr"] = d.adr[tre].mean(), d.adr[~tre].mean()
    k["trẻ em r"] = stats.pointbiserialr(tre.astype(int), d.adr)[0]
    return k


def khao_sat():
    ks = pd.read_csv(GOC.parent / "06_khaosat" / "ketqua" / "phan_hoi_an_danh.csv", encoding="utf-8-sig",
                     dtype=str).fillna("")
    d = ks[ks.c03_so_lan_dat_12_thang != "Chưa lần nào"].reset_index(drop=True)
    th = (d.c07_tung_huy_doi_lich != "Chưa").astype(int)
    k = {}
    k["c01 p MC"] = p_hoan_vi_chi2(d.c01_nhom_tuoi, th)
    tuoi3 = d.c01_nhom_tuoi.replace({"35–44": "35+", "45 trở lên": "35+"})
    _, k["c01 gộp p"], k["c01 gộp V"] = chi2_v(tuoi3, th, yates=False)
    k["c01 V"] = chi2_v(d.c01_nhom_tuoi, th, yates=False)[2]
    k["c04 p MC"] = p_hoan_vi_chi2(d.c04_dat_truoc, th)
    k["c04 V"] = chi2_v(d.c04_dat_truoc, th, yates=False)[2]
    c4 = d.c04_dat_truoc.map({"Trong ngày": "≤3", "1–3 ngày": "≤3", "4–7 ngày": "4–7", "8–30 ngày": "≥8",
                              "Trên 30 ngày": "≥8"})
    _, k["c04 gộp p"], k["c04 gộp V"] = chi2_v(c4, th, yates=False)
    kenh = {"OTA": "Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka",
            "Gọi điện": "Gọi điện hoặc nhắn tin", "Website KS": "Website hoặc ứng dụng của khách sạn",
            "Công ty": "Qua công ty hoặc đại lý du lịch", "Khác": "Khác"}
    for ngan, dai in kenh.items():
        co = d.c05_kenh_dat.str.split(";").map(lambda l: dai in l)
        bang = [[((co) & (th == 1)).sum(), ((co) & (th == 0)).sum()],
                [((~co) & (th == 1)).sum(), ((~co) & (th == 0)).sum()]]
        k[f"c05 {ngan} OR"], k[f"c05 {ngan} p"] = stats.fisher_exact(bang)
        k[f"c05 {ngan} hủy có"] = f"{bang[0][0]}/{co.sum()}"
    for cot, ten in [("c10_chinh_sach_huy", "c10"), ("c09_huy_mien_phi_de_dat", "c09")]:
        x = d[cot].astype(int)
        u, p = stats.mannwhitneyu(x[th == 1], x[th == 0], alternative="two-sided")
        k[f"{ten} U"], k[f"{ten} p"] = u, p
        k[f"{ten} r_rb"] = 2 * u / (len(x[th == 1]) * len(x[th == 0])) - 1
    bac = d.c03_so_lan_dat_12_thang.map({"1–2": 1, "3–5": 2, "6 trở lên": 3})
    c12 = d.c12_san_sang_dung_ai_goi_y.astype(int)
    k["c03×c12 rho"], k["c03×c12 p"] = stats.spearmanr(bac, c12)
    k["c03×c12 KW p"] = stats.kruskal(*[c12[bac == m] for m in (1, 2, 3)])[1]
    # các cặp khám phá
    k["c03×hủy chi2"], k["c03×hủy p"], k["c03×hủy V"] = chi2_v(bac, th, yates=False)
    for m, t in [(1, "1–2"), (2, "3–5"), (3, "6+")]:
        k[f"c03×hủy {t}"] = f"{int(th[bac == m].sum())}/{int((bac == m).sum())}"
    k["c03×hủy rho"], k["c03×hủy rho p"] = stats.spearmanr(bac, th)
    c7 = d.c07_tung_huy_doi_lich.map({"Chưa": 0, "1 lần": 1, "2 lần trở lên": 2})
    k["c03×c07 3 bậc rho"] = stats.spearmanr(bac, c7)[0]
    kd = d.c02_nghe_nghiep == "Kinh doanh, tự do"
    k["c02 kinh doanh từng hủy"] = f"{int(th[kd].sum())}/{int(kd.sum())}"
    k["c02 kinh doanh đặt ≥3 lần"] = f"{int((bac[kd] >= 2).sum())}/{int(kd.sum())}"
    k["c02 p MC"] = p_hoan_vi_chi2(d.c02_nghe_nghiep, th)
    c13 = d.c13_chap_nhan_ai_phan_tich_du_lieu.astype(int)
    k["c12×c13 rho"], k["c12×c13 p"] = stats.spearmanr(c12, c13)
    k["c09×c10 rho"], k["c09×c10 p"] = stats.spearmanr(d.c09_huy_mien_phi_de_dat.astype(int),
                                                       d.c10_chinh_sach_huy.astype(int))
    tuoi = d.c01_nhom_tuoi.map({"18–24": 1, "25–34": 2, "35–44": 3, "45 trở lên": 3})
    k["tuổi×c12 rho"], k["tuổi×c12 p"] = stats.spearmanr(d.c01_nhom_tuoi.map(
        {"18–24": 1, "25–34": 2, "35–44": 3, "45 trở lên": 4}), c12)
    for m, t in [(1, "18–24"), (2, "25–34"), (3, "35+")]:
        k[f"c12 TB tuổi {t}"] = c12[tuoi == m].mean()
    k["tuổi×c12 KW p"] = stats.kruskal(*[c12[tuoi == m] for m in (1, 2, 3)])[1]
    k["c06 p MC"] = p_hoan_vi_chi2(d.c06_loai_chuyen_di, th)
    k["c06 V"] = chi2_v(d.c06_loai_chuyen_di, th, yates=False)[2]
    return k


# (nguồn, mối liên hệ, chỉ số, khóa kiểm chứng, số Gemini, số Julius, kiểu so) – số AI chép nguyên văn
KS = [
    ("deposit_type × is_canceled", "tỷ lệ hủy Non Refund (%)", "dep hủy Non Refund", "99,48", "99,48"),
    ("deposit_type × is_canceled", "tỷ lệ hủy No Deposit (%)", "dep hủy No Deposit", "28,91", "28,91"),
    ("deposit_type × is_canceled", "tỷ lệ hủy Refundable (%)", "dep hủy Refundable", "27,50", "27,50"),
    ("deposit_type × is_canceled", "Chi-square", "dep chi2", "6812,12", None),
    ("deposit_type × is_canceled", "Cramér's V", "dep V", "0,4765", "0,477"),
    ("deposit_type × is_canceled", "% lượt Non Refund thuộc Groups", "NR % Groups", "62,25", None),
    ("deposit_type × is_canceled", "% lượt Non Refund là khách PRT", "NR % PRT", "97,18", None),
    ("lead_time × is_canceled", "tỷ lệ hủy 0–7 ngày (%)", "lt hủy 0–7", "9,99", "9,99"),
    ("lead_time × is_canceled", "tỷ lệ hủy 31–90 ngày (%)", "lt hủy 31–90", "38,33", "38,33"),
    ("lead_time × is_canceled", "tỷ lệ hủy >365 ngày (%)", "lt hủy >365", "64,68", "64,68"),
    ("lead_time × is_canceled", "n nhóm >365 ngày", "lt n >365", "773", "773"),
    ("lead_time × is_canceled", "Cramér's V", "lt V", "0,3170", "0,317"),
    ("lead_time × is_canceled", "r point-biserial", "lt r", "0,2892", "0,289"),
    ("lead_time × is_canceled", "Spearman rho", "lt rho", "0,3157", None),
    ("lead_time × is_canceled", "Spearman rho sau khi bỏ Non Refund", "lt rho bỏ NR", "0,2022", None),
    ("lead_time × is_canceled", "lead_time TB nhóm hủy (ngày)", "lt TB hủy", "143,27", None),
    ("country (PRT) × is_canceled", "tỷ lệ hủy PRT (%)", "PRT hủy", "57,07", None),
    ("country (PRT) × is_canceled", "tỷ lệ hủy ngoài PRT (%)", "ngoài PRT hủy", "24,13", None),
    ("country (PRT) × is_canceled", "Cramér's V", "PRT V", "0,3340", None),
    ("country (PRT) × is_canceled", "tỷ lệ hủy PRT sau khi bỏ Non Refund (%)", "PRT hủy bỏ NR", "39,53", None),
    ("country (PRT) × is_canceled", "% lượt PRT là Non Refund", "PRT % NR", "29,14", None),
    ("country (PRT) × is_canceled", "tỷ lệ hủy ITA (%)", "hủy ITA", "35,97", None),
    ("country (PRT) × is_canceled", "tỷ lệ hủy DEU (%)", "hủy DEU", "18,19", None),
    ("total_of_special_requests × is_canceled", "tỷ lệ hủy 0 yêu cầu (%)", "sr hủy 0", "48,22", "48,22"),
    ("total_of_special_requests × is_canceled", "tỷ lệ hủy 1 yêu cầu (%)", "sr hủy 1", "22,29", "22,29"),
    ("total_of_special_requests × is_canceled", "tỷ lệ hủy ≥3 yêu cầu (%)", "sr hủy 3", "16,44", "16,44"),
    ("total_of_special_requests × is_canceled", "Cramér's V", "sr V", "0,2665", "0,267"),
    ("total_of_special_requests × is_canceled", "Spearman rho", "sr rho", "-0,2595", None),
    ("market_segment × is_canceled", "tỷ lệ hủy Groups (%)", "ms hủy Groups", "60,09", "60,09"),
    ("market_segment × is_canceled", "tỷ lệ hủy Direct (%)", "ms hủy Direct", "14,42", "14,42"),
    ("market_segment × is_canceled", "Cramér's V", "ms V", "0,2613", "0,261"),
    ("market_segment × is_canceled", "tỷ lệ hủy Groups sau khi bỏ Non Refund (%)", "Groups hủy bỏ NR", "27,51", None),
    ("previous_cancellations × is_canceled", "tỷ lệ hủy khi từng hủy ≥1 (%)", "pc hủy ≥1", "92,17", None),
    ("previous_cancellations × is_canceled", "tỷ lệ hủy khi chưa từng hủy (%)", "pc hủy 0", "34,42", None),
    ("previous_cancellations × is_canceled", "Cramér's V", "pc V", "0,2677", None),
    ("previous_cancellations × is_canceled", "tỷ lệ hủy ≥1 sau khi bỏ Non Refund (%)", "pc hủy ≥1 bỏ NR", "81,62", None),
    ("previous_cancellations × is_canceled", "% nhóm từng hủy là PRT", "pc % PRT", "94,93", None),
    ("đổi phòng (assigned ≠ reserved) × is_canceled", "tỷ lệ hủy khi đổi phòng (%)", "đổi phòng hủy", "6,11", "6,11"),
    ("đổi phòng (assigned ≠ reserved) × is_canceled", "tỷ lệ hủy khi giữ phòng (%)", "giữ phòng hủy", "41,97", "41,97"),
    ("đổi phòng (assigned ≠ reserved) × is_canceled", "Cramér's V", "đổi phòng V", "0,2447", "0,245"),
    ("rò rỉ khác × is_canceled", "tỷ lệ hủy khi cần chỗ đỗ xe (%)", "đỗ xe hủy ≥1", "0,00", None),
    ("rò rỉ khác × is_canceled", "n cần chỗ đỗ xe", "đỗ xe n ≥1", "1847", None),
    ("rò rỉ khác × is_canceled", "Cramér's V chỗ đỗ xe", "đỗ xe V", "0,1982", None),
    ("rò rỉ khác × is_canceled", "tỷ lệ hủy khi booking_changes ≥1 (%)", "bc hủy ≥1", "15,46", None),
    ("rò rỉ khác × is_canceled", "tỷ lệ hủy khi booking_changes = 0 (%)", "bc hủy 0", "41,39", None),
    ("rò rỉ khác × is_canceled", "Spearman rho booking_changes", "bc rho", "-0,1892", None),
    ("hotel × is_canceled", "tỷ lệ hủy City Hotel (%)", "hủy City Hotel", None, "42,45"),
    ("hotel × is_canceled", "tỷ lệ hủy Resort Hotel (%)", "hủy Resort Hotel", None, "27,75"),
    ("hotel × is_canceled", "Cramér's V", "hotel V", None, "0,144"),
    ("is_repeated_guest × is_canceled", "tỷ lệ hủy khách quay lại (%)", "rep hủy 1", None, "15,08"),
    ("is_repeated_guest × is_canceled", "Cramér's V", "rep V", None, "0,083"),
    ("adr × is_canceled", "ADR TB nhóm hủy (EUR)", "adr TB hủy", None, "105,48"),
    ("adr × is_canceled", "ADR TB nhóm không hủy (EUR)", "adr TB không hủy", None, "99,93"),
    ("adr × is_canceled", "r point-biserial", "adr r", None, "0,056"),
    ("season/tháng × adr (Resort)", "ADR TB mùa hè (EUR)", "Resort He TB", "156,38", None),
    ("season/tháng × adr (Resort)", "ADR trung vị mùa hè (EUR)", "Resort He TV", "154,00", "154,00"),
    ("season/tháng × adr (Resort)", "ADR trung vị mùa đông (EUR)", "Resort Dong TV", "50,00", "50,00"),
    ("season/tháng × adr (Resort)", "Kruskal-Wallis H theo mùa", "Resort mùa H", "4619,28", "4619,28"),
    ("season/tháng × adr (Resort)", "epsilon² theo tháng", "Resort tháng eps2", "0,5539", None),
    ("season/tháng × adr (Resort)", "ADR TB tháng 8 (cao nhất, EUR)", "Resort ADR tháng max", "185,43", None),
    ("season/tháng × adr (Resort)", "ADR TB tháng 11 (thấp nhất, EUR)", "Resort ADR tháng min", "48,87", None),
    ("season/tháng × adr (Resort)", "Spearman rho hè so với ngoài hè", "Resort rho hè", None, "0,660"),
    ("season/tháng × adr (City)", "ADR TB mùa hè (EUR)", "City He TB", "115,11", None),
    ("season/tháng × adr (City)", "ADR trung vị mùa hè (EUR)", "City He TV", None, "112,50"),
    ("season/tháng × adr (City)", "ADR trung vị mùa đông (EUR)", "City Dong TV", None, "80,00"),
    ("season/tháng × adr (City)", "Kruskal-Wallis H theo mùa", "City mùa H", "1704,43", "1704,43"),
    ("season/tháng × adr (City)", "epsilon² theo tháng", "City tháng eps2", "0,1407", None),
    ("season/tháng × adr (City)", "ADR TB tháng 5 (cao nhất, EUR)", "City ADR tháng max", "121,24", None),
    ("season/tháng × adr (City)", "Spearman rho hè so với ngoài hè", "City rho hè", None, "0,180"),
    ("total_guests × adr", "Pearson r", "tg r", "0,3763", None),
    ("total_guests × adr", "Spearman rho", "tg rho", "0,3539", None),
    ("total_guests × adr", "ADR TB 1 khách (EUR)", "tg adr 1", "82,23", None),
    ("total_guests × adr", "ADR TB ≥4 khách (EUR)", "tg adr 4", "186,47", None),
    ("total_guests × adr", "Spearman rho tại Resort", "Resort rho khách", "0,4699", None),
    ("total_guests × adr", "ADR TB khi có trẻ em (EUR)", "trẻ em adr", "157,75", None),
    ("market_segment × adr", "ADR TB Online TA (EUR)", "ms adr Online TA", "117,03", None),
    ("market_segment × adr", "ADR TB Corporate (EUR)", "ms adr Corporate", "69,82", None),
    ("market_segment × adr", "Kruskal-Wallis H", "ms adr H", "5018,13", None),
    ("market_segment × adr", "epsilon²", "ms adr eps2", "0,1671", None),
]
KHS = [
    ("c01 nhóm tuổi × từng hủy", "p (Fisher/FFH 4×2, xấp xỉ Monte Carlo)", "c01 p MC", "0,6619", "0,6634", 0.03),
    ("c01 nhóm tuổi × từng hủy", "Cramér's V (4 nhóm)", "c01 V", "0,151", "0,151", None),
    ("c01 nhóm tuổi × từng hủy", "p Chi-square gộp 35+", "c01 gộp p", "0,6843", None, None),
    ("c05 OTA × từng hủy", "p Fisher", "c05 OTA p", "0,2634", "0,2634", None),
    ("c05 OTA × từng hủy", "odds ratio (có chọn so với không chọn)", "c05 OTA OR", "1,71", "1,714", None),
    ("c05 gọi điện/nhắn tin × từng hủy", "p Fisher", "c05 Gọi điện p", "0,0752", "0,0752", None),
    ("c05 gọi điện/nhắn tin × từng hủy", "odds ratio", "c05 Gọi điện OR", "0,42", "0,420", None),
    ("c05 website KS × từng hủy", "p Fisher", "c05 Website KS p", "0,3645", "0,3645", None),
    ("c05 kênh Khác × từng hủy", "odds ratio", "c05 Khác OR", "1,90", "1,900", None),
    ("c04 đặt trước × từng hủy", "p (FFH 5×2, xấp xỉ Monte Carlo)", "c04 p MC", "0,7423", "0,7442", 0.03),
    ("c04 đặt trước × từng hủy", "Cramér's V (5 nhóm)", "c04 V", None, "0,159", None),
    ("c04 đặt trước × từng hủy", "p Chi-square gộp 3 mức", "c04 gộp p", "0,9203", None, None),
    ("c10 chính sách hủy × từng hủy", "Mann-Whitney U", "c10 U", None, "727", None),
    ("c10 chính sách hủy × từng hủy", "p Mann-Whitney", "c10 p", "0,3553", "0,3548", 0.01),
    ("c10 chính sách hủy × từng hủy", "r rank-biserial", "c10 r_rb", "-0,112", "-0,112", None),
    ("c09 × từng hủy", "p Mann-Whitney", "c09 p", "0,9859", "1,0000", 0.02),
    ("c03 số lần đặt × c12", "Spearman rho", "c03×c12 rho", "0,035", "0,035", None),
    ("c03 số lần đặt × c12", "p Spearman", "c03×c12 p", "0,7552", "0,7535", 0.01),
    ("c03 số lần đặt × từng hủy (khám phá)", "Chi-square", "c03×hủy chi2", "9,7204", None, None),
    ("c03 số lần đặt × từng hủy (khám phá)", "p Chi-square", "c03×hủy p", "0,0077", None, None),
    ("c03 số lần đặt × từng hủy (khám phá)", "Cramér's V", "c03×hủy V", "0,346", None, None),
    ("c03 số lần đặt × từng hủy (khám phá)", "từng hủy / tổng, nhóm 3–5 lần", "c03×hủy 3–5", "16/22", None, None),
    ("c03 số lần đặt × từng hủy (khám phá)", "Spearman rho", "c03×hủy rho", "0,336", None, None),
    ("c02 kinh doanh tự do × từng hủy (khám phá)", "từng hủy / tổng", "c02 kinh doanh từng hủy", "8/8", None, None),
    ("c02 kinh doanh tự do × từng hủy (khám phá)", "đặt ≥3 lần / tổng", "c02 kinh doanh đặt ≥3 lần", "8/8", None, None),
    ("c02 nghề nghiệp × từng hủy (khám phá)", "p (FFH, xấp xỉ Monte Carlo)", "c02 p MC", "0,0171", None, 0.01),
    ("c12 × c13 (khám phá)", "Spearman rho", "c12×c13 rho", "0,683", "0,683", None),
    ("c09 × c10 chính sách hủy (khám phá)", "Spearman rho", "c09×c10 rho", None, "0,367", None),
    ("c09 × c10 chính sách hủy (khám phá)", "p Spearman", "c09×c10 p", None, "0,00066", 0.0005),
    ("tuổi × c12 (khám phá)", "Spearman rho", "tuổi×c12 rho", "0,350", None, None),
    ("tuổi × c12 (khám phá)", "p Spearman", "tuổi×c12 p", "0,0014", None, None),
    ("tuổi × c12 (khám phá)", "c12 TB nhóm 35+", "c12 TB tuổi 35+", "4,42", None, None),
    ("tuổi × c12 (khám phá)", "p Kruskal-Wallis 3 nhóm", "tuổi×c12 KW p", "0,0075", None, None),
    ("c06 loại chuyến đi × từng hủy (khám phá)", "p (FFH, xấp xỉ Monte Carlo)", "c06 p MC", None, "0,4054", 0.03),
    ("c06 loại chuyến đi × từng hủy (khám phá)", "Cramér's V", "c06 V", None, "0,192", None),
]


def so_ai(s):
    return float(s.replace(",", ".")) if "/" not in s else s


def khop(ai, that, sai_so=None):
    if ai is None:
        return "không nêu"
    v = so_ai(ai)
    if isinstance(v, str):
        return "đúng" if v == that else "sai"
    if sai_so is not None:                       # p-value từ hoán vị / phương pháp khác
        return "đúng" if abs(v - that) <= sai_so else "sai"
    so_le = len(ai.split(",")[1]) if "," in ai else 0
    return "đúng" if abs(round(that, so_le) - v) <= 1.01 * 10 ** -so_le else "sai"


def main():
    ks, kh = khach_san(), khao_sat()
    dong = []
    for lh, cs, khoa, g, j in KS:
        v = ks[khoa]
        dong.append(["khách sạn", lh, cs, g, j, round(float(v), 4), khop(g, v), khop(j, v)])
    for lh, cs, khoa, g, j, ss in KHS:
        v = kh[khoa]
        vv = v if isinstance(v, str) else round(float(v), 4)
        dong.append(["khảo sát", lh, cs, g, j, vv, khop(g, v, ss), khop(j, v, ss)])
    bang = pd.DataFrame(dong, columns=["nguon", "moi_lien_he", "chi_so", "so_gemini", "so_julius", "so_kiem_chung",
                                       "gemini", "julius"])
    bang.to_csv(KQ / "bang_moi_lien_he.csv", index=False, encoding="utf-8-sig")
    print(bang.groupby("nguon")[["gemini", "julius"]].apply(lambda x: x.apply(lambda c: c.value_counts().to_dict())))
    print(bang[(bang.gemini == "sai") | (bang.julius == "sai")].to_string())


if __name__ == "__main__":
    main()
