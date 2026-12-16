---
name: repo-foundry-ai
description: 提炼项目约束生成 Lite AGENTS.md，或管理仓库 Harness、adapter 和 Engineering Specs。普通编码不触发安装。
---

# RepoHarnessKit

Lite 按[单文件入口](references/lite.md)在当前会话发现并核对证据，提炼规则，预览后按授权创建。保留已有治理。

## 项目操作

有 `.repo-foundry/skills/repo-foundry-ai/SKILL.md` 时遵循项目契约。
以下路径相对本 Skill。用 `python3 <skill-dir>/scripts/foundryctl.py --repo <repo>`，只读对应说明。

- [个人安装](references/installation.md)与[项目初始化](references/bootstrap.md)、[升级](references/upgrades.md)分开。先预览，保留定制。有冲突给合并建议，无冲突按已有授权应用并验证。
- [Spec](references/specifications.md) 选择须明确。出现 required 且尚无选择时列出 ID、说明与依赖，请用户选完整集合、仅必选或保留现有。
- 按需[交接恢复](references/session-handoff.md)或[记录实际验证](references/verification-receipt.md)。快照匹配不证明测试成功。

Adaptive 从 Explore 开始。生产修改升 Build，公共契约、安全、数据、不可逆操作、发布、可靠性声明或长期决定升 Governed。旧配置缺 profile 时保持 strict。Build/Governed 按项目要求激活锁定 Spec 并核验原文及证据。

架构分析用 `architecture-design`，文档、研究、测量、设计治理和实施按[任务选 Skill](examples/README.zh-CN.md)。ADR 变更或适用的 Governed 交接前运行 `adr-maintenance`。建议不授予批准权。

交接快照和实际验证按需生成，不替代 Spec 激活或审批。专业制品按各自的权限和文件契约交接。
