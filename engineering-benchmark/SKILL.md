---
name: engineering-benchmark
description: 设计、执行并封存可复现的工程测量。普通测试、一次性 profiling 和已有结果解读不自动建 Run。
---

# Engineering Benchmark

撰写、改写或评审文档正文前，读[受控技术写作](references/controlled-writing.md)。同一上下文已读相同版本时复用。

用 `python3 <skill-dir>/scripts/benchctl.py --repo <repo>` 管理 Suite、Scenario 和 Run。先查现有协议，CLI 分配 ID 和维护索引。Suite 无明确 Owner 时只留草稿。作者、负责人和执行者分别据实记录。

## 测量前

- 按[科学方法](references/scientific-method.md)预声明问题、预测及证伪条件、对照与变量、代表性负载、环境、预热缓存、重复、指标、判定阈值、安全停止与恢复。披露探索数据，用新样本验证。先检验正确性和实际工作量。
- 共同设计或用户拥有的 SLO 取舍会改变判定时读[协作](references/collaboration.md)，以区分性场景复验。EP 验收在实现前声明全部 BS 门禁。
- `new-run` 固定协议快照和不可变 subject、harness 修订。实质改协议另建 Scenario，修执行问题另建 Run。

## 结果与交接

保留每次尝试、配置、原始数据和有效性检查。分开报告观察和解释，逐条核对预测，给出单位、样本数、离散程度及外推边界。机制需测量、诊断和对应版本实现相互印证。

按预声明规则选 passed、failed、inconclusive 或 errored。保留负面结果。包内禁用符号链接，外部证据记录不可变位置、摘要、保留期和访问条件。`seal-run` 后只读，修正用新 Run 和 `--supersedes`。用 `validate` 和 `evidence-ref` 核验 BR 与 Manifest 摘要。封存不代表通过或批准。

消费证据或修改工具读[契约](references/contract.md)。EP 每个门禁恰好一个同最终修订的 passed sealed Run。按需读[示例](references/examples.md)或[交互解释](references/explanation.md)，派生视图放包外。

修改 CLI、证据格式或消费 Manifest 前完整读取契约。报表保留样本和正式 outcome，筛选与模拟不改变判定。协议、制品和执行人元数据由 CLI 维护，未知身份不从 Git 推测。
