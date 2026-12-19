# Déployer SENTINEL-01 v2.0 depuis un iPhone

1. Téléchargez puis décompressez l’archive ZIP dans l’application Fichiers.
2. Ouvrez le dépôt GitHub `Titanil0/sentinel-01`.
3. Choisissez **Add file → Upload files**.
4. Sélectionnez les fichiers contenus dans le dossier décompressé et importez-les à la racine du dépôt (pas le dossier ZIP lui-même).
5. Si GitHub propose de remplacer les fichiers existants, vérifiez que les nouveaux `index.html`, `sw.js`, `manifest.webmanifest`, `icon.svg`, `privacy.html` et `terms.html` sont bien inclus.
6. Dans le message de commit, utilisez : `SENTINEL-01 v2.0 — prévention et réponse aux incidents`.
7. Choisissez le commit direct sur `main`, puis validez.
8. Ouvrez **Settings → Pages** et vérifiez que la source est `main` et `/(root)`.
9. Attendez l’état de publication, puis ouvrez `https://titanil0.github.io/sentinel-01/`.

## Mise à jour iPhone
Après publication, rechargez la page. Si l’ancienne version reste affichée, fermez l’onglet puis rouvrez le site. Le service worker utilise un nouveau nom de cache `sentinel-01-v2-static`.

Ne partagez jamais votre mot de passe GitHub, vos codes MFA ou vos clés de récupération.
