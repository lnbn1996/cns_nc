"""Khoanh màu các nút ứng với luật chính trên ảnh Decision Tree View (KNIME, tập huấn luyện).

Đầu vào: hinh/02_cay_nhanh_chinh_goc.png (phần trên cây), hinh/02b_cay_nhanh_duoi_goc.png (phần dưới)
Đầu ra:  hinh/02_cay_nhanh_chinh.png, hinh/02b_cay_nhanh_duoi.png
Đỏ = lá (một luật hoàn chỉnh); cam = nút trung gian (nhóm nhiều luật bên dưới).
Số liệu trên nhãn lấy từ ketqua/bang_luat.csv và đọc lại trên ảnh.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HINH = Path(__file__).resolve().parent.parent / "hinh"
DO = (214, 39, 40)
CAM = (230, 120, 0)

# ảnh gốc -> ảnh đích, danh sách (khung nút, vị trí nhãn, màu, các dòng nhãn)
ANH = {
    ("02_cay_nhanh_chinh_goc.png", "02_cay_nhanh_chinh.png"): [
        ((6, 276, 170, 425), (10, 432), DO,
         ["L01 – NẾU đặt cọc = Không hoàn tiền", "THÌ hủy: 99,4% (10.179 lượt)"]),
        ((192, 546, 356, 695), (12, 702), DO,
         ["L02 – NẾU không Non Refund VÀ", "đặt trước ≤ 13 ngày", "THÌ không hủy: hủy 12,0% (17.940 lượt)"]),
        ((565, 816, 729, 965), (470, 972), DO,
         ["L20 – NẾU không Non Refund VÀ", "đặt trước ≥ 14 ngày VÀ từng hủy ≥ 1 lần", "THÌ hủy: 95,2% (1.519 lượt)"]),
    ],
    ("02b_cay_nhanh_duoi_goc.png", "02b_cay_nhanh_duoi.png"): [
        ((938, 326, 1101, 473), (1110, 340), DO,
         ["L20 – từng hủy ≥ 1 lần", "THÌ hủy: 95,2% (1.519 lượt)"]),
        ((379, 596, 543, 743), (300, 750), DO,
         ["L03 – NẾU … chưa từng hủy VÀ phân khúc", "Direct/Corporate/Offline TA/TO/Groups/Complementary",
          "THÌ không hủy: hủy 18,5% (22.920 lượt)"]),
        ((565, 866, 729, 1013), (250, 880), CAM,
         ["Nhánh Online TA/Aviation,", "không có yêu cầu đặc biệt:", "hủy 63,0% (11.299 lượt)",
          "→ gồm các luật L04–L10"]),
        ((751, 866, 915, 1013), (925, 880), CAM,
         ["Nhánh Online TA/Aviation,", "có ≥ 1 yêu cầu đặc biệt:", "hủy 29,9% (19.585 lượt)",
          "→ gồm các luật L11–L19"]),
    ],
}


def main():
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 13)
    except OSError:
        font = ImageFont.load_default()
    for (goc, dich), ds in ANH.items():
        im = Image.open(HINH / goc).convert("RGB")
        ve = ImageDraw.Draw(im)
        for khung, (x, y), mau, dong in ds:
            ve.rectangle(khung, outline=mau, width=4)
            cao = 17
            rong = max(ve.textlength(d, font=font) for d in dong)
            ve.rectangle((x - 4, y - 3, x + rong + 4, y + cao * len(dong) + 1), fill="white", outline=mau, width=1)
            for i, d in enumerate(dong):
                ve.text((x, y + i * cao), d, fill=mau, font=font)
        im.save(HINH / dich)
        print("Đã lưu", HINH / dich)


if __name__ == "__main__":
    main()
