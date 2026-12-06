---
title: Installation
description: Install argvus-ai and understand how each agent is provided.
---

## Install the package

On Arch Linux with the ARGVUS repositories configured, once `argvus-ai` is published there:

```sh
sudo pacman -S argvus-ai
```

For an unpublished local build, run `make validate` and `make build` in the `argvus-ai` source repository, then install the resulting `.pkg.tar.zst` from `build/dist/` with `sudo pacman -U /path/to/package.pkg.tar.zst`. Pacman must be able to resolve its dependencies, including the master `argvus` package.

The package requires `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` and `gemini-cli`.

## Desktop integration

Use the updated `argvus-hyprland` and `argvus-shell` packages. Hyprland loads the optional Lua module supplied by `argvus-ai`. The integration's Pacman hook refreshes the standard system configuration after installation or removal. A custom root configuration or disabled autoreload may require an explicit reload. Existing personal shortcut overrides remain authoritative.

The updated `argvus-appearance` projector preserves the taskbar module and respects **Control Center > Appearance > Taskbar > Icons > Optional modules > AI Agents**. The option is enabled by default; click **Apply** after changing it. Enabling it does not install agents.

## Claude Code on first use

Claude Code installs on first selection through Anthropic’s official installer (`https://claude.ai/install.sh`). It runs as the current user and installs the native executable at `~/.local/bin/claude`; package installation, status checks, and cancelled menus do not download it.

## Remove

```sh
sudo pacman -R argvus-ai
```

The package-owned Lua module and desktop entries are removed, and the taskbar module hides when its helper is absent. The standard Hyprland configuration autoreloads to remove the bind. User-owned agent settings and credentials are retained. Pacman does not automatically remove agent dependencies with this command.

The `qwen-code` dependency provides the `qwen` executable.

Hermes, Cursor CLI and Kimi Code install using their official installers on first launch as the current user. Select them in the menu or run `argvus-ai launch hermes`, `argvus-ai launch cursor` or `argvus-ai launch kimi`. Authentication and updates are managed by each agent.

The ARGVUS AI package does not install external agents at package-install time. Hermes, Cursor CLI and Kimi install on first launch; their user data remains outside the package. See the usage guide for removal instructions.

Arch Extra’s `gemini-cli` package is installed as an `argvus-ai` dependency; no separate npm setup is needed.
