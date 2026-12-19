# SENTINEL-01 — Feuille de route produit jusqu'à 10.0

## Règle de livraison
Une version n'est marquée « livrée » que lorsque son code existe, que ses tests passent et que ses limites sont documentées. Un numéro de version ou une maquette ne vaut pas validation. Les fonctions nécessitant serveur, fournisseur externe, compte développeur Apple ou appareils de test restent « bloquées » tant que leurs prérequis ne sont pas réunis.

## Versions livrées

### 3.3 — Cinq fournisseurs IA [adaptateurs et interface livrés, validation/déploiement restants]
- Connecteurs OpenAI, Mistral, Claude (Anthropic), Gemini (Google) et Perplexity.
- Protocoles natifs Claude Messages et Gemini generateContent ; Chat Completions pour OpenAI, Mistral et Perplexity.
- Conservation et affichage des citations HTTPS fournies par Perplexity.
- Tests unitaires simulés des trois protocoles ajoutés.
- Restent à faire : tests avec comptes fournisseurs réels, secrets, hébergement, gestion des coûts, identité utilisateur, observabilité et audit.


### 3.2 — Supervision multi-fournisseurs [backend prototype livré, validation/déploiement restants]
- Répartition des agents entre OpenAI et Mistral, exécution parallèle et synthèse du Superviseur à partir des analyses terminées.
- Découverte des fournisseurs configurés et recherche Brave depuis l'interface connectée.
- Tests automatisés de répartition et de synthèse.
- Limites restantes : déployer le gateway, configurer les secrets, renforcer l'authentification individuelle et les quotas, auditer, évaluer la qualité et tester les parcours réels.


### 3.1 — Gateway multi-agents [backend prototype livré, déploiement et durcissement restants]
- API FastAPI conteneurisable, orchestration parallèle de six rôles via OpenAI/Mistral, recherche Brave.
- Authentification Bearer partagée, CORS par origine, limite de débit mémoire et interface frontend connectable.
- Tests automatisés backend et contrôles CI.
- Bloqueurs avant service réel : hébergement HTTPS, clés fournisseurs, identité individuelle, quotas distribués, observabilité, politique de données, évaluation qualité, audit et tests de charge.


### 3.0 — Intelligence Studio multi-agents [interface livrée, orchestration réelle à construire]
- Brief de mission, six rôles d’agents, consignes structurées et copie du plan.
- Raccourcis de recherche fédérée et d’assistants IA externes.
- Architecture cible documentée : API gateway, orchestrateur, adaptateurs fournisseurs, recherche/index, arbitrage, observabilité et contrôle des coûts.
- Limites : exécution manuelle via les sites externes ; aucun appel API, aucune agrégation automatique de réponses, aucun index Web propriétaire.
- Étapes nécessaires : backend, gestion des secrets, consentement et confidentialité, connecteurs sous licences/conditions compatibles, quotas, évaluations, tests de sécurité et financement des appels.


### 2.9 — Portail interactif NOVA [code livré, validation iPhone restante]
- Répertoire de ressources officielles avec recherche locale, filtres thématiques et cartes adaptées au mobile.
- Ouverture volontaire dans l’onglet courant et routage des demandes NOVA vers les destinations autorisées.
- Limites : catalogue éditorial statique, pas de recherche Internet générale, pas de lecture du contenu des pages ni de validation dynamique des sites.
- Validation restante : tester les filtres, les liens, le retour arrière et VoiceOver sur Safari iOS.


### 2.8 — Navigation Internet directe [code livré, validation iPhone restante]
- Les commandes « ouvre-moi une page » et « page internet » déclenchent une navigation vers le portail Cybermalveillance.
- Navigation dans l’onglet courant pour éviter les bloqueurs de fenêtres surgissantes sur Safari iOS.
- Tests CI dédiés à la détection d’intention et au routage.
- Validation restante : confirmer l’ouverture réelle sur Safari iPhone et vérifier le retour arrière vers SENTINEL-01.


### 2.7 — NOVA, guide interactif et portail web [code livré, validation appareil restante]
- Avatar animé accessible avec respect de la préférence de réduction des animations.
- Assistant local avec actions rapides, réponses prédéfinies et raccourcis contextualisés.
- Ouverture explicite de cinq portails officiels français via liste blanche ; aucun lien suspect utilisateur n’est ouvert automatiquement.
- Limites : aucune IA distante, aucun humain en ligne, aucune navigation autonome ni ouverture de page arbitraire. NOVA ne lit pas le contenu des pages web.
- Validation restante : tester les ouvertures de liens, fenêtres bloquées, VoiceOver et animations réduites sur Safari iOS.


### 2.6 — Registre local des incidents [code livré, validation appareil restante]
- Registre déclaratif de 30 événements maximum avec catégorie, état et prochaine action.
- Compteur, suppression individuelle et export JSON avec l’espace local.
- Limites : aucune transmission, alerte, assignation, collaboration ou conservation côté serveur.
- Validation restante : tester création, rechargement, suppression et export sur Safari iOS et navigateurs desktop.


### 2.5 — Espace de pilotage local [code livré, validation appareil restante]
- Interface enrichie et navigation à sept entrées.
- Inventaire local déclaratif (50 équipements maximum), checklist de huit mesures, progression et export JSON.
- Architecture actuelle explicitée : client statique, moteur heuristique local, stockage navigateur et ressources intégrées.
- Limites : aucune détection automatique, aucun compte, aucune synchronisation ni backend. Les données restent sur l’appareil.
- Validation restante : tester ajout/suppression, persistance, export et effacement sur Safari iOS et navigateurs desktop.


### 2.0 à 2.2 — MVP de prévention
- Application web mobile statique, contrôles heuristiques locaux, fiches pratiques, checklists incident, historique local et documentation.
- Limites : aucune réputation temps réel, aucune protection système, aucun compte ni synchronisation.

### 2.3 — Édition Clarté
- Correction du défaut d'ordre d'initialisation du moteur URL.
- Suppression de la jauge pouvant être confondue avec un score de danger.
- 12 autotests locaux, navigation mobile clarifiée et documentation actualisée.
- Limite : identification du domaine enregistrable approximative, sans Public Suffix List.

## Programme de développement

### 2.4 — Fiabilité et accessibilité [code livré, validation appareil restante]
- 16 autotests locaux couvrant URL standard/invalide, IPv4/IPv6, IDN, ports, identifiants, raccourcisseurs, suffixe multi-niveaux et domaines ressemblant à une marque.
- Cibles tactiles de navigation renforcées et état de navigation exposé via aria-current ; conserver une revue manuelle du contraste, clavier et lecteur d'écran.
- États explicites : analyse locale, erreur de saisie, résultat non concluant.
- Lecture du paramètre de conservation protégée contre l'indisponibilité du stockage ; export à vérifier sur Safari iOS.
- Validation restante : exécuter les 16 autotests dans Safari iOS et effectuer une revue manuelle VoiceOver, clavier externe, stockage et export. Ne pas considérer la version comme entièrement validée avant ces essais.

### 3.0 — Moteur de réputation connecté [bloqué : choix du fournisseur et serveur]
- Architecture serveur intermédiaire ; aucune clé secrète dans le JavaScript ou l'application iOS.
- Fournisseur de réputation évalué sur couverture, fraîcheur, coût, conditions d'utilisation et traitement des données.
- Consentement clair avant transmission d'un indicateur ou d'une URL ; minimisation et masquage des paramètres sensibles.
- Résultats sourcés, horodatés, avec statut « inconnu » possible et explication.
- Critère de sortie : tests d'intégration, limites documentées, analyse de confidentialité et revue sécurité.

### 4.0 — Comptes et espace personnel [bloqué : backend]
- Authentification via fournisseur éprouvé, récupération de compte et révocation des sessions.
- Paramètres de confidentialité, export et suppression des données.
- Pas de stockage de mots de passe en clair ; secrets gérés côté serveur.
- Critère de sortie : modèle de menace, tests d'accès et procédure de récupération.

### 5.0 — Espace petites organisations [bloqué : backend]
- Organisations, invitations, rôles et séparation stricte des données.
- Tableau de bord agrégé sans exposer les URL privées des membres.
- Journal d'activité et départ/suppression d'un membre.
- Critère de sortie : tests d'isolation multi-tenant et revue indépendante des autorisations.

### 6.0 — Centre de réponse aux incidents [bloqué : backend et opérations]
- Dossiers d'incident, étapes assignées, responsables et échéances.
- Guides adaptés au profil et export d'un compte rendu.
- Historique d'audit protégé, conservation configurable et notifications maîtrisées.
- Critère de sortie : tests de flux, sécurité des notifications et procédure de support.

### 7.0 — Intelligence et prévention avancées [bloqué : sources et validation]
- Sources de menaces qualifiées, traçabilité, fraîcheur et mécanisme de retrait des faux positifs.
- Détection expliquée ; pas de score opaque ni de promesse de sécurité absolue.
- Exercices de sensibilisation et scénarios adaptés aux petites structures.
- Critère de sortie : mesure de précision/rappel sur jeux de test documentés et validation humaine.

### 8.0 — Application iOS native [bloqué : environnement de build et compte Apple]
- Client iOS natif ou multiplateforme avec architecture de sécurité revue.
- Intégration iOS adaptée : navigation, partage d'URL, accessibilité, notifications uniquement si utiles.
- Permissions minimales ; aucune promesse de scan système qu'iOS ne permet pas à une app ordinaire.
- Critère de sortie : builds signés, tests sur appareils réels, conformité aux règles Apple applicables au moment de la soumission.

### 9.0 — Préproduction et audit [bloqué : tests externes]
- Revue de code et test d'intrusion indépendant.
- Tests de charge, sauvegardes/restauration, supervision, alertes et plan de réponse.
- Documentation RGPD, registre des traitements, durées de conservation, contrats fournisseurs et support.
- Critère de sortie : aucun défaut critique/élevé non traité et plan de remédiation accepté.

### 10.0 — Lancement commercial [objectif, non garanti]
- Produit iOS et service backend opérationnels, support et statut de disponibilité.
- Pages App Store, captures exactes, description honnête, politique de confidentialité et informations de collecte conformes au produit réel.
- Déploiement progressif, suivi des incidents, mises à jour et processus de retrait d'urgence.
- Critère de sortie : validation interne, audit, conformité et décision d'acceptation d'Apple. Apple conserve la décision finale.

## Garde-fous non négociables
- Ne jamais afficher « site sûr » sur la seule base d'une heuristique ou d'une absence de signal.
- Ne jamais envoyer une URL à un tiers sans information claire et base appropriée.
- Ne jamais placer de secret/API key dans les fichiers publics.
- Ne jamais prétendre scanner ou protéger l'ensemble d'un iPhone si la plateforme ne le permet pas.
- Ne jamais marquer une version comme livrée sur la seule base d'une documentation ou d'une maquette.
- Ne jamais annoncer une disponibilité App Store avant la validation effective d'Apple.

## Décisions encore nécessaires avant les étapes bloquées
- Budget mensuel acceptable pour l'hébergement et les flux de réputation.
- Fournisseur de réputation et conditions contractuelles.
- Choix d'architecture backend et prestataire d'hébergement.
- Accès à l'environnement de compilation iOS et au compte Apple Developer.
- Tests indépendants, support utilisateur et responsabilité juridique.
