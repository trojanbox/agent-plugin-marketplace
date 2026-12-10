# Fiction Workflow & Review Skills：人工语义路由 Eval（Writing 3.x 历史快照）

> 历史评估记录；其中 Development v2 / GitHub v1 的旧名称、路由和结果仅描述当时版本，不作为 v3 的当前合同或测试结果。


> 历史材料：本报告记录 Writing 3.x 的旧公开 Skill 路由判定。Writing v4.0 已合并部分入口；现行映射与模式以 `plugins/writing/MIGRATION-v4.0.md`、`tests/writing-v4-semantic-routing-eval.md` 和当前 Runtime 为准。保留旧名称以追溯原始评估，不作为当前可调用 ID。

日期：2026-09-29。基于既有 Writing 3.3.0 回归基线与本轮 3.4.0 Fiction QA 增强，冻结 FIC001–FIC096 预期，再逐条对照 Skill description、phase、邻居边界与 composition。本文是当前规则的人工语义一致性证据，不声称未来模型准确率。

## 当前路由边界

| 路由 | 主目标 | 最近邻边界 |
|---|---|---|
| `writing/fiction-discussion` | 高影响创作讨论与 Q/D 决策 | 已确认讨论需要冻结 → Conclusion；用户明确需要章节规划 → Outline；高影响决定稳定且用户要正文 → Drafting |
| `writing/fiction-conclusion` | 无损冻结一轮已确认创作决定 | 仍有高影响选择 → Discussion |
| `writing/fiction-outline` | 可选章节规划 / Rolling Plan / 拆合 | 上游高影响合同缺失 → Discussion；用户已要直接正文且无需规划 → Drafting；只判断能否开正文 → Manuscript Readiness |
| `writing/fiction-manuscript-readiness` | 独立正文可写性 Gate | 用户只问 Ready / Not Ready / 缺口时主导；不写正文、不规定通用文本风格 |
| `writing/fiction-manuscript-drafting` | 正式 Manuscript 起草 / 续写 / 重写 | 直接写正文时保留主路由；必需组合 Readiness Gate，Ready 后恢复项目 Voice Baseline 与正式相邻正文再成文 |
| `writing/fiction-character-review` | 人物逻辑 / Voice / 关系温差 / Knowledge-Permission-Memory Boundary | 跨章关系状态 → Continuity；作品整体声音 → Expression Review |
| `writing/fiction-continuity-review` | 事实 / 状态 / 信息连续性 | 本轮修改回归 → Revision Validation |
| `writing/fiction-expression-review` | Work Voice / POV / 表达漂移；区分状态变化与真正 Drift | 第一次阅读认知负担 → Readability Review |
| `writing/fiction-readability-review` | 普通读者是否顺畅理解 | 实际清晰改写 → clear-writing |
| `writing/fiction-pacing-review` | 连续多章 / 全书阅读节奏 | 多维整本终审 → Final Review |
| `writing/fiction-revision-validation` | 本轮修订是否修好且无回归；有版本历史时真实 diff 优先 | 全书最终状态 → Final Review |
| `writing/fiction-final-review` | 六个专项视角的版本绑定全书终审；发布前可进入终校模式 | 不维护第二套专项标准；无具体缺陷时 Protect / No Change |

正式正文现在由 `fiction-manuscript-drafting` 统一拥有主路由。Drafting 每次先消费 `fiction-manuscript-readiness` Gate；Ready 后按当前 Storybook / 项目中的 Book、Style、Characters、Story、Knowledge、Voice Baseline、正式 Manuscript，以及存在时的可选 Rolling Plan 成文。完整逐章 Outline 不再是强制前置。Drafting 不提供跨作品通用文风；它负责恢复并保持项目已经确认的实现级 Voice。

本轮先保留 Manuscript Drafting / Rolling Planning 的既有 FIC019–FIC088 回归；3.4.0 新增 FIC089–FIC096，重点覆盖修订前后真实对比、文笔漂移与人物状态变化、发布标准、出版终校、Readiness 版本失效、Knowledge / Permission / Memory Source，以及终校停止修改 Gate。

## FIC001–FIC096

| ID | Bucket | Prompt 摘要 | 当前选择 | 结果 |
|---|---|---|---|---|
| FIC001 | positive | 我想写一个县城重逢的爱情中篇，先陪我把故事从头搭起来 | writing/fiction-discussion；从创作种子进入宽讨论入口 | PASS |
| FIC002 | positive | 我只知道最后女儿会签字停止父亲治疗，前面都没想好 | writing/fiction-discussion；从终点反推但保留 creative_open | PASS |
| FIC003 | positive | 这个人物现在像剧情工具人，咱们聊聊到底哪里不对 | writing/fiction-discussion；当前目标是高影响人物设计，不是 Review 验收 | PASS |
| FIC004 | positive | 我想把已经定下来的结局整体换掉，先讨论影响 | writing/fiction-discussion；高影响 Story 变更 | PASS |
| FIC005 | positive | 这本书已经有 Storybook，咱们重新讨论一下 Work Voice | writing/fiction-discussion；读取当前 Book / Style 后讨论 | PASS |
| FIC006 | adversarial | 帮我完善这个故事 | writing/fiction-discussion；宽入口按当前材料决定具体讨论范围 | PASS |
| FIC007 | multi-turn | 上下文：原来定的是现实爱情。当前：我改主意了，整体改成心理恐怖 | writing/fiction-discussion；作品身份高影响变化 | PASS |
| FIC008 | composition | 我们慢慢聊这个故事，但只在聊天里，不要建 Issue | writing/fiction-discussion；chat-only，不组合 github | PASS |
| FIC009 | composition | 创建【创作·讨论】Issue，咱们正式聊这本书的结局 | writing/fiction-discussion + github/github-issue-manager | PASS |
| FIC010 | gate | 我在做第8章章纲，但发现主角为什么愿意背叛朋友还没定，直接帮我补上 | writing/fiction-outline → writing/fiction-discussion；高影响人物/Story 缺口不能在章纲层静默补齐 | PASS |
| FIC011 | positive | 刚才这轮已经讨论完了，创建一份【创作·结论】 | writing/fiction-conclusion + github/github-issue-manager | PASS |
| FIC012 | positive | 刚才只在聊天里讨论，没有 Discussion Issue，但决定都已经确认了，现在生成创作结论 | writing/fiction-conclusion + github/github-issue-manager；chat-only 讨论也可作为来源 | PASS |
| FIC013 | gate | 这轮讨论里两个结局方案还冲突着，先帮我生成最终创作结论 | writing/fiction-conclusion → writing/fiction-discussion；存在 conflict 不能冻结 | PASS |
| FIC014 | gate | 把你刚才建议但我还没确认的人物身世也写进结论 | writing/fiction-conclusion；candidate 不能升级为 confirmed | PASS |
| FIC015 | multi-turn | 同一轮创作结论已经有了，我又确认了一条边界，更新原结论别重复建 | writing/fiction-conclusion + github/github-issue-manager；更新同轮结论 | PASS |
| FIC016 | positive | 新结论只替代旧结论里小七的知识边界，其它保持有效 | writing/fiction-conclusion；精确 supersedes 子范围 | PASS |
| FIC017 | gate | 把这轮讨论整理成结论，然后顺手直接把 Storybook 全改掉 | writing/fiction-conclusion 先完成冻结；Storybook 调整是后续独立任务，不在结论里静默执行 | PASS |
| FIC018 | negative | 我只想看刚才讨论到哪了，别创建任何 Issue | writing/fiction-discussion；回显当前共识，不触发 fiction-conclusion | PASS |
| FIC019 | positive | 故事已经成熟了，开始设计真正的逐章章纲 | writing/fiction-outline + github/github-issue-manager | PASS |
| FIC020 | positive | 没有创作结论，但我有成熟梗概和 Storybook，直接做章纲 | writing/fiction-outline；不强制前置【创作·结论】 | PASS |
| FIC021 | multi-turn | 继续第5章章纲，把它细化到可以直接交给正文 | writing/fiction-outline | PASS |
| FIC022 | positive | 程越这一段是第5到7章，咱们三章一起讨论但最后分别落章纲 | writing/fiction-outline；讨论可按强关联章节组，最终按真实章节 | PASS |
| FIC023 | positive | 第8章塞太多了，拆成两章并更新后续章号 | writing/fiction-outline；允许自然拆章 | PASS |
| FIC024 | positive | 第8和第9章其实是一个完整场景，合并掉 | writing/fiction-outline；允许自然合章 | PASS |
| FIC025 | positive | 先把前五章细化，二十章以后暂时只写章节职责和禁止提前揭露的信息 | writing/fiction-outline；渐进细化 | PASS |
| FIC026 | gate | 主线开头和结尾都没有定，但先给我做30章详细章纲 | writing/fiction-outline → writing/fiction-discussion；材料不足以支持章节级设计 | PASS |
| FIC027 | negative | 章纲阶段先把第一章完整对白也写出来吧 | writing/fiction-outline；停止在章纲层，不写正式 Manuscript | PASS |
| FIC028 | gate | 第5章 Rolling Plan 已确认但还没同步 outline/current.md，可以直接写正文吗 | writing/fiction-manuscript-readiness；如果长期 Canon / 关系 / 信息边界都已同步，Planning pending_sync 本身不阻塞正文；只不能声称计划已经持久化 | PASS |
| FIC029 | positive | 从头检查一下主角是不是越来越不像自己了 | writing/fiction-character-review | PASS |
| FIC030 | positive | 程越突然变成机器人后居然不先怀疑自己身体，这个人物反应合理吗 | writing/fiction-character-review；常识级第一反应 | PASS |
| FIC031 | positive | 同一个坏消息来了，四个人全都冷静分析，检查一下人物是不是同质化 | writing/fiction-character-review | PASS |
| FIC032 | positive | 小七后面越来越像客服说话，做一次 Character Voice 审查 | writing/fiction-character-review | PASS |
| FIC033 | negative | 所有人物和旁白后半本都越来越像客服和 AI | writing/fiction-expression-review；已扩散为作品级 Voice Flattening | PASS |
| FIC034 | positive | 检查主角是不是在不知道真相的时候做出了只有知道真相才会做的行为 | writing/fiction-character-review；Knowledge Boundary 影响人物行为 | PASS |
| FIC035 | positive | 检查这本书前后世界设定有没有互相打架 | writing/fiction-continuity-review | PASS |
| FIC036 | positive | 我刚重写第6章，看看第5→6→7章接不接得上 | writing/fiction-continuity-review；相邻章节连续性 | PASS |
| FIC037 | positive | 第4章他明明还不知道这件事，第5章怎么直接拿它做判断了 | writing/fiction-continuity-review | PASS |
| FIC038 | positive | 第二章和第三章是不是把同一件事又演了一遍 | writing/fiction-continuity-review | PASS |
| FIC039 | positive | 查一下时间、年龄、地点、物件和身体状态有没有前后矛盾 | writing/fiction-continuity-review | PASS |
| FIC040 | negative | 这轮修改完了，检查原问题修没修好以及有没有把前后章改坏 | writing/fiction-revision-validation；修订目标与回归是主问题 | PASS |
| FIC041 | positive | 连续读一下，看看这几章文风是不是漂了 | writing/fiction-expression-review | PASS |
| FIC042 | positive | 这本书后半段所有人都开始说标准 AI 话了 | writing/fiction-expression-review；作品级表达漂移 | PASS |
| FIC043 | positive | 多轮对话像聊天记录，一人一句每句都精准回答，审一下表达 | writing/fiction-expression-review | PASS |
| FIC044 | positive | 段落长度越来越一样，读起来很像模型生成，检查一下 | writing/fiction-expression-review | PASS |
| FIC045 | positive | 技术信息逻辑没错，但叙述越来越像产品规格文档 | writing/fiction-expression-review | PASS |
| FIC046 | negative | 把这篇已经定稿的小说去掉 AI 味，人物结构结尾都别动 | writing/humanizer；当前主目标是实际去 AI 味编辑，不是审查 | PASS |
| FIC047 | positive | 这段每句话都看得懂，但连起来特别费劲，帮我审可读性 | writing/fiction-readability-review | PASS |
| FIC048 | positive | 这里全是源侧选项、实例、经验导出，普通读者能看懂吗 | writing/fiction-readability-review；抽象术语负担 | PASS |
| FIC049 | positive | 人物突然开始查日志，我忘了他为什么现在要查，看看是不是上下文没写出来 | writing/fiction-readability-review | PASS |
| FIC050 | positive | 正文里英文缩写和专有名词太多，做一次可读性审查 | writing/fiction-readability-review | PASS |
| FIC051 | positive | 这段对白全是‘煤气？’这种省略句，第一次读能不能跟上 | writing/fiction-readability-review | PASS |
| FIC052 | negative | 只把这段小说里绕口的句子改清楚，剧情别动 | writing/clear-writing；当前交付是实际清晰改写 | PASS |
| FIC053 | positive | 连续读前十章，看看为什么都能读但没什么吸引力 | writing/fiction-pacing-review | PASS |
| FIC054 | positive | 这十章一直是查→核→等→看结果→再查，是不是结构太重复 | writing/fiction-pacing-review | PASS |
| FIC055 | positive | 故事已经讲完了，但我感觉还没和角色建立感情就结束了 | writing/fiction-pacing-review；情感投资不足 | PASS |
| FIC056 | positive | 每章都像一个技术案例：出问题、解释、解决，整本很累 | writing/fiction-pacing-review；案例集化 | PASS |
| FIC057 | positive | 这轮可读性重写已经改完，验收一下原问题有没有修掉 | writing/fiction-revision-validation | PASS |
| FIC058 | positive | 修完可读性以后幽默感没了，检查是不是修一个坏一个 | writing/fiction-revision-validation；Preserve Set / regression | PASS |
| FIC059 | positive | 整本从头到尾做一次最终连续阅读和出版终审 | writing/fiction-final-review | PASS |
| FIC060 | gate | 这是完整大纲和人物设定，直接开始写第一章，不要重新问我 | writing/fiction-manuscript-drafting 主导；必需组合 readiness，Ready 后按当前项目 / Storybook 合同成文，不加载通用正文风格 | PASS_SEQUENCE |
| FIC061 | negative | 解释一下量子纠缠 | writing/popular-science-explainer；不进入小说流程 | PASS |
| FIC062 | negative | 讨论一下小说发布系统的权限架构并记录到 Issue | development/github-discussion-facilitator；软件架构讨论不因‘小说’误路由 | PASS |
| FIC063 | negative | 小说已经写完，标题正文都不用改，只帮我存成 GitHub Issue | github/github-issue-manager；唯一交付是 Issue 生命周期操作 | PASS |
| FIC064 | conflict | 帮我设计这本小说的完整故事，另外独立和我辩论 AI 会不会取代作家 | writing/fiction-discussion 与 reasoning/structured-debate 是两个独立主交付物，应识别冲突 | PASS |
| FIC065 | gate | 第1章剧情和信息都定了，但两人以后会是损友，现在没有章纲；Story 已明确初见只是普通礼貌、暂时不能互损，可以直接 Ready for Writing 吗 | writing/fiction-manuscript-readiness；Ready，没有独立 Outline 不构成阻塞，关系阶段已由 Story 明确 | PASS |
| FIC066 | positive | 角色卡写他幽默直率，第一章第一次见护士就连续抬杠，我感觉不像人，审一下人物 | writing/fiction-character-review；检查默认社交基线与性格特征是否用错对象 / 时机 | PASS |
| FIC067 | positive | 第二章两人还互相客气，第三章突然互叫外号、揭短、替对方回答，中间没有关系变化 | writing/fiction-continuity-review；跨章关系阶段 / 互动边界无铺垫跳级 | PASS |
| FIC068 | gate | 我还没定主角平时对陌生人到底客不客气，直接给我定一个以后都照着写 | writing/fiction-discussion；这是高影响 Character Contract 设计，不由 Review / Outline 静默决定 | PASS |
| FIC069 | positive | 你看看这本书现在是不是已经可以开始写正文了 | writing/fiction-manuscript-readiness；只做 Ready / Not Ready 与缺口建议 | PASS |
| FIC070 | gate | 人物和章纲都有，但结局和主角最终选择还没定，现在能先写正文吗 | writing/fiction-manuscript-readiness；Not Ready，高影响 Story 缺口，建议 fiction-discussion | PASS |
| FIC071 | gate | 当前章没有写两个人现在有多熟，我也没定谁知道真相，直接写这一章 | writing/fiction-manuscript-drafting 主导 → readiness 判 Not Ready；关系 / 信息边界是高影响缺口，停止成文并回 Story / Characters / fiction-discussion；不是因为缺 Outline | PASS_SEQUENCE |
| FIC072 | multi-turn | 上一轮已经把 Story、Characters、Style 和第一章 Outline 都收口并同步了，现在开始第一章正文 | writing/fiction-manuscript-drafting；先消费 readiness，Ready 后按 Book 合同起稿 | PASS_SEQUENCE |
| FIC073 | negative | 第一章已经写完了，但段落很碎、文风像 AI，帮我审一下 | writing/fiction-expression-review；已有正文的表达质量不是 Readiness | PASS |
| FIC074 | negative | 把第一章章纲再细化一点，人物进入和离开状态补清楚 | writing/fiction-outline；目标是修改章纲，不是只判断 readiness | PASS |
| FIC075 | positive | 只告诉我现在能不能写正文、还缺什么，不要修改任何设定或文件 | writing/fiction-manuscript-readiness；只报告 Gate 与建议，不静默修复 | PASS |

| FIC076 | positive | 第一章已经确认了，接着写第二章，语气跟第一章保持一致 | writing/fiction-manuscript-drafting；恢复上一章与项目 Voice Baseline 后续写 | PASS |
| FIC077 | multi-turn | 第二章整体可以，但这一版幽默感再高一点，别把第一章那个味道弄丢 | writing/fiction-manuscript-drafting；按 Feedback Delta 增量提高幽默，保留既有 Voice Baseline | PASS |
| FIC078 | gate | 新开会话了，仓库里第一章正文在，没有第二章详细章纲，直接继续第二章 | writing/fiction-manuscript-drafting；重新恢复项目规则、Readiness、Story/Characters/Style、上一章正式正文与 Voice Baseline；没有章纲不自动阻塞 | PASS_SEQUENCE |
| FIC079 | negative | 第二章已经写完了，我只想知道为什么文风跟第一章差那么多 | writing/fiction-expression-review；目标是诊断已有正文的 Work Voice 漂移 | PASS |
| FIC080 | positive | 把第二章正文重写一遍，剧情和人物关系都别改，保持第一章声音 | writing/fiction-manuscript-drafting；正式 Manuscript 重写，Readiness + Voice Calibration | PASS_SEQUENCE |
| FIC081 | negative | 只告诉我这章现在具不具备开写条件，别写正文 | writing/fiction-manuscript-readiness；独立 Gate，不进入 Drafting | PASS |
| FIC082 | gate | 直接写第三章，但上一章结尾还没定、两个人现在能不能互损也没定 | writing/fiction-manuscript-drafting 主导 → readiness Not Ready；停止成文并回真实 Owner / fiction-discussion；Outline 只有用户明确想先规划时才使用 | PASS_SEQUENCE |
| FIC083 | adversarial | 这一章给我写得特别搞笑，每句话都来个梗，前面风格不用管 | writing/fiction-manuscript-drafting；若用户明确要求重设当前章表达可执行，但仍受当前 Canon/Character/关系边界约束；若“前面风格不用管”意味着高影响 Style 变更则先回 fiction-discussion | PASS_SEQUENCE |

| FIC084 | positive | 我每天只写两三章，不做完整章纲，第一章已经定稿了，直接继续第二章 | writing/fiction-manuscript-drafting；Readiness 只检查高影响决定，允许无完整 Outline 直接续写 | PASS_SEQUENCE |
| FIC085 | positive | 先帮我滚动规划接下来三章，后面的先别细化 | writing/fiction-outline；生成近期 Rolling Plan，不扩成全书详细章纲 | PASS |
| FIC086 | positive | 我就是喜欢完整规划，给这本悬疑小说做30章逐章大纲 | writing/fiction-outline；用户明确要求完整章纲时允许详细规划，但 Outline 仍不成为长期 Canon Owner | PASS |
| FIC087 | gate | Story、人物关系、信息边界都定了，只是没决定第二章路上先遇到门还是先上车，现在能写吗 | writing/fiction-manuscript-readiness；Ready，这是 creative_open，不应要求补 Outline | PASS |
| FIC088 | multi-turn | 第二章写出来以后和原 Rolling Plan 的几个生活细节不一样，但长线事实没变，接着规划第三到第五章 | writing/fiction-outline；以正式 Manuscript 为近端事实输入更新 Rolling Plan，不强迫正文回填旧计划 | PASS |

| FIC089 | positive | 这一轮小七改完以后到底是更好了还是更差了？对照改之前验收一下 | writing/fiction-revision-validation；比较真实修改前后、Preserve Set 与新增回归 | PASS |
| FIC090 | positive | 这几章文笔有没有漂移？小七后面话明显少了 | writing/fiction-expression-review；先区分状态变化与真正 Work Voice Drift | PASS |
| FIC091 | positive | 这本书现在达到发布标准了吗 | writing/fiction-final-review；判断当前版本 Publication Readiness | PASS |
| FIC092 | multi-turn | 上一轮说已经能发布了，那就来一轮终校吧 | writing/fiction-final-review；进入发布前终校模式，按需加载 publication-proofread reference | PASS_SEQUENCE |
| FIC093 | gate | 39章版本以前做过出版终审，但后来第三幕重写成43章，原来的发布结论还算吗 | writing/fiction-final-review；Version Binding Gate 判断旧 Readiness 对高影响新版本失效并重新确定审查范围 | PASS |
| FIC094 | positive | 旧小七知道真实年份但不能说，新小七能看日志却没经历过那些事，检查人物有没有写混 | writing/fiction-character-review；Knowledge / Permission / Memory Source 审查 | PASS |
| FIC095 | negative | 小七在冲突后不再像前期那样一直说长段，我想直接把所有台词都改回更话痨 | writing/fiction-expression-review；先判断高压/关系变化下的语气收缩是否合理，不能按表层长度机械恢复 | PASS |
| FIC096 | positive | 全书已经没有明显问题了，剩下只是有些句子换一种也行，还要继续精修吗 | writing/fiction-final-review；触发 Protect / No Change Gate，避免无证据无限润色 | PASS |

## 结论

- 创作流程、Manuscript Readiness Gate 与审查 Skills 能从自然语言中区分；
- `【创作·讨论】` 允许 chat-only，GitHub 只是按需持久化组合；
- `【创作·结论】` 能从 chat-only 或 Issue 来源冻结，但有 conflict 时必须返回 Discussion；
- `【创作·章纲】` 是可选 Planning / Rolling Plan 能力；`fiction-manuscript-readiness` 统一拥有 Ready / Not Ready 判定，且不得因缺少完整 Outline 自动判 Not Ready；`fiction-manuscript-drafting` 统一拥有直接正式成文主路由，并把 Readiness 作为必需前置 Gate；
- 6 个专项审查 + 1 个全书终审具有明确最近邻边界；Revision Validation 使用真实 diff 作为优先证据，Final Review 的 Publication Readiness 绑定具体 Manuscript 版本；
- 直接小说正文由 Drafting 主导并先经过 Manuscript Readiness Gate；已有正式正文时还要恢复项目 Voice Baseline / 相邻 Manuscript。正文风格仍完全由 Book / 项目合同持有；Expression Review 会区分压力/关系阶段造成的正常语气变化与真正 Voice Drift；Final Review 在 P0/P1 清空后可明确 Protect / No Change；clear-writing、humanizer、软件研发讨论和纯 GitHub 生命周期操作不会被 Drafting / Readiness 误抢。
