# BFP 服务器缺失资产交接清单与本地离线状态核查

2026-12-02 · 本清单基于归档提交 `a42ccca` 的代码扫描与实测结果整理，用于在服务器数据回传前明确离线可执行范围，并在数据回传后逐项校验完整性。

## 一、当前本地归档工作区实测状态

当前克隆仅包含版本库跟踪文件；[`.gitignore`](../.gitignore) 排除了 `data/`、`runs/`、`outputs/`、`artifacts/research/`、`config.local.json`、`.env`、`.secrets/`、`.venv/` 与 `node_modules/`。截至 **2026-12-02 19:40**，本地已实测项如下：

| 检查项 | 执行命令 / 条件 | 实测结果 | 阻塞原因 |
| --- | --- | --- | --- |
| 根 Node 单测 | `node --test tests/*.test.mjs` | **43/43 通过** | 无 |
| 研究工作空间校验 | `node sites/forecast-workspace/verify.mjs` | **PASS**（18 篇 / 136 章 / v0.6 规划） | 无 |
| Cordis 运行时测试 | `node --test runtime/cordis/test/*.test.mjs` | **失败**（`ERR_MODULE_NOT_FOUND`） | 缺 `runtime/cordis/node_modules`（本地 pnpm 离线仓库缺少 `cosmokit-1.8.1.tgz`）与 `.venv` |
| Python 全量单元测试 | `python -m unittest discover -s tests -p "test_*.py"` | **254 项中 237 通过、0 失败、17 报错** | 全部 17 项均因缺失被 gitignore 的 `data/research/*` 与 `runs/research/*` 目录 |
| `futurex_official_round` 远程查询 | 终端调用 Hugging Face API | 此前同伴测得 `WinError 10013` | 当前终端进程无直连外部网络权限 |

> 本地系统 Python（`3.13.7`）已安装 `torch`、`numpy`、`pyarrow`、`transformers`、`matplotlib`、`scipy`，缺少 `peft`；如在离线环境下继续使用 LoRA 链路或隔离依赖，需重建 `.venv` 并安装对应包。

---

## 二、待从服务器/原机同步的资产分级清单

### P0：恢复官方投稿、推理与加密凭据（若需执行任何 live 调用）

| 目标相对路径 | 引用模块 | 预期校验锚点 / 用途 |
| --- | --- | --- |
| `runs/research/adaptive-layer-20261112-v1/controller-final/` | `futurex_system_predict.py`、`futurex_prospective_predict.py`、`futurex_official_predict.py`、`audit_futurex_prospective.py` | 控制器参数摘要 `controller_digest` 必须等于 `7c50a8435ec54ade1ccffb09af23c087e44e53b202575eb777e37b22af0bd1d7` |
| `experiments/reader-api.local.json` | `futurex_*_predict.py`、`adaptive_experiment.py` | 本地 OpenAI 兼容端点配置（参考 [reader-api.example.json](../experiments/reader-api.example.json)） |
| `.secrets/`（含 DPAPI 密钥文件如 `aliyun-research.dpapi`） | `api_reader.py` | Windows CurrentUser DPAPI 加密凭据（注：跨机或跨 Windows 用户账号可能无法解密旧 DPAPI 文件，需在目标用户下重新加密写入） |
| `config.local.json` / `.env` | `src/cli.mjs`、`scripts/bare-baseline.mjs` | Node 基线工具配置与环境变量 |

### P1：恢复 Wave-01 前瞻盲测与结算核验（C5）

| 目标相对路径 | 引用模块 | 预期校验锚点 / 用途 |
| --- | --- | --- |
| `data/research/futurex-prospective-20261122-v1/wave-01/` | `futurex_prospective_predict.py`、`futurex_prospective_settle.py`、`audit_futurex_prospective.py` | 含 `registration.json`、`official-online.parquet`、`packets/*.json`、`sports-source-quality-ireland.json` |
| `runs/research/futurex-prospective-20261122-v1/wave-01/` | `futurex_prospective_settle.py`、`audit_futurex_prospective.py` | 含 `actions.seal.json`、`predictions.seal.json`、`forecasts.jsonl`、`identity.json`、`tasks/*.seal.json`、`api-calls/` |
| `data/research/paired-past-20261119-v1/` | `futurex_system_score.py`、`futurex_prospective_settle.py` | 含 `manifest.json`、固定版官方评分器 `official-eval.py`（commit `2626f7a297cd87c73a45408e23af8d838f5b60e5`）及历史基准 Parquet（SHA-256 `a385ef5e6d9f120afcf495450db702ef1e7575e2c21c77b293fc7cba933336bb`） |
| `runs/research/futurex-prospective-20261122-v1/first-wave-status.json` | 文档引用 | 首波无标签元数据状态回执 |

### P2：补齐 17 项 Python 测试依赖与历史回放目录

以下目录缺失直接导致现有 `tests/` 中 17 个用例报 `FileNotFoundError` 或 `ValueError: Previous official British cohort missing`：

1. **只读数据目录（`data/research/`）**：
   - `paired-real-20261119-v1`（2 项测试依赖：`manifest.json`、`protocol.json`）
   - `unread-value-20261119-v1`（4 项测试依赖：`manifest.json`、`reader.json`、`public.eval.jsonl`）
   - `film-context-20261120-v1`（1 项测试依赖：`public.train.jsonl`）
   - `one-read-forecast-20261121-v1`
   - `pairwise-rank-stop-20261121-v1`（2 项测试依赖：`fit.seal.json`、`public.fit.jsonl`）
   - `supervised-gain-20261121-v1`（2 项测试依赖：`provenance.fit.jsonl`、`public.fit.jsonl`）
   - `default-a-20261121-v1`（2 项测试依赖：`provenance.fit.jsonl` 及前序英国锚点汇总）
   - `ac-only-20261121-v1`
   - `c-override-20261121-v1`（1 项测试依赖：`recent/fit.seal.json`）
   - `read-reallocation-20261121-v1`
   - `futurex-system-20261121-v1`（16 题回放）与 `paired-futurex-20261119-v1`、`paired-past-20261119-v1`（历史排除集合 `older_tasks`）
2. **盲测输入与运行目录（`runs/research/` 与 `outputs/`）**：
   - 盲输入目录：`one-read-blind-20261121-v1`、`ac-only-blind-20261121-v1`、`c-override-blind-20261121-v1`、`read-reallocation-blind-20261121-v1`、`default-a-blind-20261121-v1`、`supervised-gain-blind-20261121-v1`、`pairwise-rank-stop-blind-20261121-v1`
   - 历史已封存运行与投稿记录：`futurex-system-20261121-v1`、`futurex-system-format-check-20261122-v1`、`bare-round-20261111`、`outputs/submission-bare-20261111/`

### P3：Node / Python 本地依赖恢复步骤（拿到包源或联网后）

```powershell
# 1. 恢复 Cordis 依赖并运行 Cordis 集成测试
pnpm --dir runtime/cordis install --frozen-lockfile --ignore-scripts
node --test runtime/cordis/test/*.test.mjs

# 2. 若需使用原 .venv 约定路径与 LoRA 模块
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch numpy pyarrow transformers matplotlib scipy peft
```

---

## 三、数据回传前的纯离线可推进工作（2026-12-02 已完成整合）

在服务器缺失文件未回传前，已完成两项不依赖缺失资产与外部网络的离线工作并通过回归验证：
1. **官方投稿原生格式适配与回归测试**（由 `agent-1` 完成）：修复 [futurex_official_predict.py](../research_worker/futurex_official_predict.py) 与 [futurex_official_package.py](../research_worker/futurex_official_package.py) 对选项原文、保序 JSON 数组排名、有限 JSON 数值和题面声明缺省标记（如 `VOID`）的解析打包支持，新增 [test_futurex_official_submission.py](../tests/test_futurex_official_submission.py)（5/5 通过）。
2. **C1 工程契约、M2 对照模块与测试补盲**（由 `agent-2` 完成）：
   - 实现 T01 不可变 `ExperimentSpec` 校验冻结模块 [runtime/cordis/spec.mjs](../runtime/cordis/spec.mjs) 及单测 [tests/cordis-spec.test.mjs](../tests/cordis-spec.test.mjs)（合并根 JS 测试后 47/47 通过）；
   - 实现第二次工具动作对照（`bare` / `fixed_one` / `read_one_verify` / `read_two_independent` / `selective_gate`）路由与配对分析器 [second_action_ablation.py](../research_worker/second_action_ablation.py) 及 [test_second_action_ablation.py](../tests/test_second_action_ablation.py)（2/2 通过）；
   - 补齐 `futurex_official_round.py`、`futurex_prospective_*`、`futurex_system_score.py` 基于临时目录与 mock 传输的纯离线回归测试（[test_futurex_official_round.py](../tests/test_futurex_official_round.py) 3/3、[test_futurex_prospective.py](../tests/test_futurex_prospective.py) 2/2、[test_futurex_system_score.py](../tests/test_futurex_system_score.py) 2/2 通过）。
