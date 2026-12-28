---
name: ricerca-treg
description: Ricerca di dati esterni e dal web con treg per Lemons, prima di ogni altro strumento (WebSearch, firecrawl, tavily, web-scout). Copre notizie e deal; persone (LinkedIn, ruoli, email, telefono, decisori, intro); aziende e competitor; investitori e round; ospedali e cliniche; articoli, trial, brevetti; social listening; keyword e SEO; leggere una pagina o un sito; e i modelli che generano immagini, video, voce e musica. Usare anche se treg non viene nominato, a «cerca», «trova», «chi è», «chi lavora a», «direttore sanitario di», «email di», «contatti di», «notizie su», «competitor», «investitori», «round di», «studi su», «paper», «su LinkedIn», «ospedali a», «genera un'immagine», «fai un video», quando la risposta sta fuori da Lemons. NON per cose interne (posta, vault, call, calendario, Linear, file), che sono della skill `cerca`.
---

# Ricerca con treg: lo strumento giusto per ogni ricerca

(Ale, 28/10) "usiamo sempre treg"; "in base alla ricerca si possono usare tool diversi"; "ogni volta che c'è una ricerca specifica va letta la documentazione e si usano gli strumenti più idonei".

## Procedura (ogni volta)

1. **Che ricerca è?** Notizie, persone, LinkedIn, aziende e competitor, investitori, ospedali, clinica e scienza, marketing e social, pagina o sito. Una richiesta può contenerne più di una: per esempio "contatti del primario X" = persona su LinkedIn, poi email.
2. **Leggi la mappa Lemons**, solo la §2:
   `sed -n '/^## 2\./,/^## 3\./p' ~/ceo-vault/_system/current/TREG.md`
   Lì ci sono gli strumenti scelti e provati per noi, con il costo vero e le trappole (es. i post LinkedIn si cercano in inglese).
3. **Non c'è nella §2?** Cerca nell'indice completo (si cerca con grep, non si legge tutto):
   `grep -i "<parola>" ~/ceo-vault/_system/current/TREG_CATALOGO.md | head -20`
   Poi, se serve, la ricerca dal vivo: `catalog_search` (MCP) o `treg catalog search "<il lavoro a parole>"`. Il catalogo cambia ogni settimana.
4. **Prima di chiamare: `catalog_get <id>`** per i parametri, il prezzo e i fornitori alternativi con la loro affidabilità. Scegli in quest'ordine: i dati che hai in mano (nome e dominio, o URL LinkedIn), poi l'affidabilità misurata (`works` su un campione grande), poi il prezzo.
5. **Una chiamata piccola, poi si scala.** Controlla il risultato e il costo addebitato (`cost_usd` via MCP, `_treg.charged_micro` dalla CLI) prima di ripetere su molti elementi.
   5.1. Sugli strumenti instradati (`treg.*`) metti sempre l'header `X-Treg-Route-Max-Cost`: fanno pagare anche i fornitori che mancano.
   5.2. Per un ciclo su molti elementi o per una generazione (immagini, video, voce): **costo totale previsto ad Ale e aspetta l'ok**.
   5.3. Dopo un timeout, ripeti con lo stesso `Idempotency-Key`.
   5.4. Un 4xx è colpa della richiesta: si corregge, non si cambia fornitore. Un 429 o 5xx: fornitore successivo, e dillo.
6. **Pulisci e cita.** Molti risultati simili (liste di persone, post): filtrali con Jev (skill `jev-decisions-lemons`). Ogni fatto con il suo link e la data vera; ciò che non è nella fonte non si scrive.
7. **Impara.** Se uno strumento è andato molto meglio o peggio di quanto dice la §2, o ne hai trovato uno nuovo utile a Lemons, aggiorna la riga in `TREG.md` §2 e aggiungi una riga al suo Changelog con l'ora vera (`date`). Se `TREG_CATALOGO.md` ha più di 30 giorni o un id non risponde più: `python3 ~/ceo-vault/_system/tools/treg_catalogo.py`.

## Come chiamare
1. **Claude Code**: MCP `mcp__treg__catalog_search`, `mcp__treg__catalog_get`, `mcp__treg__call` (lo strumento da chiamare va nell'argomento `endpoint_id`, i parametri in `params`: con altri nomi dà errore, 11 volte in un mese), `mcp__treg__balance`. Per molte chiamate da script: `treg --json call <id> --data '{...}'` (CLI), una riga JSON per risposta.
2. **Codice dei job**: `fonti.treg("<id>", body, query=...)` in `~/ceo-vault/_system/tools/fonti.py` (chiave `TREG_HERMES_TOKEN`, conto del team lemonsintheroom). Per le notizie con testo `fonti.exa()`.
3. Guida ufficiale di treg: `references/treg.md` accanto a questo file (errori, soldi, header; per immagini, video, voce e musica la sezione «Generate video, images, voice or music»). Segnali d'acquisto e candidati: `lead-signals` e `recruit`, spente, leggibili sul Mac in `~/.claude/skills_spente/`.

## Regole di Lemons che valgono anche qui
1. **Mai pubblicare né inviare**: niente `linkedin.user.post.create`, niente mail. Solo bozze, e Ale invia.
2. Un'email trovata non è verificata finché `verified` non è `true`: verifica (`treg.people.email.verify`, gratis) prima di metterla in una bozza.
3. Dati di persone solo per il lavoro chiesto. Non si salvano liste di contatti fuori dal posto indicato da Ale.
4. Saldo basso (`balance` sotto $2) o 402 `insufficient_balance`: dirlo ad Ale (`treg topup`). Intanto usa gli strumenti gratis (TinyFish, `treg.web.extract`, `treg.web.search.publications`).
