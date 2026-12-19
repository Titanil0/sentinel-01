# Offre commerciale cible — SENTINEL-01 & MATRIX

> **Statut : proposition tarifaire, pas une offre actuellement achetable.** Le produit publié est un prototype PWA statique et un espace MATRIX principalement local. Les abonnements ci-dessous ne doivent être activés qu'après déploiement du backend, authentification, facturation, support, contrôles de sécurité et validation juridique.

## Positionnement

SENTINEL-01 vise la prévention cyber accessible et la préparation aux incidents. MATRIX est l'espace de production modulaire qui peut accueillir des assistants et outils IA connectés. Les deux produits doivent rester complémentaires : SENTINEL aide à comprendre et organiser la prévention ; MATRIX aide à produire et collaborer.

## Grille tarifaire recommandée

Prix publics indicatifs en euros TTC pour la France, à valider avec les coûts réels, la TVA applicable et les conditions des fournisseurs IA.

| Offre | Prix cible | Public | Périmètre commercial cible |
|---|---:|---|---|
| Découverte | 0 € | Particuliers | PWA, conseils de prévention, analyse heuristique locale, historique local, studios MATRIX locaux et médiathèque locale |
| Plus | 9,90 €/mois | Particuliers avancés | Fonctions de confort, projets locaux avancés, exports, modèles de rapports et quotas IA limités lorsque le backend sera opérationnel |
| Pro | 24,90 €/mois | Indépendants et experts | Workflows, projets/versioning, assistants connectés, orchestration plafonnée, exports professionnels, historique de missions et support prioritaire |
| Équipe | 79 €/mois pour 5 utilisateurs, puis 12 €/utilisateur/mois | TPE et petites équipes | Espaces partagés, rôles, gestion des membres, politiques d'équipe, journaux d'audit et quotas mutualisés — uniquement après livraison du multi-tenant et de l'authentification |

## Règles de coûts IA

- Les abonnements ne doivent pas promettre un accès illimité aux modèles externes.
- Afficher le fournisseur, le modèle, le nombre d'agents, les quotas et une estimation de consommation avant les opérations coûteuses.
- Prévoir des plafonds mensuels, une alerte de seuil, un arrêt automatique à épuisement du quota et une facturation transparente des dépassements si cette option est retenue.
- Les clés API restent exclusivement côté serveur. Les utilisateurs ne doivent jamais coller leurs secrets fournisseurs dans une interface publique.
- Les fonctions de génération d'image, vidéo et audio ne sont pas incluses tant qu'un fournisseur, son coût, ses droits d'utilisation et ses limites ne sont pas intégrés et testés.

## Conditions préalables à la commercialisation

1. Backend HTTPS hébergé et supervisé, authentification individuelle, gestion de sessions et récupération de compte.
2. Isolation des données par utilisateur et par équipe, contrôle d'accès, sauvegarde et suppression vérifiable.
3. Gestion des secrets côté serveur, quotas, anti-abus, limitation de débit et journalisation minimisée.
4. Politique de confidentialité, conditions d'utilisation, mentions légales, gestion des cookies si nécessaire, conformité RGPD et contrats de sous-traitance.
5. Tests fonctionnels sur navigateurs et mobiles, tests d'accessibilité, audit de sécurité indépendant et procédure de réponse aux incidents.
6. Support client, disponibilité annoncée avec prudence, page de statut et procédure de remboursement/résiliation.
7. Mesure des coûts d'infrastructure et des appels IA sur un panel réel avant de figer les prix.

## Promesse produit à afficher

« Des outils de prévention et de production assistée, avec des limites transparentes et le contrôle de l'utilisateur. »

Ne pas présenter le prototype comme un antivirus, un EDR, un SOC, un service de surveillance 24/7 ou une garantie de protection. Une analyse heuristique locale ne certifie pas qu'une URL est sûre. Les studios locaux ne constituent pas une génération IA distante. Les fonctions de collaboration entre fournisseurs ne sont actives que si un backend configuré et les fournisseurs correspondants sont effectivement disponibles.

## Décision de lancement

Commencer par l'offre Découverte gratuite et une bêta privée limitée. Ouvrir Plus et Pro uniquement après activation des fonctions serveur correspondantes. Ouvrir Équipe après isolation multi-tenant, administration des membres, contrôle d'accès et audit. Revoir les prix après 60 à 90 jours de mesure des coûts et d'usage réels.
