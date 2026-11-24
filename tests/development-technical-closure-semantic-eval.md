# 开发讨论技术收敛语义回归

## 根因与修改前失败样本

本轮修复 WORKFLOW_GAP / PHASE_GATE_GAP：原讨论主流程在记录用户答案后主要推进下一待决项；目标方案只允许 D-xxx 支撑；共享决策门把全部 API/数据/状态合同视为需用户选择的高影响事项；收口未要求独立技术设计推演。真实分享部署讨论中，用户决定已收口，却在结论审查阶段才发现类型默认分支、锁、接口字段与恢复合同缺口。

修改前 TSC001/002/003/007/008 无充分自主技术设计与闭环约束；TSC004/012/013/014 可能在用户问题清零后进入下游。保留这些失败模式作为基准，不将历史规则层推断冒充真实动态运行记录。

## 修改后语义审阅

以下基于当前规则逐条静态语义判定（单模型规则层审阅，不是在线独立路由实测）。期望与 prompt 持久化在 semantic-routing-regression.csv。PASS_SEQUENCE 表示阶段顺序符合预期，PASS_CONFLICT 表示独立主交付物冲突得到正确区分。

| ID | 结果 | 当前规则依据 |
| --- | --- | --- |
| TSC001 | PASS | 主 Skill 4/5 步将用户选定方向推进到实际设计；technical-solution §2/3、issue-recording §4 要求落地 T-xxx。 |
| TSC002 | PASS | 共享决策门允许规范内 API 细化；technical-solution §2 禁止以遵循规范替代字段。 |
| TSC003 | PASS | closure 双重收口与 technical-solution gap 分类直接阻止就绪；仍可自行补足。 |
| TSC004 | PASS_SEQUENCE | spec 授权与成熟度分别检查；共享决策门要求高影响失败语义及所有权先确认。 |
| TSC005 | PASS_SEQUENCE | closure 有明确预授权规则；spec 复核来源与查重，不自动重复询问。 |
| TSC006 | PASS | spec 明确非默认 E2E/实测前提；technical-solution validation_pending 要标注前提与失败停止条件。 |
| TSC007 | PASS | technical-solution 明确复用部署反例及默认分支检查，不下推重大设计。 |
| TSC008 | PASS | 共享决策门给已确认范围内锁/事务自主设计权限，技术记录要求依据和验收。 |
| TSC009 | PASS | 共享决策门不允许自主放宽安全或改变用户行为；需用户实质取舍。 |
| TSC010 | PASS | discussion 排除纯现状调查，research 主职责保持。 |
| TSC011 | PASS | api-contract-audit 只读当前合同，目标设计归 discussion。 |
| TSC012 | PASS_SEQUENCE | 实施计划前置成熟度 Gate 阻止缺口；双重收口先于 Spec。 |
| TSC013 | PASS_SEQUENCE | 技术测试前置 Gate 与共享测试规则禁止以测试代替缺失合同。 |
| TSC014 | PASS_SEQUENCE | 业务测试前置 Gate 与共享测试规则明确跳过 Spec 不豁免关键合同。 |
| TSC015 | PASS | 共享策略的 S 级 Patch Fast Lane 保持；技术审查按风险裁剪，不要求既有合同重设计。 |
| TSC016 | PASS | spec 成熟度明确无讨论 Issue 但已有充分合同/证据时可直接冻结。 |
| TSC017 | PASS_CONFLICT | 两个独立主目标仍由 Runtime 通用冲突规则判定；工程讨论不吞掉产品规划。 |
| TSC018 | PASS | closure 双重就绪及授权 Gate 保留，非阻塞验证不等于用户授权。 |

## 旧邻接样本复核

| 样本 | 结果 | 依据 |
| --- | --- | --- |
| T032、DB006 | PASS / PASS_COMPOSITION | 正式工程讨论保持原主 Skill，GitHub 持久化仍是条件辅助能力。 |
| T065、T069 | PASS_SEQUENCE | 状态归属或用户可见失败语义实质未定仍阻断 Patch Fast Lane。 |
| SKD001–004、SKD017 | PASS / PASS_SEQUENCE | 明确结论交付与成熟合同可冻结；未运行真实环境不自动阻塞；结论与实施计划按序。 |
| SKD005–010、SKD014–015 | PASS / PASS_SEQUENCE | 下游交付物仍由原 Skill 主导；先核对成熟合同及 Spec Gate。SKD009 中只有双重收口通过才进入 ready_for_spec。 |
| SKD011–013、SKD016、SKD018 | PASS | 保留讨论、调研、API 审计、纯 Issue 写入、Bug 调查各自主目标。 |
| CAG001–010、CAG014 | PASS / PASS_SEQUENCE | 明确创建授权、撤回、有效预授权保持；就绪需双重收口，缺口不自动冻结。 |
| CAG011–013 | PASS | 创作阶段的授权与路由未改动。 |

此轮新增 18 条语义样本；测试覆盖规则文本、用例唯一性和阶段边界。结构检查与单元测试独立执行；不宣称总体模型准确率。
