# BFP 预测 Agent 训练研究

2026-12-03 [DeepSeek 非思考二阶段消融与 Dec 3–8 真未来前瞻实证报告](DEEPSEEK_SECOND_ACTION_EMPIRICAL_REPORT_20261203.zh-CN.md) · [南大数经院 2027 大创预立项答辩全案](DACHUANG_PRE_DEFENSE_20261214.zh-CN.md) · [181 周末离线复现与候选池盘点](AGENT4_OFFLINE_REPLICATION_20261203.zh-CN.md) · [工作区文件归类与提交边界](WORKSPACE_COMMIT_GROUPS_20261203.zh-CN.md)。在真实 DeepSeek 官方接口（`deepseek-flash` 非思考，`540` 条逻辑预测 / `413` 次物理调用 / 账户余额 `37.93 -> 37.75` 元实扣 `0.18` 元）完成 Stage 1（`16` 题）与 Stage 2（`24` 题严格去重 2026-10 未见面板）已开标评估；并在 Dec 3–8 真未来窗口赛前封存 `19` 题正交三轨（含原生 `exact-option-text` 基线）与 `7` 题 `100%` 跨独立机构域名 `v4` 队列（[futurex_prospective_v4_runner.py](../research_worker/futurex_prospective_v4_runner.py)），将于 `12-09` 官方结局落定后执行零泄露结算；`wave-01` (`12` 题) 已核 `12/12` 进入历史库，按预登记封闭入组门控保持零泄露隔离等待结批。

2026-12-02 [缺失资产清单与离线状态](ASSET_RECOVERY_AND_OFFLINE_STATUS_20261202.zh-CN.md) · [第二次工具动作对照与 M2 收口设计](SECOND_ACTION_COMPARISON_DESIGN_20261202.zh-CN.md)。完成归档基线 `a42ccca` 的双 Agent 离线协同整合：新增 [Cordis T01 spec 模块](../runtime/cordis/spec.mjs)、[second_action_ablation.py](../research_worker/second_action_ablation.py) 五组路由与配对分析器，完成 [FutureX 正式投稿格式](FUTUREX_OFFICIAL_SUBMISSION_PLAN_20261122.zh-CN.md) 对选项原文、保序 JSON 数组、有限 JSON 数值及题面声明缺省标记的原生解析打包适配，并补齐官方轮次/投稿/前瞻/系统评分与消融的离线单元测试（均未触发付费模型调用或读取缺失服务器数据）。

2026-11-22 [FutureX 正式投稿准备](FUTUREX_OFFICIAL_SUBMISSION_PLAN_20261122.zh-CN.md)。下一轮开放后跑完整官方题单，提交组合按主办方对同轮多组的确认决定。本地四组前瞻审计继续单列。

2026-11-22 [FutureX 四组前瞻盲测](FUTUREX_PROSPECTIVE_FOUR_ARM_STATUS_20261122.zh-CN.md)进行中。首波 12 道合格真题的裸模型、固定读一份、固定读两份和完整 BFP 均已在最早结果时点前封存。目标累计 40 题，待后续周次和正式结算。[事前设计](FUTUREX_PROSPECTIVE_FOUR_ARM_DESIGN_20261122.zh-CN.md)

2026-11-22 [完整 BFP 对裸模型的 FutureX 配对评估](FUTUREX_SYSTEM_COMPARISON_RESULTS_20261122.zh-CN.md)。16 道新 FutureX 单选真题盲回放，共用底模、题目和信息截止。主比较裸模型、固定选读、完整 BFP 分别答对 1、4、1 道。统一短答后分别答对 3、5、5 道，完整组相对裸模型的区间仍含零，完整组与固定组选对同样五题。独立审计通过。[事前设计](FUTUREX_SYSTEM_COMPARISON_DESIGN_20261121.zh-CN.md)

2026-11-21 [分别学习换卡、停读与重开 C](READ_REALLOCATION_RESULTS_20261121.zh-CN.md)。两批共 302 个新德国周末上，新策略分别净省 50 和 52 次读取，仅用此前省下的阅读额度找回 1 个和 8 个有益 C。相对原 B/C，两批均未达到精度或联合效率标准。早期队列的 Brier 增加 0.00653，主要来自取消仍然有益的 A/B。[事前设计](READ_REALLOCATION_DESIGN_20261121.zh-CN.md)

2026-11-21 [保留原策略并直接学习何时改读 C](C_OVERRIDE_RESULTS_20261121.zh-CN.md)。两批新西班牙周末都未达到总体精度或联合效率标准。早期 149 周末中，原策略停读的 57 个有益机会找回 26 个，新增 51 读。近期 42 周末原策略始终读取，改读 C 相对原策略的 Brier 差为 +0.00538，区间跨零。[事前设计](C_OVERRIDE_DESIGN_20261121.zh-CN.md)

2026-11-21 [去掉 B、只允许从 A 换到 C 的实验](AC_ONLY_RESULTS_20261121.zh-CN.md)。英国 42 个新周末在同读数下去 B，Brier 增加 0.00801；西班牙 149 个新周末的 Brier 点估计降低 0.00138，区间跨零。两批均未挽回原策略漏掉的有益 C。西班牙 A/C 相对固定 A 每百次少读 3.36 次并满足预设精度维持标准。[事前设计](AC_ONLY_DESIGN_20261121.zh-CN.md)

2026-11-21 [以固定读 A 为默认的选材实验](DEFAULT_A_RESULTS_20261121.zh-CN.md)。205 个此前未用过的英国周末上，新法相对原监督每百次少读 6.10 次，Brier 差 −0.00034，达到预设精度维持标准。与固定 A 及不读相比未确认变准。成对停读法漏掉的 140 个有益视图中，新法读对 63 个，同时有 49 次有害阅读。[事前设计](DEFAULT_A_DESIGN_20261121.zh-CN.md)

2026-11-21 [成对排序与独立停读](PAIRWISE_RANK_STOP_RESULTS_20261121.zh-CN.md)。在 151 个未见英国周末上，新方法相对原监督每百次少读 24.50 次，Brier 差 +0.00112，区间跨零。原监督漏掉的 22 个有益读卡机会中实际挽回 0 个。两项等读取的换序对照均未降低 Brier。[事前设计](PAIRWISE_RANK_STOP_DESIGN_20261121.zh-CN.md)

2026-11-21 [以实际 Brier 改善监督选材](SUPERVISED_GAIN_RESULTS_20261121.zh-CN.md)。181 个未见周末上，监督选材 Brier 为 0.25756，不读为 0.25935，差的区间跨零。监督组比固定选读少读 15.19%，比两个 RL 读得更频繁。与同一监督模型强制读取预计最佳卡相比，允许不读让 Brier 降低 0.00395，影片聚类 95% 区间为 [0.00204, 0.00594]。[事前设计](SUPERVISED_GAIN_DESIGN_20261121.zh-CN.md)

2026-11-21 [强基线之后的一次读取实验](ONE_READ_FORECAST_RESULTS_20261121.zh-CN.md)。让四组先用影片和对手信息给出相同的卫冕概率，再比较零读取与三种等预算的单卡读取。2026 年 31 个未见周末上，普通 RL 相对不读的 Brier 改善 0.00029；在 255 个独立历史周末上改善 0.00125。所有读取组相对不读、配对组相对普通 RL 的区间均跨零。[事前设计](ONE_READ_FORECAST_DESIGN_20261121.zh-CN.md)

2026-11-20 [影片和对手信息的价值实验](FILM_CONTEXT_RESULTS_20261120.zh-CN.md)。143 个未见周末上，直接使用前两名竞争信息后 Brier 从 0.24539 降至 0.20429。按预估收益选材从 0.24089 降到 0.23672，相对固定选读的区间仍跨零。等预算下，固定选读、丰富信息普通 RL 和配对 RL 分别为 0.23713、0.23734、0.23780。[事前设计](FILM_CONTEXT_DESIGN_20261120.zh-CN.md)

2026-11-19 [三份未读材料的选读实验](UNREAD_VALUE_RESULTS_20261119.zh-CN.md)。在此前未用过的 306 个真实票房事件上，固定读取前十票房占比 Brier 为 0.23428，普通 RL 为 0.23672，配对 RL 为 0.23810。配对训练更常随已知状态换材料，两项预登记比较的概率评分都更差。[事前设计](UNREAD_VALUE_DESIGN_20261119.zh-CN.md)

2026-11-19 [取证配对实验结果](PAIRED_ACQUISITION_RESULTS_20261119.zh-CN.md)。三种主要策略在相同读取预算下完成比较。50 个未见票房事件上，配对 RL、普通 RL 和按事实 ID 去重的规则逐状态选读相同，Brier 均为 0.20250。另完成十道 FutureX 历史题的同领域回放，以及两道尚未公布财报的 FutureX 真题本地预测。具体分数、参赛窗口和复现命令见报告。

2026-11-13 当前规划已更新为 **v0.6：Cordis 之上的结果反馈驱动自学习研究 Agent**，见[研究计划](RESEARCH_PLAN.zh-CN.md)和[工程规划](ENGINEERING_PLAN.zh-CN.md)。两份文件给出分层架构、执行／学习／验证三闭环、T01–T11 实施任务和 C0–C6 门槛；同版网页与可交互架构图解同步在[研究工作空间](https://bfp-forecast-research.lingsio-1387.chatgpt.site/#architecture)。C6 在 C3/C4 开发门槛后可与独立前瞻 C5 并行，各扩展另冻结版本和确认性队列，不借 C5 结局调参或写记忆。

短期冻结 DeepSeek，学习取证动作与预算分配；769 参数 MLP 是最小实现，长期目标包括语义研究策略、可追溯记忆和工具／预算联合优化。项目目标保留 FutureX 全题型成绩、Polymarket 正确率与利润分评，以及 2027 年 1 月面向 ICML 投稿。下述[适配层设计 v0.5](ADAPTIVE_LAYER_DESIGN.zh-CN.md)继续解释旧实验，不因新底层而改写历史结果。

[Cordis runtime](../runtime/cordis/README.md)固定官方 `4.0.0-rc.13`，C0 已完成真实服务装配、Python JSONL 桥接和纯离线协议 smoke。响应由合成 fixture 提供，0 模型 API、0 参数更新；98 项相关测试记录通过不代表全系统或学习收益验收。接下来先完成真实 reader 预算网关接线、事件重建、封存核验与离线恢复，再验证边际信息价值及新家族普通 BC／RL。新增 live 费用与数据源按新冻结配置及具体预算决定，旧 24 次上限不作为新授权。

2026-11-12 新链路已实际训练并接入 FutureX。只更新 CPU 上 769 参数的 MLP：64 次规则示范 BC，4 个训练家族各采样 2 条真实轨迹，完成 2 次非零 REINFORCE／同状态 LOO 更新，另 2 组奖励相同如实不更新。来源摘要直接进入冻结 DeepSeek，无小模型自由文本报告。原型是人工准备候选池上的选读，不是开放网页搜索。见[运行汇总](../runs/research/adaptive-layer-20261112-v1/summary.json)及[独立重载](../runs/research/adaptive-layer-20261112-v1/checkpoint_reload.json)。

固定／BC／RL 三条件在 2 个复用开发事件上的 binary Brier 均为 0.2404、硬答案正确率均 1/2；BC 与 RL 在五个评估事件上的贪心动作相同，未建立 RL 增益。3 道新 FutureX 题覆盖数值／单选／排名，各运行三条件，共 9 个格式有效的封存响应，无空答；[预测文件](../runs/research/adaptive-layer-20261112-v1/futurex_predictions.sealed.json)不是官方投稿或成绩，accuracy=null、prospective_eligible=false。controller 在票房题选择核验而漏读新片排期，属于新增信息利用缺口，因此未将训练检查点提升为主策略。

全 run 使用 14 个物理 API 槽、9 次缓存复用，已知 17,031 tokens，无缺失 usage；人民币费用未知。166 项 Python 测试通过，独立新进程重载复现控制器动作及 reader 输入，无新增 API 或标签访问。训练中的 1 条非法输出按预设最差奖励保留，不修复、不重试；样本及检索范围小，不声称完整 B3–B5、JS、前瞻能力或盈利。

[独立审计](../runs/research/adaptive-layer-20261112-v1/closed_loop_audit.json)另行重放全部 BC／RL 更新并核对梯度及参数哈希。三个条件均已导出 FutureX `id/prediction` [开发 JSONL](../outputs/research/adaptive-layer-20261112-v1/manifest.json)，共 9 条通过现有 `src/submission.mjs::validatePrediction` 的原题输出约束检查；仅为 80 题中的 3 题子集，不是可直接提交的整轮文件，未验证答案正确性或排名语义。

执行入口如下；复现实跑必须复制配置并修改为新 output_dir，共享 24 槽贯穿训练和验证，不能覆盖已封存运行。当前 FutureX 题过期后须重新选题并准备证据，不能重命名旧题冒充新预测。

```powershell
& .\.venv\Scripts\python.exe -m research_worker.adaptive_experiment --config experiments\adaptive-layer.json
& .\.venv\Scripts\python.exe -m research_worker.adaptive_experiment --config experiments\adaptive-layer.json --verify-checkpoint
```

以下保留为此前训练与推理记录，不作为 v0.5 的默认策略。

2026-11-12 重训纠偏见[独立记录](RETRAINING_20261112.zh-CN.md)。旧合成 checkpoint 不作为真实预测能力证据；新建 Qwen3-1.7B 三题型流程 SFT 已完成，但 6 条开发生成仅 3 条完整执行基线，未通过采用门槛。官方 Dojo train 已固定版本下载，标签及事后市场字段隔离；补六份历史官方财报后，完成 4 训练／2 开发家族的 16 次监督 Brier 更新。开发 Brier 从约 0.000008317 变差到 0.002879088，训练后仍全部回答 Yes，未采用该 adapter。它与自主研究 actor RL 分开记录，不把本机更新、非空回答或小样本分数当作 FutureX 提升。129 项 Python 测试和两个新检查点的独立重载通过，运行实测及边界以独立记录为准。

2026-11-12 FutureX 真题推理试跑：已从官方最新固定 commit `034ee9b1c0aa904d5497d25ccd07ff49057711a9` 取原序每种支持题型的首个尚未到 `end_time` 的问题，运行单选／排名／数值共 3 题。任务原字节哈希与官方 Parquet 来源一致；本地已保存的 RL actor 以零样本方式选择并读取准备好的真实资料，再交给 DeepSeek Flash reader 作答。原始本地 actor 报告、选读记录、精确公开请求及完整脱敏响应均保留于[本轮目录汇总](../runs/research/futurex-smoke-20261112-v1/summary.json)，具体问题与限制见[审计](../runs/research/futurex-smoke-20261112-v1/audit.json)。

| 真题 | 模型输出 | 当前状态 |
| --- | --- | --- |
| 巴西 2026 年 10 月 IPCA 月度变化区间 | C，即 0.30%–0.39%；模型向量中 P(C)=0.34 | 实质预测，GT 待确认；未验证前瞻资格 |
| 2026/11/16 ATP 单打排名第 2–4 名 | 空字符串 | 明确弃答 |
| 2026/11/13 沿海散货指数的成品油货种指数 | 空字符串 | 明确弃答，未产出点预测 |

这轮共 3 次 API POST，输入 3,654、输出 95、总计 3,749 tokens，约 29.3 秒；三个响应格式合法，但只有 1 个实质预测，不能称为 3 个有效或正确预测。证据由助手先准备 7 条来源摘要／改写，其中 6 条对应原始 HTTP 捕获，1 条仅有原始机构网页的搜索摘要；本地 actor 实际读取每题 1–2 条缓存资料，不声称已实现自主开放网页搜索。actor 仍有真实错误：数值题报告凭空提到 2026/12/11，而原题目标是 11/13，原文未修复且仅作为未验证模型分析传入 reader。ATP 的完整官方排名页抓取失败，保留资料缺口。

本轮没有读取 GT、计算正确率、更新参数或投稿；actor adapter 前后哈希一致。虽然三个请求与返回均早于题面 `end_time`，未穷尽验证首次公开确定结果的时点，因此统一保留 `outcome_unknown_verified=false`／`prospective_eligible=false`；官方投稿截止已经过去。这是合成训练 checkpoint 向真题的迁移推理 pilot，不是 FutureX 参数训练、官方成绩或能力提升证据。90 项 Python 边界／审计测试通过。

配置为 [futurex-smoke.json](../experiments/futurex-smoke.json)。以下复现命令会产生至多 3 次 API 请求，必须使用新的运行目录；无自动重试，费用未知，不更新检查点：

```powershell
& .\.venv\Scripts\python.exe -m research_worker.futurex_smoke --config experiments\futurex-smoke.json --run runs\research\NEW_FUTUREX_RUN
```

2026-11-12 执行更新：已跑通 **actor 选动作与生成文本 → 自主工具读取 → 报告校验 → API 二元概率 → 负 Brier／同状态 leave-one-out 优势 → LoRA 策略梯度更新 → 独立检查点重载**。本次为两个合成训练家族、每组 4 条轨迹的工程 smoke；配置见 [rl-smoke.json](../experiments/rl-smoke.json)，[运行汇总](../runs/research/api-rl-smoke-20261112-v1/summary.json)、[封存／奖励／费用审计](../runs/research/api-rl-smoke-20261112-v1/closed_loop_audit.json)和[独立重载](../runs/research/api-rl-smoke-20261112-v1/checkpoint_reload.json)均已保存。

本轮先做 16 步接口 SFT，再实际完成 2 次非零结果奖励策略梯度更新，两次更新均有独立 adapter 前后哈希与非零梯度证据。8 条自主轨迹中 6 条完整有效；2 条分别因 JSON 多余内容、反证符号错误而失败，原始输出完整保留，使用事前规定的初始概率回退参与同组评分，未按输赢剔除。实际 5 次 API POST、1 次缓存复用，完整用量为输入 1,769、输出 50、总计 1,819 tokens；全 run 上限为 8 个持久化调用槽，失败不释放／不自动重试。主进程约 77.0 秒，新增货币费用未知。71 项 Python 测试通过。

这是一项独立的工具辅助策略协议：实际执行动作来自单 token 动作码的有效集合 masked softmax（温度 2），正文来自温度 1 的全词表采样，两部分实际 logprob 均回传梯度；工具／reader 文本不作为 actor token。确定性工具根据公开已观测事实提供报告骨架与计数，actor 输出不合格时拒绝而不修复，不能称为模型独立报告能力已经解决。reader 同时读取观测事实与报告，不能将分数归因为报告文字的额外价值。标签在每组轨迹与概率封存后，才由训练函数读取当前家族；这是函数／载荷边界，不是进程权限隔离。该实验不是完整 B3/B4/B5、PPO／GRPO 复现，也没有真实事件预测提升或盈利证据；尚未训练 JS 项。

复现该闭环需显式 reader 本地配置和新运行目录；执行会产生至多 8 次付费 API 请求，`--run` 已存在时拒绝覆盖：

```powershell
& .\.venv\Scripts\python.exe -m research_worker.rl_smoke --config experiments\rl-smoke.json --run runs\research\NEW_API_RL_RUN
& .\.venv\Scripts\python.exe -m research_worker.verify_rl_checkpoint --run runs\research\NEW_API_RL_RUN
```

以下为此前 v0.4 阶段说明；当前实施依据为页首链接的两份 v0.5 主文件及适配层设计：

- [研究计划](RESEARCH_PLAN.zh-CN.md)：方法形式化、配对状态、结果奖励与 JS 约束、最新近邻、B0–B7 对照、E1a–E1d 证据／通信／报告诊断、E0–E6 实验和统计判定。
- [工程规划](ENGINEERING_PLAN.zh-CN.md)：多步研究执行层、训练引擎、实际动作分布与变换接口、开源组件复用、数据隔离、纸面交易和验收排期。
- [2026-11-12 开源核查](sources/opensource-20261112/)：预测项目、评测环境与训练框架的三份固定版本来源清单。只读源码核验不等于本机运行或论文复现；代码、数据和权重许可分别记录。

以下文件保留为历史参考，尚未按 v0.4 全面改写；与当前主文件冲突时，以两份 v0.4 计划为准：

- [工程接口与状态契约](ENGINEERING_CONTRACTS.zh-CN.md)及[实施任务单](IMPLEMENTATION_BACKLOG.zh-CN.md)。
- [ICLR 2027 投稿补充调研](ICLR2027_ENGINEERING_REVIEW_20261110.zh-CN.md)：所列投稿的历史身份与阅读范围，不等于已录用。
- [方法与前沿论文调研](LITERATURE_REVIEW_20261110.zh-CN.md)：历史文献入口；最新训练近邻见研究计划第二节。
- [项目基础审计](LOCAL_EVIDENCE_AUDIT_20261110.zh-CN.md)：历史工程测量与缺口，不能代替新增模块验收。

v0.4 保留训练主线，先修复 pilot 的报告与数值错误并补自主工具闭环，再比较普通结果 RL、配对状态数据与 JS 的独立贡献。多 agent、共享结论和记忆先作等预算诊断，不默认并入主方法。推荐审查 AlphaBet／Dojo／FABench 的环境接口和 verl 的同步训练路径；尚未安装或接入它们。ICML 官方日期页已列 2027/01/14 AoE 摘要和 01/22 AoE 全文截止，01/15 仍为内部完整稿目标。

2026-11-12 已完成第一轮本机 LoRA SFT 可行性 pilot。使用本机缓存的 Qwen3-0.6B、BF16 和 RTX 5060 Ti 16GB；未下载模型、未调用付费预测 API、未租用云 GPU。该 pilot 只覆盖合成环境中的读取、条件信息处理、停止和结构化报告，尚未接入真实搜索、真实事件 reader、结果奖励 RL 或 JS 损失，不构成完整 B2、H1/H2 或真实预测效果证据。

已生成 128 个训练家族的 2,096 个教师状态例，以及独立 32 个开发家族的 512 个状态例。它们是明确标记的合成期望信息价值 oracle 示范，不是自然研究轨迹；家族先划分再生成状态与视图，公开状态、隐藏工具材料、教师和结果标签分别保存。训练按家族等权轮流采样，共 64 次优化器更新、256 个 microbatch，未声称遍历了全部 2,096 例。只监督 actor completion 与 EOS，提示、工具返回和 padding 的 loss 被屏蔽。

主运行见 [summary.json](../runs/research/synthetic-sft-pilot-20261112-v1/summary.json)，检查点见 [adapter 配置](../runs/research/synthetic-sft-pilot-20261112-v1/adapter-final/adapter_config.json)，训练曲线见 [metrics.jsonl](../runs/research/synthetic-sft-pilot-20261112-v1/metrics.jsonl)。开发集固定 32 例的平均 teacher-forced NLL 从 2.28665 降至 0.10164；来自 6 个家族的 8 条生成探针中，训练后严格 JSON 和动作 ID 可执行性均为 8/8，教师动作一致为 7/8。训练前输出带代码围栏；仅移除完整围栏后，训练前 JSON 与动作 ID 可执行性已经为 8/8，教师动作一致为 4/8，不能把格式改善当作全部决策改善。

[确定性生成审计](../runs/research/synthetic-sft-pilot-20261112-v1/generation_audit.json)发现：训练后 4 个 READ 的 query 均指向对应材料，4 份 STOP 报告结构均完整，但内容、正反证与数值依据完整正确的报告仅 1/4；固定模板中可核对的 4 条 Brier 增益／净值陈述均不正确。8 条输出中动作、query、报告及已查数值一起通过的仅 1/8。两阶段均未触及 256 token 输出上限。这些探针是教师历史状态上的单步生成，不是自主研究轨迹，也不代表真实预测正确率。该轮独立 SFT 未直接启动 RL／JS；后续另注册的工具辅助 API-RL smoke 及其限制见本页执行更新，原始报告能力问题未冒称解决。

训练本体约 51.3 秒，含加载、评估和保存的主进程约 116.3 秒；训练 microbatch 合计处理 181,523 tokens，其中监督目标 28,555 tokens，每个训练家族恰好采样 2 例。CUDA 峰值 allocated 为 6,218,745,856 bytes、reserved 为 8,338,276,352 bytes。LoRA 的 1,146,880 个参数有非零有限梯度，训练前后 adapter 摘要不同；冻结底座采用 requires_grad 检查及每张量 16 值抽查。[独立新进程重载](../runs/research/synthetic-sft-pilot-20261112-v1/checkpoint_reload.json)从 base 与保存的 adapter/tokenizer 重建模型，参数摘要一致，并逐字复现一条 82 token 输出。保存 optimizer、随机状态与采样游标，但精确恢复执行尚未实现。电费未估算，不能称运行总成本为零。

独立执行入口如下。数据和运行目录必须新建，已有文件不会被覆盖；下面是复现命令，默认不自动续训旧目录：

```powershell
& .\.venv\Scripts\python.exe -m research_worker.prepare --config experiments\synthetic-data-pilot.json --out data\research\NEW_DATASET
& .\.venv\Scripts\python.exe -m research_worker.train --config experiments\synthetic-sft-pilot.json --run runs\research\NEW_RUN --smoke
& .\.venv\Scripts\python.exe -m research_worker.train --config experiments\synthetic-sft-pilot.json --run runs\research\NEW_FULL_RUN
& .\.venv\Scripts\python.exe -m research_worker.audit_generations --data data\research\synthetic-pilot-20261112-v1 --run runs\research\NEW_FULL_RUN
& .\.venv\Scripts\python.exe -m research_worker.verify_checkpoint --data data\research\synthetic-pilot-20261112-v1 --run runs\research\NEW_FULL_RUN
& .\.venv\Scripts\python.exe -m unittest discover -s tests -p 'test_research_*.py' -v
```

训练配置的 `data_dir` 显式指向已冻结的 v1 数据；如使用 `NEW_DATASET`，须另存一份配置并更新该字段，同时修改两个审计命令的数据路径。本机 `.venv` 继承既有系统 torch/transformers，另装 peft 0.21.2、accelerate 1.15.0；精确环境、代码、数据、底座哈希在运行的 `frozen.json` 中。38 项新增 Python 边界／审计／API 测试与原有 43 项 Node 测试通过，不替代模型语义验收。完整规划中的其余模块继续保持待建身份。

2026-11-12 另接入用户提供的专属 OpenAI 兼容端点。只读目录请求返回 HTTP 200、108 个模型 ID，不能据目录推断全部可调用；沿用项目当前 DeepSeek Flash 的一次短探针实际返回 `OK`，输入 9、输出 2、总计 11 tokens，见[连通记录](../outputs/research/api-reader-probe-20261112-v1/reader-call.json)。该次连通探针未启动批量轨迹生成；后续本页执行更新中的 API-RL smoke 另记 5 次调用与 1,819 tokens，两者不混算。已完成的原始本机 SFT 运行保持原身份，未补写成 API 辅助训练。

基础连接器 `research_worker.api_reader.call_reader(messages, config, outdir)` 返回文本、usage 和 finish_reason；后续 `probability_reader.read_probability` 增加严格二元概率、停止原因校验、固定温度 0、run 级 8 槽账本与同输入缓存。密钥采用 Windows CurrentUser DPAPI 加密文件，本地配置只存文件路径，并与 `.secrets/` 一同排除版本管理。连接器只允许 HTTPS，不跟随重定向、不自动重试；发送意图先落盘，结果未知仍占用额度。基础层 `max_calls=1` 是**每个输出目录**的上限，上层 smoke 另有**跨所有调用子目录的 run 总上限 8**；都不是人民币上限。公开配置结构见 [reader-api.example.json](../experiments/reader-api.example.json)，真实配置另存 ignored 的 `reader-api.local.json`。
