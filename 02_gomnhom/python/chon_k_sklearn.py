"""Kỹ năng 2 – đối chiếu KNIME bằng Python scikit-learn: đồ thị SSE theo k (phương pháp khuỷu tay – elbow method) và Silhouette theo k.

Lặp lại đúng tiền xử lý của workflow KNIME `gomnhom`:
  - đọc 98_data/hotel_bookings_clean.csv (không sửa file gốc);
  - giữ dòng adr > 0 (117.393 dòng);
  - chuẩn hóa z-score 5 biến (độ lệch chuẩn mẫu, ddof = 1);
  - k-Means với k = 2..8, random_state = 42;
  - SSE (inertia) tính trên toàn bộ 117.393 dòng;
  - Silhouette tính trên mẫu ngẫu nhiên 10.000 dòng (random_state = 42), nhãn lấy từ mô hình chạy trên toàn bộ.

Khác KNIME (ghi vào báo cáo):
  - scikit-learn khởi tạo k-means++ và chạy n_init = 10 lần, giữ lần có SSE nhỏ nhất;
    KNIME khởi tạo ngẫu nhiên 1 lần (seed 42);
  - bộ sinh số ngẫu nhiên khác nhau nên mẫu 10.000 dòng không trùng mẫu của KNIME Row Sampler.

Đầu ra:
  ketqua/python_sse_silhouette.csv
  ketqua/python_so_luot_theo_k.csv
  ketqua/python_thong_tin_chay.json
  hinh/03_chon_k.png
Chạy: python 02_gomnhom/python/chon_k_sklearn.py
"""
import json
import platform
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import sklearn
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

GOC = Path(__file__).resolve().parents[2]
THU_MUC = GOC / "02_gomnhom"
DU_LIEU = GOC / "98_data" / "hotel_bookings_clean.csv"
BIEN = ["lead_time", "adr", "total_of_special_requests", "total_nights", "total_guests"]
SEED = 42
CO_MAU = 10_000
DS_K = range(2, 9)

# ---------- dữ liệu ----------
df = pd.read_csv(DU_LIEU)
df = df[df["adr"] > 0].reset_index(drop=True)
X = df[BIEN].to_numpy(dtype=float)
X = (X - X.mean(axis=0)) / X.std(axis=0, ddof=1)
rng = np.random.default_rng(SEED)
chi_so_mau = rng.choice(len(X), size=CO_MAU, replace=False)

# ---------- chạy k-Means ----------
dong, so_luot = [], []
for k in DS_K:
    km = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit(X)
    sil = silhouette_score(X[chi_so_mau], km.labels_[chi_so_mau])
    dong.append({"k": k, "sse": round(float(km.inertia_), 1), "silhouette_mau_10000": round(float(sil), 3)})
    dem = np.bincount(km.labels_, minlength=k)
    for c, n in enumerate(sorted(dem, reverse=True)):
        so_luot.append({"k": k, "thu_hang_kich_thuoc": c + 1, "so_luot": int(n), "ty_le_pct": round(100 * n / len(X), 2)})
    print(f"k={k}: SSE={km.inertia_:.1f}  Silhouette={sil:.3f}  nhom nho nhat={dem.min()} ({100*dem.min()/len(X):.1f}%)")

kq = pd.DataFrame(dong)
kq.to_csv(THU_MUC / "ketqua" / "python_sse_silhouette.csv", index=False)
pd.DataFrame(so_luot).to_csv(THU_MUC / "ketqua" / "python_so_luot_theo_k.csv", index=False)

# Silhouette KNIME (chép từ ảnh hinh/02_silhouette_k*.png)
knime = pd.read_csv(THU_MUC / "ketqua" / "silhouette_theo_k.csv")
knime = knime[knime["cluster"] == "Overall"][["k", "silhouette"]]

# ---------- hình ----------
XANH, CAM = "#257de0", "#f47230"
CHU, CHU_PHU, LUOI = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": CHU,
                     "axes.labelcolor": CHU, "xtick.color": CHU_PHU, "ytick.color": CHU_PHU})
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2))
for ax in (a1, a2):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(LUOI)
    ax.grid(axis="y", color=LUOI, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_xticks(list(DS_K))
    ax.set_xlabel("Số nhóm k")

a1.plot(kq["k"], kq["sse"] / 1000, color=XANH, linewidth=2, marker="o", markersize=7)
a1.set_title("SSE theo k (Python, 117.393 lượt)", loc="left", fontsize=11)
a1.set_ylabel("SSE (nghìn)")

a2.plot(kq["k"], kq["silhouette_mau_10000"], color=XANH, linewidth=2, marker="o", markersize=7,
        label="Python scikit-learn (k = 2–8)")
a2.plot(knime["k"], knime["silhouette"], color=CAM, linewidth=2, marker="s", markersize=7,
        label="KNIME (k = 3–6)")
py_sil = dict(zip(kq["k"], kq["silhouette_mau_10000"]))
for _, r in knime.iterrows():
    tren = r["silhouette"] >= py_sil[int(r["k"])]  # nhãn đặt phía xa đường Python
    a2.annotate(f"{r['silhouette']:.3f}", (r["k"], r["silhouette"]), textcoords="offset points",
                xytext=(0, 11 if tren else -17), ha="center", fontsize=8.5, color=CHU,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
a2.set_ylim(0.195, 0.272)
a2.set_title("Silhouette trung bình theo k (mẫu 10.000 lượt)", loc="left", fontsize=11)
a2.set_ylabel("Silhouette")
a2.legend(frameon=False, loc="lower right", fontsize=9)
fig.tight_layout()
fig.savefig(THU_MUC / "hinh" / "03_chon_k.png", dpi=200)

(THU_MUC / "ketqua" / "python_thong_tin_chay.json").write_text(json.dumps({
    "python": platform.python_version(), "scikit_learn": sklearn.__version__,
    "pandas": pd.__version__, "numpy": np.__version__,
    "so_dong_sau_loc": int(len(X)), "bien": BIEN, "chuan_hoa": "z-score, ddof=1",
    "kmeans": "init=k-means++, n_init=10, random_state=42", "co_mau_silhouette": CO_MAU,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("Đã ghi ketqua/python_sse_silhouette.csv, hinh/03_chon_k.png")
