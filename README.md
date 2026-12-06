# ARGVUS AI

ARGVUS Ferret appears first in the AI agent menu when available. OpenCode, Codex and Qwen Code are Pacman dependencies. Claude Code installs on first selection through Anthropic’s official installer (`https://claude.ai/install.sh`), run as the current user. It installs the native executable at `~/.local/bin/claude`; the launcher adds that directory to the launched process PATH. No agent installation runs during package installation, as root or at login.

`argvus-ai list` reports installed agents only; `status` reports whether the menu has an installed or installable agent. Queries and cancelled menus never download. Installation errors are displayed and may be retried by opening Claude again. No shell startup files or personal PATH configuration are modified; the augmented PATH belongs to the running Claude process and its children.

SUPER + A and the taskbar icon call argvus-ai menu; desktop entries call argvus-ai launch AGENT. Claude resolves from `~/.local/bin/claude`, while the launched agent retains the caller working directory. make validate and make build produce build/dist artifacts. AI-assisted implementation requiring human review before upstream submission.

The package owns the Lua binding module usr/share/argvus/ai/hyprland.lua. Update argvus-hyprland too: its optional loader and Pacman hook activate/remove SUPER + A using native config autoreload. User overrides for app.ai remain authoritative. The Control Center catalog and ARGVUS Keybindings use the same shortcut.

Documentation: [English](docs/en/index.md) · [Português brasileiro](docs/pt-br/index.md).

Agents run in a centered floating Kitty window titled `ARGVUS AI Agent`, with an ARGVUS frame and a localized **Ctrl + E** close hint. Closing the frame terminates its child agent.

The GTK selector shows agents in a grid. Use the arrow keys to move, `/` to search by localized name, description or keyword, `Enter` to launch and `Esc` to close. The nine agent desktop entries use the same brand icons shown in the GTK selector.

Open the themed terminal selector with `argvus ai-agents --tui`. Use `argvus-ai uninstall --tui` to choose a managed agent and confirm its removal.

The dedicated `ai-agents` Kitty profile hides tabs and disables inherited tab, split and fullscreen shortcuts. It keeps clipboard shortcuts and writes its own runtime configuration under the ARGVUS cache.

Google Antigravity CLI (`agy`) is installed separately using the [official instructions](https://antigravity.google/docs/getting-started?tab=cli). The selector detects it in PATH or `~/.local/bin/agy`.

Hermes, Cursor CLI and Kimi Code install using their official installers on first launch as the current user. Select them in the menu or run `argvus-ai launch hermes`, `argvus-ai launch cursor` or `argvus-ai launch kimi`. Authentication and updates are managed by each agent.

Gemini CLI is included through Arch's `gemini-cli` package dependency. Use `argvus-ai list` to check availability and `argvus-ai launch gemini` to start it; Google authentication is handled by Gemini CLI.

## ARGVUS Ferret

This package depends on `argvus-ferret`, so installing it installs [ARGVUS Ferret](docs/en/prompt.md). The `argvus-ferret` package provides the application, its desktop entry and its runtime dependencies (`llama-cpp`, `ollama`, `bubblewrap`); this package adds Ferret to the AI menu and launcher. Use `argvus-ai launch ferret` or `argvus ferret`. Removing this package preserves user history, configurations and models. When selected from the GTK selector, Ferret opens in the same centered 1399 × 920 Kitty frame as the other agents.
