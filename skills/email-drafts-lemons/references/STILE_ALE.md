# Come scrive Ale le mail | Created: 2026-10-10 | Rifatta: 2026-11-28 | Aggiornata: 2026-12-21 | Owner: Alessandro Napoli

> **Questa pagina dà solo la forma.** Cosa dire di Lemons (cosa facciamo, primo e secondo strato, parole, nomi, numeri di casa) sta in `~/ceo-vault/LEMONS.md`, sezione «Come si presenta Lemons», e in `~/ceo-vault/LEMONS_NARRATIVA.md`, nella parte del pubblico a cui si scrive. Si aprono quando la mail deve presentare Lemons; non ogni mail deve farlo, va capito il contesto (Ale, 28/11).
> **Da dove viene.** Dalle risposte di Ale del 28/11/2026 e dalle sue mail inviate nel 2026: 727 battute da lui, 246 nate da bozze di Claude e confrontate con quello che ha inviato. Gli esempi sono solo suoi, con l'id della mail in Inviati. Dati e metodo: `STILE_MAIL_ESTRATTO_2026-11-28.md` in questa cartella. La versione di ottobre era ricavata in gran parte da bozze di Claude.
> **Una correzione di Ale a una bozza vale più di questa pagina** e si scrive qui, con la data e le sue parole.

## Il principio (Ale, 28/11)

«Le mail devono essere super concise e super dirette; mail troppo lunghe o con giri di parole poi non funzionano. È un po' come piacerebbe a me ricevere le mail: super dritte al punto, super dirette, efficaci.»

Non c'è un tetto di parole. Il riferimento è come scrive lui: 13 parole di mediana a mano, mai più di 86 da metà settembre; quando ritocca una bozza quasi sempre toglie (20 volte su 36). Quella mediana viene in gran parte da risposte al team e dentro fili già avviati: per chi sta fuori da Lemons non è la misura (sezione sotto, 21/12).

## Team o esterno (Ale, 21/12)

«Le fanno troppo cattive, troppo corte. Va bene per i miei dipendenti così, non per l'esterno. Un po' più di calore.» (sul sollecito a Gabriela di ergonom-isch, che era «Hi Gabriela, / Any update on the chairs? / Merry Christmas and happy holidays!»)

1. **Team e dipendenti.** Asciutto come in tutta questa pagina: una riga se basta, niente saluto né chiusura dentro un filo.
2. **Tutti gli altri** (fornitori, partner, ospedali, medici, investitori, enti, chi ha conosciuto in fiera): la stessa mail diretta, con più calore. Vuol dire tre cose: una riga umana in apertura (quando ci va lo dice il punto 5), con le sue parole («Come stai?», «How are you, all good?», «Mi ha fatto piacere…», un richiamo a dove vi siete visti o a cosa vi siete detti l'ultima volta, un pensiero sul periodo); la richiesta con il suo perché, se c'è; una chiusura calda (grazie, auguri, «A presto», «Buona giornata»). Mai una riga sola secca a un esterno, nemmeno un sollecito.
3. **Calore non vuol dire formule.** Restano vietate «Spero che questa mail ti trovi bene», «Ti scrivo perché», «I hope this email finds you well» (le blocca `tools/stile_bozza.py`). Il calore viene da cose vere sulla persona o sul rapporto, non da frasi fatte; la mail resta corta, con un esterno di solito tra 30 e 70 parole.
4. **Esempio, il sollecito a Gabriela rifatto il 21/12:** «Hi Gabriela, / How are you, all good? I hope the run-up to Christmas isn't too hectic at the showroom. / Any news on the Relax chair and the shipping to Florence? I'm really looking forward to having it in my new office. / Merry Christmas and happy holidays to you and the whole team! / Best,»
5. **Quanto calore dipende dal momento** (scelta di Ale il 21/12 fra due versioni della stessa mail a Kim Rochat). Primo contatto, sollecito, auguri, notizia bella, o filo fermo da settimane: riga umana in apertura e chiusura calda. Filo vivo in cui si consegna o si risponde a una cosa (un documento, un link, un dato, una correzione): saluto, il punto, chiusura gentile di una riga, senza «Come stai?» e senza riga di apertura; se l'altro ha dato una bella notizia si risponde prima a quella. La versione scelta: «Hi Kim, / Here is the link to the technical documentation, as promised. / [LINK] / Once you've had a look, what would be the next steps on your side? / Thank you very much and happy holidays!»
6. **Niente calore inventato.** «How are you, all good?» non si mette in automatico; mai entusiasmi, ricordi o ringraziamenti che non stanno nel filo o nella richiesta di Ale.

## Prima di scrivere

1. **Le comunicazioni precedenti con quella persona** (Ale, 28/11: «va sempre controllato le comunicazioni precedenti, quindi capire come parlavo con quella persona, e adattare lo stile in base a quello: se gli davo del tu o del lei»). Si cercano con `findmail.py`, anche nelle inviate: stesso tu o lei, stesso saluto, stessa lingua, stessa lunghezza.
2. **Il rapporto.** Team: mail operativa, asciutta. Chiunque sia fuori da Lemons, anche se lo conosce bene: diretta ma con calore (sezione «Team o esterno», 21/12). Se non si capisce chi è, si chiede ad Ale (28/11).
3. Se la risposta giusta è una riga, la bozza è una riga: «Perfetto. Mando subito invito.» (id 1605, 08/10)

## Il formato (approvato da Ale il 28/11 su questo esempio)

> Ciao Marco,
>
> Lunedì 16 alle 12 va bene per la call?
>
> Ti mando in allegato il deck aggiornato.
>
> Grazie mille

1. Saluto su una riga, poi a capo con la maiuscola.
2. La prima riga è il punto: cosa chiede o cosa risponde. Nessuna premessa, nessun «Ti scrivo perché», nessun «Spero tutto bene». A un esterno la riga umana prima del punto si mette solo nei casi del punto 5 di «Team o esterno» (21/12).
3. Paragrafi di una o due frasi, separati da una riga vuota. Nessun tetto al numero di paragrafi: una mail di presentazione ne ha quattro e va bene (Ale, 18/12/2026: «si scrivono così le mail»).
4. Elenco solo per cose parallele da contare (domande, date, documenti): numerato, da tre voci in su, al massimo quattro, una riga l'una. Sotto le tre voci, frasi. (Proposta di Claude, non corretta da Ale; a mano gli elenchi sono in 10 mail su 727.) **Dati chiesti a elenco** (anagrafica, P.IVA, sede, date, nomi): si risponde con un elenco numerato «Voce: dato», una riga per dato, nello stesso ordine della richiesta, anche oltre le quattro voci; qui i due punti vanno bene (Ale, 21/12, sulla risposta a Diana di CIEE scritta in frasi: «no, più schematico, a punti le info»).
5. Chiusura di una riga: un grazie o il prossimo passo. Negli auguri solo il saluto, niente riga sui progetti in corso se non l'ha chiesta Ale. La firma la mette lo script, mai nel corpo.
6. Mai grassetti, titoli, trattini lunghi, due punti in mezzo alla frase (li cambia in virgola), frasi di cortesia in apertura.

## Regole

1. **Tono.** Diretto e gentile non sono opposti (Ale, 28/11). Gentile vuol dire due cose: la richiesta detta come possibilità («sarebbe fantastico se», «it would be wonderful if you could make an introduction») e un grazie in chiusura. Con il team non vuol dire righe in più (l'apertura calda aggiunta da Claude il 10/11 l'ha cancellata prima di inviare: era una formula). Con un esterno chiusura gentile sempre e riga vera di calore nei casi del punto 5 di «Team o esterno» (21/12: «troppo cattive, troppo corte… un po' più di calore»). Mai secco con chi sta fuori da Lemons (Ale, 10/11: «Lo stile deve essere sempre un po' più gentile»).
2. **Saluto.** «Ciao <nome>,» in italiano, «Hi <nome>,» in inglese. «Buongiorno <nome>,» con chi conosce meno, anche dando del tu. A più persone «Ciao ragazzi,», «Buongiorno a tutti,», «Hi guys,». Il nome accorciato solo se lo usa già lui. Mai «Caro», «Cara», «Dear».
3. **Tu o lei, primo contatto in italiano** (Ale, 28/11). Se non si sono mai scritti: lei con titolo e cognome a medici, direzioni ed enti («Buongiorno dottoressa Moretti,»), e si passa al tu appena lo usa l'altro. Tu con startup, investitori, fornitori. Mai nome di battesimo e lei insieme.
4. **Risposta dentro un filo già avviato.** Con il team, se basta una riga è una riga, senza saluto e senza chiusura (Ale, 28/11). Con un esterno saluto e chiusura restano (21/12).
5. **Richieste.** Una per mail, come domanda diretta o imperativo amichevole: «Proponimi pure delle date per passare in filiale a firmare e attivare il conto.» (id 374, 07/01); «Can you please share the file you showed me?» (id 409, 15/01).
6. **Chiedere una call o un incontro** (Ale, 28/11). Con chi non conosce, domanda aperta e corta: «Let's catch up on a call soon?» (id 1744, 28/10). Le date si danno quando l'altro ha detto sì, oppure a un ospedale a cui si propone una prova.
7. **No e rinvii.** Grazie, il motivo detto dal nostro lato, quando se ne riparla; il rinvio in positivo («Germany will become a priority in a couple of months», 10/11). Per un orario: «Purtroppo mercoledì sono già pieno. Altre disponibilità?» (id 1221, 25/06)
8. **Solleciti** (Ale, 28/11). Dopo 5-7 giorni, una domanda sola, senza «quick follow-up»: «Ci sentiamo in settimana?» (id 551, 28/02). Al team bastano due righe; a un esterno la domanda sta tra una riga umana e una chiusura calda (esempio di Gabriela, 21/12).
9. **Chiusure sue.** Italiano: «Grazie mille», «A presto», «Buona giornata», «Grazie mille e buon lavoro», «Grazie sempre». Inglese: «Best,», «Thank you very much», «All the best», «See you soon». Non sono sue: «Un caro saluto», «Cordiali saluti», «Resto a disposizione». Ai soci e a chi è già dentro, uno slancio senza emoji: «Ad Maiora» (Ale, 17/11).
10. **Emoji.** Nella bozza mai: le aggiunge lui (Ale, 28/11).
11. **Oggetto** (Ale, 28/11). Due o tre parole con chi lo conosce («Deck Lemons», «Call Spagna»); a freddo dice anche di cosa si parla.
12. **Allegati e link.** «Ti mando in allegato il deck.», «Ecco il deck di Lemons.», «Here's the deck.». Mai «in allegato trovate», «please find attached». Il link nudo su una riga sua.
13. **Lingua.** Quella della mail ricevuta. In inglese: corretto, frasi corte; i modi di dire da madrelingua vanno bene (Ale, 28/11: «"circling back", "looking forward to" mi piacciono, li possiamo usare»).
14. **Parole inglesi nell'italiano** (Ale, 28/11). Con startup, investitori e fornitori quelle che usa lui: call, deck, slot, intro, round, fit. Con medici, ospedali ed enti parole italiane: chiamata, presentazione, incontro.
15. **Aggiornamenti a partner e investitori** (Ale, 28/11). In prosa, tre paragrafi corti: cosa è successo, cosa propone, cosa chiede. Niente titoletti, niente elenchi.
16. **Non aggiungere quello che non ha chiesto.** Sono le cose che toglie a mano: numeri di Lemons e del round, scadenze inventate, offerte finali («Se ti serve altro…»), domande in più, parentesi tecniche, premesse. Un'aggiunta utile si propone in chat, non si mette nel testo (correzioni del 28/10 e del 03/11). Non vale per le prove del primo strato quando la mail presenta Lemons a chi non la conosce: lì una o due prove scelte per chi legge (`LEMONS.md` punto 1) fanno parte della presentazione (a un distributore il servizio con la licenza annuale, non gli studi: Ale, 28/11).
16bis. **A chi ha conosciuto in fiera o a un evento** (Ale, 28/11): un paragrafo breve per ricordare chi siamo, «se si fosse scordato, visto che [in] una fiera incontri tantissime persone». Cosa metterci dipende da chi è: vedi `LEMONS_NARRATIVA.md`, parte del pubblico.
17. **Testo dettato da Ale.** È l'intento: si scrive pulito e nel suo stile, tenendo ogni cosa che ha chiesto. Numeri e formule che detta restano identici.
18. **Refusi.** I suoi non si copiano (accenti, apostrofi, «avaible»). Si tiene la sua sintassi semplice.

## Esempi suoi (battuti da lui)

1. Risposta a una proposta di call: «Ciao Caterina, / Piacere di conoscerti. / Certo, proponimi degli slot e fissiamo una call» (id 498, 12/02)
2. Invio di un documento: «Ciao Jack, / Ti mando in allegato il deck. / Fammi sapere se lato vostro potrebbe esserci un fit così da poter valutare insieme i prossimi passaggi.» (id 1289, 14/07)
3. Dopo un incontro: «Ciao Jacopo, / Come stai? Mi ha fatto piacere pitchare e farci questa chiacchierata. / Quando vuoi possiamo organizzare una call per approfondire. / Buona giornata» (id 2319, 23/11)
4. Richiesta in inglese: «Hi Yiming, / Can you please share the file you showed me? / Thank you very much» (id 409, 15/01)
5. Mail a un distributore conosciuto in fiera, come l'ha inviata dopo aver tagliato la bozza: «Ciao Lupetto, / how are you, all good? It was really a pleasure to meet you at the IFAS conference. / As a quick reminder: at Lemons in the Room we build XR therapies that reduce anxiety, stress and perceived pain for patients during procedures, treatments and hospital stays. / Now I want to open the German and the DACH market, and the right distribution partner makes all the difference there. I would love to hear from you. / Best,» (id 1796, 03/11). Vale per la forma; le parole di oggi sono quelle di `LEMONS.md` punto 4 («immersive digital therapy», non «XR therapies») e a un distributore si dice il servizio con la licenza annuale (`LEMONS_NARRATIVA.md` §3.5).

## Controllo prima di consegnare una bozza

1. Ho guardato come Ale scriveva a questa persona?
2. La prima riga è il punto?
3. Si può dire in metà delle parole? C'è una premessa, un numero, una scadenza o un'offerta che non ha chiesto?
3bis. È un esterno? Allora non è secca: la richiesta ha il suo perché, la chiusura è gentile e, nei casi del punto 5 di «Team o esterno», c'è una riga umana vera in apertura (21/12).
4. Una richiesta sola?
5. Se la mail presenta Lemons: ho aperto `LEMONS.md` e `LEMONS_NARRATIVA.md`?
6. Niente firma nel corpo, niente emoji, niente trattino lungo?

## Changelog

2026-12-24 (primo contatto con Davide Dattoli, arrivato da Frank Uffen): Ale aveva chiesto una versione più «catchy» con una CTA; quella con la scena del prelievo in apertura l'ha scartata ed è tornato a chi sono, dove eravamo, chi mi ha dato il contatto, cosa facciamo, call. La CTA che ha scelto chiede un parere: «Mi farebbe piacere sapere la tua su come stiamo scalando». Chi ha dato il contatto si nomina nel testo, non in copia.
2026-12-24: Negli auguri niente riga di lavoro (imparata dai ritocchi di Ale, voce 2 di `_system/IMPARATO.md`).
2026-12-23: auguri, Ale boccia «Il 2026 sta per chiudersi e ci tenevo ad augurarti… per il pezzo di strada fatto insieme» come «troppo AI generated». Gli auguri si scrivono come si parla, frasi brevi e semplici: «Ciao <nome>! Buon Natale e buon anno, buone vacanze, a presto». Niente bilanci dell'anno né frasi costruite.
2026-12-21 (23:57): «Team o esterno», punti 5 e 6: apertura calda solo quando il momento la chiede, mai in un filo vivo in cui si consegna qualcosa; niente calore inventato. Viene dalla prova della regola su 7 casi veri (`tools/prova_regola.py`); fra le due versioni ha scelto Ale. Ritoccati il punto 2 del formato, la regola 1 e il controllo 3bis.
2026-12-21 (tarda mattina): regola 4 del formato, i dati chiesti a elenco si danno a elenco numerato «Voce: dato», nell'ordine della richiesta (Ale, risposta a Diana Biagini).
2026-12-21: sezione «Team o esterno». Ale, sul sollecito a Gabriela: le bozze erano troppo secche e corte per chi sta fuori da Lemons; asciutto solo col team, agli esterni una riga umana, il perché della richiesta e una chiusura calda. Toccate anche le regole 1, 4, 8, il punto 2 di «Prima di scrivere», il punto 2 del formato e il controllo finale.

2026-12-18: tolto il tetto di tre paragrafi (regola 3 del formato e avviso in `stile_bozza.py`); Ale: quattro paragrafi in una mail di presentazione sono la forma giusta.
2026-11-30: le regole che si vedono dal testo (formato, chiusure, parole e numeri di Lemons) le controlla `tools/stile_bozza.py` dentro gli script delle bozze: con errori la bozza non si salva.
2026-11-28: pagina rifatta dopo l'analisi di 1.067 mail inviate e le risposte di Ale in sessione. La versione di ottobre (28 mail di tre giorni, in gran parte bozze di Claude) è superata: tolti lo schema a tre blocchi per gli aggiornamenti, «Ti chiedo tre cose», «Un caro saluto» e le lunghezze di 80-180 parole.
2026-11-28 (sera, pulizia): regola 16 con l'eccezione delle prove del primo strato in una mail che presenta Lemons; nota sull'esempio 5 (vale la forma, non le parole).
