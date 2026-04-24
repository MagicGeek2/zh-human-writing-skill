# 中文人味写作 Skill

这个项目用于开发面向中文用户的 `zh-human-writing` Agent Skill。它帮助 Codex、Claude Code、OpenCode 等代理在中文写作、改写、审稿时写得更具体、更自然、更符合体裁。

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
- `zh-human-writing/SKILL.md`：Agent Skill 入口，只放触发条件、边界、流程和输出格式。
- `zh-human-writing/references/`：中文模式库、体裁指南、文风校准方法和完整样例。
- `zh-human-writing/scripts/audit_text.py`：轻量审稿脚本，只提示高频信号，不判定文本来源。
- `zh-human-writing/scripts/content_contract.py`：内容契约检查脚本。
- `zh-human-writing/tests/eval_cases.md`：人工和 agent 回归用例。
- `scripts/dev-skill.sh`：开发态调试入口，直接读取仓库源码版本，不安装到本机 Codex 技能目录。

## 开发验证

本仓库按 Python 项目处理，使用 `uv` 管理测试环境。

```bash
uv run pytest
uv run python zh-human-writing/scripts/content_contract.py
printf '随着技术的快速发展，这一方案具有重要意义。' | uv run python zh-human-writing/scripts/audit_text.py
```

预期结果：

- `pytest` 全部通过。
- 内容契约显示 patterns、genres、examples、eval_cases 全部 PASS。
- 审稿脚本输出 `BG001` 和 `MAG001`。

## 开发态调试

日常开发优先使用仓库内的开发态入口。它会把当前 `SKILL.md` 和 `references/` 组装成一次性提示交给 Codex，不会复制、覆盖或安装到本机技能目录。

```bash
scripts/dev-skill.sh --prompt '使用 zh-human-writing 改写这段项目汇报：随着技术的快速发展，我们打造全流程闭环。'
```

也可以从 stdin 传入任务：

```bash
printf '审稿：我们通过赋能业务，助力效率迈上新台阶。' | scripts/dev-skill.sh
```

调试提示组装结果时，不调用 Codex：

```bash
scripts/dev-skill.sh --print-prompt --prompt '改写：打造智能化闭环。'
```

这条链路适合检查 skill 规则、参考文件和输出风格。它不验证 Codex 的技能发现机制。

## 本地安装集成验证

只有在需要验证 Codex 是否能发现并加载这个 skill 时，才安装到当前 Codex 技能目录：


```bash
scripts/install-local.sh
```

安装后重启 Codex，让技能目录重新被发现。

安装脚本使用 `CODEX_HOME`，未设置时默认写入 `$HOME/.codex/skills/zh-human-writing`。

脚本使用镜像同步，会覆盖目标 `zh-human-writing` 技能目录中不再存在于本仓库的旧文件。

## 手动 smoke prompt

重启 Codex 后，用这段测试：

```text
使用 zh-human-writing 改写这段项目汇报，去掉空泛背景和宣传腔，但不要编造数据：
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
