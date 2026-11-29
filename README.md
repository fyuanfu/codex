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
| 安装项目工作流并用 Skills 执行 | [工作流 Skills V4](docs/delivery/workflow-skills.md) |
| 了解 PPT 生成工作流和验收方法 | [PPT 生成工作流指南](docs/delivery/ppt-workflow-guide.md) |
| 让 Codex 在目标仓库构建 PPT 生成工作流 | [PPT 工作流项目构建规范](docs/delivery/ppt-workflow-bootstrap.md) |

## 快速使用 · Codex 工作流 Skills

按 [V4 安装与调用指南](docs/delivery/workflow-skills.md)把 Skill 包安装到目标仓库。在 Codex 中调用 `$workflow-init` 初始化，随后用 `$project-intake` 提供项目资料。已有项目用 `$workflow-resume` 查看下一步。

[V2 初始化指南](docs/delivery/project-workflow-bootstrap.md)记录原有流程及历史项目约定。

## 快速启动 · PPT 生成工作流

在 Codex 中打开要构建工作流的目标 Git 仓库，复制并运行下面整段指令。指令中的下载地址固定到规范的具体提交。

```text
从以下 GitHub Raw 地址下载 `ppt-workflow-bootstrap.md` 到临时文件，并完整读取：
https://raw.githubusercontent.com/fyuanfu/codex/807fe4df7fe2b0b194e6465c2dd459664cb1c47c/docs/delivery/ppt-workflow-bootstrap.md

以当前打开的 Git 仓库为目标，按规范定义的 Codex 开发流程，实际构建并验收完整的 PPT 生成工作流，支持 Codex 和 Qoder。授权执行规范内的开发、测试和本地文件生成。保留既有文件，未经明确授权不得推送远端。不得只输出规划、空目录或 Skill 模板。记录真实验收证据、未通过项及其原因。
```

本库的开发约定见 [AGENTS.md](AGENTS.md)，建设进度和逐篇开发记录见 [ROADMAP.md](ROADMAP.md)。
