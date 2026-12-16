# 按任务读取契约

把 `<skill-dir>` 解析为本 skill 所在目录，使用
`python3 <skill-dir>/scripts/epctl.py --repo <repo> <command>`。
`status [--json]` 查看当前状态，`--help` 查询参数；只读取当前任务对应的说明：

| 当前操作 | 说明 |
|---|---|
| 判定制品、状态机或兼容输入 | [templates.md](templates.md) |
| 起草、决定、修订或替代 ADR | [adr.md](adr.md) |
| ADR 维护、Decision View、capsule 或记忆检索 | [adr.md](adr.md)；[记忆复核](memory-review.md)；[检索预览](memory-context.md)；[运行时降温](memory-runtime.md)；[引导式维护预览](memory-maintenance.md) |
| 创建或接手 ExecPlan、维护 Task 与验收 | [template.md](template.md) |
| 向负责人解释进展、取舍或验收依据 | [handoff.md](handoff.md) |
| 消费 Research / Synthesis | [research.md](research.md) |
| 使用 sealed Benchmark 验收 | [benchmark.md](benchmark.md) |
| 建立 Checkpoint、压缩或恢复历史 | [checkpoints.md](checkpoints.md) |
| 完成计划、处理摘要、CI 或 revision 证据 | [integrity.md](integrity.md) |
| 记录或升级 Bugfix | [bugfix.md](bugfix.md) |
| 用户要求共同权衡，或存在影响决定的实质取舍 | [collaboration.md](collaboration.md) |
| 命令示例、历史兼容操作 | [commands.md](commands.md) |

使用 CLI 分配 ID、维护索引、迁移状态和封存证据；`init` 只补缺失执行治理目录。
不要手工猜编号、复用高水位或改写封存摘要。专业生产者可独立安装，消费者只读取
仓库文件契约；本 skill 不持有 Research、Benchmark 或 Design 的写入生命周期。

[场景示例](examples.md)和[多架构输入](../examples/architecture-input-set/README.md)按需查阅。
