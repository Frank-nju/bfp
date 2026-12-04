# ICLR 2027 相关投稿与工程设计对照

核验日期：2026 年 11 月 10 日。所有列入表格的论文在本次官方元数据快照中均为 **ICLR 2027 Conference Submission，审稿中**；不代表已接收。表中不推断匿名作者身份，不使用预测接收概率或第三方评分作为方法证据。

## 一 检索范围与阅读深度

从用户提供的 [ICLR 2027 active submissions](https://openreview.net/group?id=ICLR.cc/2027/Conference#tab-active-submissions) 出发，使用公开 OpenReview notes/search 接口进行 8 组宽查询和 7 组题名或短语定向查询。每组最多保存首 100 条，逐条核对 content.venueid 等于 ICLR.cc/2027/Conference/Submission 后去重，得到 697 条 active 元数据记录，包含不相关候选。

这不是全会穷举。部分宽查询被截断，API 返回 count 也可能存在搜索窗口上限，不能据此估计全会总投稿量或召回率。初始 8 组查询产生 692 条去重记录，追加题名查询后为 697 条。

原始查询响应、URL、状态、返回数量和 SHA256 保存于 [来源 manifest](sources/iclr2027-20261110/manifest.json)，去重内容见 [候选记录](sources/iclr2027-20261110/candidates.json)。从中选取 16 篇直接或相邻相关投稿，[阅读深度注册表](sources/iclr2027-20261110/selected-papers.json)逐条保留 forum、投稿号、PDF 地址、阅读级别和实现状态。

本次投稿 PDF 访问遇到验证限制，未取得这 16 篇投稿 PDF 的完整正文。其中 7 篇另有可读公开稿，已核读相关方法和限制；其余 9 篇只核读官方摘要。公开稿与匿名投稿版不保证内容一致。以下不采用仅有摘要的论文效果数值，不称已复现任何方法。

## 二 对当前研究路线最直接的近邻

| 投稿 | 已核读内容 | 方法线索与边界 | 工程决定 |
| --- | --- | --- | --- |
| I01 [BRIEF: Belief Revision for Iterative Evidence-based Forecasting](https://openreview.net/forum?id=rGsLpbw7un)，#29546 | 官方摘要 | 显式信念随证据修订，未解决缺口与冲突引导研究，最终再校准。算法细节和完整成本尚未核读 | 独立 BeliefState 与更新规则；列入全文取得后的近邻基线，不能仅用“缺口触发检索”主张创新 |
| I02 [ForeWeave: Learning What to Investigate for Event Forecasting](https://openreview.net/forum?id=ciIE2ZIPwi)，#18752 | 官方摘要 | 历史调查结构指导多视角研究，从选定前缀针对可能影响预测的未解问题继续调查，合成时再核验 | 轨迹前缀、branch_id 和 gap_id 可追踪；共同前缀与分支费用分账；不能把自行改编称忠实复现 |
| I03 [Repetition or Corroboration? Evidence Selection for Retrieval-Augmented Generation](https://openreview.net/forum?id=abw1AA4w6X)，#25642 | 官方摘要 | BasisDPP-RAG 区分 query-conditioned claim 与 evidence basis，惩罚同依据重复而保留不同依据的佐证；对象是 RAG | schema 区分来源、事实与依据；不同 URL 不等于不同依据。先实现可核查标签，DPP 暂列可选 |
| I04 [Spend Less, Reason Better: Budget-Annealed Tree Search for LLM Agents that Spend Only on New Evidence](https://openreview.net/forum?id=Pp1b46JxYt)，#26972 | 官方摘要；另读[相关公开稿方法和限制](https://arxiv.org/html/2603.12634) | BAVT 结合预算退火、树状态与证据缓存。投稿摘要说明同父精确重复合并、其他缓存命中在新分支重新评分；公开稿题名不同 | cache-hit 与 origin_request_id 分开，critic 请求照常收费；首期不用树搜索，保留后期完整系统适配 |
| I05 [Certifying the Information Value of Adaptive Tool Use](https://openreview.net/forum?id=JUWtWs4Tgb)，#57996 | 官方摘要 | 区分自适应获取信息与顺序处理或额外计算；证书依赖有限先验、效用及响应通道假设 | 区分预定查询与自适应查询协议；在小型合成环境设置有价值与无价值对照，不把未知网页通道称满足证书 |

I01 与 I02 直接覆盖“证据缺口或冲突驱动继续调查”；I03 覆盖对重复和佐证的区别；I04 覆盖预算与证据复用。当前项目的研究价值需落在具体差异、完整成本及前瞻结果，不能由这些概念的组合直接推出。

## 三 预算判断与外部执行

| 投稿 | 已核读内容 | 方法线索与边界 | 工程决定 |
| --- | --- | --- | --- |
| I06 [Rewards for budget-aware multi-turn agents that dynamically adapt to arbitrary test-time constraints](https://openreview.net/forum?id=5rbD6r70Pf)，#9261 | 官方摘要；另读[公开稿方法与限制](https://arxiv.org/html/2610.28409) | 通过预算条件奖励训练多轮策略；公开稿仍说明自然合规不完美，严格部署需外部 cutoff | BudgetObservation 提供剩余资源，policy 只能提议；ledger 独立授权，不因模型学会预算而移除上限 |
| I07 [Towards Budget-Aware Agents: Do Agents Know What They Will Spend?](https://openreview.net/forum?id=uos3n98Qkk)，#50710 | 官方摘要；另读[BAGEN 公开稿](https://arxiv.org/html/2606.00198) | 按轨迹前缀估计剩余成本区间及可完成性。公开稿用离线 replay 避免在线估计成本混杂，预算估计和任务成功并非同一能力 | 先只离线评估 estimator；在线启用时独立收费。区间与自报可行性不是硬费用保证 |

对 BFP 而言，策略判断、资源估计和付费授权必须分为三个接口。每次最终输出也消耗资源，追加检索前应预留概率最终化额度。缓存节约的工具请求与重新解释证据的 token 不能相互抵消。

## 四 评测 证据用途与校准

| 投稿 | 已核读内容 | 方法线索与边界 | 工程决定 |
| --- | --- | --- | --- |
| I08 [DeFuture: Decoupling LLM Forecasting with Hindsight Evidence](https://openreview.net/forum?id=QApODvLh3r)，#44190 | 官方摘要 | 将获取、解释、预测拆开；selector 读取已结算答案后从 answer-blind pool 中挑 golden evidence | golden 选择已使用结果。证据包和下游摘要、嵌入、特征继承 hindsight_diagnostic 标记，只能用于结算后诊断 |
| I09 [FIELD: A Prospective Cross-Sport Benchmark for Language-Model Forecasting and Information Use](https://openreview.net/forum?id=6QqgpxqirR)，#28837 | 官方摘要 | 事前冻结预测与可观察工作流，比较事件早期和临近时点；工作流指标不能可靠替代其设置中的预测质量 | 工作流审计与结果评分独立；同一事件多时点共享 family，不增加独立样本数 |
| I10 [Aligning LLMs with Human Uncertainty: A Beta-Bernoulli Calibrator for LLM Forecasting](https://openreview.net/forum?id=oDN6CBEUYU)，#25850 | 官方摘要；另读[同名公开稿 v1 方法与限制](https://arxiv.org/html/2605.27668v1) | BBC 使用二元结果和人类概率信息监督概率与不确定性；依赖额外数据，公开稿尚未整合动态证据更新 | event_probability 与 estimator 输出的不确定性分开。人类预测、市场历史和训练时间边界属于数据来源条件，不免费附加给单个策略 |
| I11 [Forecasting as a Verifiable Task: What RL and Test-Time Compute Can (and Cannot) Buy](https://openreview.net/forum?id=hETa2TB1RH)，#36452 | 官方摘要 | 分析分布预测的 CRPS 成对奖励、GRPO 变换和 self-backtest verifier；对象主要是时间序列预测 | raw proper score、训练 reward、优势变换和自评反馈分字段；其 TTC 结论不能直接外推到 BFP 的事件检索 |

最优先的验收增补是 I08 带来的信息泄漏路径：正文发表于截止前，也可能因为“按已知答案选择正文”而被污染。只隔离 labels 文件不足以保护前瞻评测。

## 五 延迟结果与版本冻结

| 投稿 | 已核读内容 | 方法线索与边界 | 工程决定 |
| --- | --- | --- | --- |
| I12 [FutureWorld: A Live Reinforcement Learning Environment for Predictive Agents with Real-World Outcome Rewards](https://openreview.net/forum?id=daA3rlGEni)，#16111 | 官方摘要；另读[同题名公开稿 v4](https://arxiv.org/html/2604.26733v4) | 保存预测轨迹，等现实结果后补奖励再更新；公开稿与当前投稿内容未作逐字对齐 | 独立结算流水线，pending 保留并按规则重查，结果修订不覆盖预测。首期不启动训练 |
| I13 [Live Skill Evolution for Forecasting Agents with Delayed Outcome Feedback](https://openreview.net/forum?id=8MIM9QGcap)，#31872 | 官方摘要 | Future-SE 固定底模和 harness，结果揭晓后修订自然语言技能库，区分判断与信息获取技能 | manifest 预留 skill_library_hash、revision_id 和 effective_from；确认性测试期间冻结技能 |
| I14 [Belief-State Management Meets Rubric Rewards for Agentic Forecasting](https://openreview.net/forum?id=9YorHvP4ZD)，#31913 | 官方摘要 | fold 工具压缩信念状态，结合 outcome-blind 的过程 rubric 和后训练 | 原轨迹与折叠状态分别保存，fold/critic 成本独立；不把过程评分等同真实预测收益，不先实现 PPO/GRPO |
| I15 [AlphaBet: Reinforcement Learning for LLM Event Forecasting Agents](https://openreview.net/forum?id=FVJBqG73i0)，#531 | 官方摘要；另读[公开稿 v1 方法](https://arxiv.org/html/2610.22684v1) | 跨日期训练信息获取与概率报告，分析组内归一化对适当评分目标的影响 | 保存 evidence_bundle_hash 与 predictor_version，未来可交换模块比较；首期只预留训练数据出口 |
| I16 [Forecast-Dojo: Replayable Environments for Benchmarking and Training LLM Forecasting Agents](https://openreview.net/forum?id=vY4as1Cj3b)，#709 | 官方摘要；另读[公开稿 v2 方法](https://arxiv.org/html/2609.28876v2) | 按日期限制 search 与文章读取，显式信念笔记，回放和训练 | search/read 分接口；结果不进上下文，回放与前瞻用途分开；记忆条目数量不当作证据价值 |

## 六 转成实施任务

首期直接采用的是接口边界而非尚未核读的算法细节：BeliefState、独立检索器、时间感知缓存、分支引用、污染标记、延迟结算和预算账本。BRIEF、ForeWeave、BasisDPP-RAG 及证书工作的忠实复现，保留“待取得全文和实现信息”的依赖。

工程优先级为：先完成公开输入与结果隔离，再做不可变账本和概率评分，随后接正文证据与简单预算基线，最后才尝试复杂编排或训练。具体目录、命令和验收见 [工程规划](ENGINEERING_PLAN.zh-CN.md) 及 [实施任务单](IMPLEMENTATION_BACKLOG.zh-CN.md)。
