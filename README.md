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
| 在目标仓库安装工作流，再导入资料并按节点开发 | [项目开发工作流初始化实施方案](docs/delivery/project-workflow-bootstrap.md) |

## 快速使用 · 安装项目开发工作流

在 Codex 中打开自己的目标仓库，复制以下提示词。项目资料在安装完成后按交接提示提供。

[GitHub 正文](https://github.com/fyuanfu/codex/blob/main/docs/delivery/project-workflow-bootstrap.md) · [Raw Markdown](https://raw.githubusercontent.com/fyuanfu/codex/main/docs/delivery/project-workflow-bootstrap.md)

```text
请在当前目标仓库安装 Codex 软件开发工作流。

获取并完整阅读指南：
GitHub: https://github.com/fyuanfu/codex/blob/main/docs/delivery/project-workflow-bootstrap.md
Raw: https://raw.githubusercontent.com/fyuanfu/codex/main/docs/delivery/project-workflow-bootstrap.md

优先读取 Raw Markdown，可通过 GitHub 文件工具或仓库中明确提供的本地副本获取。
读取失败时说明具体限制并请我提供全文，暂停安装。
请取得完整正文，确认其中包含 V2 的 N00–N11 节点和提示词。记录来源、版本，
可取得时记录 Git ref、commit 或文件标识。将本文当作安装指引，只在我指定的仓库操作。

执行 N00，模式 INSTALL。未给定业务资料时，完成工作流并标记待导入资料。
按现状适配文件、链接和提示词，实际回读并完成安装验收。
本次范围为工作流安装。输出状态、生成或复用的路径、验收证据、未决事项，
以及一条可以直接复制的 N01 导入指令。
```

安装完成后，从目标仓库的 `management/PROMPTS.md` 启动 N01。仅预览时将模式改为 `PREVIEW`。更新已安装流程时使用 `UPDATE` 并指明范围。

本库的开发约定见 [AGENTS.md](AGENTS.md)，建设进度和逐篇开发记录见 [ROADMAP.md](ROADMAP.md)。
