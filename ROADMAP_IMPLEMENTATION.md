# SENTINEL-01 — feuille de route de construction

## État de cette livraison
- Analyse d'URL heuristique côté serveur : ajoutée dans `backend/url_analyzer.py`.
- Endpoint protégé : `POST /v1/url/analyze` (jeton Bearer du gateway requis).
- Tests unitaires de base : `python -m unittest discover -s backend/tests`.
- Aucun accès réseau à la cible URL : réduit le risque SSRF et évite de visiter un lien dangereux.
- Le verdict est indicatif, pas une certification de sécurité.

## Lots de développement
1. **Socle sécurité** : analyse URL, validation stricte, journalisation sans secrets, tests et limites.
2. **Réputation en ligne** : intégration optionnelle d'un fournisseur de réputation (clé serveur uniquement), cache et gestion des erreurs.
3. **NOVA** : routage vers le gateway, contexte explicite, gestion des erreurs et indication claire du mode local/distant.
4. **Incidents** : règles de corrélation, niveaux de gravité, notifications configurables et historique.
5. **Équipements** : inventaire déclaré par l'utilisateur, contrôles guidés et état de conformité; aucune promesse de scan système depuis un navigateur.
6. **MATRIX** : connexions de studios via adaptateurs, statuts local/connecté/indisponible et tests par connecteur.
7. **Synchronisation** : authentification, stockage chiffré, contrôle d'accès, sauvegarde et suppression de compte; nécessite un hébergement et une politique de confidentialité adaptée.

## Configuration et déploiement
Le gateway n'est pas publié par GitHub Pages. Déployer le dossier backend sur un hébergeur HTTPS compatible ASGI, définir `SENTINEL_GATEWAY_TOKEN`, `CORS_ORIGINS` et les clés fournisseurs dans le gestionnaire de secrets. Ne jamais placer les clés fournisseurs dans le HTML ou le dépôt.

## Limites non négociables
Un site web statique ne peut pas inspecter silencieusement les fichiers, processus, applications ou connexions de l'appareil. Les fonctions correspondantes doivent être des diagnostics guidés ou passer par un agent local explicitement installé et autorisé.
