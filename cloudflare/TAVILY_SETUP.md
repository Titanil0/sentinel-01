# Activer la recherche Web de NOVA avec Tavily

La prise en charge Tavily est intégrée au Worker SENTINEL-01. Tant que le secret `TAVILY_API_KEY` n'existe pas, les capacités annoncent `live_web_search: false` et NOVA n'affirme pas avoir consulté le Web.

## 1. Créer une clé Tavily

1. Ouvrir https://app.tavily.com/
2. Créer un compte ou se connecter.
3. Depuis le tableau de bord, créer/copier une API key.
4. Ne jamais coller la clé dans GitHub, dans l'interface publique SENTINEL-01 ou dans une conversation.

## 2. Ajouter la clé comme secret Cloudflare

Dans Cloudflare Dashboard :
1. Workers & Pages → `sentinel-01-gateway`.
2. Settings → Variables and Secrets.
3. Add → Secret.
4. Nom exact : `TAVILY_API_KEY`.
5. Valeur : la clé Tavily.
6. Save and deploy.

La clé reste côté serveur, elle n'est jamais envoyée au navigateur.

## 3. Comportement

- Route NOVA : recherche Tavily automatique pour les demandes manifestement récentes ou explicitement orientées recherche Web.
- Endpoint : `POST https://api.tavily.com/search`.
- Authentification : `Authorization: Bearer`.
- Recherche standard : profondeur `basic`, maximum 5 résultats, sans extraction de pages complètes.
- Les sources sont jointes à la réponse NOVA sous forme de titres et d'URL.
- `GET /v1/capabilities` passe à `live_web_search: true` lorsque le secret est présent.
- Si la clé manque ou si Tavily renvoie une erreur, NOVA renvoie une erreur explicite plutôt que de prétendre avoir effectué une recherche.

## 4. Test après configuration

1. Ouvrir `https://sentinel-01-gateway.jerometembla.workers.dev/v1/capabilities` : vérifier `live_web_search: true`.
2. Depuis IA Studio, demander à NOVA : « Recherche sur Internet les dernières annonces officielles de Cloudflare et cite tes sources. »
3. Vérifier la présence de sources avec URL dans la réponse.

## Sécurité et coûts

La clé Tavily est un secret Cloudflare. Ne pas l'ajouter aux fichiers du dépôt. Le Worker limite déjà le nombre de requêtes par adresse IP ; les recherches sont déclenchées uniquement par les intentions récentes/explicites et plafonnées à cinq résultats par requête. Vérifier les quotas et la facturation directement dans le compte Tavily.
