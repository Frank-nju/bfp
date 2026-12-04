# FutureX 下一轮正式投稿执行记录

2026-11-22。下一轮发布后，用冻结的 BFP 控制器和 DeepSeek V4.1 Flash 跑官方完整题单，并在该轮规定的截止前邮件提交。官方允许同一提交者在同一轮将四种方法分别收录时，按官方要求交四份。官方限制一组，或到投稿前仍未确认四组规则时，先提交完整 BFP，保留本地四组盲测及独立结算。[官方投稿说明](https://futurex.live/) · [官方题单与当轮规则](https://huggingface.co/datasets/futurex-ai/Futurex-Online)

## 投稿资格和材料

- 官方题单发布后，核对该轮 README、提交截止与题目时间。固定题库 commit，原始 Parquet 与官方 LFS 哈希一致，JSONL 保留原题、原顺序和每个官方 ID。当前公开轮次是 11 月 18 日至 24 日，投稿已经截止。等真正的新周次更新。[当前轮固定公告](https://huggingface.co/datasets/futurex-ai/Futurex-Online/blob/decb8913e9e8d3e2dd348e9a49748683fed750a0/README.md)
- 每题用同一截止的资料池。对于可核对未公开结果的题，先准备最多三张可追溯候选卡，再由 BFP 决定读卡、核验、计算或停读，最后基于原题及实际读取的信息作答。核实材料不足时保留空池。题目的实际结果已公布或时间资格无法核对时，保留该 ID 并明确记录弃答原因。
- 整轮覆盖官方原题的选项、数值、排名和其他原生输出。预测失败、明确弃答或未过时间资格的题导出空字符串，保留内部原始回执。每个已经确认参与投稿的条件必须有完整官方题单的一对一记录。先跑完整 BFP。获准多组时，四组用同一冻结题单、资料与截止，已经封存的有效 BFP 结果直接复用。
- 本地比较继续按既有登记入组。官方整轮含开放题，按其当轮规则测评。本地短答比较只对已登记合格题计算四组配对得分、弃答和成本。[本地四组事前设计](FUTUREX_PROSPECTIVE_FOUR_ARM_DESIGN_20261122.zh-CN.md)

## 邮件与回执

官方要求附件为 JSON 或 JSONL，逐题仅提交 `id` 和 `prediction`。邮件发至 `FutureX-ai@outlook.com`，注明官方题库 commit、底模、框架和组织。组织沿用上次报名中的 `Individual`。本地封存保存题目、证据、模型回执、时间和费用。发送前重新核对最新官方题库版本、当轮截止、文件哈希和附件。邮件发送回执、主办方确认和实际榜单分数分别记录。[上次发件记录](../outputs/submission-bare-20261111/submission-receipt.json)

官方公开说明尚未明确同一提交者能否用同一底模分别登记裸模型、固定一份、固定两份与完整 BFP。11 月 22 日已从南大邮箱向官方发出询问信，主题为 `FutureX weekly submission question — four configurations`，邮箱显示发送成功。邮件询问四组能否分别收录和评分，以及四份 JSONL 应合发还是分开发。收到回复后记录邮件 ID 或公告版本及原文依据，再决定提交组合。

## 运行入口与验证

从仓库根目录运行。题单开放后才创建下一轮正式目录，并为全部官方 ID 核对时间资格、准备 `packets/`。如果官方只允许单组，默认运行和打包完整 BFP。

```powershell
$py = ".\.venv\Scripts\python.exe"
$snapshot = "data/research/futurex-official-next"
$run = "runs/research/futurex-official-next/full"
$package = "outputs/research/futurex-official-next/full"
& $py -m research_worker.futurex_official_round status
& $py -m research_worker.futurex_official_round capture --out $snapshot
& $py -m research_worker.futurex_official_round verify --data $snapshot
& $py -m research_worker.futurex_official_predict plan --data $snapshot --out $run --arms full
& $py -m research_worker.futurex_official_predict predict --out $run --live
& $py -m research_worker.futurex_official_package --data $snapshot --run $run --out $package
```

若拿到本轮可分别收录四组的书面确认，可以用第一组已封存的 `inputs/` 规划剩余条件，然后将各自封存目录传给打包程序。四组打包需 `--arms all --organizer-confirmation` 指向带原文依据的授权记录。

已用关闭轮次的官方 80 道原题做离线试验，核对选项、数值、排名、有序名单及名称的格式覆盖，并模拟了整轮 BFP 与其余三组的请求、封存和打包。截止门槛、重复 ID、历史题单与四组许可由实际代码校验。当前下一轮尚未发布，正式模型调用和提交都待新题开放。[轮次抓取](../research_worker/futurex_official_round.py) · [推理入口](../research_worker/futurex_official_predict.py) · [投稿打包](../research_worker/futurex_official_package.py)

## 2026-12-02 原生格式适配与离线回归整合

- 截至 2026-12-02 核对，官方 12 月 2 日轮次（commit `d57f320638fdbfa1c221864d4688e18d0e19817f`，80 题，投稿截止北京时间 `2026-12-03 00:00`）已开放；因当前工作树为纯源码归档，缺少 `controller-final`、API 配置及本地凭据，且本机终端访问外部端点存在限制，目前未执行真实模型预测或邮件发送。
- [futurex_official_predict.py](../research_worker/futurex_official_predict.py) 已完成原生格式适配：`typed_contract` 与 `parse_native` 支持选项原文（无字母前缀）、保序有限 JSON 数组（`ranking`/`set`）、有限 JSON 数值（保留整数/浮点并拒 `NaN`/`Infinity`/下溢）及题面明确声明的缺省标记（如 `VOID`、`NO_OFFICIAL_VALUE`、条件句中引号声明的 fallback，与 `ABSTAIN` 弃答分开）。
- [futurex_official_package.py](../research_worker/futurex_official_package.py) 已升级为按规范 JSON 编码复核封存回执与原值（拦截类型漂移如 `0` 变 `false`），允许导出原生 `list`、`int`/`float` 和精确字符串。
- 离线回归测试已全量补齐：[test_futurex_official_submission.py](../tests/test_futurex_official_submission.py)（含 80 题模拟路由、mock 响应、封存打包与防篡改校验，5/5 通过）与 [test_futurex_official_round.py](../tests/test_futurex_official_round.py)（快照抓封、规则解析与哈希校验，3/3 通过）。新代码下正式运行须重新冻结计划，旧封存仍由其对应历史代码版本处理。
