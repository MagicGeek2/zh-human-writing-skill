# 中文人味写作 Skill

这个项目用于开发一个面向中文用户的 `zh-human-writing` Agent Skill。目标不是“绕过 AI 检测”，而是让 Codex、Claude Code、OpenCode 等代理在中文写作、改写、审稿时更具体、更自然、更像真人表达。

## 项目结构

```text
.
├── docs/
│   └── feasibility-and-execution-plan.md
├── references/
│   └── upstream/
│       ├── humanizer/
│       └── prpm-human-writing/
└── zh-human-writing/
    ├── SKILL.md
    ├── references/
    ├── scripts/
    └── tests/
```

## 关键文档

- `docs/feasibility-and-execution-plan.md`：可行性报告和执行计划书。
- `references/upstream/humanizer/`：`blader/humanizer` 的关键参考快照。
- `references/upstream/prpm-human-writing/`：`pr-pm/prpm` 中 `human-writing` skill 的关键参考快照。
- `zh-human-writing/`：后续正式开发的 Codex/Agent Skill 目录。

## 下一步

按报告中的执行计划推进：

1. 完成 `zh-human-writing/references/patterns-zh.md`。
2. 完成 `zh-human-writing/references/genre-guides-zh.md`。
3. 完成 `zh-human-writing/references/voice-calibration-zh.md`。
4. 补 `scripts/audit_text.py` 和测试样例。
5. 安装到 `~/.codex/skills/zh-human-writing/` 后做真实写作任务验证。

