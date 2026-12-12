"""
Tao bieu do doi chieu xu huong khao sat nguoi Viet va Hotel Booking Demand (Muc 4.10.3, Chuong 4).
Nguon so lieu: 06_khaosat/ketqua/doi_chieu_khach_san.csv (cung so voi Bang 4.23).
Dau ra:
  - 99_report/baocao_latex/figures/ch4_doi_chieu_vn_pt.pdf (vector)
  - 99_report/baocao_latex/figures/ch4_doi_chieu_vn_pt.png (300 dpi)
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT_DIR = Path(__file__).resolve().parent

CHU_DE = ["Đặt trước ≤ 7 ngày", "Dùng kênh trực tuyến (OTA)", "Đặt qua website/app khách sạn",
          "Hủy phòng", "Mùa hè (tháng 6–8)"]
KHAO_SAT = [84.0, 60.5, 35.8, 51.9, 44.4]   # % người trả lời (n = 81)
KHACH_SAN = [16.5, 47.3, 10.6, 37.1, 31.4]  # % lượt đặt (n = 119.203)

MAU_KS, MAU_KSN, CHU, PHU = "#00b894", "#257de0", "#222222", "#6b6b6b"


def fmt_pct(v: float) -> str:
    return f"{v:.1f}%".replace(".", ",")


def main() -> None:
    plt.rcParams.update({"font.family": "Times New Roman", "font.size": 11})
    y = np.arange(len(CHU_DE))[::-1]
    h = 0.36
    fig, ax = plt.subplots(figsize=(6.3, 3.6))
    for vals, dy, mau, nhan in [
        (KHAO_SAT, h / 2 + 0.01, MAU_KS, "Khảo sát người Việt (% người trả lời, n = 81, 2026)"),
        (KHACH_SAN, -h / 2 - 0.01, MAU_KSN, "Hotel Booking Demand (% lượt đặt, n = 119.203, 2015–2017)"),
    ]:
        ax.barh(y + dy, vals, h, color=mau, label=nhan)
        for yy, v in zip(y + dy, vals):
            ax.text(v + 1, yy, fmt_pct(v), va="center", fontsize=9.5, color=CHU)
    ax.set_yticks(y, CHU_DE)
    ax.set_xlim(0, 100)
    ax.set_xticks(range(0, 101, 20), [f"{t}%" for t in range(0, 101, 20)], color=PHU, fontsize=9.5)
    ax.xaxis.grid(True, color="#e6e6e6", lw=0.6)
    ax.set_axisbelow(True)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb")
    ax.tick_params(axis="y", length=0, colors=CHU)
    ax.tick_params(axis="x", length=0)
    ax.legend(loc="upper center", bbox_to_anchor=(0.42, -0.1), ncol=1, frameon=False, fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "ch4_doi_chieu_vn_pt.pdf", bbox_inches="tight")
    fig.savefig(OUT_DIR / "ch4_doi_chieu_vn_pt.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":
    main()
