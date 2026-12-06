---
title: 安装
description: 安装 argvus-ai 并了解每个代理是如何提供的。
---
## 安装软件包

在配置了 ARGVUS 仓库的 Arch Linux 上，一旦 argvus-ai 发布后：

```sh
sudo pacman -S argvus-ai
```
对于未发布的本地构建，在 `argvus-ai` 源代码仓库中运行 `make validate` 和 `make build`，然后使用 `argvus-ai` 从 build/dist/ 安装生成的 `.pkg.tar.zst`。Pacman 必须能够解析其依赖关系，包括主  `build/dist/` `sudo pacman -U /path/to/package.pkg.tar.zst` `argvus` 软件包。

此软件包需要 `argvus`、`argvus-ferret`、`bash`、`kitty`、`jq`、`curl`、`opencode`、`openai-codex`、`qwen-code` 和 `gemini-cli`。

## 桌面集成

使用更新的 `argvus-hyprland` 和 `argvus-shell` 软件包。Hyprland 加载 `argvus-ai` 提供的可选 Lua 模块。集成的 Pacman 钩子在安装或删除后刷新标准系统配置。自定义根配置或禁用自动重载可能需要显式重新加载。现有的个人快捷方式覆盖仍然具有优先权。

更新后的 `argvus-appearance` 投影仪保留了任务栏模块，并遵循 **控制中心 > 外观 > 任务栏 > 图标 > 可选模块 > AI 代理** 设置。该选项默认启用；更改后请点击 **应用**。启用此选项不会安装代理。

## Claude Code 首次使用

首次选择 Claude Code 时，会通过 Anthropic 官方安装程序（`https://claude.ai/install.sh`）进行安装。安装程序以当前用户身份运行，并将原生可执行文件安装到 `~/.local/bin/claude`；安装软件包、检查状态或取消选择器都不会触发下载。

## 删除

```sh
sudo pacman -R argvus-ai
```
用户拥有的代理数据、设置和凭据会保留。

ARGVUS AI 软件包在软件包安装时不会安装外部代理。 Hermes、Cursor CLI 和 Kimi 在首次启动时安装；他们的用户数据保留在包之外。有关删除说明，请参阅使用指南。

Arch Extra 的 `gemini-cli` 会作为 `argvus-ai` 依赖安装，无需单独使用 npm 安装。
