# Journal des modifications

## 2.0
- Refonte de l’accueil et des cartes de navigation.
- Contrôle local d’URL étendu : HTTPS, identifiants intégrés, punycode, IP, raccourcisseurs, ports non standards, domaines longs et ressemblances simples avec certaines marques.
- L’analyse ne visite pas le site et ne conserve pas l’URL complète.
- Assistant local enrichi.
- Six plans de réponse aux incidents.
- Bibliothèque de prévention.
- Historique local, export CSV, suppression.
- PWA et cache statique mis à jour.
- Documentation des limites et du déploiement mise à jour.

## 2.1
- Ajout d’une action pour démarrer une nouvelle conversation locale.
- Filtre de l’historique par nom d’hôte.
- Durée de conservation réglable (30, 90 ou 365 jours), avec purge à l’ouverture de l’historique.
- Version du cache hors ligne incrémentée pour forcer le renouvellement des fichiers statiques.

## 2.2
- Renforcement des signaux heuristiques : hôtes locaux, plages IPv4 privées, mélange de caractères latins/cyrilliques et marques placées dans des sous-domaines.
- Ajout d’un résumé d’analyse copiable sans URL complète ni paramètres.
- Ajout de 10 autotests locaux des règles de base.
- Cache hors ligne incrémenté pour actualiser les ressources.
