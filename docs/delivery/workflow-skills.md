# Codex 工作流 Skills V4

适用于从空 Git 仓库开始的项目，也适用于已经使用 [V2 指南](project-workflow-bootstrap.md) 的项目。用户在 Codex 中选择 Skill 并提供任务输入。执行规则随安装包进入仓库，项目文件与历史继续保存在工作区。

## 安装与初始化

环境需要 Git 和 Python 3.11 或以上。先将 [fyuanfu/codex](https://github.com/fyuanfu/codex) 克隆到目标项目旁边。发布前可在该克隆中检出 PR 提供的分支或提交。团队使用时把来源检出到已经审核的固定提交，然后在目标项目根目录运行安装器：

```bash
git clone https://github.com/fyuanfu/codex.git ../codex-workflow-source
git -C ../codex-workflow-source switch --detach <已审核的提交SHA>
python3 ../codex-workflow-source/workflow-skills/install.py --repo .
```

将占位符换成真实提交 SHA。Windows 可用 `py -3` 替代 `python3`。目标目录应已经由 `git init` 初始化，空仓库无需预先提交。

安装器把入口、共享规则、模板和脚本装入 `.agents/skills/`，并在 `.agents/workflow-skills.json` 写入来源提交和文件摘要。Codex 在项目仓库中发现这些 Skills。打开目标仓库后调用 `$workflow-init`。如果列表尚未显示，重新打开该仓库的 Codex 会话。发现范围参见 [Codex 本地 Skills 文档](https://developers.openai.com/codex/skills)。

`$workflow-init` 生成或复用基础管理文件，不需要预先提供项目资料。初始化完成后，新项目使用 `$project-intake`，已有项目使用 `$workflow-resume`。团队可以把已安装的项目级 Skill 包和管理文件一起纳入版本控制。

## 使用入口

| 调用 | 最少输入 | 行为及停点 |
|---|---|---|
| `$workflow-init` | 当前仓库 | N00 初始化或预览。保留已有源码、资料和历史 |
| `$project-intake` | 文本、文件、目录、附件或链接 | N01 记录来源、项目目标、约束和待确认项 |
| `$requirement-develop` | 点子、Issue 或需求编号 | N02–N06 按当前状态推进。遇到规格确认或排期批准时停下 |
| `$workflow-resume` | 可选需求或阶段编号 | N10 从仓库读回动手前应知道的状态和证据。用户授权后可继续 |
| `$requirement-change` | 变更、原因及影响对象 | N11 记录影响，保存旧基线，从最早受影响节点重新进入 |
| `$requirement-review` | 需求及规格版本 | N03 单独评审，阻断问题回到需求探索 |
| `$implementation-run` | 阶段、需求及授权 | N07 按 ExecPlan 执行 TDD。可要求在有效 Red 保存恢复点并停止 |
| `$requirement-accept` | 需求和候选提交 | N08 执行实际验收，生成命令记录。取得批准后锁定该候选及证据 |
| `$delivery-register` | 已批准的候选、版本和授权 | N09 校验候选与证据后登记交付。明确许可时才建本地标签 |

例如：

```text
$project-intake 项目资料在 docs/project-overview.md
$requirement-develop 做一个离线命令行计算器，支持四则运算
$implementation-run REQ-001，授权实施，在首次有效 Red 保存证据后停止
$workflow-resume REQ-001，授权继续实施
$requirement-accept REQ-001，候选提交 <SHA>，请运行验收后给我批准摘要
$delivery-register REQ-001，登记已批准的 <SHA> 为 v0.1.0，并创建本地标签
```

审批是独立的业务动作。N03 需要负责人确认确切规格，N07 需要实施授权，N08 的正式批准需要对应候选，N09 需要登记授权。用户可以在同一会话明确多个授权范围。

## 状态、证据与恢复

- 项目文件沿用 `management/`、`deliverables/`。N00–N11 是执行日志编号。N02–N09 完成点和 N11 重开记录放在 `management/harness/context/<REQ>-workflow.json`，业务内容仍以规格、设计、计划为准。有效 Red 只更新阶段日志，N07 保持待完成。
- N08 由脚本从指定提交导出独立副本，运行带参数的仓库测试并记录退出码、stdout、stderr、候选提交、规格摘要和 AC。需要完整 Git 工作副本、子模块或外部环境的测试，当前归档执行器无法直接覆盖时，应报告该项缺失证据。不得用无关命令补成通过。
- N09 核对当前批准记录、证据文件摘要、候选提交和版本。批准后修改证据需重新验收。脚本核对执行记录与版本的一致性。实际覆盖关系由验收 Skill 和评审者核对。
- N09 的登记与本地标签可以重试。已经写入正确登记行而建标签失败时，按同一参数重跑，已有记录会被复用。推送、远端发布和其他破坏性变更依各自授权。

## 从 V2 接入

1. 提交或备份你希望保留的已有内容，再在仓库根运行安装器。在此前已经安装过不同版本 Skill 包时使用 `--update`。修改过的托管 Skill 或有冲突的同名文件会被报告，其他入口不写入。
2. 调用 `$workflow-init`。它向现有 WORKFLOW 添加 V4 的入口区块，复用原有同职责文件。已有 V2 `management/PROMPTS.md` 保留为历史材料。源码、需求、进度、验收和标签继续保留。
3. 调用 `$workflow-resume` 读取当前任务。已有 V2 的历史记录可以直接用于恢复。进入新的 V4 开发轮次时，以现有规格和实证逐节点登记，缺少的步骤按节点规则补齐。旧的已交付版本不重新登记。
4. 有自定义基础文件路径的项目，先按 `$workflow-init` 的说明配置路径映射并预览。机器证据和事件文件仍归 `management/harness/`。

## 复验

在本仓库根目录运行：

```bash
python3 -m unittest discover -s workflow-skills/tests -v
```

实现范围及验收记录见 [DOC-008](../../work/DOC-008-workflow-skills.md)。
