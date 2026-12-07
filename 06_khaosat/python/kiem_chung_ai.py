# -*- coding: utf-8 -*-
"""Kỹ năng 6 - Đối chiếu số liệu Gemini và Julius AI với số tự tính.

Đầu vào (../ketqua/):
  - kiem_chung_tan_suat.csv, kiem_chung_likert.csv  số tự tính (lam_sach_khao_sat.py)
  - tra_loi_gemini.md        câu trả lời Gemini, lấy bảng tổng hợp ở mục 7
  - julius_bang_tong_hop.csv bảng tổng hợp Julius AI tạo ra
Đầu ra: ../ketqua/bang_kiem_chung_ai.csv
  cột: cau, chi_so, so_tu_tinh, so_gemini, so_julius, gemini_dung, julius_dung
  (tỷ lệ % so ở 2 chữ số thập phân; trung bình, độ lệch chuẩn so ở 2 chữ số thập phân)

Chạy: python 06_khaosat\\python\\kiem_chung_ai.py
"""
import re
from pathlib import Path

import pandas as pd

KQ = Path(__file__).resolve().parent.parent / "ketqua"
NGAN = {"c01_nhom_tuoi": "c01", "c02_nghe_nghiep": "c02", "c03_so_lan_dat_12_thang": "c03",
        "c04_dat_truoc": "c04", "c05_kenh_dat": "c05", "c06_loai_chuyen_di": "c06",
        "c07_tung_huy_doi_lich": "c07", "c08_ly_do_huy": "c08", "c11_thoi_diem_di": "c11",
        "c09_huy_mien_phi_de_dat": "c09", "c12_san_sang_dung_ai_goi_y": "c12",
        "c13_chap_nhan_ai_phan_tich_du_lieu": "c13"}


def so(x):
    return float(str(x).replace(",", ".").replace("%", "").strip())


def doc_tu_tinh():
    """Trả về dict {(cau, chi_so): giá trị} từ số tự tính."""
    d = {}
    ts = pd.read_csv(KQ / "kiem_chung_tan_suat.csv", encoding="utf-8-sig")
    for r in ts.itertuples():
        c = NGAN[r.cau]
        d[(c, f"{r.dap_an} – số người")] = r.so_luot
        d[(c, f"{r.dap_an} – tỷ lệ (%)")] = round(100 * r.so_luot / r.mau_so, 2)
        d[(c, f"{r.dap_an} – mẫu số")] = r.mau_so
    lk = pd.read_csv(KQ / "kiem_chung_likert.csv", encoding="utf-8-sig")
    for r in lk.itertuples():
        c = NGAN.get(r.cau, r.cau)
        d[(c, "n")] = r.n
        d[(c, "Trung bình")] = r.trung_binh
        d[(c, "Độ lệch chuẩn mẫu")] = r.do_lech_chuan_mau
        for m in range(1, 6):
            d[(c, f"Mức {m} – số người")] = getattr(r, f"chon_{m}")
    return d


def doc_gemini():
    """Bảng tổng hợp mục 7: | cau | dap_an_hoac_chi_so | gia_tri | mau_so |."""
    d = {}
    van_ban = (KQ / "tra_loi_gemini.md").read_text(encoding="utf-8").split("### 7.")[1]
    for dong in van_ban.splitlines():
        if not dong.startswith("| c") or dong.startswith("| cau"):
            continue
        cau, cs, gt, ms = [x.strip() for x in dong.strip().strip("|").split("|")]
        if cs.startswith("Trung bình"):
            d[(cau, "Trung bình")] = so(gt)
            d[(cau, "n")] = int(ms)
        elif cs.startswith("Độ lệch"):
            d[(cau, "Độ lệch chuẩn mẫu")] = so(gt)
        elif cs.startswith("Số người chọn mức"):
            for m, v in enumerate(gt.split("/"), 1):
                d[(cau, f"Mức {m} – số người")] = int(v)
        else:
            k, p = re.match(r"(\d+) \(([\d,]+)%\)", gt).groups()
            d[(cau, f"{cs} – số người")] = int(k)
            d[(cau, f"{cs} – tỷ lệ (%)")] = so(p)
            d[(cau, f"{cs} – mẫu số")] = int(ms)
    return d


def doc_julius():
    """julius_bang_tong_hop.csv: mỗi đáp án 2 dòng '<đáp án> — số người' và '— tỷ lệ (%)'."""
    d = {}
    jl = pd.read_csv(KQ / "julius_bang_tong_hop.csv", encoding="utf-8-sig")
    for r in jl.itertuples():
        cs = r.dap_an_hoac_chi_so.replace(" — ", " – ").replace("Nghỉ hè (tháng 6–8)", "Nghỉ hè")
        if cs.startswith("Xếp hạng"):
            continue
        d[(r.cau, cs)] = r.gia_tri
        if cs.endswith("số người") and not cs.startswith("Mức"):
            d[(r.cau, cs.replace("số người", "mẫu số"))] = r.mau_so
    return d


def dung(goc, ai, cs):
    if ai is None or pd.isna(ai):
        return "không có"
    if cs.endswith("tỷ lệ (%)") or cs in ("Trung bình", "Độ lệch chuẩn mẫu"):
        return "đúng" if abs(round(float(ai), 2) - float(goc)) < 0.006 else "sai"
    return "đúng" if float(ai) == float(goc) else "sai"


def main():
    goc, gem, jul = doc_tu_tinh(), doc_gemini(), doc_julius()
    dong = []
    for (cau, cs), v in goc.items():
        g, j = gem.get((cau, cs)), jul.get((cau, cs))
        dong.append([cau, cs, v, g, j, dung(v, g, cs), dung(v, j, cs)])
    bang = pd.DataFrame(dong, columns=["cau", "chi_so", "so_tu_tinh", "so_gemini", "so_julius",
                                       "gemini_dung", "julius_dung"])
    bang.to_csv(KQ / "bang_kiem_chung_ai.csv", index=False, encoding="utf-8-sig")
    thua_g = set(gem) - set(goc)
    thua_j = set(jul) - set(goc)
    print("Số chỉ số so sánh:", len(bang))
    for cot in ("gemini_dung", "julius_dung"):
        print(cot, bang[cot].value_counts().to_dict())
    print("Chỉ số AI đưa mà không có trong số tự tính:", sorted(thua_g), sorted(thua_j))


if __name__ == "__main__":
    main()
