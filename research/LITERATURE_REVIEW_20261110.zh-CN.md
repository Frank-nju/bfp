# 预测智能方法与前沿论文调研

调研截止：2026 年 11 月 10 日。面向 BFP 的真实事件预测研究，共整理 22 篇核心与相邻论文。结论依据论文原文、正式论文集及作者官方项目；论文中的效果是作者报告，本项目未独立复现。

后续补充：[ICLR 2027 相关投稿与工程对照](ICLR2027_ENGINEERING_REVIEW_20261110.zh-CN.md)，另列 16 篇已核实在审身份的近邻及阅读深度。与本表有交集，不将两个条目数简单相加当作文献总数。

## 调研结论

适合 BFP 的起点是免训练的检索预测器及其预算决策。现有前沿已经覆盖逐条证据解释、来源依赖处理、校准、纵向信念更新和强化学习检索；“RAG 加多智能体加校准”不足以形成新研究贡献。

值得先检验的具体问题是：在同一预测器和相同完整预算下，独立证据增量、来源匹配及冲突信号，能否比概率熵或已有可靠性策略更好地决定哪些题需要继续搜索。该问题也有直接相近工作，宜以严格对照和未揭晓事件的前瞻结果确立价值，不能先写“首次提出”。

本次检索围绕 forecasting agents、live forecasting、probabilistic calibration、evidence aggregation、test-time compute、temporal leakage 及相关论文的前后向引用展开，是面向当前决策的定向调研，不是穷尽式系统综述。

## 方法地图

| 方法类别 | 核心做法 | 优势与主要失败方式 | 对 BFP 的取舍 |
| --- | --- | --- | --- |
| 裸模型与结构化直答 | 直接输出答案或完整概率 | 成本低；时效、基率与概率表达可能不足 | 保留原裸模型，另建可评分概率基线 |
| 检索增强预测 | 查询、阅读、摘要、预测 | 可获得最新信息；会受过期、伪造、转载及对象错配影响 | 首阶段必要基线，先验证证据接口 |
| 结构化信念与似然聚合 | 把先验、证据和概率更新显式分开 | 可审计；模型给出的似然未必可靠，证据依赖也不易确定 | 复用已有设计，避免宣称精确贝叶斯后验 |
| 聚合与校准 | 多预测线性或 logit 聚合、概率收缩、校准器 | 可能降噪；相关错误和过拟合会抵消收益 | 先与简单收缩比较，不默认多 agent 更好 |
| 自适应检索与停止 | 根据不确定性、证据覆盖、可靠性或成本继续/停止 | 可能节省成本；路由自身也收费，信心不是正确率 | 本计划主比较；包含现有自适应基线 |
| 纵向更新 | 事件结束前多次研究、维护信念状态 | 适合动态信息；更多日期不等于更多独立样本 | 首阶段仅作扩展，事件家族聚类 |
| 预测专用训练 | SFT、以适当评分为奖励的 RL | 可改善专门行为；依赖干净数据、计算与稳健评测 | 免训练证据成立后再决策 |
| 统计或时间序列混合 | 数值模型提供基线，LLM 处理文本与规则 | 对可重复数值过程有价值；不同任务难直接统一 | 经济数据子任务可另设专业基线，暂不扩展成主线 |

## 优先阅读的近邻工作

| 编号与论文 | 已核实版本或状态 | 方法与作者证据 | 与本计划的边界 |
| --- | --- | --- | --- |
| R01 [Approaching Human-Level Forecasting with Language Models](https://proceedings.neurips.cc/paper_files/paper/2024/file/5a5acfd0876c940d81619c1dc60e7748-Paper-Conference.pdf) | Halawi 等，NeurIPS 2024；arXiv:2402.18563 | 自动检索、推理和聚合，结合训练；在其测试设置中接近竞争性人类群体预测 | 经典强架构，不能外推为全面超过超级预测者 |
| R02 [ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ea74e45a229dac70b5b63b28d8934db6-Abstract-Conference.html) | Karger 等，ICLR 2025 | 持续更新未揭晓问题，并比较模型、公众和专家预测 | 最终能力主张需要前瞻数据；早期论文结果不代表当前排行榜 |
| R03 [FutureX: An Advanced Live Benchmark for LLM Agents in Future Prediction](https://arxiv.org/html/2508.11987v3) | Zeng 等，2025 年；本次参考 v3 | 动态真实事件、多领域多级任务与工具型代理评测，分析时间有效性和假网页风险 | BFP 直接应用场景；官方任务评分与概率评分分开 |
| R04 [Agentic Forecasting with Structured Linguistic Beliefs](https://arxiv.org/html/2604.18576v5) | Kevin Murphy，2026 年；v5 为 9 月 27 日；较早 v3 另有 ICML Forecasting Workshop 记录 | BLF 维护概率及结构化证据摘要，迭代研究和校准；主要为历史二分类预测 | 结构化信念已有先例；Bayesian-inspired 更新不等于精确贝叶斯推断 |
| R05 [LEAP: Likelihood Elicitation and Aggregation for LLM-based Probabilistic Forecasting](https://arxiv.org/html/2609.01337v1) | Chen 等，2026 年 9 月 1 日 v1 | 逐条解释证据似然，显式先验与确定性聚合；包含共同来源聚类和移除证据的贡献分析 | 证据贡献和去重不能再作为独创；重点在固定证据后的预测，不等于本项目已获得正确似然 |
| R06 [Forecast-Dojo: Replayable Environments for Benchmarking and Training LLM Forecasting Agents](https://arxiv.org/html/2609.28876v2) | Ye 等，2026 年 9 月首稿；v2 为 10 月 26 日 | 以事件和日期组织检索、记忆、回放和训练；记忆降低研究成本，但质量收益不稳定 | 新证据记录和改善的关系属观察性关联；可补充受控证据实验 |
| R07 [AlphaBet: Reinforcement Learning for LLM Event Forecasting Agents](https://arxiv.org/html/2610.22684v1) | Ye 等，2026 年 10 月 15 日 v1 | 跨日期联合训练搜索、推理和概率报告；拆分信息获取与概率报告差距，分析 GRPO 归一化 | 联合学习及两阶段误差分解已有先例；初期不投入 RL |
| R08 [Benchmarking Forecasting Agents on Yesterday’s Tomorrows](https://arxiv.org/html/2610.40940v1) | Wang 等，2026 年 10 月 29 日 v1；基准名 FABench | 离线档案加经时间审查的在线搜索，分析官方声明、非正式消息和对象错配等失败 | 日期过滤与历史网页环境已有直接工作；不能解决模型自身已知结果的问题 |
| R09 [Allocation, Not Volume: Test-Time Compute for Agentic Forecasting](https://openreview.net/forum?id=VF3SHjyHB5) | Aboutorabi 等；ICML 2026 Forecasting Workshop 官方日程收录 | 预算与编排的直接近邻，必须取得方法全文后确定复现方案 | 本次全文打开遇到验证限制；不据搜索摘要引用具体提升或成本数字。[官方日程](https://forecasting-workshop.github.io/) |
| R10 [When Should Forecasting Agents Reason? Behavioral Stress Tests for Reliability Routing](https://arxiv.org/abs/2609.28475) | Yufeng Wang，2026 年预印本 | ReliabilityRoute 根据历史覆盖、先验可用性、证据强度、分歧和跨度选择行为；比较历史与搜索等基线 | 与可靠性路由直接重叠，不能把“按证据可靠性分配计算”写成未被研究。页面提交日期与编号月份不一致，本稿仅使用年份 |
| R11 [What Ensemble Brier Scores Hide: Evidence Routing at a Fixed Article-Exposure Budget in LLM Prediction-Market Forecasting](https://aclanthology.org/2026.finnlp-1.30/) | Aluguvelly，FinNLP 2026，10 月正式论文集 | 在固定文章暴露预算下改变 ensemble 的证据分配；分散度增加，但净分数收益并非所有模型都成立 | 预测多样性不保证准确或校准收益；这是成员间分配，与本计划题目间继续检索不同 |

优先顺序为 R09、R10、R05、R06，随后 R08、R07。前四篇决定方案是否有实质差异；R01 至 R03 用于搭建基线和评测背景。

## 训练 回放与评估的补充论文

| 编号与论文 | 日期或状态 | 主要用途 | 使用限制 |
| --- | --- | --- | --- |
| R12 [Bench to the Future: A Pastcasting Benchmark for Forecasting Agents](https://arxiv.org/abs/2506.21558) | 2025 年预印本 | 用冻结的大规模相关网页语料支持可重复回放 | 过去问题与当时检索环境的还原，不自动证明模型参数无污染 |
| R13 [Pitfalls in Evaluating Language Model Forecasters](https://arxiv.org/abs/2506.00723) | 2025 年预印本 | 评估泄漏、截止时间和人类概率借用等风险 | 方法论依据，不能当作某个具体新方法的效果证据 |
| R14 [Scaling Open-Ended Reasoning to Predict the Future](https://arxiv.org/html/2512.25070v2) | Chandak 等，2025 年 12 月 31 日首稿；v2 为 2026 年 1 月 5 日 | OpenForesight 数据与 OpenForecaster；离线新闻、专门训练及预测奖励 | 历史 held-out 测试与实时预测区分；训练成本是该论文配置，不能直接作 BFP 报价 |
| R15 [FutureX-Pro: Extending Future Prediction to High-Value Vertical Domains](https://arxiv.org/abs/2601.12259) | 2026 年 1 月 18 日预印本 | 金融、零售、公共卫生与自然灾害等垂直场景 | 用于定义应用问题，不据此声称达到产业部署要求 |
| R16 [Evaluating Strategic Reasoning in Forecasting Agents](https://arxiv.org/html/2604.26106v1) | Liptay 等，2026 年 4 月 28 日预印本 | 冻结研究环境与研究轨迹，区分信息收集和判断能力 | 错误分类与 reasoning 分析已有先例；语言解释不是可靠的因果归因 |
| R17 [FutureSim: Replaying World Events to Evaluate Adaptive Agents](https://arxiv.org/abs/2605.15188) | Goel 等，2026 年 5 月预印本 | 按时间回放事件、新闻与结果，研究搜索、适应和预算 | “持续更新与记忆”已有工作，研究不同日期时按事件聚类 |
| R18 [Do Your Own Research: Learning to Forecast by Learning to Search](https://arxiv.org/abs/2610.01955) | Afifi 等，2026 年 10 月 1 日；arXiv 页面自述获 NeurIPS 2026 FMTS Workshop 接收 | 把研究行动放入训练循环，以 Brier 奖励训练搜索行为 | 接收状态按作者页面记录；不将 workshop 写为主会论文，不直接采用作者提升作项目目标 |
| R19 [Simulated Ignorance Fails: A Systematic Study of LLM Behaviors on Forecasting Problems Before Model Knowledge Cutoff](https://ijcai.org/proceedings/2026/650) | Li 等，IJCAI 2026 正式论文 | 检验提示模型忽略已知未来是否可行，发现其不能可靠模拟未知 | 支持前瞻优先；不能仅因某个推理轨迹无未来字样就判定未泄漏 |
| R20 [What LLM Forecasters Know but Don’t Say: Probing Internal Representations for Calibration and Faithfulness](https://arxiv.org/abs/2607.08046) | Sarfati 等，2026 年 7 月预印本 | 表征探针、证据扰动与计算分配，研究校准和解释忠实性 | 需要开放模型内部状态；当前 API 工具不具备此条件，不列入首阶段实施 |

## 可迁移的相邻方法

| 编号与论文 | 日期或状态 | 可借鉴点 | 迁移到预测的风险 |
| --- | --- | --- | --- |
| R21 [Inference-Time Budget Control for LLM Search Agents](https://arxiv.org/abs/2605.05701) | 2026 年 5 月预印本 | 在 token 与工具预算下，用价值代理选择检索、分解和提交 | 多跳问答的答案可查证；未来事件存在不可消除不确定性，不能直接沿用成功定义 |
| R22 [HALT: Verification-Aware Stopping for Retrieval-Augmented Search Agents](https://arxiv.org/abs/2608.02009) | 2026 年预印本，本次参考页面版本信息 | 根据证据对必要事实的覆盖决定停止，作为置信度之外的便宜基线 | 已覆盖事实不等于可确定未来；需先定义预测所需事实与未知部分 |

## 对研究设计的直接要求

1. **预测器和预算策略分开。** 先固定输出概率、校准和聚合方式，再比较路由，避免把证据接口、提示词与计算量的共同改变误归因于单一机制。
2. **回放和前瞻分开。** 日期受限搜索不能清除参数记忆；历史固定轨迹只能检验沿轨迹停止，不能证明改变查询后的端到端收益。
3. **共同来源与独立证据分开。** 去重依赖事件语义和转载关系，仅按 URL 数计数不够。人工标签用于开发或核验，若在线运行必须付出审核成本。
4. **分歧和收益分开。** ensemble 分散、概率更极端、引用更多、解释更长，都不能代替结算后的适当评分。
5. **预算覆盖全部环节。** 路由探测、时间过滤、语义审核、失败和修复都计入；相同调用次数不一定相同费用。
6. **最接近方法不能缺席。** R09、R10 和 R22 等应决定最终基线。若因访问或实现限制未比较，保留局限，不以弱基线得出广泛优越性。

## 初始阅读与复现任务

先补齐 R09 的全文方法及公开实现，并与 R10 的状态特征和动作规则逐项对照。随后用同一证据包复现一个简单概率预测器，比较未经校准、简单收缩与 R05 风格聚合；选择后冻结，避免在路由实验中继续调预测器。

再利用现有历史搜索记录检查正文、时间、实体和支持关系，决定是否具备生成证据状态的条件。最后才开展有限付费 pilot，估计配对方差与完整成本，并冻结新的前瞻实验。详细假设、门槛和样本量方案见 [研究计划](RESEARCH_PLAN.zh-CN.md)。
