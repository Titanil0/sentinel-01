# Limites et sécurité — SENTINEL-01 v2.0

## Ce que l’application fait
- Analyse syntaxique et heuristique d’une URL dans le navigateur.
- Fournit des conseils prédéfinis de prévention.
- Affiche des listes d’actions générales pour certains incidents.
- Enregistre localement le nom d’hôte, la date et le nombre de signaux.

## Ce qu’elle ne fait pas
- Elle ne visite pas l’URL et ne consulte aucune base de réputation.
- Elle ne confirme jamais qu’un site est fiable ou malveillant.
- Elle ne scanne pas les fichiers, appareils, applications ou réseaux.
- Elle ne détecte pas les malwares et ne bloque pas les attaques.
- Elle ne contacte aucune banque, autorité, équipe informatique ou service externe.
- Elle ne fournit pas de comptes, de rôles, de synchronisation ou de stockage multi-utilisateur.

## Précautions
- Ne jamais saisir de mot de passe, code MFA, clé de récupération ou donnée bancaire.
- Un résultat sans signal doit être interprété comme « aucun signal élémentaire prévu détecté », jamais comme « sûr ».
- Les conseils en cas d’incident sont généraux. Les consignes de l’organisation, de la banque et des autorités priment.
- En cas de rançongiciel suspecté, demander rapidement une assistance spécialisée et préserver les éléments utiles.
- L’historique est stocké dans le navigateur : il peut être effacé par l’utilisateur, le navigateur ou le système.

## Avant toute extension connectée
Toute API de réputation ou IA distante doit être appelée depuis un serveur contrôlé, avec gestion des secrets côté serveur, minimisation des données, consentement et documentation des traitements. Ne jamais intégrer de clé API dans `index.html`.
