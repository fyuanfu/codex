# Work 环境中 workflow-init 无法启动的排查记录

2026-11-29 在 ChatGPT Work 的托管 Linux 执行器中启动独立 Codex CLI 会话时，`$workflow-init` 在线程创建阶段被阻塞。外层执行环境拒绝了 `bubblewrap` 配置回环接口所需的 `NETLINK_ROUTE` socket。故障发生于加载仓库指令和发现 Skill 时，目标仓库尚未生成管理文件。

适用范围为上述 Work 执行器中的独立 Linux CLI。实测版本为 Codex CLI `0.172.0-alpha.2` 和 bubblewrap `0.12.0`。目标是只安装了 [V4 Skill 包](workflow-skills.md)的空 Git 仓库，安装来源为 [固定提交 `3ba3b60`](https://github.com/fyuanfu/codex/tree/3ba3b601adbccd99d257cd6cc5cfa5dc1fcd1ffa)。

## 复现与定位

在同一执行器中以普通用户运行这两条命令，分别记录退出码：

```bash
bwrap --unshare-user --ro-bind / / /bin/true
bwrap --unshare-user --unshare-net --ro-bind / / /bin/true
```

| 检查 | 实测结果 |
|---|---|
| 第一条命令，共享宿主网络 | 退出 0 |
| 第二条命令，创建独立网络命名空间 | 退出 1，报 `bwrap: loopback: Failed to create NETLINK_ROUTE socket: Operation not permitted` |
| 同一执行器直接创建 `AF_NETLINK / SOCK_RAW / NETLINK_ROUTE` socket | 系统调用返回 `EPERM`（errno 1） |
| 在可写状态目录中启动 Codex CLI，保留 `workspace-write` 权限配置 | `thread/start` 退出 1，JSON 事件为 0。日志记录发现 `.agents/skills/` 失败，随后读取 `AGENTS.md` 的文件系统辅助进程报错 |

首次启动曾遇到只读状态目录。改用可写会话目录后，CLI 到达线程创建阶段，仍可复现 socket 错误。托管代理要求 bubblewrap 建立网络命名空间，socket 创建发生在回环接口配置过程中。证据定位到外层执行环境对该调用的拒绝，尚未识别具体的宿主过滤机制。见 [Codex Linux sandbox 实现说明](https://github.com/openai/codex/blob/main/codex-rs/linux-sandbox/README.md#current-behavior)。

另一次 [Codex 云端复验](../../work/DOC-008-workflow-skills.md#2026-11-29--codex-云端复验与交付) 已创建会话并发现 9 个项目级 Skill，提交调用后遇到模型服务 HTTP 401。该次复验的阻塞点是模型服务认证。两次复验均未完成原生触发验收。

## 初始化逻辑的独立验证

用同一固定提交在另一个空 Git 仓库安装 Skill，直接执行 `workflow.py init`。预览列出 9 个拟写文件，磁盘上仍没有 `AGENTS.md` 与 `management/`。正式初始化返回 `INSTALLED_AWAITING_CONTEXT`，写入 9 个文件，包括 `AGENTS.md`、`management/WORKFLOW.md` 和 `management/harness/build-log.md`，返回下一步 `$project-intake`。重复运行写入 0 个文件。运行 `python3 -m unittest discover -s workflow-skills/tests -v`，7 项全部通过。原验收目录保留在只安装 Skill 的状态，便于复验原生入口。

## 执行器恢复与原生验收

Work 执行器需要在保留托管代理和隔离策略的前提下，支持 bubblewrap 在新网络命名空间中完成回环接口初始化。修复由执行器维护方处理。当前案例尚未验证修复。

1. 在目标执行器上以 Codex 运行用户执行上述两条最小探针，预期均退出 0。
2. 从固定提交把项目级 Skill 包安装到空 Git 仓库。用已授权且状态目录可写的独立 Codex 会话打开仓库，确认 `workflow-init` 来自项目的 `.agents/skills/`。
3. 通过 Codex 的 Skill 入口调用 `$workflow-init`。保存 Skill 加载和脚本成功执行的记录，检查 `AGENTS.md`、`management/WORKFLOW.md`、N00 执行日志和 `$project-intake` 提示。
4. 按停止阶段记录异常。若线程已经建立但模型请求返回 HTTP 401，记录认证失败并在凭据恢复后复验原生调用。

文档开发与审阅记录见 [DOC-009](../../work/DOC-009-workflow-init-work-sandbox.md)。
