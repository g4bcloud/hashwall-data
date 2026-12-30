---
title: Informativa sulla privacy
lang: it
key: privacy
slug: privacy
---

# Informativa sulla privacy

_Ultimo aggiornamento: 2026-12-06_

## In breve

Hashwall non ha account, analisi d'uso né pubblicità. Le tue liste di blocco, consenso e nomi dei chiamanti restano
sul tuo iPhone. Hashwall non legge i tuoi contatti, il registro delle chiamate né i tuoi messaggi.

È iOS, non Hashwall, a bloccare le chiamate. Hashwall fornisce a iOS liste di numeri e non vede mai le tue chiamate
in entrata o in uscita.

## Cosa resta sul tuo dispositivo

- Le tue voci di blocco, consenso e nome dei chiamanti, incluse le fasce con caratteri jolly.
- Copie delle liste che segui, impostazioni come la soglia di segnalazione, e se hai sbloccato l'app.
- Un ID casuale di segnalazione generato per questa installazione. Non è il tuo Apple ID, il tuo numero di telefono né la tua email.
- Le segnalazioni in attesa di invio.
- La data di inizio della prova nel Portachiavi di iOS (Keychain) e la data di primo download firmata da Apple.

L'app usa questi dati per svolgere il suo compito. Non carica le tue liste, impostazioni, contatti o registro delle chiamate.

## Cosa lascia il tuo dispositivo

### Download delle liste

L'app scarica la lista comunitaria e i relativi dati di conteggio da jsDelivr, che serve il repository pubblico del progetto.
Scarica ogni altra lista che segui dall'indirizzo web di quella lista. Come per qualsiasi richiesta web, l'host può vedere il
tuo indirizzo IP. Hashwall non aggiunge a queste richieste il tuo nome, il tuo Apple ID o il tuo ID di segnalazione.

### Segnalare un numero di spam

La segnalazione è facoltativa. L'app apre nel tuo browser una GitHub Issue pubblica precompilata, e tu scegli se toccare
**Submit new issue**. Per inviarla serve un account GitHub.

Il contenuto della Issue comprende:

- il numero di telefono che segnali,
- un hash unidirezionale dell'ID di segnalazione casuale di questa installazione, creato sul tuo dispositivo,
- l'ora della segnalazione.

La Issue è pubblica e collegata all'account GitHub con cui la invii. Hashwall non può renderla anonima verso GitHub. Resta
pubblica anche se l'automazione la chiude.

Un'azione GitHub convalida la segnalazione e scrive in questo repository pubblico un record ridotto: il numero, un hash
unidirezionale, il **giorno**, non l'ora, e il motivo scelto da un elenco fisso (telemarketing o chiamata automatica, truffa o frode, scommesse o gioco d'azzardo, politica, sondaggio o spam generico).
Il testo libero non viene mai memorizzato. I dati pubblici di segnalazione includono anche `report-counts.json`, quindi un
numero può comparire pubblicamente con una o più segnalazioni di persone diverse anche prima di raggiungere la soglia di
blocco predefinita. Per impostazione predefinita, tre segnalazioni di persone diverse aggiungono un numero alla lista di
blocco comunitaria. L'app ti consente di abbassare questa soglia a una o due segnalazioni per il tuo telefono.

**Non segnalare numeri che appartengono a persone che conosci, e non includere dettagli personali nella Issue.**

### Acquisti

Apple elabora lo sblocco e gli eventuali rimborsi. Hashwall non vede i tuoi dati di pagamento. L'app riceve da Apple lo
stato firmato della transazione per sbloccare le funzioni a pagamento. La gestione di quella transazione da parte di Apple
è regolata dalle condizioni e dall'informativa sulla privacy di Apple.

## Per quanto tempo vengono conservati i dati

I dati locali restano finché non elimini i dati dell'app o non la disinstalli. iOS può conservare la data di inizio della prova
nel Keychain dopo una reinstallazione, il che impedisce a una reinstallazione di far ripartire la prova.

Le GitHub Issue pubbliche e i record ridotti di segnalazione non hanno un calendario di cancellazione fisso. Restano nella
cronologia del repository finché non vengono rimossi. Poiché i record ridotti contengono solo un hash, il progetto non può
stabilire, dal solo hash, quali provengano dalla tua installazione. La Issue resta visibile sotto il tuo account GitHub, come
qualsiasi altra Issue che apri.

## Le tue scelte

- Non seguire liste di terze parti e non inviare segnalazioni se non vuoi che quelle richieste lascino il tuo dispositivo.
- Disinstallare l'app rimuove le sue liste, impostazioni e coda di invio locali. iOS può conservare la data di inizio della prova nel Keychain, come descritto sopra.
- Per chiedere la rimozione di un numero dalla lista pubblica, apri una [GitHub Issue](https://github.com/g4bcloud/hashwall-data/issues). Non pubblicare dettagli privati in quella Issue.

## Minori

Hashwall non è rivolto ai minori. Non usarlo per segnalare numeri appartenenti a minori o ad altre persone che conosci.

## Modifiche

Le modifiche a questa informativa saranno pubblicate in questa pagina, con una nuova data.

## Contatti

Il contatto del progetto è la sua [pagina pubblica delle GitHub Issue](https://github.com/g4bcloud/hashwall-data/issues). Non
pubblicarvi informazioni personali. Il progetto non pubblica al momento un indirizzo di contatto privato.
