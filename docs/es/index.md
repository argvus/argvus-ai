---
title: Agentes de IA
description: Abre agentes de programación desde el escritorio de ARGVUS.
---
`argvus-ai` es una integración opcional de escritorio para **OpenCode**, **OpenAI Codex** y **Claude Code**. Proporciona un selector compartido GTK, entradas de lanzador de aplicaciones y el icono de robot en el grupo de utilidades de la barra de tareas. Los agentes se ejecutan en una nueva ventana de terminal ARGVUS y conservan el directorio de trabajo del llamador.

Abre el selector con **SUPER + A** o haz clic en **nf-md-robot** en la barra de tareas, junto a los controles de micrófono y audio. También puedes seleccionar un agente individual en el lanzador de aplicaciones.

Claude Code se instala la primera vez que se selecciona mediante el instalador oficial de Anthropic (`https://claude.ai/install.sh`). Se ejecuta como el usuario actual e instala el ejecutable nativo en `~/.local/bin/claude`; instalar el paquete, consultar el estado o cancelar el selector no lo descarga. El paquete no configura cuentas, claves de API ni suscripciones; sigue las indicaciones de autenticación del agente seleccionado.

Lea [Installation](/docs/argvus-ai/installation/) y [Usage and troubleshooting](/docs/argvus-ai/usage/).

Cuando ARGVUS Ferret está disponible, aparece primero en el menú de agentes de IA, antes que los agentes de programación.

## Idiomas

El `ai` catálogo se suministra en todos los 18 ARGVUS idiomas de interfaz y utiliza el `argvus i18n` selección e ingles. El idioma de interfaz seleccionado se almacena como `ARGVUS_LANGUAGE` en el usuario `locale.conf`; el sistema regional local sigue siendo separado. Las traducciones se instalan como datos sin escribir la configuración del usuario.

## Agentes disponibles

La integración admite OpenCode, Codex, Qwen Code y Gemini CLI desde paquetes de Arch; Claude Code mediante el instalador oficial de Anthropic; Antigravity si se instala por separado; Hermes, Cursor CLI y Kimi mediante sus instaladores oficiales en el primer inicio; y ARGVUS Ferret, que instala el paquete `argvus-ferret` del que depende este paquete. Consulta la [guía de uso](usage/) para saber cómo listar y desinstalar agentes externos gestionados por ARGVUS.

Gemini CLI se incluye como dependencia Arch `gemini-cli` y aparece en el selector cuando `gemini` está disponible.
