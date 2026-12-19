# SENTINEL-01 — Version 3.8

Copilote de prévention cyber pour particuliers, indépendants et petites équipes.

## État réel des fonctionnalités

- **Accueil et profils** : conseils adaptés au profil particulier ou organisation. Le profil est local et ne crée pas de comptes.
- **Analyse d’URL** : règles heuristiques exécutées dans le navigateur, sans visiter l’adresse ni consulter une réputation en temps réel. Le résultat ne certifie jamais qu’un site est sûr.
- **NOVA** : réponses locales guidées par défaut. Une réponse IA distante nécessite un gateway HTTPS configuré, un jeton valide et un fournisseur IA disponible côté serveur.
- **IA Studio** : briefs multi-agents locaux et, si le gateway est opérationnel, exécution distante via Cloudflare Workers AI. Les raccourcis vers ChatGPT, Perplexity, Mistral, Gemini, Claude et Copilot ouvrent leurs sites ; ils ne connectent pas leurs API à SENTINEL.
- **Incidents** : parcours de réponse guidés pour plusieurs scénarios, sans transmission automatique.
- **Historique** : stockage local du nom d’hôte, de la date et du nombre de signaux ; conservation réglable à 30, 90 ou 365 jours, maximum 100 entrées.
- **Espace** : inventaire, checklist et registre déclaratifs stockés localement ; pas de détection automatique ni de synchronisation.
- **Voix** : dictée et lecture vocale via les API du navigateur lorsqu’elles sont prises en charge.
- **PWA** : cache des ressources statiques pour le chargement hors ligne. Les requêtes API et les autres domaines ne sont pas mis en cache.

## Structure

- `index.html` : application web mobile.
- `manifest.webmanifest` : configuration PWA.
- `sw.js` : cache hors ligne des ressources statiques.
- `icon.svg` : icône.
- `privacy.html` et `terms.html` : transparence et conditions.
- `cloudflare/worker.js` : API gateway distincte.
- `cloudflare/wrangler.toml` : configuration du Worker.
- `scripts/check_site.py` : contrôles structurels et autotests.

## Configuration du gateway

Le Worker est un service distinct de l’interface statique. Il nécessite au minimum :

1. Un binding Workers AI nommé `AI`.
2. Le secret `GATEWAY_API_TOKEN` configuré côté Cloudflare, jamais dans le dépôt.
3. `ALLOWED_ORIGINS` contenant exactement l’origine du site publié et, si nécessaire, celle de la prévisualisation.
4. Le déploiement explicite du fichier `cloudflare/worker.js` avec sa configuration Wrangler.
5. Un test de `GET /health`, `GET /v1/capabilities`, puis des routes POST authentifiées.

Ne configurez pas le gateway avec un jeton partagé dans une application publique sans comptes individuels, quotas par utilisateur et mécanisme de révocation. Le jeton saisi dans l’interface reste en mémoire de session ; ne le communiquez jamais.

## Contrôles qualité

Le workflow GitHub Actions `SENTINEL-01 quality checks` vérifie les fichiers requis, la syntaxe JavaScript intégrée, le manifeste JSON, la syntaxe du Worker et les tests backend présents dans le dépôt. Les autotests depuis Paramètres contrôlent les règles locales d’analyse d’URL. Ces contrôles ne sont pas un audit de sécurité ni un test exhaustif sur iPhone.

## Publication et sécurité opérationnelle

Le site public existant est publié sur GitHub Pages : `https://titanil0.github.io/sentinel-01/`. Les évolutions de maintenance doivent être vérifiées sur un environnement de prévisualisation avant toute publication. Ne pas fusionner la PR ni déployer le Worker de production sans autorisation explicite. Les secrets ne doivent jamais être committés dans Git.

## Limites

SENTINEL-01 ne scanne pas les appareils, ne détecte pas les malwares, ne surveille pas un réseau, ne réalise pas d’audit professionnel et ne fournit pas d’alerte en temps réel. Il ne consulte pas de réputation de domaine en direct. Le profil organisation est un mode de conseils, pas une console SOC. Le gateway IA peut être indisponible ou non configuré ; l’interface locale reste alors limitée à ses fonctions embarquées.

## Test manuel après déploiement

- Ouvrir Accueil, URL, Assistant, IA Studio, Incident, Historique, Espace et Paramètres.
- Lancer les autotests URL depuis Paramètres.
- Vérifier que `https://example.com` est analysé localement sans être ouvert.
- Tester une URL HTTP, un raccourcisseur et un domaine punycode.
- Ajouter un équipement, recharger, puis vérifier sa persistance locale.
- Exporter puis effacer les données locales.
- Tester la dictée et la lecture vocale sur un navigateur compatible.
- Si le gateway est configuré, tester le health check et NOVA avec une question non sensible.

