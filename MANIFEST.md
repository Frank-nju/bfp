# MANIFEST · 归档清单

本文件记录本仓库收了什么、没收什么、从哪来、怎么核对。打包日期 2026-12-04，来源为上游 BFP 研究仓库 2026-12-03 20:19 的工作区快照。

## 一、总量

| 项 | 值 |
| --- | --- |
| 文件数 | 309（含本文件） |
| 未压缩体积 | 约 36.5 MB |
| 最大单文件 | 7.58 MB `sites/defense-slides/design-demos/gallery_单文件可分享版.html` |
| 文本编码 | 全 UTF-8（无 BOM），`.gitattributes` 统一 LF |
| 密钥扫描 | 0 命中（`sk-…`、`gh[pousr]_…`、`github_pat_…`、`AKIA…`、私钥头） |

## 二、按目录

| 路径 | 文件数 | 体积 | 内容 |
| --- | --- | --- | --- |
| `sites/defense-slides/` | 98 | 26.14 MB | 答辩 PPT 工程：pptx、pdf、放映台、12 页源码、导出母稿、渲染图、19 页设计样张、原始材料、构建脚本 |
| `research/references/huashu-design/` | 159 | 9.88 MB | 视觉/导出工具链（v3.5.0，MIT）：SKILL.md、17 篇规范、19 个脚本、3 组共 52 种样张、vendor 兜底 JS、LICENSE |
| `research/*.md` | 43 | 0.17 MB | 42 份 `.zh-CN.md` 研究/设计/实验说明 + `research/README.md` |
| `research/specs/` | 2 | 0.01 MB | 实验规格说明 |
| `tools/` | 1 | 0.01 MB | `verify_package.py`：断链、密钥、超大文件自检 |
| 根目录 | 6 | 0.03 MB | `README.md`、`PROJECT_README.md`、`MANIFEST.md`、`package.json`、`.gitignore`、`.gitattributes` |

## 三、终稿指纹（SHA-256）

```
D4222214EEE3D63EAB4BF2E99EA0B3B6A6984FAB37F303B2112A0FBB6BA487A3  sites/defense-slides/BFP_2027大创预立项答辩_定稿模板.pptx
CA843637EB2570C386A00D252B71F7422A2E4E8AB203539E0031D8D1E96B57FA  sites/defense-slides/BFP_2027大创预立项答辩_预览版.pdf
```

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

**所有既有文件的路径与内容未改动**，因此包内相对链接（`index.html` → `slides/`、`renders/`、`gallery.html` → `research/...`）依旧可用。

## 六、复核方式

```bash
# 1) 本仓库自检：断链 / 密钥模式 / 超大文件 / 分组体积
python tools/verify_package.py

# 2) 重新生成原离线包（在上游 BFP 工程内执行，顺带做逐条链接与密钥校验）
python sites/defense-slides/scripts/build_ppt_zip.py
```

本仓库打包时的自检结果：309 个文件、36.5 MB；16 个含链接的文件 0 断链（`about:blank` 与外部 URL 已跳过）；密钥扫描 0 命中；无超过 50 MB 的单文件。
