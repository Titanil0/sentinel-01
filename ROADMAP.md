# SENTINEL-01 — Feuille de route

## Version 2.0 — livrée dans cette archive
- Interface mobile conservée et modernisée.
- Analyse heuristique locale des URL.
- Assistant hors ligne enrichi.
- Plans de réponse aux incidents par scénario.
- Fiches de sensibilisation.
- Historique local et export CSV.
- Pages confidentialité et conditions mises à jour.

## Version 2.1 — fonctions de base livrées
- Historique filtrable et conservation réglable.
- Nouvelle conversation locale.

## Version 2.2 — fonctions ajoutées
- Signaux heuristiques supplémentaires et autotests locaux.
- Résumé d’analyse copiable.

## Version 2.3 — livrée
- Correction du moteur d’analyse et amélioration de la clarté des résultats.
- Navigation mobile avec accès direct à la transparence et aux limites.
- Autotests étendus à 12 cas.

## Prochaines étapes 2.4 — à développer
- Tests automatisés des règles d’analyse.
- Accessibilité renforcée et tests multi-navigateurs.
- Journal d’audit local avec filtres et purge configurable.
- Guides de sauvegarde et de récupération par plateforme.

## Version 3.0 — nécessite une architecture serveur et une revue sécurité
- API de réputation URL via fournisseur choisi, avec consentement explicite et minimisation des données.
- Comptes et authentification sécurisée.
- Espace multi-utilisateur pour petites organisations.
- Synchronisation chiffrée et gestion des rôles.
- Notifications et tableau de bord d’incidents.
- Journalisation serveur, supervision, sauvegardes et procédure de réponse à incident.

## Conditions préalables à une mise en production professionnelle
- Modèle de menace et exigences de sécurité.
- Revue de code indépendante et tests de sécurité.
- Politique de conservation, base légale et documentation RGPD adaptées.
- Gestion des secrets côté serveur (jamais dans le JavaScript public).
- Procédure de support et de traitement des incidents.
