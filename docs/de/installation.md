---
title: Installation
description: Installiere argvus-ai und verstehe, wie jeder Agent bereitgestellt wird.
---
## Das Paket installieren

Unter Arch Linux mit den konfigurierten ARGVUS-Repositories, sobald `argvus-ai` dort veröffentlicht ist:

```sh
sudo pacman -S argvus-ai
```
Für einen unveröffentlichten lokalen Build führen Sie `make validate` und `make build` im Quellrepository `argvus-ai` aus und installieren dann das resultierende `.pkg.tar.zst` aus `build/dist/` mit `sudo pacman -U /path/to/package.pkg.tar.zst`. Pacman muss in der Lage sein, seine Abhängigkeiten aufzulösen, einschließlich des Master-Pakets `argvus`.

Das Paket benötigt `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` und `gemini-cli`.

## Desktop-Integration

Verwenden Sie die aktualisierten Pakete `argvus-hyprland` und `argvus-shell`. Hyprland lädt das optionale Lua-Modul, das von `argvus-ai` bereitgestellt wird. Der Pacman-Hook der Integration aktualisiert die Standard-Systemkonfiguration nach der Installation oder Entfernung. Eine benutzerdefinierte Root-Konfiguration oder deaktiviertes Autoreload kann ein explizites Neuladen erfordern. Bestehende persönliche Shortcut-Überschreibungen bleiben maßgeblich.

Der aktualisierte `argvus-appearance` Projektor bewahrt das Taskleistenmodul und berücksichtigt **Kontrollzentrum > Darstellung > Taskleiste > Symbole > Optionale Module > KI-Agenten**. Die Option ist standardmäßig aktiviert; klicken Sie auf **Übernehmen**, nachdem Sie sie geändert haben. Das Aktivieren installiert keine Agenten.

## Claude Code beim ersten Einsatz

Claude Code wird bei der ersten Auswahl über das offizielle Installationsskript von Anthropic (`https://claude.ai/install.sh`) installiert. Es läuft als aktueller Benutzer und legt die native ausführbare Datei unter `~/.local/bin/claude` ab. Bei der Paketinstallation, einer Statusprüfung oder beim Abbrechen des Auswahlmenüs wird nichts heruntergeladen.

## Entfernen

```sh
sudo pacman -R argvus-ai
```
Benutzereigene Agentendaten, Einstellungen und Zugangsdaten bleiben erhalten.

Das ARGVUS-AI-Paket installiert keine externen Agenten bei der Paketinstallation. Hermes, Cursor CLI und Kimi werden beim ersten Start installiert; Benutzerdaten bleiben außerhalb des Pakets. Anweisungen zum Entfernen stehen im Nutzungshandbuch.

Das Paket `gemini-cli` aus Arch Extra wird als Abhängigkeit von `argvus-ai` installiert; eine npm-Installation ist nicht nötig.
