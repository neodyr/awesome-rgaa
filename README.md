# Awesome RGAA [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Une liste collaborative de ressources francophones dédiées au RGAA (Référentiel général d'amélioration de l'accessibilité), aux normes européennes et à l'accessibilité numérique.

L'objectif de ce dépôt est de centraliser les référentiels officiels, dépôts open source, outils d'audit, extensions de navigateur et guides techniques utiles aux auditeurs, développeurs et designers francophones.

## Contents

- [Référentiels et textes officiels](#référentiels-et-textes-officiels)
- [RGAA 5 (Travaux en cours)](#rgaa-5-travaux-en-cours)
- [Dépôts GitHub officiels (DINUM / DISIC)](#dépôts-github-officiels-dinum--disic)
- [Outils d'audit et extensions](#outils-daudit-et-extensions)
- [Tests de contraste et lecteurs d'écran](#tests-de-contraste-et-lecteurs-décran)
- [Design Systems et guides techniques](#design-systems-et-guides-techniques)
- [Communautés et veille](#communautés-et-veille)
- [Formations et ressources pédagogiques](#formations-et-ressources-pédagogiques)
- [Contribuer](#contribuer)

## Référentiels et textes officiels

- [RGAA 4.1.2 (Site officiel)](https://accessibilite.numerique.gouv.fr/) - Le référentiel actuellement opposable en France (13 thématiques, 106 critères, 258 tests).
- [RAAM 1.1](https://accessibilite.public.lu/fr/raam1.1/) - Référentiel d'évaluation de l'accessibilité des applications mobiles (iOS et Android).
- [Norme européenne EN 301 549](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/) - Exigences d'accessibilité pour les produits et services TIC en Europe (base de l'European Accessibility Act).
- [WCAG 2.2 (traduction française officielle)](https://www.w3.org/Translations/WCAG22-fr/) - Les règles internationales pour l'accessibilité des contenus web, dans leur version française publiée par le W3C.
- [Générateur de déclaration d'accessibilité](https://betagouv.github.io/a11y-generateur-declaration/) - Outil officiel de la DINUM pour générer une déclaration conforme.

## RGAA 5 (Travaux en cours)

> **Note :** Le RGAA 5 est en cours de finalisation (entrée en vigueur prévue par décret en 2027). Seul le RGAA 4.1.2 reste applicable pour les audits légaux actuels.

- [Prévisualisation interactive des 129 critères du RGAA 5](https://neodyr.com/rgaa-5/) - Explorateur complet du corpus RGAA 5 (web, mobile, bureautique) avec filtres par support et recherche plein texte.
- [Analyse technique du dépôt RGAA 5](https://neodyr.com/blog/rgaa-5-referentiel-en-ligne-github.html) - Décryptage des 17 thématiques, des 569 tests et des évolutions structurelles issues du dépôt DISIC.
- [Sources et données JSON du RGAA 5 (DISIC)](https://github.com/DISIC/teleservice-conformite/tree/main/rgaa) - Dossier officiel contenant les fichiers Markdown et criteres.json du futur référentiel.

## Dépôts GitHub officiels (DINUM / DISIC)

- [DISIC/Ara](https://github.com/DISIC/Ara) - Plateforme web open source permettant de réaliser des audits RGAA et de générer les rapports et déclarations.
- [DISIC/teleservice-conformite](https://github.com/DISIC/teleservice-conformite) - Futur téléservice de dépôt des déclarations d'accessibilité et hébergement des sources du RGAA 5.
- [DISIC/RGAA](https://github.com/DISIC/RGAA) - Sources officielles des documents de référence du RGAA à partir de la version 4.
- [GouvernementFR/dsfr](https://github.com/GouvernementFR/dsfr) - Système de Design de l'État français, conçu nativement pour la conformité RGAA.

## Outils d'audit et extensions

- [Assistant RGAA](https://github.com/boscop-fr/assistant-rgaa) - Extension créée par la DINUM et maintenue par Boscop pour faciliter la vérification des critères et tests RGAA directement dans le navigateur.
- [axe DevTools](https://www.deque.com/axe/devtools/) - Extension de tests automatisés basée sur le moteur open source axe-core.
- [HeadingsMap](https://addons.mozilla.org/fr/firefox/addon/headingsmap/) - Extension permettant d'inspecter la hiérarchie des titres (h1 à h6) et les zones ARIA d'une page.
- [Playwright Accessibility Testing](https://playwright.dev/docs/accessibility-testing) - Intégration d'audits automatisés axe-core dans les tests de bout en bout.
- [UC-Compagnon](https://chromewebstore.google.com/detail/uc-compagnon/mlaicbfelpfklafamaplfgkmhhnahoaa) - Extension d'Urbilog qui centralise les 106 critères RGAA (tests, instructions et références) directement dans le navigateur.
- [La-Va11ydette](https://github.com/Orange-OpenSource/La-Va11ydette) - Application web open source d'Orange qui facilite les audits d'accessibilité grâce à une checklist RGAA adaptable à ses besoins.
- [Diagnostic Flash (DesignGouv)](https://design.numerique.gouv.fr/outils/diagnostic-flash/) - Outil officiel d'estimation rapide et partielle de l'accessibilité d'un site, utilisable sans expertise technique.
- [Grilles d'audit Copsaé](https://github.com/copsae/outils-audits-accessibilite) - Grilles d'audit RGAA (conformité complète, audit flash, graphisme) maintenues par un collectif d'organismes publics.
- [Asqatasun](https://gitlab.com/asqatasun/Asqatasun) - Moteur d'audit open source français conçu pour évaluer la conformité RGAA de pages ou de parcours complets.
- [Accessibility Insights for Web](https://accessibilityinsights.io/) - Extension open source de Microsoft incluant un inspecteur visuel de l'ordre de tabulation, très utile pour le critère 12.7 du RGAA.
- [Pa11y](https://github.com/pa11y/pa11y) - Outil en ligne de commande open source pour lancer des tests d'accessibilité automatisés sur des pages web, intégrable en intégration continue.

## Tests de contraste et lecteurs d'écran

- [Colour Contrast Analyser (CCA)](https://www.tpgi.com/color-contrast-checker/) - Logiciel de référence pour mesurer les ratios de contraste texte et composants graphiques.
- [Tanaguru Contrast-Finder](https://github.com/Tanaguru/Contrast-Finder) - Outil open source qui suggère des combinaisons de couleurs accessibles à partir d'une couleur de départ.
- [NVDA (NonVisual Desktop Access)](https://www.nvaccess.org/) - Lecteur d'écran gratuit et open source de référence sous Windows.
- [VoiceOver](https://www.apple.com/accessibility/) - Lecteur d'écran natif intégré à macOS et iOS.
- [TalkBack](https://support.google.com/accessibility/android/answer/6283677) - Lecteur d'écran natif intégré à Android.
- [Orca](https://gnome.pages.gitlab.gnome.org/orca/) - Lecteur d'écran open source pour les environnements Linux / GNOME.

## Design Systems et guides techniques

- [Orange A11y Guidelines](https://a11y-guidelines.orange.com/fr/) - Recommandations pratiques de développement, design et rédaction accessible en français.
- [Guides méthodologiques DesignGouv](https://design.numerique.gouv.fr/accessibilite-numerique/) - Fiches pratiques pour les développeurs, designers et chefs de projet du secteur public.
- [Notice d'accessibilité AcceDe Web](https://www.accede-web.com/) - Guides détaillés de conception et d'intégration HTML/CSS/ARIA.
- [Référentiel Opquast](https://checklists.opquast.com/fr/) - Règles d'assurance qualité web incluant de nombreux prérequis liés à l'accessibilité.

## Communautés et veille

- [Liste de discussion officielle RGAA (Renater)](https://groupes.renater.fr/sympa/info/rgaa) - Liste d'entraide animée par la communauté et l'équipe DesignGouv.
- [Design Systems France](https://designsystems.fr/) - Collectif francophone réunissant designers produit et développeurs autour des systèmes de design accessibles.
- [A11y France](https://a11yfrance.org/) - Association fédérant les professionnels de l'accessibilité numérique en France.
- [Paris Web](https://www.paris-web.fr/) - Conférences et communauté francophone historique autour de la qualité web et de l'accessibilité.
- [Recensement des outils d'accessibilité numérique (data.gouv.fr, 2026)](https://www.data.gouv.fr/datasets/outils-gratuits-pour-tester-laccessibilite-numerique-dun-site-ou-dun-document-2026) - Jeu de données public comparant les outils gratuits de test de l'accessibilité utilisés en France.

## Formations et ressources pédagogiques

- [Formations DesignGouv](https://design.numerique.gouv.fr/formations/) - Formations en ligne gratuites de la DINUM à destination des agents publics, développeurs et designers.
- [Concevez un contenu web accessible (OpenClassrooms)](https://openclassrooms.com/fr/courses/6691346-concevez-un-contenu-web-accessible) - Cours en accès libre pour s'initier à l'accessibilité web et découvrir les technologies d'assistance.
- [MOOC Accessibilité numérique (Inria, FUN-MOOC)](https://www.fun-mooc.fr/fr/cours/accessibilite-numerique/) - Le support pédagogique de référence pour comprendre les situations de handicap et les technologies d'assistance.
- [Conférences Paris Web en replay](https://www.paris-web.fr/revoir) - Des centaines de conférences gratuites en français sur la qualité web et la mise en œuvre concrète du RGAA, depuis 2006.

## Contribuer

Les contributions sont les bienvenues ! Consultez le fichier [CONTRIBUTING.md](CONTRIBUTING.md) pour connaître les règles d'ajout d'une ressource. Le fichier [ACCESSIBILITY.md](ACCESSIBILITY.md) documente les pratiques d'accessibilité respectées par ce dépôt.

> **Note :** Les outils de surcouche automatique (widgets « overlays ») ne sont pas acceptés dans cette liste.
