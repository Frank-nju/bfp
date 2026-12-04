"""Portable script: render all slides via Playwright and stitch into 2 compact JPEG contact sheets."""
from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

DECK_DIR = Path(__file__).resolve().parents[1]
SLIDES_DIR = DECK_DIR / "slides"
OUT_DIR = DECK_DIR / "renders"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_sheet(items, out_name):
    col_w = 780
    col_h = int(col_w * 1080 / 1920)
    pad, hdr = 16, 34
    rows = (len(items) + 1) // 2
    w = pad * 3 + col_w * 2
    h = pad * (rows + 1) + (col_h + hdr) * rows
    canvas = Image.new("RGB", (w, h), (228, 232, 238))
    draw = ImageDraw.Draw(canvas)
    for idx, f in enumerate(items):
        r, c = idx // 2, idx % 2
        x = pad + c * (col_w + pad)
        y = pad + r * (col_h + hdr + pad)
        draw.rectangle([x, y, x + col_w, y + hdr], fill=(18, 62, 145))
        draw.text((x + 12, y + 9), f.name, fill=(255, 255, 255))
        im = Image.open(OUT_DIR / (f.stem + ".png")).convert("RGB").resize((col_w, col_h), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, y + hdr))
    out_path = OUT_DIR / out_name
    canvas.save(out_path, "JPEG", quality=78, optimize=True)
    print(f"{out_name}: {out_path.stat().st_size / 1024:.1f} KB {canvas.size}")


def main():
    slide_files = sorted(SLIDES_DIR.glob("*.html"))
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        for f in slide_files:
            page.goto(f.resolve().as_uri(), wait_until="load")
            page.wait_for_function("document.fonts ? document.fonts.status === 'loaded' : true")
            page.wait_for_timeout(250)
            page.screenshot(path=str(OUT_DIR / (f.stem + ".png")), full_page=False)
        browser.close()

    make_sheet(slide_files[:6], "sheet-final-p01-p06.jpg")
    if len(slide_files) > 6:
        make_sheet(slide_files[6:], "sheet-final-p07-p12.jpg")


if __name__ == "__main__":
    main()
