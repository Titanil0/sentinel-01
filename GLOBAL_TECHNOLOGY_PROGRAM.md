# SENTINEL-01 — Programme de progrès technologique mondial

**Statut :** stratégie produit et architecture cible. Les capacités marquées « cible » ne sont pas déclarées comme livrées.
**Principe :** une plateforme modulaire, localisable, accessible, mesurable et digne de confiance — pas une promesse de protection universelle.

## 1. Équation de valeur et critères de décision

La valeur d'une fonctionnalité est évaluée par :

`V = (U × A × C × F × I) / (R + K)`

- **U — Utilité réelle :** problème utilisateur clairement résolu.
- **A — Accessibilité :** langues, handicap, appareils, connectivité et niveau de compétence.
- **C — Confiance :** confidentialité, transparence, provenance et consentement.
- **F — Fiabilité :** exactitude mesurée, tests, disponibilité et comportement en mode dégradé.
- **I — Interopérabilité :** standards, formats ouverts et intégrations remplaçables.
- **R — Risque :** sécurité, vie privée, abus, erreurs et dépendance fournisseur.
- **K — Coût total :** développement, hébergement, API, support et maintenance.

Ce modèle est un outil de priorisation interne, pas une mesure scientifique. Une fonctionnalité qui échoue sur la sécurité ou la confidentialité est bloquée, même si sa valeur apparente est élevée.

## 2. Les sept piliers de la plateforme

1. **NOVA — expérience adaptative :** assistant guidé, explications simples, mode expert, actions réversibles, limites visibles et transfert vers un humain lorsque nécessaire.
2. **SHIELD — prévention et vérification :** analyse locale clairement qualifiée, réputation externe seulement après mise en place d'un service fiable, provenance et date pour chaque signal.
3. **RESPONSE — gestion d'incident :** procédures contextualisées, listes d'actions, conservation prudente des preuves et orientation vers les organismes compétents du pays.
4. **IDENTITY — comptes et appareils :** inventaire facultatif, conseils de MFA, sauvegardes et mises à jour. Aucun scan ou contrôle d'appareil ne doit être promis sans permission et capacité technique réelles.
5. **INTELLIGENCE — connaissance :** sources officielles, dates, déduplication, citations, score de confiance explicable et signalement des incertitudes.
6. **WORKSPACE — usage individuel et collectif :** espaces personnels, associations et petites organisations ; comptes et rôles uniquement après conception d'une vraie gestion d'identité et d'accès.
7. **TRUST — gouvernance :** minimisation des données, suppression, export, journalisation proportionnée, transparence des fournisseurs, gestion des incidents et processus de divulgation responsable.

## 3. Internationalisation dès l'architecture

- Séparer toutes les chaînes d'interface du code ; utiliser des clés de traduction, des pluriels, des formats de date/nombre/devise et une langue de repli.
- Prioriser un lancement contrôlé en français, anglais et espagnol, puis ajouter les langues selon la qualité de traduction et la demande mesurée.
- Prévoir dès maintenant RTL (arabe, hébreu), polices adaptées, composition Unicode, IME et noms de domaines internationalisés (IDN).
- Ne jamais supposer qu'un domaine ou une adresse e-mail ne contient que des caractères ASCII.
- Localiser les ressources d'assistance, signalements, règles légales et contacts d'urgence par pays ; ne pas réutiliser les ressources françaises comme si elles étaient mondiales.
- Concevoir pour les connexions lentes, appareils modestes, mode hors ligne, faible consommation de données et reprise après interruption.
- Collecter des statistiques d'usage agrégées et facultatives ; ne pas profiler les personnes par défaut.

## 4. Architecture cible par étapes

### Étape A — Fondation fiable (priorité immédiate)
- Garder le frontend statique rapide et utilisable hors ligne.
- Introduire un catalogue de capacités : local, serveur, fournisseur externe, permission requise, pays/langue pris en charge, coût et niveau de confiance.
- Versionner les contrats API et valider strictement entrées/sorties.
- Ajouter des tests de parcours navigateur, accessibilité clavier/lecteur d'écran, appareils mobiles et mode hors ligne.
- Séparer les environnements de développement, test et production ; secrets uniquement côté serveur.

### Étape B — Services régionaux (après validation)
- Backend API stateless, authentification robuste, autorisation par rôle, quotas par utilisateur, observabilité sans collecte excessive.
- Connecteurs interchangeables pour réputation, veille, traduction et modèles IA.
- Routage par région lorsque la loi ou la latence l'exige ; politique de conservation et résidence des données documentée.
- Cache de contenus publics, protection contre SSRF, injection de prompt, abus de quota et exfiltration de données.
- Aucun envoi de contenu sensible à un fournisseur IA sans information et consentement appropriés.

### Étape C — Intelligence vérifiable
- Recherche prioritaire dans les sources primaires officielles.
- Chaque résultat indique source, date de publication, date de consultation, région, langue et limites.
- Distinguer fait observé, hypothèse, recommandation et absence de donnée.
- Évaluer précision, rappel, faux positifs, faux négatifs, latence, coût et dérive linguistique sur des jeux de tests représentatifs.
- Aucune décision critique automatisée sur la seule sortie d'un modèle génératif.

### Étape D — Écosystème mondial
- API documentée, SDK et intégrations partenaires avec périmètres de permission minimaux.
- Portail de traduction communautaire avec revue humaine et historique.
- Programme de divulgation de vulnérabilités, audits indépendants et rapports de transparence.
- Déploiements régionaux seulement après revue juridique, sécurité, support et capacité opérationnelle.

## 5. Programme de livraison priorisé

| Horizon | Livrable | Critère de sortie |
|---|---|---|
| 0–30 jours | Stabilisation, CI fiable, tests navigateur, correction des versions, documentation honnête | Tous les contrôles bloquants passent ; parcours critiques testés |
| 31–60 jours | Architecture i18n, anglais pilote, formats locaux, RTL préparé, audit accessibilité | Tests de chaînes, clavier, lecteur d'écran et mise en page |
| 61–90 jours | Prototype backend sécurisé et recherche de sources officielles | Tests d'autorisation, quotas, SSRF, confidentialité et coûts |
| 3–6 mois | Pilote utilisateurs dans 2–3 régions | Mesures d'utilité, faux positifs, compréhension et support |
| 6–12 mois | Extension progressive des langues et partenaires | Qualité linguistique revue, conformité et opérations soutenables |

Les échéances sont des objectifs de planification, non des engagements de livraison.

## 6. Indicateurs à mesurer

- Activation : utilisateur réussissant une tâche utile au premier usage.
- Taux de réussite des parcours de prévention et d'incident.
- Compréhension : utilisateur capable d'expliquer le résultat et ses limites.
- Faux positifs et faux négatifs des analyses évaluées.
- Couverture linguistique et qualité vérifiée par langue.
- Conformité WCAG 2.2 évaluée avec outils et tests humains.
- Temps de chargement sur appareils modestes et réseaux lents.
- Disponibilité, temps de réponse, coût par tâche et incidents de confidentialité.
- Taux d'orientation vers une aide humaine quand le système atteint ses limites.

Ne pas optimiser le nombre de fonctionnalités, de notifications ou le temps passé dans l'application. Optimiser les tâches résolues, la sécurité réelle et la confiance.

## 7. Portes de sécurité non négociables

- Aucune clé fournisseur dans le JavaScript public.
- Aucune URL privée, pièce jointe ou donnée personnelle transmise à un tiers par défaut.
- Pas de scan, blocage ou surveillance sans capacité réelle, autorisation explicite et tests.
- Pas de score présenté comme certification ou garantie de sécurité.
- Modèles IA traités comme composants faillibles ; sorties vérifiées et contrôlées.
- Tests automatisés complétés par revue humaine, tests d'intrusion indépendants avant usage sensible.
- Arrêt ou désactivation possible d'un connecteur défaillant sans casser les fonctions locales.

## 8. Référentiels de conception

- NIST Cybersecurity Framework 2.0 : gouverner, identifier, protéger, détecter, répondre, rétablir.
- W3C WCAG 2.2 : accessibilité vérifiable sur les appareils et pour les différents handicaps.
- OWASP ASVS 5.0 : exigences de vérification de sécurité applicative.
- UNESCO / ICANN Universal Acceptance : diversité des scripts, langues, noms de domaines et adresses électroniques.

## 9. État réel actuel

SENTINEL-01 reste un prototype PWA statique. L'analyse d'URL est heuristique et locale ; NOVA utilise des réponses guidées ; le gateway multi-agents n'est pas déployé ; les tests fournisseurs sont simulés ; les données sont locales au navigateur. Ce programme décrit les évolutions nécessaires et ne transforme pas ces capacités en fonctions déjà disponibles.

## 10. Exploitation continue et contrôle 24/7

### Ce que signifie réellement 24/7
- Le contrôle automatisé doit pouvoir tourner chaque heure, tous les jours, avec alertes en cas d'échec.
- GitHub Actions planifié est best-effort : une exécution peut être retardée ou suspendue. Cela ne garantit ni surveillance seconde par seconde, ni disponibilité 24/7, ni SLA.
- Un vrai service 24/7 exige hébergement surveillé, supervision externe indépendante, alertes vers des personnes responsables, astreinte, restauration testée et exercices réguliers.
- Ne jamais afficher « en ligne », « sécurisé » ou « disponible » sur la base du seul dernier contrôle réussi.

### Contrôles opérationnels à établir
| Domaine | Contrôle | Réaction |
|---|---|---|
| Disponibilité publique | HTTP 200 des ressources PWA avec 3 tentatives | Alerte et diagnostic hébergeur |
| Intégrité PWA | Manifest JSON et cache attendu | Bloquer la promotion |
| Qualité | Syntaxe JS, tests backend, tests de parcours | Corriger avant publication |
| Sécurité | Dépendances, secrets, SAST, revue ASVS | Bloquer si défaut critique |
| Performance | LCP, INP, CLS sur appareils réels | Optimiser les parcours lents |
| Confidentialité | Inventaire des flux et rétention | Désactiver tout transfert non documenté |
| Récupération | Sauvegardes et exercice de restauration | Définir RTO/RPO par service |

Les seuils sont des objectifs à valider sur la charge réelle ; ils ne décrivent pas des résultats mesurés.

### Niveaux de service et gouvernance
- Définir des SLI par service (disponibilité, latence, erreurs, fraîcheur) et des SLO avant tout SLA.
- Utiliser des budgets d'erreur : si le budget est consommé, ralentir les nouveautés et prioriser la fiabilité.
- Déployer par étapes : tests, préproduction, canari, généralisation ; prévoir rollback.
- Séparer supervision technique, alertes de sécurité et support humain. Une alerte automatisée ne signifie pas qu'un opérateur est présent.
- Minimiser les journaux, protéger les accès et documenter leur durée de conservation.

## 11. Contrôle graphique et intelligence numérique
- Construire un tableau de bord de santé basé sur des mesures réelles : disponibilité, latence, taux d'erreur, état des dépendances, dernière collecte et provenance.
- Visualiser tendances et incertitudes ; éviter jauges décoratives et score global opaque.
- Graphiques accessibles : libellés, contraste, motifs, tableau équivalent, clavier et descriptions.
- Ne jamais exposer au public identifiants, traces personnelles ou vulnérabilités non corrigées.
- Distinguer événements confirmés, signaux, hypothèses et données manquantes.
- Chaque indicateur documente formule, source, fraîcheur et limites. Une visualisation n'est pas une preuve.

## 12. Recherche scientifique et nanotechnologies
La nanotechnologie n'est pas une fonction logicielle à simuler. C'est un axe de recherche distinct, conditionné par des partenaires scientifiques, équipements, protocoles et règles de santé/sécurité.

### Pistes réalistes
1. **Capteurs et matériaux :** étudier publications et normes sur capteurs, matériaux fonctionnels, métrologie et fiabilité ; ne pas fabriquer ni manipuler de nanomatériaux dans le cadre du projet logiciel.
2. **Sécurité des systèmes instrumentés :** étudier cybersécurité des appareils de laboratoire, capteurs, chaînes de mesure et systèmes industriels connectés.
3. **Jumeaux numériques :** prototyper des modèles logiciels de systèmes mesurés, avec données traçables, validation et incertitude quantifiée. Une simulation seule n'est pas un jumeau numérique validé.
4. **IA scientifique :** comparer modèles statistiques, physiques et IA ; enregistrer provenance, biais, reproductibilité et incertitudes.
5. **Veille documentaire :** sources scientifiques ouvertes et officielles, DOI, date, auteurs, méthode, limites et statut de réplication.

### Portes de validation scientifique
- Hypothèse testable et protocole documenté.
- Données traçables, consentement et droits d'utilisation vérifiés.
- Reproductibilité indépendante et mesure des incertitudes.
- Revue par des spécialistes.
- Analyse des risques environnementaux, sanitaires et professionnels avant toute expérimentation matérielle.
- Aucun résultat nanotechnologique annoncé comme invention ou capacité de SENTINEL-01 sans preuve expérimentale indépendante.

### Références de recherche
- NIST — Digital Twins for Advanced Manufacturing : métrologie, validation, vérification et quantification de l'incertitude.
- NIST — Cybersecurity Framework 2.0 : fonctions continues de gestion du risque.
- W3C — WCAG 2.2 : exigences d'accessibilité vérifiables.
- OWASP — ASVS 5.0.0 : exigences de vérification de sécurité applicative.

## 13. Critères d'acceptation avant expansion mondiale
- Un pays/langue n'est activé qu'avec traduction revue, ressources locales validées, politique de données et support identifié.
- Une fonction de sécurité passe en production avec menace modélisée, tests négatifs, journaux appropriés et procédure de désactivation.
- Un fournisseur IA/recherche est activé après validation contractuelle, coûts, conservation, résidence des données, sécurité et qualité.
- Une promesse de disponibilité n'est publiée qu'après instrumentation, historique de mesures, astreinte et capacité de récupération.
- Une fonction scientifique ou nanotechnologique n'est publiée qu'avec validation experte et preuves reproductibles.
