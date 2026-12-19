# Passerelle Cloudflare gratuite — SENTINEL-01

Cette passerelle est un prototype de déploiement à coût zéro. Elle expose /health, /v1/capabilities, /v1/chat, /v1/nova/assist, /v1/orchestrate et /v1/url/analyze.

## Inclus
- Cloudflare Workers AI par binding AI, sans clé fournisseur externe.
- Turnstile obligatoire sur les requêtes POST.
- CORS limité à https://titanil0.github.io.
- Limitation indicative à 8 requêtes/minute/IP par instance Worker.
- Pas de conservation des conversations.
- Analyse URL heuristique uniquement, sans visite du site ni réputation temps réel.

## Limites du gratuit
Le plan Workers Free annonce 100 000 requêtes par jour. Workers AI inclut une allocation de 10 000 Neurons par jour ; les inférences au-delà sont refusées sur le plan gratuit. Les quotas sont partagés au niveau du compte Cloudflare et peuvent évoluer. Une API publique gratuite ne peut pas garantir un service illimité ni empêcher tous les abus.

Le compteur en mémoire est seulement une défense complémentaire, pas une limitation globale distribuée. Turnstile ne remplace pas l'authentification des utilisateurs. Ce prototype ne doit pas recevoir de données sensibles et ne constitue pas un service professionnel critique.

Les studios de génération d'images, de musique et de vidéos ne sont pas inclus dans ce gateway.

## Déploiement
1. Créer un compte Cloudflare gratuit et activer Workers AI.
2. Créer un widget Turnstile autorisant titanil0.github.io ; conserver sa clé de site publique et sa clé secrète privée.
3. Installer Wrangler : npm install --save-dev wrangler
4. Se connecter : npx wrangler login
5. Définir la clé secrète : npx wrangler secret put TURNSTILE_SECRET
6. Déployer depuis ce dossier : npx wrangler deploy
7. Tester l'URL workers.dev retournée avec /health et /v1/capabilities.

## Intégration MATRIX à faire avant activation publique
Le client MATRIX actuel attend un jeton Bearer partagé. Ne jamais placer un tel secret dans le navigateur public. Il faut remplacer ce mécanisme par un widget Turnstile côté interface, envoyer son jeton éphémère dans le champ turnstileToken, retirer le champ Bearer partagé et configurer l'URL Worker. La clé de site Turnstile est publique ; la clé secrète reste côté Worker.

## Recette
- /health répond status=ok.
- /v1/capabilities annonce cloudflare-workers-ai.
- Les POST sans jeton Turnstile sont refusés.
- Les POST avec jeton valide fonctionnent.
- Une origine non autorisée reçoit 403.
- Les quotas et erreurs d'épuisement sont surveillés dans Cloudflare.

## Documentation officielle
- https://developers.cloudflare.com/workers/
- https://developers.cloudflare.com/workers-ai/
- https://developers.cloudflare.com/workers-ai/platform/pricing/
- https://developers.cloudflare.com/turnstile/
- https://developers.cloudflare.com/workers/wrangler/
