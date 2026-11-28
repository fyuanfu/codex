# DOC-006 Codex Harness 开发工作流实践研究

- 状态：已交付。
- 读者与场景：使用 Codex 管理多阶段软件项目的负责人、架构师和开发者，希望减少跨会话丢失、范围漂移和虚假完成。
- 问题：如何建立并持续改进一套受控、可恢复、以证据验收的开发工作流。
- 目标与范围：研究 OpenAI Cookbook 的 Iterating Development Workflows with Codex，提炼原文实践、操作步骤、适用条件和复杂项目扩展建议；关联现有上下文、需求、设计、交付和里程碑指南。
- 非目标：不重构本仓库，不实现 harness-author Skill，不宣称完成软件实测。
- 交付正文：[Codex Harness 开发工作流实践指南](../docs/delivery/codex-harness-workflow.md)。
- 依据：[原文](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)，Tony Alaniz，2026-08-03。
- 验收：明确文件职责与唯一事实来源；提供可操作的分阶段流程、验收及恢复示例、Skill 调优与复盘方法；说明与 SDD/ExecPlan 的关系、适用限制；区分来源事实、扩展建议和未实测示例；主线正文、README 和路线图可访问。

## 开发记录

- 2026-11-28：登记工作项，已阅读 AGENTS.md、README.md、ROADMAP.md 和现有交付及里程碑指南。
- 决策：正文归入 docs/delivery/，以既有笔记保存场景串联示例；不改变已有五个核心主题里程碑的退出条件。
- 2026-11-28：核查 Cookbook 原文及 ExecPlan 参考；正文已编写并提交，覆盖 12 个章节。回读核对发现 AC-01 需要明确失败状态，已修正并补充 AC-02 同一笔记标识设计约束。
- 2026-11-28：完成自审与主线回读，README 和 ROADMAP M2 已建立入口；正文与关联文档均可访问。
- 审阅记录：文件职责与原文核对通过；阶段计划、恢复、验证、Skill 调优与复盘覆盖通过；AC-01/02 与已有规格及技术设计一致；原文事实、建议与虚构示例已标明；ExecPlan 的 PLANS.md 语义差异已说明。
- 结构检查：12 个编号章节、代码围栏成对、无行末空白；正文相对链接目标已读取，README 和 ROADMAP 链接已回读；原文与 ExecPlan 外部来源已核查。
- 交付证据：正文修订提交 [37b616a](https://github.com/fyuanfu/codex/commit/37b616a762f7f816b57ac2170eeda6aff5765554)，导航提交 [f8c018e](https://github.com/fyuanfu/codex/commit/f8c018e4ff55513b8112b6fbab5626feebef9927)，路线图提交 [9ea470d](https://github.com/fyuanfu/codex/commit/9ea470d1bd3fc204df05b9c93df94baa02270c15)。
- 遗留：未进行真实软件项目试行、Skill 执行或独立人工评审；本文是实践指导文档，非实测报告。后续实际采用时按正文第 11–12 节记录环境、证据和评估结果，必要时建立修订工作项。
- 下一步：读者按需在真实 Feature 中试行。当前文档交付任务关闭。
