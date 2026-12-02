---
title: Uso e solução de problemas
description: Selecione agentes, controle o ícone da taskbar e diagnostique integrações ausentes.
---

## Abrir um agente

Prima **SUPER + A**, clique no robô da taskbar ou escolha uma entrada de agente no lançador de aplicações. O seletor oferece instalações executáveis de OpenCode/Codex e oferece Claude Code para instalação no primeiro uso quando o mise está disponível. **Esc** cancela sem abrir agentes nem baixar nada.

O terminal herda o diretório de trabalho de quem o chamou; aberturas gráficas normalmente começam no diretório pessoal da sessão. Inicie o agente pelo terminal de um projeto quando precisar de um diretório específico.

## Visibilidade na taskbar

Abra **Control Center > Appearance > Taskbar > Icons > Optional modules**, altere **Agentes de IA** e clique em **Aplicar**. O robô pertence a `group/right-2`; se a gaveta estiver recolhida, expanda o grupo de utilitários. A preferência é `/taskbar/icons/ai_agents_enabled`, vem ativada e sobrevive à regeneração. Controla somente o ícone: atalhos e entradas de aplicações continuam disponíveis. A disponibilidade em runtime ainda pode ocultar um ícone ativado.

## Comandos de diagnóstico

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```

`list` informa somente agentes instalados. `status` emite JSON para Taskbar; `status --check` informa pelo código de saída se há uma opção instalada ou instalável no menu. Somente selecionar/abrir Claude pode iniciar sua instalação; `run-claude` é uma entrada interna usada pelo terminal.

Se o atalho continuar usando a combinação antiga, confira o override pessoal na página de atalhos do Control Center; os padrões do pacote não o sobrescrevem. Se o robô desaparecer após aplicar a aparência, atualize `argvus-appearance` e regenere/aplique os ajustes da taskbar. Evite editar ficheiros Taskbar/Lua gerados diretamente.

Se a instalação do Claude falhar, confira os erros no terminal, o acesso à rede e a versão do mise; depois selecione Claude novamente. As consultas mise são feitas a partir do diretório pessoal para evitar a seleção de outra ferramenta pela configuração de um projeto. O wrapper não exige shims mise no PATH gráfico. OpenCode/Codex são descobertos pelo PATH gráfico, sem aliases ou scripts de arranque interativos.

Voltar para [Agentes de IA](/pt/docs/argvus-ai/).

Os agentes abrem em uma janela Kitty flutuante e centralizada com título `ARGVUS AI Agent`, cabeçalho ARGVUS e rodapé. Prima **Ctrl + E** para fechar a janela do agente. A moldura reserva esse atalho; Esc e Ctrl+C continuam disponíveis para o agente.

O perfil Kitty dedicado `ai-agents` oculta as abas e remove os atalhos herdados de abas, divisões e ecrã cheia. Os atalhos de clipboard Ctrl+Shift+C e Ctrl+Shift+V continuam disponíveis. A configuração gerada fica em `kitty-tui/kitty-ai-agents.conf` no cache ARGVUS. O módulo Hyprland do pacote abre a classe `argvus-ai` em janela flutuante centralizada de 1399 × 920.

## Desinstalar agentes

`argvus-ai list` apresenta os agentes instalados. Execute `argvus-ai uninstall` para selecionar uma instalação do Hermes, Cursor CLI ou Kimi gerida pelo ARGVUS e confirme a remoção. Também pode executar `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor` ou `argvus-ai uninstall kimi`. Instalações feitas fora do ARGVUS não são alteradas, exceto uma instalação antiga do Cursor CLI, reconhecida pelo comando explícito quando `~/.local/bin/agent` aponta para dentro de `~/.local/share/cursor-agent/versions/`. O Hermes usa o desinstalador oficial. Os binários do Cursor e do Kimi são removidos, preservando as definições, sessões e credenciais do utilizador.

Verifique com `argvus-ai list`; abra com `argvus-ai launch gemini` ou selecione Gemini CLI no menu. Autentique-se com o Google no próprio Gemini CLI.

O seletor no GTK apresenta os agentes numa grelha. Use as setas para navegar, `/` para pesquisar por nome, descrição ou palavra-chave no idioma ativo, `Enter` para abrir e `Esc` para fechar.

Clique no ícone da Área de Transferência ou dos Agentes de IA para abrir o painel. Clique novamente no mesmo ícone para o fechar.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```
