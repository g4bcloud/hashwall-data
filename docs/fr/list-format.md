---
title: Format des listes
lang: fr
key: list-format
slug: list-format
---

# Publier une liste Hashwall

Chacun peut publier une liste de numéros de spam à suivre par les utilisateurs de Hashwall. Une liste est simplement un fichier à une adresse `https://`, par exemple un fichier dans un dépôt GitHub. Les personnes collent l'adresse dans **Communauté → Ajouter une liste**. Un lien GitHub classique vers un fichier (`https://github.com/vous/depot/blob/main/liste.txt`) fonctionne.

Les listes peuvent seulement **bloquer** des numéros. Elles ne peuvent ni autoriser de numéros, ni définir des noms d'appelants, et la liste Autoriser de l'utilisateur passe toujours en premier.

## Format texte

Une entrée par ligne. Les lignes qui commencent par `+` sont des entrées. Les lignes `//` peuvent contenir des détails facultatifs. Toute autre ligne est ignorée.

```text
// name: Plages de démarchage français
// description: Préfixes utilisés pour les appels non sollicités
// maintainer: votre-nom-github

+33162000000        // un numéro
+3316212####        // une plage : 10 000 numéros
```

## Format JSON

```json
{
  "version": 1,
  "name": "Plages de démarchage français",
  "description": "Préfixes utilisés pour les appels non sollicités",
  "maintainer": "votre-nom-github",
  "numbers": ["+33162000000"],
  "ranges": ["+3316212####"]
}
```

Le `blocklist.json` propre à Hashwall est une liste valide dans ce format.

## Format CSV

Le CSV doit avoir une ligne d'en-tête avec une colonne nommée `numero` ou `number`. Les autres colonnes sont ignorées, et les champs entre guillemets standard fonctionnent, de sorte que les notes peuvent contenir des virgules.

```csv
numero,categoria,segnalazioni,note
+390212345678,truffa,3,"Finta comunicazione, con virgola"
+393356362848,pubblicita,1,"Promozioni"
```

## Fichiers Begone

Hashwall lit aussi les fichiers de liste de propriétés (`.xml`/`.plist`) utilisés par l'application Begone. Les listes Begone existantes fonctionnent donc telles quelles. Seules les entrées de catégorie `0` (blocage) sont utilisées. Les titres et les autres catégories sont ignorés, car les listes de Hashwall ne peuvent pas nommer les appelants.

## Règles

- Les numéros sont au format international avec l'indicatif du pays : `+33162000000`.
- `#` est un chiffre joker et doit se trouver à la fin. Jusqu'à 6 par entrée (1 000 000 de numéros).
- Une liste peut contenir jusqu'à 250 000 entrées, peser au plus 8 Mo, et couvrir au plus 25 millions de numéros une fois les entrées qui se chevauchent fusionnées. Les listes plus grandes sont rejetées. (Les listes françaises sont volumineuses : un seul préfixe de démarchage comme `+33162######` représente à lui seul un million de numéros.)
- Les entrées invalides sont ignorées, et l'utilisateur est informé de leur nombre.
- Les noms et descriptions sont tronqués à 80 caractères ; les caractères de contrôle sont supprimés.

## Être un bon mainteneur

- Ne listez que des numéros que vous avez de bonnes raisons de croire indésirables. Bloquer à tort le vrai numéro de quelqu'un a un coût, et les utilisateurs peuvent cesser de suivre les listes qui causent ce problème.
- Indiquez qui vous êtes et comment les gens peuvent signaler des erreurs, par exemple dans le README du dépôt.
- Gardez l'adresse stable. Déplacer ou supprimer le fichier interrompt les mises à jour pour tous ceux qui le suivent.
