---
name: "product-verification"
description: "产品体验审查与规格验收：基于真实用户界面/流程诊断体验问题，或对照已确认需求核对真实交付、未授权新增和证据。适合“流程哪里别扭/开发完按需求验收”。视觉稿/原型归 design，技术根因、测试方案和工程验证归 development；默认不改代码。"
visibility: "workflow"
phase: "verification"
optional_uses: "research/deep-research,research/knowledge-synthesis,development/code-investigation,github/github-issue-manager,design/visual-artifact-design"
---

# 产品验证

## 目标与边界

按任务选择体验审查或规格验收。体验审查可提出改进机会；规格验收独立依据有效需求核对真实产品行为。两者相关时可同一报告分开判断，不把新建议变成验收条件。独立视觉产物、工程测试方案和代码修复归相应专业能力。

## 输入与前置

每次启动读取 `../../shared/references/product-policy.md`，核对产品、任务范围、有效决定和授权。首次、切换产品、证据缺失/变化、任务恢复或重要交付前，按 `../../shared/references/context-contract.md` 建立或复核事实；相关源码可访问时必须核查实际实现，不跨产品复用证据。 明确角色、设备/环境、交付版本、可观察范围与允许的操作。只有截图时不虚构交互；执行真实业务操作前核对权限及测试资源。

## Skill Composition

- 仅在当前判断需要多源外部证据时组合 `research/deep-research`，需要综合已有材料时组合 `research/knowledge-synthesis`，需要跨模块技术证据时组合 `development/code-investigation` 的只读调查；详细触发条件按共享 context-contract，产品主目标不变。
- 需要获授权的 GitHub 留档时组合 `github/github-issue-manager`，写入前读取 `../../shared/references/delivery-and-handoff.md`，同轮复用、写后核验。工具缺失或无写权限时交付 Markdown 并说明限制。
- 体验审查确实需要辅助视觉示意时组合 `design/visual-artifact-design`，明确是建议示意；完整视觉稿或可点击原型是独立交付。

## 工作流

- **体验审查**：读取 `references/review-contract.md`。沿真实用户任务检查入口、动作、反馈、状态、效率、一致性和可访问性。优先观察实际界面；按证据区分真实体验问题、源码风险、假设和偏好，报告独立发现、影响、依据及最小改进方向。无需冻结规格即可做体验审查，不自动修改产品或声称验收通过。
- **规格验收**：必须取得当前有效的已确认产品规格/完整可追溯决定与真实交付基线。读取 `references/acceptance-matrix.md`，逐项对应需求/验收与证据；检查缺失、不完整、违反规格、未授权新增（包括额外交互、功能、权限限制等）。只核对实际适用场景和非目标不变量，不把个人偏好、假设性异常或工程内部实现升级成产品缺陷。
- **实际验证**：真实工具可用且有授权时观察或执行必要业务检查；否则基于已有材料说明覆盖边界。绑定证据、版本和环境；源码、测试计划、单张截图均不能代替实际结果。
- **收口**：区分真实不符、需求变更、证据不足和环境阻塞。不得反向修改规格或弱化验收以适应实现；新产品决定回 product-design，技术不符交 Development。无实质发现即收口，不自动加轮审查。

## 交付与完成

体验审查交观察证据、影响、建议及未验证范围；规格验收交逐项通过/不符合/未验证/不适用及整体判定。只有所有适用验收均有充分证据且满足、无已证实的未授权新增时，才报告声明范围通过。

## 停止条件

缺已确认合同或关键执行证据时，仅停止受影响验收并明确缺口；体验证据不足只能做材料层风险审查。不自动搭建测试框架、修改代码或需求、关闭 Issue、发布或操作未经授权的生产数据。
