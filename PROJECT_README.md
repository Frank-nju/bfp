> **存档说明**：本文是上游 BFP 研究仓库 README 的原文，随 PPT 包保留用于交代项目背景与口径。文中提到的 `data/`、`runs/`、`outputs/`、`research_worker/`、`runtime/`、`tests/`、`scripts/` 等目录不在本仓库内（本仓库只收 PPT 制作相关产物，不含实验数据），这些相对链接会落空。PPT 交付物与使用方法见根目录 [`README.md`](README.md) 与 [`MANIFEST.md`](MANIFEST.md)。
>
> ---

# BFP · FutureX 预测工具

2026-12-02 当前归档基线（`a42ccca`）已完成**不依赖服务器缺失运行数据的离线整合**，详情见[缺失资产清单与离线状态](research/ASSET_RECOVERY_AND_OFFLINE_STATUS_20261202.zh-CN.md)、[第二次工具动作对照与 M2 收口设计](research/SECOND_ACTION_COMPARISON_DESIGN_20261202.zh-CN.md)及[研究入口](research/README.md)：
- **当前运行与归档边界**：本克隆仅保留版本库跟踪代码与文档，`.gitignore` 中的 `data/`、`runs/`、`outputs/`、`.secrets/`、`config.local.json`、`.venv/` 与 `runtime/cordis/node_modules/` 均未随归档附带；当前未对 `2026-12-02` 官方新轮（`d57f320638fdbfa1c221864d4688e18d0e19817f`，截止北京时间 `2026-12-03 00:00`）发起模型调用或发件。
- **近期进展整合（11/19–12/02）**：已完成跨四市场 8 轮受控选材盲测（见 [research/README.md](research/README.md)）、16 题 FutureX 盲回放（[结果](research/FUTUREX_SYSTEM_COMPARISON_RESULTS_20261122.zh-CN.md)）与四组前瞻首波 12/40 题封存（[状态](research/FUTUREX_PROSPECTIVE_FOUR_ARM_STATUS_20261122.zh-CN.md)）。2026-12-02 离线已完成：① FutureX 官方投稿原生格式适配（选项原文、保序 JSON 数组、有限 JSON 数值、题面声明缺省标记与 `encode` 严格打包校验，见 [futurex_official_predict.py](research_worker/futurex_official_predict.py)、[futurex_official_package.py](research_worker/futurex_official_package.py)）；② Cordis T01 不可变 `ExperimentSpec` 校验冻结模块（[runtime/cordis/spec.mjs](runtime/cordis/spec.mjs)）；③ 第二次工具动作五组对照模块（[second_action_ablation.py](research_worker/second_action_ablation.py)）；④ 补齐官方抓轮、投稿打包、前瞻盲测与系统评分的离线回归测试。
- **验证入口**：`node --test tests/*.test.mjs`（47/47 通过）、`node sites/forecast-workspace/verify.mjs`（PASS）、FutureX/Cordis/Adaptive/Ablation 离线 Python 专项测试全部通过；全仓 `python -m unittest discover -s tests -p "test_*.py"` 中依赖缺失历史 `data/research/*` 与 `runs/research/*` 的 17 项用例待资产回传后复验，`runtime/cordis/test/*.test.mjs` 待恢复 `cordis` npm 依赖后运行。

当前[研究计划](research/RESEARCH_PLAN.zh-CN.md)与[工程规划](research/ENGINEERING_PLAN.zh-CN.md)为 **v0.6：Cordis 之上的自学习研究 Agent**。新增分层架构与三闭环、T01–T11 实施任务、C0–C6 实验门槛；[工作空间架构图解](https://bfp-forecast-research.lingsio-1387.chatgpt.site/#architecture)说明底层、研究策略、训练和独立验证的分工。

2026-11-13 新运行底层采用 **Cordis**，实现见 [Cordis runtime](runtime/cordis/README.md)。已用官方 `cordis@4.0.0-rc.13` 驱动 Python 环境／控制器桥接、逐步事件记录、reader 消息组装与严格解析、离线封存；合成 smoke 实际完成两次 READ→STOP，使用明确提供的 mock 响应，0 模型 API、0 参数更新、accuracy=null。留存结果见 [smoke summary](runs/cordis/offline-20261113-v1/summary.json)。真实 reader 的预算／缓存网关接入、日志重建和中断恢复仍待验收，当前离线接入不代表预测增益。

2026-11-12 当前架构已改为 **冻结 DeepSeek＋外部可训练控制器**，见[v0.5 设计与实测](research/ADAPTIVE_LAYER_DESIGN.zh-CN.md)。769 参数控制器完成 64 次 BC、2 次真实结果奖励更新，并在 3 道新 FutureX 题上比较固定／BC／RL 三条件，9 个响应格式有效；14 次物理 API、17,031 tokens。三条件的复用开发 Brier 同为 0.2404，尚无 RL 增益，未采用训练策略为主策略。FutureX 无 GT／无官方成绩／未投稿，缓存来源池不冒称开放搜索；代码入口和边界见[研究入口](research/README.md)。166 项 Python 测试及新进程重载通过。

2026-11-12 此前的 [LoRA 重训诊断](research/RETRAINING_20261112.zh-CN.md)：已从 Qwen3-1.7B 原始底模另建 LoRA，完成三题型流程 SFT，以及真实 Dojo 事件配历史财报的监督 Brier 基线。两轮均未达到采用要求，未将新 adapter 升为主模型；真实基线仅 4 个训练／2 个开发家族，开发 Brier 比底模变差。129 项 Python 测试和独立重载通过不代表预测效果。旧合成记录及下述真题试跑保留为历史工程证据。

[预测智能研究计划与文献调研](research/README.md)（2026-11-10 初稿）：研究证据利用、概率预测与预算分配，包含 22 篇核心及相邻论文；已有工程记录不作为能力提升结论。

新增[工程规划与实施任务](research/ENGINEERING_PLAN.zh-CN.md)及[ICLR 2027 相关在审投稿对照](research/ICLR2027_ENGINEERING_REVIEW_20261110.zh-CN.md)。2026-11-12 已完成本机 Qwen3-0.6B LoRA 合成 SFT pilot，并跑通合成任务上的自主工具执行、API 概率 reader、结果评分与两次策略梯度更新；当前训练进展与复现入口见 [research/README.md](research/README.md)。该工程 smoke 不代表真实预测提升，完整真实研究、对照实验和 JS 约束仍待实现与验证。

2026-11-12 又实跑了官方固定快照的 3 道 FutureX 真题：本地 actor 零样本选择读取真实资料、DeepSeek reader 作答，得到 1 个实质预测（IPCA 选 C，模型概率 0.34）和 2 次弃答（ATP 排名、成品油运价指数）。使用 3 次 API、3,749 tokens；无 GT、无正确率、无权重更新、无投稿。报告仍有日期误写，详细结果与限制见[真题试跑记录](runs/research/futurex-smoke-20261112-v1/summary.json)及[审计](runs/research/futurex-smoke-20261112-v1/audit.json)。

用现有国产模型 API 批量读取 FutureX 题目、调用模型预测、保存调用与来源记录，再导出 JSONL 投稿文件和本地邮件草稿。第一版无需训练、无需 npm 依赖，使用 Node.js 22+。

**当前没有实际榜单排名，也没有预测胜率结论。** 模型连通测试只证明 API 可调用；历史题试跑只验证工程流程。

2026-11-09 已完成新轮 **80 题裸模型非思考直答**，复用原先 3 题并新增 77 次调用，无自定义 system、搜索、工具或额外提示；80 个请求均正常返回，合计 19647 tokens。随后已通过 Gmail 发往官方投稿邮箱 `FutureX-ai@outlook.com`，回读确认 `SENT` 标签和两个附件。仅表明邮件已发出，主办方是否接收、是否收录及实际得分仍待确认。[投稿回执](outputs/submission-bare-20261111/submission-receipt.json) · [整轮运行](runs/bare-round-20261111/summary.json)。

官方本轮 README 写明，榜单将于北京时间 **2026-11-19 24:00 前**更新（即 11-20 00:00 前）。目前没有本轮 GT，不能给出即时官方分数。[固定版本规则](https://huggingface.co/datasets/futurex-ai/Futurex-Online/blob/99412141989bdda914aff3fb19b8560a8b42ca26/README.md)

## 当前验证状态（2026-11-09）

| 模型 ID | 当前账号实测结果 | 调用注意事项 |
| --- | --- | --- |
| `qwen3.8-max` | 正常返回 `OK` | 已测试普通 Chat 调用 |
| `qwen3.7-plus` | 正常返回 `OK` | 已完成两题历史联网工程测试 |
| `deepseek-v4.1-flash` | 正常返回 `OK` | 当前默认预测模型；已完成一题历史联网工程测试 |
| `kimi-k3.1-pro` | 正常返回 `OK` | 已测试普通 Chat 调用 |
| `glm-5.3` | 适配后正常返回 `OK` | 始终思考，使用 `--thinking-default --reasoning-effort low` |
| `MiniMax/MiniMax-M3.1-Flash` | 当前产品未开通 | API 明确返回 `The product is not activated`；未自动开通 |

模型目录列出 182 个模型，目录出现不等于已验证可调用。完整记录在 [catalog.json](outputs/models/catalog.json)、[probes.json](outputs/models/probes.json)、[probes-adapted.json](outputs/models/probes-adapted.json)。成功的连通探针累计 152 tokens，未进行模型预测能力比较。

默认预测通道已按用户选择改为 `deepseek-v4.1-flash`，复用同一份阿里云凭据。变量名 `QWEN_API_KEY` 是已有配置的名称，不代表仍在调用 Qwen。当前通过 DashScope 原生多模态流式接口启用 `turbo` 联网搜索并要求提供服务端搜索来源。DeepSeek 已完成 1 道历史题工程试跑：服务端报告 1 次搜索，累计 1821 tokens（输入 1666、输出 155）。记录在 [DeepSeek 试跑报告](runs/deepseek-flash-smoke-20261109-multimodal/summary.json)。文本原生端点曾返回 URL 错误，该失败记录单独保存在 `runs/deepseek-flash-smoke-20261109/`，当前不使用该端点。

此前 Qwen 在 2 道历史选择题上跑通了预测、答案解析、来源保存与开发文件导出：2 次模型调用，服务端报告 2 次搜索，累计 7531 tokens（输入 7233、输出 298）。记录在 [Qwen 开发试跑报告](runs/smoke-20261109-v2/summary.json)，经源文件和调用日志校验后的导出位于 [开发文件目录](outputs/smoke-verified-20261109/)。这些历史记录继续保留，不与 DeepSeek 的预测混用。

这仅是工程链路通过，未评分，也不是前瞻预测结果。部分服务端来源与题目相关性较弱；来源存在不代表事实或预测得到支持。已测样本未做语义支持验证；当前程序会为后续新运行显式记录 `evidence_audit.semantic_support_verified: false`，检索质量仍待评估。修正前的 1 次失败调用消耗 5889 tokens，已保留在 [首次试跑报告](runs/smoke-20261109/summary.json)，没有把失败记为成功。

已下载的 [官方 Online 快照](data/online-20261109/manifest.json) 包含 80 道题，固定 commit 为 `c0946e86bd0da5c883bea7a734c9e8879974dd81`，事件日期为 2026-10-28 至 2026-11-03，均已过期，只能用于 `development` 调试。

2026-11-09 复查时官方刚发布新轮：[新轮快照](data/online-20261111/manifest.json) 固定 commit 为 `99412141989bdda914aff3fb19b8560a8b42ca26`，共 80 题，每级 20 题，下载时全部尚未结束。官方截止为北京时间 2026-11-11 24:00（即 11-12 00:00）。其中一题自身 `end_time` 为 11-11 22:00，运行仍按单题与总截止中较早者拦截。在线预览当时返回 HTTP 500，因此直接下载固定 commit 的 Parquet 并验证 SHA256 与 Hub LFS OID 一致，保留了原文件、README、元数据与转换脚本；manifest 准确记录该来源。

## 裸模型直答基线

独立入口 `scripts/bare-baseline.mjs` 不调用前述预测提示词与联网模块。默认每题直接发送三个 API 字段：`model`、`messages`、`max_tokens`；`messages` 只有一条内容等于官方原题的 `user` 消息。没有自定义 system、搜索、工具、领域提示、回答格式提示、额外模型轮次或自动重试，采样保持服务商默认。原生思考可作为独立条件，默认不覆盖；显式 `--thinking off` 仅额外发送 `enable_thinking:false`。

保留原题和请求载荷、服务商返回字段及 token usage，完整性与时间检查位于模型调用之外，不改写模型答案。服务商内部默认行为不可见，因此这里只能核实客户端没有添加这些干预。

```powershell
node scripts/bare-baseline.mjs --tasks data/online-20261111/tasks.jsonl --manifest data/online-20261111/manifest.json --out runs/bare-new --limit 3 --max-tokens 1800
```

原生默认思考先后在 1800、8192 输出上限下均于第一题截断，没有最终答案，分别保存在 `runs/bare-deepseek-20261109/` 与 `runs/bare-deepseek-20261109-8192/`；两次分别返回 1994、8386 总 tokens，已停止增加该条件预算。8192 条件使用独立 `outputs/bare-baseline-config.json`，仅引用已有凭据路径，没有密钥，不改变默认联网版本的额度。

随后单独运行 `--thinking off` 条件：前 3 题都正常结束，返回总计 944 tokens，但只有巴西 IPCA 区间题给出具体选项 `B`；ATP 排名和人民币对 100 日元中间价题分别回答 `Unknown`、`无法确定`，属于弃答，不能记为三个有效预测或正确答案。原始返回保存在 `runs/bare-deepseek-20261109-thinking-off/`，三个条件及严格原题核验汇总在 [裸调用实验记录](outputs/bare-baseline-20261109.json)。本次共 5 个请求、11324 总 tokens，尚未评分、未投稿。

```powershell
node scripts/bare-baseline.mjs --tasks data/online-20261111/tasks.jsonl --manifest data/online-20261111/manifest.json --out runs/bare-off-new --limit 3 --max-tokens 1800 --thinking off
```

这些仅为按数据原顺序选择的三题探索样本，不是整轮分数。原生默认思考与非思考条件分别记录；此前联网版本使用了不同历史题，也不能据此归因 harness 的性能增益。

## 凭据与默认预算

本机 `config.local.json` 仅引用之前的 `C:/Users/admin/Desktop/research/k-line-vit/.env` 和变量名 `QWEN_API_KEY`，没有复制密钥。也可以用环境变量或参考 `config.example.json` 指定自己的 `.env` 文件；不要在配置 JSON、日志或投稿文件中填写密钥。

默认最多 **3 题、3 次 API 调用、每次输出上限 1800 tokens**，没有隐藏重试。本次用户要求完整一轮，因此使用独立 `outputs/bare-round-config.json` 将该次总额度设为 80，保留原先 3 个同条件结果，其余只各请求一次；没有改变默认配置。运行会记录请求，恢复同一目录时跳过已有结果，遇到“请求已发出但结果未知”也不会自动重复付费。

调用数和输出上限**不是人民币费用上限**：输入 tokens、搜索服务费用另计；搜索策略也可能影响成本。工具记录实际 usage，没有定价配置时不估算人民币费用。`doctor`、`inspect`、`plan` 不调用模型；`models` 只读取目录，加入 `--probe` 才会发送极短模型请求。

## 运行命令

在 PowerShell 中进入项目目录：

```powershell
Set-Location C:\Users\admin\Desktop\BFP
node src/cli.mjs help
node src/cli.mjs doctor
node src/cli.mjs models --out outputs/models-new
```

下载官方当前题目并检查时间窗口。每页响应的 `x-revision` 必须与固定 commit 相同，下载时记录文件 SHA256；发生版本漂移会停止。

```powershell
node src/cli.mjs download --out data/current
node src/cli.mjs inspect --tasks data/current/tasks.jsonl
```

先查看两题开发计划，再进行小规模 API 试跑。旧题会明确记录为开发用途。

```powershell
node src/cli.mjs plan --tasks data/online-20261109/tasks.jsonl --manifest data/online-20261109/manifest.json --mode development --limit 2
node src/cli.mjs run --tasks data/online-20261109/tasks.jsonl --manifest data/online-20261109/manifest.json --out runs/dev-qwen --mode development --limit 2 --max-calls 2
node src/cli.mjs export --run runs/dev-qwen --out outputs/dev-qwen --allow-historical
```

开发导出文件名包含 `DEVELOPMENT_ONLY`，邮件草稿明确标注不可投稿。失败记录、漏题和无效答案仍然会被拒绝，不能用开发选项绕过这些问题。

切换其他已验证模型的普通 Chat 通道：

```powershell
node src/cli.mjs run --tasks data/online-20261109/tasks.jsonl --manifest data/online-20261109/manifest.json --out runs/dev-deepseek --mode development --limit 1 --max-calls 1 --protocol chat-completions --no-search --model deepseek-v4.1-flash
node src/cli.mjs run --tasks data/online-20261109/tasks.jsonl --manifest data/online-20261109/manifest.json --out runs/dev-glm --mode development --limit 1 --max-calls 1 --protocol chat-completions --no-search --model glm-5.3 --thinking-default --reasoning-effort low
```

`--no-search` 关闭本工具的联网检索，适合比较模型调用和调试格式。它没有检索证据，不应视为已验证的强打榜方案。修改模型、提示词、选题范围或运行模式时使用新的运行目录。

## 新一轮正式预测

先从官方当轮通知确认题目和截止时间。`--deadline` 必须包含明确时区；工具不会把网页“每周三”自动推算成有效轮次。下载后先用 `inspect`、`plan` 检查仍未结束的全量新题，并确认整轮调用预算。

```powershell
$deadline = Read-Host '输入已核实的当轮提交截止时间（ISO 8601，含时区）'
$taskCount = (Get-Content data/current/tasks.jsonl | Measure-Object -Line).Lines
node src/cli.mjs plan --tasks data/current/tasks.jsonl --manifest data/current/manifest.json --deadline $deadline --limit $taskCount --max-calls $taskCount
```

计划通过且预算合适后，执行以下付费运行；正式导出前仍需检查记录。

```powershell
node src/cli.mjs run --tasks data/current/tasks.jsonl --manifest data/current/manifest.json --out runs/live-round --deadline $deadline --limit $taskCount --max-calls $taskCount
node src/cli.mjs export --run runs/live-round --out outputs/live-round
```

常规预测导出默认阻断历史题、已知结果、开发或合成任务、不完整批次、失败答案、哈希不符及超时预测。通过后只写入 `predictions.jsonl`、`submission-manifest.json` 和 `email-draft.txt`；本地 CLI 不发送邮件。裸模型整轮另用 `scripts/export-bare-round.mjs` 按官方允许空串的规则保留实际弃答与失败记录，不猜测答案；本次发送是用户要求投稿后由 Gmail 连接器完成。

## 输出与验证

当前 40 项自动化测试通过；这不等于预测能力或检索质量通过。

新增裸模型导出器另有 3 项针对性测试通过，实际 80 题逐项源字节、ID、原题、请求参数、seed 来源、预测时间和 boxed 答案也已独立核验。共 80 个 boxed 输出，其中保守字面弃答规则匹配 14 条，独立语义检查识别 16 条明确弃答；两种统计口径不同，不改变原始答案，不能用其余条数推断正确率。4 个输出为 `0` 亦原样保留。

- 每轮数据：`tasks.jsonl`、`manifest.json`，包含 commit、SHA256、日期范围和过期统计。
- 每次运行：`run.json`、`calls.jsonl`、`records.jsonl`、`summary.json`，保存配置、调用次数、预测时间、来源和 usage。
- 投稿答案每行仅包含 `id`、`prediction`；解释和审计记录保留在本地。

```powershell
node --test
```

官方 [Futurex-Eval](https://github.com/Futurex-ai/Futurex-Eval) 是评分器，需要预测和真实结果；它不负责生成参赛预测。BFP 实现的是预测与导出流程。正式规则以 [Futurex-Online](https://huggingface.co/datasets/futurex-ai/Futurex-Online) 的当轮说明和主办方通知为准。

新轮完整裸模型结果已邮件投稿，等待事件揭晓、主办方确认与评分。无需重复跑这 80 题，也不能把历史静态评分作为本轮前瞻成绩。
