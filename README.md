# Awesome RGAA [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Une sélection de ressources pour comprendre le Référentiel général d’amélioration de l’accessibilité (RGAA), concevoir des services numériques accessibles et les auditer.

## Contents

- [Référentiels et textes officiels](#référentiels-et-textes-officiels)
- [RGAA 5 en version bêta](#rgaa-5-en-version-bêta)
- [Dépôts officiels](#dépôts-officiels)
- [Méthodologie et outils d’audit](#méthodologie-et-outils-daudit)
- [Extensions de navigateur](#extensions-de-navigateur)
- [Couleurs et contrastes](#couleurs-et-contrastes)
- [Lecteurs d’écran et technologies d’assistance](#lecteurs-décran-et-technologies-dassistance)
- [Accessibilité mobile](#accessibilité-mobile)
- [Accessibilité PDF et bureautique](#accessibilité-pdf-et-bureautique)
- [Systèmes de design et composants accessibles](#systèmes-de-design-et-composants-accessibles)
- [Tests automatisés et CI/CD](#tests-automatisés-et-cicd)
- [Guides techniques](#guides-techniques)
- [Rapports d’audit et retours d’expérience](#rapports-daudit-et-retours-dexpérience)
- [Formations et ressources pédagogiques](#formations-et-ressources-pédagogiques)
- [Communautés et veille](#communautés-et-veille)

## Référentiels et textes officiels

- [RGAA 4.1.2](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) - Critères et tests classés par thématique, avec les correspondances WCAG et les cas particuliers.
- [Obligations légales en France](https://accessibilite.numerique.gouv.fr/obligations/) - Présente les organismes concernés et les documents à publier.
- [European Accessibility Act (EAA) — Directive (UE) 2019/882](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A32019L0882) - Texte officiel en français des exigences européennes d’accessibilité applicables à certains produits et services.
- [Application de l’EAA en France (DGCCRF)](https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/professionnels-vos-produits-et-services-doivent-etre-conformes-la-directive-accessibilite) - Fiche pratique pour identifier les produits et services concernés, les obligations des professionnels et les exemptions.
- [Norme européenne EN 301 549](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/) - Versions de la norme européenne sur les exigences d’accessibilité des produits et services numériques.
- [EN 301 549 v4.1.1 (PDF, septembre 2026)](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf) - Texte de la norme en anglais, avec les exigences pour le web, les documents non web et les logiciels aux chapitres 9 à 11.
- [WCAG 2.2 (traduction française officielle)](https://www.w3.org/Translations/WCAG22-fr/) - Les règles internationales pour l'accessibilité des contenus web, dans leur version française publiée par le W3C.
- [WCAG2ICT (W3C)](https://www.w3.org/TR/wcag2ict-22/) - Guide en anglais pour interpréter les critères des WCAG 2.2 dans les documents et logiciels non web.

## RGAA 5 en version bêta

> La DINUM a publié la bêta le 17 décembre 2026. Le RGAA 5 n’est pas encore applicable. Le RGAA 4.1.2 reste en vigueur.

- [Site officiel du RGAA 5 bêta](https://rgaa5.accessibilite.numerique.gouv.fr/) - Accès aux trois référentiels, au glossaire et aux environnements de test.
- [Référentiel web](https://rgaa5.accessibilite.numerique.gouv.fr/rgaa/web/) - Critères et tests pour les sites et applications web.
- [Référentiel mobile](https://rgaa5.accessibilite.numerique.gouv.fr/rgaa/mobile/) - Critères et tests pour les applications mobiles.
- [Référentiel bureautique](https://rgaa5.accessibilite.numerique.gouv.fr/rgaa/bureautique/) - Critères et tests pour les documents bureautiques.
- [Environnements de test du RGAA 5](https://rgaa5.accessibilite.numerique.gouv.fr/environnement/) - Combinaisons de systèmes, de logiciels et de technologies d’assistance à utiliser selon le support.
- [Modèles de déclaration d’accessibilité du RGAA 5](https://rgaa5.accessibilite.numerique.gouv.fr/modele/) - Exemples pour le web et les applications mobiles, avec une rubrique dédiée aux points bloquants.
- [Glossaire du RGAA 5](https://rgaa5.accessibilite.numerique.gouv.fr/glossaire/) - Définitions des termes employés dans les critères et les tests.
- [Documents de référence du RGAA 5](https://rgaa5.accessibilite.numerique.gouv.fr/reference/) - Normes et sources techniques utilisées pour élaborer la bêta.
- [Note de révision du RGAA 4.1.2 vers le RGAA 5](https://rgaa5.accessibilite.numerique.gouv.fr/notes/) - Présente les changements entre les deux versions.
- [Communiqué du 17 décembre 2026](https://www.modernisation.gouv.fr/presse/accessibilite-numerique-letat-publie-la-version-beta-du-rgaa-5) - Présente les évolutions du référentiel et le transfert des missions d’accessibilité numérique à la DITSP au 1er janvier 2027.
- [Sources du RGAA 5 dans DISIC/RGAA5](https://github.com/DISIC/RGAA5/tree/main/rgaa) - Documentation sur l’organisation des sources et la génération des données.
- [Critères et tests en Markdown](https://github.com/DISIC/RGAA5/tree/main/rgaa/content/criteres) - Un dossier par critère, avec les tests et les notes techniques pour chaque support concerné.
- [Critères du RGAA 5 en JSON](https://github.com/DISIC/RGAA5/blob/main/rgaa/data/5/criteres.json) - Fichier généré à partir des sources pour exploiter les critères dans un outil.
- [Explorateur du RGAA 5 (Neodyr)](https://neodyr.com/rgaa-5/) - Recherche plein texte et filtres par support pour parcourir les critères.
- [Analyse technique du RGAA 5 (Neodyr)](https://neodyr.com/blog/rgaa-5-referentiel-en-ligne-github.html) - Présentation des évolutions de la structure du référentiel et de ses thématiques.

## Dépôts officiels

- [betagouv/a11y-generateur-declaration](https://github.com/betagouv/a11y-generateur-declaration) - Code source du formulaire qui génère une déclaration d’accessibilité.
- [DISIC/Ara](https://github.com/DISIC/Ara) - Plateforme web open source permettant de réaliser des audits RGAA et de générer les rapports et déclarations.
- [DISIC/RGAA5](https://github.com/DISIC/RGAA5) - Code du site de la bêta du RGAA 5 et du téléservice de dépôt des déclarations d’accessibilité.
- [GouvernementFR/dsfr](https://github.com/GouvernementFR/dsfr) - Code source des composants du Système de design de l’État.

## Méthodologie et outils d’audit

- [Évaluation de la conformité](https://accessibilite.numerique.gouv.fr/obligations/evaluation-conformite/) - Explique comment constituer un échantillon de pages et choisir les environnements de test.
- [Méthodologie de test du RGAA](https://accessibilite.numerique.gouv.fr/ressources/methodologie-de-test/) - Décrit les manipulations à effectuer pour vérifier chaque test du référentiel.
- [Kit d’audit RGAA](https://accessibilite.numerique.gouv.fr/ressources/kit-audit/) - Modèles de documents pour consigner les résultats et rédiger le rapport.
- [Diagnostic Flash (DesignGouv)](https://design.numerique.gouv.fr/outils/diagnostic-flash/) - Outil officiel d'estimation rapide et partielle de l'accessibilité d'un site, utilisable sans expertise technique.
- [Grilles d'audit Copsaé](https://github.com/copsae/outils-audits-accessibilite) - Grilles d'audit RGAA (conformité complète, audit flash, graphisme) maintenues par un collectif d'organismes publics.
- [La-Va11ydette](https://github.com/Orange-OpenSource/La-Va11ydette) - Application web open source d'Orange qui facilite les audits d'accessibilité grâce à une checklist RGAA adaptable à ses besoins.
- [Asqatasun](https://gitlab.com/asqatasun/Asqatasun) - Moteur d'audit open source français conçu pour évaluer la conformité RGAA de pages ou de parcours complets.
- [Générateur de déclaration d’accessibilité](https://betagouv.github.io/a11y-generateur-declaration/) - Aide à rédiger une déclaration à partir des résultats d’un audit.

## Extensions de navigateur

- [Assistant RGAA](https://github.com/boscop-fr/assistant-rgaa) - Extension créée par la DINUM et maintenue par Boscop pour faciliter la vérification des critères et tests RGAA directement dans le navigateur.
- [UC-Compagnon](https://chromewebstore.google.com/detail/uc-compagnon/mlaicbfelpfklafamaplfgkmhhnahoaa) - Extension d'Urbilog qui centralise les 106 critères RGAA (tests, instructions et références) directement dans le navigateur.
- [HeadingsMap](https://addons.mozilla.org/fr/firefox/addon/headingsmap/) - Extension permettant d'inspecter la hiérarchie des titres (h1 à h6) et les zones ARIA d'une page.
- [Accessibility Insights for Web](https://accessibilityinsights.io/) - Extension open source de Microsoft incluant un outil pour visualiser l'ordre de tabulation et en vérifier la cohérence (critère 12.8 du RGAA).
- [axe DevTools](https://www.deque.com/axe/devtools/) - Extension de tests automatisés basée sur le moteur open source axe-core.
- [WAVE pour Firefox](https://addons.mozilla.org/fr/firefox/addon/wave-accessibility-tool/) - Affiche les erreurs détectées et les éléments à vérifier directement dans la page.

## Couleurs et contrastes

- [Colour Contrast Analyser (CCA)](https://vispero.com/colour-contrast-analyser/) - Logiciel de référence pour mesurer les ratios de contraste texte et composants graphiques.
- [Tanaguru Contrast-Finder](https://contrast-finder.tanaguru.com/?lang=fr) - Propose des couleurs proches de la teinte initiale pour atteindre le rapport de contraste choisi.
- [Vérificateur de contraste WebAIM](https://webaim.org/resources/contrastchecker/) - Compare deux couleurs aux seuils WCAG pour le texte courant, le grand texte et les composants graphiques.

## Lecteurs d’écran et technologies d’assistance

- [NVDA (NonVisual Desktop Access)](https://www.nvaccess.org/) - Lecteur d'écran gratuit et open source de référence sous Windows.
- [Guide de NVDA en français](https://download.nvaccess.org/documentation/userGuide.html?lang=fr) - Décrit les commandes de navigation par titre, lien, tableau ou champ de formulaire.
- [Guide de VoiceOver pour Mac](https://support.apple.com/fr-fr/guide/voiceover/welcome/mac) - Explique comment parcourir une page et interagir avec ses éléments au clavier.
- [TalkBack sur Android](https://support.google.com/accessibility/android/answer/6283677?hl=fr) - Présente les gestes et commandes du lecteur d’écran de Google.
- [Orca](https://gnome.pages.gitlab.gnome.org/orca/) - Lecteur d'écran open source pour les environnements Linux / GNOME.

## Accessibilité mobile

- [RAAM 1.1](https://accessibilite.public.lu/fr/raam1.1/) - Référentiel d'évaluation de l'accessibilité des applications mobiles (iOS et Android).
- [Guides mobiles d’Orange](https://a11y-guidelines.orange.com/fr/mobile/) - Recommandations de conception et exemples de développement pour Android et iOS.

## Accessibilité PDF et bureautique

- [Créer un PDF accessible avec Word ou LibreOffice (DesignGouv)](https://design.numerique.gouv.fr/outils/checklist-pdf/) - Liste des vérifications à faire dans le document source et lors de l’export.
- [RAPDF 1.1 du Luxembourg](https://accessibilite.public.lu/fr/rapdf1.1/referentiel-technique.html) - Critères et procédures de test pour auditer un document PDF.
- [veraPDF](https://verapdf.org/) - Validateur open source qui contrôle les exigences vérifiables automatiquement des profils PDF/UA-1 et PDF/UA-2.
- [PDF A11y Checker](https://github.com/neodyr/pdf-a11y-checker) - Outil libre de diagnostic préliminaire dans le navigateur, avec grilles de vérification manuelle et version hors ligne.

## Systèmes de design et composants accessibles

- [Composants d’interface riche (AcceDe Web)](https://www.accede-web.com/notices/interface-riche/) - Décrit le balisage, la gestion du focus et les interactions au clavier attendues pour chaque composant.
- [Fenêtre modale du DSFR](https://github.com/GouvernementFR/dsfr/tree/main/src/dsfr/component/modal) - Exemples et code du composant pour étudier la gestion du focus et les interactions au clavier.

## Tests automatisés et CI/CD

- [axe-core](https://github.com/dequelabs/axe-core) - Moteur JavaScript de détection automatique de problèmes d’accessibilité à intégrer aux tests d’une application.
- [Playwright Accessibility Testing](https://playwright.dev/docs/accessibility-testing) - Intégration d'audits automatisés axe-core dans les tests de bout en bout.
- [Pa11y](https://github.com/pa11y/pa11y) - Outil en ligne de commande open source pour lancer des tests d'accessibilité automatisés sur des pages web, intégrable en intégration continue.
- [Pa11y CI](https://github.com/pa11y/pa11y-ci) - Lance les contrôles sur une liste de pages et permet de définir un seuil d’erreurs pour l’intégration continue.

## Guides techniques

- [Orange A11y Guidelines](https://a11y-guidelines.orange.com/fr/) - Recommandations pratiques de développement, design et rédaction accessible en français.
- [Guides méthodologiques DesignGouv](https://design.numerique.gouv.fr/accessibilite-numerique/) - Fiches pratiques pour les développeurs, designers et chefs de projet du secteur public.
- [Notice d'accessibilité AcceDe Web](https://www.accede-web.com/) - Guides détaillés de conception et d'intégration HTML/CSS/ARIA.
- [Référentiel Opquast](https://checklists.opquast.com/fr/qualite-numerique/) - Règles d'assurance qualité web incluant de nombreux prérequis liés à l'accessibilité.
- [Outils d’accessibilité et technologies d’assistance (MDN)](https://developer.mozilla.org/fr/docs/Learn_web_development/Core/Accessibility/Tooling) - Explique comment compléter les vérifications automatiques par des essais au clavier et au lecteur d’écran.

## Rapports d’audit et retours d’expérience

- [Audit RGAA 4.1.2 de Bordeaux Métropole (PDF, 2024)](https://www.bordeaux-metropole.fr/sites/MET-BXMETRO-DRUPAL/files/2024-10/Rapport-Audit-RGAA-v4.1.2-Bordeaux-Metropole_V1.0_2024-09-13.pdf) - Exemple de rapport français qui détaille les non-conformités relevées sur un site de collectivité.
- [Audit de BEE SECURE au Luxembourg](https://accessibilite.public.lu/fr/rapports/2025/complets/bee-secure.lu/) - Exemple de rapport fondé sur le RAWeb 1, avec échantillon, environnement de test et calcul du taux de conformité.
- [Bilan des contrôles de 2025 au Luxembourg](https://accessibilite.public.lu/fr/news/2026-01-30-synthese-2025.html) - Analyse des résultats de la campagne annuelle de contrôle de l’accessibilité numérique.

## Formations et ressources pédagogiques

- [Formations DesignGouv](https://design.numerique.gouv.fr/formations/) - Formations en ligne gratuites à destination des agents publics, développeurs et designers.
- [Concevez un contenu web accessible (OpenClassrooms)](https://openclassrooms.edu/fr/courses/6691346-concevez-un-contenu-web-accessible) - Cours en accès libre pour s'initier à l'accessibilité web et découvrir les technologies d'assistance.
- [MOOC Accessibilité numérique (Inria, FUN-MOOC)](https://www.fun-mooc.fr/fr/cours/accessibilite-numerique/) - Le support pédagogique de référence pour comprendre les situations de handicap et les technologies d'assistance.
- [Conférences Paris Web en replay](https://www.paris-web.fr/revoir) - Des centaines de conférences gratuites en français sur la qualité web et la mise en œuvre concrète du RGAA, depuis 2006.
- [Jeu de l’OAA (DesignGouv)](https://design.numerique.gouv.fr/outils/jeu-de-oaa/) - Atelier pour organiser en équipe la mise en accessibilité d’un service numérique.

## Communautés et veille

- [Liste de discussion officielle RGAA (Renater)](https://groupes.renater.fr/sympa/info/rgaa) - Liste d'entraide animée par la communauté et l'équipe DesignGouv.
- [Design Systems France](https://designsystems.fr/) - Collectif francophone réunissant designers produit et développeurs autour des systèmes de design accessibles.
- [A11y France](https://a11yfrance.org/) - Association fédérant les professionnels de l'accessibilité numérique en France.
- [Paris Web](https://www.paris-web.fr/) - Conférences et communauté francophone historique autour de la qualité web et de l'accessibilité.
- [Actualités de l’accessibilité numérique au Luxembourg](https://accessibilite.public.lu/fr/news/) - Articles francophones sur les référentiels, les contrôles et les pratiques d’audit.
- [Recensement des outils d'accessibilité numérique (data.gouv.fr, 2026)](https://www.data.gouv.fr/datasets/outils-gratuits-pour-tester-laccessibilite-numerique-dun-site-ou-dun-document-2026) - Jeu de données public comparant les outils gratuits de test de l'accessibilité utilisés en France.

## Contributing

Pour proposer une ressource, consultez le [guide de contribution](CONTRIBUTING.md) et les [pratiques d’accessibilité du dépôt](ACCESSIBILITY.md). Les outils de surcouche automatique sont exclus de la sélection.
