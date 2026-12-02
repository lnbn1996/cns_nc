"""Kỹ năng 4 – Kiểm tra và chuyển bảng luật KNIME sang dạng NẾU… THÌ… tiếng Việt.

Đầu vào (xuất từ workflow KNIME dien_giai_luat):
  ketqua/bang_luat_knime.csv  – node Decision Tree to Ruleset (20 luật, thống kê trên tập huấn luyện)
  ketqua/tap_kiem_tra.csv     – cổng dưới Table Partitioner (tập kiểm tra 30%, 35.761 lượt)
Đầu ra:
  ketqua/bang_luat.csv            – bảng luật tiếng Việt + tỷ lệ hủy trên tập huấn luyện và tập kiểm tra
  ketqua/kiem_tra_luat_tap_kt.csv – ma trận nhầm lẫn khi dùng 20 luật để dự đoán tập kiểm tra
Chạy: python python/kiem_tra_luat.py  (từ thư mục 04_dien_giai_luat hoặc bất kỳ đâu)
"""
import re
from pathlib import Path

import pandas as pd

GOC = Path(__file__).resolve().parent.parent
KQ = GOC / "ketqua"

BIEN_NGUYEN = {"lead_time", "previous_cancellations", "total_of_special_requests",
               "required_car_parking_spaces"}
TEN_BIEN = {
    "deposit_type": "loại đặt cọc",
    "lead_time": "số ngày đặt trước",
    "previous_cancellations": "số lần hủy trước đó",
    "market_segment": "phân khúc thị trường",
    "customer_type": "loại khách",
    "total_of_special_requests": "số yêu cầu đặc biệt",
    "required_car_parking_spaces": "số chỗ đỗ xe yêu cầu",
    "adr": "giá phòng/đêm (ADR, EUR)",
    "season": "mùa đến",
    "hotel": "khách sạn",
}
TEN_GIA_TRI = {
    "Non Refund": "Không hoàn tiền", "No Deposit": "Không đặt cọc", "Refundable": "Có hoàn tiền",
    "Dong": "Đông", "He": "Hè", "Thu": "Thu", "Xuan": "Xuân",
}

MAU_SO = re.compile(r"\$(\w+)\$ (<=|>) ([\d.]+)")
MAU_TAP = re.compile(r"\$(\w+)\$ IN \(([^)]*)\)")


def phan_tich(dieu_kien: str):
    """Trả về danh sách điều kiện con (theo thứ tự từ nút gốc xuống lá)."""
    dieu_kien = dieu_kien.strip()
    if dieu_kien.startswith("(") and dieu_kien.endswith(")"):  # bỏ đúng 1 cặp ngoặc ngoài cùng
        dieu_kien = dieu_kien[1:-1]
    phan = [p.strip() for p in dieu_kien.split(" AND ")]
    ds = []
    for p in phan:
        if p == "TRUE":
            continue
        m = MAU_SO.fullmatch(p)
        if m:
            ds.append(("so", m.group(1), m.group(2), float(m.group(3))))
            continue
        m = MAU_TAP.fullmatch(p)
        if m:
            gia_tri = [g.strip().strip('"') for g in m.group(2).split(",")]
            ds.append(("tap", m.group(1), set(gia_tri)))
            continue
        raise ValueError(f"Không đọc được điều kiện: {p}")
    return ds[::-1]  # KNIME ghi từ lá lên gốc; đảo lại để đọc từ gốc


def mat_na(df, ds):
    m = pd.Series(True, index=df.index)
    for dk in ds:
        if dk[0] == "so":
            _, bien, op, nguong = dk
            m &= (df[bien] <= nguong) if op == "<=" else (df[bien] > nguong)
        else:
            m &= df[dk[1]].isin(dk[2])
    return m


def rut_gon_tieng_viet(ds):
    """Gộp các điều kiện lặp trên cùng biến, viết bằng tiếng Việt."""
    thu_tu, can_duoi, can_tren, tap = [], {}, {}, {}
    for dk in ds:
        bien = dk[1]
        if bien not in thu_tu:
            thu_tu.append(bien)
        if dk[0] == "so":
            _, _, op, v = dk
            if op == "<=":
                can_tren[bien] = min(can_tren.get(bien, float("inf")), v)
            else:
                can_duoi[bien] = max(can_duoi.get(bien, float("-inf")), v)
        else:
            tap[bien] = tap[bien] & dk[2] if bien in tap else set(dk[2])

    def so(v):
        return f"{v:g}".replace(".", ",")

    cum = []
    for bien in thu_tu:
        ten = TEN_BIEN.get(bien, bien)
        if bien in tap:
            gt = [TEN_GIA_TRI.get(g, g) for g in sorted(tap[bien])]
            cum.append(f"{ten} = {gt[0]}" if len(gt) == 1 else f"{ten} ∈ {{{', '.join(gt)}}}")
            continue
        lo, hi = can_duoi.get(bien), can_tren.get(bien)
        if bien in BIEN_NGUYEN:  # biến nguyên: > 13,5 nghĩa là ≥ 14; <= 13,5 nghĩa là ≤ 13
            lo = None if lo is None else int(lo) + 1
            hi = None if hi is None else int(hi)
            if lo is not None and hi is not None:
                cum.append(f"{ten} = {lo}" if lo == hi else f"{lo} ≤ {ten} ≤ {hi}")
            elif lo is not None:
                cum.append(f"{ten} ≥ {lo}")
            else:
                cum.append(f"{ten} = 0" if hi == 0 else f"{ten} ≤ {hi}")
        else:
            if lo is not None and hi is not None:
                cum.append(f"{so(lo)} < {ten} ≤ {so(hi)}")
            elif lo is not None:
                cum.append(f"{ten} > {so(lo)}")
            else:
                cum.append(f"{ten} ≤ {so(hi)}")
    return " VÀ ".join(cum), len(cum)


def main():
    luat = pd.read_csv(KQ / "bang_luat_knime.csv")
    kt = pd.read_csv(KQ / "tap_kiem_tra.csv")
    tong_hl = int(luat["Record count"].sum())

    du_doan = pd.Series(pd.NA, index=kt.index, dtype="object")
    so_luat_khop = pd.Series(0, index=kt.index)
    dong = []
    for i, r in luat.iterrows():
        ds = phan_tich(r["Condition"])
        m = mat_na(kt, ds)
        so_luat_khop += m.astype(int)
        lop = int(r["Outcome"])
        du_doan[m] = lop
        n_hl, dung = int(r["Record count"]), int(r["Number of correct"])
        huy_hl = dung if lop == 1 else n_hl - dung
        n_kt = int(m.sum())
        huy_kt = int(kt.loc[m, "is_canceled"].sum())
        dk_vn, so_dk = rut_gon_tieng_viet(ds)
        dong.append({
            "ma_luat": f"L{i + 1:02d}",
            "neu_dieu_kien": dk_vn,
            "thi_du_doan": "Hủy" if lop == 1 else "Không hủy",
            "so_dieu_kien": so_dk,
            "so_luot_hl": n_hl,
            "so_huy_hl": huy_hl,
            "ty_le_huy_hl": round(huy_hl / n_hl, 4),
            "ty_le_tren_tong_hl": round(n_hl / tong_hl, 4),
            "so_luot_kt": n_kt,
            "so_huy_kt": huy_kt,
            "ty_le_huy_kt": round(huy_kt / n_kt, 4) if n_kt else None,
            "chenh_lech_kt_hl": round(huy_kt / n_kt - huy_hl / n_hl, 4) if n_kt else None,
            "dieu_kien_knime": r["Condition"],
        })

    bang = pd.DataFrame(dong)
    bang.to_csv(KQ / "bang_luat.csv", index=False, encoding="utf-8-sig")

    # Kiểm tra: mỗi lượt kiểm tra khớp đúng 1 luật; dự đoán theo luật = ma trận nhầm lẫn của KNIME Scorer
    assert (so_luat_khop == 1).all(), "Có lượt khớp 0 hoặc nhiều hơn 1 luật"
    mt = pd.crosstab(kt["is_canceled"], du_doan.astype(int), rownames=["thuc_te"], colnames=["du_doan"])
    mt.to_csv(KQ / "kiem_tra_luat_tap_kt.csv", encoding="utf-8-sig")

    print(f"Số luật: {len(bang)}; tổng lượt huấn luyện: {tong_hl}; lượt kiểm tra: {len(kt)}")
    print("Mọi lượt kiểm tra khớp đúng 1 luật: OK")
    print("Ma trận nhầm lẫn khi dự đoán bằng 20 luật:\n", mt)
    pd.set_option("display.width", 250, "display.max_colwidth", 120)
    print(bang.drop(columns="dieu_kien_knime").to_string(index=False))


if __name__ == "__main__":
    main()
