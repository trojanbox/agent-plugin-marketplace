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
