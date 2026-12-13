---
title: Privacy
description: Quali dati tratta questo sito, perché, per quanto tempo, e i tuoi diritti.
---
# Privacy

> **MODELLO, NON È UN PARERE LEGALE.** Questo testo è un punto di partenza fornito con il software. Descrive cosa fa il
> software con le impostazioni predefinite. Prima di pubblicarlo: sostituisci ogni `[SEGNAPOSTO]`, togli quello che non vale
> per le funzioni che usate, controllalo con la legge del vostro paese (il GDPR si applica nell'UE/SEE e ai siti rivolti a
> chi vi abita) e togli questo avviso. Il software è fornito «così com'è», senza garanzie; chi lo sviluppa non ne risponde, e
> ogni comunità è responsabile del proprio sito e della propria conformità. La guida per chi installa il sito è
> `docs/privacy.md` nel software.

## Chi siamo

Il titolare dei dati di questo sito è **[NOME DEL TITOLARE]**, [FORMA GIURIDICA E INDIRIZZO], in **[PAESE]**.
Contatto per tutto ciò che riguarda i tuoi dati: **[CONTATTO]**, oppure [{{ community.email }}](mailto:{{ community.email }}).
[Se c'è: Responsabile della protezione dei dati: CONTATTO DEL RPD.]

## Cosa trattiamo, perché e per quanto tempo

**Chi legge.** Nessuna profilazione, nessuna pubblicità, nessuna statistica di terzi e nessuno script di terzi. Il sito usa
solo cookie tecnici (la sessione dopo l'accesso, la protezione dei moduli e, per lo staff, un cookie che ricorda il
dispositivo). Il server tiene i registri tecnici delle richieste, per sicurezza e per capire i guasti: [REGISTRI: per esempio
«la rete dell'indirizzo (non l'indirizzo intero), l'ora, la pagina e l'esito, al massimo 7 giorni»; scrivi quello che fa
davvero la vostra installazione].

**Le mappe.** Le immagini della mappa arrivano da questo sito: le prende da OpenStreetMap e le tiene da parte, così
OpenStreetMap non vede mai il tuo indirizzo. [Se l'avete spento (TILE_PROXY=off): il tuo browser si collega ai server di
OpenStreetMap, che vedono il tuo indirizzo IP e i dati del browser.]

**Commercianti e chi accede.** Con un wallet Lightning (LNURL-auth) teniamo una chiave pubblica che il wallet ha creato solo
per questo sito. Se indichi un'email, la usiamo per farti rientrare e per mandarti gli avvisi sul tuo negozio. Teniamo il tuo
account finché lo usi; [CONSERVAZIONE DEGLI ACCOUNT: per esempio «cancelliamo gli account non usati da 3 anni»]. Puoi
chiederci di cancellarlo in qualsiasi momento.

**I negozi.** I dati di un negozio (nome, descrizione, indirizzo, posizione, telefono, email, sito, ragione sociale e partita
IVA, indirizzo Lightning) restano finché il negozio è sul sito. La scheda è pubblica per scelta del titolare; telefono,
email, indirizzo, ragione sociale e partita IVA si vedono solo se il titolare mette la spunta «mostra», e il titolare può
nascondere o togliere il negozio quando vuole. I dati pubblici di un negozio possono essere pubblicati anche su relay Nostr
(sotto).

**Le richieste di aiuto.** Se un commerciante chiede aiuto, teniamo la riga che ha scritto, quello che il sito sapeva del
negozio e l'account. {{ community.privacy.help_requests_days|default:365 }} giorni dopo la soluzione, la parte personale
viene cancellata. La richiesta arriva anche nella chat Telegram dei moderatori [se la usate]; i messaggi lì vengono
cancellati dopo [CONSERVAZIONE SU TELEGRAM].

**I pagamenti.** La cassa chiede ogni fattura all'indirizzo Lightning del commerciante, dal browser del commerciante, e la
controlla con il fornitore del suo wallet; il cambio arriva da fonti pubbliche ([FONTI DEL CAMBIO]). [SOLO SE AVETE
ATTIVATO L'ON-CHAIN, ALTRIMENTI TOGLIERE: I pagamenti on-chain si controllano con un esploratore pubblico
([ESPLORATORE]).] Questi collegamenti non passano da noi: il sito non vede né
importi né fatture, e le vendite restano nel telefono del commerciante. Il denaro va direttamente al wallet del
commerciante. Non teniamo mai fondi né chiavi.

**Le email.** Mandiamo email (link di accesso, avvisi di sicurezza) tramite [FORNITORE DELLA POSTA]. Per 62 giorni teniamo
l'ora e un'impronta codificata dell'indirizzo, solo per restare nei nostri limiti di invio.

**Le copie di sicurezza.** Ogni notte facciamo una copia cifrata dei dati del sito e la teniamo presso [DESTINAZIONE DELLE
COPIE]. Le copie si conservano [CONSERVAZIONE DELLE COPIE: con le impostazioni predefinite, gli ultimi 30 giorni e la prima
di ogni mese per 12 mesi]. Se cancelliamo i tuoi dati, spariscono dalle copie quando queste scadono, e non prima.

**Nostr.** [Se lo usate.] Le schede pubbliche dei negozi possono essere pubblicate su relay Nostr, e una cassa
può tenervi una copia cifrata. I relay sono di altri: **quello che vi è pubblicato non possiamo cancellarlo**.

## Perché possiamo trattare i tuoi dati

[BASI GIURIDICHE: per esempio «per darti il servizio che hai chiesto (contratto); perché hai acconsentito, per ciò che è
pubblicato (consenso); e per la sicurezza del servizio (legittimo interesse)». Adattale a docs/privacy.md e al vostro
paese.]

## Chi riceve i tuoi dati

[FORNITORE DI HOSTING] (hosting, in [PAESE / REGIONE]), [FORNITORE DELLA POSTA] (email), [TELEGRAM, se lo usate],
[DESTINAZIONE DELLE COPIE], [RELAY NOSTR, se li usate] [e OpenStreetMap per le mappe, se avete spento TILE_PROXY]. [Trasferimenti fuori dall'UE/SEE e
garanzia usata, per esempio le clausole contrattuali tipo.] Non vendiamo dati.

## I tuoi diritti

Puoi chiederci l'accesso ai tuoi dati, la correzione, la cancellazione, la limitazione, una copia, e puoi opporti al loro
uso. Se hai dato il consenso puoi revocarlo in ogni momento. Scrivi a **[CONTATTO]**: rispondiamo entro un mese. Puoi anche
fare reclamo all'autorità di controllo: **[PAESE / AUTORITÀ DI CONTROLLO, con indirizzo o sito]**.

## Modifiche

[DATA dell'ultima modifica.] Diremo qui se questo testo cambia.
