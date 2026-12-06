---
title: Agentes de IA
description: Abra agentes de programação pelo desktop ARGVUS.
---

`argvus-ai` é uma integração opcional do desktop com **OpenCode**, **OpenAI Codex** e **Claude Code**. Fornece um seletor GTK compartilhado, entradas no lançador de aplicações e o ícone de robô no grupo de utilitários da taskbar. Os agentes abrem em uma nova janela do terminal ARGVUS e preservam o diretório de trabalho de quem os iniciou.

Abra o seletor com **SUPER + A** ou clique em **nf-md-robot** na taskbar, junto aos controles de microfone e áudio. Também é possível escolher cada agente no lançador de aplicações.

O Claude Code é instalado na primeira seleção através do instalador oficial da Anthropic (`https://claude.ai/install.sh`). É executado como o utilizador atual e instala o executável nativo em `~/.local/bin/claude`; instalar o pacote, consultar o estado ou cancelar o seletor não o descarrega. O pacote não configura contas, chaves de API ou subscrições; siga os pedidos de autenticação do agente escolhido.

Leia [Instalação](/pt/docs/argvus-ai/installation/) e [Uso e solução de problemas](/pt/docs/argvus-ai/usage/).

Quando disponível, o ARGVUS Ferret aparece primeiro no menu de agentes de IA, antes dos agentes de programação.

## Idiomas

A `ai` catálogo é fornecido em todos os 18 ARGVUS interface linguagens e usa o compartilhado `argvus i18n` seleção e retorno Inglês. O idioma de interface selecionado é armazenado como `ARGVUS_LANGUAGE` no usuário `locale.conf`; o sistema regional locale permanece separado. Traduções são instaladas como dados sem escrever configuração do usuário.

## Agentes disponíveis

A integração disponibiliza OpenCode, Codex, Qwen Code e Gemini CLI dos pacotes Arch; Claude Code através do instalador oficial da Anthropic; Antigravity quando instalado separadamente; Hermes, Cursor CLI e Kimi através dos instaladores oficiais na primeira execução; e ARGVUS Ferret, instalado pelo pacote `argvus-ferret` do qual este pacote depende. Consulte o [guia de utilização](usage/) para saber como listar e desinstalar agentes externos geridos pelo ARGVUS.

O Gemini CLI é fornecido pela dependência Arch `gemini-cli` e aparece no seletor quando `gemini` está disponível.
