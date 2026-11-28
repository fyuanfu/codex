---
name: implementation-run
description: 按已批准的阶段 ExecPlan 实施。负责 TDD、实测证据以及安全停在可恢复检查点。
---

# implementation-run

读取 [公共执行约定](../workflow-init/refs/common.md) 和 [N07](../workflow-init/refs/N07.md)。核对 `workflow.py status REQ-xxx`、当前规格和计划。明确授权计算有边界；可按请求停在 Red。
每个行为增量先运行实际失败断言，再实现、重跑并检查回归。落实命令位置、退出码和观察。Red 中断只更新计划和执行日志。实施完成且已获授权后，用 `record REQ-xxx N07 --artifact <阶段计划> --authorized` 保存完成点。返回 `$requirement-accept` 和候选提交的准备要求。
