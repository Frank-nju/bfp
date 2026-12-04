"""Portable script: compile export-deck.html, generate vector PDF, build editable PPTX, and optionally verify via LibreOffice."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Inches

DECK_DIR = Path(__file__).resolve().parents[1]
ROOT = DECK_DIR.parents[1]
SLIDES_DIR = DECK_DIR / "slides"
RENDERS_DIR = DECK_DIR / "renders"
RENDERS_DIR.mkdir(parents=True, exist_ok=True)


def scope_css(css_text: str, sid: str) -> str:
    """Prefix every top-level CSS rule cleanly with #<sid> so slides never collide."""
    out = []
    clean = re.sub(r"/\*.*?\*/", "", css_text, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", clean):
        sels, body = m.group(1).strip(), m.group(2).strip()
        if sels.startswith("@"):
            out.append(f"{sels} {{ {body} }}")
            continue
        prefixed = ", ".join(f"#{sid} {s.strip()}" for s in sels.split(",") if s.strip())
        out.append(f"{prefixed} {{ {body} }}")
    return "\n".join(out)


def find_soffice() -> str | None:
    hit = shutil.which("soffice")
    if hit:
        return hit
    win_default = Path(r"C:\Program Files\LibreOffice\program\soffice.exe")
    return str(win_default) if win_default.exists() else None


def main():
    tokens_css = (DECK_DIR / "shared" / "tokens.css").read_text(encoding="utf-8")
    tokens_css = tokens_css.replace(
        "html, body {\n  width: 1920px; height: 1080px; overflow: hidden;",
        "html, body { margin: 0; padding: 0;\n  width: 1920px; overflow-x: hidden;"
    )
    tokens_css += "\nsection.slide { width: 1920px; height: 1080px; overflow: hidden; page-break-after: always; position: relative; }\n"

    slide_files = sorted(SLIDES_DIR.glob("*.html"))
    scoped_styles = [tokens_css]
    sections = []

    for idx, f in enumerate(slide_files, start=1):
        sid = f"s{idx:02d}"
        html = f.read_text(encoding="utf-8")
        style_m = re.search(r"<style>(.*?)</style>", html, flags=re.S)
        if style_m:
            scoped_styles.append(scope_css(style_m.group(1), sid))
        body_m = re.search(r"<body>(.*?)</body>", html, flags=re.S)
        body_inner = body_m.group(1).strip() if body_m else ""
        sections.append(f'<section class="slide" id="{sid}">\n{body_inner}\n</section>')

    export_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>BFP · 2027 大创预立项答辩（{len(slide_files)} 页导出母稿）</title>
<style>
{chr(10).join(scoped_styles)}
@media print {{
  @page {{ size: 1920px 1080px; margin: 0; }}
  body {{ margin: 0; }}
}}
</style>
</head>
<body>
{chr(10).join(sections)}
</body>
</html>
"""
    export_path = DECK_DIR / "export-deck.html"
    export_path.write_text(export_html, encoding="utf-8")
    print("Wrote:", export_path)

    with tempfile.TemporaryDirectory() as tmp_str:
        tmp_dir = Path(tmp_str)
        pdf_tmp = tmp_dir / "tmp_preview.pdf"
        with sync_playwright() as p:
            br = p.chromium.launch()
            pg = br.new_page(viewport={"width": 1920, "height": 1080})
            pg.goto(export_path.resolve().as_uri(), wait_until="load")
            pg.wait_for_function("document.fonts ? document.fonts.status === 'loaded' : true")
            pg.wait_for_timeout(400)
            pg.pdf(
                path=str(pdf_tmp), width="1920px", height="1080px",
                print_background=True, margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"}
            )
            br.close()

        pdf_out = DECK_DIR / "BFP_2027大创预立项答辩_预览版.pdf"
        try:
            shutil.copyfile(pdf_tmp, pdf_out)
            actual_pdf = pdf_out
        except PermissionError:
            actual_pdf = DECK_DIR / "BFP_2027大创预立项答辩_预览版_更新.pdf"
            shutil.copyfile(pdf_tmp, actual_pdf)
            print(f"WARN: {pdf_out.name} locked by viewer; wrote {actual_pdf.name} instead")
        print(f"PDF OK: {actual_pdf.name} ({actual_pdf.stat().st_size / 1024:.1f} KB)")

        blank_tpl = tmp_dir / "blank_16_9.pptx"
        prs = Presentation()
        prs.slide_width = Inches(13.333333)
        prs.slide_height = Inches(7.5)
        prs.save(blank_tpl)

        pptx_tmp = tmp_dir / "tmp_template.pptx"
        script_pptx = ROOT / "research" / "references" / "huashu-design" / "scripts" / "pptx_from_rendered.py"
        subprocess.run([
            sys.executable, str(script_pptx), str(export_path),
            "-o", str(pptx_tmp), "--selector", ".slide",
            "--template", str(blank_tpl), "--bg", "FAF8F4",
            "--font-ea", "Noto Sans SC", "--font-latin", "Bahnschrift",
        ], check=True)

        pptx_out = DECK_DIR / "BFP_2027大创预立项答辩_定稿模板.pptx"
        try:
            shutil.copyfile(pptx_tmp, pptx_out)
            actual_pptx = pptx_out
        except PermissionError:
            actual_pptx = DECK_DIR / "BFP_2027大创预立项答辩_定稿模板_更新.pptx"
            shutil.copyfile(pptx_tmp, actual_pptx)
            print(f"WARN: {pptx_out.name} locked by viewer; wrote {actual_pptx.name} instead")
        print(f"PPTX OK: {actual_pptx.name} ({actual_pptx.stat().st_size / 1024:.1f} KB)")

        soffice = find_soffice()
        pdftoppm = shutil.which("pdftoppm")
        if soffice and pdftoppm:
            verify_dir = tmp_dir / "pptx_verify"
            verify_dir.mkdir(parents=True, exist_ok=True)
            subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(verify_dir), str(actual_pptx)], check=True)
            lo_pdf = verify_dir / (actual_pptx.stem + ".pdf")
            subprocess.run([pdftoppm, "-png", "-r", "96", str(lo_pdf), str(verify_dir / "slide")], check=True)
            lo_pngs = sorted(verify_dir.glob("slide-*.png"))

            def stitch(png_list, out_name):
                col_w = 780
                col_h = int(col_w * 9 / 16)
                pad, hdr = 16, 34
                rows = (len(png_list) + 1) // 2
                w = pad * 3 + col_w * 2
                h = pad * (rows + 1) + (col_h + hdr) * rows
                canvas = Image.new("RGB", (w, h), (228, 232, 238))
                draw = ImageDraw.Draw(canvas)
                for i, pth in enumerate(png_list):
                    r, c = i // 2, i % 2
                    x = pad + c * (col_w + pad)
                    y = pad + r * (col_h + hdr + pad)
                    draw.rectangle([x, y, x + col_w, y + hdr], fill=(20, 22, 26))
                    draw.text((x + 12, y + 9), f"PPTX Rendered {pth.stem}", fill=(242, 201, 76))
                    im = Image.open(pth).convert("RGB").resize((col_w, col_h), Image.Resampling.LANCZOS)
                    canvas.paste(im, (x, y + hdr))
                out_p = RENDERS_DIR / out_name
                canvas.save(out_p, "JPEG", quality=78, optimize=True)
                print(f"PPTX verify sheet: {out_p} ({out_p.stat().st_size / 1024:.1f} KB)")

            if lo_pngs:
                stitch(lo_pngs[:6], "pptx-verify-p01-p06.jpg")
                if len(lo_pngs) > 6:
                    stitch(lo_pngs[6:], "pptx-verify-p07-p12.jpg")
        else:
            print("INFO: LibreOffice or pdftoppm not found; skipped visual verification sheet regeneration.")


if __name__ == "__main__":
    main()
