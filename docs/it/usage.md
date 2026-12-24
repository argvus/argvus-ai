---
title: Uso e risoluzione dei problemi
description: Seleziona gli agenti, controlla l'icona della barra delle applicazioni e diagnostica le integrazioni mancanti.
---
## Apri un agente

Premi **SUPER + A**, fai clic sul robot della taskbar oppure scegli la voce di un agente nel launcher delle applicazioni. Se disponibile, ARGVUS Ferret precede gli agenti di programmazione. Ferret proviene dal pacchetto `argvus-ferret`, che possiede la sua voce desktop. Claude Code può essere installato al primo utilizzo tramite il programma ufficiale di Anthropic, se sono disponibili `curl` e `bash`; **Esc** chiude il selettore senza avviare né scaricare nulla. Il selettore mostra le installazioni eseguibili di OpenCode e Codex disponibili. Il selettore mostra le installazioni eseguibili di OpenCode e Codex disponibili.

Il terminale eredita la directory di lavoro del chiamante; gli avvii grafici solitamente partono dalla directory home della sessione. Avvia un agente da un terminale di progetto quando hai bisogno di una directory di lavoro particolare.

Quando Ferret viene selezionato nel selettore GTK, si apre nello stesso frame Kitty flottante e centrato degli altri agenti (1399 × 920). Le nove voci desktop degli agenti usano le stesse icone del marchio mostrate nel selettore.

## Visibilità nella barra delle applicazioni

Apri **Centro di Controllo > Aspetto > Barra delle applicazioni > Icone > Moduli opzionali**, attiva **Agenti AI**, quindi **Applica**. Il robot appartiene a `group/right-2`; se il suo cassetto è chiuso, espandi il gruppo di utilità. La preferenza è `/taskbar/icons/ai_agents_enabled`, impostata di default su vero, e sopravvive alla rigenerazione. Controlla solo l'icona: scorciatoie e voci del desktop rimangono disponibili. La disponibilità in tempo reale può comunque nascondere un'icona abilitata.

## Comandi diagnostici

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```
`list` riporta solo gli agenti installati. `status` emette JSON per Taskbar, mentre `status --check` segnala se esiste una scelta di menu installata o installabile tramite il suo stato di uscita. Solo selezionare/avviare Claude può avviare la sua installazione; `run-claude` è un punto di ingresso interno al terminale.

Se il collegamento utilizza ancora la vecchia combinazione, verifica la sua sovrascrittura personale nella pagina delle scorciatoie da tastiera del Centro di Controllo; i valori predefiniti pacchettizzati non la sovrascrivono. Se il robot scompare dopo aver applicato le impostazioni di aspetto, aggiorna `argvus-appearance` e rigenera/applica le impostazioni della barra delle applicazioni. Evita di modificare direttamente i file generati di Taskbar/Lua.

Se l’installazione di Claude non riesce, controlla l’errore del terminale e la connessione di rete, quindi seleziona di nuovo Claude. Il programma ufficiale viene eseguito come utente corrente e installa `claude` in `~/.local/bin/claude`; il launcher aggiunge quella directory al PATH del processo avviato senza modificare i file di avvio della shell. OpenCode e Codex vengono rilevati tramite il PATH della sessione grafica, senza alias della shell o script di avvio interattivi.

Torna a [AI Agents](/docs/argvus-ai/).

Gli agenti si aprono in una finestra flottante centrata di Kitty intitolata `ARGVUS AI Agent`, con un'intestazione e un piè di pagina ARGVUS. Premi **Ctrl + E** per chiudere la finestra dell'agente. Questa scorciatoia è riservata dal frame; Esc e Ctrl+C rimangono disponibili all'agente.

Il profilo dedicato Kitty `ai-agents` nasconde le schede e cancella le scorciatoie ereditate per schede, suddivisioni e schermo intero. Le scorciatoie degli appunti Ctrl+Shift+C e Ctrl+Shift+V rimangono disponibili. La sua configurazione generata è `kitty-tui/kitty-ai-agents.conf` nella directory della cache ARGVUS. Il modulo del pacchetto Hyprland galleggia e centra le finestre con classe `argvus-ai` a 1399 × 920.

## Disinstallare gli agenti

`argvus-ai list` mostra gli agenti installati. Esegui `argvus-ai uninstall` per selezionare un’installazione di Hermes, Cursor CLI o Kimi gestita da ARGVUS e conferma la rimozione. Puoi anche eseguire `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor` o `argvus-ai uninstall kimi`. Le installazioni esterne non vengono modificate, tranne una vecchia installazione di Cursor CLI riconosciuta dal comando esplicito se `~/.local/bin/agent` punta all’interno di `~/.local/share/cursor-agent/versions/`. Hermes usa il suo programma di disinstallazione ufficiale. I binari Cursor e Kimi vengono rimossi, mantenendo impostazioni, sessioni e credenziali utente.

Verifica con `argvus-ai list`; avvia con `argvus-ai launch gemini` o selezionalo dal menu. Accedi a Google in Gemini CLI.

Il selettore GTK mostra gli agenti in una griglia. Usa le frecce per spostarti, `/` per cercare per nome, descrizione o parola chiave nella lingua attiva, `Enter` per avviare e `Esc` per chiudere.

Fai clic sull’icona degli appunti o degli agenti IA per aprire il pannello. Fai clic di nuovo sulla stessa icona per chiuderlo.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```

Il selettore nel terminale mostra un campo di ricerca, l'elenco degli agenti con un contatore e il pannello Dettagli con la descrizione dell'agente selezionato e il pulsante **Correre**. Le frecce spostano la selezione, il testo digitato filtra l'elenco e `Enter` avvia l'agente selezionato. Il testo incollato va nella ricerca. Con il mouse, fai clic su un agente per selezionarlo, su **Correre** per avviarlo, e usa la rotella sull'elenco per scorrere. In `argvus-ai uninstall --tui`, `Enter` chiede conferma e `Esc` la annulla.
