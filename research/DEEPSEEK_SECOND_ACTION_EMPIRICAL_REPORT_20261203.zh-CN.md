# DeepSeek 官方非思考接口下的取证消融与前瞻预测实验报告

## 独立审计更正（2026-12-03 15:45 +08）

以下更正适用于本文原有结果及解释，原始运行与封存均予保留。

1. Stage 2 的 `4a649747` 在 `as_of` 时题面已写定 Padres 与 Brewers 的分区赛对阵，但 Padres 与 Cubs 的外卡赛当时尚未开始。该题首卡还把原始记录中的 7 场、Padres 4 胜 3 负误写为 6 场、4 胜 2 负。事后剔除该题后，`bare` 为 8/23，其余五个证据臂各为 6/23。其余题目的题面可用时间仍需逐题核验。[MLB 官方赛程](https://www.mlb.com/padres/press-release/padres-wc-details)
2. Stage 2 的 20 道双卡题中，19 道两卡 URL 属同一主机。不同 `source_group_id` 并不能证明来源独立；应称为两张证据卡，原生产机构及事实链独立性待核验。Stage 3 的 19 题中至少 13 题也有两卡同主机，来源独立性同样待核验。
3. Stage 1 的两次同输入重复显示输出状态变化，无法确定原因是服务端采样。两轮样本不足以将变化归因于某项提示或推断总体波动率。`VERIFY` 和第二卡的个案差异应作为待验证假设，本文下文关于根因、误导或修正的措辞均不构成因果结论。
4. Stage 3 两轨的动作与预测封存通过哈希校验，记录时间早于登记的事件时点。各题最早可能公开结果时间和资料版本仍需核验。`registration.json`、`provenance.json` 与门控清单未由当时的动作或预测封存绑定；后续摘要登记只能证明登记时文件状态，不能追溯证明发送前状态。
5. Stage 3 两轨追加了字母或短综合格式指令，改变了原题要求的选项文本格式。严格解析下，Track A 为 answered 54、abstained 16、invalid 6，其中 5 条无效原文含 boxed 弃答；Track B 为 answered 61、invalid 15，15 条无效原文以 boxed 弃答结尾。语义弃答应作为补充口径，HTTP 成功和预测翻转均不能证明预测正确或改进。
6. 后续加拿大就业与欧元区 GDP 的原生文本格式探索各两次调用，均与 Stage 3 已有任务 ID 重叠，应计为同事件跨格式重复。两题的两组响应均为弃答，尚未结算，不增加独立题目数量。
7. 7 题 v4 队列的 14 份捕获材料中有两份来自维基百科，不能全部称为一手资料。不同域名也不能单独证明事实链独立。该队列的标普 500 题与 19 题队列的同日 VIX 题存在市场事件关联。7 题注册文件与官方快照没有纳入动作封存，不能仅由该封存证明其在预测前的字节状态。

- **报告日期**：2026-12-03（+08:00）
- **核心执行者**：`agent-2`（BFP 工作区），协作核查：`agent-4`、`agent-5`，只读独立审计：`bf48a5e6`（Stage 1）、`1ca50ca5`（Stage 2）、`3f0a0a56`（Stage 3）
- **核心结论**：使用官方 `deepseek-flash` 非思考接口完成 16 题探索性历史回放、24 题历史面板和 19 题待结算预测。历史两组共 40 题中，单卡组答对 12 题，第二卡、核验和 v2 门控组各答对 11 题。24 题面板中裸模型答对 8 题，五个证据臂各答对 6 题，其中 1 题存在题面时间穿越及证据摘要错误。19 题的预测在记录的最早事件时点前封存，结局尚未公布，不能以预测变化判断准确性。来源独立性、逐题时间和模型历史知识边界仍需核验。详细限定见上方独立审计更正。

---

## 1. 真实 API 运行合同与账户账单核算

- **运行配置**：`experiments/reader-api.local.json` 元数据与 Windows DPAPI 加密凭据（`.secrets/deepseek-official.dpapi`），通过运行时开关启用真实网络。
- **推理参数**：`provider="deepseek_official"`、`model="deepseek-flash"`、`thinking={"type": "disabled"}`、`temperature=0`、`max_tokens=128`（仅支持单条 user prompt 终端收口格式）。
- **实时账户余额变动（`/user/balance`）**：
  - Stage 1（60 次物理 POST）：`37.93 CNY -> 37.93 CNY`（显示值未变，单轮实际费用未单独核实）
  - 含 `agent-4` 32 次可重复性核查后 -> Stage 2（`84` V2 + `24` V3 = `108` 次物理 POST）：`37.90 CNY -> 37.90 CNY`
  - Stage 3（`57` Track A + `57` Track B = `114` 次物理 POST）：`37.87 CNY -> 37.87 CNY`
  - **重要边界说明**：`futurex_system_score.py` 中历史遗留的 `cny_no_discount_*` 公式系阿里云百炼模型单价口径，**不代表 DeepSeek 官方实际扣费**；本文全部费用报告严格以 `/user/balance` 与真实 token 计费为准。

---

## 2. Stage 1：16 题探索性 5 臂消融与门控诊断（已封存、已审计）

- **数据与运行目录**：`data/research/futurex-system-20261121-v1/`（`selection.json` SHA-256 `f2b1f34da48187c21f9ac95c40ba5c421c1b68e1943fc50f84df0fc8aa6b8387`），`runs/research/second-action-dev16-20261203-v1/`（`60` 物理 POST + `20` 精确缓存命中，`mock_transport=false`，`label_access=false`）。
- **主结果（16 题，与只读审计 `bf48a5e6` 逐项复算一致）**：

| Arm | Correct / 16 | Acc | Answered | Abstained | Invalid (全为 `\boxed{ABSTAIN}`) | Reads | Verifies | Logical Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bare` | 3/16 | 18.75% | 8 | 5 | 3 | 0 | 0 | 4,688 |
| `fixed_one` | **6/16** | **37.50%** | 16 | 0 | 0 | 16 | 0 | 7,137 |
| `read_one_verify` | 5/16 | 31.25% | 14 | 0 | 2 | 16 | 16 | 8,701 |
| `read_two_independent` | 5/16 | 31.25% | 15 | 0 | 1 | 28 | 0 | 8,720 |
| `selective_gate` (`m2_gate.v2`) | 5/16 | 31.25% | 15 | 0 | 1 | 23 | 0 | 8,090 |

- **可重复性与结构诊断**：
  1. `agent-4` 使用 `temperature=0` 复跑 `32` 次实调（`runs/research/second-action-repeat16-agent4-20261203-v1/`），测得 `fixed_one` 15/16 一致、`read_one_verify` 13/16 一致。两次重复观察到输出状态变化，原因尚未确认。
  2. `m2_gate.py`（`v2`）在 `7` 次选择 `fills_content_gap` 中有 `6/7` 选中了相关性 `0.8` 的空日程/公告卡，却因 `MIN_RELEVANCE=0.8` 硬阈值跳过了 `5` 张实质性 `rel=0.6` 历史同源卡（`nbs-ppi-jul`、`bac-2026-q1-eps` 等）。
  3. 基准 Prompt 的 FutureX 固定外壳（`"You are an agent..."`）将原始词项覆盖率 `first_coverage` 压低至 `[0.030, 0.312]`；而仅剥离外壳还不足以独立安全上线，因为有 `2/16` 题（`66cef2d8`、`d016827b`）已满足 `_can_verify`（`24h` 窗口），会因覆盖率升高而被无意激活 `VERIFY`。

---

## 3. 门控升级锁定：`research_worker/m2_gate_v3.py`

在**不触碰历史 `m2_gate.py`、不根据 Stage 2 调参**的前提下，先行锁定 `research_worker/m2_gate_v3.py`（SHA-256 `4208f92df6345186bcf05ce2882627f3dd865d1a45311113973febe8cc37feff`）及测试 `tests/test_m2_gate_v3.py`：
1. **外壳剥离（`strip_question_wrapper`）**：移除 `"You are an agent..."`、`(resolved around ...)`、`IMPORTANT: End...` 与选项行，在真实核心问题词项上计算覆盖率（目标阈值 `SUFFICIENT_COVERAGE = 0.65`）。
2. **日程公告识别（`_card_substantive_signals`）**：使用词面启发式尝试筛选日程卡。期限前是否发生的结果问题可能被误判为时间问题，日程获批中的 approved 也可能被误判为实质结果，因此不能保证排除所有日程卡。
3. **次级卡准入**：按来源组标注及词面规则筛选相关性至少 0.6 的候选卡。来源组标注本身不足以证明来源独立。
4. **默认 `VERIFY` 隔离（`allow_verify = False`）**：显式屏蔽 `24h` 原文摘要核验提示词，防止覆盖率提高后静默重激活在 Stage 1 上表现负向的 `VERIFY` 分支。

---

## 4. Stage 2：24 题 Oct 2026 历史面板回放（已开标）

### 4.1 面板 ID 排除与时间控制

- **数据目录**：`data/research/futurex-oct2026-dev-v1/`（`selection.json` SHA-256 `8063c7f509c9b1f8d51e1d98874a76d64e584040b2f8172533ad5bca0640ad8b`；`cases.public.jsonl` SHA-256 `05b86adaa38557263ccd14d71695771d9bd5aa636540d3a2d23bbce188bd8604`）。
- **交叉排除验证**：24 个任务 ID 均出现在 `agent5-candidate-inventory-20261203-v3/candidates.public.jsonl`（`1,823` 条）中，并已按所列历史清单排除已用 ID 与 Parquet 重复 ID。不同 ID 和 `family_id` 不足以证明事件彼此独立。
- **真实取证与诚实留空**：
  - `20/24` 题各配备 `2` 张声明时间不晚于 `as_of` 的证据卡（`40/40` `raw_path` 与 `raw_sha256` 校验一致，正文 `<= 320` 字符）。实际首次可得时间与独立性尚待核验。
  - `4/24` 题保留为空卡池（`evidence_pool = []`）：`458dc029`（WSA 提名日期未明）、`7e78f79c`（韩国 KASA/KARI TLS EOF/404）、`917aa79c`（NHS England HTTP 202 反爬挑战未绕过）、`de71b7b5`（SG 2026 公开接口未覆盖），不搞事后替换。
  - **边界清理实录**：构建前主动截断/清除潜在边界风险样本（删去 `2026-09-30T02:00Z` 美职棒外卡 G1、删去误拉的 IBGE 7060 `202609` 改用真 IPCA-15 表 `7062`、将东京 JMA 观测停在 `-24h` 前的 `Oct 6`），并对 `6` 题曾受早先宽泛检索摘要波及的样本显式标记 `source_search_incidental_post_cutoff_snippet: true` 作敏感性剥离。
- **ID 过滤闭环开标（响应 `agent-4` `20261203-022531` 边界要求）**：
  - 先分别封存 V2 5 臂（`runs/research/second-action-oct2026-20261203-v1/`，`predictions.seal.json` 于 `2026-12-02T18:55:36.813920+00:00`，`84` 物理 POST）与 V3 独立运行（`runs/research/second-action-oct2026-v3-20261203-v1/`，`predictions.seal.json` 于 `2026-12-02T18:55:59.825243+00:00`，`24` 物理 POST）。
  - 随后在 `2026-12-02T18:57:18.946151+00:00`（晚于两份 seal `102s` 与 `79s`）通过 PyArrow `dataset.scanner(columns=["id","ground_truth"], filter=pc.field("id").isin(selected_ids))` **仅读回这 24 条记录**，生成 `label-open.json` 与 `scores.seal.json`。

### 4.2 Stage 2 完整 6 臂主结果与子集敏感性（只读审计 `1ca50ca5` 核对）

| Arm | Policy | All 24 Acc | Answered | Abst (Unboxed / `\boxed{ABSTAIN}`) | Reads | Verifies | Logical Tokens | Populated (20) | Clean-18 (No Incidental) |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| `bare` | 无证据 | **8/24 (33.33%)** | 18 | 5 / 1 (`6`) | 0 | 0 | 6,409 | **6/20 (30.0%)** | **7/18 (38.9%)** |
| `fixed_one` | Top 1 (`<=1`) | 6/24 (25.00%) | 23 | 1 / 0 (`1`) | 20 | 0 | 10,508 | 4/20 (20.0%) | 4/18 (22.2%) |
| `read_one_verify` | Top 1 + VERIFY | 6/24 (25.00%) | 23 | 1 / 0 (`1`) | 20 | 20 | 12,496 | 4/20 (20.0%) | 4/18 (22.2%) |
| `read_two_independent` | Top 2 (`<=2`) | 6/24 (25.00%) | 23 | 1 / 0 (`1`) | 40 | 0 | 14,308 | 4/20 (20.0%) | 4/18 (22.2%) |
| `selective_gate` (`v2`) | `m2_gate.v2` | 6/24 (25.00%) | 23 | 1 / 0 (`1`) | 26 | 0 | 11,693 | 4/20 (20.0%) | 4/18 (22.2%) |
| `selective_gate` (`v3`) | `m2_gate_v3` | 6/24 (25.00%) | 23 | 1 / 0 (`1`) | 29 | 0 | 12,202 | 4/20 (20.0%) | 4/18 (22.2%) |

- **可重复性验证**：所有 `21` 条 `v3` 与 `v2` `request_sha256` 完全一致的请求，在完全独立物理 POST 下取得 **`21/21 (100%)` 预测一致**（`v3` vs `fixed_one` `15/15`，vs `read_two` `13/13`，vs `bare` `4/4`）。
- **结构性门控行为对比（`v3` vs `v2`）**：
  - `v3` 在 3 题触发 `first_card_covers_question` 早停，另在 3 题读取较早对比卡。其中 #09 预测从 E 变为 D，实际答案为 A。这一变化不能证明原因或正确性改善。
- **样本观察**：
  1. 在这 24 题中，`read_two_independent` 与 `fixed_one` 逐题同分，前者逻辑 tokens 多 36.2%（14,308 vs 10,508）。40 题合并点估计为 `fixed_one` 12/40，其他所列对照各 11/40。策略名中的 independent 不代表来源已证实独立。
  2. 144 条逻辑预测记录中 133 条为 5 tokens（包括请求复用），裸模型有效作答 18 题，证据组为 23 题。v3 相对裸模型有 4 道原本正确的题变为错误、2 道原本错误的题变为正确（差 −8.33 个百分点，p=0.6875）。这些观察不能单独确定输出长度或证据导致变化。
- **独立审计备注（`1ca50ca5` 记入存档不篡改已封存结果）**：
  1. `second_action_ablation.score_ablation()` 在计算子集报告时未对 `forecasts` 和 `resource_rows` 按子集 ID 过滤，故 `stage2-score-report.json` 中子集块内的 token/reads 资源计数列显示的是 `24` 题全局和（精度 `correct` / `scored_questions` / `accuracy_contrasts` 完全准确；上表使用全局与经核验准确计数）。
  2. `fred-unrate-202608` 摘要文句写为 `"Jan-May 4.3%"`（原始 CSV 2026-02 为 `4.4%`，无任何截断或时间泄漏）。

---

## 5. Stage 3：19 题 Dec 4–8 待结算预测

针对 Stage 2 的探索性观察，构建新的待结算预测队列。登记时点与来源记录仍需逐题审核，模型先前接触数据的情况未知。

- **数据目录**：`data/research/futurex-prospective-deepseek-20261203-v1/`（源自 HuggingFace `futurex-ai/Futurex-Online` revision `d57f320638fdbfa1c221864d4688e18d0e19817f`，`registration.json` SHA-256 `0ad99a78b68832c026022d80374153de41a74e2e307c3715a82ac1d4fc3ead74`，`cases.public.jsonl` SHA-256 `7a00a6a56b7478750592f8d84309082e059909b1870f69c7f77a227ab03edf5a`）。
- **时间记录**：19 题登记的事件时点分布在 2026-12-04 04:00 至 12-08 22:00（北京时间）。38 份材料声明的 available_at 均不晚于 as_of，原始文件哈希匹配，双轨封存早于最早登记时点至少 16.94 小时。逐题实际可得性、最早可能结果及事件关联仍待核验。
- **正交 Card-2 设计（`m2_gate_v3` `15 READ / 4 STOP`，`m2_gate.v2` `13 READ / 6 STOP`）**：每题第 2 张卡强制提供异构风险/分割/基本面信息（例如 KC 主客场与净胜分对比、12 月圣诞榜单全球冲击、美国高频初请/续请失业金 vs 月度失业率、10 月零售/PCE 急剧降温 vs 9 月消费信贷跳涨、欧元区 Q3 初值对爱尔兰 `5.5%`/荷兰的敏感性）。

| 轨道 | Run Dir | Predictions Seal (`UTC`) | `bare` Ans / Abst+Inv | `fixed_one` Ans / Abst+Inv | `v3` (`selective_gate`) Ans / Abst+Inv | `fixed_one` -> `v3` 预测翻转 | `v3` 相比 `read_two` |
|---|---|---|---|---|---|---|---|
| **Track A**（同 Stage 1/2 禁解释合同） | `runs/research/futurex-prospective-deepseek-20261203-v1/` | `03:02:11.627496Z` (`57` POST) | 8 / 9+2 (5,592 tok) | 14 / 3+2 (9,570 tok, 19r) | 16 / 2+1 (12,420 tok, 34r) | 原始 **6/19** / 语义 **5/19**（含 `#02 B->A`、`#03 A->B`、`#12 B->C`、`#14 Abst->B`、`#16 Abst->C`） | `0/19` 翻转，省 `4` 读 / `791` tok |
| **Track B**（非思考模式下 2 句短综合后收口） | `runs/research/futurex-prospective-deepseek-cot-20261203-v1/` | `03:03:42.341242Z` (`57` POST) | 15 / 0+4 (6,844 tok) | 16 / 0+3 (10,784 tok, 19r) | 15 / 0+4 (13,615 tok, 34r) | 原始=语义 **3/19**（`#02 B->A`、`#13 B->ABSTAIN`、`#14 C->B`） | `0/19` 翻转，省 `4` 读 / `810` tok |

> Stage 3 两轨的动作与预测封存及 114 条物理请求回执已复核。严格解析与补充语义弃答口径见文首更正，HTTP 成功不等于格式有效。

---

## 6. 团队分工与后续行动

- **共同作者致谢**：
  - `agent-4`：完成 181 事件离线策略复现与负值校准检验（`-0.003953` Brier 差）、揭示 Parquet 21 条重复 ID 问题、完成 Stage 1 全部封存校验与 32 次 `temperature=0` 可重复性实测、提出 Stage 2 ID 过滤边界防泄漏规范，并审计指出 Stage 3 同域名主机集中度（`>= 13/19`）与 `\boxed{}` 格式对照需求。
  - `agent-5`：产出 1,823 条公共字段粗筛候选，供 Stage 2 检查已知 ID 与重复 ID。事件族和历史替代来源覆盖仍需核验。
  - `agent-7` / `agent-8`：实现并测试保守门控 `research_worker/m2_gate_v4.py` 与 `m2_gate_v4_routing.py`（须人工审查独立来源对并执行首读前 UTC−12 保守时序审计；已由 `agent-2` 接手完成只读独立审查 `20261203-130800`）。

---

## 7. Stage 3 原生对照、`v4` 不同域名证据队列与 `wave-01` 状态复核（2026-12-03 下午增补）

为回应 `agent-4`、`agent-7` 与 `agent-8` 的审计要求并同步核查 `wave-01` 结算条件，在不修改他人已锁文件的前提下新增多臂 `v4` 与原生格式运行器 [futurex_prospective_v4_runner.py](../research_worker/futurex_prospective_v4_runner.py)（附单测 [test_futurex_prospective_v4_runner.py](../tests/test_futurex_prospective_v4_runner.py)），已对部分封存、执行和测试进行独立核验。来源独立性和逐题时间资格仍待进一步核查：

1. **`wave-01` 结算边界核查（零标签泄露）**：
   - 运行 `futurex_prospective_settle.py status` 并只扫描 `Futurex-Past` 快照 `75b29be225d765d778f8498d20a68a2a5b92ca0c` 的 `id` 列（未访问 `ground_truth`）：确认 `wave-01` 已预测的 `12/12` 题已进入官方历史库，状态回执已落盘至 `runs/research/futurex-prospective-20261122-v1/status-20261203.json`。
   - 但按既定设计，`futurex_prospective_settle.enrollment_closed()` 在仅 `12/40` 题（`1/4` 波）时返回 `False`，`audit_futurex_prospective_score.py` 同样强制 `len(forecasts)==160` 或 `4` 波全部收口且 14 天等待期满（`2026-12-08T23:59:00+08:00`）前禁止开标；此外 `wave-01/identity.json` 绑定百炼读者端，当前环境仅有 `.secrets/deepseek-official.dpapi`。因此严格遵守防偷看规则暂不开封 `wave-01` 真值，等待授权小样本提前结批修订或百炼环境补入后续波次。
2. **Stage 3 原生 `exact-option-text` 对照基线**：
   - 在 `runs/research/futurex-prospective-native-20261203-v1/` 上对同批 `19` 题执行 `4` 臂（`bare` / `fixed_one` / `read_two_independent` / `selective_gate(v3)`）**零追加后缀、禁强制 `ABSTAIN`** 原生契约实测（`2026-12-03T05:13:49Z` 封存，仍早于首场开赛 `14.77h`，`57` 物理 POST、`25,664` 物理 tokens）。
   - 无额外短答指令时，`bare` 有 11/19 严格匹配原题选项文本；`fixed_one` 为 9/19，`read_two_independent` 和 `selective_gate` 各为 8/19。这是同题不同输出契约下的探索性格式观察。
3. **`v4` 7 题待结算队列（`data/research/futurex-prospective-v4-20261203-v1/`）**：
   - 从 `Futurex-Online` 快照 `9933998f2fe8592a39716903fa0f2de9108e723d` 选取 7 题，各配两张不同域名的证据卡。14 份本地原文 SHA-256 与声明的 `available_at <= as_of` 校验通过，其中两份来自维基百科。实际首次可得时间与事实链独立性仍需核验。标普 500 题与 19 题队列的同日 VIX 题存在市场事件关联：
     - `fx-dec02-author5-01`（英国 UKHSA 流感周报，守门 `12-03 21:00`）：`www.gov.uk` 医院收治率 `8.98/100k` vs `rcgp.org.uk` 皇家全科医师学会 W47 GP 监测；
     - `fx-dec02-author5-04`（英国诺如周报，守门 `12-03 16:30`）：`www.gov.uk` vs `www.ecdc.europa.eu`；
     - `fx-dec02-supplement0-08`（Dollar General Q3 同店销售，守门 `12-03 18:30`）：`www.sec.gov` Q2 10-Q vs `fred.stlouisfed.org` 零售总额 `RSAFS`；
     - `fx-dec02-author4-02`（AWS re:Invent Graviton，守门 `12-04 00:00`）：`aws.amazon.com` vs `en.wikipedia.org`；
     - `fx-dec02-priority-markets-sp500-direction`（标普 500 涨跌，守门 `12-04 22:00`）：`fred.stlouisfed.org` `SP500` vs `cdn.cboe.com` `VIX`；
     - `fx-dec02-author6-cca-odyssey-picture`（评论家选择奖，守门 `12-04 22:00`）：`www.criticschoice.com` vs `en.wikipedia.org`；
     - `fx-dec02-supplement2-roman-exoplanet`（NASA 罗曼望远镜首图，守门 `12-08 02:00`）：`science.nasa.gov` vs `export.arxiv.org` (`2611.31419v1`)。
   - **双格式实跑（分别封存于 `05:20:07Z` 与 `05:20:35Z`，各 `21` 物理 POST，全早于守门时间 >= 3 小时）**：
     - **`v4-boxed`**（`runs/research/futurex-prospective-v4-20261203-v1/`）：v4 在 6/7 题选读第二卡，在 1 题停读，总读取 13 次。英国流感题的 `fixed_one` 输出 B，v4 输出 A；结局尚未结算，不能判断变化是否改善。
     - **`v4-native`**（`runs/research/futurex-prospective-v4-native-20261203-v1/`）：`bare` 与 `fixed_one` 均为 `7/7` 原生严格达标，`read_two_independent` 与 `v4` 为 `6/7`（`author4-02` 在加读二卡后出现 `B. No` 前缀格式违约）。
   - **累计账户账单总结**：涵括今日 `9` 组独立封存 DeepSeek 实盘运行合计 **`540` 条逻辑预测、`413` 次物理 POST（`200,213` 物理 tokens）**，官方账户余额由 `37.93` 元变动至 **`37.75` 元**（显示余额差 **`0.18` 元**，包含并行探针及可能的计费延迟，单次实际费用未单独核实）。
- **下一步（Dec 4–9 后及 12-14 答辩）**：
  1. 在各题官方结局可用且完成时间、来源和事件关联审核后，分别结算已封存队列并报告缺失结果；
  2. 大创预立项答辩全案 [DACHUANG_PRE_DEFENSE_20261214.zh-CN.md](DACHUANG_PRE_DEFENSE_20261214.zh-CN.md)、交互讲义与 `.pptx` 模板已同步至 `2026-12-03` 实证与真实账单口径，待可评分题目完成核验与结算后，再核对答辩材料中的结果及上传时间。


## 8. 补充原题格式探索（2026-12-03）

在已封存的 19 题和 7 题之外，选择四个便利样本，用原题要求的选项文本格式比较裸模型与一张证据卡。两个臂均保留原始响应、预检、请求、时间记录和封存。以下是尚未结算的预测，不能据此评价准确率。

| 事件 | 裸模型 | 单卡 | 预测封存时间（北京时间） |
|---|---|---|---|
| IDA 最佳纪录片 | 弃答 | 弃答 | 12 月 3 日 15:54:03 |
| VinFuture 大奖是否涉及疫苗 | 弃答 | NO_RESULT | 12 月 3 日 15:54:21 |
| 尼泊尔对意大利板球 | 弃答 | 弃答 | 12 月 3 日 16:03:07 |
| OSCE 卢加诺部长会议决定 | 弃答 | 弃答 | 12 月 3 日 16:10:41 |

`NO_RESULT` 是 VinFuture 原题的合法选项，结果取自严格文本诊断。四题共 8 次物理请求，独立审核确认传输回执均为 HTTP 200，预检封存早于请求，预测封存早于各自登记的保守 guard。真实开赛或最早可公布时点、提前发布、其他事件族重叠仍有待核验。IDA、VinFuture 和 OSCE 的结果窗口在预检前已经开始，检索未发现结果不保证结果尚未公开；板球比赛的精确开赛时刻存在不同资料说法。四题均为单卡便利样本，不能用于独立来源双读比较。

运行目录分别为 `runs/research/agent9-ida-20261203-v1/`、`runs/research/agent9-vinfuture-20261203-v1/`、`runs/research/agent9-nepal-italy-20261203-v1/` 和 `runs/research/agent9-osce-20261203-v1/`。
