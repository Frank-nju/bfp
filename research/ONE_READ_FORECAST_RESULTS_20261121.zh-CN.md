# 已经看到竞争格局，多读一份材料还能让预测更准吗？

**两批新事件上，普通 RL 的 Brier 点估计都最低，但改善很小，区间都跨零。** 2026 年的主评估覆盖 31 个周末，普通 RL 相对不读改善 0.00029。1995–1999 年独立复验覆盖 255 个周末，改善 0.00125。配对 RL 两批的 Brier 都略高于普通 RL，未达到事前设定的优势标准。[事前设计](ONE_READ_FORECAST_DESIGN_20261121.zh-CN.md) · [近期评分](../runs/research/one-read-forecast-20261121-v2/recent/evaluation/score.json) · [历史复验评分](../runs/research/one-read-forecast-20261121-v1/archive/evaluation/score.json)

![两批样本上三种读取方式相对不读的 Brier 差。六项 95% 影片聚类区间均跨过零。](../runs/research/one-read-forecast-20261121-v2/recent/evaluation/one-read-brier.png)

## 四组怎样做同一次预测

在一个北美票房周末结束后，预测本周冠军下周能否卫冕。每个周末分别做两次预测，一次知道本周冠军是否已经连冠，一次知道全市场票房环比处于大跌、平稳或大涨。两次都能看到当前冠军对第二名的票房领先幅度，以及两片各自上映了多久。四组在同一个周末、同一个视图下先给出同一概率 `p₀`。近期 258 个拟合周末的 516 个视图复现上一轮直接预测模型，最大概率差为 3.61e−16。[上一轮直接预测实验](FILM_CONTEXT_RESULTS_20261120.zh-CN.md) · [读前预测复现回执](../runs/research/one-read-forecast-20261121-v2/recent/prior_reproduction.json)

不读组直接提交 `p₀`。另外三组先各选一张卡，读到内容后才更新 `p₀`。A 卡告知当周前十影片的市场票房占比是否达到训练阈值。B 卡告知上榜影片数比上周增加、持平还是减少。C 卡告知从上上周到上周是否换过冠军。读后更新量来自早期拟合事件中同一已知状态、同一卡值下的预测残差，分母加 10 缩向零。两种 RL 在策略训练期有相同模型结构、总状态曝光和读取预算，差别在于配对 RL 每步恰好同时看两个视图。固定策略从同一策略训练期选一张卡，此后一直读该卡。[概率预测器与读后更新](../research_worker/one_read_forecast_reader.py) · [四臂实验代码](../research_worker/one_read_forecast_experiment.py)

| 分区 | 近期主评估 | 历史复验 |
|---|---|---|
| 读前及读后预测器拟合 | 2009–2013 年，258 周末 | 1990–1992 年，105 周末 |
| 选读策略训练 | 2014–2019 年，306 周末 | 1993–1994 年，102 周末 |
| 固定、普通、配对各臂每个种子的训练读后评分数 | 22,032 | 7,344 |
| 独立评估 | 2026 年，31 周末，20 部冠军影片 | 1995–1999 年，255 周末，155 部冠军影片 |
| 卫冕场次 | 11 | 95 |

训练和推断进程读取独立的盲输入目录。评估时，写入并封存 `p₀` 和四组动作，然后打开三份卡的取值，生成所选卡的 `p₁` 和核验用的反事实概率。近期 186 条、历史 1,530 条逐种子视图记录均通过预测封存后再评分；每个事件仍只作为一个独立观测。所有读取组每次推断各读一张，不读组实际读零张。[近期读前与选材封存](../runs/research/one-read-forecast-20261121-v2/recent/evaluation/actions.seal.json) · [历史读前与选材封存](../runs/research/one-read-forecast-20261121-v1/archive/evaluation/actions.seal.json)

## 多读一份的实测增量

下表 Brier 先按周末对视图和三个种子求平均，再对周末等权平均。Δ 是该组 Brier 减不读 Brier，负值表示改善。区间按冠军影片整簇重抽 4,000 次。正确率以 50% 为分类阈值，在相同视图和种子层级计数。

| 组别 | 2026 Brier | 2026 Δ［95% 区间］ | 1995–1999 Brier | 1995–1999 Δ［95% 区间］ |
|---|---:|---|---:|---|
| 不读 | 0.20148 | — | 0.23370 | — |
| 固定选读（近期 A，历史 B） | 0.20198 | +0.00050［−0.00650, +0.00795］ | 0.23605 | +0.00235［−0.00214, +0.00680］ |
| 普通 RL | **0.20119** | −0.00029［−0.00456, +0.00508］ | **0.23245** | −0.00125［−0.00545, +0.00329］ |
| 配对 RL | 0.20136 | −0.00012［−0.00444, +0.00511］ | 0.23314 | −0.00056［−0.00456, +0.00376］ |

| 比较 | 2026 Δ［95% 区间］ | 1995–1999 Δ［95% 区间］ |
|---|---|---|
| 配对减普通 RL | +0.00017［−0.00057, +0.00108］ | +0.00070［−0.00046, +0.00182］ |
| 配对减固定选读 | −0.00062［−0.00712, +0.00581］ | −0.00290［−0.00831, +0.00291］ |

独立的连续八事件块重抽对上述各项也都给出跨零的区间。近期不读、固定、普通与配对的正确率依次为 74.19%、75.81%、74.19%、74.19%；历史复验依次为 62.94%、59.22%、62.09%、62.03%。近期固定组选到 A 后跨过 50% 阈值的少数预测使其正确率提高，给真实结果的平均概率质量略降。[逐事件、逐初始事实、逐种子的分数及时间块重抽](../runs/research/one-read-forecast-20261121-v2/recent/evaluation/score.json) · [历史对应分数](../runs/research/one-read-forecast-20261121-v1/archive/evaluation/score.json)

## 哪些读卡更新起作用

近期普通与配对 RL 都有 17/31 个周末的平均 Brier 得到改善。两组读后概率相对读前的平均绝对变化约 **2.5 个百分点**，但有利和不利的更新在总体上相抵。配对 RL 换到另一个初始视图时有 48.39% 的决策改选，普通 RL 为 46.24%。历史对应比例为 54.12% 和 53.07%。更频繁的改选在这两批事件上没有转化成更低的 Brier。

在 2026 年 2 月 20–22 日周末，《GOAT》以约 1,686 万美元排名第一，《Wuthering Heights》以约 1,400 万美元排名第二，两片都在上映第 2 周。在“本周冠军刚换片”这个视图，读前模型给出 **7.62%** 的卫冕概率。种子 19 的普通 RL 读了上榜影片数的变化，更新到 **3.93%**；配对 RL 和固定选读查看前十影片票房占比，更新到 **3.15%**。冠军随后换片，两次更新方向都正确。此例取近期种子 19 普通与配对首次选卡不同的记录。[当周榜单](https://www.boxofficemojo.com/weekend/2026W08/) · [次周榜单](https://www.boxofficemojo.com/weekend/2026W09/)

根据三个卡值各自的封存预测，可以测出当前读后模型在同一预算内的事后可达分数。每个周末、每个视图都知道结局再选卡，Brier 可达 **0.17653**（近期）和 **0.18835**（历史）。若事后在每批挑一张固定卡，则近期 B 卡的点估计为 0.19287，早期 C 卡为 0.23294。训练冻结的固定策略分别选了 A、B。这个诊断表明材料在部分事件中确实能补充预测，事前策略从这些机会中提取到的平均收益远小于事后空间。事后规则仅用于诊断，因为实际选材时结局未知。[逐题反事实和实际预测](../runs/research/one-read-forecast-20261121-v2/recent/evaluation/predictions.jsonl) · [历史逐题反事实](../runs/research/one-read-forecast-20261121-v1/archive/evaluation/predictions.jsonl)

## 数据覆盖与盲评核验

近期使用目标周日不晚于 2026 年 11 月 15 日的锚点，排除了过去研究使用的事件及不满足四个连续标准周末的事件。31 个合格候选全部纳入。最近周榜原始 HTML 请求返回 503，改从同一 Box Office Mojo 页面获取可复核转录，前两片的两个 release 链接均逐页核对。首次转录有 22 页缺失日期标题，临时版的 9 个事件已封存、未评分。补齐同源日期标题后，以相同的训练封存输出正式 31 事件结果；原 9 个事件的 54 行预测与正式版本逐行一致。[近期数据清单](../data/research/one-read-forecast-20261121-v2/recent/manifest.json) · [正式预测封存](../runs/research/one-read-forecast-20261121-v2/recent/evaluation/prediction.seal.json) · [首次盲预测封存](../runs/research/one-read-forecast-20261121-v1/recent/evaluation/prediction.seal.json)

历史复验的拟合期有 153 个候选。39 张周榜在有限重试后仍不可取，另 9 张榜单不足两名，拟合使用其余 105 个事件。历史评估有 257 个合格候选，排除仅列一名的 2 张周榜后使用 255 个。对因直接请求失败而采用的周榜转录，历史队列核对了榜单中的冠军名与年表，保留来源条目号。另做了一项事后敏感性检查，去除年表当周上榜影片少于 10 部的 14 个周末后，普通 RL 与不读差为 −0.00149［−0.00554, +0.00283］，各组的预登记判定一致。[历史数据清单](../data/research/one-read-forecast-20261121-v1/archive/manifest.json) · [历史评估排除记录](../data/research/one-read-forecast-20261121-v1/archive/eval.seal.json) · [榜单覆盖敏感性](../runs/research/one-read-forecast-20261121-v1/archive/evaluation/source-coverage-sensitivity.json)

正式评估的 286 个周末中，275 个周末的前两名转录未显示源站的估计标记，另 11 个周末的前两名均明确为非估计。本轮观测不到明确的估计标记，因此按“剔除明确估计”重算并不改变分母。回溯榜单可核对观察日期与票房字段，原始发布时间、数值版本和未显示的估计状态仍未知。[近期来源记录](../data/research/one-read-forecast-20261121-v2/recent/source-detail.eval.json) · [历史来源记录](../data/research/one-read-forecast-20261121-v1/archive/source-detail.eval.json)

## 复现

独立复核从源榜单逐期重建排期和特征，重算两套预测器的系数及各 35 个读卡残差单元，并重放两批全部训练轨迹和 6,864 个策略决策。它按预登记种子独立复算影片聚类和时间块区间，核对四组评分。另用空运行目录重新执行训练、推断和评分，两批读后模型、策略检查点、训练轨迹、选材记录、概率与逐事件评分均逐字节复现。全部 213 项 Python 测试通过。[近期独立复核](../runs/research/one-read-forecast-20261121-v2/recent/independent-audit.json) · [历史独立复核](../runs/research/one-read-forecast-20261121-v1/archive/independent-audit.json)

使用封存的盲输入目录和未使用的运行路径。训练和预测都结束后，评分进程才使用数据保管目录里的评估结局。切换两组变量可重放另一队列。

```powershell
$py = ".\.venv\Scripts\python.exe"
$cohort = "recent"
$version = "v2"
# 历史复验使用 $cohort = "archive" 和 $version = "v1"
$blind = "runs/research/one-read-blind-20261121-$version/$cohort"
$data = "data/research/one-read-forecast-20261121-$version/$cohort"
$run = "runs/research/one-read-forecast-replay/$cohort"
& $py -m research_worker.one_read_forecast_experiment train --data $blind --run $run --cohort $cohort
& $py -m research_worker.one_read_forecast_experiment predict --data $blind --run $run --cohort $cohort
& $py -m research_worker.one_read_forecast_score --data $data --run $run --cohort $cohort
& $py -m research_worker.audit_one_read_forecast --data $data --run $run --cohort $cohort
```
