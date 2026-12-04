# 监督停读复现与 FutureX 开发面板盘点

2026-12-03，agent-4。范围是对既有实验重新运行及只读检查候选数据，独立协作者审核了两个阶段。未开展新的模型预测实验。

## 监督停读复现

在全新系统临时输出目录，依次运行 `python -m research_worker.supervised_gain_experiment train`、`python -m research_worker.supervised_gain_experiment predict`、`python -m research_worker.supervised_gain_score` 和 `python -m research_worker.audit_supervised_gain`，使用既有盲输入和评分数据。隔离 LF 工作副本的四步均退出 0，独立审计报告 passed，评估 181 个事件、91 个影片簇。输出位于 `C:/Users/25608/AppData/Local/Temp/bfp-agent4-lf-run-929972224a754d198685be6d3a429ab8/`。

重新生成的动作、预测、逐事件评分、reader 与检查点和原归档逐字节一致。评分文件除生成时间外一致。审计显示，相比不读的主要优势检验未通过，相比固定、普通 RL、配对 RL 的三项效率检验均未通过。监督停读相对同模型强制读的 Brier 差为 −0.003953，影片聚类 95% 区间为 [−0.005937, −0.002036]，属于该对照下的机制证据。165 次省读按 1,086 条种子与视图预测行计算。历史资料的首次公开时间与原始版本仍未确认。

在原 Windows 工作树直接运行时，训练、预测和评分完成，但独立审计在登记设计哈希检查失败。原因是工作树文件 CRLF 与登记时 LF 字节不同。设计文件及五个数据构造器统一为 LF 后的哈希与登记值一致。隔离副本用 LF 从训练开始重跑并完成完整审计。未改动原文件或归档。

## FutureX 开发面板盘点

仅访问历史 Parquet 的公开列，数据包含 2,036 行、1,938 个唯一 ID。独立审核发现 21 个 ID 存在重复，合计多出 98 行，最多同一 ID 出现 16 次。这些重复组的 prompt、end_time 和 title 均有差异，需要追查事件族与来源构造。既有系统对比的 16 个任务 ID 全部在该库中，且各出现一次。

候选数量不代表可用于开发。下一步应先汇总 selection 的 old_input_inventory、已有 paired-past 与 paired-futurex、在线、adaptive 训练和开发集，以及已封存的前瞻和正式队列，再核验跨 ID 的实体、事件和时间窗重叠。之后才能登记独立事件族、题型、截止时间和截止前独立来源。当前尚未完成全量排除、来源核验和面板登记，也未调节门控阈值或开展新模型推理。
