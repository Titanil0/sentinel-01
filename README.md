# SENTINEL-01 — Version 3.6

Copilote de prévention cyber pour particuliers, indépendants et petites équipes.

## Contenu
- `index.html` : application web mobile, sans dépendance externe.
- `manifest.webmanifest` : configuration PWA.
- `sw.js` : cache hors ligne des fichiers statiques.
- `icon.svg` : icône.
- `privacy.html` et `terms.html` : informations de transparence.

## Fonctionnalités
- Intelligence Studio : brief multi-agents à six rôles, génération de consignes, copie du plan, raccourcis vers quatre moteurs de recherche et six assistants IA. Cette version ne connecte pas encore les API et ne fusionne pas automatiquement les réponses.\n- NOVA propose un portail de ressources interactif : recherche textuelle, filtres par catégorie et ouverture dans l’onglet courant de ressources officielles prédéfinies.\n- NOVA : avatar animé, assistant local à réponses guidées, actions rapides et portail d’accès volontaire à cinq ressources officielles françaises.\n- Commande « ouvre-moi une page internet » : navigation directe vers Cybermalveillance.gouv.fr dans l’onglet courant ; choix de cette stratégie pour éviter les fenêtres surgissantes bloquées sur Safari iOS.
- Ouverture de sites externes limitée à une liste d’URL de confiance et déclenchée uniquement par un clic explicite ; aucun lien suspect fourni par l’utilisateur n’est ouvert automatiquement.
- Espace de pilotage : architecture fonctionnelle, inventaire local de 50 équipements maximum, checklist déclarative de prévention, registre local de 30 événements et export JSON.
- Interface enrichie avec métriques de suivi et navigation à sept entrées.
- Cibles tactiles de navigation renforcées et état de page annoncé aux lecteurs d'écran.
- Détection améliorée de certaines plages IPv4 spéciales et de suffixes multi-niveaux fréquents (liste partielle, non équivalente à la Public Suffix List).
- Interface mobile clarifiée, accès direct aux informations et navigation améliorée.
- Correction du moteur d’analyse et suppression d’une jauge pouvant suggérer un score de sécurité.
- Quatre cas de régression supplémentaires, gestion élargie des plages IPv4 et suffixes multi-niveaux fréquents.
1. Analyse heuristique locale d’URL sans visiter la destination.
2. Assistant de prévention hors ligne à réponses prédéfinies.
3. Plans de réponse aux incidents selon six scénarios.
4. Bibliothèque de conseils.
5. Historique local, export CSV et suppression.
6. Profil particulier / organisation.
7. Nouvelle conversation locale dans l’assistant.
8. Filtre de l’historique par nom d’hôte.
9. Conservation de l’historique réglable (30, 90 ou 365 jours).
10. Contrôles heuristiques complémentaires des hôtes locaux, plages IPv4 privées et sous-domaines trompeurs.
11. Résumé d’analyse copiable et 16 autotests locaux.

## Vérifications automatiques

Le workflow GitHub Actions `SENTINEL-01 quality checks` vérifie la syntaxe des scripts JavaScript intégrés, le JSON du manifeste, les fichiers requis et la présence des 16 cas de tests locaux et des éléments de l’espace de pilotage v2.5 du registre d’incidents v2.6 et de l’interface NOVA v2.7 et navigation directe v2.8, portail interactif v2.9 et Intelligence Studio v3.1. La construction et le déploiement GitHub Pages sont également pilotés par GitHub Actions. Ces contrôles ne constituent pas un audit de sécurité ni un test fonctionnel complet sur iPhone.

## Déploiement GitHub Pages
1. Décompresser l’archive.
2. Importer **tous les fichiers et dossiers** à la racine du dépôt `sentinel-01`.
3. Dans Settings → Pages, sélectionner `Deploy from a branch`, branche `main`, dossier `/(root)`, puis Save.
4. Attendre la publication et ouvrir l’URL Pages du dépôt.

L’URL du site existant est normalement `https://titanil0.github.io/sentinel-01/`. Vérifier dans Settings → Pages que le déploiement est terminé.

## Test après publication
- Ouvrir Accueil, URL, Assistant NOVA, Incident, Espace, Historique et À propos.\n- Depuis NOVA, rechercher une ressource par sujet ou organisme, filtrer par catégorie et ouvrir la destination autorisée par clic. La commande « ouvre le site ANSSI » cible également la ressource reconnue.\n- Envoyer « Ouvre-moi une page internet » : l’application navigue directement vers le portail Cybermalveillance dans l’onglet courant.
- Dans Espace, ajouter puis retirer un équipement, cocher une mesure, recharger la page et vérifier la persistance locale.
- Exporter l’espace JSON puis tester son effacement.\n- Créer un événement dans le registre local, vérifier sa conservation après rechargement et sa présence dans l’export JSON.
- Tester `https://example.com` : l’outil doit afficher un résultat heuristique, sans ouvrir le site.
- Tester une URL avec `http://` : le signal HTTPS doit apparaître.
- Vérifier l’export CSV et la suppression de l’historique.
- Ajouter à l’écran d’accueil depuis le menu de partage de Safari.

## Limites importantes
Aucune réputation de domaine en temps réel, aucune connexion à un flux de menaces, aucune analyse de fichiers, aucun scan de l’appareil, aucune surveillance réseau, aucune authentification, aucun espace multi-utilisateur et aucune synchronisation cloud. Le profil organisation est un mode de conseils, pas une console d’administration. L’inventaire et la checklist v2.5 restent déclaratifs et locaux ; ils ne détectent pas automatiquement les équipements ni leur niveau de sécurité. Le registre d’incidents est un simple suivi local, sans transmission, alerte ou traitement par un centre opérationnel. NOVA est un assistant local à scénarios prédéfinis ; son avatar n’est pas une IA autonome, et l’ouverture de pages web est limitée aux ressources officielles autorisées.

## Confidentialité
L’historique est local au navigateur. Seul l’hôte, la date et le nombre de signaux sont conservés. Aucune URL complète n’est enregistrée par l’application.


## Programme jusqu'à la version 10.0
La feuille de route décrit les étapes 2.4 à 10.0, leurs dépendances et leurs critères de sortie. Les versions nécessitant un serveur, des fournisseurs externes, des tests iOS ou une validation Apple ne sont pas présentées comme déjà livrées. Voir [ROADMAP.md](./ROADMAP.md).


## Intelligence Studio v3.0
Le nouvel onglet « IA Studio » permet de rédiger une mission, sélectionner six rôles spécialisés et générer un brief commun à copier dans les assistants. Il propose aussi des raccourcis de recherche vers Google, Bing, DuckDuckGo et Brave Search, ainsi que vers ChatGPT, Perplexity, Mistral Le Chat, Gemini, Claude et Copilot.

**Limite importante :** les fournisseurs sont ouverts manuellement. Aucun modèle n’est appelé depuis SENTINEL, les réponses ne sont pas collectées ni comparées automatiquement et le moteur ne possède pas encore d’index Web propre. Une orchestration réelle nécessite un backend sécurisé, des contrats/API autorisés, des secrets côté serveur, une politique de confidentialité, des garde-fous et un budget d’usage.


## Gateway multi-agents v3.3 (préversion)
Le dossier `backend/` contient un service FastAPI conteneurisable. Il fournit une orchestration parallèle répartissant les rôles entre OpenAI, Mistral, Claude, Gemini et Perplexity, puis transmettant leurs analyses au Superviseur pour synthèse, une recherche Web via Brave Search API, avec conservation des citations renvoyées par Perplexity, un endpoint de santé et un endpoint de capacités. L'onglet IA Studio peut se connecter à ce gateway, lancer les agents et afficher leurs résultats.

Le gateway n'est pas encore déployé. Les clés API doivent être configurées uniquement dans le gestionnaire de secrets de l'hébergeur. La connexion utilise un jeton Bearer partagé pour ce prototype ; ce n'est pas un système complet de comptes. Le service nécessite HTTPS, une authentification individuelle, quotas robustes, surveillance, tests de sécurité et une politique de confidentialité avant toute ouverture publique. GitHub Pages n'héberge que le frontend statique.

Voir [la documentation du backend](backend/README.md) et [l'exemple de configuration](backend/.env.example).


## Programme technologique mondial
Consultez [GLOBAL_TECHNOLOGY_PROGRAM.md](./GLOBAL_TECHNOLOGY_PROGRAM.md) pour la stratégie internationale, l'architecture cible, les étapes de livraison, les indicateurs et les garde-fous de sécurité.


## Exploitation, recherche et contrôle continu
- [Programme d'exploitation 24/7, contrôle graphique, recherche et nanotechnologies](./GLOBAL_TECHNOLOGY_PROGRAM.md#10-exploitation-continue-et-contrôle-247)
- Le workflow `SENTINEL-01 operational smoke checks` vérifie périodiquement les ressources publiques ; il ne constitue pas un SLA ni une astreinte humaine.


## MATRIX — environnement indépendant
- Prototype autonome : [`matrix/index.html`](./matrix/index.html).
- Studios locaux : planification Agent Control, mini-jeu, synthèse audio, dessin PNG, lecteur radio par URL, prévisualisation vidéo, aperçu caméra sur consentement et carnet local.
- Les agents IA distants, la génération vidéo et les superviseurs connectés nécessitent un backend privé et des fournisseurs configurés.
- Architecture : [`MATRIX_ARCHITECTURE.md`](./MATRIX_ARCHITECTURE.md).


## MATRIX — fédération multi-IA et chatbots

La cible de collaboration est décrite dans [MATRIX_FEDERATION_ARCHITECTURE.md](./MATRIX_FEDERATION_ARCHITECTURE.md) : chatbots spécialisés, fournisseurs interchangeables, orchestration, validation indépendante, événements temps réel et contrôle humain. Le gateway ajoute `POST /v1/chat` pour un chatbot spécialisé à historique transmis par le client et non persisté côté serveur. Les services externes restent inactifs tant que le backend n'est pas déployé et configuré avec des secrets serveur. Aucune collaboration externe n'est présentée comme active par défaut.


### MATRIX AI Chat Hub
Le studio MATRIX contient maintenant une interface de chatbot configurable : URL HTTPS du gateway, jeton d'accès en mémoire de session, choix du fournisseur et du rôle spécialisé, vérification de santé, conversation et effacement. Elle appelle `POST /v1/chat`. Cette interface ne rend pas le backend public : un gateway déployé, des clés fournisseur côté serveur, une politique CORS et un jeton d'accès restent nécessaires. Le jeton saisi n'est pas stocké dans localStorage.


### Génération collaborative MATRIX
Dans AI Generator Lab, le mode « Lancer la collaboration IA » utilise `POST /v1/orchestrate` pour distribuer une même demande aux fournisseurs et rôles sélectionnés, puis demander une synthèse au superviseur lorsque le rôle correspondant est activé. Les résultats et erreurs de chaque agent sont affichés séparément. Le mode exige un gateway déployé, son jeton et les clés serveur des fournisseurs sélectionnés. Les appels peuvent entraîner des coûts ; le nombre d'agents et de fournisseurs sélectionnés augmente la consommation. Les sorties doivent être vérifiées : la synthèse n'est pas une garantie d'exactitude.


## Espace projets MATRIX et offre professionnelle

Le studio Workspace comprend désormais un gestionnaire de projets local : création, brief, notes/décisions, sélection, sauvegarde de versions et import/export JSON (fichier limité à 1 Mo à l'import). Les projets restent dans le stockage local du navigateur ; ils ne sont ni synchronisés ni partagés entre appareils. Les jetons d'accès ne sont pas inclus dans les exports.

La grille de prix proposée et les conditions nécessaires à une commercialisation responsable sont documentées dans [PRICING.md](./PRICING.md). Les prix sont des hypothèses commerciales, pas des abonnements actuellement disponibles. L'authentification, les équipes multi-utilisateurs, le backend hébergé, la facturation et les fournisseurs IA réels restent des prérequis avant toute vente.
