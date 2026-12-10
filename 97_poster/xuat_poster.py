# -*- coding: utf-8 -*-
"""Xuất poster.html -> poster.pdf (A1) và poster.png (xem nhanh) bằng Chrome/Edge headless (macOS & Windows)."""
import shutil
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent
UNG_VIEN = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]


def tim_trinh_duyet():
    for duong_dan in UNG_VIEN:
        if Path(duong_dan).exists():
            return duong_dan
    for ten in ("msedge", "google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(ten)
        if found:
            return found
    raise FileNotFoundError("Không tìm thấy Chrome hoặc Edge để xuất poster.")


if __name__ == "__main__":
    browser = tim_trinh_duyet()
    url = (GOC / "poster.html").as_uri()
    chung = [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--hide-scrollbars"]
    subprocess.run(chung + [f"--print-to-pdf={GOC / 'poster.pdf'}", url], check=True)
    subprocess.run(chung + ["--window-size=2245,3179", f"--screenshot={GOC / 'poster.png'}", url], check=True)
    print(f"Da xuat poster.pdf va poster.png bang {browser}", file=sys.stderr)
