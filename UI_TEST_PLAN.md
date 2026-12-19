# SENTINEL-01 — Plan de recette interface v3.7

Ce plan complète les contrôles automatisés sans modifier ni supprimer les fonctions existantes.

## Contrôles automatisés
- Syntaxe des scripts JavaScript intégrés et validation du manifeste (contrôle existant).
- Identifiants HTML uniques.
- Correspondance entre chaque entrée de navigation et une vue existante.
- Présence de la langue française, de la balise viewport et des styles de focus clavier.
- Respect de la préférence système de réduction des animations.
- Champs de formulaire dotés d'un nom accessible.

Lancer localement :

```bash
python scripts/check_site.py
python scripts/check_ui.py
```

## Recette manuelle sur iPhone (Safari)
1. Ouvrir l'application et parcourir les sept vues via la barre de navigation.
2. Vérifier qu'aucun contenu n'est masqué par la barre inférieure ou l'encoche.
3. Dans Analyse URL, essayer une adresse de test et vérifier que l'analyse reste locale et n'ouvre pas la destination.
4. Dans NOVA, envoyer une question, utiliser une action rapide, puis réinitialiser la conversation.
5. Dans Ressources, rechercher un organisme, changer de catégorie et ouvrir une ressource officielle.
6. Dans Incidents, changer de scénario et cocher/décocher les mesures.
7. Dans Espace, ajouter puis supprimer un équipement et un événement; recharger la page et vérifier la persistance.
8. Exporter les données, puis vérifier que l'effacement demande une confirmation.
9. Dans Historique, filtrer, exporter et effacer après confirmation.
10. Dans IA Studio, générer un brief hors ligne; ne tester les fonctions distantes qu'avec un gateway HTTPS de test et un jeton temporaire.
11. Recharger l'application hors ligne après une première visite pour contrôler le cache PWA.
12. Répéter en orientation portrait/paysage et avec la taille de texte iOS agrandie.

## Critères de validation
- Aucun bouton sans réaction ou action annoncée.
- Aucune erreur JavaScript dans la console.
- Aucun débordement horizontal à 320 px de largeur.
- Les confirmations précèdent toute suppression.
- Les données locales restent sur l'appareil et les limites des fonctions simulées sont clairement indiquées.
- Les tests distants n'utilisent jamais de clé fournisseur dans le navigateur.

## Limites
Les tests statiques et le workflow CI ne simulent pas Safari iOS, les gestes tactiles, VoiceOver, le comportement réel du stockage privé ni un audit de sécurité. Une validation humaine sur appareils réels reste nécessaire.
