"""Kiem dinh do nhay cho Ky nang 1 (Phan loai nguy co huy phong) bang NumPy/Pandas.

Khong phu thuoc thu vien ngoai scikit-learn; cai dat truc tiep thuat toan CART
(chi so Gini, tach nhi phan, min_samples_leaf=500) tren dung 12 bien dau vao hop le:
1. Dem chinh xac ty le ban ghi trung lap giao nhau giua tap huan luyen va kiem tra (70/30).
2. Danh gia tren tap da khu trung lap hoan toan (86.957 dong).
3. Danh gia chia theo thoi gian (huan luyen 2015-2016, kiem tra 2017) tren tap day du va bo trung.
4. Kiem chung khi loai bien required_car_parking_spaces (nghi ngo cap nhat hau kiem).
"""

from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
BASE = Path(__file__).resolve().parents[2]
DATA_PATH = BASE / "98_data" / "hotel_bookings_clean.csv"
OUT_CSV = BASE / "01_phanloai" / "ketqua" / "kiem_dinh_do_nhay.csv"

FEATURES = [
    "hotel",
    "lead_time",
    "market_segment",
    "distribution_channel",
    "is_repeated_guest",
    "previous_cancellations",
    "deposit_type",
    "customer_type",
    "adr",
    "required_car_parking_spaces",
    "total_of_special_requests",
    "season",
]
TARGET = "is_canceled"


def stratified_split(df: pd.DataFrame, test_size: float = 0.30, seed: int = SEED):
    rng = np.random.default_rng(seed)
    tr_idx, te_idx = [], []
    for cls in [0, 1]:
        idx = np.where(df[TARGET].values == cls)[0]
        perm = rng.permutation(idx)
        n_te = int(round(len(perm) * test_size))
        te_idx.append(perm[:n_te])
        tr_idx.append(perm[n_te:])
    return df.iloc[np.sort(np.concatenate(tr_idx))], df.iloc[np.sort(np.concatenate(te_idx))]


class SimpleGiniTree:
    """Cay quyet dinh CART chi so Gini voi nguong min_samples_leaf."""

    def __init__(self, min_samples_leaf: int = 500, max_depth: int = 12):
        self.min_samples_leaf = min_samples_leaf
        self.max_depth = max_depth
        self.tree = None
        self.n_leaves = 0

    def _best_split(self, X: np.ndarray, y: np.ndarray):
        n = len(y)
        if n < 2 * self.min_samples_leaf:
            return None
        pos_total = int(y.sum())
        if pos_total == 0 or pos_total == n:
            return None
        p_all = pos_total / n
        gini_parent = 1.0 - p_all * p_all - (1.0 - p_all) ** 2
        best_gain = 1e-6
        best = None

        for j in range(X.shape[1]):
            col = X[:, j]
            # Lay cac nguong ung vien (toan bo gia tri duy nhat neu <= 32, hoac 48 phan vi)
            u = np.unique(col)
            if len(u) <= 1:
                continue
            if len(u) <= 32:
                threshs = (u[:-1] + u[1:]) * 0.5
            else:
                qs = np.linspace(0.02, 0.98, 48)
                qvals = np.unique(np.quantile(col, qs))
                if len(qvals) <= 1:
                    continue
                threshs = (qvals[:-1] + qvals[1:]) * 0.5

            # Vectorized count via searchsorted on sorted column
            order = np.argsort(col)
            sc = col[order]
            sy = y[order]
            csum = np.cumsum(sy)
            idxs = np.searchsorted(sc, threshs, side="right")
            valid = (idxs >= self.min_samples_leaf) & (n - idxs >= self.min_samples_leaf)
            if not np.any(valid):
                continue
            idxs_v = idxs[valid]
            thr_v = threshs[valid]
            l_n = idxs_v.astype(float)
            r_n = n - l_n
            l_pos = csum[idxs_v - 1].astype(float)
            r_pos = pos_total - l_pos
            pl = l_pos / l_n
            pr = r_pos / r_n
            gl = 1.0 - pl * pl - (1.0 - pl) ** 2
            gr = 1.0 - pr * pr - (1.0 - pr) ** 2
            gain = gini_parent - (l_n / n) * gl - (r_n / n) * gr
            k = int(np.argmax(gain))
            if gain[k] > best_gain:
                best_gain = float(gain[k])
                best = (j, float(thr_v[k]))
        return best

    def _build(self, X: np.ndarray, y: np.ndarray, depth: int):
        prob = float(y.mean())
        if depth >= self.max_depth:
            self.n_leaves += 1
            return {"leaf": True, "prob": prob}
        sp = self._best_split(X, y)
        if sp is None:
            self.n_leaves += 1
            return {"leaf": True, "prob": prob}
        j, thr = sp
        mask = X[:, j] <= thr
        left = self._build(X[mask], y[mask], depth + 1)
        right = self._build(X[~mask], y[~mask], depth + 1)
        return {"leaf": False, "feat": j, "thr": thr, "left": left, "right": right}

    def fit(self, X: np.ndarray, y: np.ndarray):
        self.n_leaves = 0
        self.tree = self._build(X, y, 0)
        return self

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        out = np.empty(len(X), dtype=float)
        def _rec(node, idx):
            if len(idx) == 0:
                return
            if node["leaf"]:
                out[idx] = node["prob"]
                return
            m = X[idx, node["feat"]] <= node["thr"]
            _rec(node["left"], idx[m])
            _rec(node["right"], idx[~m])
        _rec(self.tree, np.arange(len(X)))
        return out


def roc_auc_numpy(y_true: np.ndarray, y_score: np.ndarray) -> float:
    # Tinh AUC chinh xac bang phuong phap xep hang trung binh (Mann-Whitney U)
    y_true = y_true.astype(int)
    n_pos = int(y_true.sum())
    n_neg = len(y_true) - n_pos
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    ranks = pd.Series(y_score).rank(method="average").values
    sum_pos_ranks = float(ranks[y_true == 1].sum())
    return (sum_pos_ranks - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def eval_scenario(df_tr: pd.DataFrame, df_te: pd.DataFrame, feats: list[str], label: str) -> dict:
    x_tr = pd.get_dummies(df_tr[feats], drop_first=False, dtype=float)
    x_te = pd.get_dummies(df_te[feats], drop_first=False, dtype=float).reindex(columns=x_tr.columns, fill_value=0.0)
    y_tr = df_tr[TARGET].values.astype(int)
    y_te = df_te[TARGET].values.astype(int)

    clf = SimpleGiniTree(min_samples_leaf=500, max_depth=12).fit(x_tr.values, y_tr)
    prob = clf.predict_proba(x_te.values)
    pred = (prob >= 0.5).astype(int)

    tp = int(np.sum((y_te == 1) & (pred == 1)))
    fp = int(np.sum((y_te == 0) & (pred == 1)))
    fn = int(np.sum((y_te == 1) & (pred == 0)))
    tn = int(np.sum((y_te == 0) & (pred == 0)))
    acc = (tp + tn) / len(y_te)
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    auc = roc_auc_numpy(y_te, prob)
    baseline = max(float(y_te.mean()), 1.0 - float(y_te.mean()))

    return {
        "kich_ban": label,
        "n_train": len(df_tr),
        "n_test": len(df_te),
        "ty_le_huy_test_pct": round(100.0 * float(y_te.mean()), 2),
        "moc_co_so_pct": round(100.0 * baseline, 2),
        "accuracy": round(acc, 4),
        "precision_huy": round(prec, 4),
        "recall_huy": round(rec, 4),
        "f1_huy": round(f1, 4),
        "roc_auc": round(auc, 4),
        "so_la": clf.n_leaves,
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df_dedup = df.drop_duplicates().reset_index(drop=True)

    tr_full, te_full = stratified_split(df, 0.30, SEED)
    tr_h35 = set(pd.util.hash_pandas_object(tr_full, index=False).values)
    te_h35 = pd.util.hash_pandas_object(te_full, index=False).values
    ov35 = np.isin(te_h35, list(tr_h35))
    n_ov35 = int(ov35.sum())
    pct_ov35 = round(100.0 * n_ov35 / len(te_full), 2)

    tr_h12 = set(pd.util.hash_pandas_object(tr_full[FEATURES + [TARGET]], index=False).values)
    te_h12 = pd.util.hash_pandas_object(te_full[FEATURES + [TARGET]], index=False).values
    pct_ov12 = round(100.0 * int(np.isin(te_h12, list(tr_h12)).sum()) / len(te_full), 2)

    print(f"Tap day du: {len(df)} | Bo trung 35 cot: {len(df_dedup)} (loai {len(df)-len(df_dedup)} dong trung)")
    print(f"Tap test 70/30 giao trung 35 cot voi train: {n_ov35}/{len(te_full)} ({pct_ov35}%)")
    print(f"Tap test 70/30 giao trung 12 bien+nhan voi train: {pct_ov12}%")

    # Kiem tra chong lan theo thoi gian 2015-2016 -> 2017 (trung 35 cot = 0 vi khac nam, nhung kiem tra trung 12 bien+nhan)
    tr_time = df[df["arrival_date_year"].isin([2015, 2016])]
    te_time = df[df["arrival_date_year"] == 2017]
    tr_dd, te_dd = stratified_split(df_dedup, 0.30, SEED)
    tr_time_dd = df_dedup[df_dedup["arrival_date_year"].isin([2015, 2016])]
    te_time_dd = df_dedup[df_dedup["arrival_date_year"] == 2017]

    rows = [
        eval_scenario(tr_full, te_full, FEATURES, "70/30 ngau nhien - Tap day du (119.203)"),
        eval_scenario(tr_full, te_full.loc[~ov35], FEATURES, "70/30 ngau nhien - Chi dong test khong trung train"),
        eval_scenario(tr_dd, te_dd, FEATURES, "70/30 ngau nhien - Tap bo trung lap (86.957)"),
        eval_scenario(tr_time, te_time, FEATURES, "Theo thoi gian (2015-2016 -> 2017) - Tap day du"),
        eval_scenario(tr_time_dd, te_time_dd, FEATURES, "Theo thoi gian (2015-2016 -> 2017) - Tap bo trung"),
        eval_scenario(tr_full, te_full, [c for c in FEATURES if c != "required_car_parking_spaces"], "70/30 ngau nhien - Loai bien cho do xe (11 bien)"),
    ]
    res = pd.DataFrame(rows)
    res["chong_lan_35_cot_pct"] = [pct_ov35, 0.0, 0.0, 0.0, 0.0, pct_ov35]
    res.to_csv(OUT_CSV, index=False)
    print("\nKET QUA KIEM DINH DO NHAY KN1:")
    print(res.to_string(index=False))


if __name__ == "__main__":
    main()
