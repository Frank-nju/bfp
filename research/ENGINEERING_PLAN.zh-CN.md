# BFP 条件信息状态下的预测 Agent 训练工程规划

工程设计 v0.6 · 2026 年 11 月 13 日

**Cordis 正式作为 BFP 新运行的服务组合与生命周期底层。**当前固定上游 `cordis@4.0.0-rc.13`，已挂载 `bfpPython`、`bfpEvents`、`bfpReader`、`bfpResearch` 四个真实服务；Python 中的控制器、Environment 和既有冻结 reader 预算网关继续承担领域计算，通过显式 JSONL 接口接入。这里采用的是上游 Cordis 核心包，不是 DeepSeek Harness 中另行维护的 Cordis fork，也没有将完整 DSH／SuperAgent 应用迁入 BFP。实现及范围见 [runtime 文档](../runtime/cordis/README.md)。

2026-11-13 首个离线接入已验收：合成来源上完成两次 READ→STOP、reader 消息组装、明确提供的 mock 响应严格解析、事件写入和本地封存；此次底层接入已执行的相关测试合计 98 项通过，该数字不表示全面验收。它是 **0 模型 API、0 参数更新、accuracy=null** 的工程测量，结果见 [smoke summary](../runs/cordis/offline-20261113-v1/summary.json)。真实 reader 网关接线、事件重建、执行前持久意图、离线恢复与训练续训尚未完成；不能据此宣称全量迁移、预测增益或恢复已验收。

本文件与[研究计划](RESEARCH_PLAN.zh-CN.md)共同定义 v0.6 主线，新增 C0–C6 作为工程依赖与采用门槛，保留 H1–H4、B0–B7、E0–E6、M0–M5 及 P01–P12 的原意和历史身份。[适配层设计 v0.5](ADAPTIVE_LAYER_DESIGN.zh-CN.md)继续解释 2026-11-12 的有限动作训练协议与封存结果；新版本不覆盖旧 manifest、标签访问记录、检查点或成本。旧[接口契约](ENGINEERING_CONTRACTS.zh-CN.md)、[任务单](IMPLEMENTATION_BACKLOG.zh-CN.md)和综述保留为历史参考，冲突时按运行绑定的版本解释。

研究对象仍为**冻结 DeepSeek＋外部可训练研究策略 Cφ**，有限动作 MLP 是当前最低成本的可审计实现。长期目标包括语义层面的证据选择、可追溯记忆和工具／预算联合优化；这些能力逐项注册、实现和验证，不因选用 MLP 缩小为元数据打分，也不因采用 Cordis 即视为完成。此前 0.6B／1.7B LoRA 未达到采用要求，见[重训记录](RETRAINING_20261112.zh-CN.md)；不接续旧 adapter。旧有界实验授权不自动转成新运行的 24 次额度；新执行须有独立冻结配置和明确可用预算。P01–P12 仍是完整目标，局部接入不代表所有模块、B3–B5、前瞻成绩或盈利已验收。

## 一、目标、现状与首版边界

项目有两个一级目标：在 FutureX 和 Polymarket 建立强预测系统，并完成面向 ICML 2027 的研究投稿。工程交付分别覆盖 FutureX 全题型官方成绩、Polymarket 全事件正确率与概率质量、独立经济账本，以及可复查的训练方法实验。[ICML 官方日期页](https://icml.cc/Conferences/2027/Dates)在 2026-11-12 已列 01/14 AoE 摘要、01/22 AoE 全文截止；01/15 保留为内部完整稿目标，摘要须提前准备。

项目以 **可训练的外部研究策略** 为主线：Cφ 根据公开已有信息与预算，选择研究动作；冻结 DeepSeek 负责语言理解、必要的查询／分析和最终预测，确定性工具处理数值与检查，证据直接送入 reader。先检验固定策略、BC 与普通结果训练，再研究配对状态和有限动作等价约束。训练 reader、联合语言策略或跨日期持续更新列入 E6，不作为本轮前置条件。

原 R1 异构后融合、R2 文本进入数值模型、R3 市场锚定修正保留为系统能力、工具或基线，不再作为三条并列的方法创新。首版可借 R1 提供基准预测及 reader；适用的 R2 数值工具和 R3 市场信号按信息权限接入。市场可见性与信号进入阶段独立注册，不能隐藏在模型名称里。

完整研究的 H1 检验配对信息状态训练相对普通结果 RL 的增益；H2 检验等价约束相对同数据 RL 的额外增益，同时要求保留有效新信息的利用能力；H3a 检验相对经济改善，H3b 检验绝对成本后纸面盈利；H4 检验跨时间、事件家族及未见 reader 的泛化。本轮小预算适配 pilot 先验控制器、reader 与结果反馈接线，不承担上述假设的确认性判定；报告不能用一个总分替代这些范围。

| 状态 | 当前依据 | 本轮处理 |
| --- | --- | --- |
| 已有 | Node.js CLI 下载、检查、单题调用、恢复、任务快照、记录与导出 | 复用入口、传输和部分纯函数，不能当作多步训练环境 |
| 已有历史记录 | 80 题裸模型返回、投稿文件与发送记录 | 保留原实验身份；没有事前概率不能补造，不推算官方成绩 |
| 已有 v0.5 实测 | 769 参数控制器、64 次 BC、2 次非零结果更新；复用开发 Brier 三条件均为 0.2404 | 未观察到 RL 增益，未采用为主策略；3 道 FutureX、9 份格式有效响应无官方成绩，14 次 API／17,031 tokens 留在原运行账本 |
| C0 已验收 | Cordis 四服务、JSONL Python 桥、合成证据选读、mock reader 协议与离线封存；相关测试 98 项 | 0 API、0 参数更新；不是新的研究训练或真实预测测量 |
| 局部已实现 | API reader 的整轮预算预留、精确输入缓存、UNKNOWN 不重试、请求／响应记录；历史来源回放与独立审计 | 保留已实现能力；接入新运行仍需验证预算唯一所有者、封存准入与恢复路径 |
| 待完整验收 | 开放搜索、外部控制训练主比较、有效配对／JS、前瞻与 Polymarket 账本 | 纳入 P01–P12 余下交付；缓存选读 pilot 不替代完整研究系统 |
| 未在本轮重新测量 | 旧测试通过数、历史模型连通性及网页试跑 | 不写成本轮新模块通过或预测提升 |

复用 [dataset.mjs](../src/dataset.mjs)、[provider.mjs](../src/provider.mjs)、[runner.mjs](../src/runner.mjs) 和 [submission.mjs](../src/submission.mjs) 的适用能力，保留裸模型入口和历史目录。新执行从 [`runtime/cordis/`](../runtime/cordis/README.md) 组合服务；[`cordis_bridge.py`](../research_worker/cordis_bridge.py) 顺序处理公开 episode，复用 Python 环境／控制器和 reader 纯函数。真实网络继续由 [`adaptive_reader.read_forecast`](../research_worker/adaptive_reader.py) 及其底层传输唯一发起，训练器、结果与标签入口另行隔离。当前桥不训练、不联网；旧 `src/research/` 命令仍按实际实现标 planned。先用单 writer 和可核查文件接口，不为调度提前引入数据库或分布式训练。

## 二、模型、动作与训练闭环

### 2.1 谁学习，谁保持冻结

短期实现的 actor 是外部有限动作控制器 Cφ，当前用小型 MLP 选择研究步骤和材料，不直接选择最终预测答案，也不承担世界知识或自由报告生成。候选评分网络、特征 schema、mask、温度及实际动作分布在运行前冻结；DeepSeek 参数、提示、推断设置、解析及信息权限冻结，服务端不可控部分另记。长期语义策略、可追溯记忆和工具／预算联合优化仍是目标；超出当前公开特征的表示或语言策略须单独注册并验证，不能由窄动作控制成效外推。旧版要求自由文字必须参与 actor 微调的条款不适用于当前 MLP，开放权重语言策略作为条件扩展。

下图仅表示 C0 已运行的离线结构；Python 的 `step` 当前把动作选择和环境执行放在一次 RPC 内，Node 随后记录已完成的结果。

```mermaid
flowchart TD
    A["合成公开 case 与明确的 mock 响应"] --> C["Cordis Context：四个 ACTIVE 服务"]
    C --> R["bfpResearch：协调单个 episode"]
    R --> P["bfpPython：持有 JSONL 子进程"]
    P --> W["Python fixed／冻结 checkpoint 控制器＋Environment"]
    W -->|完成 step 后返回| R
    R --> E["bfpEvents：单 writer、哈希链与 fsync"]
    R --> F["bfpReader：消息组装与 mock 严格解析"]
    F --> P
    F --> E
    E --> S["smoke summary 与 seal：0 API、0 更新"]
```

目标结构如下；带“待补”的模块尚未通过对应门槛，不能从 C0 图或旧训练日志推定已完成。

```mermaid
flowchart TD
    X["待补：校验并冻结有效 ExperimentSpec"] --> R["Cordis ResearchRunner"]
    R --> C["Python 控制器：公开状态与 candidate_snapshot"]
    C --> I["待补：动作提案＋执行前持久 intent"]
    I --> T["受控工具执行：READ／CALCULATE／VERIFY"]
    T --> O["待补：类型化 ToolResult 与证据引用"]
    O --> C
    C -->|实际 STOP| P["待补：不可变 PreparedReaderCall"]
    P --> G["待接线：既有 Python reader 预算／缓存网关"]
    G --> D["冻结 DeepSeek"]
    D --> V["原始响应保存、类型化校验"]
    R --> E["待补：完整事件重建与离线 reconcile"]
    I --> E
    O --> E
    P --> E
    V --> E
    E --> S["待补：成员哈希核验后的 prediction seal"]
    S --> F["FutureX 导出／独立预测与经济评测"]
    S --> L["待补：训练分区 LabelGate"]
    L --> U["独立 trainer：仅更新 Cφ"]
    U --> C
```

结果反馈仅在训练分区经 LabelGate 进入训练器；正式预测进程不加载结果。reader 固定版本、提示、输入格式、推断参数与校准器；外部服务版本和确定性的不可控部分如实记录。新数据上用未参与拟合的第二 reader 检查迁移，不把单一 reader 的局部反馈当普遍信息价值。

公开研究状态至少包括题目 Q、`as_of`、已有事实及来源、已有专家输出／基准预测（如未生成则 unavailable）、工具及目标清单、有效动作 mask、剩余预算和历史工具结果。controller 仅使用已声明的公开特征，不将事件 ID／答案或 GT 派生覆盖度当可学习输入；reader 只读准入来源与工具结果，不能读取奖励、标签或变换生成器真值。

### 2.2 有限工具动作与自由文本分开

目标动作包括 SEARCH、READ、CALCULATE、VERIFY、STOP；每次仅把已实现且输入具备的动作放入有效候选。初次接入使用人工准备的缓存来源池及实际可用计算／检查，明确标 cached-pool selection，不称为自主开放搜索训练。自由文本参数由冻结 DeepSeek 或固定生成器提供；本轮不对语言 token 回传 controller 梯度。证据包保存 `fact_ids`、实际来源片段／明确标记摘要、数值结果与检查日志，原始内容不被弱模型报告替代。

**B5 的等价约束仅作用于能够一一映射的有限动作分布。**训练 worker 必须提供可微的 `action_logits`、`action_mask`、规范动作／目标 ID 与轨迹 log-prob。可以采用显式有限动作头，或对固定有限动作候选计算规范化 logits；它必须是实际执行所使用的动作分布，不能训练一个与执行无关的辅助头只取得漂亮的 JS 指标。具体实现、动作粒度与归一化在 M0/M2 冻结。自由文本参数不做逐 token 等价约束。

只有 API 返回离散工具文本、没有可训练的实际策略时，不能由生成次数臆造可微 JS，也不能宣称完成本地 B3–B5 更新；此时只做数据与行为诊断。有本地可微实际策略但未接 JS 时，可按真实数据身份开展 B2／普通 B3；只有具备规定的配对状态数据、权限及对照才标为 B4。缺失有效双侧等价项的运行不能标为 B5。

源码审计进一步明确：标准 PPO／GRPO 的已采样 token logprob 不提供完整有限动作分布。本轮 MLP 保存两侧状态／候选特征、共同规范动作列表、mask／双射、温度、实际采样规则、策略版本及工具执行映射；未来 B5 在更新时做两侧可微前向。若未来改用语言策略，还需精确 token IDs 及与 rollout 一致的 trie／归一化。候选共享评分网络若对某类变换天然不变，应报告零 JS 及其结构来源，不能将它作为额外约束训练收益。

### 2.3 结果奖励与等价项

首版使用训练分区中已结算结果，对冻结 reader 的最终预测计算适当评分。二元任务可使用负 Brier；其他题型采用研究计划冻结的对应目标，不能把不可比损失直接相加。成本采用事前确定的预算约束或显式系数并完整报告。不给“更多引用”“更自信”“变化更大”或模型 judge 的一般赞同直接加预测奖励。

后续完整候选损失为 `L = L_policy-gradient + alpha × L_eq`，其中 `L_eq` 为有效变换前后、经过动作双射对齐的有限动作分布 JS 散度。本轮 adapter pilot 不启动 JS，不写 B5 完成。两个分布都来自当前 controller 且双侧可微；一侧 stop-gradient 属于另一算法，需单独注册。两侧完整有效动作集合经双射一致后分别用稳定的 masked log-softmax 归一化，不能只取公共动作重归一化来伪装完整 JS。无效动作概率严格为零，按 `0 log 0 = 0` 计算，不给无效动作加 epsilon。STOP 保证支持非空；仅一个动作时 JS 为零，样本单列。B4/B5 保持同配对数据，alpha0 与正系数的差异另验；这不是概率校准保证，reader 无需可微。

策略更新采用 on-policy 轨迹，同一状态内使用 leave-one-out 均值优势，组大小须至少为二，不做组内标准差归一化。不同已有信息状态不能随意混入同一比较组。实际 PPO-style／GRPO 实现、clip、KL、种子、组大小、轨迹长度和优化步数在 M2 冻结，不宣称本项目提出了新优化器。减去与动作无关的基准分数只作为方差控制，不能单独称新目标；逐步分数差若仅望远镜求和，也不能冒称新增监督。

初轮具体协议为隐藏层 32 的 controller、64 次流程 BC，随后 4 个训练状态组×2 条轨迹、采样温度 2；R=−binary_Brier−0.01×(tool_actions/2)，非法输出 −1 减同一成本，工具动作最多 2 次、最多 3 步含 STOP。Brier／成本／总奖励分别记录。组内同奖励导致零优势时记 skipped，不伪造非零更新；不能改动作后仍按原分布记 on-policy。全部以运行前冻结配置为准，不按开发成绩续调。

B5 的额外前向、动作分布计算和辅助损失全部计入训练算力。B4/B5 必须同时报告样本与 token 数、梯度更新、GPU 时间及可核实费用；公平预算不能只统计生成 token。训练器不访问正式测试结果，错误轨迹、未知费用和失败批次均保留。

### 2.4 工具轨迹、reader 与通信协议

工具返回和 reader 响应只构成 controller 的公开观察和环境结果，不作为待生成文字监督。当前 BC 监督实际候选动作，记录 feature schema 与 action mask；未来语言 actor 才另用 model-token／observation mask。冻结 reader 是环境组件，RL reference 若使用则是策略约束组件，用途分开。gateway 不得把 reader 请求自动当成可训练 actor token。

首版采样与更新按同步批次推进，保存 behavior-policy 版本和旧 logprob；异步陈旧轨迹另设实验并明示 off-policy 处理，不直接沿用 fully-async 范例。通信诊断采用同一材料与预算的强单 actor、独立研究、只交换证据、交换证据与结论四种协议；显式记录 answer_visibility、message_kind、sender、证据引用、生成时间和通信成本。无记忆是默认条件，技能或记忆更新属于单独版本，不能在确认性队列中悄然变化。

### 2.5 Cordis 服务、接口与资源所有权

服务依赖通过 Cordis `Service`／`inject` 声明，所有 fiber 为 ACTIVE 后才接收工作；依赖未就绪不能旁路启动。当前每个新 runtime 只接受一个 episode，Python worker 可顺序管理隔离 episode。新运行固定服务版本与有效配置，不在同一实验内热替换策略、reader 或工具语义。释放 Cordis 服务仅管理资源生命周期，不撤销已读取信息、写入文件、已执行工具或已发生费用。

| 组件／当前入口 | 输入 → 输出 | 独占资源与职责 | 当前状态与目标边界 |
| --- | --- | --- | --- |
| `bfpPython`／`runtime/cordis/runtime.mjs::PythonBridge` | 带 `id/method/params` 的 JSONL → 单条有限 JSON 响应 | 一个子进程、stdin/stdout、pending 请求与超时；stderr 不进入模型错误；dispose 关闭管道并等待进程退出 | 已实现；RPC 超时不自动重放。进程退出不等于 episode 可恢复 |
| Python worker／`research_worker/cordis_bridge.py` | 公开 case、模式／显式 checkpoint → 状态、候选、实际 decision、event、STOP 后 payload | episode 的 Environment、冻结模型实例和独立采样 RNG；当前 RPC 不暴露联网操作，不加载训练标签或优化器 | 已实现 fixed／greedy／sample；checkpoint 推理不更新参数。当前 `step` 合并选动作与执行，精确 intent 需 C2 拆分；代码边界不是 OS 网络／文件权限隔离 |
| `bfpEvents`／`EventStore` | 已完成事件 → seq、前驱哈希、事件哈希；summary → smoke seal | 一个全新 run 目录和单 writer 文件句柄；append flush／fsync；失败后拒绝继续写或封存 | 已实现写入与本地 smoke seal；全日志读取校验、状态重建、torn-tail 处理和离线恢复待补 |
| `bfpReader`／`OfflineReader` | 公开 payload＋明确 fixture → 固定 messages、严格校验结果 | 当前只有纯协议适配，不持有 API 槽、凭据或真实模型响应 | 已实现离线模式；C1 增加 live adapter，但每次真实请求必须经过原预算网关，不能在插件中另发 HTTP |
| `bfpResearch`／`ResearchRunner` | case＋有效配置 → 有界轨迹、reader payload、结果封存 | 单 episode 的编排与失败传播；不拥有第二份预算、标签或全局模型状态 | 已实现离线协调；有效 spec、快照引用、intent／result 配对和正式封存门槛待补 |
| 既有 reader 网关／`adaptive_reader.py`、`api_reader.py` | 冻结公开请求与显式额度 → 缓存结果或一次有预留的网络尝试 | 凭据解析、整 run 持久槽位、精确请求缓存、调用目录、脱敏捕获与 UNKNOWN 状态 | v0.5 已有并实测，Cordis live 路径尚未接线。它是全部真实 reader 尝试的唯一预算／发送所有者 |
| 独立 trainer／`adaptive_experiment.py` | 经核验的训练轨迹 seal＋训练标签 → 奖励、梯度与 checkpoint | 标签文件、优化器和参数更新；预测 worker 不加载这些资源 | v0.5 有独立训练记录；新运行的 LabelGate／全轨迹校验和续训协议分别验收，不由 smoke seal 自动授权 |

### 2.6 新运行的规范数据接口

以下为 C1／C2 的待实现接口，不能用已有字段名称推定验收。所有记录带 `schema_version`，适配旧版本时明确转换或拒绝；不修改旧运行原文件。规范化／哈希应覆盖实际使用的值，不能仅保存用户配置而漏掉代码默认值与合并结果。

| 接口 | 必须包含的字段或关系 | 使用与校验要求 |
| --- | --- | --- |
| 有效 `ExperimentSpec` | run／协议版本、用途及 split／family manifest、来源快照、controller／特征／候选生成版本、reader 身份／prompt／parser、工具语义、种子、温度、输出与资源上限、实际启用服务及源码哈希 | 在 episode 前解析默认值、拒绝未知／不支持项并冻结有效 spec；本地 mock 与 live 互斥标识。新 live 额度必须显式配置，不把旧 24 槽作为默认或新授权；数据源、许可和重要支出由用户据具体成本决定 |
| `candidate_snapshot` | decision ID、公开 state、规范候选顺序、完整 mask、特征 schema、实际策略／温度／policy digest、规范动作 ID 与 snapshot 哈希 | 保存实际选择所见集合；执行前按同一快照与当前环境复验。训练重算使用此完整分布，不重新检索候选或只保留被选动作 |
| 动作 intent／`ToolResult` | intent ID、snapshot 哈希、被选动作及原始 logprob；结果含 operation ID、成功／失败／UNKNOWN、证据引用／内容哈希、工具语义版本、状态转移与资源使用 | 先持久 intent，再执行同一动作，最后追加结果；不能在执行时重新采样。READ 保存实际内容定位；VERIFY 的哈希／日期结果仍不证明语义真伪或历史档案；CALCULATE 保留基线假设 |
| `PreparedReaderCall` | 原题、截止、已选证据及工具引用、规范 public payload、完整 messages／请求 bytes、reader／parser 身份、来源和 spec 引用、精确请求哈希 | 一次准备后不可变，单次分发；准备、缓存、捕获、校验引用同一请求。当前离线 `reader/prepared` 只是 messages 记录，尚不等于带真实网关身份和一次性分发的完整对象 |
| event store／prediction seal | 连续 seq、事件版本、前驱／内容哈希、intent/result 引用；seal 包含 spec、全部轨迹／预测／请求结果的成员路径与哈希、事件前缀和版本 | 从原始事件重建全部决策、工具结果、reader 请求与终止状态；逐成员验证后才进入评分／标签门槛。哈希链相对受信 seal 检测变化，不是签名或独立真实性证明 |
| `LabelGate` | 明确训练 split／family、已核验 prediction seal、每组 trajectory 和 reader result 成员哈希、标签版本与访问日志 | 标签首次开放前核验成员存在、内容哈希、用途及组完整性；缺失／错组／篡改拒绝。仅有 seal 文件不构成准入，不能把 Cordis smoke seal 当训练 seal；函数隔离不冒称 OS 权限隔离 |
| cache reference／lineage | 当前逻辑调用 ID／条件／用途、原始物理调用 ID、cache key、精确请求／结果哈希、原 usage 与新增 usage | 同输入复用仍追加本次逻辑引用；共享账单新增 usage 为零，独立部署成本按原 usage 另计。UNKNOWN／非法结果原样复用，不修复或换目录免费重发 |

## 三、配对状态、变换与数据接口

### 3.1 两类配对必须分开

**条件信息配对**改变 agent 已经掌握什么，例如当前是否已知某条事实。它用于学习和检验同一新材料在不同已有信息中的价值；这些状态通常不等价，不能强制动作相同。已有信息改变时，按冻结规则重建基准预测并记录版本；“固定预测只变信息结构”的诊断另设实验身份。

**等价视图配对**只改变信息的呈现，不改变决策所需事实、真实来源身份、可用工具语义及预算。两侧专家预测向量 P 的数值、基准预测、reader 和校准版本保持不变；重新生成导致预测向量改变的样本只用于诊断／结果 RL，不进入等价项。预测时点、剩余预算、动作成本和工具状态必须同构；文本变长产生的额外训练开销另记，若它改变有效上下文、可执行动作或剩余资源，则拒绝该等价配对。仅符合条件的配对进入 B5 的 JS 项。变换 T 在 actor 选择动作之前由冻结生成器产生，不依赖结果 Y，也不按当前策略选出有利变换。

| 情形 | 数据处理与等价资格 |
| --- | --- |
| 规范候选顺序变化、纯显示别名变化 | 保留实体／来源映射与权威性，动作空间可双射时才可作为有效等价视图 |
| 同一事实的转载或改写 | 可用于条件诊断；只有已验证事实相同、没有新增来源信息且动作目标可双射时才进入等价项 |
| 重复展示同一规范事实 | 若仍指向同一规范工具目标且不新增动作，可验证等价；若复制产生两个到一个的动作映射，则不满足双射，不用于 JS |
| 同一来源增加新事实 | 非等价，保留潜在增量，不强制预测或动作不变 |
| 独立调查／测量得到相似结论 | 非等价，不能凭语义相似删除独立观测 |
| 同材料上独立模型估计 | 不预设冗余；可能降低计算误差，单独记录专家身份和依赖 |
| 更换真实来源机构、权威身份或发布时间 | 一般非等价，不能用显示别名规则任意替换 |

数据记录必须包含 `state_id`、`state_group_id`、`equivalence_class_id`、`transform_id`、`valid_transform`、资格依据、动作及目标 `bijection`、两侧 `action_mask`、证据版本和预算。变换有效性不足时排除其等价项，但保留相应结果奖励样本与排除原因；不能按预测输赢筛选等价样本。真实材料的模型生成来源图不是已知真值；可控任务的生成结构与人工核验子集分别标记。

### 3.2 训练、结果和审计数据分离

先按时间及事件家族划分训练、开发和测试，再生成状态视图、轨迹及衍生阈值。同一事件的不同日期、同结果的多阈值、跨平台映射和改写不能跨分区。配对视图与重复 rollout 增加训练经验，不增加独立家族数。

证据保存发布、更新、首次观察及抓取时间，原文、提取文本和内容哈希，实际支持片段与来源版本。宏观数据保存当时公布值，区分后续修订；观测属于过去不意味着当前下载值在当时可得。训练过程中每个动作只能访问对应历史时点的可用材料。

公开任务采用字段白名单。训练器只可读取所属训练分区、在规定拟合时点已经可得的结算标签；actor 的状态和工具结果不能包含标签。确认性测试标签、按结局挑选的黄金证据及其摘要／嵌入／特征不得进入预测或拟合。已标记的合成训练材料与真实历史回放分开，不能用事后编写内容证明当时真实可得。

本轮 SFT／BC 用于学习公开状态下合法工具动作，保存规则教师、输入权限与筛选依据；流程教师不声称预测最优，不能按结局倒写事前解释。完整记录包括公开候选特征、实际分布／logprob、工具转换、reader 输出、结果奖励、适用的等价资格／JS、优化器、检查点和成本。正式测试不更新组件。现有四训练／二旧开发事件仅是回顾性调试，旧开发全 Yes 且已查看；archive／原始时区／标签可得时间未证实，不能标新 held-out 或严格前瞻。

### 3.3 类型化预测与市场接口

| 任务类型 | 内部表示与校验 | 评测／决策接口 |
| --- | --- | --- |
| 二元、互斥单选 | 完整有限概率向量，非负且和为 1 | Brier/log loss 与原题答案；二元可进入交易层 |
| 多选、组合结果 | 联合分布或明确局限的边际概率，检查互斥／包含约束 | 不强制边际和为 1；按原题规则生成组合 |
| 数值、阈值、区间 | 点预测及可用的分布、样本或分位数，保留单位／频率；仅点值时记 uncertainty_unavailable | 分布充分时映射区间概率，固定端点；不从点值伪造不确定性 |
| 名称、排名、开放结果 | 候选集／排序或结构化答案，记录不确定性表示能力 | 保留官方格式和分题型成绩，不伪造统一二元概率 |

首个受控训练实验可从二元／互斥单选开始，但 P01/P04 保留 FutureX L1–L4 的真实题型，level 与输出类型分开存储。其他题型纳入系统性能及覆盖报告；任何子集结论都不能声称覆盖全榜。无效概率、截断、弃答、缺失专家及校准失败保留原始输出和成本，执行冻结的类型化回退；回退不冒称模型原生概率。

Polymarket 保留 event/market/outcome/token、结算规则、盘口时间、bid/ask 各档价格与数量、last trade 时间、费用版本和采集状态。匹配要求实体、目标时点、阈值、单位与规则一致，不能仅按标题相似。信息设置固定为 A（actor 与 reader 都隔离直接市场信号）、B（actor 隔离，reader 最终看市场）、C（两者都可看）。B 条件分别保存 `p0_actor`（无市场）与 `p0_reader`（有市场）；actor 只读前者及不由市场派生的专家集合 P，后者仅供 reader／奖励／报告，不可借现有预测字段泄漏给 actor。新闻中的显式赔率计入市场权限，参考市场信号与实际交易报价分开。

下面是完整目标布局；当前已存在部分 `experiments/`、`data/research/` 和 `runs/research/`，不据此将未实现模块标为完成。新 Cordis 离线运行已使用独立的 `runs/cordis/<run-id>/`：

```text
experiments/                    公开配置、B0–B7 及冻结分析规格
runtime/cordis/                 已实现的服务组合与离线执行；其余接入按 C1/C2 验收
data/research/snapshots/         原题、正文、数值与市场快照
data/research/states/            条件状态、等价视图、动作映射与资格
runs/research/<run-id>/          轨迹、reader 输出、成本及封存清单
runs/cordis/<run-id>/            新 runtime 的事件／summary／smoke seal，不覆盖旧 run
analysis/research/resolutions/   结果与修订；预测入口不读
analysis/research/reports/       概率评分、机制诊断与经济报告
artifacts/research/              actor／动作头检查点、优化器及训练记录
```

## 四、模块、基线与实验映射

下列是完整目标模块；当前多项 SFT／API／历史回放和外部适配原型的完成身份以 README 与新运行记录为准，不能将局部实现当全部 P01–P12 验收。其余保持 planned，不先创建空文件。版本绑定源文件、公开配置和数据哈希；当前未见可用 Git 元数据，不依赖不存在的 commit。

| ID／模块 | 核心职责 | 研究对应 |
| --- | --- | --- |
| P01 任务与事件适配 | 原题、题型、家族、截止、规则及精确市场映射 | E0–E5 |
| P02 证据与数据快照 | 当时可见正文、来源、数值、盘口与费用版本，工具可重放 | H1–H4；E0–E5 |
| P03 controller／reader／专家适配 | 外部多步控制器、冻结 DeepSeek、数值工具、模型与信息权限 | H1、H2、H4；E1–E4 |
| P04 类型化输出与动作接口 | 概率／分布、原题答案、有限动作 logits／mask／映射及报告验证 | H1、H2；E0–E4 |
| P05 冻结基准与校准 | R1/R2/R3 适用能力、基准预测、reader 与校准器版本 | B0–B7；E1–E5 |
| P06 执行与成本账本 | 多步采样、请求预留、恢复、GPU／API／缓存与辅助计算成本 | 全部实验 |
| P07 评分与配对分析 | 结果分数、条件行为、等价敏感性、家族区间及失败分母 | H1、H2、H4；E1–E4 |
| P08 纸面交易与现金账本 | 固定策略、深度／延迟／费用、持仓结算与双层 PnL | H3a、H3b；E5 |
| P09 封存与结果版本 | 预测、方法锁、独立结算、前瞻队列和修订快照 | H4；E0、E4、E5 |
| P10 配对状态与实验注册 | 训练分区、条件视图、T／动作双射、资格判定、B0–B7 与消融 | H1、H2；E0–E4 |
| P11 核心训练引擎 | Python CPU worker、BC、实际动作 on-policy RL；未来 JS 独立条件、检查点及训练复现 | H1、H2、H4；E2–E4，E6 扩展 |
| P12 导出与复现材料 | FutureX 投稿文件、全题型成绩、预测／利润报告及来源清单 | E1–E5及论文 |

| 基线 | 必须实现或明确标记的条件 |
| --- | --- |
| B0 | 冻结底座，无研究 actor；保存其输入与基准预测 |
| B1 | 未训练 controller 及确定性固定策略，使用相同工具、reader、证据与预算 |
| B2 | 同结构 BC／SFT controller，标明流程教师、轨迹与筛选规则 |
| B3 | 普通信息状态上的结果奖励 RL；同底模、事件来源与可比预算，无语义等价增强曝光规则与 B4/B5 相同，但没有已知／新增信息的条件配对课程 |
| B4 | 使用与 B5 相同的配对／增强信息状态数据进行结果奖励 RL，alpha = 0 |
| B5 | B4 加有效等价视图上的有限动作 JS 约束，alpha > 0 |
| B6 | 事实去重、稳定排序、canonical ID／动作规范化后运行 B4；保留可靠性和依赖属性，计入预处理成本，不删除独立测量、同源新事实或互补估计 |
| B7 | AlphaBet／DYOR 式结果 RL、ComplLLM 式互补信号、CAFE 式反馈及适用的 CoBRA／DeepControl；各子项注明忠实复现、改编或未实现，奖励、reader、critic 和资源差异写入配置 |

B3/B4 用于检验 H1，B4/B5 是 H2 的核心对照；B6 排除收益只是简单去重或输入规范化，B7 检查最近方法能否解释提升。B3–B5 使用同一 BC／SFT controller 起点，匹配事件家族、总状态／轨迹曝光与训练资源；B3 缺少条件配对而非无语义增强，避免把普通 augmentation 效应计入 H1。B4/B5 接受相同配对与变换数据，额外 forward 计入公平总计算；同更新次数仅作辅助诊断。独立事件数、rollout 数及计算分别报告。本轮固定／BC／RL 的 bounded adapter pilot 是开发身份，不因实现了小规模梯度而冒称完整 B3–B5；未跑条件不填推测成绩。

| 实验 | 必须固定或隔离的变量 | 最小交付 |
| --- | --- | --- |
| E0 工程故障与回放 | 合成／开发数据，不作预测能力证据 | 时间、动作映射、结果隔离、训练恢复、评分和现金守恒样例 |
| E1 条件行为诊断与可控真值 | E1a 信息依赖、E1b 通信协议、E1c 证据来源×报告生成器及第二 reader、E1d 记忆与扰动 | 同预算记录动作、报告忠实性、最终分数与成本；同证据交换报告仅解释报告效应 |
| E2 B0–B7 训练对照 | 同底模、reader、工具、数据划分与可比计算；分别隔离状态数据与 JS 项 | H1/H2 的结果、训练曲线、成本及失败 |
| E3 机制与依赖迁移 | 事前固定结构变化、无效／打乱标签、等价项移除与新信息测试 | 等价稳健性和有效新信息利用同时成立与否 |
| E4 前瞻与未见 reader | 冻结后新时间／家族；不据确认性标签更新 | H4 前瞻结果、跨 reader 迁移与全题型覆盖 |
| E5 独立经济评测 | 先固定策略换预测器，再另设实验固定预测器换策略 | H3a 相对改善、H3b 绝对纸面盈利及风险 |
| E6 联合／跨日期扩展 | 单独注册 reader 联合训练、跨日期信用／记忆或多 agent 协同；后两项由 E1b／E1d 诊断支持后开展 | 扩展相对首版的贡献；未执行保持 planned |

## 五、纸面交易与利润评估

首版优先候选是“计入延迟、按盘口保守即时成交、允许部分成交并持有至结算”。交易策略、阈值、仓位、退出与风险限制在开发阶段比较并于 M2 冻结；本规划不执行实盘。

信号完成后按固定延迟取得下一张允许的盘口；买入按 ask 深度、卖出按 bid 深度计算可成交量和加权价。只有信号时点价格而没有延迟后盘口时，采用预定保守情景或记不可评估，不能把旧报价当作实际可成交价。深度不足时部分成交或不成交；初版不模拟无法复查队列位置的被动挂单。

若成交价已包含跨价差和逐档吃单，不再重复扣同一价差／滑点；额外冲击单独建模。各条件使用同初始资本、时段、事件／家族上限、总暴露与现金约束；同结果的多合约、多个时点不能重复占用同一预算或绕过风险限制。

费用按日期和市场适用版本计入。未知费率输出参数化结果与敏感性，不默认为零。取消、争议、退款、未结算、未成交与部分成交都有状态和现金流处理，不能只挑成功成交记录评价模型。

交易账本保存 `realized_pnl`（已平仓／结算净损益）、`unrealized_mark_pnl`（未结算估值减剩余成本基础）和 `total_equity_pnl`（前两项之和，也等于 Cash + OpenValue − 初始资本）。交易费按冻结规则分配到成本基础或已实现费用，不能重复扣。Cash 仅含交易现金流，推理等成本另记；未结算 mark 不混作已实现利润。

系统总权益 PnL 为 `total_equity_pnl` 减可归属的推理、检索、数据与运行成本。另报已实现损益减同期间全部运行成本的辅助结果；因其忽略浮盈亏，不保证是总损益的保守下界。训练／研发投入及摊销假设单列。收益率和回撤使用与主口径一致的权益序列，并报告覆盖率、资金占用和家族集中度。

H3a 的基线差与 H3b 相对零的绝对利润分别输出效应和区间。少亏不能称为盈利，估值盈利不能称为已实现盈利；无可靠 mark 时报告区间和不可评估部分。全部合资格事件的正确率／概率质量与交易子集结果分开，现金不交易是必要经济基线。

没有足够盘口历史、费用或成交依据时，只能报告明确假设下的纸面情景。预测奖励与交易奖励保持独立，不能直接用利润替代概率报告的适当评分；若增加策略训练，应另设数据与对照，不把模型与仓位同时改变后的收益全部归于预测。

## 六、执行、封存与验收

### 6.1 时间、权限和恢复

所有时点带时区，内部统一 UTC。预测完成与封存须早于预设预测截止、官方截止与可核实的首次公开确定性结果时点中的有效最早边界。返回晚于截止的调用不能算及时前瞻；可提前公告事件在预测前和封存时核查仍未知，未来 end_time 不足以证明未知。

历史回放、早期前瞻开发与正式前瞻分开。网页日期过滤不能消除正文更新和参数记忆风险；正式前瞻只能使用当时保存材料。冻结清单覆盖任务／家族映射、输入权限、语料、代码、actor／动作头、reader、提示、校准、训练分区、T 与资格规则、预算、交易、回退和统计方案。探索版本可继续开发，不能覆盖确认性预测。

真实 reader 请求沿用既有整 run 预算网关：发送前持久化用途、槽位和发送意图，响应先保存再解析、结算成本。C1／C2 目标生命周期为 `PREPARED → RESERVED → DISPATCH_INTENT → RESPONSE_CAPTURED → VALIDATED → COMMITTED`；发送意图不等于服务端确认收到请求。超时／无法判断是否已发送记 UNKNOWN，usage 缺失记 COST_PENDING，均不自动重发或记零。原 reader 的失败槽位不释放，缓存 UNKNOWN／非法结果仍不重试；新版本若支持释放，必须事先注册并证明确未发送，不能靠等待超时或删 inflight 锁认定安全。

当前精确缓存键绑定 messages 与 reader identity；C1／C2 保留其语义，另补逻辑条件、用途、spec／来源快照和原始调用的引用 lineage，不把同一精确输入的物理复用伪装成多个新观测。工具步数、调用、输出 token 与有效证据长度分别有界，整轮、条件、事件家族与单步额度由有效 spec 显式定义。当前 pilot 尚无独立证据 token 硬上限，不能称严格等 token 比较；若只有字节界限或 token 估计，就如实报告该界限和实际 usage。跨条件共享请求的账单与独立部署成本分开；未知费用、额外查询／分析、失败尝试和 B5 辅助计算都入账。调用数和 max_tokens 不等于人民币硬上限，不能据历史 24 槽隐式追加支出。

工具动作也须区分“已经完成的事件”和“执行前的持久 intent”。当前 `ResearchRunner` 在 Python `step` 完成后追加 `episode/step`；这是 C0 的实际行为。C2 若要求精确动作先记录、后执行，应将组合 RPC 拆为提案与执行：保存 `candidate_snapshot` 和实际被选动作／logprob，flush intent 后按其引用执行；执行端再验 mask、状态与动作一致性，不重新采样。仅在调用 `step` 前写一条“准备请求”不能证明具体被选动作已持久化。

事件流出现部分行写入、seq／前驱哈希冲突或 seal 成员不符时，冻结该 run，不继续追加、封存或读取标签。C0 已有 writer 失败后拒绝继续写／seal；C2 还须补读取端 torn-tail 检测和失败冻结。恢复只在新恢复记录中引用原受损 run，不能静默截尾、覆盖已承诺事件或重新执行未知外部副作用。

离线 `reconcile` 仅使用已保存的请求、响应、账本和可信哈希补齐派生结果／缓存。前轮 mock 故障注入已观察到“完整响应已捕获、结果提交时磁盘错误”后同输入仍被 inflight 阻止，说明防重复调用有效，但自动离线补齐尚未实现。证据足够时恢复同一原槽位的本地结果；证据不足维持 UNKNOWN，绝不为修复记录新增 API。恢复成本与状态追加记录，不能改写原始失败。

训练续训是独立任务。v0.5 控制器 checkpoint 已可重载与离线审计重放，但当前未保存优化器和运行中 RNG，也没有断点续训入口。以后须同时保存 controller、optimizer、torch／采样 generator RNG、事件家族和组游标、已消费批次、policy 版本与账本引用；用连续运行／中断恢复对照核验动作、更新序列及最终参数。会话重放、服务 dispose 和从初始状态重演梯度均不等于精确续训。

### 6.2 验收与最小闭环

2026-11-12 已完成的 v0.5 路径为：任务／缓存工具环境 → fixed／BC／RL controller → 冻结 DeepSeek → 封存 → 训练分区评分更新 → 复用开发与 off-round FutureX 验证。原 run 全程至多 24 个 POST 槽、两次工具动作、最多三步含 STOP；14 次实际调用及 17,031 tokens 继续留在原账本，不作为本版新运行额度。2026-11-13 的 C0 仅运行离线合成链路。后续按 **C1 网关接线 → C2 重建／封存／恢复 → C3 信息价值诊断 → C4 新家族普通 BC/RL → C5 独立前瞻与分项评测** 推进；C6 在 C3/C4 开发门槛通过后可与 C5 并行，不等待官方结果才探索方法，也不使用 C5 确认性反馈选方法。未结算题只封存，旧三题不升级为独立测试，过期队列不自动投稿。

已有 pilot 的 NLL 下降和 8/8 合法动作没有解决报告内容：STOP 报告完整正确为 1/4，已核数值陈述为 0/4；1.7B 两轮也未被采用。这些失败促成原始来源直输、确定性计算与窄动作控制的新分工。当前六事件为 reused development／训练，非独立确认；新 FutureX 队列仍需逐项审计时间、覆盖和封存。语法、引用、数值和 reader 效用分别验收，不能用复杂 JS 或多 agent 编排掩盖基础可靠性问题。

| 验收 | 必须观察到的结果 |
| --- | --- |
| 题型与回退 | L1–L4 原题保留；多选、数值、排名不会被强制二元化；失败保留分母和成本 |
| 状态与时间 | 标签和未来正文不进入 actor；条件改变与等价呈现分开；同家族不跨分区 |
| 动作映射 | STOP 保证有效支持非空；完整支持双射与逆映射一致；动作数量变化时拒绝或先合法规范化，不能只取交集；时间／预算／成本／工具语义同构 |
| 等价梯度 | B4 alpha0 无等价梯度；B5 双侧可微，stop-gradient 另注册；无效动作零质量且 0log0 正确；单动作 JS0 单列；无 logits 时不支持 B5；自由文本无逐 token 对齐 |
| 新信息保留 | 同源新事实、独立测量和独立估计不被误判为等价；无效变换仍保留结果奖励样本 |
| 轨迹与报告 | 模型／工具 token 分离；reader 不进入 actor 监督；报告绑定实际返回证据，数值可重算；补报自主轨迹与单步探针的不同分母 |
| 局部退化 | 开发反例与独立冻结扰动集分开；按家族报告改写、证据顺序和子群退化，不能用平均分遮蔽新信息利用损失 |
| 学习与比较 | 同状态组内优势可复算；辅助前向和 GPU 成本齐全；冻结 reader 与校准版本不漂移 |
| 成本与恢复 | 预算不足零发送；UNKNOWN／COST_PENDING 保留；恢复不重复调用或悄改训练批次 |
| 经济计算 | 买卖方向、部分成交、费用、退款、持仓和现金守恒可手算，价差不重复扣 |
| 复现与统计 | 从源记录重建评分／现金流；家族重复不增加独立样本；未决与失败有预定处理 |

上表是完整采用要求，逐项按实际交付判定；C0 及 v0.5 的局部通过项不替代剩余验收。必要测试优先覆盖会改变结论的时间、动作双射／梯度、概率、账本、标签准入和配对逻辑；不为普通文档另造代码测试。新增单元／mock 测试属于工程证据，不计为预测样本。

本地概率评分应可确定性重建。FutureX 官方 judge 若含随机模型评分，保存评分器、模型配置、原始判分及不可复现部分。零概率 log loss 的无穷值与预定截断诊断值分开。确认性分析的纳入、权重、家族／时间块、区间与最长观测期于 M2 冻结；不按显著性追加轮次。

结果状态至少含 pending、resolved、invalid、canceled、disputed/refunded。结果晚到不补成负例，不挑其他已结算事件填分母；修订追加版本。无效任务、模型失败和协议失效分别报告。

### 6.3 可实施任务与验收依赖

下列任务不提前创建空模块。已有入口用于定位最小改动；带“拟增”的名称是设计建议，落地时记录实际路径。C1／C2 先用注入 transport、合成 fixture 和临时目录验证，不要求新增付费调用。

| 任务／阶段 | 文件入口 | 输入 → 输出 | 必须通过的验收 | 依赖与费用边界 |
| --- | --- | --- | --- | --- |
| T01 有效 spec／版本 | `runtime/cordis/runtime.mjs::createRuntime/ResearchRunner`；拟增 `runtime/cordis/spec.mjs` | 用户配置＋已声明默认值 → 校验后的不可变有效 spec、哈希与来源清单 | 未知字段／不支持模式／缺 live 额度拒绝；调用方后改对象不改变运行；旧 run 不能被追加或覆盖 | C1；离线，无新增 API；新额度和重要支出另定 |
| T02 live reader 适配 | `OfflineReader`、`cordis_bridge.py` 的纯 reader RPC、`adaptive_reader.read_forecast`／`api_reader.call_reader` | `PreparedReaderCall`＋显式 run 额度 → 原网关结果及事件引用 | mock 成功、HTTP 错误、超时、非法格式和缓存均只经过同一网关；UNKNOWN／非法不修复重试；网关槽位与传输次数吻合 | C1；先 mock。当前 worker 不增加隐式联网；live 接口独立开关，真实调用等预算明确后再测 |
| T03 候选与工具执行 | `cordis_bridge.Worker`、`adaptive_controller.choose_action`、`adaptive_environment.Environment.step`、`ResearchRunner` | 公开 state → `candidate_snapshot`／动作提案 → 持久 intent → 同动作 `ToolResult` | intent fsync 失败时不执行；执行时过时 snapshot／非法 mask 拒绝；失败无半更新；重算 logprob 与真实选择一致 | C2；依赖 T01；仅本地合成／缓存材料，无付费 |
| T04 全事件重建 | `EventStore`、`adaptive_experiment.collect/verify`；拟增 `runtime/cordis/replay.mjs` | 事件前缀＋spec／来源／checkpoint 引用 → 全部 state、候选、动作、工具及 reader 请求 | 核对所有轨迹每步，而非只比较最后 payload；重建精确请求与终止状态；seq、mask、哈希、截断尾或未知事件版本异常即冻结 | C2；依赖 T01/T03；零网络、零标签。当前 `verify` 的 final-payload 比较只是部分验证 |
| T05 封存与 LabelGate | `EventStore.seal`、`adaptive_experiment.get_labels` 及调用处 | 正式 prediction seal＋轨迹／请求／响应成员清单 → 核验凭据或拒绝；之后才允许训练标签访问 | 文件存在不足以开放标签；缺失／篡改／跨组／未封存结果／错误用途拒绝且不读取标签；训练分区和全部成员哈希匹配；访问日志引用核验结果。按协议封存的失败／UNKNOWN 保留分母，不因无有效预测删样本 | C2；依赖 T04；用合成标签测试。当前 `get_labels` 只检查 seal 存在，独立审计不替代此在线门槛 |
| T06 离线 reconcile／cache lineage | `adaptive_reader._reserve/_capture_transport/read_forecast`、`EventStore`；拟增 `runtime/cordis/reconcile.mjs` | 原预留、精确请求、已捕获响应／结果／缓存 → 追加恢复记录及完整逻辑引用 | 每个提交点故障注入；完整响应本地补齐，未知保持 UNKNOWN；物理发送数不增加；每次 cache hit 可追溯原调用／usage／结果；无静默删锁或截尾 | C2；依赖 T04/T05；只读原证据并另存恢复记录，无 API |
| T07 边际证据价值 | `adaptive_data.py`、`adaptive_environment.py`、冻结 reader 网关及独立诊断脚本 | 新、时间可核查的同状态资料与 READ-second／CALCULATE／VERIFY／STOP 条件 → 分项结果效用／格式失败／成本 | 已读同源新事实、重复事实、独立反证与第二份相关资料分别覆盖；同状态同预算比较；先确认信号可学习，再扩 RL；当前六事件与三题继续为 development | C3；依赖 C1/C2；素材选择、许可及真实 reader 成本先交用户决定，离线可先检查协议 |
| T08 新家族普通 BC/RL | `adaptive_experiment.py`、`adaptive_controller.py`、Cordis rollout／gateway adapter | 先分区新家族、扩充流程示范 → fixed／BC／普通 RL 对照与可重建更新 | 排除 READ→VERIFY 提前停导致漏读新事实；保留失败分母；参数变化、行为变化、reader 评分与成本分开；未达采用门槛不提升主策略 | C4；依赖 C3；新训练量与 reader 额度单独冻结，不沿用旧 24 槽 |
| T09 优化器／RNG 续训 | `save_controller/load_controller`、`adaptive_experiment.run`；拟增 `research_worker/adaptive_checkpoint.py` | 全训练状态与组提交记录 → 新代 checkpoint／恢复入口 | 连续与中断恢复的动作、已消费组、optimizer 更新和最终哈希一致；未知调用不重复，旧 checkpoint 仍可只读重载 | 独立工程任务，进入较长 C4 前按需求实施；CPU/mock 可先验，不作为 C0/C2 已完成能力 |
| T10 前瞻与导出／经济 | `src/submission.mjs`、P01/P07/P08/P09 适配 | 新冻结队列和独立结算 → FutureX 官方／分题型、全事件预测、交易子集及双层 PnL 报告 | 时间和资格可查；未决为 null；全事件与交易子集分开；费用和失败齐全；导出不自动投稿或交易；确认性结果不得回流调参、记忆或扩展选择 | C5；依赖 C4 的采用决定，可与另分区的 C6 开发并行；市场数据源、许可和重要支出由用户决定 |
| T11 条件扩展与独立版本 | `adaptive_controller.py`、`adaptive_experiment.py`、P03/P10/P11；新配置按实际实现注册 | C3 信息价值和 C4 普通策略开发门槛证据＋训练／开发数据 → 扩展方法版本、冻结规格与独立确认性队列 | B4/B5／JS 归 E2，语义策略／记忆／工具预算／多 agent 等归 E6；各扩展先注册再比较，禁止读取或利用 C5 确认性结果调参、写记忆或选择方法，不改已有 C5 队列 | C6 横跨 E2/E6，仅依赖 C3/C4 开发门槛；可与 C5 并行，无需等待官方结果；新数据、许可和费用单独明确 |

### 6.4 已有离线命令与拟议命令

下列入口已存在，用于读取协议、运行合成 smoke 和离线检查；smoke 输出必须是全新目录，fixture 明确标为 mock。运行这些命令不会验证真实预测效用：

```powershell
.\.venv\Scripts\python.exe -m research_worker.cordis_bridge
node runtime/cordis/cli.mjs --case examples/cordis-smoke.public.json --run runs/cordis/NEW_RUN --mock-forecast examples/cordis-smoke.forecast.json
node --test runtime/cordis/test/*.test.mjs
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_cordis_bridge.py
```

以下是 planned 接口，**当前均不可直接运行**；具体脚本名在实现时冻结，legacy 命令保留独立。

```powershell
node src/cli.mjs research validate --spec experiments/conditional-agent.json
node src/cli.mjs research snapshot --spec experiments/conditional-agent.json
node src/cli.mjs research build-states --spec experiments/conditional-agent.json
node src/cli.mjs research rollout --spec experiments/conditional-agent.json --out runs/research/RUN_ID
python research_worker/train.py --spec experiments/conditional-agent.json --run runs/research/RUN_ID
node src/cli.mjs research seal --run runs/research/RUN_ID
node src/cli.mjs research resolve --sealed runs/research/RUN_ID --results analysis/research/resolutions/RESULT_ID.jsonl
node src/cli.mjs research evaluate --sealed runs/research/RUN_ID
node src/cli.mjs research export-futurex --sealed runs/research/RUN_ID
```

离线 validate、状态构造、seal 和分析不读凭据、不联网。snapshot 只访问声明的只读数据源，保存结果与失败；真实 rollout 按需解析既有凭据。Python worker 只加载显式快照与训练标签分区，不自行搜索标签或修改预算。导出生成本地文件，不自动发邮件、提交榜单或交易。

## 七、排期、资源与决策点

### 7.1 开源项目核查与候选复用

2026-11-12 的开源候选核查保存于[来源目录](sources/opensource-20261112/)：逐仓库记录 commit、许可证文件、源码定位、发布缺项与读取范围；当日只做静态审阅，没有执行这些上游框架。2026-11-13 已另行安装并固定上游 Cordis 核心包，建立本项目离线 runtime；DSH 与 SuperAgent 下载为源码参考，未运行其完整应用。代码、数据、模型权重与组件的许可分别核对，公开仓库不自动等于可复制集成或可复现。

| 2026-11-13 新依据 | 已采用／可借鉴 | 本项目边界 |
| --- | --- | --- |
| [上游 Cordis](https://github.com/cordiverse/cordis)，本地 `runtime/cordis/package.json`／lockfile 固定 `4.0.0-rc.13` | 正式采用 `Service`、显式依赖、ACTIVE 检查和 lifecycle dispose，四服务已运行 | 此核心包不同于 DSH vendored fork；不直接复制其私有模块或默认插件组合，升级另开版本验证 |
| [DeepSeek Harness 固定源码](https://github.com/deepseek-ai/deepseek-harness/tree/e8f7b93a344964de3dca1ace9e72b6e4d6de87cb) | 候选／工具注册、统一执行管线、模型可见输入可重建、prepared one-shot request 与 durable session 设计 | 参考目录不属于运行依赖；其默认模型重试、上下文替换、遥测及动态配置不自动进入实验。BFP 付费请求保持原网关、不自动重试 |
| [SuperAgent 固定原型](https://github.com/deepseek-ai/dsh-superagent-prototype/tree/8c32a9dc5d72c033816c6a8110b37f40cf94fba4) | 外层 Job／Attempt 分工、事务后执行、幂等键及结构化人工问题 | README 明确为参考研究原型，公开代码不同于内部／文章完整设计；当前不引入长期来源轮询、SQLite 工单、GitHub／飞书写入或其自动重试 |

下列 2026-11-12 候选继续按原核查身份使用，不因采用 Cordis 将它们列为已安装依赖。

| 项目与固定源码 | 已确认可用内容 | 限制及本项目处理 |
| --- | --- | --- |
| [AlphaBet](https://github.com/AlphaBet-Agent/AlphaBet/tree/ccb45df3ed11117538f8e23f8bc7694f7754b1d2) | 环境、训练与评测；日期检索、分组 mean-only 优势可参考；根 MIT 并保留 Apache-2.0 组件声明 | 新闻语料和索引未托管；默认大规模训练不是本轮预算。其 actor 联合取证与报告，需要另接冻结 reader，不能称现成 BFP 训练器 |
| [Forecast-Dojo](https://github.com/Forecast-Dojo/Forecast-Dojo/tree/877f377593978eedec7476c83221fac79c78f8c4) | 根 MIT、部分环境代码 Apache-2.0；日期环境、时间切分与评分 | 语料、FAISS 索引和检查点需另备，SFT recipe 未在本次仓库发布；event 时间窗切分不等于语义家族隔离 |
| [FABench](https://github.com/raven-labs-official/fabench/tree/762392cac72c16bd965927ff5f3ded9050077d3d) | Apache-2.0；档案工具、固定文档 manifest、检索回放 | 问题生成流水线未发布；README 的约 21GB 语料与额外约 150GB 索引不在本轮下载。正文哈希固定版本不等于时间准入或排除参数记忆 |
| [verl](https://github.com/verl-project/verl/tree/3255f6b1b1fc978be03e8598bc48f4f48d714be0) | Apache-2.0；真实多轮 AgentLoop、模型／工具 mask、LoRA 和策略更新 | 未来开放权重语言策略的后端候选，主要面向 Linux GPU；本轮 CPU controller 不依赖它。有限动作 JS 仍需相应前向和 loss 接线 |
| [Agent Lightning v1.0](https://github.com/microsoft/agent-lightning/tree/2070bad5113e52f1aa2e5bdba822d4b24b197c05)与[rLLM](https://github.com/rllm-org/rllm/tree/4e828c81680e5a85b638ceedeaf09d1e90109ca8) | 分别为 MIT／Apache-2.0；gateway／轨迹与训练接入 | 如需保留现有 harness，至多择一，不叠两套。token 日志不是 JS 梯度；官方多卡范例不保证适合本机或低成本，远程 backend 不等于免费 |
| [AgentGym-RL](https://github.com/WooooDyy/AgentGym-RL/tree/82402a99c62a293735a3f412fb8ac9a600673bc0) | 根 MIT、另有 VERL_LICENSE；真实搜索训练入口和环境 server 范式 | 旧 GPU 栈／verl fork，优先级低；数据元数据为 CC-BY-NC-4.0，与代码许可不同，不自动纳入数据来源 |
| [prime-forecast](https://github.com/afifi-yusuf/prime-forecast/tree/080a5d1599f30a058ce7648fa62f1d9d1e3feaa8)与[ForecastCompass](https://github.com/yuruic/ForecastCompass/tree/959811378e372f5b765ebff2af9c939fb4a90c0d) | 前者有搜索、过滤、奖励和训练配置；后者有因素记忆与推理代码 | 审计树未见 LICENSE，先作源码／方法参考，复制集成前澄清许可。FoCo 的 train_memory 是外部记忆改写，不是参数训练；均需外部模型／搜索服务 |
| [EvoSteer](https://github.com/beita6969/evosteer/tree/00bdf2ecb533041b1f1090f2a9edba3aeb863f0c) | 真实 ActionTrie、约束采样与可微动作评分 | 代码无 LICENSE、README 限 research use；权重卡 Apache-2.0 不能替代代码许可。评分已选动作不等于完整动作 JS，只作接口研究候选 |
| [DeepEvolve 的当前官仓](https://github.com/RUCAIBox/EvoForesight/tree/320d343f1dc5366fdcbf98f6314fe6ff8d760415) | README、来源列表与 FutureX 榜单材料 | 当前无训练／推理实现、权重、任务数据或 LICENSE，不能列为可直接复现的框架 |
| [FutureX-Eval](https://github.com/Futurex-ai/Futurex-Eval/tree/2626f7a297cd87c73a45408e23af8d838f5b60e5)与[ForecastBench](https://github.com/forecastingresearch/forecastbench/tree/5ca6c486d56a1e32ef7d30df830ac42373e96ea1) | 前者有官方题型评分路由；后者有概率评分与统计分析，代码 MIT、数据 CC BY-SA 4.0 | FutureX scorer 的审计树无 LICENSE，先维持官方协议／独立 adapter；judge 版本需冻结。两者都不是冻结 reader 的研究训练环境 |
| [ER-Audit](https://github.com/CSIRO-CQS-AI-alignment-Team/Epistemic-Reliability-Auditor/tree/4cb682913ac6a1d9e6483fa3a60b8dfc9b3776ea) | 两阶段退化审计、cache-only replay 与身份校验 | 无 LICENSE，关键改写池和 checkpoint 不随附；先依据论文独立实现最小审计，不复刻多 GPU 训练流程 |
| ComplLLM、CAFE | 论文方法可核查 | 本轮未确认官方公开代码仓库；保留论文基线身份，不用同名仓库冒充官方实现 |

当前最小路径是在 Cordis 中接入现有 cached research-env／frozen-reader／CPU controller，并先补 C1／C2 可靠性，再用新家族和同预算对照检验策略价值；旧本机 LoRA 只作历史记录。当前不需要安装 verl／Agent Lightning、下载大模型或迁入完整 DSH／SuperAgent；未来联合语言策略或长期调度有实际需求时另评估。AlphaBet、Dojo、FABench 提供接口与外部对照线索，不把巨型索引搬入核心；FABench 题目及逐来源许可仍按原协议处理。重要新增算力、数据源和发布许可由用户据具体代价决定。

### 7.2 里程碑与投入顺序

新执行统一使用 C0–C6 作为依赖与采用门槛，编号不表示严格时间串行。C6 在 C3 信息价值与 C4 普通策略的开发门槛通过后，只在训练／开发分区注册扩展，可与 C5 前瞻队列并行；C5 确认性结果不得回流调参或记忆。“下一阶段”不表示已获新的付费额度，离线工程、真实 reader 接线、学习效果和独立前瞻分别验收。

| 阶段／当前状态 | 交付及采用门槛 | 研究与工程对应 |
| --- | --- | --- |
| C0 已验收：离线底层 | 上游 Cordis 四服务 ACTIVE；JSONL 环境／控制器、实际 READ→READ→STOP、mock reader、事件与 smoke seal；相关 98 项测试仅对应已执行检查；0 API／0 更新 | E0；P03/P04/P06/P09 的离线子集。未完成全量迁移或预测收益验证 |
| C1 待完成：真实 reader 网关接线 | 有效 spec 和 live/mock 身份冻结，所有真实请求走既有唯一预算／缓存网关；先完成 T01/T02 的 mock 错误／超时／预算测试，再按明确额度安排最小真实连通性验证 | E0/E1；P03/P04/P06。连通性本身不算预测效用 |
| C2 待完成：事件、封存与恢复 | 全候选／动作／工具／请求重建；精确执行前 intent；逐成员 seal 验证、LabelGate、torn-tail 失败冻结、cache lineage 和无网络 reconcile；对应 T03–T06 | E0；P02/P06/P09/P11。通过前不把新 runtime 用于正式付费训练／确认性预测；训练 optimizer／RNG 续训另列 T09 |
| C3 待开展：边际证据信息价值 | 新且时间可核查的状态中比较 READ-second／CALCULATE／VERIFY／STOP；分离事实效用、格式错误与成本，确认信息表示和 reader 存在可学习空间 | E1a/E1c/E3；P02/P07/P10。新增来源、许可及 reader 花费先明确 |
| C4 待开展：新家族普通 BC/RL | 新训练／验证家族先划分，扩充新增事实和反证示范；fixed／BC／普通 RL 比较，更新可重建、失败完整、信息利用不退化，有实际收益才采用 | E2/E3；B1/B2/B3 起步，不将 bounded pilot 冒称完整 B3–B5 |
| C5 待开展：独立前瞻与分项评测 | 冻结后新队列；FutureX 官方成绩与题型覆盖、Polymarket 全事件正确率／概率质量和独立经济账本分别报告，未决不补分数 | E4/E5；H3a/H3b/H4；P01/P07/P08/P09/P12 |
| C6 条件扩展：语义策略、配对／JS、记忆、多 agent | C3 信息价值与 C4 普通策略开发门槛通过后，在训练／开发分区分别注册扩展；可与 C5 前瞻并行，不必等待官方结果。每项扩展另冻结版本与独立确认性队列，禁止 C5 确认性结果回流调参、记忆或方法选择 | C6 横跨 E2/E6：E2 管 B4/B5／合法双射及双侧可微 JS，E6 管语义策略／工具预算、记忆和多 agent 等；E1b/E1d 为相应诊断。保留 H1/H2 和基线身份，不修改已有 C5 队列；未赶上 M2 的主张如实延期或保持探索身份 |

下列 M0–M5 保留原日历计划与论文节点，C 阶段决定实际投入顺序。M2 前未通过的能力不因日期临近升级为已完成；必要时按证据收缩主张和未执行项，历史测量不重命名。

| 里程碑 | 时间 | 工程交付与研究对齐 |
| --- | --- | --- |
| M0 | 2026/11/11–11/15 | 固定 Cordis／参考源码版本与许可，完成 C0；形成 T01–T06 的网关、事件、seal、故障 fixtures 与 C1/C2 规格 |
| M1 | 11/16–11/22 | 先完成 C1/C2，再实施 C3 新家族小预算信息价值诊断与 BC 动作示范；时间资格可核查的早期前瞻记录单独封存 |
| M2 | 11/23–12/05 | 条件通过后开展 C4 普通 BC／RL 与同资源强基线，决定哪些 C6 扩展值得注册；12/05 前冻结实际可交付方法、统计、交易和纳入规则，不强求完成 B5 |
| M3 | 12/06–2027/01/05 | E4 正式前瞻及未见 reader，E3 机制／依赖结构迁移和 E5 经济评测；写作并行 |
| M4 | 01/06–01/15 | 01/08 分析快照；01/12 前准备摘要与作者信息，01/14 AoE 摘要截止；01/15 内部完整稿与材料 |
| M5 | 01/16–01/22 AoE | 按正式征稿／系统要求核对和提交，01/22 AoE 全文截止；提交状态另行验证 |

近期先完成 C1／C2 的无付费工程验证，再以 C3 判断信息表示和 reader 是否存在可学习空间；不因服务更多或图更完整而直接扩大 RL。若 B4 优于 B3 而 B5 无额外价值，可以保留配对状态训练，不能声称等价约束有效。若只有等价稳健性但新信息利用退化，H2 不通过。没有合法双射和双侧可微动作接口则不启动 B5，不能用 API 文本采样伪装完成训练。

正式队列按事前资料选择预计于 2027/01/05 前结算的事件。01/08 未决、无效、取消或争议记录保留；迟到结果追加版本，不追选有利事件。官方 FutureX 成绩晚于快照时标待回填，不推测得分。

资源表至少列：有效 spec／服务版本、冻结 reader 身份、每状态视图／轨迹数、工具步数、证据长度界限、CPU／适用 GPU 时间、API tokens／费用、失败额度及数据成本。小批实际用量用于估算尾部，视图数不当独立样本。此前的有界训练与 FutureX 授权按原独立运行配置解释；本次 C0 实施和计划更新没有新增付费调用。新 live 额度、重要算力／数据支出、来源与公开许可由用户据具体成本和取舍决定，不从旧 24 次上限推导新额度，不自动开通产品或交易。

投入顺序是可靠执行与时间快照、边际信息诊断、强基线和新家族普通训练，再按证据决定扩展。C0 的离线接入、v0.5 的参数学习、回放提升、真实前瞻与纸面盈利分别报告；其中目前只有前两类局部工程事实已测，尚无策略收益结论。完整新模块与 H1–H4 仍由后续实测和预定门槛决定。
