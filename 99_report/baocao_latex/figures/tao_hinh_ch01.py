"""
Tao bieu do thuc trang huy phong va that thu doanh thu uoc tinh cho Chuong 1.
Nguon du lieu: 98_data/hotel_bookings_clean.csv (119.203 luot dat sach).
Dau ra:
  - 99_report/baocao_latex/figures/ch1_thuc_trang_huy_doanh_thu.pdf (vector)
  - 99_report/baocao_latex/figures/ch1_thuc_trang_huy_doanh_thu.png (300 dpi)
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


def fmt_vn(val: float, decimals: int = 2) -> str:
    return f"{val:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    n_total = len(df)
    overall_cancel = df["is_canceled"].mean() * 100.0

    # --- Panel (a): Doanh thu thuc thu vs mat do huy theo loai khach san ---
    hotels = ["City Hotel", "Resort Hotel"]
    rev_realized = []
    rev_lost = []
    cancel_rates_h = []
    lost_shares = []

    print(f"Tong so luot sach: {n_total:,} | Ty le huy chung: {overall_cancel:.2f}%")
    for h in hotels:
        sub = df[df["hotel"] == h]
        r_ok = sub.loc[sub["is_canceled"] == 0, "revenue_est"].sum() / 1e6
        r_lost = sub.loc[sub["is_canceled"] == 1, "revenue_est"].sum() / 1e6
        c_rate = sub["is_canceled"].mean() * 100.0
        l_share = r_lost / (r_ok + r_lost) * 100.0
        rev_realized.append(r_ok)
        rev_lost.append(r_lost)
        cancel_rates_h.append(c_rate)
        lost_shares.append(l_share)
        print(
            f"  {h}: n={len(sub):,} ({len(sub)/n_total*100:.2f}%), "
            f"huy={c_rate:.2f}%, DT thuc={r_ok:.2f}M, DT mat={r_lost:.2f}M ({l_share:.2f}%)"
        )

    tot_ok = sum(rev_realized)
    tot_lost = sum(rev_lost)
    print(
        f"  TONG: DT thuc={tot_ok:.2f}M, DT mat={tot_lost:.2f}M "
        f"({tot_lost/(tot_ok+tot_lost)*100:.2f}% tiem nang {tot_ok+tot_lost:.2f}M)"
    )

    # --- Panel (b): Ty le huy theo 5 phan khuc thi truong chinh (n >= 5.000) ---
    seg_stats = (
        df.groupby("market_segment", as_index=False)
        .agg(n=("is_canceled", "size"), cancel_rate=("is_canceled", lambda s: s.mean() * 100.0))
    )
    main_segs = seg_stats[seg_stats["n"] >= 5000].sort_values("cancel_rate", ascending=True)
    print("\nPhan khuc thi truong chinh (n >= 5.000):")
    for _, row in main_segs.sort_values("cancel_rate", ascending=False).iterrows():
        print(
            f"  {row['market_segment']}: n={int(row['n']):,} "
            f"({row['n']/n_total*100:.2f}%), huy={row['cancel_rate']:.2f}%"
        )

    # --- Cau hinh font tieng Viet & bang mau Okabe-Ito ---
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]
    plt.rcParams["axes.edgecolor"] = "#444444"
    plt.rcParams["axes.linewidth"] = 0.8

    COL_BLUE = "#0072B2"       # Thuc thu / nguy co thap hon TB
    COL_VERMILION = "#D55E00"  # Mat do huy / nguy co vuot TB
    COL_TEAL = "#009E73"       # Muc thap (Direct/Corporate)
    COL_GRAY = "#4D4D4D"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"width_ratios": [1.0, 1.18]})
    fig.patch.set_facecolor("white")

    # ---- VE PANEL (a) ----
    x = np.arange(len(hotels))
    w = 0.34
    bars_ok = ax1.bar(x - w / 2, rev_realized, width=w, color=COL_BLUE, edgecolor="white", label="Giá trị từ lượt lưu trú")
    bars_lost = ax1.bar(x + w / 2, rev_lost, width=w, color=COL_VERMILION, edgecolor="white", label="Giá trị tiềm năng gắn với lượt hủy")

    for i, b in enumerate(bars_ok):
        val = b.get_height()
        ax1.text(
            b.get_x() + b.get_width() / 2,
            val + 0.35,
            f"{fmt_vn(val, 2)}",
            ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=COL_BLUE
        )
    for i, b in enumerate(bars_lost):
        val = b.get_height()
        ax1.text(
            b.get_x() + b.get_width() / 2,
            val + 0.35,
            f"{fmt_vn(val, 2)}\n({fmt_vn(lost_shares[i], 1)}%)",
            ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=COL_VERMILION
        )

    ax1.set_xticks(x)
    ax1.set_xticklabels(
        [
            f"City Hotel\n(tỷ lệ hủy {fmt_vn(cancel_rates_h[0], 2)}%)",
            f"Resort Hotel\n(tỷ lệ hủy {fmt_vn(cancel_rates_h[1], 2)}%)",
        ],
        fontsize=9.5,
    )
    ax1.set_ylabel("Doanh thu phòng ước tính (triệu EUR)", fontsize=10)
    ax1.set_ylim(0, 19.0)
    ax1.set_title("(a) Giá trị doanh thu phòng ước tính theo trạng thái hủy", fontsize=10.5, fontweight="bold", pad=10)
    ax1.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(frameon=False, fontsize=8.8, loc="upper right")

    # ---- VE PANEL (b) ----
    y_pos = np.arange(len(main_segs))
    seg_names = main_segs["market_segment"].tolist()
    seg_rates = main_segs["cancel_rate"].tolist()
    seg_counts = main_segs["n"].tolist()

    bar_colors = [
        COL_VERMILION if r >= overall_cancel else (COL_TEAL if r < 20.0 else COL_BLUE)
        for r in seg_rates
    ]
    bars_seg = ax2.barh(y_pos, seg_rates, height=0.58, color=bar_colors, edgecolor="white", zorder=3)
    ax2.axvline(overall_cancel, color=COL_GRAY, linestyle="--", linewidth=1.25, zorder=2)
    ax2.text(
        overall_cancel + 2.0,
        -0.12,
        f"Trung bình toàn tập: {fmt_vn(overall_cancel, 2)}%",
        fontsize=8.5, color=COL_GRAY, va="center", ha="left", zorder=5,
        bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor="#CCCCCC", alpha=0.95),
    )

    for b, rate, cnt in zip(bars_seg, seg_rates, seg_counts):
        cnt_str = f"{int(cnt):,}".replace(",", ".")
        ax2.text(
            rate + 1.2,
            b.get_y() + b.get_height() / 2,
            f"{fmt_vn(rate, 2)}% (n = {cnt_str})",
            va="center", ha="left", fontsize=9.0, color="#222222", zorder=5,
            bbox=dict(boxstyle="square,pad=0.10", facecolor="white", edgecolor="none", alpha=0.88),
        )

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(seg_names, fontsize=9.5)
    ax2.set_xlabel("Tỷ lệ hủy phòng (%)", fontsize=10)
    ax2.set_xlim(0, 88)
    ax2.set_title("(b) Tỷ lệ hủy phòng theo 5 phân khúc thị trường chính", fontsize=10.5, fontweight="bold", pad=10)
    ax2.xaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(w_pad=2.2)
    out_pdf = OUT_DIR / "ch1_thuc_trang_huy_doanh_thu.pdf"
    out_png = OUT_DIR / "ch1_thuc_trang_huy_doanh_thu.png"
    fig.savefig(out_pdf, bbox_inches="tight")
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\nDa luu: {out_pdf}\nDa luu: {out_png}")


if __name__ == "__main__":
    main()
