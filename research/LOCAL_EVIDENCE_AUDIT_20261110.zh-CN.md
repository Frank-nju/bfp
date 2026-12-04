# BFP 研究基础与证据边界

核验日期：2026 年 11 月 10 日。此次核验只读项目记录并运行本地测试，没有读取凭据、调用付费模型、重跑预测或发送邮件。

## 可核实基础

| 项目 | 核验结果 | 证据 |
| --- | --- | --- |
| 整轮裸模型 | 保存 80 条返回，77 次新调用和 3 次复用，19,647 tokens | [summary.json](../runs/bare-round-20261111/summary.json) |
| 条件 | 无额外 system、搜索、工具或提示；显式关闭思考；不自动重试 | [run.json](../runs/bare-round-20261111/run.json)、[独立入口](../scripts/bare-baseline.mjs) |
| 投稿 | 本地回执记载 2026 年 11 月 9 日 17:10:13 北京时间邮件已发出；接收、收录与评分待确认 | [submission-receipt.json](../outputs/submission-bare-20261111/submission-receipt.json) |
| 原记录复核 | 使用原投稿时间段重审现有记录，80 唯一 ID、80 API 正常结束、80 boxed、0 空答案和失败截断；字面弃答 14 条 | [导出器](../scripts/export-bare-round.mjs) 的 buildBareSubmission 纯函数，无新增文件写入 |
| 工程测试 | 本次 node --test 实际通过 43/43 | [tests](../tests) |
| 概率接口 | 当前只要求最终答案、短理由和来源索引，尚无统一完整概率向量 | [predict.mjs](../src/predict.mjs) |
| 来源支持 | auditEvidence 明确 semantic_support_verified=false | [predict.mjs](../src/predict.mjs) |

## 研究表述限制

API 正常返回和 boxed 答案完整，只是调用与解析状态。summary 中 accuracy=null；无法给出正确率或榜单排名。README 记载 16 条独立语义弃答，但本次没有找到独立机器审计表；与可复算的 14 条字面弃答分别保留。

旧历史题上的 Qwen 两题与 DeepSeek 一题联网成功只表明链路跑通。模型、题目和时点不同，不能用来计算检索或 harness 的因果增益。现有硬答案未记录事前概率，不能在结算后转换成校准成绩。

## 时间保护

当轮固定 README 概述事件窗口从 2026 年 11 月 11 日 24:00 开始，但本地 manifest 最早单题 end_time 为当日 22:00。程序按单题与整轮较早时点拦截；本次记录均早于各自结束时点。前三条早于整轮 started_at 来自显式复用 seed，属于预期行为。

来源：[固定规则](https://huggingface.co/datasets/futurex-ai/Futurex-Online/blob/99412141989bdda914aff3fb19b8560a8b42ca26/README.md)、[manifest](../data/online-20261111/manifest.json)。

这不构成未来所有题目均未提前揭晓的证明。正式研究还需核实信息实际可知时点与正文版本。

## 评分与低成本后续

FutureX 不使用统一概率适当评分规则。应固定 [Futurex-Eval](https://github.com/Futurex-ai/Futurex-Eval) 的 commit、相关依赖和 judge 配置，区分官方结果与本地概率评分。相关源文件为 [eval.py](https://raw.githubusercontent.com/Futurex-ai/Futurex-Eval/main/eval.py) 和 [llm_judge_level_34.py](https://raw.githubusercontent.com/Futurex-ai/Futurex-Eval/main/llm_judge_level_34.py)。本次只读其规则，未运行付费 judge。

下一步可不花模型费用地完成：已有检索记录的来源支持人工审计、概率 schema 设计、确定性评分验证、时间字段契约和证据保存设计。新方法必须另开运行条件，在未见轮次做同题配对，保留当前投稿记录。
