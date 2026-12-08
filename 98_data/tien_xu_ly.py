"""Tiền xử lý dữ liệu Hotel Booking Demand cho bài tập nhóm CT999 (việc B2-B6).

Chạy:  python assignment\\98_data\\tien_xu_ly.py
Đầu vào: hotel_bookings.csv.zip (file gốc từ Kaggle, cùng thư mục với script; không sửa file gốc).
Đầu ra (cùng thư mục với script; chạy lại sẽ ghi đè file sạch đang dùng chung):
  - hotel_bookings_clean.csv   : MỘT file dữ liệu sạch dùng chung cho cả nhóm
  - thong_ke_tien_xu_ly.json   : số dòng bị loại ở từng bước, thống kê sau xử lý
  - mo_ta_cot.md               : bảng mô tả cột (tên, ý nghĩa, kiểu, giá trị thiếu)
"""
import json
import zipfile
from pathlib import Path

import pandas as pd

THU_MUC = Path(__file__).resolve().parent
GOC = THU_MUC / "hotel_bookings.csv.zip"
DAU_RA = THU_MUC / "hotel_bookings_clean.csv"

# Ý nghĩa cột theo Antonio, Almeida & Nunes (2019), Data in Brief 22:41-49.
Y_NGHIA = {
    "hotel": "Loại khách sạn: City Hotel (thành phố, Lisbon) hoặc Resort Hotel (nghỉ dưỡng, Algarve)",
    "is_canceled": "Nhãn: 1 = lượt đặt bị hủy, 0 = không hủy",
    "lead_time": "Số ngày từ lúc đặt đến ngày đến",
    "arrival_date_year": "Năm đến",
    "arrival_date_month": "Tháng đến (tên tiếng Anh)",
    "arrival_date_week_number": "Tuần trong năm của ngày đến (1-53)",
    "arrival_date_day_of_month": "Ngày trong tháng của ngày đến",
    "stays_in_weekend_nights": "Số đêm cuối tuần (thứ Bảy, Chủ Nhật) đã đặt",
    "stays_in_week_nights": "Số đêm ngày thường (thứ Hai-thứ Sáu) đã đặt",
    "adults": "Số người lớn",
    "children": "Số trẻ em",
    "babies": "Số em bé",
    "meal": "Gói ăn: BB (bữa sáng), HB (2 bữa), FB (3 bữa), SC (không gói ăn)",
    "country": "Quốc gia của khách (mã ISO 3166-1 alpha-3)",
    "market_segment": "Phân khúc thị trường (TA = đại lý du lịch, TO = hãng lữ hành)",
    "distribution_channel": "Kênh phân phối",
    "is_repeated_guest": "1 = khách quay lại, 0 = khách mới",
    "previous_cancellations": "Số lượt đặt khách đã hủy trước lượt này",
    "previous_bookings_not_canceled": "Số lượt đặt khách không hủy trước lượt này",
    "reserved_room_type": "Mã loại phòng đã đặt (ẩn danh)",
    "assigned_room_type": "Mã loại phòng được giao (ẩn danh)",
    "booking_changes": "Số lần thay đổi lượt đặt đến lúc nhận phòng hoặc hủy",
    "deposit_type": "Loại đặt cọc: No Deposit, Non Refund, Refundable",
    "agent": "Mã đại lý đặt phòng (ẩn danh); 'None' = không qua đại lý",
    "days_in_waiting_list": "Số ngày nằm trong danh sách chờ trước khi được xác nhận",
    "customer_type": "Loại khách: Transient, Transient-Party, Contract, Group",
    "adr": "Giá phòng trung bình mỗi đêm (tổng tiền lưu trú / số đêm)",
    "required_car_parking_spaces": "Số chỗ đỗ xe ô tô khách yêu cầu",
    "total_of_special_requests": "Số yêu cầu đặc biệt",
    "company": "Mã công ty đặt/thanh toán (ẩn danh)",
    "reservation_status": "Trạng thái cuối: Canceled, Check-Out, No-Show",
    "reservation_status_date": "Ngày cập nhật trạng thái cuối",
    # cột tạo thêm
    "arrival_date": "[Tạo thêm] Ngày đến dạng YYYY-MM-DD (ghép năm, tháng, ngày) cho Looker Studio",
    "arrival_month_num": "[Tạo thêm] Tháng đến dạng số 1-12",
    "season": "[Tạo thêm] Mùa theo ngày đến (Bắc bán cầu): Xuan 3-5, He 6-8, Thu 9-11, Dong 12-2",
    "total_nights": "[Tạo thêm] Tổng số đêm = đêm cuối tuần + đêm ngày thường",
    "total_guests": "[Tạo thêm] Tổng số khách = người lớn + trẻ em + em bé",
    "revenue_est": "[Tạo thêm] Doanh thu ước tính = adr x total_nights (tùy chọn cho Scorecard)",
}

THANG = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"], start=1)}
MUA = {12: "Dong", 1: "Dong", 2: "Dong", 3: "Xuan", 4: "Xuan", 5: "Xuan",
       6: "He", 7: "He", 8: "He", 9: "Thu", 10: "Thu", 11: "Thu"}


def doc_goc():
    with zipfile.ZipFile(GOC) as z:
        ten = z.namelist()[0]
        kich_thuoc = z.getinfo(ten).file_size
        with z.open(ten) as f:
            return pd.read_csv(f), kich_thuoc


def bang_mo_ta(df_goc, df_sach):
    dong = ["| # | Cột | Ý nghĩa | Kiểu | Thiếu (gốc) | Trong file sạch |",
            "|---|---|---|---|---|---|"]
    cot = list(df_goc.columns) + [c for c in df_sach.columns if c not in df_goc.columns]
    for i, c in enumerate(cot, 1):
        nguon = df_goc if c in df_goc.columns else df_sach
        kieu = "số" if pd.api.types.is_numeric_dtype(nguon[c]) else "chuỗi"
        thieu = int(df_goc[c].isna().sum()) if c in df_goc.columns else "-"
        if c not in df_sach.columns:
            trang_thai = "đã loại"
        elif c in df_goc.columns:
            trang_thai = "giữ"
        else:
            trang_thai = "tạo thêm"
        dong.append(f"| {i} | `{c}` | {Y_NGHIA.get(c, '')} | {kieu} | {thieu} | {trang_thai} |")
    return "\n".join(dong)


def main():
    df, kich_thuoc = doc_goc()
    goc = df.copy()
    tk = {"goc": {"so_dong": len(df), "so_cot": df.shape[1],
                  "dung_luong_csv_MB": round(kich_thuoc / 1e6, 2),
                  "thieu": {k: int(v) for k, v in df.isna().sum().items() if v > 0},
                  "dong_trung_hoan_toan": int(df.duplicated().sum()),
                  "ty_le_huy": round(df["is_canceled"].mean(), 4)},
          "buoc": []}

    def ghi(buoc, truoc):
        tk["buoc"].append({"buoc": buoc, "loai": truoc - len(df), "con_lai": len(df)})

    # 1. Loại cột: rò rỉ nhãn và thiếu quá nhiều
    df = df.drop(columns=["reservation_status", "reservation_status_date", "company"])

    # 2. Giá trị thiếu
    df["children"] = df["children"].fillna(0).astype(int)
    df["country"] = df["country"].fillna("Unknown")
    df["agent"] = df["agent"].apply(lambda x: "None" if pd.isna(x) else str(int(x)))

    # 3. Gộp nhãn trùng nghĩa: theo bài báo gốc, meal 'Undefined' và 'SC' đều là không gói ăn
    df["meal"] = df["meal"].replace("Undefined", "SC")

    # 4. Loại dòng lỗi/bất thường
    n = len(df)
    df = df[(df["market_segment"] != "Undefined") & (df["distribution_channel"] != "Undefined")]
    ghi("market_segment hoặc distribution_channel = Undefined", n)
    n = len(df)
    df = df[(df["adults"] + df["children"] + df["babies"]) > 0]
    ghi("Tổng số khách = 0", n)
    n = len(df)
    df = df[(df["adr"] >= 0) & (df["adr"] <= 1000)]
    ghi("adr < 0 hoặc adr > 1000 (ngoại lai)", n)

    # 5. Cột tạo thêm
    df["arrival_month_num"] = df["arrival_date_month"].map(THANG)
    df["arrival_date"] = pd.to_datetime(dict(year=df["arrival_date_year"],
                                             month=df["arrival_month_num"],
                                             day=df["arrival_date_day_of_month"])).dt.strftime("%Y-%m-%d")
    df["season"] = df["arrival_month_num"].map(MUA)
    df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    df["total_guests"] = df["adults"] + df["children"] + df["babies"]
    df["revenue_est"] = (df["adr"] * df["total_nights"]).round(2)

    df.to_csv(DAU_RA, index=False, encoding="utf-8")

    tk["sach"] = {
        "so_dong": len(df), "so_cot": df.shape[1],
        "dung_luong_csv_MB": round(DAU_RA.stat().st_size / 1e6, 2),
        "ty_le_huy": round(df["is_canceled"].mean(), 4),
        "ty_le_huy_theo_khach_san": df.groupby("hotel")["is_canceled"].mean().round(4).to_dict(),
        "so_dong_theo_khach_san": df["hotel"].value_counts().to_dict(),
        "khoang_ngay_den": [df["arrival_date"].min(), df["arrival_date"].max()],
        "adr_bang_0": int((df["adr"] == 0).sum()),
        "total_nights_bang_0": int((df["total_nights"] == 0).sum()),
        "dong_trung_hoan_toan": int(df.duplicated().sum()),
        "adr_mo_ta": df["adr"].describe().round(2).to_dict(),
    }
    (THU_MUC / "thong_ke_tien_xu_ly.json").write_text(
        json.dumps(tk, ensure_ascii=False, indent=2), encoding="utf-8")
    (THU_MUC / "mo_ta_cot.md").write_text(
        "# Mô tả các cột - Hotel Booking Demand\n\n"
        "Sinh tự động bởi `tien_xu_ly.py`. Nguồn ý nghĩa cột: Antonio, Almeida & Nunes (2019), "
        "Data in Brief 22:41-49, doi:10.1016/j.dib.2018.11.126.\n\n"
        + bang_mo_ta(goc, df) + "\n", encoding="utf-8")
    print(json.dumps(tk, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
