---
name: lavagna
description: Disegna una cosa in una pagina di Safari (mappe con pezzi che si spostano, cifre grandi, barre, passi nel tempo, tabelle, foto, scelte da premere). Usare SOLO quando Ale lo chiede in modo esplicito, cioè «lavagna», «usa la lavagna», «fai una lavagna», «disegnalo», «visualizza», «fammi visualizzare», `/lavagna <cosa>`. MAI di iniziativa di Claude, nemmeno se la risposta ha più parti, è un confronto, un piano, una spiegazione, l'esito di un lavoro o una scelta tra più strade, e nemmeno a «spiegami», «fammi capire», «mostrami», «fammi vedere», che si risponde in chat. Solo da Claude Code sul Mac.
---

# Lavagna: un disegno, quando Ale lo chiede

**Parte solo su richiesta esplicita** (Ale, 26/12/2026: «lo devo chiedere io, altrimenti si chatta in maniera normale in sessione»). Una richiesta vale per quella cosa sola: la risposta dopo torna in chat. Non si propone una lavagna in fondo a una risposta.

Voce parla, Mani usa il Mac, Lavagna fa vedere; gli occhi, per Ale, sono quelli che guardano lo schermo.

**«Lavagna» detto da Ale è sempre questa skill**, mai un Claude Doc né un documento (Ale, 23/12). Se la vuole mandare a qualcuno: PDF della pagina, in allegato, con dentro solo ciò che serve a chi legge: prodotti, prezzi e scelte ancora aperte restano in un file nostro.

## Come si fa
1. Si scrive un file JSON con le scene (nella cartella temporanea della sessione) e si lancia `lavagna FILE.json`. Il comando controlla il formato, dice cosa correggere, salva e apre il disegno in una scheda sua di Safari: resta lì, e nessun altro disegno lo copre (Ale, 22/12: li vuole vedere tutti insieme). Se Ale sta usando un'altra app non gliela mette davanti: lo dice, e in chat si scrive «Te l'ho disegnato, è pronto in Safari».
2. In chat resta **una riga**: l'esito o la domanda. Mai ripetere a parole ciò che è disegnato.
3. Se c'è una scelta si lancia subito, in sottofondo (`run_in_background`), `lavagna --aspetta ID`: finisce quando Ale ha risposto e risveglia la sessione con le risposte. Intanto si va avanti con il resto. `lavagna --risposte ID` le rilegge.
4. Per provare senza mostrare: `lavagna --prova FILE.json`. Per salvare senza aprire niente (lavori in sottofondo): `lavagna --piano FILE.json`.

## Qualsiasi cosa: `/lavagna <cosa>`, «fammi visualizzare…»
1. **Cosa si disegna**: ciò che Ale nomina; se dice solo «questo» o non nomina niente, l'ultima cosa di cui si parlava. Non gli si chiede che disegno vuole: lo sceglie Claude dalla tabella qui sotto.
2. **Prima si legge la cosa vera** (file, mail, call, foglio, pagina), nella versione più fresca: ogni numero, data e nome della tavola viene da lì. Un riassunto vecchio non basta.
3. **Se la cosa contiene decisioni che aspettano Ale**, entrano nella stessa tavola, al massimo due: prima la scena con i fatti, poi la scelta. Prima si controlla che la domanda sia ancora aperta (posta, Linear).
4. **Quando risponde**, si fa subito ciò che la risposta scelta prometteva e la si scrive dove stava la domanda; se era di un agente, `agenti rispondi`.
5. Se servono più di sette scene, sono due argomenti: si disegna quello che conta e si dice l'altro in una riga.

| Cosa chiede di vedere | Scene, in ordine |
|---|---|
| una cartella, un progetto | `mappa`: chi ci lavora, cosa entra, cosa esce; `tabella`: cosa dice; `passi`: le date; le decisioni aperte |
| un documento, un contratto, un PDF | `cifre` o `tabella`: cosa cambia per noi; `passi`: scadenze; `tabella`: cosa non va; la decisione |
| una mail, una call | `mappa`: chi chiede cosa a chi; `passi`: promesse e date; la risposta da dare |
| numeri, un foglio | `cifre`: i due o tre che contano; `barre`: il confronto; `tabella`: da cosa dipendono |
| come funziona una cosa, un'idea | `mappa` con `viaggia`; la stessa `mappa` com'è dopo; `cifre`: cosa cambia |
| un confronto, una decisione | `tabella`: le strade a fianco; `cifre`: costo e tempo; `scelta` |
| a che punto siamo | `passi` con `fatto` e `ora`; `tabella`: cosa è fermo e chi lo sblocca; la decisione |
| una schermata, un'immagine | `foto`; `tabella`: cosa guardare |

## Come si pensa una tavola
1. **Da tre a cinque scene, un'idea per scena.** La prima dice la cosa che conta; l'ultima, se serve, è la domanda.
2. **`dice` è la frase che Ale legge**: una conclusione, non un titolo («Adesso lavora una macchina sola», non «Architettura»). `poi` aggiunge una riga, solo se serve.
3. **Parole sue, non nostre**: niente sigle, nomi di file, codici. I pezzi si chiamano come li chiama lui.
4. **Il movimento spiega**: in due scene di fila un pezzo con lo stesso nome (o lo stesso `id`) si sposta da solo da dove stava a dove sta. Per un prima e dopo si usa questo, non due elenchi.
5. **Un colore solo**: `caldo` (arancio) per la cosa da guardare, `rosso` per ciò che è rotto, `spento` per il contorno, `tolto` per ciò che sparisce. Il resto senza stato.
6. **Una domanda porta con sé i fatti per rispondere** (nelle scene prima) e una sola risposta consigliata. Si chiede solo ciò che senza Ale resta fermo, dicendo cosa succede con il sì; una scelta che il prototipo mostra già fatta non si richiede.
7. Numeri e fatti veri, con la loro data; niente dati riservati di terzi oltre a ciò che serve.

## Il formato
```json
{"titolo": "Dove lavorano gli agenti", "scene": [
  {"dice": "Prima lavoravano in due posti.", "poi": "E ognuno riscriveva le stesse pagine.",
   "mappa": {"colonne": [
     {"titolo": "Mac", "posti": [{"n": "Coda", "icona": "agente"}, {"n": "Posta", "icona": "mail"}]},
     {"titolo": "Server", "posti": [{"n": "Coda", "id": "coda2", "icona": "agente", "stato": "rosso"}]}],
     "fili": [["Posta", "Coda"]], "viaggia": [["Posta", "Coda"]]}},
  {"dice": "Quanto costa tenerli tutti e due?", "cifre": [{"v": "2", "n": "giri al giorno in più", "stato": "caldo"}]},
  {"dice": "Quale teniamo?", "scelta": [
     {"n": "Il Mac", "s": "Lavora finché il server non torna in rete.", "primo": true, "icona": "mac"},
     {"n": "Il server", "s": "Si aspetta l'11 gennaio.", "icona": "server"}]}]}
```
Un disegno solo per scena:

| Disegno | A cosa serve | Forma |
|---|---|---|
| `mappa` | chi parla con chi, dove sta cosa, prima e dopo | `colonne` (fino a 5, 7 posti l'una) di `{titolo, posti: [{n, s, icona, stato, id}]}`; `fili` tra due nomi; `viaggia` un quadratino che percorre i nomi |
| `cifre` | uno, due, al massimo quattro numeri che contano | `{v, n, s, stato}`: in `v` solo cifre, `€ : . , -` e spazio; parole, `%` e `/` vanno in `n` («36» e «su 36 prove») |
| `barre` | quanto pesa cosa | `{n, v, t, stato}`: `v` numero, `t` come si legge |
| `passi` | un piano o una storia nel tempo | `{q, n, s, stato, icona}`: `q` è quando; stato `fatto`, `ora` |
| `tabella` | confronto su più voci, fino a 8 righe | `{testa: [...], righe: [[...]]}`; una casella può essere `{n, stato: "si"/"no"/"caldo"}` |
| `foto` | uno schermo, una pagina, una foto | `{file: "/percorso/immagine.png"}` |
| `scelta` | la domanda, da due a quattro risposte | `{n, s, primo, i, icona}`: `s` dice cosa succede dopo; una sola con `primo`; Ale può sempre rispondere a parole sue |

Icone: mac, server, telefono, mail, chat, voce, occhio, mano, file, lucchetto, nuvola, calendario, persona, agente, lente, libro, scudo, soldi, ospedale, visore, codice, cartella, centro, limone.
`"scorre": 6` accanto a `scene` fa avanzare da sola la tavola, ogni sei secondi: per mostrare un flusso senza domande.

## Se non va
1. La pagina la serve il Centro di controllo (porta 18790); se è spento `lavagna` si serve da solo (18791) e si spegne dopo mezz'ora. Non serve accendere niente.
2. Il disegno è in `lavagna.js`, il formato e i limiti in `tavole.py`, accanto (`readlink ~/.local/bin/lavagna` dice dove): si cambia lì, mai una pagina nuova a parte. Stile del Centro di controllo, sempre notte. Prove: `prova_lavagna.py` con `~/.ale/venvs/render/bin/python3`.
3. Una scena piena si stringe da sola: prima il titolo, poi il disegno, e in una finestra molto bassa scorre. Se qualcosa resta tagliato è un guasto del motore: si corregge lì, non si accorcia la tavola.
