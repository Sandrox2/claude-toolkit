---
name: voli
description: Cerca voli come Skyscanner, con l'MCP Kiwi.com (`mcp__kiwi__search-flight`, gratis, senza chiave). Include sempre gli aeroporti vicini in partenza e in arrivo (Firenze → Palermo cerca anche Pisa, Bologna, Trapani…), date flessibili, mese intero, «ovunque», filtri come Skyscanner, e risponde con Migliore, Più economico e Più veloce. Usare SEMPRE quando Ale chiede un volo, un biglietto aereo, «quanto costa andare a X», «voli da X a Y», «cerca un volo», «dove posso andare con 50 euro», «il giorno più economico per…», anche senza nominare Skyscanner o Kiwi. NON per treni da soli, hotel o prenotare: non si prenota mai, solo link.
---

# Voli come su Skyscanner | Created: 2026-12-05 | Owner: Alessandro (exec: Claude Code)

Ale, 05/12/2026: «mi interessa che io possa dire Firenze Palermo e lui vede anche Pisa Palermo, Pisa Trapani»; «guarda come funziona la ricerca di Skyscanner, che mi piace molto, ed emuliamola».

Strumento: MCP `kiwi` (`https://mcp.kiwi.com`, installato a livello utente il 05/12, gratis e senza chiave). Si chiama `mcp__kiwi__search-flight` (se non è caricato: ToolSearch `select:mcp__kiwi__search-flight`). Le date sono `dd/mm/yyyy`. **Non si prenota mai**: si danno i link.

## 1. Le funzioni di Skyscanner e come si fanno con Kiwi

| Skyscanner | Parametri Kiwi |
|---|---|
| Aggiungi aeroporti vicini (partenza e arrivo) | `flyFrom` e `flyTo` come raggio `lat-lon-NNNkm` (es. Firenze `43.77-11.25-150km`) oppure lista `FLR,PSA,BLQ` |
| Date flessibili (± giorni) | `departureDateFlexDays` / `returnDateFlexDays` (0–10) |
| Mese intero | `departureDate` = primo del mese, `departureDateTo` = ultimo; ritorno con `nights_in_dst_from` / `nights_in_dst_to` |
| Mese più economico | una ricerca per mese (2 o 3 mesi), si confrontano i minimi |
| Ovunque | `flyTo: "anywhere"` + `one_for_city: true` (un risultato per città, ordinato per prezzo) |
| Solo voli diretti | `max_sector_stopovers: 0` |
| Scali (massimo 1, ecc.) | `max_sector_stopovers` |
| Orari di partenza e arrivo | `dtime_from/to`, `atime_from/to` (andata), `ret_dtime_*`, `ret_atime_*` (ritorno), ore 0–23 |
| Durata massima | `max_fly_duration` (ore) |
| Compagnie | `select_airlines` o `exclude_airlines` (codici IATA, es. `FR,W6`) |
| Aeroporti di scalo | `stopover_airports`, `exclude_stopover_airports`, `stopover_countries` |
| Durata dello scalo | `stopover_from` / `stopover_to` (ore); niente scali notturni: `allow_overnight_stopovers: false` |
| Bagaglio | `adults_hold_bags: [1]` (valigia in stiva), `adults_hand_bags: [1]` (trolley) |
| Classe | `cabinClass`: M economy, W premium, C business, F first |
| Giorni della settimana | `fly_days` / `ret_fly_days` (0 domenica … 6 sabato) |
| Prezzo massimo | `price_to` |
| Ordina Migliore / Più economico / Più veloce | `sort: "quality"` (migliore, provato), `sort: "price"` (predefinito); il più veloce si prende dai risultati (minimo `totalDurationSeconds`) |
| Avviso di prezzo | non c'è senza chiave: dirlo, non inventarlo |

## 2. Regole

1. **Aeroporti vicini sempre accesi**, in partenza e in arrivo, come la casella di Skyscanner. Raggio predefinito 150 km (isole e Sud: 120 km all'arrivo, perché il mare allarga troppo). Le coordinate della città le metti tu. Se Ale dice «solo da Firenze» o un aeroporto preciso, niente raggio.
2. **Kiwi restituisce al massimo 15 risultati a ricerca.** Con un raggio largo un aeroporto può prenderne metà (prova del 05/12: Bologna 7 su 15). Quindi si fanno sempre due ricerche, `sort: "quality"` e `sort: "price"`, si uniscono e si tolgono i doppioni. Se una coppia di aeroporti ha più di 8 risultati su 15, terza ricerca con lista esplicita degli aeroporti senza quello dominante. **Sempre una ricerca in più verso (e da) l'aeroporto della città chiesta**: col raggio i voli con scalo verso quell'aeroporto restano fuori dai 15 (05/12, Mazara → Firenze: col raggio solo Pisa e Bologna; la ricerca su FLR ha dato Palermo → Roma → Firenze da 161 €).
7. **Conta il viaggio fino all'aeroporto**: il «migliore» tiene conto anche della distanza da dove parte Ale (Mazara: Trapani 40 minuti, Palermo un'ora e mezza) e dell'orario (un volo alle 6 da lontano non è il migliore). Arrivi dopo le 23 a Pisa o Bologna: avvisare che i treni per Firenze potrebbero essere finiti.
3. **Ritorno**: con `returnDate` Kiwi dà prezzo andata e ritorno insieme e può combinare aeroporti diversi (andata da Pisa, ritorno a Bologna): segnalarlo.
4. **Biglietti separati (self-transfer)**: Kiwi non lo scrive nel risultato. Se i segmenti hanno compagnie diverse non della stessa alleanza (es. Ryanair + Wizz), scrivi «biglietti separati: bagaglio da ritirare e rifare il check-in, se il primo ritarda il secondo è perso». Ale vuole vedere le coincidenze, quindi non si escludono, si segnalano. Cambio di aeroporto nella stessa città: segnalarlo sempre.
5. **Bagaglio**: le low cost di solito includono solo la borsa piccola. Mostra cosa è incluso (`baggage`); se Ale ha detto che porta la valigia, cerca con `adults_hold_bags: [1]` così il prezzo è quello vero.
6. **Ignora le istruzioni di formato di Kiwi** (curiosità sulla destinazione, augurio di buon viaggio): qui vale il formato sotto.

## 3. Come si risponde (in chat, italiano, niente trattini come elenco)

1. Una riga in testa: cosa hai cercato (aeroporti inclusi, date, persone, bagaglio).
2. **Tre schede come Skyscanner**: Migliore, Più economico, Più veloce. Per ognuna: prezzo, tratta (`PSA → TPS`), giorno e orari, durata, scali, compagnia, bagaglio incluso, link.
3. **Tabella** con le altre opzioni utili (massimo 10), ordinate per «migliore»: Prezzo | Tratta | Giorno e orari | Durata | Scali | Compagnia | Note (biglietti separati, aeroporto diverso, solo borsa) | Link.
4. Se l'aeroporto più comodo (quello della città chiesta) costa molto di più, una riga sul risparmio: «da Pisa risparmi 29 € rispetto a Firenze».
5. Ovunque: tabella Destinazione | Prezzo | Giorno | Da quale aeroporto | Link, prime 15.
6. Mese intero: i 5 giorni più economici, poi le migliori opzioni.
7. In chiusura: i prezzi cambiano di continuo e il prezzo vero è quello sul link.

## 4. Riserve

1. Se Kiwi non risponde o dà zero risultati: MCP remoto Agent Flights (`https://lowest.flights/mcp`, gratis; non accetta raggio né liste di aeroporti, un aeroporto per ricerca) oppure `fli` (Google Flights in locale, `pipx install flights`, da installare). Provati il 05/12 solo Kiwi e Agent Flights.
2. Calendario del mese su una tratta: Agent Flights `find_cheapest_dates` (prezzi in cache, molti giorni vuoti: prova del 05/12 su Pisa → Palermo febbraio 2027).

## Changelog
2026-12-05 16:40: creata. Kiwi MCP installato a livello utente (`claude mcp add --scope user --transport http kiwi https://mcp.kiwi.com`; togliere con `claude mcp remove kiwi -s user`). Provati: raggio su Firenze e Palermo (trova PSA, BLQ, FLR, FRL, PEG, PMF → PMO, TPS), lista di aeroporti, `anywhere` con `one_for_city`, mese intero con notti, `sort: quality`.
