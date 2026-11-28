---
name: requirement-accept
description: 按确认规格验收已提交的候选版本。运行真实验收命令，核对 AC 并记录用户批准。
---

# requirement-accept

读取 [公共执行约定](../workflow-init/refs/common.md) 与 [N08](../workflow-init/refs/N08.md)。选择实际候选提交和仓库公开测试入口。
逐组运行 N08 的验收命令并记录脚本返回的证据。独立核对每个 AC 的语义覆盖、回归和需要的人工批准。候选无阻断且用户确实批准后执行 approve。结果明确区分未跑、失败、通过待批准和已批准。
