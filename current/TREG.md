# treg: ricerca web e dati esterni | Created: 2026-10-28 | Owner: Alessandro Napoli

> **Cos'è.** Dal 28/10/2026 ogni ricerca web (job su Filip, Hermes, Claude Code) passa da **treg** (treg.to), un catalogo di oltre 4.000 API a pagamento per chiamata, con un solo conto. Ale: "usiamo sempre treg". Exa diretto è spento (dal 03/12 anche la chiave e il lanciatore MCP sono tolti): i crediti erano finiti il 27/10, consumati dalla campagna investitori (vedi Changelog). Exa resta il motore principale, ma preso tramite treg.
> **Come si usa (Ale 28/10: "ogni volta che c'è una ricerca specifica va letta la documentazione e si usano gli strumenti più idonei").** Ogni ricerca passa dalla skill **`ricerca-treg`** (Claude Code su megamac e Filip; in Hermes è la skill `ceo-vault/treg`, richiamata dal SOUL; l'agente `web-scout` la segue). La procedura: che ricerca è → §2 qui sotto → se manca, l'indice completo `TREG_CATALOGO.md` (113 piattaforme, 1.227 funzioni, si cerca con grep) o `catalog_search` → `catalog_get` → una chiamata piccola → si scala → si aggiorna la §2 se si è imparato qualcosa.
> **Conto:** team `lemonsintheroom` (dal 03/12/2026; il vecchio `my-team-973` non si usa più: se `treg balance` lo nomina, la CLI è sul conto sbagliato e si rifà `treg login --token` con `TREG_HERMES_TOKEN`). Saldo: `treg balance`. Ricarica: `treg topup` (anche automatica). Il guardiano `salute` avvisa su Telegram sotto i $2.

## 1. Come è montato

| Chi | Come chiama treg | Token | Tetto |
|---|---|---|---|
| Job su Filip (brief, ricerca-temi, radar, agente SALAK) e guardiano `salute` | HTTP, `fonti.treg()` in `tools/fonti.py`; CLI `treg balance` | dal 03/12 solo `TREG_HERMES_TOKEN` (conto nuovo) | |
| Hermes (Telegram, Mattermost) | MCP `treg` (`mcp_env.sh treg` + `mcp-remote https://treg.to/mcp/`), skill `ceo-vault/treg` | `TREG_HERMES_TOKEN` in `_system/.env` (dal 03/12: chiave API del team `lemonsintheroom`, la stessa di Claude Code) | |
| Claude Code (megamac e Filip) | MCP `treg` (`~/.claude.json`) e CLI `treg`; skill `treg`, `web-access` | chiave API `treg_…` del team `lemonsintheroom` (`TREG_HERMES_TOKEN`) ovunque: header MCP in `~/.claude.json` (megamac dal 03/12, Filip dal 10/12) e CLI `treg` (megamac e Filip dal 10/12, `treg login --token`) | nessuno |

- Il tetto è sul numero di chiamate, non sui dollari: 300 ricerche Exa sono al massimo circa $2 al giorno. È la protezione che mancava con Exa (la campagna ne ha fatte circa 7.100 in 6 notti).
- Ogni chiamata e il suo costo stanno sul conto treg per token: `treg calls`, `treg audit`, dashboard Activity. Non serve un registro nostro.
- Rotazione di un token agente: `treg org agent-new <nome>` di nuovo (il vecchio muore), poi riscrivere la riga in `.env`. Per Hermes poi `hermes gateway restart`. Revoca: `treg org agent-rm <nome>`.

## 2. Quale strumento per quale ricerca

Il catalogo ha 113 piattaforme (`treg catalog` le elenca, `treg catalog <piattaforma>` ne mostra le funzioni). Qui ci sono quelle che servono a Lemons. ✓ = provato il 28/10 su un caso vero, con il costo reale addebitato. Gli id cambiano: se uno non risponde, `catalog_search` con il lavoro a parole.

**Notizie, web, pagine**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Notizie e fatti con data e testo (brief, temi, radar) | `exa.web.search` ✓ | $0,007 fino a 10 risultati, testo compreso | default; nel codice `fonti.exa()`. Parametri `category`, `startPublishedDate`, `contents.text`/`highlights` |
| Notizie o web gratis | `tinyfish.web.search(.news)` ✓, `treg.web.search(.news)` | gratis | date spesso relative ("9 hours ago"); 04/11: via MCP `tinyfish.web.search` dà 400 senza il parametro query `domain_type`; riserva automatica di `fonti.exa()` |
| Risultati Google come li vede Google (organici, News) | `treg.google.serp.organic`, `treg.google.serp.news` | $0,00015 | |
| Leggere una pagina | `treg.web.extract` + `X-Treg-Route-Prefer: tinyfish` | circa $0,001 (26/11: addebitati $0,00099 a pagina, non più gratis) | fino a 10 URL insieme: `tinyfish.web.fetch`; restituisce il testo due volte (output e raw), pagine lunghe pesano |
| Campi precisi da una pagina (prezzi, nomi, date) | `treg.web.extract.structured` | $0,01 | `url` più `schema` o `instruction` |
| Tutte le URL di un sito | `treg.web.map` | $0,001 | con `q` le ordina per tema |
| Gare, aggiudicazioni, affidamenti diretti (chi compra, quanto, chi vince) | **non treg**: API ufficiali gratuite, `tools/kc_gare.py` (`kc-gare anac` / `ted` / `docs`) ✓ | gratis | 11/12: ANAC pubblicità legale risponde in 0,3 s con CIG, importo e aggiudicatario; Tendios e simili rivendono questi dati (dettaglio `KNOWLEDGE_CENTER.md` §8) |
| Avviso quando cambia una pagina (pagina bandi, listino di un competitor) | `crawl4ai.watch.create` | gratis | da provare |

**Ricerca clinica e scientifica (MDR, studi, bandi di ricerca)**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Articoli scientifici | `treg.web.search.publications` ✓ | gratis | ha trovato studi 2026 (Pediatrics, Frontiers) su VR in oncologia pediatrica |
| Google Scholar, brevetti | `google.serp.scholar`, `google.serp.patents` | centesimi | |
| arXiv | `crawl4ai.research.search.papers` | $0,00015 | |
| Trial clinici | ClinicalTrials.gov diretto (gratis, già nel radar); `valyu.health.trials.search` | $0,05 | treg solo se serve la ricerca semantica |

**LinkedIn: ospedali, investitori, competitor**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Persone per ruolo e luogo (es. "Direttore Sanitario", Italia) | `harvestapi.linkedin.profile.search` ✓ | $0,002 a pagina, anche vuota | filtri `title`, `location`, `currentCompany`, `keywordsCompany`, `school`; 03/12: `currentCompany` vuole lo slug LinkedIn esatto (sbagliato = 400 gratis), si trova con `harvestapi.linkedin.company.search` ($0,002); con slug giusto nomi veri e URL, 10 a pagina |
| Un profilo | `treg.linkedin.user.profile` | $0,0012 | |
| Cosa pubblica una persona (investitore, primario) | `harvestapi.linkedin.user.posts` ✓ | $0,001 addebitato (il catalogo dice $0,004) | 11/12: 215 profili, 4 errori; `profilePublicIdentifier` oppure `profile` con l'indirizzo intero per gli id opachi `ACw…`; `postedLimit=month`; i rilanci senza parole hanno `header.text` «reposted this» e autore diverso. Quello instradato `treg.linkedin.user.posts` prova prima crawl4ai (riesce 3 volte su 4) |
| I commenti che una persona ha scritto (anche Ale) | `harvestapi.linkedin.user.comments` ✓ | $0,001 | 50 a pagina, con il post sotto cui stanno, like e risposte; lo usa il radar dei commenti per gli esiti |
| Il profilo di una persona da nome e azienda | `harvestapi.linkedin.profile.search` con `search=<nome azienda>` ✓ | $0,001 | 11/12: 19 su 20 trovati al primo colpo |
| Post per parola chiave | `scrapecreators.x.v1-linkedin-search-posts` ✓ | $0,0019 | passa dall'indice di Google: in italiano non ha trovato niente, in inglese sì; `date_posted` |
| Chi commenta o mette like a un post (segnali d'interesse) | `treg.linkedin.post.comments`, `treg.linkedin.post.reactions` | $0,0015 | skill `lead-signals` |
| Pagina di un'azienda | `treg.linkedin.company.profile` ✓ | $0,001 | dipendenti, follower, sede |
| Post di un'azienda (competitor) | `harvestapi.linkedin.company.posts` ✓ | $0,004 | 17/11: 50 post con like, commenti, autore in una chiamata (`companyUniversalName`); tikhub ($0,001) restituisce spesso liste vuote |
| Dipendenti di un'azienda | `justoneapi.x.linkedin-get-company-employees-v1` | $0,03 | |
| Annunci di lavoro (chi assume sta crescendo) | `crawl4ai.linkedin.search.jobs` ✓ | $0,00045 | 03/12: fino a 60 annunci per chiamata con descrizione intera (file da 100-200 KB: salvare e filtrare con jq); la query col nome dell'azienda dà anche altre aziende, filtrare sul campo `company`; `posted: month` funziona |
| Pubblicità LinkedIn di un competitor | `scrapecreators.x.v1-linkedin-ads-search` | $0,0019 | |
| Pubblicare un post | `linkedin.linkedin.user.post.create` | — | **mai** senza l'ok di Ale, come per le mail |

**Persone e contatti**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Liste di persone per ruolo, azienda, paese | `treg.people.search` ✓ | circa $0,001 | qualità mista: su "Direttore Generale, ospedale pediatrico" ha trovato Derrico (OPBG) insieme a profili fuori tema. Va filtrata (Jev) |
| Decisori di un'azienda o di un ospedale | `blitzapi.people.waterfall-icp` ✓ | $0,0005 a persona, vuoto gratis | serve l'URL LinkedIn dell'azienda (trovarlo con Exa `includeDomains: linkedin.com`); `cascade` di titoli FR+EN (Directeur commercial → CEO/Président). 28/10: nomi veri + URL su 7 distributori FR su 7. `harvestapi.linkedin.profile.search` con solo `keywordsCompany` dà profili anonimi |
| Email di lavoro | `treg.people.email.find` ✓ + `X-Treg-Route-Verify: true` | $0,0005–0,005 | trovata ≠ verificata; si scrivono solo bozze |
| Verificare un'email | `treg.people.email.verify` | gratis | |
| Telefono | `treg.people.phone.find` | centesimi | una linea attiva non prova che il numero sia di quella persona |
| Profilo completo da un URL LinkedIn | `treg.people.enrich` | da $0,0005 | |
| Strada calda per arrivare a una persona | `village.people.intro_paths` | $0,10 | serve collegare la rete LinkedIn di Ale a Village: da decidere |

**Aziende, competitor, investitori (fundraising)**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Scheda di un'azienda | `treg.companies.enrich`; con round e investitori: `getleadsio.companies.enrich` ✓ | da $0,0005; $0,0009 | 18/12 su HypnoVR: `getleadsio` con `domain` dà scheda, round con nomi degli investitori e fonte, andamento dei dipendenti a 1-60 mesi, in una chiamata; un round doppio da togliere a mano; non sa di procedure d'insolvenza (per quelle registri: BODACC, pappers) |
| Aziende simili (competitor nuovi, fondi simili) | `treg.companies.similar` | $0,009 | |
| Competitor di un sito su Google (chi esce sulle stesse ricerche) | `serpstat.google.domain.competitors` ✓ | $0,0005 a riga | 18/12 su hypnovr.io, `se: g_fr`, `size: 10` ($0,005): primi tre giusti (Lumeen, Social Dream, Healthy Mind), poi rumore (Google, Samsung): tenere solo `relevance` sopra 5; corpo JSON-RPC con `method: SerpstatDomainProcedure.getOrganicCompetitorsPage`, `params`, `id` |
| Notizie su un'azienda | `treg.companies.news` ✓ | $0,01 a listino, **$0,045 addebitati** | il primo fornitore ha mancato ed era a pagamento: sempre `X-Treg-Route-Max-Cost` |
| Round di un'azienda (es. XRHealth) | `aviato.companies.funding_rounds` ✓ | $0,01 | 6 round di XRHealth dal 2016 |
| Round per settore, data, taglia o investitore (chi ha raccolto nel digital health, cosa ha fatto un fondo) | `fundable.deals.search` ✓ | **$0,06 a riga** | 18/12 su HypnoVR: per una sola azienda non conviene ($0,18: `fundable.companies.search` per l'id + 2 round; ne mancava uno su 3, investitori solo come id, «active» con l'azienda in redressement): lì `getleadsio.companies.enrich` o `aviato.companies.funding_rounds`. Resta da provare per la ricerca di mercato (filtri `deal`, `company`, `investors`); `page_size` di base 10 = $0,60: metterlo sempre basso |
| Posizioni aperte di un'azienda dalla sua bacheca (competitor che assume) | `ashby.companies.jobs`, `greenhouse.companies.jobs`, `lever.postings.list` | gratis | da provare (18/12); serve il nome della bacheca (ultima parte dell'URL dei lavori); risponde con tutta la bacheca, file grande: salvare e filtrare; senza sapere la bacheca `treg.companies.jobs` (instradato) |
| Round recenti in Europa | `getleadsio.companies.funding.feed` ✓ (`region=EU`, `since`) | gratis | |
| Investimenti fatti da un fondo | `aviato.companies.outbound_investments` | $0,01 | chi ha investito nei competitor → investitori da studiare |
| Portafoglio di VC e acceleratori | `predictleads.portfolio_companies` | $0,04 a riga | |
| Partner, clienti, investitori collegati | `predictleads.companies.connections` | $0,04 | |

**Ospedali e luoghi**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Ospedali e cliniche di una città | `treg.google.serp.maps` ✓ (`country: it`, `language: it`) | $0,00015 | indirizzo, telefono, sito, voto |
| Recensioni Google di un ospedale | `treg.google.maps.reviews` | $0,00015 | |

**Marketing e competitor**

| Ricerca | Strumento | Costo | Note |
|---|---|---|---|
| Pubblicità Meta di un competitor | `meta-ad-library.meta-ads.library.search` | gratis | |
| Pubblicità Google | `google.ads.transparency` | centesimi | |
| App dei competitor e recensioni | piattaforme `app-store`, `google-play` | centesimi | |
| Social listening (X, Reddit, YouTube) | `catalog_search "x search posts"`, `"reddit subreddit posts"`, `"youtube search videos"` | centesimi | skill `web-access` |
| Parole chiave e volumi | `treg.google.keywords.volume`, `treg.google.keywords.trends` | $0,0012–0,0018 | |
| Immagini, video, voce, musica | `image-gen`, `video-gen`, `voice-gen`, `music-gen`; skill `make-ugc` | da centesimi a dollari | costo previsto ad Ale prima |

**Cosa manca**: gare e bandi pubblici (TED, ANAC, gare regionali). Il 28/10 l'abbiamo chiesto a treg (`catalog request`). Intanto si usano ricerca web e fonti dirette (TED è già nel radar).

**Come si combinano.** treg trova, Jev filtra (sì/no, pertinenza, come nel radar), Gemini o Claude scrivono solo dalle fonti (`fonti.py`). Esempio per un ospedale: `treg.google.serp.maps` → `harvestapi.linkedin.profile.search` con `currentCompany` = l'ospedale → Jev tiene i ruoli giusti → `treg.people.email.find` con verifica → bozza.

**Cosa abbiamo imparato dalle prove del 28/10:**
- Exa via treg: 12 risultati su 12 nella finestra di date, testo da circa 3.000 caratteri, 1 s. TinyFish è gratis ma ha date relative. You.com costa $0,005 e ha date meno precise. Perplexity fast costa $0,001 ma non filtra per data (escono articoli del 2024). Da qui: Exa primo, TinyFish riserva.
- Le chiamate instradate fanno pagare anche i fornitori che mancano: notizie azienda $0,045 contro $0,01 a listino, email $0,005 contro $0,0005. Sempre `X-Treg-Route-Max-Cost`.
- I 9 casi provati sono costati $0,06 in tutto.

## 3. Regole d'uso
- **Prezzo prima**: `catalog_get` (MCP) o `treg catalog get <id>`. Per un ciclo su molti elementi o per una generazione: costo totale previsto ad Ale, poi si somma `X-Treg-Cost-Micro` e ci si ferma prima del tetto concordato. `X-Treg-Route-Max-Cost` vale per una chiamata, non per il ciclo.
- **Errori**: un 4xx è colpa della richiesta, si corregge e non si riprova con un altro fornitore. 429 e 5xx: fornitore successivo. 402 `insufficient_balance`: saldo finito (i job passano da soli a TinyFish).
- **Ripetere senza pagare due volte**: dopo un timeout si ripete con lo stesso header `Idempotency-Key`. La stessa domanda rifatta dal team costa il 10% (`X-Treg-Cache: hit`).
- **Strumenti instradati** (`treg.web.search`, `treg.web.extract`, `treg.people.*`): treg sceglie il fornitore e passa al successivo se uno fallisce. Un fornitore preciso si nomina solo quando servono i suoi parametri: per noi Exa (date e testo).
- Gli id del catalogo cambiano ogni settimana: cercare (`catalog_search`), non ricordare.
- Recensione facoltativa di una chiamata utile: `treg review <call_id> useful`.

## 4. Possibili prossimi passi (servono decisioni di Ale)
- **Ricarica**: al 28/10 resta il credito promozionale ($0,76 di $1). Con l'uso di oggi servono circa $3-8 al mese (job più sessioni). Consigliata la ricarica automatica (`treg topup`).
- **Le nostre chiavi su treg** (`treg connections connect --provider <x>` oppure `treg scan` → `treg upload --select`): Hunter, Tavily, Firecrawl, Apify. Così le chiamate a quei fornitori usano le nostre chiavi e non pagano treg. Le chiavi però finiscono sui server di treg (cifrate, sola scrittura): serve l'ok di Ale.
- **Token di Ale da ruotare** (aperto dal 28/10; il 28/10 un pezzo è comparso in chiaro in un log di sessione): nuovo `treg login`, poi aggiornare l'header `Authorization` dell'MCP treg in `~/.claude.json` su megamac e Filip.
- Skill treg già installate sul megamac: `lead-signals` (segnali d'acquisto), `recruit` (candidati da un annuncio), `make-ugc` (video UGC). Si usano su richiesta.

## Changelog

> Voci fino al 10/12/2026: `_system/_archive/changelog/current_TREG_changelog_fino_al_2026-12-10.md`.

- **2026-12-18 08:47** — Prova del giro Company API su HypnoVR ($0,27 in 10 chiamate): §2 aggiornata con gli esiti (scheda con round `getleadsio.companies.enrich` ✓, `fundable` non conviene su una sola azienda, competitor SEO `serpstat` ✓). Senza riga perché di poco valore per noi: tecnologie del sito `predictleads.companies.technology_detections` ($0,04, solo plugin del sito), pubblicità LinkedIn `harvestapi.linkedin.ads.search` (vuoto, $0,0008 addebitati lo stesso), decisore `anymailfinder.people.decision_makers` ($0,04, CEO giusto con email valida: più caro di `blitzapi`), lavori `treg.companies.jobs` (vuoto, gratis), Trustpilot (nessuna pagina, gratis).
- **2026-12-18 08:45** — Letta la pagina di lancio Company API (treg.to/company-api): nessuno strumento da sostituire, due righe nuove «da provare» in §2 (`fundable.deals.search` per i round per settore e investitore, bacheche lavoro gratis Ashby/Greenhouse/Lever). `TREG_CATALOGO.md` rigenerato (era del 28/10): 121 piattaforme, 1.303 funzioni.
- **2026-12-11 23:32** — Riga nuova in §2 per le gare: fonti ufficiali ANAC e TED con `kc_gare.py`, gratis; Tendios (rivenditore, pagina pubblica senza vincitore) solo come spia.
- **2026-12-11 19:47** — Radar dei commenti LinkedIn (`MARKETING/LINKEDIN/RADAR/README.md`, script `tools/radar_commenti.py`): tre righe nuove in §2 (post, commenti e ricerca per nome con HarvestAPI, tutte a $0,001 vere). Spesa del primo giorno circa $0,26. Dalla CLI i parametri di un GET vanno uno per `--query chiave=valore`, non in JSON.