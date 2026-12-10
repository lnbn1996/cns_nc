# -*- coding: utf-8 -*-
"""Xuất poster.html -> poster.pdf (A1) và poster.png (xem nhanh) bằng Microsoft Edge headless."""
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
url = (GOC / "poster.html").as_uri()

chung = [EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--hide-scrollbars"]
subprocess.run(chung + [f"--print-to-pdf={GOC / 'poster.pdf'}", url], check=True)
subprocess.run(chung + ["--window-size=2245,3179", f"--screenshot={GOC / 'poster.png'}", url], check=True)
print("Da xuat poster.pdf va poster.png", file=sys.stderr)
