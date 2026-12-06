---
title: Instalación
description: Instala argvus-ai y entiende cómo se proporciona cada agente.
---
## Instalar el paquete

En Arch Linux con los repositorios ARGVUS configurados, una vez que `argvus-ai` se publique allí:

```sh
sudo pacman -S argvus-ai
```
Para una compilación local no publicada, ejecute `make validate` y `make build` en el repositorio de código fuente `argvus-ai`, luego instale el `.pkg.tar.zst` resultante desde `build/dist/` con `sudo pacman -U /path/to/package.pkg.tar.zst`. Pacman debe poder resolver sus dependencias, incluido el paquete maestro `argvus`.

El paquete requiere `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` y `gemini-cli`.

## Integración de escritorio

Utilice los paquetes actualizados `argvus-hyprland` y `argvus-shell`. Hyprland carga el módulo opcional de Lua proporcionado por `argvus-ai`. El hook de Pacman de la integración actualiza la configuración estándar del sistema después de la instalación o eliminación. Una configuración raíz personalizada o la recarga automática deshabilitada pueden requerir una recarga explícita. Las anulaciones existentes de accesos directos personales siguen siendo autorizadas.

El proyector actualizado `argvus-appearance` conserva el módulo de la barra de tareas y respeta **Centro de Control > Apariencia > Barra de tareas > Iconos > Módulos opcionales > Agentes de IA**. La opción está habilitada por defecto; haga clic en **Aplicar** después de cambiarla. Activarla no instala agentes.

## Claude Code en el primer uso

Claude Code se instala la primera vez que se selecciona mediante el instalador oficial de Anthropic (`https://claude.ai/install.sh`). Se ejecuta como el usuario actual e instala el ejecutable nativo en `~/.local/bin/claude`; instalar el paquete, consultar el estado o cancelar el selector no lo descarga.

## Eliminar

```sh
sudo pacman -R argvus-ai
```
Se conservan los datos, ajustes y credenciales de los agentes que pertenecen al usuario.

El paquete ARGVUS AI no instala agentes externos al instalar el paquete. Hermes, Cursor CLI y Kimi se instalan en el primer inicio; los datos del usuario quedan fuera del paquete. Consulta la guía de uso para saber cómo eliminarlos.

El paquete `gemini-cli` de Arch Extra se instala como dependencia de `argvus-ai`; no hace falta instalarlo con npm.
