# Claude Code Cheat Sheet / Claude Code 速查表

> Source page / 来源页面: https://awesomeclaude.ai/code-cheatsheet
> Updated against official docs / 已按官方文档校对更新: 2026-05-15

---

## Overview / 文档说明

This document is a practical bilingual cheat sheet for Claude Code. It combines the original cheat sheet content, the PDF summary, and current official documentation.

本文是 Claude Code 的中英双语实用速查表，整合了原始 cheat sheet、PDF 内容，以及当前官方文档信息。

### Reading guide / 阅读建议

- **Commands stay in English** for copy-paste use.
  **命令保持英文**，便于直接复制执行。
- Each section is organized as **What it is / Common commands / Notes**.
  每一节按 **是什么 / 常用命令 / 说明** 组织。
- When official docs changed older behavior, this file keeps the **newer recommended usage**.
  如果官方文档已更新旧用法，本文件以 **当前推荐写法** 为准。
- Some commands depend on platform, plan, version, authentication method, or enabled plugins.
  部分命令取决于平台、套餐、版本、登录方式或已启用插件。

---

# 1. Getting Started / 快速开始

## 1.1 Install / 安装

### Native install (recommended) / 原生安装（推荐）

```bash
# macOS / Linux / WSL
curl -fsSL https://claude.ai/install.sh | bash
```

```powershell
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
```

```bat
:: Windows CMD
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

### Package manager installs / 包管理器安装

```bash
# Homebrew stable channel
brew install --cask claude-code

# Homebrew latest channel
brew install --cask claude-code@latest

# npm
npm install -g @anthropic-ai/claude-code@latest
```

```powershell
# WinGet
winget install Anthropic.ClaudeCode
```

- Native installs auto-update in the background.
  原生安装会后台自动更新。
- Homebrew and WinGet installs do not auto-update by default.
  Homebrew 和 WinGet 默认不会自动更新。
- To let Claude Code run Homebrew or WinGet upgrades itself, set `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1`.
  如需让 Claude Code 自动触发 Homebrew 或 WinGet 升级，可设置 `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1`。
- Native Windows supports PowerShell fallback, but **Git for Windows is recommended** so Claude Code can use the Bash tool.
  原生 Windows 可回退使用 PowerShell，但仍推荐安装 **Git for Windows**，便于 Claude Code 使用 Bash 工具。
- WSL installs do not require Git for Windows.
  WSL 安装不需要 Git for Windows。

## 1.2 Start Claude Code / 启动 Claude Code

```bash
cd your-project && claude
```

- Start Claude Code in your project directory.
  在项目目录中启动 Claude Code。

## 1.3 Log in / 登录

```bash
claude auth login
claude auth login --console
claude auth status --text
claude auth logout
```

```bash
# Inside an interactive Claude Code session
/login
/logout
```

- Use `claude auth login` for normal CLI login.
  使用 `claude auth login` 进行常规 CLI 登录。
- Use `claude auth login --console` when signing in for API usage billing through Anthropic Console.
  通过 Anthropic Console 的 API 用量计费登录时，使用 `claude auth login --console`。
- Claude Code requires a Pro, Max, Team, Enterprise, Console, or supported third-party API provider setup.
  Claude Code 需要 Pro、Max、Team、Enterprise、Console，或受支持的第三方 API 提供商配置。

## 1.4 Update and diagnose / 更新与诊断

```bash
claude update
claude install stable
claude install latest
claude --version
claude doctor
```

```bash
# npm install
npm install -g @anthropic-ai/claude-code@latest

# Homebrew
brew upgrade claude-code
brew upgrade claude-code@latest
```

```powershell
# WinGet
winget upgrade Anthropic.ClaudeCode
```

- `claude update` updates native installs and follows the configured update channel.
  `claude update` 用于更新原生安装，并遵循已配置的更新通道。
- `claude install [version|stable|latest]` installs or reinstalls the native binary.
  `claude install [version|stable|latest]` 用于安装或重装原生二进制文件。
- Use `claude doctor` for installation and configuration checks.
  使用 `claude doctor` 检查安装和配置问题。

---

# 2. Everyday Essentials / 日常高频操作

## 2.1 Useful startup commands / 常用启动命令

```bash
claude
claude "explain this project"
claude -p "explain this function"
claude --print "explain this function"
claude -c
claude -c -p "check for type errors"
claude -r "<session>" "continue this task"
claude --model opus
claude --add-dir ../shared ../tools
claude --permission-mode plan
claude --bg "investigate the flaky test"
claude agents
```

### Meaning / 含义

- `claude` — start an interactive session.
  启动交互式会话。
- `claude "query"` — start an interactive session with an initial prompt.
  带初始问题启动交互式会话。
- `claude -p` / `claude --print` — run a one-off programmatic query, then exit.
  以程序化 print 模式执行单次查询后退出。
- `claude -c` / `claude --continue` — continue the most recent conversation for this directory.
  继续当前目录最近一次会话。
- `claude -r` / `claude --resume` — resume a previous conversation by picker, name, or ID.
  按选择器、名称或 ID 恢复之前的会话。
- `--add-dir` — grant access to additional working directories.
  授权访问额外工作目录。
- `--permission-mode` — choose a startup permission mode such as `default`, `plan`, `auto`, or `bypassPermissions`.
  指定启动时的权限模式，例如 `default`、`plan`、`auto` 或 `bypassPermissions`。
- `--bg` — start the session as a background agent.
  以后台 agent 方式启动会话。

## 2.2 Quick model and theme setup / 快速设置模型与主题

```bash
claude --model opus
claude config set model opus
claude config set -g theme dark
```

```bash
# Inside an interactive session
/model sonnet
/effort high
/fast on
/theme
```

- Prefer model aliases like `opus`, `sonnet`, `haiku`, `best`, and `opusplan` for daily use.
  日常使用优先选择 `opus`、`sonnet`、`haiku`、`best`、`opusplan` 等模型别名。
- Use full model IDs only when you need a pinned model version.
  只有在需要固定模型版本时才使用完整模型 ID。
- Fast mode makes Opus respond faster; it does not switch to a smaller model.
  Fast mode 会让 Opus 输出更快，并不会切换到更小的模型。

---

# 3. Keyboard Shortcuts / 键盘快捷键

Keyboard shortcuts can vary by terminal and platform.

快捷键会因终端和平台而有所不同。

- `/` at the start — open commands and skills.
  行首输入 `/` 打开命令和技能。
- `!` at the start — shell mode.
  行首输入 `!` 进入 shell 模式。
- `@` — mention files or folders.
  引用文件或文件夹。
- `\ + Enter` / `Shift + Enter` / `Ctrl + J` — multiline input.
  多行输入。
- `Esc` — interrupt Claude.
  中断当前输出。
- `Esc + Esc` — rewind or summarize from a checkpoint.
  从检查点回溯或总结。
- `Ctrl + C` — cancel current input or generation.
  取消当前输入或生成。
- `Ctrl + D` — exit Claude Code.
  退出 Claude Code。
- `Ctrl + O` — toggle transcript viewer.
  打开或关闭 transcript viewer。
- `Ctrl + R` — reverse search command history.
  反向搜索命令历史。
- `Ctrl + T` — toggle task list.
  显示或隐藏任务列表。
- `Ctrl + B` — background running tasks.
  将正在运行的任务转入后台。
- `Ctrl + V` / `Cmd + V` / `Alt + V` — paste image from clipboard, depending on platform.
  从剪贴板粘贴图片，具体按键取决于平台。
- `Shift + Tab` / `Alt + M` — cycle permission modes.
  切换权限模式。
- `Option + P` / `Alt + P` — switch model.
  切换模型。
- `Option + T` / `Alt + T` — toggle extended thinking.
  开关 extended thinking。
- `Option + O` / `Alt + O` — toggle fast mode.
  开关 fast mode。
- `Cmd + Esc` / `Ctrl + Esc` — quick launch in IDEs.
  在 IDE 中快速唤起。
- `Cmd + Option + K` / `Alt + Ctrl + K` — insert file references in IDEs.
  在 IDE 中插入文件引用。

---

# 4. Configuration / 配置

## 4.1 Settings priority / 设置优先级

When the same setting appears in multiple scopes, Claude Code applies the following priority:

同一个设置在多个作用域中出现时，Claude Code 按以下优先级生效：

1. Managed settings / policies
   托管设置 / 企业策略
2. Command line arguments
   命令行参数
3. `.claude/settings.local.json`
   当前项目仅自己可见的本地设置
4. `.claude/settings.json`
   项目共享设置
5. `~/.claude/settings.json`
   用户级设置

- Permission rules merge across scopes instead of using simple scalar override semantics.
  权限规则会跨作用域合并，而不是像普通标量设置那样简单覆盖。

## 4.2 Important file locations / 重要文件位置

- `~/.claude/settings.json` — user settings.
  用户级设置。
- `.claude/settings.json` — project settings shared with the team.
  团队共享项目设置。
- `.claude/settings.local.json` — personal project-local settings, usually gitignored.
  当前项目个人本地设置，通常被 git 忽略。
- `~/.claude.json` — OAuth session, user/local-scope MCP data, project state, trust, and caches.
  OAuth 会话、用户/本地作用域 MCP 数据、项目状态、信任信息和缓存。
- `.mcp.json` — project-scoped MCP servers.
  项目级 MCP 服务器配置。
- `CLAUDE.md` / `.claude/CLAUDE.md` — project instructions.
  项目指令。
- `CLAUDE.local.md` — local project instructions.
  本地项目指令。
- `.claude/skills/` — project skills.
  项目技能目录。
- `~/.claude/skills/` — personal skills.
  个人技能目录。
- `.claude/agents/` — project subagents.
  项目子代理目录。
- `~/.claude/agents/` — personal subagents.
  个人子代理目录。
- `.claude/commands/` — legacy custom commands that still work like skills.
  仍可用的旧式自定义命令目录，现在行为接近 skills。

## 4.3 Config commands / 配置命令

```bash
claude config list
claude config get <key>
claude config set <key> <value>
claude config set -g <key> <value>
claude config add <key> <value>
claude config remove <key> <value>
```

### Meaning / 含义

- `list` — show current settings.
  查看当前设置。
- `get` — read one setting.
  读取某个设置。
- `set` — overwrite a setting value.
  覆盖设置值。
- `set -g` — write to global user settings.
  写入全局用户级设置。
- `add` — append to an array-style setting.
  向数组型设置追加值。
- `remove` — remove a value from an array-style setting.
  从数组型设置中删除值。

---

# 5. Checkpointing, Undo, and Rewind / 检查点、撤销与回溯

Claude Code tracks Claude's file edits and conversation state so you can rewind, restore, or summarize earlier points.

Claude Code 会跟踪 Claude 的文件编辑和对话状态，便于你回溯、恢复或总结之前的节点。

## Command / 命令

```bash
/rewind
```

Or press `Esc + Esc`.

也可以按 `Esc + Esc`。

## Rewind actions / 回溯动作

- Restore code and conversation.
  同时恢复代码和对话。
- Restore conversation only.
  仅恢复对话。
- Restore code only.
  仅恢复代码。
- Summarize from here.
  从此处开始总结后续对话。
- Summarize up to here.
  总结到此处之前的对话。
- Never mind.
  取消操作。

## Limits / 限制

- Checkpoints are created automatically before Claude's file-editing tool changes.
  Claude 的文件编辑工具修改前会自动创建检查点。
- Checkpoints persist across resumed sessions and are cleaned up with sessions after about 30 days by default.
  检查点会随可恢复会话保留，默认约 30 天后随会话清理。
- Bash-made file changes are not tracked.
  Bash 直接造成的文件改动不会被跟踪。
- External manual edits are not fully tracked.
  外部手工修改不会被完整跟踪。
- Checkpoints complement Git; they do not replace Git.
  检查点是 Git 的补充，不是替代品。

---

# 6. Slash Commands and Skills / Slash 命令与技能

## 6.1 Built-in commands and bundled skills / 内置命令与内置技能

Commands control Claude Code from inside a session. The `/` menu shows built-in commands, bundled skills, user skills, plugin commands, and MCP prompts available to your environment.

命令用于在会话内控制 Claude Code。`/` 菜单会显示当前环境可用的内置命令、内置技能、用户技能、插件命令和 MCP prompts。

### Common commands / 常见命令

- `/add-dir <path>` — add a working directory.
  添加工作目录。
- `/agents` — manage subagents.
  管理子代理。
- `/background [prompt]` / `/bg` — detach the session to run in the background.
  将当前会话转为后台运行。
- `/branch [name]` / `/fork` — branch the current conversation.
  分支当前对话。
- `/btw <question>` — ask a side question without bloating history.
  提出旁路问题，避免膨胀主历史。
- `/clear [name]` — start a new conversation and keep the old one resumable.
  开启新会话，并保留旧会话供恢复。
- `/compact [instructions]` — summarize context.
  压缩总结上下文。
- `/config` / `/settings` — open settings.
  打开设置。
- `/context [all]` — inspect context usage.
  查看上下文使用情况。
- `/copy [N]` — copy a response or code block.
  复制回复或代码块。
- `/debug [description]` — bundled skill for debug logging and troubleshooting.
  用于调试日志和故障排查的内置技能。
- `/desktop` / `/app` — continue in the desktop app on supported platforms.
  在支持的平台上转到桌面应用继续。
- `/diff` — view current and per-turn diffs.
  查看当前 diff 和逐轮 diff。
- `/doctor` — diagnose installation and settings.
  诊断安装和设置。
- `/effort [low|medium|high|xhigh|max|auto]` — adjust reasoning effort.
  调整推理强度。
- `/exit` / `/quit` — exit or detach from a background session.
  退出，或从后台会话分离。
- `/export [filename]` — export the conversation.
  导出对话。
- `/fast [on|off]` — toggle fast mode.
  开关 fast mode。
- `/feedback [report]` / `/bug` — send feedback.
  发送反馈。
- `/goal [condition|clear]` — keep working until a condition is met.
  持续工作直到满足目标条件。
- `/help` — show help.
  显示帮助。
- `/hooks` — view hook configuration.
  查看 hook 配置。
- `/ide` — manage IDE integrations.
  管理 IDE 集成。
- `/init` — create project `CLAUDE.md` guidance.
  创建项目 `CLAUDE.md` 指南。
- `/keybindings` — configure keybindings.
  配置快捷键。
- `/login` / `/logout` — sign in or out.
  登录或退出登录。
- `/loop [interval] [prompt]` — bundled skill for repeated prompts.
  用于重复执行 prompt 的内置技能。
- `/mcp` — manage MCP connections and OAuth.
  管理 MCP 连接和 OAuth。
- `/memory` — manage memory files.
  管理记忆文件。
- `/model [model]` — select or change the model.
  选择或切换模型。
- `/permissions` — manage allow, ask, and deny rules.
  管理 allow、ask、deny 权限规则。
- `/plan [description]` — enter plan mode.
  进入计划模式。
- `/plugin` — manage plugins.
  管理插件。
- `/review [PR]` — review a pull request locally.
  在本地会话中审查 PR。
- `/rewind` — rewind or summarize from a checkpoint.
  从检查点回溯或总结。
- `/sandbox` — toggle sandbox mode where supported.
  在支持的平台上开关 sandbox。
- `/schedule [description]` — create or manage cloud routines.
  创建或管理云端 routines。
- `/security-review` — review pending changes for security issues.
  对待提交变更做安全审查。
- `/simplify [focus]` — bundled skill for changed-code cleanup.
  用于清理已改代码质量问题的内置技能。
- `/skills` — list and manage skills.
  列出并管理技能。
- `/status` — open the status settings tab.
  打开状态设置页。
- `/statusline` — configure the status line.
  配置状态栏。
- `/tasks` — manage background tasks.
  管理后台任务。
- `/teleport` — pull a web session into the terminal.
  将 Web 会话拉回终端。
- `/theme` — change theme.
  切换主题。
- `/ultrareview [PR]` — run deeper cloud review.
  执行更深入的云端审查。
- `/usage` — show costs, limits, and activity stats.
  查看成本、限额和活动统计。
- `/voice [hold|tap|off]` — toggle voice dictation.
  开关语音输入。

## 6.2 Important command notes / 重要说明

- Type `/` to see commands, skills, plugin commands, and MCP prompts available in your current environment.
  输入 `/` 可查看当前环境可用的命令、技能、插件命令和 MCP prompts。
- Commands must appear at the start of the message.
  命令必须出现在消息开头。
- MCP prompts appear as commands like `/mcp__<server>__<prompt>`.
  MCP prompt 会以 `/mcp__<server>__<prompt>` 形式出现。
- `/pr-comments` was removed in v2.1.91; ask Claude directly to view PR comments instead.
  `/pr-comments` 已在 v2.1.91 移除；现在直接让 Claude 查看 PR 评论即可。
- `/vim` was removed in v2.1.92; use `/config` -> Editor mode instead.
  `/vim` 已在 v2.1.92 移除；请改用 `/config` -> Editor mode。
- Web and cloud sessions may not expose every local terminal command.
  Web 和云端会话不一定暴露所有本地终端命令。

## 6.3 Skills are the modern custom command model / Skills 是当前推荐的自定义命令方式

Claude Code now treats skills as the modern form of custom commands.

Claude Code 现在将 skills 视为自定义命令的现代形式。

### Skill locations / Skill 存放位置

- `.claude/skills/<skill-name>/SKILL.md` — project skill.
  项目技能。
- `~/.claude/skills/<skill-name>/SKILL.md` — personal skill.
  个人技能。
- Plugin skills use a namespace like `/plugin-name:skill-name`.
  插件技能使用类似 `/plugin-name:skill-name` 的命名空间。
- Existing `.claude/commands/*.md` files still work, but skills are preferred and take precedence when names collide.
  旧的 `.claude/commands/*.md` 仍然可用，但更推荐 skills；同名时 skill 优先。

### Common frontmatter / 常用 frontmatter

```md
---
name: my-skill
description: What this skill does and when to use it.
argument-hint: [filename]
disable-model-invocation: true
allowed-tools: Read Grep
model: inherit
effort: high
---
```

### Skill argument patterns / Skill 参数写法

- `$ARGUMENTS` — all arguments.
  所有参数。
- `$ARGUMENTS[0]`, `$ARGUMENTS[1]` — indexed arguments.
  下标形式参数。
- `$0`, `$1`, `$2` — shorthand indexed arguments.
  简写下标参数。
- `$name` — named positional argument declared in frontmatter.
  frontmatter 中声明的命名位置参数。
- `${CLAUDE_SESSION_ID}` — current session ID.
  当前会话 ID。
- `${CLAUDE_EFFORT}` — current effort level.
  当前推理强度。
- `${CLAUDE_SKILL_DIR}` — current skill directory.
  当前 skill 目录。
- `` !`command` `` — dynamic context injection from a shell command.
  通过 shell 命令动态注入上下文。
- `@filename` — file reference.
  文件引用。

### Examples / 示例

```md
Analyze this code for performance issues and suggest optimizations.
```

```md
Fix issue #$ARGUMENTS following our coding standards.
```

---

# 7. Headless Mode / 无头模式

Use print mode for automation, scripting, CI, and SDK-style programmatic workflows.

使用 print 模式可以做自动化、脚本、CI 和 SDK 风格的程序化工作流。

## Common commands / 常用命令

```bash
claude -p "query"
claude --print "query"
claude -p --output-format json "query"
claude -p --output-format stream-json "query"
claude -p --input-format stream-json --output-format stream-json
claude -c -p "query"
claude --resume <id> -p "query"
echo "query" | claude -p
claude --verbose -p "query"
claude --max-turns 3 -p "query"
claude -p --json-schema '{"type":"object","properties":{"summary":{"type":"string"}}}' "summarize"
```

## Useful automation flags / 常用自动化参数

- `--append-system-prompt` / `--append-system-prompt-file` — append custom system instructions.
  追加自定义系统指令。
- `--allowedTools` / `--disallowedTools` — configure tools for the session.
  配置当前会话工具权限。
- `--permission-mode` — choose startup permission behavior.
  指定启动权限行为。
- `--permission-prompt-tool` — delegate permission prompts to an MCP tool.
  将权限确认交给 MCP 工具处理。
- `--mcp-config` — load MCP servers from JSON files or strings.
  从 JSON 文件或字符串加载 MCP 服务器。
- `--fallback-model` — set a print-mode fallback model.
  设置 print 模式备用模型。
- `--max-budget-usd` — stop after a cost budget.
  达到预算上限后停止。
- `--exclude-dynamic-system-prompt-sections` — improve prompt-cache reuse for scripted, multi-user workloads.
  为脚本化、多用户工作负载提升 prompt cache 复用率。
- `--bare` — skip auto-discovery of hooks, skills, plugins, MCP, auto-memory, and `CLAUDE.md` for faster scripted calls.
  跳过 hooks、skills、plugins、MCP、auto-memory 和 `CLAUDE.md` 自动发现，让脚本调用更快。

## Example: security review / 示例：安全审查

```bash
gh pr diff 123 | claude -p \
  --append-system-prompt "You are a security engineer" \
  --output-format json \
  --allowedTools "Read,Grep" > audit.json
```

## Example: multi-turn session / 示例：多轮会话

```bash
session_id=$(claude -p "Start review" --output-format json | jq -r '.session_id')
claude --resume "$session_id" -p "Check compliance"
claude --resume "$session_id" -p "Generate summary"
```

---

# 8. Skills and Subagents / Skills 与子代理

## 8.1 Skills / Skills

Skills extend Claude Code with reusable instructions, optional supporting files, scripts, references, and assets.

Skills 可以通过可复用指令以及可选的附加文件、脚本、参考资料和素材扩展 Claude Code。

### Setup / 创建

```bash
mkdir -p .claude/skills/skill-name
mkdir -p ~/.claude/skills/skill-name
```

Create `SKILL.md` inside the skill directory.

在 skill 目录中创建 `SKILL.md`。

### Skills vs slash commands / Skills 与 slash 命令的区别

- Slash commands are user-triggered entry points.
  Slash 命令是用户主动触发的入口。
- Skills can be invoked directly with `/skill-name` or automatically when their description matches the task.
  Skills 可以通过 `/skill-name` 直接调用，也可以在描述匹配任务时自动触发。
- Skills can include supporting files and richer frontmatter.
  Skills 可以带附加文件和更丰富的 frontmatter。
- A top-level `.claude/skills/` directory added during a running session may require restart before it is watched, but edits under watched skill directories are detected live.
  运行中新增顶层 `.claude/skills/` 目录可能需要重启后才会被监听，但已监听目录下的 skill 修改会实时生效。

## 8.2 Subagents / 子代理

Subagents keep a separate context and are useful for focused tasks, large searches, parallel research, and controlled tool access.

子代理拥有独立上下文，适合聚焦任务、大量搜索、并行研究和受控工具访问。

### Locations and entry points / 位置与入口

- `.claude/agents/` — project subagents.
  项目子代理。
- `~/.claude/agents/` — personal subagents.
  个人子代理。
- `/agents` — interactive subagent manager.
  交互式子代理管理器。
- `claude --agents '<json>'` — define subagents dynamically for a session.
  通过 JSON 为当前会话动态定义子代理。

### Built-in subagents / 内置子代理

- `Explore` — fast read-only codebase search and exploration.
  快速只读代码库搜索和探索。
- `Plan` — read-only research used during plan mode.
  计划模式中的只读研究子代理。
- `general-purpose` — complex multi-step research and action.
  复杂多步骤研究与执行。
- `claude-code-guide` — Claude Code, Agent SDK, and Claude API guidance.
  Claude Code、Agent SDK 和 Claude API 指南。
- `statusline-setup` — status line setup.
  状态栏配置。

### Example frontmatter / frontmatter 示例

```md
---
name: code-reviewer
description: Expert code review specialist.
tools: Read, Grep, Glob, Bash
model: inherit
permissionMode: plan
skills: [api-conventions]
---
```

- Subagents can scope tools, permissions, MCP servers, hooks, model, and preloaded skills.
  子代理可以限定工具、权限、MCP 服务器、hooks、模型和预加载 skills。
- Use subagents when the side task would flood the main conversation with logs or search results.
  当旁路任务会让主对话充满日志或搜索结果时，优先使用子代理。

---

# 9. MCP Servers / MCP 服务器

MCP lets Claude Code connect to external tools, data sources, APIs, databases, prompts, resources, and event channels.

MCP 允许 Claude Code 连接外部工具、数据源、API、数据库、prompts、resources 和事件通道。

## 9.1 Recommended command patterns / 推荐命令写法

```bash
# Remote HTTP server (recommended)
claude mcp add --transport http <name> <url>

# Remote SSE server (deprecated when HTTP is available)
claude mcp add --transport sse <name> <url>

# Local stdio server
claude mcp add --transport stdio [options] <name> -- <command> [args...]

# Manage servers
claude mcp list
claude mcp get <name>
claude mcp remove <name>

# Inside Claude Code
/mcp
```

## 9.2 MCP notes / MCP 说明

- **HTTP** is the recommended transport for remote servers.
  远程服务器优先推荐 **HTTP**。
- In JSON config, `streamable-http` is accepted as an alias for `http`.
  在 JSON 配置中，`streamable-http` 可作为 `http` 的别名。
- **SSE** is deprecated when HTTP is available.
  如果有 HTTP，**SSE** 已不再推荐。
- Put all Claude MCP options **before** the server name.
  Claude MCP 的所有参数要放在服务器名称前面。
- Use `--` before the stdio command.
  stdio 命令前要加 `--`。
- Use `--scope local|project|user` to choose where config is stored.
  用 `--scope local|project|user` 指定配置存放作用域。
- Claude Code sets `CLAUDE_PROJECT_DIR` for stdio MCP server processes.
  Claude Code 会为 stdio MCP 服务器进程设置 `CLAUDE_PROJECT_DIR`。

### Scope meaning / 作用域说明

- `local` — only for you in the current project; stored in `~/.claude.json`.
  仅你自己在当前项目可用；存储在 `~/.claude.json`。
- `project` — shared in `.mcp.json`.
  共享到 `.mcp.json`。
- `user` — available across all projects; stored in `~/.claude.json`.
  用户级，全局可用；存储在 `~/.claude.json`。

### Old names changed / 旧名称变更

- old `project` -> now `local`
- old `global` -> now `user`

## 9.3 Useful options / 常用参数

- `--env KEY=value` — pass environment variables.
  传递环境变量。
- `--header "Header: value"` — send auth or custom headers.
  发送认证或自定义请求头。
- `/mcp` — also helps with OAuth-based MCP authentication.
  也可用于 OAuth 类型 MCP 的鉴权。
- `MCP_TIMEOUT` — configure MCP server startup timeout.
  配置 MCP 服务器启动超时。
- `MAX_MCP_OUTPUT_TOKENS` — raise MCP tool output limit for large responses.
  提高大型响应的 MCP 工具输出上限。
- `--channels` — opt into MCP channel notifications at startup.
  启动时订阅 MCP channel 通知。

## 9.4 Windows note / Windows 说明

On native Windows (not WSL), local stdio MCP servers using `npx` should be wrapped with `cmd /c`.

在原生 Windows（非 WSL）中，如果本地 stdio MCP 服务器使用 `npx`，通常需要用 `cmd /c` 包裹。

```bash
claude mcp add --transport stdio my-server -- cmd /c npx -y @some/package
```

## 9.5 Example servers / 示例服务器

```bash
claude mcp add --transport stdio playwright -- cmd /c npx -y @playwright/mcp@latest
claude mcp add --transport http context7 https://mcp.context7.com/mcp
```

- `playwright` — browser automation.
  浏览器自动化。
- `context7` — documentation access.
  文档查询。

---

# 10. Git Worktrees / Git Worktree

Git worktrees help you run parallel work without constantly stashing and switching branches.

Git worktree 可以让你并行开展工作，而不用反复 stash 和切换分支。

## Essential commands / 核心命令

```bash
git worktree add <path> <branch>
git worktree add <path> -b <branch> <start-point>
git worktree list
git worktree remove <path>
git worktree prune
git worktree move <worktree> <new-path>
```

## Good use cases / 适用场景

- parallel feature branches.
  并行开发多个分支。
- hotfix while feature work continues.
  功能开发期间并行修热修复。
- isolated refactor experiments.
  隔离重构实验。
- model comparison.
  比较不同模型效果。
- review cleanup before merge.
  合并前清理审查。
- `/batch` or background agents that need isolated implementation units.
  `/batch` 或需要隔离实现单元的后台 agents。

---

# 11. Hooks / Hooks 自动化

Hooks let Claude Code run command-based, HTTP, MCP-tool, prompt-based, or agent-based handlers around lifecycle events.

Hooks 允许 Claude Code 在生命周期事件前后执行 command、HTTP、MCP tool、prompt 或 agent 类型处理器。

## 11.1 Security note / 安全提醒

- Review hook code carefully.
  仔细审查 hook 代码。
- Be especially careful with hooks that fetch untrusted content or perform network actions.
  对会拉取不可信内容或执行网络操作的 hook 要特别谨慎。
- Prefer allowlists for HTTP hook URLs in managed or project settings when hooks can call the network.
  如果 hook 会访问网络，优先在托管或项目设置中配置 HTTP hook URL allowlist。

## 11.2 Hook events / Hook 事件

- `SessionStart`
- `Setup`
- `InstructionsLoaded`
- `UserPromptSubmit`
- `UserPromptExpansion`
- `PreToolUse`
- `PermissionRequest`
- `PermissionDenied`
- `PostToolUse`
- `PostToolUseFailure`
- `PostToolBatch`
- `Notification`
- `SubagentStart`
- `SubagentStop`
- `TaskCreated`
- `TaskCompleted`
- `Stop`
- `StopFailure`
- `TeammateIdle`
- `ConfigChange`
- `CwdChanged`
- `FileChanged`
- `WorktreeCreate`
- `WorktreeRemove`
- `PreCompact`
- `PostCompact`
- `Elicitation`
- `ElicitationResult`
- `SessionEnd`

## 11.3 Hook config locations / Hook 配置位置

- `~/.claude/settings.json`
- `.claude/settings.json`
- `.claude/settings.local.json`
- managed policy settings
- plugin hook config
- skill / subagent frontmatter

## 11.4 Hook management / Hook 管理

```bash
/hooks
claude --debug
claude --debug "api,hooks"
```

## 11.5 Hook handler types / Hook 处理器类型

- `command`
- `http`
- MCP tool hook
- `prompt`
- `agent`

## 11.6 Exit code rules / 退出码规则

For command hooks:

对于 command 类型 hooks：

- `0` — success; stdout JSON can be processed.
  成功；stdout 中的 JSON 可被处理。
- `2` — blocking error only for supported events.
  只在支持拦截的事件中表示阻断错误。
- other codes — non-blocking error.
  其他退出码表示非阻断错误。
- Exit code `2` does not block `PostToolUse`, `SessionStart`, or `SessionEnd`.
  退出码 `2` 不会阻断 `PostToolUse`、`SessionStart` 或 `SessionEnd`。

## 11.7 Important modern note / 当前版本的重要说明

`PreToolUse` and other decision-capable hooks should prefer hook-specific JSON output, such as `hookSpecificOutput`, `permissionDecision`, and `permissionDecisionReason`.

`PreToolUse` 以及其他支持决策控制的 hooks 应优先使用 hook-specific JSON 输出，例如 `hookSpecificOutput`、`permissionDecision` 和 `permissionDecisionReason`。

Older top-level `decision` fields may be stale for modern configs.

旧的顶层 `decision` 字段对当前配置来说可能已过时。

## 11.8 Extra note / 额外说明

`disableAllHooks: true` can disable hooks, but managed hooks may still need managed settings to disable them.

`disableAllHooks: true` 可以禁用 hooks，但企业托管 hooks 仍可能需要通过托管设置来关闭。

---

# 12. Permissions and Security / 权限与安全

## 12.1 Permission system / 权限系统

Claude Code permission rules are enforced by the CLI, not by the model.

Claude Code 的权限规则由 CLI 强制执行，而不是由模型自行执行。

- Read-only tools usually do not require approval.
  只读工具通常不需要确认。
- Bash commands usually require approval unless allowed.
  Bash 命令通常需要确认，除非已放行。
- File edits can be accepted automatically depending on mode and rules.
  文件编辑是否自动接受取决于模式和规则。

## 12.2 Rule order / 规则顺序

Rules are evaluated in this order:

规则按以下顺序评估：

1. `deny`
2. `ask`
3. `allow`

The first matching rule wins, so `deny` takes precedence.

第一个匹配规则生效，因此 `deny` 优先级最高。

## 12.3 Common permission modes / 常见权限模式

- `default` — standard prompts.
  标准确认行为。
- `acceptEdits` — automatically accepts edits and common filesystem commands in allowed directories.
  自动接受允许目录内的编辑和常见文件系统命令。
- `plan` — read-only exploration and planning.
  只读探索和规划。
- `auto` — research-preview auto-approval with safety checks.
  带安全检查的研究预览自动批准模式。
- `dontAsk` — auto-deny tools unless pre-approved.
  未预先批准的工具自动拒绝。
- `bypassPermissions` — skip most permission prompts; use only in isolated environments.
  跳过大多数权限确认；仅应在隔离环境使用。

## 12.4 Permission rule syntax / 权限规则写法

- `Bash` — match all Bash commands.
  匹配所有 Bash 命令。
- `Bash(npm run test *)` — match a Bash command pattern.
  匹配 Bash 命令模式。
- `Read(./.env)` — match a specific read path.
  匹配特定读取路径。
- `WebFetch(domain:example.com)` — match a fetch domain.
  匹配 WebFetch 域名。
- `Agent(code-reviewer)` — match a named subagent.
  匹配指定子代理。

## 12.5 MCP wildcard note / MCP 通配符说明

- `mcp__github__*` does **not** work.
  `mcp__github__*` **不能用**。
- Allow all server tools with `mcp__github`.
  允许整个 server 可用 `mcp__github`。
- Allow one tool with `mcp__github__get_issue`.
  只允许一个工具可用 `mcp__github__get_issue`。

## 12.6 Working directories / 工作目录

- `--add-dir` and `permissions.additionalDirectories` grant file access to extra directories.
  `--add-dir` 和 `permissions.additionalDirectories` 可授权访问额外目录。
- Additional directories grant file access; most `.claude/` configuration is not discovered from them, except skills under added directories.
  额外目录主要授予文件访问权；其中大多数 `.claude/` 配置不会被发现，但额外目录中的 skills 是例外。

## 12.7 Basic permission strategy / 基础权限策略

- Allow common development commands.
  放行常见开发命令。
- Ask for risky ones.
  对风险命令要求确认。
- Deny secrets and destructive operations.
  拒绝 secrets 和破坏性操作。

## 12.8 Strict permission strategy / 严格权限策略

- Ask for most shell and write actions.
  对大多数 shell / 写入操作进行确认。
- Deny `.env`, keys, certs, and risky network tools.
  拒绝 `.env`、密钥、证书和高风险网络工具。

---

# 13. AI Models / AI 模型

## 13.1 Recommended aliases / 推荐别名

- `default` — clear model override and use the recommended model for the account/provider.
  清除模型覆盖，使用当前账号/提供商推荐模型。
- `best` — most capable available model, currently equivalent to `opus`.
  当前最强可用模型，目前等同于 `opus`。
- `opus` — latest Opus model for complex reasoning.
  最新 Opus 模型，适合复杂推理。
- `sonnet` — latest Sonnet model for daily coding.
  最新 Sonnet 模型，适合日常编码。
- `haiku` — fast and efficient model for simple tasks.
  快速高效模型，适合简单任务。
- `sonnet[1m]` / `opus[1m]` — one-million-token context aliases for long sessions.
  用于长会话的一百万 token 上下文别名。
- `opusplan` — uses Opus in plan mode, then Sonnet during execution.
  在计划模式使用 Opus，执行阶段切换到 Sonnet。

## 13.2 Current model mapping / 当前模型映射

- On Anthropic API and Claude Platform on AWS, `opus` resolves to **Opus 4.7** and `sonnet` resolves to **Sonnet 4.6**.
  在 Anthropic API 和 Claude Platform on AWS 上，`opus` 解析为 **Opus 4.7**，`sonnet` 解析为 **Sonnet 4.6**。
- On Bedrock, Vertex, and Foundry, aliases may lag behind; select full model names or override environment variables when you need newer pinned models.
  在 Bedrock、Vertex 和 Foundry 上，别名可能滞后；需要更新的固定模型时，请选择完整模型名或覆盖环境变量。
- Opus 4.7 requires Claude Code v2.1.111 or later.
  Opus 4.7 需要 Claude Code v2.1.111 或更高版本。

## 13.3 Pinned model IDs / 固定模型 ID

- **Opus 4.7**: `claude-opus-4-7` — most capable.
  最强能力模型。
- **Sonnet 4.6**: `claude-sonnet-4-6` — balanced default for many coding tasks.
  适合多数编码任务的平衡默认选择。
- **Haiku 4.5**: `claude-haiku-4-5-20251001` — fastest and most lightweight.
  最快、最轻量。

## 13.4 Effort levels / 推理强度

- Opus 4.7 supports `low`, `medium`, `high`, `xhigh`, and `max`.
  Opus 4.7 支持 `low`、`medium`、`high`、`xhigh` 和 `max`。
- Opus 4.6 and Sonnet 4.6 support `low`, `medium`, `high`, and `max`.
  Opus 4.6 和 Sonnet 4.6 支持 `low`、`medium`、`high` 和 `max`。
- `max` is the deepest reasoning mode and is usually session-only.
  `max` 是最深推理模式，通常仅作用于当前会话。

---

# 14. PDF and PNG / PDF 与 PNG

Claude Code and the Claude platform can work with images and PDFs depending on the active interface, model, and tool path.

Claude Code 与 Claude 平台可根据当前界面、模型和工具路径处理图片与 PDF。

- In interactive Claude Code, paste images from the clipboard with `Ctrl + V`, `Cmd + V`, or `Alt + V` depending on platform.
  在 Claude Code 交互模式中，可按平台使用 `Ctrl + V`、`Cmd + V` 或 `Alt + V` 从剪贴板粘贴图片。
- Claude platform model capability metadata includes `image_input` and `pdf_input` capabilities.
  Claude 平台模型能力元数据包含 `image_input` 和 `pdf_input` 能力。
- Claude can analyze PDF text, images, charts, and tables where PDF input is supported.
  在支持 PDF 输入的场景中，Claude 可以分析 PDF 中的文本、图片、图表和表格。
- This cheat sheet can still be exported separately as printable PNG or PDF when needed.
  如有需要，本速查表仍可另行导出为可打印 PNG 或 PDF。

---

# 15. Official Sources / 官方来源

The following official documentation sources were used to verify and modernize this file.

以下官方文档用于校验并更新本文件内容。

1. [Claude Code Advanced Setup](https://code.claude.com/docs/en/installation)
2. [Claude Code CLI Reference](https://code.claude.com/docs/en/cli-reference)
3. [Claude Code Commands](https://code.claude.com/docs/en/commands)
4. [Claude Code Interactive Mode](https://code.claude.com/docs/en/interactive-mode)
5. [Claude Code Checkpointing](https://code.claude.com/docs/en/checkpointing)
6. [Extend Claude with Skills](https://code.claude.com/docs/en/slash-commands)
7. [Claude Code Subagents](https://code.claude.com/docs/en/sub-agents)
8. [Claude Code MCP](https://code.claude.com/docs/en/mcp)
9. [Claude Code Hooks Reference](https://code.claude.com/docs/en/hooks)
10. [Claude Code Settings](https://code.claude.com/docs/en/settings)
11. [Claude Code Permissions](https://code.claude.com/docs/en/permissions)
12. [Claude Code Model Configuration](https://code.claude.com/docs/en/model-config)
13. [Claude Code Status Line](https://code.claude.com/docs/en/statusline)
14. [Claude Code IDE Integrations](https://code.claude.com/docs/en/ide-integrations)
15. [Anthropic PDF Support](https://platform.claude.com/docs/en/build-with-claude/pdf-support)
16. [Anthropic Models Overview](https://platform.claude.com/docs/en/about-claude/models/overview)
17. [Anthropic Model IDs and Versioning](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)

---

# 16. Change Notes / 本次整理说明

This version includes:

本版本包含：

- updated install, update, login, and diagnostic commands.
  更新安装、更新、登录与诊断命令。
- refreshed startup flags, print-mode automation, and background-agent examples.
  刷新启动参数、print 模式自动化和后台 agent 示例。
- updated keyboard shortcuts from the current interactive-mode reference.
  按当前 interactive mode 文档更新快捷键。
- refreshed command list and removed stale `/pr-comments` and `/vim` guidance.
  刷新命令列表，并移除过时的 `/pr-comments` 与 `/vim` 用法。
- updated skills, subagents, MCP, hooks, settings, and permission notes.
  更新 skills、subagents、MCP、hooks、settings 和权限说明。
- updated model aliases and pinned model IDs for Opus 4.7, Sonnet 4.6, and Haiku 4.5.
  更新 Opus 4.7、Sonnet 4.6 和 Haiku 4.5 的模型别名与固定模型 ID。
- added current notes for status line, PDF/image capability, and IDE-related shortcuts.
  补充当前 status line、PDF/image 能力和 IDE 相关快捷键说明。
- preserved bilingual Chinese-English formatting for fast lookup.
  保持中英双语格式，便于快速查找。
