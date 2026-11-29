---
name: project-intake
description: 导入项目资料或补充已登记的项目来源。用于背景、约束、文字、附件、仓库路径或链接。
---

# project-intake

读取 [公共执行约定](../workflow-init/refs/common.md) 与 [N01](../workflow-init/refs/N01.md)，逐一处理用户提供的资料。已有来源先核对同一来源及版本，复用 ID。资料缺失时请求缺项，可继续处理相互独立的输入。
实际读回资料来源、领域认知和目标文件。核对新增引用对应唯一来源 ID，注明访问状态和未解决的关键问题。背景和近期范围具备后，交接给 `$requirement-develop <新需求>`。
