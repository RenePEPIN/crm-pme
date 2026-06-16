# Testing Plan

## Strategie de test
- Priorité aux tests unitaires métier.
- Ajouter tests d’intégration API sur scénarios critiques.
- Reporter les tests e2e UI après stabilisation des flux de base.

## Règles obligatoires pour chaque test
Chaque test doit inclure:
- Pourquoi: intention métier testée.
- Validation métier: résultat attendu côté domaine.
- Risque en cas d’échec: impact produit/technique.

## Scénarios critiques initiaux (CRM)
1. Créer un client valide.
2. Refuser un email invalide.
3. Empêcher doublon email client.
4. Protéger endpoint selon permission.

## Critères qualité tests
- Nommage explicite orienté comportement.
- 1 test = 1 règle métier.
- Données minimales et déterministes.
- Messages d’assertion compréhensibles.

## Traçabilité des tests
- Aucun plan de test existant ne doit être supprimé.
- Les stratégies obsolètes sont conservées et marquées comme dépréciées.
- Chaque évolution indique clairement: AJOUTER, MODIFIER, DEPRECIER.

## Journal des évolutions tests

### 2026-06-11 - Sprint 0
- AJOUTER: Stratégie de tests de base et scénarios critiques initiaux.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

### 2026-06-11 - Sprint 1
- AJOUTER: Test rouge `test_create_customer_with_valid_email_returns_customer_payload`.
- AJOUTER: Exécution du test confirmée en échec attendu (module `app.modules.customers.service` absent).
- AJOUTER: Configuration `pytest.ini` (`pythonpath = .`) pour fiabiliser l’import des modules applicatifs.
- AJOUTER: Exécution `pytest -q` validée au vert sur le comportement 1.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Pourquoi ce test ? - Addendum A
Avant chaque test fourni, expliciter :
- pourquoi ce comportement est implémenté maintenant
- ce qu'il débloque ensuite
- ce qu'il protège
- ce qui serait impossible sans lui

## Carte de test active - Sprint 1 / Comportement 1

### Test
`test_create_customer_with_valid_email_returns_customer_payload`

### Pourquoi ce comportement est implémenté maintenant
Parce qu'il faut d'abord sécuriser le chemin nominal le plus simple du CRM : créer un client valide. Sans ce socle, les prochains tests d'échec ne diraient pas si le système refuse correctement les mauvais cas ou s'il ne sait simplement rien créer du tout.

### Ce qu'il débloque ensuite
- le refus d'un email invalide
- le refus d'un doublon email
- l'exposition future du comportement via une route API
- la consultation de clients créés par le module

### Ce qu'il protège
- le contrat minimal de sortie du module `customers`
- la présence d'une fonction métier callable
- la stabilité du premier workflow CRM exploitable

### Ce qui serait impossible sans lui
Il serait impossible de construire des tests négatifs fiables, de brancher proprement l'API sur le service métier et de distinguer une régression métier d'une absence de comportement de base.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Pourquoi ce test ? - Addendum A` et `Carte de test active - Sprint 1 / Comportement 1`.
- SECTION À MODIFIER: Le statut du comportement 1 est requalifié comme base validée, non plus seulement comme test préparé.
- SECTION À DÉPRÉCIER: Aucune.

## Journal des évolutions tests

### 2026-06-12 - Sprint 1
- AJOUTER: Cadre explicite "Pourquoi ce test ?" avant chaque test.
- AJOUTER: Carte de justification du test de création client valide.
- MODIFIER: Le comportement 1 est désormais documenté comme chemin nominal validé et servant de socle au comportement 2.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Réinitialisation test active - 2026-06-12

### Décision
Le test `test_create_customer_with_valid_email_returns_customer_payload` est retiré pour réouvrir Sprint 1 depuis une phase d'analyse sans test existant.

### Conséquence sur le plan de test
- Aucun test actif n'est actuellement conservé pour le module `customers`.
- Le prochain test à écrire redevient le test rouge du comportement 1.
- La justification "Pourquoi ce test ?" reste valable comme guide, mais n'est plus liée à un test présent dans le dépôt.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Réinitialisation test active - 2026-06-12`.
- SECTION À MODIFIER: Le statut du comportement 1 ne doit plus être lu comme validé dans l'état courant du dépôt.
- SECTION À DÉPRÉCIER: La carte active du test de création client valide comme reflet de l'état présent du code.

## Journal des évolutions tests

### 2026-06-12 - Sprint 1 - Réinitialisation
- AJOUTER: Entrée de réinitialisation du plan de test Sprint 1.
- MODIFIER: Plus aucun test actif n'est présent pour le module customers après retrait volontaire du test initial.
- DEPRECIER: La carte de test active du comportement 1 comme représentation de l'état actuel du dépôt.

## Carte de test active - Sprint 1 / Reprise du comportement 1 - 2026-06-12

### Test
`test_create_customer_with_valid_email_returns_customer_payload`

### Pourquoi ce comportement est implémenté maintenant
Parce qu'il faut redonner au sprint un point de départ métier net: un client valide doit pouvoir être créé avant toute validation négative ou enrichissement fonctionnel.

### Ce qu'il débloque ensuite
- refus d'email invalide
- refus de doublon email
- consultation client
- branchement API du module customers

### Ce qu'il protège
- l'existence du contrat minimal `create_customer`
- la forme attendue de la réponse métier
- la compréhension du tout premier cas nominal du CRM

### Ce qui serait impossible sans lui
Il serait impossible d'avancer proprement vers les scénarios d'échec, car aucun comportement nominal ne servirait de référence.

### État attendu au lancement
Le test doit être rouge, car `app.modules.customers.service` n'existe pas encore dans l'état courant du dépôt.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Carte de test active - Sprint 1 / Reprise du comportement 1 - 2026-06-12`.
- SECTION À MODIFIER: Le plan de test passe d'un état sans test actif à un nouvel état avec test rouge recréé.
- SECTION À DÉPRÉCIER: L'état de réinitialisation sans test actif comme statut courant.

## Journal des évolutions tests

### 2026-06-12 - Sprint 1 - Reprise
- AJOUTER: Nouveau test rouge du comportement 1 après réinitialisation.
- MODIFIER: Le module customers retrouve un test actif, attendu en échec tant que le service n'est pas recréé.
- DEPRECIER: Le statut intermédiaire "aucun test actif" comme état courant du dépôt.

## Exécution rouge confirmée - 2026-06-12

### Résultat
L'exécution de `pytest -q app/modules/customers/tests/test_create_customer.py` échoue comme attendu avec `AssertionError: Module attendu manquant: app.modules.customers.service`.

### Lecture
- la phase rouge est bien active
- le module `customers` n'a pas encore son service métier minimal
- le prochain pas reste l'implémentation minimale par l'utilisateur

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Exécution rouge confirmée - 2026-06-12`.
- SECTION À MODIFIER: Le test actif n'est plus seulement attendu en rouge; son échec est désormais constaté.
- SECTION À DÉPRÉCIER: Aucune.

## Journal des évolutions tests

### 2026-06-12 - Sprint 1 - Validation rouge
- AJOUTER: Exécution du test rouge confirmée avec échec attendu sur l'absence du module service.
- MODIFIER: Le statut du comportement 1 passe de "test rouge écrit" à "test rouge exécuté et vérifié".
- DEPRECIER: Aucune section dépréciée à ce stade.
