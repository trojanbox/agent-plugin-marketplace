# 讨论收口与下游 Spec Gate

任何讨论收口判断（包括用户只问能否收口）、进入实施计划/业务测试方案/技术测试方案时必读。

## 讨论结束

### 双重收口 Gate（先于阶段交接及结论授权）

分别判断并记录：

- **用户决策就绪**：目标、范围、非目标及实质取舍已确认；决策树有效分支 resolved/pruned/deferred，无遗漏的阻塞事项。
- **技术方案就绪**：读取 technical-solution.md 的审查要求，完成与风险相称的源码推演及独立完整性审查；每项适用合同有明确规则、证据、失败/并发/恢复边界、影响及可验证验收。无阻塞技术缺口；技术建议未落实为完整合同不能算完成。

两者均满足才允许进入 ready_for_spec 或任何依赖完整目标合同的就绪状态。待决项为空、用户说“没问题/结束”或预授权创建结论均不能替代技术收口。能自主解决的缺口由模型继续调查与设计，更新 T-xxx 和方案正文，不制造用户问题；确需用户取舍才回到 Q/D。关键证据缺失则 blocked 或 discussion_in_progress，并说明缺口及影响。小型局部议题使用适用维度的轻量检查，不强制大模板、代码实现或 E2E；已有确定合同的环境验证义务可交给后续验收。

### 先判断下一阶段类型

讨论准备收口时，先确定用户当前真正要进入的下一阶段。不要把所有讨论都强制导向实施计划。

#### A. 实施计划

如果下一步是把已确认目标拆成开发 Task，候选交接状态为 `ready_for_development_plan`。真实代码实现不由本 Runtime 承担。

#### B. 业务测试方案

如果下一步是从用户视角定义业务验收，并且用户目标、入口、成功/失败语义、核心状态和业务不变量已经足够明确，候选交接状态为 `ready_for_business_test_plan`，转交 `github-business-test-plan-generator`。业务测试方案会先回显 Business Understanding；已有讨论决定可作为 `confirmed_source`，不重复询问已经确认的内容。

#### C. 技术测试方案

如果下一步是定义 Unit/Integration/Contract/E2E 分层、Harness/Fixture/Reset、自动化迁移、故障注入、并发/恢复、Evidence 或 Fresh Run，并且目标合同已经明确，候选交接状态为 `ready_for_technical_test_plan`，转交 `github-technical-test-plan-generator`。技术测试方案不能替用户决定产品业务行为。

### 结论创建的用户授权 Gate（先于任何结论写入）

**收口就绪与创建授权是两个独立判断。** 讨论可以先收口、保存全部有效 D-xxx、T-xxx 与双重收口证据和当前 `ready_for_spec` 状态；这只表示已具备形成规格的条件，**不构成**对 `【开发·结论】` 的生成、创建、更新或讨论 Issue 关闭的授权。

- 只问“讨论能否收口 / 是否可以形成结论 / 检查能不能出开发结论”，仅评估与回显结论所需的充分性，仅在双重收口已通过时**随后明确问用户是否现在创建**。等用户明确答复后再路由 `development/github-spec`；不能把问题本身当“同意创建”。
- 只有用户明确说“创建/生成一份开发结论”“我确认，现在创建【开发·结论】”，或此前清楚且未被撤回地授权**本轮讨论结束时自动创建**，才允许真正进入结论生成和远端写入。需要明确目标与范围；不能从沉默或问题已决推定同意。
- 双重收口已通过但未授权时停在 `ready_for_spec`，只回报判断与待确认动作。不要因计划/测试流程需要 Spec 而隐式补建；如已存在有效结论则可读取并按既有 Gate 使用，**读取不等于写入**。
- 用户拒绝或延后：记录 `spec_creation_not_authorized`（仅本轮标识，不创建结论），继续保留讨论/待办状态；不能自行跳过必需 Spec Gate，也不能把“未获创建授权”解释成“用户已明确同意跳过规格”。

### 对所有下游计划执行 Spec Gate

确定目标交付物后，按主 `SKILL.md` 已声明的共享研发协作策略与 `github-spec` 对实施计划、业务测试方案、技术测试方案执行同一套 Gate：

- `required`：已有当前有效【开发·结论】完整覆盖时，记录 `spec_source` 后进入所选计划；尚无有效结论且通过双重收口 Gate 时状态进入 `ready_for_spec` 并**先询问创建授权，不自动调用 github-spec**；
- `not_required`：记录 `spec_not_required` 与具体理由后，进入所选计划；
- `undetermined`：继续补事实或讨论，不能进入任一下游计划。

测试路径不会因为名称中包含“测试方案”就自动要求结论。业务测试方案的 Business Alignment Gate 仍需独立执行，不能用 Spec Gate 代替业务理解确认。

不得因为用户没有主动说“结论”就静默绕过 Gate。如果用户在 `required` 状态下明确选择跳过结论，记录 `spec_skipped_by_user` 与风险边界后，才允许转向所选计划；关键决策未确认或仍有阻塞技术缺口时不能使用该覆盖。

结束条件：

- 目标范围内的重大决策已确认；
- 决策树的有效分支均已 `resolved / pruned / deferred`，且 待决项为空；
- 延期项和非目标明确；
- 用户决定与自主技术合同之间没有冲突，技术方案适用维度已明确；
- 当前实现、目标方案、差距清楚；
- 必要的流程图和时序图与当前共识一致；
- 源码事实、用户决定、自主技术合同、推断和假设已区分；
- 用户明确结束，或剩余项不影响目标下游交付物。

追加讨论总结，包含：

- 最终有效用户决定与自主技术合同；
- 技术方案审查证据、两项就绪状态、已解决缺口和非阻塞验证义务；
- 关键理由；
- 当前实现 → 目标方案 变化；
- 下游执行约束；
- 延期项 / 非目标；
- 源码验证状态；
- 仍需后续 Issue 处理的事项；
- 当前交接状态。

交接状态只能是：

- `discussion_in_progress`：仍需继续讨论；
- `ready_for_business_test_plan`：业务目标和关键不变量已明确，且已有当前有效 `spec_source`、Spec Gate=`not_required` 已记录理由，或用户已明确记录 `spec_skipped_by_user`；
- `ready_for_technical_test_plan`：技术测试目标、目标合同和主要风险已明确，且已有当前有效 `spec_source`、Spec Gate=`not_required` 已记录理由，或用户已明确记录 `spec_skipped_by_user`；
- `ready_for_spec`：用户决策与技术方案双重收口，高传播合同已可冻结、当前尚无有效【开发·结论】，**待用户明确授权后才能生成**；
- `ready_for_development_plan`：实施目标已明确，且已有当前有效 `spec_source`、Spec Gate=`not_required` 已记录理由，或用户已明确记录 `spec_skipped_by_user`；信息已足以生成实施计划；
- `blocked`：缺少源码、外部决定或关键事实，无法可靠进入目标下一阶段。

需要业务测试方案时转交 `github-business-test-plan-generator`；需要技术测试方案时转交 `github-technical-test-plan-generator`；**需要结论时，只有通过用户明确授权 Gate 后才能转交 `github-spec`**；需要实施计划时转交 `github-development-plan-generator`。本 Skill 不自动创建后续结论、计划或修改源码。

## 安全与真实性

敏感漏洞、凭证和个人数据不进入公开讨论。没有 GitHub 工具成功结果时，不得声称 Issue 或评论已写入。未获得源码或测试证据时，不得把假设描述为事实。
