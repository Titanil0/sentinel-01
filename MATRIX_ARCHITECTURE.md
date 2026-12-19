# MATRIX — architecture modulaire indépendante

MATRIX est un environnement composé de studios autonomes, pilotés à terme par un noyau de coordination. Le prototype dans `matrix/index.html` présente dix studios : Agent Control (planification locale), AI Chat Hub (gateway optionnel), AI Generator Lab (texte via gateway et préparation de prompts multimédias), Game Lab, Audio (synthèse locale), Graphic Studio (dessin PNG), Radio (lecteur de flux utilisateur), Video (prévisualisation locale), Camera (aperçu sur consentement) et Workspace (projets et médias locaux).

## Architecture cible
1. MATRIX Core : sessions, registre d'applications, permissions et configuration.
2. Supervisor : choix explicite entre orchestrateur interne, LangGraph, Microsoft Agent Framework ou runtime managé.
3. Agent Router : distribution bornée des tâches vers agents et outils autorisés.
4. Capability Registry : manifeste versionné par studio (capacités, permissions, schémas, coût, mode local/distant).
5. Studios indépendants : jeu, audio, image, vidéo, radio, caméra, cyber et bureautique.
6. Policy Layer : isolation, consentement, quotas, validation des fichiers, sécurité des sorties.
7. Observabilité : état réel, latence, erreurs, coût, provenance et historique minimisé.

## Rôles d'agents
Architecte, recherche, ingénierie, création multimédia, sécurité, critique et superviseur final. Le superviseur doit être indépendant du fournisseur de modèle. Toute mission distante exige backend privé, authentification, quotas, secrets serveur, tests d'évaluation et politique de conservation.

## Confidentialité caméra
Caméra inactive par défaut ; activation explicite via permission navigateur ; aperçu visible ; bouton STOP ; arrêt à la fermeture ou au changement de studio. Pas de surveillance cachée, capture automatique, enregistrement ni transmission dans ce prototype. Tout enregistrement futur nécessitera consentement distinct, finalité, durée de conservation et contrôle d'accès.

## Connecteurs à évaluer
Modèles : OpenAI, Anthropic, Gemini, Mistral, Cohere et modèles ouverts. Superviseurs : LangGraph, Microsoft Agent Framework, orchestrateur interne. Runtimes : Amazon Bedrock AgentCore, Microsoft Foundry ou hébergement dédié. Génération image/vidéo via fournisseurs spécialisés après comparaison qualité, coûts, droits et confidentialité.

## Limites du prototype
Aucun agent IA distant, génération vidéo IA, catalogue radio, musique générée par modèle, surveillance multi-caméra, stockage cloud ou synchronisation multi-appareils n'est actif. Le prototype offre des outils locaux réels et une base d'intégration, pas une plateforme de production achevée.
