"""
Toi uu ban sao anh PNG tu 01_phanloai..05_hoiquy sang RGB JPEG (4:4:4, quality=90)
phuc vu bien dich nhanh tren XeLaTeX (xdvipdfmx nhung truc tiep DCT khong giai nen lai).
KHONG chinh sua bat ky anh goc nao trong 01_..05_.
"""

import re
from pathlib import Path
from PIL import Image

LATEX_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = LATEX_DIR.parents[1]
OPT_ROOT = LATEX_DIR / "images" / "opt"

TARGET_TEX_FILES = [
    LATEX_DIR / "chapters" / "ch04_ket_qua" / "ch04_main.tex",
    LATEX_DIR / "appendices" / "app_sec04_cau_hinh_knime.tex",
]

FULL_WIDTH_HINTS = {
    "01_workflow.png",
    "03_cay_3_tang.png",
    "03_chon_k.png",
}


def optimize_image(src: Path, dst: Path, max_w: int) -> tuple[int, int]:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
            im = im.convert("RGBA")
            bg = Image.new("RGB", im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[-1])
            rgb = bg
        else:
            rgb = im.convert("RGB")

        w, h = rgb.size
        if w > max_w:
            new_h = int(round(h * max_w / w))
            rgb = rgb.resize((max_w, new_h), Image.Resampling.LANCZOS)

        rgb.save(dst, format="JPEG", quality=90, subsampling=0, optimize=True, dpi=(300, 300))
    return src.stat().st_size, dst.stat().st_size


def main() -> None:
    pat = re.compile(r"\\includegraphics(\[[^\]]*\])?\{\.\./\.\./([^}]+?\.png)\}")
    total_src = 0
    total_dst = 0
    count = 0
    converted = {}

    for tex_path in TARGET_TEX_FILES:
        text = tex_path.read_text(encoding="utf-8")

        def _repl(m):
            nonlocal total_src, total_dst, count
            opts = m.group(1) or ""
            rel = m.group(2)  # e.g. 01_phanloai/hinh/01_workflow.png
            src = REPO_ROOT / rel
            assert src.exists(), f"Missing image: {src}"
            parts = Path(rel).parts
            skill_dir = parts[0]
            fname = parts[-1]
            dst_rel = Path("images") / "opt" / skill_dir / (Path(fname).stem + ".jpg")
            dst = LATEX_DIR / dst_rel

            if rel not in converted:
                is_full = (fname in FULL_WIDTH_HINTS) and ("0.9" in opts or "ch04_main" in tex_path.name)
                max_w = 1650 if is_full else 1250
                s_sz, d_sz = optimize_image(src, dst, max_w=max_w)
                total_src += s_sz
                total_dst += d_sz
                count += 1
                converted[rel] = dst_rel.as_posix()

            return f"\\includegraphics{opts}{{{converted[rel]}}}"

        new_text = pat.sub(_repl, text)
        tex_path.write_text(new_text, encoding="utf-8")

    print(f"Optimized {count} images:")
    print(f"  Original PNG total: {total_src / (1024*1024):.2f} MB")
    print(f"  Optimized JPG total: {total_dst / (1024*1024):.2f} MB")


if __name__ == "__main__":
    main()
