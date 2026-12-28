---
name: sessione-miglioramento
version: 1.3.0
author: Alessandro Napoli
license: MIT
description: Sessione di miglioramento su richiesta di Ale. Rilegge i feedback di `_system/FEEDBACK_SISTEMA.md`, trasforma quelli ripetuti o ancora aperti in regole nel posto che le fa leggere davvero (CLAUDE_GLOBALE.md, skill, SOUL, codice) e chiude lo stato. Usare quando Ale dice «sessione di miglioramento», «controlla tutti i feedback», «implementa i feedback», «migliora il tuo modo di lavorare», «perché non impari». Contiene anche le regole d'uso del Mac, da leggere PRIMA di aprire una finestra, scheda, pagina, link o sessione in Safari o Terminale, di cercare qualcosa a schermo o di rispondere a voce. Non è un lavoro del lunedì né automatico, lo decide Ale.
---

# Sessione di miglioramento (decide Ale quando)

1. **Leggere** `~/ceo-vault/_system/FEEDBACK_SISTEMA.md` per intero e le memorie `feedback_*.md` in `_system/memoria_claude/`.
2. **Raggruppare** per regola: se lo stesso feedback compare più volte (es. «scheda, non finestra», 4 volte) è il segnale che la regola non è nel posto che si legge. Metterli in testa alla lista.
3. **Per ogni regola** scegliere dove farla leggere davvero, in quest'ordine: `CLAUDE_GLOBALE.md` (letto a ogni sessione; solo regole brevi e valide per tutti), la skill dello strumento (`mani`, `voce`, `agenti`…), il SOUL dell'agente (copia prima in `~/.hermes/backups/manuali/`), il codice (guardia o script, se la regola si può far rispettare con un controllo).
   3.1. **Regola su come si scrive una mail: prima si prova** (Ale, 21/12). Si copia `STILE_ALE.md` in una cartella temporanea, si modifica la copia e si lancia `python3 ~/ceo-vault/_system/tools/prova_regola.py <guida di oggi> <guida modificata>`: sette casi veri, tre bozze per versione. La regola entra solo se corregge l'errore di partenza e non rovina gli altri casi (team asciutto, dati completi, niente formule ripetute). Se un caso è dubbio, Ale vede le due versioni affiancate e sceglie. L'errore nuovo da cui nasce la regola si aggiunge ai casi in `skills/email-drafts-lemons/references/CASI_PROVA_MAIL.json`; un caso la cui risposta è scritta come esempio nella guida non prova niente (oggi Gabriela e Kim).
   3.2. **Finestre, clic e voce** non si provano così: la regola va nel codice o nel server che la fa rispettare (finestre nuove e schede doppie le ferma `tools/guardia_leggi.py`).
   3.3. **Le mail si imparano anche da sole** (Ale, 22/12): `tools/impara.py` gira ogni giorno alle 13:30, confronta le bozze con le mail inviate, prova la regola che ne viene e la adotta solo se migliora. Cosa ha fatto: `_system/IMPARATO.md`. A «sì alla 3», «no alla 3», «togli la 3» si lancia `python3 ~/ceo-vault/_system/tools/impara.py si|no|annulla 3`. Questa sessione resta per tutto il resto, e la decide Ale.
4. **Applicare**, poi aggiornare il campo **Stato** di ogni voce con data e posto. Niente `nuovo` rimasto senza motivo.
5. **Controllare** che le regole in `CLAUDE_GLOBALE.md` non siano troppe (tetto 15 righe per blocco): una che non serve più si toglie.
6. **Riferire** a voce in tre frasi: quante voci, quali regole nuove, cosa resta da decidere con Ale.

# Regole d'uso del Mac (Ale le ha ripetute più volte: stanno nelle skill, non in CLAUDE.md)
1. **Se c'è già una finestra aperta, scheda nuova al suo interno** (Ale, 19/12: la finestra nuova va bene solo se non ce n'è nessuna). Sessione, pagina o link si aprono come scheda nella finestra già in uso (Safari `make new tab`; Terminale: aprire con il comando e unire con Mani `invoke_menu` Finestra › Unisci tutte le finestre). Mai `open` di un link, `make new document`, Cmd+N.
2. **Prima di aprire, guardare** (`guarda` di Mani, schede di Safari): se è già aperto si porta davanti quello.
3. **«Apri X» a schermo**: prima si cerca X tra ciò che è già visibile (titoli, link, video); si cerca sul web solo se non c'è.
4. **Prima di dire fatto, verificare** con `guarda` di Mani o screenshot. Le scorciatoie via System Events non funzionano qui: usare Mani `invoke_menu`.
5. **A voce**: frasi corte, una cosa per frase, quella che conta per prima, al massimo un numero, chiusura con la domanda; durante un'azione sul Mac nessun commento.
6. Un feedback già scritto qui non si salva di nuovo: se si ripete, la regola non è stata letta.
