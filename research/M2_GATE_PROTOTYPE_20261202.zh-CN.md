# M2 第二次工具动作门控原型

2026-12-02。版本为 **bfp.m2-content-gate.v2**。门控在 FutureX 单选题的首读完成后选择停读、读第二份独立证据，或在有限条件下核验首卡来源。首卡沿用五组对照的固定选读规则。本版用确定性阈值直接决策，无需训练标签、模型调用或既有 checkpoint。

## 决策与可复算特征

题面去除选项行后做 Unicode NFKC 和大小写归一。英文去常见停用词，合并少量方向同义词和单复数术语。汉字连写片段用相邻字对，并识别有限的中文升降词和就近否定。首卡覆盖度是命中的题面词数除以题面去重词数，候选新颖度是候选独有词占候选去重词的比例。另记录候选补足的题面词、两卡 Jaccard 重合率、来源组和冲突信号。空词集分母按 1 处理。

| 优先级 | 动作和触发条件 |
| --- | --- |
| 1 | 读第二卡处理冲突。两卡都声明来源组且分属不同组，候选相关性至少 0.8，候选题面覆盖度至少 0.35，且命中数值或方向冲突。冲突要求至少两项共同题面词、词集重合率至少 0.4、统计口径、期间、单位和观察时点字段一致。数值冲突要求两卡各有一个同单位数值，数值不同。方向冲突比较升降或同一方向的否定。 |
| 2 | 读第二卡补足内容。独立来源且相关性至少 0.8，首卡覆盖度低于 0.8，候选补至少一个题面词且新颖度至少 0.25。 |
| 3 | 核验首卡。没有合格的二读时，首卡相关性至少 0.8、覆盖度至少 0.35，发布时间距截止不超过 24 小时。缺发布时间时使用明确的可用时间。另需仓库内原始捕获路径、SHA256 声明，以及执行环境许可 `VERIFY`。核验只提供字节与日期检查结果。 |
| 4 | 停读。审计区分首卡覆盖充分和候选不足。 |

同范围、重合率至少 0.7、数值相同、无方向冲突且无新题面词的候选视为重复改写。并列候选按补足题面词数量、题面覆盖度、相关性及动作 ID 排序。数值归一保留数字与有限单位，排除 ISO 日期和无单位常见年份。不同发布日期本身不足以判定事实相同或冲突。不同来源组声明和词面冲突都属于可复算线索，正式开发要检查来源组标注与事实范围。

门控核对首条 READ、剩余单步预算、候选 ID、来源组、成本和执行掩码。输入只接受登记的公开字段，要求证据具备时间声明，截止后候选不进入内容特征。`target_time` 只是事件排期。历史数据中的标签、奖励和已揭晓结果不属于门控输入。候选摘要的本地预览会记入 `previewed_candidates`，计费 READ 指将完整卡片加入冻结 reader 的上下文。正式评估要单列预览量、路由耗时、取证成本和模型 tokens。

## 接入和离线验收

在仓库根目录运行合成演练。

```powershell
python -m unittest discover -s tests -p 'test_m2_gate.py' -v
```

现有 CLI 的 `plan` 默认使用元数据门控。使用原型时，从同一 Python API 显式传回调。对照入口会把仓库内相对捕获路径解析为绝对路径。直接构造 `Environment` 时请传入原始捕获的绝对路径。

```python
from pathlib import Path

from research_worker.m2_gate import explain_gate
from research_worker.second_action_ablation import freeze_ablation_plan, route_case

# cases 是事前冻结的公开面板，config 是已核验的读者配置。
trace = {}

def audited_gate(env, read_events):
    decision = explain_gate(env, read_events)
    trace[env.case["task_id"]] = decision
    return decision["action"]

single = route_case(cases[0], "selective_gate", gate=audited_gate)
trace.clear()
plan = freeze_ablation_plan(cases, Path("runs/research/m2-new-plan"), config, gate=audited_gate)
```

`test_m2_gate.py` 用 `run_ablation(..., transport=fake_transport)` 生成封存，再把合成标签交给 `score_ablation(..., allow_mock=True)`。三道合成题覆盖充分、需补证和重复改写。模拟 reader 响应和 token 数按证据与动作预设。

| 组别 | 答对 | 弃答 | 读卡 | 工具动作 | 逻辑 tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| `bare` | 0/3 | 3 | 0 | 0 | 66 |
| `fixed_one` | 2/3 | 1 | 3 | 3 | 102 |
| `read_one_verify` | 0/3 | 3 | 3 | 6 | 144 |
| `read_two_independent` | 2/3 | 1 | 6 | 6 | 138 |
| `selective_gate` | 3/3 | 0 | 4 | 4 | 114 |

15 条逻辑请求在模拟 transport 上合并为 12 次物理请求。该演练检验路由、失败分母、去重和成本复算，真实 FutureX 准确率仍待测。

## 提交 M2 门槛前

1. 事前登记未使用的真实开发面板及事件 `family_id`，固定单选题格式、同底模、公开时间截止、来源组、卡池和调用预算。当前阈值来自手写规则。如果调整阈值，先按家族划分拟合集和留出集，拟合时隔离留出标签，且保留独立前瞻队列。
2. 打包前另行保存逐题 `trace`、门控源码 SHA256 与阈值配置，并将它们与原框架的 `actions.seal.json` 一起登记。现有五组封存会绑定已路由动作及请求字节，回调源码和诊断日志需要单独绑定。
3. 在真实留出面板上完整报告配对正确率、弃答率、读卡、工具次数和逻辑 tokens。沿用五组事前标准，对双读基线要求家族聚类 95% 区间的准确率差下端高于 −0.05，且逻辑 tokens 差上端小于零。同时核对相对 `fixed_one` 的增量成本和效果。

当前覆盖度是词面近似，易受同义改写、实体歧义、多数字、多时间区间、否定范围和题面省略影响；当前原型也没有 reader 概率或熵。真实留出评估决定是否冻结到 M2，以及是否需要后续语义和不确定性特征。
