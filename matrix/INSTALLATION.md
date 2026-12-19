# MATRIX — dépendances et installation

## État actuel

MATRIX est servi par `matrix/index.html`. Le frontend ne nécessite **aucun paquet npm** : il utilise HTML, CSS et les API natives du navigateur. N'ajoutez pas de dépendance JavaScript simplement pour faire fonctionner les studios existants.

Les studios ne sont pas tous des services IA autonomes. Le tableau ci-dessous distingue les fonctions locales disponibles des intégrations qui restent à configurer.

| Studio | Dépendance actuelle | État / prérequis |
|---|---|---|
| Agent Control | JavaScript natif | Planification déterministe locale ; pas d'agents IA distants sans gateway. |
| AI Chat Hub | `fetch`, HTTPS, API gateway SENTINEL | Nécessite le backend déployé, un jeton et au moins un fournisseur configuré côté serveur. |
| AI Generator Lab | JavaScript natif + gateway pour le texte | Les prompts image/vidéo/audio/code sont préparés localement ; le rendu média exige un fournisseur/outillage externe. |
| Game Lab | JavaScript natif, timers, `performance.now()` | Mini-jeu local, aucune dépendance externe. |
| Audio | Web Audio API | Synthèse sonore locale dans un navigateur compatible. |
| Graphic Studio | Canvas 2D API | Dessin et export PNG locaux. |
| Radio Desk | Élément HTML `audio` | URL HTTP(S) d'un flux compatible fournie par l'utilisateur ; disponibilité/CORS selon le flux. |
| Video Studio | Élément HTML `video`, File API, URL.createObjectURL | Prévisualisation de fichiers locaux ; aucun moteur de génération vidéo intégré. |
| Camera Desk | `navigator.mediaDevices.getUserMedia` | HTTPS ou localhost, navigateur compatible et autorisation caméra explicite. |
| Workspace | `localStorage`, IndexedDB et File API | Projets et médias stockés sur l'appareil ; pas de synchronisation cloud. |

## Installation du frontend

1. Ouvrir le dépôt et récupérer la branche de travail.
2. Servir le dossier du projet depuis un serveur local ou HTTPS.
3. Ouvrir `matrix/index.html`.

Aucune commande `npm install` n'est requise pour le frontend actuel. L'ouverture depuis un contexte `file://` peut limiter certaines API du navigateur ; utiliser HTTPS ou localhost pour la caméra et les intégrations réseau.

## Installation du gateway Python (optionnelle)

Le gateway SENTINEL est séparé de GitHub Pages et doit être exécuté sur un ordinateur ou un hébergeur serveur. Les dépendances Python de base sont déjà listées dans `backend/requirements.txt` :

```bash
cd backend
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell : .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --host 127.0.0.1 --port 8000
```

Sous Windows, copier `.env.example` vers `.env` manuellement si la commande `cp` n'est pas disponible. Ne jamais committer le fichier `.env`.

Les clés fournisseurs (OpenAI, Mistral, Anthropic, Gemini, Perplexity et éventuellement Brave Search) doivent être configurées uniquement dans les secrets de l'environnement serveur. Le frontend ne doit jamais contenir de clé fournisseur. Configurer également `SENTINEL_GATEWAY_TOKEN` et une liste `CORS_ORIGINS` restrictive. Le gateway n'est pas considéré comme connecté tant qu'un contrôle réel de disponibilité ne l'a pas confirmé.

## Dépendances optionnelles à décider avant intégration

- **Orchestration multi-agents** : choisir un seul framework principal après un prototype comparatif (par exemple LangGraph ou Microsoft Agent Framework). Ne pas installer plusieurs frameworks en production par défaut.
- **Génération d'images, audio et vidéo** : sélectionner un fournisseur ou moteur spécialisé selon coûts, droits, qualité et confidentialité.
- **Persistance/synchronisation** : nécessite une base de données et un stockage serveur ; le Workspace actuel reste local.
- **Tâches longues et temps réel** : nécessitent une file de tâches durable et SSE/WebSocket ; non requis par le prototype statique.

## Vérification

Depuis `backend/` :

```bash
python -m pip install pytest
pytest -q
```

Les tests doivent être exécutés dans l'environnement local ou CI. La documentation d'installation ne constitue pas une preuve que les dépendances ont été installées ou que le gateway est déployé.
