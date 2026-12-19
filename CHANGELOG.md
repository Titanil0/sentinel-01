## 3.7 — Programme d'exploitation et de recherche
- Ajout d'un contrôle public en lecture seule des ressources PWA, planifié chaque heure et déclenchable manuellement.
- Ajout de critères opérationnels pour disponibilité, intégrité, qualité, sécurité, performance et récupération.
- Extension du programme mondial : observabilité graphique accessible, SLI/SLO, budgets d'erreur, déploiement progressif, recherche scientifique, jumeaux numériques et axe nanotechnologies sous validation experte.
- Les contrôles planifiés sont best-effort et ne garantissent pas une surveillance 24/7 ni un SLA.

## 3.6 — NOVA et actions contextuelles
- NOVA reconnaît une demande explicite de recherche Web et propose des actions Google et DuckDuckGo sans ouvrir de page avant le choix de l'utilisateur.
- Lorsqu'une URL est collée dans la conversation, NOVA la transfère à l'analyse locale sans visiter le site.
- Les actions sont présentées comme des boutons contextuels, avec séparation entre recherche Web et analyse de sécurité.
- Le contrôle CI vérifie les parcours de recherche et de transfert sûr d'URL ; cache PWA renouvelé.

## 3.5 — Navigation fluide et correction du champ URL
- Correction d'un double gestionnaire de touche Entrée : le champ ne déclenche plus simultanément la recherche et l'analyse d'URL.
- Transitions de navigation légères, avec prise en compte du réglage système de réduction des animations.
- Focus clavier déplacé vers le titre de la vue active et état aria-hidden synchronisé sur les vues.
- Retours tactiles et focus visibles améliorés pour une utilisation mobile et clavier.
- Contrôles CI renforcés sur le routage, la navigation et la version du cache PWA.

# SENTINEL-01 — journal des versions

## 3.4 — Recherche simplifiée et action intelligente
- Le champ de vérification accepte désormais aussi bien un mot-clé ou une question qu'une URL complète.
- Une saisie ordinaire (ex. « Google ») lance une recherche Google ; une URL reconnue reste dans le parcours d'analyse locale.
- Le bouton « Continuer » et la touche Entrée suivent le même parcours, avec un retour visible avant la navigation.
- L'analyse explicite conserve son bouton dédié afin de ne pas confondre recherche Web et contrôle de sécurité.
- Le cache PWA est renouvelé et des contrôles CI vérifient le nouveau routage.

# Journal des modifications — SENTINEL-01

## 3.3 — Cinq fournisseurs IA
- Ajout des adaptateurs API natifs Claude (Anthropic Messages) et Gemini (Google generateContent).
- Ajout de Perplexity via Chat Completions et conservation des URLs de citations renvoyées par le fournisseur.
- Extension de la sélection multi-fournisseurs dans IA Studio : OpenAI, Mistral, Claude, Gemini et Perplexity.
- Ajout des variables d'environnement serveur et des tests de protocoles simulés pour les trois nouveaux connecteurs.
- Limites : aucune clé fournisseur ni aucun hébergement ne sont fournis ; chaque connecteur doit être configuré côté serveur et testé avec un compte fournisseur. Les citations de Perplexity doivent être vérifiées sur les pages sources.

## 3.2 — Supervision multi-fournisseurs
- Répartition des rôles entre OpenAI et Mistral lorsqu'ils sont tous deux configurés.
- Exécution parallèle des agents spécialisés, puis passage de leurs résultats au Superviseur pour une synthèse des convergences, désaccords, risques et vérifications restantes.
- Sélection multiple des fournisseurs depuis IA Studio et découverte des capacités configurées sur le gateway.
- Tests automatisés de répartition multi-fournisseurs et de supervision.
- Toujours en préversion : le gateway n'est pas hébergé, les clés fournisseurs et le jeton doivent être configurés ; les réponses restent à vérifier et ne garantissent pas l'exactitude.

## 3.1 — Gateway multi-agents et recherche connectée (préversion)
- Ajout d'un backend FastAPI séparé de GitHub Pages, conteneurisable avec Docker.
- Ajout d'une API d'orchestration parallèle pour six rôles spécialisés, via OpenAI ou Mistral.
- Ajout d'une recherche Web via Brave Search API.
- Authentification par jeton Bearer côté serveur, limitation de débit prototype, CORS par origine et configuration par variables d'environnement.
- Ajout d'une interface de connexion au gateway, exécution des agents et affichage des résultats ; le jeton reste en mémoire de session côté navigateur.
- Ajout de tests backend et de leur exécution dans GitHub Actions.
- Limites : backend non déployé, connecteurs nécessitant des clés et un hébergement ; authentification partagée et rate-limit mémoire insuffisants pour un service public.

## 3.0 — Intelligence Studio multi-agents
- Nouveau poste de commandement avec brief de mission et six rôles spécialisés : recherche, architecture, sécurité, contradiction, produit et supervision.
- Génération d’un brief structuré, consignes par agent et copie pour exécution dans les assistants choisis.
- Recherche fédérée : raccourcis vers Google, Bing, DuckDuckGo et Brave Search.
- Atelier multi-modèles : raccourcis vers ChatGPT, Perplexity, Mistral Le Chat, Gemini, Claude et Copilot.
- Protocole de validation et architecture cible pour un véritable orchestrateur avec API gateway, connecteurs, index, contrôle des coûts et observabilité.
- Transparence : pas d’API fournisseur ni d’orchestration automatique active dans cette version ; exécution externe manuelle, aucune clé API dans le navigateur.
- Cache PWA et contrôles qualité CI mis à jour.

## 2.9 — Portail interactif de ressources NOVA
- Remplacement de la liste statique par un répertoire interactif de ressources officielles : recherche textuelle et filtres par catégorie.
- Ajout de ressources d’assistance, autorités cyber, protection des données, signalement et démarches publiques.
- Ouverture dans l’onglet courant via une liste d’URL autorisées ; la commande vocale/texte NOVA peut cibler les organismes reconnus.
- Initialisation du répertoire au démarrage, cache PWA et tests CI anti-régression mis à jour.
- Limites : répertoire éditorial statique, sans moteur de recherche Internet, sans validation en temps réel des pages et sans ouverture de destinations arbitraires.

## 2.8 — Navigation Internet directe sur iPhone
- Correction du déclencheur en langage naturel : « ouvre-moi une page », « page internet » et formulations proches déclenchent une navigation réelle.
- Ouverture de Cybermalveillance.gouv.fr dans l’onglet courant, sans fenêtre surgissante, pour éviter le blocage des pop-ups sur Safari iOS.
- Les ressources officielles du portail utilisent également la navigation dans l’onglet courant.
- Ajout de contrôles CI anti-régression et actualisation du cache PWA.

## 2.7 — NOVA, guide interactif et portail web de confiance
- Création de NOVA, avatar robotique animé en CSS/SVG avec prise en charge de la réduction des animations.
- Refonte de l’assistant : identité, actions rapides, réponses contextualisées et raccourcis de ressources.
- Ouverture volontaire de cinq portails officiels français via une liste d’URL autorisées : Cybermalveillance, 17Cyber, Service-Public, CNIL et ANSSI.
- Les liens saisis/reçus par l’utilisateur ne sont jamais ouverts automatiquement ; l’ouverture exige un clic explicite.
- Clarification du mode hors ligne : NOVA reste un guide à réponses prédéfinies, pas une IA distante ni un conseiller humain.
- Mise à jour du cache PWA et des vérifications CI.

## 2.6 — Registre local des incidents
- Ajout d’un registre local de 30 événements maximum avec catégorie, état et prochaine action.
- Suppression individuelle, compteur et intégration à l’export JSON de l’espace.
- Mise à jour du cache PWA et des contrôles qualité.
- Limites : saisie déclarative, aucun signalement externe, aucune alerte ni collaboration multi-utilisateur.

## 2.5 — Espace de pilotage et architecture produit
- Refonte visuelle progressive : cartes, métriques, navigation à sept entrées et mise en page adaptative.
- Nouvel espace de pilotage avec vue d’architecture fonctionnelle.
- Inventaire local de 50 équipements maximum, avec nom, catégorie et niveau d’importance.
- Checklist déclarative de huit mesures de prévention, sauvegardée sur l’appareil.
- Export JSON de l’inventaire et de la checklist ; suppression dédiée.
- Mise à jour du cache PWA et des contrôles CI.
- Limites : inventaire et checklist ne détectent rien automatiquement ; données non synchronisées.

## 2.4 — Fiabilité et accessibilité
- Détection élargie de plages IPv4 privées, spéciales et réservées courantes.
- Meilleure approximation du domaine enregistrable pour une sélection de suffixes multi-niveaux fréquents ; cette liste n'est pas la Public Suffix List complète.
- Cinq cas de régression ajoutés aux autotests (suffixe multi-niveaux, IPv4 spéciale et contrôles associés).
- Cibles tactiles minimales renforcées et état de navigation annoncé aux technologies d'assistance.
- Lecture du paramètre de conservation rendue plus robuste en cas d'indisponibilité du stockage.

## 2.3 — Édition Clarté
- Correction d’un défaut d’ordre d’initialisation du moteur URL.
- Suppression de la jauge visuelle pouvant être confondue avec un score de danger.
- Ajout de deux autotests, navigation mobile clarifiée et documentation actualisée.
