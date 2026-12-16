---
name: governed-design
description: 创建、评审、批准或修订受治理的 DD-NNN 与 Design Package。普通说明使用 design-documentation。
---

# Governed Design

撰写、改写或评审文档正文前，读[受控技术写作](references/controlled-writing.md)。同一上下文已读相同版本时复用。

Design approval 确认整套解释自洽，不授予 ADR 决策权。事实未知会改变路线时先取证。共同探索或职责、接口、数据归属、失败语义有实质取舍时读[探索](references/exploration.md)。候选偏好先记 provisional，经反例复验和明确确认才记 confirmed。

## 设计与评审

开始治理操作前读[契约](references/contract.md)。用 `python3 <skill-dir>/scripts/designctl.py --repo <repo>` 管理 ID、索引和修订。查已有设计、已结束研究、当前 ADR 闭包和依赖。新建时指定 `--research` 或有据的 `--research-not-required-reason`。不猜测负责人。

默认 single。多个独立维护的文档共享一次批准才用 package，成员用局部 DOC-NNN。独立生命周期另建 DD。成员变化后 `sync`。交代机制、代价、反例、证据局限和未确认条件。准备评审或状态转换前读[评审](references/review.md)，用 `mark-review-ready` 检查完整性，不跳过漂移或依赖错误。

## 授权

只有 Design Owner 或指定权威明确批准完整修订后才 `approve`，记录 approved-by 和 approval-ref。评审就绪不代表批准。已发布设计用 `revise`，保留不可变快照。放弃或替代须明确授权、原因和审计引用。未发布输入标警告，终态设计不接新工作。EP 完成须固定每项批准修订和当前 ADR 闭包。

新建前检查既有 docs/design-docs/，用 `init` 补目录，勿迁移旧 schema。评审按明确基线列出变更及影响。示例命令见[调用示例](references/examples.md)。
