# -*- coding: utf-8 -*-
"""Kỹ năng 6 - Làm sạch kết quả khảo sát và tính số liệu kiểm chứng.

Đầu vào : ../ket_qua_khao_sat.csv  (CSV xuất nguyên từ Google Sheet của Form, KHÔNG sửa)
Đầu ra  : ../ketqua/
  - phan_hoi_an_danh.csv      file đã ẩn danh, làm sạch -> tải lên Gemini / Julius AI
  - kiem_chung_tan_suat.csv   tần suất + % mọi câu trắc nghiệm (số tự đếm để đối chiếu AI)
  - kiem_chung_likert.csv     n, trung bình, độ lệch chuẩn (mẫu, ddof=1), số người chọn 1..5
  - y_kien_mo.csv             câu 14 hợp lệ (để tự gom chủ đề, đối chiếu AI)
  - nhat_ky_lam_sach.json     các bước làm sạch và số dòng bị ảnh hưởng

Chạy: python 06_khaosat\\python\\lam_sach_khao_sat.py
"""
import json
import re
from pathlib import Path

import pandas as pd

GOC = Path(__file__).resolve().parent.parent
VAO = GOC / "ket_qua_khao_sat.csv"
RA = GOC / "ketqua"

# Tên cột ngắn, theo thứ tự cột của Form (mục 5 của tong-quan-de-tai.md)
COT = (["dau_thoi_gian",
        "c01_nhom_tuoi", "c02_nghe_nghiep", "c03_so_lan_dat_12_thang",
        "c04_dat_truoc", "c05_kenh_dat", "c06_loai_chuyen_di",
        "c07_tung_huy_doi_lich", "c08_ly_do_huy", "c09_huy_mien_phi_de_dat",
        "c10_gia", "c10_vi_tri", "c10_diem_danh_gia", "c10_chinh_sach_huy",
        "c10_tien_nghi", "c10_hinh_anh_thuc_te",
        "c11_thoi_diem_di", "c12_san_sang_dung_ai_goi_y",
        "c13_chap_nhan_ai_phan_tich_du_lieu", "c14_y_kien_mo"])

DON = {  # câu chọn một đáp án: danh sách đáp án đúng theo Form (để kiểm tra)
    "c01_nhom_tuoi": ["18–24", "25–34", "35–44", "45 trở lên"],
    "c02_nghe_nghiep": ["Sinh viên/học viên", "Nhân viên", "Kinh doanh, tự do", "Khác"],
    "c03_so_lan_dat_12_thang": ["Chưa lần nào", "1–2", "3–5", "6 trở lên"],
    "c04_dat_truoc": ["Trong ngày", "1–3 ngày", "4–7 ngày", "8–30 ngày", "Trên 30 ngày"],
    "c06_loai_chuyen_di": ["Cá nhân hoặc cặp đôi", "Gia đình", "Nhóm bạn", "Công tác"],
    "c07_tung_huy_doi_lich": ["Chưa", "1 lần", "2 lần trở lên"],
}
NHIEU = {  # câu chọn nhiều đáp án; có đáp án tự chứa dấu phẩy nên không tách theo dấu phẩy
    "c05_kenh_dat": ["Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka",
                     "Website hoặc ứng dụng của khách sạn", "Gọi điện hoặc nhắn tin",
                     "Qua công ty hoặc đại lý du lịch", "Khác"],
    "c08_ly_do_huy": ["Thay đổi kế hoạch", "Tìm được giá tốt hơn", "Công việc hoặc sức khỏe",
                      "Thời tiết hoặc thiên tai", "Đặt nhiều nơi để so sánh", "Khác"],
    "c11_thoi_diem_di": ["Lễ, Tết", "Nghỉ hè", "Cuối năm", "Cuối tuần", "Ngày thường"],
}
LIKERT = ["c09_huy_mien_phi_de_dat", "c10_gia", "c10_vi_tri", "c10_diem_danh_gia",
          "c10_chinh_sach_huy", "c10_tien_nghi", "c10_hinh_anh_thuc_te",
          "c12_san_sang_dung_ai_goi_y", "c13_chap_nhan_ai_phan_tich_du_lieu"]
KHONG_Y_KIEN = {"không", "không có", "không có ý kiến", "ko", "k", "chưa", "-", "."}

# Tiền tố "𝗔. " ... "𝗭. " (chữ đậm Unicode U+1D5D4..U+1D5ED) do Form đổi nhãn từ 17:17 ngày 04/12/2026
TIEN_TO = re.compile(r"^[\U0001D5D4-\U0001D5ED]\.\s*")


def tach_nhieu(gia_tri, dap_an, cau):
    """Tách ô chọn nhiều đáp án bằng cách khớp với danh sách đáp án (dài trước, ngắn sau)."""
    con_lai, chon = gia_tri, []
    for d in sorted(dap_an, key=len, reverse=True):
        if d in con_lai:
            chon.append(d)
            con_lai = con_lai.replace(d, "")
    if con_lai.strip(" ,;"):
        raise ValueError(f"{cau}: không nhận ra phần '{con_lai}' trong '{gia_tri}'")
    return [d for d in dap_an if d in chon]  # giữ thứ tự đáp án như trên Form


def main():
    RA.mkdir(exist_ok=True)
    tho = pd.read_csv(VAO, encoding="utf-8-sig", dtype=str).fillna("")
    assert tho.shape[1] == len(COT), f"Số cột {tho.shape[1]} khác {len(COT)}"
    df = tho.copy()
    df.columns = COT
    nk = {"file_vao": VAO.name, "so_phan_hoi": len(df), "buoc": []}

    # 1. Xóa dấu thời gian (yêu cầu mục 4, Kỹ năng 6)
    ngay = df["dau_thoi_gian"].str.split().str[0].value_counts().sort_index().to_dict()
    df = df.drop(columns="dau_thoi_gian")
    nk["buoc"].append({"buoc": "Xóa cột dấu thời gian", "so_phan_hoi_theo_ngay": ngay})

    # 2. Bỏ tiền tố chữ đậm, khoảng trắng thừa; gộp nhãn đổi giữa chừng
    co_tien_to = int(df.apply(lambda c: c.map(lambda v: bool(TIEN_TO.match(v)))).any(axis=1).sum())
    df = df.apply(lambda c: c.map(lambda v: TIEN_TO.sub("", v).strip()))
    df["c11_thoi_diem_di"] = df["c11_thoi_diem_di"].str.replace("Nghỉ hè (tháng 6–8)", "Nghỉ hè", regex=False)
    nk["buoc"].append({"buoc": "Bỏ tiền tố 'A. ', 'B. '... (chữ đậm) và gộp 'Nghỉ hè (tháng 6–8)' vào 'Nghỉ hè'",
                       "so_dong_co_tien_to": co_tien_to})

    # 3. Kiểm tra đáp án câu chọn một và Likert
    for c, ds in DON.items():
        la = set(df[c]) - set(ds) - {""}
        assert not la, f"{c}: đáp án lạ {la}"
    for c in LIKERT:
        la = set(df[c]) - {"1", "2", "3", "4", "5", ""}
        assert not la, f"{c}: giá trị lạ {la}"

    # 4. Tách câu chọn nhiều đáp án, ghi lại bằng dấu ';' để AI tách đúng
    tach = {c: df[c].map(lambda v, c=c: tach_nhieu(v, NHIEU[c], c) if v else []) for c in NHIEU}
    for c in NHIEU:
        df[c] = tach[c].map(";".join)
    nk["buoc"].append({"buoc": "Tách câu 5, 8, 11 theo danh sách đáp án, nối lại bằng ';'"})

    # 5. Logic rẽ nhánh: 'Chưa lần nào' ở câu 3 thì các câu 4-14 phải trống
    chua = df["c03_so_lan_dat_12_thang"] == "Chưa lần nào"
    sau = [c for c in df.columns if c[:3] >= "c04"]
    assert not (df.loc[chua, sau] != "").any(axis=None), "Có người 'Chưa lần nào' nhưng trả lời câu sau"
    du = ~chua
    thieu = (df.loc[du, [c for c in sau if c not in ("c08_ly_do_huy", "c14_y_kien_mo")]] == "").any(axis=1)
    assert not thieu.any(), "Có người trả lời đủ nhưng bỏ trống câu bắt buộc"

    # 6. Câu 8 chỉ áp dụng cho người đã từng hủy/đổi lịch (câu 7 khác 'Chưa')
    mau_thuan = du & (df["c07_tung_huy_doi_lich"] == "Chưa") & (df["c08_ly_do_huy"] != "")
    dong = (mau_thuan[mau_thuan].index + 2).tolist()  # số dòng trong file gốc (dòng 1 là tiêu đề)
    df.loc[mau_thuan, "c08_ly_do_huy"] = ""
    nk["buoc"].append({"buoc": "Câu 7 = 'Chưa' nhưng có chọn câu 8: để trống câu 8",
                       "so_phan_hoi": len(dong), "dong_trong_file_goc": dong})

    # 7. Câu 14: 'Không', 'Không có ý kiến'... coi là không trả lời
    khong = df["c14_y_kien_mo"].str.lower().str.strip(" .").isin(KHONG_Y_KIEN) & (df["c14_y_kien_mo"] != "")
    df.loc[khong, "c14_y_kien_mo"] = ""
    nk["buoc"].append({"buoc": "Câu 14 'Không', 'Không có', 'Không có ý kiến' coi là không trả lời",
                       "so_phan_hoi": int(khong.sum())})

    # 8. Ghi nhận (không loại) người chọn cùng một điểm ở mọi câu Likert
    cung = du & (df[LIKERT].nunique(axis=1) == 1)
    nk["buoc"].append({"buoc": "Ghi nhận, không loại: cùng một điểm ở cả 9 câu Likert",
                       "so_phan_hoi": int(cung.sum()),
                       "dong_trong_file_goc": (cung[cung].index + 2).tolist(),
                       "diem": df.loc[cung, LIKERT[0]].value_counts().to_dict()})

    df.insert(0, "ma_phan_hoi", [f"R{i:03d}" for i in range(1, len(df) + 1)])
    df.to_csv(RA / "phan_hoi_an_danh.csv", index=False, encoding="utf-8-sig")

    # ---- Số liệu kiểm chứng ----
    n_tong, n_du = len(df), int(du.sum())
    n_huy = int((du & (df["c07_tung_huy_doi_lich"] != "Chưa")).sum())
    dong_ts = []
    for c, ds in DON.items():
        mau = df if c[:3] <= "c03" else df[du]
        for d in ds:
            k = int((mau[c] == d).sum())
            dong_ts.append([c, "một", d, k, len(mau), round(100 * k / len(mau), 1)])
    for c, ds in NHIEU.items():
        mau = df[du] if c != "c08_ly_do_huy" else df[du & (df["c07_tung_huy_doi_lich"] != "Chưa")]
        for d in ds:
            k = int(tach[c][mau.index].map(lambda l, d=d: d in l).sum()) if c != "c08_ly_do_huy" \
                else int(mau[c].str.split(";").map(lambda l, d=d: d in l).sum())
            dong_ts.append([c, "nhiều", d, k, len(mau), round(100 * k / len(mau), 1)])
    pd.DataFrame(dong_ts, columns=["cau", "loai", "dap_an", "so_luot", "mau_so", "phan_tram"]) \
        .to_csv(RA / "kiem_chung_tan_suat.csv", index=False, encoding="utf-8-sig")

    lk = df.loc[du, LIKERT].astype(int)
    bang = pd.DataFrame({"n": lk.count(), "trung_binh": lk.mean().round(2),
                         "do_lech_chuan_mau": lk.std(ddof=1).round(2)})
    for m in range(1, 6):
        bang[f"chon_{m}"] = (lk == m).sum()
    bang.index.name = "cau"
    bang.to_csv(RA / "kiem_chung_likert.csv", encoding="utf-8-sig")

    ykm = df.loc[df["c14_y_kien_mo"] != "", ["ma_phan_hoi", "c14_y_kien_mo"]]
    ykm.to_csv(RA / "y_kien_mo.csv", index=False, encoding="utf-8-sig")

    nk["ket_qua"] = {"tong_phan_hoi": n_tong, "chua_dat_lan_nao": int(chua.sum()),
                     "tra_loi_du": n_du, "da_tung_huy_doi_lich": n_huy,
                     "co_ly_do_huy_sau_lam_sach": int((df["c08_ly_do_huy"] != "").sum()),
                     "co_y_kien_mo": len(ykm)}
    (RA / "nhat_ky_lam_sach.json").write_text(json.dumps(nk, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(nk["ket_qua"], ensure_ascii=False))


if __name__ == "__main__":
    main()
