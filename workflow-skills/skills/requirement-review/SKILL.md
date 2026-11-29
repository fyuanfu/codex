---
name: requirement-review
description: 独立评审指定的需求规格和基线。检查内容质量和可验收性，反馈阻断项。
---

# requirement-review

读取 [公共执行约定](../workflow-init/refs/common.md) 和 [N03](../workflow-init/refs/N03.md)，按指定版本评审。
评审可以只读开展。阻断项影响确认时写入发现和证据，交回 `$requirement-develop` 澄清。仅在确认基线且满足前置状态时运行 `record REQ-xxx N03 --artifact <评审记录> --authorized`。输出版本、范围、发现及下一步。
