# Product Plugin · v2.1.0

面向新产品与已有产品的规格驱动研发：价值调研、产品设计、正式规格、产品验证。事实与决定分开，相关源码可访问时必查。各能力按主交付物独立调用，不强制逐阶段执行。

| 公开入口 | 主要任务 | 示例 |
| --- | --- | --- |
| `product-research` | 用户问题、价值评估与证据调研 | 这个需求值不值得做？ |
| `product-requirement` | 将一个机会整理成待讨论的小需求，按授权组合 GitHub 管理能力 | 把刚才的功能记成需求，后面再讨论 |
| `product-design` | 新产品规划/MVP、正式讨论、已有产品迭代 | 规划第一版；继续讨论这个功能 |
| `product-specification` | 自包含 PRD/产品结论、规格质量检查 | 整理已确认的业务规则与验收 |
| `product-verification` | 体验审查或对照规格验收真实交付 | 这个流程哪里别扭？按需求验收 |

新产品先广度后深度：确认整体功能骨架后细化；简单单功能产品骨架可极简。已有产品局部迭代按实际影响范围推进，不重建全局骨架。正式多轮讨论仍可使用共享决策账本，保留既有决定及替代关系。

## 规格与研发交接

新增或改变关键业务行为前，先明确并确认产品规格；已有有效规格或完整可追溯决定直接使用，不强制独立 PRD/结论。持续有效规则保留在产品现有权威载体，后续研发和验收引用同一权威来源。产品决定控制业务行为，Development 的技术合同控制公共接口、架构与数据所有权，内部实现由开发者自主决定。体验建议不自动成为需求，验收不得反向修改规格；按真实证据区分缺失、不完整、违反规格、未授权新增及未验证。

## 使用与依赖

通过宿主安装 `product@agent-plugin-marketplace`，或使用仓库 Runtime：

```bash
node skill-runtime.js list product
node skill-runtime.js skill product/product-design
node skill-runtime.js skill product/product-specification
```

事实调查直接按 `shared/references/context-contract.md` 执行，不注册内部 Skill；原生宿主与 Runtime 使用同一份共享方法。需要时组合 Research 的多源研究/材料综合、Development 的只读源码调查、Business 的竞争分析、Design 的辅助示意及 GitHub 的留档能力，均以实际工具、授权和主任务为边界。

GitHub 不是必需环境，默认对话内 Markdown；正式持久化按项目配置与授权处理。缺关键证据时如实保留未验证，不把源代码、测试计划或单张截图冒充实际验收。

## v1.x → v2.0 入口迁移

| 旧入口（product namespace） | 新入口/载体 |
| --- | --- |
| `product-planning`、`product-new-product-discussion`、`product-discussion` | `product-design`（新产品/已有产品模式） |
| `product-conclusion` | `product-specification` |
| `product-experience-review`、`product-acceptance` | `product-verification`（体验/验收模式） |
| `product-context-discovery`（internal） | 共享 context-contract.md，按需读取 |

`product-research` 保留原 ID。旧入口退役，不设置别名或重复 Skill；已有产品讨论记录和 Q/D 决定继续有效，引用旧 decision-ledger 路径时改用 `shared/references/product-decision-ledger.md`。历史方法来源见 [PROVENANCE.md](PROVENANCE.md)。

## 维护验证

```bash
node scripts/generate-host-manifests.mjs
node scripts/validate-host-manifests.mjs
node skill-runtime.js doctor
python3 -m unittest discover -s tests -p test_product_plugin_contract.py -v
```

路由/授权/组合变更按 Skill 系统维护规范审查受影响的 `tests/product-semantic-routing-cases.csv` 与全局基准，分别记录自动测试和模型静态语义审查结果。使用反馈维护规则见 [iteration.md](shared/references/iteration.md)；不自动修订或发布。
