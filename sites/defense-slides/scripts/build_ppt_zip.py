"""Build self-contained PPT + appended Chinese materials archive and verify integrity + offline dependencies."""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT_ZIP = ROOT / "BFP_2027大创PPT制作与设计包_20261203.zip"

README_TEXT = """# BFP 2027 大创预立项答辩 · PPT 全依赖与追加中文材料离线归档包

> 打包日期：2026-12-03
> 本压缩包保留完整的项目相对目录结构：解压后可直接离线浏览演示、查看高清 PDF、编辑 `.pptx`，也可直接运行内置脚本完成排版体检与 PDF / `.pptx` 重新导出。

---

## 一、四大核心答辩交付（解压即用）
1. **交互演练总台**：`sites/defense-slides/index.html`
   - 《**面向开放域事件预测的智能体自适应信息获取与决策优化研究**》`11` 页主讲 + `P12` 专家 Q&A 备查（最新版：已放大投影字号、压缩信息密度、均衡拉满框体并保留封面/基础页手工修改）。
   - 快捷键：`→ / 空格` 翻页、`N` 展开口播提词抽屉、`T` 启动 5 分钟计时器、`G` 查看网格概览、`F` 全屏放映。
2. **高清矢量预览版 PDF**：`sites/defense-slides/BFP_2027大创预立项答辩_预览版.pdf`
   - 已自动纳入最新更新版导出 PDF，适合传阅审校与现场备份。
3. **可直接编辑提交的 PowerPoint 模板**：`sites/defense-slides/BFP_2027大创预立项答辩_定稿模板.pptx`
   - 已填入真实项目全称、李知非 / 邱新聖 / 高铭 / 陈曦分工及黄海涛副教授指导信息，经 LibreOffice 还原无丢字截断。
4. **配套 5 分钟口播稿与 Q&A 防守速查**：`research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md`
   - 严格对齐 `11+1` 页结构与《预立项答辩通知》要求（`5 分钟自述 + 2—5 分钟专家提问`）。

---

## 二、追加的中文原始材料（`sites/defense-slides/materials/`）
- `南京大学_面向开放域事件预测的智能体自适应信息获取与决策优化研究_2026年11月17日18时30分21秒.pdf`（17 页正式申请书原件）
- `数字经济与管理学院_关于2027年创新训练计划预立项答辩的通知.docx`（11 月 24 日答辩通知原件）
- `开放域事件预测智能体自适应信息获取综述_2026年11月_5页定稿.pdf`（5 页定稿综述，即 `literature_review.pdf`）
- `开放域事件预测智能体自适应信息获取综述_7页初版参考.pdf`（7 页初版综述参照）
- `浅色线条模板视觉参考_原图.png`（浅米白＋米黄＋浅棕＋砖红视觉风格原图）
- `README_中文材料清单.md`

---

## 三、全部中文研究、规划、设计与实验文档（`research/*.zh-CN.md` + 总览）
- `README.md`、`research/README.md`、`research/specs/*.md`
- `research/*.zh-CN.md` 全部 42 份中文文档，涵盖：
  - 答辩与总览：`DACHUANG_PRE_DEFENSE_20261214.zh-CN.md`、`LITERATURE_REVIEW_20261110.zh-CN.md`、`RESEARCH_PLAN.zh-CN.md`、`ENGINEERING_PLAN.zh-CN.md`、`ENGINEERING_CONTRACTS.zh-CN.md`
  - 方法设计与架构审阅：`ADAPTIVE_LAYER_DESIGN.zh-CN.md`、`ICLR2027_ENGINEERING_REVIEW_20261110.zh-CN.md`、`M2_GATE_PROTOTYPE_20261202.zh-CN.md`、`SECOND_ACTION_COMPARISON_DESIGN_20261202.zh-CN.md`
  - 实证报告与状态记录：`DEEPSEEK_SECOND_ACTION_EMPIRICAL_REPORT_20261203.zh-CN.md`、`PAIRED_ACQUISITION*`、`FILM_CONTEXT*`、`FUTUREX_*`、`AGENT4_OFFLINE_REPLICATION_20261203.zh-CN.md` 等全量实验说明。

---

## 四、最新 PPT 完整构建工具链与前置选型档案
1. **单页源码与渲染快照**：
   - `sites/defense-slides/shared/tokens.css`（统一视觉变量）
   - `sites/defense-slides/slides/01-cover.html` ~ `12-appendix.html`
   - `sites/defense-slides/export-deck.html`（多页合一编译印刷母稿）
   - `sites/defense-slides/renders/`（单页缩略图、预览拼接与 `.pptx` LibreOffice 还原对照图）
   - `sites/defense-slides/design-demos/`（含 19 页多方向样张、`gallery.html` 与 `gallery_单文件可分享版.html`）
2. **可移植一键构建脚本（`sites/defense-slides/scripts/`）**：
   - 安装 Python 依赖：`pip install -r sites/defense-slides/scripts/requirements-ppt.txt` 及 `python -m playwright install chromium`
   - 排版体检：`python research/references/huashu-design/scripts/design_lint.py check sites/defense-slides/slides/*.html --viewport 1920x1080 --min-body 24 --min-label 16`
   - 重建导出 PDF + PPTX（并做 LibreOffice 还原验证）：`python sites/defense-slides/scripts/export_fused_outputs.py`
   - 重绘缩略图与拼图：`python sites/defense-slides/scripts/render_final_deck.py`
   - 重建本离线打包：`python sites/defense-slides/scripts/build_ppt_zip.py`
   - 字体提示：幻灯片优先使用 `Noto Sans SC` / `Bahnschrift`，在未安装 `Noto Sans SC` 的电脑上会自动平滑回退至系统自带 `Microsoft YaHei`（微软雅黑）。
3. **底层视觉技能依赖库（`research/references/huashu-design/`）**：
   - 含 `SKILL.md`、`package.json`、`references/`、`assets/vendor/`（断网兜底 JS）、`assets/style-specimens/` 及 `scripts/` 下全部 `.py` / `.mjs` / `.js` 工具脚本。
"""

SECRET_RE = re.compile(r"sk-[A-Za-z0-9]{16,}")


def collect_files():
    items = []  # (abs_path, arcname)

    def add_file(p: Path):
        if not p.exists() or not p.is_file():
            return
        rel = p.relative_to(ROOT).as_posix()
        items.append((p, rel))

    # 1. All sites/defense-slides/ (including materials/, scripts/, slides/, renders/, design-demos/, PDF/PPTX)
    ds_root = ROOT / "sites" / "defense-slides"
    skip_dirs = {"__pycache__", "_pptx_assets", "pptx_verify"}
    pdf_main = ds_root / "BFP_2027大创预立项答辩_预览版.pdf"
    pdf_upd = ds_root / "BFP_2027大创预立项答辩_预览版_更新.pdf"
    pptx_main = ds_root / "BFP_2027大创预立项答辩_定稿模板.pptx"
    pptx_upd = ds_root / "BFP_2027大创预立项答辩_定稿模板_更新.pptx"
    use_pdf_upd = pdf_upd.exists() and (not pdf_main.exists() or pdf_upd.stat().st_mtime >= pdf_main.stat().st_mtime)
    use_pptx_upd = pptx_upd.exists() and (not pptx_main.exists() or pptx_upd.stat().st_mtime >= pptx_main.stat().st_mtime)

    for p in sorted(ds_root.rglob("*")):
        if not p.is_file():
            continue
        if any(part in skip_dirs or part.startswith("._") for part in p.parts):
            continue
        if p.name == "index.v1.backup.html":
            continue
        if use_pdf_upd and p == pdf_main:
            continue
        if not use_pdf_upd and p == pdf_upd:
            continue
        if use_pptx_upd and p == pptx_main:
            continue
        if not use_pptx_upd and p == pptx_upd:
            continue
        if p == pdf_upd:
            items.append((p, "sites/defense-slides/BFP_2027大创预立项答辩_预览版.pdf"))
        elif p == pptx_upd:
            items.append((p, "sites/defense-slides/BFP_2027大创预立项答辩_定稿模板.pptx"))
        else:
            add_file(p)

    # 2. Root docs + all research Chinese docs + specs
    for rel in ["README.md", "package.json", "research/README.md"]:
        add_file(ROOT / rel)

    for p in sorted((ROOT / "research").glob("*.zh-CN.md")):
        add_file(p)
    for p in sorted((ROOT / "research" / "specs").glob("*.md")):
        add_file(p)

    # 3. huashu-design PPT, lint, verify, vendor, and specimen dependencies (exclude audio/video/marketing-only subtrees)
    hd = ROOT / "research" / "references" / "huashu-design"
    for name in ["SKILL.md", "README.md", "README.en.md", "package.json", "SECURITY.md", "cordis.patch.yml"]:
        add_file(hd / name)

    keep_refs = {
        "modules/deck.md", "design-styles.md", "directions.md", "slide-decks.md",
        "editable-pptx.md", "pptx-from-rendered-html.md", "typography.md",
        "content-guidelines.md", "polish-loop.md", "materials.md", "workflow.md",
        "brand-asset-protocol.md", "critique-guide.md", "steady-track.md",
        "verification.md", "design-context.md", "tweaks-system.md",
    }
    for rel in sorted(keep_refs):
        add_file(hd / "references" / rel)

    for rel in ["deck_index.html", "deck_stage.js", "deck_thumbs_readme.md", "personal-asset-index.example.json", "banner.svg"]:
        add_file(hd / "assets" / rel)

    for p in sorted((hd / "assets" / "vendor").glob("*")):
        add_file(p)

    for rel in ["sheet-ppt.jpg", "sheet-east.jpg", "sheet-info.jpg"]:
        add_file(hd / "assets" / "style-specimens" / rel)

    for sub in ["ppt", "east", "info"]:
        sub_dir = hd / "assets" / "style-specimens" / sub
        if sub_dir.exists():
            for p in sorted(sub_dir.rglob("*")):
                add_file(p)

    keep_scripts = {
        "_pyenv.py", "_ready.py", "build_specimens.py", "capabilities.py", "design_lint.py",
        "polish.py", "pptx_from_rendered.py", "html2pptx.js", "export_deck_pptx.mjs",
        "export_deck_pdf.mjs", "export_deck_stage_pdf.mjs", "gen_deck_thumbs.mjs",
        "ref_board.py", "ref_card.py", "verify.py", "offline.py", "learn.py",
        "fetch_images.py", "gen_image.py",
    }
    for name in sorted(keep_scripts):
        add_file(hd / "scripts" / name)

    # Deduplicate preserving order
    seen = set()
    unique_items = []
    for p, arc in items:
        if arc not in seen:
            seen.add(arc)
            unique_items.append((p, arc))
    return unique_items


def main():
    items = collect_files()

    for p, rel in items:
        if p.suffix.lower() in {".html", ".md", ".py", ".js", ".mjs", ".css", ".json", ".txt"}:
            text = p.read_text(encoding="utf-8", errors="ignore")
            m = SECRET_RE.search(text)
            if m:
                raise RuntimeError(f"Secret pattern found in {rel}: {m.group(0)[:10]}...")

    if OUT_ZIP.exists():
        OUT_ZIP.unlink()

    with zipfile.ZipFile(OUT_ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zf.writestr("README_使用说明.md", README_TEXT.encode("utf-8"))
        for p, rel in items:
            zf.write(p, arcname=rel)

    with zipfile.ZipFile(OUT_ZIP, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP integrity failed on {bad}")
        names = set(zf.namelist())

        def norm_join(base_dir: str, rel: str) -> str:
            parts = []
            for part in f"{base_dir}/{rel}".split("/"):
                if part == "..":
                    parts.pop()
                elif part and part != ".":
                    parts.append(part)
            return "/".join(parts)

        missing_refs = []

        gallery_html = zf.read("sites/defense-slides/design-demos/gallery.html").decode("utf-8")
        for ref in re.findall(r'(?:href|src)="([^"]+)"', gallery_html):
            if ref.startswith(("http", "#", "data:", "javascript:")):
                continue
            norm = norm_join("sites/defense-slides/design-demos", ref)
            if norm not in names:
                missing_refs.append(("gallery.html", norm))

        index_html = zf.read("sites/defense-slides/index.html").decode("utf-8")
        for ref in re.findall(r'["\']((?:slides|renders)/[^"\']+\.(?:html|png)|shared/[^"\']+|BFP_[^"\']+\.(?:pdf|pptx))["\']', index_html):
            norm = norm_join("sites/defense-slides", ref)
            if norm not in names:
                missing_refs.append(("index.html", norm))

        for sname in [n for n in sorted(names) if n.startswith("sites/defense-slides/slides/") and n.endswith(".html")]:
            shtml = zf.read(sname).decode("utf-8")
            sdir = str(Path(sname).parent.as_posix())
            for ref in re.findall(r'(?:href|src)="([^"]+)"', shtml):
                if ref.startswith(("http", "#", "data:", "javascript:")):
                    continue
                norm = norm_join(sdir, ref)
                if norm not in names:
                    missing_refs.append((sname, norm))

        dachuang_md = zf.read("research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md").decode("utf-8")
        for ref in re.findall(r'\[[^\]]+\]\(([^)]+)\)', dachuang_md):
            if ref.startswith(("http", "#", "mailto:")):
                continue
            norm = norm_join("research", ref)
            if norm not in names:
                missing_refs.append(("DACHUANG_PRE_DEFENSE_20261214.zh-CN.md", norm))

        required_deps = [
            "research/references/huashu-design/scripts/pptx_from_rendered.py",
            "research/references/huashu-design/scripts/design_lint.py",
            "research/references/huashu-design/assets/vendor/react.production.min.js",
            "sites/defense-slides/scripts/export_fused_outputs.py",
            "sites/defense-slides/materials/南京大学_面向开放域事件预测的智能体自适应信息获取与决策优化研究_2026年11月17日18时30分21秒.pdf",
            "sites/defense-slides/materials/数字经济与管理学院_关于2027年创新训练计划预立项答辩的通知.docx",
            "sites/defense-slides/materials/开放域事件预测智能体自适应信息获取综述_2026年11月_5页定稿.pdf",
            "sites/defense-slides/materials/浅色线条模板视觉参考_原图.png",
        ]
        for req in required_deps:
            if req not in names:
                missing_refs.append(("required_deps", req))

        if missing_refs:
            raise RuntimeError(f"Broken or missing dependencies inside ZIP: {missing_refs}")

        zh_count = sum(1 for n in names if n.startswith("research/") and n.endswith(".zh-CN.md"))
        mat_count = sum(1 for n in names if n.startswith("sites/defense-slides/materials/"))
        scr_count = sum(1 for n in names if n.startswith("sites/defense-slides/scripts/"))
        print(f"ZIP OK: {OUT_ZIP.name}")
        print(f"Size: {OUT_ZIP.stat().st_size} B ({OUT_ZIP.stat().st_size / 1024 / 1024:.2f} MB) | Entries: {len(names)}")
        print(f"Counts -> materials: {mat_count}, scripts: {scr_count}, research/*.zh-CN.md: {zh_count}")
        print("All offline links & required dependencies verified: 0 broken")


if __name__ == "__main__":
    main()
