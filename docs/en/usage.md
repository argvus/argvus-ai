---
title: Usage and troubleshooting
description: Select agents, control the taskbar icon and diagnose missing integrations.
---

## Open an agent

Press **SUPER + A**, click the taskbar robot or choose an agent’s application entry. The selector lists ARGVUS Ferret first when available, followed by coding agents. ARGVUS Ferret comes from the `argvus-ferret` package, which owns its desktop entry. It lists executable OpenCode and Codex installations. Claude Code is offered for first-use installation through Anthropic’s official installer when `curl` and `bash` are available; **Esc** cancels without launching or downloading anything.

The terminal inherits the caller's working directory; graphical launches usually start from the session's home directory. Start an agent from a project terminal when you need a particular working directory.

Selecting Ferret in the GTK selector opens it in the same centered floating Kitty frame as the other agents (1399 × 920). The nine agent desktop entries use the same brand icons shown in the selector.

## Taskbar visibility

Open **Control Center > Appearance > Taskbar > Icons > Optional modules**, toggle **AI Agents**, then **Apply**. The robot belongs to `group/right-2`; if its drawer is collapsed, expand the utilities group. The preference is `/taskbar/icons/ai_agents_enabled`, defaults to true, and survives regeneration. It controls only the icon: shortcuts and desktop entries remain available. Runtime availability can still hide an enabled icon.

## Diagnostic commands

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
argvus-ai uninstall
```

`list` reports installed agents only. `status` emits Taskbar JSON, while `status --check` reports whether there is an installed or installable menu choice through its exit status. Only selecting/launching Claude can start its installation; `run-claude` is an internal terminal entry point.

`argvus-ai uninstall` offers only Hermes, Cursor CLI and Kimi installations recorded when installed by ARGVUS. Confirm the removal in the selector. An explicit `argvus-ai uninstall cursor` also recognizes a legacy Cursor CLI install only when `~/.local/bin/agent` resolves inside Cursor's `~/.local/share/cursor-agent/versions/` directory. Other unregistered installations are left untouched. Hermes uses its official uninstaller; Cursor CLI and Kimi binaries are removed while their user configuration and sessions are preserved.

If the shortcut still uses the old combination, inspect its personal override in Control Center's keyboard shortcuts page; packaged defaults do not overwrite it. If the robot disappears after applying appearance settings, update `argvus-appearance` and regenerate/apply the taskbar settings. Avoid editing generated Taskbar/Lua files directly.

If Claude installation fails, check the terminal error and network access, then select Claude again. The official installer runs as your user and places `claude` at `~/.local/bin/claude`; the launcher adds that directory to the launched process PATH without editing shell startup files. OpenCode and Codex are discovered through the graphical session PATH, without shell aliases or interactive startup scripts.

Return to [AI Agents](/docs/argvus-ai/).

Agents open in a centered floating Kitty window titled `ARGVUS AI Agent`, with an ARGVUS header and footer. Press **Ctrl + E** to close the agent window. This shortcut is reserved by the frame; Esc and Ctrl+C remain available to the agent.

The dedicated Kitty profile `ai-agents` hides tabs and clears inherited shortcuts for tabs, splits and fullscreen. Clipboard shortcuts Ctrl+Shift+C and Ctrl+Shift+V remain available. Its generated configuration is `kitty-tui/kitty-ai-agents.conf` under the ARGVUS cache directory. The package Hyprland module floats and centers windows with class `argvus-ai` at 1399 × 920.

Google Antigravity CLI (`agy`) must be installed separately using the [official instructions](https://antigravity.google/docs/getting-started?tab=cli). It is detected in the graphical PATH or `~/.local/bin/agy`. Launch it with `argvus-ai launch agy`.

Qwen Code is provided by the `qwen-code` Arch package. Select it from the menu or run `argvus-ai launch qwen`.

Hermes, Cursor CLI and Kimi Code install using their official installers on first launch as the current user. Select them in the menu or run `argvus-ai launch hermes`, `argvus-ai launch cursor` or `argvus-ai launch kimi`. Authentication and updates are managed by each agent.

Kimi installations in `~/.kimi-code/bin/kimi` are detected without changing the graphical PATH. If installation fails, check the terminal output.

## Uninstalling agents

`argvus-ai list` shows installed agents. Run `argvus-ai uninstall` to select an ARGVUS-managed Hermes, Cursor CLI, or Kimi installation, then confirm removal. You can also run `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor`, or `argvus-ai uninstall kimi`. Installations made outside ARGVUS are left untouched, except a legacy Cursor CLI install is recognized by the explicit Cursor command when `~/.local/bin/agent` resolves inside `~/.local/share/cursor-agent/versions/`. Hermes uses its official uninstaller. Cursor and Kimi binaries are removed while user settings, sessions, and credentials are preserved.

Check with `argvus-ai list`; launch with `argvus-ai launch gemini` or select Gemini CLI from the menu. Authenticate with Google in Gemini CLI.

The GTK selector shows agents in a grid. Use the arrow keys to move, `/` to search by localized name, description or keyword, `Enter` to launch and `Esc` to close.

Click Clipboard or AI Agents in the taskbar to open its panel. Click the same icon again to close it.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```

The terminal selector shows a search field, the list of agents with a counter, and a Details panel with the description of the selected agent and a **Run** button. The arrow keys move the selection, typed text filters the list, and `Enter` runs the selected agent. Pasted text goes into the search. With the mouse, click an agent to select it, click **Run** to start it, and scroll the wheel over the list. In `argvus-ai uninstall --tui`, `Enter` asks for confirmation and `Esc` cancels it.
