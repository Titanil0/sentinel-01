# Journal des modifications — SENTINEL-01

## 2.6 — Registre local des incidents
- Ajout d’un registre local de 30 événements maximum avec catégorie, état et prochaine action.
- Suppression individuelle, compteur et intégration à l’export JSON de l’espace.
- Mise à jour du cache PWA et des contrôles qualité.
- Limites : saisie déclarative, aucun signalement externe, aucune alerte ni collaboration multi-utilisateur.

## 2.5 — Espace de pilotage et architecture produit
- Refonte visuelle progressive : cartes, métriques, navigation à sept entrées et mise en page adaptative.
- Nouvel espace de pilotage avec vue d’architecture fonctionnelle.
- Inventaire local de 50 équipements maximum, avec nom, catégorie et niveau d’importance.
- Checklist déclarative de huit mesures de prévention, sauvegardée sur l’appareil.
- Export JSON de l’inventaire et de la checklist ; suppression dédiée.
- Mise à jour du cache PWA et des contrôles CI.
- Limites : inventaire et checklist ne détectent rien automatiquement ; données non synchronisées.

## 2.4 — Fiabilité et accessibilité
- Détection élargie de plages IPv4 privées, spéciales et réservées courantes.
- Meilleure approximation du domaine enregistrable pour une sélection de suffixes multi-niveaux fréquents ; cette liste n'est pas la Public Suffix List complète.
- Cinq cas de régression ajoutés aux autotests (suffixe multi-niveaux, IPv4 spéciale et contrôles associés).
- Cibles tactiles minimales renforcées et état de navigation annoncé aux technologies d'assistance.
- Lecture du paramètre de conservation rendue plus robuste en cas d'indisponibilité du stockage.

## 2.3 — Édition Clarté
- Correction d’un défaut d’ordre d’initialisation du moteur URL.
- Suppression de la jauge visuelle pouvant être confondue avec un score de danger.
- Ajout de deux autotests, navigation mobile clarifiée et documentation actualisée.
