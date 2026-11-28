# DOC-006 Codex Harness 开发工作流实践研究

- 状态：待评审。
- 读者与场景：使用 Codex 管理多阶段软件项目的负责人、架构师和开发者，希望减少跨会话丢失、范围漂移和虚假完成。
- 问题：如何建立并持续改进一套受控、可恢复、以证据验收的开发工作流。
- 目标与范围：研究 OpenAI Cookbook 的 Iterating Development Workflows with Codex，提炼原文实践、操作步骤、适用条件和复杂项目扩展建议；关联现有上下文、需求、设计、交付和里程碑指南。
- 非目标：不重构本仓库，不实现 harness-author Skill，不宣称完成软件实测。
- 交付正文：[Codex Harness 开发工作流实践指南](../docs/delivery/codex-harness-workflow.md)（正文已编写，待导航及验收）。
- 依据：[原文](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)，Tony Alaniz，2026-08-03。
- 验收：明确文件职责与唯一事实来源；提供可操作的分阶段流程、验收及恢复示例、Skill 调优与复盘方法；说明与 SDD/ExecPlan 的关系、适用限制；区分来源事实、扩展建议和未实测示例；主线正文、README 和路线图可访问。

## 开发记录

- 2026-11-28：登记工作项，已阅读 AGENTS.md、README.md、ROADMAP.md 和现有交付及里程碑指南。
- 决策：正文归入 docs/delivery/，以既有笔记保存场景串联示例；不改变已有五个核心主题里程碑的退出条件。
- 2026-11-28：核查 Cookbook 原文及 ExecPlan 参考；正文已编写并提交，覆盖 12 个章节。回读核对发现 AC-01 需要明确失败状态，已修正并补充 AC-02 同一笔记标识设计约束。
- 未决事项：最终审阅、更新导航与路线图并回读。
- 下一步：核对验收条件和链接，完成发布。
