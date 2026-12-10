---
name: implementation-plan
description: "用户明确要求开发计划、【开发·实施计划】、Task DAG、面向小模型的自包含派工或多代理并行实施合同。支持轻量计划与小模型严格模式；不强制所有开发任务先规划。只想直接开发用 implementation，需要自主 Agent Goal 用 ai-workflow/agent-prompt-design，测试方案用 verification。"
phase: planning
optional_uses: "github/github-issue-manager"
---

# 开发计划（按需）

只在用户确实需要独立计划、明确派工或协调多代理时使用，不强制先生成结论或计划；已授权、目标明确的开发可以直接执行。读取 `../../shared/references/engineering-principles.md`，核对当前源码、有效目标及权威合同。缺失/未授权的关键合同和实质未决取舍仅阻塞受影响部分，先按 technical-design 确定；不为生成计划补建讨论/规格 Issue。

## 默认轻量计划

- 明确目标、非目标、关键约束和已有能力，继承已确认架构及公共合同并引用权威来源；不得重新设计公共接口或改变模块边界。按可独立验证的业务里程碑组织。
- 写清必要依赖、最小可验证结果、验收方式、风险与止损点；不预先固定每个文件、内部函数或所有异常实现。
- 测试随任务目标安排，代码 TDD 与真实业务验证可以在同一交付计划中按需包含；用户明确只要代码 TDD 时保持该范围。
- 不执行代码或测试，除非用户随后明确要求开发或测试；规划本身不代表通过。

## 小模型 / 并行派工

明确要求低成本模型、自包含 Task、Write Set、DAG 或多代理调度时，读 `references/small-model-dispatch.md`。每个任务说明已确认合同、可操作编辑点、独立测试和提交，真实依赖及共享资源决定并行；不为无依赖小任务制造多阶段审批。主代理负责派工/进度，开发者完成实际实现和验证；不默认安排额外 Review。

若需 Issue 持久化，按项目约定使用一个主 Issue 和必要任务评论；计划未完整标记草案，不自动派工。若只需给另一个自主 Agent 一个 Goal，由 ai-workflow/agent-prompt-design 承接。

## Skill Composition

- 仅需获授权的 GitHub 计划持久化时组合 `github/github-issue-manager`，查重并核验写入。
