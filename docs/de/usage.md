---
title: Verwendung und Fehlerbehebung
description: Agenten auswählen, das Taskleistensymbol steuern und fehlende Integrationen diagnostizieren.
---
## Einen Agenten öffnen

Drücken Sie **SUPER + A**, klicken Sie auf den Taskleistenroboter oder wählen Sie einen Agenteneintrag im Anwendungsstarter. Wenn verfügbar, steht ARGVUS Ferret vor den Programmieragenten. ARGVUS Ferret stammt aus dem Paket `argvus-ferret`, das den Desktop-Eintrag bereitstellt. Claude Code kann beim ersten Start über das offizielle Installationsskript von Anthropic installiert werden, sofern `curl` und `bash` verfügbar sind. **Esc** schließt die Auswahl, ohne einen Agenten zu starten oder herunterzuladen. Der Selektor zeigt verfügbare ausführbare Installationen von OpenCode und Codex an. Der Selektor zeigt verfügbare ausführbare Installationen von OpenCode und Codex an.

Das Terminal übernimmt das Arbeitsverzeichnis des Aufrufers; grafische Starts beginnen normalerweise im Heimatverzeichnis der Sitzung. Starten Sie einen Agenten von einem Projektterminal aus, wenn Sie ein bestimmtes Arbeitsverzeichnis benötigen.

Wird Ferret im GTK-Selektor ausgewählt, öffnet es sich wie die anderen Agenten im selben zentrierten, schwebenden Kitty-Fenster (1399 × 920). Die neun Agenten-Desktop-Einträge verwenden dieselben Markensymbole wie der Selektor.

## Sichtbarkeit in der Taskleiste

Öffnen Sie **Systemsteuerung > Darstellung > Taskleiste > Symbole > Optionale Module**, aktivieren Sie **KI-Agenten** und klicken Sie dann auf **Übernehmen**. Der Roboter gehört zu `group/right-2`; wenn seine Schublade eingeklappt ist, erweitern Sie die Dienstprogramme-Gruppe. Die Einstellung ist `/taskbar/icons/ai_agents_enabled`, standardmäßig auf true gesetzt, und überlebt eine Regeneration. Sie steuert nur das Symbol: Verknüpfungen und Desktop-Einträge bleiben verfügbar. Die Laufzeitverfügbarkeit kann ein aktiviertes Symbol trotzdem ausblenden.

## Diagnosebefehle

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```
`list` meldet nur installierte Agenten. `status` gibt Taskbar JSON aus, während `status --check` darüber berichtet, ob eine installierte oder installierbare Menüauswahl über seinen Exit-Status vorhanden ist. Nur das Auswählen/Starten von Claude kann dessen Installation starten; `run-claude` ist ein interner Terminal-Einstiegspunkt.

Wenn die Verknüpfung immer noch die alte Kombination verwendet, prüfen Sie die persönliche Überschreibung auf der Seite Tastenkombinationen im Kontrollzentrum; verpackte Standardwerte überschreiben diese nicht. Wenn der Roboter nach Anwendung der Erscheinungseinstellungen verschwindet, aktualisieren Sie `argvus-appearance` und erzeugen/übernehmen Sie die Taskleisten-Einstellungen erneut. Vermeiden Sie das direkte Bearbeiten generierter Taskbar/Lua-Dateien.

Falls die Claude-Installation fehlschlägt, prüfen Sie die Terminalfehlermeldung und die Netzwerkverbindung und wählen Sie Claude erneut aus. Das offizielle Installationsskript läuft als Ihr Benutzer und legt `claude` unter `~/.local/bin/claude` ab. Der Starter ergänzt dieses Verzeichnis für den gestarteten Prozess im PATH, ohne Shell-Startdateien zu ändern. OpenCode und Codex werden über den PATH der grafischen Sitzung gefunden; Shell-Aliase und interaktive Startskripte werden nicht verwendet.

Kehrt zu [AI Agents](/docs/argvus-ai/) zurück.

Agenten öffnen sich in einem zentrierten, schwebenden Kitty-Fenster mit dem Titel `ARGVUS AI Agent` und einem ARGVUS-Header und -Footer. Drücken Sie **Strg + E**, um das Agentenfenster zu schließen. Diese Tastenkombination ist vom Rahmen reserviert; Esc und Strg+C stehen dem Agenten weiterhin zur Verfügung.

Das dedizierte Kitty-Profil `ai-agents` versteckt Tabs und entfernt vererbte Shortcuts für Tabs, Splits und Vollbild. Die Zwischenablage-Shortcuts Strg+Shift+C und Strg+Shift+V bleiben verfügbar. Die erzeugte Konfiguration ist `kitty-tui/kitty-ai-agents.conf` im ARGVUS-Cache-Verzeichnis. Das Paket Hyprland-Modul verschiebt Fenster der Klasse `argvus-ai` und zentriert sie bei 1399 × 920.

## Agenten deinstallieren

`argvus-ai list` zeigt installierte Agenten. Führen Sie `argvus-ai uninstall` aus, wählen Sie eine von ARGVUS verwaltete Hermes-, Cursor-CLI- oder Kimi-Installation und bestätigen Sie die Entfernung. Alternativ können Sie `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor` oder `argvus-ai uninstall kimi` ausführen. Externe Installationen bleiben unangetastet. Eine ältere Cursor-CLI-Installation wird beim expliziten Cursor-Befehl erkannt, wenn `~/.local/bin/agent` auf `~/.local/share/cursor-agent/versions/` verweist. Hermes verwendet sein offizielles Deinstallationsprogramm. Cursor- und Kimi-Binärdateien werden entfernt; Benutzereinstellungen, Sitzungen und Anmeldedaten bleiben erhalten.

Mit `argvus-ai list` prüfen; mit `argvus-ai launch gemini` starten oder im Menü auswählen. Die Google-Anmeldung erfolgt in Gemini CLI.

Die GTK-Auswahl zeigt Agenten in einem Raster. Die Pfeiltasten navigieren, `/` sucht nach Name, Beschreibung oder Stichwort in der aktiven Sprache, `Enter` startet und `Esc` schließt die Auswahl.

Ein Klick auf das Symbol der Zwischenablage oder der KI-Agenten öffnet das jeweilige Fenster. Ein erneuter Klick auf dasselbe Symbol schließt es.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```

Der Terminal-Auswahldialog zeigt ein Suchfeld, die Liste der Agenten mit einer Anzahl sowie das Detailfenster mit der Beschreibung des ausgewählten Agenten und der Schaltfläche **Laufen**. Mit den Pfeiltasten wird die Auswahl bewegt, Eingaben filtern die Liste, und `Enter` startet den ausgewählten Agenten. Eingefügter Text landet im Suchfeld. Mit der Maus wählt ein Klick auf einen Agenten ihn aus, ein Klick auf **Laufen** startet ihn, und das Mausrad scrollt die Liste. Bei `argvus-ai uninstall --tui` fragt `Enter` nach einer Bestätigung und `Esc` bricht sie ab.
