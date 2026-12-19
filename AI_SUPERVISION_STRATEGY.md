# SENTINEL-01 — Architecture multi-superviseurs et fournisseurs IA

## Objectif
Rendre l'orchestration indépendante d'un fournisseur de modèle et permettre de remplacer le superviseur sans réécrire les agents métier. Cette note décrit une cible d'architecture ; elle ne signifie pas que les plateformes citées sont connectées ou déployées.

## Ne pas confondre les quatre couches
1. **Fournisseur de modèles** : calcule les réponses (OpenAI, Anthropic, Google, Mistral, Cohere, modèles open-weight).
2. **Superviseur / orchestrateur** : planifie, délègue, collecte, arbitre et décide de terminer (LangGraph, Microsoft Agent Framework, orchestration maison).
3. **Runtime / plateforme** : exécute, isole, authentifie, observe et met à l'échelle (Amazon Bedrock AgentCore, Microsoft Foundry, Mistral Studio).
4. **Agents spécialisés** : recherche, architecture, sécurité, critique, produit, conformité, synthèse.

## Alternatives à évaluer

| Option | Rôle | Atout principal | Vigilance |
|---|---|---|---|
| LangGraph | Superviseur/orchestrateur | Graphes explicites, états, reprises et contrôle du flux | Exploitation et persistance à concevoir |
| Microsoft Agent Framework | Framework d'agents | Interface commune de fournisseurs, outils et orchestration | Écosystème Microsoft et maturité des composants à vérifier |
| Amazon Bedrock AgentCore | Runtime/gouvernance | Runtime isolé, identité, mémoire, gateway et observabilité | Dépendance AWS et coût opérationnel |
| Mistral Studio | Plateforme agents | Workflows, agents, évaluation, garde-fous et déploiement hybride | Vérifier disponibilité, région, coûts et intégrations |
| Orchestrateur SENTINEL minimal | Superviseur interne | Contrôle, simplicité et portabilité maximale | Il faut développer reprises, traces, politiques et évaluations |

## Fournisseurs de modèles à rendre interchangeables
- **OpenAI, Anthropic Claude, Google Gemini, Mistral** : modèles généralistes, outils et sorties structurées à comparer par tâche.
- **Cohere** : à évaluer pour recherche d'entreprise, embeddings et reranking.
- **Amazon Bedrock / Microsoft Foundry / Google Vertex AI** : accès managé à plusieurs familles de modèles, avec gouvernance cloud.
- **Groq** : candidat pour inférence à faible latence selon modèles disponibles et limites de service.
- **DeepSeek** : candidat coût/capacité, sous réserve d'évaluation sécurité, confidentialité et conditions contractuelles.
- **Ollama + modèles ouverts** : option locale ou auto-hébergée pour données sensibles et mode dégradé ; capacité matérielle et qualité variables.

Aucune option n'est déclarée « meilleure » universellement. Comparer sur un jeu de tâches SENTINEL versionné : exactitude, taux d'affirmations non sourcées, qualité des citations, robustesse aux injections, latence p50/p95, coût par tâche, disponibilité, résidence et rétention des données.

## Modèle de supervision recommandé
1. **Triage déterministe** : classer la tâche et son niveau de risque avant tout appel IA.
2. **Planificateur** : produire un plan borné et sélectionner uniquement les agents nécessaires.
3. **Agents parallèles** : travailler sur des sous-tâches indépendantes avec schéma de sortie strict.
4. **Vérificateur indépendant** : rechercher contradictions, sources manquantes et fuite de données.
5. **Superviseur final** : synthétiser, signaler les désaccords et refuser de conclure si les preuves manquent.
6. **Politique d'arrêt** : budget de temps, tokens, appels et profondeur ; aucun cycle agentique illimité.
7. **Traçabilité** : identifiants de tâche, fournisseur/modèle, version de prompt, coûts, latence et résultat d'évaluation ; minimiser ou expurger les données personnelles.

Le superviseur ne doit pas être simplement « le premier fournisseur sélectionné ». Le choix du superviseur doit être explicite, indépendant du choix des modèles d'agents, avec solution de repli déterministe.

## Contrats techniques
- Interface commune `ModelAdapter`: `generate(task, input, output_schema, timeout, policy)`.
- Interface `Supervisor`: `plan(task)`, `dispatch(plan)`, `verify(outputs)`, `finalize(outputs)`.
- Sorties agents JSON validées ; chaque affirmation importante porte une provenance ou est marquée comme hypothèse.
- Timeout par agent, retry borné avec backoff, circuit breaker et quota par utilisateur.
- Pas de fallback silencieux vers un fournisseur non autorisé.
- Clés API dans un gestionnaire de secrets serveur ; jamais dans le frontend ou le dépôt.
- Données privées exclues des appels externes par défaut ; consentement et minimisation avant activation.
- Journalisation sans contenu sensible par défaut.

## Feuille de route
### Phase A — maintenant, sans coût API
Documenter les contrats, séparer superviseur et adaptateurs, conserver les tests simulés et créer un jeu d'évaluation déterministe.

### Phase B — pilote contrôlé
Connecter un seul fournisseur au backend privé, avec secrets serveur, limites strictes, consentement, traces minimisées et tests de sécurité. Aucun secret sur GitHub Pages.

### Phase C — comparaison multi-fournisseurs
Ajouter deux fournisseurs indépendants, mesurer sur le même corpus, puis activer le routage selon tâche, qualité, coût et disponibilité.

### Phase D — superviseur alternatif
Faire tourner LangGraph ou Microsoft Agent Framework derrière la même interface ; comparer avec le superviseur interne sur les mêmes scénarios avant bascule.

### Phase E — production
Runtime hébergé, authentification, isolation tenant, observabilité, réponse aux incidents, politique de conservation, sauvegardes et tests de charge. Ne pas annoncer une disponibilité 24/7 sans SLO mesuré.

## Décision proposée
Pour SENTINEL-01, garder l'orchestrateur actuel comme référence simple, formaliser d'abord les interfaces, puis faire un pilote LangGraph comme alternative de supervision. Évaluer Microsoft Agent Framework si l'interopérabilité des fournisseurs est prioritaire ; retenir Bedrock AgentCore ou Mistral Studio seulement si leurs fonctions managées répondent à un besoin réel de déploiement et de gouvernance. Cette approche évite de payer ou migrer trop tôt.
