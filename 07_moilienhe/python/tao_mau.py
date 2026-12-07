# -*- coding: utf-8 -*-
"""Kỹ năng 7 - Lấy mẫu ngẫu nhiên dữ liệu khách sạn để tải lên Gemini / Julius AI.

Lý do: file đầy đủ 17 MB có thể vượt giới hạn tải lên của bản miễn phí; hai công cụ phải chạy trên cùng một file.
Đầu vào : ../../98_data/hotel_bookings_clean.csv (chỉ đọc, không sửa)
Đầu ra  : ../ketqua/mau_khach_san_30000.csv  (30.000 dòng, chọn ngẫu nhiên không lặp, seed = 42, giữ nguyên 35 cột)

Chạy: python 07_moilienhe\\python\\tao_mau.py
"""
from pathlib import Path

import pandas as pd

SEED, N = 42, 30_000
GOC = Path(__file__).resolve().parent.parent
VAO = GOC.parent / "98_data" / "hotel_bookings_clean.csv"
RA = GOC / "ketqua" / "mau_khach_san_30000.csv"


def main():
    RA.parent.mkdir(exist_ok=True)
    df = pd.read_csv(VAO)
    mau = df.sample(n=N, random_state=SEED).sort_index()
    mau.to_csv(RA, index=False, encoding="utf-8")
    print(f"Đầy đủ: {len(df)} dòng, tỷ lệ hủy {df.is_canceled.mean():.4f}, City {(df.hotel == 'City Hotel').mean():.4f}, "
          f"ADR TB {df.adr.mean():.2f}")
    print(f"Mẫu   : {len(mau)} dòng, tỷ lệ hủy {mau.is_canceled.mean():.4f}, City {(mau.hotel == 'City Hotel').mean():.4f}, "
          f"ADR TB {mau.adr.mean():.2f}")
    print(f"Dung lượng mẫu: {RA.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
