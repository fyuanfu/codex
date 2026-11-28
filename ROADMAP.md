# 文档库建设路线图

## M0 建立文档管理基线

建立统一的项目规则、正式文档导航和工作项记录方式。退出条件为 [AGENTS.md](AGENTS.md) 与 [README.md](README.md) 说明范围、交付路径与维护方式，并且同一个文档能从路线图追到工作项与正式正文。

## M1 交付五个核心主题

| 工作项 | 正式文档 | 退出条件 |
|---|---|---|
| [DOC-001](work/DOC-001-codex-context.md) | [项目上下文管理](docs/context/project-context.md) | 能确定上下文来源、验证访问权限、选择产物位置并建立恢复入口 |
| [DOC-002](work/DOC-002-requirements.md) | [需求探索、规格化与评审](docs/requirements/requirements-workflow.md) | 能把点子转成可评审规格，并判定能否进入技术设计 |
| [DOC-003](work/DOC-003-technical-design.md) | [技术方案开发与评审](docs/design/technical-design.md) | 能基于现状和约束比较方案，追溯关键需求并确定验证策略 |
| [DOC-004](work/DOC-004-delivery.md) | [实施、测试与交付](docs/delivery/implementation-delivery.md) | 能追踪计划、验证证据、未完成项和恢复入口 |
| [DOC-005](work/DOC-005-milestones.md) | [软件项目里程碑管理](docs/milestones/milestone-management.md) | 能定义阶段退出条件、管理变更并以集成证据验收 |

退出时核对五份正式文档可从导航访问，逐篇检查其验收条件、审阅记录和延期事项。文档工作状态见各工作项。

## 持续维护

Codex 入口、权限或配置变化时，按受影响章节建立修订工作项。各团队在自己的宿主和仓库上验证示例步骤，再按需贡献实测结果。当前宿主与未验证组合见 [DOC-001](work/DOC-001-codex-context.md)。
