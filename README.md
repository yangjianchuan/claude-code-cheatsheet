# Claude Code Cheat Sheet

这是一个 Claude Code 中英双语速查表项目，用于快速查询 Claude Code 的安装、日常命令、配置、权限、安全、MCP、hooks、skills、subagents 和模型相关用法。

## 项目内容

- `claude-code-cheatsheet.md`：主速查表，采用 English / 简体中文双语格式。
- `.claude/skills/update-claude-code-cheatsheet/`：本项目专用的更新与校验 skill。

## 速查表覆盖范围

- 安装、登录、更新与诊断
- 常用启动命令、print/headless 模式与自动化参数
- 键盘快捷键、slash commands 与 skills
- subagents、MCP servers、Git worktrees
- hooks、settings、permissions 与安全策略
- Claude 模型别名、固定模型 ID、PDF/PNG 能力
- 官方来源列表与本次整理变更说明

## 使用方式

直接打开或搜索 `claude-code-cheatsheet.md`：

```bash
less claude-code-cheatsheet.md
```

也可以在编辑器中按章节标题快速跳转，例如：

- `Getting Started / 快速开始`
- `Everyday Essentials / 日常高频操作`
- `Configuration / 配置`
- `MCP Servers / MCP 服务器`
- `Hooks / Hooks 自动化`
- `Permissions and Security / 权限与安全`

## 维护方式

更新速查表时应遵守以下规则：

1. 先确认涉及的章节。
2. 对新增或修改的 Claude Code 行为，优先按官方文档校验。
3. 保持双语结构：英文说明在前，中文说明在后。
4. 命令、参数、文件路径、模型 ID、JSON key 和协议名保持英文，便于复制使用。
5. 只有在完成官方来源校验后，才更新文档顶部的校对日期。

运行结构校验：

```bash
python .claude/skills/update-claude-code-cheatsheet/scripts/check_cheatsheet.py claude-code-cheatsheet.md
```

## 当前状态

`claude-code-cheatsheet.md` 已按官方文档校对更新至 `2026-05-15`。