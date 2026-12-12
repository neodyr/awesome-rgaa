# Accessibilité de ce dépôt

Ce dépôt est une liste de liens : son contenu est volontairement simple et sa source Markdown respecte des règles de base d'accessibilité, pour servir d'exemple concret.

## Ce qui est garanti dans le fichier README.md

- **Hiérarchie de titres stricte** : un seul titre de niveau 1 (`#`), puis des titres de niveau 2 (`##`) sans saut de niveau, permettant une navigation efficace par lecteur d'écran.
- **Sommaire renvoyant vers les titres** : chaque entrée du sommaire pointe vers une ancre de titre correspondante.
- **Intitulés de liens explicites** : les liens portent le nom de la ressource (« RGAA 4.1.2 », « DISIC/Ara ») et jamais de formulations vagues du type « cliquez ici » ou « en savoir plus ».
- **Descriptions courtes et factuelles** : chaque ressource est décrite en une phrase, sans jargon superflu.
- **Langue déclarée** : le document est intégralement en français.
- **Pas d'images** : la liste n'utilise aucune image, donc aucun texte alternatif n'est nécessaire.

## Contributions

Lors d'une Pull Request, merci de conserver ces pratiques :

- Ajoutez votre ressource dans la catégorie existante la plus proche, sans créer de nouveau niveau de titre.
- Rédigez l'intitulé du lien avec le nom de la ressource (pas son URL).
- Terminez la description par un point et gardez-la en une phrase.
- Écrivez en français.

Le lint automatique [`awesome-lint`](https://github.com/sindresorhus/awesome-lint) vérifie une partie de ces règles (format des entrées, sommaire, structure) à chaque modification.
