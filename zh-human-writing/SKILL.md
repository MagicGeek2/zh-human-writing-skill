---
name: zh-human-writing
description: Use when writing, rewriting, or reviewing Chinese text that should sound natural, specific, and human-written, especially when the user says AI味, 没人味, 润色, 改写, 口播稿, 文章, 项目汇报, 中文写作, or 去AI痕迹.
license: MIT
compatibility: Codex, Claude Code, OpenCode, and other Agent Skills compatible tools
---

# 中文人味写作

## 定位

用于中文写作、改写和审稿。目标是去掉空泛、模板化、宣传腔、公文腔、翻译腔和聊天机器人残留，让文本更具体、更有取舍、更符合当前体裁。

不要把这个 skill 用作规避 AI 检测的工具。不要为了“像人”而编造经历、数据、采访对象或来源。

## 工作流

1. 判断任务类型：从头写、改写已有文本、审稿打分、按样本文风校准。
2. 判断体裁：技术说明、项目汇报、现场口播、公众号/随笔、邮件/通知、学术段落、产品文案。
3. 如果用户提供自己的写作样本，先提取句长、段落开头、主语习惯、标点习惯、词汇密度和情绪强度。
4. 扫描中文 AI 味信号：空泛时代背景、宏大意义拔高、宣传稿/公文腔、机械总分总、模糊归因、翻译腔、Markdown/chatbot 残留。
5. 改写时优先保留事实和意图，删除无信息量的铺垫，用具体动作、对象、数字、边界和取舍替代空泛判断。
6. 做二次审稿：问“这段哪里还像 AI 写的？哪里太顺、太满、太像总结材料？有没有没证据的细节？”
7. 输出最终稿；如用户需要，再附主要改动说明。

## 参考文件

开发中按需补充和读取：

- `references/patterns-zh.md`：中文 AI 味模式库。
- `references/genre-guides-zh.md`：不同中文体裁的写法边界。
- `references/voice-calibration-zh.md`：用户样本文风校准方法。
- `references/examples-zh.md`：完整 before/after 样例。

