# FutureX 四组前瞻盲测首波记录

北京时间 2026-11-22 00:32。截至首次封存已完成 **12 / 40** 道。四组均使用北京时间 **2026-11-22 00:23:07** 的共同信息截止。依据一手排期给每题设最早可能公开结果的时点，四组记录均在该时点前封存，最小提前量约 9 分 56 秒。本记录的实验状态为等待新题、等待结算，尚无预测得分。[事前设计](FUTUREX_PROSPECTIVE_FOUR_ARM_DESIGN_20261122.zh-CN.md) · [首波封存](../runs/research/futurex-prospective-20261122-v1/wave-01/predictions.seal.json)

首波固定官方 Futurex-Online 数据提交 `decb8913e9e8d3e2dd348e9a49748683fed750a0`。18 道还没到题面截止的单选候选中，6 道经时间或来源检查排除，包括截止前已开赛、报告已发布或已宣布延期、官方赛程与题面冲突。此前已预测过的 Analog Devices 题在选样时去掉。纳入 6 道体育、6 道非体育题，共准备 31 张候选卡。固定和完整组均走相同底模及短答规则，完整组由冻结控制器决定使用读卡和核验动作。[官方快照](https://huggingface.co/datasets/futurex-ai/Futurex-Online/tree/decb8913e9e8d3e2dd348e9a49748683fed750a0) · [选样登记](../data/research/futurex-prospective-20261122-v1/wave-01/registration.json)

| 组别 | 有效作答 | 明确弃答 | 确认失败或交付未知 | 读卡数 | 工具动作 | 已知 tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 裸模型 | 4 | 7 | 1 | 0 | 0 | 2,728 |
| 固定读一份 | 11 | 1 | 0 | 12 | 12 | 4,630 |
| 固定读两份 | 12 | 0 | 0 | 24 | 24 | 6,071 |
| 完整 BFP | 10 | 2 | 0 | 12 | 24 | 5,761 |

48 条逻辑请求中有 47 条收到 HTTP 200 并返回同一个指定模型，另有 1 条裸模型请求在来源复核暂停时交付情况未知，未重发。已知用量 19,190 tokens，按百炼未折扣闲时价约 0.020 元，另有一次交付未知的调用成本无法核对。完整组比固定两份少读 12 份，已知 tokens 少 310。12 道题完整组都选了与固定一份相同的卡，增加 12 次核验和 1,131 tokens。这些计数暂时无法判断核验是否让预测变准。[中断记录](../runs/research/futurex-prospective-20261122-v1/wave-01/dispatch-interruption.json) · [独立执行审计](../runs/research/futurex-prospective-20261122-v1/wave-01/independent-execution-audit.json) · [百炼定价](https://help.aliyun.com/zh/model-studio/model-pricing)

爱尔兰橄榄球题的两张卡由带日期的官方发布页支持，但本地直接抓取结果为空，封存的核验动作仍把空文件哈希计为吻合。保留预测和时间资格，结算另做剔除该题的敏感性分析。[来源质量更正](../data/research/futurex-prospective-20261122-v1/wave-01/sports-source-quality-ireland.json)

后续批次在封存前拒绝把空抓取或网页转录标成直接抓取，并保存实际筛选时间。独立审计按前序封存用量复算剩余额度、登记哈希选题和排除原因。超额候选的合成测试及首波离线复核均已通过。[后续封存程序](../research_worker/futurex_prospective_predict.py) · [跨批次审计程序](../research_worker/audit_futurex_prospective.py) · [首波原版封存程序](../data/research/futurex-prospective-20261122-v1/wave-01/frozen-runner/futurex_prospective_predict.py)

结算程序将把评分、官方标签快照和各批预测封存写入同一份校验清单，并从已封存的动作直接核对所读材料是否相同。40 道题的合成测试走通了评分与封存。独立审计另用合成数据复现了标签不全、用量未知和按事件重抽的情形，并确认首波当前状态无法提前进入评分。[结算程序](../research_worker/futurex_prospective_settle.py) · [独立评分审计](../research_worker/audit_futurex_prospective_score.py)

已启动官方快照检查。首波最后一个题面结算在北京时间 11 月 24 日 23:59，官方页面当轮榜单更新时点为 11 月 26 日 24:00。40 题的确认性比较仍需后续官方周次的合格新题。入组完成前，进度检查只读取官方版本元数据，保持结局隔离。[当轮官方说明](https://huggingface.co/datasets/futurex-ai/Futurex-Online/blob/decb8913e9e8d3e2dd348e9a49748683fed750a0/README.md) · [无标签状态回执](../runs/research/futurex-prospective-20261122-v1/first-wave-status.json)
