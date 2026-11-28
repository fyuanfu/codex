# Codex 软件开发管理文档库

从点子到交付，整理如何用 Codex 管理软件开发。每篇指南围绕一个管理问题，给出判断方法、操作步骤和完成条件。文档中的示例以同一个笔记保存场景串联需求、设计与验收。

| 我现在需要 | 阅读入口 |
|---|---|
| 给新会话提供正确的项目背景，确认文件和工具是否可用 | [项目上下文管理](docs/context/project-context.md) |
| 把一个点子变成可以设计和测试的需求 | [需求探索、规格化与评审](docs/requirements/requirements-workflow.md) |
| 根据规格和现有代码制定技术方案 | [技术方案开发与评审](docs/design/technical-design.md) |
| 拆解实施、验证变更、恢复进度和处理遗留 | [实施、测试与交付](docs/delivery/implementation-delivery.md) |
| 分解里程碑，判断阶段是否可以结束 | [软件项目里程碑管理](docs/milestones/milestone-management.md) |
| 建立可分阶段、可恢复、可验证并持续改进的 Codex 开发工作流 | [Codex Harness 开发工作流实践指南](docs/delivery/codex-harness-workflow.md) |
| 给 Agent 项目背景、目标和范围，自动生成适合当前项目的开发工作流 | [项目开发工作流初始化实施方案](docs/delivery/project-workflow-bootstrap.md) |


## 快速使用：初始化新项目的开发工作流

在 Codex 中打开**你自己的目标项目仓库**，复制以下完整提示词，填写项目背景、目标和范围后直接执行。不必先执行 `/init`，也不必将本文档库克隆到目标项目。

方案文档：[GitHub 正文](https://github.com/fyuanfu/codex/blob/main/docs/delivery/project-workflow-bootstrap.md) · [Raw Markdown](https://raw.githubusercontent.com/fyuanfu/codex/main/docs/delivery/project-workflow-bootstrap.md)

```text
请为当前目标项目建立软件开发管理工作流。

先获取并完整阅读以下实施方案：
GitHub：https://github.com/fyuanfu/codex/blob/main/docs/delivery/project-workflow-bootstrap.md
Raw Markdown：https://raw.githubusercontent.com/fyuanfu/codex/main/docs/delivery/project-workflow-bootstrap.md

按照该方案第 3—9 节执行。若无法通过网络或 GitHub 工具读取全文，
请说明访问限制，并请我提供本地文档；不要凭文档标题推测方案。

## 项目信息

项目名称：
项目背景：
项目目标：
项目范围（含非目标，如已知）：

可选：已有资料、用户、成功标准、技术与合规约束、开发环境、审批方式。

## 执行要求

1. 执行模式：GENERATE。
2. 先检查当前目标仓库，理解项目背景、目标与范围，
   区分已确认信息、已有事实、建议和待探索问题。
3. 根据项目特点选择合适的工作流档位，建立项目上下文、Agent 工作规则、
   需求探索与评审、技术方案、里程碑、ExecPlan、实施测试与交付管理机制。
4. 按方案实际创建或保守更新必要的管理文档，不机械套用固定目录，
   不覆盖已有规则，不提前确定未经验证的业务需求和技术架构。
5. 对未知项明确记录影响与后续探索方式；仅对无法安全继续的重大决策集中确认。
6. 按方案执行初始化验收，输出实际文件清单、验收证据、未决事项、
   初始化状态和可以直接执行的下一阶段启动提示词。

本次任务仅建立项目开发工作流，不开始业务功能实现，
不擅自提交、推送、安装依赖或修改权限。
```

仅预览工作流而不写入文件时，将模式改为 `PREVIEW`；更新已有工作流时，改为 `UPDATE` 并指定调整范围。若 Agent 无法访问 GitHub，可下载上述 Raw Markdown 并提供给目标项目中的 Agent。

例如，需求质量评审工具可填写：背景为希望在技术设计前发现需求缺陷；目标为对指定需求文档输出有证据支持的质量缺陷报告；范围为领域调研、需求定义、技术方案、评测集建设、实现和效果评估，暂不确定评审算法或技术架构。

本库的开发约定见 [AGENTS.md](AGENTS.md)，建设进度和逐篇开发记录见 [ROADMAP.md](ROADMAP.md)。
