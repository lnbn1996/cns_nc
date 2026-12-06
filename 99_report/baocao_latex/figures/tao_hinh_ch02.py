"""
Tao bieu do va thong ke mo ta co so du lieu cho Chuong 2:
  - Phan bo lech phai cua lead_time va adr
  - Chenh lech thang do 5 bien gom nhom truoc chuan hoa z-score
  - Tinh phi tuyen va giao cat ADR theo 12 thang lich giua City Hotel va Resort Hotel
  - In bang thong ke mo ta va mien gia tri 35 cot cua tap sach.
Nguon du lieu: 98_data/hotel_bookings_clean.csv (119.203 luot sach).
Dau ra:
  - 99_report/baocao_latex/figures/ch2_phan_bo_thang_do.pdf (vector)
  - 99_report/baocao_latex/figures/ch2_phan_bo_thang_do.png (300 dpi)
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


def main() -> None:
    df = pd.read_csv(DATA_PATH)

    num_cols = [
        "lead_time", "adr", "total_nights", "total_guests",
        "total_of_special_requests", "previous_cancellations",
        "booking_changes", "days_in_waiting_list", "revenue_est",
    ]
    print("=== Thong ke mo ta bien dinh luong chinh (N = 119.203) ===")
    for col in num_cols:
        s = df[col]
        print(
            f"{col:26s} | mean={s.mean():8.2f} | sd={s.std():8.2f} | "
            f"min={s.min():6.2f} | q25={s.quantile(0.25):7.2f} | "
            f"med={s.median():7.2f} | q75={s.quantile(0.75):7.2f} | "
            f"max={s.max():8.2f} | skew={s.skew():5.2f}"
        )

    print("\n=== ADR theo 12 thang lich (City vs Resort) ===")
    m_city = df[df["hotel"] == "City Hotel"].groupby("arrival_month_num")["adr"].mean()
    m_resort = df[df["hotel"] == "Resort Hotel"].groupby("arrival_month_num")["adr"].mean()
    for m in range(1, 13):
        print(f"  Thang {m:2d}: City={m_city[m]:6.2f} | Resort={m_resort[m]:6.2f} | Diff(R-C)={m_resort[m]-m_city[m]:+6.2f}")

    # Cau hinh matplotlib
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]
    plt.rcParams["axes.edgecolor"] = "#444444"
    plt.rcParams["axes.linewidth"] = 0.8

    COL_BLUE = "#0072B2"
    COL_VERM = "#D55E00"
    COL_TEAL = "#009E73"
    COL_AMBER = "#E69F00"

    fig, axes = plt.subplots(2, 2, figsize=(11.4, 8.0))
    fig.patch.set_facecolor("white")

    # (a) Histogram lead_time (0-500 ngay, 99.6% du lieu)
    ax = axes[0, 0]
    lt_ok = df.loc[df["is_canceled"] == 0, "lead_time"].clip(upper=500)
    lt_can = df.loc[df["is_canceled"] == 1, "lead_time"].clip(upper=500)
    bins_lt = np.linspace(0, 500, 35)
    ax.hist(lt_ok, bins=bins_lt, alpha=0.62, color=COL_BLUE, edgecolor="white", label="Không hủy (TV = 45 ngày)")
    ax.hist(lt_can, bins=bins_lt, alpha=0.58, color=COL_VERM, edgecolor="white", label="Bị hủy (TV = 113 ngày)")
    ax.set_xlabel("Thời gian đặt trước lead_time (ngày, cắt ngưỡng 500)", fontsize=9.2)
    ax.set_ylabel("Số lượt đặt phòng", fontsize=9.2)
    ax.set_title("(a) Phân bố lệch phải của lead_time theo trạng thái hủy", fontsize=10.0, fontweight="bold", pad=8)
    ax.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=8.4, loc="upper right")

    # (b) Histogram ADR (0-350 EUR) theo khach san
    ax = axes[0, 1]
    adr_city = df.loc[df["hotel"] == "City Hotel", "adr"].clip(upper=350)
    adr_res = df.loc[df["hotel"] == "Resort Hotel", "adr"].clip(upper=350)
    bins_adr = np.linspace(0, 350, 36)
    ax.hist(adr_city, bins=bins_adr, alpha=0.60, color=COL_BLUE, edgecolor="white", label="City Hotel (TB = 105,4 EUR)")
    ax.hist(adr_res, bins=bins_adr, alpha=0.58, color=COL_TEAL, edgecolor="white", label="Resort Hotel (TB = 95,0 EUR)")
    ax.set_xlabel("Giá phòng trung bình mỗi đêm ADR (EUR, cắt ngưỡng 350)", fontsize=9.2)
    ax.set_ylabel("Số lượt đặt phòng", fontsize=9.2)
    ax.set_title("(b) Phân bố ADR lệch phải theo loại hình khách sạn", fontsize=10.0, fontweight="bold", pad=8)
    ax.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=8.4, loc="upper right")

    # (c) Chenh lech thang do 5 bien gom nhom (truc log1p de hien thi ro)
    ax = axes[1, 0]
    clust_cols = ["lead_time", "adr", "total_nights", "total_guests", "total_of_special_requests"]
    clust_labels = ["lead_time\n(0–737)", "adr\n(0–510)", "total_nights\n(0–69)", "total_guests\n(1–55)", "special_req\n(0–5)"]
    max_vals = [df[c].max() for c in clust_cols]
    p95_vals = [df[c].quantile(0.95) for c in clust_cols]
    x_c = np.arange(len(clust_cols))
    w = 0.36
    b1 = ax.bar(x_c - w / 2, max_vals, width=w, color=COL_AMBER, edgecolor="white", label="Giá trị lớn nhất (Max)")
    b2 = ax.bar(x_c + w / 2, p95_vals, width=w, color=COL_BLUE, edgecolor="white", label="Phân vị 95% (P95)")
    ax.set_yscale("log")
    ax.set_ylim(0.8, 1600)
    for b in b1:
        v = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, v * 1.12, f"{v:.0f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#996300")
    for b in b2:
        v = b.get_height()
        ax.text(b.get_x() + b.get_width() / 2, v * 1.12, f"{v:.0f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=COL_BLUE)
    ax.set_xticks(x_c)
    ax.set_xticklabels(clust_labels, fontsize=8.4)
    ax.set_ylabel("Giá trị gốc (thang logarit)", fontsize=9.2)
    ax.set_title("(c) Chênh lệch thang đo 5 biến gom nhóm (lý do chuẩn hóa z-score)", fontsize=10.0, fontweight="bold", pad=8)
    ax.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=8.4, loc="upper right")

    # (d) Duong ADR theo 12 thang lich (phi tuyen va giao cat mua He)
    ax = axes[1, 1]
    months = np.arange(1, 13)
    ax.plot(months, [m_city[m] for m in months], marker="o", linewidth=2.0, markersize=5.5, color=COL_BLUE, label="City Hotel")
    ax.plot(months, [m_resort[m] for m in months], marker="s", linewidth=2.0, markersize=5.5, color=COL_TEAL, label="Resort Hotel")
    ax.axvspan(6.6, 8.4, color=COL_VERM, alpha=0.10, label="Giai đoạn Resort vượt City (T7–T8)")
    ax.annotate(
        "Đỉnh T8:\n186,8 EUR",
        xy=(8, m_resort[8]), xytext=(9.1, 176),
        arrowprops=dict(arrowstyle="->", color=COL_TEAL, lw=1.1),
        fontsize=8.3, fontweight="bold", color=COL_TEAL,
    )
    ax.set_xticks(months)
    ax.set_xticklabels([f"T{m}" for m in months], fontsize=8.6)
    ax.set_xlabel("Tháng lịch trong năm (gộp 2015–2017)", fontsize=9.2)
    ax.set_ylabel("ADR trung bình (EUR/đêm)", fontsize=9.2)
    ax.set_ylim(35, 210)
    ax.set_title("(d) Quan hệ phi tuyến & đảo chiều ADR theo tháng giữa 2 khách sạn", fontsize=10.0, fontweight="bold", pad=8)
    ax.yaxis.grid(True, linestyle="--", alpha=0.35, color="#888888")
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=8.2, loc="upper left")

    plt.tight_layout(h_pad=2.2, w_pad=2.0)
    out_pdf = OUT_DIR / "ch2_phan_bo_thang_do.pdf"
    out_png = OUT_DIR / "ch2_phan_bo_thang_do.png"
    fig.savefig(out_pdf, bbox_inches="tight")
    fig.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\nDa luu: {out_pdf}\nDa luu: {out_png}")

    # In trung vi lead_time theo trang thai huy de khop chu thich panel (a)
    print("\nTrung vi lead_time: khong huy =", df.loc[df["is_canceled"]==0, "lead_time"].median(),
          "| bi huy =", df.loc[df["is_canceled"]==1, "lead_time"].median())


if __name__ == "__main__":
    main()
