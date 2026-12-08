# MANIFEST · 归档清单

本文件记录本仓库收了什么、没收什么、从哪来、怎么核对。打包日期 2026-12-04，来源为上游 BFP 研究仓库 2026-12-03 20:19 的工作区快照，并叠加 2026-12-04 的「预立项答辩叙事重构变更包」（33 个文件）。

## 2026-12-08 答辩修订归档

[当日修订归档](sites/defense-slides/revisions/2026-12-08/README.md)包含 16 个交付文件（9 个 PPTX、7 个 PDF）和版本索引。两版均为 12 页。

| 版本 | 归档文件 | 制作入口 |
| --- | --- | --- |
| 预测智能大叙事紧凑版（源码同步） | [PPTX](sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_大叙事源码同步版.pptx) · [PDF](sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_大叙事源码同步版.pdf) | [源码同步提交](https://github.com/Frank-nju/bfp/commit/abdab5752397f7c95cccb236be7e90490b9e72b5) · [交互演练](sites/defense-slides/index.html) |
| 更新定稿 · 手工紧凑排版版 | [PPTX](sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_更新_紧凑排版.pptx) · [PDF](sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_更新_紧凑排版.pdf) | [修订归档](sites/defense-slides/revisions/2026-12-08/README.md) |

当日两版交付文件的 SHA-256：

```text
708077B64FD91B97A7AF4E25832BB622C5CC472C9DD692AF59078FD68A1CE198  sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_大叙事源码同步版.pptx
D5D3445D28FBA112AF0EC0283846173729DB288EBBFE04B097B67D20EF026E95  sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_大叙事源码同步版.pdf
3CF10819A37FB9C4F4A1212668200A7D56721949F9F0FF4009DAC679A49F1395  sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_更新_紧凑排版.pptx
9BF9AD3061BA67C6609C3E9A281C636C9A0303BB3FB833F462D406203930946A  sites/defense-slides/revisions/2026-12-08/BFP_2027大创预立项答辩_更新_紧凑排版.pdf
```

下文的一至六节及制作包指纹对应 [2026-12-04 快照](https://github.com/Frank-nju/bfp/tree/d7d5fdfe15f4a6a720d518b8deafba23a663f0cb)。

## 一、总量

| 项 | 值 |
| --- | --- |
| 文件数 | 309（含本文件） |
| 未压缩体积 | 约 35.7 MB |
| 最大单文件 | 7.58 MB `sites/defense-slides/design-demos/gallery_单文件可分享版.html` |
| 文本编码 | 全 UTF-8（无 BOM），`.gitattributes` 统一 LF |
| 密钥扫描 | 0 命中（`sk-…`、`gh[pousr]_…`、`github_pat_…`、`AKIA…`、私钥头） |

## 二、按目录

| 路径 | 文件数 | 体积 | 内容 |
| --- | --- | --- | --- |
| `sites/defense-slides/` | 98 | 25.28 MB | 答辩 PPT 工程：pptx、pdf、放映台、12 页源码、导出母稿、渲染图、19 页设计样张、原始材料、构建脚本 |
| `research/references/huashu-design/` | 159 | 9.88 MB | 视觉/导出工具链（v3.5.0，MIT）：SKILL.md、17 篇规范、19 个脚本、3 组共 52 种样张、vendor 兜底 JS、LICENSE |
| `research/*.md` | 43 | 0.45 MB | 42 份 `.zh-CN.md` 研究/设计/实验说明 + `research/README.md` |
| `research/specs/` | 2 | 0.01 MB | 实验规格说明 |
| `tools/` | 1 | 0.01 MB | `verify_package.py`：断链、密钥、超大文件自检 |
| 根目录 | 6 | 0.03 MB | `README.md`、`PROJECT_README.md`、`MANIFEST.md`、`package.json`、`.gitignore`、`.gitattributes` |

## 三、终稿指纹（SHA-256）

```
15F208AB37182D1A6BDFA94683E5FB5EEAC1AD3F3CDCDF527A040539E9DFEFF7  sites/defense-slides/BFP_2027大创预立项答辩_定稿模板.pptx  (1,748,887 B / 12 页 / 13.333×7.5 in)
D0A954CB251950A2174946E7CC70A3131E4500E207AC7E7C428F1BD005043608  sites/defense-slides/BFP_2027大创预立项答辩_预览版.pdf   (2,371,194 B / 12 页 / 1440×810 pt)
```

## 版本历史

| 版本 | 日期 | 内容 |
| --- | --- | --- |
| v1 | 2026-12-03 21:39 | 上游离线包快照：11 页主讲 + P12，实验/工程导向叙事，pptx 1,846,415 B、pdf 3,195,978 B |
| v2 | 2026-12-04 14:35 | **叙事重构变更包**：33 个文件整体覆盖，改为「故事开篇 → 拉回前沿 → 拆解打算 → 首尾呼应」，主讲压缩到约 4 分 36 秒；同步重导 pptx/PDF、重绘 12 张单页渲染与 4 张拼版/还原对照、重写 `research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md`（12,908 → 14,850 B） |

v2 覆盖清单（路径均未新增或删除，只替换内容）：`sites/defense-slides/` 下 `index.html`、`export-deck.html`、`slides/01…12`、`renders/01…12` 与 4 张验证/拼版图、`BFP_…_定稿模板.pptx`、`BFP_…_预览版.pdf`，以及 `research/DACHUANG_PRE_DEFENSE_20261214.zh-CN.md`。未随包变更的 `shared/tokens.css`、`design-demos/`、`materials/`、`scripts/` 保持原样；已核对 12 页源码引用的 CSS 变量全部仍由 `tokens.css` 定义。

## 四、未收录内容与原因

按「只要 PPT 制作相关产物、不要大量实验数据」的约定，以下上游内容被排除：

| 上游路径 | 规模 | 排除原因 |
| --- | --- | --- |
| `data/` | 11,530 文件 / 378.5 MB | 数据集、题面抓取与 Parquet 原件，属实验数据 |
| `runs/` | 3,585 文件 / 395.0 MB | 模型调用与实验运行记录，属实验数据 |
| `outputs/` | 67 文件 / 3.1 MB | 投稿/预测中间导出物 |
| `research/sources/` | 21 文件 / 4.1 MB | 检索 query 与候选论文原始抓取 JSON |
| `research/references/deepseek-harness/` | 21,160 文件 / 143.7 MB | 上游 harness 源码快照，非 PPT 依赖 |
| `research/references/dsh-superagent-prototype/` | 216 文件 / 2.5 MB | Agent 原型源码，非 PPT 依赖 |
| `research_worker/`、`tests/`、`runtime/`、`src/`、`scripts/`、`agent-collab/`、`examples/`、`experiments/` | 398 文件 / 4.6 MB | 预测工具工程代码，与 PPT 无关 |
| `sites/forecast-workspace/` | 60 文件 / 1.0 MB | 预测工作台站点，与 PPT 无关 |
| `.secrets/`、`.env`、`config.local.json` | 1 文件 | 密钥与本地配置，绝不入库 |
| `.git/`（上游） | 343 文件 / 565.1 MB | 上游历史；本仓库是独立历史 |
| `sites/defense-slides/_pptx_assets/` | 10 文件 / 1.7 MB | html2pptx 的过期 SVG 中间图，可由 HTML 重新生成 |
| `sites/defense-slides/index.v1.backup.html` | 50 KB | 旧版备份 |
| `sites/defense-slides/BFP_…_预览版_更新.pdf` | 3.05 MB | 与 `预览版.pdf` 内容重复（打包时以较新者为准并改名） |
| `research/references/huashu-design/.git/` | 40.4 MB | 上游技能包历史，本仓库不需要 |
| `research/references/huashu-design/assets/bgm-*.mp3`（6 个） | 26.3 MB | 视频配乐，不参与 PPT 制作 |
| `research/references/huashu-design/assets/sfx/`、`appstore/`、`director-notes-samples/` | 40 文件 / 0.7 MB | 音效/商店截图/导演笔记样例，视频方向素材 |
| `research/references/huashu-design/assets/style-specimens/{web,xhs,paradigm}/` | 约 40 文件 / 3 MB | 网页/小红书/图解方向的样张，非 PPT 风格库 |
| `research/references/huashu-design/{demos,showcases}/` | 72 文件 / 3.8 MB | 技能包演示与营销样例 |
| `research/references/huashu-design/scripts/`（未收条目） | 约 13 个 | 视频/配音/截图类脚本（`render-video*.js`、`narrate-*`、`add-music.sh` 等），PPT 链路不用 |

> 说明：未收的 huashu-design 内容仍可在上游技能包 `alchaincyf/huashu-design`（v3.5.0）与上游 BFP 仓库中找到；如需「视频/小红书」等其它产出方向，再按其原结构补入即可。

## 五、与原离线包的差异

原离线包 `BFP_2027大创PPT制作与设计包_20261203.zip`（28.7 MB，304 条目）由 `sites/defense-slides/scripts/build_ppt_zip.py` 生成，并做过逐条相对链接校验。本仓库在其基础上做了 4 处调整：

1. `README.md`（上游项目说明）→ 重命名为 `PROJECT_README.md`，顶部加存档说明；
2. 删除 `README_使用说明.md`，其内容并入本仓库根 `README.md`；
3. 按 MIT 要求补入 `research/references/huashu-design/LICENSE`（原包遗漏）；
4. 新增 `README.md`、`MANIFEST.md`、`.gitignore`、`.gitattributes`。

**既有文件路径未改动**，因此包内相对链接（`index.html` → `slides/`、`renders/`、`gallery.html` → `research/...`）依旧可用。2026-12-04 的 v2 变更包只替换了 33 个文件的内容，不改变上述结构。

## 六、复核方式

```bash
# 1) 本仓库自检：断链 / 密钥模式 / 超大文件 / 分组体积
python tools/verify_package.py

# 2) 重新生成原离线包（在上游 BFP 工程内执行，顺带做逐条链接与密钥校验）
python sites/defense-slides/scripts/build_ppt_zip.py
```

v2 覆盖后的自检结果：309 个文件、35.7 MB；19 个含链接的文件（放映台、导出母稿、12 页源码、gallery、README/MANIFEST/口播稿的 Markdown 链接）**0 断链**（`about:blank` 与外部 URL 已跳过）；密钥扫描 0 命中；无超过 50 MB 的单文件。12 页源码引用的 CSS 变量全部由未变更的 `shared/tokens.css` 定义。
