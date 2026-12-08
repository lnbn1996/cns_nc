"""Kiem dinh do on dinh cum k-Means cho Ky nang 2 bang NumPy/Pandas.

Danh gia:
1. Do on dinh nghiem cum khi thay doi hat giong (5 seed) bang chi so ARI.
2. He so Silhouette trung binh va ty le quan sat co Silhouette am (chong lan cum)
   tren mau 10.000 luot cho k = 4, 5, 6.
3. Muc do chong lan theo tung nhom o k = 6 (dac biet giua nhom gia cao va nghi dai ngay).
"""

from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[2]
DATA_PATH = BASE / "98_data" / "hotel_bookings_clean.csv"
OUT_CSV = BASE / "02_gomnhom" / "ketqua" / "kiem_dinh_on_dinh.csv"

VARS = [
    "lead_time",
    "adr",
    "total_of_special_requests",
    "total_nights",
    "total_guests",
]


def kmeans_pp_once(X: np.ndarray, k: int, rng: np.random.Generator, max_iter: int = 80):
    n = X.shape[0]
    centers = np.empty((k, X.shape[1]), dtype=float)
    centers[0] = X[rng.integers(0, n)]
    dist_sq = np.sum((X - centers[0]) ** 2, axis=1)
    for c in range(1, k):
        probs = dist_sq / dist_sq.sum()
        centers[c] = X[rng.choice(n, p=probs)]
        new_d = np.sum((X - centers[c]) ** 2, axis=1)
        dist_sq = np.minimum(dist_sq, new_d)

    labels = np.zeros(n, dtype=int)
    for _ in range(max_iter):
        # Khoang cach binh phuong toi k tam cum
        d2 = np.sum((X[:, None, :] - centers[None, :, :]) ** 2, axis=2)
        new_labels = np.argmin(d2, axis=1)
        if np.array_equal(new_labels, labels):
            break
        labels = new_labels
        for c in range(k):
            m = labels == c
            if np.any(m):
                centers[c] = X[m].mean(axis=0)
    d2 = np.sum((X[:, None, :] - centers[None, :, :]) ** 2, axis=2)
    sse = float(d2[np.arange(n), labels].sum())
    return labels, centers, sse


def kmeans_fit(X: np.ndarray, k: int, seed: int, n_init: int = 5):
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(n_init):
        res = kmeans_pp_once(X, k, rng)
        if best is None or res[2] < best[2]:
            best = res
    return best


def adjusted_rand_index(a: np.ndarray, b: np.ndarray) -> float:
    k1, k2 = int(a.max()) + 1, int(b.max()) + 1
    cont = np.zeros((k1, k2), dtype=np.int64)
    np.add.at(cont, (a, b), 1)
    def comb2(v):
        return v * (v - 1) // 2
    sum_nij = float(comb2(cont).sum())
    sum_ai = float(comb2(cont.sum(axis=1)).sum())
    sum_bj = float(comb2(cont.sum(axis=0)).sum())
    tot = float(comb2(len(a)))
    exp = sum_ai * sum_bj / tot
    max_idx = 0.5 * (sum_ai + sum_bj)
    return (sum_nij - exp) / (max_idx - exp) if max_idx != exp else 1.0


def silhouette_samples_np(X_s: np.ndarray, lbl_s: np.ndarray) -> np.ndarray:
    # Tinh khoang cach Euclidean theo khoi (block) tranh ton RAM
    n = len(X_s)
    k = int(lbl_s.max()) + 1
    counts = np.bincount(lbl_s, minlength=k).astype(float)
    sils = np.zeros(n, dtype=float)
    bs = 1000
    for st in range(0, n, bs):
        en = min(st + bs, n)
        xb = X_s[st:en]
        # (b, n)
        d2 = np.sum(xb ** 2, axis=1, keepdims=True) + np.sum(X_s ** 2, axis=1) - 2.0 * (xb @ X_s.T)
        d = np.sqrt(np.maximum(d2, 0.0))
        for i_loc in range(en - st):
            ci = lbl_s[st + i_loc]
            row_d = d[i_loc]
            # Tong khoang cach toi tung cum
            sums = np.bincount(lbl_s, weights=row_d, minlength=k)
            a_i = sums[ci] / max(counts[ci] - 1.0, 1.0)
            means = sums / np.maximum(counts, 1.0)
            means[ci] = np.inf
            b_i = float(np.min(means))
            sils[st + i_loc] = (b_i - a_i) / max(a_i, b_i) if max(a_i, b_i) > 0 else 0.0
    return sils


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    sub = df[df["adr"] > 0].copy().reset_index(drop=True)
    raw = sub[VARS].values.astype(float)
    X = (raw - raw.mean(axis=0)) / raw.std(axis=0, ddof=0)

    rng_s = np.random.default_rng(42)
    s_idx = rng_s.choice(len(sub), size=10000, replace=False)

    # 1. So sanh k = 4, 5, 6 (seed=42)
    print("So sanh k = 4, 5, 6 (seed=42, mau Silhouette 10.000):")
    for kv in [4, 5, 6]:
        lbl, _, sse = kmeans_fit(X, kv, seed=42, n_init=5)
        sv = silhouette_samples_np(X[s_idx], lbl[s_idx])
        print(f"  k={kv}: SSE={sse:.1f}, Silhouette={sv.mean():.4f}, ty_le_sil_am={100*(sv<0).mean():.2f}%")

    # 2. Do on dinh k=6 qua 5 seed
    seeds = [42, 7, 123, 2024, 999]
    lbl_map = {}
    rows = []
    for s in seeds:
        lbl, _, sse = kmeans_fit(X, 6, seed=s, n_init=5)
        lbl_map[s] = lbl
        sv = silhouette_samples_np(X[s_idx], lbl[s_idx])
        rows.append({
            "seed": s,
            "sse": round(sse, 1),
            "silhouette_10k": round(float(sv.mean()), 4),
            "ty_le_sil_am_pct": round(100.0 * float((sv < 0).mean()), 2),
        })

    aris = []
    for i in range(len(seeds)):
        for j in range(i + 1, len(seeds)):
            aris.append(adjusted_rand_index(lbl_map[seeds[i]], lbl_map[seeds[j]]))

    res = pd.DataFrame(rows)
    res["ari_tb_5seed"] = round(float(np.mean(aris)), 4)
    res["ari_min_5seed"] = round(float(np.min(aris)), 4)
    res.to_csv(OUT_CSV, index=False)

    print("\nDo on dinh k=6 qua 5 seed:")
    print(res.to_string(index=False))
    print(f"ARI trung binh (10 cap): {np.mean(aris):.4f} (min={np.min(aris):.4f}, max={np.max(aris):.4f})")

    # 3. Silhouette tung cum o seed=42
    lbl42 = lbl_map[42]
    sv42 = silhouette_samples_np(X[s_idx], lbl42[s_idx])
    sub_s = sub.iloc[s_idx].copy()
    sub_s["cluster"] = lbl42[s_idx]
    sub_s["sil"] = sv42
    grp = sub_s.groupby("cluster").agg(
        n=("adr", "size"),
        adr_tb=("adr", "mean"),
        nights_tb=("total_nights", "mean"),
        lead_tb=("lead_time", "mean"),
        guests_tb=("total_guests", "mean"),
        req_tb=("total_of_special_requests", "mean"),
        sil_tb=("sil", "mean"),
        sil_am_pct=("sil", lambda v: 100.0 * (v < 0).mean()),
    )
    print("\nSilhouette theo tung cum (seed=42, mau 10.000):")
    print(grp.round(3).to_string())


if __name__ == "__main__":
    main()
