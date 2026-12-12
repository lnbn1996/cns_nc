"""Ky nang 5 - doi chieu hoi quy tuyen tinh KNIME bang Python scikit-learn LinearRegression.

Cung bien va cung cach loc voi mo hinh chinh tren KNIME:
- Row Filter: adr > 0, total_nights > 0, is_canceled = 0, reserved_room_type != L (73.383 dong);
- 4 bien so (lead_time, total_nights, adults, children) + 4 bien dinh danh (hotel, reserved_room_type,
  meal, arrival_date_month) ma hoa bien gia, nhom tham chieu giong KNIME: City Hotel, phong A, BB, April;
- chia 70/30 ngau nhien. KNIME va Python dung bo sinh so ngau nhien khac nhau nen tap kiem tra
  khong trung tung dong; vi vay chay them 5 seed de xem do dao dong cua chi so.

Dau ra (05_hoiquy/ketqua/):
- python_linreg_chi_so.csv: R2, adjusted R2, RMSE, MAE theo seed, kem dong KNIME de so sanh;
- python_linreg_he_so.csv: he so Python (seed 42) canh he so KNIME (he_so.csv) va chenh lech.

Chay: python 05_hoiquy\\python\\doi_chieu_linreg_sklearn.py
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

BASE = Path(__file__).resolve().parents[2]
DATA_PATH = BASE / "98_data" / "hotel_bookings_clean.csv"
OUT_DIR = BASE / "05_hoiquy" / "ketqua"
KNIME_COEF = OUT_DIR / "he_so.csv"
KNIME_METRIC = OUT_DIR / "chi_so.csv"

NUM_VARS = ["lead_time", "total_nights", "adults", "children"]
# Nhom tham chieu: KNIME bo muc dau tien theo thu tu chu cai cua tung bien dinh danh
CAT_VARS = {
    "hotel": "City Hotel",
    "reserved_room_type": "A",
    "meal": "BB",
    "arrival_date_month": "April",
}
SEEDS = [42, 7, 123, 2024, 999]


def build_x(df: pd.DataFrame) -> pd.DataFrame:
    parts = [df[NUM_VARS].astype(float)]
    for col, ref in CAT_VARS.items():
        d = pd.get_dummies(df[col].astype(str), dtype=float)
        d = d.drop(columns=[ref])
        d.columns = [f"{col}={c}" for c in d.columns]
        parts.append(d)
    return pd.concat(parts, axis=1)


def metrics(y_true, y_pred, p: int) -> dict:
    n = len(y_true)
    r2 = r2_score(y_true, y_pred)
    return {
        "n_test": n,
        "r2": r2,
        "adjusted_r2": 1 - (1 - r2) * (n - 1) / (n - p - 1),
        "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "mae": mean_absolute_error(y_true, y_pred),
        "mean_signed_difference": float(np.mean(y_pred - y_true)),
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df = df[
        (df["adr"] > 0)
        & (df["total_nights"] > 0)
        & (df["is_canceled"] == 0)
        & (df["reserved_room_type"] != "L")
    ].reset_index(drop=True)
    print(f"So dong sau loc: {len(df):,}")

    X = build_x(df)
    y = df["adr"].to_numpy(float)
    p = X.shape[1]
    print(f"So bien du doan: {p}")

    rows, coef42 = [], None
    for seed in SEEDS:
        X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.30, random_state=seed)
        model = LinearRegression().fit(X_tr, y_tr)
        m = metrics(y_te, model.predict(X_te), p)
        rows.append({"cong_cu": "Python scikit-learn", "seed": seed, **m})
        if seed == 42:
            coef42 = pd.Series(model.coef_, index=X.columns)
            coef42["Intercept"] = model.intercept_

    kn = pd.read_csv(KNIME_METRIC).set_index("row ID")["hoi_quy_tuyen_tinh"]
    res = pd.DataFrame(rows)
    summary = {
        "cong_cu": "Python (trung binh 5 seed)",
        "seed": "",
        **{c: res[c].mean() for c in ["n_test", "r2", "adjusted_r2", "rmse", "mae", "mean_signed_difference"]},
    }
    knime_row = {
        "cong_cu": "KNIME Linear Regression Learner",
        "seed": 42,
        "n_test": 22015,
        "r2": kn["R^2"],
        "adjusted_r2": kn["adjusted R^2"],
        "rmse": kn["root mean squared error"],
        "mae": kn["mean absolute error"],
        "mean_signed_difference": kn["mean signed difference"],
    }
    res = pd.concat([pd.DataFrame([knime_row]), res, pd.DataFrame([summary])], ignore_index=True)
    for c in ["r2", "adjusted_r2"]:
        res[c] = res[c].astype(float).round(4)
    for c in ["rmse", "mae", "mean_signed_difference"]:
        res[c] = res[c].astype(float).round(3)
    res["n_test"] = res["n_test"].astype(float).round().astype(int)
    res.to_csv(OUT_DIR / "python_linreg_chi_so.csv", index=False, encoding="utf-8-sig")
    print(res.to_string(index=False))

    kc = pd.read_csv(KNIME_COEF).set_index("Variable")["Coeff."]
    cmp = pd.DataFrame({"he_so_knime": kc, "he_so_python": coef42}).dropna(how="all")
    cmp["chenh_lech"] = cmp["he_so_python"] - cmp["he_so_knime"]
    cmp["cung_dau"] = np.sign(cmp["he_so_python"]) == np.sign(cmp["he_so_knime"])
    cmp = cmp.round(4)
    cmp.index.name = "bien"
    cmp.to_csv(OUT_DIR / "python_linreg_he_so.csv", encoding="utf-8-sig")
    print(cmp.to_string())
    print(f"\nThieu ben Python: {cmp['he_so_python'].isna().sum()}, thieu ben KNIME: {cmp['he_so_knime'].isna().sum()}")
    print(f"Cung dau: {int(cmp['cung_dau'].sum())}/{len(cmp)}; chenh lech tuyet doi lon nhat: {cmp['chenh_lech'].abs().max():.3f}")


if __name__ == "__main__":
    main()
