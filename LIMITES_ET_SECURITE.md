# Limites et sécurité — SENTINEL-01 v2.4

## Ce que cette version fait
- Analyse syntaxique et heuristique d'une URL dans le navigateur, sans ouvrir la destination.
- Affiche des signaux élémentaires explicables, sans score de sécurité.
- Fournit des conseils prédéfinis de prévention et six checklists d'incident.
- Enregistre localement le nom d'hôte, la date et le nombre de signaux, avec durée de conservation réglable.

## Ce qu'elle ne fait pas
- Elle ne consulte aucune base de réputation, liste de blocage ou flux de menaces en temps réel.
- Elle ne confirme jamais qu'un site est fiable ou malveillant.
- Elle ne scanne pas les fichiers, appareils, applications ou réseaux.
- Elle ne détecte pas les malwares et ne bloque pas les attaques.
- Elle ne fournit pas de comptes, de rôles, de synchronisation ou de stockage multi-utilisateur.
- L'assistant utilise des réponses prédéfinies ; ce n'est pas un modèle d'IA connecté.
- Le mode organisation est un profil de conseils, pas une console d'administration.

## Limites techniques de l'analyse
- Les heuristiques peuvent produire des faux positifs et des faux négatifs.
- Le domaine enregistrable est approximé sans Public Suffix List ; les sous-domaines et extensions complexes peuvent être interprétés incorrectement.
- HTTPS indique le chiffrement du transport, pas la légitimité du site.
- Une adresse IPv4 ou IPv6, un port inhabituel ou un raccourcisseur ne prouvent pas à eux seuls une attaque.
- Les 16 autotests locaux vérifient quelques cas connus ; ils ne sont ni un audit ni une preuve de sécurité. Le contrôle GitHub Actions vérifie la syntaxe JavaScript intégrée, le manifeste et certains marqueurs structurels ; il ne remplace pas des tests complets dans Safari, un audit d’accessibilité ou un audit de sécurité.

## Précautions
- Ne jamais saisir de mot de passe, code MFA, clé de récupération ou donnée bancaire.
- Un résultat sans signal doit être interprété comme « aucun signal élémentaire prévu détecté », jamais comme « sûr ».
- Les conseils en cas d'incident sont généraux. Les consignes de l'organisation, de la banque et des autorités priment.
- En cas de rançongiciel suspecté, demander rapidement une assistance spécialisée et préserver les éléments utiles.
- L'historique est stocké dans le navigateur : il peut être effacé par l'utilisateur, le navigateur ou le système.

## Avant toute extension connectée
Toute API de réputation ou IA distante doit être appelée depuis un serveur contrôlé, avec gestion des secrets côté serveur, minimisation des données, information et base légale appropriées. Ne jamais intégrer de clé API dans les fichiers publics.
