---
name: "product-research"
description: "新老产品的独立调研与想法价值评估，围绕用户问题、实际需求、现状能力及机会。适合“值不值得做/用户卡在哪/梳理产品机会”。有相关源码必查；纯外部研究归 research，竞争战略归 business，技术调用链归 development；产品方案与需求决策归 product-design。"
visibility: "workflow"
phase: "research"
optional_uses: "research/deep-research,research/knowledge-synthesis,development/code-investigation,github/github-issue-manager,business/competitive-analysis"
---

# 产品调研与价值评估

## 目标与边界

用事实回答用户问题、需求价值及机会；允许建议放弃想法，不把研究建议写成已确认需求，不自动开展设计或研发。

## 输入与前置

每次启动读取 `../../shared/references/product-policy.md`，核对产品、任务范围、有效决定和授权。首次、切换产品、证据缺失/变化、任务恢复或重要交付前，按 `../../shared/references/context-contract.md` 建立或复核事实；相关源码可访问时必须核查实际实现，不跨产品复用证据。

## Skill Composition

- 仅在当前判断需要多源外部证据时组合 `research/deep-research`，需要综合已有材料时组合 `research/knowledge-synthesis`，需要跨模块技术证据时组合 `development/code-investigation` 的只读调查；详细触发条件按共享 context-contract，产品主目标不变。
- 需要获授权的 GitHub 留档时组合 `github/github-issue-manager`，写入前读取 `../../shared/references/delivery-and-handoff.md`，同轮复用、写后核验。工具缺失或无写权限时交付 Markdown 并说明限制。
- 竞争证据确实影响当前产品判断时组合 `business/competitive-analysis`；独立竞争战略仍归 Business。

## 工作流

1. 明确研究问题、目标用户/场景、时间、范围及非目标；沿真实用户任务核对现有行为、障碍和替代办法。
2. 独立报告或需要系统证据时读取 `references/research-contract.md`。形成问题—证据—现状—缺口映射；同时查找支持证据和反证，标明样本偏差及未知。
3. 评估用户价值、可行性、约束和最小验证信号；有价值评估目标时建议推进、澄清或放弃，解释依据与下一步。不能仅凭源码、单条反馈或虚构指标断言商业价值。
4. 回答每个原始问题或明确资料不足；建议保持建议身份，重要产品取舍交 product-design。

## 交付与完成

默认对话内 Markdown，按授权留档。关键事实绑定来源和版本；区分已实现、部分实现、未验证、缺失及建议。研究完成不等于产品规格确定或市场验证通过。

## 停止条件

证据足以回答当前问题即收口；缺关键资料交付可支持部分。缺陷只报告有依据的证据，根因调查归 Development，不擅自修复或扩大需求。
