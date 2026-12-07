"""
Tao bieu do EDA tong quan bo du lieu sach cho Muc 4.1 (Chuong 4).
Nguon du lieu: 98_data/hotel_bookings_clean.csv (119.203 luot dat sach).
Dau ra:
  - 99_report/baocao_latex/figures/ch4_eda_tong_quan.pdf (vector)
  - 99_report/baocao_latex/figures/ch4_eda_tong_quan.png (300 dpi)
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


def fmt_int(v: int) -> str:
    return f"{v:,}".replace(",", ".")


def fmt_pct(v: float) -> str:
    return f"{v:.1f}%".replace(".", ",")


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    overall = df["is_canceled"].mean() * 100.0

    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]
    plt.rcParams["axes.edgecolor"] = "#444444"
    plt.rcParams["axes.linewidth"] = 0.8

    COL_BLUE = "#0072B2"
    COL_VERM = "#D55E00"
    COL_TEAL = "#009E73"
    COL_AMBER = "#E69F00"
    COL_GRAY = "#4D4D4D"

    fig, axes = plt.subplots(2, 2, figsize=(11.4, 7.6))
    fig.patch.set_facecolor("white")

    # --- (a) Ty le huy theo deposit_type ---
    ax = axes[0, 0]
    dep_order = ["Non Refund", "No Deposit", "Refundable"]
    dep_stats = df.groupby("deposit_type")["is_canceled"].agg(["count", "mean"]).loc[dep_order]
    rates = dep_stats["mean"].values * 100.0
    counts = dep_stats["count"].values
    colors_a = [COL_VERM, COL_BLUE, COL_TEAL]
    bars = ax.bar(dep_order, rates, width=0.52, color=colors_a, edgecolor="white")
    ax.axhline(overall, color=COL_GRAY, ls="--", lw=1.0, label=f"TB toàn tập ({fmt_pct(overall)})")
    for b, r, c in zip(bars, rates, counts):
        ax.text(
            b.get_x() + b.get_width() / 2,
            r + 2.5,
            f"{fmt_pct(r)}\n(n={fmt_int(int(c))})",
            ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#222222",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.82),
        )
    ax.set_ylim(0, 118)
    ax.set_ylabel("Tỷ lệ hủy (%)", fontsize=9.5)
    ax.set_title("(a) Tỷ lệ hủy theo loại đặt cọc (deposit_type)", fontsize=10, fontweight="bold", pad=8)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.grid(axis="y", ls=":", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # --- (b) Ty le huy theo so yeu cau dac biet ---
    ax = axes[0, 1]
    sr = df["total_of_special_requests"].clip(upper=4)
    sr_stats = df.assign(sr_grp=sr).groupby("sr_grp")["is_canceled"].agg(["count", "mean"])
    labels_b = ["0", "1", "2", "3", "≥ 4"]
    rates_b = sr_stats["mean"].values * 100.0
    counts_b = sr_stats["count"].values
    colors_b = [COL_VERM if r > overall else COL_BLUE for r in rates_b]
    bars = ax.bar(labels_b, rates_b, width=0.56, color=colors_b, edgecolor="white")
    ax.axhline(overall, color=COL_GRAY, ls="--", lw=1.0, label=f"TB toàn tập ({fmt_pct(overall)})")
    for b, r, c in zip(bars, rates_b, counts_b):
        ax.text(
            b.get_x() + b.get_width() / 2,
            r + 1.5,
            f"{fmt_pct(r)}\n({fmt_int(int(c))})",
            ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#222222",
        )
    ax.set_ylim(0, 60)
    ax.set_xlabel("Số yêu cầu đặc biệt (total_of_special_requests)", fontsize=9)
    ax.set_ylabel("Tỷ lệ hủy (%)", fontsize=9.5)
    ax.set_title("(b) Tỷ lệ hủy giảm mạnh theo số yêu cầu đặc biệt", fontsize=10, fontweight="bold", pad=8)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.grid(axis="y", ls=":", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # --- (c) Ty le huy theo customer_type ---
    ax = axes[1, 0]
    ct_order = ["Transient", "Contract", "Transient-Party", "Group"]
    ct_stats = df.groupby("customer_type")["is_canceled"].agg(["count", "mean"]).loc[ct_order]
    rates_c = ct_stats["mean"].values * 100.0
    counts_c = ct_stats["count"].values
    colors_c = [COL_VERM if r > overall else COL_BLUE for r in rates_c]
    bars = ax.bar(ct_order, rates_c, width=0.52, color=colors_c, edgecolor="white")
    ax.axhline(overall, color=COL_GRAY, ls="--", lw=1.0, label=f"TB toàn tập ({fmt_pct(overall)})")
    for b, r, c in zip(bars, rates_c, counts_c):
        ax.text(
            b.get_x() + b.get_width() / 2,
            r + 1.5,
            f"{fmt_pct(r)}\n({fmt_int(int(c))})",
            ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#222222",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.82),
        )
    ax.set_ylim(0, 54)
    ax.set_ylabel("Tỷ lệ hủy (%)", fontsize=9.5)
    ax.set_title("(c) Tỷ lệ hủy theo loại khách hàng (customer_type)", fontsize=10, fontweight="bold", pad=8)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.grid(axis="y", ls=":", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # --- (d) Dau hieu ro ri thong tin: assigned_room_type & parking ---
    ax = axes[1, 1]
    diff_room = df["assigned_room_type"] != df["reserved_room_type"]
    has_park = df["required_car_parking_spaces"] > 0
    labels_d = [
        "Phòng giao =\nPhòng đặt",
        "Phòng giao ≠\nPhòng đặt",
        "Không yêu cầu\nchỗ đỗ xe",
        "Có ≥ 1 chỗ\nđỗ xe",
    ]
    groups_d = [
        df.loc[~diff_room, "is_canceled"],
        df.loc[diff_room, "is_canceled"],
        df.loc[~has_park, "is_canceled"],
        df.loc[has_park, "is_canceled"],
    ]
    rates_d = [g.mean() * 100.0 for g in groups_d]
    counts_d = [len(g) for g in groups_d]
    colors_d = [COL_AMBER, COL_TEAL, COL_AMBER, COL_TEAL]
    bars = ax.bar(labels_d, rates_d, width=0.52, color=colors_d, edgecolor="white")
    ax.axhline(overall, color=COL_GRAY, ls="--", lw=1.0, label=f"TB toàn tập ({fmt_pct(overall)})")
    for b, r, c in zip(bars, rates_d, counts_d):
        ax.text(
            b.get_x() + b.get_width() / 2,
            r + 1.4,
            f"{fmt_pct(r)}\n({fmt_int(int(c))})",
            ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#222222",
        )
    ax.set_ylim(0, 54)
    ax.set_ylabel("Tỷ lệ hủy (%)", fontsize=9.5)
    ax.set_title("(d) Kiểm tra dấu hiệu rò rỉ hậu kiểm trên hai thuộc tính", fontsize=10, fontweight="bold", pad=8)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.grid(axis="y", ls=":", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout(pad=1.6)
    out_pdf = OUT_DIR / "ch4_eda_tong_quan.pdf"
    out_png = OUT_DIR / "ch4_eda_tong_quan.png"
    fig.savefig(out_pdf, bbox_inches="tight")
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_pdf} and {out_png}")
    for lbl, r, c in zip(labels_d, rates_d, counts_d):
        print(" ", lbl.replace("\n", " "), f"n={c:,}, cancel={r:.2f}%")


if __name__ == "__main__":
    main()
