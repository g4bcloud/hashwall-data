---
title: Politique de confidentialité
lang: fr
key: privacy
slug: privacy
---

# Politique de confidentialité

_Dernière mise à jour : 2026-12-06_

## En bref

Hashwall n'a ni compte, ni analyse d'usage, ni publicité. Vos listes de blocage, d'autorisation et de noms d'appelants
restent sur votre iPhone. Hashwall ne lit ni vos contacts, ni votre journal d'appels, ni vos messages.

C'est iOS, et non Hashwall, qui bloque les appels. Hashwall fournit à iOS des listes de numéros et ne voit jamais vos
appels entrants ou sortants.

## Ce qui reste sur votre appareil

- Vos entrées de blocage, d'autorisation et de noms d'appelants, y compris les plages avec jokers.
- Les copies des listes que vous suivez, les réglages comme votre seuil de signalement, et l'état de déblocage de l'application.
- Un identifiant de signalement aléatoire, généré pour cette installation. Ce n'est ni votre identifiant Apple, ni votre numéro de téléphone, ni votre adresse e-mail.
- Les signalements en attente d'envoi.
- La date de début d'essai dans le trousseau iOS (Keychain), et la date de premier téléchargement signée par Apple.

L'application utilise ces données pour fonctionner. Elle n'envoie ni vos listes, ni vos réglages, ni vos contacts, ni votre journal d'appels.

## Ce qui quitte votre appareil

### Téléchargement des listes

L'application télécharge la liste communautaire et ses données de comptage depuis jsDelivr, qui sert le dépôt public du projet.
Elle télécharge toute autre liste que vous suivez depuis l'adresse web de cette liste. Comme pour toute requête web, l'hébergeur peut voir votre adresse IP. Hashwall n'ajoute ni votre nom, ni votre identifiant Apple, ni votre identifiant de signalement à ces requêtes.

### Signaler un numéro de spam

Le signalement est facultatif. L'application ouvre dans votre navigateur un ticket GitHub public prérempli, et vous choisissez si vous appuyez sur **Submit new issue**. Il faut un compte GitHub pour l'envoyer.

Le contenu du ticket comprend :

- le numéro de téléphone que vous signalez,
- un hachage à sens unique de l'identifiant de signalement aléatoire de cette installation, créé sur votre appareil,
- l'heure du signalement.

Le ticket est public et relié au compte GitHub avec lequel vous l'envoyez. Hashwall ne peut pas le rendre anonyme vis-à-vis de GitHub. Il reste aussi public si l'automatisation le ferme.

Une action GitHub valide le signalement et écrit dans ce dépôt public un enregistrement réduit : le numéro, un hachage à sens unique, le **jour** (et non l'heure), et le motif choisi dans une liste fixe (démarchage ou appel automatisé, arnaque ou fraude, paris ou jeux d'argent, politique, sondage ou spam général). Le texte libre n'est jamais conservé. Les données publiques incluent aussi `report-counts.json`, de sorte qu'un numéro peut apparaître publiquement avec un ou plusieurs signalements de personnes différentes, avant même d'atteindre le seuil de blocage par défaut. Par défaut, trois signalements de personnes différentes ajoutent un numéro à la liste de blocage communautaire. L'application vous permet de descendre ce seuil à un ou deux signalements pour votre propre téléphone.

**Ne signalez pas les numéros de personnes que vous connaissez, et n'incluez aucun détail personnel dans le ticket.**

### Achats

Apple traite le paiement du déblocage et les éventuels remboursements. Hashwall ne voit pas vos coordonnées de paiement. L'application reçoit de Apple l'état signé de la transaction pour débloquer les fonctionnalités payantes. La gestion de cette transaction par Apple relève des conditions et de la politique de confidentialité d'Apple.

## Durée de conservation

Les données locales restent jusqu'à ce que vous supprimiez les données de l'application ou que vous la désinstalliez. iOS peut conserver la date d'essai dans le trousseau après une réinstallation, ce qui empêche une réinstallation de relancer l'essai.

Les tickets GitHub publics et les enregistrements de signalement réduits n'ont pas de calendrier de suppression fixe. Ils restent dans l'historique du dépôt jusqu'à leur suppression. Comme les enregistrements réduits ne contiennent qu'un hachage, le projet ne peut pas dire, à partir du seul hachage, lesquels proviennent de votre installation. Le ticket reste visible sous votre compte GitHub, comme tout ticket que vous ouvrez.

## Vos choix

- Ne suivez pas de listes tierces et n'envoyez pas de signalements si vous ne voulez pas que ces requêtes quittent votre appareil.
- Désinstaller l'application supprime ses listes, réglages et file d'envoi locaux. iOS peut conserver la date d'essai dans le trousseau, comme décrit ci-dessus.
- Pour demander la suppression d'un numéro de la liste publique, ouvrez un [ticket GitHub](https://github.com/g4bcloud/hashwall-data/issues). N'y publiez aucun détail privé.

## Enfants

Hashwall ne s'adresse pas aux enfants. Ne l'utilisez pas pour signaler des numéros appartenant à des enfants ou à d'autres personnes que vous connaissez.

## Modifications

Les modifications de cette politique seront publiées sur cette page, avec une nouvelle date.

## Contact

Le contact du projet est sa [page publique de tickets GitHub](https://github.com/g4bcloud/hashwall-data/issues). N'y publiez aucune information personnelle. Le projet ne publie pas actuellement d'adresse de contact privée.
