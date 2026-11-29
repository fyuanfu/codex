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

## M2 扩展工程实践

将有明确来源的 Codex 开发实践转化为可操作指南，关联已有核心主题；不改变 M1 的退出条件。

| 工作项 | 正式文档 | 退出条件 |
|---|---|---|
| [DOC-006](work/DOC-006-harness-workflow.md) | [Codex Harness 开发工作流实践指南](docs/delivery/codex-harness-workflow.md) | 能选择合适的 Harness、建立阶段契约和恢复入口、根据证据验收并复盘；明确原文依据、扩展建议和未实测限制 |
| [DOC-007](work/DOC-007-workflow-bootstrap.md) | [项目开发工作流初始化实施方案](docs/delivery/project-workflow-bootstrap.md) | 可从 GitHub 独立获取并在无业务资料时安装。支持独立导入、需求与设计、ExecPlan、TDD、验收和交付索引，节点提示词可以复制执行 |
| [DOC-008](work/DOC-008-workflow-skills.md) | [工作流 Skills V4](docs/delivery/workflow-skills.md) | 可安装项目级 Skill，完成计算器交付与恢复，并拒绝验收证据与候选不匹配的登记 |
| [DOC-010](work/DOC-010-ppt-workflow-guide.md) | [PPT 生成工作流指南](docs/delivery/ppt-workflow-guide.md) | 可查阅生成可编辑 PPTX 的阶段、门禁、使用方式及验收要求 |
| [DOC-011](work/DOC-011-ppt-workflow-bootstrap.md) | [PPT 工作流项目构建规范](docs/delivery/ppt-workflow-bootstrap.md) | Codex 可从单篇规范取得工作流实现范围、阶段计划、接口及验收要求 |

退出时核对正文及导航可访问，工作项记录审阅和剩余事项。

## 持续维护

Codex 入口、权限或配置变化时，按受影响章节建立修订工作项。各团队在自己的宿主和仓库上验证示例步骤，再按需贡献实测结果。当前宿主与未验证组合见 [DOC-001](work/DOC-001-codex-context.md)。
