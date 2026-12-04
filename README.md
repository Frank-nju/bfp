# BFP · 2027 大创预立项答辩 PPT 制作与设计包

《面向开放域事件预测的智能体自适应信息获取与决策优化研究》
南京大学数字经济与管理学院 · 2027 年创新训练计划预立项答辩（2026-12-14）

本仓库归档这次答辩 PPT 的**全部制作产物与制作依赖**：可编辑 `.pptx`、矢量预览 PDF、可放映的 HTML 演示台、单页源码、19 页多方向设计样张、渲染对照图、口播稿与 Q&A 速查、追加中文原始材料，以及底层视觉/导出工具链（`huashu-design` 技能包）。**不含**实验数据、运行记录与上游参考源码仓库。

- 打包归档：2026-12-04
- 来源快照：上游 BFP 研究仓库 2026-12-03 20:19（答辩终稿时间）
- 规模：309 个文件 / 约 36.5 MB

![答辩终稿 12 页缩略图（P01–P06）](sites/defense-slides/renders/sheet-final-p01-p06.jpg)

---

## 一、四件核心交付（下载即用）

| # | 交付物 | 路径 | 说明 |
| --- | --- | --- | --- |
| 1 | 交互演练总台 | `sites/defense-slides/index.html` | 11 页主讲 + P12 专家 Q&A 备查；浏览器直接打开，无需服务器 |
| 2 | 矢量预览 PDF | `sites/defense-slides/BFP_2027大创预立项答辩_预览版.pdf` | Chromium 打印导出，1920×1080 全出血，适合传阅审校与现场备份 |
| 3 | 可编辑 PowerPoint | `sites/defense-slides/BFP_2027大创预立项答辩_定稿模板.pptx` | 已填入项目全称、成员分工与指导教师；经 LibreOffice 还原验证无丢字截断 |
| 4 | 口播稿与防守速查 | `research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md` | 严格对齐 11+1 页与《预立项答辩通知》的「5 分钟自述 + 2—5 分钟提问」 |

放映快捷键：`→` / `空格` 翻页 · `N` 展开口播提词 · `T` 启动 5 分钟计时 · `G` 网格概览 · `F` 全屏。

---

## 二、目录结构

```
.
├─ sites/defense-slides/                 # 答辩 PPT 工程本体
│  ├─ BFP_2027大创预立项答辩_定稿模板.pptx
│  ├─ BFP_2027大创预立项答辩_预览版.pdf
│  ├─ index.html                         # 交互演练总台（放映 + 提词 + 计时）
│  ├─ export-deck.html                   # 12 页合一编译母稿（PDF/PPTX 导出输入）
│  ├─ shared/tokens.css                  # 统一视觉变量（纸底/米黄/棕/砖红）
│  ├─ slides/01-cover.html … 12-appendix.html   # 单页源码
│  ├─ renders/                           # 单页渲染 PNG + 拼版 + PPTX 还原对照
│  ├─ design-demos/                      # 19 页多方向样张、gallery 与单文件分享版
│  ├─ materials/                         # 申请书、答辩通知、综述 PDF、视觉参考原图
│  └─ scripts/                           # 导出 PDF/PPTX、重绘缩略图、重建离线包
├─ research/
│  ├─ DACHUANG_PRE_DEFENSE_20261214.zh-CN.md    # 口播稿与 Q&A
│  ├─ *.zh-CN.md                         # 42 份研究/设计/实验说明文档（内容底稿）
│  ├─ specs/                             # 实验规格说明
│  ├─ README.md                          # 研究入口总览
│  └─ references/huashu-design/          # 视觉与导出工具链（历史依赖，MIT）
├─ PROJECT_README.md                     # 上游 BFP 研究仓库 README（背景存档）
├─ MANIFEST.md                           # 文件清单、来源映射与排除项
├─ tools/verify_package.py               # 本包自检：断链 / 密钥 / 超大文件
└─ package.json                          # 上游工程根配置（随包保留）
```

---

## 三、使用与重建

**直接使用**：打开 `sites/defense-slides/index.html` 放映；交稿时提交 `.pptx`；审校看 PDF。

**改稿重建**（Windows / macOS 均可，需 Python 3.11+）：

```bash
pip install -r sites/defense-slides/scripts/requirements-ppt.txt
python -m playwright install chromium

# 1) 排版体检（字号、溢出、对比度）
python research/references/huashu-design/scripts/design_lint.py check \
  sites/defense-slides/slides/*.html --viewport 1920x1080 --min-body 24 --min-label 16

# 2) 合并导出：export-deck.html → 预览 PDF + 定稿 PPTX
python sites/defense-slides/scripts/export_fused_outputs.py

# 3) 重绘单页缩略图与拼版
python sites/defense-slides/scripts/render_final_deck.py
```

`export_fused_outputs.py` 可选调用 LibreOffice（`soffice`）与 poppler（`pdftoppm`）生成 PPTX→PDF→PNG 的还原验证图；缺这两个系统工具时自动跳过验证、只出 PDF 与 PPTX。若目标文件被阅读器占用，脚本会改写 `*_更新` 副本而不是失败。

字体：正文 `Noto Sans SC`，拉丁数字 `Bahnschrift`；未装 Noto Sans SC 的机器回落到系统 `Microsoft YaHei`（微软雅黑），字号体系已按回落后字宽留余量。

---

## 四、视觉与结构规范

- 画布 1920×1080（16:9），44/72/36 px 安全边距，页眉胶囊 + 大标题 + 实心分隔线 + 页脚四段式。
- 主色：纸底 `#FAF8F4`、米黄 `#EAE4D8`、棕 `#6E533B`、砖红 `#BD2A1E`、墨 `#221E1B`；全部变量集中在 `shared/tokens.css`。
- 描述全部落在「已核验的公开事实 + 团队自有进展」两侧，未把工程链路通过写成预测增益。

| 页 | 内容 | 时长 |
| --- | --- | --- |
| P01 | 封面：研究全貌与团队核心定位 | 0:00–0:20 |
| P02 | 导言：什么是预测智能体及与数经的关系 | 0:20–0:52 |
| P03 | 痛点：同报 70% 的不同命运 | 0:52–1:15 |
| P04 | 构想：三层解耦研究闭环 | 1:15–1:38 |
| P05 | 创新一、二：双类配对与证据识别 | 1:38–2:02 |
| P06 | 创新三：防偷看与纸面经济账本 | 2:02–2:24 |
| P07 | 基础：预印本、综述与最小闭环 | 2:24–2:44 |
| P08 | 计划：2026.11–2027.10 蓝图 | 2:44–3:06 |
| P09 | 成果与展望：五项产出及应用前景 | 3:06–3:26 |
| P10 | 团队与经费：四人梯队与预算思路 | 3:26–3:48 |
| P11 | 总结致谢：先问值不值，再做预测人 | 3:48–4:02 |
| P12 | 备查卡：专家 2–5 分钟追问速查 | Q&A |

---

## 五、内容底稿与原始材料

- `research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md`：逐页口播稿、时间轴、Q&A 防守点。
- `research/*.zh-CN.md`：42 份中文文档，是 PPT 所有数据点与表述的出处（研究计划、方法设计、实验结果说明、工程契约、文献综述、答辩准备）。
- `sites/defense-slides/materials/`：17 页立项申请书原件、学院答辩通知、5 页定稿与 7 页初版综述、浅色线条视觉参考原图，清单见该目录 `README_中文材料清单.md`。

> 上游文档中出现 `runs/`、`data/`、`tests/`、`research_worker/` 等相对链接，指向**上游研究仓库**；本仓库按「只要 PPT 产物、不带实验数据」的约定未收录，链接在此仓库内会落空，属预期行为。

---

## 六、历史依赖：huashu-design

`sites/defense-slides/` 的排版、导 PPTX、导出 PDF 全部依赖 `research/references/huashu-design/`（v3.5.0，MIT，上游 [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design)）。本仓库保留 PPT 链路真正会用到的部分：

- `SKILL.md` + `references/`（17 篇：幻灯片规范、可编辑 PPTX、HTML→PPTX、字体、评审清单等）
- `scripts/`（19 个：`html2pptx.js`、`pptx_from_rendered.py`、`export_deck_pptx.mjs`、`design_lint.py`、`polish.py`、`verify.py` 等）
- `assets/vendor/`（断网兜底 React/Babel）、`assets/style-specimens/`（PPT 20 种、东亚 12 种、信息图 20 种样张）、`deck_index.html`、`deck_stage.js`
- `LICENSE`（MIT）

未收录：该技能包的 `.git` 目录、6 个视频配乐 mp3 与 `sfx/`、与本项目无关的 web/xhs 样张与 demos、showcases —— 这些不参与 PPT 制作，见 `MANIFEST.md`。

---

## 七、校验

- `sites/defense-slides/scripts/build_ppt_zip.py` 在打包时做过**逐条相对链接校验**与密钥模式扫描（`sk-…`），0 断链。
- 本仓库合并了原离线包的 `README_使用说明.md`，并按 MIT 要求补入 `huashu-design/LICENSE`；其余文件与原包一致。
- 随时可重跑自检：`python tools/verify_package.py`（断链 / 密钥 / 超大文件 / 分组体积）。
- 终稿指纹与排除清单见 `MANIFEST.md`。

---

## 八、来源与致谢

- 研究项目与全部产物来源：上游 BFP 研究仓库（`ianchiou28/BFP`，2026-12-03 快照）。
- 视觉与导出工具链：花叔 Design `huashu-design` v3.5.0（MIT）。
- 指导教师：黄海涛副教授；项目成员：李知非、邱新聖、高铭、陈曦。
