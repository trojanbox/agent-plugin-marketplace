# 开发计划执行语义回归（恢复 small-model-strict）

验证对象：当前计划 Skill、共享研发规范及配套 Planner/Implementer/Executor/Exec-developer 提示词。基线为 5ab7aeb 的详细计划合同；22fae0f 的轻量计划及批次审查规则由本轮替代。以下逐条为当前模型按实际修订文本作出的静态语义判断，不是独立模型运行、真实宿主任务或 GitHub 派工测试。

| 用例 | 判读结果 | 当前规则依据 |
|---|---|---|
| DPE001 | PASS | Planner 继承结论并自行细化内部实现；small-model-strict Task 要求真实符号、步骤及命令。 |
| DPE002 | PASS | 既定持久化语义内的技术细化由 Planner 完成，不重启讨论。 |
| DPE003 | PASS_SEQUENCE | 匿名权限属于已冻结安全合同，实质改变走讨论及 DECISION_REQUIRED。 |
| DPE004 | PASS | 固定修订和基线，保留已完成部分，只补实际缺口。 |
| DPE005 | PASS | task-contract/plan-construction 要求真实命令、拆分目标与原子性例外；Planner 自检修正，不启动复审。 |
| DPE006 | PASS | 固定当前源码基线，不因远端新提交自行移动。 |
| DPE007 | PASS | SKILL 明确自行编写全部 Task，仅可委派轻量事实调查。 |
| DPE008 | PASS | 真实外部回源联调不作为 TDD 代码交付门；定义实际实现所需局部验证。 |
| DPE009 | PASS | 现状调查仍由 github-research-document-generator 承接。 |
| DPE010 | PASS | 独立系统 E2E 仍路由 github-technical-test-plan-generator。 |
| DPE011 | PASS_SEQUENCE | Spec Gate 及结论创建明确授权保持不变。 |
| DPE012 | PASS | 同一 DRAFT 补全，完整回读核验后 READY，禁止提前派工。 |
| DPE013 | PASS | 可自主补齐的事实缺口继续处理；调查代理仅返回事实。 |
| DPE014 | PASS | 真实现有命令和拟新增路径归属/占用是详细 Task 的输入，不发布占位内容。 |
| DPE015 | PASS | source-patch-implementation 的 S Gate 与局部 Patch 交付未修改。 |
| DPE016 | PASS_CONFLICT | 实施计划和独立产品研究有两个主交付物。 |
| DPL001 | PASS | 恢复 small-model-strict，不执行构建、测试、技术实验。 |
| DPL002 | PASS | 未实测事实列为下游验证与停止条件；关键合同缺口才阻塞。 |
| DPL003 | PASS | 计划完整性由 Planner 自检，不安排独立审查或复审。 |
| DPL004 | PASS_SEQUENCE | 继承匿名访问合同，发现实质冲突返回决策门。 |
| DPL005 | PASS | 共享规范保留明确授权成熟目标直接交 Implementer，无需独立计划。 |
| DPL006 | PASS | Executor 管理任务状态，完成后交付；用户另行安排人工审查。 |
| DPL007 | PASS | 任务 TDD/验收/本地提交满足即解锁后续依赖，无自动审查门。 |
| DPL008 | PASS_SEQUENCE | 小模型并行派工需要有效详细计划，由 Planner 生成并在获得授权后交 Executor。 |
| DPL009 | PASS_SEQUENCE | 高影响状态归属未确认，先走决策门，不直接实施。 |
| DPL010 | PASS | 代码级 TDD 和风险范围进入计划，真实系统容量与上线验收独立处理。 |
| DPL011 | PASS | Executor 按 DAG 派给 Exec-developer，仅接收完成及阻塞证据。 |
| DPL012 | PASS | DRAFT/禁止派工拒绝执行；READY 不构成开发授权。 |
| DPL013 | PASS | 历史无状态标记的完整有效计划允许执行，但仍需明确授权。 |

既有路由、结论授权、Scope、S 级 Patch、代码 TDD 与系统验收边界保留；仅恢复小模型详细派工合同并移除自动编写委派和独立审查流程。本轮没有启动实际开发或发布 Issue，实际代理服从性与额度收益仍待真实使用验证。
