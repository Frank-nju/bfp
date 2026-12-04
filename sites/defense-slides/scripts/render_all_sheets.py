"""Portable script: render exploratory design-demo PNGs and JPEG contact sheets."""
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

DEMOS = Path(__file__).resolve().parents[1] / "design-demos"
OUT_DIR = DEMOS / "renders"
OUT_DIR.mkdir(parents=True, exist_ok=True)

GROUPS = {
    "sheet-d1-4pages.jpg": [
        ("dir-1-cover.html", "D1 P1 · Cover (Prussian Split)"),
        ("dir-1-flow.html", "D1 P3 · Two-Step Gate Flow"),
        ("dir-1-case.html", "D1 P4-5 · Purple Movie + 181 Wknd"),
        ("dir-1-story.html", "D1 P6 · 40-Task Twist & Dec-9"),
    ],
    "sheet-d3-4pages.jpg": [
        ("dir-3-cover.html", "D3 P1 · Cover (NJU Seal & Ruler)"),
        ("dir-3-flow.html", "D3 P3 · Decision Tree Flow"),
        ("dir-3-case.html", "D3 P4-5 · Waffle 126/165 & Case"),
        ("dir-3-story.html", "D3 P6 · Tufte Slope & Cross-Check"),
    ],
    "sheet-new-templates.jpg": [
        ("tpl-bento-1.html", "New A (ppt/09) · Apple Bento Overview"),
        ("tpl-bento-2.html", "New A (ppt/09) · Bento Twist & Dec-9"),
        ("tpl-mckinsey-1.html", "New B (ppt/11) · McKinsey Consulting Metrics"),
        ("tpl-mckinsey-2.html", "New B (ppt/11) · McKinsey 3-Col Exec"),
        ("tpl-diagram-1.html", "New C (ppt/12) · Chevron Flow & Arch"),
        ("tpl-diagram-2.html", "New C (ppt/12) · Roadmap & Budget"),
    ],
}


def main():
    all_files = sorted({f for lst in GROUPS.values() for f, _ in lst})
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        for fname in all_files:
            page.goto((DEMOS / fname).resolve().as_uri(), wait_until="load")
            page.wait_for_function("document.fonts ? document.fonts.status === 'loaded' : true")
            page.wait_for_timeout(250)
            page.screenshot(path=str(OUT_DIR / (Path(fname).stem + ".png")), full_page=False)
        browser.close()

    for sheet_name, items in GROUPS.items():
        col_w = 780
        col_h = int(col_w * 1080 / 1920)
        pad, hdr = 16, 34
        rows = (len(items) + 1) // 2
        w = pad * 3 + col_w * 2
        h = pad * (rows + 1) + (col_h + hdr) * rows
        canvas = Image.new("RGB", (w, h), (232, 232, 230))
        draw = ImageDraw.Draw(canvas)
        for idx, (fname, label) in enumerate(items):
            r, c = idx // 2, idx % 2
            x = pad + c * (col_w + pad)
            y = pad + r * (col_h + hdr + pad)
            draw.rectangle([x, y, x + col_w, y + hdr], fill=(28, 28, 30))
            draw.text((x + 12, y + 9), label, fill=(244, 240, 232))
            im = Image.open(OUT_DIR / (Path(fname).stem + ".png")).convert("RGB").resize((col_w, col_h), Image.Resampling.LANCZOS)
            canvas.paste(im, (x, y + hdr))
        out_path = OUT_DIR / sheet_name
        canvas.save(out_path, "JPEG", quality=78, optimize=True)
        print(f"{sheet_name}: {out_path.stat().st_size / 1024:.1f} KB {canvas.size}")


if __name__ == "__main__":
    main()
