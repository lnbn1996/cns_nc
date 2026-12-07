# -*- coding: utf-8 -*-
"""Kỹ năng 7 - Tự tính các mối liên hệ để kiểm chứng kết quả của Gemini / Julius AI.

Đầu vào:
  - ../ketqua/mau_khach_san_30000.csv           file mẫu đã tải lên AI (tính chính)
  - ../../98_data/hotel_bookings_clean.csv      file đầy đủ (tính tham chiếu)
  - ../../06_khaosat/ketqua/phan_hoi_an_danh.csv khảo sát đã làm sạch (Kỹ năng 6)
Đầu ra (../ketqua/):
  - so_tu_tinh_khach_san.csv  cột: cap, chi_so, mau_30000, day_du
  - tuong_quan_khach_san.csv  ma trận tương quan Pearson các biến số (file mẫu)
  - so_tu_tinh_khao_sat.csv   cột: cap, chi_so, gia_tri

Chạy: python 07_moilienhe\\python\\tinh_moi_lien_he.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

GOC = Path(__file__).resolve().parent.parent
KQ = GOC / "ketqua"
MAU = KQ / "mau_khach_san_30000.csv"
DAY_DU = GOC.parent / "98_data" / "hotel_bookings_clean.csv"
KHAO_SAT = GOC.parent / "06_khaosat" / "ketqua" / "phan_hoi_an_danh.csv"

NHOM_LT = ([-1, 7, 30, 90, 180, 365, 10**6], ["≤7", "8–30", "31–90", "91–180", "181–365", ">365"])


def cramers_v(bang):
    chi2, p, dof, _ = stats.chi2_contingency(bang)
    n = bang.to_numpy().sum()
    v = np.sqrt(chi2 / (n * (min(bang.shape) - 1)))
    return chi2, p, dof, v


def ty_le_huy(df, cot, ten):
    """Tỷ lệ hủy (%) và số lượt theo từng mức của cột."""
    out = []
    g = df.groupby(cot, observed=True)["is_canceled"].agg(["mean", "size"])
    for muc, r in g.iterrows():
        out.append((ten, f"tỷ lệ hủy (%) | {muc}", round(100 * r["mean"], 2)))
        out.append((ten, f"số lượt | {muc}", int(r["size"])))
    return out


def kiem_dinh_bang(df, cot, ten):
    bang = pd.crosstab(df[cot], df["is_canceled"])
    chi2, p, dof, v = cramers_v(bang)
    return [(ten, "Chi-square", round(chi2, 2)), (ten, "bậc tự do", dof),
            (ten, "p-value", float(f"{p:.3g}")), (ten, "Cramér's V", round(v, 4))]


def khach_san(df):
    d = df.copy()
    d["nhom_lead_time"] = pd.cut(d.lead_time, bins=NHOM_LT[0], labels=NHOM_LT[1])
    d["prt"] = np.where(d.country == "PRT", "PRT", "Nước ngoài/Unknown")
    d["co_huy_truoc"] = np.where(d.previous_cancellations > 0, "≥1", "0")
    d["co_do_xe"] = np.where(d.required_car_parking_spaces > 0, "≥1", "0")
    d["yeu_cau_dac_biet"] = d.total_of_special_requests.clip(upper=3).astype(str).replace("3", "≥3")
    d["co_sua_dat"] = np.where(d.booking_changes > 0, "≥1", "0")
    kq = [("chung", "số lượt", len(d)), ("chung", "tỷ lệ hủy (%)", round(100 * d.is_canceled.mean(), 2))]

    # Các cặp với is_canceled (biến phân loại)
    cap = [("lead_time × is_canceled", "nhom_lead_time"), ("deposit_type × is_canceled", "deposit_type"),
           ("market_segment × is_canceled", "market_segment"),
           ("distribution_channel × is_canceled", "distribution_channel"),
           ("total_of_special_requests × is_canceled", "yeu_cau_dac_biet"),
           ("required_car_parking_spaces × is_canceled", "co_do_xe"),
           ("previous_cancellations × is_canceled", "co_huy_truoc"),
           ("is_repeated_guest × is_canceled", "is_repeated_guest"),
           ("country (PRT) × is_canceled", "prt"), ("hotel × is_canceled", "hotel"),
           ("customer_type × is_canceled", "customer_type"), ("booking_changes × is_canceled", "co_sua_dat")]
    for ten, cot in cap:
        kq += ty_le_huy(d, cot, ten) + kiem_dinh_bang(d, cot, ten)

    # Tương quan point-biserial của biến số với is_canceled
    for cot in ["lead_time", "total_of_special_requests", "required_car_parking_spaces", "previous_cancellations",
                "booking_changes", "adr", "total_nights", "days_in_waiting_list"]:
        r, p = stats.pointbiserialr(d.is_canceled, d[cot])
        kq += [(f"{cot} × is_canceled", "r point-biserial", round(r, 4)),
               (f"{cot} × is_canceled", "p-value (r)", float(f"{p:.3g}"))]

    # ADR theo mùa và tháng, tách theo khách sạn
    for ks, g in d.groupby("hotel"):
        ten = f"season × adr ({ks})"
        for mua, v in g.groupby("season").adr.mean().items():
            kq.append((ten, f"ADR TB | {mua}", round(v, 2)))
        h, p = stats.kruskal(*[x.adr for _, x in g.groupby("season")])
        kq += [(ten, "Kruskal-Wallis H", round(h, 2)), (ten, "p-value", float(f"{p:.3g}"))]
        thang = g.groupby("arrival_month_num").adr.mean()
        kq += [(f"arrival_month_num × adr ({ks})", f"ADR TB | tháng {m}", round(v, 2)) for m, v in thang.items()]
        kq += [(f"arrival_month_num × adr ({ks})", "tháng ADR cao nhất", int(thang.idxmax())),
               (f"arrival_month_num × adr ({ks})", "tháng ADR thấp nhất", int(thang.idxmin()))]

    # total_guests, reserved_room_type × adr
    for ten, ham in [("Pearson r", stats.pearsonr), ("Spearman rho", stats.spearmanr)]:
        r, p = ham(d.total_guests, d.adr)
        kq += [("total_guests × adr", ten, round(float(r), 4)), ("total_guests × adr", f"p-value ({ten})", float(f"{p:.3g}"))]
    kq += [("total_guests × adr", f"ADR TB | {k} khách", round(v, 2))
           for k, v in d.groupby(d.total_guests.clip(upper=4)).adr.mean().items()]
    kq += [("reserved_room_type × adr", f"ADR TB | {k}", round(v, 2))
           for k, v in d.groupby("reserved_room_type").adr.mean().items()]
    kq += [("hotel × adr", f"ADR TB | {k}", round(v, 2)) for k, v in d.groupby("hotel").adr.mean().items()]
    return kq


def khao_sat():
    ks = pd.read_csv(KHAO_SAT, encoding="utf-8-sig", dtype=str).fillna("")
    d = ks[ks.c03_so_lan_dat_12_thang != "Chưa lần nào"].copy()
    d["tung_huy"] = np.where(d.c07_tung_huy_doi_lich == "Chưa", "Chưa", "Từng hủy/đổi")
    kq = [("chung", "số người trả lời đủ", len(d)),
          ("chung", "tỷ lệ từng hủy/đổi (%)", round(100 * (d.tung_huy == "Từng hủy/đổi").mean(), 2))]

    def ty_le(ten, cot):
        g = d.groupby(cot)["tung_huy"].agg(lambda s: (s == "Từng hủy/đổi").mean())
        n = d.groupby(cot).size()
        for muc in g.index:
            kq.append((ten, f"tỷ lệ từng hủy (%) | {muc}", round(100 * g[muc], 2)))
            kq.append((ten, f"số người | {muc}", int(n[muc])))

    def fisher(ten, cot):
        bang = pd.crosstab(d[cot], d.tung_huy)
        odds, p = stats.fisher_exact(bang.to_numpy())
        kq.extend([(ten, "Fisher exact p-value", round(p, 4)), (ten, "odds ratio", round(odds, 3))])

    def chi2(ten, cot):
        bang = pd.crosstab(d[cot], d.tung_huy)
        c, p, dof, v = cramers_v(bang)
        ky_vong_nho = int((stats.contingency.expected_freq(bang) < 5).sum())
        kq.extend([(ten, "Chi-square", round(c, 3)), (ten, "p-value", round(p, 4)), (ten, "Cramér's V", round(v, 3)),
                   (ten, "số ô kỳ vọng < 5", ky_vong_nho)])

    # câu 1 × câu 7
    ty_le("c01 nhóm tuổi × c07 từng hủy", "c01_nhom_tuoi")
    chi2("c01 nhóm tuổi × c07 từng hủy", "c01_nhom_tuoi")
    d["tuoi_gop"] = np.where(d.c01_nhom_tuoi == "18–24", "18–24", "25 trở lên")
    ty_le("c01 (gộp 18–24 / 25+) × c07", "tuoi_gop")
    fisher("c01 (gộp 18–24 / 25+) × c07", "tuoi_gop")

    # câu 5 (từng kênh) × câu 7
    kenh = {"OTA": "Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka",
            "Website/app KS": "Website hoặc ứng dụng của khách sạn", "Gọi điện/nhắn tin": "Gọi điện hoặc nhắn tin",
            "Công ty/đại lý": "Qua công ty hoặc đại lý du lịch"}
    for ngan, dai in kenh.items():
        cot = f"dung_{ngan}"
        d[cot] = np.where(d.c05_kenh_dat.str.split(";").map(lambda l: dai in l), "Có dùng", "Không dùng")
        ty_le(f"c05 {ngan} × c07", cot)
        fisher(f"c05 {ngan} × c07", cot)
    so_kenh = d.c05_kenh_dat.str.count(";") + 1
    d["nhieu_kenh"] = np.where(so_kenh >= 2, "≥2 kênh", "1 kênh")
    ty_le("c05 số kênh × c07", "nhieu_kenh")
    fisher("c05 số kênh × c07", "nhieu_kenh")

    # câu 4 × câu 7
    ty_le("c04 đặt trước × c07", "c04_dat_truoc")
    chi2("c04 đặt trước × c07", "c04_dat_truoc")
    d["dat_truoc_gop"] = np.where(d.c04_dat_truoc.isin(["Trong ngày", "1–3 ngày"]), "≤3 ngày", ">3 ngày")
    ty_le("c04 (gộp ≤3 / >3 ngày) × c07", "dat_truoc_gop")
    fisher("c04 (gộp ≤3 / >3 ngày) × c07", "dat_truoc_gop")

    # câu 10 (chính sách hủy), câu 9 × câu 7: so điểm Likert giữa 2 nhóm
    for cot, ten in [("c10_chinh_sach_huy", "c10 chính sách hủy × c07"), ("c09_huy_mien_phi_de_dat", "c09 × c07")]:
        x = d[cot].astype(int)
        a, b = x[d.tung_huy == "Từng hủy/đổi"], x[d.tung_huy == "Chưa"]
        u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
        kq += [(ten, "TB | Từng hủy/đổi", round(a.mean(), 3)), (ten, "TB | Chưa", round(b.mean(), 3)),
               (ten, "n | Từng hủy/đổi", len(a)), (ten, "n | Chưa", len(b)),
               (ten, "Mann-Whitney U", float(u)), (ten, "p-value", round(p, 4))]
    # các yếu tố khác của câu 10 (để đối chiếu nếu AI nêu)
    for cot in ["c10_gia", "c10_vi_tri", "c10_diem_danh_gia", "c10_tien_nghi", "c10_hinh_anh_thuc_te"]:
        x = d[cot].astype(int)
        u, p = stats.mannwhitneyu(x[d.tung_huy == "Từng hủy/đổi"], x[d.tung_huy == "Chưa"], alternative="two-sided")
        kq += [(f"{cot} × c07", "TB | Từng hủy/đổi", round(x[d.tung_huy == "Từng hủy/đổi"].mean(), 3)),
               (f"{cot} × c07", "TB | Chưa", round(x[d.tung_huy == "Chưa"].mean(), 3)),
               (f"{cot} × c07", "p-value (Mann-Whitney)", round(p, 4))]

    # câu 3 × câu 12 (thứ bậc)
    bac = {"1–2": 1, "3–5": 2, "6 trở lên": 3}
    c3, c12 = d.c03_so_lan_dat_12_thang.map(bac), d.c12_san_sang_dung_ai_goi_y.astype(int)
    rho, p = stats.spearmanr(c3, c12)
    kq += [("c03 số lần đặt × c12 sẵn sàng dùng AI", "Spearman rho", round(rho, 4)),
           ("c03 số lần đặt × c12 sẵn sàng dùng AI", "p-value", round(p, 4))]
    for muc in bac:
        x = c12[d.c03_so_lan_dat_12_thang == muc]
        kq += [("c03 số lần đặt × c12 sẵn sàng dùng AI", f"TB c12 | {muc}", round(x.mean(), 3)),
               ("c03 số lần đặt × c12 sẵn sàng dùng AI", f"n | {muc}", len(x))]
    h, p = stats.kruskal(*[c12[d.c03_so_lan_dat_12_thang == m] for m in bac])
    kq += [("c03 số lần đặt × c12 sẵn sàng dùng AI", "Kruskal-Wallis H", round(h, 3)),
           ("c03 số lần đặt × c12 sẵn sàng dùng AI", "p-value (Kruskal)", round(p, 4))]

    # thêm: c12 × c13, tuổi × c12
    rho, p = stats.spearmanr(c12, d.c13_chap_nhan_ai_phan_tich_du_lieu.astype(int))
    kq += [("c12 × c13", "Spearman rho", round(rho, 4)), ("c12 × c13", "p-value", round(p, 4))]
    tuoi = d.c01_nhom_tuoi.map({"18–24": 1, "25–34": 2, "35–44": 3, "45 trở lên": 4})
    rho, p = stats.spearmanr(tuoi, c12)
    kq += [("c01 tuổi × c12", "Spearman rho", round(rho, 4)), ("c01 tuổi × c12", "p-value", round(p, 4))]
    return kq


def main():
    mau, day_du = pd.read_csv(MAU), pd.read_csv(DAY_DU)
    a = pd.DataFrame(khach_san(mau), columns=["cap", "chi_so", "mau_30000"])
    b = pd.DataFrame(khach_san(day_du), columns=["cap", "chi_so", "day_du"])
    ks = a.merge(b, on=["cap", "chi_so"], how="outer", sort=False)
    ks.to_csv(KQ / "so_tu_tinh_khach_san.csv", index=False, encoding="utf-8-sig")

    so = mau.select_dtypes("number").drop(columns=["arrival_date_year", "arrival_date_week_number",
                                                    "arrival_date_day_of_month"])
    so.corr().round(3).to_csv(KQ / "tuong_quan_khach_san.csv", encoding="utf-8-sig")

    kq = pd.DataFrame(khao_sat(), columns=["cap", "chi_so", "gia_tri"])
    kq.to_csv(KQ / "so_tu_tinh_khao_sat.csv", index=False, encoding="utf-8-sig")
    print(f"khách sạn: {len(ks)} chỉ số; khảo sát: {len(kq)} chỉ số")


if __name__ == "__main__":
    main()
