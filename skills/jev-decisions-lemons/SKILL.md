---
name: jev-decisions-lemons
description: Usa TypeSafe Jev (System One model) per decisioni tipizzate veloci/economiche — routing, classificazione, scoring — su dati Lemons in the Room, invece di farle ragionare a Sonnet/Fable a mano. Trigger — "classifica con Jev", "triage con Jev", "usa jev/typesafe", "routing veloce", oppure quando serve applicare la STESSA piccola decisione (urgenza, categoria, promuovi/scarta, sentiment, fit) a MOLTI elementi simili (mail, fatti inbox memoria, lead, sessioni). Anche per il BROWSER di jev (Chrome con i suoi login, MCP `jev-browser`), ma solo se Ale nomina jev oppure per un modulo lungo da compilare o una lista/feed da leggere e filtrare con una domanda ("usa il browser con jev", "compila il form", "leggi e filtra"), dicendolo prima di partire. Per ogni altra pagina ("apri X", "clicca", "guarda questa pagina") si usa la skill `mani` su Safari; mai passare dall'uno all'altro a metà. NON per generare testo (mail, deck, riassunti) — lì resta Sonnet/Fable. NON per ricerca web (quella è treg, skill `ricerca-treg`).
allowed-tools:
  - Bash
  - mcp__jev-browser__*
---

# jev-decisions-lemons — decisioni tipizzate veloci con Jev

Jev (TypeSafe, lancio 15/09/26, aperto a tutti dal 20/09) non genera testo: prende uno **stato** (testo/JSON)
+ **domande tipizzate**, ritorna risposte vincolate con probabilità calibrate. Niente
allucinazioni (schema matching, non generazione libera). ~70-500ms, costo quasi nullo
(output gratis). Setup già in locale su megamac, verificato funzionante 21/09/26:
venv `~/.ale/venvs/typesafe` (typesafe-sdk 0.7.0) + `TYPESAFE_API_KEY` in
`~/ceo-vault/_system/.env`.

## Quando usarlo

Sì — è il task giusto quando la decisione è **una di poche opzioni note**, applicata
**ripetutamente** su elementi simili: instradare, classificare, dare un punteggio,
dire sì/no. Esempi concreti già pronti (vedi §Template):
- triage mail (serve risposta? urgenza? categoria? tono) — invece di aprirle una a una
- estendibile: qualifica lead ospedale, stato investor pipeline, "questa mail è per Ale?" (lista di SALAK)

No — non usarlo per: scrivere/riscrivere testo, riassumere, ragionamento libero/multi-step,
matematica precisa, immagini (Jev non le legge). Lì resta Sonnet/Fable.

## Come chiamarlo

Dal 10/10/2026 c'è il comando corto `jev` in `~/.local/bin` (megamac e Filip, stesso script): `jev --templates`, `jev --template email_triage --state '{…}'`, `jev --batch righe.jsonl`. Sotto, la forma lunga equivalente.

```bash
~/.ale/venvs/typesafe/bin/python3 ~/ceo-vault/_system/tools/jev_query.py \
  --template email_triage \
  --state '{"subject":"...","from":"...","body":"..."}'
```

Molti elementi (mail, fatti, lead) → `--batch file.jsonl` (una riga = `{"id":..,"state":{..}}`),
async in parallelo (`--concurrency 8`), output JSONL, errori isolati per riga. Stato troppo
lungo viene tagliato da solo (mai 400). Ogni decisione loggata in `~/.ale/logs/jev_decisions.jsonl`.

Oppure domande custom (JSON inline o path a file):

```bash
~/.ale/venvs/typesafe/bin/python3 ~/ceo-vault/_system/tools/jev_query.py \
  --state '{"text":"..."}' \
  --questions '{"is_urgent":{"type":"noul","instructions":"..."}}'
```

Tre tipi di domanda (mai testo libero in output):
- **noul**: sì/no come probabilità 0-1 (non "medio" a 0.5 — vuol dire incerto)
- **choice**: una di N opzioni note, con distribuzione di probabilità + confidence
- **score**: posizione su una scala ordinata descritta a livelli (non solo un numero: criteri concreti per livello)

## Template pronti (in `jev_query.py`, dict `TEMPLATES`)

- **email_triage**: `reply_needed` (noul), `urgency` (score 4 livelli), `category`
  (choice: investor/hospital/legal/team/vendor/newsletter/other), `sentiment` (choice)
- `inbox_fact_triage`: ancora nel codice, senza dati da quando mem0 è spenta (01/10/2026); non usarlo.

Testati live 21/09/26 contro l'API reale.

Aggiungi un nuovo template solo quando arriva un secondo caso reale di quella decisione
(non prima) — segui `karpathy-guidelines`: niente template speculativi non usati.

## Da script e cron (su Filip)

Dentro uno script Python o un job cron non usare il comando `jev` (non è nel PATH dei sottoprocessi): chiamare `~/.ale/venvs/typesafe/bin/python3 ~/ceo-vault/_system/tools/jev_query.py --questions q.json --batch in.jsonl` con l'ambiente senza `PYTHONPATH` (`env -u PYTHONPATH`): Hermes ne esporta uno con un `pydantic_core` incompatibile che fa fallire `import typesafe_sdk`. Le domande che SALAK usa sulla posta stanno in `~/ceo-vault/_system/SALAK/codice/jev_domande.py`: riusarle con `--questions`. Soglie di partenza: sopra 0,9 si agisce; tra 0,5 e 0,9 si agisce dicendolo; sotto 0,5 decide Ale.

**Il browser qui sotto vive sul megamac** (il Chrome di jev). Dal 15/12/2026 lo usano anche Filip e Yugi dal server, via Tailscale, un agente alla volta (`current/HERMES.md`, Changelog 15/12 14:30); per il web senza login resta la skill `ricerca-treg`.

## Browser — `jev-browser` su Chrome, qualsiasi sito (su Chrome dal 12/12/26, prima Arc)

**Chi sceglie lo strumento (Ale, 19/12/2026: «posso decidere io quale fare usare in base al task»).** Lo sceglie Ale per ogni lavoro: «con jev» → questa skill; «con Mani», «su Safari», «guarda cosa sto facendo» → skill `mani`. Se non lo dice, si segue la riga «Siti con login» di `_system/current/STRUMENTI.md`. I due strumenti restano separati (Ale, 19/12: «per ora non unifichiamole»); analisi in `_system/proposals/MANI_E_JEV_UNA_SKILL_2026-12-19.md`.

MCP `jev-browser` (codice `~/ceo-vault/_system/tools/jev-browser/`, fork di Ying-Kai-Liao/jev-browser;
le patch Lemons stanno sul branch git `lemons`, il 21/11 unito all'upstream v0.2.1: per aggiornare
`git fetch origin && git merge origin/main` sul branch `lemons`, mai `git pull` su main; mai push su `origin`, che è il progetto originale: la nostra copia è il repo privato `Sandrox2/jev-browser`, remote `sandrox`, `git push sandrox lemons`). Dal 15/12 usa un **Chrome suo** (profilo `Chrome-jev`, vedi «Come si collega»), con i login fatti lì una volta. Arc è stato tolto dal megamac il 19/12/2026. Claude guida la pagina con `browser_act` sugli elementi numerati; Jev serve per leggere, filtrare e per i passi semplici di `browser_do`.

**Strada normale (dal 05/12/26, dai log di 35 giorni: 3 chiamate su 4 erano `snapshot` + `act`, una per volta).** Il tempo lo fa il numero di chiamate, non la singola chiamata: ogni giro costa circa 2 s di Claude e rilegge tutto il contesto. Quindi poche chiamate, ognuna piena:
1. `browser_open(url, filter="parola")` oppure `elements=true`: pagina ed elementi numerati in una chiamata sola, senza `browser_snapshot` dopo.
2. `browser_act(steps=[…])`: tutte le azioni già note in una chiamata (tutti i campi di un modulo, una fila di tasti, scrivi e poi clic). Si ferma al primo passo che fallisce e dice quali ha fatto.
3. La risposta di `browser_act` finisce con cosa è cambiato in pagina, con gli elementi nuovi già numerati: si continua da lì, niente `browser_snapshot` dopo ogni azione.
4. `browser_snapshot(interactive=true, filter="parola")` solo quando serve vedere qualcosa che i cambi non mostrano. I numeri restano gli stessi finché l'elemento è in pagina; un numero il cui elemento è sparito dà errore e chiede un nuovo snapshot, non clicca altro.
5. Leggere: `browser_read(question)` per pagine e articoli, `browser_list` / `browser_filter` per liste e risultati. `browser_screenshot` solo se il testo non basta.
6. `browser_do` solo per un passo semplice su una pagina mai vista (cercare, chiudere un banner). Se torna `stuck`, `max_actions` o `ambiguous` non si riprova: si passa a snapshot + `browser_act` (nei log falliva il 44% delle volte).

**Irreversibili.** Dal 19/12 anche `browser_act` ha il blocco nel codice: un `click` o `press_enter` su un elemento che si chiama come Invia, Conferma, Paga, Firma, Pubblica, Elimina, Inoltra, Prenota, Ritira (o Send, Submit, Pay, Sign, Publish, Delete, Post…) ferma tutta la chiamata prima del primo passo («fermato prima di un passo che non si annulla»). Si compila tutto, ci si ferma prima, si chiede ad Ale; solo dopo il suo sì a quel passo lo si ripete da solo con `allow_irreversible: true`. Un pulsante con un nome diverso passa: la regola resta anche dove il codice non arriva. `browser_do` aveva già il suo blocco (`needs_confirmation`). La stessa lista di nomi ferma Mani (`conferma_utente`).

**Dal 19/12/2026 (presi da Mani).**
1. **Un interruttore solo**: con «Mani: controllo del Mac» tolto nel menu di Voce (file `~/.cua-driver/mani.off`) jev rifiuta ogni chiamata: «Browser bloccato dall'utente». Solo sul megamac: Filip e Yugi dal server non lo vedono.
2. **Elemento illuminato**: prima di un clic, una scrittura o una scelta l'elemento si accende di arancio per 0,7 s nella finestra di jev, senza rallentare (`JEV_BROWSER_HIGHLIGHT=0` per spegnerlo).
3. **Limiti di LinkedIn nel codice** (sotto, §LinkedIn).
4. **`browser_task` spento** (2 chiamate a dicembre, tutte e due fallite; chiave mai creata): torna con `JEV_BROWSER_TASK=1` nell'env del server.

**Come si collega (dal 15/12/26).** jev usa un Chrome suo, separato da quello di Ale: profilo `~/Library/Application Support/Google/Chrome-jev`, porta fissa 9333, aperto da jev con `open -na "Google Chrome" --args --user-data-dir=… --remote-debugging-port=9333` (`connectChromeJev` in `bin/jev-browser-mcp.mjs`, `JEV_BROWSER_CDP=chrome-jev` in `~/.claude.json`). Motivo (Ale, 15/12): sul profilo normale Chrome chiede «Consentire il debug remoto?» a ogni collegamento; su un profilo non predefinito la porta vale e non chiede niente. I login (Google, SPID, portali) si fanno una volta in quella finestra e restano. Prova: `curl -s 127.0.0.1:9333/json/version`. Gli script Playwright dei bandi (`geco.js`, `sft.js`, `sft_leggi.js`) puntano alla stessa porta. Tornare al Chrome di Ale (con il popup): `JEV_BROWSER_CDP=chrome` (`connectChrome`, porta da `DevToolsActivePort`, interruttore «Allow remote debugging» in `chrome://inspect/#remote-debugging`).
1. Chrome spento → jev lo apre in secondo piano alla PRIMA tool call, mai a inizio sessione.
2. File mancante con Chrome acceso → interruttore spento: errore esplicito, si chiede ad Ale di riaccenderlo. Niente fallback su browser invisibile.
3. Se Chrome chiede di consentire il collegamento di debug, lo consente Ale con un clic.

Dal 05/12 il tab di jev non si chiude più da solo (prima dopo 10 minuti fermi, e un modulo a metà si perdeva mentre Ale faceva lo SPID): si chiude con `browser_close` a fine lavoro o quando finisce la sessione. Per tornare alla chiusura a tempo: `JEV_BROWSER_IDLE_MINUTES=10` nell'env del server in `~/.claude.json`.
Dal 05/12 jev resta sul suo tab: le attese non contano più le richieste delle altre schede del browser (prima una scheda di posta o chat aperta teneva ogni attesa al tetto di 4 s) e una scheda che apre Ale non diventa la pagina di jev.
Dal 03/12: se il browser o il tab vengono chiusi a metà, la call dopo si ricollega e riapre l'ultima pagina; le call di sola lettura si ripetono da sole, quelle che agiscono rispondono «il browser era chiuso: ripeti il passo». Un clic scaduto (fuori schermo, ancora in animazione) si riprova una volta dopo averlo portato in vista; se un banner lo copre non si clicca mai attraverso.

**Tool:**
1. `browser_open(url, elements?, filter?, viewport?)` → naviga (attesa pagina max 4 s, env `JEV_BROWSER_SETTLE_MAX`); con `elements` o `filter` restituisce anche gli elementi numerati.
2. `browser_act(action | steps[], element?, value?, key?, observe?, accept_dialog?, allow_irreversible?)` → una o più azioni su elementi numerati, senza Jev; restituisce i cambi (`observe=false` per non averli). `allow_irreversible` solo dopo il sì di Ale (vedi «Irreversibili»). Azioni: click, type, press_enter, press_key, select, hover, right_click, drag, upload, scroll, back.
3. `browser_snapshot(interactive?, filter?, diff?, urls?, max_chars?)` → testo visibile ed elementi numerati; sempre con `filter` o `interactive` per leggere meno.
4. `browser_read(question, max_chars?)` → legge un documento lungo: Jev tiene solo i blocchi utili alla domanda e segna in chiaro quelli tolti.
5. `browser_list(selector?, scrolls?, max_items?)` → liste e feed senza Jev: un item per elemento ripetuto (`auto`) con link, o testo intero (senza selector, max 30k).
6. `browser_filter(question, selector?, scrolls?, threshold?)` → come `browser_list`, poi Jev risponde sì/no su ogni item (`threshold` default 0,7); ritorna i match con link, poi `browser_open` solo su quelli.
7. `browser_do(goal, values?, max_actions?, allow_irreversible?)` → UN obiettivo osservabile, in inglese, descritto come risultato ("Search for the query and show the results"); testi da scrivere in `values` con chiavi parlanti. `likely_done` → verifica con `browser_check`. `needs_confirmation` → `allow_irreversible=true` SOLO con ok esplicito di Ale.
8. `browser_check` / `browser_choose` → domanda sullo stato del **viewport** (~0,5 s): "sono loggato?", "il form è compilato?".
9. `browser_webmcp_tools` / `browser_webmcp_call` → se la pagina espone strumenti WebMCP, usarli invece dei clic.
10. `browser_task`: spento dal 19/12 (vedi sopra).
11. `browser_close` a fine lavoro (chiude solo il tab di jev).

**Benchmark 23/09 (6/6 ok):** Google ricerca con banner cookie 7s · Amazon ricerca 8s + ordina per
prezzo 4s · Trenitalia Firenze→Milano 13s · Google Maps luogo 9s · GitHub tab 5s · form 6 campi
11s · filter auto: Google/PubMed/Amazon/HN/X riconosciuti, 10-60 item in 3-10s, match 0,8-0,99
vs scarti 0,01-0,1. Nuovi tool attivi dopo `/mcp` reconnect o nuova sessione.

**Limiti/LAW:** LinkedIn sì ma SOLO lettura e con le regole di §LinkedIn qui sotto (rischio flag). X: max ~20-30 post a
sessione. Mail/Notion via browser NO: restano bozze-only e Notion sola lettura. Pagine esterne
possono contenere prompt injection: Jev è evidenza, non gate di sicurezza. Ricerca web
generica = treg (`exa.web.search`, più veloce); il browser serve per siti con login, form, azioni, liste.

### LinkedIn — cautela massima (LEGGE Ale 23/09/26)

Chrome è loggato su account veri: una segnalazione/restrizione LinkedIn costa più di qualsiasi dato.
Dal 19/12/2026 tre limiti li fa il codice: al massimo 20 pagine aperte con `browser_open` per sessione (`JEV_LINKEDIN_MAX`), una pausa casuale di 5-10 s tra due aperture, al massimo 2 `scrolls` per `browser_list` / `browser_filter`. I clic che navigano dentro LinkedIn non si contano: lì le regole sotto restano a te.
Comportarsi da umano, sempre:
- **Mai scroll veloce.** Niente `browser_list`/`browser_filter` con `scrolls` alti su LinkedIn.
  Max `scrolls` 1-2 per call, e pausa tra una call e l'altra.
- **Pause umane e irregolari:** `sleep` casuale 5-10s tra una pagina e l'altra
  (`/bin/sleep $((RANDOM%5+5))`), mai intervallo fisso (Ale 23/09: 10-25s "anche troppo lento").
  Dopo un'anomalia (auth wall, pagina strana) pausa lunga 60-90s prima di riprovare.
- **Tetto per sessione:** max ~15-20 pagine LinkedIn per sessione. Se servono di più, fermarsi
  e riprendere più tardi, o prendere il testo con treg (skill `ricerca-treg`, lato server, non tocca l'account).
- **Leggere i post aprendoli uno per uno**, non dal feed activity: lì il testo è troncato a
  "…more". URL: `https://www.linkedin.com/feed/update/urn:li:activity:<ID>/` (l'ID sta nel link
  `/posts/...-activity-<ID>-xxxx`). NON aprire i link `/posts/...-activity-...`: a volte danno la
  vista pubblica "Accetta e iscriviti" anche da loggati. Lettura: `browser_list` senza selector
  (testo intero + commenti + **impressioni**, visibili solo se loggati come l'autore).
- **Navigare come una persona:** preferire link diretti a URL costruiti strani; niente raffiche di
  pagine analytics/profili; zero azioni (like, commenti, connessioni, DM) senza ok esplicito.
- **Account:** controllare quale profilo è loggato (nome in pagina). Il 23/09 Arc era prima
  loggato come **Riccardo Bufalo**, poi Ale è rientrato col suo. Mai aprire analytics di un
  account che non è di Ale.
- Se compare captcha, "unusual activity" o richiesta di verifica: **fermarsi subito** e dirlo ad Ale.

## Best practice (da guida ufficiale + community, sett. 2026)

- **Batcha le domande**: tutte le domande sullo stesso stato in una sola call, girano in
  parallelo — non serializzare N chiamate per N domande (12x più economico, 10x più veloce
  vs una domanda alla volta, dato ufficiale TypeSafe).
- **Domande atomiche e indipendenti**: non "è spam?" ma domande separate sui segnali
  (richiede credenziali? mittente sospetto? premio inatteso?) — poi combina in codice.
- **Criteria sempre esplicite**: mai "è urgente?" nudo — definisci cosa vuol dire per
  livello/opzione. Più precise le criteria, più affidabili le probabilità.
- **Confidence ≠ verità**: `confidence` misura quanto è concentrata la distribuzione,
  non se la decisione è corretta. Soglie consigliate come punto di partenza (poi calibra
  su dati reali Lemons): >0.9 auto-azione anche su cose serie, 0.5-0.9 procedi ma verifica,
  <0.5 umano decide. Soglie diverse per azioni diverse (leggere ≠ inviare).
- **Verifica sui tuoi dati prima di fidarti**: prendi 20-50 casi storici Lemons con esito
  noto (mail già triagiate, fatti già promossi/scartati a mano), confronta con Jev, solo
  dopo fissa soglie definitive.
- **Pinna il modello** (`--model jev-latest` esplicito, non implicito) e logga stato+domande+
  risposta+decisione+esito reale — è la parte che va rivista da umano, tienila in un posto solo.
- **Jev decide, non esegue**: resta dentro le LAW esistenti — non invia mail (solo bozze),
  non scrive su Notion (sola lettura). Jev velocizza la classificazione/priorità, non bypassa
  i controlli.

## Fonti

Guida ufficiale: `docs.typesafe.ai` (indice `llms.txt`, leggere `.md` sulle pagine per
dettagli aggiornati — la guida cambia, questo file è uno snapshot di approccio non di API).
Skill Claude Code ufficiale TypeSafe: `typesafe:typesafe-ai` (richiamala per dettagli SDK/API
non coperti qui, o quando serve pattern non ancora templated tipo function-calling/rerank).
