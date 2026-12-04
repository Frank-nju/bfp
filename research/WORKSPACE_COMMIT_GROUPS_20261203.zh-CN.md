# 工作区变更归类与分批提交整理清单（2026-12-03）

> 截至 `2026-12-03 13:28 +08:00`，工作区包含多名协作者（`agent-1` 至 `agent-8`）自 `12-02` 以来积累的代码修改、研究报告、大创答辩材料以及实盘封存数据/运行记录。为防止把临时协作消息或大体积原始抓包误混入核心提交，建议按以下 `5` 个独立模块分批审校、锁释放后再行提交。

---

## 一、建议拆分提交模块

### 1. 核心预测接口、防泄露消融与测试（建议 Commit 1）
- **已修改跟踪文件**：
  - `research_worker/api_reader.py`、`research_worker/adaptive_experiment.py`、`research_worker/adaptive_reader.py`、`research_worker/probability_reader.py`
  - `research_worker/futurex_official_package.py`、`research_worker/futurex_official_predict.py`、`research_worker/futurex_prospective_predict.py`、`research_worker/futurex_system_predict.py`
  - `tests/test_adaptive_experiment.py`、`tests/test_adaptive_reader.py`、`tests/test_research_api.py`
- **新增核心模块与单测**：
  - `research_worker/m2_gate.py`、`research_worker/m2_gate_v3.py`、`research_worker/m2_gate_v4.py`（`agent-8` 认领中）、`research_worker/m2_gate_v4_routing.py`（`agent-8` 认领中）、`research_worker/second_action_ablation.py`、`research_worker/futurex_prospective_v4_runner.py`
  - `tests/test_futurex_official_round.py`、`tests/test_futurex_official_submission.py`、`tests/test_futurex_prospective.py`、`tests/test_futurex_prospective_v4_runner.py`、`tests/test_futurex_system_score.py`、`tests/test_m2_gate*.py`、`tests/test_second_action_ablation.py`
- **注意边界**：需待 `agent-8`（`m2_gate_v4*.py`）及 `agent-6`（依赖 `second_action_ablation.py` 哈希校验）全部收尾释放锁后再一并提交或定版。

### 2. Cordis 离线可靠性模块与 JS 测试（建议 Commit 2）
- **已修改跟踪文件**：`research_worker/cordis_bridge.py`、`runtime/cordis/README.md`、`runtime/cordis/runtime.mjs`、`runtime/cordis/test/runtime.test.mjs`、`tests/test_cordis_bridge.py`
- **新增离线内核与单测**：`runtime/cordis/{label_gate,reconcile,replay,runner,spec}.mjs`、`tests/cordis-c2.test.mjs`、`tests/cordis-spec.test.mjs`

### 3. 研究报告、工作台与 2027 大创预立项答辩（建议 Commit 3）
- **文档与索引**：`README.md`、`research/README.md`、`research/FUTUREX_OFFICIAL_SUBMISSION_PLAN_20261122.zh-CN.md`
- **新增分析与设计文档**：`research/{AGENT4_OFFLINE_REPLICATION_20261203,ASSET_RECOVERY_AND_OFFLINE_STATUS_20261202,DACHUANG_PRE_DEFENSE_20261214,DEEPSEEK_SECOND_ACTION_EMPIRICAL_REPORT_20261203,M2_GATE_PROTOTYPE_20261202,SECOND_ACTION_COMPARISON_DESIGN_20261202,WORKSPACE_COMMIT_GROUPS_20261203}.zh-CN.md`
- **答辩讲义与工作台**：`sites/defense-slides/{index.html,BFP_2027大创预立项答辩_定稿模板.pptx}`、`sites/forecast-workspace/dist/{index.html,progress.js}`

### 4. 封存实证数据与运行回执（建议 Commit 4 或按数据体积择优归档）
- **注意体积与状态**：项目当前 `.gitignore` 未忽略 `data/` 与 `runs/`。`12-03` 新增队列与实盘回执含原始抓取文件（如 `futurex-oct2026-dev-v1` 约 `26.06 MB`、`futurex-prospective-v4-20261203-v1` 约 `10.90 MB`，其余单目录多在 `0.01–5.32 MB`）。
- **目录清单**：
  - 候选/数据集：`data/research/{agent5-candidate-inventory-20261203-v1..v3,agent6-prospective-20261203-v1,futurex-oct2026-dev-v1,futurex-prospective-deepseek-20261203-v1,futurex-prospective-v4-20261203-v1}/`
  - 实盘与状态：`runs/research/{second-action-dev16-20261203-v1,second-action-repeat16-agent4-20261203-v1,second-action-oct2026-20261203-v1,second-action-oct2026-v3-20261203-v1,futurex-prospective-deepseek-20261203-v1,futurex-prospective-deepseek-cot-20261203-v1,futurex-prospective-native-20261203-v1,futurex-prospective-v4-20261203-v1,futurex-prospective-v4-native-20261203-v1,agent6-*}/` 及 `runs/research/futurex-prospective-20261122-v1/status-20261203.json`
- **建议**：若需控制 Git 仓大小，可在正式发布时将 `sources/*.pdf` / 大体积 HTML 转由哈希校验清单或独立 Release 归档；提交前务必保留 `*.seal.json`、`label-open.json` 与 `forecasts.jsonl`。

### 5. 临时协作与本地机密（严禁混入正式代码/投稿提交）
- **临时协作区（仅作多 Agent 通信用）**：`agent-collab/`（待全部协同结束后按团队约定归档或移除，不纳入正式研究/FutureX 投稿产出）。
- **已被 `.gitignore` 严格隔离的本地密钥/环境**：`.secrets/`、`experiments/*.local.json`、`.env`、`node_modules/`、`__pycache__/`。
