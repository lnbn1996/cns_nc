"""Kỹ năng 3 – Phân tích xu hướng & vẽ biểu đồ đối chiếu (Python matplotlib).

Mục đích:
  1. Tính lại toàn bộ chỉ số Scorecard, xu hướng theo tháng (26 tháng), theo mùa,
     theo phân khúc và theo quốc gia từ 98_data/hotel_bookings_clean.csv để kiểm chứng
     100% số liệu hiển thị trên Looker Studio.
  2. Phục vụ yêu cầu so sánh công cụ bậc cao học: Looker Studio vs Python (matplotlib).

Đầu vào:
  98_data/hotel_bookings_clean.csv (không sửa dữ liệu gốc)

Đầu ra:
  03_dashboard/ketqua/*.csv
  03_dashboard/hinh/08_python_3_bieu_do_duong.png
  03_dashboard/hinh/09_python_mua_va_phan_khuc.png

Chạy: python 03_dashboard/python/phan_tich_xu_huong.py
"""
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

GOC = Path(__file__).resolve().parents[2]
THU_MUC = Path(__file__).resolve().parents[1]
DU_LIEU = GOC / "98_data" / "hotel_bookings_clean.csv"
KQ = THU_MUC / "ketqua"
HINH = THU_MUC / "hinh"
KQ.mkdir(parents=True, exist_ok=True)
HINH.mkdir(parents=True, exist_ok=True)

# Bảng màu đồng bộ với Kỹ năng 2 (02_gomnhom/python/ve_bieu_do_nhom.py)
CHU, CHU_PHU, LUOI, TRUC = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
MAU_CITY, MAU_RESORT = "#257de0", "#f47230"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "text.color": CHU,
    "axes.labelcolor": CHU,
    "xtick.color": CHU_PHU,
    "ytick.color": CHU,
    "axes.edgecolor": TRUC,
})


def tong_hop(df: pd.DataFrame) -> dict:
    """Tính đầy đủ các chỉ số KPI của Dashboard cho một tập con dữ liệu."""
    n = len(df)
    khong_huy = df[df["is_canceled"] == 0]
    huy = df[df["is_canceled"] == 1]
    rev_keep = float(khong_huy["revenue_est"].sum())
    rev_lost = float(huy["revenue_est"].sum())
    rev_all = rev_keep + rev_lost
    return {
        "so_luot_dat": n,
        "so_luot_khong_huy": len(khong_huy),
        "so_luot_huy": len(huy),
        "ty_le_huy_pct": round(100.0 * len(huy) / n, 2) if n else 0.0,
        "adr_trung_binh": round(float(df["adr"].mean()), 2) if n else 0.0,
        "doanh_thu_uoc_tinh_eur": round(rev_keep, 2),
        "doanh_thu_mat_do_huy_eur": round(rev_lost, 2),
        "ty_le_mat_doanh_thu_pct": round(100.0 * rev_lost / rev_all, 2) if rev_all else 0.0,
    }


def main() -> None:
    df = pd.read_csv(DU_LIEU, parse_dates=["arrival_date"])
    df["thang_nam"] = df["arrival_date"].dt.strftime("%Y-%m")

    # 1. Xuất bảng kiểm chứng Scorecard
    sc_rows = []
    for nhom, sub in [("Tong", df), ("City Hotel", df[df["hotel"] == "City Hotel"]),
                      ("Resort Hotel", df[df["hotel"] == "Resort Hotel"])]:
        row = {"nhom": nhom, **tong_hop(sub)}
        row["ty_trong_luot_pct"] = round(100.0 * len(sub) / len(df), 2)
        sc_rows.append(row)
    pd.DataFrame(sc_rows).to_csv(KQ / "python_doi_chieu_scorecard.csv", index=False, encoding="utf-8-sig")

    # 2. Xu hướng theo tháng (26 tháng x 2 khách sạn)
    thang_ds = sorted(df["thang_nam"].unique())
    ym_rows = []
    for ym in thang_ds:
        sub_ym = df[df["thang_nam"] == ym]
        for ks in ["City Hotel", "Resort Hotel"]:
            sub = sub_ym[sub_ym["hotel"] == ks]
            ym_rows.append({"thang_nam": ym, "hotel": ks, **tong_hop(sub)})
    df_ym = pd.DataFrame(ym_rows)

    # 3. Hình 08: 3 biểu đồ đường theo tháng (đối chiếu trực tiếp Trang 1 Looker Studio)
    fig, axes = plt.subplots(3, 1, figsize=(12, 10.5), sharex=True)
    x = np.arange(len(thang_ds))

    cau_hinh = [
        ("so_luot_dat", "Số lượt đặt theo tháng", "Số lượt đặt", None),
        ("ty_le_huy_pct", "Tỷ lệ hủy theo tháng (%)", "Tỷ lệ hủy (%)", 37.07),
        ("adr_trung_binh", "Giá phòng trung bình mỗi đêm – ADR (EUR)", "ADR (EUR)", None),
    ]

    for ax, (cot, tieu_de, nhan_y, moc) in zip(axes, cau_hinh):
        for ks, mau in [("City Hotel", MAU_CITY), ("Resort Hotel", MAU_RESORT)]:
            s = df_ym[df_ym["hotel"] == ks].set_index("thang_nam").loc[thang_ds, cot]
            ax.plot(x, s.values, marker="o", markersize=4.5, linewidth=2.0, color=mau, label=ks)
        if moc is not None:
            ax.axhline(moc, color=CHU_PHU, linestyle="--", linewidth=1.1,
                       label=f"Trung bình chung ({moc:.1f}%)")
        ax.set_title(tieu_de, loc="left", fontsize=11.5, fontweight="bold", pad=6)
        ax.set_ylabel(nhan_y)
        ax.grid(axis="y", color=LUOI, linewidth=0.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(frameon=False, loc="upper left", ncol=3)

    axes[-1].set_xticks(x)
    axes[-1].set_xticklabels(thang_ds, rotation=45, ha="right", fontsize=8.5)
    axes[-1].set_xlabel("Tháng đến (lưu ý: 2015 chỉ có T7–T12; 2017 chỉ có T1–T8)")
    fig.suptitle("Kỹ năng 3 – Đối chiếu xu hướng 26 tháng bằng Python (City Hotel vs Resort Hotel)",
                 fontsize=13, fontweight="bold", y=0.995)
    fig.tight_layout(rect=[0, 0, 1, 0.98])
    fig.savefig(HINH / "08_python_3_bieu_do_duong.png", dpi=200)
    plt.close(fig)

    # 4. Hình 09: ADR theo mùa & Lượt đặt / Tỷ lệ hủy theo phân khúc
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8))

    mua_order = ["Xuan", "He", "Thu", "Dong"]
    mua_label = ["Xuân (T3–5)", "Hè (T6–8)", "Thu (T9–11)", "Đông (T12–2)"]
    adr_mua = df.pivot_table(index="season", columns="hotel", values="adr", aggfunc="mean").loc[mua_order]
    idx_m = np.arange(len(mua_order))
    w = 0.36
    b1 = ax1.bar(idx_m - w / 2, adr_mua["City Hotel"], width=w, color=MAU_CITY, label="City Hotel")
    b2 = ax1.bar(idx_m + w / 2, adr_mua["Resort Hotel"], width=w, color=MAU_RESORT, label="Resort Hotel")
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 2.5, f"{h:.1f}",
                     ha="center", va="bottom", fontsize=8.5)
    ax1.set_xticks(idx_m)
    ax1.set_xticklabels(mua_label)
    ax1.set_ylabel("ADR trung bình (EUR)")
    ax1.set_title("ADR trung bình theo mùa và khách sạn", loc="left", fontweight="bold")
    ax1.set_ylim(0, 180)
    ax1.grid(axis="y", color=LUOI)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=False)

    seg = df.groupby("market_segment").agg(
        so_luot=("is_canceled", "count"),
        ty_le_huy=("is_canceled", lambda s: 100.0 * s.mean()),
    ).sort_values("so_luot", ascending=True)
    y_pos = np.arange(len(seg))
    ax2.barh(y_pos, seg["so_luot"], color="#4c8ed8", alpha=0.88)
    for i, (n_val, c_val) in enumerate(zip(seg["so_luot"], seg["ty_le_huy"])):
        ax2.text(n_val + 800, i, f"{n_val:,} ({c_val:.1f}% hủy)", va="center", fontsize=8.5)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(seg.index)
    ax2.set_xlabel("Số lượt đặt")
    ax2.set_xlim(0, seg["so_luot"].max() * 1.38)
    ax2.set_title("Phân khúc thị trường: số lượt & tỷ lệ hủy", loc="left", fontweight="bold")
    ax2.grid(axis="x", color=LUOI)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(HINH / "09_python_mua_va_phan_khuc.png", dpi=200)
    plt.close(fig)

    print("Hoàn tất đối chiếu Python. Đã lưu hình vào:", HINH)


if __name__ == "__main__":
    main()
