---
name: radar-commenti
version: 1.1.0
author: Alessandro Napoli
license: MIT
description: Radar dei commenti LinkedIn. Trova i post freschi delle persone che contano per Lemons (ospedali esteri, investitori healthtech, player) e dà ad Ale 5 commenti pronti da incollare, nella sua voce. Funzione di Yugi. Usare quando Ale dice "radar", "radar commenti", "cosa commento oggi", "commenti linkedin", "dammi i commenti", "tieni attivo il profilo", oppure "aggiungi X al radar", "com'è andato il radar". NON per scrivere un post (regole in MARKETING/LINKEDIN/01_PLAYBOOK.md) né per cercare persone o post su LinkedIn (skill ricerca-treg). Non pubblica mai niente.
---

# Radar dei commenti LinkedIn

Doc: `~/ceo-vault/MARKETING/LINKEDIN/RADAR/README.md`. Il giro del mattino (tavola rotonda degli agenti alle 7:30, `_system/tools/radar_mattino.sh`, job `radar-mattino`, i commenti arrivano ad Ale) gira sulla macchina di `_system/sheets/HERMES_CASA.txt`, se il job è acceso (`hermes cron list`). Se Ale chiede «radar» dopo le 8, guarda prima se quelli di oggi sono già partiti (`~/tavola_rotonda/radar/<data>/_log/stato.log`) e non rifarli. Su LinkedIn scrive solo Ale: niente commenti, like o collegamenti fatti da noi, con nessuno strumento.

## Passi

1. Leggi la voce, ogni volta: `cat ~/ceo-vault/MARKETING/LINKEDIN/RADAR/VOCE.md`. Per cosa si dice di Lemons vale la sezione in testa a `~/ceo-vault/LEMONS.md`.
2. Lancia il giro (un comando; il primo della settimana scarica tutta la lista e dura un paio di minuti):
   ```bash
   python3 ~/ceo-vault/_system/tools/radar_commenti.py giro
   ```
   In testa stampa gli esiti: quante proposte Ale ha usato, quali ha cambiato, quali hanno reso. Poi fino a 12 candidati con il testo del post.
3. **Se negli esiti c'è una proposta «CAMBIATA da Ale»**: prima di scrivere, aggiungi in `VOCE.md` §4 una riga con la data e la regola che se ne ricava (cosa ha tolto, cosa ha aggiunto). È il modo in cui il radar impara.
4. Scegli 5 post. Vince quello su cui Ale ha una cosa vera da dire (`VOCE.md` regola 3), non il punteggio. Ordine a parità: ospedali esteri e distributori, poi investitori, poi player. Un post senza appiglio si salta, anche se è il primo. Meno di 5 buoni: se ne danno meno.
5. Scrivi i commenti secondo `VOCE.md`. Ogni fatto su Lemons o su Ale deve stare nel vault (`LEMONS.md`, `LEMONS_NARRATIVA.md` §5, i suoi post): se serve un fatto che non trovi, cambia tipo di commento (domanda o congratulazione).
6. Registra le proposte date, sempre, con `post_id` e `linkedin` copiati dai candidati:
   ```bash
   python3 ~/ceo-vault/_system/tools/radar_commenti.py registra <<'EOF'
   [{"post_id": "…", "post_url": "…", "linkedin": "…", "nome": "…", "gruppo": "…", "tipo": "domanda", "commento": "…"}]
   EOF
   ```
   `tipo`: `domanda`, `campo` (fatto di Lemons), `episodio`, `congratulazione`, `citazione`.

## Risposta ad Ale

Elenco numerato, una voce per commento, niente trattini:
1. riga 1: nome, ruolo e organizzazione, e in mezza frase perché conta;
2. riga 2: di cosa parla il post, quante ore fa, il link;
3. il commento in un blocco da copiare.

In fondo una riga: esiti (usate su proposte, se ce ne sono), spesa del giro, e quanti candidati hai saltato perché senza appiglio. Su Telegram niente tabelle.

## Altre richieste
1. «Aggiungi X al radar» / «togli X»: una riga in `LISTA.csv` (profilo cercato con `harvestapi.linkedin.profile.search`, $0,001; skill `ricerca-treg`), con gruppo, priorità e perché.
2. «Com'è andato il radar»: `python3 ~/ceo-vault/_system/tools/radar_commenti.py impara`; chi è attivo: `… lista`.
3. Una correzione di Ale a un commento («troppo lungo», «non direi così»): subito in `VOCE.md` §4, con la data.
4. Sotto il 40% di proposte usate dopo due settimane: dillo ad Ale in testa alla risposta (soglia in `README.md`).
