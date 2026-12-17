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
- Tocco su un pianeta con una pagina: una gita breve (volo dalla Terra, la pagina, ritorno alla copertina).
- Tocco su Venere, Marte, Urano o Nettuno: il pianeta sobbalza e il narratore lo saluta e dice «Lì ci andremo presto!».
- Una stellina segna i posti già visitati.

## Il giro completo

Terra → Luna (salti, poi i pianeti in fila) → mappa → Mercurio → mappa → Sole → mappa → (ciao Mercurio, Venere,
Terra, Marte) → Giove → mappa → Saturno → mappa (Urano e Nettuno da lontano) → casa → copertina.

| Pagina | Cosa si fa | Nozione |
|---|---|---|
| Terra | Si tocca il razzo | Casa; la Luna gira intorno |
| Luna | Si tocca dove saltare: salti alti e lenti; un astronauta trasparente fa sei saltelli terrestri nello stesso tempo; le impronte restano | Sulla Luna si pesa un sesto; non c'è vento |
| Pianeti in fila | Ogni tocco porta il pianeta successivo nella fila tra Terra e Luna | Con la Luna alla distanza massima, i sette pianeti ci stanno (in scala vera, senza anelli di Saturno) |
| Mappa | Si guarda (un tocco la salta) | Il Sole al centro, i pianeti in ordine |
| Volo | Il razzo segue il dito; turbo facoltativo | Il Sole cresce o rimpicciolisce; i pianeti saltati passano e si salutano |
| Mercurio | Si cammina dal lato al sole al lato in ombra | Un lato scotta, uno gela |
| Sole | Si tocca il bordo: escono fiammate | È una stella, non si atterra; dà luce a tutti |
| Giove | Si galleggia col palloncino; il vento porta via; la Macchia Rossa fa girare | Gigante di nuvole e vento, senza pavimento |
| Saturno | Si guida il razzo tra i pezzi degli anelli, che suonano | Gli anelli sono pezzetti di ghiaccio |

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

- Fatte: giro completo e ogni gita breve giocati da un programma su Chrome senza schermo, a due proporzioni di
  telefono, senza errori; schermate guardate.
- Non fatte da strumenti: dita vere, sblocco dell'audio su un telefono vero, ascolto, telefono in verticale.

## Fasi

1. Fatta (17 dicembre): copertina e menu, sblocco dell'audio, Luna con salti e pianeti in fila.
2. Venere, Marte, Urano e Nettuno come pagine vere, un gesto ciascuno.
3. Il gioco delle domande: il narratore chiede, si tocca uno di tre pianeti; mai un errore che punisce.

## Idee messe da parte

- Le maree (trascinare la Luna e vedere il mare gonfiarsi): più astratte, forse più avanti.
- Il sassolino: rimbalza sui pianeti rocciosi, sprofonda in quelli gassosi.
- Una cornice di storia: perché si parte.
