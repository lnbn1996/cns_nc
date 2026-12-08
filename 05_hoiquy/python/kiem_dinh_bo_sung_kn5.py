"""Kiem dinh bo sung cho Ky nang 5 (Hoi quy gia phong ADR) bang NumPy/Pandas.

Thuc hien ba kiem dinh theo phan bien hoc thuat:
1. Kiem chung sai so chuan vung voi phuong sai thay doi (HC3) cho mo hinh OLS 26 bien.
2. Kiem chung chia theo trinh tu thoi gian (huan luyen 2015-2016, kiem tra 2017) cho OLS.
3. Kiem chung muc tang gia trung binh theo nam (2015 -> 2016 -> 2017) giai thich
   chenh lech khi du bao ra ngoai mau theo thoi gian.
"""

import math
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
BASE = Path(__file__).resolve().parents[2]
DATA_PATH = BASE / "98_data" / "hotel_bookings_clean.csv"
OUT_CSV = BASE / "05_hoiquy" / "ketqua" / "kiem_dinh_bo_sung.csv"

NUM_VARS = ["lead_time", "total_nights", "adults", "children"]


def build_design_matrix(df: pd.DataFrame) -> pd.DataFrame:
    x_num = df[NUM_VARS].astype(float).copy()
    d_hotel = pd.get_dummies(df["hotel"], prefix="hotel", dtype=float).drop(columns=["hotel_City Hotel"], errors="ignore")
    d_room = pd.get_dummies(df["reserved_room_type"], prefix="room", dtype=float).drop(columns=["room_A"], errors="ignore")
    d_meal = pd.get_dummies(df["meal"], prefix="meal", dtype=float).drop(columns=["meal_BB"], errors="ignore")
    d_month = pd.get_dummies(df["arrival_date_month"], prefix="month", dtype=float).drop(columns=["month_August"], errors="ignore")
    return pd.concat([x_num, d_hotel, d_room, d_meal, d_month], axis=1)


def norm_p_two_sided(t_val: float) -> float:
    # Voi df > 50.000, phan phoi t khop phan phoi chuan toi > 6 chu so thap phan
    return math.erfc(abs(float(t_val)) / math.sqrt(2.0))


def fit_ols(X_tr: np.ndarray, y_tr: np.ndarray):
    n, p = X_tr.shape
    X = np.column_stack([np.ones(n), X_tr])
    xtx_inv = np.linalg.inv(X.T @ X)
    beta = xtx_inv @ (X.T @ y_tr)
    return beta, xtx_inv, X


def predict_ols(X_te: np.ndarray, beta: np.ndarray) -> np.ndarray:
    X = np.column_stack([np.ones(len(X_te)), X_te])
    return X @ beta


def eval_reg(y_true: np.ndarray, y_pred: np.ndarray, label: str, note: str) -> dict:
    err = y_true - y_pred
    rmse = float(np.sqrt(np.mean(err ** 2)))
    mae = float(np.mean(np.abs(err)))
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = 1.0 - ss_res / ss_tot
    return {
        "kich_ban": label,
        "n_test": len(y_true),
        "r2": round(r2, 4),
        "rmse": round(rmse, 2),
        "mae": round(mae, 2),
        "ghi_chu": note,
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df_main = df[(df["adr"] > 0) & (df["total_nights"] > 0) & (df["is_canceled"] == 0) & (df["reserved_room_type"] != "L")].copy().reset_index(drop=True)
    X_all = build_design_matrix(df_main)
    y_all = df_main["adr"].values.astype(float)

    rng = np.random.default_rng(SEED)
    perm = rng.permutation(len(df_main))
    n_te = int(round(0.30 * len(df_main)))
    idx_te, idx_tr = perm[:n_te], perm[n_te:]

    X_tr, X_te = X_all.iloc[idx_tr].values, X_all.iloc[idx_te].values
    y_tr, y_te = y_all[idx_tr], y_all[idx_te]

    beta, xtx_inv, X_design = fit_ols(X_tr, y_tr)
    resid = y_tr - X_design @ beta
    n, p = X_tr.shape

    # Sai so chuan co dien
    s2 = float((resid @ resid) / (n - p - 1))
    se_ols = np.sqrt(np.diag(s2 * xtx_inv))
    p_ols = np.array([norm_p_two_sided(b / se) for b, se in zip(beta, se_ols)])

    # Sai so chuan vung HC3 (cho phuong sai sai so thay doi)
    h_i = np.sum((X_design @ xtx_inv) * X_design, axis=1)
    w_hc3 = (resid ** 2) / ((1.0 - h_i) ** 2)
    cov_hc3 = xtx_inv @ ((X_design * w_hc3[:, None]).T @ X_design) @ xtx_inv
    se_hc3 = np.sqrt(np.diag(cov_hc3))
    p_hc3 = np.array([norm_p_two_sided(b / se) for b, se in zip(beta, se_hc3)])

    names = ["Intercept"] + list(X_all.columns)
    sig_ols = int(np.sum(p_ols[1:] < 0.001))
    sig_hc3 = int(np.sum(p_hc3[1:] < 0.001))
    sig_hc3_05 = int(np.sum(p_hc3[1:] < 0.05))
    ratio_max = float(np.max(se_hc3[1:] / se_ols[1:]))
    worst_idx = int(np.argmax(p_hc3[1:])) + 1

    print(f"OLS co dien p<0.001: {sig_ols}/{p} | HC3 vung p<0.001: {sig_hc3}/{p} (p<0.05: {sig_hc3_05}/{p})")
    print(f"Ty le SE_HC3/SE_OLS lon nhat: {ratio_max:.2f}x | p_HC3 lon nhat: {p_hc3[worst_idx]:.3e} ({names[worst_idx]}, beta={beta[worst_idx]:.3f}, SE_OLS={se_ols[worst_idx]:.3f}, SE_HC3={se_hc3[worst_idx]:.3f})")

    # Kiem tra cac bien co p_HC3 >= 0.001
    for i in range(1, len(names)):
        if p_hc3[i] >= 0.001:
            print(f"  Bien p_HC3 >= 0.001: {names[i]} beta={beta[i]:.3f}, SE_OLS={se_ols[i]:.3f}, SE_HC3={se_hc3[i]:.3f}, p_HC3={p_hc3[i]:.4f}")

    # ADR trung binh theo nam
    print("\nADR trung binh theo nam (tap 73.383 luot luu tru):")
    print(df_main.groupby("arrival_date_year")["adr"].agg(["count", "mean", "median"]).round(2).to_string())

    rows = [
        eval_reg(y_te, predict_ols(X_te, beta), "OLS Python (70/30 ngau nhien)", f"HC3 vung: {sig_hc3}/26 bien p<0.001, {sig_hc3_05}/26 bien p<0.05; SE_HC3/SE_OLS max={ratio_max:.2f}x"),
    ]

    # Chia theo thoi gian 2015-2016 -> 2017
    m_tr_t = df_main["arrival_date_year"].isin([2015, 2016]).values
    m_te_t = (df_main["arrival_date_year"] == 2017).values
    beta_t, _, _ = fit_ols(X_all.iloc[m_tr_t].values, y_all[m_tr_t])
    pred_t = predict_ols(X_all.iloc[m_te_t].values, beta_t)
    bias_t = float(np.mean(y_all[m_te_t] - pred_t))
    rows.append(eval_reg(y_all[m_te_t], pred_t, "OLS Python (theo thoi gian 2015-2016 -> 2017)", f"n_train={int(m_tr_t.sum())}, lech trung binh +{bias_t:.2f} EUR do xu huong tang gia 2017"))

    # OLS co them bien nam de doi chieu
    X_yr = pd.concat([X_all, pd.get_dummies(df_main["arrival_date_year"], prefix="yr", drop_first=True, dtype=float)], axis=1)
    beta_y, _, _ = fit_ols(X_yr.iloc[idx_tr].values, y_tr)
    rows.append(eval_reg(y_te, predict_ols(X_yr.iloc[idx_te].values, beta_y), "OLS Python (70/30 + kiem soat bien nam)", "Tang R2 do nam bat xu huong gia tang qua 2015-2017"))

    res = pd.DataFrame(rows)
    res.to_csv(OUT_CSV, index=False)
    print("\nKET QUA KIEM DINH BO SUNG KN5:")
    print(res.to_string(index=False))


if __name__ == "__main__":
    main()
