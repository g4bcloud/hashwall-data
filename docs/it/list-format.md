---
title: Formato delle liste
lang: it
key: list-format
slug: list-format
---

# Pubblicare una lista Hashwall

Chiunque può pubblicare una lista di numeri spam da far seguire agli utenti di Hashwall. Una lista è semplicemente un file a un
indirizzo `https://`, per esempio un file in un repository GitHub. Le persone incollano l'indirizzo in **Community → Aggiungi una
lista**. Funziona un normale link GitHub a un file (`https://github.com/tuo-utente/repo/blob/main/lista.txt`).

Le liste possono solo **bloccare** numeri. Non possono consentire numeri né impostare nomi dei chiamanti, e la lista Consenti
dell'utente ha sempre la precedenza.

## Formato testo

Una voce per riga. Le righe che iniziano con `+` sono voci. Le righe `//` possono contenere dettagli facoltativi. Qualsiasi altra riga viene ignorata.

```text
// name: Fasce di telemarketing francesi
// description: Prefissi usati per le chiamate non richieste
// maintainer: il-tuo-nome-github

+33162000000        // un numero
+3316212####        // un intervallo: 10.000 numeri
```

## Formato JSON

```json
{
  "version": 1,
  "name": "Fasce di telemarketing francesi",
  "description": "Prefissi usati per le chiamate non richieste",
  "maintainer": "il-tuo-nome-github",
  "numbers": ["+33162000000"],
  "ranges": ["+3316212####"]
}
```

Il `blocklist.json` di Hashwall è una lista valida in questo formato.

## Formato CSV

Il CSV richiede una riga di intestazione con una colonna chiamata `numero` o `number`. Le altre colonne vengono ignorate, e funzionano
i campi tra virgolette standard, quindi le note possono contenere virgole.

```csv
numero,categoria,segnalazioni,note
+390212345678,truffa,3,"Finta comunicazione, con virgola"
+393356362848,pubblicita,1,"Promozioni"
```

## File Begone

Hashwall legge anche i file property-list (`.xml`/`.plist`) usati dall'app Begone, quindi le liste Begone esistenti funzionano così come sono.
Vengono usate solo le voci con categoria `0` (blocco). Titoli e altre categorie vengono ignorati, perché le liste in Hashwall non possono dare un nome ai chiamanti.

## Regole

- I numeri sono in formato internazionale con il prefisso del paese: `+33162000000`.
- `#` è una cifra jolly e deve stare alla fine. Fino a 6 per voce (1.000.000 di numeri).
- Una lista può contenere fino a 250.000 voci, pesare al massimo 8 MB e coprire al massimo 25 milioni di numeri una volta unite le voci sovrapposte. Le liste più grandi vengono rifiutate. (Le liste francesi sono grandi: un solo prefisso di telemarketing come `+33162######` vale da solo un milione di numeri.)
- Le voci non valide vengono saltate, e l'utente viene informato di quante sono.
- Nomi e descrizioni vengono troncati a 80 caratteri; i caratteri di controllo vengono rimossi.

## Essere un buon gestore

- Inserisci solo numeri per cui hai buone ragioni di ritenere che siano indesiderati. Bloccare per errore il numero reale di qualcuno ha un costo, e gli utenti possono smettere di seguire le liste che lo causano.
- Dichiara chi sei e come le persone possono segnalare errori, per esempio nel README del repository.
- Mantieni stabile l'indirizzo. Spostare o eliminare il file interrompe gli aggiornamenti per tutti quelli che lo seguono.
