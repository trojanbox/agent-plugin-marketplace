---
name: github-development-plan-generator
description: "用户明确要求开发计划、开发实施计划、TDD 开发派工或创建【开发·实施计划】Issue 时使用。基于已确认合同和最低充分源码调查，按完整功能单元组织任务、关键合同、依赖及测试验收目标。只规划，不执行技术实验、构建、测试或代码修改；不包含业务测试、Browser/System E2E。执行 Spec Gate；现成 Issue 正文代发归 GitHub Issue Manager。"
phase: planning
optional_uses: "github/github-issue-manager,development/github-incidental-bug-capture"
---

# 开发计划生成器

## 目标与边界

以最低充分的源码调查和技术设计生成可实施的开发计划。重点是需求覆盖、模块边界、关键合同、任务依赖、测试目标和验收标准；具体实现与验证由实施代理负责。

- 不执行构建、测试、依赖安装或技术实验；只读当前源码、配置、项目规范及必要已有测试资产。影响路线且无法从现有证据确定的假设，写入对应 Task 的验证目标与停止条件。
- 不穷举所有文件、符号、传播关系，不提前冻结全部内部函数、Schema、算法、异常分支、测试文件及命令；只明确关键共享合同和主要修改范围。已有有效合同直接引用，不重复重写。
- 本 Skill 在用户需要独立开发计划时使用。明确授权且已有成熟合同的 Coding Agent 可以直接开发，不强制先创建独立计划 Issue。当前 Runtime 仍只规划，不接管 M/L 实施。
- 开发计划只服务 Coding Agent 的生产实现与 TDD；已有独立测试方案时，不得把其 Scenario、E2E、Harness、Fixture、Reset、Fresh Run 或测试 Campaign 作为开发派工。不将业务测试、E2E、系统环境启动作为代码级验收门槛。

共享决策和范围规则：`../../shared/github-core/references/collaboration-policy.md`。

## 前置 Gate

- 读取用户目标/非目标、有效结论及相关决定、当前源码基线、适用 AGENTS.md；GitHub 写入前确认仓库。
- 检查双重收口：重大产品/架构决定未确认或上游阻塞技术合同缺口，返回讨论；既有合同内的普通实现选择、未来技术验证、未运行测试均不阻塞计划。
- Spec Gate 不变：有效【开发·结论】记录 `spec_source`；低传播可记录 `spec_not_required` 与理由；required 无结论且双重收口通过时停 `ready_for_spec`，明确授权后才创建结论，或用户明确跳过并记录 `spec_skipped_by_user`；undetermined 返回调查/讨论。跳过结论不豁免关键合同就绪。

## 工作流

1. Gate 通过后读取 `references/plan-construction.md`，确定范围、主要模块、关键接口、功能 Task 与依赖。只调查足以支持计划的现状。
2. 读取 `references/task-contract.md`，按功能单元编写 Task，继承上游合同及必要风险。独立分区可并行编写；长任务、委派或恢复时读取 `references/planning-execution.md`。
3. 主体完成后读取 `references/delivery-and-audit.md`：先自检，默认一轮完整计划审查，实质阻塞才定向复审。复杂计划按大功能批次审查；不逐 Task 或逐微型合同反复审查。达到交付条件即发布。
## Skill Composition

GitHub 持久化时组合 `github/github-issue-manager`，查重、写入并核验；已确认独立生产缺陷按条件组合 `development/github-incidental-bug-capture`。不可写按 handoff 协议。

## 开发交付要求

所有可测试的生产 Task 默认 TDD: REQUIRED：Red → Green → Refactor → Regression，由实施代理先真实运行目标失败测试、做根因级最小实现、再回归；环境/命令错误不算 Red，直接 Green 须核实目标行为。纯文案等确无行为 Red 的任务才允许 TDD: N/A，写清替代验证。

每个 Task 完成且当前 Task 的 Regression / Acceptance 满足后，必须创建只含本 Task 修改的本地 Git commit。独立代码审查在一组相关 Task 完成后按功能批次进行，不要求每 Task 等待独立审查才继续；最终交付须完成所有批次的审查与必要整改。未授权不 push/merge/release/deploy。

只记录真实源码事实；不虚构路径、测试命令或验证结果。未实际运行的验证属于下游义务。规划完成不代表代码实现或产品验收完成。
