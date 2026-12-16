---
name: engineering-case-study
description: 仅在明确要求工程分享、案例文章或研发复盘时使用。完成研发任务不自动触发。
---

# Engineering Case Study

撰写、改写或评审文档正文前，读[受控技术写作](references/controlled-writing.md)。同一上下文已读相同版本时复用。

按[取证](references/source-evidence.md)核对项目约定、代码、测试、历史和实际测量。临时列出主张、证据、修订、状态及可公开性。缺材料标未知。区分计划、观察与批准。案例不改写来源或替代当前规范。

## 成文

按[文章类型](references/article-patterns.md)选择一个主轴。优先使用明确语言选择，再看目标文档、仓库和请求语言。英文或双语读[语言约定](references/language.md)。模板可选[中文](assets/case-study.zh-CN.md)或[英文](assets/case-study.en.md)。

查现有索引与元数据，分配不复用的 CS-NNN。单语默认 `docs/case-studies/<slug>-YYYY-MM-DD.md`。双语分文件，在日期前加 zh-CN 或 en，共享 ID、证据和 source_revision，互填 translation_of。标注未提交变化，未知作者或负责人写 Unassigned。新文件更新已有索引，不覆盖同名文件。

## 交付

成文后按[复核](references/review.md)检查事实、链接、代码与脱敏。默认 draft。仅明确要求定稿且全部检查通过才改 verified 并填 last_verified。独立审批、对外发布或通知须各自授权。交付路径、中心主张、依据与未核实事项。按需查[示例](references/examples.md)。

沿用项目元数据和路径约定，写明当前规范入口与实际使用的 relates_to。案例是历史叙事，不能替代现行契约。无实测依据不写收益数字。
