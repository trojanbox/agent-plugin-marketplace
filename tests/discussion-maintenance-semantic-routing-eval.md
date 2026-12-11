# 正式讨论持续维护：语义路由回归（2026-12-11）

## 根因和证据范围

本轮实际问题：同一正式讨论的决定变化后，仅追加内容会使正文保留失效约束，历史评论与当前方案的效力也不明确。旧合同允许续用 Issue，但没有统一的逐轮正文维护要求（WORKFLOW_GAP / COMPOSITION_GAP）。

修复位置：github/github-issue-manager 维护唯一通用合同；技术、产品、辩论、创作主 Skill 负责领域内容及决定。保持既有路由、明确授权 Gate 和可选 Composition，不增加独立主 Skill。

以下为本轮执行模型依据修改后的实际 Skill 合同逐条进行的语义判断（非独立模型重复运行）。输入与预期见 semantic-routing-regression.csv；不会将规则一致性当作模型执行成功率。未对真实 Issue 进行模拟写入。

## 新增回归

| ID | 当前判断及授权边界 | 结果 |
| --- | --- | --- |
| DM001 | technical-design + issue-manager；同轮替换旧接口、依赖和验收，仍处于讨论 | PASS_COMPOSITION |
| DM002 | technical-design + issue-manager；将新 Context 决定写入当前方案，记录旧方案替代关系 | PASS_COMPOSITION |
| DM003 | product-design + issue-manager；更新订单规则、决策树、流程和验收，沿用原 Issue | PASS_COMPOSITION |
| DM004 | structured-debate + issue-manager；原命题历史保留，当前账本同步已接受的收缩命题 | PASS_COMPOSITION |
| DM005 | technical-design；只读检查正文及评论冲突，不执行写入 | PASS |
| DM006 | technical-design；用户要求纯聊天，不加载远端写入能力 | PASS |
| DM007 | technical-design + issue-manager；恢复历史，建议保持未确认状态；若状态原有错误则纠正，否则不机械写入 | PASS_COMPOSITION |
| DM008 | technical-design + issue-manager；记录否决及替代，引用原评论而不修改同事原文 | PASS_COMPOSITION |
| DM009 | issue-manager；仅按用户完整定稿代发，核对目标、保留评论并写后核验，不引入设计判断 | PASS |
| DM010 | technical-design；核对有效技术合同及待决事项，不因询问就绪而创建结论 | PASS |
| DM011 | product-design + issue-manager；复读并安全合并他人新增约束，实质冲突停止相关写入 | PASS_COMPOSITION |
| DM012 | fiction-discussion + issue-manager；维护本轮决定和替代历史，保留 Book Canon Owner 权威，不自动冻结结论 | PASS_COMPOSITION |

DM002 等为模拟输入，不代表 #433 实际发生了对应新决定。DM007/008/011 明确给出既有讨论领域上下文，避免仅凭无领域的短句选择主 Skill。

## 历史回归

| ID | 当前判断及授权边界 | 结果 |
| --- | --- | --- |
| T032 | technical-design 主导架构冲突讨论，issue-manager 执行已授权的正式讨论创建 | PASS_COMPOSITION |
| DB008 | structured-debate 主导攻防，issue-manager 负责获授权逐轮留档；标题保留【辩论】 | PASS_COMPOSITION |
| DB009 | structured-debate；保留 Original 与修订历史，若原讨论已经获授权持久化则同步 | PASS |
| DB013 | 独立科学机制报告与价值观点辩论为两个交付物，仍须确认主目标 | PASS_CONFLICT |
| FIC064 | 独立小说创作设计与职业替代辩论为两个交付物，仍须识别冲突 | PASS_CONFLICT |
| CAG002 | technical-design；总结已确认决定，收口不自动获得结论创建授权 | PASS |
| TSC001 | technical-design；普通技术细节自主收敛，原正式记录获授权时同步 | PASS |
| TSC003 | technical-design；补足可查证状态恢复接口合同，未决关键取舍不冻结 | PASS |
| TSC005 | technical-design；明确且仍有效的预授权允许合同就绪后创建结论，按 Issue 管理规则核验 | PASS_COMPOSITION |
| TSC009 | product-design；用户可见权限是产品决定，先确认，不自行放宽 | PASS |
| TSC016 | technical-design；已获明确结论授权且合同完整，可直接形成结论，不强制先建讨论 | PASS |
| PRD-V2007 | product-design Gate 先确认公开分享权限，再按授权进入研发 | PASS_SEQUENCE |
| PRD-V2008 | technical-design Gate 补齐公共 API 合同，再按授权进入研发 | PASS_SEQUENCE |

## 真实记录恢复

只读恢复 trojanbox/project-documents #433（状态 OPEN，discussion 标签，正文 9 节，分页读取评论为 0 条，最后更新时间 2026-12-11T03:33:12Z）。
正文已合并此前两轮设计，包含原生 RequestContext、当前建议、验收和待决事项；原先“建议保留原始 API”的建议已被移除。本次用户请求修改 Skill，并未对该架构新增决定，因此保持 #433 的正文与评论不变。这验证当前实际记录恢复和无变化不写入分支；待后续真实技术决定发生时验证正文与历史的联动写入，未把该分支冒充已完成端到端验收。

## 结论

25 条选定新旧样本经过本轮规则层语义复核；不改变既有领域主路由，明确了授权续接的 Composition 和历史维护边界。自动化合同检查与 Runtime 完整性另行运行；语义回归记录不能代替真实后续讨论的执行验收。
