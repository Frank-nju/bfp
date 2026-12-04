# BFP 研究接口与状态契约

设计稿 v0.1 · 2026 年 11 月 10 日。以下是拟议契约，不是现有代码的 API 文档。

## 一 公共对象

| 对象 | 必要字段与约束 |
| --- | --- |
| ExperimentSpec | schema_version、protocol_id、mode、comparison_kind、任务集与家族映射哈希、条件列表、时间、预算、回退、代码与提示及分析版本；不含凭据或标签路径 |
| ForecastTask | task_id、原始 prompt 与哈希、source_manifest_hash、family_id、split、task_kind、outcome_space、resolution_rule_hash、event_end_at、protocol_deadline；只从白名单构造 |
| OutcomeSpace | 稳定的 outcome_id 与显示标签、互斥性依据、映射版本与哈希；选项顺序改变不改变按 ID 对齐的分数 |
| EvidenceDocument | document_id、原 URL、raw_bytes_hash、text_hash、extractor_version、发布/更新/抓取/首次观察/历史版本时间、时间证明状态、用途与结果知情标记 |
| EvidenceClaim | claim_id、document_id、text_hash、start_utf8_byte、end_utf8_byte、support_status、source_group_id、evidence_basis_id、basis_assignment_status、审核版本 |
| EvidenceBundle | 文档与 claim 引用、时间上限、语料快照哈希、选择器版本、选择成本和 selection_used_outcome；污染标记向派生物传播 |
| BeliefState | state_id、parent_state_hash、step_id、概率引用、evidence_bundle_hash、open_gaps、conflicts、更新规则与预测器版本；不含真实结果 |
| ForecastRecord | forecast_id、run/condition/task/family/step、原请求/响应哈希、原始及规范概率、预测时刻、有效性、证据与信念引用、cost_refs；不可覆盖 |
| ResolutionRecord | task_id、outcome_id、rule_hash、observed_at、resolved_at、status、结果来源及哈希、版本、supersedes；只在结算侧使用 |
| ScoreRow | forecast_id、resolution_version、scoring_version、probability_origin、nBrier、log_loss、validity、fallback_reason、家族、成本完整性；派生物 |

unknown 是允许的显式状态，不把缺失发布时间、来源依据或 usage 推断为合格或零值。future/hindsight 字样不是唯一检测方式，材料用途由产生路径与使用过的信息共同确定。

## 二 最小函数签名

```javascript
loadExperiment(filePath) // 纯公开配置；不读 env，不联网
validateExperiment(spec, capabilities) // {errors, warnings, eligible}
freezeExperiment(spec, sourceManifest, store) // 不可变锁和内容哈希
adaptPublicTask(rawTask, taskSpec) // 显式字段白名单

buildProbabilityMessages(task, {asOf, evidenceBundle, predictorSpec})
parseProbabilityForecast(rawText, {outcomeSpace, tolerance})
deriveScoringProbability(record, frozenPrior) // 不覆盖原预测

prepareRequest(publicProviderSpec, messages, purpose)
// -> {endpoint, bodyBytes, requestHash, publicMetadata, resourceEstimate}
dispatchPreparedRequest(prepared, credentialHandle, {clock, fetchImpl})
// 日志保存请求正文，不保存 Authorization 或完整请求头

reserve(ledger, {runId, conditionId, familyId, stepId, resources})
recordDispatchIntent(ledger, reservationId, requestHash)
saveResponse(store, requestId, responseBytes, responseMetadata)
settle(ledger, requestId, observedUsage, pricingSnapshot)
recoverRun(store, {clock}) // 只重建本地状态，不重新发请求

search({query, corpusSnapshotId, asOf, limit})
read({documentId, corpusSnapshotId, temporalCapability})
assessEvidence(document, task, temporalContract)
extractFeatures({beliefState, evidenceBundle, featureSpec})
decideNextAction({policySpec, state, budgetObservation})
// -> {action: 'continue'|'stop', reason, dependencyRefs}

sealRun(store) // 校验一致性并封存预测输入与输出清单
importResolutions(seal, externalRows, resolutionSpec)
scoreForecast(record, resolution, scoringSpec)
comparePairedFamilies(scoreRows, analysisSpec)
```

prepareRequest 的 requestHash 覆盖实际发出的 URL、方法、公开参数与精确 bodyBytes，凭据不进入哈希输入。模型 prepare 与 send 之间不得再次隐式改变参数。SSE 原始响应可按 chunk 顺序保存，不能只保存最后解析文本；用量和截断信息独立保留。

预测模块不依赖结算模块。建议通过导入图检查和注入式文件访问器，确保预测过程只能打开任务、已批准证据和当前 run 存储；测试在其他目录植入结果文件，任何读取尝试都报错。

## 三 条件与基线契约

comparison_kind 有 core_adapted 和 system_reproduction 两类。core_adapted 校验 predictor_hash、calibrator_hash、工具集合、预算协议、corpus_snapshot_hash、as_of、task_mapping_hash、initial_evidence_policy 及 information_access_mode 一致；system_reproduction 允许完整原方法采用不同组成，报告中不自动作单组件归因。

TemporalCapability 是冻结的只读时间和语料权限，search、read、引用读取和最终 EvidenceBundle 均检查。拥有 document_id 不意味着有读取该版本的资格，未来文档的直接 ID 访问必须被拒绝。冻结库和开放实时查询使用不同 information_access_mode，进入缓存身份与配对校验。

BaselineAdapter 记录 paper_forum、paper_version、reading_level、implementation_status、adapter_hash、deviations、required_capabilities 和 feature_cost_policy。全文未读的 adapter 不得标为 faithful_reproduction，未实现的基线不得出现在已跑结果表。

策略接收只读状态，不持有 HTTP、凭据、账本写入或标签句柄。continue 只是建议；runner 必须再次校验时间、最后输出预留和预算。Bayesian-inspired、经验规则和精确概率模型使用不同 update_rule 标签。

## 四 请求与账本

请求主键使用 run_id、condition_id、family_id、task_id、branch_id、step_id、purpose 和 ordinal 的组合，不复用 task_id 作为唯一调用键。purpose 至少区分 search、read、feature、critic、budget_estimate、forecast 和 repair；纯本地动作也记录资源而不虚构 API 请求。

journal 事件至少含 seq、event_id、previous_event_hash、event_hash、墙钟时间、实体引用和 payload。哈希链用于核对相对已知封存锚点的意外修改，不构成防止本机管理员篡改的签名证明。

| 恢复位置 | 处理 |
| --- | --- |
| 只有计划，无预留 | 可正常执行 |
| RESERVED 完整且没有 DISPATCH_STARTED | 本地核对后可释放或继续，不能双计预留 |
| 已有 DISPATCH_STARTED，无完整响应 | UNKNOWN，保留占用，不自动重发 |
| 原响应已持久化但未解析或未写派生记录 | 原请求只离线重解析，产物 ID 幂等 |
| 已有预测但未结算费用 | 保留预测，成本为 pending；禁止当作零成本完整运行 |
| 未知事件、断裂序列、坏尾行或缺对象 | 停止恢复并保留原文件，不静默跳行 |
| 已封存 | 只读；对账、结果修订与新分析另写关联记录 |

人工 reconciliation 必须有依据引用，旧日志不修改。预算变化另开实验，不能在确认性 run 的恢复过程中偷偷放宽。

settle 和 reconcile 的逻辑幂等键为 request_id、usage_revision、pricing_version 和 settlement_kind。相同键相同内容重复执行为 no-op；相同键不同内容为冲突。后续 usage 修订必须引用前一版本，只登记与已入账额的差值；换 event_id 不能再次全额扣账。须测试结算已落盘、派生状态尚未更新时崩溃后的恢复。

实际费用或用量超过预留也须完整入账，追加 budget_breach，停止后续付费请求，并报告上界假设失效。未知费用对账后才发现超额时同样处理，不截断费用也不丢弃该预测记录。

## 五 资源维度与缓存成本

BudgetObservation 包含 caps、consumed_known、active_reserved、unresolved_reserved、remaining 和 resource_units。各维度分别计算，不用货币费用与 token 混成一个无单位的标量。

每条件、每家族独立预算，run 上限防止整次失控。core 协议 freeze 验证全局额度覆盖全部独立分配的最坏情况总和，不允许先执行的家族挤占其他分配。开始新增步骤前，为每个尚待最终化的任务预留输出资源；最终调用消费已绑定的 finalization_reservation_id，不再新扣一份，确实无需调用时追加释放事件。资源不足时用已保存的最后有效概率或冻结先验结束，不额外免费发送。工具次数、输出请求上限与 token 估计分别标注保证级别。

货币金额采用整数最小货币单位或固定精度十进制，记录币种、费率版本及舍入规则。价格或用量缺失时金额为 unknown，不能写为 0；搜索策略没有可核实上界时不发布硬人民币上限。可观察实际成本、无法观察费用和人工分钟数分列。

缓存键至少含工具与版本、规范化参数、语料 snapshot、信息截止、information_access_mode 与材料用途。不得跨时点把同 URL 当前页面当过去正文。哈希相同的字节不证明选择过程无结果信息。

CostAttribution 关联 request_id、dependency_id、consumer_condition、实际新支出与 standalone 应承担成本。一个共享物理请求只在实际账单中出现一次，各系统成本可以分别承担其依赖，但这两个表不能再相加。cache-hit 后新发生的 critic、概率预测和特征请求继续收费。

BudgetObservation 的条件/家族维度按本系统完整依赖成本计量，run 支付维度按物理请求账单计量。跨条件复用以条件独立执行时所需成本占用额度，不能因运行靠后获得免费预算；同一条件内部有效缓存保留其节省，依赖去重避免重复收费。共享共同前缀不计为多次独立随机采样。

## 六 时间与回退分类

统一注入 clock.wallNow() 和 clock.monotonicNow()。前者判定截止，后者计算耗时；测试不依赖实际等待。请求开始与响应接收都校验严格小于截止，等于截止也不合格。

预测有效性建议为 valid、invalid_schema、truncated、abstained、late、outcome_known、protocol_invalid 或 not_forecast_call；请求是否完成与计费 completeness 分开。

valid 之外的模型失败按冻结规则回退，但 late、outcome_known、hindsight_taint 等协议问题另作资格判断；不得把污染结果包一层均匀概率就称有效前瞻。未结算事件与未预测事件也不能混用同一个 missing 状态。

freeze 物化 analysis 的置信度、家族内及家族间权重、配对集合、未结算/取消/协议失效处理、主比较和多重比较方案。比较时既报告已结算共同集合，也报告等待和排除数量。工程示例设至少 20 个可分析家族才尝试 bootstrap，且两家族 fixture 永不生成区间；20 是防止极小样本误用的工程阈值，不是功效足够或覆盖率可靠的保证。正式研究样本量仍按 pilot 和预注册方案决定。

## 七 规划示例

[experiment.example.json](specs/experiment.example.json) 仅展示拟议格式，包含合成 fixture 标识，没有真实题目、模型凭据、标签路径或可执行的付费条件。example_only=true 必须导致将来真实服务商入口拒绝运行。
