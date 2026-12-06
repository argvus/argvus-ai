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

Use as versões atualizadas de `argvus-hyprland` e `argvus-shell`. O Hyprland carrega o módulo Lua opcional fornecido por `argvus-ai`. O hook Pacman da integração atualiza a configuração padrão do sistema após instalação ou remoção. Uma configuração raiz própria ou o autoreload desabilitado pode exigir reload explícito. Overrides pessoais dos atalhos continuam tendo precedência.

O projetor atualizado de `argvus-appearance` preserva o módulo na taskbar e respeita **Control Center > Appearance > Taskbar > Icons > Optional modules > Agentes de IA**. A opção vem habilitada; clique em **Aplicar** após alterá-la. Habilitá-la não instala agentes.

## Claude Code no primeiro uso

O Claude Code é instalado na primeira seleção pelo instalador oficial da Anthropic (`https://claude.ai/install.sh`). Ele é executado como o usuário atual e instala o executável nativo em `~/.local/bin/claude`; instalar o pacote, consultar o status ou cancelar o seletor não inicia o download.

## Remover

```sh
sudo pacman -R argvus-ai
```

Os dados, as configurações e as credenciais dos agentes pertencentes ao usuário são preservados.

A dependência `qwen-code` fornece o executável `qwen`.

Hermes, Cursor CLI e Kimi Code são instalados pelos instaladores oficiais na primeira abertura, como usuário comum. Selecione-os no menu ou use `argvus-ai launch hermes`, `argvus-ai launch cursor` ou `argvus-ai launch kimi`. Cada agente gerencia sua autenticação e atualizações.

O pacote ARGVUS AI não instala agentes externos durante a instalação do pacote. Hermes, Cursor CLI e Kimi são instalados na primeira abertura; os dados do usuário ficam fora do pacote. Consulte o guia de uso para instruções de remoção.

O pacote `gemini-cli` do Arch Extra é instalado como dependência de `argvus-ai`; não é preciso instalar pelo npm.
