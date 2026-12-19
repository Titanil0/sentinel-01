# SENTINEL-01 — Architecture stabilization

## Purpose

Reduce operational friction by establishing one source of truth, one deployment path per runtime, and automated verification. Do not silently switch hosting providers or overwrite production while the current deployment target is uncertain.

## Verified repository facts (2026-12-19)

- Repository: `Titanil0/sentinel-01`; default branch: `main`.
- The repository contains the static PWA at its root (`index.html`, `sw.js`, `manifest.webmanifest`, legal pages).
- GitHub Pages is the URL currently hard-coded into the scheduled public smoke workflow: `https://titanil0.github.io/sentinel-01/`.
- The Cloudflare Worker is a separate runtime under `cloudflare/`, configured as `sentinel-01-gateway`.
- Worker deployment is a manual GitHub Actions workflow and requires the repository secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.
- The Worker configuration currently allows the GitHub Pages origin. It does not list the Cloudflare Pages origin.
- The scheduled public smoke check failed because it expected the service-worker cache marker from v3.6 while the repository's `sw.js` uses v3.9. The checker has been changed to read the expected cache marker from the checked-out `sw.js` and compare it with the deployed file.

## Target operating model

1. **One canonical frontend URL.** Choose the production URL only after confirming ownership, DNS, Pages project, and current user traffic. Keep redirects from legacy URLs where the provider supports them.
2. **One frontend deployment pipeline.** Build and validate from `main`; deploy the exact repository root; publish only after CI passes. Never upload an isolated HTML file.
3. **One backend deployment pipeline.** Keep the Worker independent from static hosting, but deploy it from the same tagged commit and verify `/health` and `/v1/capabilities` after deployment.
4. **Explicit environment configuration.** Keep public site URL, allowed CORS origins, Turnstile site key, and backend URL in documented provider configuration. Keep secrets in provider secret stores; never in browser code or Git.
5. **Automated release gates.** Validate file structure, JavaScript syntax, backend tests, static assets, PWA manifest, service-worker version, and public HTTP endpoints before release.
6. **Single user workflow.** The owner should use the SENTINEL app only. GitHub and hosting dashboards remain operator tools and should not be required for ordinary app usage.

## Cloudflare preview verification update (2026-12-19)

- The preview associated with the `sentinel-01` Worker tracks `maintenance/architecture-stabilization`.
- Its deploy command explicitly selects `cloudflare/wrangler.toml` so Wrangler reads the repository's Worker configuration.
- Its repository root is `/`; the configuration file is selected by path rather than by changing the build working directory.
- A preview build has not yet been confirmed successful. Production remains unchanged until a preview URL and health checks are verified.

## Remaining access-dependent work

The GitHub repository is accessible, but repository access does not grant Cloudflare account access. Before changing production, an authorized Cloudflare connection is needed to inspect:
- Pages projects and production branch/build output directory;
- current custom domains and DNS records;
- Worker deployments, routes, bindings, and secrets (values must never be exposed);
- recent deployment/build logs and analytics.

Do not infer that a Pages project is healthy or that a URL is canonical solely from its name. Do not print or copy secret values into issues, logs, or this repository.

## Release policy

- Keep production unchanged while diagnosing.
- Use a maintenance branch and pull request for fixes.
- Merge only after automated checks pass.
- After deployment, verify the canonical URL on mobile and desktop, then retain the previous known-good deployment for rollback.


## Gateway API — capacités implémentées (branche de maintenance)

- `GET /health` et `GET /v1/capabilities` : diagnostic public sans données sensibles.
- `POST /v1/chat` et `POST /v1/nova/assist` : assistance via Cloudflare Workers AI.
- `POST /v1/orchestrate` : exécution concurrente des agents spécialisés, puis synthèse superviseur ; les échecs partiels sont conservés dans la réponse.

### Secrets Cloudflare requis avant activation

Configurer les secrets du Worker `sentinel-01-gateway` (ne jamais les committer) :
- `GATEWAY_API_TOKEN` : jeton Bearer aléatoire long, exigé pour toutes les routes POST.

Le navigateur doit recevoir l'URL HTTPS du Worker et le jeton Bearer via une configuration privée de session. Ne pas inscrire de jeton partagé dans le HTML public. Tant que les secrets ne sont pas configurés et que le Worker n'est pas publié sur l'environnement Preview, les routes POST ne sont pas opérationnelles.

### Limites actuelles

- Les agents utilisent tous Cloudflare Workers AI ; les fournisseurs externes ne sont pas encore connectés.
- Le quota actuel est un compteur en mémoire par isolate, pas un quota global durable.
- La persistance des missions et l'historique multi-appareils ne sont pas encore implémentés.

### Recherche Web

- Le fournisseur Brave et sa route API ont été retirés. Google est le seul moteur externe proposé ; la commande « Google » ouvre sa page d’accueil et une demande explicite de recherche ouvre les résultats Google.
- NOVA utilise `/v1/nova/assist` avec une consigne généraliste (culture générale, sciences, rédaction, traduction, organisation et cybersécurité), avec adaptation de langue et de ton. Cette route ne prétend pas effectuer de recherche Web en direct.
- L’interface NOVA propose une dictée via Web Speech API lorsqu’elle est prise en charge par le navigateur, et une lecture vocale via SpeechSynthesis. Sur iOS, la dictée du clavier reste une solution de repli si l’API de reconnaissance vocale n’est pas disponible.
- Le chat connecté nécessite toujours une URL HTTPS de gateway et le jeton Bearer saisi en session. Sans configuration valide, NOVA annonce le mode local limité ; aucune clé n’est embarquée dans le HTML.

## Environnement de démonstration isolé

- Cloudflare Pages project: `sentinel-01-maintenance-preview`.
- Preview hostname: `sentinel-01-maintenance-preview.pages.dev`.
- Source branch: `maintenance/architecture-stabilization` (preview deployments only; the project's production branch is `main`).
- Automatic production deployments are disabled; the public GitHub Pages site and production Worker remain unchanged.
- The preview validates the static interface only. NOVA remote responses remain unavailable until the separate Worker preview is deployed with its required secret and configured in the app.
