"""Kỹ năng 4 – Số liệu chứng minh cho luật và khuyến nghị (thống kê mô tả trên toàn bộ dữ liệu).

Đầu vào: ../98_data/hotel_bookings_clean.csv (119.203 lượt), ketqua/bang_luat.csv
Đầu ra:
  ketqua/non_refund_so_sanh.csv   – hồ sơ lượt Non Refund so với lượt còn lại
  ketqua/ty_le_huy_theo_nhom.csv  – tỷ lệ hủy theo nhóm (lead_time, yêu cầu đặc biệt, hủy trước đó, đỗ xe, phân khúc)
  ketqua/luat_chinh.csv           – 8 luật được chọn (NẾU… THÌ…, số lượt, tỷ lệ hủy huấn luyện/kiểm tra)
  hinh/06_luat_chinh.png, hinh/07_non_refund.png, hinh/08_huy_theo_lead_time.png
Lưu ý: đây là thống kê mô tả (liên hệ), không phải quan hệ nhân quả.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import PercentFormatter

GOC = Path(__file__).resolve().parent.parent
KQ, HINH = GOC / "ketqua", GOC / "hinh"
DU_LIEU = GOC.parent / "98_data" / "hotel_bookings_clean.csv"

XANH, CAM = "#257de0", "#f47230"   # slot 1, 2 của bảng màu phân loại (đã kiểm định)
CHU, CHU_PHU, LUOI = "#191919", "#666666", "#e5e5e5"

LUAT_CHON = {  # mã luật -> (tên ngắn, nhóm khuyến nghị)
    "L01": ("Đặt cọc Không hoàn tiền", "Nhóm khách"),
    "L20": ("Từng hủy ≥ 1 lần", "Từng khách"),
    "L09": ("Online TA, khách lẻ, không yêu cầu đặc biệt, đặt trước ≥ 131 ngày", "Từng khách"),
    "L08": ("Online TA, khách lẻ, không yêu cầu đặc biệt, đặt trước 14–130 ngày, ADR > 101,7", "Từng khách"),
    "L15": ("City Hotel, Online TA, khách lẻ, có ≥ 1 yêu cầu đặc biệt", "Nhóm khách"),
    "L03": ("Phân khúc Direct/Corporate/Offline TA/TO/Groups, chưa từng hủy, đặt trước ≥ 14 ngày", "Nhóm khách"),
    "L02": ("Đặt trước ≤ 13 ngày (không Non Refund)", "Nhóm khách"),
    "L19": ("Online TA, có yêu cầu đặc biệt và cần chỗ đỗ xe", "Từng khách"),
}


def ty_le(df, nhom):
    t = df.groupby(nhom, observed=True)["is_canceled"].agg(so_luot="size", ty_le_huy="mean")
    return t.reset_index().rename(columns={nhom: "muc"})


def dinh_dang_truc(ax):
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb")
    ax.tick_params(colors=CHU_PHU, length=0)


def main():
    d = pd.read_csv(DU_LIEU)
    nr = d[d["deposit_type"] == "Non Refund"]
    con_lai = d[d["deposit_type"] != "Non Refund"]
    cot_goc = [c for c in d.columns]

    # 1. Hồ sơ Non Refund so với phần còn lại
    def ho_so(df):
        kich_thuoc = df.groupby(cot_goc, dropna=False)["hotel"].transform("size")
        return {
            "so_luot": len(df),
            "ty_le_huy": df["is_canceled"].mean(),
            "City Hotel": (df["hotel"] == "City Hotel").mean(),
            "Phân khúc Groups": (df["market_segment"] == "Groups").mean(),
            "Phân khúc Offline TA/TO": (df["market_segment"] == "Offline TA/TO").mean(),
            "Kênh TA/TO": (df["distribution_channel"] == "TA/TO").mean(),
            "Đại lý mã 1": (df["agent"].astype(str).isin(["1", "1.0"])).mean(),
            "Quốc gia = PRT": (df["country"] == "PRT").mean(),
            "Dòng trùng hoàn toàn": df.duplicated(keep=False).mean(),
            "Thuộc nhóm ≥ 10 dòng giống hệt": (kich_thuoc >= 10).mean(),
            "Từng hủy trước đó": (df["previous_cancellations"] > 0).mean(),
            "Không có yêu cầu đặc biệt": (df["total_of_special_requests"] == 0).mean(),
            "Khách quay lại": (df["is_repeated_guest"] == 1).mean(),
            "lead_time trung vị (ngày)": df["lead_time"].median(),
            "ADR trung bình (EUR)": df["adr"].mean(),
        }

    hs = pd.DataFrame({"non_refund": ho_so(nr), "con_lai": ho_so(con_lai)}).round(4)
    hs.index.name = "dac_diem"
    hs.to_csv(KQ / "non_refund_so_sanh.csv", encoding="utf-8-sig")

    # 2. Tỷ lệ hủy theo nhóm (số liệu chứng minh cho khuyến nghị)
    moc = [-1, 0, 7, 13, 30, 90, 180, 365, 10_000]
    nhan = ["0", "1–7", "8–13", "14–30", "31–90", "91–180", "181–365", "> 365"]
    phan = []
    for ten, df in [("Toàn bộ", d), ("Không Non Refund", con_lai), ("Non Refund", nr)]:
        t = ty_le(df.assign(nhom=pd.cut(df["lead_time"], moc, labels=nhan)), "nhom")
        t.insert(0, "phan_tich", f"lead_time (ngày) – {ten}")
        phan.append(t)
    ota = con_lai[con_lai["market_segment"] == "Online TA"]
    t = ty_le(ota.assign(nhom=ota["total_of_special_requests"].clip(upper=3).map(
        {0: "0", 1: "1", 2: "2", 3: "≥ 3"})), "nhom")
    t.insert(0, "phan_tich", "Số yêu cầu đặc biệt – Online TA, không Non Refund")
    phan.append(t)
    t = ty_le(con_lai.assign(nhom=con_lai["previous_cancellations"].clip(upper=2).map(
        {0: "0", 1: "1", 2: "≥ 2"})), "nhom")
    t.insert(0, "phan_tich", "Số lần hủy trước đó – không Non Refund")
    phan.append(t)
    t = ty_le(d.assign(nhom=(d["required_car_parking_spaces"] > 0).map({False: "0", True: "≥ 1"})), "nhom")
    t.insert(0, "phan_tich", "Chỗ đỗ xe yêu cầu – toàn bộ")
    phan.append(t)
    t = ty_le(con_lai, "market_segment").sort_values("ty_le_huy", ascending=False)
    t.insert(0, "phan_tich", "Phân khúc thị trường – không Non Refund")
    phan.append(t)
    nhom = pd.concat(phan, ignore_index=True)
    nhom["ty_le_huy"] = nhom["ty_le_huy"].round(4)
    nhom.to_csv(KQ / "ty_le_huy_theo_nhom.csv", index=False, encoding="utf-8-sig")

    # 3. 8 luật chính
    luat = pd.read_csv(KQ / "bang_luat.csv")
    chon = luat[luat["ma_luat"].isin(LUAT_CHON)].copy()
    chon["ten_ngan"] = chon["ma_luat"].map(lambda m: LUAT_CHON[m][0])
    chon["cap_khuyen_nghi"] = chon["ma_luat"].map(lambda m: LUAT_CHON[m][1])
    # tính lại tỷ lệ từ số đếm để không làm tròn hai lần
    chon["ty_le_huy_hl"] = chon["so_huy_hl"] / chon["so_luot_hl"]
    chon["ty_le_huy_kt"] = chon["so_huy_kt"] / chon["so_luot_kt"]
    chon = chon.sort_values("ty_le_huy_hl", ascending=False)
    chon[["ma_luat", "ten_ngan", "neu_dieu_kien", "thi_du_doan", "so_luot_hl", "ty_le_tren_tong_hl",
          "ty_le_huy_hl", "so_luot_kt", "ty_le_huy_kt", "cap_khuyen_nghi"]].round(4).to_csv(
        KQ / "luat_chinh.csv", index=False, encoding="utf-8-sig")

    plt.rcParams.update({"font.family": "Arial", "font.size": 10})

    # Hình 06: tỷ lệ hủy của 8 luật chính, huấn luyện và kiểm tra
    fig, ax = plt.subplots(figsize=(11, 5.6))
    y = range(len(chon))[::-1]
    cao = 0.36
    ax.barh([i + cao / 2 for i in y], chon["ty_le_huy_hl"], height=cao, color=XANH,
            edgecolor="white", linewidth=2, label="Tập huấn luyện")
    ax.barh([i - cao / 2 for i in y], chon["ty_le_huy_kt"], height=cao, color=CAM,
            edgecolor="white", linewidth=2, label="Tập kiểm tra")
    for i, (_, r) in zip(y, chon.iterrows()):
        ax.text(max(r["ty_le_huy_hl"], r["ty_le_huy_kt"]) + 0.015, i,
                f"{r['ty_le_huy_hl']:.1%} / {r['ty_le_huy_kt']:.1%}   (n = {r['so_luot_hl']:,} / {r['so_luot_kt']:,})"
                .replace(",", "X").replace(".", ",").replace("X", "."),
                va="center", fontsize=9, color=CHU_PHU)
    ax.set_yticks(list(y))
    ax.set_yticklabels([f"{m} – {t}" for m, t in zip(chon["ma_luat"], chon["ten_ngan"])], color=CHU, fontsize=9)
    ax.axvline(d["is_canceled"].mean(), color="#999999", linewidth=1, linestyle="--")
    ax.text(d["is_canceled"].mean() + 0.005, len(chon) - 0.45, "Tỷ lệ hủy chung 37,1%", fontsize=8.5, color=CHU_PHU)
    ax.set_xlim(0, 1.62)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.xaxis.grid(True, color=LUOI, linewidth=0.8)
    dinh_dang_truc(ax)
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    ax.set_title("Tỷ lệ hủy của 8 luật NẾU… THÌ… được chọn (huấn luyện / kiểm tra)", loc="left", color=CHU, fontsize=12)
    fig.tight_layout()
    fig.savefig(HINH / "06_luat_chinh.png", dpi=200)
    plt.close(fig)

    # Hình 07: hồ sơ Non Refund so với phần còn lại
    dac_diem = ["City Hotel", "Phân khúc Groups", "Phân khúc Offline TA/TO", "Kênh TA/TO", "Đại lý mã 1",
                "Quốc gia = PRT", "Dòng trùng hoàn toàn", "Thuộc nhóm ≥ 10 dòng giống hệt",
                "Từng hủy trước đó", "Không có yêu cầu đặc biệt"]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    y = range(len(dac_diem))[::-1]
    ax.barh([i + cao / 2 for i in y], hs.loc[dac_diem, "non_refund"], height=cao, color=XANH,
            edgecolor="white", linewidth=2, label=f"Non Refund ({len(nr):,} lượt)".replace(",", "."))
    ax.barh([i - cao / 2 for i in y], hs.loc[dac_diem, "con_lai"], height=cao, color=CAM,
            edgecolor="white", linewidth=2, label=f"Không đặt cọc / Có hoàn tiền ({len(con_lai):,} lượt)".replace(",", "."))
    for i, k in zip(y, dac_diem):
        for dy, cot in [(cao / 2, "non_refund"), (-cao / 2, "con_lai")]:
            v = hs.loc[k, cot]
            ax.text(v + 0.01, i + dy, f"{v:.1%}".replace(".", ","), va="center", fontsize=8.5, color=CHU_PHU)
    ax.set_yticks(list(y))
    ax.set_yticklabels(dac_diem, color=CHU)
    ax.set_xlim(0, 1.12)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.xaxis.grid(True, color=LUOI, linewidth=0.8)
    dinh_dang_truc(ax)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=2, frameon=False, fontsize=9)
    ax.set_title("Hồ sơ lượt đặt Non Refund so với các lượt còn lại (% lượt đặt có đặc điểm)",
                 loc="left", color=CHU, fontsize=12)
    fig.tight_layout()
    fig.savefig(HINH / "07_non_refund.png", dpi=200)
    plt.close(fig)

    # Hình 08: tỷ lệ hủy theo lead_time – toàn bộ so với khi bỏ Non Refund
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for ten, mau in [("Toàn bộ", XANH), ("Không Non Refund", CAM)]:
        t = nhom[nhom["phan_tich"] == f"lead_time (ngày) – {ten}"]
        ax.plot(t["muc"], t["ty_le_huy"], color=mau, linewidth=2, marker="o", markersize=7,
                markeredgecolor="white", markeredgewidth=2, label=ten)
        cuoi = t.iloc[-1]
        ax.text(len(t) - 1 + 0.12, cuoi["ty_le_huy"], f"{cuoi['ty_le_huy']:.1%}".replace(".", ","),
                va="center", fontsize=9, color=CHU_PHU)
    ax.set_ylim(0, 0.8)
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.yaxis.grid(True, color=LUOI, linewidth=0.8)
    ax.set_xlabel("Số ngày đặt trước (lead_time)", color=CHU_PHU)
    dinh_dang_truc(ax)
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    ax.set_title("Tỷ lệ hủy theo số ngày đặt trước: toàn bộ và khi bỏ lượt Non Refund",
                 loc="left", color=CHU, fontsize=12)
    fig.tight_layout()
    fig.savefig(HINH / "08_huy_theo_lead_time.png", dpi=200)
    plt.close(fig)

    pd.set_option("display.width", 220)
    print(hs.to_string())
    print(nhom.to_string(index=False))
    print(chon[["ma_luat", "so_luot_hl", "ty_le_huy_hl", "ty_le_huy_kt"]].to_string(index=False))


if __name__ == "__main__":
    main()
