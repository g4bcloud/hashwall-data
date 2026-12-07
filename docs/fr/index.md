---
title: Hashwall
home: true
lang: fr
key: home
slug: ""
---

<section class="hero">
  <div class="hero-inner">
    <img class="hero-logo" src="{{ "/assets/images/logo-128.png" | relative_url }}" width="88" height="88" alt="Icône de l'application Hashwall">
    <p class="eyebrow">Blocage d'appels sur iPhone · données ouvertes</p>
    <h1>Votre téléphone.<br>Vos listes.<br>Vos règles.</h1>
    <p class="hero-lead">
      Hashwall bloque les appels indésirables grâce à des listes que vous contrôlez : vos propres
      numéros et plages, les listes que vous choisissez de suivre, et une liste communautaire dont
      les règles et l'historique sont publics. Aucun blocage n'est décidé en coulisses.
    </p>
    <div class="hero-actions">
      <a class="button button-primary" href="#how-it-works">Voir comment ça marche</a>
      <a class="button button-ghost" href="https://github.com/g4bcloud/hashwall-data">Parcourir les données ouvertes &#8599;</a>
    </div>
    <p class="hero-note">En développement, pas encore sur l'App Store · prix prévu : 1,99 € une seule fois</p>
  </div>
</section>

<section class="facts" aria-label="En bref">
  <div class="facts-inner">
    <div class="fact">
      <strong>Autoriser prime</strong>
      <span>Votre liste Autoriser passe avant toutes les listes que vous suivez.</span>
    </div>
    <div class="fact">
      <strong>Règles publiques</strong>
      <span>La liste, le code de comptage et chaque modification sont accessibles à tous.</span>
    </div>
    <div class="fact">
      <strong>Sur l'appareil</strong>
      <span>iOS applique la liste. Hashwall ne voit jamais qui vous appelle.</span>
    </div>
    <div class="fact">
      <strong>Sans abonnement</strong>
      <span>Prix prévu : 1,99 € une seule fois, après un essai gratuit de 30 jours.</span>
    </div>
  </div>
</section>

<main>
  <section class="section">
    <div class="section-inner section-intro">
      <p class="section-kicker">Ce que c'est</p>
      <h2>Un bloqueur d'appels que vous pouvez auditer</h2>
      <p class="section-lead">
        La plupart des bloqueurs vous demandent de faire confiance à une base de données que vous ne
        pouvez pas inspecter. Hashwall découpe le problème en deux. L'application est fermée et
        tourne sur votre iPhone. Tout ce qui décide des numéros bloqués par la liste communautaire
        se trouve dans ce dépôt public : les signalements sous forme réduite, le script de comptage,
        la liste Autoriser et le fichier JSON final.
      </p>
      <p class="section-lead">
        Cette séparation a une limite : ce dépôt peut prouver comment la liste communautaire est
        construite, mais il ne peut pas prouver ce que l'application fermée fait sur votre téléphone.
        Ce que vous pouvez auditer, ce sont les données, les règles et chaque modification.
      </p>
      <p class="section-lead">
        Vous pouvez suivre cette liste communautaire, suivre des listes publiées par d'autres, ou
        n'utiliser que vos propres entrées. Les listes ajoutent des blocages. Elles ne peuvent jamais
        annuler un numéro que vous avez autorisé, et vous pouvez désactiver ou supprimer une liste à
        tout moment.
      </p>
    </div>
  </section>

  <section class="section section-tinted" id="how-it-works">
    <div class="section-inner">
      <p class="section-kicker">Le fonctionnement prévu</p>
      <h2>D'un appel indésirable à un numéro bloqué</h2>
      <p class="section-note">
        <strong>Pas encore ouvert :</strong> l'application et le circuit des listes sont encore en
        développement. Le signalement public n'est pas activé, et la liste communautaire est vide.
        Les étapes ci-dessous décrivent le fonctionnement en cours de construction, pas un service
        utilisable aujourd'hui. Toute personne disposant d'un compte GitHub peut ouvrir un ticket
        public, mais le lien de l'application demande à GitHub d'appliquer un libellé que seuls les
        membres du projet peuvent poser. Les signalements venant de l'application n'alimentent pas
        encore le comptage.
        <a href="https://github.com/g4bcloud/hashwall-data#reporting">Détails techniques</a>.
      </p>
      <ol class="steps">
        <li class="step">
          <span class="step-number">1</span>
          <h3>Quelqu'un signale le numéro</h3>
          <p>
            Dans l'application, vous saisissez le numéro qui vous a appelé. Hashwall ouvre un
            signalement dans votre navigateur, que vous vérifiez et envoyez sur GitHub. Cela demande
            un compte GitHub. L'application ne contient ni mot de passe ni jeton GitHub. Le
            signalement est vérifié avant d'être compté.
          </p>
        </li>
        <li class="step">
          <span class="step-number">2</span>
          <h3>Le comptage public compte les signalants, vous choisissez le seuil</h3>
          <p>
            Un script programmé compte les <strong>personnes différentes</strong> qui signalent chaque
            numéro, et publie les totaux. Dans l'application, vous choisissez si votre téléphone bloque
            un numéro après <strong>un, deux ou trois signalements</strong>. Trois est la valeur par
            défaut, et la liste Autoriser publique passe toujours en premier. Un même signalement
            répété par la même personne ne compte pas davantage. Seuls le numéro, un hachage à sens
            unique de l'identifiant aléatoire de l'installation, le jour et le motif choisi sont
            conservés.
          </p>
        </li>
        <li class="step">
          <span class="step-number">3</span>
          <h3>Votre iPhone installe la liste</h3>
          <p>
            Hashwall télécharge la liste publique et la transmet à iOS par petits lots, avec un anneau
            de progression et une estimation par groupe. Les mises à jour longues sont plus fiables si
            l'application reste ouverte, donc gardez-la au premier plan jusqu'à la fin. Ensuite, iOS
            bloque les appels correspondants directement sur l'appareil.
          </p>
        </li>
      </ol>
    </div>
  </section>

  <section class="section">
    <div class="section-inner">
      <p class="section-kicker">Ce que vous contrôlez</p>
      <h2>Conçu autour de vos propres listes</h2>
      <div class="feature-grid">
        <article class="feature">
          <h3>Bloquer, autoriser et nommer</h3>
          <p>
            Ajoutez des numéros isolés ou des plages avec jokers, comme <code>+3316212####</code>, où
            chaque <code>#</code> représente n'importe quel chiffre. Gardez votre propre liste de
            blocage, une liste Autoriser qui l'emporte toujours, et les noms d'appelants de confiance.
          </p>
        </article>
        <article class="feature">
          <h3>Suivre n'importe quelle liste publique</h3>
          <p>
            Collez une adresse web publique. Les fichiers texte, JSON, CSV et les listes de l'application
            de blocage d'appels Begone fonctionnent tous. Suivre une liste ne lui donne jamais le contrôle
            de votre liste Autoriser.
          </p>
        </article>
        <article class="feature">
          <h3>Choisir ce qui se charge en premier</h3>
          <p>
            Faites glisser les listes suivies pour les mettre dans l'ordre de priorité. iOS limite le
            nombre de numéros qu'un seul chargement peut contenir, donc Hashwall installe les entrées par
            lots, dans votre ordre, et vous indique quand une liste n'est active qu'en partie.
          </p>
        </article>
        <article class="feature">
          <h3>Mettre à jour quand vous voulez</h3>
          <p>
            Les mises à jour sont manuelles par défaut, avec une option de mise à jour au démarrage. L'application
            affiche « Mises à jour disponibles » au lieu de reconstruire la liste sans prévenir.
          </p>
        </article>
        <article class="feature">
          <h3>Voir ce qui est actif</h3>
          <p>
            Les réglages indiquent combien de numéros sont bloqués, combien de lots la prochaine mise à jour
            exécutera, et si la dernière mise à jour s'est terminée ou a été refusée.
          </p>
        </article>
        <article class="feature">
          <h3>Signaler sans jeton sur votre téléphone</h3>
          <p>
            L'application remet le signalement à votre navigateur, que vous vérifiez et envoyez vous-même.
            Elle ne garde ni mot de passe ni jeton GitHub. Les signalements sont des tickets GitHub publics :
            il faut donc un compte GitHub, et ils ne sont pas anonymes sur GitHub.
          </p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-tinted">
    <div class="section-inner split">
      <div class="split-copy">
        <p class="section-kicker">Ouvert par conception</p>
        <h2>La liste communautaire est un fichier, pas une boîte noire</h2>
        <p>
          L'application télécharge <code>data/blocklist.json</code>. Son historique est celui de chaque numéro
          ajouté ou retiré. La liste Autoriser, les fichiers de signalement et les scripts qui les valident
          et les comptent se trouvent à côté.
        </p>
        <p>
          Les règles sont volontairement simples : trois personnes différentes qui signalent un numéro
          l'ajoutent par défaut, une entrée de la liste Autoriser le protège toujours, et une personne ne
          compte qu'une fois par numéro. Sur votre téléphone, l'application vous permet de choisir un ou
          deux signalements à la place : cela attrape plus de spam, mais peut bloquer un numéro légitime
          signalé une seule fois. Ce n'est pas infaillible. Quelqu'un pourrait créer de fausses identités de
          signalement. Le seuil limite les dégâts, et tout le processus est visible par chacun, qui peut le
          contester.
        </p>
        <p>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/data/blocklist.json">Voir le fichier de liste (vide aujourd'hui) &#8599;</a><br>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/scripts/tally.py">Lire le script de comptage &#8599;</a><br>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/commits/main/data/blocklist.json">Suivre chaque modification &#8599;</a>
        </p>
      </div>
      <div class="code-card" aria-label="Exemple d'entrée de liste de blocage">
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
          Exemple seulement. Un numéro n'apparaît dans le vrai fichier qu'après l'ajout par le comptage public.
          Une entrée correspondante de la liste Autoriser l'en empêche.
        </p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="section-inner">
      <p class="section-kicker">Des listes pour votre pays</p>
      <h2>Suivez une liste, ou publiez la vôtre</h2>
      <p class="section-lead">
        Le catalogue intégré à l'application renvoie vers des listes pour la France, la Suisse, l'Espagne et
        l'Italie, y compris des plages de démarchage et des listes tierces de l'application Begone. Chaque entrée
        indique son mainteneur et prévient lorsqu'une liste peut bloquer des appelants légitimes. Hashwall ne
        garantit pas les listes tierces : lisez l'avertissement avant d'en suivre une. Vos propres listes
        fonctionnent avec les numéros internationaux de tous les pays.
      </p>
      <div class="list-cards">
        <article class="list-card">
          <h3>Utiliser le catalogue</h3>
          <p>
            Ouvrez <strong>Communauté</strong> dans l'application pour parcourir les listes recommandées, voir leur
            taille et en suivre une. Vous pouvez aussi coller vous-même l'adresse de n'importe quelle liste.
          </p>
          <a class="text-link" href="https://github.com/g4bcloud/hashwall-data/blob/main/data/catalog.json">Parcourir catalog.json &#8599;</a>
        </article>
        <article class="list-card">
          <h3>Publier une liste</h3>
          <p>
            Une liste est un fichier texte, JSON ou CSV, à une adresse web publique et stable. Utilisez des entrées
            <code>+</code>, une par ligne, et <code>#</code> pour un chiffre joker. Gardez l'adresse stable et
            expliquez comment signaler les erreurs.
          </p>
          <a class="text-link" href="{{ "/fr/list-format" | relative_url }}">Lire le format des listes</a>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-tinted">
    <div class="section-inner pricing">
      <div>
        <p class="section-kicker">Prix</p>
        <h2>Payez une fois. Sans abonnement.</h2>
        <p>
          Au lancement, Hashwall coûtera <strong>1,99 € une seule fois</strong> sur l'App Store. Chaque nouvelle
          installation bénéficie d'abord d'un essai gratuit de 30 jours de l'application complète. Bloquer vos propres
          numéros et plages reste gratuit, avec ou sans achat.
        </p>
        <p>
          L'essai et le déblocage couvrent le suivi, la mise à jour et l'importation de listes, ainsi que le signalement
          de spam. Quand l'essai se termine sans déblocage, les listes suivies restent visibles et continuent de bloquer
          avec leurs dernières données téléchargées. Ajouter, mettre à jour et importer des listes, et signaler, s'arrêtent
          jusqu'au déblocage.
        </p>
      </div>
      <div class="price-card">
        <span class="price-amount">1,99 €</span>
        <span class="price-once">achat unique</span>
        <ul>
          <li>Essai complet de 30 jours</li>
          <li>Sans abonnement</li>
          <li>Un seul paiement, sans renouvellement</li>
          <li>Vos propres listes restent gratuites</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="section-inner section-intro">
      <p class="section-kicker">Questions</p>
      <h2>Les réponses courtes</h2>
      <details>
        <summary>Hashwall voit-il qui m'appelle ?</summary>
        <p>
          Non. iOS effectue le blocage sur l'appareil, à partir des listes que l'application installe. Hashwall télécharge
          des fichiers de listes ; il ne reçoit pas vos appels entrants.
        </p>
      </details>
      <details>
        <summary>Une liste que je suis peut-elle bloquer quelqu'un que j'ai autorisé ?</summary>
        <p>
          Non. Votre liste Autoriser s'applique par-dessus toutes les autres listes. Vous pouvez aussi désactiver ou supprimer
          une liste, et l'application vous prévient lorsqu'une liste est assez large pour attraper des appelants légitimes.
        </p>
      </details>
      <details>
        <summary>L'application est-elle open source ?</summary>
        <p>
          Non. L'application est fermée. La liste communautaire, la liste Autoriser, le catalogue, le circuit de signalement et
          ces pages sont ouverts, car ce sont les éléments qui décident de ce que bloque la liste communautaire.
        </p>
      </details>
      <details>
        <summary>Que se passe-t-il avec une liste plus grande que ce qu'iOS accepte ?</summary>
        <p>
          Hashwall installe les entrées par lots, dans l'ordre que vous avez choisi. Il apprend la taille acceptée par votre
          téléphone et indique la part active de chaque liste. Une liste qui ne tient qu'en partie est signalée dans
          l'application, au lieu d'échouer en silence.
        </p>
      </details>
      <details>
        <summary>Puis-je signaler un numéro sans rendre mon signalement public ?</summary>
        <p>
          Non. Les signalements passent par des tickets GitHub publics, et votre compte GitHub est visible sur le ticket.
          Ne signalez pas les numéros de personnes que vous connaissez, et n'ajoutez aucun détail personnel. Les données de
          signalement conservées se limitent au numéro signalé, à un hachage à sens unique de l'identifiant aléatoire de
          l'installation, et au jour. Le signalement public n'est pas encore ouvert. Voir la
          <a href="{{ "/fr/privacy" | relative_url }}">politique de confidentialité</a>.
        </p>
      </details>
      <details>
        <summary>Et si un numéro est bloqué par erreur ?</summary>
        <p>
          Pour la liste communautaire, ouvrez un ticket public pour demander que le numéro soit protégé dans la liste Autoriser.
          Les numéros de cette liste ne sont jamais ajoutés, quel que soit le nombre de signalements. Pour une liste tierce,
          contactez son mainteneur, ou désactivez la liste dans l'application.
        </p>
      </details>
    </div>
  </section>

  <section class="section section-final">
    <div class="section-inner final-inner">
      <h2>Lisez la liste avant de lui faire confiance</h2>
      <p>Les données, les règles et l'historique sont tous publics.</p>
      <div class="hero-actions">
        <a class="button button-primary" href="https://github.com/g4bcloud/hashwall-data">Explorer le dépôt &#8599;</a>
        <a class="button button-secondary" href="{{ "/fr/list-format" | relative_url }}">Publier votre propre liste</a>
      </div>
    </div>
  </section>
</main>
