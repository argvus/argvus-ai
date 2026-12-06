---
title: AI Agents
description: Open programming agents from the ARGVUS desktop.
---

`argvus-ai` is an optional desktop integration for **OpenCode**, **OpenAI Codex** and **Claude Code**. It provides a shared GTK selector, application launcher entries and the robot icon in the taskbar utility group. Agents run in a new ARGVUS terminal window and retain the caller's working directory.

Open the selector with **SUPER + A** or click **nf-md-robot** in the taskbar, next to the microphone and audio controls. You can also select an individual agent in the applications launcher.

Claude Code installs on first selection through Anthropic’s official installer (`https://claude.ai/install.sh`). It runs as the current user and installs the native executable at `~/.local/bin/claude`; package installation, status checks, and cancelled menus do not download it. The package does not configure accounts, API keys or subscriptions; follow the selected agent’s authentication prompts.

Read [Installation](/docs/argvus-ai/installation/) and [Usage and troubleshooting](/docs/argvus-ai/usage/). When ARGVUS Ferret is available, it appears first in the AI agent menu, before coding agents.

## Languages

The `ai` catalog is provided in all 18 ARGVUS interface languages and uses the shared `argvus i18n` selection and English fallback. The selected interface language is stored as `ARGVUS_LANGUAGE` in the user's `locale.conf`; the system regional locale remains separate. Translations are installed as data without writing user configuration.

## Supported agents

The integration supports OpenCode, Codex, Qwen Code and Gemini CLI from Arch packages; Claude Code through Anthropic’s official installer; Antigravity when installed separately; Hermes, Cursor CLI and Kimi through their official first-run installers; and ARGVUS Ferret, installed by the `argvus-ferret` package that this package depends on. Use the [usage guide](usage/) to list and uninstall ARGVUS-managed external agents.

Gemini CLI is part of the Arch `gemini-cli` dependency and appears in the selector when `gemini` is available.
