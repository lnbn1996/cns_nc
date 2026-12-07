# -*- coding: utf-8 -*-
"""Kỹ năng 6, bước 5 - Đối chiếu xu hướng khảo sát với dữ liệu khách sạn (Bồ Đào Nha, 2015-2017).

Hai nguồn KHÔNG ghép bảng; chỉ đặt cạnh nhau ở mức xu hướng.
Đầu vào : ../../98_data/hotel_bookings_clean.csv (chỉ đọc), ../ketqua/kiem_chung_tan_suat.csv
Đầu ra  : ../ketqua/doi_chieu_khach_san.csv (cot: chu_de, nhom, khao_sat_pct, khao_sat_n, khach_san_pct, khach_san_n, ghi_chu)

Chạy: python 06_khaosat\\python\\doi_chieu_khach_san.py
"""
from pathlib import Path

import pandas as pd

GOC = Path(__file__).resolve().parent.parent
KS = GOC.parent / "98_data" / "hotel_bookings_clean.csv"


def main():
    ks = pd.read_csv(KS, usecols=["is_canceled", "lead_time", "market_segment", "arrival_month_num"])
    ts = pd.read_csv(GOC / "ketqua" / "kiem_chung_tan_suat.csv", encoding="utf-8-sig")

    def khao_sat(cau, dap_an):
        r = ts[(ts.cau == cau) & (ts.dap_an == dap_an)].iloc[0]
        return round(100 * r.so_luot / r.mau_so, 1), int(r.mau_so)

    n = len(ks)
    dong = []

    # 1. Thời gian đặt trước: cùng khoảng với câu 4 (Trong ngày = lead_time 0)
    nhom_lt = pd.cut(ks.lead_time, [-1, 0, 3, 7, 30, 10**6],
                     labels=["Trong ngày", "1–3 ngày", "4–7 ngày", "8–30 ngày", "Trên 30 ngày"])
    pt = nhom_lt.value_counts(normalize=True, sort=False) * 100
    for nhom in pt.index:
        kp, kn = khao_sat("c04_dat_truoc", nhom)
        dong.append(["Thời gian đặt trước", nhom, kp, kn, round(pt[nhom], 1), n,
                     "khảo sát: % người trả lời; khách sạn: % lượt đặt (lead_time)"])
    dong.append(["Thời gian đặt trước", "Trung vị lead_time (ngày)", None, None,
                 float(ks.lead_time.median()), n, "chỉ có ở dữ liệu khách sạn"])

    # 2. Kênh đặt: OTA ~ market_segment 'Online TA'; trực tiếp ~ 'Direct'
    seg = ks.market_segment.value_counts(normalize=True) * 100
    kp, kn = khao_sat("c05_kenh_dat", "Ứng dụng/trang đặt phòng như Agoda, Booking, Traveloka")
    dong.append(["Kênh đặt", "Đại lý trực tuyến (OTA)", kp, kn, round(seg.get("Online TA", 0), 1), n,
                 "khảo sát: % người có dùng (chọn nhiều); khách sạn: % lượt có market_segment = Online TA"])
    kp, kn = khao_sat("c05_kenh_dat", "Website hoặc ứng dụng của khách sạn")
    dong.append(["Kênh đặt", "Đặt trực tiếp với khách sạn", kp, kn, round(seg.get("Direct", 0), 1), n,
                 "khảo sát: website/app khách sạn (gọi điện/nhắn tin 53,1% không có nhóm tương ứng rõ); "
                 "khách sạn: market_segment = Direct"])
    kp, kn = khao_sat("c05_kenh_dat", "Qua công ty hoặc đại lý du lịch")
    dong.append(["Kênh đặt", "Đại lý/công ty (ngoại tuyến, doanh nghiệp)", kp, kn,
                 round(seg.get("Offline TA/TO", 0) + seg.get("Corporate", 0), 1), n,
                 "khách sạn: Offline TA/TO + Corporate"])

    # 3. Hủy phòng: tỷ lệ người từng hủy (tự khai) so với tỷ lệ lượt bị hủy
    r = ts[ts.cau == "c07_tung_huy_doi_lich"].set_index("dap_an")
    tung_huy = r.loc[["1 lần", "2 lần trở lên"], "so_luot"].sum()
    dong.append(["Hủy phòng", "Từng hủy/đổi lịch (khảo sát) – lượt bị hủy (khách sạn)",
                 round(100 * tung_huy / r.so_luot.sum(), 1), int(r.so_luot.sum()),
                 round(100 * ks.is_canceled.mean(), 1), n,
                 "khác đơn vị: khảo sát đếm NGƯỜI từng hủy ít nhất 1 lần; khách sạn đếm LƯỢT đặt bị hủy"])

    # 4. Mùa: Nghỉ hè (tháng 6-8) so với tỷ lệ lượt đến tháng 6-8
    kp, kn = khao_sat("c11_thoi_diem_di", "Nghỉ hè")
    he = ks.arrival_month_num.isin([6, 7, 8]).mean() * 100
    dong.append(["Mùa", "Nghỉ hè (tháng 6–8)", kp, kn, round(he, 1), n,
                 "khảo sát: % người thường đi dịp hè (chọn nhiều); khách sạn: % lượt đến tháng 6–8 "
                 "(3/12 tháng = 25% nếu đều)"])

    bang = pd.DataFrame(dong, columns=["chu_de", "nhom", "khao_sat_pct", "khao_sat_n",
                                       "khach_san_pct", "khach_san_n", "ghi_chu"])
    bang.to_csv(GOC / "ketqua" / "doi_chieu_khach_san.csv", index=False, encoding="utf-8-sig")
    print(bang.drop(columns="ghi_chu").to_string(index=False))


if __name__ == "__main__":
    main()
