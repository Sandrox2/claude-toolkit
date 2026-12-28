---
name: calendar-meet-lemons
description: Crea eventi su Google Calendar (calendario "Sandro 2.0" di Alessandro) con link Google Meet e invito via mail agli ospiti. Usa questa skill ogni volta che Alessandro chiede di fissare una call/meeting/riunione/appuntamento, creare un evento in calendario, invitare qualcuno a una videochiamata, o generare un link Meet, anche se non nomina esplicitamente "calendario" o "Google Calendar", es. "fissiamo una call con X domani alle 15", "manda un invito per un meet a Y", "prenota mezz'ora con Z giovedì". NON usare per leggere/consultare il calendario (usa gcal.py eventi), questa skill è solo per creare nuovi eventi con Meet.
---

# Call con Meet (Sandro 2.0)

## 1. Conferma, SEMPRE
Prima di creare, mostra ad Ale titolo, data e ora, durata (30 minuti se non detta) e invitati, e aspetta il suo ok. Anche se ha scritto «manda» o «invia» (Ale, 05/12). L'indirizzo dell'ospite si prende dalla sua ultima mail (`findmail.py`).

## 2. Un comando
```bash
python3 ~/ceo-vault/_system/tools/gcal.py crea "Call con Mario Rossi" 2027-01-12T10:00 2027-01-12T10:30 --meet --invita mario.rossi@esempio.it --ok
```
`--ok` si aggiunge solo dopo il sì di Ale del punto 1: senza, il comando non crea niente e lo ricorda.
`--invita` si ripete per ogni ospite; `--meet` crea il link e invita sempre anche Ale; `--nota "..."` e `--luogo "..."` facoltativi. Google manda l'invito via mail a tutti. Il comando stampa link Meet e destinatari: riportali ad Ale.

## Calendari del team
Ognuno vede e scrive solo sul suo (Ale, 16/12). La persona fa `gcal.py setup --calendario "<Nome>" --email <mail>` col proprio account Lemons; le call partono da info@, vanno sul suo calendario e invitano lei. Condivisi: Matte a matteo@, Berni a niccolo@, Leo a leonardo@, Emma a emma@, Tony a romagnosi@, Ricca a riccardo@. Ale condivide il calendario con `gcal.py condividi "<Nome>" <mail>` (i calendari si chiamano col solo nome), che chiede il login di info@ fatto con `gcal.py auth --admin`.

## Se non va
`invalid_grant` = login scaduto: `python3 ~/ceo-vault/_system/tools/gcal.py auth --link`, link in Safari, account info@. Inviti in spam: controllare SPF e DKIM del dominio, `_system/current/DOMINIO_POSTA_DNS.md`.
