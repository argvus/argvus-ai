---
title: 人工智能代理
description: 从 ARGVUS 桌面打开编程代理。
---
`argvus-ai` 是 **OpenCode**、**OpenAI Codex** 和 **Claude Code** 的可选桌面集成。它提供共享的 GTK 选择器、应用启动器条目以及任务栏实用程序组中的机器人图标。代理会在新的 ARGVUS 终端窗口中运行，并保留调用者的工作目录。

通过 **SUPER + A** 打开选择器，或者点击任务栏中麦克风和音频控制旁的 **nf-md-robot**。你也可以在应用启动器中选择单个代理。

首次选择 Claude Code 时，会通过 Anthropic 官方安装程序（`https://claude.ai/install.sh`）进行安装。安装程序以当前用户身份运行，并将原生可执行文件安装到 `~/.local/bin/claude`；安装软件包、检查状态或取消选择器都不会触发下载。 软件包不会配置账户、API 密钥或订阅；请按照所选代理的身份验证提示操作。

阅读 [Installation](/docs/argvus-ai/installation/) 和 [Usage and troubleshooting](/docs/argvus-ai/usage/)。

如果 ARGVUS Ferret 可用，它会在 AI 代理菜单中排在编程代理之前。

## 语言

这个 `ai` 所有18个国家都提供了目录 ARGVUS 界面语言并使用共享 `argvus i18n` 选择和英语退后。 所选界面语言为 `ARGVUS_LANGUAGE` 在用户中 `locale.conf`;系统区域地块仍然分开。 翻译作为数据安装而无需写入用户配置.

## 支持代理

此集成支持 Arch 软件包中的 OpenCode、Codex、Qwen Code 和 Gemini CLI；通过 Anthropic 官方安装程序安装 Claude Code；单独安装后使用 Antigravity；首次启动时通过官方安装程序安装 Hermes、Cursor CLI 和 Kimi；以及由本软件包所依赖的 `argvus-ferret` 软件包安装的 ARGVUS Ferret。 有关如何查看和卸载由 ARGVUS 管理的外部代理，请参阅[使用指南](usage/)。

Gemini CLI 由 Arch 依赖包 `gemini-cli` 提供，`gemini` 命令可用时会显示在选择器中。
