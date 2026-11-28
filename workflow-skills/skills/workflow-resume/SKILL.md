---
name: workflow-resume
description: 从已有仓库证据定位中断、失败或新会话的恢复位置。用户授权后可继续明确范围。
---

# workflow-resume

读取 [公共执行约定](../workflow-init/refs/common.md) 与 [N10](../workflow-init/refs/N10.md)。从需求索引和日志确定活跃需求，并运行 `status REQ-xxx`；无机器记录时可读 V2 历史。
对照实际工作树、候选提交和上一条真实命令，指出第一件尚未执行的事。如果用户授权继续，只运行对应节点规则并保留停点原证据。[实施 N07](../workflow-init/refs/N07.md) 可恢复 Red 到 Green；其他节点按实际入口索引定位。
