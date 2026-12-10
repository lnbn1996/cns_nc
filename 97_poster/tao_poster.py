# -*- coding: utf-8 -*-
"""Sinh poster khổ A1 (594 x 841 mm) cho báo cáo nhóm.

Chạy:  python 97_poster/tao_poster.py      -> 97_poster/poster.html
       python 97_poster/xuat_poster.py     -> poster.pdf + poster.png (Edge headless)

Số liệu lấy từ báo cáo LaTeX (Chương 4-5); biểu đồ ADR theo tháng đọc trực tiếp
03_dashboard/ketqua/xu_huong_theo_thang.csv.
"""
import csv
import html
from pathlib import Path

GOC = Path(__file__).resolve().parent
DU_AN = GOC.parent

# ---------------------------------------------------------------- màu
NAVY = "#174a85"      # xanh đậm: chữ tiêu đề
NAVY_2 = "#1f5fa8"    # xanh chủ đạo (dải tiêu đề, cột chính)
TEAL = "#5b9bd5"      # xanh sáng: cột phụ
AMBER = "#2f80c9"     # (giữ tên biến cũ) xanh nhấn
SKY = "#d9eaf8"       # xanh nhạt: dải tiêu đề mục
BG = "#eef5fc"        # nền trang
LINE = "#c9dff2"      # viền thẻ
INK = "#1b2a3d"
INK_2 = "#5a6a80"
GRID = "#e3ecf5"
C_CITY = "#257de0"     # categorical slot 1
C_RESORT = "#f47230"   # categorical slot 2
C_HUY = "#d9483b"      # nhãn "Hủy"
C_KHONG = "#257de0"    # nhãn "Không hủy"


def so(x, d=1):
    """Định dạng số kiểu Việt Nam: dấu phẩy thập phân."""
    return f"{x:.{d}f}".replace(".", ",")


def esc(s):
    return html.escape(s, quote=True)


# ================================================================ BIỂU ĐỒ SVG
def svg_adr_theo_thang(w=640, h=330):
    rows = list(csv.DictReader(open(DU_AN / "03_dashboard/ketqua/xu_huong_theo_thang.csv",
                                    encoding="utf-8-sig")))
    thang = sorted({r["thang_nam"] for r in rows})
    data = {k: {r["thang_nam"]: float(r["adr_trung_binh"]) for r in rows if r["hotel"] == k}
            for k in ("City Hotel", "Resort Hotel")}
    L, R, T, B = 52, 146, 18, 46
    pw, ph = w - L - R, h - T - B
    y0, y1 = 40, 220
    X = lambda i: L + pw * i / (len(thang) - 1)
    Y = lambda v: T + ph * (1 - (v - y0) / (y1 - y0))
    o = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
         f'aria-label="Giá phòng trung bình mỗi đêm theo tháng của khách sạn thành phố và khu nghỉ dưỡng, 07/2015 đến 08/2017">']
    # dải tháng 7-8 (giai đoạn đảo chiều)
    for i, t in enumerate(thang):
        if t.endswith("-07"):
            x_a, x_b = X(i) - pw / 50, X(min(i + 1, len(thang) - 1)) + pw / 50
            o.append(f'<rect x="{x_a:.1f}" y="{T}" width="{x_b - x_a:.1f}" height="{ph}" fill="#fff1e6"/>')
    for v in range(40, 221, 30):
        o.append(f'<line x1="{L}" x2="{L + pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
        o.append(f'<text x="{L - 8}" y="{Y(v) + 5:.1f}" text-anchor="end" class="ax">{v}</text>')
    for i, t in enumerate(thang):
        if t[5:] in ("01", "07"):
            o.append(f'<text x="{X(i):.1f}" y="{T + ph + 22}" text-anchor="middle" class="ax">{t[5:]}/{t[2:4]}</text>')
    o.append(f'<text x="{L}" y="{h - 4}" class="ax">Tháng/năm · dải cam = tháng 7–8</text>')
    for k, c in (("City Hotel", C_CITY), ("Resort Hotel", C_RESORT)):
        pts = " ".join(f"{X(i):.1f},{Y(data[k][t]):.1f}" for i, t in enumerate(thang))
        o.append(f'<polyline points="{pts}" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>')
        last = data[k][thang[-1]]
        o.append(f'<circle cx="{X(len(thang) - 1):.1f}" cy="{Y(last):.1f}" r="5" fill="{c}" stroke="#fff" stroke-width="2"/>')
        o.append(f'<text x="{X(len(thang) - 1) + 10:.1f}" y="{Y(last) + 6:.1f}" class="lbl">{"Nghỉ dưỡng" if k.startswith("Resort") else "Thành phố"} {so(last, 0)}</text>')
    # chú thích đỉnh
    i_pk = thang.index("2017-08")
    o.append(f'<text x="{X(i_pk) - 12:.1f}" y="{Y(207.35) - 2:.1f}" text-anchor="end" class="note">đỉnh 207,35</text>')
    o.append("</svg>")
    return "".join(o)


def svg_thanh_ngang(items, w=640, vmax=1.0, fmt=lambda v: so(v, 3), bar_h=26, gap=12,
                    label_w=300, ref=None, ref_label=None, aria=""):
    """items: (nhãn, giá trị, màu, chữ_phụ)."""
    pad_r = 86
    h = len(items) * (bar_h + gap) + (34 if ref is not None else 6)
    pw = w - label_w - pad_r
    o = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(aria)}">']
    top = 26 if ref is not None else 2
    for j, (lab, v, c, sub) in enumerate(items):
        y = top + j * (bar_h + gap)
        bw = max(pw * v / vmax, 2)
        o.append(f'<text x="{label_w - 12}" y="{y + bar_h * 0.68:.1f}" text-anchor="end" class="lbl">{esc(lab)}</text>')
        o.append(f'<path d="M{label_w},{y} h{bw - 4:.1f} q4,0 4,4 v{bar_h - 8} q0,4 -4,4 h-{bw - 4:.1f} z" fill="{c}"/>')
        o.append(f'<text x="{label_w + bw + 8:.1f}" y="{y + bar_h * 0.68:.1f}" class="val">{fmt(v)}</text>')
        if sub:
            o.append(f'<text x="{label_w + bw + 8 + 9 * len(fmt(v)) + 18:.1f}" y="{y + bar_h * 0.68:.1f}" class="ax">{esc(sub)}</text>')
    if ref is not None:
        x = label_w + pw * ref / vmax
        o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="18" y2="{h - 4}" stroke="{INK_2}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        o.append(f'<text x="{x:.1f}" y="13" text-anchor="middle" class="ax">{esc(ref_label)}</text>')
    o.append("</svg>")
    return "".join(o)


def svg_cot_doc(items, w=640, h=300, vmax=70, ref=None, ref_label="", aria=""):
    """Cột dọc: (nhãn, dòng 2, giá trị %, màu)."""
    L, R, T, B = 12, 12, 34, 64
    pw, ph = w - L - R, h - T - B
    n = len(items)
    slot = pw / n
    bw = slot * 0.56
    Y = lambda v: T + ph * (1 - v / vmax)
    o = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(aria)}">']
    o.append(f'<line x1="{L}" x2="{L + pw}" y1="{T + ph}" y2="{T + ph}" stroke="#9aa5b5" stroke-width="1.5"/>')
    for j, (lab, lab2, v, c) in enumerate(items):
        x = L + slot * j + (slot - bw) / 2
        y = Y(v)
        o.append(f'<path d="M{x:.1f},{T + ph} V{y + 4:.1f} q0,-4 4,-4 h{bw - 8:.1f} q4,0 4,4 V{T + ph} z" fill="{c}"/>')
        o.append(f'<text x="{x + bw / 2:.1f}" y="{y - 8:.1f}" text-anchor="middle" class="val">{so(v)}%</text>')
        o.append(f'<text x="{x + bw / 2:.1f}" y="{T + ph + 24}" text-anchor="middle" class="lbl b" style="font-size:15px">{esc(lab)}</text>')
        o.append(f'<text x="{x + bw / 2:.1f}" y="{T + ph + 46}" text-anchor="middle" class="ax" style="font-size:14px">{esc(lab2)}</text>')
    if ref is not None:
        o.append(f'<line x1="{L}" x2="{L + pw}" y1="{Y(ref):.1f}" y2="{Y(ref):.1f}" stroke="{INK_2}" stroke-width="1.5" stroke-dasharray="6 5"/>')
        o.append(f'<text x="{L + 4}" y="{Y(ref) - 7:.1f}" class="ax">{esc(ref_label)}</text>')
    o.append("</svg>")
    return "".join(o)


# ================================================================ NỘI DUNG
def the(so_muc, tieu_de, noi_dung, cls=""):
    return (f'<section class="card {cls}"><h2><span class="no">{so_muc}</span>{tieu_de}</h2>'
            f'<div class="body">{noi_dung}</div></section>')


def tao_html():
    kpi = [
        ("119.203", "lượt đặt phòng được phân tích", "2 khách sạn · 2015–2017", NAVY_2),
        ("37,07%", "lượt đặt bị hủy", "44.194 lượt", NAVY_2),
        ("81,2%", "dự đoán đúng hủy / không hủy", "mô hình cây quyết định", NAVY_2),
        ("16,72 triệu €", "giá trị phòng bị hủy (ước tính)", "39,15% tổng giá trị đặt phòng", NAVY_2),
        ("113", "người Việt trả lời khảo sát", "ẩn danh · 81 người trả lời đầy đủ", NAVY_2),
    ]
    kpi_html = "".join(
        f'<div class="kpi" style="--c:{c}"><div class="kv">{v}</div><div class="kl">{l}</div>'
        f'<div class="ks">{s}</div></div>' for v, l, s, c in kpi)

    # ---------- cột 1
    boi_canh = """
<p>Hủy phòng làm khách sạn thất thu, khó dự báo số phòng có khách và khó định giá. Nhóm phân tích bộ dữ liệu
mở <b>Hotel Booking Demand</b> (Antonio và cộng sự, 2019) bằng <b>công cụ miễn phí</b>, tính lại mọi kết quả
bằng Python và so sánh với khảo sát người Việt.</p>
<h3>Câu hỏi nghiên cứu</h3>
<ol class="rq">
<li>Yếu tố nào khiến một lượt đặt dễ bị hủy? Có dự đoán trước được không, và rút ra được những quy tắc nào?</li>
<li>Các lượt đặt chia thành những nhóm hành vi nào, nhóm nào hay hủy nhất?</li>
<li>Giá phòng trung bình mỗi đêm phụ thuộc vào những yếu tố nào?</li>
<li>Lượt đặt, tỷ lệ hủy và giá phòng thay đổi ra sao theo tháng, theo mùa ở khách sạn thành phố và khu nghỉ dưỡng?</li>
</ol>"""

    quy_trinh = """
<div class="flow">
  <div class="row2">
    <div class="fb f1"><b>Dữ liệu đặt phòng</b>119.390 lượt · 2 khách sạn · giấy phép mở CC BY 4.0</div>
    <div class="fb f2"><b>Khảo sát người Việt</b>Google Forms · 14 câu · ẩn danh · 113 phản hồi</div>
  </div>
  <div class="arr">▼</div>
  <div class="fb f3"><b>Làm sạch dữ liệu (10 bước)</b>bỏ cột tiết lộ trước kết quả hủy, bỏ dòng lỗi → còn 119.203 lượt</div>
  <div class="arr">▼</div>
  <div class="row3">
    <div class="fb f4"><b>KNIME</b>Phân loại · Gom nhóm<br>Quy tắc · Dự đoán giá</div>
    <div class="fb f4"><b>Looker Studio</b>Bảng điều khiển<br>(đối chiếu Power BI)</div>
    <div class="fb f4"><b>Gemini · Julius AI</b>Phân tích khảo sát<br>Tìm mối liên hệ</div>
  </div>
  <div class="arr">▼</div>
  <div class="fb f5"><b>Kiểm tra lại bằng Python</b>tính lại độc lập mọi con số, kể cả số do AI đưa ra</div>
  <div class="arr">▼</div>
  <div class="fb f6"><b>Khuyến nghị cho khách sạn</b>cảnh báo từng lượt đặt + chính sách riêng cho từng nhóm khách</div>
</div>"""

    dao_duc = """
<ul>
<li><b>Dữ liệu mở</b> (giấy phép CC BY 4.0), đã xóa mọi thông tin nhận diện khách và khách sạn.</li>
<li><b>Khảo sát ẩn danh:</b> không thu tên, email, số điện thoại, xóa cả thời điểm trả lời.</li>
<li><b>Chỉ đưa dữ liệu đã ẩn danh</b> lên Looker Studio, Gemini, Julius AI.</li>
<li><b>Chia sẻ an toàn</b> qua kho GitHub riêng tư và nhóm Zalo, lưu lại mọi câu lệnh đã dùng với AI.</li>
</ul>"""

    # ---------- cột 2
    do_nhay = [
        ("Chia ngẫu nhiên 70/30", 0.868, NAVY_2, ""),
        ("Chỉ tính lượt không trùng", 0.806, NAVY_2, ""),
        ("Bỏ hết lượt trùng lặp", 0.795, NAVY_2, ""),
        ("Học 2015–2016, thử 2017", 0.818, TEAL, ""),
        ("Học 2015–2016, thử 2017, bỏ trùng", 0.760, TEAL, ""),
    ]
    phan_loai = f"""
<div class="split">
  <div>
    <h3>Trên 35.761 lượt</h3>
    <table class="cm">
      <tr><th></th><th>Dự đoán<br>không hủy</th><th>Dự đoán<br>hủy</th></tr>
      <tr><th>Thực tế<br>không hủy</th><td class="ok">20.904</td><td>1.599</td></tr>
      <tr><th>Thực tế<br>hủy</th><td>5.120</td><td class="ok">8.138</td></tr>
    </table>
  </div>
  <div class="mets">
    <div><span>81,2%</span>dự đoán đúng<br><small>đoán bừa: 62,9%</small></div>
    <div><span>83,6%</span>báo hủy là đúng</div>
    <div><span>61,4%</span>lượt hủy thật<br>được phát hiện</div>
    <div><span>0,839</span>AUC<br><small>tối đa là 1</small></div>
  </div>
</div>
<h3>Mô hình còn tốt khi đổi cách kiểm tra? (AUC)</h3>
{svg_thanh_ngang(do_nhay, w=650, vmax=1.0, label_w=340, bar_h=22, gap=8, aria="AUC theo năm cách kiểm tra mô hình")}
<p class="cap">AUC đo khả năng tách lượt hủy và không hủy (0,5 = đoán bừa, 1 = hoàn hảo). Bỏ các lượt trùng
(đặt phòng theo đoàn) và thử trên năm sau, AUC còn <b>0,760</b>: sát thực tế hơn nhưng vẫn tốt hơn đoán bừa.</p>"""

    luat = [
        ("Đặt cọc không hoàn tiền", 99.4, C_HUY),
        ("Từng hủy, đặt trước ≥ 14 ngày", 95.2, C_HUY),
        ("Đại lý trực tuyến, đặt trước ≥ 131 ngày", 74.3, C_HUY),
        ("Đại lý trực tuyến, giá > 101,7 €/đêm", 66.7, C_HUY),
        ("Đại lý trực tuyến, có yêu cầu đặc biệt", 29.0, C_KHONG),
        ("Đặt trực tiếp, công ty, đoàn khách", 18.5, C_KHONG),
        ("Đặt sát ngày (≤ 13 ngày)", 12.0, C_KHONG),
        ("Có yêu cầu đặc biệt và chỗ đỗ xe", 0.0, C_KHONG),
    ]
    dien_giai = f"""
<h3>Tỷ lệ hủy theo 8 quy tắc NẾU… THÌ… quan trọng nhất</h3>
<div class="legend"><i style="background:{C_HUY}"></i>quy tắc dẫn tới <b>hủy</b><i style="background:{C_KHONG}"></i>quy tắc dẫn tới <b>không hủy</b></div>
{svg_thanh_ngang([(a, b, c, "") for a, b, c in luat], w=650, vmax=100, label_w=380, bar_h=21, gap=8,
                 fmt=lambda v: so(v) + "%", aria="Tỷ lệ hủy của 8 quy tắc quan trọng nhất")}
<p class="cap">8 quy tắc bao phủ <b>86,8%</b> lượt đặt, kết quả ổn định trên dữ liệu kiểm tra. Yếu tố quan trọng nhất:
<b>loại đặt cọc, thời gian đặt trước, từng hủy hay chưa, kênh đặt, số yêu cầu đặc biệt</b>. Đặt cọc không hoàn tiền hủy
99,4% vì phần lớn là phòng đại lý giữ cho đoàn rồi trả lại.</p>"""

    cum = [
        ("Nhiều yêu cầu", "đặc biệt", 21.2, NAVY_2), ("Một mình", "công tác", 28.7, NAVY_2),
        ("Dài ngày", "khoảng 9 đêm", 34.5, NAVY_2), ("Phổ thông", "đông nhất", 35.1, NAVY_2),
        ("Gia đình", "giá cao", 40.5, C_RESORT), ("Khách đoàn", "đặt rất sớm", 64.6, C_HUY),
    ]
    gom_nhom = f"""
<h3>Tỷ lệ hủy của 6 nhóm hành vi (thuật toán k-Means)</h3>
{svg_cot_doc(cum, w=650, h=245, vmax=75, ref=37.5, ref_label="trung bình 37,5%",
             aria="Tỷ lệ hủy của sáu nhóm hành vi đặt phòng")}
<p class="cap">Nhóm <b>khách đoàn đặt rất sớm</b> (đại lý giữ nhiều phòng cùng lúc cho đoàn) đặt trước trung bình 294 ngày. Nhóm <b>gia đình, giá cao</b>
(trung bình 3 khách/phòng) trả 188 €/đêm. Bỏ các lượt đặt cọc không hoàn tiền, tỷ lệ hủy giữa các nhóm vẫn chênh 21,6 điểm phần trăm.</p>"""

    # ---------- cột 3
    hq = [
        ("Hồi quy tuyến tính", 0.541, TEAL, ""),
        ("Random Forest (rừng ngẫu nhiên)", 0.648, NAVY_2, ""),
        ("Tuyến tính, gồm cả lượt hủy", 0.523, "#a9bccf", ""),
        ("Tuyến tính, học 2015–16, thử 2017", 0.514, "#a9bccf", ""),
    ]
    hoi_quy = f"""
<h3>Phần trăm biến động giá được giải thích</h3>
{svg_thanh_ngang(hq, w=650, vmax=0.8, label_w=340, fmt=lambda v: so(v * 100) + "%",
                 aria="Phần trăm biến động giá phòng được giải thích của bốn mô hình")}
<p class="cap">Hồi quy tuyến tính giải thích 54,1% (sai lệch khoảng 32 €/đêm), Random Forest nâng lên <b>64,8%</b>:
giá phụ thuộc <b>phi tuyến</b>. Chênh giá lớn nhất: loại phòng (82 €), tháng (66 €), gói bữa ăn (43 €), loại khách sạn
(23 €), mỗi khách thêm (16 €).</p>"""

    mua_vu = f"""
<h3>Giá trung bình mỗi đêm (€), 7/2015 – 8/2017</h3>
<div class="legend"><i style="background:{C_CITY}"></i>Khách sạn thành phố (City Hotel)<i style="background:{C_RESORT}"></i>Khu nghỉ dưỡng (Resort Hotel)</div>
{svg_adr_theo_thang(w=650, h=300)}
<p class="cap">Bảng điều khiển Looker Studio 2 trang, dựng lại trên Power BI khớp 100%. Khu nghỉ dưỡng đắt hơn khách
sạn thành phố vào <b>tháng 7–8 cả ba năm</b>, mùa hè đắt hơn mùa đông 71%. <b>Tháng 5</b> nhiều lượt đặt nhất. Khách sạn
thành phố bị hủy nhiều hơn ở 24/26 tháng.</p>"""

    cv = [
        ("Loại đặt cọc", 0.477, NAVY_2, ""), ("Khách Bồ Đào Nha", 0.334, NAVY_2, ""),
        ("Thời gian đặt trước", 0.317, NAVY_2, ""), ("Từng hủy trước đó", 0.268, NAVY_2, ""),
        ("Số yêu cầu đặc biệt", 0.267, NAVY_2, ""), ("Phân khúc khách hàng", 0.261, NAVY_2, ""),
    ]
    ai = f"""
<div class="split2">
  <div class="big"><span>84,0%</span>người Việt đặt phòng trước tối đa 7 ngày<br><small>dữ liệu Bồ Đào Nha: 16,5%</small></div>
  <div class="big"><span>4,54/5</span>điểm quan trọng của<br>chính sách hủy miễn phí</div>
</div>
<h3>Mức liên hệ với việc hủy (0 = không, 1 = rất mạnh)</h3>
{svg_thanh_ngang(cv, w=650, vmax=0.6, label_w=260, bar_h=22, gap=9, aria="Mức liên hệ giữa các yếu tố và việc hủy phòng")}
<p class="cap">Trên mẫu 30.000 lượt, <b>Gemini đúng 96/96, Julius AI đúng 57/57</b> con số, không có số bịa. Điểm yếu
nằm ở diễn giải (Gemini dễ kết luận quá mức, Julius AI bỏ sót 4 mối liên hệ mạnh). Khảo sát lấy mẫu thuận tiện,
chưa đại diện cả nước.</p>"""

    cong_cu = """
<table class="tools">
<tr><th>Công cụ</th><th>Điểm mạnh</th><th>Hạn chế</th></tr>
<tr><td><b>KNIME</b></td><td>Kéo thả trực quan, xuất quy tắc không cần lập trình</td><td>Một số chức năng có sẵn cần kiểm tra lại</td></tr>
<tr><td><b>Python</b></td><td>Chạy lại cho kết quả y hệt, dùng để kiểm tra</td><td>Cần biết lập trình</td></tr>
<tr><td><b>Looker Studio</b></td><td>Bảng điều khiển trên web, chia sẻ miễn phí</td><td>Phải đưa dữ liệu lên đám mây</td></tr>
<tr><td><b>Gemini / Julius AI</b></td><td>Gemini tìm nhanh, Julius AI kiểm định chặt</td><td>Phần diễn giải cần người kiểm tra</td></tr>
</table>"""

    # ---------- dải dưới
    gt = [
        ("1", "Dự đoán hủy tốt hơn đoán bừa", "đúng 81,2% (đoán bừa 62,9%)", True),
        ("2", "Các nhóm hành vi hủy khác nhau rõ rệt", "từ 21,2% đến 64,6%", True),
        ("3", "Random Forest dự đoán giá tốt hơn tuyến tính", "54,1% → 64,8%", True),
        ("4", "Mùa hè, khu nghỉ dưỡng đắt hơn thành phố", "tháng 7–8, cả 3 năm", True),
        ("5", "Khảo sát Việt cùng xu hướng, số AI đáng tin", "khác về đặt trước, diễn giải AI cần kiểm tra", False),
    ]
    gt_html = "".join(
        f'<tr><td class="hc">{a}</td><td>{b}</td><td class="ev">{c}</td><td><span class="badge {"ok" if d else "part"}">'
        f'{"✓ Được xác nhận" if d else "◐ Xác nhận một phần"}</span></td></tr>' for a, b, c, d in gt)

    khuyen_nghi = """
<ol class="kn">
<li><b>Cảnh báo sớm lượt đặt rủi ro cao:</b> nhắc xác nhận, yêu cầu cọc với khách từng hủy.</li>
<li><b>Tách riêng phòng đặt theo đoàn</b> khỏi khách lẻ, yêu cầu đại lý chốt danh sách khách trước 30–60 ngày.</li>
<li><b>Khuyến khích đặt trực tiếp</b> với khách sạn (chỉ hủy 15,37%).</li>
<li><b>Giá theo mùa:</b> khu nghỉ dưỡng siết hủy tháng 7–8, thành phố kiểm soát tháng 4–6, 9–10.</li>
<li><b>Khách Việt:</b> hủy linh hoạt ngắn hạn, công khai ảnh, phí và tiền cọc.</li>
</ol>"""

    ket_luan = """
<ol class="kl">
<li><b>Loại đặt cọc, thời gian đặt trước, việc từng hủy</b> là ba dấu hiệu báo hủy mạnh nhất.</li>
<li><b>Khách đoàn đặt rất sớm và gia đình trả giá cao</b> là hai nhóm cần quản lý rủi ro hủy nhất.</li>
<li><b>Không công cụ miễn phí nào tốt cho mọi khâu:</b> nên kết hợp KNIME, Python, Looker Studio, Gemini và Julius AI.</li>
</ol>
<p class="lim">Hạn chế: chỉ 2 khách sạn Bồ Đào Nha trước COVID-19, mới là mối liên hệ, chưa phải nguyên nhân.</p>"""

    tv = [("LeNguyenBaoNgoc", "Lê Nguyễn Bảo Ngọc", "M2526009", "34%"),
          ("TranThiThanhHang", "Trần Thị Thanh Hằng", "M2526004", "33%"),
          ("NguyenThanhAn", "Nguyễn Thành An", "M2526001", "33%")]
    tv_html = "".join(
        f'<div class="mem"><img src="assets/{f}.jpg" alt="{n}"><div><b>{n}</b><span>MSHV: {m} · đóng góp {p}</span></div></div>'
        for f, n, m, p in tv)

    tltk = """<ol>
<li>Antonio, N., de Almeida, A., &amp; Nunes, L. (2019). Hotel booking demand datasets. <i>Data in Brief, 22</i>, 41–49.</li>
<li>Silvestre, P., Antonio, N., &amp; Carrasco, P. (2026). Navigating uncertainty: Enhancing hotel cancellation predictions with adaptive machine learning. <i>Information Technology &amp; Tourism, 28</i>, Article 9.</li>
<li>Yang, D., &amp; Miao, X. (2024). Predicting hotel booking cancellations using tree-based neural network. <i>PeerJ Computer Science, 10</i>, e2473.</li>
<li>Sop, S. A., &amp; Kurçer, D. (2024). What if ChatGPT generates quantitative research data? A case study in tourism. <i>Journal of Hospitality and Tourism Technology, 15</i>(2), 329–343.</li>
</ol>"""

    col1 = (the(1, "Bối cảnh và câu hỏi nghiên cứu", boi_canh)
            + the(2, "Dữ liệu và quy trình", quy_trinh)
            + the(3, "Đạo đức và chia sẻ dữ liệu", dao_duc)
            + the(4, "So sánh công cụ miễn phí", cong_cu))
    col2 = (the(5, "Kỹ năng 1 · Dự đoán hủy phòng", phan_loai)
            + the(6, "Kỹ năng 4 · Quy tắc giải thích hủy", dien_giai)
            + the(7, "Kỹ năng 2 · Phân nhóm hành vi", gom_nhom))
    col3 = (the(8, "Kỹ năng 5 · Dự đoán giá phòng", hoi_quy)
            + the(9, "Kỹ năng 3 · Xu hướng theo mùa", mua_vu)
            + the(10, "Kỹ năng 6–7 · Khảo sát và AI", ai))

    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<title>Poster – Khai thác dữ liệu đặt phòng khách sạn</title>
<style>
@page {{ size: 594mm 841mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 2245px; height: 3178px; overflow: hidden; }}
body {{ font-family: "Segoe UI", Arial, sans-serif; color: {INK}; background: {BG};
       -webkit-print-color-adjust: exact; print-color-adjust: exact; position: relative; overflow: hidden; }}
svg text {{ font-family: "Segoe UI", Arial, sans-serif; }}
.ax {{ font-size: 16px; fill: {INK_2}; }}
.lbl {{ font-size: 18px; fill: {INK}; }}
.lbl.b {{ font-weight: 700; }}
.val {{ font-size: 18px; font-weight: 700; fill: {INK}; }}
.note {{ font-size: 16px; font-weight: 600; fill: {INK}; }}

.topbar {{ height: 124px; background: #fff; display: flex; align-items: center; gap: 26px; padding: 0 70px;
          border-top: 12px solid {TEAL}; }}
.topbar img {{ height: 86px; width: auto; }}
header {{ height: 485px; background: {NAVY_2}; color: #fff; display: flex; align-items: center;
         padding: 40px 70px; gap: 50px; border-bottom: 10px solid #8ec2ec; }}
.htext {{ flex: 1; }}
.org {{ color: #d6e8f8; font-weight: 700; font-size: 25px; letter-spacing: 1px; }}
h1 {{ font-size: 60px; line-height: 1.1; font-weight: 800; margin: 10px 0 8px; letter-spacing: .5px; }}
.en {{ font-size: 28px; color: #d6e8f8; }}
.mems {{ display: flex; gap: 44px; margin-top: 10px; }}
.mem {{ display: flex; align-items: center; gap: 16px; }}
.mem img {{ width: 88px; height: 88px; border-radius: 50%; object-fit: cover; object-position: center 20%;
           border: 4px solid #fff; background: #fff; }}
.mem b {{ display: block; font-size: 27px; white-space: nowrap; color: #fff; }}
.mem span {{ font-size: 19px; color: #d6e8f8; white-space: nowrap; }}
.meta {{ font-size: 22px; color: #d6e8f8; margin-top: 10px; }}
.gvhd {{ font-size: 27px; font-weight: 700; color: #fff; margin-top: 10px; }}
.hside {{ flex: none; width: 300px; border-left: 2px solid rgba(255,255,255,.35); text-align: center; padding: 20px 0; }}
.hn {{ font-size: 140px; font-weight: 800; line-height: 1; }}
.hl {{ font-size: 26px; font-weight: 700; color: #d6e8f8; margin-top: 8px; line-height: 1.25; }}

.kpis {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 32px; padding: 28px 56px 0; }}
.kpi {{ background: #fff; border-radius: 14px; border: 1px solid {LINE}; border-top: 10px solid var(--c); padding: 10px 22px;
       text-align: center; }}
.kv {{ font-size: 46px; font-weight: 800; color: var(--c); line-height: 1.1; }}
.kl {{ font-size: 22px; font-weight: 700; margin-top: 4px; }}
.ks {{ font-size: 18px; color: {INK_2}; }}

main {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 40px; padding: 22px 56px 0; }}
.col {{ display: flex; flex-direction: column; gap: 22px; }}
.card {{ background: #fff; border-radius: 16px; border: 1px solid {LINE}; overflow: hidden; }}
.card h2 {{ background: {SKY}; color: {NAVY}; font-size: 30px; font-weight: 700; padding: 12px 24px;
           display: flex; align-items: center; gap: 16px; }}
.card h2 .no {{ background: {NAVY_2}; color: #fff; width: 46px; height: 46px; border-radius: 50%;
               display: inline-flex; align-items: center; justify-content: center; font-size: 26px; flex: none; }}
.body {{ padding: 14px 24px 16px; font-size: 20px; line-height: 1.42; }}
.body p + p, .body p + h3, .body svg + p, .body table + h3 {{ margin-top: 10px; }}
.body h3 {{ color: {NAVY_2}; font-size: 23px; margin: 12px 0 8px; }}
.body h3:first-child {{ margin-top: 0; }}
.body b {{ color: {NAVY}; }}
.cap {{ font-size: 19px; color: #2c3546; margin-top: 8px; }}
ul, ol {{ padding-left: 28px; }}
li {{ margin: 4px 0; }}
li::marker {{ color: {NAVY_2}; font-weight: 700; }}
ol.rq {{ padding-left: 30px; }}

.flow {{ display: flex; flex-direction: column; align-items: stretch; }}
.fb {{ border-radius: 10px; color: #fff; text-align: center; padding: 7px 10px; font-size: 17px; line-height: 1.25; }}
.fb b {{ display: block; color: #fff; font-size: 20px; }}
.f1 {{ background: {NAVY_2}; }} .f2 {{ background: #3f8fd2; }} .f3 {{ background: #2d77bd; }}
.f4 {{ background: #4a90cf; }} .f5 {{ background: #1f5fa8; }} .f6 {{ background: {NAVY}; }}
.row2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
.row3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; }}
.arr {{ text-align: center; color: #8ab4dc; font-size: 15px; line-height: 1.1; }}

.split {{ display: grid; grid-template-columns: 1.15fr 1fr; gap: 20px; align-items: start; }}
table.cm {{ border-collapse: separate; border-spacing: 4px; width: 100%; font-size: 18px; }}
table.cm th {{ font-weight: 600; color: {INK_2}; font-size: 16px; line-height: 1.2; }}
table.cm td {{ background: {SKY}; text-align: center; font-size: 30px; font-weight: 800; padding: 14px 4px;
              border-radius: 8px; color: {NAVY}; }}
table.cm td.ok {{ background: {NAVY_2}; color: #fff; }}
.mets {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 34px; }}
.mets div {{ background: {BG}; border-radius: 10px; padding: 8px; text-align: center; font-size: 17px; line-height: 1.25; }}
.mets span {{ display: block; font-size: 32px; font-weight: 800; color: {NAVY_2}; }}
.mets small {{ color: {INK_2}; font-size: 15px; }}
.legend {{ font-size: 18px; color: {INK_2}; margin-bottom: 8px; }}
.legend i {{ display: inline-block; width: 18px; height: 18px; border-radius: 4px; vertical-align: -3px; margin: 0 8px 0 18px; }}
.legend i:first-child {{ margin-left: 0; }}
.split2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 6px; }}
.big {{ background: {BG}; border-radius: 12px; padding: 12px; text-align: center; font-size: 18px; line-height: 1.3; }}
.big span {{ display: block; font-size: 46px; font-weight: 800; color: {NAVY_2}; }}
.big small {{ color: {INK_2}; font-size: 16px; }}
table.tools {{ width: 100%; border-collapse: collapse; font-size: 17px; line-height: 1.25; }}
table.tools th {{ text-align: left; background: {SKY}; color: {NAVY}; padding: 5px 8px; }}
table.tools td {{ padding: 5px 8px; border-bottom: 1px solid {GRID}; vertical-align: top; }}

.band {{ display: grid; grid-template-columns: 1.35fr 1fr 1fr; gap: 40px; padding: 22px 56px 0; }}
table.gt {{ width: 100%; border-collapse: collapse; font-size: 18px; line-height: 1.25; }}
table.gt td {{ padding: 6px 6px; border-bottom: 1px solid {GRID}; vertical-align: middle; }}
table.gt td.hc {{ font-weight: 800; color: {NAVY_2}; width: 48px; }}
table.gt td.ev {{ color: {INK_2}; font-size: 17px; }}
.badge {{ display: inline-block; white-space: nowrap; padding: 4px 12px; border-radius: 6px; color: #fff;
         font-weight: 700; font-size: 16px; }}
.badge.ok {{ background: #1f7a4d; }} .badge.part {{ background: #b26a00; }}
.card.dark {{ background: {NAVY_2}; color: #eef5fc; border-color: {NAVY_2}; }}
.card.dark h2 {{ background: {NAVY}; color: #fff; }}
.card.dark h2 .no {{ background: #fff; color: {NAVY_2}; }}
.card.dark b {{ color: #fff; }}
.card.dark li::marker {{ color: #bfe0fb; }}
.lim {{ font-size: 17px; color: #cfe3f6; margin-top: 10px; border-top: 1px solid #5b8fc9; padding-top: 10px; }}

footer {{ position: absolute; left: 0; right: 0; bottom: 0; height: 160px; background: #fff; color: {INK};
         border-top: 6px solid {NAVY_2}; padding: 14px 56px 14px; }}
.refs h4 {{ color: {NAVY_2}; font-size: 23px; margin-bottom: 6px; }}
.refs ol {{ column-count: 2; column-gap: 60px; padding-left: 30px; }}
.refs li {{ font-size: 17px; color: {INK_2}; line-height: 1.32; margin: 0 0 6px; break-inside: avoid; }}
.refs li::marker {{ color: {NAVY_2}; font-weight: 700; }}
</style></head>
<body>
<div class="topbar">
  <img src="assets/water_mark_cit.jpg" alt="Trường Công nghệ Thông tin và Truyền thông – College of Information and Communication Technology">
</div>
<header>
  <div class="htext">
    <div class="org">BÁO CÁO KHOA HỌC NHÓM CUỐI KỲ · HỌC PHẦN CÔNG NGHỆ SỐ NÂNG CAO (CT999)</div>
    <h1>KHAI THÁC DỮ LIỆU ĐẶT PHÒNG KHÁCH SẠN<br>ĐỂ HIỂU HÀNH VI KHÁCH HÀNG</h1>
    <div class="en">Mining Hotel Booking Data to Understand Customer Behavior</div>
    <div class="gvhd">Giảng viên hướng dẫn: PGS. TS. Nguyễn Thanh Hải</div>
    <div class="mems">{tv_html}</div>
    <div class="meta">Ngành Hệ thống thông tin (mã số 8480104) &nbsp;|&nbsp; Lĩnh vực: Du lịch và khách sạn thông minh &nbsp;|&nbsp; Năm 2026</div>
  </div>
  <div class="hside"><div class="hn">7</div><div class="hl">KỸ NĂNG<br>KHAI THÁC DỮ LIỆU</div></div>
</header>
<div class="kpis">{kpi_html}</div>
<main>
  <div class="col">{col1}</div>
  <div class="col">{col2}</div>
  <div class="col">{col3}</div>
</main>
<div class="band">
  {the(11, "Kết quả kiểm định giả thuyết", f'<table class="gt">{gt_html}</table>')}
  {the(12, "Khuyến nghị quản trị doanh thu", khuyen_nghi)}
  {the(13, "Kết luận", ket_luan, "dark")}
</div>
<footer>
  <div class="refs"><h4>Tài liệu tham khảo chính</h4>{tltk}</div>
</footer>
<script>
const hd=document.querySelector('header'), ht=document.querySelector('.htext').getBoundingClientRect(), hr=hd.getBoundingClientRect();
const b = document.querySelector('.band').getBoundingClientRect().bottom;
const f = document.querySelector('footer').getBoundingClientRect().top;
const rb = document.querySelector('.refs').getBoundingClientRect().bottom;
const m = [...document.querySelectorAll('.col')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom));
const ch=[...document.querySelectorAll(".card")].map(c=>c.querySelector("h2").textContent.slice(0,6)+":"+Math.round(c.getBoundingClientRect().height)).join("|");
document.body.dataset.kiemtra = `header_top=${{Math.round(hr.top)}} text_top=${{Math.round(ht.top)}} text_bottom=${{Math.round(ht.bottom)}} header_bottom=${{Math.round(hr.bottom)}} ${{ch}} band_bottom=${{Math.round(b)}} footer_top=${{Math.round(f)}} refs_bottom=${{Math.round(rb)}} cols=${{m}}`;
</script>
</body></html>"""


if __name__ == "__main__":
    ra = GOC / "poster.html"
    ra.write_text(tao_html(), encoding="utf-8")
    print("Da ghi", ra)
