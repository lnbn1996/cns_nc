"""Kiểm tra vì sao hệ số meal=SC (không kèm bữa) dương (+2,51 EUR so với BB) trong hồi quy ADR của Kỹ năng 5.

Tập dữ liệu giống nhánh chính trên KNIME: lượt không hủy, bỏ phòng L, adr > 0 (73.383 lượt).
Chạy OLS trên toàn tập (không chia train/test) với 8 biến của mô hình, rồi thêm lần lượt năm đến và phân khúc thị trường.
Kết quả ghi ra ketqua/kiem_tra_meal_sc.csv.

    python 05_hoiquy/python/kiem_tra_meal_sc.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

GOC = Path(__file__).resolve().parents[2]
df = pd.read_csv(GOC / "98_data" / "hotel_bookings_clean.csv")
d = df[(df.is_canceled == 0) & (df.reserved_room_type != "L") & (df.adr > 0)].copy()

THAM_CHIEU = ["hotel_City Hotel", "arrival_date_month_April", "meal_BB", "reserved_room_type_A",
              "market_segment_Online TA", "arrival_date_year_2015"]
CO_SO = ["lead_time", "total_nights", "adults", "children", "hotel", "reserved_room_type", "meal",
         "arrival_date_month"]
PHAN_LOAI = ["hotel", "reserved_room_type", "meal", "arrival_date_month", "arrival_date_year", "market_segment"]


def he_so_sc(bien):
    X = pd.get_dummies(d[bien], columns=[c for c in bien if c in PHAN_LOAI], dtype=float)
    X = X.drop(columns=[c for c in THAM_CHIEU if c in X])
    X.insert(0, "const", 1.0)
    A, y = X.values, d.adr.values
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    phan_du = y - A @ b
    s2 = phan_du @ phan_du / (len(y) - A.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
    i = list(X.columns).index("meal_SC")
    r2 = 1 - phan_du @ phan_du / ((y - y.mean()) ** 2).sum()
    return b[i], se[i], r2


mo_hinh = {
    "M0: 8 biến như KNIME": CO_SO,
    "M1: + năm đến": CO_SO + ["arrival_date_year"],
    "M2: + phân khúc thị trường": CO_SO + ["market_segment"],
    "M3: + năm đến + phân khúc": CO_SO + ["arrival_date_year", "market_segment"],
}
dong = []
for ten, bien in mo_hinh.items():
    b, se, r2 = he_so_sc(bien)
    dong.append({"mo_hinh": ten, "he_so_meal_SC": round(b, 2), "sai_so_chuan": round(se, 2),
                 "t": round(b / se, 1), "R2": round(r2, 3)})
kq = pd.DataFrame(dong)

sc, bb = d[d.meal == "SC"], d[d.meal == "BB"]
mo_ta = pd.DataFrame([
    {"chi_so": "so_luot", "SC": len(sc), "BB": len(bb)},
    {"chi_so": "adr_trung_binh", "SC": round(sc.adr.mean(), 2), "BB": round(bb.adr.mean(), 2)},
    {"chi_so": "ty_le_online_ta_%", "SC": round((sc.market_segment == "Online TA").mean() * 100, 1),
     "BB": round((bb.market_segment == "Online TA").mean() * 100, 1)},
    {"chi_so": "ty_le_city_hotel_%", "SC": round((sc.hotel == "City Hotel").mean() * 100, 1),
     "BB": round((bb.hotel == "City Hotel").mean() * 100, 1)},
    {"chi_so": "adr_tb_trong_online_ta", "SC": round(sc[sc.market_segment == "Online TA"].adr.mean(), 2),
     "BB": round(bb[bb.market_segment == "Online TA"].adr.mean(), 2)},
] + [
    {"chi_so": f"ty_le_trong_nam_{nam}_%", "SC": round((g.meal == "SC").mean() * 100, 1),
     "BB": round((g.meal == "BB").mean() * 100, 1)} for nam, g in d.groupby("arrival_date_year")
])

ra = GOC / "05_hoiquy" / "ketqua" / "kiem_tra_meal_sc.csv"
with open(ra, "w", encoding="utf-8-sig", newline="") as f:
    kq.to_csv(f, index=False)
    f.write("\n")
    mo_ta.to_csv(f, index=False)
print(f"n = {len(d)}")
print(kq.to_string(index=False))
print(mo_ta.to_string(index=False))
print("Đã ghi", ra)
