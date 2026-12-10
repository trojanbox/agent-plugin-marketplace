---
name: "product-specification"
description: "正式产品结论、PRD、产品规格定稿及规格质量检查。适合“整理已确认需求/生成产品结论/检查规格是否可交接”。关键规则未定返回 product-design；仅问讨论能否收口不自动定稿。只定义产品行为与验收，技术合同、实施计划及测试方案归 development。"
visibility: "workflow"
phase: "specification"
optional_uses: "research/deep-research,research/knowledge-synthesis,development/code-investigation,github/github-issue-manager"
---

# 产品规格

## 目标与边界

将已确认的产品决定整理为精确、自包含、可验证的产品规格，供设计、开发及验收共同使用；也可只检查现有规格质量。产品合同约束业务行为，技术接口、架构与数据模型归 Development。

## 输入与前置

每次启动读取 `../../shared/references/product-policy.md`，核对产品、任务范围、有效决定和授权。首次、切换产品、证据缺失/变化、任务恢复或重要交付前，按 `../../shared/references/context-contract.md` 建立或复核事实；相关源码可访问时必须核查实际实现，不跨产品复用证据。 核对明确授权和当前权威产品规格；既有合同完整可直接引用，不重复生成。仅要求质量检查时保持只读；正式定稿需明确授权，“能否收口”不自动创建结论。

## Skill Composition

- 仅在当前判断需要多源外部证据时组合 `research/deep-research`，需要综合已有材料时组合 `research/knowledge-synthesis`，需要跨模块技术证据时组合 `development/code-investigation` 的只读调查；详细触发条件按共享 context-contract，产品主目标不变。
- 需要获授权的 GitHub 留档时组合 `github/github-issue-manager`，写入前读取 `../../shared/references/delivery-and-handoff.md`，同轮复用、写后核验。工具缺失或无写权限时交付 Markdown 并说明限制。

## 工作流

1. 完整核对当前需求、有效决定、相关事实、适用版本、被替代/延期项及非目标；实际实现只证明现状。
2. 生成或审查规格前读取 `references/specification-contract.md`。依据实际范围明确目标用户、用户任务、功能范围/非目标、业务规则与流程、必要实体/状态/权限、失败行为、保留行为和可验证验收。为实质需求提供稳定 R/A 标识；无关维度不强制填表。
3. **规格质量与一致性**：双向核对来源→需求→验收，检查完整性、清晰性、可验证性、矛盾、重复和未授权新增；每项验收有需求依据，不凭想象设指标或扩充异常。新产品整体骨架未确认、关键规则未决时返回 product-design，不自行替用户定案。
4. 形成当前有效目标的自包含规格，区分现状、已确认目标、未验证事实；不让读者跳回旧评论才能理解。需要改既有规格时标明新增/修改/删除/保留及替代关系。
5. 按 `../../shared/references/delivery-and-handoff.md` 的授权交付并维护权威来源；需要持久化时核对写入结果。长期有效规则在对应产品的现有权威载体保留，同步维护变更/退役，避免多份独立版本。

## 交付与完成

默认交规格正文或质量检查结果，包含明确业务范围、可观察验收、非目标与证据边界。正式定稿须关键合同明确且已确认，实际交付后方可称完成；不宣称产品或技术实现已经通过验收。

## 停止条件

关键需求未决、来源冲突或缺确认时仅交可用草案/问题清单。未获正式定稿/写入授权不创建正式结论或外部记录；不得补写假设性需求。
