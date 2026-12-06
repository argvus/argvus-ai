---
title: Installazione
description: Installa argvus-ai e comprendi come viene fornito ciascun agente.
---
## Installa il pacchetto

Su Arch Linux con i repository ARGVUS configurati, una volta che `argvus-ai` è pubblicato lì:

```sh
sudo pacman -S argvus-ai
```
Per una build locale non pubblicata, eseguire `make validate` e `make build` nel repository sorgente `argvus-ai`, quindi installare il risultato `.pkg.tar.zst` da `build/dist/` con `sudo pacman -U /path/to/package.pkg.tar.zst`. Pacman deve essere in grado di risolvere le sue dipendenze, incluso il pacchetto master `argvus`.

Il pacchetto richiede `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` e `gemini-cli`.

## Integrazione desktop

Usare i pacchetti aggiornati `argvus-hyprland` e `argvus-shell`. Hyprland carica il modulo Lua opzionale fornito da `argvus-ai`. Il hook di integrazione di Pacman aggiorna la configurazione di sistema standard dopo l'installazione o la rimozione. Una configurazione root personalizzata o l'autoreload disabilitato può richiedere un reload esplicito. Le sovrascritture esistenti dei collegamenti personali rimangono vincolanti.

Il proiettore aggiornato `argvus-appearance` preserva il modulo della barra delle applicazioni e rispetta **Centro di Controllo > Aspetto > Barra delle applicazioni > Icone > Moduli opzionali > Agenti AI**. L'opzione è abilitata di default; clicca su **Applica** dopo averla modificata. Abilitandola non vengono installati agenti.

## Claude Code al primo utilizzo

Claude Code viene installato alla prima selezione tramite il programma d’installazione ufficiale di Anthropic (`https://claude.ai/install.sh`). Viene eseguito come utente corrente e installa l’eseguibile nativo in `~/.local/bin/claude`; l’installazione del pacchetto, il controllo dello stato o l’annullamento del selettore non lo scaricano.

## Rimuovi

```sh
sudo pacman -R argvus-ai
```
I dati, le impostazioni e le credenziali degli agenti appartenenti all’utente vengono conservati.

Il pacchetto ARGVUS AI non installa agenti esterni durante l’installazione del pacchetto. Hermes, Cursor CLI e Kimi vengono installati al primo avvio; i dati utente restano fuori dal pacchetto. Consulta la guida all’uso per le istruzioni di rimozione.

Il pacchetto `gemini-cli` di Arch Extra viene installato come dipendenza di `argvus-ai`; non serve npm.
