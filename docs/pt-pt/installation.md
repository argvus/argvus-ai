---
title: Instalação
description: Instale argvus-ai e entenda como cada agente é disponibilizado.
---

## Instalar o pacote

No Arch Linux com os repositórios ARGVUS configurados, quando `argvus-ai` estiver publicado neles:

```sh
sudo pacman -S argvus-ai
```

Para uma versão local ainda não publicada, execute `make validate` e `make build` no repositório-fonte de `argvus-ai` e instale o `.pkg.tar.zst` gerado em `build/dist/` com `sudo pacman -U /caminho/do/pacote.pkg.tar.zst`. O Pacman precisa conseguir resolver as dependências, incluindo o pacote principal `argvus`.

O pacote requer `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` e `gemini-cli`.

## Integração com o desktop

Use as versões atualizadas de `argvus-hyprland` e `argvus-shell`. O Hyprland carrega o módulo Lua opcional fornecido por `argvus-ai`. O hook Pacman da integração atualiza a configuração padrão do sistema após instalação ou remoção. Uma configuração raiz própria ou o autoreload desativado pode exigir reload explícito. Overrides pessoais dos atalhos continuam tendo precedência.

O projetor atualizado de `argvus-appearance` preserva o módulo na taskbar e respeita **Control Center > Appearance > Taskbar > Icons > Optional modules > Agentes de IA**. A opção vem ativada; clique em **Aplicar** após alterá-la. Habilitá-la não instala agentes.

## Claude Code na primeira utilização

O Claude Code é instalado na primeira seleção através do instalador oficial da Anthropic (`https://claude.ai/install.sh`). É executado como o utilizador atual e instala o executável nativo em `~/.local/bin/claude`; instalar o pacote, consultar o estado ou cancelar o seletor não o descarrega.

## Remover

```sh
sudo pacman -R argvus-ai
```

Os dados, as definições e as credenciais dos agentes pertencentes ao utilizador são preservados.

O pacote ARGVUS AI não instala agentes externos durante a instalação do pacote. Hermes, Cursor CLI e Kimi são instalados na primeira abertura; os dados do utilizador ficam fora do pacote. Consulte o guia de utilização para instruções de remoção.

O pacote `gemini-cli` do Arch Extra é instalado como dependência do `argvus-ai`; não é necessária instalação por npm.
