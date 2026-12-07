"""Sinh tệp .tex chứa nguyên văn prompt (phần giữa "--- PROMPT ---" và "--- GHI CHÚ") cho Phụ lục 2.

Chạy lại khi tệp prompt gốc thay đổi:
    python 99_report/baocao_latex/appendices/prompts/tao_prompt_tex.py
"""
from pathlib import Path

THU_MUC = Path(__file__).resolve().parent
REPO = THU_MUC.parents[3]

NGUON = {
    "p10_kn6_khao_sat.tex": "06_khaosat/prompts/P2_phan_tich_khao_sat_gemini_julius.txt",
    "p11_kn7_khach_san.tex": "07_moilienhe/prompts/P1_moi_lien_he_khach_san.txt",
    "p12_kn7_khao_sat.tex": "07_moilienhe/prompts/P2_moi_lien_he_khao_sat.txt",
}

THAY = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&",
    "#": r"\#", "^": r"\textasciicircum{}", "_": r"\_\allowbreak{}", "%": r"\%",
    "~": r"\textasciitilde{}", "<": r"\textless{}", ">": r"\textgreater{}",
    "/": r"/\allowbreak{}", "|": r"\textbar{}", "-": r"-{}", '"': r"\textquotedbl{}",
}


def thoat(dong: str) -> str:
    return "".join(THAY.get(c, c) for c in dong)


def doan_prompt(van_ban: str) -> list[str]:
    dong = van_ban.splitlines()
    dau = next(i for i, d in enumerate(dong) if d.startswith("--- PROMPT ---")) + 1
    cuoi = next((i for i, d in enumerate(dong) if d.startswith("--- GHI CHÚ")), len(dong))
    return dong[dau:cuoi]


for ten, nguon in NGUON.items():
    dong = doan_prompt((REPO / nguon).read_text(encoding="utf-8"))
    while dong and not dong[-1].strip():
        dong.pop()
    ra = [f"% Tự sinh từ {nguon} bằng tao_prompt_tex.py; không sửa tay.",
          r"{\ttfamily\fontsize{8.5bp}{10.4bp}\selectfont\raggedright\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}"]
    for d in dong:
        if not d.strip():
            ra.append(r"\par\vspace{4pt}")
            continue
        thut = len(d) - len(d.lstrip(" "))
        ra.append(r"\par\hangindent=1.5em\hangafter=1 " + (r"\hspace*{%.1fem}" % (thut * 0.5) if thut else "") + thoat(d.strip()))
    ra.append(r"\par}")
    (THU_MUC / ten).write_text("\n".join(ra) + "\n", encoding="utf-8")
    print(ten, len(dong), "dòng")
