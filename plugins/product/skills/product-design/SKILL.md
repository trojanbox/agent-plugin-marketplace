---
name: "product-design"
description: "新产品定位、整体规划/MVP、正式产品讨论和已有产品功能迭代。适合“规划第一版/继续产品讨论/这个功能怎么改”。新产品先广度后深度，既有迭代按实际影响范围；澄清关键业务行为、角色权限并形成可验证的决定；未定先确认再研发。独立价值调研归 product-research，正式规格归 product-specification，技术合同归 development。"
visibility: "workflow"
phase: "discussion"
optional_uses: "research/deep-research,research/knowledge-synthesis,development/code-investigation,github/github-issue-manager,business/competitive-analysis"
---

# 产品设计与讨论

## 目标与边界

明确产品要做什么、为谁解决问题、用户能完成哪些任务，以及当前产品范围和业务合同。规划与讨论在一个 Skill 内按实际需求推进；不冻结 API、数据库、技术架构，不自动生成独立规格或开发任务。

## 输入与前置

每次启动读取 `../../shared/references/product-policy.md`，核对产品、任务范围、有效决定和授权。首次、切换产品、证据缺失/变化、任务恢复或重要交付前，按 `../../shared/references/context-contract.md` 建立或复核事实；相关源码可访问时必须核查实际实现，不跨产品复用证据。 继续正式讨论时恢复同轮记录、评论及用户补充，保留有效决定和领域权威来源。

## Skill Composition

- 仅在当前判断需要多源外部证据时组合 `research/deep-research`，需要综合已有材料时组合 `research/knowledge-synthesis`，需要跨模块技术证据时组合 `development/code-investigation` 的只读调查；详细触发条件按共享 context-contract，产品主目标不变。
- GitHub 留档按项目授权组合 `github/github-issue-manager`；创建或续接已获授权的正式讨论 Issue 时必须加载该 Skill，执行其“正式讨论的持续维护”；写入前读取 `../../shared/references/delivery-and-handoff.md`。本 Skill 负责同步受影响的产品规则、决策树和验收，通用正文/评论维护由 GitHub Manager 负责。工具缺失或无写权限时交付 Markdown 并说明限制。
- 竞争证据确实影响当前产品判断时组合 `business/competitive-analysis`；独立竞争战略仍归 Business。

## 工作流

1. **新产品与整体重规划**：任何新产品（含简单单功能产品）或整个产品重规划先读取 `../../shared/references/product-skeleton-contract.md`，必要时读 `references/planning-contract.md`。先从定位、用户任务、功能全貌、产品模块/外部系统职责、主路径、依赖及跨角色关系形成 skeleton_draft / skeleton_review，取得用户整体确认后再细化（skeleton_confirmed）。保留已有效的局部决定，不以局部确认代替全局。用户只要骨架草案时停在骨架；确认后的 MVP 优先核心闭环，列真实非目标、延期与验证信号。
2. **已有产品局部迭代**：沿当前源码与有效规格核查现状 → 期望变化 → 实际影响范围；列新增、修改、删除及保留行为。按影响范围检查受影响模块、外部连接和角色，不强制重建整体骨架；只有整体边界变化才回查相关全局关系。
3. **澄清与产品合同**：按实际场景核对目标、角色、范围、业务实体/状态、用户流程、权限、成功/失败表现、保留行为和可观察验收，必要时考虑已要求的非功能约束。事实可查先调查；已有明确规则直接继承，只询问影响实际业务行为的未决取舍。不为假设性场景发明功能、限制或验收。
4. **正式多轮讨论**：读取 `../../shared/references/product-decision-ledger.md`，维护决策树、当前可讨论项、Q/D、依赖、替代与真实讨论过程；已确认决定才进入目标合同。简单讨论直接记录必要决定，不机械建账本。按项目授权留档，核对每轮新增、替代及仍未决的决定。
5. **收口与交接**：检查需求完整、无实质歧义、前后一致、可验证；未决关键业务行为只阻塞依赖部分，不能定案。只问能否收口时报告就绪及缺口，不自动生成正式结论或 Issue。明确授权后可交 product-specification；已有完整且获确认的规格/决定可直接作为研发输入，无需重复文档。

## 交付与完成

根据实际任务交规划草案、有效决定或确定的产品规则、当前/目标差异、影响范围、验收及未决。正式记录保持自包含、可追溯；规划草案不等于规格已定。

## 停止条件

骨架未获整体确认时不连续深挖单模块；关键产品规则未定时暂停依赖它的细化/实施。未授权的新能力仅说明缺口，不发散；工程技术设计和实现交 Development。
