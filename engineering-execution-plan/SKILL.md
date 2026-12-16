---
name: engineering-execution-plan
description: 维护 ADR、ExecPlan、Task、Checkpoint、Bugfix 与 ADR 历史。普通修复不自动创建制品。
---

# Engineering Execution Plan

撰写、改写或评审文档正文前，读[受控技术写作](references/controlled-writing.md)。同一上下文已读相同版本时复用。

Explore/Build 不为“没有触发 Research”创建跳过制品。仅按请求持久记录[缺陷](references/bugfix.md)。用 `python3 <skill-dir>/scripts/epctl.py --repo <repo>` 分配 ID、维护索引和转换状态。未知作者或负责人写 Unassigned。

## 决定与计划

- 按[ADR](references/adr.md)记录一个长期决定及稳定约束。仅用户或 Decision Owner 明确接受或拒绝该具体决定才 `decide-adr`。实施授权、沉默和偏好不算批准。实质取舍按[协作](references/collaboration.md)校准。
- 需要可恢复交付时按[EP](references/template.md)写目标、当前事实、里程碑、Task、验收与恢复方式。映射当前 ADR 闭包和 Design 输入到实现及验证。[研究](references/research.md)门禁仅接受 concluded 且封存有效的证据。不适用的门禁说明理由。
- 按 status 推进并修正失败。维护 active EP 时，working_set 为 checkpoint_recommended 或 checkpoint_required，或交接需收敛历史时，按[检查点](references/checkpoints.md)运行 `auto-checkpoint EP-NNN --apply`。skipped 保留原文并报告原因。

## 归档

按[完整性](references/integrity.md)核对全部任务和验证结果、零开放阻塞、复盘、批准的 Design 修订。每个预声明[测量门禁](references/benchmark.md)恰好对应一个同最终修订的 passed sealed Run。运行 `adr-maintenance`、`validate` 后，才可用 `archive-ep --outcome completed` 绑定修订和证据。明确停止时记录原因并取消。

ADR 变更及 Governed 交接前也运行维护检查。建议只授权准备预览。禁止原地改写 accepted ADR、封存快照或归档 EP。按需查[交接](references/handoff.md)、[操作索引](references/operations.md)。

用 [状态契约](references/templates.md) 处理兼容输入。局部可逆选择记入 Decision Log。ready_to_archive 不证明验收通过，无关 ADR 维护建议不阻止归档。
