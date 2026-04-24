# 中文人味写作 Skill 可行性报告与执行计划书

日期：2026-04-24

## 1. 结论

可行，而且值得做。但不应该把 `blader/humanizer` 或 `pr-pm/prpm` 的 `human-writing` 直接翻译成中文。

这两个项目解决的是英文 AI 写作的两个互补问题：

- `humanizer`：把“像 AI 写的痕迹”做成可扫描、可改写的模式库。它更像编辑器。
- `human-writing`：把“从一开始就别写得像 AI”做成写作原则、反模板清单和自检问题。它更像写作教练。

中文版本应该合并这两条线：既能改写已有文本，也能指导 Codex/Claude 在中文场景下直接写出更像真人的文章、汇报、口播、说明文和技术文档。

核心产品形态建议是一个 Codex 可用、Claude Code/OpenCode 也可迁移的 Agent Skill：

```text
zh-human-writing/
├── SKILL.md
├── references/
│   ├── patterns-zh.md
│   ├── voice-calibration-zh.md
│   ├── genre-guides-zh.md
│   └── examples-zh.md
├── scripts/
│   └── audit_text.py
└── tests/
    ├── fixtures/
    └── eval_cases.md
```

## 2. 调研对象

### 2.1 blader/humanizer

仓库：[https://github.com/blader/humanizer](https://github.com/blader/humanizer)

它的构建逻辑很清晰：

1. 以 Wikipedia 的 “Signs of AI writing” 作为模式来源。
2. 把可观察问题分成内容、语言语法、样式、对话残留、填充词和对冲语几类。
3. 每个模式都有：
   - 需要警惕的词或结构
   - 问题说明
   - before/after 示例
4. 执行流程不是一次改完，而是：
   - 扫描模式
   - 改写
   - 保留原意
   - 匹配 voice
   - 加入人的判断、节奏和不完美
   - 再问一遍“哪里还明显像 AI 写的”
   - 做第二次改写

它真正有价值的是“描述性模式库 + 二次审稿闭环”。不是简单地把某些词列为禁词。

### 2.2 pr-pm/prpm human-writing

仓库：[https://github.com/pr-pm/prpm](https://github.com/pr-pm/prpm)

对应文件：`.claude/skills/human-writing/SKILL.md`

它的构建逻辑更偏生成前约束：

1. 先定义写作姿态：像和同事解释问题，而不是做董事会汇报。
2. 反对的不是“AI”这个来源，而是：
   - 过度兴奋的开头
   - 没证据的宏大断言
   - 公司黑话
   - 无意义对冲
   - 通用过渡句
   - 机械列表
3. 鼓励的写法是：
   - 具体数字
   - 真实项目名
   - 代码、案例、边界条件
   - 明确限制
   - 直接、有判断的语言
4. 最后提供自检问题，例如：
   - 真人会这么说吗？
   - 每个判断有证据吗？
   - 这句话能不能出现在任何公司博客里？
   - 开头是在给信息，还是在表演热情？

它的价值是“写作前的姿态校正 + 读者尊重”。中文版本尤其需要这点，因为很多中文 AI 文不是语法错，而是姿态错：太像总结材料、太像宣传稿、太像领导讲话。

## 3. 外部依据

### 3.1 Wikipedia AI 写作特征

英文页面：[Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

中文页面：[维基百科:AI生成文的特徵](https://zh.wikipedia.org/wiki/Wikipedia:AI%E7%94%9F%E6%88%90%E6%96%87%E7%9A%84%E7%89%B9%E5%BE%B5)

可迁移的关键观点：

- 这类清单是“观察”，不是“规定”。
- 单个词、单个标点不能证明是 AI 文，必须看组合模式。
- LLM 容易向统计均值回归：更正面、更笼统、更平滑、更少细节。
- 很多 AI 文的问题不是词，而是事实、来源、语气和结构。

中文页面已经包含一些可直接启发中文模式库的分类：

- 忽略细节
- 过度强调重要性、历史影响、宏观趋势
- 过度强调关注度、归属、媒体报道
- 分析流于表面
- 广告宣传语气
- 模糊归属
- 破折号、粗体、列表式行文、Markdown 残留

### 3.2 中文生成文本检测研究

ACL Anthology 论文：[基于特征融合的大模型生成文本作者检测](https://aclanthology.org/2025.ccl-1.45/)

这篇论文的启发不是直接拿来做检测器，而是给项目方法论提供支撑：

- 中文生成文本检测不能只照搬英文。
- 数据集要覆盖多个领域、多种模型和真人文本。
- 仅凭表层词频不够，应考虑全局特征、分布特征和文本结构。

另一个中文检测方向：[基于图增强的大模型生成中文文本黑盒检测](https://www.spacejournal.cn/wlkjaqkxxb/article/doi/10.20172/j.issn.2097-3136.250305)

它强调中文文本在编码与逻辑结构上的特殊性。这对本项目很重要：中文“AI 味”不只是词汇问题，还包括段落推进方式和逻辑关系。

### 3.3 Agent Skills / Codex 适配

Agent Skills 规范：[https://agentskills.io/specification](https://agentskills.io/specification)

OpenAI Skills 仓库：[https://github.com/openai/skills](https://github.com/openai/skills)

可行适配方式：

- `SKILL.md` 是跨工具的最小公共格式。
- Codex 可使用 `.agents/skills/{skill-name}/SKILL.md` 或 `.codex/skills/{skill-name}/SKILL.md`。
- 技能目录名必须与 frontmatter 的 `name` 匹配。
- `description` 必须覆盖触发条件，例如“润色中文文章”“去 AI 味”“改成自然中文”“写口播稿”“写项目汇报”。
- 复杂模式库应放在 `references/`，避免 `SKILL.md` 过长。

## 4. 中文版本不能直接翻译的原因

### 4.1 英文特征不等于中文特征

英文 `humanizer` 很多规则依赖英文形态：

- `-ing` 分词假分析
- em dash 过度使用
- title case headings
- copula avoidance
- hyphenated word pairs
- “not just X, but Y”

中文有对应现象，但不长这样。直接翻译会误伤正常中文，也会漏掉真正的中文 AI 味。

### 4.2 中文 AI 味更常表现为语体错位

中文里最常见的问题不是“像机器人”，而是像以下几种东西混在一起：

- 工作总结模板
- 官样文章
- 商业宣传稿
- 学术申报书
- 翻译腔
- 自媒体鸡汤
- 产品发布稿
- 会议纪要扩写

例如：

```text
随着人工智能技术的快速发展，中文写作正在迎来前所未有的变革。
```

这句话的问题不是语法，而是它可以套到任何主题上。

### 4.3 中文读者对“真”的判断更依赖场景

技术文章、项目汇报、公众号文章、口播稿、邮件、论文开题，不应该共用一套风格。

中文 skill 必须先判断体裁：

- 技术说明：直接、具体、有边界。
- 口播稿：像现场说话，允许短句和停顿。
- 项目汇报：少喊口号，多讲取舍、风险和下一步。
- 公众号/随笔：允许主观判断，但不能假装有经历。
- 学术文本：严谨，但避免模板化宏大开头。
- 邮件/通知：清楚、得体，不要公文腔过量。

## 5. 中文 AI Pattern 初版分类

### 5.1 空泛时代背景

典型句：

```text
随着……的快速发展
在……背景下
近年来，……受到广泛关注
在数字化转型浪潮中
```

处理方式：

- 删除背景句，直接进入具体对象。
- 如果确实需要背景，换成时间、事件、数据或真实约束。

### 5.2 宏大意义拔高

典型句：

```text
具有重要意义
发挥着越来越重要的作用
为……提供了新的机遇
推动……高质量发展
助力……迈上新台阶
```

处理方式：

- 改成具体影响。
- 说清楚影响对象、范围、代价和限制。

### 5.3 宣传稿和公文腔

典型词：

```text
赋能、助力、打造、构建、闭环、生态、抓手、底座、标杆、路径、协同、落地
```

处理方式：

- 不是全部禁用，而是要求落到动作。
- “构建闭环”要改成“谁在什么时候做哪三件事，怎么知道完成”。

### 5.4 机械总分总

典型结构：

```text
首先……其次……最后……
一方面……另一方面……
总而言之……
综上所述……
```

处理方式：

- 如果是并列，就用自然列表。
- 如果是因果，就写出因果。
- 如果只是过渡，直接删。

### 5.5 模糊归因

典型句：

```text
有研究表明
业内人士认为
相关专家指出
不少用户反馈
实践证明
```

处理方式：

- 有来源就写来源。
- 没来源就改成作者判断，或删除。

### 5.6 假装客观的中性腔

典型表现：

- 全文没有“我/我们”的判断。
- 所有段落都像摘要。
- 只有优缺点罗列，没有取舍。
- 没有承认不知道、没做完、还不确定的地方。

处理方式：

- 在合适体裁中加入清楚的主语。
- 写出“我为什么这么判断”。
- 保留真实限制。

### 5.7 翻译腔

典型句：

```text
这不是关于……而是关于……
让我们深入探讨……
它是一个……的关键组成部分
这标志着……的重要一步
```

处理方式：

- 改成自然中文语序。
- 少用“关于”“标志着”“组成部分”。
- 能用短句就不用长套壳。

### 5.8 Markdown / Chatbot 残留

典型表现：

```text
当然可以！
以下是……
希望这能帮到你
如果你需要，我还可以……
✅ 🚀 💡
**核心优势：**
```

处理方式：

- 聊天残留全部删除。
- emoji 和粗体标题只在明确要求的社媒文案中保留。

## 6. 技术与产品方案

### 6.1 Skill 定位

建议名称：`zh-human-writing`

建议 description：

```yaml
description: Use when writing, rewriting, or reviewing Chinese text that should sound natural, specific, and human-written, especially when the user says AI味, 没人味, 润色, 改写, 口播稿, 文章, 项目汇报, 中文写作, or 去AI痕迹.
```

### 6.2 主要流程

1. 判断任务类型：
   - 从头写
   - 改写已有文本
   - 审稿打分
   - 按用户样本文风校准
2. 判断体裁：
   - 技术说明、项目汇报、口播、公众号、邮件、学术、产品文案。
3. 扫描中文 AI pattern：
   - 词汇层
   - 句式层
   - 段落层
   - 体裁错位
   - 事实/来源问题
4. 改写：
   - 删除空泛开头。
   - 用具体事实替代意义拔高。
   - 让段落长短变化。
   - 根据体裁决定是否加入第一人称。
   - 保留真实限制。
5. 二次审稿：
   - “这段哪里还像 AI 写的？”
   - “哪里太顺、太满、太像总结材料？”
   - “有没有看起来像经历但其实没证据的细节？”
6. 输出：
   - 最终稿
   - 主要改动
   - 如需，附 AI 味问题清单。

### 6.3 资源组织

`SKILL.md` 只保留流程、体裁选择、输出格式和高频规则。

详细内容放到 references：

- `patterns-zh.md`：中文 AI pattern 库，按类别列 before/after。
- `voice-calibration-zh.md`：如何从用户样本文字提取句长、语气、词汇、标点、主语习惯。
- `genre-guides-zh.md`：不同中文体裁怎么写。
- `examples-zh.md`：真实任务的完整改写样例。

`scripts/audit_text.py` 只做轻量静态提示，不做最终判断：

- 标记高频套话。
- 统计“首先/其次/最后”“重要意义”“赋能/助力”等词。
- 找连续段落长度过于一致。
- 找 Markdown/chatbot 残留。

## 7. 数据与模式库构建方法

### 7.1 第一阶段：人工归纳

来源：

- Wikipedia 英文/中文 AI 写作特征页。
- `blader/humanizer` 的 29 个模式。
- `pr-pm/prpm` 的 human-writing 清单。
- 中文学术写作去 AI 经验。
- 公开中文内容中常见的 AI 味样例。
- 用户自己的历史反馈，例如“太像画饼”“AI 味太重”“没人味”。

产出：

- 50-80 条中文 pattern。
- 每条包含：
  - 名称
  - 触发信号
  - 为什么像 AI
  - 误伤风险
  - before/after
  - 适用体裁

### 7.2 第二阶段：小样本验证

准备 40 个测试用例：

- 10 个技术说明
- 8 个项目汇报
- 8 个口播稿
- 6 个公众号/随笔
- 4 个邮件/通知
- 4 个学术段落

每个用例保存：

- 原始 AI 味文本
- 期望改写方向
- 禁止改动的信息
- 目标体裁
- 人工评价标准

### 7.3 第三阶段：压力测试

测试 skill 是否会犯这些错：

- 把中文写成英文翻译腔。
- 过度口语化，失去专业度。
- 为了“像人”编造经历或数据。
- 把所有公文词都删掉，导致组织汇报不合适。
- 把学术文本改得太随意。
- 只做同义词替换，不改结构。

## 8. 风险与边界

### 8.1 伦理边界

这个项目应该定位为“提高中文表达质量和保留作者声音”，不是“帮助绕过检测器”。

明确禁止方向：

- 代写学术作业后伪装真人。
- 编造个人经历、采访对象、数据来源。
- 以通过 AI 检测为唯一目标。

### 8.2 质量风险

- 中文体裁差异大，一套规则容易误伤。
- 过度“人味”会变成油腻、碎碎念或短视频腔。
- 用户样本不足时，voice calibration 容易过拟合。
- “AI 味”是动态变化的，模式库需要持续维护。

### 8.3 工程风险

- Codex、Claude Code、OpenCode 的 skill 目录不同，但 `SKILL.md` 本身可共用。
- `allowed-tools` 字段跨工具支持不完全，建议不要依赖它。
- 规则太长会占用上下文，应使用 progressive disclosure。

## 9. 执行计划

### Task 1：建立项目骨架

文件：

- 创建：`zh-human-writing/SKILL.md`
- 创建：`zh-human-writing/references/patterns-zh.md`
- 创建：`zh-human-writing/references/voice-calibration-zh.md`
- 创建：`zh-human-writing/references/genre-guides-zh.md`
- 创建：`zh-human-writing/references/examples-zh.md`
- 创建：`zh-human-writing/scripts/audit_text.py`
- 创建：`zh-human-writing/tests/eval_cases.md`

验收标准：

- `SKILL.md` frontmatter 合法。
- 目录名与 `name: zh-human-writing` 一致。
- `SKILL.md` 不超过 500 行。
- 所有 references 都能从 `SKILL.md` 一跳到达。

### Task 2：编写中文 pattern v0.1

文件：

- 修改：`zh-human-writing/references/patterns-zh.md`

内容：

- 至少 40 条中文 AI pattern。
- 每条包含：
  - 触发信号
  - 问题解释
  - 误伤提醒
  - before/after
  - 适用/不适用体裁

优先覆盖：

- 空泛时代背景
- 宏大意义拔高
- 宣传稿/公文腔
- 机械总分总
- 模糊归因
- 翻译腔
- chatbot 残留
- 假装有经历/数据

验收标准：

- 至少 40 条完整 pattern。
- 每类至少 3 条 before/after。
- 不把任何单个词设成绝对禁词。

### Task 3：编写体裁指南

文件：

- 修改：`zh-human-writing/references/genre-guides-zh.md`

内容：

- 技术说明
- 项目汇报
- 现场口播
- 公众号/随笔
- 邮件/通知
- 学术段落
- 产品文案

每个体裁写清：

- 应该像什么
- 不应该像什么
- 是否允许第一人称
- 信息密度要求
- 常见 AI 味
- 改写示例

验收标准：

- 每个体裁至少 1 个完整 before/after。
- 口播稿不写成书面总结。
- 项目汇报不写成宣传稿。
- 学术段落不写成口水话。

### Task 4：编写 voice calibration 指南

文件：

- 修改：`zh-human-writing/references/voice-calibration-zh.md`

内容：

- 从 2-3 段用户样本文字提取：
  - 句长分布
  - 段落开头习惯
  - 主语习惯
  - 标点习惯
  - 口头禅/禁用词
  - 情绪强度
  - 抽象词与具体词比例
- 写出“可迁移”和“不可模仿”的边界。

验收标准：

- 明确禁止模仿敏感身份、私密经历或未授权第三方文风。
- 强调只校准用户自己的风格样本。

### Task 5：编写 SKILL.md 主流程

文件：

- 修改：`zh-human-writing/SKILL.md`

内容：

- frontmatter：

```yaml
---
name: zh-human-writing
description: Use when writing, rewriting, or reviewing Chinese text that should sound natural, specific, and human-written, especially when the user says AI味, 没人味, 润色, 改写, 口播稿, 文章, 项目汇报, 中文写作, or 去AI痕迹.
license: MIT
compatibility: Codex, Claude Code, OpenCode, and other Agent Skills compatible tools
---
```

- 主流程：
  - 判断任务类型
  - 判断体裁
  - 是否有用户样本
  - 读取对应 reference
  - 生成/改写
  - 二次 AI 味审稿
  - 输出最终稿

验收标准：

- `SKILL.md` 本体精简，详细模式不重复堆在主文件里。
- 明确中文优先。
- 明确不得编造事实、数据、经历。
- 明确不是为了绕过检测器。

### Task 6：实现轻量审稿脚本

文件：

- 修改：`zh-human-writing/scripts/audit_text.py`

功能：

- 从 stdin 或文件读取中文文本。
- 输出命中的高频中文 AI 味信号。
- 只给“提示”，不做 AI 判定。

初版规则：

- `随着.*(快速|飞速|迅猛|蓬勃)发展`
- `具有.*重要意义`
- `发挥.*重要作用`
- `赋能|助力|打造|闭环|生态|抓手|底座`
- `首先|其次|最后`
- `综上所述|总而言之`
- `当然可以|以下是|希望.*帮到你`
- 连续多段字数过于接近

验收标准：

- 示例文本能输出命中项、位置和建议。
- 没有命中时输出“未发现高频规则命中，不代表没有 AI 味”。

### Task 7：建立评测集

文件：

- 修改：`zh-human-writing/tests/eval_cases.md`
- 修改：`zh-human-writing/references/examples-zh.md`

内容：

- 至少 20 个 v0.1 测试样例。
- 每个样例包含：
  - 输入文本
  - 目标体裁
  - 主要问题
  - 期望改写方向
  - 不允许改动的信息

验收标准：

- 覆盖至少 5 种体裁。
- 至少 5 个样例用于测试“不能过度口语化”。
- 至少 5 个样例用于测试“不能编造细节”。

### Task 8：Codex 本地安装与验证

文件：

- 安装到：`~/.codex/skills/zh-human-writing/`
- 可选安装到：`.agents/skills/zh-human-writing/`

命令：

```bash
mkdir -p ~/.codex/skills/zh-human-writing
cp -R zh-human-writing/* ~/.codex/skills/zh-human-writing/
```

验证：

- 重启 Codex。
- 用以下 prompt 测试：

```text
用 zh-human-writing 改写这段项目汇报，去掉 AI 味，但保留专业度：
随着大模型技术的快速发展，智能体系统在企业数字化转型中发挥着越来越重要的作用……
```

验收标准：

- Codex 能自动识别或按名称调用 skill。
- 输出不是简单同义词替换。
- 能说明改动原因。
- 不编造数据。

## 10. 里程碑

### M1：研究型原型

时间：1-2 天

产物：

- `SKILL.md`
- 40 条中文 pattern
- 6 类体裁指南
- 10 个 before/after 样例

### M2：可用版

时间：3-5 天

产物：

- 80 条中文 pattern
- 20+ 评测样例
- `audit_text.py`
- Codex 本地安装验证

### M3：稳定版

时间：1-2 周

产物：

- 用户样本文风校准
- 体裁分流稳定
- 中英文混排/技术文档规则
- 真实任务回归集
- README 和安装说明

## 11. 成功标准

这个项目成功，不是因为它“骗过检测器”，而是因为它让中文表达回到几个基本点：

- 有具体对象，不写万能背景。
- 有事实和取舍，不堆意义。
- 有人的判断，不假装全知。
- 有体裁意识，不把所有东西都写成总结材料。
- 有边界，不编造经历、数据和来源。
- 有节奏，读起来不像均匀生成的段落。

## 12. 推荐实施顺序

先做本地 Codex skill，不急着发布成公开仓库。

顺序：

1. 在当前工作区创建 `zh-human-writing/` 原型。
2. 把 40 条中文 pattern 和 6 类体裁指南写进去。
3. 用 10 个真实中文 AI 味样例手测。
4. 安装到 `~/.codex/skills/zh-human-writing/`。
5. 重启 Codex 后，用真实写作任务验证。
6. 根据失败案例补 pattern。
7. 稳定后再考虑发布 GitHub。

这样最稳：先让它对你的实际中文写作问题有效，再考虑泛化。
