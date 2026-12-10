---
name: code-investigation
description: "源码调查、Bug 根因定位、调用链和架构现状盘点、技术债分析、API 与 OpenAPI 合同核对。适合“查一下为什么”“这块怎么实现”“梳理现状”“给我缺陷/调研报告”“创建【开发·调研】Issue”。默认只读；要求修改用 implementation，审查变更或验收用 verification，设计目标方案用 technical-design。"
phase: research
optional_uses: "github/github-issue-manager,reasoning/scientific-reasoning"
---

# 源码调查

基于实际材料回答用户关心的问题，默认只读，不自动修改代码或创建文档、Issue。

1. 读取适用 AGENTS.md 和公共研发原则 `../../shared/references/engineering-principles.md`；固定当前分支/版本、范围和真实证据。
2. 沿相关入口、调用方、状态、存储、外部依赖与失败路径追踪事实；查清生产者/消费者，检查现有测试。涉及架构或公共接口时定位权威合同、所有者、实际依赖方向、数据/状态读写责任及版本；区分已确认合同、源码现状和偏差，缺少权威证据时如实标注。不为单点问题无界扫描。
3. 根因调查区分真实缺陷、未实现、未决合同、环境/测试问题和技术债。代码级缺陷与当次事故归因分别证明；假设须说明支持证据、反例和区分它们的下一条证据。必要时复现，遵守环境授权。
4. 输出关键事实、定位、影响与严重程度（适用时）、根因/未知、最小永久修复方向与验证边界。范围内独立发现去重，未检查部分如实说明。未确定根因不可伪装确认的缺陷。

## 按需参考

- 跨模块完整调查：`references/evidence-and-research-method.md`；复杂报告的引用及图表见同目录 citation-style.md、document-structure-and-diagrams.md。
- 偶发故障、事故归因、竞争根因及共享消费者：`references/root-cause-quality-gates.md`。
- API/RPC 对账：`references/contract-audit-checklist.md`；OpenAPI/Apifox 输出读 `references/openapi-output-and-evidence.md`。
- 用户明确要求正式缺陷 Markdown 文件时读 `references/markdown-investigation-report.md`；正式源码调研报告读 `references/research-document-template.md`。验证产物真实存在，不伪造文件链接。

调查和文档不代表已完成修复。用户授权直接修改时由 implementation 自主完成必要调查和开发，无需先发独立报告。

## Skill Composition

- 需要 Issue 留档且已有用户/项目授权时组合 `github/github-issue-manager`。
- 竞争性根因需要证伪方法时可组合 `reasoning/scientific-reasoning`。
