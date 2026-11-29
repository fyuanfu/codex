---
name: requirement-change
description: 处理规格、设计、验收或交付基线的变动。保护已交付历史和不受影响的验证。
---

# requirement-change

读取 [公共执行约定](../workflow-init/refs/common.md) 与 [N11](../workflow-init/refs/N11.md)。区分提议和已确认变更。更新新的权威版本和影响记录，保留旧规格及标签。
用户确认变更后调用 `reopen REQ-xxx Nxx --artifact <变更记录> --authorized`，其中 Nxx 是最早受影响节点。输出重新进入的 Skill、基线、需要重跑的 AC 与不受影响的历史。
