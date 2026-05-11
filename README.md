# 中文人味写作 Skill

这个项目用于开发面向中文用户的 Agent Skill，中文名为“中文人味写作”，内部目录 slug 保留为 `zh-human-writing`。它帮助 Codex、Claude Code、OpenCode 等代理在中文写作、改写、审稿时写得更具体、更自然、更符合体裁。仓库同时维护独立的 `translation-craft`，用于中英双向专业翻译、术语一致和回译检查。

它不做 AI 检测规避，也不鼓励编造经历、数据、采访对象、研究来源或用户反馈。这个 skill 的边界是提升表达质量和保留作者声音。

## 项目结构

```text
.
├── docs/
│   └── feasibility-and-execution-plan.md
├── references/
│   └── upstream/
│       ├── humanizer/
│       └── prpm-human-writing/
├── .codex/
│   └── skills/
│       ├── 中文人味写作 -> ../../zh-human-writing
│       └── translation-craft -> ../../translation-craft
├── translation-craft/
│   ├── SKILL.md
│   └── references/
└── zh-human-writing/
    ├── SKILL.md
    ├── references/
    ├── scripts/
    └── tests/
```

## 关键文件

- `docs/feasibility-and-execution-plan.md`：可行性报告和执行计划书。
- `docs/superpowers/plans/2026-04-24-zh-human-writing-v0-1.md`：当前 v0.1 实施计划，完成前需要持续同步 checkbox 状态。
- `references/upstream/humanizer/`：`blader/humanizer` 的关键参考快照。
- `references/upstream/prpm-human-writing/`：`pr-pm/prpm` 中 `human-writing` skill 的关键参考快照。
- `zh-human-writing/SKILL.md`：Agent Skill 入口，用户可见名称为“中文人味写作”，目录 slug 为 `zh-human-writing`。
- `zh-human-writing/references/`：中文模式库、体裁指南、文风校准方法、营销文案扫检、自然表达评分和完整样例。
- `translation-craft/`：中英双向专业翻译 skill，含学术、商务、技术、法律翻译检查表。
- `zh-human-writing/scripts/audit_text.py`：轻量审稿脚本，只提示高频信号，不判定文本来源。
- `zh-human-writing/scripts/content_contract.py`：内容契约检查脚本。
- `zh-human-writing/tests/eval_cases.md`：人工和 agent 回归用例。
- `.codex/skills/中文人味写作`：Codex App 项目级 skill 入口，指向 `zh-human-writing/` 源码目录。

## 开发验证

本仓库按 Python 项目处理，使用 `uv` 管理测试环境。

```bash
uv run pytest
uv run python zh-human-writing/scripts/content_contract.py
printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py
```

预期结果：

- `pytest` 全部通过。
- 内容契约显示 patterns、genres、examples、eval_cases 全部 PASS；skill metadata 测试会检查 `translation-craft` 和新增 references。
- 审稿脚本输出 `BG001` 和 `MAG001`。

## 开发态调试

日常开发时，直接用 Codex App 打开本仓库。仓库内已经提供项目级入口：

```text
.codex/skills/中文人味写作 -> ../../zh-human-writing
```

这个入口是符号链接，不是复制目录。修改 `zh-human-writing/SKILL.md` 或 `zh-human-writing/references/` 后，Codex App 读取到的就是当前仓库版本，不需要反复安装到本机全局技能目录。

在 App 中新开或刷新本项目会话后，可以直接用类似提示测试：

```text
使用 中文人味写作 改写这段项目汇报，去掉空泛宣传腔：
随着技术的快速发展，我们打造全流程闭环，助力业务效率迈上新台阶。
```

## 本地安装集成验证

只有在需要验证全局安装链路时，才安装到当前 Codex 技能目录：

```bash
scripts/install-local.sh
```

安装后重启 Codex，让技能目录重新被发现。

安装脚本使用 `SKILL_ROOT` 指定目标技能目录；未设置时默认写入 `$HOME/.agents/skills`。脚本会安装 `zh-human-writing` 和 `translation-craft` 两个 skill。

脚本使用镜像同步，会覆盖目标同名技能目录中不再存在于本仓库的旧文件。安装前如需保留旧版，请先备份目标目录。若目标同名 skill 是符号链接或非目录，脚本会拒绝安装，避免同步到意外位置。

## 手动 smoke prompt

重启 Codex 后，用这段测试：

```text
使用 中文人味写作 改写这段项目汇报，去掉空泛背景和宣传腔，但不要编造数据：
随着大模型技术的快速发展，智能体系统在企业数字化转型中发挥着越来越重要的作用。我们通过构建全流程闭环，助力业务效率迈上新台阶。
```

合格输出应当：

- 删除或改写万能背景。
- 把“闭环 / 助力 / 新台阶”落到具体动作或直接指出缺少事实。
- 不编造数据、团队、客户、时间或结果。
- 能按用户要求给最终稿，必要时说明主要改动。

## 维护原则

- `SKILL.md` 保持短入口，详细规则放在 `references/`。
- 新增模式或体裁时，同步补样例和评测用例。
- `audit_text.py` 只做静态提示，不输出“这是 AI 写的”这类结论。
- 行为、验证方式或安装方式变化后，同步更新 README 和计划文档。
