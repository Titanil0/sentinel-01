# MATRIX — dépendances, paramètres et installation

## 1. Les dix studios

Le frontend MATRIX est un fichier HTML autonome. Il n'a pas de gestionnaire npm ni de dépendance JavaScript externe à installer. Les fonctionnalités locales utilisent les API natives du navigateur.

| Studio | Dépendances | Paramètres et limites |
|---|---|---|
| Agent Control | JavaScript natif | Planification locale déterministe. Les agents IA réels passent par le gateway. |
| AI Chat Hub | Fetch + gateway FastAPI | URL du gateway, jeton d'accès, fournisseur et rôle d'agent. Le fournisseur doit avoir une clé côté serveur. |
| AI Generator Lab | JavaScript natif + gateway | Texte/code via `/v1/chat`, collaboration via `/v1/orchestrate`. Image/audio/vidéo : prompts préparés localement, rendu réel non intégré. |
| Game Lab | JavaScript natif, timers, `performance.now()` | Fonctionne localement dans un navigateur moderne. |
| Audio / Music | Web Audio API | Synthèse sonore locale ; aucun modèle musical externe intégré. |
| Graphic Studio | Canvas 2D | Dessin et export PNG locaux. |
| Radio Desk | HTML Audio | Fournir une URL de flux HTTP(S) compatible ; disponibilité et CORS dépendent de la station. |
| Video Studio | HTML Video, File API, object URLs | Lecture et prévisualisation de fichiers locaux ; pas de génération vidéo. |
| Camera Desk | `getUserMedia` | HTTPS ou localhost, autorisation explicite. Caméra inactive au démarrage. |
| Workspace | localStorage, IndexedDB, File API | Projets et médias conservés sur l'appareil ; aucune synchronisation cloud. |

## 2. Démarrer MATRIX en local

Depuis la racine du dépôt :

```bash
python -m http.server 5500
```

Ouvrir ensuite `http://localhost:5500/matrix/` (ou `matrix/index.html`). Ne pas utiliser `file://` pour les fonctions qui demandent un contexte sécurisé.

Aucun `npm install` n'est nécessaire pour le frontend existant.

## 3. Installer et lancer le gateway avec Docker Compose

Prérequis : Docker Engine et le plugin Docker Compose.

1. Copier `backend/.env.example` vers `backend/.env`.
2. Remplacer impérativement `SENTINEL_GATEWAY_TOKEN` par un secret aléatoire long. Ne jamais utiliser la valeur d'exemple.
3. Ajouter au moins une clé fournisseur dans le fichier local ou, en production, dans le gestionnaire de secrets de l'hébergeur.
4. Définir `CORS_ORIGINS` avec les origines exactes autorisées, séparées par des virgules. Pour le serveur local ci-dessus : `http://localhost:5500`. Pour le site publié, ajouter son origine HTTPS réelle.
5. Depuis la racine du dépôt :

```bash
docker compose up --build -d
docker compose ps
docker compose logs -f sentinel-gateway
```

Le gateway local répond sur `http://127.0.0.1:8000/health`. Arrêt :

```bash
docker compose down
```

Le port est volontairement lié à l'interface locale uniquement. Pour un accès distant, déployer derrière un proxy HTTPS avec authentification, filtrage réseau et secrets gérés côté hébergeur. Ne pas exposer directement le port 8000 sur Internet.

## 4. Installation Python sans Docker

Depuis la racine :

```bash
cd backend
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
cp .env.example .env
uvicorn main:app --host 127.0.0.1 --port 8000
```

Sous Windows, copier manuellement `.env.example` vers `.env` si la commande `cp` n'est pas disponible.

## 5. Paramètres serveur

Variables disponibles dans `backend/.env.example` :

- `SENTINEL_GATEWAY_TOKEN` : jeton partagé requis pour les routes privées.
- `CORS_ORIGINS` : liste d'origines autorisées, sans joker en production.
- `OPENAI_API_KEY`, `MISTRAL_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, `PERPLEXITY_API_KEY` : clés facultatives ; au moins une est nécessaire pour les réponses IA.
- Variables `*_MODEL` et `*_BASE_URL` : modèles et URL des API, préremplis avec des valeurs par défaut.
- `BRAVE_SEARCH_API_KEY` : recherche Web optionnelle.
- `GOOGLE_SAFE_BROWSING_API_KEY` : vérification de réputation optionnelle des URL.

Le frontend demande l'URL HTTPS du gateway et son jeton dans AI Chat Hub. Pour le développement local, HTTP est accepté uniquement sur localhost. Les clés des fournisseurs ne doivent jamais être saisies dans MATRIX.

## 6. Routes du gateway

- `GET /health` : état technique.
- `GET /v1/capabilities` : fournisseurs configurés (présence de clés uniquement).
- `POST /v1/chat` : chat IA.
- `POST /v1/nova/assist` : assistance NOVA.
- `POST /v1/orchestrate` : exécution multi-agent.
- `GET /v1/search?q=...` : recherche Brave optionnelle.
- `POST /v1/url/analyze` : analyse heuristique et réputation optionnelle.

Les routes privées nécessitent `Authorization: Bearer <jeton>`. Le test `/health` ne vérifie pas qu'une clé fournisseur fonctionne.

## 7. Tests

```bash
cd backend
python -m pip install -r requirements-dev.txt
pytest -q
```

La CI installe les dépendances et exécute les tests. Un commit documentaire ou une configuration Docker ne prouve pas qu'un déploiement distant fonctionne.

## 8. Ce qui reste à fournir pour une exploitation complète

- Un hébergement backend avec HTTPS et des secrets configurés.
- Au moins une clé API fournisseur valide et un compte fournisseur autorisé/facturable.
- Des services dédiés pour générer réellement des images, de la musique ou des vidéos ; ces moteurs ne sont pas inclus dans le prototype.
- Une décision d'architecture avant d'ajouter un framework multi-agent, une base de données, des files de tâches ou une synchronisation cloud.

Le gateway actuel est un prototype : jeton partagé, limiteur de débit en mémoire et absence de comptes utilisateurs. Il ne doit pas être exposé publiquement sans durcissement, quotas par utilisateur, surveillance et politique de conservation.
