# DOC-008 · Codex 工作流 Skill 化

状态：已交付，`$workflow-init` 原生执行未验收。读者为在 Codex 中维护绿地或已有软件项目的负责人。

用户批准方案 4。将 V2 的 N00–N11 迁入版本化 Skill 包。常用入口覆盖初始化、资料导入、需求推进、恢复和变更。独立入口覆盖评审、实施、验收和交付。保留已有文件职责及真实历史。

| 验收项 | 判定 |
|---|---|
| S01 | 从 GitHub 固定版本能安装项目级 Skill，入口与节点映射匹配。 |
| S02 | 空仓库可初始化，无项目资料时可等待 N01。重复安装和有冲突的升级可复验。 |
| S03 | N02–N06 共用节点规则，业务确认和实施授权有停点。 |
| S04 | N07 可在有效 Red 停下，独立会话从仓库恢复并做到交付。 |
| S05 | 实测证据绑定候选提交，拒绝错误候选和失败测试，无错误标签或索引变动。 |
| S06 | 精度变更走 N11，保留旧基线并登记第二次交付，V2 仓库升级不覆盖旧资产。 |

正式入口：[安装与调用](../docs/delivery/workflow-skills.md)。旧项目基线：[V2 指南](../docs/delivery/project-workflow-bootstrap.md)。

## 实现和复验记录

- 安装包从固定 Git 提交安装 9 个入口。N00 初始化和 N02–N09 事件记录通过同一个仓库脚本执行。N11 回退保留既往事件。验收命令在候选提交的归档副本执行，N09 校验 SHA、当前规格及证据摘要后登记。
- GitHub 固定包提交 `2cc40ee0a72b81bd949e846164b8bc47562eff47`。实际从 GitHub 克隆、检出该提交、安装并校验包。后续 DOC-008 的记录更新不改变该包内容。
- GitHub 包在真实 V2 计算器仓库的克隆上安装并重跑 N00。只新增安装包、追加原日志并为 WORKFLOW 加入入口区块。需求、设计、原提示词、代码、历史验收、交付索引和两个标签经比较保持一致。二次 N00 无新增写入。
- 会话 A 在新仓库使用实际安装的 Skill 规则完成初始化、导入与 N02–N06，然后在 `45412c42a78cdcafb3a53ebaa1596dc961cbb621` 停在 N07。独立复验命令为 `python3 -B -m unittest discover -s deliverables/apps/calculator -p test_calculator.py -k test_addition`。测试运行 1 项并退出 1，断言为 stdout 空串与预期 `5\n` 不符。
- 会话 A 首次生成 WORKFLOW 时发现文件尾多余空行。已修复生成逻辑并加入空仓库 `git diff --cached --check` 回归，固定 GitHub 包包含修复。
- 隔离 N01 复验重复导入同一输入，仅保留一份原文和一个 SRC-001。另读不存在的资料路径，实际读取退出 1，新增状态为「未读取（路径不存在）」，没有据此添加业务事实。
- Python 3.12.14 上运行 `python3 -m unittest discover -s workflow-skills/tests -v`，7 项通过。覆盖新旧仓库、冲突保护、重复安装、执行顺序、批准与规格变化、测试失败、候选冲突、重复登记和历史标签。
- 安装器从固定 Git 提交直接读取文件对象。脏工作区和未跟踪文件不会进入安装包。再次从 GitHub 下载固定提交 `0f04cebe43a136a9f0144f0447deca3d6176a017`，空仓库初始化和暂存差异检查通过，重复安装返回 UNCHANGED。
- 会话 B 仅凭仓库已安装的 Skill 文件和状态，复现首次 Red，完成实施。独立从提交 `e1c8598928be1a9ca5052891109a88abbbc43fef` 导出后，计算器 13 项黑盒和 10 项项目回归通过。禁用 socket 和 connect 后执行了全部黑盒用例。
- N09 用真实的错误候选 `7b59b7e7cc76da9ae83195c503ef867b4becc6d8` 试登记。脚本报验收候选不匹配、退出 1，索引摘要和标签保持一致。正确候选登记为 `v0.1.0`。
- 两个独立会话读取并执行项目安装的 Skill 文件。在此环境尝试运行 Codex CLI 的提示调试及独立执行，均因只读文件系统启动失败。宿主原生 Skill 选择与触发仍待实际支持该入口的宿主复验。
- M02 将除法改为最多三位。变更后测试先观察到 `0.13` 与预期 `0.125` 不符，随后聚焦测试通过。独立从候选提交 `659798d551b54dab4a6b19ae1f314e91c9ed2a2e` 导出，禁用 socket 和 connect 时 13/13 黑盒通过，公开回归 10/10。旧版 `2 / 3` 与 `1 / 8` 分别输出 `0.67` 与 `0.13`，新版分别输出 `0.667` 与 `0.125`。
- 复核 M01/M02 的交付索引各有一条记录，分别链接自己的验收纪要。两个本地附注标签分别解析到各自获批候选，M02 登记后首版标签指向未变化。计算器试用提交保存在隔离验收仓库。

## 2026-11-29 · Codex 云端复验与交付

- 在 Codex CLI `0.172.0-alpha.2` 的 Linux 云环境中，从提交 `3ba3b601adbccd99d257cd6cc5cfa5dc1fcd1ffa` 将 V4 包安装到无提交的独立 Git 仓库。Codex app-server 的 `skills/list` 发现并启用了 9 个项目级 Skill，路径均指向验收仓库的 `.agents/skills/`。
- 在包来源仓库运行 `python3 -B -m unittest discover -s workflow-skills/tests -v`，7 项全部通过。
- 将 CLI 状态放到可写目录，并从云端宿主启动 CLI。保留 Codex 的 `workspace-write` 沙箱时，`git status --short` 能正常执行。提交 `$workflow-init` 后，Codex 已创建会话，但模型服务返回 HTTP 401，执行未进入 Skill。验收仓库未生成 `AGENTS.md` 或 `management/WORKFLOW.md`，也未验证下一步 `$project-intake` 提示。
- 按交付决定结束本轮复验并提交记录。原生触发保留为未验收项。如需恢复，使用已授权的 Codex 会话，在只安装了 V4 包的空 Git 仓库调用 `$workflow-init`，核对生成文件、N00 日志和 `$project-intake` 提示。
