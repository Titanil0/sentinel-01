# SENTINEL-01 Intelligence Gateway

Backend FastAPI du projet SENTINEL-01 / MATRIX. GitHub Pages ne peut pas exécuter ce serveur Python : il doit tourner localement ou sur un hébergeur backend HTTPS.

## Endpoints

- `GET /health` : état technique du service.
- `GET /v1/capabilities` : rôles et fournisseurs dont une clé est configurée.
- `POST /v1/chat` : chatbot spécialisé.
- `POST /v1/nova/assist` : assistance NOVA.
- `POST /v1/orchestrate` : agents spécialisés et synthèse superviseur.
- `GET /v1/search?q=...` : recherche Brave optionnelle.
- `POST /v1/url/analyze` : analyse heuristique et vérification Google Safe Browsing optionnelle.

Les routes privées requièrent `Authorization: Bearer <SENTINEL_GATEWAY_TOKEN>`. La route `/health` ne valide ni le jeton ni les clés fournisseurs.

## Installation locale Python

Depuis la racine du dépôt :

```bash
cd backend
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
cp .env.example .env
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Copier manuellement `.env.example` vers `.env` sous Windows si nécessaire. Modifier le jeton d'exemple avant tout lancement et définir les origines CORS adaptées.

## Installation Docker Compose

À la racine du dépôt, créer `backend/.env` depuis `backend/.env.example`, remplacer le jeton par un secret aléatoire et configurer les clés nécessaires, puis :

```bash
docker compose up --build -d
docker compose ps
docker compose logs -f sentinel-gateway
```

Contrôle : `http://127.0.0.1:8000/health`. Arrêt : `docker compose down`. Le port est lié à localhost uniquement.

L'image copie `main.py` et `url_analyzer.py`, installe `requirements.txt` et exécute le service sous un utilisateur non privilégié.

## Variables d'environnement

Voir `.env.example` : `SENTINEL_GATEWAY_TOKEN`, `CORS_ORIGINS`, clés OpenAI/Mistral/Anthropic/Gemini/Perplexity, paramètres de modèles, clé Brave Search optionnelle et clé Google Safe Browsing optionnelle.

Les clés fournisseur restent exclusivement dans les secrets du serveur. Ne jamais les intégrer au HTML, au dépôt, aux journaux ou aux captures d'écran. Configurer au minimum un fournisseur pour les fonctions IA. Les appels externes peuvent entraîner des coûts et sont soumis aux conditions de conservation du fournisseur.

## Sécurité et limites

Ce service reste un prototype : jeton partagé, limiteur de débit en mémoire et absence de comptes utilisateurs. Avant ouverture publique, ajouter une authentification par utilisateur, quotas isolés, limitation distribuée, gestion des coûts, surveillance, protection contre abus, politique de conservation et tests de sécurité. Déployer derrière un proxy HTTPS ; ne pas exposer directement le port 8000.

Le rôle superviseur synthétise des sorties de modèles ; il ne certifie pas l'exactitude des réponses. Le module caméra MATRIX est local et soumis au consentement du navigateur. Les studios multimédias ne disposent pas de moteur distant de génération image/audio/vidéo dans cette version.

## Tests

```bash
cd backend
python -m pip install -r requirements-dev.txt
pytest -q
```
