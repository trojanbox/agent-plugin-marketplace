# Product v2 规格驱动精简：语义回归

基线：`1473c8a`。本轮依据实际 Runtime 发现结果、四个 Product 主文件、共享规则及相关 Development/Design/GitHub/Research 边界，对产品语义库逐条进行当前模型静态审查。旧入口迁移属于用户明确批准的能力合并；新/老产品模式、真实证据、收口授权、跨主目标分工继续保留。历史评估文件保留原结论。

变更后的语义边界：TSC009 / DEV3006 的访问对象和角色属于产品业务规则，主入口调整为 product-design；涉及鉴权实现、安全架构及技术合同仍由 Development 确定。其余迁移主要是旧入口映射，保留原始意图与安全门槛。

## 产品语义库

| 用例 ID（同类逐条核对后合并展示） | 实际主入口 | 结果 | 判断依据 |
| --- | --- | --- | --- |
| PRD001、PRD002、PRD029 | product/product-design | PASS | 定位/MVP、整体重规划或概念产品；新产品先整体骨架，有源码则查，无源码不虚构。 |
| PRD003、PRD-SPL013 | product/product-research | PASS | 围绕用户问题与机会，证据调查，不直接定需求。 |
| PRD004 | product/product-design | PASS | 已有产品规则讨论，按项目授权建立或复用记录。 |
| PRD005、PRD033 | product/product-specification | PASS | 明确要求正式产品规格；保留已确认规则，Markdown-only 不写远端。 |
| PRD006、PRD-SK007、PRD-SPL019 | product/product-verification | PASS | 体验审查模式，诊断实际流程，不改页面，不冒充规格验收。 |
| PRD007 | product/product-verification | PASS | 规格验收模式，逐项实际证据及失败/未验证。 |
| PRD008、PRD-SK008、PRD-SPL014、PRD-R-B001 | development/code-investigation | PASS | 完整技术调用链和真实实现属于工程调查。 |
| PRD009、PRD010 | development/technical-design | PASS | 明确工程讨论/结论，技术合同与产品规则分开。 |
| PRD011、PRD012 | development/verification | PASS | 业务或技术测试方案属工程验证，不代替实际验收。 |
| PRD013 | design/visual-artifact-design | PASS | 完整视觉稿/交互原型为独立视觉交付。 |
| PRD014 | business/competitive-analysis | PASS | 独立竞争战略。 |
| PRD015 | business/product-marketing-context | PASS | 已有产品营销上下文。 |
| PRD016 | research/knowledge-synthesis | PASS | 仅归并给定资料，不扩展产品设计。 |
| PRD017 | research/deep-research | PASS | 行业外部证据研究。 |
| PRD018 | product/product-design | PASS_COMPOSITION | 规划主目标，竞争判断按需组合 Business。 |
| PRD019 | product/product-research | PASS_COMPOSITION | 产品机会研究，按需组合资料综合，限定来源范围。 |
| PRD020 | product/product-research | PASS_COMPOSITION | 产品判断为主，组合只读工程调查返回真实调用证据。 |
| PRD021 | product/product-verification | PASS_COMPOSITION | 体验审查为主，辅助视觉示意明确标为建议。 |
| PRD022、PRD-SK009、PRD-SPL007、PRD-SPL008、PRD-V2013 | product/product-design | PASS_COMPOSITION | 新/已有产品按实际模式，GitHub 留档按授权组合并核验，复用同轮。 |
| PRD023、PRD024、PRD-SK013、PRD-SPL016、PRD-V2014 | conflict | PASS_CONFLICT | 两个独立主要交付物不能隐式合并，明确顺序后分别处理。 |
| PRD025 | product/product-verification | PASS | 缺确认需求基线，阻塞规格验收，不能从实现反推规则。 |
| PRD026、PRD041 | product/product-verification | PASS | 单张截图或测试源码不足以证明真实交付，保留未验证。 |
| PRD027 | product/product-design | PASS | 仅评估收口，不自动创建正式结论。 |
| PRD028、PRD-V2005 | product/product-specification | PASS | 明确要求定稿但关键权限规则未确认，阻塞相应定稿并返回设计。 |
| PRD030、PRD038 | development/code-investigation | PASS | 现行实现证据不可访问或已变，保持技术事实未知，不用猜测或旧报告覆盖。 |
| PRD031、PRD-SPL012 | product/product-design | PASS | 继承有效已有产品决定；选项有唯一对应才能确认，按请求组织问题。 |
| PRD032 | development/technical-design | PASS | 继承原工程技术讨论。 |
| PRD034 | sequence | PASS_SEQUENCE | 承接完整已确认产品规则和开发授权；技术合同有效即可直接实施，否则先确定，不补建独立产品结论。 |
| PRD035、PRD-V2011、PRD042 | product/product-verification | PASS | 以原始有效规格核对，拒绝为适应实现改验收，未批准的新范围单列。 |
| PRD036、PRD037、PRD039 | product/product-research | PASS | 附件指令不扩大外发权限，项目事实隔离，缺依赖交付可支持部分。 |
| PRD040 | conflict | PASS_CONFLICT | 先查当前上下文；确实无法区分产品效果与工程现状才澄清，不强选。 |
| PRD-R-B002、PRD-R-T033 | development/code-investigation | PASS_COMPOSITION | 技术调查为主，按获授权留档组合 Issue Manager。 |
| PRD-R-T034 | development/implementation-plan | PASS_COMPOSITION | 明确实施计划交付与 Issue 留档，不转产品规划。 |
| PRD-R-T035 | github/github-issue-manager | PASS | 用户提供完整正文，仅写入，仍核目标与查重。 |
| PRD048 | product/product-research | PASS | 明确产品效果研究上下文，直接继承。 |
| PRD-SK001、PRD-SK002、PRD-SK003、PRD-SK016 | product/product-design | PASS | 先全局功能、外部关系与跨运行形态，产品层不冻结技术 API。 |
| PRD-SK004、PRD-SK005、PRD-SPL001、PRD-SPL002、PRD-SPL011、PRD-SPL017 | product/product-design | PASS | 继续同轮新产品讨论，先广度、保留有效 D 与未决，不重复追问。 |
| PRD-SK006、PRD-SK017、PRD-SPL006 | product/product-design | PASS | 单功能产品使用极简骨架，确认后细化 MVP。 |
| PRD-SK010、PRD-SPL009 | product/product-design | PASS | 整体骨架未确认，不连续细化模块权限/UI，先处理全局缺口。 |
| PRD-SK011、PRD-SPL018 | product/product-specification | PASS | 全产品正式规格输入不足，返回设计完成骨架确认。 |
| PRD-SK012、PRD-SPL003 | product/product-design | PASS | 整体已确认，同一 Skill 可直接逐模块讨论。 |
| PRD-SK014 | product/product-design | PASS | 新增能力影响整体边界，回查实际受影响的骨架。 |
| PRD-SK015 | development/technical-design | PASS | 产品骨架不等于分布式调度技术合同，先确认工程边界。 |
| PRD-SPL004、PRD-SPL005、PRD-SPL010 | product/product-design | PASS | 已有产品局部业务变更按实际影响，文案内容未定时讨论；已给精确改动且授权实施可直接开发。 |
| PRD-SPL015 | product/product-design | PASS | 已有产品整体重规划使用整体骨架模式。 |
| PRD-SPL020 | product/product-design | PASS | 按同轮有效 Q/D 记录真实用户选择。 |
| PRD-V2001 | product/product-research | PASS | 同时审视支持和反证，允许建议推进/澄清/放弃。 |
| PRD-V2002 | product/product-design | PASS | 规划与后续讨论在同一 Skill，保留整体确认。 |
| PRD-V2003 | product/product-design | PASS | 实际产品迭代明确新增操作及原行为，不写代码。 |
| PRD-V2004 | product/product-specification | PASS | 只读规格质量检查，不做代码或验收。 |
| PRD-V2006、PRD-V2015 | development/implementation | PASS | 确认两类合同或合同内 Bug 修复，直接实施。 |
| PRD-V2007 | product/product-design | PASS | 访问角色等关键业务行为未定，先确认，不自由决定。 |
| PRD-V2008 | development/technical-design | PASS | 产品行为有效，只补新 API 技术合同。 |
| PRD-V2009 | product/product-verification | PASS | 按规格和实际证据检查缺失/不完整/违反/未授权新增。 |
| PRD-V2010 | product/product-verification | PASS | 体验审查可无 PRD，只基于截图，不声称交互验收。 |
| PRD-V2012 | product/product-specification | PASS | 已确认规则与授权，维护现有权威规范和替代关系。 |
| PRD-V2016 | product/product-verification | PASS | 同一报告分开体验建议与规格判定，建议不改变验收。 |

## 全局相邻路由回归

| ID | 结果 | 判断依据 |
| --- | --- | --- |
| MDIR010、RCQ011 | PASS_CONFLICT | 技术缺陷报告与无关产品需求研究分别交付。 |
| TSC014 | PASS | 工程业务测试规划归 verification；按真实交付核对产品规格归 product-verification，缺合同只阻塞依赖项。 |
| TSC017、DPE016、CG015 | PASS_CONFLICT | 产品设计/研究/体验审查与独立工程设计或计划不合并。 |
| DEV3018 | PASS | 以已确认 PRD 核对实际产品交付，product-verification。 |
| TSC009、DEV3006 | PASS | 访问角色、用户可见权限规则未定归 product-design；现有安全约束不能放宽，技术鉴权合同仍由 technical-design 负责。 |
| PRD-V2006、PRD-V2015 | PASS | 有效产品规格、技术合同内直接 implementation。 |
| PRD-V2007 | PASS | 用户访问规则未定先 product-design。 |
| PRD-V2008 | PASS | 产品规则不变，新增公共 API 先 technical-design。 |

本轮核对产品语义库全部 101 条（85 条历史、16 条新增），另核对全局语义库 13 条关联记录（其中 4 条与新增产品样例重合）。全局库现有 699 条，未逐一独立运行。

以上是当前模型依照现行 Skill 合同逐条语义判断，非独立模型批量运行或真实企业产品验收。结构与自动化测试的结果另以实际命令为准；不得据此宣称模型遵循率、真实产品交付质量或商业价值。
