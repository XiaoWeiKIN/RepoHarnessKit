---
name: architecture-design
description: 设计系统架构或评审模块边界、信息隐藏与变化传播。普通文档写作用 design-documentation。
---

# Architecture Design

默认只读。按请求选择 Design 或 Review。实施、原型、生产操作、提交与发布遵循各自授权。架构建议不代表批准、代码修改或验证通过。

## 依据和推演

沿一个真实请求或状态变化追到调用方、数据所有者、失败与恢复路径。先核对现有契约、已接受决定和性能证据。区分 observed、decided、proposed、derived、unknown。只在看到具体调用点时声称影响范围。

用[复杂度分析](references/complexity.md)判断哪些变化应封装、谁承担代价。用[变化场景](references/change-scenarios.md)检验典型需求和至少一个反例。推演不能冒充实测。需要时参考[采样示例](examples/apm-sampling.md)。

## 交付

- Design 给出推荐边界、契约、不变量、可信替代方案、代价、失效条件和最小验证办法。优先满足兼容、正确性与信任边界。
- Review 按风险排序。每项写明代码证据、触发场景、传播机制、最小修正和复验条件。缺证据的风险标为假设。深入审计读[评审协议](references/review.md)。

普通说明由 `design-documentation` 维护，DD 审批归 `governed-design`，ADR 与实施计划归 `engineering-execution-plan`。不自动创建制品。

没有足够证据时建议保留现状。新增抽象要能隔离具体变化，检查调用方是否仍需了解内部格式、缓存或重试细节。
