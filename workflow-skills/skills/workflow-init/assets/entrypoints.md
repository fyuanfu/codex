## 工作流 Skills V4

| 用户意图 | 调用 | 节点 |
|---|---|---|
| 初始化或检查升级 | `$workflow-init` | N00 |
| 导入资料 | `$project-intake` | N01 |
| 推进需求到实施计划 | `$requirement-develop` | N02–N06 |
| 单独评审规格 | `$requirement-review` | N03 |
| 根据已批准计划实施 | `$implementation-run` | N07 |
| 执行验收并记录批准 | `$requirement-accept` | N08 |
| 登记已批准交付 | `$delivery-register` | N09 |
| 恢复或定位当前任务 | `$workflow-resume` | N10 |
| 处理变更 | `$requirement-change` | N11 |

项目管理资料位于 `management/`，交付代码位于 `deliverables/`。已有项目以本仓库约定的路径映射为准。执行日志保存实际命令、证据、停点与下一条 Skill。已有索引、源码和历史验收继续有效。
