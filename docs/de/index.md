---
title: KI-Agenten
description: Öffnen Sie Programmieragenten vom ARGVUS-Desktop.
---
`argvus-ai` ist eine optionale Desktop-Integration für **OpenCode**, **OpenAI Codex** und **Claude Code**. Sie bietet einen gemeinsamen GTK-Selektor, Einträge im Anwendungsstarter und das Roboter-Symbol in der Taskleisten-Dienstgruppe. Agenten werden in einem neuen ARGVUS-Terminalfenster ausgeführt und behalten das Arbeitsverzeichnis des Aufrufers bei.

Öffnen Sie den Selektor mit **SUPER + A** oder klicken Sie auf **nf-md-robot** in der Taskleiste, neben den Mikrofon- und Audiosteuerungen. Sie können auch einen einzelnen Agenten im Anwendungsstarter auswählen.

Claude Code wird bei der ersten Auswahl über das offizielle Installationsskript von Anthropic (`https://claude.ai/install.sh`) installiert. Es läuft als aktueller Benutzer und legt die native ausführbare Datei unter `~/.local/bin/claude` ab. Bei der Paketinstallation, einer Statusprüfung oder beim Abbrechen des Auswahlmenüs wird nichts heruntergeladen. Das Paket richtet keine Konten, API-Schlüssel oder Abonnements ein. Folgen Sie den Authentifizierungsaufforderungen des ausgewählten Agenten.

Lesen Sie [Installation](/docs/argvus-ai/installation/) und [Verwendung und Fehlerbehebung](/docs/argvus-ai/usage/).

Wenn ARGVUS Ferret verfügbar ist, steht es im KI-Agentenmenü vor den Programmieragenten.

## Sprachen

Die `ai` Der Katalog ist in allen 18 ARGVUS Schnittstellensprachen und verwendet die geteilten `argvus i18n` Auswahl und englischer Fallback. Die gewählte Schnittstellensprache wird gespeichert als `ARGVUS_LANGUAGE` im Benutzer `locale.conf`; das System regional locale bleibt getrennt. Übersetzungen werden als Daten installiert, ohne die Benutzerkonfiguration zu schreiben.

## Unterstützte Agenten

Die Integration unterstützt OpenCode, Codex, Qwen Code und Gemini CLI aus Arch-Paketen; Claude Code über das offizielle Installationsskript von Anthropic; Antigravity, wenn es separat installiert ist; Hermes, Cursor CLI und Kimi über ihre offiziellen Installationsprogramme beim ersten Start; sowie ARGVUS Ferret, das vom Paket `argvus-ferret` installiert wird, von dem dieses Paket abhängt. Wie Sie von ARGVUS verwaltete externe Agenten auflisten und deinstallieren, erfahren Sie im [Nutzungshandbuch](usage/).

Gemini CLI wird über die Arch-Abhängigkeit `gemini-cli` bereitgestellt und erscheint im Menü, sobald `gemini` verfügbar ist.
