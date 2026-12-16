---
name: engineering-research
description: 为工程决策维护持久 Research、专题证据和 Synthesis。普通代码解释和局部取证不触发。
---

# Engineering Research

撰写、改写或评审文档正文前，读[受控技术写作](references/controlled-writing.md)。同一上下文已读相同版本时复用。

Explore 可在线程内实验，Build 可核实实现，两者不因任务复杂度自动创建 Research。用户要求持久研究，或 Governed 的事实未知会改变路线时进入本流程。

## 证据与组织

按[研究契约](references/research.md)对应章节，用 `python3 <skill-dir>/scripts/researchctl.py --repo <repo>` 管理 ID、索引与状态。同一决定共享 R-NNN、问题和综合结论。Owner 或结束边界独立时拆分。未知作者或负责人用 Unassigned。

共同研究或取证方向影响决策时读[协作](references/collaboration.md)。偏好不回答事实问题。新建或评审[专题](references/topic.md)保留稳定 RT-NNN，关联 RQ、主张和来源。区分观察、解释与反例。实验引用 sealed BR 和 Manifest 摘要。登记已有资料或处理漂移读[清单](references/manifest.md)。增删移动后更新 notes/README.md 并运行 `sync-research`。

## 轮次与权限

- Synthesis 直接回答问题，说明选项、负面证据、置信边界、未决事项和建议条件。无开放问题、阻塞或 REQUIRED 才 `mark-review-ready`。普通轮次不建里程碑快照。
- 纠正误解时 active 轮直接修正。最新 review 未快照且未交接时可按用户明确反馈 `amend-current-round`。深入已认可方向、已快照或已交接时用 `new-round`。
- 评审就绪、回答完毕或“继续”都不授权结束。只有用户或 Research Owner 明确授权才 `conclude-research`，记录 approved_by 和 approval_ref。取消也需明确授权和原因，不能满足下游门禁。封存后新证据另建关联研究，禁止改写历史或代批 ADR。

[场景示例](references/examples.md)按需读。命令参数查 `--help`。

评审就绪不等于结束，授权必须能追溯到具体结论。未分配 Owner 不能进入终态。控制页只保留当前接手信息，默认不加载历史快照。研究结论不代替下游决策。
