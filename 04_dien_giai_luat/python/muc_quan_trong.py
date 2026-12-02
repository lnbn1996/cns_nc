"""Kỹ năng 4 – Mức quan trọng đặc trưng theo 3 cách đo.

1. Random Forest (KNIME 5.12, Random Forest Learner, 100 cây, seed 42, Information Gain Ratio):
   chỉ số rf = tổng qua 3 tầng đầu (0, 1, 2) của #splits / #candidates.
   #candidates = số lần biến được đưa ra xét ở một nút (mỗi nút chỉ xét một tập con ngẫu nhiên các biến),
   #splits = số lần biến được chọn để tách. Tỷ lệ này hiệu chỉnh việc biến được xét nhiều hay ít lần.
2. Gini (Python scikit-learn, Kỹ năng 1, mô hình sklearn_20_la): tổng mức giảm Gini, chuẩn hóa tổng = 1.
3. Cây KNIME của Kỹ năng 1 (20 luật): % lượt đặt tập huấn luyện thuộc các luật có điều kiện về biến,
   số luật có điều kiện về biến, và tầng nông nhất mà biến được dùng để tách (0 = nút gốc).

Đầu vào: ketqua/rf_attribute_statistics.csv, ketqua/bang_luat_knime.csv,
         ../01_phanloai/ketqua/python_muc_quan_trong.csv
Đầu ra:  ketqua/muc_quan_trong.csv, hinh/05_muc_quan_trong.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd

from kiem_tra_luat import phan_tich

GOC = Path(__file__).resolve().parent.parent
KQ, HINH = GOC / "ketqua", GOC / "hinh"

MAU = "#257de0"        # một sắc (độ lớn), không cần chú giải
CHU = "#191919"
CHU_PHU = "#666666"
LUOI = "#e5e5e5"


def main():
    rf = pd.read_csv(KQ / "rf_attribute_statistics.csv").rename(columns={"row ID": "bien"})
    for t in range(3):
        rf[f"ty_le_tang_{t}"] = rf[f"#splits (level {t})"] / rf[f"#candidates (level {t})"]
    rf["chi_so_rf"] = rf[[f"ty_le_tang_{t}" for t in range(3)]].sum(axis=1)
    rf["rf_chuan_hoa"] = rf["chi_so_rf"] / rf["chi_so_rf"].sum()
    rf["so_cay_tach_goc"] = rf["#splits (level 0)"]

    gini = pd.read_csv(GOC.parent / "01_phanloai" / "ketqua" / "python_muc_quan_trong.csv")
    gini = gini.rename(columns={"do_quan_trong": "gini_python"})

    luat = pd.read_csv(KQ / "bang_luat_knime.csv")
    tong = luat["Record count"].sum()
    dem = {b: {"so_luat": 0, "so_luot": 0, "tang_nong_nhat": None} for b in rf["bien"]}
    for _, r in luat.iterrows():
        ds = phan_tich(r["Condition"])  # thứ tự từ gốc xuống lá; vị trí = tầng
        da_tinh = set()
        for tang, dk in enumerate(ds):
            b = dk[1]
            d = dem[b]
            d["tang_nong_nhat"] = tang if d["tang_nong_nhat"] is None else min(d["tang_nong_nhat"], tang)
            if b not in da_tinh:
                d["so_luat"] += 1
                d["so_luot"] += int(r["Record count"])
                da_tinh.add(b)
    cay = pd.DataFrame([{"bien": b, "so_luat_co_bien": v["so_luat"],
                         "ty_le_luot_qua_bien": round(v["so_luot"] / tong, 4),
                         "tang_nong_nhat_tren_cay": v["tang_nong_nhat"]} for b, v in dem.items()])

    bang = (rf[["bien", "so_cay_tach_goc", "ty_le_tang_0", "ty_le_tang_1", "ty_le_tang_2",
                "chi_so_rf", "rf_chuan_hoa"]]
            .merge(gini, on="bien", how="left").merge(cay, on="bien", how="left")
            .sort_values("chi_so_rf", ascending=False).reset_index(drop=True))
    bang["hang_rf"] = bang["chi_so_rf"].rank(ascending=False, method="min").astype(int)
    bang["hang_gini"] = bang["gini_python"].rank(ascending=False, method="min").astype(int)
    bang["hang_cay"] = bang["ty_le_luot_qua_bien"].rank(ascending=False, method="min").astype(int)
    so_cot = ["ty_le_tang_0", "ty_le_tang_1", "ty_le_tang_2", "chi_so_rf", "rf_chuan_hoa"]
    bang[so_cot] = bang[so_cot].round(4)
    bang.to_csv(KQ / "muc_quan_trong.csv", index=False, encoding="utf-8-sig")

    # Biểu đồ: 3 bảng nhỏ cạnh nhau, cùng thứ tự biến (theo Random Forest), mỗi bảng một thang riêng
    thu_tu = bang["bien"].tolist()[::-1]
    do_do = [
        ("chi_so_rf", "Random Forest – KNIME\n(Σ #splits/#candidates, tầng 0–2)", "{:.2f}"),
        ("gini_python", "Gini – Python scikit-learn\n(tổng mức giảm Gini, tổng = 1)", "{:.3f}"),
        ("ty_le_luot_qua_bien", "Cây quyết định KNIME (20 luật)\n(% lượt đặt có luật dùng biến)", "{:.0%}"),
    ]
    plt.rcParams.update({"font.family": "Arial", "font.size": 10})
    fig, axes = plt.subplots(1, 3, figsize=(13, 5.2), sharey=True)
    for ax, (cot, tieu_de, dinh_dang) in zip(axes, do_do):
        gia_tri = bang.set_index("bien").loc[thu_tu, cot]
        ax.barh(range(len(thu_tu)), gia_tri, color=MAU, height=0.62, edgecolor="white", linewidth=2)
        lon_nhat = gia_tri.max()
        for i, v in enumerate(gia_tri):
            ax.text(v + lon_nhat * 0.02, i, dinh_dang.format(v), va="center", fontsize=9, color=CHU_PHU)
        ax.set_xlim(0, lon_nhat * 1.22)
        ax.set_title(tieu_de, fontsize=10.5, color=CHU, loc="left")
        ax.xaxis.grid(True, color=LUOI, linewidth=0.8)
        ax.set_axisbelow(True)
        for s in ["top", "right", "left"]:
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#bbbbbb")
        ax.tick_params(colors=CHU_PHU, length=0)
    axes[2].set_xlim(0, 1.15)
    axes[2].xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    axes[0].set_yticks(range(len(thu_tu)))
    axes[0].set_yticklabels(thu_tu, color=CHU)
    fig.suptitle("Mức quan trọng của 12 biến đầu vào theo ba cách đo (tập huấn luyện 83.442 lượt)",
                 fontsize=12, color=CHU, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(HINH / "05_muc_quan_trong.png", dpi=200)

    pd.set_option("display.width", 250)
    print(bang.to_string(index=False))


if __name__ == "__main__":
    main()
