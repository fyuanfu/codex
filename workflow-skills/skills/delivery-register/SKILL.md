---
name: delivery-register
description: 登记已通过验收且由用户批准的特定提交。核对版本绑定并更新交付索引。
---

# delivery-register

读取 [公共执行约定](../workflow-init/refs/common.md) 与 [N09](../workflow-init/refs/N09.md)。收集明确的候选提交、版本和登记授权。按规则调用 register；出现错误候选或证据变化时停止，保留原索引与标签。
登记后回读索引、确认需求或当前里程碑的退出状态并写入日志。只有用户明确授权本地标签时才加 `--tag`。
