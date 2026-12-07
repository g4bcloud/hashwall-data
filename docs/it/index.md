---
title: Hashwall
home: true
lang: it
key: home
slug: ""
---

<section class="hero">
  <div class="hero-inner">
    <img class="hero-logo" src="{{ "/assets/images/logo-128.png" | relative_url }}" width="88" height="88" alt="Icona dell'app Hashwall">
    <p class="eyebrow">Blocco delle chiamate su iPhone · dati aperti</p>
    <h1>Il tuo telefono.<br>Le tue liste.<br>Le tue regole.</h1>
    <p class="hero-lead">
      Hashwall blocca le chiamate spam con liste che controlli tu: i tuoi numeri e intervalli, le liste
      che scegli di seguire e una lista comunitaria con regole pubbliche e una cronologia pubblica. Nessun
      blocco viene deciso di nascosto.
    </p>
    <div class="hero-actions">
      <a class="button button-primary" href="#how-it-works">Scopri come funziona</a>
      <a class="button button-ghost" href="https://github.com/g4bcloud/hashwall-data">Esplora i dati aperti &#8599;</a>
    </div>
    <p class="hero-note">In sviluppo, non ancora sull'App Store · prezzo previsto 1,99 € una tantum</p>
  </div>
</section>

<section class="facts" aria-label="In breve">
  <div class="facts-inner">
    <div class="fact">
      <strong>Consenti prevale</strong>
      <span>La tua lista Consenti ha la precedenza su ogni lista che segui.</span>
    </div>
    <div class="fact">
      <strong>Regole pubbliche</strong>
      <span>La lista, il codice di conteggio e ogni modifica sono consultabili da chiunque.</span>
    </div>
    <div class="fact">
      <strong>Sul dispositivo</strong>
      <span>iOS applica la lista. Hashwall non vede mai chi ti chiama.</span>
    </div>
    <div class="fact">
      <strong>Nessun abbonamento</strong>
      <span>Prezzo previsto: 1,99 € una tantum, dopo una prova gratuita di 30 giorni.</span>
    </div>
  </div>
</section>

<main>
  <section class="section">
    <div class="section-inner section-intro">
      <p class="section-kicker">Di cosa si tratta</p>
      <h2>Un blocco chiamate che puoi verificare</h2>
      <p class="section-lead">
        La maggior parte dei blocchi chiamate ti chiede di fidarti di un database che non puoi ispezionare.
        Hashwall divide il problema in due parti. L'app è closed source e vive sul tuo iPhone. Tutto ciò che
        decide quali numeri blocca la lista comunitaria si trova in questo repository pubblico: le segnalazioni
        in forma ridotta, lo script di conteggio, la lista Consenti e il file JSON finale.
      </p>
      <p class="section-lead">
        Questa separazione ha un limite: questo repository può dimostrare come è costruita la lista comunitaria,
        ma non può dimostrare cosa fa l'app chiusa sul tuo telefono. Quello che puoi verificare sono i dati, le
        regole e ogni modifica.
      </p>
      <p class="section-lead">
        Puoi seguire questa lista comunitaria, seguire liste pubblicate da altri, oppure usare solo le tue voci.
        Le liste aggiungono blocchi. Non possono mai annullare un numero che hai consentito, e puoi disattivare o
        rimuovere qualsiasi lista in qualsiasi momento.
      </p>
    </div>
  </section>

  <section class="section section-tinted" id="how-it-works">
    <div class="section-inner">
      <p class="section-kicker">Come funzionerà</p>
      <h2>Da una chiamata spam a un numero bloccato</h2>
      <p class="section-note">
        <strong>Non ancora aperto:</strong> l'app e la pipeline delle liste sono ancora in sviluppo. La segnalazione
        pubblica non è attiva e la lista comunitaria è vuota. I passaggi qui sotto descrivono il flusso in costruzione,
        non un servizio utilizzabile oggi. Chiunque abbia un account GitHub può aprire una segnalazione pubblica, ma
        il link dell'app chiede a GitHub di applicare un'etichetta che solo i membri del progetto possono impostare.
        Le segnalazioni dall'app non alimentano ancora il conteggio.
        <a href="https://github.com/g4bcloud/hashwall-data#reporting">Dettagli tecnici</a>.
      </p>
      <ol class="steps">
        <li class="step">
          <span class="step-number">1</span>
          <h3>Qualcuno segnala il numero</h3>
          <p>
            Nell'app inserisci il numero che ti ha chiamato. Hashwall apre una segnalazione nel tuo browser, che
            controlli e invii su GitHub. Serve un account GitHub. L'app non contiene alcuna password o token GitHub.
            La segnalazione viene verificata prima di essere conteggiata.
          </p>
        </li>
        <li class="step">
          <span class="step-number">2</span>
          <h3>Il conteggio pubblico conta le persone, la soglia la scegli tu</h3>
          <p>
            Uno script pianificato conta le <strong>persone diverse</strong> che segnalano ogni numero e pubblica i
            conteggi. Nell'app scegli se il tuo telefono blocca un numero dopo <strong>una, due o tre segnalazioni</strong>.
            Il valore predefinito è tre, e la lista Consenti pubblica ha sempre la precedenza. Ripetere una segnalazione
            dalla stessa persona non aumenta il peso. Vengono memorizzati solo il numero, un hash unidirezionale
            dell'ID casuale di installazione, il giorno e il motivo scelto.
          </p>
        </li>
        <li class="step">
          <span class="step-number">3</span>
          <h3>Il tuo iPhone installa la lista</h3>
          <p>
            Hashwall scarica la lista pubblica e la consegna a iOS a piccoli blocchi, con un anello di avanzamento e una
            stima per gruppo. Gli aggiornamenti lunghi sono più affidabili con l'app aperta, quindi tienila in primo piano
            fino al termine. Dopodiché iOS blocca sul dispositivo le chiamate corrispondenti.
          </p>
        </li>
      </ol>
    </div>
  </section>

  <section class="section">
    <div class="section-inner">
      <p class="section-kicker">Cosa controlli tu</p>
      <h2>Costruito attorno alle tue liste</h2>
      <div class="feature-grid">
        <article class="feature">
          <h3>Blocca, consenti e dai un nome</h3>
          <p>
            Aggiungi singoli numeri o intervalli con caratteri jolly, come <code>+3316212####</code>, dove ogni
            <code>#</code> rappresenta una cifra qualsiasi. Tieni la tua lista di blocco, una lista Consenti che
            prevale sempre e i nomi dei chiamanti di cui ti fidi.
          </p>
        </article>
        <article class="feature">
          <h3>Segui qualsiasi lista pubblica</h3>
          <p>
            Incolla un indirizzo web pubblico. Funzionano il testo semplice, JSON, CSV e i file di lista dell'app di
            blocco chiamate Begone. Seguire una lista non le dà mai controllo sulla tua lista Consenti.
          </p>
        </article>
        <article class="feature">
          <h3>Scegli cosa si carica per primo</h3>
          <p>
            Trascina le liste seguite nell'ordine di priorità. iOS limita quanti numeri può contenere un singolo caricamento,
            quindi Hashwall installa le voci a blocchi, nel tuo ordine, e ti avvisa quando una lista è attiva solo in parte.
          </p>
        </article>
        <article class="feature">
          <h3>Aggiorna quando vuoi</h3>
          <p>
            Gli aggiornamenti sono manuali per impostazione predefinita, con un interruttore facoltativo per l'aggiornamento
            all'avvio. L'app mostra «Aggiornamenti disponibili» invece di ricostruire la lista a sorpresa.
          </p>
        </article>
        <article class="feature">
          <h3>Vedi cosa è attivo</h3>
          <p>
            Le impostazioni mostrano quanti numeri sono bloccati, quanti blocchi eseguirà il prossimo aggiornamento e se
            l'ultimo aggiornamento è terminato o è stato rifiutato.
          </p>
        </article>
        <article class="feature">
          <h3>Segnala senza token sul telefono</h3>
          <p>
            L'app consegna una segnalazione al tuo browser, che controlli e invii tu. Non conserva alcuna password o token
            GitHub. Le segnalazioni sono GitHub Issue pubbliche, quindi serve un account GitHub, e su GitHub non sono anonime.
          </p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-tinted">
    <div class="section-inner split">
      <div class="split-copy">
        <p class="section-kicker">Aperto per progettazione</p>
        <h2>La lista comunitaria è un file, non una scatola nera</h2>
        <p>
          L'app scarica <code>data/blocklist.json</code>. La sua cronologia è quella di ogni numero aggiunto o rimosso.
          La lista Consenti, i file delle segnalazioni e gli script che li validano e li contano si trovano accanto ad essa.
        </p>
        <p>
          Le regole sono volutamente semplici: tre persone diverse che segnalano un numero lo aggiungono per impostazione
          predefinita, una voce della lista Consenti lo protegge sempre, e una persona conta una sola volta per numero. Sul
          tuo telefono, invece, l'app ti permette di scegliere una o due segnalazioni: così si intercetta più spam, ma si
          può bloccare un numero legittimo segnalato una sola volta. Non è a prova di abuso. Qualcuno potrebbe creare
          identità di segnalazione false. La soglia limita il danno, e l'intero processo è visibile a chiunque possa contestarlo.
        </p>
        <p>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/data/blocklist.json">Vedi il file della lista (oggi vuoto) &#8599;</a><br>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/scripts/tally.py">Leggi lo script di conteggio &#8599;</a><br>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/commits/main/data/blocklist.json">Segui ogni modifica &#8599;</a>
        </p>
      </div>
      <div class="code-card" aria-label="Esempio di voce della lista di blocco">
        <div class="code-card-bar">
          <span></span><span></span><span></span>
          <code>blocklist.json</code>
        </div>
        <pre><code>{
  "version": 1,
  "numbers": [
    "+33162000000"
  ],
  "ranges": []
}</code></pre>
        <p class="code-card-note">
          Solo un esempio. Un numero compare nel file reale dopo che il conteggio pubblico lo aggiunge. Una voce
          corrispondente nella lista Consenti lo tiene fuori.
        </p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="section-inner">
      <p class="section-kicker">Liste per il tuo paese</p>
      <h2>Segui una lista, oppure pubblicane una tua</h2>
      <p class="section-lead">
        Il catalogo dell'app rimanda a liste per Francia, Svizzera, Spagna e Italia, incluse fasce di telemarketing e liste
        di terze parti dell'app di blocco chiamate Begone. Ogni voce indica il suo gestore e avvisa quando una lista può
        bloccare chiamanti legittimi. Hashwall non garantisce le liste di terze parti: leggi l'avviso prima di seguirne una.
        Le tue liste funzionano con numeri internazionali di qualsiasi paese.
      </p>
      <div class="list-cards">
        <article class="list-card">
          <h3>Usa il catalogo</h3>
          <p>
            Apri <strong>Community</strong> nell'app per sfogliare le liste consigliate, vederne la dimensione e seguirne una.
            Puoi anche incollare tu stesso l'indirizzo di qualsiasi lista.
          </p>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/data/catalog.json">Sfoglia catalog.json &#8599;</a>
        </article>
        <article class="list-card">
          <h3>Pubblica una lista</h3>
          <p>
            Una lista è un file di testo, JSON o CSV a un indirizzo web pubblico e stabile. Usa voci <code>+</code>, una per
            riga, e <code>#</code> per una cifra jolly. Mantieni l'indirizzo stabile e spiega come segnalare gli errori.
          </p>
          <a class="text-link" href="{{ "/it/list-format" | relative_url }}">Leggi il formato delle liste</a>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-tinted">
    <div class="section-inner pricing">
      <div>
        <p class="section-kicker">Prezzo</p>
        <h2>Paghi una volta. Nessun abbonamento.</h2>
        <p>
          Al lancio, Hashwall costerà <strong>1,99 € una tantum</strong> tramite l'App Store. Ogni nuova installazione
          riceve prima una prova gratuita di 30 giorni dell'app completa. Bloccare i tuoi numeri e intervalli resta
          gratuito, con o senza acquisto.
        </p>
        <p>
          La prova e lo sblocco coprono seguire, aggiornare e importare liste, oltre a segnalare spam. Quando la prova
          finisce senza sblocco, le liste seguite restano visibili e continuano a bloccare con gli ultimi dati scaricati.
          Aggiungere, aggiornare e importare liste, e segnalare, si fermano fino allo sblocco.
        </p>
      </div>
      <div class="price-card">
        <span class="price-amount">1,99 €</span>
        <span class="price-once">acquisto una tantum</span>
        <ul>
          <li>Prova completa di 30 giorni</li>
          <li>Nessun abbonamento</li>
          <li>Un solo pagamento, nessun rinnovo</li>
          <li>Le tue liste restano gratuite</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="section-inner section-intro">
      <p class="section-kicker">Domande</p>
      <h2>Le risposte brevi</h2>
      <details>
        <summary>Hashwall vede chi mi chiama?</summary>
        <p>
          No. Il blocco avviene sul dispositivo a opera di iOS, usando le liste che l'app installa. Hashwall scarica file di
          lista; non riceve le tue chiamate in arrivo.
        </p>
      </details>
      <details>
        <summary>Una lista che seguo può bloccare qualcuno che ho consentito?</summary>
        <p>
          No. La tua lista Consenti si applica sopra a tutte le altre liste. Puoi anche disattivare o rimuovere una lista, e
          l'app ti avvisa quando una lista è abbastanza ampia da catturare chiamanti legittimi.
        </p>
      </details>
      <details>
        <summary>L'app è open source?</summary>
        <p>
          No. L'app è closed source. La lista comunitaria, la lista Consenti, il catalogo, la pipeline delle segnalazioni e
          queste pagine sono aperte, perché sono le parti che decidono cosa blocca la lista comunitaria.
        </p>
      </details>
      <details>
        <summary>Cosa succede con una lista più grande di quanto iOS accetta?</summary>
        <p>
          Hashwall installa le voci a blocchi, nell'ordine che hai scelto. Impara la dimensione che il tuo telefono accetta e
          mostra quanta parte di ogni lista è attiva. Una lista che entra solo in parte viene segnalata nell'app, invece di
          fallire in silenzio.
        </p>
      </details>
      <details>
        <summary>Posso segnalare un numero senza rendere pubblica la mia segnalazione?</summary>
        <p>
          No. Le segnalazioni passano per GitHub Issue pubbliche, e il tuo account GitHub è visibile sulla Issue. Non segnalare
          numeri di persone che conosci e non aggiungere dettagli personali. I dati di segnalazione conservati si limitano al
          numero segnalato, a un hash unidirezionale di un ID casuale di installazione e al giorno. La segnalazione pubblica non
          è ancora aperta. Vedi l'<a href="{{ "/it/privacy" | relative_url }}">Informativa sulla privacy</a>.
        </p>
      </details>
      <details>
        <summary>E se un numero viene bloccato per errore?</summary>
        <p>
          Per la lista comunitaria, apri una Issue pubblica per chiedere che il numero venga protetto nella lista Consenti.
          I numeri in quella lista non vengono mai aggiunti, per quante segnalazioni ricevano. Per una lista di terze parti,
          contatta il suo gestore, oppure disattiva la lista nell'app.
        </p>
      </details>
    </div>
  </section>

  <section class="section section-final">
    <div class="section-inner final-inner">
      <h2>Leggi la lista prima di fidarti</h2>
      <p>I dati, le regole e la cronologia sono tutti pubblici.</p>
      <div class="hero-actions">
        <a class="button button-primary" href="https://github.com/g4bcloud/hashwall-data">Esplora il repository &#8599;</a>
        <a class="button button-secondary" href="{{ "/it/list-format" | relative_url }}">Pubblica una tua lista</a>
      </div>
    </div>
  </section>
</main>
