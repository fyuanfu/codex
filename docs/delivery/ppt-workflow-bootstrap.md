# PPT 工作流项目构建规范（Codex 执行入口）

版本：V1.0｜日期：2026-11-29｜规范状态：候选基线，用户选择执行即授权在目标工作区实施本规范明确的范围。

## 0. 给执行 Agent 的指令与任务边界

你是工作流项目的开发 Agent。加载并完整读取本文后，在用户指定的目标 Git 仓库（未指定时为当前工作区根目录）中开发一个可安装、可执行、可验证的 PPT 生产工作流，支持 Codex 和 Qoder。本文自包含；不依赖聊天历史，不要求另行取得面向人的指南，也不要求用户逐段复制提示词。不要把本任务理解为生成一份 PPT、生成项目方案或只搭建目录。

必须实际生成项目的规格、设计、阶段计划、Skills、工具源代码、依赖锁定、测试、示例和验收证据。执行顺序遵守第 9 节。正文中的目录与接口是待实现的契约，不表示已有代码。遇到技术不确定性，先做最小可运行验证；在规范允许的范围内选择简单方案并记录决策。不能因宿主缺失而伪造测试结果，不能为通过测试删减必须需求。仅在范围冲突、关键决策改变、依赖或权限缺失等实际阻塞时停下，并提供恢复方法。用户仅要求规划时不得实施。

禁止自动推送远端、创建远端仓库、覆盖用户已有改动、上传私密资料、使用未授权付费服务或绕过沙箱。已有项目先检查目录、分支、工作树、AGENTS.md 及适用的宿主规则，复用等价管理约定并记录映射；不随意覆盖。空目录可在授权范围内初始化 Git。独立 PPT 任务的审批不等于项目开发的审批。

复制启动方式（用户只需一次）：

```text
完整读取当前仓库中的 ppt-workflow-bootstrap.md，按其中定义的 Codex 开发流程，实际构建并验收完整的 PPT 工作流项目，支持 Codex 和 Qoder。授权执行规范内的开发、测试和本地文件生成；保留既有文件，不自动推送远端。不得只输出规划、空目录或 Skill 模板。记录真实证据和未通过项。
```

如果本文在远端，将上述路径替换成真实可访问的 Markdown 文件 URL，要求 Codex 先下载并核对正文版本及摘要；下载失败则报告 BLOCKED，不自行猜测规范。没有实际发布位置时使用本地路径，不编造远端链接。

## 1. 项目目标与必须需求

项目名建议 `agentic-presentation-workflow`（APE）。目标用户通过宿主 Skill 输入主题或资料，获得内容可信、叙事清楚、视觉一致、符合约定可编辑性的 PPTX，并能分阶段操作、审批、恢复、修改及复验。默认交付中文 16:9 PPTX，但任务规格可以覆盖默认值。不是所有任务都需要联网或图片生成。

| ID | 必须需求 | 验收标准 |
|---|---|---|
| REQ-01 | 任务初始化与隔离 | 建立独立 run ID、记录输入与来源、同名任务不覆盖，旧任务可重新打开 |
| REQ-02 | 完整业务流程 | P01–P14 均有实际行为和产物；G1–G4 管控下游；端到端固定资料案例生成可打开的 PPTX |
| REQ-03 | Skill 驱动 | 实现第 5 节十个入口及共享业务策略；用户不需逐节点编写提示词 |
| REQ-04 | 证据追溯 | AC→页面/备注→检查证据；事实性关键主张→evidence→source→原文位置；不可访问或无依据不能假装已核验 |
| REQ-05 | 视觉设计及样板 | design-system 与逐页设计受校验；standard 有实际样板；professional 必须样板；quick 可按规则跳过；检查实际渲染 |
| REQ-06 | 真实 PPT 生产 | 支持原生文本、形状、表格、图表、图片、备注和多页组装；至少保留需求指定的对象可编辑；实际渲染所有页面 |
| REQ-07 | 质量验证和门禁 | 综合评审与确定性检查独立于生成；P0/P1 未关闭或必需检查未执行不得交付 |
| REQ-08 | 恢复和修订 | 从另一会话恢复；输入、内容、设计、文件或证据变化使依赖失效；单页修改保留未受影响源并复验全套 |
| REQ-09 | 双宿主 | 同一核心 Skill 和工具安装到两宿主；分别实测发现、调用、状态持久化及独立运行端到端案例 |
| REQ-10 | 失败处理与权限 | 缺源、缺素材、渲染失败、审批拒绝、过期批准等有可诊断结果；禁止伪造通过；不绕开授权 |
| REQ-11 | 三档模式 | quick/standard/professional 可选，裁剪受约束，不能跳过基础事实、文件和视觉检查 |
| REQ-12 | 工程交付 | 可安装/可升级、锁定依赖、操作手册、测试、示例、项目交付索引与真实验收报告 |

非目标：GUI、远程服务、多租户、数据库集群、复杂分布式编排、强制图像生成、任意第三方模板完全无损编辑。已有 PPT 输入至少支持提取与作为参考重建；对未知模板的无损原位修改不承诺，须在任务验收标准中注明支持边界。V1 不强制不同宿主同时协作一个 run；同一 run 单写入者，可以在两宿主之间顺序恢复。

## 2. 必须实现的业务流程契约

每步运行前校验依赖，完成后验证产物并登记摘要。以表中 ID 作为流程定义、日志、测试和文档共同标识。G1 在 P02 后，G2 在 P06 后，G3 在 P09 后，G4 在 P13 后且 P14 前。

| 节点 | 输入 | Agent 操作要求 | 必须产物及退出检查 |
|---|---|---|---|
| P01 | 原始任务、资料、模式 | 提取受众、目的、背景、目标行为、内容范围、演示/阅读、时长、页数、语言、风格、格式、品牌、来源与未知 | 01-requirements/presentation-brief.md；关键目标不为空，重大未知未隐瞒 |
| P02 | P01 | 定义带稳定 AC ID、必须性、验证方法、通过条件及目标播放器的验收标准 | acceptance-criteria.md + acceptance-criteria.json；至少覆盖内容、事实、可读性、文件、编辑性；G1 |
| P03 | G1、输入资料 | 按研究问题解析、检索、提取事实、图表、来源、日期、位置和局限；标识矛盾、缺失与不可访问；用户资料按授权处理 | 02-content/research-report.md、source-index.json、evidence.json；证据可追溯，未知不冒充事实 |
| P04 | P03 | 分类、归纳、提炼观点，辨析原因、影响和比较；记录支撑证据、不确定性及反证 | content-model.md；关键主张区分 fact/inference/recommendation/illustration |
| P05 | P04、Brief | 按沟通目标选叙事策略，定义主线、章节、论证顺序、结论和行动；检验逻辑 | storyline.md；结论与目标及论据一致 |
| P06 | P05、AC、证据 | 分页，定义每页目的、主张、支持点、证据、承接、讲稿、视觉意图；评估时长与信息密度 | storyboard.md、slides-content.json；稳定 slide ID、顺序、AC 引用完整；G2 |
| P07 | G2、品牌/参考 | 确定尺寸、色彩、字体及回退、字号、网格、留白、图表、页脚、组件；验证字体存在 | 03-design/design-system.json、design-guidelines.md；主题可实现 |
| P08 | P06、P07 | 根据语义选视觉形式：流程→流程图、层级→架构图、对比→条形/表格、趋势→折线、时间→路线图、情景→图片；规定布局、焦点、素材和编辑要求 | slides-design.json；覆盖每个 slide ID，数据语义和布局约束明确 |
| P09 | P07、P08、样板素材 | 选 2–4 个或风险决定的代表页，生成并实际渲染，记录可读性、样式与技术可行性并修正 | prototype/prototype.pptx、逐页图片和 review.md；quick 有理由可 SKIPPED，G3 仍需检查设计 |
| P10 | G3、设计及数据 | 收集/生成必要素材；真实数据绘制图表；程序生成图形；外部图片和生成图标识来源、授权、真实性；样板素材可在 P09 提前准备 | 04-production/assets/、assets-manifest.json；文件存在、来源、摘要一致 |
| P11 | P06、P08、P10 | 按页制作原生对象；页面任务隔离；复用公共组件；不改变冻结规格，不擅改数据 | slide-source/、slide-jobs/；各页面可重建，完整顺序与 ID |
| P12 | P11、全局主题 | 统一组装、备注、图表与素材，生成 PPTX；实际渲染所有页并生成缩略图 | build/draft.pptx、build/slides/、contact-sheet.png、build-report.json；实际页数与 ID 顺序一致 |
| P13 | P12、AC、内容设计证据 | 独立综合检查事实、逻辑、视觉、结构和编辑性；缺陷分级；按最早影响节点修复，重新构建与复验 | 05-verification/review-report.md、defects.json、verification-results.json；每项必需 AC 有实际证据；G4 |
| P14 | G4、批准候选 | 核对文件及证据摘要；只登记准确候选，按任务要求附 PDF、讲稿、源文件 | deliverables/presentation.pptx、delivery-report.md、index.json；交付字节摘要等于已批准候选 |

内容与视觉评审不得只是把 JSON 字段存在性作为语义正确的证据。G1 审核目标/范围/AC，G2 审核事实/证据/叙事/完整性，G3 审核设计/样板可读性/一致性，G4 审核候选与 AC/缺陷/证据。P0（打不开、严重错误）、P1（必要内容缺失、关键不可读等）阻断；P2 仅在符合 AC 且有允许的处置时通过；P3 可记录遗留。缺陷严重度不能为通过门禁而无依据降低。

### 2.1 模式与审批策略

- quick：轻量内容产物（结构化契约仍必填），默认主题，独立样板可跳过并记录理由；若用户明确授权自动审批，可对满足条件的门禁自动登记。
- standard（默认）：完整流程，实际样板，四门禁默认需用户确认；用户可事先明确授权非高风险门禁自动通过。
- professional：深度研究及关键外部事实交叉验证；真实样板；G1–G4 必须人工批准；独立评审（优先独立 Subagent 或新会话）。

所有模式必须经过四个门禁及真实渲染、基础内容核验与文件检查。批准策略由任务初始化持久化，自动批准记录 actor=policy 而非 human；技术检查失败时任何策略不得通过。手工批准指用户对具体基线摘要的真实明确授权，不由 Agent 替签。无独立视觉评审能力或必须研究权限时，保留未完成的验收项并阻塞必要门禁。

## 3. 架构与技术约束

默认采用轻量本地文件工作流，不引入常驻服务、复杂 Agent 平台或数据库。主控 Agent 负责读取当前状态、调用业务 Skills、处理语义决策；确定性 CLI 是合法状态转换与交付的统一入口。只靠 SKILL.md 不能保证硬门禁，必须通过程序实现检查和拒绝逻辑。脚本并非安全隔离边界；遵守宿主权限并在项目操作手册写明可绕过文件规则的风险。

- 共用 Skill 源采用 Agent Skills 兼容的 SKILL.md（YAML name、description）及相对路径 references/scripts；宿主适配仅处理安装、调用与能力探测，不复制业务逻辑。
- 推荐 Python 3.11+ 实现跨平台状态管理、schema 校验、测试、安装；Node.js LTS + PptxGenJS 实现可编辑 PPTX；真实渲染可采用 LibreOffice headless + PDF 转 PNG 工具。具体版本、依赖、字体、执行命令必须在 M0 实测后锁定；没有验证不得声称兼容。备选工具必须证明满足相同 AC 后才能替换。
- 渲染引擎必须记录名称、版本、字体和页数；LibreOffice 渲染只证明该引擎下的结果，不代表 PowerPoint 桌面兼容；用户要求目标播放器实测但无法运行时记为未验证并阻断相应 AC。
- 研究、图片生成、视觉理解及 Subagent 按宿主能力使用；离线固定素材案例必须不依赖外部图片 API。外部研究或图片生成能力不可用时明确降级或阻断，不得伪造。
- 并行制作只允许各页独立源文件；主控独占更新状态、主题和最终 PPTX。采用 run 锁与原子写入、临时构建后替换，异常退出不标记通过。默认顺序执行也必须可用。

## 4. 目标项目结构

如下为绿地项目的最低职责结构。允许合并同职责文件或复用现有约定，但在设计中列出映射；不得通过删除职责简化需求。工作流代码开发管理和运行任务目录必须分离。

```text
agentic-presentation-workflow/
├── AGENTS.md                       # 长期规则、入口、验收命令
├── README.md                       # 安装、实际 Skill 调用、示例、限制
├── WORKFLOW.md                     # 项目开发工作流与管理入口
├── management/
│   ├── GOALS.md
│   ├── ROADMAP.md                  # M0–M5
│   ├── requirements/REQ-APE-001.md # 本文需求的正式规格及 AC
│   ├── design/APE-design.md
│   ├── decisions/                 # ADR 及已确认取舍
│   └── harness/
│       ├── build/phase-00-foundation.md ...
│       ├── context/                # 开工后记录重要发现
│       ├── code_review/            # 实际评审记录
│       └── build-log.md
├── skills/                         # 唯一业务 Skill 源
│   ├── ppt-init/SKILL.md
│   ├── ppt-brief/SKILL.md
│   ├── ppt-content/SKILL.md
│   ├── ppt-design/SKILL.md
│   ├── ppt-produce/SKILL.md
│   ├── ppt-review/SKILL.md
│   ├── ppt-deliver/SKILL.md
│   ├── ppt-run/SKILL.md
│   ├── ppt-resume/SKILL.md
│   ├── ppt-revise/SKILL.md
│   └── _shared/                    # 不作为独立 Skill；模板/策略源
├── adapters/                       # Codex/Qoder 安装及能力差异
├── workflow/definition.json        # P01–P14、G1–G4、DAG、模式、依赖
├── schemas/                        # JSON schema 与版本
├── templates/                      # 任务产物、设计主题、页面组件
├── src/                            # 状态、校验、PPT 构建、渲染与交付 CLI
├── scripts/install.py              # 安装/升级/预检入口
├── tests/                          # 单元、集成、负例、端到端、评测
├── examples/                       # 固定输入和可公开素材
├── docs/                           # 用户指南、架构与验证说明
├── runs/                           # 独立 PPT 任务；默认 gitignore
├── deliverables/                   # 工作流项目自身发布与验收索引
├── package.json / package-lock.json
└── pyproject.toml / 选用的 Python 依赖锁定文件
```

目录示意中的 `...` 和斜杠并非文件名。必须创建实际阶段计划及明确的依赖文件，不能留下占位路径。`.agents/skills/` 与 `.qoder/skills/` 为安装目标，由安装器从共用源生成自包含副本；引用文件也随安装包进入各 Skill，避免只复制 SKILL.md 后路径失效。源与副本不得手工双维护。已存在同名非托管文件、修改过的托管文件或其他冲突必须报告，不能覆盖；重复安装幂等，升级有摘要清单与明确授权。Windows 使用 pathlib 等跨平台 API，不强制 symlink 或 Bash。

任务运行目录：

```text
runs/<run-id>/
├── inputs/                         # 原始资料或只读引用索引
├── 01-requirements/
├── 02-content/
├── 03-design/
│   └── prototype/
├── 04-production/
│   ├── assets/
│   ├── slide-jobs/
│   ├── slide-source/
│   └── build/slides/
├── 05-verification/
├── approvals/                      # 独立版本化批准记录
├── workflow-state.json             # 当前状态
├── events.jsonl                     # 追加式日志
└── deliverables/                   # 此次 PPT 的交付件
```

每个 run 创建独立 ID，禁止路径穿越与写入其他 run。输入引用若指向外部文件要固定摘要；源变化触发重新确认。每个阶段产物遵守第 2 节。项目代码自身的验收放根目录 deliverables，不与某次 PPT 混淆。

## 5. Skills 与实际用户入口

每个 Skill 必须具备触发范围、明确前置状态、输入、执行方法（引用具体策略）、输出、调用 CLI 的实际命令、失败和停止规则、测试案例。策略详述放 references，避免将所有内容塞进主 Skill。所有入口接受明确 run ID；初始化时由工具分配。仅允许 ppt-init 无 run ID。主控读 workflow/definition.json 和状态，不硬编码另一份依赖图。

| Skill | 最少用户输入 | 实际职责 |
|---|---|---|
| ppt-init | 目标、资料路径或文本；可选模式 | 创建任务、登记资料/权限、返回 run ID 与下一步 |
| ppt-brief | run ID | P01–P02；执行 G1 检查、停在审批或继续 |
| ppt-content | run ID | P03–P06；有批准 G1 才可推进；G2 |
| ppt-design | run ID | P07–P09；实际样板渲染；G3 |
| ppt-produce | run ID | P10–P12；构建并实际渲染；失败保留证据 |
| ppt-review | run ID | P13；独立检查、缺陷修复及复验；G4 |
| ppt-deliver | run ID | P14；只接受与批准一致的候选 |
| ppt-run | run ID，可选明确审批决定 | 按 DAG 执行到首个待审批、阻塞或完成；分派相应 Skills；处理 reject 和自动策略 |
| ppt-resume | run ID | 核对文件摘要、状态和批准；恢复首个可执行节点，报告下一步；授权继续后执行 |
| ppt-revise | run ID、修改要求/页面 | 分析影响，记录变更，废止受影响依赖和批准，重建与复验 |

Codex 项目级安装目标 `.agents/skills/<name>/SKILL.md`，采用 `$ppt-run` 等显式调用；Qoder CLI 安装目标 `.qoder/skills/<name>/SKILL.md`，采用 `/ppt-run` 等入口。以安装时实际宿主文档及帮助命令验证。Qoder 同名用户级 Skill 可能覆盖项目级，应在预检报告冲突。不可通过假想的 Skill-to-Skill API 编排：若宿主没有可靠嵌套调用，主控加载对应业务 Skill 的完整规则和引用，并记录实际采用步骤；仍须走同一 CLI 状态入口。独立审查可使用真实 Subagent 或单独会话，不能仅以主 Agent 改角色冒充独立性。

安装命令契约：`python scripts/install.py --repo <目标路径> --host codex|qoder|both`；提供 `--check`、`--update`，默认不改用户级目录。安装器源摘要与实际安装清单必须可查。若安装到独立业务仓库，须同时提供可调用的运行工具、工作流定义和 schema 的自包含运行包，并在 README 明确依赖安装；不能只复制 Skills。也支持直接在本项目根目录运行。

## 6. 数据契约与状态机

所有结构化文件含 schema_version；运行产物含 run_id、revision 或版本标识。使用 JSON Schema 校验结构、引用关系由程序校验。Markdown 面向阅读，结构化数据负责状态、引用和精确事实；可读副本由结构化文件派生或在评审时检查一致性。下面是必须字段的最低集合，不是实现完成的 schema。

| 对象 | 最低字段及约束 |
|---|---|
| Task/Brief | run_id、mode、goal、audience、scope_in/out、input_refs、constraints、unknowns、approval_policy |
| AC | ac_id、description、mandatory、verification_method、pass_condition、target_environment |
| Source | source_id、kind、uri/path、title、access_status、retrieved_at、content_hash（可读取文件时）、授权及限制 |
| Evidence | evidence_id、source_id、locator（页/段/行/表格/时间等）、fact_or_excerpt、units（数据适用时）、verification_status、limitations |
| SlideContent | slide_id、order、purpose、title、claim、claim_type、supporting_points、evidence_ids、ac_ids、speaker_notes、visual_intent |
| DesignSystem | size、palette、fonts/fallbacks、typography、grid/margins、components、chart_rules |
| SlideDesign | slide_id、layout、visual_type、regions、asset_requests、editable_requirements；数据与 content 引用一致 |
| Asset | asset_id、slide_ids、path、sha256、origin、license_or_authorization、generated、required |
| Candidate | candidate_id、pptx_path/hash、ordered_slide_ids、input_baseline_hash、render_manifest/hash、build_environment |
| CheckResult | check_id、ac_ids、candidate_hash、method、status、observed_result、evidence_paths/hashes、environment、timestamp |
| Defect | defect_id、slide_ids、severity、category、ac_ids、evidence、impact、status、fix、retest_refs |
| Approval | gate_id、run_id、baseline_hash、evidence_hashes、actor_type、decision、timestamp、authorization_reference、policy_id |
| State | run_id、schema_version、revision、mode、node_states、gate_states、artifact_hashes、active_candidate、next_action、blockers |
| Event | event_id、run_id、revision、time、actor、action、from/to、affected_ids、evidence_refs、reason |

ID 在 run 内唯一，所有引用可解析；页序连续，删除页后保留历史 ID 不重用。源不可访问时状态必须为 unavailable/unknown，不创建虚假事实。事实主张须追溯已核验的证据；示例、推断、建议明确区分，不强迫建议被包装成事实。图表数据与证据引用一致。必须 AC 可以映射到页面、备注或全局产物（如文件格式、编辑性）；禁止为每个非页面 AC 强制伪造页 ID。

### 6.1 状态转换

节点状态：NOT_STARTED、RUNNING、COMPLETED、FAILED、BLOCKED、STALE、SKIPPED；仅 quick P09 可按理由 SKIPPED，其他节点不可无故跳过。门禁状态：PENDING、WAITING_APPROVAL、PASSED、REJECTED、BLOCKED、STALE。任务派生状态：NEW、IN_PROGRESS、WAITING_APPROVAL、BLOCKED、DELIVERED、STALE。FAILED 节点保留历史后可以重试。不得在必要依赖未完成、适用门禁未通过时启动下游。

```text
init -> start(node) -> write artifacts -> validate -> complete(node)
                       | failure -> fail/block -> retry
complete(pre-gate) -> review -> waiting_approval or policy decision
approval(valid baseline + evidence) -> PASSED -> next node
reject/change -> affected nodes & dependent gates STALE -> recompute
P13 + G4 PASSED -> deliver exact candidate -> DELIVERED
```

门禁批准绑定上游依赖基线及评审证据摘要；G4 额外绑定 PPTX、完整渲染清单、检查结果和缺陷处置。审批后任何必要依赖变化立即使批准失效；每次 resume/next/deliver 均重新核验实际文件摘要，不能信任旧状态。不能以目录存在、测试命令预期输出或 Agent 的完成声明代替实际结果。历史批准、缺陷、检查和交付记录保留，不覆盖以消除失败。

### 6.2 修订、恢复与并发

将 P01–P14 与门禁构成有向依赖图，变更从最早受影响节点开始，失效传递到依赖的节点、门禁和候选；恢复从第一个合法可执行步骤开始。单页布局修改使对应设计、样板确认（按基线实际影响）、该页源、组装与综合验收失效，不重做未受影响的研究和其他页源。内容/证据改变则重新评审受影响的内容。全局主题改变则使所有相关页面重建。P13 发现问题后创建修复事件，修复后返回新的 P13；不得在验证中偷偷改变基线。

单写入者锁定 run；同一 run 可分配多页读取共享基线和写独立页文件，由主控登记状态。异常锁恢复须核对没有活跃执行者，且保留旧状态证据；不能把中断中的 RUNNING 自动改为 COMPLETED。恢复跨会话不依赖聊天记录。

## 7. 确定性工具接口

实现稳定 CLI，建议 `python -m ape ...`（由 pyproject 安装实际包；如改名须统一 README、Skills、测试）。退出码约定：0 为请求操作成功；非零为失败或阻塞；`next` 可正常返回明确 WAITING_APPROVAL/DELIVERED 等状态，不代表已交付。提供 JSON 输出与人可读诊断，错误不静默吞掉。

| 命令契约（参数可扩展） | 实际行为 |
|---|---|
| `doctor --host codex|qoder|both` | 检查实际版本、依赖、字体、渲染及权限，区分可选与必需 |
| `init --input <path> --goal <text> --mode standard` | 创建 run、来源清单、状态，输出 ID |
| `status --run <id>` / `next --run <id>` | 核查摘要及依赖，给出当前状态和合法下一步 |
| `start --run <id> --node Pxx` | 检查依赖及锁，开始执行 |
| `complete --run <id> --node Pxx` | 校验产物、引用与必需证据，拒绝非法状态 |
| `fail --run <id> --node Pxx --reason <text>` | 记录失败与可恢复条件 |
| `gate-check --run <id> --gate Gx` | 校验门禁技术前提，输出待批准基线摘要 |
| `approve/reject --run <id> --gate Gx --baseline <hash>` | 记录实际授权引用或允许的策略；拒绝过期或检查失败基线；提供分别可运行的 approve、reject 命令 |
| `build --run <id>` | 真实 PPTX 组装；记录工具版本与输入摘要 |
| `render --run <id>` | 真实逐页渲染；记录页数、图片和退出码 |
| `verify --run <id>` | 包、结构、引用、尺寸、素材、原生对象、几何初筛和必需检查证据汇总；语义及视觉人工/Agent 评审另行记录 |
| `revise --run <id> --change <path>` | 根据经校验的变更影响记录废止节点、审批与候选，返回下一步 |
| `deliver --run <id>` | 只有 G4 对当前候选有效、必需证据齐全时原子复制并登记交付；重试幂等 |

工具应限制状态路径和输出路径在 run 内；所有引用需存在，防止越界；不得接受随意外部脚本执行作为验收入口。对错误数据、超出页面、文本溢出、元素重叠使用有依据的程序初筛；意图合法的重叠需标注与视觉确认，不能把几何启发式说成绝对保证。生成 PPTX 后解析 OOXML 包验证原生文本/图表/表格对象及页序；校验嵌入关系与素材可读。实际逐页渲染和视觉检查缺一不可。P13 必须读取实际候选与所有页面图像、全局缩略图；可用独立视觉 Agent，也可有明确身份的人工验收记录。无法观察图像时不填写视觉 PASS。

## 8. 质量评审策略及证据

内容评审：抽取候选中的文字、备注与图表数据，按 AC/SlideContent/Evidence 核对，检查事实、数字、口径、核心观点、论证充分性、重复与遗漏。仅存在证据 ID 不代表证据正确。独立评审应从真实材料核对关键主张。视觉评审：检查所有实际渲染页的文字可读性、溢出、遮挡、对齐、留白、色彩对比、视觉层级、图表表达与整套一致性，记录 slide ID 与具体观察；使用缩略图检查整体风格，不能以缩略图代替逐页观察。文件评审：真实 PPTX 解析、页数、目标渲染、关系、原生对象和所需格式。

每个必要 AC 必须有真实 CheckResult，PASS/FAIL/NOT_RUN/BLOCKED 区分明确；验证结果与候选摘要绑定。Agent/人工审查证据标识为 semantic/visual，程序证据标识为 deterministic；脚本通过不是语义正确的证明。仅由测试夹具产生的模拟结果必须带 fixture 标记，不能写入真实 run 的批准记录。用户人工接受非阻断缺陷需要记录理由，不允许跳过必须 AC。最终交付报告列出实际通过、未验证限制、遗留项和文件摘要。

## 9. 按 Codex Harness 流程开发这个项目（必须执行）

本节是开发项目的阶段（M0–M5），不是 PPT 业务节点（P01–P14）。参考 https://github.com/fyuanfu/codex/blob/main/AGENTS.md 、https://github.com/fyuanfu/codex/blob/main/docs/delivery/codex-harness-workflow.md 及 https://github.com/fyuanfu/codex/blob/main/docs/delivery/workflow-skills.md 。即使网络不可访问，也可按本节完成规范内开发并记录外部来源未复核。

**开工：** 检查当前仓库和权限，登记一个项目开发工作项；必要时先安装现有 Codex V4 工程工作流（仅当用户已有安装或授权且来源版本可核验），调用对应项目初始化/需求/实施/验收 Skills；否则按本文自包含规则建立等价 Harness，不让外部安装成为必需网络依赖。先落盘 GOALS、REQ-APE-001、技术设计、ROADMAP。规格将 REQ-01…12 展开为可测 AC；设计记录对象、数据流、接口、工具选型、状态不变量、验证策略及实际风险。将本文作为规范来源保留摘要。对超出本文的重大取舍取得授权。

| 里程碑 | 范围与阶段契约 | 退出条件 |
|---|---|---|
| M0 规格和技术探针 | 现状；需求规格、设计、路线；验证环境、实际最小 PPTX 构建与渲染；核实两宿主 Skill 接口；记录 ADR | 规格与本文追溯完整；工具探针实际运行，明确不可用环境；各阶段可执行计划 |
| M1 工作流核心 | 任务隔离、DAG、schema、状态/门禁、摘要、批准、日志、恢复与修订影响算法 | 单测及负例实际通过；非法转换/过期批准/损坏文件拒绝；中断可恢复 |
| M2 需求内容与视觉 | 实现 ppt-init、brief、content、design 及策略/模板；实际样板与内容证据链 | 用固定资料完成 P01–P09 及前三门禁；真实样板渲染；引用与 AC 校验 |
| M3 生产与验证 | P10–P14；真实素材、页面制作、组装、渲染、检查、修复与交付 | 真实可编辑 PPTX；全部实际页面渲染；缺陷修复复验；无批准或文件篡改无法交付 |
| M4 宿主编排与安装 | ppt-run/resume/revise、两个安装适配、独立工作区安装、错误处理、跨会话 | 真实 Codex 与 Qoder 分别发现并执行 Skills；通过审批停点、恢复和局部修改测试；如果宿主缺失记录 BLOCKED |
| M5 集成验收与发布 | 固定案例、负例、安装升级、跨宿主测试、独立评审、项目交付索引和手册 | REQ-01…12 全部必须 AC 有实际证据；版本化索引；未实测项不标为通过 |

每个阶段开工前生成 `management/harness/build/phase-xx-*.md`：列出目标、范围/非目标、前置条件、关联 REQ/AC、允许改动、测试命令、退出条件、阻塞与恢复。复杂阶段按可独立验证增量展开为 ExecPlan；计划明确 Progress、Decisions、Discoveries、验证方式及交接，不重复管理另一份状态。当前授权允许按上述里程碑连续实施，无需人为暂停每个小增量，若用户只授权某阶段则在其边界停止。

确定性工具采用测试驱动：先写真实预期失败的测试（Red，确认失败原因不是缺依赖），实施并重跑（Green），必要重构并回归；对语义 Skills 采用固定任务、负例、输出契约和独立评价，不用假 Red。每阶段结束实际运行检查并记录版本、命令、退出码、日志路径、证据摘要和未验证项。独立检查需求/实现/测试追溯和范围；修复阻断问题。更新 build-log 和相关 context；执行日志追加记录，不把计划当实测。不为实现后续阶段而忽略当前失败。

项目状态区分 NOT_STARTED/IN_PROGRESS/BLOCKED/COMPLETED。缺少宿主时仍可完成不依赖它的实现及测试，双宿主验收保留 BLOCKED；不得把其他宿主的成功算成它已通过。项目完成标准由第 10 节规定，不是所有文件已创建。

## 10. 实际测试与验收方案

### 10.1 固定端到端验收案例 E2E-01

创建 `examples/quality-report/`，附明确标记为虚构的固定业务资料（无需网络）：某软件质量团队 A/B/C 三个月测试执行数分别为 100、120、150，发现缺陷数 10、12、15；新增一个保存失败后可重试的场景，约束“不丢失编辑内容、成功后只有一条记录”。要求生成 6 页中文、16:9、面向研发主管的 10 分钟技术汇报，含封面、数据趋势、问题/局限分析、保存验证机制流程图、实施计划、总结；数据不可推断缺陷率改善，明确这组样例中发现缺陷数/执行数均为 10%，不等同产品真实缺陷率。必须原生可编辑的标题、正文、图表和流程图主要形状，含来源、备注，实际逐页渲染。示例资料要完整给出上述事实和约束，测试不得从预制正确 PPTX 复制交付。

执行：安装到干净工作区→通过宿主调用 ppt-init→ppt-run→逐个审批（测试执行者依据实际展示的版本决定；如授权使用 quick 自动策略，应明确记录）→生成实际候选→观察所有页与独立核验→批准 G4→交付。检查页数=6、语言/数据/约束/AC、图表数据、原生对象、逐页图片、来源及备注；确认总结没有无依据的改善结论。产物保存于该次 run，记录宿主版本、命令和原始日志。两宿主各自独立运行一次，使用新任务 ID；一侧不能复制另一侧的完成状态。固定夹具的正确结果可作测试 oracle，但不得提前替 Agent 填写全部业务产物。

### 10.2 验收矩阵（最低测试集合）

| ID | 场景 | 必须观察的结果 |
|---|---|---|
| T01 | 初始化、同名任务、多次安装、冲突文件 | run 独立；重复操作幂等；不覆盖现有文件 |
| T02 | 未批准 G1 直接开始 P03、跳过 G2/G3、无 G4 交付 | 实际工具拒绝并保持原状态 |
| T03 | 无效 JSON、断链证据、未知 AC、重复页 ID、恶意路径 | 实际拒绝或阻断，诊断具体错误 |
| T04 | 未知来源或伪造事实、错误数据（把 15 写为 18） | 内容检查发现错误；必需事实未核验时阻断 |
| T05 | 实际注入遮挡、溢出、缺失素材或不可读字体 | 渲染/视觉/文件检查真实发现缺陷或明确限制；修复后复验 |
| T06 | 构建/渲染命令失败 | 非零退出，不记录 PASS，保留原始失败日志 |
| T07 | 用户拒绝某门禁；审批后改变内容、PPTX 或证据 | 下游停止；旧审批失效；交付拒绝 |
| T08 | 在 G2 或 P11 中断，关闭会话，新会话恢复 | 状态和来源可追溯；不重复无关工作，不将 RUNNING 伪造完成 |
| T09 | 只重做一页流程图 | 其他页源摘要保持不变；相应审批失效；重新组装与全量验证 |
| T10 | 真实 PPTX 结构、原生图表/表格/图片/备注 | 打开或渲染实际文件；检查对象及数据，而非仅文件名存在 |
| T11 | quick/standard/professional 模式 | quick 独立样板可记录跳过，standard/professional 样板真实；均不跳过必需验证；professional 人工批准 |
| T12 | Codex 新会话，独立安装并运行 E2E-01 | 真实 Skill 发现、实际业务步骤、可打开 PPTX 与验收证据 |
| T13 | Qoder 新会话，独立安装并运行 E2E-01 | 同 T12，独立证据；缺环境标 BLOCKED |
| T14 | 两宿主先后接手同一 run | 按已持久化状态恢复，过期批准不被继承；没有并发写入 |
| T15 | 网络/图片 API/视觉能力缺失 | 合法离线降级或必要 AC 阻塞；不伪造结果 |
| T16 | 已有 PPT 输入、来源提取、参考重建 | 正确记录原页位置；目标编辑性及保真限制明示；不覆盖原文件 |

测试应同时包含单元、真实集成、宿主实测、人工/语义视觉审查。模拟测试可检验状态机，但不得替代 E2E-01、实际渲染或宿主实测。额外建立评测任务清单与评分规则，使用相同输入对比直接生成与工作流（若成本或权限不足，标记未执行，V1 不要求证明统计意义上的优越性）。评测记录必须 AC 满足率、事实错误、叙事、视觉质量、返工次数、耗时与 Token（可获得时）。

### 10.3 项目完成判据

项目根 `deliverables/index.md` 指向实际版本、安装包或代码入口、用户手册、需求追溯矩阵、测试报告、真实 run 位置及剩余限制。记录源码提交 SHA（如已提交；未提交则记录工作树摘要），将验收与确切候选关联。必要时用独立目录或新会话按 README 重装复验。若未获授权提交，仅交付本地工作树及实际差异，不伪造 commit SHA。

只有以下全部满足才能声明 COMPLETED：所有必须 REQ/AC 实现且实际通过；E2E-01 两宿主真实运行；每项必要负例实际执行；无 P0/P1；无未验证的必须 AC；说明限制且交付索引可访问。否则输出 PARTIAL 或 BLOCKED，明确已完成、未完成、实际阻塞、证据路径与复验命令。不得把自动化脚本测试通过解释为双宿主语义质量已验收。

## 11. 最终报告与复用方法

结束时只报告实际结果，不输出大量无意义执行过程：

1. 项目绝对路径及关键文件路径，实际完成的里程碑与未完成项。
2. Skills 安装入口、实际可复制的 Codex/Qoder 操作示例（根据实测命令）。
3. 实际生成的 E2E PPTX、逐页渲染、检查报告、测试命令与结果链接或路径。
4. 需求→实现→验证追溯和各宿主验收状态，已知限制与恢复方法。
5. Git 差异、版本或提交（仅实际发生），未经授权不推送。

项目使用示例（这是目标接口，交付时以实测为准）：在 Codex 中执行 `$ppt-init 根据 inputs/ 中资料生成面向研发主管的六页中文 PPT，standard`，取得 run ID；`$ppt-run <run-id>`；针对显示的 G1、G2、G3 和 G4 基线逐一批准或拒绝；`$ppt-resume <run-id>` 跨会话接手；`$ppt-revise <run-id> 重做 S04 的流程图`。Qoder 使用对应 `/ppt-init`、`/ppt-run`、`/ppt-resume`、`/ppt-revise`。用户无需再次复制业务步骤提示词。维护流程应根据实际偏差改进 Skill 或确定性检查，再使用独立任务回归。

## 12. 依据、版本与未决验证

本规范基于用户已确认的 PPT 生产候选流程和 2026-11-29 实际读取的 fyuanfu/codex 主线 AGENTS.md、README.md、ROADMAP.md、Harness 及 V4 Skills 指南；参考 [OpenAI Codex Workflow](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)、[ExecPlan](https://developers.openai.com/cookbook/articles/codex_exec_plans)、[Codex Skills](https://developers.openai.com/codex/skills)、[Qoder CLI Skills](https://docs.qoder.com/cli/Skills)、[Qoder Subagent](https://docs.qoder.com/cli/subagent)、[Qoder Headless](https://docs.qoder.com/cli/run-in-scripts)。Qoder CLI 文档已于 2026-11-29 核查；实际宿主版本、权限、技能发现、独立评审、中文渲染和目标播放器仍需 M0/M4/M5 实测。参考 [PPTAgent](https://github.com/icip-cas/PPTAgent) 和 [Anthropic PPTX Skill](https://github.com/anthropics/skills/tree/main/skills/pptx) 时先核验许可证和能力，不直接复制未经审查代码。

本文选定的十个 Skills、轻量文件状态机、Python/Node 工具路线和默认模式为工程建议，实际版本与替代工具通过 ADR 管理。本文是构建规范，不是已实现的仓库；其独立加载和真实运行能力必须以项目验收证据证明。
