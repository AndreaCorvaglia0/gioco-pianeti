# Gioco dei pianeti: note di progetto

Aggiornato al 17 dicembre 2026.

## L'idea

Una storiella che si srotola pagina dopo pagina, come un teatrino di carta, per Leonardo, quasi 5 anni, che non sa
ancora leggere ma è sveglio e appassionato di pianeti. Su ogni pianeta succede una cosa sola, che è la nozione. Il
narratore accoglie, racconta una curiosità e invita a provare. Le curiosità possono essere precise: a quell'età e con
quella passione i numeri veri piacciono.

## Copertina e menu

La copertina mostra il Sole, gli otto pianeti in ordine e la Luna (distanze uguali: è un menu; le distanze vere stanno
nella mappa del viaggio).

- Il primo tocco sblocca l'audio: i telefoni non fanno suonare niente prima.
- Tocco sul razzo: il giro completo.
- Tocco su un pianeta, sulla Luna o sul Sole: una gita breve (volo dalla Terra salutando i pianeti che si incontrano,
  la pagina, ritorno alla copertina).
- Tocco sul punto di domanda: il gioco delle domande. Dopo il giro completo il narratore lo propone e il punto di
  domanda pulsa al posto del razzo.
- Una stellina segna i posti già visitati.

## Il giro completo

Terra → Luna (salti, poi i pianeti in fila) → Venere → Mercurio → Sole → Marte (salutando Mercurio, Venere e Terra)
→ Giove → Saturno → Urano → Nettuno → casa → copertina. Prima di ogni volo, la mappa con le distanze compresse.

| Pagina | Cosa si fa | Nozione |
|---|---|---|
| Terra | Si tocca il razzo | Casa; la Luna gira intorno |
| Luna | Si tocca dove saltare: salti alti e lenti; un astronauta trasparente fa sei saltelli terrestri nello stesso tempo; le impronte restano | Sulla Luna si pesa un sesto; non c'è vento |
| Pianeti in fila | Ogni tocco porta il pianeta successivo nella fila tra Terra e Luna | Con la Luna alla distanza massima, i sette pianeti ci stanno (in scala vera, senza anelli di Saturno) |
| Venere | Si spazzano via le nuvole col dito | Sotto rocce e vulcani; il più caldo, più di Mercurio (termometro con i due pianeti); gira al contrario (frecce) |
| Mercurio | Si cammina dal lato al sole al lato in ombra | Un lato scotta, uno gela |
| Sole | Si tocca il bordo: escono fiammate | È una stella, palla di gas caldissimo; dà luce a tutti |
| Marte | Si cammina fino al Monte Olimpo e al ghiaccio; polvere rossa ai piedi; Fobos e Deimos in cielo | Pianeta rosso di ruggine, il vulcano più grande, ghiaccio ai poli |
| Giove | Si galleggia col palloncino; il vento porta via; la Macchia Rossa fa girare | Gigante di nuvole e vento, senza pavimento |
| Saturno | Si guida il razzo tra i pezzi degli anelli, che suonano | Gli anelli sono pezzetti di ghiaccio |
| Urano | Si fa rotolare col dito; accanto la Terra gira dritta come una trottola | Gira sdraiato su un fianco; tra i più freddi |
| Nettuno | Come Giove, con un vento quasi doppio; una macchia scura | Il più lontano, il vento più forte, un anno di 165 anni, Tritone al contrario |

## Il gioco delle domande

Cinque domande a caso tra undici. Il narratore chiede, si tocca uno di tre (pianeti, Luna o Sole). Se è sbagliato,
il narratore dice il nome di quello toccato, che si spegne, e «Prova ancora»: non si perde niente. I nomi compaiono
solo dopo la risposta, così lo schermo non suggerisce. Il tasto con l'altoparlante ripete la domanda.

## Regole di interfaccia

1. Un solo gesto per pagina.
2. Il gioco non dipende mai dal tenere premuto qualcosa.
3. Una sola cosa pulsa: quella da fare adesso.
4. Dopo quattro secondi fermi, un dito fantasma mostra il gesto.
5. Non si sbaglia mai: l'errore è una gag (il razzo supera il pianeta, gira e torna).
6. Il punteggio sono due o tre stelle grandi in alto a destra.
7. Niente volti: l'astronauta è grande e parla col corpo; un fumetto con una sola icona dice cosa sente.
8. Comandi grandi e lontani dai bordi.
9. Deve capirsi anche a volume spento: ogni frase del narratore compare scritta, per l'adulto (su due righe se serve).

## Narratore

- Copione in `narration/lines.json`. Le frasi aspettano il loro turno; quelle di reazione interrompono.
- Un solo elemento audio, avviato dentro il primo tocco e poi riusato: così il telefono non blocca le frasi.
- Voce: ElevenLabs, "Antonio Farina", modello Eleven v4. Generata dal sito in un file unico e poi tagliata frase per
  frase (con il piano gratuito le voci della libreria non si possono usare tramite chiave).
- Il nome del bambino è in tre frasi: `intro`, `bravo`, `fine`.
- Una frase senza file audio compare solo scritta.

## Dati reali e licenze

- Dimensioni in volo: raggi veri, compressi con esponente 0,85.
- Distanze e durata dei viaggi: radice quadrata delle distanze vere.
- Sole: grandezza apparente inversa alla distanza, rapporto vero.
- Anelli di Saturno: bordo esterno a 2,27 raggi del pianeta. Lune: raggi veri in rapporto tra loro.
- Pianeti in fila: diametri veri (somma circa 380.000 km) e Luna all'apogeo (circa 405.500 km da centro a centro,
  circa 397.400 km tra le superfici). Alla distanza media (circa 376.300 km tra le superfici) non ci starebbero.
- Salto sulla Luna: stessa spinta, gravità un sesto, quindi salto sei volte più alto e sei volte più lungo.
- Non in scala: l'astronauta, le palline su cui si cammina, la copertina, la mappa (ordine vero, distanze compresse).

## Verifiche

- Fatte: `tools/autoplay.py` gioca da solo il giro completo (con un sorpasso col turbo), il quiz e le gite brevi, a due
  proporzioni di telefono, senza errori; schermate guardate; ogni frase audio ritrascritta.
- Non fatte da strumenti: dita vere, sblocco dell'audio su un telefono vero, ascolto, telefono in verticale.

## Fasi

1. Fatta (17 dicembre): copertina e menu, sblocco dell'audio, Luna con salti e pianeti in fila.
2. Fatta (17 dicembre): Venere, Marte, Urano e Nettuno.
3. Fatta (17 dicembre): il gioco delle domande.

Il copione è stato controllato da un verificatore indipendente sulle fonti NASA ed ESA: nessun errore, cinque frasi
addolcite (Sole come gas e non fuoco, «più di un milione di Terre», Urano «uno dei più freddi», «quasi tutti» girano
come una trottola, sulla Luna «si pesa molto meno»).

## Come si rifà una frase

1. Si cambia il testo in `narration/lines.json` e, con il tono tra parentesi quadre, in `narration/tagged_phase*.json`.
2. `ELEVEN_KEY=... python tools/tts.py RAW narration/tagged_phase2.json ID` genera il file grezzo.
3. `python tools/finish_audio.py RAW audio narration/lines.json ID` taglia i silenzi, pareggia il volume e trascrive per controllo.
4. Attenzione: la voce a volte salta una parola breve a inizio frase («Su quale…»): la trascrizione lo fa vedere.

## Idee messe da parte

- Le maree (trascinare la Luna e vedere il mare gonfiarsi): più astratte, forse più avanti.
- Il sassolino: rimbalza sui pianeti rocciosi, sprofonda in quelli gassosi.
- Una cornice di storia: perché si parte.
