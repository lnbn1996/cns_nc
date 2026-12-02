"""Vẽ sơ đồ minh họa cách đọc một nhánh cây quyết định thành luật NẾU… THÌ… (ví dụ luật L20).

Số liệu trên các nút: cây KNIME của Kỹ năng 1 trên tập huấn luyện (hinh/02_cay_nhanh_chinh_goc.png,
hinh/02b_cay_nhanh_duoi_goc.png) và ketqua/bang_luat.csv.
Đầu ra: hinh/00_so_do_doc_luat.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HINH = Path(__file__).resolve().parent.parent / "hinh"
XANH, XANH_NHAT, XAM, XAM_NHAT = "#257de0", "#e6f0fc", "#b5b5b5", "#f4f4f4"
CHU, CHU_PHU = "#191919", "#666666"


def nut(ax, x, y, chu, noi_bat=False, la=False, rong=2.3, cao=0.95):
    vien = XANH if noi_bat else XAM
    nen = XANH_NHAT if noi_bat else XAM_NHAT
    ax.add_patch(FancyBboxPatch((x - rong / 2, y - cao / 2), rong, cao, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=3 if la else (2 if noi_bat else 1), edgecolor=vien, facecolor=nen))
    ax.text(x, y, chu, ha="center", va="center", fontsize=9.5, color=CHU if noi_bat else CHU_PHU,
            fontweight="bold" if la else "normal", linespacing=1.35)


def canh(ax, x1, y1, x2, y2, nhan, noi_bat=False, so=None):
    ax.plot([x1, x2], [y1, y2], color=XANH if noi_bat else XAM, linewidth=2.5 if noi_bat else 1.2, zorder=0)
    xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
    ax.text(xm, ym, nhan, ha="center", va="center", fontsize=9, color=XANH if noi_bat else CHU_PHU,
            fontweight="bold" if noi_bat else "normal",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none"))
    if so:
        ax.text(xm + (0.62 if x2 > x1 else -0.62), ym + 0.28, so, ha="center", va="center", fontsize=13,
                color="white", fontweight="bold",
                bbox=dict(boxstyle="circle,pad=0.18", facecolor=XANH, edgecolor="none"))


def main():
    plt.rcParams.update({"font.family": "Arial"})
    fig, ax = plt.subplots(figsize=(15, 7.4))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 7.4)
    ax.axis("off")

    # --- Cây (bên trái), nhánh của L20 tô xanh
    goc, t1, t2, t3 = (3.4, 6.5), (5.0, 4.85), (6.4, 3.2), (7.6, 1.45)
    nut(ax, *goc, "Nút gốc\n83.442 lượt\nhủy 37,1%", noi_bat=True)
    nut(ax, 1.3, 4.85, "10.179 lượt, hủy 99,4%\n→ lá L01", rong=2.2)
    nut(ax, *t1, "73.263 lượt\nhủy 28,4%", noi_bat=True)
    nut(ax, 3.3, 3.2, "17.940 lượt, hủy 12,0%\n→ lá L02", rong=2.2)
    nut(ax, *t2, "55.323 lượt\nhủy 33,7%", noi_bat=True)
    nut(ax, 4.9, 1.45, "53.804 lượt, hủy 32,0%\n→ 17 lá còn lại (L03–L19)", rong=2.6)
    nut(ax, *t3, "LÁ L20\n1.519 lượt\n1.446 hủy → lớp đa số: Hủy", noi_bat=True, la=True, rong=2.5, cao=1.05)

    # tên biến tách ghi một lần ngay dưới nút (giống KNIME), cạnh chỉ ghi giá trị/ngưỡng
    for (x, y), bien in [(goc, "tách theo deposit_type"), (t1, "tách theo lead_time"),
                         (t2, "tách theo previous_cancellations")]:
        ax.text(x, y - 0.62, bien, ha="center", va="center", fontsize=9, color=CHU, style="italic",
                bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none"), zorder=3)
    canh(ax, goc[0], goc[1] - 0.75, 1.3, 4.85 + 0.48, "= Non Refund")
    canh(ax, goc[0], goc[1] - 0.75, t1[0], t1[1] + 0.48, "thuộc {No Deposit,\nRefundable}", True, "1")
    canh(ax, t1[0], t1[1] - 0.75, 3.3, 3.2 + 0.48, "≤ 13,5")
    canh(ax, t1[0], t1[1] - 0.75, t2[0], t2[1] + 0.48, "> 13,5", True, "2")
    canh(ax, t2[0], t2[1] - 0.75, 4.9, 1.45 + 0.48, "≤ 0,5")
    canh(ax, t2[0], t2[1] - 0.75, t3[0], t3[1] + 0.53, "> 0,5", True, "3")

    # --- Các bước đọc luật (bên phải)
    x0 = 9.5
    ax.text(x0, 7.0, "Cách đọc một nhánh thành luật", fontsize=13, color=CHU, fontweight="bold")
    buoc = [
        ("Bước 1.", "Chọn một lá: mỗi lá là một luật (cây có 20 lá → 20 luật)."),
        ("Bước 2.", "Đi từ nút gốc xuống lá; mỗi phép tách trên đường đi\nlà một điều kiện:"),
    ]
    y = 6.45
    for tieu, noi in buoc:
        ax.text(x0, y, tieu, fontsize=10.5, color=XANH, fontweight="bold", va="top")
        ax.text(x0 + 0.85, y, noi, fontsize=10.5, color=CHU, va="top", linespacing=1.4)
        y -= 0.55 if "\n" not in noi else 0.85
    dieu_kien = [
        ("1", "loại đặt cọc thuộc {Không đặt cọc, Có hoàn tiền}"),
        ("2", "lead_time > 13,5  →  đặt trước ≥ 14 ngày"),
        ("3", "previous_cancellations > 0,5  →  từng hủy ≥ 1 lần"),
    ]
    for so, chu in dieu_kien:
        ax.text(x0 + 1.0, y - 0.02, so, fontsize=10, color="white", fontweight="bold", va="center", ha="center",
                bbox=dict(boxstyle="circle,pad=0.18", facecolor=XANH, edgecolor="none"))
        ax.text(x0 + 1.35, y, chu, fontsize=10, color=CHU, va="center")
        y -= 0.42
    y -= 0.15
    buoc2 = [
        ("Bước 3.", "Nối các điều kiện bằng VÀ → phần NẾU;\nlớp chiếm đa số ở lá → phần THÌ."),
        ("Bước 4.", "Tỷ lệ hủy = số hủy ở lá ÷ số lượt ở lá = 1.446 ÷ 1.519 = 95,2%;\n"
                    "độ phủ = 1.519 ÷ 83.442 = 1,8% tập huấn luyện."),
    ]
    for tieu, noi in buoc2:
        ax.text(x0, y, tieu, fontsize=10.5, color=XANH, fontweight="bold", va="top")
        ax.text(x0 + 0.85, y, noi, fontsize=10.5, color=CHU, va="top", linespacing=1.4)
        y -= 0.85

    # --- Kết quả
    ax.add_patch(FancyBboxPatch((x0 - 0.1, 0.55), 5.45, 1.25, boxstyle="round,pad=0.02,rounding_size=0.1",
                                linewidth=2, edgecolor=XANH, facecolor=XANH_NHAT))
    ax.text(x0 + 0.1, 1.62, "Luật L20", fontsize=10.5, color=XANH, fontweight="bold", va="top")
    ax.text(x0 + 0.1, 1.27,
            "NẾU loại đặt cọc thuộc {Không đặt cọc, Có hoàn tiền} VÀ đặt trước\n"
            "≥ 14 ngày VÀ từng hủy ≥ 1 lần THÌ Hủy — tỷ lệ hủy 95,2%,\n"
            "áp dụng cho 1.519 lượt đặt (tập kiểm tra: 94,5% trên 667 lượt).",
            fontsize=10.5, color=CHU, va="top", linespacing=1.4)

    fig.tight_layout()
    fig.savefig(HINH / "00_so_do_doc_luat.png", dpi=200)
    print("Đã lưu", HINH / "00_so_do_doc_luat.png")


if __name__ == "__main__":
    main()
