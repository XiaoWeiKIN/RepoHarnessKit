---
name: design-documentation
description: 撰写、改写或评审架构、Internals、模块与实现合同文档。DD-NNN 生命周期归 governed-design。
---

# Design Documentation

撰写、改写或评审文档正文前，读[受控技术写作](references/controlled-writing.md)。同一上下文已读相同版本时复用。

先明确读者的已有知识与读完后需要理解或完成的任务。默认一份聚焦文档，不因主题复杂、章节较多或评审项较多自动创建目录、ID 或 Design Package。受治理的设计只给建议或独立草稿，由其工作流纳入。

## 选择任务

- 系统架构和内部机制读[架构说明](references/architecture.md)。由真实请求或状态变化解释组件职责、数据流、失败恢复与权衡，再定位到源码。新稿可选用[模板](templates/architecture.md)。
- 模块、接口或实施约束读[模块契约](references/module-contract.md)。交代使用方、输入输出、状态所有权、不变量、兼容和验证方式。
- 只要求评审时返回按风险排序的 findings，附依据与修正建议，不修改文件。

对照代码、测试、ADR 与 Spec，区分当前实现、已决定约束、提案、推论与未知。明确冲突和迁移中间态。示例不定义契约。

写作、修订和评审交付前都读取 [review.md](references/review.md)，核对读者能否从系统模型追到证据、判断失败条件并完成目标。

只有读者或维护边界独立时才拆分文档。区分事实缺陷和编辑建议。图外说明关键分支和结论，保留源码定位和失败条件。
