"""
Tao bieu do bo sung Chuong 1:
  (a) Ty le huy theo nhom thoi gian dat truoc (toan bo vs loai Non Refund)
  (b) ADR trung binh theo mua giua City Hotel va Resort Hotel
Nguon du lieu: 98_data/hotel_bookings_clean.csv (119.203 luot sach).
Dau ra:
  - 99_report/baocao_latex/figures/ch1_leadtime_mua_vu.pdf (vector)
  - 99_report/baocao_latex/figures/ch1_leadtime_mua_vu.png (300 dpi)
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)

ROOT = Path(__file__).resolve().parents[3]
DATA_PATH = ROOT / "98_data" / "hotel_bookings_clean.csv"
OUT_DIR = Path(__file__).resolve().parent


def fmt_vn(val: float, decimals: int = 1) -> str:
    return f"{val:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df_no_nr = df[df["deposit_type"] != "Non Refund"]

    bins = [-1, 0, 7, 13, 30, 90, 180, 365, 10000]
    labels = ["0", "1–7", "8–13", "14–30", "31–90", "91–180", "181–365", ">365"]
    df["lt_bin"] = pd.cut(df["lead_time"], bins=bins, labels=labels)
    df_no_nr = df[df["deposit_type"] != "Non Refund"].copy()

    all_rates = []
    nonr_rates = []
    print("=== Ty le huy theo lead_time ===")
    for lb in labels:
        g_all = df[df["lt_bin"] == lb]
        g_nr = df_no_nr[df_no_nr["lt_bin"] == lb]
        r_all = g_all["is_canceled"].mean() * 100.0
        r_nr = g_nr["is_canceled"].mean() * 100.0
        all_rates.append(r_all)
        nonr_rates.append(r_nr)
        print(
            f"  {lb:>7}: Toan bo n={len(g_all):6,} ({r_all:5.2f}%) | "
            f"Bo Non Refund n={len(g_nr):6,} ({r_nr:5.2f}%)"
        )

    # Panel (b): ADR theo mua giua City va Resort
    season_order = ["Xuan", "He", "Thu", "Dong"]
    season_labels = ["Xuân\n(T3–5)", "Hè\n(T6–8)", "Thu\n(T9–11)", "Đông\n(T12–2)"]
    city_adr, resort_adr = [], []
    print("\n=== ADR va ty le huy theo mua ===")
    for s in season_order:
        sub = df[df["season"] == s]
        c_sub = sub[sub["hotel"] == "City Hotel"]
        r_sub = sub[sub["hotel"] == "Resort Hotel"]
        c_adr = c_sub["adr"].mean()
        r_adr = r_sub["adr"].mean()
        city_adr.append(c_adr)
        resort_adr.append(r_adr)
        print(
            f"  {s:4}: n={len(sub):6,}, huy={sub['is_canceled'].mean()*100:5.2f}%, "
            f"ADR chung={sub['adr'].mean():6.2f}, City={c_adr:6.2f}, Resort={r_adr:6.2f}"
        )

    # Ve hinh
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]
    plt.rcParams["axes.edgecolor"] = "#444444"
    plt.rcParams["axes.linewidth"] = 0.8

    COL_VERM = "#D55E00"
    COL_BLUE = "#0072B2"
    COL_TEAL = "#009E73"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4), gridspec_kw={"width_ratios": [1.22, 1.0]})
    fig.patch.set_facecolor("white")

    # Panel (a)
    x1 = np.arange(len(labels))
    ax1.plot(x1, all_rates, marker="o", linewidth=2.0, markersize=6, color=COL_VERM, label="Toàn bộ tập sạch (n = 119.203)")
    ax1.plot(x1, nonr_rates, marker="s", linewidth=2.0, markersize=6, linestyle="--", color=COL_BLUE, label="Loại Non Refund (n = 104.617)")

    for i, (ra, rn) in enumerate(zip(all_rates, nonr_rates)):
        dy_a = 2.6 if i not in (0, 1) else 2.8
        dy_n = -5.5 if i >= 4 else -5.2
        if i in (0, 1, 2):
            ax1.text(i, ra + 2.5, f"{fmt_vn(ra, 1)}%", ha="center", va="bottom", fontsize=8.2, color=COL_VERM, fontweight="bold")
        else:
            ax1.text(i, ra + dy_a, f"{fmt_vn(ra, 1)}%", ha="center", va="bottom", fontsize=8.2, color=COL_VERM, fontweight="bold")
            ax1.text(i, rn + dy_n, f"{fmt_vn(rn, 1)}%", ha="center", va="top", fontsize=8.2, color=COL_BLUE, fontweight="bold")

    ax1.set_xticks(x1)
    ax1.set_xticklabels(labels, fontsize=8.8)
    ax1.set_xlabel("Khoảng thời gian đặt trước (ngày)", fontsize=9.8)
    ax1.set_ylabel("Tỷ lệ hủy phòng (%)", fontsize=9.8)
    ax1.set_ylim(0, 80)
    ax1.set_title("(a) Tỷ lệ hủy theo thời gian đặt trước và ảnh hưởng Non Refund", fontsize=10.2, fontweight="bold", pad=10)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=8.5, loc="upper left")

    # Panel (b)
    x2 = np.arange(len(season_order))
    w = 0.35
    b_city = ax2.bar(x2 - w / 2, city_adr, width=w, color=COL_BLUE, edgecolor="white", label="City Hotel")
    b_res = ax2.bar(x2 + w / 2, resort_adr, width=w, color=COL_TEAL, edgecolor="white", label="Resort Hotel")

    for b in b_city:
        val = b.get_height()
        ax2.text(b.get_x() + b.get_width() / 2, val + 2.5, fmt_vn(val, 1), ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=COL_BLUE)
    for b in b_res:
        val = b.get_height()
        ax2.text(b.get_x() + b.get_width() / 2, val + 2.5, fmt_vn(val, 1), ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=COL_TEAL)

    ax2.set_xticks(x2)
    ax2.set_xticklabels(season_labels, fontsize=9.2)
    ax2.set_ylabel("Giá phòng trung bình ADR (EUR/đêm)", fontsize=9.8)
    ax2.set_ylim(0, 185)
    ax2.set_title("(b) Biến động ADR theo mùa giữa City và Resort Hotel", fontsize=10.2, fontweight="bold", pad=10)
    ax2.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(frameon=False, fontsize=8.8, loc="upper right")

    plt.tight_layout(w_pad=2.0)
    out_pdf = OUT_DIR / "ch1_leadtime_mua_vu.pdf"
    out_png = OUT_DIR / "ch1_leadtime_mua_vu.png"
    fig.savefig(out_pdf, bbox_inches="tight")
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\nDa luu: {out_pdf}\nDa luu: {out_png}")


if __name__ == "__main__":
    main()
