---
title: Installation
description: Installez argvus-ai et comprenez comment chaque agent est fourni.
---
## Installer le paquet

Sur Arch Linux avec les dépôts ARGVUS configurés, une fois que `argvus-ai` est publié là-bas :

```sh
sudo pacman -S argvus-ai
```
Pour une compilation locale non publiée, exécutez `make validate` et `make build` dans le dépôt source `argvus-ai`, puis installez le `.pkg.tar.zst` résultant depuis `build/dist/` avec `sudo pacman -U /path/to/package.pkg.tar.zst`. Pacman doit pouvoir résoudre ses dépendances, y compris le paquet maître `argvus`.

Le paquet nécessite `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` et `gemini-cli`.

## Intégration au bureau

Utilisez les paquets `argvus-hyprland` et `argvus-shell` mis à jour. Hyprland charge le module Lua optionnel fourni par `argvus-ai`. Le hook Pacman de l'intégration actualise la configuration système standard après l'installation ou la suppression. Une configuration racine personnalisée ou une autorecharge désactivée peut nécessiter un rechargement explicite. Les remplacements de raccourcis personnels existants restent prioritaires.

Le projecteur `argvus-appearance` mis à jour conserve le module de la barre des tâches et respecte **Centre de contrôle > Apparence > Barre des tâches > Icônes > Modules optionnels > Agents IA**. L'option est activée par défaut ; cliquez sur **Appliquer** après l'avoir modifiée. L'activation de cette option n'installe pas d'agents.

## Claude Code à la première utilisation

Claude Code s’installe lors de sa première sélection à l’aide de l’installateur officiel d’Anthropic (`https://claude.ai/install.sh`). Celui-ci s’exécute avec le compte utilisateur courant et installe l’exécutable natif dans `~/.local/bin/claude` ; l’installation du paquet, la consultation de l’état ou l’annulation du sélecteur ne déclenche aucun téléchargement.

## Supprimer

```sh
sudo pacman -R argvus-ai
```
Les données, réglages et identifiants des agents appartenant à l’utilisateur sont conservés.

Le paquet ARGVUS AI n’installe pas d’agents externes lors de son installation. Hermes, Cursor CLI et Kimi sont installés au premier lancement ; les données utilisateur restent hors du paquet. Consultez le guide d’utilisation pour les instructions de suppression.

Le paquet `gemini-cli` d’Arch Extra est installé comme dépendance de `argvus-ai` ; aucune installation npm séparée n’est nécessaire.
