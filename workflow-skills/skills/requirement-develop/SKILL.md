---
name: requirement-develop
description: 从点子或指定需求推进探索、评审、里程碑、设计和实施计划。需要业务确认时交接。
---

# requirement-develop

读取 [公共执行约定](../workflow-init/refs/common.md)。从需求索引解析需求 ID。有多个可能对象时列出来，避免错误改动。新需求按索引分配稳定编号。
1. 运行 `workflow.py status REQ-xxx`。根据返回下一节点以及用户指定的范围，只读对应规则。[N02 探索](../workflow-init/refs/N02.md)、[N03 评审](../workflow-init/refs/N03.md)、[N04 编排](../workflow-init/refs/N04.md)、[N05 设计](../workflow-init/refs/N05.md)、[N06 制定计划](../workflow-init/refs/N06.md)。
2. 逐节点写入事实和证据。满足节点准出、脚本登记成功且下一节点在授权范围内时继续。N03 需要用户确认具体规格版本，N04 需要目标或排期范围。可逆的常规技术决定可在 N05 记录后自主推进。
3. 已有 V2 需求从实际文件和日志识别当前位置。若用户授权推进新的 V4 开发轮次，复用实际文件，从 N02 在 V4 记录正式基线；历史节点逐个核对现成证据后再登记，缺少证据时实际补做。
4. 计划完成后返回 `$implementation-run REQ-xxx` 及阶段。用户仅要求单个阶段且更早先决条件未满足时指出最早的停点。此入口只推进到 N06。
