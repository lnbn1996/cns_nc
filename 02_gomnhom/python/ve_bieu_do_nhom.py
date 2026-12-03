"""Kỹ năng 2 – vẽ lại biểu đồ đặc điểm 6 nhóm (k = 6) cho báo cáo, từ số liệu KNIME đã xuất.

Không chạy lại k-Means: chỉ đọc bảng KNIME trong ketqua/.
  - knime_dac_diem_nhom.csv  (CSV Writer sau GroupBy)
  - tam_nhom_zscore_theo_k.csv (tâm nhóm z-score, chép từ k-Means k = 6)
  - pivot_kenh_dat_phong.csv (Pivot theo market_segment)

Đầu ra:
  hinh/13_ho_so_nhom.png        bản đồ nhiệt z-score tâm nhóm, ghi giá trị đơn vị gốc
  hinh/14_ty_le_huy_nhom.png     tỷ lệ hủy theo nhóm + đường tỷ lệ hủy chung
  hinh/15_kenh_dat_phong_nhom.png cơ cấu kênh đặt phòng (%) theo nhóm
Chạy: python 02_gomnhom/python/ve_bieu_do_nhom.py
"""
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

THU_MUC = Path(__file__).resolve().parents[1]
KQ, HINH = THU_MUC / "ketqua", THU_MUC / "hinh"

TEN_NHOM = {  # tên gọi đặt theo đặc điểm nổi bật (xem nhan-xet.md)
    "cluster_0": "C0 · Nhiều yêu cầu đặc biệt",
    "cluster_1": "C1 · Khách phổ thông",
    "cluster_2": "C2 · Gia đình, giá cao",
    "cluster_3": "C3 · Nghỉ dài ngày",
    "cluster_4": "C4 · Đặt rất sớm (đặt khối)",
    "cluster_5": "C5 · Đi một mình",
}
CHU, CHU_PHU, LUOI, TRUC = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
XANH, CAM = "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": CHU,
                     "axes.labelcolor": CHU, "xtick.color": CHU_PHU, "ytick.color": CHU})

dd = pd.read_csv(KQ / "knime_dac_diem_nhom.csv").set_index("Cluster")
ty_le_huy_chung = (dd["Count(hotel)"] * dd["Mean(is_canceled)"]).sum() / dd["Count(hotel)"].sum()


def don_truc(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(TRUC)


# ---------- 13: hồ sơ nhóm (z-score tâm nhóm) ----------
z = pd.read_csv(KQ / "tam_nhom_zscore_theo_k.csv")
z = z[z["k"] == 6].set_index("cluster").drop(columns="k")
cot = ["lead_time", "adr", "total_of_special_requests", "total_nights", "total_guests"]
nhan_cot = ["Đặt trước\n(ngày)", "Giá phòng\n(adr)", "Yêu cầu\nđặc biệt", "Số đêm", "Số khách"]
goc = dd[["Mean(lead_time)", "Mean(adr)", "Mean(total_of_special_requests)",
          "Mean(total_nights)", "Mean(total_guests)"]].to_numpy()
dinh_dang = ["{:.0f}", "{:.0f}", "{:.2f}", "{:.1f}", "{:.1f}"]

cmap = LinearSegmentedColormap.from_list("phan_ky", ["#1757ac", "#84b9f3", "#f2f2f2", "#f7a77d", "#c4501a"])
fig, ax = plt.subplots(figsize=(9, 4.6))
M = z.loc[list(TEN_NHOM), cot].to_numpy()
im = ax.imshow(M, cmap=cmap, vmin=-2.2, vmax=2.2, aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        mau = "white" if abs(M[i, j]) > 1.3 else CHU
        ax.text(j, i, dinh_dang[j].format(goc[i, j]).replace(".", ","), ha="center", va="center", fontsize=10, color=mau)
ax.set_xticks(range(len(cot)), nhan_cot)
ax.set_yticks(range(len(TEN_NHOM)), [v + "  (" + f"{dd.loc[k, 'Count(hotel)']:,}".replace(",", ".") + " lượt)"
                                     for k, v in TEN_NHOM.items()])
ax.tick_params(length=0)
ax.set_xticks(np.arange(-0.5, len(cot)), minor=True)
ax.set_yticks(np.arange(-0.5, len(TEN_NHOM)), minor=True)
ax.grid(which="minor", color="white", linewidth=2)
for s in ax.spines.values():
    s.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
cb.set_label("z-score tâm nhóm (0 = trung bình chung)", color=CHU_PHU)
cb.outline.set_visible(False)
fig.suptitle("Hồ sơ 6 nhóm khách (k = 6)\nMàu: độ lệch so với trung bình chung · Số: giá trị trung bình thực",
             x=0.02, ha="left", fontsize=11)
fig.tight_layout()
fig.savefig(HINH / "13_ho_so_nhom.png", dpi=200)
plt.close(fig)

# ---------- 14: tỷ lệ hủy theo nhóm ----------
s = dd["Mean(is_canceled)"].sort_values()
fig, ax = plt.subplots(figsize=(8.5, 3.8))
y = np.arange(len(s))
mau = [CAM if v > ty_le_huy_chung else XANH for v in s]
ax.barh(y, s * 100, height=0.62, color=mau, edgecolor="white", linewidth=2, zorder=2)
for yi, v in zip(y, s):
    ax.text(v * 100 - 1, yi, f"{v * 100:.1f}%".replace(".", ","), va="center", ha="right",
            fontsize=10, color="white", fontweight="bold", zorder=3)
ax.axvline(ty_le_huy_chung * 100, color=CHU, linestyle="--", linewidth=1.2, zorder=1.5)
ax.set_ylim(-1.1, len(s) - 0.5)
ax.text(ty_le_huy_chung * 100 + 0.6, -0.85,
        f"Tỷ lệ hủy chung {ty_le_huy_chung * 100:.1f}%".replace(".", ","), color=CHU_PHU, fontsize=9)
ax.set_yticks(y, [TEN_NHOM[k] for k in s.index])
ax.set_xlim(0, 75)
ax.set_xlabel("Tỷ lệ hủy (%)")
ax.grid(axis="x", color=LUOI, linewidth=0.8)
ax.set_axisbelow(True)
don_truc(ax)
ax.tick_params(axis="y", length=0)
ax.set_title("Tỷ lệ hủy theo nhóm khách (cam: cao hơn mức chung)", loc="left", fontsize=11)
fig.tight_layout()
fig.savefig(HINH / "14_ty_le_huy_nhom.png", dpi=200)
plt.close(fig)

# ---------- 15: cơ cấu kênh đặt phòng ----------
p = pd.read_csv(KQ / "pivot_kenh_dat_phong.csv").set_index("cluster")
p["Khác"] = p[["Aviation", "Complementary"]].sum(axis=1)
kenh = ["Online TA", "Offline TA/TO", "Groups", "Direct", "Corporate", "Khác"]
mau_kenh = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
pct = p[kenh].div(p[kenh].sum(axis=1), axis=0) * 100
thu_tu = s.index  # cùng thứ tự với hình 14
fig, ax = plt.subplots(figsize=(9.5, 4.2))
trai = np.zeros(len(thu_tu))
for k, m in zip(kenh, mau_kenh):
    v = pct.loc[thu_tu, k].to_numpy()
    ax.barh(range(len(thu_tu)), v, left=trai, height=0.62, color=m, edgecolor="white", linewidth=2, label=k)
    for i, (l, w) in enumerate(zip(trai, v)):
        if w >= 8:
            ax.text(l + w / 2, i, f"{w:.0f}%", ha="center", va="center", fontsize=9,
                    color="#0b0b0b" if m == "#f2a600" else "white")
    trai += v
ax.set_yticks(range(len(thu_tu)), [TEN_NHOM[k] for k in thu_tu])
ax.set_xlim(0, 100)
ax.set_xlabel("Tỷ lệ lượt đặt trong nhóm (%)")
don_truc(ax)
ax.tick_params(axis="y", length=0)
ax.legend(ncol=6, frameon=False, loc="upper left", bbox_to_anchor=(0, -0.18), fontsize=9,
          handlelength=1.2, columnspacing=1.2)
ax.set_title("Kênh đặt phòng của từng nhóm (nhãn ghi khi ≥ 8%)", loc="left", fontsize=11)
fig.tight_layout()
fig.savefig(HINH / "15_kenh_dat_phong_nhom.png", dpi=200)
plt.close(fig)

print(f"Tỷ lệ hủy chung: {ty_le_huy_chung:.4f}")
print("Đã ghi hinh/13_ho_so_nhom.png, 14_ty_le_huy_nhom.png, 15_kenh_dat_phong_nhom.png")
