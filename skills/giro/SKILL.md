---
name: giro
version: 2.2.0
author: Alessandro Napoli
license: MIT
description: Aggiorna tutto e rifà STATO.md (il giro), cioè posta, numeri, rubrica, call Granola, lettore della posta, Linear, indice. Usare quando Ale dice «giro», «aggiorna», «aggiorna tutto», «sincronizza», «allinea», e prima di rispondere su qualcosa di attuale (a che punto siamo, aperti, scadenze, numeri, call da smistare) se il «Giro» in testata di ~/ceo-vault/STATO.md ha più di 3 ore. NON serve per cercare posta (findmail scarica da sola), né per calendario, Granola o Linear via MCP.
---

# Giro (aggiorna)

Dove lavorano agenti, coda e giro lo dice la prima riga di `_system/sheets/HERMES_CASA.txt`; i comandi sono gli stessi su ogni macchina.

## Quando si usa
Prima di una risposta su qualcosa di attuale, se `head -1 ~/ceo-vault/STATO.md` ha un «Giro» (ultimo giro completo) più vecchio di 3 ore; «Generato» è solo l'ora della pagina. E quando Ale dice «aggiorna», «giro», «sincronizza».

## Comando
`bash ~/ceo-vault/_system/tools/giro.sh`, senza opzioni. Dura 1-2 minuti sul Mac sveglio, fino a 3 sul server: da Claude Code timeout 600000 ms. Un lucchetto fa aspettare chi arriva mentre un altro giro è in corso. Stampa una riga per passo (`ok`/`ERR` e secondi) e l'ora di `STATO.md`. Dettaglio in `~/.ale/logs/giro.log`.

1. `giro.sh --veloce`: solo posta e `STATO.md`, quando il giro completo è di poche ore fa.
2. Il job `sync-lemons` di Hermes fa lo stesso giro alle 8, 11, 14, 17, 20.
3. Il job `giro-leggero` fa `giro.sh --leggero` ogni quarto d'ora (:12, :27, :42, :57): rifà `STATO.md` con Linear, calendario e «Mattino» di adesso, in 7 secondi; se la posta è cambiata, e al massimo ogni quarto d'ora, prima la passa al lettore e a Linear (altri 15-20). Cambia «Generato», non «Giro»: numeri, call e rubrica restano quelli dell'ultimo giro completo. Non serve lanciarlo a mano.
4. Solo se `HERMES_CASA.txt` indica il server e si lancia dal Mac: `--senza-filip` non aspetta l'allineamento del vault.

Poi si legge `cat ~/ceo-vault/STATO.md` (o `python3 ~/ceo-vault/_system/tools/stato.py --stampa`) e, per i numeri, `_LIVE_metrics.json` dicendo `_as_of`.

## Esito
1. `ERR` su un passo: guardare la coda di `~/.ale/logs/giro.log`; il resto del giro vale. Dirlo in una riga.
2. `CONFLITTI` dall'allineamento (stesso file cambiato sulle due macchine mentre erano scollegate): aprire i due file, unire tenendo tutto, proporre la cancellazione del doppione. Dirlo ad Ale.
3. La macchina di turno non risponde: dirlo ad Ale. il giro passa al Mac solo cambiando la prima riga di `sheets/HERMES_CASA.txt`, e lo decide lui.
4. Risposta: una o due righe, giro fatto, eventuali errori, ora di `STATO.md`.
