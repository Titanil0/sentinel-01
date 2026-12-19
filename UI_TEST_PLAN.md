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
1. Parcourir les huit entrées de la barre de navigation : Accueil, URL, Assistant, IA Studio, Incident, Historique, Espace et Infos.
2. Depuis l'accueil, ouvrir aussi la vue Apprendre (elle existe comme neuvième vue, mais n'est pas une entrée de la barre inférieure).
3. Vérifier qu'aucun contenu n'est masqué par la barre inférieure ou l'encoche.
4. Dans Analyse URL, essayer une adresse de test et vérifier que l'analyse reste locale et n'ouvre pas la destination.
5. Dans NOVA, envoyer une question, utiliser une action rapide, puis réinitialiser la conversation.
6. Dans Apprendre / Ressources, rechercher un organisme, changer de catégorie et ouvrir une ressource officielle.
7. Dans Incidents, changer de scénario et cocher/décocher les mesures.
8. Dans Espace, ajouter puis supprimer un équipement et un événement; recharger la page et vérifier la persistance.
9. Dans Infos, exporter les données, puis vérifier que l'effacement demande une confirmation.
10. Dans Historique, filtrer, exporter et effacer après confirmation.
11. Dans IA Studio, générer un brief hors ligne; ne tester les fonctions distantes qu'avec un gateway HTTPS de test et un jeton temporaire.
12. Recharger l'application hors ligne après une première visite pour contrôler le cache PWA.
13. Répéter en orientation portrait/paysage et avec la taille de texte iOS agrandie.

## Critères de validation
- Aucun bouton sans réaction ou action annoncée.
- Aucune erreur JavaScript dans la console.
- Aucun débordement horizontal à 320 px de largeur.
- Les confirmations précèdent toute suppression.
- Les données locales restent sur l'appareil et les limites des fonctions simulées sont clairement indiquées.
- Les tests distants n'utilisent jamais de clé fournisseur dans le navigateur.

## Limites
Les tests statiques et le workflow CI ne simulent pas Safari iOS, les gestes tactiles, VoiceOver, le comportement réel du stockage privé ni un audit de sécurité. Une validation humaine sur appareils réels reste nécessaire.


## Recette visuelle v4.0 — SENTINEL-01 et MATRIX

### Cohérence graphique
- [ ] Vérifier la palette sombre bleu nuit, cyan et turquoise sur toutes les vues SENTINEL.
- [ ] Vérifier la cohérence des cartes, boutons, champs, badges, bordures et ombres.
- [ ] Vérifier le contraste des textes secondaires et des états succès/alerte/erreur.
- [ ] Vérifier l’identité visuelle commune de MATRIX, sans confondre les deux applications.

### Responsive et navigation
- [ ] Sur petit écran (320–390 px), faire défiler horizontalement la navigation du bas et atteindre les huit rubriques.
- [ ] Vérifier que les libellés de navigation restent lisibles et que la vue active est identifiable.
- [ ] Sur tablette et ordinateur, vérifier les espacements, la largeur des cartes et la navigation centrée.
- [ ] Tester portrait, paysage, zoom texte 200 % et clavier virtuel.

### Interactions et accessibilité
- [ ] Vérifier le focus clavier visible sur liens, boutons, champs et sélecteurs.
- [ ] Vérifier que la réduction des animations système est respectée.
- [ ] Vérifier les états désactivés, erreurs, confirmations et zones aria-live.
- [ ] Vérifier que les effets de survol ne sont pas nécessaires pour comprendre ou utiliser l’interface.

### Confidentialité et libellés
- [ ] Vérifier que NOVA indique clairement le mode local par défaut et le transfert de messages uniquement après configuration de la passerelle.
- [ ] Vérifier que MATRIX distingue fonctions locales, connecteurs distants et fonctions indisponibles.
- [ ] Ne pas présenter les données de démonstration ou locales comme des alertes ou résultats en temps réel.
