---
name: workflow-init
description: 初始化或升级项目工作流。用于初次连接目标仓库、预览或更新现有工作流。
---

# workflow-init

读取 [公共执行约定](refs/common.md)。确认当前是目标 Git 仓库根，读取已有规则与工作流，理解用户请求的是初始化、预览还是升级。
1. 用 `python3 .agents/skills/workflow-init/scripts/workflow.py init` 执行。预览加 `--preview`。用户明确要求更新管理区块时加 `--update`。包的安装和升级用源仓库的安装程序。
2. 默认复用同职责文件。有自定义路径时读 WORKFLOW 中的映射。确实需要映射时，经用户确认本项目路径后可在 `management/harness/workflow-paths.json` 以标准路径为键、仓库相对路径为值登记，先预览。
3. 读取脚本实际结果及本仓库入口，检查已安装 Skill 与现有状态。新项目输出 `$project-intake`，已有项目输出 `$workflow-resume`。保证基础文件、已有文档和源码可读，说明冲突路径及尚未运行的检查。
