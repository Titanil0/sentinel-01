# SENTINEL-01 Intelligence Gateway

Backend FastAPI minimal pour commencer l'orchestration réelle. Il est séparé du site GitHub Pages : Pages ne peut pas exécuter ce serveur Python.

## Fonctions
- `GET /health` : disponibilité.
- `GET /v1/capabilities` : connecteurs configurés (présence de clés uniquement).
- `POST /v1/orchestrate` : exécution parallèle de rôles spécialisés, répartis entre OpenAI, Mistral, Claude, Gemini et Perplexity selon les fournisseurs sélectionnés. Les adaptateurs Claude Messages et Gemini generateContent utilisent leurs protocoles natifs ; OpenAI, Mistral et Perplexity utilisent l'interface Chat Completions. Les citations renvoyées par Perplexity sont conservées. Le rôle Superviseur reçoit les analyses terminées et produit une synthèse contradictoire.
- `GET /v1/search?q=...` : recherche Web Brave et retour de titres, URL HTTPS et descriptions.

## Authentification obligatoire\n\nLes routes `/v1/orchestrate` et `/v1/search` exigent `Authorization: Bearer <SENTINEL_GATEWAY_TOKEN>`. Configurez un jeton long et aléatoire dans le gestionnaire de secrets de l'hébergeur. Ne l'intégrez jamais au code public du site. Le jeton partagé est une protection de prototype, pas un système complet de comptes ; ajoutez une identité par utilisateur et des quotas isolés avant une ouverture publique.\n\n## Lancer localement

```bash
cd backend
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Exporter les variables depuis un gestionnaire de secrets, ne jamais committer .env.
uvicorn main:app --reload
```

La configuration réelle des secrets doit être faite dans l'environnement d'hébergement. Ne pas ajouter de clé API à `index.html`, au dépôt, aux captures d'écran ou aux journaux.

## Déploiement
Construire l'image avec `docker build -t sentinel-gateway backend/`, puis déployer le conteneur sur un hébergeur HTTPS compatible. Définir les secrets ``SENTINEL_GATEWAY_TOKEN`, ``OPENAI_API_KEY`, `MISTRAL_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY` et/ou `PERPLEXITY_API_KEY`, éventuellement `BRAVE_SEARCH_API_KEY`, ainsi que `CORS_ORIGINS` limité à l'origine de l'application. Configurer un domaine HTTPS et un mécanisme de surveillance avant toute utilisation réelle.

## Limites de sécurité à traiter avant ouverture publique
Le jeton partagé doit être distribué de façon sécurisée aux utilisateurs autorisés ; ne l'envoyez pas dans une URL. Le limiteur de débit inclus est en mémoire et ne convient qu'à un prototype mono-instance. Ajouter une authentification, quotas par utilisateur, limitation distribuée, protection contre abus, gestion des coûts, politiques de conservation, suppression, journalisation expurgée et tests de sécurité. Le contenu envoyé aux fournisseurs externes leur est transmis selon leurs conditions et paramètres de conservation. Ne pas envoyer de secrets, données de santé, informations clients ou documents confidentiels sans base légale, consentement et garanties adaptées.

Les agents d'analyse travaillent en parallèle ; le rôle Superviseur reçoit ensuite leurs sorties et tente de produire une synthèse. Cette synthèse reste générée par un modèle et doit être relue ; elle ne constitue pas une vérification indépendante des faits. Aucune réponse n'est certifiée exacte. La recherche Brave dépend d'une clé et des quotas du fournisseur.
\n## Tests\n\n`pip install -r requirements.txt pytest` puis `pytest -q`. Les tests couvrent la santé, l'authentification, la validation des missions et l'exécution parallèle avec connecteur simulé.\n