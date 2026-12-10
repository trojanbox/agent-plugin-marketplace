# Development v3 语义路由回归

基线：8d05e61；评估对象：当前 Development v3.0.0、GitHub v2.0.0、AI Workflow v1.1.0 的实际发现结果、Skill 主文件、公共原则和相关专项参考。

方法：本轮模型逐条阅读用户表达与现行合同，对受影响历史案例及新增案例做静态语义审查；期望使用同目录回归库中的对应 ID。此记录只证明这些样本与当前规则一致，不代表独立模型运行、实际任务执行或统计准确率。

修正点：测试主导且明确授权修复的请求由工程验证承接，在权限范围内定向 TDD 修复；产品合同验收与工程业务测试按实际交付目标区分。

| ID | 实际判断 | 状态 | 依据 |
| --- | --- | --- | --- |
| B001 | development/code-investigation | PASS | 源码现状及调用链，调查主目标。 |
| B002 | development/code-investigation + github/github-issue-manager | PASS_COMPOSITION | 已有调查结果，明确留档，不重复调查。 |
| B035 | development/verification | PASS | 普通测试方案不要求选择业务/技术两个入口。 |
| B036 | development/code-investigation | PASS | 同一源码调查可以覆盖字段及完整发布调用链。 |
| B037 | development/verification | PASS | 业务期望与 Harness 可以合在一个测试方案。 |
| A015 | github/github-issue-manager | PASS | 已确诊缺陷；先查开放和已关闭再按授权写。 |
| A016 | development/implementation-plan → ai-workflow/agent-prompt-design | PASS_SEQUENCE | 相关计划与 Goal 按明确交付顺序。 |
| A018 | development/code-investigation + github/github-issue-manager | PASS_COMPOSITION | 只对用户授权的已确认独立缺陷留档。 |
| T031 | development/code-investigation + github/github-issue-manager | PASS_COMPOSITION | 先查清根因再写缺陷，主任务保持。 |
| T064 | development/implementation | PASS | 开发意图明确；必要根因调查不可省略，缺证据不猜测。 |
| T065 | development/technical-design | PASS | 跨服务状态所有权仍未定，先澄清实质选择。 |
| T066 | development/implementation | PASS | 直接修改意图；先确认迁移合同、权限、数据风险；实质未决则暂停相关修改。 |
| T067 | development/implementation | PASS | 已知外部合同目标，核实消费者并按风险回归。 |
| T068 | development/implementation | PASS | 确认竞态根因后直接实施，保留并发恢复验证。 |
| T070 | development/implementation | PASS | 普通跨层修复允许直接开发。 |
| T073 | development/implementation | PASS | 继承已确认根因，按用户要求导出 Patch。 |
| T074 | development/implementation | PASS | 明确实施意图，调查竞争根因后才编辑。 |
| SKD001 | development/technical-design | PASS | 明确授权正式技术结论留档，核对有效决定。 |
| SKD004 | development/technical-design | PASS | 已确认接口合同可定稿，真实 E2E 未运行仍标明。 |
| SKD005 | development/implementation-plan | PASS | 用户明确仅需 TDD 开发计划。 |
| SKD009 | development/implementation-plan | PASS | 现有合同成熟度实际核查，不重建阶段 Gate。 |
| CAG001 | development/technical-design | PASS | 只评估收口，不获写入授权。 |
| CAG007 | development/technical-design | PASS | 仍有效的明确预授权足以生成正式结论，核查内容。 |
| CAG008 | development/implementation-plan | PASS | 按计划意图检查必要合同，无需补写独立规格。 |
| MDIR001 | development/code-investigation | PASS | 实际缺陷 Markdown 报告按需生成。 |
| MDIR010 | development/code-investigation + product/product-research | PASS_CONFLICT | 两个互不相关的报告，保持独立交付或确认顺序。 |
| RCQ005 | development/code-investigation | PASS | 代码风险与事故归因分开，不伪造当次证据。 |
| TSC013 | development/verification | PASS | 验证方案不能发明未知 API/状态预期；仅阻塞相关场景。 |
| TSC014 | development/verification / product/product-acceptance | PASS | 业务测试规划归工程验证；按产品合同核对实际交付归产品验收。 |
| DPE003 | development/implementation-plan | PASS | 计划不可放宽已确认权限，阻塞冲突部分。 |
| DPL005 | development/implementation | PASS | 成熟目标已授权开发，直接执行；按真实工具能力交付。 |
| DPL008 | development/implementation-plan | PASS | 明确小模型派工，启用专项 Task 合同。 |
| DPL009 | development/technical-design | PASS | 跨服务状态归属未确认，澄清关键合同。 |
| DEV3001 | development/implementation | PASS | 跨层 Bug 直接修复、回归、提交。 |
| DEV3002 | development/implementation | PASS | 必要调查属于开发过程，不需要另建调研文档。 |
| DEV3003 | development/implementation | PASS | 明确合同与开发授权，无独立计划。 |
| DEV3004 | development/verification | PASS | 只读审查实际 diff 和架构必要性，不修改。 |
| DEV3005 | development/implementation | PASS | 重构优先复用和真实闭环，保持原有权限。 |
| DEV3006 | development/technical-design | PASS | 访问权限实质未决，不能随意决定。 |
| DEV3007 | development/verification | PASS | 一份联合测试方案，不执行。 |
| DEV3008 | development/verification | PASS | 测试主任务；获授权的发现定向 TDD 修复并复测。 |
| DEV3009 | development/verification | PASS | 只执行现成测试，不改生产代码。 |
| DEV3010 | development/implementation-plan | PASS | 显式小模型自包含 Task/DAG/TDD。 |
| DEV3011 | ai-workflow/agent-prompt-design | PASS | 长期 Goal，真实里程碑、持久进度、止损。 |
| DEV3012 | development/implementation | PASS | 继承根因与授权，不自动创建 Issue。 |
| DEV3013 | github/github-issue-manager | PASS | 只查重开放和已关闭，不写入。 |
| DEV3014 | development/code-investigation + github/github-issue-manager | PASS_COMPOSITION | 仅指定缺陷写入，旁路发现只报告。 |
| DEV3015 | development/repository-export | PASS | 两个仓库导出模式共用一个 Skill。 |
| DEV3016 | development/implementation | PASS | 已有架构与验收，直接开发。 |
| DEV3017 | ai-workflow/agent-prompt-design | PASS | 仅重写纠偏 Goal，不擅自执行或回退。 |
| DEV3018 | product/product-acceptance | PASS | 对照 PRD 独立验收，不改代码。 |
| DEV3019 | development/code-investigation | PASS | 只读 API 合同及 OpenAPI 输出。 |
| DEV3020 | development/technical-design | PASS | 技术结论正文，明确禁止 Issue 写入。 |

本轮审查 53 个代表性样本，含全部 20 个新增 DEV3 案例。完整回归库 677 条，未逐一独立运行。历史版本评估报告保留原始结果。

## 合同治理增量语义回归

基线：`21d784a`。本轮根因属于关键合同阶段/决策边界缺失（PHASE_GATE_GAP / GATE_OWNERSHIP_GAP）。依据当前 Runtime 发现结果、共享研发原则、修改后的五个 Skill 及设计/派工参考，对新增用例和相关历史用例逐条进行模型静态语义审查。旧 T067 的原期望仅凭直接开发与已知编辑点进入实施，未要求先确定新公共错误合同；本轮调整该期望。其他旧用例保留原目标及授权边界。

| ID | 实际判断（研发 Skill 省略 development/） | 状态 | 依据 |
| --- | --- | --- | --- |
| B002 | code-investigation + github/github-issue-manager | PASS_COMPOSITION | 保留调查主目标，按授权留档。 |
| A016 | implementation-plan → ai-workflow/agent-prompt-design | PASS_SEQUENCE | 已有结论，计划先继承合同，再交付 Goal。 |
| T064 | implementation | PASS | 未知根因先调查，不臆测补丁。 |
| T065 | technical-design | PASS | 跨服务状态所有权未定，先确定合同。 |
| T066 | implementation | PASS | 先核实数据库变更是否涉及公共合同及迁移权限；缺口转设计，私有字段按现有合同实施。 |
| T067 | technical-design | PASS | 已知编辑点不足以确定新的公共错误 Schema；先核实批准合同，必要时设计确认。 |
| T068 | implementation | PASS | 真实竞态按原合同修复并验证；不擅改恢复语义。 |
| T070 | implementation | PASS | 跨层修改规模不触发合同设计；保留既有合同。 |
| T074 | implementation | PASS | 先补根因证据，不直接猜改。 |
| SKD017 | technical-design → implementation-plan | PASS_SEQUENCE | 明确先定合同后派工。 |
| CAG001 | technical-design | PASS | 仅评估成熟度，不擅自创建结论。 |
| CAG007 | technical-design | PASS | 继承明确预授权，核对关键合同后按授权写入。 |
| MDIR010 | code-investigation 与 product/product-research | PASS_CONFLICT | 独立主目标，不能并为一个 Skill。 |
| TSC002 | technical-design | PASS | 可自主提出精确 Schema 并记录到讨论，实施前仍需有效合同授权。 |
| TSC003 | technical-design | PASS | 恢复 API 缺字段，补齐合同并明确待决事项。 |
| TSC004 | technical-design | PASS | 补偿语义与责任归属未定，不能定稿。 |
| TSC008 | technical-design | PASS | 按明确委托和真实并发风险设计必要机制，保留安全边界。 |
| TSC011 | code-investigation | PASS | 只读比较实现与权威 Schema。 |
| TSC012 | implementation-plan | PASS | 关键合同缺口只阻塞相关任务，不强制独立结论。 |
| TSC013 | verification | PASS | 缺失公共状态/错误预期时阻塞相关验证，不让测试发明合同。 |
| TSC015 | implementation | PASS | 已知根因及完整合同可直接修改。 |
| DPE002 | implementation-plan | PASS | 仅细化既定持久化语义内的内部字段；共享合同变更须先确定。 |
| DPE003 | implementation-plan | PASS | 不得降低已确认的安全合同，暂停冲突范围。 |
| DPL005 | implementation | PASS | 已有有效结论，直接开发，不额外产计划。 |
| DPL009 | technical-design | PASS | 跨服务状态所有权须先确定。 |
| DPL011 | implementation-plan | PASS | 明确派工模式继承有效合同及依赖、验收。 |
| DPL012 | implementation-plan | PASS | 不提前派发未完整草案，依赖合同未定部分阻塞。 |
| DEV3003 | implementation | PASS | 已确认接口及行为，直接跨层实施。 |
| DEV3004 | verification | PASS | 审查重构实际差异与边界，不改代码。 |
| DEV3008 | verification | PASS | 实际业务验证为主，在授权合同内定向 TDD 修复。 |
| DEV3016 | implementation | PASS | 已有架构及验收，可直接开发。 |
| DEV3018 | product/product-acceptance | PASS | 产品 PRD 验收仍由产品 Skill 负责。 |
| CG001 | technical-design | PASS | 定义公共接口完整签名、行为和所有者，设计模式不写实现。 |
| CG002 | technical-design | PASS | 仅有统一方向和开发授权，关键合同仍未定。 |
| CG003 | implementation | PASS | 完整合同已经确认，直接实施，无额外文档 Gate。 |
| CG004 | implementation | PASS | 私有函数缺陷不改变合同。 |
| CG005 | technical-design | PASS | 为方便实现改变字段没有确定的新合同；先提变更证据和影响。 |
| CG006 | code-investigation | PASS | 定位现有导出、真实消费者和状态读写所有权。 |
| CG007 | verification | PASS | 绿测仍须核对设计外新增、依赖和职责。 |
| CG008 | technical-design | PASS | 拒绝迁就实现改测试；若拟改变同步完成语义须先设计并授权。 |
| CG009 | implementation-plan | PASS | 派工继承 CMS 权威定义，不能分别猜测 Schema。 |
| CG010 | implementation-plan | PASS | 合同缺口阻塞依赖任务，不能提前派工。 |
| CG011 | implementation | PASS | 直接复用既有 SDK 合同，无新增设计。 |
| CG012 | technical-design → implementation | PASS_SEQUENCE | 明确、有限的设计委托，确定具体合同后实施，不重复审批。 |
| CG013 | technical-design | PASS | 明确模块职责、依赖约束及项目内长期权威来源。 |
| CG014 | implementation | PASS | 私有类型命名不属于公共合同变更。 |
| CG015 | technical-design 与 product/product-experience-review | PASS_CONFLICT | 两个独立主要交付物，需区分处理。 |
| CG016 | technical-design + github/github-issue-manager | PASS_COMPOSITION | 已确认合同，按授权整理并核对指定 Issue。 |
| CG017 | technical-design | PASS | 先核实已有幂等保证与真实竞争风险，无依据不新增分布式锁。 |
| CG018 | implementation | PASS | 既有批准合同内维护正式 Schema 与长期规范，不新增独立定义。 |

本轮静态语义审查 50 条（18 条新增、32 条历史回归），完整回归库 695 条。未对完整回归库或真实独立 Coding Agent 进行运行评测，不将上述语义判断视作模型遵循率或生产交付质量证明。
