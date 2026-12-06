---
title: Agenti AI
description: Apri gli agenti di programmazione dal desktop ARGVUS.
---
`argvus-ai` è un'integrazione desktop opzionale per **OpenCode**, **OpenAI Codex** e **Claude Code**. Fornisce un selettore condiviso GTK, voci di avvio delle applicazioni e l'icona del robot nel gruppo delle utilità della barra delle applicazioni. Gli agenti vengono eseguiti in una nuova finestra del terminale ARGVUS e mantengono la directory di lavoro del chiamante.

Apri il selettore con **SUPER + A** o clicca su **nf-md-robot** nella barra delle applicazioni, accanto al microfono e ai controlli audio. Puoi anche selezionare un agente individuale nel launcher delle applicazioni.

Claude Code viene installato alla prima selezione tramite il programma d’installazione ufficiale di Anthropic (`https://claude.ai/install.sh`). Viene eseguito come utente corrente e installa l’eseguibile nativo in `~/.local/bin/claude`; l’installazione del pacchetto, il controllo dello stato o l’annullamento del selettore non lo scaricano. Il pacchetto non configura account, chiavi API o abbonamenti; segui le richieste di autenticazione dell’agente scelto.

Leggi [Installation](/docs/argvus-ai/installation/) e [Usage and troubleshooting](/docs/argvus-ai/usage/).

Quando disponibile, ARGVUS Ferret appare per primo nel menu degli agenti IA, prima degli agenti di programmazione.

## Lingue

The `ai` catalogo è fornito in tutti i 18 ARGVUS lingue di interfaccia e utilizza la condivisione `argvus i18n` selezione e fallback inglese. La lingua di interfaccia selezionata viene memorizzata come `ARGVUS_LANGUAGE` nell'utente `locale.conf`; il sistema locale regionale rimane separato. Le traduzioni sono installate come dati senza scrivere la configurazione dell'utente.

## Agenti supportati

L’integrazione supporta OpenCode, Codex, Qwen Code e Gemini CLI dai pacchetti Arch; Claude Code tramite il programma d’installazione ufficiale di Anthropic; Antigravity se installato separatamente; Hermes, Cursor CLI e Kimi tramite i rispettivi programmi ufficiali al primo avvio; e ARGVUS Ferret, installato dal pacchetto `argvus-ferret` da cui dipende questo pacchetto. Consulta la [guida all’uso](usage/) per sapere come elencare e disinstallare gli agenti esterni gestiti da ARGVUS.

Gemini CLI è incluso come dipendenza Arch `gemini-cli` e appare nel selettore quando `gemini` è disponibile.
