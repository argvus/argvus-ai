---
title: Agents IA
description: Ouvrir les agents de programmation depuis le bureau ARGVUS.
---
`argvus-ai` est une intégration de bureau optionnelle pour **OpenCode**, **OpenAI Codex** et **Claude Code**. Elle fournit un sélecteur GTK partagé, des entrées de lancement d'application et l'icône du robot dans le groupe d'utilitaires de la barre des tâches. Les agents s'exécutent dans une nouvelle fenêtre de terminal ARGVUS et conservent le répertoire de travail de l'appelant.

Ouvrez le sélecteur avec **SUPER + A** ou cliquez sur **nf-md-robot** dans la barre des tâches, à côté du microphone et des contrôles audio. Vous pouvez également sélectionner un agent individuel dans le lanceur d'applications.

Claude Code s’installe lors de sa première sélection à l’aide de l’installateur officiel d’Anthropic (`https://claude.ai/install.sh`). Celui-ci s’exécute avec le compte utilisateur courant et installe l’exécutable natif dans `~/.local/bin/claude` ; l’installation du paquet, la consultation de l’état ou l’annulation du sélecteur ne déclenche aucun téléchargement. Le paquet ne configure ni comptes, ni clés API, ni abonnements ; suivez les demandes d’authentification de l’agent choisi.

Lisez [Installation](/docs/argvus-ai/installation/) et [Utilisation et dépannage](/docs/argvus-ai/usage/).

Lorsqu’ARGVUS Ferret est disponible, il apparaît en premier dans le menu des agents IA, avant les agents de programmation.

## Langues

Les `ai` catalogue est fourni dans les 18 ARGVUS langages d'interface et utilise le partage `argvus i18n` sélection et repli en anglais. La langue d'interface sélectionnée est stockée comme `ARGVUS_LANGUAGE` dans l'utilisateur `locale.conf`; le système régional local reste séparé. Les traductions sont installées sous forme de données sans configuration utilisateur écrite.

## Agents disponibles

L’intégration prend en charge OpenCode, Codex, Qwen Code et Gemini CLI via les paquets Arch ; Claude Code via l’installateur officiel d’Anthropic ; Antigravity s’il est installé séparément ; Hermes, Cursor CLI et Kimi via leurs installateurs officiels au premier lancement ; ainsi qu’ARGVUS Ferret, installé par le paquet `argvus-ferret` dont dépend ce paquet. Consultez le [guide d’utilisation](usage/) pour savoir comment lister et désinstaller les agents externes gérés par ARGVUS.

Gemini CLI est fourni par la dépendance Arch `gemini-cli` et apparaît dans le sélecteur lorsque `gemini` est disponible.
